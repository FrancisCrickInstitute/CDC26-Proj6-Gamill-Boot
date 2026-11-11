#!/usr/bin/env python
"""Step 7: cell-type annotation. Marker-set scores per cluster (markers decide), CellTypist with
established brain models using our high-resolution Leiden clusters for majority voting
(support), optional scANVI/scArches mapping to a reference (e.g. SEA-AD), consensus table, and
application of curated labels from config (annotation.cluster_labels).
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


def marker_scores(adata, ck: str, cfg: dict, figs: Path, tabs: Path) -> pd.DataFrame:
    table = L.load_marker_table(L.resolve_path(cfg, cfg["annotation"]["marker_table"]), cfg["species"])
    if "kind" in table.columns:
        table = table[table["kind"].astype(str).eq("positive")]
    type_sets, scored = [], []
    for name, d in table.groupby("set", observed=True):
        genes = L.present(d["gene"].tolist(), adata.var_names)
        if not genes:
            L.log.warning("marker set %r: no genes found", name)
            continue
        sc.tl.score_genes(adata, genes, score_name=f"score_{name}", random_state=cfg["seed"], use_raw=False)
        scored.append(name)
        if d["level"].astype(str).isin(["class", "type"]).any():
            type_sets.append(name)
    mean = adata.obs.groupby(ck, observed=True)[[f"score_{s}" for s in scored]].mean()
    mean.columns = scored
    z = (mean - mean.mean(0)) / (mean.std(0) + 1e-9)
    z.to_csv(tabs / "cluster_marker_zscores.csv")
    zt = z[type_sets] if type_sets else z
    best = zt.idxmax(1)
    margin = zt.apply(lambda r: np.sort(r.to_numpy())[-1] - np.sort(r.to_numpy())[-2] if len(r) > 1 else np.nan, axis=1)
    try:
        import matplotlib.pyplot as plt
        import seaborn as sns

        fig, ax = plt.subplots(figsize=(0.4 * z.shape[1] + 3, 0.3 * z.shape[0] + 2))
        sns.heatmap(z, cmap="RdBu_r", center=0, ax=ax, cbar_kws={"label": "z-scored mean score"})
        L.savefig(fig, figs / "cluster_marker_heatmap.png")
        canon = {s: L.present(table.loc[table["set"] == s, "gene"].tolist(), adata.var_names)[:4] for s in type_sets}
        canon = {k: v for k, v in canon.items() if v}
        dp = sc.pl.dotplot(adata, var_names=canon, groupby=ck, use_raw=False, show=False, return_fig=True)
        dp.savefig(str(figs / "markers_dotplot.png"), bbox_inches="tight")
    except Exception as exc:  # noqa: BLE001
        L.log.warning("marker plots skipped: %s", exc)
    return pd.DataFrame({"marker_best_set": best, "marker_margin": margin})


def run_celltypist(adata, ck: str, cfg: dict, tabs: Path) -> dict:
    import celltypist
    from celltypist import models

    ac = cfg["annotation"]["celltypist"]
    ct = ad.AnnData(X=adata.layers["counts"].copy(), obs=adata.obs[[]].copy(), var=adata.var[[]].copy())
    sc.pp.normalize_total(ct, target_sum=1e4)
    sc.pp.log1p(ct)
    oc_key = ac.get("over_clustering")
    oc = adata.obs[oc_key].astype(str).to_numpy() if oc_key in adata.obs.columns else None
    if oc is None:
        L.log.warning("over_clustering key %r missing; CellTypist will over-cluster itself", oc_key)
    out = {}
    for name in ac["models"]:
        tag = Path(name).stem
        try:
            models.download_models(model=[name], force_update=False)
            model = models.Model.load(model=name)
            pred = celltypist.annotate(ct, model=model, majority_voting=True, over_clustering=oc)
        except Exception as exc:  # noqa: BLE001
            L.log.error("CellTypist model %s failed: %s", name, exc)
            continue
        labs = pred.predicted_labels
        adata.obs[f"celltypist_{tag}_label"] = labs["predicted_labels"].astype(str).to_numpy()
        adata.obs[f"celltypist_{tag}_mv"] = labs["majority_voting"].astype(str).to_numpy()
        adata.obs[f"celltypist_{tag}_conf"] = pred.probability_matrix.max(1).to_numpy()
        pd.crosstab(adata.obs[ck], adata.obs[f"celltypist_{tag}_mv"]).to_csv(tabs / f"crosstab_{ck}_x_{tag}.csv")
        out[tag] = {"n_labels": int(labs["majority_voting"].nunique()),
                    "mean_conf": float(adata.obs[f"celltypist_{tag}_conf"].mean())}
    return out


def map_reference(adata, cfg: dict, tabs: Path) -> dict | None:
    rc = cfg["annotation"]["reference"]
    if not rc.get("enabled"):
        return None
    import scvi

    scvi.settings.seed = cfg["seed"]
    models_dir = Path(cfg["outdir"]) / "models"
    models_dir.mkdir(parents=True, exist_ok=True)
    labels_key, bkey = rc["labels_key"], rc.get("batch_key")
    if rc.get("model_dir"):
        ref_model = rc["model_dir"]
    else:
        ref = ad.read_h5ad(rc["h5ad"])
        if rc.get("counts_layer") == "raw" and ref.raw is not None:
            r = ref.raw.to_adata()
            ref = ad.AnnData(X=r.X, obs=ref.obs.copy(), var=r.var.copy())
        elif rc.get("counts_layer"):
            ref.X = ref.layers[rc["counts_layer"]]
        if "highly_variable" not in ref.var.columns:
            sc.pp.highly_variable_genes(ref, flavor="seurat_v3", n_top_genes=3000, batch_key=bkey, subset=True)
        else:
            ref = ref[:, ref.var["highly_variable"].to_numpy(bool)].copy()
        scvi.model.SCVI.setup_anndata(ref, batch_key=bkey)
        vae = scvi.model.SCVI(ref, n_latent=30, n_layers=2, gene_likelihood="nb")
        vae.train()
        lvae = scvi.model.SCANVI.from_scvi_model(vae, unlabeled_category="Unknown", labels_key=labels_key)
        lvae.train(max_epochs=20, n_samples_per_label=100)
        lvae.save(str(models_dir / "scanvi_reference"), overwrite=True)
        ref_model = lvae
    q = ad.AnnData(X=adata.layers["counts"].copy(), obs=adata.obs[[cfg["sample_key"]]].copy(), var=adata.var[[]].copy())
    if bkey:
        q.obs[bkey] = adata.obs[cfg["sample_key"]].astype(str).to_numpy()
    scvi.model.SCANVI.prepare_query_anndata(q, ref_model)
    qm = scvi.model.SCANVI.load_query_data(q, ref_model)
    qm.train(max_epochs=int(rc["max_epochs_query"]), plan_kwargs={"weight_decay": 0.0}, check_val_every_n_epoch=10)
    adata.obs["ref_pred"] = qm.predict()
    soft = qm.predict(soft=True)
    adata.obs["ref_conf"] = np.asarray(soft.max(1))
    adata.obsm["X_scANVI"] = qm.get_latent_representation().astype(np.float32)
    pd.crosstab(adata.obs[cfg["annotation"]["cluster_key"]], adata.obs["ref_pred"]).to_csv(tabs / "crosstab_cluster_x_ref.csv")
    return {"labels_key": labels_key, "n_pred_labels": int(adata.obs["ref_pred"].nunique())}


def consensus(adata, ck: str, cfg: dict, ms: pd.DataFrame) -> pd.DataFrame:
    obs = adata.obs
    g = obs.groupby(ck, observed=True)
    out = pd.DataFrame({"n_cells": g.size()})
    out["fraction"] = out["n_cells"] / adata.n_obs
    out = out.join(ms, how="left")
    for c in obs.columns:
        if (c.startswith("celltypist_") and c.endswith("_mv")) or c == "ref_pred":
            out[f"{c}_top"] = g[c].agg(lambda s: s.value_counts().index[0])
            out[f"{c}_agreement"] = g[c].agg(lambda s: s.value_counts(normalize=True).iloc[0])
            conf = c.replace("_mv", "_conf") if c != "ref_pred" else "ref_conf"
            if conf in obs.columns:
                out[f"{conf}_mean"] = g[conf].mean()
    for c in ["n_genes_by_counts", "pct_counts_mt", "doublet_score"]:
        if c in obs.columns:
            out[f"mean_{c}"] = g[c].mean()
    sk = cfg["sample_key"]
    ct = pd.crosstab(obs[ck], obs[sk])
    out["n_samples_present"] = (ct > 0).sum(1)
    out["max_sample_fraction"] = ct.div(ct.sum(1), axis=0).max(1)
    return out


def apply_labels(adata, ck: str, cfg: dict, cons: pd.DataFrame) -> None:
    labels = {str(k): (v or {}) for k, v in (cfg["annotation"].get("cluster_labels") or {}).items()}
    auto_col = next((c for c in cons.columns if c.startswith("celltypist_") and c.endswith("_mv_top")), None)
    auto = cons[auto_col].to_dict() if auto_col else {}
    clusters = adata.obs[ck].astype(str)
    adata.obs["cell_type_auto"] = clusters.map(lambda c: auto.get(c, "unassigned")).astype("category")
    for level in ("cell_class", "cell_type", "cell_state"):
        vals = clusters.map(lambda c: labels.get(c, {}).get(level, np.nan))
        if level == "cell_type":
            vals = vals.where(vals.notna(), adata.obs["cell_type_auto"].astype(str))
        adata.obs[level] = vals.astype("category")
    n_curated = sum(1 for c in clusters.unique() if c in labels)
    L.log.info("curated labels applied to %d/%d clusters; the rest use CellTypist majority labels",
               n_curated, clusters.nunique())


def main() -> None:
    args = L.base_parser("07_annotate", __doc__).parse_args()
    L.setup_logging(args.log_level)
    cfg = L.load_config(args.config)
    figs, tabs = L.outdirs(cfg, "07_annotate")
    adata = L.read_h5ad(args.input or L.checkpoint_path(cfg, "05_clustered.h5ad"))
    ck = cfg["annotation"]["cluster_key"]
    if ck not in adata.obs.columns:
        ck = L.res_key(cfg["cluster"]["working_resolution"])
        L.log.warning("cluster key missing; using %s", ck)

    ms = marker_scores(adata, ck, cfg, figs, tabs)
    ct_info = {}
    try:
        ct_info = run_celltypist(adata, ck, cfg, tabs)
    except Exception as exc:  # noqa: BLE001
        L.log.error("CellTypist unavailable (%s); continuing with marker scores only", exc)
    ref_info = None
    try:
        ref_info = map_reference(adata, cfg, tabs)
    except Exception as exc:  # noqa: BLE001
        L.log.error("reference mapping failed (%s); continuing", exc)

    cons = consensus(adata, ck, cfg, ms)
    cons.to_csv(tabs / "cluster_consensus.csv")
    apply_labels(adata, ck, cfg, cons)
    for basis in ("phate", "umap"):
        L.embedding_figure(adata, basis, ["cell_type", "cell_type_auto", "cell_class"], figs / f"{basis}_cell_type.png", ncols=3)

    summary = {"cluster_key": ck, "celltypist": ct_info, "reference": ref_info,
               "n_cell_types": int(adata.obs["cell_type"].nunique()),
               "cell_type_counts": adata.obs["cell_type"].value_counts().to_dict()}
    L.record_step(adata, "07_annotate", cfg["annotation"], {"summary": summary})
    L.write_summary(tabs, summary)
    L.write_h5ad(adata, args.output or L.checkpoint_path(cfg, "07_annotated.h5ad"))


if __name__ == "__main__":
    main()
