"""Check 8 (addendum): the two ALL library-level "changes" halves rerun with each study's share of the 50,000 nuclei
set to the median of their library-type-matched draws (NEMO job 63979122), placed among B4's draws and beside B4's
five unmatched reruns of the same halves. Also: where the half sits on the draws' GSE263468 share, and how far the
draws' own spread in that share predicts each measure (extrapolated, so only indicative).
"""
import glob
import json

import numpy as np
import pandas as pd

pd.set_option("display.width", 250)
B4T = "/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_sensitivity_clustering/tables/ALL_custom"
A = pd.read_csv(f"{B4T}/all_runs.tsv", sep="\t", low_memory=False)
S = pd.DataFrame([json.load(open(f)) for f in glob.glob("share_out/ALL_custom/*.json")])
print("share-matched runs:", S.groupby("half_id").size().to_dict())
rows = []
for hid in ("chemistry=other", "region=other"):
    nl = A[(A.kind == "matchlib") & (A.half_id == hid)]
    hl = A[(A.kind == "halflib") & (A.half_id == hid)]
    sm = S[S.half_id == hid]
    for m in ("ami_H", "knn_pres_H", "ami_H_neu", "knn_pres_H_neu", "mean_best_jaccard_H", "ami_U", "knn_pres_U"):
        nv = nl[m].astype(float).to_numpy()
        pc = lambda x: 100 * ((nv < x).sum() + 0.5 * (nv == x).sum()) / len(nv)  # noqa: E731
        sd = nv.std(ddof=1)
        hv = hl[m].astype(float).to_numpy()
        sv = sm[m].astype(float).to_numpy()
        gap = hv.mean() - nv.mean()
        rows.append(dict(half=hid, measure=m, R=len(nv), draws_median=round(np.median(nv), 4), draws_sd=round(sd, 4),
                         b4_reruns=" ".join(f"{x:.3f}" for x in sorted(hv)),
                         b4_reruns_z=round((hv.mean() - nv.mean()) / sd, 1),
                         share_matched=" ".join(f"{x:.3f}" for x in sorted(sv)),
                         share_matched_pcts=" ".join(f"{pc(x):.0f}" for x in sorted(sv)),
                         share_matched_z=round((sv.mean() - nv.mean()) / sd, 1),
                         gap_closed_pct=round(100 * (sv.mean() - hv.mean()) / (nv.mean() - hv.mean()), 0) if gap else np.nan))
T = pd.DataFrame(rows)
print(T.to_string(index=False))
T.to_csv("out_ALL_share_matched.tsv", sep="\t", index=False)
