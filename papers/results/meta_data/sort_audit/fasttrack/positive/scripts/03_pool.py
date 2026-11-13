"""F5 step 3: GSE263468's NeuN-sorted neurons against the neurons of the unsorted studies (spec 7.6).

Input : --counts  long count table from 01_counts.py (custom team's labels; every study)
        --qc      g300 | g500 | g300_p50
        --paired-dir  output folder of 02_paired.py for the same labels and QC (for the known-answer test)
Output: --outdir
  pool_studies_<design>_<level>.tsv       donors kept per study
  pool_display_<design>_<level>.tsv       per study and subtype: mean centred log-ratio share (log2), donor t interval
  pool_deviation_<design>_<level>.tsv     per subtype: the sorted fraction's deviation from the unsorted studies,
                                          its own unsorted fraction's deviation (study effect), every placebo,
                                          ranks, smallest attainable p, wording
  pool_whole_<design>_<level>.tsv         whole composition: Aitchison distance and abundance-weighted Jaccard
  pool_presence_<design>_<level>.tsv      subtype lists after rarefaction: coverage and Jaccard between studies
  known_answer_<design>_<level>.tsv       cross-study deviation against the paired relative capture
  pool_summary.json
Designs: frontal_10x (primary: matched on region group and chemistry family), frontal_10x_lowpath
(low-pathology donors only), any_region_10x (unmatched for region, flagged).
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
MIN_DONOR = 200
MIN_MEDIAN = 5
PC = 0.5
MARGIN = 1.0  # |log2| beyond twofold
RAREFY_N, DRAWS, SEED = 1000, 100, 20261113
SKIP = {"unlabelled", ""}
DESIGNS = {
    "frontal_10x": dict(region_group="frontal", fam="10x", path=None),
    "frontal_10x_lowpath": dict(region_group="frontal", fam="10x", path="low"),
    "any_region_10x": dict(region_group=None, fam="10x", path=None),
}


def donor_table(c, level, design):
    x = c[(c["level"] == level) & (c["chemistry_family"] == design["fam"]) & ~c["label"].isin(SKIP)]
    tot = c[(c["level"] == "class") & (c["chemistry_family"] == design["fam"])]
    if design["region_group"]:
        x = x[x["region_group"] == design["region_group"]]
        tot = tot[tot["region_group"] == design["region_group"]]
    if design["path"]:
        x = x[x["pathology_group"] == design["path"]]
        tot = tot[tot["pathology_group"] == design["path"]]
    x = x.copy()
    x["unit"] = np.where(x["study"] == STUDY, x["study"] + "|" + x["fraction"], x["study"])
    tot = tot.copy()
    tot["unit"] = np.where(tot["study"] == STUDY, tot["study"] + "|" + tot["fraction"], tot["study"])
    x = x[(x["study"] == STUDY) | (x["fraction"] == "unsorted")]
    tot = tot[(tot["study"] == STUDY) | (tot["fraction"] == "unsorted")]
    w = x.pivot_table(index=["unit", "donor"], columns="label", values="n", aggfunc="sum", fill_value=0)
    t = tot.groupby(["unit", "donor"])["n"].sum()
    w = w[t.reindex(w.index).fillna(0) >= MIN_DONOR]
    regions = x.groupby("unit")["region_group"].agg(lambda s: ",".join(sorted(set(s))))
    return w.astype(float), t, regions


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--counts", required=True)
    ap.add_argument("--qc", default="g300")
    ap.add_argument("--paired-dir", required=True)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--levels", default="subclass,class,supertype")
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    c = pd.read_csv(a.counts, sep="\t", keep_default_na=False,
                    dtype={"label": str, "library": str, "donor": str, "region": str, "chemistry": str})
    c = c[c["qc"] == a.qc].copy()
    c["n"] = pd.to_numeric(c["n"])
    summary = {}
    for level in a.levels.split(","):
        for dname, design in DESIGNS.items():
            key = f"{dname}_{level}"
            w, tot, regions = donor_table(c, level, design)
            units = sorted(w.index.get_level_values(0).unique())
            treated, own = f"{STUDY}|neun_sorted", f"{STUDY}|unsorted"
            controls = [u for u in units if not u.startswith(STUDY)]
            # a study enters only with at least 3 donors
            ndon = w.groupby(level=0).size()
            controls = [u for u in controls if ndon.get(u, 0) >= 3]
            info = {"controls": controls, "K": len(controls),
                    "donors": {u: int(ndon.get(u, 0)) for u in units},
                    "regions": regions.to_dict()}
            if treated not in units or ndon.get(treated, 0) < 3 or len(controls) < 2:
                info["note"] = "not enough studies or donors"
                summary[key] = info
                continue
            labels = list(w.columns)
            # subtype set: median donor count >= 5 in at least half of the control studies
            ok = np.zeros(len(labels), int)
            for u in controls:
                ok += (np.median(w.loc[u].values, axis=0) >= MIN_MEDIAN).astype(int)
            keep = [l for l, k in zip(labels, ok) if k >= math.ceil(len(controls) / 2)]
            info["subtypes"] = len(keep)
            info["subtypes_left_out"] = [l for l in labels if l not in keep]
            res = {}
            for u in units:
                if ndon.get(u, 0) >= 2:
                    res[u] = L.study_clr(w.loc[u][keep].values, PC)
            pd.DataFrame([{"study_unit": u, "donors": int(ndon.get(u, 0)), "region_groups": regions.get(u, ""),
                           "role": "treated" if u == treated else ("own_unsorted" if u == own else
                                                                    ("control" if u in controls else "other"))}
                          for u in units]).to_csv(os.path.join(a.outdir, f"pool_studies_{key}.tsv"), sep="\t",
                                                  index=False)
            disp = []
            for u, r in res.items():
                disp.append(pd.DataFrame({"study_unit": u, "label": keep, "n_donors": r["n"], "mean_clr_log2": r["mean"],
                                          "lo": r["lo"], "hi": r["hi"], "mean_share": r["share"]}))
            pd.concat(disp).to_csv(os.path.join(a.outdir, f"pool_display_{key}.tsv"), sep="\t", index=False)

            ctrl = [res[u] for u in controls]
            dev_t, se_t, centre, wts = L.deviation(res[treated], ctrl)
            dev_o = L.deviation(res[own], ctrl)[0] if own in res else np.full(len(keep), np.nan)
            plac = {}
            for u in controls:
                others = [res[v] for v in controls if v != u]
                plac[u] = L.deviation(res[u], others)[0]
            P = np.vstack([plac[u] for u in controls])
            K = len(controls)
            out = pd.DataFrame({"label": keep, "dev_sorted": dev_t, "dev_sorted_se": se_t,
                                "dev_sorted_lo": dev_t - stats.t.ppf(0.975, res[treated]["n"] - 1) * se_t,
                                "dev_sorted_hi": dev_t + stats.t.ppf(0.975, res[treated]["n"] - 1) * se_t,
                                "dev_own_unsorted": dev_o, "weight": wts})
            for u in controls:
                out[f"placebo_{u}"] = plac[u]
            out["placebo_min"], out["placebo_max"] = P.min(0), P.max(0)
            out["rank_abs"] = 1 + (np.abs(P) >= np.abs(dev_t)[None, :]).sum(0)
            out["p_rank_abs"] = out["rank_abs"] / (K + 1)
            out["rank_low"] = 1 + (P <= dev_t[None, :]).sum(0)
            out["p_rank_low"] = out["rank_low"] / (K + 1)
            out["smallest_attainable_p"] = 1 / (K + 1)
            outside = (dev_t < P.min(0)) | (dev_t > P.max(0))
            beyond = np.abs(dev_t) > MARGIN
            out["wording"] = np.where(outside & beyond,
                                      np.where(dev_t < 0, "lower: outside the range of the unsorted studies and beyond the margin",
                                               "higher: outside the range of the unsorted studies and beyond the margin"),
                                      np.where(outside, "outside the range, within the margin", "within the range"))
            out["own_unsorted_outside_placebo_range"] = (dev_o < P.min(0)) | (dev_o > P.max(0))
            # prediction interval only with K >= 4, coverage unverified
            if K >= 4:
                means = np.vstack([r["mean"] for r in ctrl])
                ses = np.vstack([r["se"] for r in ctrl])
                mu = means.mean(0)
                tau2 = np.maximum(0, means.var(0, ddof=1) - (ses ** 2).mean(0))
                se_mu2 = (tau2 + (ses ** 2).mean(0)) / K
                half = stats.t.ppf(0.975, K - 2) * np.sqrt(tau2 + se_mu2 + res[treated]["se"] ** 2)
                ref = L.wmedian(res[treated]["mean"] - mu, wts)
                out["pi_lo"], out["pi_hi"] = -half, half
                out["outside_pi_coverage_unverified"] = np.abs(res[treated]["mean"] - mu - ref) > half
            out.to_csv(os.path.join(a.outdir, f"pool_deviation_{key}.tsv"), sep="\t", index=False)

            # whole composition
            whole = []
            centre_share = np.mean([r["share"] for r in ctrl], axis=0)
            for name, r, cen, cs in [("sorted", res[treated], centre, centre_share)] + \
                    ([("own_unsorted", res[own], centre, centre_share)] if own in res else []) + \
                    [(f"placebo_{u}", res[u], np.mean([res[v]["mean"] for v in controls if v != u], axis=0),
                      np.mean([res[v]["share"] for v in controls if v != u], axis=0)) for u in controls]:
                whole.append({"contrast": name, "aitchison": L.aitchison(r["mean"], cen),
                              "weighted_jaccard": L.ruzicka(r["share"], cs)})
            whole = pd.DataFrame(whole)
            pl = whole[whole["contrast"].str.startswith("placebo_")]
            srt = whole[whole["contrast"] == "sorted"].iloc[0]
            whole["rank_among_placebos"] = [1 + int((pl["aitchison"] >= v).sum()) for v in whole["aitchison"]]
            whole.to_csv(os.path.join(a.outdir, f"pool_whole_{key}.tsv"), sep="\t", index=False)
            info["whole"] = {"sorted_aitchison": float(srt["aitchison"]),
                             "placebo_aitchison": pl["aitchison"].round(3).tolist(),
                             "sorted_weighted_jaccard": float(srt["weighted_jaccard"]),
                             "placebo_weighted_jaccard": pl["weighted_jaccard"].round(3).tolist()}

            # presence by study (all labels, rarefied)
            rng = np.random.default_rng(SEED)
            pres = {}
            for u in units:
                if ndon.get(u, 0) >= 3:
                    kk, th = L.rarefy(w.loc[u].values, RAREFY_N, DRAWS, rng)
                    if kk.size >= 3:
                        pres[u] = L.present(th, 10, 3)
            prow = []
            for x in pres:
                for y in pres:
                    if x == y:
                        continue
                    cov, jac = L.overlap_stats(pres[x], pres[y])  # coverage of y's list by x
                    prow.append({"study_unit": x, "reference_unit": y, "coverage_of_reference": np.nanmean(cov),
                                 "jaccard": np.nanmean(jac), "n_present": pres[x].sum(1).mean(),
                                 "n_present_reference": pres[y].sum(1).mean()})
            if prow:
                pd.DataFrame(prow).to_csv(os.path.join(a.outdir, f"pool_presence_{key}.tsv"), sep="\t", index=False)

            # known-answer test: against the paired relative capture (all 10x units, and frontal 10x units)
            info["known_answer"] = {}
            for pstrat in ("10x", "10x_frontal"):
                pfile = os.path.join(a.paired_dir, f"paired_{level}_{pstrat}.tsv")
                if not os.path.exists(pfile):
                    continue
                pr = pd.read_csv(pfile, sep="\t", keep_default_na=False)
                pr = pr[pr["verdict"] != "not assessable"].copy()
                for col in ("log2_rc", "t_lo", "t_hi"):
                    pr[col] = pd.to_numeric(pr[col])
                m = out.merge(pr[["label", "log2_rc", "t_lo", "t_hi", "verdict"]], on="label")
                if own in res:
                    unp = res[treated]["mean"] - res[own]["mean"]
                    unp = unp - L.wmedian(unp, res[own]["share"])
                    m = m.merge(pd.DataFrame({"label": keep, "unpaired_within_study": unp}), on="label")
                m["paired_depleted"] = m["verdict"] == "depleted"
                m["pool_lower_beyond_margin"] = m["wording"].str.startswith("lower")
                m.to_csv(os.path.join(a.outdir, f"known_answer_{key}_vs_paired_{pstrat}.tsv"), sep="\t", index=False)
                if len(m) >= 3:
                    info["known_answer"][pstrat] = {
                        "n_subtypes": int(len(m)),
                        "pearson": float(np.corrcoef(m["dev_sorted"], m["log2_rc"])[0, 1]),
                        "spearman": float(stats.spearmanr(m["dev_sorted"], m["log2_rc"]).statistic),
                        "median_abs_diff": float(np.median(np.abs(m["dev_sorted"] - m["log2_rc"]))),
                        "paired_depleted": m.loc[m["paired_depleted"], "label"].tolist(),
                        "pool_lower_beyond_margin": m.loc[m["pool_lower_beyond_margin"], "label"].tolist(),
                        "median_abs_gate_effect_paired": float(np.median(np.abs(m["log2_rc"]))),
                        "median_abs_study_effect_own_unsorted": float(np.nanmedian(np.abs(m["dev_own_unsorted"]))),
                        "median_abs_placebo": float(np.median(np.abs(P))),
                    }
                    if "unpaired_within_study" in m:
                        info["known_answer"][pstrat]["pearson_unpaired_vs_paired"] = float(
                            np.corrcoef(m["unpaired_within_study"], m["log2_rc"])[0, 1])
            info["wording_counts"] = out["wording"].value_counts().to_dict()
            summary[key] = info
            print(key, json.dumps(info, default=str)[:2000], flush=True)
    with open(os.path.join(a.outdir, "pool_summary.json"), "w") as f:
        json.dump(summary, f, indent=1, default=str)
    print("done")


if __name__ == "__main__":
    main()
