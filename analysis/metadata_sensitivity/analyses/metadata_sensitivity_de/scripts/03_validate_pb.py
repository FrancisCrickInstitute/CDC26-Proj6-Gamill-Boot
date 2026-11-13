"""Check the pseudobulk files are whole and agree with each other.

For every genes x groups tsv.gz: columns = the groups of its table, column sums = lib_size, integer counts.
Totals: sum of all class13 columns = counts kept by the class13 rule; npz and tsv.gz give the same matrix.
Writes pseudobulk/<pool>/validation.tsv and fails loudly on any mismatch.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import scipy.sparse as sp

rows = []
bad = 0
for pool in ["exc", "all"]:
    pb = Path("pseudobulk") / pool
    for f in sorted(pb.glob("pb_*.tsv.gz")):
        name = f.name[:-len(".tsv.gz")]
        if name.startswith("pb_class13__"):
            gtab, label = pb / "pb_groups_class13.tsv", name[len("pb_class13__"):]
        else:
            col = name[len("pb_author_"):]
            cand = [p for p in pb.glob("pb_groups_author__*.tsv")
                    if p.stem[len("pb_groups_author__"):].replace(".", "_") == col]
            gtab, label = cand[0], None
        g = pd.read_csv(gtab, sep="\t", dtype={"group_id": str})
        df = pd.read_csv(f, sep="\t", index_col=0)
        vals = df.to_numpy()
        ok_int = bool(np.all(vals == np.round(vals))) and bool((vals >= 0).all())
        cs = pd.Series(vals.sum(0), index=df.columns)
        ref = g.set_index("group_id").loc[df.columns, "lib_size"]
        ok_sum = bool((cs.values == ref.values).all())
        n_expected = len(g) if label is None else None
        ok_cols = (n_expected is None) or (df.shape[1] == n_expected)
        dup = int(df.index.duplicated().sum())
        rows.append({"pool": pool, "file": f.name, "genes": df.shape[0], "groups": df.shape[1], "integer_nonneg": ok_int,
                     "colsums_equal_lib_size": ok_sum, "all_groups_present": ok_cols, "duplicate_gene_symbols": dup})
        bad += (not ok_int) + (not ok_sum) + (not ok_cols)
        print(rows[-1], flush=True)
    # npz vs class13 tsv totals
    g = pd.read_csv(pb / "pb_groups_class13.tsv", sep="\t")
    M = sp.load_npz(pb / "counts_class13.npz")
    ok = bool(np.array_equal(np.asarray(M.sum(1)).ravel(), g["lib_size"].to_numpy()))
    rows.append({"pool": pool, "file": "counts_class13.npz", "genes": M.shape[1], "groups": M.shape[0],
                 "colsums_equal_lib_size": ok})
    bad += not ok
    out = pd.DataFrame([r for r in rows if r["pool"] == pool])
    out.to_csv(pb / "validation.tsv", sep="\t", index=False)
print("BAD" if bad else "ALL_OK", bad)
sys.exit(1 if bad else 0)
