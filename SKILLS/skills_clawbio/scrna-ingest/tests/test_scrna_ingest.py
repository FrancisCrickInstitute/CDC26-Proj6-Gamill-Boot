"""Tests for scrna-ingest. Every format is written from one synthetic ground-truth
matrix and the converted h5ad is compared back to it.

Run:  python -m pytest SKILLS/skills_clawbio/scrna-ingest/tests -q

RDS tests need Rscript; the Seurat ones also need the SeuratObject R package to
*build* fixtures (the converter itself does not need it). Point
SCRNA_INGEST_R_LIBS at an R library holding SeuratObject if it is not in the
default library path.
"""
from __future__ import annotations

import gzip
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import anndata as ad
import h5py
import numpy as np
import pandas as pd
import pytest
import scipy.sparse as sp
from scipy.io import mmwrite

SKILL_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL_DIR))
import scrna_ingest  # noqa: E402

GENES = ["MALAT1", "GAPDH", "ACTB", "SNAP25", "MT-CO1"] + [f"GENE{i}" for i in range(25)]
IDS = [f"ENSG{i:011d}" for i in range(len(GENES))]
N_CELLS = 24
BARCODES = ["AAAC" + "".join("ACGT"[(i >> (2 * j)) & 3] for j in range(12)) + "-1" for i in range(N_CELLS)]


@pytest.fixture(scope="module")
def truth():
    rng = np.random.default_rng(0)
    X = (rng.random((N_CELLS, len(GENES))) < 0.3) * rng.integers(1, 20, (N_CELLS, len(GENES)))
    X[:, 0] += 5  # every cell expresses MALAT1, so no all-zero cells
    return X.astype(np.float32)


@pytest.fixture(scope="module")
def cell_meta():
    return pd.DataFrame({"cell_type": ["Ex", "Mic"] * (N_CELLS // 2), "donor": ["D1"] * 12 + ["D2"] * 12}, index=BARCODES)


def run(tmp_path, *args):
    out = tmp_path / "out"
    rc = scrna_ingest.main([*map(str, args), "--output", str(out)])
    return rc, out


def check(out, truth, genes=GENES, cells=BARCODES):
    a = ad.read_h5ad(out / "counts.h5ad")
    assert list(a.var_names) == list(genes)
    assert list(a.obs_names) == list(cells)
    np.testing.assert_array_equal(a.X.toarray(), truth)
    assert sp.issparse(a.X) and a.X.dtype == np.float32
    res = json.loads((out / "result.json").read_text())
    assert res["counts_check"]["integer"]
    for f in ("report.md", "result.json", "reproducibility/commands.sh", "reproducibility/checksums.sha256"):
        assert (out / f).exists(), f
    return a, res


# ------------------------------------------------------------------ h5ad --

def _normalised(X):
    return np.log1p(X / X.sum(1, keepdims=True) * 1e4).astype(np.float32)


def test_h5ad_counts_layer_preferred_over_normalised_X(tmp_path, truth, cell_meta):
    a = ad.AnnData(X=_normalised(truth), obs=cell_meta.copy(), var=pd.DataFrame(index=GENES))
    a.layers["counts"] = sp.csr_matrix(truth)
    a.write_h5ad(tmp_path / "x.h5ad")
    with open(tmp_path / "x.h5ad", "rb") as s, gzip.open(tmp_path / "x.h5ad.gz", "wb") as d:
        shutil.copyfileobj(s, d)
    rc, out = run(tmp_path, "--input", tmp_path / "x.h5ad.gz")
    assert rc == 0
    a2, res = check(out, truth)
    assert "layers['counts']" in res["units"][0]["counts_source"]
    assert list(a2.obs["cell_type"]) == list(cell_meta["cell_type"])


def test_h5ad_raw_slot_with_more_genes(tmp_path, truth, cell_meta):
    full = ad.AnnData(X=sp.csr_matrix(truth), obs=cell_meta.copy(), var=pd.DataFrame(index=GENES))
    full.raw = full
    sub = full[:, :10].copy()
    sub.X = _normalised(truth)[:, :10]
    sub.write_h5ad(tmp_path / "raw.h5ad")
    rc, out = run(tmp_path, "--input", tmp_path / "raw.h5ad")
    assert rc == 0
    _, res = check(out, truth)
    assert "raw.X" in res["units"][0]["counts_source"]


def test_h5ad_keep_obsm(tmp_path, truth, cell_meta):
    a = ad.AnnData(X=sp.csr_matrix(truth), obs=cell_meta.copy(), var=pd.DataFrame(index=GENES))
    a.obsm["X_umap"] = np.arange(N_CELLS * 2, dtype=float).reshape(N_CELLS, 2)
    a.write_h5ad(tmp_path / "u.h5ad")
    rc, out = run(tmp_path, "--input", tmp_path / "u.h5ad", "--keep-obsm")
    assert rc == 0
    a2, _ = check(out, truth)
    np.testing.assert_array_equal(a2.obsm["X_umap"], a.obsm["X_umap"])


def test_h5ad_only_normalised_fails_then_allowed(tmp_path, truth):
    ad.AnnData(X=_normalised(truth), var=pd.DataFrame(index=GENES)).write_h5ad(tmp_path / "n.h5ad")
    rc, _ = run(tmp_path, "--input", tmp_path / "n.h5ad")
    assert rc == 2
    rc, out = run(tmp_path, "--input", tmp_path / "n.h5ad", "--allow-non-integer")
    assert rc == 0
    res = json.loads((out / "result.json").read_text())
    assert res["warnings"]


# ------------------------------------------------------------------- mtx --

def _write_mtx(d: Path, X, prefix="", genes_file="features.tsv", cells_x_genes=False, gz=True):
    d.mkdir(parents=True, exist_ok=True)
    M = sp.coo_matrix(X if cells_x_genes else X.T).astype(np.int64)
    op = (lambda p, m: gzip.open(str(p) + ".gz", m)) if gz else (lambda p, m: open(p, m))
    with op(d / f"{prefix}matrix.mtx", "wb") as fh:
        mmwrite(fh, M)
    with op(d / f"{prefix}barcodes.tsv", "wt") as fh:
        fh.write("\n".join(BARCODES) + "\n")
    with op(d / f"{prefix}{genes_file}", "wt") as fh:
        if genes_file == "genes.tsv":
            fh.write("\n".join(f"{i}\t{g}" for i, g in zip(IDS, GENES)) + "\n")
        else:
            fh.write("\n".join(f"{i}\t{g}\tGene Expression" for i, g in zip(IDS, GENES)) + "\n")


def test_10x_dir_v2_genes_tsv_uncompressed(tmp_path, truth):
    _write_mtx(tmp_path / "s1" / "filtered_feature_bc_matrix", truth, genes_file="genes.tsv", gz=False)
    rc, out = run(tmp_path, "--input", tmp_path / "s1" / "filtered_feature_bc_matrix")
    assert rc == 0
    a, res = check(out, truth)
    assert list(a.var["gene_ids"]) == IDS
    assert res["units"][0]["sample_id"] == "s1"


def test_mtx_cells_by_genes_is_transposed(tmp_path, truth):
    _write_mtx(tmp_path / "t", truth, prefix="GSM1_x_", cells_x_genes=True)
    rc, out = run(tmp_path, "--input", tmp_path / "t" / "GSM1_x_matrix.mtx.gz")
    assert rc == 0
    check(out, truth)


def test_multi_sample_geo_dir_with_cell_and_sample_metadata(tmp_path, truth):
    d = tmp_path / "geo"
    _write_mtx(d, truth, prefix="GSM111_AD1_")
    _write_mtx(d, truth * 2, prefix="GSM222_Ctrl1_")
    cm = pd.DataFrame({"barcode": BARCODES * 2, "sample": ["GSM111_AD1"] * N_CELLS + ["GSM222_Ctrl1"] * N_CELLS,
                       "celltype": ["Ex"] * (2 * N_CELLS)})
    cm.to_csv(tmp_path / "cells.csv", index=False)
    pd.DataFrame({"gsm": ["GSM111", "GSM222"], "diagnosis": ["AD", "Control"]}).to_csv(tmp_path / "samples.tsv", sep="\t", index=False)
    rc, out = run(tmp_path, "--input", d, "--metadata", tmp_path / "cells.csv", "--metadata-sample-col", "sample",
                  "--metadata-barcode-col", "barcode", "--sample-metadata", tmp_path / "samples.tsv")
    assert rc == 0
    a = ad.read_h5ad(out / "counts.h5ad")
    assert a.n_obs == 2 * N_CELLS and a.obs_names[0] == f"GSM111_AD1_{BARCODES[0]}"
    np.testing.assert_array_equal(a[a.obs["sample_id"] == "GSM222_Ctrl1"].X.toarray(), truth * 2)
    assert set(a.obs["diagnosis"]) == {"AD", "Control"}
    assert a.obs["celltype"].notna().all()


# ----------------------------------------------------------------- dense --

def test_dense_csv_genes_by_cells_with_covariates_rstyle(tmp_path, truth, cell_meta):
    df = pd.DataFrame(truth.T.astype(int), index=GENES, columns=BARCODES)
    # R write.csv(row.names=TRUE) without the corner cell + gzip
    with gzip.open(tmp_path / "counts.csv.gz", "wt") as fh:
        fh.write(",".join(f'"{c}"' for c in df.columns) + "\n")
        for g, row in df.iterrows():
            fh.write(f'"{g}",' + ",".join(map(str, row)) + "\n")
    cell_meta.rename_axis("cellID").reset_index().to_csv(tmp_path / "cov.csv", index=False)
    rc, out = run(tmp_path, "--input", tmp_path / "counts.csv.gz", "--metadata", tmp_path / "cov.csv")
    assert rc == 0
    a, res = check(out, truth)
    assert "genes_x_cells" in res["units"][0]["counts_source"]
    assert list(a.obs["donor"]) == list(cell_meta["donor"])


def test_dense_tsv_cells_by_genes_with_annotation_column(tmp_path, truth):
    df = pd.DataFrame(truth.astype(int), index=BARCODES, columns=GENES)
    df.insert(0, "batch", "b1")
    df.to_csv(tmp_path / "m.tsv", sep="\t")
    rc, out = run(tmp_path, "--input", tmp_path / "m.tsv")
    assert rc == 0
    a, _ = check(out, truth)
    assert (a.obs["batch"] == "b1").all()


def test_dense_ambiguous_orientation_needs_flag(tmp_path, truth):
    df = pd.DataFrame(truth.T.astype(int), index=[f"g{i}" for i in range(len(GENES))], columns=[f"c{i}" for i in range(N_CELLS)])
    df.to_csv(tmp_path / "amb.csv")
    rc, _ = run(tmp_path, "--input", tmp_path / "amb.csv")
    assert rc == 2
    rc, out = run(tmp_path, "--input", tmp_path / "amb.csv", "--orientation", "genes_x_cells")
    assert rc == 0
    np.testing.assert_array_equal(ad.read_h5ad(out / "counts.h5ad").X.toarray(), truth)


def test_metadata_that_matches_nothing_fails(tmp_path, truth):
    pd.DataFrame(truth.T.astype(int), index=GENES, columns=BARCODES).to_csv(tmp_path / "c.csv")
    pd.DataFrame({"id": [f"x{i}" for i in range(N_CELLS)], "v": 1}).to_csv(tmp_path / "bad.csv", index=False)
    rc, _ = run(tmp_path, "--input", tmp_path / "c.csv", "--metadata", tmp_path / "bad.csv")
    assert rc == 2


# ---------------------------------------------------------------- 10x h5 --

def test_10x_h5_v3_multiome_keeps_gene_expression(tmp_path, truth):
    peaks = 3
    full = np.vstack([truth.T, np.ones((peaks, N_CELLS), dtype=np.float32)])
    M = sp.csc_matrix(full.T.T)  # features x cells
    with h5py.File(tmp_path / "f.h5", "w") as f:
        g = f.create_group("matrix")
        g["data"], g["indices"], g["indptr"] = M.data.astype(np.int32), M.indices, M.indptr
        g["shape"] = np.array(M.shape)
        g["barcodes"] = np.array(BARCODES, dtype="S")
        ft = g.create_group("features")
        ft["id"] = np.array(IDS + [f"chr1:{i}-{i + 1}" for i in range(peaks)], dtype="S")
        ft["name"] = np.array(GENES + [f"chr1:{i}-{i + 1}" for i in range(peaks)], dtype="S")
        ft["feature_type"] = np.array(["Gene Expression"] * len(GENES) + ["Peaks"] * peaks, dtype="S")
    rc, out = run(tmp_path, "--input", tmp_path / "f.h5")
    assert rc == 0
    check(out, truth)


def test_demo(tmp_path):
    rc = scrna_ingest.main(["--demo", "--output", str(tmp_path / "demo")])
    assert rc == 0
    a = ad.read_h5ad(tmp_path / "demo" / "counts.h5ad")
    assert a.n_obs == 200 and {"diagnosis", "cell_type", "sample_id"} <= set(a.obs.columns)


# ------------------------------------------------------------------- RDS --

R_LIBS = os.environ.get("SCRNA_INGEST_R_LIBS", "")


def _r_has(pkg):
    if not shutil.which("Rscript"):
        return False
    code = f'.libPaths(c("{R_LIBS}", .libPaths())); cat(requireNamespace("{pkg}", quietly=TRUE))'
    return subprocess.run(["Rscript", "-e", code], capture_output=True, text=True).stdout.strip().endswith("TRUE")


needs_seurat = pytest.mark.skipif(not _r_has("SeuratObject"), reason="SeuratObject not available to build fixtures")


@pytest.fixture(scope="module")
def rds_fixtures(tmp_path_factory, truth):
    d = tmp_path_factory.mktemp("rds")
    pd.DataFrame(truth.T.astype(int), index=GENES, columns=BARCODES).to_csv(d / "truth.csv")
    script = f'''
.libPaths(c("{R_LIBS}", .libPaths()))
suppressMessages({{library(Matrix); library(SeuratObject)}})
m <- as(as.matrix(read.csv("{d}/truth.csv", row.names=1, check.names=FALSE)), "dgCMatrix")
o5 <- CreateSeuratObject(m); o5$donor <- rep(c("D1","D2"), each=12)
o5[["RNA"]] <- split(o5[["RNA"]], f=o5$donor); saveRDS(o5, "{d}/v5split.rds")
options(Seurat.object.assay.version="v3"); o4 <- CreateSeuratObject(m); o4$donor <- factor(rep(c("D1","D2"), each=12))
saveRDS(o4, "{d}/tmp.rds"); system("gzip -c {d}/tmp.rds > {d}/v4.rds.gz")
v2 <- structure(1, class="seurat"); attr(v2, "raw.data") <- cbind(m, extra=1)
attr(v2, "meta.data") <- data.frame(donor=rep(c("D1","D2"), each=12), row.names=colnames(m)); saveRDS(v2, "{d}/v2.rds")
'''
    subprocess.run(["Rscript", "-e", script], check=True, capture_output=True)
    return d


@needs_seurat
@pytest.mark.parametrize("name", ["v5split.rds", "v4.rds.gz", "v2.rds"])
def test_seurat_versions(tmp_path, rds_fixtures, truth, name):
    rc, out = run(tmp_path, "--input", rds_fixtures / name)
    assert rc == 0
    a, _ = check(out, truth)
    assert list(a.obs["donor"]) == ["D1"] * 12 + ["D2"] * 12


@pytest.mark.skipif(not _r_has("SingleCellExperiment"), reason="SingleCellExperiment not installed")
def test_single_cell_experiment(tmp_path, truth):
    pd.DataFrame(truth.T.astype(int), index=GENES, columns=BARCODES).to_csv(tmp_path / "truth.csv")
    script = f'''suppressMessages({{library(SingleCellExperiment); library(Matrix)}})
m <- as(as.matrix(read.csv("{tmp_path}/truth.csv", row.names=1, check.names=FALSE)), "dgCMatrix")
sce <- SingleCellExperiment(list(counts=m, logcounts=log1p(m)), colData=DataFrame(donor=rep(c("D1","D2"), each=12)))
saveRDS(sce, "{tmp_path}/sce.rds")'''
    subprocess.run(["Rscript", "-e", script], check=True, capture_output=True)
    rc, out = run(tmp_path, "--input", tmp_path / "sce.rds")
    assert rc == 0
    check(out, truth)
