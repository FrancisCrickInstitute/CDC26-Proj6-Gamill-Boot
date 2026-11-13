#!/usr/bin/env python3
"""What moved between the run on F1's provisional classes and the run on A13's definitive tables.

Per study x subset x labelling x denominator x class: Jaccard, Wilson and jackknife intervals and the
verdict before and after, and the cells whose class changed (from the new mapping, which carries each
cell's provisional state in <source>_state_f1). Also every changed cell as a tidy count table, and the
summary measures before and after.

    python f4_diff.py --old runs/real_r1 --new runs/real_r2_a13 --out DIR
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

MAPPED_ORDER = ["custom_curated", "fable", "clawbio", "custom_mmc", "f2_mmc", "azimuth"]
CLASSES = ["excitatory_neuron", "inhibitory_neuron", "astrocyte", "oligodendrocyte", "oligodendrocyte_precursor",
           "microglia", "other_myeloid", "lymphoid", "endothelial", "mural", "fibroblast", "ependymal"]
KEYS = ["study", "subset", "labelling", "denominator", "class"]


GROUP = {"[unplaced]": "[outside_vocabulary]", "[no_class]": "[no_label]", "[dropped_by_qc]": "[absent]",
         "[not_in_object]": "[absent]", "[no_source_gives_a_class]": "[absent]"}


def grouped(a: np.ndarray) -> np.ndarray:
    """The state the statistics see: a class, [outside_vocabulary], [no_label] or [absent]."""
    return pd.Series(a).replace(GROUP).to_numpy().astype(object)


def states(m: pd.DataFrame) -> dict[str, tuple[np.ndarray, np.ndarray]]:
    """(provisional state, new state) per cell and labelling, as the statistics see them."""
    out = {}
    names = [c[:-len("_relation")] for c in m.columns if c.endswith("_relation") and c != "mapped_relation"]
    for n in names:
        new = np.where(m[f"{n}_class"] != "", m[f"{n}_class"], "[" + m[f"{n}_reason"] + "]")
        old = m[f"{n}_state_f1"].to_numpy() if f"{n}_state_f1" in m.columns else new
        out[n] = (grouped(np.asarray(old, dtype=object)), grouped(np.asarray(new, dtype=object)))
    # the best-available label, rebuilt from the provisional states with the same order
    present = [n for n in MAPPED_ORDER if n in out]
    for k, which in ((0, "old"), (1, "new")):
        pick = np.full(len(m), "[no_source_gives_a_class]", dtype=object)
        for n in reversed(present):
            st = out[n][k]
            has = np.isin(st, CLASSES)
            pick[has] = st[has]
        if which == "old":
            old_m = pick
        else:
            new_m = pick
    out["mapped"] = (old_m, new_m)
    return out


def subsets(m: pd.DataFrame) -> list[tuple[str, np.ndarray]]:
    res = [("all", np.ones(len(m), bool))]
    fr = sorted(set(m["fraction"]) - {""})
    ch = sorted(set(m["chemistry_family"]) - {""})
    res += [(f"fraction={f}", (m["fraction"] == f).to_numpy()) for f in fr]
    res += [(f"chemistry={c}", (m["chemistry_family"] == c).to_numpy()) for c in ch]
    res += [(f"fraction={f}&chemistry={c}", ((m["fraction"] == f) & (m["chemistry_family"] == c)).to_numpy())
            for f in fr for c in ch]
    return res


def main(argv=None) -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--old", required=True)
    p.add_argument("--new", required=True)
    p.add_argument("--out", required=True)
    a = p.parse_args(argv)
    old, new, out = Path(a.old), Path(a.new), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    m = pd.read_csv(new / "cell_mapping.tsv.gz", sep="\t", dtype=str, keep_default_na=False, na_filter=False)
    st = states(m)

    # every changed cell, as counts
    rows = []
    for n, (o, w) in st.items():
        ch = o != w
        if ch.any():
            g = pd.DataFrame({"study": m["study"][ch], "fraction": m["fraction"][ch],
                              "chemistry_family": m["chemistry_family"][ch], "state_f1": o[ch], "state_a13": w[ch]})
            g = g.groupby(list(g.columns)).size().rename("n_cells").reset_index()
            g.insert(3, "labelling", n)
            rows.append(g)
    changes = pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()
    changes.sort_values(["study", "labelling", "fraction", "n_cells"], ascending=[True, True, True, False]) \
        .to_csv(out / "class_changes.tsv", sep="\t", index=False)
    print("class_changes.tsv:", len(changes), "rows")

    # moved in and out, per study x subset x labelling x class
    moved = []
    for study, idx in m.groupby("study").indices.items():
        sm = m.iloc[idx]
        for sub, mask in subsets(sm):
            if not mask.any():
                continue
            for n, (o, w) in st.items():
                oo, ww = o[idx][mask], w[idx][mask]
                for k in CLASSES:
                    out_k = int(((oo == k) & (ww != k)).sum())
                    in_k = int(((ww == k) & (oo != k)).sum())
                    moved.append({"study": study, "subset": sub, "labelling": n, "class": k,
                                  "n_cells_moved_out": out_k, "n_cells_moved_in": in_k,
                                  "n_cells_class_changed": out_k + in_k})
    moved = pd.DataFrame(moved)

    cols = ["jaccard", "wilson_lo", "wilson_hi", "jk_lo", "jk_hi", "n_union", "n_intersection", "verdict",
            "verdict_jackknife", "suppressed"]

    def per_class(run: Path) -> pd.DataFrame:
        f = pd.read_csv(run / "per_class_jaccard.tsv", sep="\t")
        f = f[f["source_a"] == "authors"].rename(columns={"source_b": "labelling"})
        return f[KEYS + cols + ["in_shared_set"]]

    po, pn = per_class(old), per_class(new)
    d = po.merge(pn, on=KEYS, how="outer", suffixes=("_f1", "_a13"))
    d = d.merge(moved, on=["study", "subset", "labelling", "class"], how="left")
    d["delta_jaccard"] = d["jaccard_a13"] - d["jaccard_f1"]
    d["verdict_changed"] = d["verdict_f1"].fillna("absent") != d["verdict_a13"].fillna("absent")
    order = ["custom_curated", "custom_mmc", "fable", "clawbio", "mapped", "azimuth", "f2_mmc"]
    d["_o"] = d["labelling"].map({k: i for i, k in enumerate(order)})
    d = d.sort_values(["study", "subset", "denominator", "_o", "class"]).drop(columns="_o")
    d.to_csv(out / "diff_vs_f1_provisional.tsv", sep="\t", index=False, float_format="%.6g", na_rep="NA")
    print("diff_vs_f1_provisional.tsv:", len(d), "rows;", int(d["verdict_changed"].sum()), "verdicts changed")

    def summ(run: Path) -> pd.DataFrame:
        f = pd.read_csv(run / "summary_metrics.tsv", sep="\t")
        f = f[f["source_a"] == "authors"].rename(columns={"source_b": "labelling"})
        return f[["study", "subset", "labelling", "denominator", "metric", "estimate", "jk_lo", "jk_hi",
                  "wilson_lo", "wilson_hi", "n_cells", "n_donors"]]

    s = summ(old).merge(summ(new), on=["study", "subset", "labelling", "denominator", "metric"], how="outer",
                        suffixes=("_f1", "_a13"))
    s["delta"] = s["estimate_a13"] - s["estimate_f1"]
    s.to_csv(out / "diff_summary_vs_f1_provisional.tsv", sep="\t", index=False, float_format="%.6g", na_rep="NA")
    print("diff_summary_vs_f1_provisional.tsv:", len(s), "rows")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
