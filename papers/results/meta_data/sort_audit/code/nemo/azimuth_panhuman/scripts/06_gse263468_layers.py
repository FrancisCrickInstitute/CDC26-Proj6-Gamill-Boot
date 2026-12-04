#!/usr/bin/env python
"""STEP 06 - GSE263468: what do the matrices of the ORIGINAL deposit contain?

Prompted by step 05: in the prepared object the gene names are right but SNAP25, PLP1, AQP4, CLDN5 and the
mitochondrial genes are almost absent from the counts. The prepared object took its counts from
layers['counts'] of the original deposit. This script compares every matrix of the original deposit
(X, layers/*, raw/X) on three windows of 5,000 cells: value type, counts per cell, and detection of a set
of marker, mitochondrial and intron-poor genes. It also checks that the prepared X equals the original
layers['counts'] on those windows.

Reads matrices and var only. From obs nothing but the index is read. No annotation is read.
"""
import os
import sys

import h5py
import numpy as np
import pandas as pd
import scipy.sparse as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h5ad_blind as hb

PROJ = os.environ["PROJ"]
PREP = os.environ["PREP"]
OUT = os.environ["OUT"]
ORIG = os.path.join(PROJ, "data", "GSE263468", "GSE263468_processed_data.h5ad")
PREPARED = os.path.join(PREP, "GSE263468", "GSE263468_prepared.h5ad")
GENES = ["SNAP25", "RBFOX3", "SLC17A7", "GAD1", "AQP4", "GFAP", "MBP", "PLP1", "MOG", "CSF1R", "P2RY12", "CLDN5",
         "MALAT1", "MT-CO1", "MT-CO3", "MT-ND3", "JUN", "FOS", "CADM2", "DLG2", "ACTB", "GAPDH", "CALM1", "TMSB4X"]
pd.set_option("display.width", 250, "display.max_columns", 60, "display.max_rows", 200)


def window(node, a, b):
    enc = node.attrs.get("encoding-type", "")
    if enc == "csr_matrix":
        ip = node["indptr"][a:b + 1].astype(np.int64)
        lo, hi = int(ip[0]), int(ip[-1])
        shape = tuple(int(v) for v in node.attrs["shape"])
        return sp.csr_matrix((node["data"][lo:hi], node["indices"][lo:hi], ip - lo), shape=(b - a, shape[1]))
    if enc == "csc_matrix":
        return None
    return sp.csr_matrix(node[a:b])


with h5py.File(ORIG, "r") as f, h5py.File(PREPARED, "r") as g:
    print("original top-level keys:", list(f.keys()))
    var = f["var"]
    vcols = hb.column_names(var)
    vidx = np.array([str(v) for v in hb.read_index(var)], dtype=object)
    print(f"original var: n={len(vidx)} index_name={hb.index_name(var)!r} columns={vcols}")
    print("  var index head:", vidx[:5].tolist())
    cand = {"<index>": vidx}
    for c in vcols:
        try:
            v = hb.read_column(var, c)
            if v.dtype.kind == "O":
                cand[c] = np.array(["" if x is None else str(x) for x in v], dtype=object)
                print(f"  var[{c}] head: {cand[c][:5].tolist()} | genes of interest present: {int(np.isin(GENES, cand[c]).sum())}/{len(GENES)}")
        except Exception as exc:
            print(f"  var[{c}] unreadable: {exc}")
    best = max(cand, key=lambda k: int(np.isin(GENES, cand[k]).sum()))
    names = cand[best]
    print("  gene names taken from:", best)
    col = {gname: np.flatnonzero(names == gname) for gname in GENES}

    pv = np.array([str(v) for v in hb.read_index(g["var"])], dtype=object)
    psym = np.array(["" if x is None else str(x) for x in hb.read_column(g["var"], "symbol")], dtype=object)
    pcol = {gname: np.flatnonzero(psym == gname) for gname in GENES}
    print(f"prepared var: n={len(pv)}; same gene order as the original (by the Ensembl-like var column)? ",
          {c: bool(len(cand[c]) == len(pv) and np.array_equal(cand[c], pv)) for c in cand})

    mats = {}
    if "X" in f:
        mats["X"] = f["X"]
    for k in (f["layers"].keys() if "layers" in f else []):
        mats[f"layers/{k}"] = f["layers"][k]
    if "raw" in f and "X" in f["raw"]:
        mats["raw/X"] = f["raw"]["X"]
        print("original raw/var n:", f["raw"]["var"][hb.index_name(f["raw"]["var"])].shape)
    n = int(f["obs"][hb.index_name(f["obs"])].shape[0])
    wins = [(0, 5000), (n // 2, n // 2 + 5000), (n - 5000, n)]
    oid = hb.read_index(f["obs"]).astype(object)
    pid = hb.read_index(g["obs"]).astype(object)
    print("cells:", n, "| prepared IDs == 'GSE263468:' + original IDs, same order:",
          bool(np.array_equal(pid, np.array(["GSE263468:" + x for x in oid], dtype=object))))

    rows = []
    wsum = {}
    for name, node in list(mats.items()) + [("PREPARED X", g["X"])]:
        info = hb.matrix_info(node)
        print(f"\nmatrix {name}: {info}")
        for wi, (a, b) in enumerate(wins):
            M = window(node, a, b)
            if M is None:
                print("   csc on disk, skipped")
                break
            d = M.data
            per_cell = np.asarray(M.sum(axis=1)).ravel()
            wsum[(name, wi)] = M
            rec = {"matrix": name, "window": f"{a}-{b}", "nnz_per_cell": round(len(d) / (b - a), 1),
                   "all_integer": bool(np.all(np.mod(d, 1) == 0)) if len(d) else None,
                   "min": float(d.min()) if len(d) else None, "max": float(d.max()) if len(d) else None,
                   "median_sum_per_cell": float(np.median(per_cell))}
            cmap = pcol if name == "PREPARED X" else col
            if M.shape[1] == len(names) or name == "PREPARED X":
                for gname in GENES:
                    ix = cmap[gname]
                    rec[gname] = float((np.asarray(M[:, ix].sum(axis=1)).ravel() > 0).mean()) if len(ix) else np.nan
            rows.append(rec)
    tab = pd.DataFrame(rows)
    out_dir = os.path.join(OUT, "inspect", "gene_mapping_check")
    os.makedirs(out_dir, exist_ok=True)
    tab.to_csv(os.path.join(out_dir, "GSE263468_original_deposit_matrices.csv"), index=False, float_format="%.5g")
    print("\nper matrix and window: value type, depth, and fraction of cells in which each gene is detected")
    print(tab.round(3).T.to_string())

    print("\nprepared X versus each original matrix, per window (same shape required):")
    for name in mats:
        for wi in range(len(wins)):
            A, B = wsum.get((name, wi)), wsum.get(("PREPARED X", wi))
            if A is None or B is None or A.shape != B.shape:
                print(f"  {name} window {wi}: shapes differ or not read"); continue
            diff = (A.astype(np.float64) - B.astype(np.float64))
            print(f"  {name} window {wi}: identical={diff.nnz == 0} | entries differing {diff.nnz:,} | "
                  f"sum original {A.sum():.0f} vs prepared {B.sum():.0f}")
    # are spliced + unspliced (if present) the full counts?
    keys = {k.split("/")[-1].lower(): k for k in mats}
    if "spliced" in keys and "unspliced" in keys:
        for wi in range(len(wins)):
            S, U, B = wsum[(keys["spliced"], wi)], wsum[(keys["unspliced"], wi)], wsum[("PREPARED X", wi)]
            tot = (S + U).tocsr()
            print(f"  window {wi}: spliced sum {S.sum():.0f} | unspliced sum {U.sum():.0f} | prepared X sum {B.sum():.0f} | "
                  f"prepared == unspliced: {(U.astype(np.float64) - B.astype(np.float64)).nnz == 0} | prepared == spliced: "
                  f"{(S.astype(np.float64) - B.astype(np.float64)).nnz == 0} | prepared == spliced+unspliced: {(tot.astype(np.float64) - B.astype(np.float64)).nnz == 0}")
print("LAYER_CHECK_DONE")
