"""What moved between F1's provisional class mapping and A13's tables (THRESHOLDS.md section 14), agent F3.

Usage: python f3_what_moved.py --old out/labels_v3/composition.tsv --new out/a13/labels/composition.tsv --out what_moved.tsv
One row per study x fraction x labelling x category (denominator all, all chemistries): nuclei and share under each
mapping and the difference. Selection and subtraction only.
"""

from __future__ import annotations

import argparse

import pandas as pd


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--old", required=True)
    ap.add_argument("--new", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    k = ["study", "fraction", "labelling", "category"]
    rd = lambda p: pd.read_csv(p, sep="\t", keep_default_na=False, na_values=[""])  # noqa: E731
    o, n = rd(a.old), rd(a.new)
    sel = lambda d: d[(d.denominator == "all") & (d.stratum == "all")][k + ["n_events", "estimate"]]  # noqa: E731
    m = sel(o).merge(sel(n), on=k, how="outer", suffixes=("_f1", "_a13")).fillna({"n_events_f1": 0, "n_events_a13": 0})
    m["n_moved"] = m.n_events_a13 - m.n_events_f1
    m["share_change"] = m.estimate_a13 - m.estimate_f1
    m = m[(m.n_events_f1 != 0) | (m.n_events_a13 != 0)].sort_values(k)
    m.to_csv(a.out, sep="\t", index=False, float_format="%.6g")
    ch = m[m.n_moved != 0]
    print(f"{len(ch)} rows changed of {len(m)}")


if __name__ == "__main__":
    main()
