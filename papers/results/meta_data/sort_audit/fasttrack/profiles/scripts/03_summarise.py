"""F6 step 03: headline tables and the RBFOX3 ranking for F5, from the outputs of 02_profiles.py.

Outputs (in --tables):
  rbfox3_by_subtype.tsv      one row per neuronal subtype: ranking of depth-adjusted RBFOX3 in the
                             unsorted material only, per-study values and detection rates
  headline_matches.tsv       one row per neuronal subtype and primary comparison
  genes_differ_summary.tsv   flagged genes per comparison, cause and direction
"""
import argparse
import json
import os

import numpy as np
import pandas as pd
from scipy import stats

RANK_SOURCES = ["U263_frontal10x", "U243292", "U303823", "U284141"]
EXTRA = [("main", "U263_paired10x"), ("dropseq", "U263_pairedDS"), ("entorhinal", "U138852"), ("entorhinal", "U287652")]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tables", required=True)
    ap.add_argument("--config", required=True)
    ap.add_argument("--rbfox3-out", required=True)
    args = ap.parse_args()
    cfg = json.load(open(args.config))
    t = args.tables

    # ---------------- RBFOX3 ----------------
    L = pd.read_csv(f"{t}/main/rbfox3_by_subtype_long.tsv", sep="\t")
    extra = []
    for an, src in EXTRA:
        f = f"{t}/{an}/rbfox3_by_subtype_long.tsv"
        if os.path.exists(f):
            x = pd.read_csv(f, sep="\t")
            extra.append(x[x.source == src])
    allL = pd.concat([L] + extra).drop_duplicates(["source", "subtype"])
    dd = cfg["rbfox3_detect_depth"]
    R = allL[allL.source.isin(RANK_SOURCES)]
    piv = R.pivot(index="subtype", columns="study", values="log2cpm_centred")
    studies = [s for s in ["GSE263468", "GSE243292", "GSE303823", "GSE284141"] if s in piv.columns]
    out = pd.DataFrame(index=piv.index)
    out["broad"] = R.groupby("subtype").broad.first()
    out["score_median_centred_log2cpm"] = piv[studies].median(axis=1)
    out["n_studies"] = piv[studies].notna().sum(axis=1)
    out["score_min"] = piv[studies].min(axis=1)
    out["score_max"] = piv[studies].max(axis=1)
    out["rank"] = out.score_median_centred_log2cpm.rank(ascending=False)
    no263 = [s for s in studies if s != "GSE263468"]
    out["score_median_without_GSE263468"] = piv[no263].median(axis=1)
    out["rank_without_GSE263468"] = out.score_median_without_GSE263468.rank(ascending=False)
    for src, g in allL.groupby("source"):
        g = g.set_index("subtype")
        tag = src
        out[f"cpm_{tag}"] = g.cpm_pooled
        out[f"centred_log2cpm_{tag}"] = g.log2cpm_centred
        out[f"detect_raw_{tag}"] = g.detect_raw
        out[f"detect_at_{dd}_{tag}"] = g[f"detect_at_{dd}_counts"]
        out[f"n_cells_{tag}"] = g.n_cells
        out[f"n_donors_ge10_{tag}"] = g.n_donors_ge10
    exp = cfg["published_rbfox3_expectation"]
    out["published_expectation"] = [exp.get(s, "") for s in out.index]
    out = out.sort_values("rank")
    out.index.name = "subtype"
    out.to_csv(args.rbfox3_out, sep="\t", float_format="%.4g")
    # consistency of the ranking between studies
    cons = []
    for a in studies:
        for b in studies:
            if a < b:
                m = piv[[a, b]].dropna()
                if len(m) > 3:
                    rho = stats.spearmanr(m[a], m[b])[0]
                    cons.append({"study_a": a, "study_b": b, "n_subtypes": len(m), "spearman": rho})
    pd.DataFrame(cons).to_csv(f"{t}/rbfox3_rank_consistency.tsv", sep="\t", index=False)

    # ---------------- headline matches ----------------
    rows = []
    for an in ["main", "dropseq", "entorhinal", "main_500genes"]:
        f = f"{t}/{an}/matches.tsv"
        if os.path.exists(f):
            m = pd.read_csv(f, sep="\t")
            m["analysis"] = an
            rows.append(m)
    M = pd.concat(rows)
    M = M[M.broad.isin(["excitatory_neuron", "inhibitory_neuron"])]
    cols = ["analysis", "comparison", "tier", "group", "broad", "best_match", "mutual", "second_match", "gap_to_second",
            "rho_same", "ci_low", "ci_high", "loo_min", "loo_max", "n_donors_A", "n_donors_B", "floor_nearest_other",
            "normal_min", "normal_median", "normal_max", "normal_n_pairs", "ceiling", "ceiling_A", "ceiling_B",
            "position_floor_to_ceiling", "percentile_in_normal", "point_below_normal_range", "interval_below_normal_range",
            "verdict", "best_match_pearson", "rho_same_pearson", "rho_same_allgenes", "n_genes"]
    cols = [c for c in cols if c in M.columns]
    M[cols].to_csv(f"{t}/headline_matches.tsv", sep="\t", index=False, float_format="%.4g")

    # ---------------- genes that differ ----------------
    rows = []
    for an in ["main", "dropseq", "entorhinal"]:
        f = f"{t}/{an}/genes_differ.tsv"
        if os.path.exists(f) and os.path.getsize(f) > 1:
            g = pd.read_csv(f, sep="\t")
            g["analysis"] = an
            rows.append(g)
    if rows:
        G = pd.concat(rows)
        s = G.groupby(["analysis", "comparison", "primary_category", "direction"]).agg(
            n_gene_subtype_pairs=("symbol", "size"), n_genes=("symbol", "nunique")).reset_index()
        s.to_csv(f"{t}/genes_differ_summary.tsv", sep="\t", index=False)
        # genes flagged in many subtypes of one comparison
        r = G.groupby(["analysis", "comparison", "symbol", "primary_category", "categories", "direction"]).agg(
            n_subtypes=("group", "nunique"), median_log2fc=("log2fc_A_vs_B", "median"),
            subtypes=("group", lambda x: ",".join(sorted(set(x))))).reset_index()
        r = r.sort_values(["analysis", "comparison", "n_subtypes"], ascending=[True, True, False])
        r.to_csv(f"{t}/genes_differ_recurrent.tsv", sep="\t", index=False, float_format="%.3g")
    print("summarised")


if __name__ == "__main__":
    main()
