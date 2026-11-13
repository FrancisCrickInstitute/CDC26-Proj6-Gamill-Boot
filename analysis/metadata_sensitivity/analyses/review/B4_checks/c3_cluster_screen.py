"""Check 3: the per-cluster "lost with the flag" screen.

(a) Its false-positive rate under the null, by applying B4's rule (methods 1.7, 05_aggregate.py) to each matched random
    subset in turn as if it were the half, against the other matched subsets of the same half (leave one out).
    Expected count of "lost with the flag" among the eligible half x cluster pairs = sum over pairs of that rate.
(b) Whether the null runs a pair is compared with hold a similar number of the cluster's cells as the half.
(c) The flagged pairs with all draws now in.
"""
import glob
import json

import numpy as np
import pandas as pd

pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 40)
D = "nemo_copy/EXC_custom"
R = pd.read_csv("out_EXC_custom_all_runs.tsv", sep="\t")
R = R[R.kind.isin(["half", "match"])]
CL = pd.concat([pd.read_parquet(f"{D}/results/{t}_clusters.parquet") for t in R.task_id], ignore_index=True)
CL = CL.merge(R[["task_id", "kind", "half_id"]], on="task_id")


def rule(J, null):
    """B4's rule; null = best Jaccards of assessable null runs (>= 10)."""
    med = np.median(null)
    return (J <= 0.5) and (med > 0.5) and (J < np.quantile(null, 0.05))


rows = []
for (hid, arm, c), g in CL.groupby(["half_id", "arm", "ref_cluster"]):
    h = g[g.kind == "half"]
    if h.empty or int(h["n_in_subset"].iloc[0]) < 30:
        continue
    nl = g[(g.kind == "match") & g.assessable]
    if len(nl) < 10:
        continue
    J = float(h["best_jaccard"].iloc[0])
    nv = nl["best_jaccard"].to_numpy()
    # leave-one-out false-positive rate of the rule among the null runs (each null run treated as the half)
    fl = [rule(nv[i], np.delete(nv, i)) for i in range(len(nv))]
    rows.append(dict(half=hid, arm=arm, ref_cluster=c, n_in_half=int(h["n_in_subset"].iloc[0]),
                     null_n_median=float(nl["n_in_subset"].median()), null_n_min=int(nl["n_in_subset"].min()),
                     R_assessable=len(nl), R_all=int((g.kind == "match").sum()), best_J=J,
                     null_median=float(np.median(nv)), null_q05=float(np.quantile(nv, 0.05)),
                     n_null_le=int((nv <= J).sum()), flagged=rule(J, nv), loo_fp_rate=float(np.mean(fl)),
                     null_frac_le_0_5=float(np.mean(nv <= 0.5))))
S = pd.DataFrame(rows)
S.to_csv("out_EXC_custom_cluster_screen.tsv", sep="\t", index=False)
for arm in "HU":
    s = S[S.arm == arm]
    print(f"arm {arm}: eligible pairs {len(s)}; flagged now {int(s.flagged.sum())}; expected under the null "
          f"(sum of LOO rates) {s.loo_fp_rate.sum():.2f}; pairs with null median > 0.5: {(s.null_median > 0.5).sum()}")
print(S[S.flagged].sort_values(["arm", "half"]).to_string(index=False))
# Poisson-binomial tail: P(at least the observed number) under independent pairs with the LOO rates
from itertools import product  # noqa: F401
for arm in "HU":
    s = S[S.arm == arm]
    p = s.loo_fp_rate.to_numpy()
    dist = np.array([1.0])
    for q in p:
        dist = np.convolve(dist, [1 - q, q])
    k = int(s.flagged.sum())
    print(f"arm {arm}: P(>= {k} flagged | null, independent pairs) = {dist[k:].sum():.3g}")
# small-n comparisons: half has far fewer cells of the cluster than the null runs it is compared with
S["n_ratio"] = S.n_in_half / S.null_n_median
print("\nflagged pairs: cells of the cluster in the half vs in the null runs")
print(S[S.flagged][["half", "arm", "ref_cluster", "n_in_half", "null_n_median", "null_n_min", "n_ratio"]].to_string(index=False))
print("\npairs where the half holds < 1/3 of the null's median cells of the cluster:", int((S.n_ratio < 1 / 3).sum()),
      "of", len(S))
