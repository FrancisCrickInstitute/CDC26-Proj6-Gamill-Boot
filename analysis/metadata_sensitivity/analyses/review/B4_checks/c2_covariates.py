"""Check 2: does the matched null hold the half's other properties fixed?

For every half and matched random subset (EXC_custom): nuclei available, nuclei per study, effective number of donors
(inverse Simpson over donors' nuclei shares), broad-class composition (team_cell_class, from the units before cell
subsampling), and the entropy of the reference clustering restricted to the run's cells (from the run's
_clusters.parquet). Then: where the half sits on each, and whether the half's AMI / kNN percentile survives a
regression of the measure on these covariates within the null.
"""
import glob
import json

import numpy as np
import pandas as pd

pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 60)
D = "nemo_copy/EXC_custom"
cells = pd.read_parquet(f"{D}/cells.parquet", columns=["study", "donor", "lib", "condition", "team_cell_class", "batch"])
tasks = {t["task_id"]: t for t in json.load(open(f"{D}/design/tasks.json"))}
R = pd.read_csv("out_EXC_custom_all_runs.tsv", sep="\t")
R = R[R.kind.isin(["half", "match"])].copy()
don = cells.groupby("donor").agg(study=("study", "first"), n=("study", "size"))
cls = pd.crosstab(cells["donor"], cells["team_cell_class"])
classes = list(cls.columns)
print("classes", classes)

rows = []
for _, r in R.iterrows():
    t = tasks[r.task_id]
    assert t["unit"] == "donor"
    us = t["units"]
    n = don.loc[us, "n"]
    sh = n / n.sum()
    rec = dict(task_id=r.task_id, half=r.half_id, kind=r.kind, n_avail=int(n.sum()), eff_donors=1 / (sh ** 2).sum())
    for s, v in don.loc[us].groupby("study")["n"].sum().items():
        rec[f"n_{s}"] = int(v)
    comp = cls.loc[us].sum()
    comp = comp / comp.sum()
    for c in classes:
        rec[f"f_{c}"] = comp[c]
    cl = pd.read_parquet(f"{D}/results/{r.task_id}_clusters.parquet")
    for arm in "HU":
        x = cl[cl.arm == arm]["n_in_subset"].to_numpy(float)
        p = x[x > 0] / x.sum()
        rec[f"ref_entropy_{arm}"] = float(-(p * np.log(p)).sum())
    for m in ("ami_H", "ami_U", "knn_pres_H", "knn_pres_U", "mean_best_jaccard_H", "n_cells", "hvg_jaccard_vs_ref",
              "n_clusters_H", "n_clusters_U", "hvg_small_pooled", "hvg_fallback", "n_hvg_batches"):
        rec[m] = r[m]
    rows.append(rec)
X = pd.DataFrame(rows)
X.to_csv("out_EXC_custom_run_covariates.tsv", sep="\t", index=False)


def pct(x, nv):
    nv = np.asarray(nv, float)
    return round(100 * ((nv < x).sum() + 0.5 * (nv == x).sum()) / len(nv), 1)


out = []
for hid, g in X.groupby("half"):
    h = g[g.kind == "half"].iloc[0]
    nl = g[g.kind == "match"]
    rec = {"half": hid, "R": len(nl)}
    for c in ["n_avail", "eff_donors", "n_cells", "ref_entropy_H", "hvg_jaccard_vs_ref", "n_clusters_H", "n_hvg_batches"] + \
             [f"f_{c}" for c in classes] + [c for c in X.columns if c.startswith("n_GSE")]:
        if c in g and g[c].notna().any() and nl[c].std() > 0:
            rec[c] = f"{h[c]:.3g} ({pct(h[c], nl[c])})"
    out.append(rec)
O = pd.DataFrame(out).set_index("half").T
print("half value (its percentile among the matched null)")
print(O.to_string())

# AMI/kNN adjusted for covariates, within the null: regress, then place the half's residual among null residuals
print("\nAdjusted percentiles (OLS within the null on log n_avail, eff_donors, ref_entropy, class fractions >2%)")
adj = []
for hid, g in X.groupby("half"):
    nl = g[g.kind == "match"]
    h = g[g.kind == "half"]
    # a small, fixed set so that R ~ 64-75 null runs can support the fit: nuclei available (log), effective donors,
    # entropy of the restricted reference partition, and the two largest varying class fractions
    fr = [f"f_{c}" for c in classes if nl[f"f_{c}"].std() > 0]
    fr = sorted(fr, key=lambda c: -nl[c].std())[:2]
    cov = ["eff_donors", "ref_entropy_H"] + fr
    nl = nl.assign(log_n=np.log(nl["n_avail"]))
    h = h.assign(log_n=np.log(h["n_avail"]))
    cov = ["log_n"] + cov
    cov = [c for c in cov if nl[c].std() > 0]
    for m in ("ami_H", "ami_U", "knn_pres_H", "knn_pres_U"):
        Z = np.column_stack([np.ones(len(nl))] + [nl[c].to_numpy(float) for c in cov])
        Zh = np.column_stack([np.ones(1)] + [h[c].to_numpy(float) for c in cov])
        y = nl[m].to_numpy(float)
        beta, *_ = np.linalg.lstsq(Z, y, rcond=None)
        res = y - Z @ beta
        rh = float(h[m].iloc[0] - (Zh @ beta)[0])
        r2 = 1 - res.var() / y.var()
        # leave-one-out residuals for the null, so that the null residuals are out of sample like the half's
        H_ = Z @ np.linalg.pinv(Z.T @ Z) @ Z.T
        loo = res / np.clip(1 - np.diag(H_), 1e-6, None)
        adj.append(dict(half=hid, measure=m, n_cov=len(cov), R2_null=round(r2, 2), raw_pct=pct(float(h[m].iloc[0]), y),
                        adj_pct_loo=pct(rh, loo), p_adj=round((1 + (loo <= rh).sum()) / (len(loo) + 1), 3)))
A = pd.DataFrame(adj)
print(A.to_string(index=False))
A.to_csv("out_EXC_custom_adjusted_percentiles.tsv", sep="\t", index=False)

# simple correlations in the null for the age halves
for hid in ("age=lt_median", "age=ge_median", "sex=female"):
    nl = X[(X.half == hid) & (X.kind == "match")]
    cs = {c: round(nl[c].corr(nl["ami_H"]), 2) for c in ["n_avail", "eff_donors", "ref_entropy_H", "n_cells"] +
          [f"f_{c}" for c in classes] if nl[c].std() > 0}
    print(hid, "corr with ami_H in null:", cs)
