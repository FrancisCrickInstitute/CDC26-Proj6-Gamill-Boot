"""Per-cell n_counts, n_genes and pct_mito from a per-study prepared object, streaming X in row chunks.

Input : <prep_dir>/<GSE>/<GSE>_prepared.h5ad (X = raw counts, CSR; var['symbol'])
Output: <out_dir>/<GSE>_counts.tsv.gz  (cell_key, n_counts, n_genes, pct_mito)
        <out_dir>/<GSE>_counts.json     (which mitochondrial genes were found, timings, checks)

pct_mito = 100 * (counts on the 13 protein-coding mitochondrial genes) / n_counts.
Empty when the matrix holds none of the 13 genes (GSE327289), so that 0 is never reported for
"not measured".
Usage: python 02_counts.py --study GSE263468 --prep-dir ... --out-dir ...
"""
import argparse
import gzip
import json
import os
import sys
import time

import h5py
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
import h5obs  # noqa: E402

MT13 = ["MT-ND1", "MT-ND2", "MT-CO1", "MT-CO2", "MT-ATP8", "MT-ATP6", "MT-CO3",
        "MT-ND3", "MT-ND4L", "MT-ND4", "MT-ND5", "MT-ND6", "MT-CYB"]
CHUNK = 20000


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--study", required=True)
    ap.add_argument("--prep-dir", required=True)
    ap.add_argument("--out-dir", required=True)
    a = ap.parse_args()
    t0 = time.time()
    path = os.path.join(a.prep_dir, a.study, f"{a.study}_prepared.h5ad")
    os.makedirs(a.out_dir, exist_ok=True)
    with h5py.File(path, "r") as f:
        obs = f["obs"]
        study = h5obs.read_column(obs, "study")
        orig = h5obs.read_column(obs, "orig_barcode")
        names = h5obs.read_index(obs)
        assert set(study) == {a.study}, set(study)
        expect = np.array([f"{a.study}_{b}" for b in orig], dtype=object)
        n_name_mismatch = int((expect != names).sum())
        keys = np.array([f"{a.study}:{b}" for b in orig], dtype=object)
        sym = h5obs.read_column(f["var"], "symbol")
        mt_found = [g for g in MT13 if g in set(sym)]
        mt_idx = np.where(np.isin(sym, MT13))[0]
        mt_mask = np.zeros(len(sym), dtype=bool)
        mt_mask[mt_idx] = True
        X = f["X"]
        enc = X.attrs.get("encoding-type")
        assert enc in ("csr_matrix", b"csr_matrix"), enc
        indptr = X["indptr"][...]
        n = len(indptr) - 1
        assert n == len(keys)
        n_counts = np.zeros(n, dtype=np.float64)
        n_genes = np.zeros(n, dtype=np.int64)
        mt_counts = np.zeros(n, dtype=np.float64)
        non_integer = 0
        for s in range(0, n, CHUNK):
            e = min(n, s + CHUNK)
            lo, hi = int(indptr[s]), int(indptr[e])
            data = X["data"][lo:hi].astype(np.float64)
            idx = X["indices"][lo:hi]
            rows = np.repeat(np.arange(s, e), np.diff(indptr[s:e + 1]))
            n_counts[s:e] = np.bincount(rows - s, weights=data, minlength=e - s)
            n_genes[s:e] = np.bincount(rows - s, weights=(data > 0), minlength=e - s).astype(np.int64)
            m = mt_mask[idx]
            mt_counts[s:e] = np.bincount(rows[m] - s, weights=data[m], minlength=e - s)
            non_integer += int((data != np.round(data)).sum())
    pct = np.full(n, np.nan)
    if len(mt_found) > 0:
        ok = n_counts > 0
        pct[ok] = 100.0 * mt_counts[ok] / n_counts[ok]
    out = os.path.join(a.out_dir, f"{a.study}_counts.tsv.gz")
    with gzip.open(out, "wt") as fh:
        fh.write("cell_key\tn_counts\tn_genes\tpct_mito\n")
        for k, c, g, p in zip(keys, n_counts, n_genes, pct):
            fh.write(f"{k}\t{int(round(c))}\t{g}\t{'' if np.isnan(p) else f'{p:.4f}'}\n")
    summary = {
        "study": a.study, "input": path, "n_cells": int(n),
        "obs_name_equals_study_underscore_orig_barcode": n_name_mismatch == 0,
        "n_obs_name_mismatch": n_name_mismatch,
        "unique_keys": int(len(set(keys))),
        "mt_genes_found": mt_found, "n_mt_genes_found": len(mt_found),
        "non_integer_values": non_integer,
        "n_counts_median": float(np.median(n_counts)), "n_genes_median": float(np.median(n_genes)),
        "pct_mito_median": None if len(mt_found) == 0 else float(np.nanmedian(pct)),
        "cells_zero_counts": int((n_counts == 0).sum()),
        "seconds": round(time.time() - t0, 1),
    }
    with open(os.path.join(a.out_dir, f"{a.study}_counts.json"), "w") as fh:
        json.dump(summary, fh, indent=2)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
