#!/usr/bin/env python
"""Step 5: Leiden clustering on the shared kNN graph across a resolution ladder, clustree and
stability, exploratory Wilcoxon markers at the working resolution, per-cluster QC, outlier and
doublet-cluster flags, optional explicit merge map -> obs['cluster'].
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import scanpy as sc

sys.path.insert(0, str(Path(__file__).resolve().parent))
import scrna_lib as L  # noqa: E402


def clustree_figure(adata, keys: list[str], path: Path) -> bool:
    try:
        from pyclustree import clustree

        fig = clustree(adata, keys, show_fraction=True, edge_weight_threshold=0.05)
        fig.set_size_inches(max(8, 0.35 * adata.obs[keys[-1]].nunique()), 1.6 * len(keys) + 2)
        L.savefig(fig, path)
        return True
    except Exception as exc:  # noqa: BLE001
        L.log.warning("pyclustree unavailable or failed (%s); transition tables are still written", exc)
        return False


def markers(adata, key: str, cfg: dict, figs: Path, tabs: Path) -> pd.DataFrame:
    m = cfg["cluster"]["markers"]
    rk = f"markers_{key}"
    sc.tl.rank_genes_groups(adata, groupby=key, method="wilcoxon", layer="lognorm", use_raw=False, pts=True,
                            n_genes=int(m["n_genes"]), key_added=rk)
    sc.tl.filter_rank_genes_groups(adata, key=rk, key_added=f"{rk}_filtered",
                                   min_in_group_fraction=m["min_in_group_fraction"],
                                   max_out_group_fraction=m["max_out_group_fraction"],
                                   min_fold_change=m["min_fold_change"])
    df = sc.get.rank_genes_groups_df(adata, group=None, key=rk)
    df.to_csv(tabs / f"markers_{key}.csv", index=False)
    flt = pd.DataFrame(adata.uns[f"{rk}_filtered"]["names"])
    flt = flt.melt(var_name="cluster", value_name="gene", ignore_index=False).rename_axis("rank").reset_index()
    flt = flt[flt["gene"].notna() & (flt["gene"].astype(str) != "nan")]
    flt.sort_values(["cluster", "rank"]).to_csv(tabs / f"markers_{key}_filtered.csv", index=False)
    del adata.uns[f"{rk}_filtered"]  # NaN-containing record arrays are not h5ad-serialisable
    try:
        dp = sc.pl.rank_genes_groups_dotplot(adata, key=rk, n_genes=4, groupby=key, show=False, return_fig=True)
        dp.savefig(str(figs / f"markers_dotplot_{key}.png"), bbox_inches="tight")
    except Exception as exc:  # noqa: BLE001
        L.log.warning("marker dotplot skipped: %s", exc)
    return df


def cluster_qc(adata, key: str, cfg: dict) -> pd.DataFrame:
    obs = adata.obs
    g = obs.groupby(key, observed=True)
    out = pd.DataFrame({"n_cells": g.size()})
    out["fraction"] = out["n_cells"] / adata.n_obs
    for c in ["n_genes_by_counts", "total_counts", "pct_counts_mt", "doublet_score"]:
        if c in obs.columns:
            out[f"mean_{c}"] = g[c].mean()
    if "predicted_doublet" in obs.columns:
        out["frac_predicted_doublet"] = g["predicted_doublet"].mean()
    sk = cfg["sample_key"]
    ct = pd.crosstab(obs[key], obs[sk])
    out["n_samples_present"] = (ct > 0).sum(1)
    out["max_sample_fraction"] = ct.div(ct.sum(1), axis=0).max(1)
    if "mean_doublet_score" in out.columns:
        z = (out["mean_doublet_score"] - out["mean_doublet_score"].mean()) / (out["mean_doublet_score"].std() + 1e-9)
        out["doublet_cluster_flag"] = z > 2
    out["outlier_flag"] = out["fraction"] < cfg["cluster"]["outlier_fraction"]
    return out


def main() -> None:
    args = L.base_parser("05_cluster", __doc__).parse_args()
    L.setup_logging(args.log_level)
    cfg = L.load_config(args.config)
    figs, tabs = L.outdirs(cfg, "05_cluster")
    adata = L.read_h5ad(args.input or L.checkpoint_path(cfg, "04_graph.h5ad"))
    cc = cfg["cluster"]

    keys = L.leiden_ladder(adata, cc["resolutions"], cfg["seed"])
    wkey = L.res_key(cc["working_resolution"])
    if wkey not in keys:
        keys += L.leiden_ladder(adata, [cc["working_resolution"]], cfg["seed"])
        keys = sorted(keys, key=lambda k: float(k.replace("leiden_r", "")))

    sizes = pd.DataFrame({k: adata.obs[k].value_counts().sort_index() for k in keys}).fillna(0).astype(int)
    sizes.to_csv(tabs / "cluster_sizes.csv")
    stab = L.cluster_stability(adata.obs, keys)
    stab.to_csv(tabs / "stability.csv", index=False)
    for a, b in zip(keys[:-1], keys[1:]):
        L.transition_table(adata.obs, a, b).round(3).to_csv(tabs / f"transitions_{a}_to_{b}.csv")
    tree_ok = clustree_figure(adata, keys, figs / "clustree.png")

    mk = markers(adata, wkey, cfg, figs, tabs)
    try:
        rep, n_pcs = adata.uns["graph"]["use_rep"], adata.uns["graph"].get("n_pcs")
        n_pcs = int(n_pcs) if rep == "X_pca" and str(n_pcs).isdigit() else None
        sc.tl.dendrogram(adata, groupby=wkey, use_rep=rep, n_pcs=n_pcs)
        ax = sc.pl.dendrogram(adata, groupby=wkey, show=False)
        L.savefig(ax.figure, figs / f"dendrogram_{wkey}.png")
    except Exception as exc:  # noqa: BLE001
        L.log.warning("dendrogram skipped: %s", exc)

    merge = {str(new): [str(c) for c in olds] for new, olds in (cc.get("merge") or {}).items()}
    lookup = {c: new for new, olds in merge.items() for c in olds}
    adata.obs["cluster"] = adata.obs[wkey].astype(str).map(lambda c: lookup.get(c, c)).astype("category")
    adata.uns["cluster"] = {"working_key": wkey, "merge": merge}
    cq = cluster_qc(adata, "cluster", cfg)
    if not merge:
        cq = cq.join(stab[stab["resolution_key"] == wkey].set_index("cluster")["stability"], how="left")
    cq.to_csv(tabs / "cluster_qc.csv")
    adata.obs["cluster_outlier"] = adata.obs["cluster"].astype(str).map(cq["outlier_flag"].to_dict()).astype(bool)
    if "doublet_cluster_flag" in cq.columns:
        adata.obs["cluster_doublet_flag"] = adata.obs["cluster"].astype(str).map(
            cq["doublet_cluster_flag"].to_dict()).astype(bool)
    for flag in ("outlier_flag", "doublet_cluster_flag"):
        if flag in cq.columns and cq[flag].any():
            L.log.warning("%s clusters: %s (review before dropping)", flag, list(cq.index[cq[flag]]))

    for basis in ("phate", "umap"):
        L.embedding_figure(adata, basis, keys + ["cluster"], figs / f"{basis}_leiden_ladder.png", ncols=4)
        L.embedding_figure(adata, basis, ["cluster"], figs / f"{basis}_cluster.png", ncols=1)

    summary = {"resolution_keys": keys, "working_key": wkey, "n_clusters_working": int(adata.obs[wkey].nunique()),
               "n_clusters_final": int(adata.obs["cluster"].nunique()), "merge": merge, "clustree_figure": tree_ok,
               "outlier_clusters": [str(i) for i in cq.index[cq["outlier_flag"]]],
               "doublet_flag_clusters": [str(i) for i in cq.index[cq["doublet_cluster_flag"]]]
               if "doublet_cluster_flag" in cq.columns else [],
               "n_marker_rows": int(len(mk))}
    L.record_step(adata, "05_cluster", cc, {"summary": summary})
    L.write_summary(tabs, summary)
    L.write_h5ad(adata, args.output or L.checkpoint_path(cfg, "05_clustered.h5ad"))


if __name__ == "__main__":
    main()
