"""Step 07: how well each half's matched null matches it on what the donor matching leaves free, and the half's
percentile after adjusting for that. Adapted from the independent review's checks c2 and c2b
(analyses/review/B4_checks/c2_covariates.py, c2b_adjust_technical.py); POST HOC for excGSE263468 (added after the
review), declared in advance for ALL (methods 1.8).

Per run: nuclei available (before the 50,000 cap), nuclei used, effective number of donors (inverse Simpson over
donors' nuclei shares), each study's nuclei share, and the broad-class mix (team `cell_class`; not blind) of the units.
Adjustment: OLS of the measure on the covariates within the null; the half's residual placed among the null's
leave-one-out residuals. Two covariate sets: technical (log nuclei available, effective donors, nuclei used, study
shares) and technical + the two class fractions that vary most in the null.
Writes tables/<tag>/null_covariates.tsv and tables/<tag>/adjusted_percentiles.tsv.
Usage: python scripts/07_null_covariates.py --tag EXC_custom
"""
import argparse
import glob
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from b4lib import OUT, log  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--tag", required=True)
a = ap.parse_args()
W = f"{OUT}/work/{a.tag}"
T = f"{OUT}/tables/{a.tag}"
os.makedirs(T, exist_ok=True)
cells = pd.read_parquet(f"{W}/cells.parquet", columns=["study", "donor", "lib", "team_cell_class"])
tasks = {}
for f in ("tasks.json", "tasks_libmatch.json"):
    if os.path.exists(f"{W}/design/{f}"):
        tasks.update({t["task_id"]: t for t in json.load(open(f"{W}/design/{f}"))})
R = pd.DataFrame([json.load(open(f)) for f in glob.glob(f"{W}/results/*.json")])
PAIRS = [("half", "match"), ("halflib", "matchlib")]
R = R[R["kind"].isin(["half", "match", "halflib", "matchlib"])]
R = R[~((R["kind"] == "halflib") & (R["rep"] != 0))]
unit_cells = {"donor": cells.groupby("donor").indices, "library": cells.groupby("lib").indices}
classes = sorted(cells["team_cell_class"].astype(str).unique())
cls_codes = pd.Categorical(cells["team_cell_class"].astype(str), categories=classes).codes
studies = sorted(cells["study"].unique())
st_codes = pd.Categorical(cells["study"], categories=studies).codes
don_codes = pd.Categorical(cells["donor"]).codes
rows = []
for _, r in R.iterrows():
    t = tasks[r["task_id"]]
    idx = np.concatenate([unit_cells[t["unit"]][u] for u in t["units"]])
    n = len(idx)
    dsh = np.bincount(don_codes[idx]) / n
    rec = {"task_id": r["task_id"], "half_id": r["half_id"], "kind": r["kind"], "n_avail": n,
           "eff_donors": 1.0 / float((dsh ** 2).sum()), "n_cells": int(r["n_cells"])}
    sts = np.bincount(st_codes[idx], minlength=len(studies)) / n
    for s, v in zip(studies, sts):
        rec[f"sh_{s}"] = v
    cf = np.bincount(cls_codes[idx], minlength=len(classes)) / n
    for c, v in zip(classes, cf):
        rec[f"f_{c}"] = v
    for m in ("ami_H", "ami_U", "knn_pres_H", "knn_pres_U", "ami_H_neu", "knn_pres_H_neu", "ami_U_neu", "knn_pres_U_neu"):
        if m in r and pd.notna(r[m]):
            rec[m] = float(r[m])
    rows.append(rec)
X = pd.DataFrame(rows)
X.to_csv(f"{T}/run_covariates.tsv", sep="\t", index=False)


def pct(x, nv):
    nv = np.asarray(nv, float)
    return round(100 * ((nv < x).sum() + 0.5 * (nv == x).sum()) / len(nv), 1)


cov_rows, adj_rows = [], []
for hk, nk in PAIRS:
    for hid in sorted(X.loc[X["kind"] == hk, "half_id"].unique()):
        h = X[(X["kind"] == hk) & (X["half_id"] == hid)]
        nl = X[(X["kind"] == nk) & (X["half_id"] == hid)].copy()
        if len(nl) < 10:
            continue
        rec = {"half_id": hid, "null": nk, "R": len(nl)}
        for c in ["n_avail", "n_cells", "eff_donors"] + [c for c in X.columns if c.startswith(("sh_", "f_"))]:
            if nl[c].std() > 0:
                rec[c] = f"{h[c].iloc[0]:.3g} ({pct(h[c].iloc[0], nl[c])})"
        cov_rows.append(rec)
        nl["log_n"] = np.log(nl["n_avail"])
        h = h.assign(log_n=np.log(h["n_avail"]))
        tech = [c for c in ["log_n", "eff_donors", "n_cells"] + [c for c in X.columns if c.startswith("sh_")]
                if nl[c].std() > 0]
        fr = sorted([c for c in X.columns if c.startswith("f_") and nl[c].std() > 0], key=lambda c: -nl[c].std())[:2]
        for label, cov in (("technical", tech), ("technical + class mix", tech + fr)):
            for m in ("ami_H", "ami_U", "knn_pres_H", "knn_pres_U", "ami_H_neu", "knn_pres_H_neu"):
                if m not in nl.columns or nl[m].isna().any() or m not in h.columns or h[m].isna().any():
                    continue
                Z = np.column_stack([np.ones(len(nl))] + [nl[c].to_numpy(float) for c in cov])
                Zh = np.column_stack([np.ones(1)] + [h[c].to_numpy(float) for c in cov])
                y = nl[m].to_numpy(float)
                beta, *_ = np.linalg.lstsq(Z, y, rcond=None)
                res = y - Z @ beta
                Hm = Z @ np.linalg.pinv(Z.T @ Z) @ Z.T
                loo = res / np.clip(1 - np.diag(Hm), 1e-6, None)
                rh = float(h[m].iloc[0] - (Zh @ beta)[0])
                adj_rows.append(dict(half_id=hid, null=nk, measure=m, covariates=label, n_cov=len(cov),
                                     R2_null=round(1 - res.var() / y.var(), 2) if y.var() > 0 else np.nan,
                                     raw_pct=pct(float(h[m].iloc[0]), y), adj_pct=pct(rh, loo),
                                     adj_p=round((1 + (loo <= rh).sum()) / (len(loo) + 1), 3)))
pd.DataFrame(cov_rows).to_csv(f"{T}/null_covariates.tsv", sep="\t", index=False)
A = pd.DataFrame(adj_rows)
A.to_csv(f"{T}/adjusted_percentiles.tsv", sep="\t", index=False)
log("written", len(cov_rows), "halves;", len(A), "adjusted rows")
