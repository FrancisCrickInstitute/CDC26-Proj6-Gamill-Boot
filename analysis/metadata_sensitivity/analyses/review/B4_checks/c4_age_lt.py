"""Check 4: the age < 72 y half. Is its low AMI explained by tauopathy subtype (B4's reading) or by how many GSE327289
nuclei it carries (nuclei per donor, which the matched null does not hold fixed)?

Uses the matched random subsets as natural variation: each draw has its own count of CBD/PiD donors and its own number
of GSE327289 nuclei. Also: hypergeometric probability of the half's CBD/PiD count under random draws.
"""
import json

import numpy as np
import pandas as pd
from scipy import stats

pd.set_option("display.width", 250)
D = "nemo_copy/EXC_custom"
df = pd.read_csv("/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_sensitivity_clustering/ref/b1_tables/"
                 "donor_flags.tsv", sep="\t", keep_default_na=False)
diag = df.set_index("donor_id")["diagnosis"]
tasks = {t["task_id"]: t for t in json.load(open(f"{D}/design/tasks.json"))}
X = pd.read_csv("out_EXC_custom_run_covariates.tsv", sep="\t")

print("Hypergeometric: 48 tauopathy donors, 15 CBD/PiD, 24 drawn; P(X >= 10) =",
      round(stats.hypergeom.sf(9, 48, 15, 24), 3), "; expected", 24 * 15 / 48)
print("Fisher 10/24 vs 5/24:", stats.fisher_exact([[10, 14], [5, 19]]))

for hid in ("age=lt_median", "age=ge_median"):
    g = X[X.half == hid].copy()
    g["cbd_pid"] = [sum(diag.get(u, "") in ("CBD", "PiD") for u in tasks[t]["units"]) for t in g.task_id]
    g["frac_327289"] = g["n_GSE327289"] / g["n_avail"]
    h = g[g.kind == "half"].iloc[0]
    nl = g[g.kind == "match"]
    print(f"\n{hid}: R = {len(nl)}; half CBD/PiD = {h.cbd_pid}, null CBD/PiD range {nl.cbd_pid.min()}-{nl.cbd_pid.max()}"
          f" (median {nl.cbd_pid.median()}); half GSE327289 nuclei {h.n_GSE327289:.0f}, null median "
          f"{nl.n_GSE327289.median():.0f} (range {nl.n_GSE327289.min():.0f}-{nl.n_GSE327289.max():.0f})")
    for m in ("ami_H", "ami_U", "knn_pres_H", "knn_pres_U"):
        r1 = stats.spearmanr(nl.cbd_pid, nl[m])
        r2 = stats.spearmanr(nl.n_GSE327289, nl[m])
        # OLS of the measure on each covariate in the null; prediction at the half's value
        out = []
        for cov in ("cbd_pid", "n_GSE327289"):
            b = np.polyfit(nl[cov], nl[m], 1)
            pred = np.polyval(b, h[cov])
            res = nl[m] - np.polyval(b, nl[cov])
            rh = h[m] - pred
            out.append(f"{cov}: rho {stats.spearmanr(nl[cov], nl[m])[0]:+.2f} (p {stats.spearmanr(nl[cov], nl[m])[1]:.3f}),"
                       f" half residual pct {100 * (res < rh).mean():.1f}")
        print(f"  {m}: half {h[m]:.4f}, raw pct {100 * (nl[m] < h[m]).mean():.1f}; " + "; ".join(out))
    # null runs with GSE327289 nuclei at or below the 20th percentile (closest to the half for lt_median)
    q = nl.n_GSE327289.quantile(0.2) if hid == "age=lt_median" else nl.n_GSE327289.quantile(0.8)
    sub = nl[nl.n_GSE327289 <= q] if hid == "age=lt_median" else nl[nl.n_GSE327289 >= q]
    print(f"  null draws with GSE327289 nuclei {'<=' if hid == 'age=lt_median' else '>='} {q:.0f}: n = {len(sub)}; "
          f"ami_H median {sub.ami_H.median():.4f} (all {nl.ami_H.median():.4f}); half pct among them "
          f"{100 * (sub.ami_H < h.ami_H).mean():.1f}; knn_H median {sub.knn_pres_H.median():.4f} (all "
          f"{nl.knn_pres_H.median():.4f}), half pct {100 * (sub.knn_pres_H < h.knn_pres_H).mean():.1f}")
    g.to_csv(f"out_{hid.replace('=', '_')}_runs.tsv", sep="\t", index=False)
