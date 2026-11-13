"""Step 01: extract what B4 needs from one team object, without loading the object.

Writes work/<tag>/: cells.parquet (per-cell keys, covariates, flags), genes.parquet (gene universe columns),
counts_{data,indices,indptr}.npy + counts_shape.json (raw counts CSR, compact dtypes), prepare_summary.json.
Reads obs and var with h5py, and layers/counts in chunks of 100M stored entries.
Usage: python scripts/01_prepare.py --tag EXC_custom
"""
import argparse
import json
import os
import sys

import h5py
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b4lib import OBJECTS, OUT, log  # noqa: E402
from h5obs import column_names, read_column, read_index  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--tag", required=True)
args = ap.parse_args()
tag = args.tag
pool, team, path, scol, dcol, lcol, proto = OBJECTS[tag]
W = f"{OUT}/work/{tag}"
os.makedirs(W, exist_ok=True)
summary = {"tag": tag, "path": path}


def harmonised_sample_id(tag, study, sample):
    """Copied from B1 (analyses/metadata_structure/scripts/common.py): object library ID -> harmonised sample_id."""
    s = str(sample)
    if tag == "EXC_custom":
        s = s.split(":", 1)[1]
        if study == "GSE243292":
            s = "S" + s.replace("sample", "")
        elif study == "GSE284141":
            s = "S%02d" % int(s.lstrip("S"))
        return f"{study}_{s}"
    rest = s.split("_", 1)[1]
    if study == "GSE243292" and not rest.startswith("S"):
        rest = "S" + rest
    if study == "GSE284141" and not rest.startswith("S"):
        rest = "S%02d" % int(rest)
    return f"{study}_{rest}"


with h5py.File(path, "r") as f:
    obs = f["obs"]
    cols = column_names(obs)
    want = [scol, dcol, lcol, "batch", "pct_counts_mt", "cc_diff", "total_counts",
            "cluster", "leiden_r1", "cell_type", "cell_state", "cell_class", "qc_recommended_keep",
            "leiden_int_r1.0", "cl_id", "cell_type_coarse"]
    have = [c for c in want if c in cols]
    summary["obs_columns_read"] = have
    df = pd.DataFrame({c: read_column(obs, c) for c in have})
    df.index = read_index(obs)
    log("obs read", df.shape)
    var = f["var"]
    vcols = column_names(var)
    vidx = read_index(var)
    genes = pd.DataFrame(index=pd.Index(vidx, name="gene"))
    genes["symbol"] = read_column(var, "symbol") if "symbol" in vcols else vidx
    for c in vcols:
        for pre in ("present_in_", "measured_", "present_"):
            if c.startswith(pre) and c[len(pre):].startswith("GSE"):
                genes[f"present_{c[len(pre):]}"] = np.array([v in ("true", "True", "1", "1.0") for v in read_column(var, c)])
        if c in ("mt", "ribo", "hb", "sex"):
            genes[c] = np.array([v in ("true", "True", "1", "1.0") for v in read_column(var, c)])
    summary["gene_columns"] = list(genes.columns)
    summary["presence_per_study"] = {c: int(genes[c].sum()) for c in genes.columns if c.startswith("present_")}
    log("var read", genes.shape, summary["presence_per_study"])

    # --- counts
    g = f["layers"]["counts"]
    shape = tuple(int(x) for x in g.attrs["shape"])
    dset, iset, pset = g["data"], g["indices"], g["indptr"]
    summary["counts_compression"] = str(dset.compression)
    nnz = dset.shape[0]
    indptr = pset[...].astype(np.int64)
    assert indptr[-1] == nnz, (indptr[-1], nnz)
    idx_dtype = np.uint16 if shape[1] <= 65535 else np.int32
    # first pass decides the data dtype: uint16 if every count is an integer <= 65535
    chunk = 100_000_000
    mx, nonint = 0.0, 0
    for s in range(0, nnz, chunk):
        d = dset[s:s + chunk]
        mx = max(mx, float(d.max()))
        nonint += int((d != np.round(d)).sum())
    summary["counts_max"] = mx
    summary["counts_nonint_entries"] = nonint
    data_dtype = np.uint16 if (mx <= 65535 and nonint == 0) else np.float32
    log("counts", shape, "nnz", nnz, "max", mx, "nonint", nonint, "->", np.dtype(data_dtype).name)
    D = np.lib.format.open_memmap(f"{W}/counts_data.npy", mode="w+", dtype=data_dtype, shape=(nnz,))
    I = np.lib.format.open_memmap(f"{W}/counts_indices.npy", mode="w+", dtype=idx_dtype, shape=(nnz,))
    for s in range(0, nnz, chunk):
        D[s:s + chunk] = dset[s:s + chunk].astype(data_dtype)
        I[s:s + chunk] = iset[s:s + chunk].astype(idx_dtype)
    D.flush(); I.flush()
    del D, I
    np.save(f"{W}/counts_indptr.npy", indptr)
    json.dump(list(shape), open(f"{W}/counts_shape.json", "w"))
    totals = np.add.reduceat(np.load(f"{W}/counts_data.npy", mmap_mode="r").astype(np.float64),
                             np.minimum(indptr[:-1], nnz - 1))
    empty = np.diff(indptr) == 0
    totals[empty] = 0
    df["total_counts_all_genes"] = totals
    log("counts written")

    # --- check the stored normalised matrix against counts (60 random cells)
    rng = np.random.default_rng(0)
    rows = np.sort(rng.choice(shape[0], 60, replace=False))
    norm_key = "X" if proto == "custom" else "lognorm"
    gx = f["X"] if norm_key == "X" else f["layers"]["lognorm"]
    xp = gx["indptr"]
    target = 1e4 if proto == "custom" else float(np.median(totals[totals > 0]))
    maxdiff = 0.0
    for r in rows:
        a, b = int(indptr[r]), int(indptr[r + 1])
        c = dset[a:b].astype(np.float64)
        xa, xb = int(xp[r]), int(xp[r + 1])
        xv = gx["data"][xa:xb].astype(np.float64)
        if b > a and xb - xa == b - a:
            maxdiff = max(maxdiff, float(np.abs(np.log1p(c / totals[r] * target) - xv).max()))
        else:
            maxdiff = max(maxdiff, np.inf)
    summary["normalisation_check_max_abs_diff_60_cells"] = maxdiff
    summary["normalisation_check_target"] = target
    log("normalisation check (log1p(c/total*target) vs stored", norm_key, "):", maxdiff)

# --- keys and flags
B1 = f"{OUT}/ref/b1_tables"
lib = pd.read_csv(f"{B1}/library_flags.tsv", sep="\t", dtype=str, keep_default_na=False).set_index("sample_id")
don = pd.read_csv(f"{B1}/donor_flags.tsv", sep="\t", dtype=str, keep_default_na=False).set_index("donor_id")
study = df[scol].astype(str).to_numpy()
libh = np.array([harmonised_sample_id(tag, a, b) for a, b in zip(study, df[lcol].astype(str))], dtype=object)
missing = sorted(set(libh) - set(lib.index))
if missing:
    raise SystemExit(f"{len(missing)} libraries not in B1 library_flags, e.g. {missing[:5]}")
cells = pd.DataFrame(index=df.index)
cells["study"] = study
cells["lib"] = libh
cells["donor"] = lib.loc[libh, "donor_id"].to_numpy()
cells["condition"] = don.loc[cells["donor"], "condition"].replace("", "Unknown").to_numpy()
cells["sample"] = df[lcol].astype(str).to_numpy()
pk = "excGSE263468" if pool == "excGSE263468" else "ALL"
for fl, src in [("sex", "sex_flag"), ("apoe4", "apoe4_flag"), ("age", f"age_flag_{pk}"), ("pmi", f"pmi_flag_{pk}")]:
    cells[f"flag_{fl}"] = don.loc[cells["donor"], src].to_numpy()
for fl in ("chemistry", "region", "sort"):
    cells[f"flag_{fl}"] = lib.loc[libh, f"{fl}_flag"].to_numpy()
cells["batch"] = df["batch"].astype(str).to_numpy() if "batch" in df.columns else lib.loc[libh, "batch"].to_numpy()
for c in ("pct_counts_mt", "cc_diff", "total_counts"):
    if c in df.columns:
        cells[c] = pd.to_numeric(df[c], errors="coerce").to_numpy()
cells["total_counts_all_genes"] = df["total_counts_all_genes"].to_numpy()
for c in ("cluster", "leiden_r1", "leiden_int_r1.0", "cl_id", "cell_type", "cell_state", "cell_class",
          "cell_type_coarse", "qc_recommended_keep"):
    if c in df.columns:
        cells[f"team_{c}"] = df[c].astype(str).to_numpy()
if proto == "custom":
    for c in ("pct_counts_mt", "cc_diff"):
        n_bad = int(cells[c].isna().sum())
        summary[f"{c}_missing"] = n_bad
        if n_bad:
            raise SystemExit(f"{c} missing for {n_bad} cells")
cells.to_parquet(f"{W}/cells.parquet")
genes.to_parquet(f"{W}/genes.parquet")
summary["n_cells"] = int(len(cells))
summary["n_donors"] = int(cells["donor"].nunique())
summary["n_libraries"] = int(cells["lib"].nunique())
summary["cells_per_study"] = cells["study"].value_counts().to_dict()
summary["cells_per_condition"] = cells["condition"].value_counts().to_dict()
for fl in ("sex", "apoe4", "age", "pmi", "chemistry", "region", "sort"):
    summary[f"cells_per_{fl}"] = cells[f"flag_{fl}"].replace("", "(not recorded)").value_counts().to_dict()
json.dump(summary, open(f"{W}/prepare_summary.json", "w"), indent=1, default=str)
log("done", json.dumps({k: summary[k] for k in ("n_cells", "n_donors", "n_libraries")}))
