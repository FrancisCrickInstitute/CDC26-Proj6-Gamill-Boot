#!/usr/bin/env python3
"""scrna-ingest: convert single-cell RNA-seq counts from any common format into
one AnnData .h5ad holding raw counts (X) and per-cell / per-gene metadata.

Supported inputs (auto-detected; .gz accepted everywhere):
  * AnnData .h5ad / .h5ad.gz           -> picks the raw-count matrix among
                                          layers / .raw / X
  * R .rds / .rds.gz                   -> Seurat v2, v3, v4, v5 (split layers),
                                          SingleCellExperiment, bare matrix
  * 10x Matrix Market (matrix.mtx + features/genes.tsv + barcodes.tsv), as a
    10x directory, a single GEO-prefixed trio, or a folder of many samples
  * 10x HDF5 (.h5, CellRanger v2/v3 and multiome; gene expression only)
  * Loom (.loom)
  * Dense delimited text (.csv/.tsv/.txt), genes x cells or cells x genes,
    optionally with a covariates/metadata table

No filtering, normalisation or QC is applied: the output is the counts as
deposited, standardised. See SKILL.md for the full pipeline description.
"""
from __future__ import annotations

import argparse
import csv
import datetime as _dt
import gzip
import hashlib
import io
import json
import os
import platform
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import warnings
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

import numpy as np
import pandas as pd
import scipy.sparse as sp

try:
    import anndata as ad
except ImportError:  # pragma: no cover
    sys.exit("scrna-ingest needs anndata: pip install anndata h5py scipy pandas numpy")

__version__ = "0.1.0"
SKILL_DIR = Path(__file__).resolve().parent
R_EXPORTER = SKILL_DIR / "export_rds.R"

# Layer names that conventionally hold raw counts, in order of preference.
COUNT_LAYER_NAMES = ["counts", "raw_counts", "rawcounts", "raw", "umi", "umis", "umi_counts", "spliced_unspliced_sum"]
# Ubiquitously expressed genes, used to tell which axis of a dense table holds genes.
MARKER_GENES = {
    "ACTB", "GAPDH", "MALAT1", "B2M", "TMSB4X", "FTL", "FTH1", "EEF1A1", "RPL13A", "RPS27A", "RPLP0",
    "RPL3", "RPS3", "TPT1", "UBC", "UBB", "HSP90AB1", "PPIA", "NEAT1", "MT-CO1", "MT-ND1", "MT-CYB",
    "Actb", "Gapdh", "Malat1", "B2m", "Tmsb4x", "Ftl1", "Fth1", "Eef1a1", "Rpl13a", "Rplp0", "Tpt1",
    "mt-Co1", "mt-Nd1", "mt-Cytb", "SNAP25", "PLP1", "GFAP", "APOE", "MBP", "Snap25", "Plp1", "Apoe",
}
GENE_ID_RE = re.compile(r"^ENS[A-Z]*G\d{6,}(\.\d+)?$")
BARCODE_RE = re.compile(r"[ACGTN]{10,}")


class IngestError(RuntimeError):
    """A problem with the input that the user or agent must resolve."""


@dataclass
class Unit:
    """One loadable input (a sample)."""
    path: Path
    fmt: str
    sample_id: str
    extras: dict = field(default_factory=dict)  # e.g. features/barcodes paths for mtx


@dataclass
class Loaded:
    adata: ad.AnnData
    counts_source: str
    notes: list = field(default_factory=list)


# ============================================================== utilities ==

def log(msg: str) -> None:
    print(f"[scrna-ingest] {msg}", file=sys.stderr, flush=True)


def is_gzip(path: Path) -> bool:
    with open(path, "rb") as fh:
        return fh.read(2) == b"\x1f\x8b"


def open_text(path: Path):
    return gzip.open(path, "rt", newline="") if is_gzip(path) else open(path, "rt", newline="")


def strip_gz(name: str) -> str:
    return name[:-3] if name.lower().endswith(".gz") else name


def gunzip_to(path: Path, tmpdir: Path) -> Path:
    out = tmpdir / strip_gz(path.name)
    log(f"decompressing {path.name} -> {out}")
    with gzip.open(path, "rb") as src, open(out, "wb") as dst:
        shutil.copyfileobj(src, dst, length=16 << 20)
    return out


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def count_stats(X) -> dict:
    """Integer / non-negativity check on (a sample of) the stored values."""
    vals = X.data if sp.issparse(X) else np.asarray(X).ravel()
    vals = vals[vals != 0] if not sp.issparse(X) else vals
    n = vals.size
    if n > 2_000_000:
        rng = np.random.default_rng(0)
        vals = vals[rng.choice(n, 2_000_000, replace=False)]
    if vals.size == 0:
        return {"nnz": 0, "integer": True, "min": 0.0, "max": 0.0, "frac_non_integer": 0.0, "has_nan": False}
    vals = np.asarray(vals, dtype=np.float64)
    has_nan = bool(np.isnan(vals).any())
    finite = vals[np.isfinite(vals)]
    frac_nonint = float(np.mean(np.abs(finite - np.round(finite)) > 1e-6)) if finite.size else 0.0
    vmin = float(finite.min()) if finite.size else float("nan")
    vmax = float(finite.max()) if finite.size else float("nan")
    return {
        "nnz": int(n),
        "integer": frac_nonint == 0.0 and vmin >= 0 and not has_nan,
        "min": vmin,
        "max": vmax,
        "frac_non_integer": frac_nonint,
        "has_nan": has_nan,
        "looks_log_transformed": bool(frac_nonint > 0 and vmax < 30),
    }


def describe_stats(s: dict) -> str:
    return (f"min={s['min']:.4g} max={s['max']:.4g} non-integer={s['frac_non_integer']:.1%}"
            + (" NaN present" if s.get("has_nan") else "")
            + (" (looks log-normalised)" if s.get("looks_log_transformed") else ""))


def to_csr(X) -> sp.csr_matrix:
    if sp.issparse(X):
        return X.tocsr()
    return sp.csr_matrix(np.asarray(X))


def read_lines(path: Path) -> list[list[str]]:
    with open_text(path) as fh:
        sample = fh.read(65536)
    delim = "\t" if "\t" in sample else ("," if "," in sample.split("\n")[0] else "\t")
    with open_text(path) as fh:
        return [row for row in csv.reader(fh, delimiter=delim) if row]


# ============================================================ input units ==

MTX_RE = re.compile(r"^(?P<prefix>.*?)(?P<core>matrix\.mtx)(\.gz)?$", re.I)


def detect_format(path: Path) -> str:
    if path.is_dir():
        if any(MTX_RE.match(p.name) for p in path.iterdir()):
            return "mtx_dir"
        return "dir"
    name = strip_gz(path.name.lower())
    if name.endswith(".h5ad"):
        return "h5ad"
    if name.endswith((".rds", ".robj")):
        return "rds"
    if name.endswith(".loom"):
        return "loom"
    if name.endswith(".mtx"):
        return "mtx"
    if name.endswith((".h5", ".hdf5")):
        import h5py
        with h5py.File(path, "r") as f:
            keys = set(f.keys())
        if {"obs", "var"} <= keys or "X" in keys:
            return "h5ad"
        return "10x_h5"
    if name.endswith((".csv", ".tsv", ".txt", ".tab")):
        return "dense"
    # Fall back on magic bytes.
    with open(path, "rb") as fh:
        head = fh.read(8)
    if head.startswith(b"\x89HDF"):
        return "h5ad"
    if head[:2] == b"\x1f\x8b":
        with gzip.open(path, "rb") as g:
            inner = g.read(8)
        if inner[:2] in (b"X\n", b"A\n", b"B\n") or inner[:2] == b"\x1f\x8b":
            return "rds"
    raise IngestError(f"cannot detect the format of {path}; pass --format")


def clean_sample_id(s: str) -> str:
    s = re.sub(r"(filtered|raw)_(feature|gene)_bc_$", "", s)
    s = re.sub(r"[_\-. ]+$", "", s)
    return s


def find_companion(directory: Path, prefix: str, kinds: list[str], mtx_name: str) -> Path | None:
    """Find barcodes/features files sitting next to a matrix.mtx."""
    for k in kinds:
        for ext in ("", ".gz"):
            p = directory / f"{prefix}{k}{ext}"
            if p.exists():
                return p
    # Fallback: longest shared prefix among files containing the stem of kinds[0].
    stem = kinds[0].split(".")[0]
    cands = [p for p in directory.iterdir() if stem in p.name.lower() and p.is_file()]
    if not cands:
        return None
    return max(cands, key=lambda p: len(os.path.commonprefix([p.name, mtx_name])))


def mtx_units_in_dir(directory: Path) -> list[Unit]:
    units = []
    for p in sorted(directory.iterdir()):
        m = MTX_RE.match(p.name)
        if not m:
            continue
        prefix = m.group("prefix")
        bc = find_companion(directory, prefix, ["barcodes.tsv", "barcodes.txt", "barcodes.csv"], p.name)
        ft = find_companion(directory, prefix, ["features.tsv", "genes.tsv", "features.txt", "genes.txt", "features.csv", "genes.csv"], p.name)
        sid = clean_sample_id(prefix) or (directory.parent.name if directory.name.lower() in
                                          {"filtered_feature_bc_matrix", "raw_feature_bc_matrix",
                                           "filtered_gene_bc_matrices", "outs"} else directory.name)
        units.append(Unit(p, "mtx", sid, {"barcodes": bc, "features": ft}))
    return units


def expand_input(path: Path, fmt: str, sample_id: str | None) -> list[Unit]:
    if not path.exists():
        raise IngestError(f"input not found: {path}")
    fmt = detect_format(path) if fmt == "auto" else fmt
    if fmt == "mtx_dir":
        units = mtx_units_in_dir(path)
    elif fmt == "dir":
        units = []
        for child in sorted(path.iterdir()):
            if child.is_dir():
                if any(MTX_RE.match(p.name) for p in child.iterdir()):
                    units += mtx_units_in_dir(child)
                elif (child / "filtered_feature_bc_matrix").is_dir():
                    units += mtx_units_in_dir(child / "filtered_feature_bc_matrix")
            elif not child.name.startswith("."):
                try:
                    f = detect_format(child)
                except (IngestError, OSError):
                    continue
                if f in ("h5ad", "10x_h5", "loom", "rds"):
                    units.append(Unit(child, f, clean_sample_id(re.sub(r"\.(h5ad|h5|hdf5|loom|rds)(\.gz)?$", "", child.name, flags=re.I))))
        if not units:
            raise IngestError(f"no loadable single-cell files found in {path}. Dense CSV/TSV files must be passed explicitly.")
    elif fmt == "mtx":
        prefix = MTX_RE.match(path.name).group("prefix") if MTX_RE.match(path.name) else re.sub(r"\.mtx(\.gz)?$", "", path.name)
        units = [Unit(path, "mtx", clean_sample_id(prefix) or path.parent.name, {
            "barcodes": find_companion(path.parent, prefix, ["barcodes.tsv", "barcodes.txt", "barcodes.csv"], path.name),
            "features": find_companion(path.parent, prefix, ["features.tsv", "genes.tsv", "features.txt", "genes.txt", "features.csv", "genes.csv"], path.name),
        })]
    else:
        stem = re.sub(r"\.(h5ad|h5|hdf5|loom|rds|csv|tsv|txt|tab|mtx)(\.gz)?$", "", path.name, flags=re.I)
        units = [Unit(path, fmt, clean_sample_id(stem) or stem)]
    if sample_id and len(units) == 1:
        units[0].sample_id = sample_id
    return units


# ================================================================ loaders ==

def select_counts(adata: ad.AnnData, counts_source: str | None, allow_non_integer: bool) -> tuple[ad.AnnData, str, list]:
    """Return an AnnData whose X is the raw-count matrix found inside `adata`."""
    notes = []
    cands: list[tuple[str, Callable[[], tuple]]] = []
    # anndata >= 0.12 lists X as layers[None]; only named layers are layers.
    layer_names = [k for k in adata.layers.keys() if isinstance(k, str)]

    def from_layer(name):
        return lambda: (adata.layers[name], adata.var)

    def from_raw():
        return (adata.raw.X, adata.raw.var)

    def from_x():
        return (adata.X, adata.var)

    if counts_source:
        cs = counts_source
        if cs == "X":
            cands.append(("X", from_x))
        elif cs in ("raw", "raw.X"):
            if adata.raw is None:
                raise IngestError("--counts-source raw requested but the object has no .raw")
            cands.append(("raw.X", from_raw))
        else:
            name = cs.split("/", 1)[1] if cs.startswith("layers/") else cs
            if name not in layer_names:
                raise IngestError(f"layer '{name}' not found; layers: {layer_names}")
            cands.append((f"layers['{name}']", from_layer(name)))
    else:
        lower = {k.lower(): k for k in layer_names}
        for n in COUNT_LAYER_NAMES:
            if n in lower:
                cands.append((f"layers['{lower[n]}']", from_layer(lower[n])))
        if adata.raw is not None:
            cands.append(("raw.X", from_raw))
        if adata.X is not None:
            cands.append(("X", from_x))
        for k in layer_names:
            if k.lower() not in COUNT_LAYER_NAMES:
                cands.append((f"layers['{k}']", from_layer(k)))

    tried = []
    for label, getter in cands:
        X, var = getter()
        if X is None:
            continue
        st = count_stats(X)
        tried.append((label, st))
        if st["integer"]:
            notes.append(f"raw counts taken from {label} ({describe_stats(st)})")
            if label != "X" and adata.X is not None:
                xs = count_stats(adata.X)
                notes.append(f"X was not used ({describe_stats(xs)})")
            return _assemble(adata, X, var), label, notes
    summary = "; ".join(f"{lab}: {describe_stats(st)}" for lab, st in tried) or "no matrices found"
    if allow_non_integer and tried:
        label = tried[0][0]
        X, var = dict(cands)[label]()
        notes.append(f"WARNING: no integer count matrix; using {label} because --allow-non-integer ({summary})")
        return _assemble(adata, X, var), label + " (non-integer)", notes
    raise IngestError("no raw (non-negative integer) count matrix found. Checked " + summary +
                      ". If the data are genuinely non-integer (ambient-corrected, pseudo-counts), re-run with "
                      "--allow-non-integer; if only normalised/log values exist, locate the raw counts elsewhere (GEO supplementary, author repository).")


def _assemble(src: ad.AnnData, X, var: pd.DataFrame) -> ad.AnnData:
    if not sp.issparse(X):
        X = np.asarray(X)
    return ad.AnnData(X=to_csr(X).astype(np.float32), obs=src.obs.copy(), var=var.copy())


def load_h5ad(unit: Unit, args, tmpdir: Path) -> Loaded:
    path = unit.path
    if is_gzip(path):
        path = gunzip_to(path, tmpdir)
    adata = ad.read_h5ad(path)
    log(f"read h5ad {adata.n_obs} cells x {adata.n_vars} genes; layers={[k for k in adata.layers.keys() if isinstance(k, str)]} raw={'yes' if adata.raw is not None else 'no'}")
    out, label, notes = select_counts(adata, args.counts_source, args.allow_non_integer)
    if args.keep_obsm:
        for k, v in adata.obsm.items():
            out.obsm[k] = v
    return Loaded(out, f"h5ad {label}", notes)


def load_loom(unit: Unit, args, tmpdir: Path) -> Loaded:
    path = gunzip_to(unit.path, tmpdir) if is_gzip(unit.path) else unit.path
    try:
        adata = ad.read_loom(path, sparse=True)
    except ImportError as e:
        raise IngestError(f"reading .loom needs loompy: pip install loompy ({e})")
    out, label, notes = select_counts(adata, args.counts_source, args.allow_non_integer)
    return Loaded(out, f"loom {label}", notes)


def _read_features(path: Path | None, n: int) -> pd.DataFrame:
    if path is None:
        raise IngestError("features/genes file not found next to the matrix; pass --features")
    rows = read_lines(path)
    if len(rows) == n + 1:
        rows = rows[1:]  # header line
    if len(rows) != n:
        raise IngestError(f"{path.name} has {len(rows)} rows but the matrix has {n} features")
    width = max(len(r) for r in rows)
    rows = [r + [""] * (width - len(r)) for r in rows]
    if width == 1:
        return pd.DataFrame({"gene_symbols": [r[0] for r in rows]}, index=[str(i) for i in range(n)])
    df = pd.DataFrame({"gene_ids": [r[0] for r in rows], "gene_symbols": [r[1] for r in rows]})
    if width >= 3:
        df["feature_types"] = [r[2] for r in rows]
    df.index = df.index.astype(str)
    return df


def _read_barcodes(path: Path | None, n: int) -> list[str]:
    if path is None:
        raise IngestError("barcodes file not found next to the matrix; pass --barcodes")
    rows = read_lines(path)
    if len(rows) == n + 1:
        rows = rows[1:]
    if len(rows) != n:
        raise IngestError(f"{path.name} has {len(rows)} rows but the matrix has {n} barcodes")
    return [r[0] for r in rows]


def load_mtx(unit: Unit, args, tmpdir: Path) -> Loaded:
    from scipy.io import mmread
    feats_path = Path(args.features) if args.features else unit.extras.get("features")
    bcs_path = Path(args.barcodes) if args.barcodes else unit.extras.get("barcodes")
    with (gzip.open(unit.path, "rb") if is_gzip(unit.path) else open(unit.path, "rb")) as fh:
        M = mmread(fh)
    M = sp.csr_matrix(M)
    nf = sum(1 for _ in open_text(feats_path)) if feats_path else None
    nb = sum(1 for _ in open_text(bcs_path)) if bcs_path else None
    r, c = M.shape
    notes = []

    def fits(n_lines, dim):  # a file may carry one header line
        return n_lines is not None and n_lines in (dim, dim + 1)

    # 10x convention is features x barcodes; some tools write the transpose.
    if args.orientation == "cells_x_genes" or (
            args.orientation == "auto" and not fits(nf, r) and fits(nb, r) and fits(nf, c)):
        M = M.T.tocsr()
        notes.append("matrix stored cells x genes; transposed")
        r, c = M.shape
    var = _read_features(feats_path, r)
    obs_names = _read_barcodes(bcs_path, c)
    X = M.T.tocsr().astype(np.float32)
    adata = ad.AnnData(X=X, obs=pd.DataFrame(index=pd.Index(obs_names, dtype=str)), var=var)
    adata = _keep_gene_expression(adata, notes)
    return Loaded(adata, f"mtx {unit.path.name}", notes)


def _keep_gene_expression(adata: ad.AnnData, notes: list) -> ad.AnnData:
    if "feature_types" in adata.var:
        ft = adata.var["feature_types"].astype(str)
        if (ft != "Gene Expression").any() and (ft == "Gene Expression").any():
            n_drop = int((ft != "Gene Expression").sum())
            notes.append(f"dropped {n_drop} non-'Gene Expression' features ({', '.join(sorted(set(ft) - {'Gene Expression'}))})")
            adata = adata[:, (ft == "Gene Expression").to_numpy()].copy()
    return adata


def load_10x_h5(unit: Unit, args, tmpdir: Path) -> Loaded:
    import h5py
    path = gunzip_to(unit.path, tmpdir) if is_gzip(unit.path) else unit.path
    dec = lambda a: [x.decode() if isinstance(x, bytes) else str(x) for x in a]  # noqa: E731
    with h5py.File(path, "r") as f:
        if "matrix" in f:
            g = f["matrix"]
            feats = g["features"]
            var = pd.DataFrame({"gene_ids": dec(feats["id"][:]), "gene_symbols": dec(feats["name"][:])})
            if "feature_type" in feats:
                var["feature_types"] = dec(feats["feature_type"][:])
            if "genome" in feats:
                var["genome"] = dec(feats["genome"][:])
        else:
            genome = list(f.keys())[0]
            g = f[genome]
            var = pd.DataFrame({"gene_ids": dec(g["genes"][:]), "gene_symbols": dec(g["gene_names"][:])})
        shape = tuple(g["shape"][:])
        M = sp.csc_matrix((g["data"][:], g["indices"][:], g["indptr"][:]), shape=shape)
        barcodes = dec(g["barcodes"][:])
    var.index = var.index.astype(str)
    adata = ad.AnnData(X=M.T.tocsr().astype(np.float32), obs=pd.DataFrame(index=pd.Index(barcodes, dtype=str)), var=var)
    notes = []
    adata = _keep_gene_expression(adata, notes)
    return Loaded(adata, "10x h5 matrix", notes)


def load_rds(unit: Unit, args, tmpdir: Path) -> Loaded:
    rscript = args.rscript or shutil.which("Rscript")
    if not rscript:
        raise IngestError("Rscript not found. Install R (base R is enough; Seurat is NOT required) or pass --rscript")
    outdir = Path(tempfile.mkdtemp(prefix="rds_", dir=tmpdir))
    cmd = [rscript, "--vanilla", str(R_EXPORTER), str(unit.path), str(outdir), args.assay or "", "1" if args.allow_non_integer else "0"]
    log("running " + " ".join(shlex.quote(c) for c in cmd))
    proc = subprocess.run(cmd, capture_output=True, text=True)
    r_notes = [ln.replace("[export_rds] ", "") for ln in proc.stderr.splitlines() if ln.startswith("[export_rds]")]
    for ln in r_notes:
        log("R: " + ln)
    if proc.returncode != 0:
        tail = "\n".join(proc.stderr.strip().splitlines()[-8:])
        raise IngestError(f"R export failed for {unit.path.name}:\n{tail}")
    manifest = pd.read_csv(outdir / "manifest.tsv", sep="\t", dtype={"assay": str, "layer": str}, keep_default_na=False)
    pieces = []
    for row in manifest.itertuples():
        a = np.fromfile(outdir / f"{row.tag}_a.bin", dtype="<i4")
        b = np.fromfile(outdir / f"{row.tag}_b.bin", dtype="<i4")
        x = np.fromfile(outdir / f"{row.tag}_x.bin", dtype="<f8").astype(np.float32)
        shape = (int(row.nrow), int(row.ncol))  # features x cells
        if row.format == "csc":
            M = sp.csc_matrix((x, a, b), shape=shape)
        elif row.format == "csr":
            M = sp.csr_matrix((x, a, b), shape=shape)
        else:
            M = sp.coo_matrix((x, (a, b)), shape=shape)
        feats = (outdir / f"{row.tag}_features.txt").read_text().splitlines()
        cells = (outdir / f"{row.tag}_cells.txt").read_text().splitlines()
        pieces.append(ad.AnnData(X=M.T.tocsr(), obs=pd.DataFrame(index=pd.Index(cells, dtype=str)),
                                 var=pd.DataFrame(index=pd.Index(feats, dtype=str))))
    if len(pieces) == 1:
        adata = pieces[0]
    else:
        adata = ad.concat(pieces, join="outer", merge="first")
        r_notes.append(f"joined {len(pieces)} split layers ({', '.join(manifest['layer'])})")
    adata.obs_names = adata.obs_names.astype(str)
    if (outdir / "obs.csv").exists():
        meta = pd.read_csv(outdir / "obs.csv", index_col=0, low_memory=False)
        meta.index = meta.index.astype(str)
        in_both = meta.index.intersection(adata.obs_names)
        if len(in_both) < len(meta):
            r_notes.append(f"WARNING: {len(meta) - len(in_both)} meta.data cells have no counts column")
        if len(in_both) < adata.n_obs:
            r_notes.append(f"kept the {len(in_both)} cells listed in meta.data; dropped {adata.n_obs - len(in_both)} "
                           "count columns without metadata (e.g. Seurat v2 @raw.data keeps pre-filter cells)")
        order = meta.index[meta.index.isin(adata.obs_names)]
        adata = adata[order].copy()
        adata.obs = meta.loc[order].copy()
    if (outdir / "var.csv").exists():
        vmeta = pd.read_csv(outdir / "var.csv", index_col=0, low_memory=False)
        vmeta.index = vmeta.index.astype(str)
        vmeta = vmeta.reindex(adata.var_names)
        adata.var = pd.concat([adata.var, vmeta], axis=1)
    src = "; ".join(f"{r.assay}/{r.layer}" for r in manifest.itertuples())
    notes_txt = (outdir / "notes.txt").read_text().splitlines()
    shutil.rmtree(outdir, ignore_errors=True)
    return Loaded(adata, f"rds {src} ({notes_txt[0] if notes_txt else 'R'})", r_notes)


# ---------------------------------------------------------- dense tables --

def _sniff_sep(path: Path, sep: str | None) -> str:
    if sep:
        return {"tab": "\t", "\\t": "\t", "comma": ","}.get(sep, sep)
    name = strip_gz(path.name.lower())
    if name.endswith(".csv"):
        return ","
    if name.endswith((".tsv", ".tab")):
        return "\t"
    with open_text(path) as fh:
        line = fh.readline()
    for cand in ("\t", ",", ";", " "):
        if line.count(cand) >= 1:
            return cand
    return "\t"


def label_scores(labels) -> dict:
    labels = [str(x) for x in labels[:20000]]
    n = max(len(labels), 1)
    marker = sum(1 for x in labels if x in MARKER_GENES)
    ens = sum(1 for x in labels if GENE_ID_RE.match(x)) / n
    bc = sum(1 for x in labels if BARCODE_RE.search(x)) / n
    mt = sum(1 for x in labels if x.upper().startswith("MT-")) / n
    return {"marker_genes": marker, "ensembl_frac": ens, "barcode_frac": bc, "mt_frac": mt}


def decide_orientation(row_labels, col_labels, metadata: pd.DataFrame | None, forced: str) -> tuple[str, str]:
    """Return ('genes_x_cells'|'cells_x_genes', reason)."""
    if forced != "auto":
        return forced, "set by --orientation"
    if metadata is not None:
        rmatch = best_key_match(pd.Index(row_labels), metadata)[0]
        cmatch = best_key_match(pd.Index(col_labels), metadata)[0]
        if max(rmatch, cmatch) > 0 and rmatch != cmatch:
            return ("cells_x_genes", f"{rmatch} row labels match metadata (vs {cmatch} column labels)") if rmatch > cmatch \
                else ("genes_x_cells", f"{cmatch} column labels match metadata (vs {rmatch} row labels)")
    rs, cs = label_scores(row_labels), label_scores(col_labels)

    def geneness(s):
        return s["marker_genes"] + 100 * s["ensembl_frac"] + 100 * s["mt_frac"]

    rg, cg = geneness(rs), geneness(cs)
    if rg > 0 and cg == 0:
        return "genes_x_cells", f"row labels look like genes ({rs})"
    if cg > 0 and rg == 0:
        return "cells_x_genes", f"column labels look like genes ({cs})"
    if cs["barcode_frac"] > 0.5 and rs["barcode_frac"] < 0.1:
        return "genes_x_cells", "column labels look like cell barcodes"
    if rs["barcode_frac"] > 0.5 and cs["barcode_frac"] < 0.1:
        return "cells_x_genes", "row labels look like cell barcodes"
    raise IngestError("cannot tell whether rows or columns are genes. Row labels e.g. "
                      f"{list(row_labels[:3])}, column labels e.g. {list(col_labels[:3])}. Pass --orientation genes_x_cells or cells_x_genes.")


def load_dense(unit: Unit, args, tmpdir: Path, metadata: pd.DataFrame | None) -> Loaded:
    sep = _sniff_sep(unit.path, args.sep)
    with open_text(unit.path) as fh:
        reader = csv.reader(fh, delimiter=sep)
        header = next(reader)
        first = next(reader)
    notes = []
    if len(header) == len(first) - 1:  # R write.table style: no corner cell
        header = [""] + header
        notes.append("header has no corner cell (R-style); first column used as row names")
    elif len(header) != len(first):
        raise IngestError(f"header has {len(header)} fields but first row has {len(first)}; check --sep")
    names = ["__rowname__"] + [h if h else f"col{i}" for i, h in enumerate(header[1:], 1)]
    chunks, row_labels, annot_parts = [], [], []
    numeric_cols = None
    for chunk in pd.read_csv(unit.path, sep=sep, header=None, skiprows=1, names=names, index_col=0,
                             chunksize=args.chunksize, low_memory=False, compression="infer"):
        if numeric_cols is None:
            numeric_cols = [c for c in chunk.columns if pd.api.types.is_numeric_dtype(chunk[c])]
            non_numeric = [c for c in chunk.columns if c not in numeric_cols]
            if non_numeric:
                notes.append(f"non-numeric columns kept as annotation: {non_numeric[:10]}")
        vals = chunk[numeric_cols].apply(pd.to_numeric, errors="coerce").to_numpy(dtype=np.float32)
        if np.isnan(vals).any():
            notes.append("WARNING: NaN values in the matrix were set to 0")
            vals = np.nan_to_num(vals, nan=0.0)
        chunks.append(sp.csr_matrix(vals))
        row_labels.extend(chunk.index.astype(str))
        if len(numeric_cols) < chunk.shape[1]:
            annot_parts.append(chunk.drop(columns=numeric_cols))
    if not chunks:
        raise IngestError(f"{unit.path.name} has no data rows")
    M = sp.vstack(chunks).tocsr()
    col_labels = [str(c) for c in numeric_cols]
    annot = pd.concat(annot_parts) if annot_parts else None
    orient, why = decide_orientation(row_labels, col_labels, metadata, args.orientation)
    notes.append(f"orientation {orient}: {why}")
    if orient == "genes_x_cells":
        X = M.T.tocsr()
        var = annot.reset_index(drop=True) if annot is not None else pd.DataFrame(index=range(len(row_labels)))
        var.index = pd.Index(row_labels, dtype=str)
        obs = pd.DataFrame(index=pd.Index(col_labels, dtype=str))
    else:
        X = M
        obs = annot.reset_index(drop=True) if annot is not None else pd.DataFrame(index=range(len(row_labels)))
        obs.index = pd.Index(row_labels, dtype=str)
        var = pd.DataFrame(index=pd.Index(col_labels, dtype=str))
    var.index.name = None
    obs.index.name = None
    return Loaded(ad.AnnData(X=X, obs=obs, var=var), f"dense text ({'tab' if sep == chr(9) else repr(sep)}-separated) {orient}", notes)


LOADERS = {"h5ad": load_h5ad, "loom": load_loom, "mtx": load_mtx, "10x_h5": load_10x_h5, "rds": load_rds}


# =============================================================== metadata ==

def read_table(path: Path, sep: str | None = None) -> pd.DataFrame:
    s = _sniff_sep(path, sep)
    with open_text(path) as fh:
        reader = csv.reader(fh, delimiter=s)
        header = next(reader)
        try:
            first = next(reader)
        except StopIteration:
            first = header
    if len(header) == len(first) - 1:
        df = pd.read_csv(path, sep=s, low_memory=False, compression="infer")  # pandas uses col 0 as index
    else:
        df = pd.read_csv(path, sep=s, low_memory=False, compression="infer", index_col=False)
    return df


KEY_TRANSFORMS: list[tuple[str, Callable[[str], str]]] = [
    ("exact", lambda s: s),
    ("strip '-N' suffix", lambda s: re.sub(r"-\d+$", "", s)),
    ("barcode after last separator", lambda s: re.split(r"[_:#|]", s)[-1]),
    ("barcode after last separator, strip '-N'", lambda s: re.sub(r"-\d+$", "", re.split(r"[_:#|]", s)[-1])),
    ("text before first separator", lambda s: re.split(r"[_:#|]", s)[0]),
]


def metadata_key_candidates(meta: pd.DataFrame, index_col: str | None) -> list[tuple[str, pd.Index]]:
    if index_col:
        if index_col not in meta.columns:
            raise IngestError(f"--metadata-index-col '{index_col}' not in metadata columns {list(meta.columns)[:20]}")
        return [(index_col, pd.Index(meta[index_col].astype(str)))]
    cands = []
    if not isinstance(meta.index, pd.RangeIndex):
        cands.append(("<index>", pd.Index(meta.index.astype(str))))
    for c in meta.columns:
        col = meta[c]
        if (col.dtype == object or pd.api.types.is_string_dtype(col)) and col.is_unique:
            cands.append((str(c), pd.Index(col.astype(str))))
    return cands


def best_key_match(obs_names: pd.Index, meta: pd.DataFrame, index_col: str | None = None):
    """Find the metadata key column + transform giving the most one-to-one matches.

    Returns (n_matched, column, transform_name, mapping obs_name -> metadata row position).
    """
    best = (0, None, None, None)
    obs_names = pd.Index(obs_names.astype(str))
    for col, keys in metadata_key_candidates(meta, index_col):
        for tname, fn in KEY_TRANSFORMS:
            ok = obs_names.map(fn)
            mk = keys.map(fn)
            if not mk.is_unique or not ok.is_unique:
                continue
            pos = pd.Index(mk).get_indexer(ok)
            n = int((pos >= 0).sum())
            if n > best[0]:
                best = (n, col, tname, pos)
    return best


def attach_cell_metadata(adata: ad.AnnData, meta: pd.DataFrame, args, report: dict) -> ad.AnnData:
    if args.metadata_barcode_col and args.metadata_sample_col:
        meta = meta.copy()
        meta["__key__"] = meta[args.metadata_sample_col].astype(str) + "_" + meta[args.metadata_barcode_col].astype(str)
        index_col = "__key__"
    else:
        index_col = args.metadata_index_col
    n, col, tname, pos = best_key_match(adata.obs_names, meta, index_col)
    frac_meta = n / max(len(meta), 1)
    frac_cells = n / max(adata.n_obs, 1)
    report["cell_metadata"] = {
        "file": str(args.metadata), "rows": int(len(meta)), "columns": [str(c) for c in meta.columns if c != "__key__"],
        "key_column": col, "key_transform": tname, "matched": n,
        "frac_metadata_rows_matched": round(frac_meta, 4), "frac_cells_matched": round(frac_cells, 4),
    }
    if n == 0 or frac_meta < args.min_metadata_match:
        ex_obs = list(adata.obs_names[:3])
        ex_meta = list(meta.index[:3]) if not isinstance(meta.index, pd.RangeIndex) else meta.iloc[:3, 0].tolist()
        raise IngestError(
            f"only {n}/{len(meta)} metadata rows ({frac_meta:.1%}) matched a cell. Cell names e.g. {ex_obs}; "
            f"metadata keys e.g. {ex_meta}. Use --metadata-index-col, or --metadata-sample-col with "
            "--metadata-barcode-col, or lower --min-metadata-match if the metadata genuinely covers fewer cells.")
    log(f"metadata: matched {n} cells via column '{col}' ({tname}); {frac_cells:.1%} of cells annotated")
    meta_cols = meta.drop(columns=["__key__"], errors="ignore").reset_index(drop=True)
    aligned = meta_cols.reindex(pos)  # pos == -1 (no match) -> all-NaN row
    aligned.index = adata.obs_names
    clash = [c for c in aligned.columns if c in adata.obs.columns]
    aligned = aligned.rename(columns={c: f"{c}_meta" for c in clash})
    adata.obs = pd.concat([adata.obs, aligned], axis=1)
    if frac_cells < 1:
        if args.keep_only_annotated:
            adata = adata[pos >= 0].copy()
            report["cell_metadata"]["dropped_unannotated_cells"] = int((pos < 0).sum())
            log(f"dropped {(pos < 0).sum()} cells without metadata (--keep-only-annotated)")
        else:
            report.setdefault("warnings", []).append(
                f"{(pos < 0).sum()} cells ({1 - frac_cells:.1%}) have no row in the metadata; kept with NA "
                "(use --keep-only-annotated to drop them, e.g. when the authors' metadata lists only QC-passing cells)")
    return adata


def attach_sample_metadata(adata: ad.AnnData, path: Path, args, report: dict, sample_col: str) -> ad.AnnData:
    sm = read_table(path, args.sep)
    key = args.sample_metadata_key or sm.columns[0]
    if key not in sm.columns:
        raise IngestError(f"--sample-metadata-key '{key}' not in {list(sm.columns)}")
    sm[key] = sm[key].astype(str)
    samples = adata.obs[sample_col].astype(str).unique()
    mapping = {}
    for s in samples:
        if s in set(sm[key]):
            mapping[s] = s
            continue
        tokens = set(re.split(r"[_\-. ]", s))
        hits = [k for k in sm[key] if k in tokens or s.startswith(k + "_") or s.startswith(k)]
        if len(hits) == 1:
            mapping[s] = hits[0]
    unmatched = [s for s in samples if s not in mapping]
    report["sample_metadata"] = {"file": str(path), "key": key, "samples": len(samples), "matched": len(mapping),
                                 "unmatched_samples": unmatched}
    if unmatched:
        report.setdefault("warnings", []).append(f"samples without sample-metadata rows: {unmatched}")
    sm_idx = sm.drop_duplicates(key).set_index(key)
    keys = adata.obs[sample_col].astype(str).map(mapping)
    add = sm_idx.reindex(keys.to_numpy())
    add.index = adata.obs_names
    clash = [c for c in add.columns if c in adata.obs.columns]
    add = add.rename(columns={c: f"{c}_sample" for c in clash})
    adata.obs = pd.concat([adata.obs, add], axis=1)
    return adata


# ============================================================ final steps ==

def sanitize_frame(df: pd.DataFrame, what: str, report: dict) -> pd.DataFrame:
    df = df.copy()
    new_cols, seen = [], set()
    for c in df.columns:
        n = str(c).replace("/", "_") or "unnamed"
        base, i = n, 1
        while n in seen:
            n = f"{base}_{i}"; i += 1
        seen.add(n); new_cols.append(n)
    df.columns = new_cols
    for c in df.columns:
        col = df[c]
        if isinstance(col.dtype, pd.CategoricalDtype):
            if not all(isinstance(x, str) for x in col.cat.categories):
                df[c] = col.astype(str).where(col.notna(), np.nan)
            continue
        if col.dtype == object or pd.api.types.is_string_dtype(col):
            nonnull = col.dropna()
            if not all(isinstance(x, str) for x in nonnull):
                df[c] = col.map(lambda x: x if pd.isna(x) else str(x)) if len(nonnull) else col.astype(object)
            if col.isna().all():
                df[c] = pd.Series([np.nan] * len(col), index=col.index, dtype=float)
    df.index = df.index.astype(str)
    return df


def choose_var_names(adata: ad.AnnData, mode: str, notes: list) -> None:
    var = adata.var
    default_index = list(var.index[:5]) == [str(i) for i in range(min(5, len(var)))]
    if "gene_symbols" in var and "gene_ids" in var:
        use = "gene_symbols" if mode == "symbol" else "gene_ids"
        adata.var_names = pd.Index(var[use].astype(str))
    elif "gene_symbols" in var and default_index:
        adata.var_names = pd.Index(var["gene_symbols"].astype(str))
    if not adata.var_names.is_unique:
        n = int(adata.var_names.duplicated().sum())
        adata.var_names_make_unique()
        notes.append(f"{n} duplicated gene names made unique with -1, -2 suffixes")


def qc_summary(adata: ad.AnnData) -> dict:
    X = adata.X
    tot = np.asarray(X.sum(axis=1)).ravel()
    ngenes = np.diff(X.indptr) if sp.isspmatrix_csr(X) or isinstance(X, sp.csr_array) else np.asarray((X > 0).sum(axis=1)).ravel()
    mt = adata.var_names.str.upper().str.startswith("MT-")
    mt_frac = (np.asarray(X[:, mt].sum(axis=1)).ravel() / np.maximum(tot, 1)) if mt.any() else None
    out = {
        "n_cells": int(adata.n_obs), "n_genes": int(adata.n_vars), "nnz": int(X.nnz),
        "median_counts_per_cell": float(np.median(tot)) if tot.size else 0.0,
        "median_genes_per_cell": float(np.median(ngenes)) if tot.size else 0.0,
        "min_counts_per_cell": float(tot.min()) if tot.size else 0.0,
        "frac_cells_lt_100_counts": float(np.mean(tot < 100)) if tot.size else 0.0,
        "zero_count_cells": int((tot == 0).sum()),
        "n_mt_genes": int(mt.sum()),
        "median_pct_mt": float(np.median(mt_frac) * 100) if mt_frac is not None else None,
    }
    return out


def write_report(outdir: Path, result: dict, adata: ad.AnnData) -> None:
    q = result["summary"]
    lines = [
        "# scrna-ingest report", "",
        f"**Date**: {result['timestamp']}  ",
        f"**Output**: `{result['output_h5ad']}`  ",
        f"**Inputs**: {', '.join('`' + i + '`' for i in result['inputs'])}", "",
        "## Result", "",
        "| Metric | Value |", "|---|---|",
        f"| Cells | {q['n_cells']:,} |", f"| Genes | {q['n_genes']:,} |", f"| Non-zero entries | {q['nnz']:,} |",
        f"| Median counts / cell | {q['median_counts_per_cell']:.0f} |",
        f"| Median genes / cell | {q['median_genes_per_cell']:.0f} |",
        f"| Cells with < 100 counts | {q['frac_cells_lt_100_counts']:.1%} |",
        f"| Median % mitochondrial | {q['median_pct_mt']:.2f} |" if q["median_pct_mt"] is not None else "| Median % mitochondrial | no MT- genes found |",
        f"| Counts integer-valued | {result['counts_check']['integer']} ({describe_stats(result['counts_check'])}) |",
        "", "## Inputs and count sources", "",
        "| Sample | File | Format | Cells | Genes | Count source |", "|---|---|---|---|---|---|",
    ]
    for u in result["units"]:
        lines.append(f"| {u['sample_id']} | `{Path(u['path']).name}` | {u['format']} | {u['n_cells']:,} | {u['n_genes']:,} | {u['counts_source']} |")
    lines += ["", "## Metadata", ""]
    if "cell_metadata" in result:
        cm = result["cell_metadata"]
        lines.append(f"- Cell metadata `{Path(cm['file']).name}`: {cm['matched']:,}/{cm['rows']:,} rows matched "
                     f"(key `{cm['key_column']}`, transform '{cm['key_transform']}'); {cm['frac_cells_matched']:.1%} of cells annotated.")
    if "sample_metadata" in result:
        sm = result["sample_metadata"]
        lines.append(f"- Sample metadata `{Path(sm['file']).name}`: {sm['matched']}/{sm['samples']} samples matched on `{sm['key']}`.")
    lines += ["", "| obs column | dtype | unique | missing |", "|---|---|---|---|"]
    for c in adata.obs.columns[:80]:
        col = adata.obs[c]
        lines.append(f"| {c} | {col.dtype} | {col.nunique(dropna=True):,} | {int(col.isna().sum()):,} |")
    if len(adata.obs.columns) > 80:
        lines.append(f"| ... {len(adata.obs.columns) - 80} more | | | |")
    lines += ["", f"var columns: {', '.join(map(str, adata.var.columns)) or '(none)'}", ""]
    if result.get("notes"):
        lines += ["## Processing notes", ""] + [f"- {n}" for n in result["notes"]] + [""]
    if result.get("warnings"):
        lines += ["## Warnings", ""] + [f"- **{w}**" for w in result["warnings"]] + [""]
    lines += ["## Next steps", "",
              "Counts are unfiltered and unnormalised. Run QC (cell/gene filters, doublets, ambient RNA), "
              "normalisation and annotation downstream, e.g. with the `scrna-orchestrator` skill.", "",
              "*Research tool. Not a medical device.*", ""]
    (outdir / "report.md").write_text("\n".join(lines))


def build_demo(demo_dir: Path) -> list[str]:
    """Write a synthetic two-sample GEO-style MTX dataset + metadata; return CLI args."""
    from scipy.io import mmwrite
    rng = np.random.default_rng(42)
    demo_dir.mkdir(parents=True, exist_ok=True)
    genes = ["MALAT1", "GAPDH", "ACTB", "SNAP25", "GFAP", "PLP1", "MT-CO1", "MT-ND1"] + [f"SYNGENE{i}" for i in range(192)]
    ids = [f"ENSG{100000 + i:011d}" for i in range(len(genes))]
    rows = []
    for s, n in (("GSM0000001_AD1", 120), ("GSM0000002_CTRL1", 80)):
        M = sp.random(len(genes), n, density=0.15, random_state=rng, data_rvs=lambda k: rng.poisson(3, k) + 1).tocoo()
        with gzip.open(demo_dir / f"{s}_matrix.mtx.gz", "wb") as fh:
            mmwrite(fh, M.astype(np.int64))
        bcs = ["".join(rng.choice(list("ACGT"), 16)) + "-1" for _ in range(n)]
        with gzip.open(demo_dir / f"{s}_barcodes.tsv.gz", "wt") as fh:
            fh.write("\n".join(bcs) + "\n")
        with gzip.open(demo_dir / f"{s}_features.tsv.gz", "wt") as fh:
            fh.write("\n".join(f"{i}\t{g}\tGene Expression" for i, g in zip(ids, genes)) + "\n")
        for b in bcs[: int(n * 0.95)]:
            rows.append({"cell": f"{s}_{b}", "cell_type": rng.choice(["Ex", "In", "Ast", "Oli", "Mic"])})
    meta_dir = demo_dir.parent / "demo_metadata"
    meta_dir.mkdir(exist_ok=True)
    pd.DataFrame(rows).to_csv(meta_dir / "synthetic_cell_metadata.csv", index=False)
    pd.DataFrame({"geo_accession": ["GSM0000001", "GSM0000002"], "diagnosis": ["AD", "Control"],
                  "sex": ["F", "M"], "age": [84, 79]}).to_csv(meta_dir / "synthetic_sample_metadata.tsv", sep="\t", index=False)
    return ["--input", str(demo_dir), "--metadata", str(meta_dir / "synthetic_cell_metadata.csv"),
            "--sample-metadata", str(meta_dir / "synthetic_sample_metadata.tsv")]


# =================================================================== main ==

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="scrna_ingest.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    io_ = p.add_argument_group("input / output")
    io_.add_argument("--input", "-i", action="append", default=[], help="file or directory; repeat for several samples")
    io_.add_argument("--sample-id", action="append", default=[], help="sample id per --input (same order); default from file names")
    io_.add_argument("--format", default="auto", choices=["auto", "h5ad", "rds", "mtx", "10x_h5", "loom", "dense"])
    io_.add_argument("--output", "-o", required=True, help="output directory")
    io_.add_argument("--name", default="counts.h5ad", help="output file name (default counts.h5ad)")
    io_.add_argument("--tmpdir", help="scratch for decompression (default: <output>/.tmp; needs space for an uncompressed h5ad.gz)")
    io_.add_argument("--demo", action="store_true", help="run on a synthetic two-sample MTX dataset")
    md = p.add_argument_group("metadata")
    md.add_argument("--metadata", help="per-cell metadata / covariates table (CSV/TSV)")
    md.add_argument("--metadata-index-col", help="metadata column holding cell ids (default: auto)")
    md.add_argument("--metadata-sample-col", help="with --metadata-barcode-col: build key '<sample>_<barcode>'")
    md.add_argument("--metadata-barcode-col")
    md.add_argument("--min-metadata-match", type=float, default=0.9, help="min fraction of metadata rows that must match cells (default 0.9)")
    md.add_argument("--keep-only-annotated", action="store_true", help="drop cells absent from --metadata")
    md.add_argument("--sample-metadata", help="per-sample table joined on sample id (e.g. GEO GSM characteristics)")
    md.add_argument("--sample-metadata-key", help="sample id column in --sample-metadata (default: first column)")
    fm = p.add_argument_group("format-specific")
    fm.add_argument("--counts-source", help="h5ad/loom: X | raw | layers/<name> (default: auto-detect integer matrix)")
    fm.add_argument("--assay", help="rds: Seurat assay / SCE assay name (default RNA, then active assay)")
    fm.add_argument("--rscript", help="path to Rscript (rds inputs)")
    fm.add_argument("--orientation", default="auto", choices=["auto", "genes_x_cells", "cells_x_genes"], help="dense/mtx matrix orientation")
    fm.add_argument("--sep", help="delimiter for dense text / metadata (default from extension)")
    fm.add_argument("--chunksize", type=int, default=2000, help="rows per chunk when reading dense text")
    fm.add_argument("--features", help="mtx: features/genes file (default: found next to the matrix)")
    fm.add_argument("--barcodes", help="mtx: barcodes file (default: found next to the matrix)")
    op = p.add_argument_group("options")
    op.add_argument("--var-names", default="symbol", choices=["symbol", "id"], help="use gene symbols or ids as var_names when both exist")
    op.add_argument("--allow-non-integer", action="store_true", help="accept non-integer values (ambient-corrected counts); never use for log-normalised data")
    op.add_argument("--keep-obsm", action="store_true", help="h5ad: carry obsm embeddings (UMAP, PCA) through")
    op.add_argument("--no-sample-prefix", action="store_true", help="do not prefix cell ids with sample id when combining samples")
    return p


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    args = build_parser().parse_args(argv)
    outdir = Path(args.output).resolve()
    outdir.mkdir(parents=True, exist_ok=True)
    if args.demo:
        argv += build_demo(outdir / "demo_inputs")
        args = build_parser().parse_args(argv)
    if not args.input:
        build_parser().error("--input is required (or --demo)")
    tmpdir = Path(args.tmpdir) if args.tmpdir else outdir / ".tmp"
    tmpdir.mkdir(parents=True, exist_ok=True)
    try:
        return _run(args, argv, outdir, tmpdir)
    except IngestError as e:
        log(f"ERROR: {e}")
        return 2
    finally:
        if not args.tmpdir:
            shutil.rmtree(tmpdir, ignore_errors=True)


def _run(args, argv, outdir: Path, tmpdir: Path) -> int:
    started = _dt.datetime.now().isoformat(timespec="seconds")
    if args.sample_id and len(args.sample_id) != len(args.input):
        raise IngestError("--sample-id must be given once per --input")
    units: list[Unit] = []
    for i, inp in enumerate(args.input):
        units += expand_input(Path(inp).expanduser().resolve(), args.format, args.sample_id[i] if args.sample_id else None)
    ids = [u.sample_id for u in units]
    if len(set(ids)) != len(ids):
        for i, u in enumerate(units):
            u.sample_id = f"{u.sample_id}_{i + 1}" if ids.count(u.sample_id) > 1 else u.sample_id
    log(f"{len(units)} input unit(s): " + ", ".join(f"{u.sample_id} [{u.fmt}]" for u in units))

    metadata = read_table(Path(args.metadata), args.sep) if args.metadata else None
    report: dict = {"warnings": [], "notes": []}
    loaded = []
    for u in units:
        log(f"loading {u.path} as {u.fmt}")
        lo = load_dense(u, args, tmpdir, metadata) if u.fmt == "dense" else LOADERS[u.fmt](u, args, tmpdir)
        a = lo.adata
        if not sp.issparse(a.X):
            a.X = to_csr(a.X)
        a.X = a.X.astype(np.float32)
        st = count_stats(a.X)
        if not st["integer"]:
            msg = f"{u.sample_id}: matrix is not raw integer counts ({describe_stats(st)})"
            if not args.allow_non_integer:
                raise IngestError(msg + ". Look for a raw-count matrix, or pass --allow-non-integer for ambient-corrected counts.")
            report["warnings"].append(msg + "; kept because --allow-non-integer")
        report["notes"] += [f"{u.sample_id}: {n}" for n in lo.notes]
        report["warnings"] += [f"{u.sample_id}: {n}" for n in lo.notes if n.startswith("WARNING")]
        choose_var_names(a, args.var_names, report["notes"])
        a.obs_names = a.obs_names.astype(str)
        if not a.obs_names.is_unique:
            report["notes"].append(f"{u.sample_id}: {int(a.obs_names.duplicated().sum())} duplicated cell ids made unique")
            a.obs_names_make_unique()
        loaded.append((u, lo))

    sample_col = "sample_id"
    if any(sample_col in lo.adata.obs.columns for _, lo in loaded):
        sample_col = "ingest_sample_id"
    pieces = []
    for u, lo in loaded:
        a = lo.adata
        a.obs[sample_col] = u.sample_id
        a.obs["source_file"] = u.path.name
        if len(loaded) > 1 and not args.no_sample_prefix:
            a.obs_names = [f"{u.sample_id}_{b}" for b in a.obs_names]
        pieces.append(a)
    if len(pieces) == 1:
        adata = pieces[0]
    else:
        gene_sets = [set(p.var_names) for p in pieces]
        if any(g != gene_sets[0] for g in gene_sets):
            union, inter = set().union(*gene_sets), set.intersection(*gene_sets)
            report["warnings"].append(f"samples have different gene sets ({len(inter)} shared, {len(union)} total); "
                                      "outer join fills absent genes with 0")
        adata = ad.concat(pieces, join="outer", merge="same", fill_value=0)
        if not adata.obs_names.is_unique:
            adata.obs_names_make_unique()
            report["warnings"].append("duplicate cell ids across samples made unique (consider removing --no-sample-prefix)")
    if metadata is not None:
        adata = attach_cell_metadata(adata, metadata, args, report)
    if args.sample_metadata:
        adata = attach_sample_metadata(adata, Path(args.sample_metadata), args, report, sample_col)

    adata.obs = sanitize_frame(adata.obs, "obs", report)
    adata.var = sanitize_frame(adata.var, "var", report)
    adata.X = adata.X.tocsr().astype(np.float32)
    adata.X.sort_indices()

    summary = qc_summary(adata)
    final_stats = count_stats(adata.X)
    if summary["n_cells"] > 30000 and summary["frac_cells_lt_100_counts"] > 0.5:
        report["warnings"].append("over half the barcodes have < 100 counts: this looks like an UNFILTERED droplet matrix "
                                  "(raw_feature_bc_matrix). Run cell calling (EmptyDrops / CellBender) before QC.")
    if summary["zero_count_cells"]:
        report["notes"].append(f"{summary['zero_count_cells']} cells have zero total counts (kept; filter downstream)")

    out_h5ad = outdir / args.name
    provenance = {"tool": "scrna-ingest", "version": __version__, "timestamp": started,
                  "inputs": [str(u.path) for u in units], "counts_sources": {u.sample_id: lo.counts_source for u, lo in loaded},
                  "command": "python " + " ".join(shlex.quote(x) for x in [str(Path(__file__).resolve())] + argv)}
    adata.uns["scrna_ingest"] = json.dumps(provenance)
    adata.write_h5ad(out_h5ad, compression="gzip")
    log(f"wrote {out_h5ad} ({adata.n_obs} cells x {adata.n_vars} genes)")

    result = {
        "timestamp": started, "version": __version__, "output_h5ad": str(out_h5ad),
        "inputs": [str(Path(i).resolve()) for i in args.input],
        "units": [{"sample_id": u.sample_id, "path": str(u.path), "format": u.fmt, "counts_source": lo.counts_source,
                   "n_cells": int(lo.adata.n_obs), "n_genes": int(lo.adata.n_vars)} for u, lo in loaded],
        "summary": summary, "counts_check": final_stats,
        "obs_columns": [str(c) for c in adata.obs.columns], "var_columns": [str(c) for c in adata.var.columns],
        "sample_column": sample_col, **{k: v for k, v in report.items() if k in ("cell_metadata", "sample_metadata")},
        "notes": report["notes"], "warnings": list(dict.fromkeys(report["warnings"])),
    }
    (outdir / "result.json").write_text(json.dumps(result, indent=2, default=str))
    write_report(outdir, result, adata)

    rep = outdir / "reproducibility"
    rep.mkdir(exist_ok=True)
    (rep / "commands.sh").write_text("#!/usr/bin/env bash\nset -euo pipefail\n" + provenance["command"] + "\n")
    versions = {"python": platform.python_version(), "anndata": ad.__version__ if hasattr(ad, "__version__") else "",
                "numpy": np.__version__, "pandas": pd.__version__, "scipy": __import__("scipy").__version__,
                "platform": platform.platform()}
    if any(u.fmt == "rds" for u in units):
        try:
            versions["R"] = subprocess.run([args.rscript or "Rscript", "--version"], capture_output=True, text=True).stderr.splitlines()[0]
        except Exception:  # noqa: BLE001
            pass
    (rep / "environment.json").write_text(json.dumps(versions, indent=2))
    files = [out_h5ad, outdir / "result.json", outdir / "report.md"]
    (rep / "checksums.sha256").write_text("".join(f"{sha256(f)}  {f.relative_to(outdir)}\n" for f in files))
    for w in result["warnings"]:
        log("WARNING: " + w)
    log(f"report: {outdir / 'report.md'}")
    return 0


if __name__ == "__main__":
    with warnings.catch_warnings():
        # Library chatter (scipy spmatrix deprecation, anndata index coercion)
        # that says nothing about the user's data.
        warnings.filterwarnings("ignore", category=FutureWarning)
        warnings.filterwarnings("ignore", category=DeprecationWarning)
        warnings.filterwarnings("ignore", message="Transforming to str index")
        sys.exit(main())
