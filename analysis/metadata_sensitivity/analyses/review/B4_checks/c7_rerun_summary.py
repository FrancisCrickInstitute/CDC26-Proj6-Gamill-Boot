"""Check 7: the reviewer's reruns of three halves with six further seeds each (NEMO job 63974315), against B4's matched
null. If the original single run was typical of the half, the reruns should sit near it; if it was a seed outlier, they
should scatter across the null.
"""
import glob
import json

import numpy as np
import pandas as pd

pd.set_option("display.width", 250)
R = pd.read_csv("out_EXC_custom_all_runs.tsv", sep="\t")
RR = pd.DataFrame([json.load(open(f)) for f in glob.glob("rerun_out/EXC_custom/*.json")])
print("reruns:", RR.groupby("half_id").size().to_dict())
rows = []
for hid, g in RR.groupby("half_id"):
    nl = R[(R.kind == "match") & (R.half_id == hid)]
    h0 = R[(R.kind == "half") & (R.half_id == hid)].iloc[0]
    for arm in "HU":
        for m in ("ami", "knn_pres", "mean_best_jaccard"):
            nv = nl[f"{m}_{arm}"].to_numpy(float)
            pc = lambda x: 100 * ((nv < x).sum() + 0.5 * (nv == x).sum()) / len(nv)  # noqa: E731
            reps = g[f"{m}_{arm}"].to_numpy(float)
            rows.append(dict(half=hid, arm=arm, measure=m, R_null=len(nv), null_median=round(np.median(nv), 4),
                             original=round(float(h0[f"{m}_{arm}"]), 4), original_pct=round(pc(h0[f"{m}_{arm}"]), 1),
                             reruns=" ".join(f"{x:.4f}" for x in sorted(reps)),
                             rerun_pcts=" ".join(f"{pc(x):.0f}" for x in sorted(reps)),
                             rerun_median_pct=round(np.median([pc(x) for x in reps]), 1),
                             all7_median=round(float(np.median(np.append(reps, h0[f"{m}_{arm}"]))), 4)))
T = pd.DataFrame(rows)
print(T.to_string(index=False))
T.to_csv("out_rerun_summary.tsv", sep="\t", index=False)

# per-cluster: Sst and Pvalb in the female half
CLr = pd.concat([pd.read_parquet(f) for f in glob.glob("rerun_out/EXC_custom/*_clusters.parquet")], ignore_index=True)
CLr = CLr.merge(RR[["task_id", "half_id"]], on="task_id")
for arm, c, name in (("H", 20, "H20 Sst"), ("H", 7, "H7 Pvalb"), ("U", 4, "U4 Sst"), ("H", 2, "H2 L4 IT")):
    x = CLr[(CLr.half_id == "sex=female") & (CLr.arm == arm) & (CLr.ref_cluster == c)]
    print(f"sex=female {name}: rerun best Jaccard " + " ".join(f"{v:.2f}" for v in sorted(x.best_jaccard)) +
          f" (n in subset {int(x.n_in_subset.median())})")
