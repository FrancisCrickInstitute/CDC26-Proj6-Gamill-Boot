#!/usr/bin/env python3
"""Microglia in GSE263468's two fractions under three readings of the MapMyCells (SEA-AD) labels, for F5's
glial positive control: the subclass alone (`Microglia-PVM` = microglia), F1's provisional rule (supertype
decides for Monocyte and Lymphocyte), and A13 (supertype; Micro-PVM_1 = other myeloid).

    python f4_microglia_readings.py --mapping cell_mapping.tsv.gz --out microglia_readings.tsv
"""

import argparse

import pandas as pd


def main(argv=None) -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--mapping", required=True)
    p.add_argument("--out", required=True)
    a = p.parse_args(argv)
    cols = ["study", "fraction", "chemistry_family"]
    srcs = ["f2_mmc", "custom_mmc"]
    use = cols + [f"{s}_{c}" for s in srcs for c in ("label_coarse", "class", "state_f1")]
    m = pd.read_csv(a.mapping, sep="\t", dtype=str, keep_default_na=False, usecols=use)
    m = m[m["study"] == "GSE263468"]
    rows = []
    for s in srcs:
        readings = {"subclass_only": m[f"{s}_label_coarse"] == "Microglia-PVM",
                    "f1_provisional": m[f"{s}_state_f1"] == "microglia",
                    "a13": m[f"{s}_class"] == "microglia"}
        for fam in ("all", "10x", "dropseq"):
            sel = m if fam == "all" else m[m["chemistry_family"] == fam]
            n = sel.groupby("fraction").size()
            for name, flag in readings.items():
                k = flag.loc[sel.index].groupby(sel["fraction"]).sum()
                share = k / n
                rows.append({"labelling": s, "chemistry": fam, "reading": name,
                             "microglia_neun_sorted": int(k.get("neun_sorted", 0)),
                             "cells_neun_sorted": int(n.get("neun_sorted", 0)),
                             "microglia_unsorted": int(k.get("unsorted", 0)),
                             "cells_unsorted": int(n.get("unsorted", 0)),
                             "share_ratio_unsorted_over_sorted": float(share.get("unsorted") / share.get("neun_sorted"))
                             if share.get("neun_sorted", 0) > 0 else float("nan")})
    pd.DataFrame(rows).to_csv(a.out, sep="\t", index=False, float_format="%.4g")
    print(pd.DataFrame(rows).to_string(index=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
