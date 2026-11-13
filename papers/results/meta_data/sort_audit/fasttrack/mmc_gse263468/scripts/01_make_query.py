#!/usr/bin/env python
"""F2 step 1: write a MapMyCells query file for one sort fraction of GSE263468, or a random subset of it.

The query holds three things only: raw integer counts (cells x genes, CSR), unversioned Ensembl gene IDs
as the var index, and the cell key `GSE263468:<barcode as deposited>` as the obs index. obs has no
columns and there is no uns, obsm or layers. The fraction is chosen here from the prepared object's
`sort_fraction`; the mapper is never given it. The gene list is the same for every query file
(every gene of the prepared object with an Ensembl ID, first occurrence kept), so on-the-fly
marker selection, which depends only on the gene list, sees the same genes in every run.

Usage:
  python 01_make_query.py --prepared P --fraction neun_sorted --out query/query_neun_sorted.h5ad
  python 01_make_query.py --prepared P --fraction neun_sorted --subset-n 5000 --subset-seed 20261113 \
      --out query/query_subset_neun_sorted_n5000.h5ad
"""
import argparse
import gzip
import hashlib
import json
import time
from pathlib import Path

import anndata as ad
import h5py
import numpy as np
import pandas as pd
import scipy.sparse as sp

STUDY = "GSE263468"
# prepared obs sort_fraction (from the deposit's SORT column) -> fraction name used in the fast track
FRACTIONS = {"NeuN+ (FANS)": "neun_sorted", "All nuclei": "unsorted"}
EXPECTED = {"neun_sorted": 259454, "unsorted": 165074}


def md5(path, block=1 << 24):
    h = hashlib.md5()
    with open(path, "rb") as fh:
        while chunk := fh.read(block):
            h.update(chunk)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prepared", required=True)
    ap.add_argument("--fraction", required=True, choices=sorted(EXPECTED))
    ap.add_argument("--subset-n", type=int, default=None)
    ap.add_argument("--subset-seed", type=int, default=None)
    ap.add_argument("--out", required=True)
    ap.add_argument("--expected", type=int, default=None,
                    help="nuclei expected in the fraction (default: the deposit's count; set for synthetic tests)")
    a = ap.parse_args()
    expected = a.expected if a.expected is not None else EXPECTED[a.fraction]
    t0 = time.time()
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)

    with h5py.File(a.prepared, "r") as h:
        obs = ad.io.read_elem(h["obs"])
        var = ad.io.read_elem(h["var"])
    sf = obs["sort_fraction"].astype(str).map(FRACTIONS)
    if sf.isna().any():
        raise ValueError(f"unexpected sort_fraction values: {sorted(obs['sort_fraction'].astype(str).unique())}")
    barcode = obs["orig_barcode"].astype(str)
    if not (pd.Index(obs.index.astype(str)) == pd.Index(f"{STUDY}_" + barcode)).all():
        raise ValueError("obs_names are not GSE263468_<orig_barcode>")
    cell_key = (f"{STUDY}:" + barcode).to_numpy()
    if pd.Index(cell_key).duplicated().any():
        raise ValueError("duplicated cell keys")
    rows = np.flatnonzero(sf.to_numpy() == a.fraction)
    if len(rows) != expected:
        raise ValueError(f"{a.fraction}: {len(rows)} nuclei, expected {expected}")
    n_fraction = int(len(rows))
    if a.subset_n:
        rng = np.random.default_rng(a.subset_seed)
        rows = np.sort(rng.choice(rows, size=a.subset_n, replace=False))
    del obs, sf

    ens = var["ensembl_id"].astype(str).str.replace(r"\.\d+$", "", regex=True)
    keep = (ens.str.startswith("ENSG") & ~ens.duplicated(keep="first")).to_numpy()
    gene_ids = ens.to_numpy()[keep]

    t1 = time.time()
    with h5py.File(a.prepared, "r") as h:
        X = ad.io.read_elem(h["X"])
    X = sp.csr_matrix(X)
    t_read = time.time() - t1
    X = X[rows][:, np.flatnonzero(keep)]
    X.sort_indices()
    rng = np.random.default_rng(0)
    vals = X.data[rng.choice(X.data.size, min(1_000_000, X.data.size), replace=False)]
    if not (np.all(vals >= 0) and np.allclose(vals, np.round(vals))):
        raise ValueError("counts are not non-negative integers")

    q = ad.AnnData(X=X, obs=pd.DataFrame(index=pd.Index(cell_key[rows], name=None)),
                   var=pd.DataFrame(index=pd.Index(gene_ids, name=None)))
    q.write_h5ad(out)
    with gzip.open(out.with_suffix(".cells.txt.gz"), "wt") as fh:
        fh.write("\n".join(q.obs_names) + "\n")
    with gzip.open(out.with_suffix(".genes.txt.gz"), "wt") as fh:
        fh.write("\n".join(q.var_names) + "\n")

    with h5py.File(out, "r") as h:
        stored = {"top_level": sorted(h.keys()), "obs": sorted(h["obs"].keys()), "var": sorted(h["var"].keys()),
                  "X_encoding": h["X"].attrs.get("encoding-type")}
    summ = {"query": str(out), "fraction": a.fraction, "n_nuclei_in_fraction": n_fraction,
            "subset_n": a.subset_n, "subset_seed": a.subset_seed, "n_cells": int(q.n_obs), "n_genes": int(q.n_vars),
            "n_genes_prepared": int(len(var)), "nnz": int(X.nnz), "dtype": str(X.dtype),
            "median_counts_per_cell": float(np.median(np.asarray(X.sum(1)).ravel())),
            "integer_counts_checked_on": int(vals.size), "stored_groups": stored,
            "md5": md5(out), "seconds_read_X": round(t_read, 1), "seconds_total": round(time.time() - t0, 1)}
    out.with_suffix(".summary.json").write_text(json.dumps(summ, indent=2, default=str))
    print(json.dumps(summ, indent=2, default=str))


if __name__ == "__main__":
    main()
