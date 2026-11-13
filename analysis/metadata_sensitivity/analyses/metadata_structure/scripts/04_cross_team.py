"""Step 04: compare the teams' clusterings of the same nuclei.

Matches nuclei across objects by study + barcode (each team wrote the same barcode with a different separator), then:
  cross_team_agreement.tsv       ARI / NMI between the teams' resolution-1 clusterings and broad classes on shared nuclei
  cross_team_cluster_match.tsv   for each cluster of each object, the best-overlapping cluster of every other object
                                 of the same pool (share of its nuclei there; Jaccard)
Usage: python 04_cross_team.py <workdir> <tables_dir>
"""
import os
import re
import sys

import numpy as np
import pandas as pd
from sklearn.metrics import adjusted_rand_score, normalized_mutual_info_score

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import OBJECTS  # noqa: E402

WORK, TAB = sys.argv[1], sys.argv[2]
CLUSTER = {"EXC_custom": "leiden_r1", "EXC_fable": "leiden_int_r1.0", "EXC_clawbio": "atlas_leiden",
           "ALL_custom": "leiden_r1", "ALL_fable": "leiden_r1.0"}
LABEL = {"EXC_custom": "cell_type", "EXC_fable": "cell_type_coarse", "EXC_clawbio": "cell_type",
         "ALL_custom": "cell_type", "ALL_fable": "cell_type_coarse"}
sys.argv = [sys.argv[0], "EXC_custom"]  # BROAD lives in step 02; import it without running it
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "02_structure_metrics.py")).read()
BROAD = eval(re.search(r"BROAD = (\{.*?\n\})", src, re.S).group(1))


def key(idx):
    return pd.Index([re.sub(r"^(GSE\d+)[:|_]", r"\1:", s) for s in idx])


obs = {}
for t in OBJECTS:
    o = pd.read_parquet(os.path.join(WORK, t, "obs.parquet"), columns=[CLUSTER[t], LABEL[t]])
    o.index = key(o.index)
    assert o.index.is_unique, t
    o["cluster"] = o[CLUSTER[t]].astype(str)
    o["broad"] = o[LABEL[t]].astype(str).map(BROAD)
    obs[t] = o[["cluster", "broad"]]

rows, match = [], []
for pool in ["EXC", "ALL"]:
    tags = [t for t in obs if t.startswith(pool)]
    for i, a in enumerate(tags):
        for b in tags[i + 1:]:
            shared = obs[a].index.intersection(obs[b].index)
            A, Bm = obs[a].loc[shared], obs[b].loc[shared]
            ok = A["broad"].ne("QC_unresolved") & Bm["broad"].ne("QC_unresolved")
            rows.append(dict(pool=pool, object_a=a, object_b=b, n_a=len(obs[a]), n_b=len(obs[b]), n_shared=len(shared),
                             ari_clusters=adjusted_rand_score(A["cluster"], Bm["cluster"]),
                             nmi_clusters=normalized_mutual_info_score(A["cluster"], Bm["cluster"]),
                             broad_class_agreement=float((A["broad"] == Bm["broad"])[ok].mean()),
                             n_shared_not_qc=int(ok.sum())))
    for a in tags:
        for b in tags:
            if a == b:
                continue
            shared = obs[a].index.intersection(obs[b].index)
            ct = pd.crosstab(obs[a].loc[shared, "cluster"], obs[b].loc[shared, "cluster"])
            size_b = ct.sum(axis=0)
            for ca, r in ct.iterrows():
                cb = r.idxmax()
                inter = r.max()
                match.append(dict(pool=pool, object=a, cluster=ca, n_shared=int(r.sum()),
                                  n_in_object=int((obs[a]["cluster"] == ca).sum()), other_object=b, best_match=cb,
                                  share_in_best=float(inter / r.sum()) if r.sum() else np.nan,
                                  jaccard=float(inter / (r.sum() + size_b[cb] - inter))))
pd.DataFrame(rows).to_csv(os.path.join(TAB, "cross_team_agreement.tsv"), sep="\t", index=False)
pd.DataFrame(match).to_csv(os.path.join(TAB, "cross_team_cluster_match.tsv"), sep="\t", index=False)
print(pd.DataFrame(rows).round(3).to_string())
