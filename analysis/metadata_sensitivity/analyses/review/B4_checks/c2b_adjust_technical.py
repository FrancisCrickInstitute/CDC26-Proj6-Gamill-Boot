"""Check 2b: as check 2, but adjusting only for technical covariates the matching leaves free: log nuclei available,
effective number of donors, cells actually used, and the share of nuclei from each study the flag splits."""
import numpy as np
import pandas as pd

X = pd.read_csv("out_EXC_custom_run_covariates.tsv", sep="\t")


def pct(x, nv):
    return round(100 * ((nv < x).sum() + 0.5 * (nv == x).sum()) / len(nv), 1)


rows = []
for hid, g in X.groupby("half"):
    g = g.assign(log_n=np.log(g.n_avail))
    for c in [c for c in g.columns if c.startswith("n_GSE")]:
        g[f"sh_{c[2:]}"] = g[c] / g["n_avail"]
    nl, h = g[g.kind == "match"], g[g.kind == "half"]
    cov = [c for c in ["log_n", "eff_donors", "n_cells"] + [c for c in g.columns if c.startswith("sh_")]
           if nl[c].notna().all() and nl[c].std() > 0]
    for m in ("ami_H", "ami_U", "knn_pres_H", "knn_pres_U"):
        Z = np.column_stack([np.ones(len(nl))] + [nl[c].to_numpy(float) for c in cov])
        Zh = np.column_stack([np.ones(1)] + [h[c].to_numpy(float) for c in cov])
        y = nl[m].to_numpy(float)
        beta, *_ = np.linalg.lstsq(Z, y, rcond=None)
        res = y - Z @ beta
        Hm = Z @ np.linalg.pinv(Z.T @ Z) @ Z.T
        loo = res / np.clip(1 - np.diag(Hm), 1e-6, None)
        rh = float(h[m].iloc[0] - (Zh @ beta)[0])
        rows.append(dict(half=hid, measure=m, covariates=",".join(cov), R2=round(1 - res.var() / y.var(), 2),
                         raw_pct=pct(float(h[m].iloc[0]), y), adj_pct=pct(rh, loo)))
T = pd.DataFrame(rows)
pd.set_option("display.width", 250)
pd.set_option("display.max_colwidth", 60)
print(T.to_string(index=False))
T.to_csv("out_EXC_custom_adjusted_technical.tsv", sep="\t", index=False)
