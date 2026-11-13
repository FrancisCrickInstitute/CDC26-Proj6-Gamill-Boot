"""F5 step 2: the positive sort test within GSE263468 (spec 7.4, 7.5, 7.10).

Input : --counts  long count table from 01_counts.py
        --qc      g300 | g500 | g300_p50
Output: --outdir  (one folder per label source and QC variant)
  positive_control.tsv            full composition, each broad class against neurons, per stratum
  units_<level>_<stratum>.tsv     every unit, kept or set aside, with totals
  paired_<level>_<stratum>.tsv    relative capture per subtype, primary reference + rotations
  rotation_single_<level>_<stratum>.tsv   verdict changes with each subtype as the single reference
  wide_<level>_<stratum>.tsv      paired unit x subtype counts (input to the crumblr model)
  strata_agreement_<level>.tsv    10x against Drop-seq per subtype
  null_<level>_<stratum>.tsv      unsorted half against unsorted half, units with >= 2 unsorted libraries
  pathology_<level>_<stratum>.tsv per pathology group, and high minus low
  presence_<level>_<stratum>.tsv, presence_per_label_<level>_<stratum>.tsv
  confidence_<level>_<stratum>.tsv  classifier confidence by fraction, per subtype
  summary.json
Rules: RULES.md (fixed before any real data were read).
"""
import argparse
import json
import math
import os
import sys

import numpy as np
import pandas as pd
from scipy import stats

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f5_lib as L  # noqa: E402

STUDY = "GSE263468"
SORTED, UNSORTED = "neun_sorted", "unsorted"
MIN_UNIT = 200          # target-set cells on each side of a unit (RULES 4)
MIN_MEDIAN = 5          # median donor count on the unsorted side for a subtype to be assessable (RULES 6)
PC = 0.5                # half-count (RULES 7)
MARGIN = -1.0           # log2(1/2) (RULES 10)
Q = 0.05
RAREFY_N = {"10x": 1000, "dropseq": 300, "10x_frontal": 1000}   # RULES 17
DRAWS, SEED = 100, 20261113
LEVELS = ["class", "subclass", "supertype"]
STRATA = ["10x", "dropseq", "10x_frontal"]   # 10x primary; 10x_frontal is the comparator for 7.6
STRATUM_FILTER = {"10x": ("10x", None), "dropseq": ("dropseq", None), "10x_frontal": ("10x", "frontal")}
SKIP_LABELS = {"unlabelled", ""}


def stratum_rows(c, fam):
    chem, region = STRATUM_FILTER[fam]
    m = c["chemistry_family"] == chem
    if region:
        m &= c["region_group"] == region
    return c[m]


def level_counts(c, level, fam):
    x = stratum_rows(c, fam)
    x = x[x["level"] == level]
    return x[~x["label"].isin(SKIP_LABELS)]


def run_positive_control(c, out):
    rows, summ = [], {}
    for fam in STRATA:
        x = stratum_rows(c, fam)
        x = x[x["level"] == "broad"].copy()
        x["label"] = x["label"].replace({"excitatory_neuron": "neuron", "inhibitory_neuron": "neuron"})
        x = x[~x["label"].isin({"outside_vocabulary", "unlabelled", ""})]
        if x.empty:
            continue
        w = L.unit_wide(x)
        units, aside = L.paired_units(w, MIN_UNIT)
        if len(units) < 2:
            continue
        classes = list(w.columns)
        S, U, donors = L.stack_pairs(w, units)
        pc = L.positive_control(S, U, donors, classes)
        pc.insert(0, "stratum", fam)
        rows.append(pc)
        g = pc[pc["class"].isin(L.GLIA_CONTROL)]
        summ[fam] = {"units": len(units), "donors": int(pc["n_donors"].iloc[0]),
                     "units_set_aside": len(aside),
                     "glia_found": sorted(g["class"].tolist()),
                     "pass": bool(len(g) == 4 and g["pass_tenfold"].all()),
                     "fold_depletion": dict(zip(g["class"], g["fold_depletion"].round(1)))}
    if rows:
        pd.concat(rows).to_csv(os.path.join(out, "positive_control.tsv"), sep="\t", index=False)
    return summ


def target_totals(c, fam):
    x = level_counts(c, "class", fam)
    return L.unit_wide(x).sum(axis=1)


def build_paired(c, level, fam):
    x = level_counts(c, level, fam)
    if x.empty:
        return None
    w = L.unit_wide(x)
    tot = target_totals(c, fam)
    units, aside = L.paired_units(w, MIN_UNIT, total=tot)
    if len(units) < 3:
        return None
    labels = list(w.columns)
    S_all, U_all, donors = L.stack_pairs(w, units)
    keep, med = L.assessable(U_all, donors, labels, MIN_MEDIAN)
    ki = [labels.index(k) for k in keep]
    S_tot = np.array([tot.loc[tuple(u) + (SORTED,)] for u in units])
    U_tot = np.array([tot.loc[tuple(u) + (UNSORTED,)] for u in units])
    P = L.Paired(S_all[:, ki], U_all[:, ki], donors, keep, PC, S_tot, U_tot)
    return dict(wide=w, tot=tot, units=units, aside=aside, labels=labels, keep=keep, med=med,
                S_all=S_all, U_all=U_all, donors=donors, P=P)


def write_units(b, c, level, fam, out):
    t = b["tot"].unstack("fraction").reset_index()
    kept = {tuple(u) for u in b["units"]}
    t["paired_and_kept"] = [tuple(r) in kept for r in t[L.UNIT_COLS].itertuples(index=False)]
    path = c.drop_duplicates("donor").set_index("donor")["pathology_group"]
    t["pathology_group"] = t["donor"].map(path)
    t.to_csv(os.path.join(out, f"units_{level}_{fam}.tsv"), sep="\t", index=False)


def run_paired(b, level, fam, out):
    P = b["P"]
    tabs = [P.estimate(ref, MARGIN, Q) for ref in ["wmedian", "median", "wmean_capture", "gmean"]]
    prim = tabs[0].copy()
    for t in tabs[1:]:
        r = t["reference"].iloc[0]
        prim[f"log2_rc_{r}"] = t["log2_rc"].values
        prim[f"t_lo_{r}"] = t["t_lo"].values
        prim[f"t_hi_{r}"] = t["t_hi"].values
        prim[f"verdict_{r}"] = t["verdict"].values
    prim["median_unsorted_donor_count"] = [b["med"][k] for k in prim["label"]]
    # single-subtype references (SEA-AD style rotation)
    single = []
    for ref in P.labels:
        t = P.estimate("single:" + ref, MARGIN, Q)
        single.append(pd.DataFrame({"label": t["label"], "reference_label": ref, "log2_rc": t["log2_rc"],
                                    "verdict": t["verdict"]}))
    single = pd.concat(single)
    single = single[single["label"] != single["reference_label"]]
    pv = dict(zip(prim["label"], prim["verdict"]))
    single["differs_from_primary"] = [v != pv[l] for l, v in zip(single["label"], single["verdict"])]
    sumsingle = single.groupby("label").agg(n_references=("reference_label", "size"),
                                            n_verdict_changes=("differs_from_primary", "sum"),
                                            log2_rc_min=("log2_rc", "min"),
                                            log2_rc_max=("log2_rc", "max")).reset_index()
    prim = prim.merge(sumsingle, on="label", how="left")
    # labels not assessable
    na = [l for l in b["labels"] if l not in b["keep"]]
    if na:
        ii = [b["labels"].index(l) for l in na]
        nat = pd.DataFrame({"label": na, "reference": "wmedian", "verdict": "not assessable",
                            "n_sorted": b["S_all"][:, ii].sum(0), "n_unsorted": b["U_all"][:, ii].sum(0),
                            "median_unsorted_donor_count": [b["med"][l] for l in na]})
        prim = pd.concat([prim, nat], ignore_index=True)
    prim.insert(0, "stratum", fam)
    prim.insert(0, "level", level)
    prim.to_csv(os.path.join(out, f"paired_{level}_{fam}.tsv"), sep="\t", index=False)
    single.to_csv(os.path.join(out, f"rotation_single_{level}_{fam}.tsv"), sep="\t", index=False)
    # wide counts for the model
    rows = []
    for u in b["units"]:
        for f in (SORTED, UNSORTED):
            r = dict(zip(L.UNIT_COLS, u))
            r["fraction"] = f
            r["target_total"] = b["tot"].loc[tuple(u) + (f,)]
            r.update(b["wide"].loc[tuple(u) + (f,)].to_dict())
            rows.append(r)
    pd.DataFrame(rows).to_csv(os.path.join(out, f"wide_{level}_{fam}.tsv"), sep="\t", index=False)
    return prim


def run_null(c, b, level, fam, out):
    """Units with >= 2 unsorted libraries: libraries ordered by ID, alternately to halves A and B."""
    x = level_counts(c, level, fam)
    x = x[x["fraction"] == UNSORTED]
    tot_lib = level_counts(c, "class", fam)
    tot_lib = tot_lib[tot_lib["fraction"] == UNSORTED].groupby(L.UNIT_COLS + ["library"])["n"].sum()
    libs = tot_lib.reset_index().groupby(L.UNIT_COLS)["library"].apply(lambda s: sorted(s.unique()))
    multi = libs[libs.apply(len) >= 2]
    info = {"units_with_2plus_unsorted_libraries": int(len(multi))}
    if len(multi) == 0:
        return info
    wl = x.pivot_table(index=L.UNIT_COLS + ["library"], columns="label", values="n", aggfunc="sum", fill_value=0)
    wl = wl.reindex(columns=b["labels"], fill_value=0)
    S, U, St, Ut, donors, kept_units = [], [], [], [], [], []
    for u, ls in multi.items():
        A, B = ls[0::2], ls[1::2]
        a = sum(wl.loc[tuple(u) + (l,)].values for l in A if tuple(u) + (l,) in wl.index)
        bb = sum(wl.loc[tuple(u) + (l,)].values for l in B if tuple(u) + (l,) in wl.index)
        ta = sum(tot_lib.get(tuple(u) + (l,), 0) for l in A)
        tb = sum(tot_lib.get(tuple(u) + (l,), 0) for l in B)
        if ta < MIN_UNIT or tb < MIN_UNIT:
            continue
        S.append(a); U.append(bb); St.append(ta); Ut.append(tb); donors.append(u[0]); kept_units.append(u)
    info["units_kept"] = len(kept_units)
    info["donors"] = len(set(donors))
    if len(set(donors)) < 3:
        return info
    ki = [b["labels"].index(k) for k in b["keep"]]
    S, U = np.vstack(S)[:, ki], np.vstack(U)[:, ki]
    P = L.Paired(S, U, np.array(donors, dtype=object), b["keep"], PC, np.array(St, float), np.array(Ut, float))
    t = P.estimate("wmedian", MARGIN, Q)
    t = t.merge(b["P"].estimate("wmedian", MARGIN, Q)[["label", "sd_donor", "log2_rc"]].rename(
        columns={"sd_donor": "sd_donor_paired", "log2_rc": "log2_rc_paired"}), on="label")
    t.insert(0, "stratum", fam)
    t.insert(0, "level", level)
    t.to_csv(os.path.join(out, f"null_{level}_{fam}.tsv"), sep="\t", index=False)
    info.update({"median_abs_log2": float(np.median(np.abs(t["log2_rc"]))),
                 "max_abs_log2": float(np.max(np.abs(t["log2_rc"]))),
                 "n_interval_excludes_0": int(((t["t_lo"] > 0) | (t["t_hi"] < 0)).sum()),
                 "n_subtypes": int(len(t)),
                 "median_sd_donor_null": float(np.median(t["sd_donor"])),
                 "median_sd_donor_paired": float(np.median(t["sd_donor_paired"]))})
    return info


def run_pathology(c, b, level, fam, out):
    P = b["P"]
    pathmap = c.drop_duplicates("donor").set_index("donor")["pathology_group"]
    groups = pd.Series(P.donors).map(pathmap).fillna("").values
    rows = []
    for g in ["low", "intermediate", "high"]:
        sel = np.isin(b["donors"], P.donors[groups == g])
        if len(set(b["donors"][sel])) < 2:
            continue
        ki = [b["labels"].index(k) for k in b["keep"]]
        S_tot = np.array([b["tot"].loc[tuple(u) + (SORTED,)] for u, s in zip(b["units"], sel) if s])
        U_tot = np.array([b["tot"].loc[tuple(u) + (UNSORTED,)] for u, s in zip(b["units"], sel) if s])
        Pg = L.Paired(b["S_all"][sel][:, ki], b["U_all"][sel][:, ki], b["donors"][sel], b["keep"], PC, S_tot, U_tot)
        t = Pg.estimate("wmedian", MARGIN, Q)[["label", "n_donors", "n_units", "log2_rc", "t_lo", "t_hi",
                                                "jk_lo", "jk_hi"]]
        t.insert(0, "pathology_group", g)
        rows.append(t)
    if not rows:
        return {}
    res = pd.concat(rows)
    # high minus low, on the per-donor values centred on the all-donor reference (Welch)
    vals = P._donor_values("wmedian")
    hi, lo = vals[groups == "high"], vals[groups == "low"]
    if len(hi) >= 2 and len(lo) >= 2:
        diff = hi.mean(0) - lo.mean(0)
        v1, v2 = hi.var(0, ddof=1) / len(hi), lo.var(0, ddof=1) / len(lo)
        se = np.sqrt(v1 + v2)
        dfw = (v1 + v2) ** 2 / (v1 ** 2 / (len(hi) - 1) + v2 ** 2 / (len(lo) - 1))
        qt = stats.t.ppf(0.975, dfw)
        d = pd.DataFrame({"pathology_group": "high_minus_low", "label": P.labels, "n_donors": len(hi) + len(lo),
                          "log2_rc": diff, "t_lo": diff - qt * se, "t_hi": diff + qt * se})
        d["p"] = 2 * stats.t.sf(np.abs(diff / se), dfw)
        d["q_bh"] = L.bh(d["p"].values)
        res = pd.concat([res, d], ignore_index=True)
    res.insert(0, "stratum", fam)
    res.insert(0, "level", level)
    res.to_csv(os.path.join(out, f"pathology_{level}_{fam}.tsv"), sep="\t", index=False)
    return {g: int((groups == g).sum()) for g in ["low", "intermediate", "high", ""]}


def run_presence(b, level, fam, out, prim):
    labels = b["labels"]
    _, S_d = L.donor_sum(b["S_all"], b["donors"])
    _, U_d = L.donor_sum(b["U_all"], b["donors"])
    summ, per = L.presence_analysis(S_d, U_d, labels, RAREFY_N[fam], DRAWS, SEED)
    p = prim.set_index("label")
    calls = []
    for l, fs, fu in zip(per["label"], per["freq_present_sorted"], per["freq_present_unsorted"]):
        if fu >= 0.5 and fs < 0.5:
            hi = max(p["t_hi"].get(l, np.nan), p["jk_hi"].get(l, np.nan)) if l in p.index else np.nan
            calls.append("absent from sorted" if (not np.isnan(hi) and hi < MARGIN) else "not assessable")
        elif fs >= 0.5 and fu < 0.5:
            calls.append("sorted only")
        elif fs >= 0.5 and fu >= 0.5:
            calls.append("both")
        else:
            calls.append("neither")
    per["call"] = calls
    for t in (summ, per):
        t.insert(0, "stratum", fam)
        t.insert(0, "level", level)
    summ.to_csv(os.path.join(out, f"presence_{level}_{fam}.tsv"), sep="\t", index=False)
    per.to_csv(os.path.join(out, f"presence_per_label_{level}_{fam}.tsv"), sep="\t", index=False)
    return dict(zip(summ["statistic"], summ["estimate"].round(3)))


def run_confidence(c, b, level, fam, out):
    x = level_counts(c, level, fam)
    g = x.groupby(L.UNIT_COLS + ["fraction", "label"])[["n", "sum_prob", "n_lowprob"]].sum()
    units = {tuple(u) for u in b["units"]}
    g = g.reset_index()
    g = g[[tuple(r) in units for r in g[L.UNIT_COLS].itertuples(index=False)]]
    if g["sum_prob"].isna().all():
        return
    rows = []
    for lab, d in g.groupby("label"):
        piv = d.groupby(["donor", "fraction"])[["n", "sum_prob", "n_lowprob"]].sum().unstack("fraction")
        if (SORTED not in piv["n"].columns) or (UNSORTED not in piv["n"].columns):
            continue
        ok = (piv["n"][SORTED] >= 5) & (piv["n"][UNSORTED] >= 5)
        piv = piv[ok]
        if len(piv) < 3:
            continue
        ms = piv["sum_prob"][SORTED] / piv["n"][SORTED]
        mu = piv["sum_prob"][UNSORTED] / piv["n"][UNSORTED]
        ls = piv["n_lowprob"][SORTED] / piv["n"][SORTED]
        lu = piv["n_lowprob"][UNSORTED] / piv["n"][UNSORTED]
        m, se, lo, hi, df = L.t_interval((ms - mu).values)
        m2, se2, lo2, hi2, _ = L.t_interval((ls - lu).values)
        rows.append({"label": lab, "n_donors": len(piv), "mean_prob_sorted": ms.mean(), "mean_prob_unsorted": mu.mean(),
                     "diff": m[0], "diff_lo": lo[0], "diff_hi": hi[0],
                     "lowprob_frac_sorted": ls.mean(), "lowprob_frac_unsorted": lu.mean(),
                     "lowprob_diff": m2[0], "lowprob_diff_lo": lo2[0], "lowprob_diff_hi": hi2[0]})
    if rows:
        t = pd.DataFrame(rows)
        t.insert(0, "stratum", fam)
        t.insert(0, "level", level)
        t.to_csv(os.path.join(out, f"confidence_{level}_{fam}.tsv"), sep="\t", index=False)


def strata_agreement(built, level, out):
    if not all(f in built for f in ("10x", "dropseq")):
        return None
    a, d = built["10x"], built["dropseq"]
    common = [l for l in a["P"].labels if l in d["P"].labels]
    va = pd.DataFrame(a["P"]._donor_values("wmedian"), columns=a["P"].labels)[common]
    vd = pd.DataFrame(d["P"]._donor_values("wmedian"), columns=d["P"].labels)[common]
    ea = a["P"].estimate("wmedian", MARGIN, Q).set_index("label")
    ed = d["P"].estimate("wmedian", MARGIN, Q).set_index("label")
    rows = []
    for l in common:
        x, y = va[l].values, vd[l].values
        r = stats.ttest_ind(x, y, equal_var=False)
        rows.append({"label": l, "log2_rc_10x": ea.loc[l, "log2_rc"], "log2_rc_dropseq": ed.loc[l, "log2_rc"],
                     "diff": x.mean() - y.mean(), "p": r.pvalue,
                     "verdict_10x": ea.loc[l, "verdict"], "verdict_dropseq": ed.loc[l, "verdict"]})
    t = pd.DataFrame(rows)
    t["q_bh"] = L.bh(t["p"].values)
    opposite = ((t["verdict_10x"] == "captured") & (t["verdict_dropseq"] == "depleted")) | (
        (t["verdict_10x"] == "depleted") & (t["verdict_dropseq"] == "captured"))
    t["opposite_verdicts"] = opposite
    t.insert(0, "level", level)
    t.to_csv(os.path.join(out, f"strata_agreement_{level}.tsv"), sep="\t", index=False)
    agree = bool((t["q_bh"] >= Q).all() and not opposite.any())
    return {"agree": agree, "n_differ_bh": int((t["q_bh"] < Q).sum()), "n_opposite": int(opposite.sum()),
            "n_common": len(common)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--counts", required=True)
    ap.add_argument("--qc", default="g300")
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--levels", default=",".join(LEVELS))
    ap.add_argument("--force", action="store_true", help="continue even if the positive control fails")
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    c = pd.read_csv(a.counts, sep="\t", keep_default_na=False,
                    dtype={"label": str, "library": str, "donor": str, "region": str, "chemistry": str})
    c = c[(c["qc"] == a.qc) & (c["study"] == STUDY) & (c["fraction"].isin([SORTED, UNSORTED]))].copy()
    for col in ("n", "n_lowprob"):
        c[col] = pd.to_numeric(c[col])
    c["sum_prob"] = pd.to_numeric(c["sum_prob"], errors="coerce")
    summary = {"qc": a.qc, "rules": {"min_unit": MIN_UNIT, "min_median": MIN_MEDIAN, "half_count": PC,
                                     "margin_log2": MARGIN, "bh_q": Q, "rarefy_n": RAREFY_N, "draws": DRAWS,
                                     "seed": SEED}}
    summary["positive_control"] = run_positive_control(c, a.outdir)
    print(json.dumps(summary["positive_control"], indent=1), flush=True)
    # Spec 7.4: if the method cannot show the gate's intended exclusion in the primary stratum, stop.
    if not summary["positive_control"].get("10x", {}).get("pass", False) and not a.force:
        summary["stopped"] = "positive control failed in the 10x stratum; nothing else computed"
        with open(os.path.join(a.outdir, "summary.json"), "w") as f:
            json.dump(summary, f, indent=1, default=str)
        open(os.path.join(a.outdir, "STOPPED_POSITIVE_CONTROL_FAILED"), "w").write(summary["stopped"] + "\n")
        print(summary["stopped"])
        return
    for level in a.levels.split(","):
        built = {}
        for fam in STRATA:
            b = build_paired(c, level, fam)
            if b is None:
                summary[f"{level}_{fam}"] = "fewer than 3 paired units"
                continue
            built[fam] = b
            write_units(b, c, level, fam, a.outdir)
            prim = run_paired(b, level, fam, a.outdir)
            s = {"units": len(b["units"]), "donors": int(b["P"].D), "units_set_aside": int(len(b["aside"])),
                 "assessable": len(b["keep"]), "labels": len(b["labels"]),
                 "verdicts": prim["verdict"].value_counts().to_dict()}
            s["null"] = run_null(c, b, level, fam, a.outdir)
            s["pathology_donors"] = run_pathology(c, b, level, fam, a.outdir)
            if level != "class":
                s["presence"] = run_presence(b, level, fam, a.outdir, prim)
            run_confidence(c, b, level, fam, a.outdir)
            summary[f"{level}_{fam}"] = s
            print(level, fam, json.dumps(s, default=str), flush=True)
        summary[f"{level}_strata_agreement"] = strata_agreement(built, level, a.outdir)
    with open(os.path.join(a.outdir, "summary.json"), "w") as f:
        json.dump(summary, f, indent=1, default=str)
    print("done")


if __name__ == "__main__":
    main()
