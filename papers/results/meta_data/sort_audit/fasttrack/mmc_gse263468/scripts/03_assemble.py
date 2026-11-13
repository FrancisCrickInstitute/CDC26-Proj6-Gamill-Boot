#!/usr/bin/env python
"""F2 step 3: assemble the per-cell MapMyCells labels of GSE263468 into one table, check it, and describe
the two quality measures over all nuclei pooled.

Inputs: the mapping CSV of each fraction run and the cell list of its query file; the prepared object
(only obs/orig_barcode is read, for the list of every deposited nucleus); the taxonomy from the precheck;
the supertype -> broad class table (scripts/supertype_to_broad.tsv). Nothing is tabulated by fraction or by any metadata: the runs are
pooled before any summary.

Outputs (in --outdir):
  labels.tsv.gz      cell_key, mmc_class, mmc_subclass, mmc_supertype, mmc_class_prob, mmc_subclass_prob,
                     mmc_supertype_prob, mmc_broad  (the columns of fast-track brief section 3)
  labels_qc.tsv.gz   cell_key, taxonomy IDs per level, avg_correlation and aggregate_probability per level
  vocab_to_class.tsv source, column, value, n_cells, broad_class, basis, subclass,
                     broad_class_from_subclass_only (one row per supertype; n_cells over all nuclei pooled)
  checks.json        every check and its result
  qc/quality_measures.tsv, qc/quality_histograms.tsv, qc/quality_vs_depth.tsv

Usage: python 03_assemble.py --run runs/neun_sorted query/query_neun_sorted.cells.txt.gz \
         --run runs/unsorted query/query_unsorted.cells.txt.gz --prepared P \
         --taxonomy precheck/taxonomy_sea_ad_mtg.tsv --broad-map scripts/supertype_to_broad.tsv --outdir .
"""
import argparse
import json
import re
import sys
from pathlib import Path

import anndata as ad
import h5py
import numpy as np
import pandas as pd
from scipy.stats import spearmanr

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mmc_io import LEVELS, read_cells, read_mapping_csv, run_csv  # noqa: E402

STUDY = "GSE263468"
N_EXPECTED = 424528
BROAD = {"excitatory_neuron", "inhibitory_neuron", "astrocyte", "oligodendrocyte", "oligodendrocyte_precursor",
         "microglia", "other_myeloid", "lymphoid", "endothelial", "mural", "fibroblast", "ependymal",
         "outside_vocabulary"}
MEASURES = {"bootstrapping_probability": "prob", "avg_correlation": "avg_corr", "aggregate_probability": "agg_prob"}


def depth_from_query(query_h5ad):
    """Total counts and detected genes per cell, read straight from the CSR arrays."""
    with h5py.File(query_h5ad, "r") as h:
        indptr = h["X/indptr"][()]
        data = h["X/data"][()]
        names = ad.io.read_elem(h["obs"]).index.astype(str)
    csum = np.concatenate([[0.0], np.cumsum(data, dtype=np.float64)])
    return pd.DataFrame({"n_counts": csum[indptr[1:]] - csum[indptr[:-1]], "n_genes": np.diff(indptr)}, index=names)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--run", nargs=2, action="append", required=True, metavar=("RUN_DIR", "CELLS"))
    ap.add_argument("--prepared", required=True)
    ap.add_argument("--taxonomy", required=True)
    ap.add_argument("--broad-map", required=True)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--n-expected", type=int, default=N_EXPECTED)
    a = ap.parse_args()
    out = Path(a.outdir)
    (out / "qc").mkdir(parents=True, exist_ok=True)
    checks = {}

    with h5py.File(a.prepared, "r") as h:
        barcodes = ad.io.read_elem(h["obs/orig_barcode"])
    barcodes = pd.Index(np.asarray(barcodes).astype(str))
    all_keys = pd.Index(f"{STUDY}:" + barcodes)
    checks["deposited_nuclei"] = int(len(all_keys))
    checks["deposited_nuclei_as_expected"] = bool(len(all_keys) == a.n_expected)
    checks["deposited_keys_unique"] = bool(all_keys.is_unique)

    parts, headers = [], {}
    depth = []
    for i, (run_dir, cells_path) in enumerate(a.run):
        df, header = read_mapping_csv(run_csv(run_dir))
        cells = pd.Index(read_cells(cells_path))
        tag = f"run{i + 1}"
        checks[f"{tag}_dir"] = run_dir
        checks[f"{tag}_rows"] = int(len(df))
        checks[f"{tag}_rows_equal_query_cells"] = bool(len(df) == len(cells) and set(df.index) == set(cells))
        headers[run_dir] = header
        parts.append(df)
        q = Path(cells_path.replace(".cells.txt.gz", ".h5ad"))
        if q.exists():
            depth.append(depth_from_query(q))
    lab = pd.concat(parts, axis=0)
    checks["runs_disjoint"] = bool(lab.index.is_unique)
    checks["union_equals_deposit"] = bool(set(lab.index) == set(all_keys))
    checks["n_rows"] = int(len(lab))
    pat = re.compile(rf"^{STUDY}:\S+$")
    checks["keys_match_rule"] = bool(all(pat.match(k) for k in lab.index))
    checks["csv_headers_identical_across_runs"] = bool(len({json.dumps(h[1:]) for h in headers.values()}) == 1)
    lab = lab.reindex(all_keys)
    checks["no_missing_after_reindex"] = bool(lab[[f"{lv}_label" for lv in LEVELS]].notna().all().all())

    tax = pd.read_csv(a.taxonomy, sep="\t", dtype=str, keep_default_na=False)
    tax_cols = [f"CCN20230505_{x}_label" for x in ("CLAS", "SUBC", "SUPT")]
    if all(c in tax.columns for c in tax_cols):
        trip = set(map(tuple, tax[tax_cols].to_numpy()))
        got = set(map(tuple, lab[[f"{lv}_label" for lv in LEVELS]].to_numpy()))
        checks["label_paths_in_taxonomy"] = bool(got <= trip)
    else:
        checks["label_paths_in_taxonomy"] = f"not checked: taxonomy columns {list(tax.columns)}"
    for lv in LEVELS:
        for m in MEASURES:
            v = lab[f"{lv}_{m}"]
            checks[f"{lv}_{m}_in_0_1"] = bool(((v >= 0) & (v <= 1.0001)).all()) if m != "avg_correlation" else \
                bool(((v >= -1.0001) & (v <= 1.0001)).all())

    # broad class: from the subclass, except supertypes that name another of the twelve classes
    # (pericytes and smooth muscle under VLMC; monocytes and lymphocytes under Microglia-PVM)
    bmap = pd.read_csv(a.broad_map, sep="\t", dtype=str, keep_default_na=False)
    checks["broad_map_values_valid"] = bool(set(bmap["broad_class"]) <= BROAD)
    checks["broad_map_supertypes_unique"] = bool(bmap["supertype"].is_unique)
    pairs = set(zip(bmap["subclass"], bmap["supertype"]))
    checks["broad_map_matches_label_paths"] = bool(
        set(zip(lab["subclass_name"], lab["supertype_name"])) <= pairs)
    broad = lab["supertype_name"].map(dict(zip(bmap["supertype"], bmap["broad_class"])))
    checks["every_supertype_mapped_to_broad"] = bool(broad.notna().all())
    broad = broad.fillna("outside_vocabulary")

    labels = pd.DataFrame({
        "cell_key": all_keys,
        "mmc_class": lab["class_name"].to_numpy(),
        "mmc_subclass": lab["subclass_name"].to_numpy(),
        "mmc_supertype": lab["supertype_name"].to_numpy(),
        "mmc_class_prob": lab["class_bootstrapping_probability"].to_numpy(),
        "mmc_subclass_prob": lab["subclass_bootstrapping_probability"].to_numpy(),
        "mmc_supertype_prob": lab["supertype_bootstrapping_probability"].to_numpy(),
        "mmc_broad": broad.to_numpy(),
    })
    qc = pd.DataFrame({"cell_key": all_keys})
    for lv in LEVELS:
        qc[f"mmc_{lv}_label"] = lab[f"{lv}_label"].to_numpy()
    for lv in LEVELS:
        qc[f"mmc_{lv}_avg_corr"] = lab[f"{lv}_avg_correlation"].to_numpy()
    for lv in LEVELS:
        qc[f"mmc_{lv}_agg_prob"] = lab[f"{lv}_aggregate_probability"].to_numpy()

    labels.to_csv(out / "labels.tsv.gz", sep="\t", index=False, float_format="%.4f")
    qc.to_csv(out / "labels_qc.tsv.gz", sep="\t", index=False, float_format="%.4f")

    # re-read and check what was written
    back = pd.read_csv(out / "labels.tsv.gz", sep="\t", dtype=str, keep_default_na=False)
    checks["written_rows"] = int(len(back))
    checks["written_columns"] = list(back.columns)
    checks["written_keys_unique"] = bool(back["cell_key"].is_unique)
    checks["written_keys_equal_deposit"] = bool(set(back["cell_key"]) == set(all_keys))
    checks["written_no_empty_values"] = bool((back != "").all().all())
    checks["written_one_row_per_nucleus"] = bool(len(back) == a.n_expected and back["cell_key"].is_unique)

    vc = labels["mmc_supertype"].value_counts()
    vocab = pd.DataFrame({"source": "f2_mapmycells_sea_ad_mtg", "column": "mmc_supertype", "value": bmap["supertype"],
                          "n_cells": bmap["supertype"].map(vc).fillna(0).astype(int),
                          "broad_class": bmap["broad_class"], "basis": bmap["basis"],
                          "subclass": bmap["subclass"],
                          "broad_class_from_subclass_only": bmap["broad_class_from_subclass_only"]})
    vocab.to_csv(out / "vocab_to_class.tsv", sep="\t", index=False)

    # quality measures, all nuclei pooled
    qs = [0.01, 0.05, 0.10, 0.25, 0.50, 0.75, 0.90, 0.99]
    rows, hist = [], []
    bins = np.round(np.arange(-1.0, 1.0001, 0.05), 2)
    for lv in LEVELS:
        for m in MEASURES:
            v = lab[f"{lv}_{m}"].to_numpy(float)
            r = {"level": lv, "measure": m, "n": int(v.size), "mean": float(v.mean())}
            r.update({f"q{int(q * 100):02d}": float(np.quantile(v, q)) for q in qs})
            r["iqr"] = r["q75"] - r["q25"]
            for t in (0.5, 0.7, 0.9, 0.95):
                r[f"share_ge_{t}"] = float((v >= t).mean())
            r["share_eq_1"] = float((v >= 0.99995).mean())
            rows.append(r)
            cnt, edges = np.histogram(v, bins=bins)
            for c, lo, hi in zip(cnt, edges[:-1], edges[1:]):
                if c:
                    hist.append({"level": lv, "measure": m, "bin_lo": lo, "bin_hi": hi, "n": int(c)})
    pd.DataFrame(rows).to_csv(out / "qc/quality_measures.tsv", sep="\t", index=False, float_format="%.4f")
    pd.DataFrame(hist).to_csv(out / "qc/quality_histograms.tsv", sep="\t", index=False)

    corr_rows = []
    for lv in LEVELS:
        rho = spearmanr(lab[f"{lv}_bootstrapping_probability"], lab[f"{lv}_avg_correlation"]).statistic
        corr_rows.append({"level": lv, "x": "bootstrapping_probability", "y": "avg_correlation", "spearman": rho})
    if depth:
        d = pd.concat(depth).reindex(all_keys)
        checks["depth_rows_complete"] = bool(d.notna().all().all())
        for lv in LEVELS:
            for m in ("bootstrapping_probability", "avg_correlation"):
                for dv in ("n_counts", "n_genes"):
                    rho = spearmanr(lab[f"{lv}_{m}"], d[dv]).statistic
                    corr_rows.append({"level": lv, "x": m, "y": dv, "spearman": rho})
        # avg_correlation among nuclei the bootstrap calls near-certain, by depth band (pooled)
        band = pd.qcut(d["n_genes"], 5, labels=[f"n_genes_q{i}" for i in range(1, 6)])
        rows = []
        for lv in LEVELS:
            p = lab[f"{lv}_bootstrapping_probability"]
            c = lab[f"{lv}_avg_correlation"]
            for b in band.cat.categories:
                sel = (band == b).to_numpy()
                rows.append({"level": lv, "depth_band": b, "n": int(sel.sum()),
                             "n_genes_median": float(d["n_genes"][sel].median()),
                             "prob_share_ge_0.9": float((p[sel] >= 0.9).mean()),
                             "prob_median": float(p[sel].median()), "avg_corr_median": float(c[sel].median()),
                             "avg_corr_q10": float(c[sel].quantile(0.1))})
        pd.DataFrame(rows).to_csv(out / "qc/quality_by_depth_band.tsv", sep="\t", index=False, float_format="%.4f")
    pd.DataFrame(corr_rows).to_csv(out / "qc/quality_vs_depth.tsv", sep="\t", index=False, float_format="%.4f")

    checks["all_passed"] = bool(all(v for k, v in checks.items()
                                    if isinstance(v, bool)))
    (out / "checks.json").write_text(json.dumps(checks, indent=2, default=str))
    print(json.dumps(checks, indent=2, default=str))
    if not checks["all_passed"]:
        sys.exit("checks failed")


if __name__ == "__main__":
    main()
