"""Cross-check n_counts, n_genes, pct_mito against F1's independent computation (harvest/counts/<GSE>_counts.tsv.gz).

Read-only on F1's files. Writes one line per study to <out-dir>/check_against_f1.tsv.
Usage: python 03_check_against_f1.py --out-dir ... --f1-dir .../harvest/counts --studies GSE263468 ...
"""
import argparse
import os

import numpy as np
import pandas as pd


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--f1-dir", required=True)
    ap.add_argument("--studies", nargs="+", required=True)
    a = ap.parse_args()
    rows = []
    for s in a.studies:
        f1 = os.path.join(a.f1_dir, f"{s}_counts.tsv.gz")
        mine = os.path.join(a.out_dir, "per_study", f"{s}_evidence.tsv.gz")
        if not (os.path.exists(f1) and os.path.exists(mine)):
            rows.append({"study": s, "status": "not compared: file missing"})
            continue
        A = pd.read_csv(mine, sep="\t", usecols=["cell_key", "n_counts", "n_genes", "pct_mito"],
                        keep_default_na=False, dtype={"cell_key": str})
        B = pd.read_csv(f1, sep="\t", keep_default_na=False, dtype={"cell_key": str})
        m = A.merge(B, on="cell_key", how="outer", suffixes=("", "_f1"), indicator=True)
        both = m["_merge"] == "both"
        pa = pd.to_numeric(m.loc[both, "pct_mito"].replace("", np.nan))
        pb = pd.to_numeric(m.loc[both, "pct_mito_f1"].replace("", np.nan))
        rows.append({"study": s, "status": "compared",
                     "n_mine": len(A), "n_f1": len(B), "n_both": int(both.sum()),
                     "n_counts_equal": int((m.loc[both, "n_counts"].astype(int) == m.loc[both, "n_counts_f1"].astype(int)).sum()),
                     "n_genes_equal": int((m.loc[both, "n_genes"].astype(int) == m.loc[both, "n_genes_f1"].astype(int)).sum()),
                     "pct_mito_equal_1e-3": int((((pa - pb).abs() <= 1e-3) | (pa.isna() & pb.isna())).sum())})
    out = pd.DataFrame(rows)
    out.to_csv(os.path.join(a.out_dir, "check_against_f1.tsv"), sep="\t", index=False)
    print(out.to_string(index=False))


if __name__ == "__main__":
    main()
