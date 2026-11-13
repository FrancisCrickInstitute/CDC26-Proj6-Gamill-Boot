"""Check 6: how well defined is the one-sided Monte Carlo p, and how stable is each verdict as draws finish?

For each testable half x arm x measure (EXC_custom): b = matched draws <= the half; R; p = (b+1)/(R+1);
Clopper-Pearson 95 % interval for the tail probability b/R; a Gaussian tail p from the null mean and SD (the null
distributions are near-normal); the probability that the verdict at R = 100 is "changes" (p <= 0.025, i.e. b <= 1 at
R = 100), given b of R so far, under a uniform prior on the tail probability (beta-binomial predictive).
Also: correlation of AMI and kNN preservation within each null (bears on the Bonferroni correction), and kNN against
the number of cells a run actually used (age >= 72 y, where the half has fewer than 50,000 nuclei).
"""
import numpy as np
import pandas as pd
from scipy import stats
from scipy.special import betaln, comb

pd.set_option("display.width", 250)
R = pd.read_csv("out_EXC_custom_all_runs.tsv", sep="\t")
rows = []
for hid, g in R[R.kind == "match"].groupby("half_id"):
    h = R[(R.kind == "half") & (R.half_id == hid)].iloc[0]
    for arm in "HU":
        for m in ("ami", "knn_pres"):
            nv = g[f"{m}_{arm}"].to_numpy(float)
            x = float(h[f"{m}_{arm}"])
            b, n = int((nv <= x).sum()), len(nv)
            lo = stats.beta.ppf(0.025, b, n - b + 1) if b > 0 else 0.0
            hi = stats.beta.ppf(0.975, b + 1, n - b)
            z = (x - nv.mean()) / nv.std(ddof=1)
            # predictive P(total exceedances at R=100 <= 1) with q ~ Beta(b+1, n-b+1); remaining draws m_ = 100 - n
            m_ = max(0, 100 - n)
            a_, b_ = b + 1, n - b + 1
            pk = lambda k: comb(m_, k) * np.exp(betaln(a_ + k, b_ + m_ - k) - betaln(a_, b_))  # noqa: E731
            need = 1 - b
            p_changes = sum(pk(k) for k in range(0, need + 1)) if need >= 0 else 0.0
            rows.append(dict(half=hid, arm=arm, measure=m, R=n, b=b, p=round((b + 1) / (n + 1), 4),
                             tail_CI95=f"[{lo:.3f}, {hi:.3f}]", z=round(z, 2),
                             p_gauss=round(stats.norm.cdf(z), 4), P_changes_at_R100=round(p_changes, 2)))
T = pd.DataFrame(rows)
print(T.to_string(index=False))
T.to_csv("out_EXC_custom_pvalue_resolution.tsv", sep="\t", index=False)

print("\nSpearman AMI vs kNN preservation within each matched null:")
for hid, g in R[R.kind == "match"].groupby("half_id"):
    print(f"  {hid:18s} H {stats.spearmanr(g.ami_H, g.knn_pres_H)[0]:+.2f}  U {stats.spearmanr(g.ami_U, g.knn_pres_U)[0]:+.2f}"
          f"   (H vs U AMI {stats.spearmanr(g.ami_H, g.ami_U)[0]:+.2f})")

g = R[(R.kind == "match") & (R.half_id == "age=ge_median")]
h = R[(R.kind == "half") & (R.half_id == "age=ge_median")].iloc[0]
print(f"\nage >= 72 y: the half used {h.n_cells:.0f} cells; null draws used {g.n_cells.min():.0f}-{g.n_cells.max():.0f} "
      f"(median {g.n_cells.median():.0f}); {int((g.n_cells < h.n_cells).sum())} of {len(g)} used fewer than the half.")
for arm in "HU":
    print(f"  kNN_{arm} vs n_cells: Spearman {stats.spearmanr(g.n_cells, g[f'knn_pres_{arm}'])[0]:+.2f}; "
          f"draws with n_cells >= 26,000: n = {int((g.n_cells >= 26000).sum())}, half percentile among them "
          f"{100 * (g[g.n_cells >= 26000][f'knn_pres_{arm}'] < h[f'knn_pres_{arm}']).mean():.0f}")
