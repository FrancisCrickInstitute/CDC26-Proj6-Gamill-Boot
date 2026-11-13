"""Check 5: how much does AMI move when one population is lost (merged into a neighbour) or split in two?

Uses B4's EXC_custom reference clustering, arm H, restricted to a 50,000-cell random sample of the female half's donors
(the size every subset is run at). For each reference cluster c: AMI(ref, ref with c merged into the largest other
cluster of the same team cell class) and AMI(ref, ref with c split at random in two). The drop is compared with the
spread of the matched null for sex=female (SD of AMI over the matched random subsets).
"""
import json

import numpy as np
import pandas as pd
from sklearn.metrics import adjusted_mutual_info_score as ami

D = "nemo_copy/EXC_custom"
cells = pd.read_parquet(f"{D}/cells.parquet", columns=["donor", "team_cell_class", "team_cell_state"])
ref = np.load(f"{D}/clusters_H.npy")
tasks = json.load(open(f"{D}/design/tasks.json"))
half = next(t for t in tasks if t["kind"] == "half" and t["half_id"] == "sex=female")
rows = np.flatnonzero(cells["donor"].isin(half["units"]).to_numpy())
rng = np.random.default_rng(1)
rows = np.sort(rng.choice(rows, 50000, replace=False))
r = ref[rows]
cls = cells["team_cell_class"].to_numpy()[rows]
state = cells["team_cell_state"].to_numpy()[rows]
sizes = pd.Series(r).value_counts()
maj_cls = pd.Series(cls).groupby(r).agg(lambda s: s.value_counts().index[0])
maj_state = pd.Series(state).groupby(r).agg(lambda s: s.value_counts().index[0])
R = pd.read_csv("out_EXC_custom_all_runs.tsv", sep="\t")
null_sd = R[(R.kind == "match") & (R.half_id == "sex=female")]["ami_H"].std()
out = []
for c in sizes.index:
    same = [d for d in sizes.index if d != c and maj_cls[d] == maj_cls[c]]
    tgt = max(same, key=lambda d: sizes[d]) if same else sizes.drop(c).idxmax()
    m = r.copy()
    m[m == c] = tgt
    s = r.copy()
    idx = np.flatnonzero(s == c)
    s[idx[rng.random(len(idx)) < 0.5]] = r.max() + 1
    out.append(dict(ref_cluster=int(c), name=maj_state[c], n=int(sizes[c]), share=round(sizes[c] / len(r), 4),
                    merged_into=int(tgt), ami_drop_merge=round(1 - ami(r, m), 4), ami_drop_split=round(1 - ami(r, s), 4)))
O = pd.DataFrame(out).sort_values("n")
O["merge_drop_in_null_sd"] = (O.ami_drop_merge / null_sd).round(2)
pd.set_option("display.width", 200)
print(f"null SD of AMI (sex=female, arm H): {null_sd:.4f}; two-sided detection needs about 2.3 SD = {2.3 * null_sd:.4f}")
print(O.to_string(index=False))
O.to_csv("out_ami_sensitivity_female.tsv", sep="\t", index=False)
print("clusters whose merge alone moves AMI by > 2.3 null SD:", int((O.merge_drop_in_null_sd > 2.3).sum()), "of", len(O))
