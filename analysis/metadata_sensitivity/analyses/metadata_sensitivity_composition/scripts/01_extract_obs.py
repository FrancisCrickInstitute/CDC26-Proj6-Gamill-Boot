"""B3 step 1: pull the per-cell columns composition needs out of every source, never touching a matrix.

For each team object (and the custom team's per-study prepared objects, which carry the harmonised
per-cell sample, donor and metadata for every deposited nucleus) read `obs` with h5py only and write
the low-cardinality columns (categoricals, strings, booleans, plus any column whose name says it is a
study, sample, donor or label) to work/obs/<name>.tsv.gz, with a column summary beside it.

For the clawbio seven-study run, whose cross-study object is not final, the per-study final labels
(tables/<GSE>/07_final/cell_annotations.csv.gz) are concatenated instead.

Usage: python scripts/01_extract_obs.py   (paths are fixed below; writes under $OUT/work/obs)
"""
import gzip
import os
import sys
import time
from collections import Counter

import h5py
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h5obs  # noqa: E402

RES = "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results"
OUT = f"{RES}/sort_audit/analyses/metadata_sensitivity_composition/work/obs"
STUDIES = ["GSE263468", "GSE243292", "GSE303823", "GSE284141", "GSE327289", "GSE138852", "GSE287652"]

H5 = {
    "cus_exc": f"{RES}/skills_custom/TIER1n2excGSE263468/final/TIER1n2excGSE263468_annotated.h5ad",
    "fab_exc": f"{RES}/fable5.1_skill/TIER1_TIER2_nobig/objects/06_annotation/06_final_annotated.h5ad",
    "cla_exc": f"{RES}/clawbio_skill/TIER1_TIER2_EXCLUDING_GSE263468/data/final/TIER1_TIER2_EXCLUDING_GSE263468_atlas_annotated.h5ad",
    "cus_all": f"{RES}/skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad",
    "fab_all": f"{RES}/fable5.1_skill/TIER1_TIER2/objects/06_annotated.h5ad",
}
for g in STUDIES:
    H5[f"prep_{g}"] = f"{RES}/skills_custom/TIER1n2/data_prep/{g}/{g}_prepared.h5ad"

KEY_WORDS = ("study", "sample", "donor", "library", "label", "type", "class", "celltype", "annot", "sort",
             "enrich", "region", "chem", "sex", "apoe", "diag", "stage", "status", "batch", "barcode", "keep", "qc",
             "doublet", "age", "pmi", "fraction", "dataset", "author", "condition", "group")
MAX_LEVELS = 5000


def wanted(obs, name):
    node = obs[name]
    low = name.lower()
    if any(w in low for w in KEY_WORDS) and not low.startswith(("score_", "log1p", "pct_counts", "total_counts")):
        return True
    if isinstance(node, h5py.Group):
        enc = node.attrs.get("encoding-type", "")
        enc = enc.decode() if isinstance(enc, bytes) else enc
        return enc == "categorical" or enc.startswith("nullable-bool") or enc.startswith("nullable-string")
    return node.dtype.kind in ("b", "S", "O") or h5py.check_string_dtype(node.dtype) is not None


def extract_h5(name, path):
    t0 = time.time()
    with h5py.File(path, "r") as f:
        obs = f["obs"]
        cols = [c for c in h5obs.column_names(obs) if wanted(obs, c)]
        data = {}
        summary = []
        for c in cols:
            v = h5obs.read_column(obs, c)
            cnt = Counter(v)
            summary.append((c, len(cnt), sorted(cnt.items(), key=lambda kv: -kv[1])[:80]))
            if len(cnt) <= MAX_LEVELS or any(w in c.lower() for w in ("sample", "donor", "barcode", "library")):
                data[c] = v
        idx = h5obs.read_index(obs)
    df = pd.DataFrame(data, index=pd.Index(idx, name="obs_name"))
    df.to_csv(f"{OUT}/{name}.tsv.gz", sep="\t", compression="gzip")
    with open(f"{OUT}/{name}_columns.txt", "w") as fh:
        fh.write(f"{path}\nn_obs={len(df)} unique_index={df.index.is_unique}\nkept columns: {list(df.columns)}\n")
        for c, n, top in summary:
            fh.write(f"[{c}] {n} distinct: {top}\n")
    print(f"{name}: {df.shape} in {time.time() - t0:.0f} s", flush=True)


def extract_clawbio_all():
    base = f"{RES}/clawbio_skill/TIER1_TIER2/tables"
    parts = []
    with open(f"{OUT}/cla_all_columns.txt", "w") as fh:
        for g in STUDIES:
            p = f"{base}/{g}/07_final/cell_annotations.csv.gz"
            if not os.path.exists(p):
                fh.write(f"{g}: MISSING {p}\n")
                continue
            d = pd.read_csv(p, dtype=str, keep_default_na=False)
            d.insert(0, "source_study", g)
            fh.write(f"{g}: {p} {d.shape} columns={list(d.columns)}\n")
            for c in d.columns:
                cnt = d[c].value_counts()
                if len(cnt) <= 200:
                    fh.write(f"   [{c}] {len(cnt)} distinct: {list(cnt.items())[:60]}\n")
                else:
                    fh.write(f"   [{c}] {len(cnt)} distinct; head={list(d[c].head(3))}\n")
            parts.append(d)
    df = pd.concat(parts, ignore_index=True)
    df.to_csv(f"{OUT}/cla_all.tsv.gz", sep="\t", index=False, compression="gzip")
    print(f"cla_all: {df.shape}", flush=True)


def main(which):
    os.makedirs(OUT, exist_ok=True)
    for name, path in H5.items():
        if which and name not in which:
            continue
        if not os.path.exists(path):
            print(f"{name}: MISSING {path}", flush=True)
            continue
        extract_h5(name, path)
    if not which or "cla_all" in which:
        extract_clawbio_all()
    print("ALL_DONE", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
