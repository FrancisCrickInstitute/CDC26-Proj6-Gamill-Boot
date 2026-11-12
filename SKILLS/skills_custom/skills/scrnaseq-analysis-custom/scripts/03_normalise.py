#!/usr/bin/env python
"""Step 3: shifted-log normalisation (counts -> lognorm), batch-aware HVG selection excluding
mt/ribo/hb(/sex) genes, cell-cycle scoring with the thesis gene set, regression of
pct_counts_mt and the cell-cycle difference (S - G2M) on the HVG matrix, scaling (clip 10).

Outputs layers['counts'], layers['lognorm'] (== X), var['highly_variable'], obs[S_score,
G2M_score, phase, cc_diff, cycle_state], obsm['X_hvg_scaled'] + uns['hvg_scaled_genes'].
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


def select_hvgs(adata, cfg: dict, figs: Path, tabs: Path) -> dict:
    n = cfg["norm"]
    bkey = cfg.get("batch_key")
    if bkey and (bkey not in adata.obs.columns or adata.obs[bkey].nunique() < 2):
        bkey = None
    flavor = n["hvg_flavor"]
    if flavor == "auto":
        flavor = "seurat_v3_paper" if bkey else "seurat_v3"
    excl = np.zeros(adata.n_vars, dtype=bool)
    for fam in n["exclude_from_hvg"]:
        if fam in adata.var.columns:
            excl |= adata.var[fam].to_numpy(bool)
    obs_cols = [bkey] if bkey else []
    tmp = ad.AnnData(X=adata.layers["counts"][:, ~excl], obs=adata.obs[obs_cols].copy(),
                     var=pd.DataFrame(index=adata.var_names[~excl]))
    sc.pp.highly_variable_genes(tmp, flavor=flavor, n_top_genes=n["n_top_genes"], batch_key=bkey)
    adata.var["highly_variable"] = False
    hv_names = tmp.var_names[tmp.var["highly_variable"].to_numpy(bool)]
    adata.var.loc[hv_names, "highly_variable"] = True
    for c in ["highly_variable_rank", "variances_norm", "means", "variances", "highly_variable_nbatches"]:
        if c in tmp.var.columns:
            adata.var[c] = tmp.var[c].reindex(adata.var_names)
    try:
        import matplotlib.pyplot as plt

        ycol = "variances_norm" if "variances_norm" in tmp.var.columns else "dispersions_norm"
        hv = tmp.var["highly_variable"].to_numpy(bool)
        fig, ax = plt.subplots(figsize=(5, 4))
        ax.scatter(tmp.var["means"][~hv], tmp.var[ycol][~hv], s=2, c="lightgrey", label="other", rasterized=True)
        ax.scatter(tmp.var["means"][hv], tmp.var[ycol][hv], s=3, c="tab:red", label="highly variable", rasterized=True)
        ax.set_xscale("log")
        ax.set_xlabel("mean counts")
        ax.set_ylabel(ycol)
        ax.set_title(f"{flavor}: {int(hv.sum())} HVGs")
        ax.legend(fontsize=8)
        L.savefig(fig, figs / "hvg.png")
    except Exception as exc:  # noqa: BLE001
        L.log.warning("HVG plot skipped: %s", exc)
    adata.var.loc[hv_names].to_csv(tabs / "hvg.csv")
    return {"flavor": flavor, "batch_key": bkey, "n_hvg": int(len(hv_names)), "n_excluded_genes": int(excl.sum())}


def score_cell_cycle(adata, cfg: dict, tabs: Path) -> dict:
    path = L.resolve_path(cfg, cfg["norm"]["cell_cycle"]["gene_set"])
    s, g2m, table = L.load_cell_cycle_sets(path, cfg["species"], adata.var_names)
    table.to_csv(tabs / "cell_cycle_genes_used.csv", index=False)
    if len(s) < 5 or len(g2m) < 5:
        L.log.warning("too few cell-cycle genes found (S %d, G2M %d); scores set to 0", len(s), len(g2m))
        adata.obs["S_score"] = 0.0
        adata.obs["G2M_score"] = 0.0
        adata.obs["phase"] = "G1"
    else:
        sc.tl.score_genes_cell_cycle(adata, s_genes=s, g2m_genes=g2m)
    adata.obs["cc_diff"] = adata.obs["S_score"] - adata.obs["G2M_score"]
    adata.obs["cycle_state"] = (adata.obs["phase"].astype(str)
                                .map({"G1": "Other", "S": "Cycling", "G2M": "M-phase"}).astype("category"))
    return {"gene_set": str(path), "n_s_like": len(s), "n_g2m": len(g2m),
            "cycle_state_fractions": adata.obs["cycle_state"].value_counts(normalize=True).to_dict()}


def cycle_plot(adata, cfg: dict, path: Path) -> None:
    import matplotlib.pyplot as plt

    ct = pd.crosstab(adata.obs[cfg["sample_key"]], adata.obs["cycle_state"], normalize="index")
    fig, ax = plt.subplots(figsize=(max(5, 0.4 * len(ct) + 2), 3.5))
    ct.plot(kind="bar", stacked=True, ax=ax, width=0.85)
    ax.set_ylabel("fraction of cells")
    ax.legend(bbox_to_anchor=(1.01, 1), loc="upper left", fontsize=8)
    L.savefig(fig, path)


def regress_and_scale(adata, cfg: dict) -> dict:
    n = cfg["norm"]
    keys = [k for k in n["regress_keys"] if k in adata.obs.columns]
    missing = [k for k in n["regress_keys"] if k not in adata.obs.columns]
    if missing:
        L.log.warning("regress keys not found and ignored: %s", missing)
    mask = adata.var["highly_variable"].to_numpy(bool)
    hv = ad.AnnData(X=adata.X[:, mask].toarray().astype(np.float32),
                    obs=adata.obs[keys].copy() if keys else adata.obs[[]].copy(),
                    var=pd.DataFrame(index=adata.var_names[mask]))
    if keys:
        L.log.info("regressing out %s on %d HVGs", keys, hv.n_vars)
        sc.pp.regress_out(hv, keys=keys, n_jobs=cfg["n_jobs"])
    sc.pp.scale(hv, max_value=n["scale_max_value"])
    adata.obsm["X_hvg_scaled"] = hv.X.astype(np.float32)
    adata.uns["hvg_scaled_genes"] = list(hv.var_names)
    return {"regress_keys": keys, "scale_max_value": n["scale_max_value"]}


def main() -> None:
    args = L.base_parser("03_normalise", __doc__).parse_args()
    L.setup_logging(args.log_level)
    cfg = L.load_config(args.config)
    figs, tabs = L.outdirs(cfg, "03_norm")
    adata = L.read_h5ad(args.input or L.checkpoint_path(cfg, "02_qc.h5ad"))

    adata.layers["counts"] = L.to_csr(adata.X).copy()
    target = cfg["norm"]["target_sum"]
    sc.pp.normalize_total(adata, target_sum=float(target) if target else None)
    sc.pp.log1p(adata)
    adata.layers["lognorm"] = adata.X.copy()
    L.log.info("normalised with target_sum=%s and log1p", target)

    hvg_info = select_hvgs(adata, cfg, figs, tabs)
    cc_info = score_cell_cycle(adata, cfg, tabs)
    cycle_plot(adata, cfg, figs / "cycle_state_by_sample.png")
    reg_info = regress_and_scale(adata, cfg)

    summary = {"target_sum": target, **hvg_info, **cc_info, **reg_info}
    L.record_step(adata, "03_normalise", cfg["norm"], {"summary": summary})
    L.write_summary(tabs, summary)
    L.write_h5ad(adata, args.output or L.checkpoint_path(cfg, "03_norm.h5ad"))


if __name__ == "__main__":
    main()
