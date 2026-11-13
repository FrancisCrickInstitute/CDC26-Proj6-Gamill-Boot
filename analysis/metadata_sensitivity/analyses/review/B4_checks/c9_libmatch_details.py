"""Check 9 (addendum): details of B4's library-type-matched null for the two ALL "changes" halves.
(a) How much each draw shares with the half (libraries in common), from B4's design/tasks_libmatch.json.
(b) Per-cluster best Jaccard in the reviewer's share-matched reruns for the clusters B4 lists as lost.
(c) GSE263468 donors by number of chemistries and regions (B1's library_flags.tsv).
"""
import glob
import json

import numpy as np
import pandas as pd

B4 = "/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_sensitivity_clustering"
T = json.load(open("nemo_copy/tasks_libmatch.json"))
for hid in ("chemistry=other", "chemistry=10x_v3", "region=other", "region=frontal"):
    h = set(next(t for t in T if t["kind"] == "halflib" and t["half_id"] == hid and t["rep"] == 0)["units"])
    g = {u for u in h if u.startswith("GSE263468")}
    d = [set(t["units"]) for t in T if t["kind"] == "matchlib" and t["half_id"] == hid]
    ovg = [len(g & x) / len(g) for x in d]
    print(f"{hid}: {len(g)} GSE263468 libraries; a draw shares {np.mean(ovg):.2f} of them on average "
          f"({min(ovg):.2f}-{max(ovg):.2f})")
CL = pd.concat([pd.read_parquet(f) for f in glob.glob("share_out/ALL_custom/*_clusters.parquet")])
CL["half"] = CL.task_id.str.split("__").str[1]
cr = pd.read_csv(f"{B4}/tables/ALL_custom/cluster_recovery_libmatch.tsv", sep="\t")
for hid, c in [("chemistry=other", 18), ("chemistry=other", 15), ("region=other", 31), ("region=other", 11),
               ("region=other", 26), ("region=other", 37)]:
    x = CL[(CL.half == hid) & (CL.arm == "H") & (CL.ref_cluster == c)]
    r = cr[(cr.half_id == hid) & (cr.arm == "H") & (cr.ref_cluster == c)].iloc[0]
    print(f"{hid} H{c} {r['name'][:40]}: B4 half J {r['best_J']:.2f}, draws' median {r['null_median_J']:.2f}; "
          f"share-matched J {', '.join(f'{v:.2f}' for v in sorted(x.best_jaccard))} (n {int(x.n_in_subset.median())})")
L = pd.read_csv(f"{B4}/ref/b1_tables/library_flags.tsv", sep="\t", dtype=str, keep_default_na=False)
g = L[L.study == "GSE263468"]
print("GSE263468:", len(g), "libraries,", g.donor_id.nunique(), "donors; donors by number of chemistries",
      g.groupby("donor_id").chemistry.nunique().value_counts().to_dict(), "; by number of regions",
      g.groupby("donor_id").region.nunique().value_counts().to_dict())
print(pd.crosstab(g.chemistry, g.region))
