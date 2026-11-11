#!/usr/bin/env python
"""Step 1: load count matrices of mixed formats, harmonise gene identifiers, attach sample
metadata, concatenate into one AnnData with raw integer counts in X.

python 01_load.py --config config.yaml [--output results/.../checkpoints/01_loaded.h5ad]
Sample sheet columns: sample_id, path, format, species, assay, [donor, condition, sex, age, pmi,
region, chemistry, batch, study, counts_layer, transpose, assay_name].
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

META_SKIP = {"path", "format", "counts_layer", "transpose", "gex_only", "assay_name"}
SYMBOL_COLS = ["feature_name", "gene_symbols", "gene_symbol", "symbol", "gene_name", "Symbol"]
ENSEMBL_COLS = ["gene_ids", "ensembl_id", "feature_id", "gene_id", "ensembl"]


def _blank(v) -> bool:
    return v is None or (isinstance(v, float) and np.isnan(v)) or str(v).strip() == ""


def pick_counts(a: ad.AnnData, counts_layer) -> ad.AnnData:
    """Select the matrix holding raw counts from an h5ad (X, raw, or a named layer)."""
    cl = "X" if _blank(counts_layer) else str(counts_layer).strip()
    if cl.lower() == "x":
        return ad.AnnData(X=a.X, obs=a.obs.copy(), var=a.var.copy())
    if cl.lower() == "raw":
        if a.raw is None:
            raise ValueError("counts_layer=raw requested but adata.raw is empty")
        r = a.raw.to_adata()
        return ad.AnnData(X=r.X, obs=a.obs.copy(), var=r.var.copy())
    if cl not in a.layers:
        raise ValueError(f"layer {cl!r} not found; available: {list(a.layers)}")
    return ad.AnnData(X=a.layers[cl], obs=a.obs.copy(), var=a.var.copy())


def harmonise_var(a: ad.AnnData) -> ad.AnnData:
    """Symbols as var_names, Ensembl IDs in var['ensembl_id'], gene-expression features only."""
    names = pd.Index(a.var_names.astype(str))
    if names.str.match(r"^ENS[A-Z]*G\d+").mean() > 0.9:
        a.var["ensembl_id"] = names.str.replace(r"\.\d+$", "", regex=True)
        sym = next((c for c in SYMBOL_COLS if c in a.var.columns), None)
        if sym is not None:
            a.var_names = a.var[sym].astype(str).values
        else:
            L.log.warning("var_names are Ensembl IDs and no symbol column was found; keeping IDs")
    else:
        ens = next((c for c in ENSEMBL_COLS if c in a.var.columns), None)
        if ens is not None:
            a.var["ensembl_id"] = a.var[ens].astype(str).str.replace(r"\.\d+$", "", regex=True)
    if "feature_types" in a.var.columns:
        keep = a.var["feature_types"].astype(str).eq("Gene Expression").to_numpy()
        if keep.any() and not keep.all():
            a = a[:, keep].copy()
    a.var_names = a.var_names.astype(str)
    a.var_names_make_unique()
    a.var["symbol"] = a.var_names.to_numpy()
    a.var = a.var[[c for c in ["symbol", "ensembl_id"] if c in a.var.columns]].copy()
    return a


def read_rds(path: Path, row: pd.Series) -> ad.AnnData:
    errors = []
    try:
        from rds2py import read_rds  # SingleCellExperiment / SummarizedExperiment

        obj = read_rds(str(path))
        if hasattr(obj, "to_anndata"):
            a = obj.to_anndata()
            a = a[0] if isinstance(a, tuple) else a
            if a.X is None and "counts" in a.layers:
                a.X = a.layers["counts"]
            return a
        errors.append(f"rds2py read a {type(obj).__name__} without to_anndata (Seurat objects unsupported)")
    except Exception as exc:  # noqa: BLE001
        errors.append(f"rds2py: {exc}")
    try:
        import py8rds  # Seurat objects, pure Python

        assay = row.get("assay_name") if not _blank(row.get("assay_name")) else "RNA"
        return py8rds.seurat2adata(str(path), assay=assay, layer="counts")
    except Exception as exc:  # noqa: BLE001
        errors.append(f"py8rds: {exc}")
    raise RuntimeError("could not read RDS (" + "; ".join(errors) + "). Convert in R: "
                       "library(zellkonverter); writeH5AD(as(obj, 'SingleCellExperiment'), 'file.h5ad')")


def read_sample(row: pd.Series) -> ad.AnnData:
    fmt = str(row["format"]).strip().lower()
    path = Path(str(row["path"]))
    transpose = str(row.get("transpose", "")).strip().lower() in {"1", "true", "yes", "y"}
    if fmt == "10x_mtx":
        a = sc.read_10x_mtx(path, var_names="gene_symbols", make_unique=True, gex_only=True)
    elif fmt in {"10x_h5", "cellbender_h5"}:
        try:
            a = sc.read_10x_h5(path, gex_only=True)
        except Exception as exc:  # noqa: BLE001
            if fmt != "cellbender_h5":
                raise
            L.log.warning("read_10x_h5 failed (%s); using the CellBender loader", exc)
            from cellbender.remove_background.downstream import anndata_from_h5

            a = anndata_from_h5(str(path), analyzed_barcodes_only=True)
    elif fmt == "h5ad":
        a = pick_counts(ad.read_h5ad(path), row.get("counts_layer"))
    elif fmt == "loom":
        a = sc.read_loom(path)
    elif fmt in {"csv", "tsv", "txt"}:
        a = sc.read_csv(path, delimiter="," if fmt == "csv" else "\t")
        a = a.T if transpose else a
    elif fmt == "rds":
        a = read_rds(path, row)
    else:
        raise ValueError(f"unknown format {fmt!r} for sample {row['sample_id']}")
    a = ad.AnnData(X=a.X, obs=a.obs.copy(), var=a.var.copy())  # drop layers/obsm/uns to stay lean
    a = harmonise_var(a)
    a.X = L.to_csr(a.X)
    return a


def main() -> None:
    args = L.base_parser("01_load", __doc__).parse_args()
    L.setup_logging(args.log_level)
    cfg = L.load_config(args.config)
    figs, tabs = L.outdirs(cfg, "01_load")
    sheet = pd.read_csv(L.resolve_path(cfg, cfg["sample_sheet"]), dtype=str).fillna("")
    for c in ("sample_id", "path", "format"):
        if c not in sheet.columns:
            raise ValueError(f"sample sheet lacks required column {c!r}")
    sk = cfg["sample_key"]
    if sk not in sheet.columns:
        sheet[sk] = sheet["sample_id"]

    adatas, rows, gene_sets = [], [], {}
    for _, row in sheet.iterrows():
        sid = row["sample_id"]
        L.log.info("loading %s (%s)", sid, row["format"])
        a = read_sample(row)
        if not L.is_count_matrix(a.X):
            msg = f"{sid}: matrix does not look like raw integer counts"
            if cfg["load"]["allow_non_integer"]:
                L.log.warning(msg)
            else:
                raise ValueError(msg + " (set load.allow_non_integer: true to override)")
        if a.n_obs < cfg["load"]["min_cells_per_sample"]:
            L.log.warning("%s has only %d cells; skipped", sid, a.n_obs)
            continue
        for c in sheet.columns:
            if c not in META_SKIP:
                a.obs[c] = str(row[c])
        a.obs_names = [f"{sid}:{b}" for b in a.obs_names]
        gene_sets[sid] = set(a.var_names)
        tot = np.asarray(a.X.sum(1)).ravel()
        rows.append({"sample_id": sid, "n_cells": a.n_obs, "n_genes": a.n_vars,
                     "median_counts": float(np.median(tot)),
                     "median_genes": float(np.median(np.asarray((a.X > 0).sum(1)).ravel()))})
        adatas.append(a)
    if not adatas:
        raise RuntimeError("no samples loaded")

    adata = adatas[0] if len(adatas) == 1 else ad.concat(
        adatas, join=cfg["load"]["join"], merge="first", index_unique=None, fill_value=0)
    adata.X = L.to_csr(adata.X)
    adata.var["n_datasets"] = [sum(g in s for s in gene_sets.values()) for g in adata.var_names]
    for c in adata.obs.columns:
        if adata.obs[c].dtype == object or str(adata.obs[c].dtype).startswith("str"):
            adata.obs[c] = adata.obs[c].astype("category")
    L.flag_gene_families(adata, cfg["species"])

    per_sample = pd.DataFrame(rows).set_index("sample_id")
    per_sample.to_csv(tabs / "samples.csv")
    n_all = int((adata.var["n_datasets"] == len(gene_sets)).sum())
    summary = {"n_samples": len(adatas), "n_cells": adata.n_obs, "n_genes": adata.n_vars,
               "join": cfg["load"]["join"], "genes_in_all_datasets": n_all,
               "genes_in_one_dataset_only": int((adata.var["n_datasets"] == 1).sum()),
               "species": cfg["species"], "assay": cfg["assay"], "samples": per_sample.to_dict("index")}
    L.record_step(adata, "01_load", {"join": cfg["load"]["join"], "sample_sheet": cfg["sample_sheet"]},
                  {"summary": summary})
    L.write_summary(tabs, summary)
    L.write_h5ad(adata, args.output or L.checkpoint_path(cfg, "01_loaded.h5ad"))


if __name__ == "__main__":
    main()
