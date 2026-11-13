#!/usr/bin/env python
"""STEP 04 - GSE263468 only: read the CELLxGENE provenance flag `is_primary_data` from the original deposit.

Why: for the training-corpus question. CELLxGENE lists the 424,528-cell "all cells" dataset of this study
with is_primary_data = [True, False], i.e. some of its nuclei are declared duplicates of nuclei already
held in another CELLxGENE dataset. The same lab's earlier datasets (Otero-Garcia et al. 2022) are in the
CELLxGENE Census 2023-05-15 release that the Pan-human Azimuth training corpus was built from.

Blind: the original deposit's obs is opened with h5py. Only column NAMES are listed; values are read for
the obs index and `is_primary_data` alone. No cell-type, cluster or other author annotation is read.
The flag is not used for labelling; the labels were produced without it.
"""
import os
import sys
import time
from collections import Counter

import h5py
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h5ad_blind as hb

PROJ = os.environ["PROJ"]
OUT = os.environ["OUT"]
PREP = os.environ["PREP"]
STUDY = "GSE263468"
ORIG = os.path.join(PROJ, "data", STUDY, f"{STUDY}_processed_data.h5ad")
PREPARED = os.path.join(PREP, STUDY, f"{STUDY}_prepared.h5ad")
out_dir = os.path.join(OUT, STUDY, "checks")
os.makedirs(out_dir, exist_ok=True)

st = os.stat(ORIG)
print(f"original deposit {ORIG}: {st.st_size:,} bytes, mtime {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(st.st_mtime))}")
with h5py.File(ORIG, "r") as f:
    obs = f["obs"]
    cols = hb.column_names(obs)
    print("original obs column NAMES (values not read):", cols)
    if "is_primary_data" not in cols:
        print("RESULT: the original deposit has no is_primary_data column; nothing to report.")
        sys.exit(0)
    print("is_primary_data encoding:", hb.column_encoding(obs, "is_primary_data"))
    flag = hb.read_column(obs, "is_primary_data")
    orig_ids = hb.read_index(obs).astype(object)

with h5py.File(PREPARED, "r") as f:
    obs = f["obs"]
    prep_ids = hb.read_index(obs).astype(object)
    design = {c: np.array(["NA" if v is None else str(v) for v in hb.read_column(obs, c)], dtype=object)
              for c in hb.SAFE_OBS_COLS if c in hb.column_names(obs)}

flag = np.array([str(v) for v in flag], dtype=object)
print("original cells:", len(orig_ids), "| prepared cells:", len(prep_ids))
print("is_primary_data values:", dict(Counter(flag.tolist())))
print("first original ids:", orig_ids[:3].tolist(), "| first prepared ids:", prep_ids[:3].tolist())

stripped = np.array([p.split(":", 1)[1] for p in prep_ids], dtype=object)
same_order = len(orig_ids) == len(prep_ids) and bool(np.array_equal(stripped, orig_ids))
print("prepared order == original order, IDs equal after removing the study prefix:", same_order)
if not same_order:
    pos = pd.Series(np.arange(len(orig_ids)), index=pd.Index(orig_ids))
    if pos.index.is_unique and set(stripped) == set(orig_ids):
        flag = flag[pos.loc[stripped].to_numpy()]
        print("re-aligned to the prepared order by ID (IDs unique and the two sets are equal)")
    else:
        print("RESULT: cannot align the original deposit to the prepared object by ID; counts above are "
              "for the original deposit as a whole and no per-cell table is written.")
        sys.exit(0)

df = pd.DataFrame({"cell_id": prep_ids, "cellxgene_is_primary_data": flag})
for c, v in design.items():
    df[c] = v
n_false = int((df["cellxgene_is_primary_data"] == "False").sum())
print(f"nuclei flagged is_primary_data=False: {n_false:,} of {len(df):,} ({n_false / len(df):.1%})")
for c in [c for c in design if c != "sample_id"]:
    print(f"\nby {c}:\n" + pd.crosstab(df[c], df["cellxgene_is_primary_data"], margins=True).to_string())
if "sample_id" in design:
    per = df.groupby("sample_id")["cellxgene_is_primary_data"].agg(lambda s: (s == "False").mean())
    print(f"\nsamples: {per.size} | entirely non-primary: {(per == 1).sum()} | entirely primary: {(per == 0).sum()} "
          f"| mixed: {((per > 0) & (per < 1)).sum()}")
    tab = df.groupby(["sample_id", "technology", "sort_fraction", "region"]).agg(
        n=("cell_id", "size"), n_non_primary=("cellxgene_is_primary_data", lambda s: int((s == "False").sum()))).reset_index()
    tab.to_csv(os.path.join(out_dir, "cellxgene_is_primary_data_by_sample.csv"), index=False)
df[["cell_id", "cellxgene_is_primary_data"]].to_csv(
    os.path.join(OUT, STUDY, f"{STUDY}_cellxgene_is_primary_data.csv.gz"), index=False,
    compression={"method": "gzip", "compresslevel": 6, "mtime": 0})
print("\nwrote", os.path.join(OUT, STUDY, f"{STUDY}_cellxgene_is_primary_data.csv.gz"))
