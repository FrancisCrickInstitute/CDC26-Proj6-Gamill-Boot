#!/usr/bin/env python
"""F2 step 4: does a nucleus's MapMyCells label depend on which other nuclei are in the query file?

Compares, for the same nuclei, (A) the full NeuN-sorted run with the subset run at the same seed (the
question asked), (B) the subset run at seed 0 with seed 1 (the bootstrap's noise floor on an unchanged
file), and (C) the subset run at seed 0 with its repeat (determinism). Per level: share of nuclei with
the same label (Wilson 95% interval, nuclei treated as independent), the same by band of bootstrapping
probability, total variation distance between the label compositions (how far a composition moves), and
the mean absolute change in each quality measure. Also checks that every run used the same marker genes,
and, for each quality measure, its AUC for predicting that a label is reproduced.
No label is tabulated: only agreement rates are reported.

Usage: python 04_independence.py --full runs/neun_sorted --subset0 runs/subset_n5000_seed0 \
         --subset1 runs/subset_n5000_seed1 --subset0-repeat runs/subset_n5000_seed0_repeat \
         --other-runs runs/unsorted --outdir independence
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import norm, rankdata

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mmc_io import LEVELS, read_mapping_csv, run_csv  # noqa: E402

BANDS = [(0.0, 0.5, "[0,0.5)"), (0.5, 0.9, "[0.5,0.9)"), (0.9, 0.99995, "[0.9,1)"), (0.99995, 2.0, "1")]


def wilson(k, n, z=norm.ppf(0.975)):
    if n == 0:
        return (np.nan, np.nan)
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (c - h, c + h)


def auc(score, positive):
    """P(score of a positive > score of a negative), ties counted half (Mann-Whitney)."""
    score = np.asarray(score, float)
    positive = np.asarray(positive, bool)
    n1, n0 = positive.sum(), (~positive).sum()
    if n1 == 0 or n0 == 0:
        return np.nan
    r = rankdata(score)
    return float((r[positive].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))


def marker_lookup(run_dir):
    p = Path(run_dir) / "mapping.json"
    with open(p) as fh:
        blob = json.load(fh)
    mk = blob.get("marker_genes")
    if mk is None:
        mk = blob.get("metadata", {}).get("marker_genes")
    return {k: sorted(v) for k, v in (mk or {}).items() if isinstance(v, list)}


def compare(a, b, name, rows, band_rows, tvd_rows, delta_rows):
    cells = a.index.intersection(b.index)
    a, b = a.loc[cells], b.loc[cells]
    for lv in LEVELS:
        same = (a[f"{lv}_label"].to_numpy() == b[f"{lv}_label"].to_numpy())
        k, n = int(same.sum()), int(same.size)
        lo, hi = wilson(k, n)
        rows.append({"comparison": name, "level": lv, "n": n, "n_same": k, "share_same": k / n,
                     "wilson_lo": lo, "wilson_hi": hi, "n_differ": n - k})
        p = a[f"{lv}_bootstrapping_probability"].to_numpy()
        for lo_b, hi_b, lab in BANDS:
            sel = (p >= lo_b) & (p < hi_b)
            kk, nn = int(same[sel].sum()), int(sel.sum())
            wl, wh = wilson(kk, nn)
            band_rows.append({"comparison": name, "level": lv, "prob_band_first_run": lab, "n": nn, "n_same": kk,
                              "share_same": kk / nn if nn else np.nan, "wilson_lo": wl, "wilson_hi": wh})
        pa = a[f"{lv}_label"].value_counts(normalize=True)
        pb = b[f"{lv}_label"].value_counts(normalize=True)
        tvd = 0.5 * pa.subtract(pb, fill_value=0).abs().sum()
        tvd_rows.append({"comparison": name, "level": lv, "n": n, "total_variation_distance": tvd,
                         "max_abs_share_change": float(pa.subtract(pb, fill_value=0).abs().max())})
        for m in ("bootstrapping_probability", "avg_correlation"):
            d = b[f"{lv}_{m}"].to_numpy() - a[f"{lv}_{m}"].to_numpy()
            delta_rows.append({"comparison": name, "level": lv, "measure": m, "mean_abs_diff": float(np.abs(d).mean()),
                               "mean_abs_diff_same_label": float(np.abs(d[same]).mean()) if same.any() else np.nan,
                               "max_abs_diff": float(np.abs(d).max())})
    return a, b


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--full", required=True)
    ap.add_argument("--subset0", required=True)
    ap.add_argument("--subset1", required=True)
    ap.add_argument("--subset0-repeat", required=True)
    ap.add_argument("--other-runs", nargs="*", default=[])
    ap.add_argument("--outdir", required=True)
    a = ap.parse_args()
    out = Path(a.outdir)
    out.mkdir(parents=True, exist_ok=True)

    full, _ = read_mapping_csv(run_csv(a.full))
    s0, _ = read_mapping_csv(run_csv(a.subset0))
    s1, _ = read_mapping_csv(run_csv(a.subset1))
    s0r, _ = read_mapping_csv(run_csv(a.subset0_repeat))
    info = {"n_subset": int(len(s0)), "subset_in_full": bool(s0.index.isin(full.index).all()),
            "subset_runs_same_cells": bool(set(s0.index) == set(s1.index) == set(s0r.index))}

    rows, band_rows, tvd_rows, delta_rows = [], [], [], []
    f_sub, s0_vs_f = compare(full.loc[s0.index], s0, "A_full_vs_subset_seed0", rows, band_rows, tvd_rows, delta_rows)
    compare(s0, s1, "B_subset_seed0_vs_seed1", rows, band_rows, tvd_rows, delta_rows)
    compare(s0, s0r, "C_subset_seed0_vs_repeat", rows, band_rows, tvd_rows, delta_rows)
    pd.DataFrame(rows).to_csv(out / "agreement.tsv", sep="\t", index=False, float_format="%.5f")
    pd.DataFrame(band_rows).to_csv(out / "agreement_by_prob_band.tsv", sep="\t", index=False, float_format="%.5f")
    pd.DataFrame(tvd_rows).to_csv(out / "composition_shift.tsv", sep="\t", index=False, float_format="%.5f")
    pd.DataFrame(delta_rows).to_csv(out / "quality_measure_change.tsv", sep="\t", index=False, float_format="%.5f")

    # AUC of each quality measure for predicting that the label is reproduced
    auc_rows = []
    for name, first, second in (("A_full_vs_subset_seed0", f_sub, s0), ("B_subset_seed0_vs_seed1", s0, s1)):
        for lv in LEVELS:
            same = first[f"{lv}_label"].to_numpy() == second.loc[first.index, f"{lv}_label"].to_numpy()
            for m in ("bootstrapping_probability", "avg_correlation", "aggregate_probability"):
                auc_rows.append({"comparison": name, "level": lv, "measure_from_first_run": m,
                                 "n_reproduced": int(same.sum()), "n_not_reproduced": int((~same).sum()),
                                 "auc": auc(first[f"{lv}_{m}"], same)})
    pd.DataFrame(auc_rows).to_csv(out / "auc_reproduced.tsv", sep="\t", index=False, float_format="%.4f")

    # marker genes: identical across every run?
    runs = [a.full, a.subset0, a.subset1, a.subset0_repeat] + list(a.other_runs)
    lookups = {}
    for r in runs:
        try:
            lookups[r] = marker_lookup(r)
        except Exception as exc:  # noqa: BLE001
            lookups[r] = f"unreadable: {exc}"
    ref = lookups[a.full]
    mk = {"runs": runs}
    if isinstance(ref, dict):
        allg = set().union(*ref.values()) if ref else set()
        mk["full_run_n_parent_nodes_with_markers"] = len(ref)
        mk["full_run_n_distinct_marker_genes"] = len(allg)
        mk["full_run_markers_per_node_min_median_max"] = (
            [int(np.min([len(v) for v in ref.values()])), float(np.median([len(v) for v in ref.values()])),
             int(np.max([len(v) for v in ref.values()]))] if ref else None)
        mk["identical_to_full_run"] = {r: (lookups[r] == ref) if isinstance(lookups[r], dict) else lookups[r]
                                       for r in runs}
    else:
        mk["error"] = ref
    info["markers"] = mk
    (out / "independence_summary.json").write_text(json.dumps(info, indent=2, default=str))
    print(json.dumps(info, indent=2, default=str))
    print(pd.DataFrame(rows).to_string(index=False))
    print(pd.DataFrame(tvd_rows).to_string(index=False))
    print(pd.DataFrame(auc_rows).to_string(index=False))


if __name__ == "__main__":
    main()
