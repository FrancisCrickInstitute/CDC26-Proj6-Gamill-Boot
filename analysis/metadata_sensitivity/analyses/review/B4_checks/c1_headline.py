"""Check 1: recompute B4's headline p-values and percentiles from the per-run JSONs, with every null draw now present.

Reads nemo_copy/<tag>/results/*.json (copied read-only from B4's NEMO work folder).
"""
import glob
import json
import sys

import numpy as np
import pandas as pd

pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 60)
tag = sys.argv[1] if len(sys.argv) > 1 else "EXC_custom"
D = f"nemo_copy/{tag}"
R = pd.DataFrame([json.load(open(f)) for f in glob.glob(f"{D}/results/*.json")])
R.to_csv(f"out_{tag}_all_runs.tsv", sep="\t", index=False)
print(R["kind"].value_counts().to_dict())


def pp(x, nv):
    nv = np.asarray(nv, float)
    return (1 + (nv <= x).sum()) / (len(nv) + 1), 100 * ((nv < x).sum() + 0.5 * (nv == x).sum()) / len(nv)


rows = []
for hid, g in R[R.kind == "match"].groupby("half_id"):
    h = R[(R.kind == "half") & (R.half_id == hid)].iloc[0]
    for arm in "HU":
        for m in ("ami", "knn_pres", "mean_best_jaccard", "ari"):
            nv = g[f"{m}_{arm}"].astype(float).to_numpy()
            x = float(h[f"{m}_{arm}"])
            p, pc = pp(x, nv)
            p2 = min(1.0, 2 * min(p, (1 + (nv >= x).sum()) / (len(nv) + 1)))
            rows.append(dict(half=hid, arm=arm, measure=m, R=len(nv), half_value=round(x, 4),
                             null_median=round(np.median(nv), 4), null_sd=round(np.std(nv, ddof=1), 4),
                             null_min=round(nv.min(), 4), null_max=round(nv.max(), 4),
                             n_le=int((nv <= x).sum()), p_lower=round(p, 4), pct=round(pc, 1), p_two_sided=round(p2, 4)))
T = pd.DataFrame(rows)
T.to_csv(f"out_{tag}_headline_recomputed.tsv", sep="\t", index=False)
print(T[T.measure.isin(["ami", "knn_pres"])].to_string(index=False))
# verdicts
V = T[T.measure.isin(["ami", "knn_pres"])].groupby(["half", "arm"]).agg(minp=("p_lower", "min"), R=("R", "min"))
V["verdict"] = np.where(V.minp <= 0.025, "changes", "holds")
print(V.unstack("arm").to_string())
