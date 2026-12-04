"""Negative sort test on existing labels, fast track (agent F3). Rules: THRESHOLDS.md sections 1 to 9.

Inputs : --cells harvest/cells.tsv.gz  --vocab harvest/vocab_to_class.tsv  [--f2 mmc_gse263468/labels.tsv.gz]
Outputs: in --outdir
  composition.tsv      share of every category and aggregate, per study/fraction/labelling/denominator/stratum
  ratio.tsv            within-donor sorted/unsorted ratio of off-target share (overall and per class)
  floor.tsv            false-positive floor per labelling, class, denominator, stratum
  detection.tsv        detection rules 1, 2, 4 and the call, per labelling and class
  rule4_pairs.tsv      per labelling A, class k, other labelling B: share of A's class-k cells B calls k
  agreement.tsv        per ordered pair of labellings: agreement on off-target cells
  consensus.tsv        cells called the same off-target class by several labellings
  depth.tsv            counts and genes of off-target cells against neurons and unsorted cells
  donor_offtarget.tsv  per donor off-target counts in both fractions (for the record)
  summary.json         coverage, warnings, inputs
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f3_io as fio  # noqa: E402
import f3_stats as st  # noqa: E402

SORTED_263 = "neun_sorted"
UNSORTED = "unsorted"
CAT_INDEX = {c: i for i, c in enumerate(fio.CATEGORIES)}
NC = len(fio.CATEGORIES)
NOT_PLACED = ["outside_vocabulary", "unplaced", "empty_label"]
HEADLINE_STRATA = ("all", "10x", "dropseq")


def md5(path: str) -> str:
    h = hashlib.md5()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 22), b""):
            h.update(block)
    return h.hexdigest()


def donor_table(dcode: np.ndarray, nd: int, ccode: np.ndarray, mask: np.ndarray) -> np.ndarray:
    idx = dcode[mask].astype(np.int64) * NC + ccode[mask]
    return np.bincount(idx, minlength=nd * NC).reshape(nd, NC)


def agg_columns(target: list[str]) -> dict:
    off = [c for c in fio.BROAD if c not in target]
    return {"on_target": [CAT_INDEX[c] for c in target],
            "off_target": [CAT_INDEX[c] for c in off],
            "not_placed": [CAT_INDEX[c] for c in NOT_PLACED + ([] if fio.NEURON_UNSPEC in target else [fio.NEURON_UNSPEC])],
            "not_in_object": [CAT_INDEX["not_in_object"]]}


def composition_rows(T: np.ndarray, base: dict, target: list[str], secondary: list[str] | None) -> list[dict]:
    m = T.sum(axis=1)
    rows = []
    groups = {c: [CAT_INDEX[c]] for c in fio.CATEGORIES}
    groups.update(agg_columns(target))
    if secondary is not None:
        groups["off_target_secondary"] = agg_columns(secondary)["off_target"]
    for name, cols in groups.items():
        y = T[:, cols].sum(axis=1)
        r = st.clustered_proportion(y, m)
        rows.append({**base, "category": name, **r})
    return rows


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cells", required=True)
    ap.add_argument("--vocab", default=None)
    ap.add_argument("--f2", default=None)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--mito-scale", default="auto", choices=["auto", "percent", "fraction"])
    ap.add_argument("--no-md5", action="store_true")
    ap.add_argument("--a13", default=None, help="decisions/label_to_class directory (THRESHOLDS.md section 14)")
    a = ap.parse_args()
    t0 = time.time()
    os.makedirs(a.outdir, exist_ok=True)
    warnings: list[str] = []

    if a.a13:
        fio.load_a13(a.a13)
    df, absent = fio.load_cells(a.cells, studies=None, mito_scale=a.mito_scale)
    if absent:
        warnings.append(f"columns absent from the cells table: {absent}")
    df, f2info = fio.attach_f2(df, a.f2)
    print(f"loaded {len(df):,} rows in {time.time() - t0:.0f}s; mito {df.attrs['mito_scale']}", flush=True)

    cats = {name: fio.categorise(df, name, warnings) for name in fio.LABELLINGS}
    vocab = fio.vocab_classes(a.vocab, df, cats, warnings)
    cats = fio.add_composites(cats)  # THRESHOLDS 11

    # Coverage of every labelling by study and fraction
    coverage = []
    key = df["study"].astype(str) + "|" + df["fraction"].astype(str)
    for name, s in cats.items():
        tab = pd.crosstab(key, s.astype(str))
        for k, row in tab.iterrows():
            st_, fr = k.split("|")
            coverage.append({"study": st_, "fraction": fr, "labelling": name, "n_cells": int(row.sum()),
                             **{c: int(row.get(c, 0)) for c in fio.CATEGORIES}})
    pd.DataFrame(coverage).to_csv(os.path.join(a.outdir, "coverage.tsv"), sep="\t", index=False)

    comp_rows, ratio_rows, floor_rows, det_rows, r4_rows = [], [], [], [], []
    agree_rows, cons_rows, depth_rows, donor_rows, drop_rows = [], [], [], [], []

    # ------------------------------------------------------------------ GSE263468
    s263 = (df["study"] == "GSE263468").to_numpy()
    if s263.any():
        d = df.loc[s263].reset_index(drop=True)
        c263 = {k: v.loc[s263].reset_index(drop=True) for k, v in cats.items()}
        present = fio.present_labellings(d, c263, "GSE263468")
        print("GSE263468 labellings present:", present, flush=True)
        donors = d["donor"].astype(str).astype("category")
        dcode, dnames = donors.cat.codes.to_numpy().astype(np.int64), list(donors.cat.categories)
        nd = len(dnames)
        frac = d["fraction"].astype(str).to_numpy()
        is_s, is_u = frac == SORTED_263, frac == UNSORTED
        strata = fio.strata_masks(d, "GSE263468")
        target = fio.TARGET["GSE263468"]
        off_classes = [c for c in fio.BROAD if c not in target]
        off_idx = [CAT_INDEX[c] for c in off_classes]
        on_idx = [CAT_INDEX[c] for c in target]
        ccodes = {k: v.cat.codes.to_numpy().astype(np.int64) for k, v in c263.items()}
        author_neuron = np.isin(c263["author"].astype(str).to_numpy(), target)
        unit = (d["donor"].astype(str) + "|" + d["region"].astype(str) + "|" + d["chemistry"].astype(str))
        ucat = unit.astype("category")
        ucode, unames = ucat.cat.codes.to_numpy().astype(np.int64), list(ucat.cat.categories)
        unit_donor = np.array([dnames.index(u.split("|")[0]) for u in unames])
        floors: dict = {}
        compidx: dict = {}

        for name in present:
            cc = ccodes[name]
            dens = fio.denominator_masks(d, name, "GSE263468")
            for den, dm in dens.items():
                for sname, sm in strata.items():
                    base = {"study": "GSE263468", "labelling": name, "denominator": den, "stratum": sname}
                    Ts = donor_table(dcode, nd, cc, is_s & dm & sm)
                    Tu = donor_table(dcode, nd, cc, is_u & dm & sm)
                    for fr, T in ((SORTED_263, Ts), (UNSORTED, Tu)):
                        rows = composition_rows(T, {**base, "fraction": fr}, target, None)
                        comp_rows += rows
                        for r in rows:
                            compidx[(name, den, sname, fr, r["category"])] = r
                    # within-donor ratio (THRESHOLDS 5)
                    ms, mu = Ts.sum(1), Tu.sum(1)
                    xs, xu = Ts[:, off_idx].sum(1), Tu[:, off_idx].sum(1)
                    r = st.log_ratio_t(xs, ms, xu, mu)
                    if r["ratio"] == r["ratio"]:
                        verdict = ("passes" if r["ratio_hi"] < 0.1 else
                                   "passes on point estimate only" if r["ratio"] < 0.1 else "fails")
                    else:
                        verdict = "not computable"
                    ratio_rows.append({**base, "class": "off_target", "pairing": "donor",
                                       "n_sorted_offtarget": int(xs.sum()), **r, "positive_control": verdict})
                    for k in off_classes:
                        ki = CAT_INDEX[k]
                        if Ts[:, ki].sum() >= 30:
                            rk = st.log_ratio_t(Ts[:, ki], ms, Tu[:, ki], mu)
                            ratio_rows.append({**base, "class": k, "pairing": "donor",
                                               "n_sorted_offtarget": int(Ts[:, ki].sum()), **rk,
                                               "positive_control": ""})
                        else:
                            ratio_rows.append({**base, "class": k, "pairing": "donor",
                                               "n_sorted_offtarget": int(Ts[:, ki].sum()),
                                               "positive_control": "no ratio: fewer than 30 sorted cells"})
                    # paired units only (sensitivity)
                    Us = np.bincount(ucode[is_s & dm & sm] * NC + cc[is_s & dm & sm],
                                     minlength=len(unames) * NC).reshape(len(unames), NC)
                    Uu = np.bincount(ucode[is_u & dm & sm] * NC + cc[is_u & dm & sm],
                                     minlength=len(unames) * NC).reshape(len(unames), NC)
                    both = (Us.sum(1) > 0) & (Uu.sum(1) > 0)
                    Ps = np.zeros((nd, NC)); Pu = np.zeros((nd, NC))
                    np.add.at(Ps, unit_donor[both], Us[both]); np.add.at(Pu, unit_donor[both], Uu[both])
                    rp = st.log_ratio_t(Ps[:, off_idx].sum(1), Ps.sum(1), Pu[:, off_idx].sum(1), Pu.sum(1))
                    vp = ("passes" if rp["ratio_hi"] < 0.1 else "passes on point estimate only"
                          if rp["ratio"] < 0.1 else "fails") if rp["ratio"] == rp["ratio"] else "not computable"
                    ratio_rows.append({**base, "class": "off_target", "pairing": "paired_units",
                                       "n_sorted_offtarget": int(Ps[:, off_idx].sum()), **rp,
                                       "positive_control": vp, "n_units": int(both.sum())})
                    if den == "all" and sname == "all":
                        for i in range(nd):
                            donor_rows.append({"labelling": name, "donor": dnames[i], "n_sorted": int(ms[i]),
                                               "offtarget_sorted": int(xs[i]), "n_unsorted": int(mu[i]),
                                               "offtarget_unsorted": int(xu[i])})
                    # floor (THRESHOLDS 6)
                    Tf = donor_table(dcode, nd, cc, is_u & dm & sm & author_neuron)
                    mf = Tf.sum(1)
                    for minn, tag in ((1, "all_donors"), (200, "donors_ge200")):
                        keep = mf >= minn
                        for k in off_classes + ["off_target"] + NOT_PLACED:
                            y = Tf[:, off_idx].sum(1) if k == "off_target" else Tf[:, CAT_INDEX[k]]
                            shares = y[keep] / mf[keep]
                            fl = st.floor_quantile(shares)
                            floor_rows.append({**base, "class": k, "donor_set": tag, "n_donors": int(keep.sum()),
                                               "n_author_neurons": int(mf[keep].sum()),
                                               "n_called": int(y[keep].sum()),
                                               "pooled_share": float(y[keep].sum() / mf[keep].sum())
                                               if mf[keep].sum() else np.nan,
                                               "floor": fl, "donor_median": float(np.median(shares))
                                               if shares.size else np.nan})
                            if tag == "all_donors":
                                floors[(name, den, sname, k)] = fl

        # rule 4 pairs and detection (THRESHOLDS 7)
        b_list = [b for b in present if not fio.is_composite(b) and not fio.is_ct(b)
                  and not (fio.LABELLINGS[b]["source"] == "az" and b != "az")]
        for name in present:
            cc = ccodes[name]
            dens = fio.denominator_masks(d, name, "GSE263468")
            for den, dm in dens.items():
                for sname, sm in strata.items():
                    base = {"study": "GSE263468", "labelling": name, "denominator": den, "stratum": sname}
                    msk = is_s & dm & sm
                    D_here = int(np.unique(dcode[msk]).size)
                    for k in off_classes:
                        ki = CAT_INDEX[k]
                        a_k = msk & (cc == ki)
                        n_k = int(a_k.sum())
                        r4 = {}
                        for b in b_list:
                            if fio.same_source(name, b):
                                continue
                            cb = ccodes[b]
                            lab = a_k & (cb != CAT_INDEX["not_in_object"])
                            nb = int(lab.sum())
                            same = int((lab & (cb == ki)).sum())
                            in_vocab = k in vocab.get(b, [])
                            share = same / nb if nb else np.nan
                            r4[b] = (share, nb, in_vocab)
                            r4_rows.append({**base, "class": k, "other": b,
                                            "other_blind": fio.LABELLINGS[b]["blind"], "n_called": n_k,
                                            "n_labelled_by_other": nb, "n_same_class": same,
                                            "share_same_class": share, "class_in_other_vocab": in_vocab})
                        ok_any = [b for b, (s_, nb, iv) in r4.items() if iv and nb > 0 and s_ > 0.5]
                        tested_any = [b for b, (s_, nb, iv) in r4.items() if iv and nb > 0]
                        blind_bs = [b for b in r4 if fio.LABELLINGS[b]["blind"]] if fio.LABELLINGS[name]["blind"] else []
                        ok_blind = [b for b in blind_bs if r4[b][2] and r4[b][1] > 0 and r4[b][0] > 0.5]
                        tested_blind = [b for b in blind_bs if r4[b][2] and r4[b][1] > 0]
                        comp = compidx.get((name, den, sname, SORTED_263, k), {})
                        fl = floors.get((name, den, sname, k), np.nan)
                        est = comp.get("estimate", np.nan)
                        rule1 = bool(est > fl) if fl == fl and est == est else False
                        rule2 = n_k >= 30
                        rule2q = n_k >= 50
                        rule4 = len(ok_any) > 0
                        k_donors = int(np.unique(dcode[a_k]).size)
                        if rule1 and rule2 and rule4:
                            call = "detected, quantified" if rule2q else "detected, not quantified"
                        else:
                            fails = [r for r, ok in (("1", rule1), ("2", rule2), ("4", rule4)) if not ok]
                            call = "not detected (fails rule " + ", ".join(fails) + ")"
                        if not tested_any:
                            call += "; rule 4 untestable (no other labelling covers this class)"
                        kg_lo = comp.get("kg_lo", np.nan)
                        protocol = bool(rule1 and rule2 and rule4 and kg_lo == kg_lo and kg_lo > fl
                                        and not comp.get("suppressed", True))
                        det_rows.append({**base, "class": k, "n_called": n_k, "estimate": est,
                                         "kg_lo": kg_lo, "kg_hi": comp.get("kg_hi", np.nan),
                                         "wilson_lo": comp.get("wilson_lo", np.nan),
                                         "wilson_hi": comp.get("wilson_hi", np.nan),
                                         "zero_donor_bound": comp.get("zero_donor_bound", np.nan),
                                         "top_donor_share": comp.get("top_donor_share", np.nan),
                                         "suppressed": comp.get("suppressed", np.nan),
                                         "floor": fl, "rule1_above_floor": rule1, "rule2_ge30": rule2,
                                         "rule2_ge50": rule2q, "rule4_any": rule4,
                                         "rule4_agreeing": ";".join(ok_any), "rule4_tested": ";".join(tested_any),
                                         "rule4_blind": (len(ok_blind) > 0) if tested_blind else np.nan,
                                         "rule4_blind_agreeing": ";".join(ok_blind),
                                         "rule3": "not run (needs expression)",
                                         "k_donors": k_donors, "D_donors": D_here,
                                         "protocol_level_claim": protocol, "call": call})

        # agreement on off-target cells (THRESHOLDS 9)
        a_list = [x for x in present if not fio.is_composite(x)
                  and not (fio.LABELLINGS[x]["source"] == "az" and x not in ("az", "az_raw"))]
        for sname in HEADLINE_STRATA:
            if sname not in strata:
                continue
            sm = strata[sname] & is_s
            for A in a_list:
                ca = ccodes[A]
                a_off = sm & np.isin(ca, off_idx)
                for B in b_list:
                    if fio.same_source(A, B):
                        continue
                    cb = ccodes[B]
                    blab = cb != CAT_INDEX["not_in_object"]
                    alab = ca != CAT_INDEX["not_in_object"]
                    denom = a_off & blab
                    y_off = denom & np.isin(cb, off_idx)
                    y_same = denom & (cb == ca)
                    m_ = np.bincount(dcode[denom], minlength=nd)
                    r_off = st.clustered_proportion(np.bincount(dcode[y_off], minlength=nd), m_)
                    r_same = st.clustered_proportion(np.bincount(dcode[y_same], minlength=nd), m_)
                    b_off = sm & np.isin(cb, off_idx)
                    union = (a_off | b_off) & alab & blab
                    inter = a_off & b_off & alab & blab
                    r_j = st.clustered_proportion(np.bincount(dcode[inter], minlength=nd),
                                                  np.bincount(dcode[union], minlength=nd))
                    agree_rows.append({"study": "GSE263468", "stratum": sname, "A": A, "B": B,
                                       "A_blind": fio.LABELLINGS[A]["blind"], "B_blind": fio.LABELLINGS[B]["blind"],
                                       "n_A_offtarget": int(a_off.sum()), "n_not_labelled_by_B": int((a_off & ~blab).sum()),
                                       "n_compared": int(denom.sum()),
                                       "B_offtarget_n": r_off["n_events"], "B_offtarget_share": r_off["estimate"],
                                       "B_offtarget_kg_lo": r_off["kg_lo"], "B_offtarget_kg_hi": r_off["kg_hi"],
                                       "B_sameclass_n": r_same["n_events"], "B_sameclass_share": r_same["estimate"],
                                       "B_sameclass_kg_lo": r_same["kg_lo"], "B_sameclass_kg_hi": r_same["kg_hi"],
                                       "jaccard_offtarget": r_j["estimate"], "jaccard_kg_lo": r_j["kg_lo"],
                                       "jaccard_kg_hi": r_j["kg_hi"], "jaccard_union_n": r_j["n_cells"]})

        # consensus candidates
        srcs = [x for x in ["az", "cus_mmc", "f2_mmc", "cus", "fab", "cla", "author"] if x in present]
        M = np.stack([ccodes[x] for x in srcs], axis=1)
        labelled = M != CAT_INDEX["not_in_object"]
        n_lab = labelled.sum(1)
        for sname in HEADLINE_STRATA:
            if sname not in strata:
                continue
            sm = strata[sname] & is_s
            m_all = np.bincount(dcode[sm], minlength=nd)
            sets = {}
            for k in off_classes + ["off_target"]:
                if k == "off_target":
                    hit = np.isin(M, off_idx)
                    pair = lambda x, y: np.isin(ccodes[x], off_idx) & np.isin(ccodes[y], off_idx)  # noqa: E731
                else:
                    hit = M == CAT_INDEX[k]
                    pair = lambda x, y, kk=CAT_INDEX[k]: (ccodes[x] == kk) & (ccodes[y] == kk)  # noqa: E731
                cnt = hit.sum(1)
                sets = {"ge2_labellings": cnt >= 2, "all_that_labelled": (cnt == n_lab) & (n_lab >= 2)}
                if "az" in present and "cus_mmc" in present:
                    sets["blind_az_and_cus_mmc"] = pair("az", "cus_mmc")
                if "az" in present and "f2_mmc" in present:
                    sets["blind_az_and_f2_mmc"] = pair("az", "f2_mmc")
                if "cus_mmc" in present and "f2_mmc" in present:
                    sets["blind_all_three"] = pair("az", "cus_mmc") & pair("az", "f2_mmc") if "az" in present else pair("cus_mmc", "f2_mmc")
                # where the teams agree (THRESHOLDS 11)
                kk = off_idx if k == "off_target" else [CAT_INDEX[k]]
                calls = {t: np.isin(ccodes[t], kk) for t in fio.TEAMS if t in present}
                labs = {t: ccodes[t] != CAT_INDEX["not_in_object"] for t in calls}
                cur = [t for t in ("cus", "fab", "cla") if t in calls]
                if len(cur) == 3:
                    sets["curated_all3"] = calls["cus"] & calls["fab"] & calls["cla"]
                if len(cur) >= 2:
                    sets["curated_ge2"] = np.sum([calls[t] for t in cur], axis=0) >= 2
                if len(calls) >= 2:
                    nl = np.sum([labs[t] for t in calls], axis=0)
                    nc = np.sum([calls[t] for t in calls], axis=0)
                    sets["teams4_all_that_labelled"] = (nl >= 2) & (nc == nl)
                for sn, sv in sets.items():
                    y = np.bincount(dcode[sm & sv], minlength=nd)
                    r = st.clustered_proportion(y, m_all)
                    cons_rows.append({"study": "GSE263468", "stratum": sname, "class": k, "set": sn,
                                      "labellings": ";".join(srcs), "k_donors": int((y > 0).sum()),
                                      "D_donors": int((m_all > 0).sum()), **r})

        # nuclei a team's QC dropped, labelled by the blind labellings (THRESHOLDS 11)
        for t, flag in (("cus", "cus_in_final"), ("fab", "fab_in_final"), ("cla", "cla_in_final")):
            if t not in present:
                continue
            kept = d[flag].astype(str).str.lower().eq("true").to_numpy()
            for sname in HEADLINE_STRATA:
                if sname not in strata:
                    continue
                sm = strata[sname] & is_s
                for side, sv in (("dropped", sm & ~kept), ("kept", sm & kept)):
                    for b in ("f2_mmc", "az"):
                        if b not in present:
                            continue
                        T = donor_table(dcode, nd, ccodes[b], sv)
                        for row in composition_rows(T, {"study": "GSE263468", "team": t, "side": side,
                                                         "labelled_by": b, "stratum": sname}, target, None):
                            row["share_of_sorted"] = float(sv.sum() / sm.sum()) if sm.sum() else np.nan
                            drop_rows.append(row)

        # depth description (THRESHOLDS 8)
        have_counts = d["n_counts"].notna().any()
        if have_counts:
            lib = d["library"].astype(str).astype("category")
            lcode = lib.cat.codes.to_numpy().astype(np.int64)
            nl = len(lib.cat.categories)
            nc_ = d["n_counts"].to_numpy(dtype=float)
            ng_ = d["n_genes"].to_numpy(dtype=float)
            pm_ = d["pct_mito"].to_numpy(dtype=float)
            for name in [x for x in present if x in srcs]:
                cc = ccodes[name]
                neu = np.isin(cc, on_idx)
                med_c = pd.Series(nc_[neu]).groupby(lcode[neu]).median().reindex(range(nl)).to_numpy()
                med_g = pd.Series(ng_[neu]).groupby(lcode[neu]).median().reindex(range(nl)).to_numpy()
                rel_c = np.log2(nc_ / med_c[lcode])
                rel_g = np.log2(ng_ / med_g[lcode])
                for fr, fm in ((SORTED_263, is_s), (UNSORTED, is_u)):
                    for sname in HEADLINE_STRATA:
                        if sname not in strata:
                            continue
                        for k in ["neuron"] + off_classes:
                            g = fm & strata[sname] & (neu if k == "neuron" else cc == CAT_INDEX[k])
                            if not g.any():
                                continue
                            rc, rg = rel_c[g], rel_g[g]
                            rc, rg = rc[np.isfinite(rc)], rg[np.isfinite(rg)]
                            row = {"study": "GSE263468", "labelling": name, "fraction": fr, "stratum": sname,
                                   "group": k, "n": int(g.sum()), "k_donors": int(np.unique(dcode[g]).size),
                                   "median_n_counts": float(np.nanmedian(nc_[g])),
                                   "median_n_genes": float(np.nanmedian(ng_[g])),
                                   "median_pct_mito": float(np.nanmedian(pm_[g])) if np.isfinite(pm_[g]).any() else np.nan}
                            for lab_, v in (("rel_counts", rc), ("rel_genes", rg)):
                                if v.size:
                                    q = np.quantile(v, [0.25, 0.5, 0.75])
                                    row.update({f"{lab_}_q25": q[0], f"{lab_}_median": q[1], f"{lab_}_q75": q[2]})
                            if name == "cus_mmc":
                                pr = d["cus_mmc_subclass_prob"].to_numpy(dtype=float)[g]
                                row["median_mmc_subclass_prob"] = float(np.nanmedian(pr)) if np.isfinite(pr).any() else np.nan
                            depth_rows.append(row)
        else:
            warnings.append("n_counts is empty in the cells table: the depth description (THRESHOLDS 8) was not run")

    # ------------------------------------------------------------------ GSE327289
    s327 = (df["study"] == "GSE327289").to_numpy()
    if s327.any():
        d = df.loc[s327].reset_index(drop=True)
        c327 = {k: v.loc[s327].reset_index(drop=True) for k, v in cats.items()}
        present = [x for x in fio.present_labellings(d, c327, "GSE327289") if not fio.is_composite(x)]
        print("GSE327289 labellings present:", present, flush=True)
        donors = d["donor"].astype(str).astype("category")
        dcode, nd = donors.cat.codes.to_numpy().astype(np.int64), len(donors.cat.categories)
        strata = fio.strata_masks(d, "GSE327289")
        target, second = fio.TARGET["GSE327289"], fio.TARGET_SECONDARY["GSE327289"]
        fr_vals = d["fraction"].astype(str).to_numpy()
        for name in present:
            cc = c327[name].cat.codes.to_numpy().astype(np.int64)
            for den, dm in fio.denominator_masks(d, name, "GSE327289").items():
                for sname, sm in strata.items():
                    for fr in sorted(set(fr_vals)):
                        T = donor_table(dcode, nd, cc, dm & sm & (fr_vals == fr))
                        comp_rows += composition_rows(
                            T, {"study": "GSE327289", "labelling": name, "denominator": den, "stratum": sname,
                                "fraction": fr}, target, second)
                        if den == "all" and sname == "all":
                            for k in [c for c in fio.BROAD if c not in target]:
                                y = T[:, CAT_INDEX[k]]
                                det_rows.append({"study": "GSE327289", "labelling": name, "denominator": den,
                                                 "stratum": sname, "class": k, "n_called": int(y.sum()),
                                                 "k_donors": int((y > 0).sum()), "D_donors": int((T.sum(1) > 0).sum()),
                                                 "rule2_ge30": bool(y.sum() >= 30), "rule2_ge50": bool(y.sum() >= 50),
                                                 "call": "no floor (no unsorted control in this study); rules 1 and 4 not applied"})
        # agreement on the cells outside the target set
        b_list = [b for b in present if not fio.is_ct(b)]
        for A in present:
            ca = c327[A].cat.codes.to_numpy().astype(np.int64)
            off_idx = [CAT_INDEX[c] for c in fio.BROAD if c not in target]
            a_off = np.isin(ca, off_idx)
            for B in b_list:
                if B == A or fio.same_source(A, B):
                    continue
                cb = c327[B].cat.codes.to_numpy().astype(np.int64)
                denom = a_off & (cb != CAT_INDEX["not_in_object"])
                m_ = np.bincount(dcode[denom], minlength=nd)
                r_off = st.clustered_proportion(np.bincount(dcode[denom & np.isin(cb, off_idx)], minlength=nd), m_)
                r_same = st.clustered_proportion(np.bincount(dcode[denom & (cb == ca)], minlength=nd), m_)
                agree_rows.append({"study": "GSE327289", "stratum": "all", "A": A, "B": B,
                                   "A_blind": fio.LABELLINGS[A]["blind"], "B_blind": fio.LABELLINGS[B]["blind"],
                                   "n_A_offtarget": int(a_off.sum()),
                                   "n_not_labelled_by_B": int((a_off & (cb == CAT_INDEX["not_in_object"])).sum()),
                                   "n_compared": int(denom.sum()),
                                   "B_offtarget_n": r_off["n_events"], "B_offtarget_share": r_off["estimate"],
                                   "B_offtarget_kg_lo": r_off["kg_lo"], "B_offtarget_kg_hi": r_off["kg_hi"],
                                   "B_sameclass_n": r_same["n_events"], "B_sameclass_share": r_same["estimate"],
                                   "B_sameclass_kg_lo": r_same["kg_lo"], "B_sameclass_kg_hi": r_same["kg_hi"]})

    out = {"composition": comp_rows, "ratio": ratio_rows, "floor": floor_rows, "detection": det_rows,
           "rule4_pairs": r4_rows, "agreement": agree_rows, "consensus": cons_rows, "depth": depth_rows,
           "donor_offtarget": donor_rows, "dropped": drop_rows}
    for fname, rows in out.items():
        pd.DataFrame(rows).to_csv(os.path.join(a.outdir, f"{fname}.tsv"), sep="\t", index=False,
                                  float_format="%.6g")
    summary = {
        "script": os.path.abspath(__file__), "started_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t0)),
        "elapsed_s": round(time.time() - t0, 1),
        "inputs": {"cells": a.cells, "cells_md5": None if a.no_md5 else md5(a.cells),
                   "vocab": a.vocab, "vocab_md5": md5(a.vocab) if a.vocab and os.path.exists(a.vocab) else None,
                   "f2": f2info},
        "mito_scale": df.attrs.get("mito_scale"), "n_rows": int(len(df)), "vocab_classes": vocab,
        "class_tables": ("A13 " + a.a13) if a.a13 else "F1 provisional vocab_to_class.tsv",
        "a13_stats": fio.A13_STATS,
        "warnings": warnings, "versions": {"numpy": np.__version__, "pandas": pd.__version__,
                                           "python": sys.version.split()[0]},
    }
    with open(os.path.join(a.outdir, "summary.json"), "w") as fh:
        json.dump(summary, fh, indent=1, default=str)
    print(f"done in {time.time() - t0:.0f}s; {len(warnings)} warnings", flush=True)
    for w in warnings:
        print("WARNING:", w, flush=True)


if __name__ == "__main__":
    main()
