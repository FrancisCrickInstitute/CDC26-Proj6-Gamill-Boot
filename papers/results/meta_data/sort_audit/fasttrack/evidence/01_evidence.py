"""Label-free per-cell evidence for one study: counts, genes, mitochondrial share, Scrublet score, marker fractions.

Reads only the raw count matrix and three obs columns (study, orig_barcode, sample_id) plus chemistry for the
per-library detection table. Never reads a cell-type label. Rules: PANELS_AND_RULES.md (fixed before any data).

Input : <prep-dir>/<GSE>/<GSE>_prepared.h5ad   (X = raw counts, CSR; var index = Ensembl IDs; var['symbol'])
        marker_panels.tsv                       (broad_class, gene_id, symbol, ...)
Output: <out-dir>/<GSE>_evidence.tsv.gz         (cell_key, library, n_counts, n_genes, pct_mito, doublet_score,
                                                 doublet_flag, marker_frac__<class> x 12)
        <out-dir>/<GSE>_panel_used.tsv          (study, broad_class, gene_id, symbol, detection_rate, kept, + audit columns)
        <out-dir>/<GSE>_panel_detection_by_library.tsv.gz
        <out-dir>/<GSE>_scrublet_libraries.tsv
        <out-dir>/<GSE>_summary.json
Usage : python 01_evidence.py --study GSE263468 --prep-dir ... --panel marker_panels.tsv --out-dir ... --threads 16
"""
import argparse
import gzip
import json
import multiprocessing as mp
import os
import sys
import time
import warnings

import h5py
import numpy as np
import pandas as pd
import scipy.sparse as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h5obs  # noqa: E402

CLASSES = ["excitatory_neuron", "inhibitory_neuron", "astrocyte", "oligodendrocyte",
           "oligodendrocyte_precursor", "microglia", "other_myeloid", "lymphoid",
           "endothelial", "mural", "fibroblast", "ependymal"]
MT13 = ["MT-ND1", "MT-ND2", "MT-CO1", "MT-CO2", "MT-ATP8", "MT-ATP6", "MT-CO3",
        "MT-ND3", "MT-ND4L", "MT-ND4", "MT-ND5", "MT-ND6", "MT-CYB"]
PRUNE_FACTOR = 0.1          # spec 6.2: drop when rate < a tenth of the median rate of the other genes
MIN_CELLS_SCRUBLET = 100    # PANELS_AND_RULES.md section 4
COLS = (["cell_key", "library", "n_counts", "n_genes", "pct_mito", "doublet_score", "doublet_flag"]
        + [f"marker_frac__{c}" for c in CLASSES])


def strip_version(g):
    g = str(g)
    return g.split(".")[0] if g.startswith("ENS") else g


# ---------------------------------------------------------------- panel matching and pruning
def match_panel(panel, var_ids, var_sym):
    """Return panel with columns var_pos (int, -1 absent) and match ('id', 'symbol', 'absent')."""
    id_pos = {}
    for i, g in enumerate(var_ids):
        id_pos.setdefault(strip_version(g), i)
    sym_s = pd.Series(var_sym)
    counts = sym_s.value_counts()
    sym_pos = {s: i for i, s in enumerate(var_sym) if s != "" and counts.get(s, 0) == 1}
    pos, how = [], []
    for gid, sym in zip(panel["gene_id"], panel["symbol"]):
        if strip_version(gid) in id_pos:
            pos.append(id_pos[strip_version(gid)]); how.append("id")
        elif sym in sym_pos:
            pos.append(sym_pos[sym]); how.append("symbol")
        else:
            pos.append(-1); how.append("absent")
    out = panel.copy()
    out["var_pos"] = pos
    out["match"] = how
    return out


def prune(panel_used):
    """Apply the rule of PANELS_AND_RULES.md section 3 per broad class, simultaneously. Adds kept, median_others."""
    kept = np.zeros(len(panel_used), dtype=bool)
    med_others = np.full(len(panel_used), np.nan)
    for cls, sub in panel_used.groupby("broad_class", sort=False):
        present = sub[sub["match"] != "absent"]
        for i in present.index:
            others = present.loc[present.index != i, "detection_rate"].to_numpy(dtype=float)
            if len(others) == 0:
                kept[panel_used.index.get_loc(i)] = True
                continue
            m = float(np.median(others))
            med_others[panel_used.index.get_loc(i)] = m
            kept[panel_used.index.get_loc(i)] = not (panel_used.at[i, "detection_rate"] < PRUNE_FACTOR * m)
    out = panel_used.copy()
    out["median_rate_other_genes"] = med_others
    out["kept"] = kept
    return out


# ---------------------------------------------------------------- Scrublet, one library per worker
def _read_rows(X, indptr, rows, n_genes):
    """CSR rows (sorted) read as contiguous runs."""
    rows = np.asarray(rows)
    breaks = np.where(np.diff(rows) != 1)[0] + 1
    parts = []
    for run in np.split(rows, breaks):
        s, e = int(run[0]), int(run[-1]) + 1
        lo, hi = int(indptr[s]), int(indptr[e])
        data = X["data"][lo:hi]
        idx = X["indices"][lo:hi]
        ip = indptr[s:e + 1] - indptr[s]
        parts.append(sp.csr_matrix((data, idx, ip), shape=(e - s, n_genes)))
    return sp.vstack(parts, format="csr")


def scrublet_library(job):
    lib, rows, path, n_genes = job
    from threadpoolctl import threadpool_limits
    import anndata as ad
    import scanpy as sc
    res = {"library": lib, "n_cells": len(rows), "rows": rows}
    if len(rows) < MIN_CELLS_SCRUBLET:
        res.update(status="not_scored_too_small", score=None, flag=None, threshold=None)
        return res
    try:
        with threadpool_limits(1), warnings.catch_warnings():
            warnings.simplefilter("ignore")
            with h5py.File(path, "r") as f:
                X = f["X"]
                indptr = X["indptr"][...]
                M = _read_rows(X, indptr, rows, n_genes).astype(np.float32)
            a = ad.AnnData(M)
            sc.pp.scrublet(a, random_state=0, verbose=False)
            score = a.obs["doublet_score"].to_numpy(dtype=float)
            thr = a.uns["scrublet"].get("threshold", None)
            if thr is None:
                res.update(status="scored_no_threshold", score=score, flag=None, threshold=None)
            else:
                flag = a.obs["predicted_doublet"].to_numpy()
                res.update(status="scored", score=score, flag=flag, threshold=float(thr))
    except Exception as exc:  # recorded, never fatal: the score is not used as a filter
        res.update(status=f"failed: {type(exc).__name__}: {str(exc)[:200]}", score=None, flag=None, threshold=None)
    return res


# ---------------------------------------------------------------- formatting
def fmt(arr, spec):
    arr = np.asarray(arr, dtype=float)
    out = np.array([spec % v for v in arr], dtype=object)
    out[np.isnan(arr)] = ""
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--study", required=True)
    ap.add_argument("--prep-dir", required=True)
    ap.add_argument("--panel", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--threads", type=int, default=4)
    ap.add_argument("--chunk", type=int, default=20000)
    ap.add_argument("--no-scrublet", action="store_true", help="testing only")
    a = ap.parse_args()
    t0 = time.time()
    os.makedirs(a.out_dir, exist_ok=True)
    path = os.path.join(a.prep_dir, a.study, f"{a.study}_prepared.h5ad")
    panel = pd.read_csv(a.panel, sep="\t", dtype=str, keep_default_na=False)
    assert set(panel["broad_class"]) == set(CLASSES)
    log = {"study": a.study, "input": path, "panel": os.path.abspath(a.panel)}

    with h5py.File(path, "r") as f:
        obs = f["obs"]
        study = h5obs.read_column(obs, "study")
        assert set(study) == {a.study}, set(study)
        orig = h5obs.read_column(obs, "orig_barcode")
        lib = h5obs.read_column(obs, "sample_id")
        chem = h5obs.read_column(obs, "chemistry") if "chemistry" in h5obs.column_names(obs) else np.array([""] * len(lib), dtype=object)
        keys = np.array([f"{a.study}:{b}" for b in orig], dtype=object)
        assert len(set(keys)) == len(keys), "cell_key not unique"
        assert (lib != "").all(), "empty sample_id"
        var_ids = h5obs.read_index(f["var"])
        var_sym = h5obs.read_column(f["var"], "symbol")
        X = f["X"]
        enc = X.attrs.get("encoding-type")
        assert enc in ("csr_matrix", b"csr_matrix"), enc
        n_genes_total = len(var_ids)
        shape = X.attrs.get("shape")
        assert int(shape[1]) == n_genes_total, (shape, n_genes_total)
        indptr = X["indptr"][...].astype(np.int64)
        n = len(indptr) - 1
        assert n == len(keys)

        pm = match_panel(panel, var_ids, var_sym)
        mt_found = [g for g in MT13 if g in set(var_sym)]
        mt_mask = np.isin(var_sym, MT13)
        G = len(pm)
        gene_col = np.full(n_genes_total, -1, dtype=np.int64)
        for j, p in enumerate(pm["var_pos"]):
            if p >= 0:
                assert gene_col[p] == -1, "two panel entries on one matrix column"
                gene_col[p] = j

        n_counts = np.zeros(n, dtype=np.float64)
        n_genes = np.zeros(n, dtype=np.int64)
        mt_counts = np.zeros(n, dtype=np.float64)
        P = np.zeros((n, G), dtype=np.float32)   # counts on panel genes only: n x 75
        non_integer = 0
        negative = 0
        for s in range(0, n, a.chunk):
            e = min(n, s + a.chunk)
            lo, hi = int(indptr[s]), int(indptr[e])
            data = X["data"][lo:hi].astype(np.float64)
            idx = X["indices"][lo:hi]
            rows = np.repeat(np.arange(e - s), np.diff(indptr[s:e + 1]))
            n_counts[s:e] = np.bincount(rows, weights=data, minlength=e - s)
            n_genes[s:e] = np.bincount(rows, weights=(data > 0), minlength=e - s).astype(np.int64)
            m = mt_mask[idx]
            mt_counts[s:e] = np.bincount(rows[m], weights=data[m], minlength=e - s)
            gc = gene_col[idx]
            k = gc >= 0
            flat = rows[k] * G + gc[k]
            P[s:e] = np.bincount(flat, weights=data[k], minlength=(e - s) * G).reshape(e - s, G)
            non_integer += int((data != np.round(data)).sum())
            negative += int((data < 0).sum())
    log["read_seconds"] = round(time.time() - t0, 1)
    log.update(n_cells=int(n), n_genes_in_matrix=int(n_genes_total), non_integer_values=non_integer,
               negative_values=negative, mt_genes_found=mt_found, n_mt_genes_found=len(mt_found),
               cells_zero_counts=int((n_counts == 0).sum()))

    # detection rates and pruning (all nuclei of the study)
    det = (P > 0).sum(axis=0)
    pm["n_detected"] = det
    pm["detection_rate"] = np.where(pm["match"] != "absent", det / n, np.nan)
    pm = prune(pm)
    pm.insert(0, "study", a.study)
    used_cols = ["study", "broad_class", "gene_id", "symbol", "detection_rate", "kept",
                 "match", "n_detected", "median_rate_other_genes", "source"]
    pu = pm[used_cols].copy()
    pu["detection_rate"] = fmt(pu["detection_rate"], "%.6g")
    pu["median_rate_other_genes"] = fmt(pu["median_rate_other_genes"], "%.6g")
    pu["kept"] = np.where(pm["kept"], "true", "false")
    pu.to_csv(os.path.join(a.out_dir, f"{a.study}_panel_used.tsv"), sep="\t", index=False)

    # per library x chemistry detection of every panel gene
    grp = pd.DataFrame({"library": lib, "chemistry": chem})
    det_lib = pd.DataFrame((P > 0).astype(np.int32), columns=pm["gene_id"].to_numpy())
    det_lib["library"] = lib
    det_lib["chemistry"] = chem
    g = det_lib.groupby(["library", "chemistry"], sort=True)
    ncell = g.size().rename("n_cells")
    long = g.sum().stack().rename("n_detected").reset_index().rename(columns={"level_2": "gene_id"})
    long = long.merge(ncell.reset_index(), on=["library", "chemistry"])
    long = long.merge(pm[["gene_id", "symbol", "broad_class"]], on="gene_id")
    long.insert(0, "study", a.study)
    long[["study", "library", "chemistry", "n_cells", "broad_class", "gene_id", "symbol", "n_detected"]].to_csv(
        os.path.join(a.out_dir, f"{a.study}_panel_detection_by_library.tsv.gz"), sep="\t", index=False)
    del det_lib, grp

    # marker fractions
    ok = n_counts > 0
    frac = {}
    for c in CLASSES:
        cols = np.where((pm["broad_class"] == c).to_numpy() & pm["kept"].to_numpy())[0]
        v = np.full(n, np.nan)
        if len(cols) > 0:
            s = P[:, cols].sum(axis=1, dtype=np.float64)
            v[ok] = s[ok] / n_counts[ok]
        frac[c] = v
    pct = np.full(n, np.nan)
    if mt_found:
        pct[ok] = 100.0 * mt_counts[ok] / n_counts[ok]
    del P

    # Scrublet per library
    t1 = time.time()
    dscore = np.full(n, np.nan)
    dflag = np.array([""] * n, dtype=object)
    libs = pd.Series(np.arange(n)).groupby(lib).apply(lambda s: s.to_numpy())
    jobs = sorted(((l, r, path, n_genes_total) for l, r in libs.items()), key=lambda j: -len(j[1]))
    lib_rows = []
    if not a.no_scrublet:
        ctx = mp.get_context("fork")
        with ctx.Pool(a.threads, maxtasksperchild=4) as pool:
            for res in pool.imap_unordered(scrublet_library, jobs):
                rows = res["rows"]
                if res["score"] is not None:
                    dscore[rows] = res["score"]
                if res["flag"] is not None:
                    dflag[rows] = np.where(pd.Series(res["flag"]).fillna(False).astype(bool).to_numpy(), "true", "false")
                    dflag[rows[np.isnan(dscore[rows])]] = ""
                nflag = int((dflag[rows] == "true").sum()) if res["flag"] is not None else None
                lib_rows.append({"study": a.study, "library": res["library"], "n_cells": res["n_cells"],
                                 "status": res["status"],
                                 "threshold": "" if res["threshold"] is None else f"{res['threshold']:.4f}",
                                 "n_flagged": "" if nflag is None else nflag,
                                 "n_scored": int(np.sum(~np.isnan(res["score"]))) if res["score"] is not None else 0})
                print(f"scrublet {res['library']}: {res['n_cells']} cells, {res['status']}", flush=True)
    else:
        lib_rows = [{"study": a.study, "library": l, "n_cells": len(r), "status": "skipped (--no-scrublet)",
                     "threshold": "", "n_flagged": "", "n_scored": 0} for l, r, _, _ in jobs]
    sl = pd.DataFrame(lib_rows).sort_values("library")
    sl.to_csv(os.path.join(a.out_dir, f"{a.study}_scrublet_libraries.tsv"), sep="\t", index=False)
    log["scrublet_seconds"] = round(time.time() - t1, 1)
    log["scrublet_status_counts"] = sl["status"].str.split(":").str[0].value_counts().to_dict()
    log["cells_with_doublet_score"] = int((~np.isnan(dscore)).sum())
    log["cells_with_doublet_flag"] = int((dflag != "").sum())
    log["cells_flagged"] = int((dflag == "true").sum())

    # write the evidence table
    df = pd.DataFrame({"cell_key": keys, "library": lib,
                       "n_counts": np.round(n_counts).astype(np.int64), "n_genes": n_genes,
                       "pct_mito": fmt(pct, "%.4f"), "doublet_score": fmt(dscore, "%.4f"),
                       "doublet_flag": dflag})
    for c in CLASSES:
        df[f"marker_frac__{c}"] = fmt(frac[c], "%.6g")
    assert list(df.columns) == COLS
    out = os.path.join(a.out_dir, f"{a.study}_evidence.tsv.gz")
    with gzip.open(out, "wt", compresslevel=6) as fh:
        df.to_csv(fh, sep="\t", index=False)
    log["panel_genes_absent"] = pm.loc[pm["match"] == "absent", "symbol"].tolist()
    log["panel_genes_matched_by_symbol"] = pm.loc[pm["match"] == "symbol", "symbol"].tolist()
    log["panel_genes_pruned"] = pm.loc[(pm["match"] != "absent") & (~pm["kept"]), "symbol"].tolist()
    log["classes_without_kept_gene"] = [c for c in CLASSES if not np.any((pm["broad_class"] == c) & pm["kept"])]
    log["n_libraries"] = int(len(libs))
    log["seconds"] = round(time.time() - t0, 1)
    with open(os.path.join(a.out_dir, f"{a.study}_summary.json"), "w") as fh:
        json.dump(log, fh, indent=2)
    print(json.dumps(log, indent=2))


if __name__ == "__main__":
    main()
