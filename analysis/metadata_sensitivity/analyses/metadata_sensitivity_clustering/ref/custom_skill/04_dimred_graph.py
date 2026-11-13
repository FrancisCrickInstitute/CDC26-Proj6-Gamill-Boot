#!/usr/bin/env python
"""Step 4: PCA (50-100 PCs) on the scaled HVG matrix, technical-artefact diagnostics, ONE kNN
graph on the chosen representation, PHATE computed from that graph (UMAP optional cross-check).

python 04_dimred_graph.py --config config.yaml [--use-rep X_pca_harmony] [--skip-pca]
"""
from __future__ import annotations

import sys
from pathlib import Path

import anndata as ad
import numpy as np
import pandas as pd
import scanpy as sc

sys.path.insert(0, str(Path(__file__).resolve().parent))
import scrna_lib as L  # noqa: E402

QC_COVARIATES = ["log1p_total_counts", "log1p_n_genes_by_counts", "pct_counts_mt", "pct_counts_ribo",
                 "pct_counts_hb", "pct_counts_in_top_20_genes", "S_score", "G2M_score", "doublet_score"]


def run_pca(adata, cfg: dict) -> None:
    genes = list(adata.uns["hvg_scaled_genes"])
    X = np.asarray(adata.obsm["X_hvg_scaled"], dtype=np.float32)
    tmp = ad.AnnData(X=X, obs=adata.obs[[]].copy(), var=pd.DataFrame(index=genes))
    n_comps = int(min(cfg["pca"]["n_comps"], min(tmp.shape) - 1))
    sc.pp.pca(tmp, n_comps=n_comps, svd_solver="arpack", random_state=cfg["seed"])
    adata.obsm["X_pca"] = tmp.obsm["X_pca"].astype(np.float32)
    adata.uns["pca"] = {"variance_ratio": tmp.uns["pca"]["variance_ratio"], "variance": tmp.uns["pca"]["variance"],
                        "params": {"n_comps": n_comps, "svd_solver": "arpack"}}
    PCs = np.zeros((adata.n_vars, n_comps), dtype=np.float32)
    PCs[adata.var_names.get_indexer(genes)] = tmp.varm["PCs"]
    adata.varm["PCs"] = PCs
    L.log.info("PCA: %d components, %.1f%% variance", n_comps, 100 * tmp.uns["pca"]["variance_ratio"].sum())


def pca_diagnostics(adata, cfg: dict, figs: Path, tabs: Path) -> dict:
    import matplotlib.pyplot as plt
    import seaborn as sns

    vr = np.asarray(adata.uns["pca"]["variance_ratio"])
    elbow = L.elbow_index(vr)
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.5))
    ax[0].plot(np.arange(1, len(vr) + 1), vr, ".-")
    ax[0].axvline(elbow, color="tab:red", ls="--", lw=1, label=f"elbow ~ PC{elbow}")
    ax[0].set_xlabel("PC")
    ax[0].set_ylabel("variance ratio")
    ax[0].set_yscale("log")
    ax[0].legend()
    ax[1].plot(np.arange(1, len(vr) + 1), np.cumsum(vr), ".-")
    ax[1].set_xlabel("PC")
    ax[1].set_ylabel("cumulative variance ratio")
    L.savefig(fig, figs / "pca_variance.png")

    X = np.asarray(adata.obsm["X_pca"])
    n_show = min(30, X.shape[1])
    cov_cols = [c for c in QC_COVARIATES if c in adata.obs.columns]
    cov = adata.obs[cov_cols].apply(pd.to_numeric, errors="coerce").fillna(0.0)
    rho = L.spearman_matrix(X[:, :n_show], cov)
    rho.to_csv(tabs / "pca_covariate_spearman.csv")
    fig, ax = plt.subplots(figsize=(0.45 * len(cov_cols) + 3, 0.28 * n_show + 1.5))
    sns.heatmap(rho, cmap="RdBu_r", vmin=-1, vmax=1, ax=ax, cbar_kws={"label": "Spearman rho"})
    L.savefig(fig, figs / "pca_covariate_corr.png")

    r2 = {}
    for key in {cfg["sample_key"], cfg.get("batch_key"), cfg.get("condition_key")}:
        if key and key in adata.obs.columns and adata.obs[key].nunique() > 1:
            r2[key] = L.anova_r2(X[:, :n_show], adata.obs[key])
    if r2:
        r2df = pd.DataFrame(r2)
        r2df.to_csv(tabs / "pca_batch_r2.csv")
        fig, ax = plt.subplots(figsize=(8, 3))
        r2df.plot(kind="bar", ax=ax, width=0.8)
        ax.set_ylabel("R2 explained by grouping")
        ax.set_ylim(0, 1)
        L.savefig(fig, figs / "pca_batch_r2.png")

    PCs = np.asarray(adata.varm["PCs"])
    rows = []
    for i in range(min(20, PCs.shape[1])):
        order = np.argsort(PCs[:, i])
        for sign, idx in (("+", order[::-1][:15]), ("-", order[:15])):
            for g in adata.var_names[idx]:
                rows.append({"PC": i + 1, "sign": sign, "gene": g, "loading": float(PCs[adata.var_names.get_loc(g), i]),
                             "flags": L.gene_family_flag(g, adata.var)})
    load = pd.DataFrame(rows)
    load.to_csv(tabs / "pca_loadings.csv", index=False)

    flagged_pcs = sorted(set(load.loc[load["flags"] != "", "PC"].value_counts().loc[lambda s: s >= 5].index))
    high_rho = [(c, f"PC{i+1}", float(rho.iloc[i][c])) for c in cov_cols for i in range(min(5, n_show))
                if abs(rho.iloc[i][c]) > 0.5]
    for c, pc, r in high_rho:
        L.log.warning("%s correlates with %s (rho=%.2f): check for a technical axis", pc, c, r)
    for pc in flagged_pcs:
        L.log.warning("PC%d loadings dominated by flagged gene families (mt/ribo/hb/sex/stress)", pc)
    return {"elbow_pc": elbow, "variance_ratio_sum": float(vr.sum()), "high_rho_first5": high_rho,
            "flagged_pcs": [int(p) for p in flagged_pcs],
            "batch_r2_first5": {k: v.iloc[:5].round(3).to_dict() for k, v in r2.items()}}


def main() -> None:
    ap = L.base_parser("04_dimred_graph", __doc__)
    ap.add_argument("--use-rep", default=None, help="override graph.use_rep (X_pca | X_pca_harmony | X_scVI)")
    ap.add_argument("--skip-pca", action="store_true", help="reuse an existing obsm['X_pca']")
    args = ap.parse_args()
    L.setup_logging(args.log_level)
    cfg = L.load_config(args.config)
    if args.use_rep:
        cfg["graph"]["use_rep"] = args.use_rep
    figs, tabs = L.outdirs(cfg, "04_dimred")
    default_in = "06_integrated.h5ad" if cfg["graph"]["use_rep"] != "X_pca" else "03_norm.h5ad"
    adata = L.read_h5ad(args.input or L.checkpoint_path(cfg, default_in))

    if not (args.skip_pca and "X_pca" in adata.obsm):
        run_pca(adata, cfg)
    diag = pca_diagnostics(adata, cfg, figs, tabs)

    g = cfg["graph"]
    rep = g["use_rep"]
    if rep not in adata.obsm:
        raise KeyError(f"representation {rep!r} not in obsm; run 06_integrate.py first or use X_pca")
    n_pcs = int(g["n_pcs"]) if rep == "X_pca" and g.get("n_pcs") else None
    sc.pp.neighbors(adata, n_neighbors=int(g["n_neighbors"]), n_pcs=n_pcs, use_rep=rep, metric=g["metric"],
                    random_state=cfg["seed"])
    adata.uns["graph"] = {"use_rep": rep, "n_pcs": n_pcs if n_pcs is not None else "all",
                          "n_neighbors": int(g["n_neighbors"]), "metric": g["metric"]}
    L.log.info("kNN graph: rep=%s n_pcs=%s k=%d", rep, n_pcs, g["n_neighbors"])

    phate_mode = None
    try:
        emb, phate_mode = L.phate_embed(adata, cfg)
        adata.obsm["X_phate"] = emb.astype(np.float32)
    except Exception as exc:  # noqa: BLE001
        L.log.error("PHATE failed (%s); install `phate` or set phate.mode: pca", exc)
    if cfg.get("umap"):
        try:
            sc.tl.umap(adata, random_state=cfg["seed"])
        except Exception as exc:  # noqa: BLE001
            L.log.warning("UMAP skipped: %s", exc)

    colors = [cfg["sample_key"], cfg.get("batch_key"), cfg.get("condition_key"), "log1p_total_counts",
              "log1p_n_genes_by_counts", "pct_counts_mt", "cycle_state", "doublet_score"]
    colors = [c for c in colors if c]
    for basis in ("phate", "umap"):
        L.embedding_figure(adata, basis, colors, figs / f"{basis}_overview.png", ncols=4)

    summary = {**diag, "graph": adata.uns["graph"], "phate_mode": phate_mode}
    L.record_step(adata, "04_dimred_graph", {"pca": cfg["pca"], "graph": cfg["graph"], "phate": cfg["phate"]},
                  {"summary": summary})
    L.write_summary(tabs, summary)
    L.write_h5ad(adata, args.output or L.checkpoint_path(cfg, "04_graph.h5ad"))


if __name__ == "__main__":
    main()
