#!/usr/bin/env python
"""Step 6 (conditional): batch assessment and integration. Harmony on the PCA (first choice),
scVI on counts (GPU recommended), scib-metrics benchmark against a provisional label.
Afterwards re-run 04_dimred_graph.py --use-rep X_pca_harmony (or X_scVI) and 05_cluster.py.
Integration only changes the cell-space representation; DE (step 8) uses raw counts.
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


def run_harmony(adata, bkey: str, n_pcs: int, seed: int) -> None:
    import harmonypy as hm

    X = np.asarray(adata.obsm["X_pca"])[:, :n_pcs]
    meta = adata.obs[[bkey]].astype(str)
    ho = hm.run_harmony(X, meta, bkey, random_state=seed, max_iter_harmony=20)
    Z = np.asarray(ho.Z_corr)
    Z = Z.T if Z.shape[0] != adata.n_obs else Z
    adata.obsm["X_pca_harmony"] = Z.astype(np.float32)
    L.log.info("Harmony: corrected %d PCs on batch %r", Z.shape[1], bkey)


def run_scvi(adata, bkey: str, cfg: dict, models_dir: Path) -> None:
    import scvi

    sv = cfg["integration"]["scvi"]
    scvi.settings.seed = cfg["seed"]
    cont = [c for c in sv.get("continuous_covariates", []) if c in adata.obs.columns]
    mask = adata.var["highly_variable"].to_numpy(bool)
    hv = ad.AnnData(X=adata.layers["counts"][:, mask].copy(), obs=adata.obs[[bkey] + cont].copy(),
                    var=pd.DataFrame(index=adata.var_names[mask]))
    hv.obs[bkey] = hv.obs[bkey].astype(str).astype("category")
    scvi.model.SCVI.setup_anndata(hv, batch_key=bkey, continuous_covariate_keys=cont or None)
    model = scvi.model.SCVI(hv, n_latent=int(sv["n_latent"]), n_layers=int(sv["n_layers"]), gene_likelihood="nb")
    model.train(max_epochs=sv.get("max_epochs"), early_stopping=True)
    adata.obsm["X_scVI"] = model.get_latent_representation().astype(np.float32)
    model.save(str(models_dir / "scvi"), overwrite=True)
    L.log.info("scVI: %d latent dims on batch %r (covariates %s)", sv["n_latent"], bkey, cont)


def benchmark(adata, bkey: str, label_key: str, keys: list[str], cfg: dict, figs: Path, tabs: Path):
    try:
        from scib_metrics.benchmark import Benchmarker
    except Exception as exc:  # noqa: BLE001
        L.log.warning("scib-metrics not available (%s); benchmark skipped", exc)
        return None
    max_cells = int(cfg["integration"].get("benchmark_max_cells", 50000))
    sub = adata
    if adata.n_obs > max_cells:
        rng = np.random.default_rng(cfg["seed"])
        sub = adata[np.sort(rng.choice(adata.n_obs, max_cells, replace=False))].copy()
    bm = Benchmarker(sub, batch_key=bkey, label_key=label_key, embedding_obsm_keys=keys, n_jobs=cfg["n_jobs"])
    bm.benchmark()
    df = bm.get_results(min_max_scale=False)
    df.to_csv(tabs / "scib_metrics.csv")
    try:
        bm.plot_results_table(min_max_scale=False, show=False, save_dir=str(figs))
    except Exception as exc:  # noqa: BLE001
        L.log.warning("scib results table plot skipped: %s", exc)
    return df


def batch_scatter(adata, bkey: str, keys: list[str], path: Path, seed: int, n_max: int = 40000) -> None:
    import matplotlib.pyplot as plt

    rng = np.random.default_rng(seed)
    idx = np.sort(rng.choice(adata.n_obs, min(n_max, adata.n_obs), replace=False))
    b = adata.obs[bkey].astype(str).to_numpy()[idx]
    cats = pd.Categorical(b)
    fig, axes = plt.subplots(1, len(keys), figsize=(4.5 * len(keys), 4), squeeze=False)
    for ax, k in zip(axes[0], keys):
        X = np.asarray(adata.obsm[k])[idx, :2]
        ax.scatter(X[:, 0], X[:, 1], c=cats.codes, s=1, cmap="tab20", alpha=0.5, rasterized=True)
        ax.set_title(k)
        ax.set_xticks([])
        ax.set_yticks([])
    L.savefig(fig, path)


def main() -> None:
    args = L.base_parser("06_integrate", __doc__).parse_args()
    L.setup_logging(args.log_level)
    cfg = L.load_config(args.config)
    figs, tabs = L.outdirs(cfg, "06_integrate")
    adata = L.read_h5ad(args.input or L.checkpoint_path(cfg, "05_clustered.h5ad"))
    ic = cfg["integration"]
    bkey = ic["batch_key"]
    if bkey not in adata.obs.columns or adata.obs[bkey].nunique() < 2:
        L.log.warning("batch key %r has < 2 levels; nothing to integrate", bkey)
        return
    n_pcs = int(cfg["graph"].get("n_pcs") or 50)
    adata.obsm["X_pca_unintegrated"] = np.asarray(adata.obsm["X_pca"])[:, :n_pcs].astype(np.float32)
    done = ["X_pca_unintegrated"]
    models_dir = Path(cfg["outdir"]) / "models"
    models_dir.mkdir(parents=True, exist_ok=True)
    if "harmony" in ic["methods"]:
        run_harmony(adata, bkey, n_pcs, cfg["seed"])
        done.append("X_pca_harmony")
    if "scvi" in ic["methods"]:
        run_scvi(adata, bkey, cfg, models_dir)
        done.append("X_scVI")

    label_key = ic.get("label_key") or ("cluster" if "cluster" in adata.obs.columns
                                        else L.res_key(cfg["cluster"]["working_resolution"]))
    bench = None
    if ic.get("benchmark") and label_key in adata.obs.columns:
        bench = benchmark(adata, bkey, label_key, done, cfg, figs, tabs)
    batch_scatter(adata, bkey, done, figs / "first_two_dims_by_batch.png", cfg["seed"])

    summary = {"batch_key": bkey, "n_batches": int(adata.obs[bkey].nunique()), "embeddings": done,
               "label_key_for_benchmark": label_key,
               "scib_total": bench["Total"].to_dict() if bench is not None and "Total" in bench.columns else None}
    L.record_step(adata, "06_integrate", ic, {"summary": summary})
    L.write_summary(tabs, summary)
    L.write_h5ad(adata, args.output or L.checkpoint_path(cfg, "06_integrated.h5ad"))
    L.log.info("next: python 04_dimred_graph.py --config %s --use-rep X_pca_harmony --skip-pca "
               "--input %s ; then 05_cluster.py", args.config, L.checkpoint_path(cfg, "06_integrated.h5ad"))


if __name__ == "__main__":
    main()
