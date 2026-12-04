"""F6 step 01: per-cell metrics and pseudobulk sums for one study, streaming the count matrix.

Reads the study's prepared object (raw integer counts in X, CSR) in row chunks and never holds a
dense matrix of cells. For every cell it records n_counts, n_genes and its RBFOX3 count. Cells are
grouped by key = (library, label, excluded-by-QC-label, gene bin) and, per key and gene, two sums
are accumulated: the raw counts, and the number of cells with at least one count. Any later
aggregation (donor, fraction, chemistry, region, broad class, a 300- or 500-gene threshold) is a
sum over these keys, so this pass is run once.

Labels per cell come from one of two sources:
  --labels custom             the custom team's seven-study object (mmc_subclass, mmc_class,
                              cell_class), read-only through h5py, joined on the identical cell ID
  --labels-tsv PATH           a table with cell_id, group, mmc_class, excl (built from F1's
                              harvested table by 00c_harvest_labels.py)

Outputs in --outdir: genes.tsv, cells.tsv.gz, keys.tsv, sum.npz, nnz.npz, summary.json
"""
import argparse
import json
import os
import time

import h5py
import numpy as np
import pandas as pd
import scipy.sparse as sp

from f6_h5 import CSRReader, column_names, read_column, read_index

PROJ = "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot"
PREP = f"{PROJ}/results/skills_custom/TIER1n2/data_prep"
CUSTOM = f"{PROJ}/results/skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad"
GENE_BINS = (300, 500)  # bin 0: n_genes < 300; bin 1: 300 to 499; bin 2: >= 500 (spec 7.2)
NOT_LABELLED = "__no_label__"
OBS_COLS = ["sample_id", "donor_id", "sort_fraction", "chemistry", "region"]


def custom_labels(cell_ids, custom_path):
    with h5py.File(custom_path, "r") as h:
        obs = h["obs"]
        idx = read_index(obs)
        cols = {c: read_column(obs, c) for c in ["mmc_subclass", "mmc_class", "cell_class"]}
    lab = pd.DataFrame(cols, index=pd.Index(idx, name="cell_id"))
    lab = lab.reindex(cell_ids)
    out = pd.DataFrame(index=pd.Index(cell_ids, name="cell_id"))
    out["group"] = lab["mmc_subclass"].fillna(NOT_LABELLED).astype(str).values
    out["mmc_class"] = lab["mmc_class"].fillna("").astype(str).values
    out["excl"] = (lab["cell_class"].astype(str) == "Exclude (QC)").values
    out["in_labels"] = lab["mmc_subclass"].notna().values
    return out


def tsv_labels(cell_ids, path):
    lab = pd.read_csv(path, sep="\t", keep_default_na=False, dtype=str).set_index("cell_id")
    lab = lab.reindex(cell_ids)
    out = pd.DataFrame(index=pd.Index(cell_ids, name="cell_id"))
    grp = lab["group"].fillna("")
    out["group"] = np.where(grp.values == "", NOT_LABELLED, grp.values)
    out["mmc_class"] = lab["mmc_class"].fillna("").values
    out["excl"] = (lab["excl"].fillna("false").str.lower() == "true").values
    out["in_labels"] = (grp.values != "")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--study", required=True)
    ap.add_argument("--h5ad", default=None, help="default: the custom team's prepared object")
    ap.add_argument("--labels", choices=["custom"], default=None)
    ap.add_argument("--labels-tsv", default=None)
    ap.add_argument("--custom-h5ad", default=CUSTOM)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--chunk-nnz", type=int, default=40_000_000)
    args = ap.parse_args()
    t0 = time.time()
    path = args.h5ad or f"{PREP}/{args.study}/{args.study}_prepared.h5ad"
    os.makedirs(args.outdir, exist_ok=True)

    with h5py.File(path, "r") as h:
        obs, var = h["obs"], h["var"]
        cell_ids = read_index(obs)
        meta = pd.DataFrame({c: read_column(obs, c) for c in OBS_COLS if c in column_names(obs)},
                            index=pd.Index(cell_ids, name="cell_id"))
        genes = pd.DataFrame({"ensembl": read_index(var), "symbol": read_column(var, "symbol")})
        genes["symbol"] = genes["symbol"].astype(str)
        genes.to_csv(f"{args.outdir}/genes.tsv", sep="\t", index_label="gene_idx")
        rb = np.flatnonzero(genes["symbol"].values == "RBFOX3")
        assert len(rb) == 1, f"RBFOX3 found {len(rb)} times"
        rb = int(rb[0])

        if args.labels == "custom":
            lab = custom_labels(cell_ids, args.custom_h5ad)
            label_source = f"custom object {args.custom_h5ad}"
        elif args.labels_tsv:
            lab = tsv_labels(cell_ids, args.labels_tsv)
            label_source = f"table {args.labels_tsv}"
        else:
            raise SystemExit("give --labels custom or --labels-tsv")

        # Base key without the gene bin; the bin is added per chunk once n_genes is known.
        base = pd.DataFrame({"sample_id": meta["sample_id"].astype(str).values,
                             "group": lab["group"].values, "excl": lab["excl"].values})
        base_code, base_uniq = pd.factorize(pd.MultiIndex.from_frame(base))
        n_base = len(base_uniq)
        n_keys = n_base * 3

        reader = CSRReader(h["X"])
        n_cells, n_genes = reader.shape
        assert n_cells == len(cell_ids)
        cell_counts = np.zeros(n_cells, dtype=np.int64)
        cell_genes = np.zeros(n_cells, dtype=np.int32)
        cell_rb = np.zeros(n_cells, dtype=np.int32)
        acc_sum = sp.csr_matrix((n_keys, n_genes), dtype=np.float64)
        acc_nnz = sp.csr_matrix((n_keys, n_genes), dtype=np.float64)
        nonint = 0
        for start, end in reader.chunks(args.chunk_nnz):
            X = reader.rows(start, end)
            X.data = X.data.astype(np.float64)
            nonint += int(np.sum(X.data != np.round(X.data)))
            cell_counts[start:end] = np.asarray(X.sum(axis=1)).ravel().astype(np.int64)
            cell_genes[start:end] = np.diff(X.indptr)
            cell_rb[start:end] = np.asarray(X[:, rb].todense()).ravel().astype(np.int32)
            gbin = np.digitize(cell_genes[start:end], GENE_BINS)  # 0, 1, 2
            key = base_code[start:end] * 3 + gbin
            G = sp.csr_matrix((np.ones(end - start), (key, np.arange(end - start))), shape=(n_keys, end - start))
            acc_sum = acc_sum + G @ X
            Xb = X.copy()
            Xb.data = np.ones_like(Xb.data)
            acc_nnz = acc_nnz + G @ Xb
            print(f"{args.study} rows {start}-{end} of {n_cells}, {time.time() - t0:.0f}s", flush=True)
        if nonint:
            raise SystemExit(f"{nonint} non-integer values in X")

    full_key = base_code * 3 + np.digitize(cell_genes, GENE_BINS)
    keys = pd.DataFrame([(s, g, e, b) for (s, g, e) in base_uniq for b in range(3)],
                        columns=["sample_id", "group", "excl", "gbin"])
    keys["n_cells"] = np.bincount(full_key, minlength=n_keys)
    keys["total_counts"] = np.bincount(full_key, weights=cell_counts, minlength=n_keys).astype(np.int64)
    keep = keys["n_cells"].values > 0
    acc_sum = acc_sum.tocsr()[keep]
    acc_nnz = acc_nnz.tocsr()[keep]
    keys = keys[keep].reset_index(drop=True)
    assert np.allclose(np.asarray(acc_sum.sum(axis=1)).ravel(), keys["total_counts"].values)
    acc_sum.data = np.round(acc_sum.data)
    sp.save_npz(f"{args.outdir}/sum.npz", acc_sum.astype(np.int64).tocsr())
    sp.save_npz(f"{args.outdir}/nnz.npz", acc_nnz.astype(np.int32).tocsr())
    keys.to_csv(f"{args.outdir}/keys.tsv", sep="\t", index_label="key")

    cells = meta.copy()
    cells["n_counts"] = cell_counts
    cells["n_genes"] = cell_genes
    cells["rbfox3"] = cell_rb
    for c in ["group", "mmc_class", "excl", "in_labels"]:
        cells[c] = lab[c].values
    cells.to_csv(f"{args.outdir}/cells.tsv.gz", sep="\t", compression="gzip")
    summary = {
        "study": args.study, "h5ad": path, "label_source": label_source,
        "n_cells": int(n_cells), "n_genes": int(n_genes), "nnz": int(reader.indptr[-1]),
        "n_keys": int(len(keys)), "n_cells_labelled": int(lab["in_labels"].sum()),
        "n_cells_excl_label": int(lab["excl"].sum()), "rbfox3_gene_idx": rb,
        "total_counts": int(cell_counts.sum()), "seconds": round(time.time() - t0, 1),
    }
    with open(f"{args.outdir}/summary.json", "w") as f:
        json.dump(summary, f, indent=1)
    print(json.dumps(summary), flush=True)


if __name__ == "__main__":
    main()
