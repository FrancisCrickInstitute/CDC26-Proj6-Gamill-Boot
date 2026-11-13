"""Check that a new version of cells.tsv.gz keeps every column of the old one unchanged, cell for cell.

Usage: python 03_compare_versions.py OLD.tsv.gz NEW.tsv.gz
Prints, per shared column, the number of cells that differ; exits 1 if any differ or rows differ.
"""
import sys

import pandas as pd

old = pd.read_csv(sys.argv[1], sep="\t", dtype=str, keep_default_na=False)
new = pd.read_csv(sys.argv[2], sep="\t", dtype=str, keep_default_na=False)
print("old", old.shape, "new", new.shape)
ok = old.shape[0] == new.shape[0] and (old["cell_key"].values == new["cell_key"].values).all()
print("same rows in same order:", ok)
shared = [c for c in old.columns if c in new.columns]
print("columns only in old:", [c for c in old.columns if c not in new.columns])
print("columns only in new:", [c for c in new.columns if c not in old.columns])
print("old columns are a prefix of new:", list(new.columns[:len(old.columns)]) == list(old.columns))
for c in shared:
    n = int((old[c].values != new[c].values).sum()) if ok else -1
    if n:
        ok = False
    print(f"{c}\t{n}")
print("UNCHANGED" if ok else "DIFFERENT")
sys.exit(0 if ok else 1)
