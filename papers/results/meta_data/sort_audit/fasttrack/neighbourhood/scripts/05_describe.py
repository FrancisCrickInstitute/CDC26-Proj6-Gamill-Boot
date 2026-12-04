"""F8 step 5 (post hoc, RULES.md addendum 2): what distinguishes the nuclei of the loss groups.

Inputs : --emb emb/ (cells.tsv.gz, genes_excluded.tsv), --milo milo/ (diagnostics.json, <analysis>/state.npz),
         --labels labels/ (<analysis>_nhoods_labelled.tsv.gz), --cells harvest/cells.tsv.gz (F1),
         --evidence evidence/evidence.tsv.gz (F7), --prep prepared h5ad (counts), --f5 positive/headline_paired_subclass.tsv
Outputs: --out/describe_groups.tsv   medians per group x fraction x set (group / reference)
         --out/describe_overall.tsv  medians per fraction for: loss groups, all depleted, all enriched, reference
         --out/describe_cells.tsv.gz per-cell metrics and region flags (analysis cells, E1 at the primary k)
"""
import argparse
import json

import h5py
import numpy as np
import pandas as pd
import scipy.sparse as sp

import f8_lib as L

GLIA = ["astrocyte", "oligodendrocyte", "oligodendrocyte_precursor", "microglia"]


def as_str(vals):
    s = pd.Series(np.asarray(vals, dtype=object))
    return s.where(s.notna(), "").map(lambda x: x.decode() if isinstance(x, bytes) else str(x)).values


def main():
    ap = argparse.ArgumentParser()
    for x in ["emb", "milo", "labels", "cells", "evidence", "prep", "f5", "out"]:
        ap.add_argument(f"--{x}", required=True)
    ap.add_argument("--analysis", default=None)
    a = ap.parse_args()
    from anndata.io import read_elem
    diag = json.load(open(f"{a.milo}/diagnostics.json"))
    name = a.analysis or f"E1_k{diag['k_primary']}"
    cells = pd.read_csv(f"{a.emb}/cells.tsv.gz", sep="\t", dtype=str, keep_default_na=False)
    f1 = pd.read_csv(a.cells, sep="\t", usecols=["cell_key", "n_genes", "n_counts", "pct_mito", "cus_mmc_subclass",
                                                  "cus_mmc_broad"], dtype=str, keep_default_na=False)
    ev_cols = ["cell_key", "doublet_score"] + [f"marker_frac__{c}" for c in GLIA + ["excitatory_neuron",
                                                                                   "inhibitory_neuron"]]
    ev = pd.read_csv(a.evidence, sep="\t", usecols=ev_cols, dtype=str, keep_default_na=False)
    df = cells.merge(f1, on="cell_key", how="left").merge(ev, on="cell_key", how="left")
    assert len(df) == len(cells)
    for c in ["n_genes", "n_counts", "pct_mito", "doublet_score"] + [x for x in ev_cols if x.startswith("marker")]:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df["glial_marker_frac"] = df[[f"marker_frac__{c}" for c in GLIA]].sum(1, min_count=1)
    df["other_neuronal_marker_frac"] = np.where(df["cus_mmc_broad"] == "excitatory_neuron",
                                                df["marker_frac__inhibitory_neuron"],
                                                df["marker_frac__excitatory_neuron"])

    # counts: off-target gene share and RBFOX3
    ex = pd.read_csv(f"{a.emb}/genes_excluded.tsv", sep="\t", dtype=str, keep_default_na=False)
    off_ids = set(ex.loc[ex["reason"] == "off-target class marker", "gene_id"])
    with h5py.File(a.prep, "r") as f:
        obs_names = as_str(read_elem(f["obs"][f["obs"].attrs["_index"]]))
        var_ids = as_str(read_elem(f["var"][f["var"].attrs["_index"]]))
        symbols = as_str(read_elem(f["var"]["symbol"]))
        g = f["X"]
        shape = tuple(int(x) for x in g.attrs["shape"])
        X = sp.csr_matrix((g["data"][:], g["indices"][:], g["indptr"][:].astype(np.int64)), shape=shape)
    pos = pd.Series(np.arange(len(obs_names)), index=obs_names)
    rows = pos.loc[cells["cell_key"].str.replace(":", "_", n=1, regex=False)].values
    Xa = X[rows]
    del X
    tot = np.asarray(Xa.sum(1)).ravel()
    off = np.isin(var_ids, list(off_ids))
    df["offtarget_gene_share"] = np.asarray(Xa[:, np.where(off)[0]].sum(1)).ravel() / tot
    rb = np.where(symbols == "RBFOX3")[0]
    df["RBFOX3_cp10k"] = np.asarray(Xa[:, rb].sum(1)).ravel() / tot * 1e4
    df["RBFOX3_detected"] = np.asarray(Xa[:, rb].sum(1)).ravel() > 0

    # regions in the chosen analysis
    z = np.load(f"{a.milo}/{name}/state.npz")
    M = sp.csr_matrix((np.ones(len(z["M_indices"]), dtype=np.int8), z["M_indices"], z["M_indptr"]),
                      shape=tuple(z["M_shape"]))
    tab = pd.read_csv(f"{a.labels}/{name}_nhoods_labelled.tsv.gz", sep="\t")
    f5 = pd.read_csv(a.f5, sep="\t")
    f5 = f5[(f5["source"] == "cus") & (f5["qc"] == "g300") & (f5["stratum"] == "10x")]
    captured = set(f5.loc[f5["verdict"] == "captured", "label"])
    testable = z["testable"].astype(bool)
    dep, enr = z["depleted"].astype(bool), z["enriched"].astype(bool)
    cover = lambda mask: (np.asarray(M[np.where(mask)[0]].sum(0)).ravel() > 0) if mask.any() else np.zeros(M.shape[1], bool)
    df["in_depleted"] = cover(dep)
    df["in_enriched"] = cover(enr)
    df["reference"] = ~df["in_depleted"] & ~df["in_enriched"]
    cand = testable & dep & (z["est"] < -1) & tab["cus_dominant"].isin(captured).values
    ids, comp = L.groups_of(M, cand)
    df["loss_group"] = -1
    for gi in np.unique(comp):
        cm = cover(np.isin(np.arange(M.shape[0]), ids[comp == gi]))
        df.loc[cm & (df["loss_group"] == -1), "loss_group"] = gi
    df["in_loss_group"] = df["loss_group"] >= 0
    df["cellavg_log2_rc"] = z["cellavg"]

    metrics = ["n_genes", "n_counts", "pct_mito", "doublet_score", "glial_marker_frac", "offtarget_gene_share",
               "other_neuronal_marker_frac", "RBFOX3_cp10k", "RBFOX3_detected"]
    rows_out = []
    for gi in sorted(df.loc[df["in_loss_group"], "loss_group"].unique()):
        gmask = df["loss_group"] == gi
        subs = set(df.loc[gmask, "cus_mmc_subclass"].value_counts().index[:2])
        for fr in ["neun_sorted", "unsorted"]:
            for setname, m in [("group", gmask), ("reference", df["reference"] & df["cus_mmc_subclass"].isin(subs))]:
                x = df[m & (df["fraction"] == fr)]
                r = dict(group=int(gi), subclasses=";".join(sorted(subs)), fraction=fr, set=setname, n=len(x))
                r.update({k: float(x[k].median()) if k != "RBFOX3_detected" else float(x[k].mean()) for k in metrics})
                rows_out.append(r)
    pd.DataFrame(rows_out).to_csv(f"{a.out}/describe_groups.tsv", sep="\t", index=False)
    ov = []
    for setname, m in [("loss groups", df["in_loss_group"]), ("any depleted", df["in_depleted"]),
                       ("any enriched", df["in_enriched"]), ("reference (no DA)", df["reference"])]:
        for fr in ["neun_sorted", "unsorted"]:
            x = df[m & (df["fraction"] == fr)]
            r = dict(set=setname, fraction=fr, n=len(x))
            r.update({k: float(x[k].median()) if k != "RBFOX3_detected" else float(x[k].mean()) for k in metrics})
            ov.append(r)
    pd.DataFrame(ov).to_csv(f"{a.out}/describe_overall.tsv", sep="\t", index=False)
    # Spearman over cells of each fraction: per-cell relative capture against each metric
    from scipy import stats
    cor = []
    for fr in ["neun_sorted", "unsorted"]:
        x = df[(df["fraction"] == fr) & df["cellavg_log2_rc"].notna()]
        for k in metrics[:-1]:
            ok = x[k].notna()
            cor.append(dict(fraction=fr, metric=k, n=int(ok.sum()),
                            spearman_with_cell_rc=float(stats.spearmanr(x.loc[ok, k], x.loc[ok, "cellavg_log2_rc"]).statistic)))
    pd.DataFrame(cor).to_csv(f"{a.out}/describe_correlations.tsv", sep="\t", index=False)
    keep = ["cell_key", "unit", "fraction", "cus_mmc_subclass", "loss_group", "in_depleted", "in_enriched",
            "cellavg_log2_rc"] + metrics
    df[keep].to_csv(f"{a.out}/describe_cells.tsv.gz", sep="\t", index=False)
    print(pd.DataFrame(ov).round(4).to_string())
    print(pd.DataFrame(cor).round(3).to_string())


if __name__ == "__main__":
    main()
