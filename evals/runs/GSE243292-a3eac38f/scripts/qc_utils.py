"""MAD-based QC helpers. Copied (logic unchanged, docstrings shortened, thresholds also returned) from the skill file
SKILLS/skills_fable5.1/skills/scrnaseq-analysis/scripts/python/qc_utils.py.
Raw (unscaled) MAD, as in sc-best-practices; 5 MADs on log1p counts/genes/top-20 fraction,
mito > 3 MADs above the median AND above a floor."""
import numpy as np, pandas as pd

def mad_outlier(x, nmads=5.0, side="both"):
    x = np.asarray(x, dtype=float); med = np.nanmedian(x); mad = np.nanmedian(np.abs(x - med))
    if not np.isfinite(mad) or mad == 0: return np.zeros_like(x, dtype=bool)
    lo = x < med - nmads * mad; hi = x > med + nmads * mad
    return lo if side == "lower" else hi if side == "higher" else (lo | hi)

def mad_bounds(x, nmads):
    x = np.asarray(x, dtype=float); med = np.nanmedian(x); mad = np.nanmedian(np.abs(x - med))
    return med - nmads * mad, med + nmads * mad

def flag_outliers_mad(adata, sample_key="sample", metrics=None, mt_key="pct_counts_mt", mt_nmads=3.0,
                      mt_min_pct=8.0, min_cells_per_sample=50, return_detail=False):
    if metrics is None:
        metrics = {"log1p_total_counts": 5.0, "log1p_n_genes_by_counts": 5.0, "pct_counts_in_top_20_genes": 5.0}
    obs = adata.obs; flag = pd.Series(False, index=obs.index, name="qc_outlier")
    detail = pd.DataFrame(False, index=obs.index, columns=list(metrics) + ([mt_key] if mt_key else []))
    rows = []
    for s, idx in obs.groupby(sample_key, observed=True).groups.items():
        if len(idx) < min_cells_per_sample: continue
        r = {"sample": s, "n": len(idx)}
        for col, nm in metrics.items():
            f = mad_outlier(obs.loc[idx, col].values, nmads=nm, side="both"); detail.loc[idx, col] = f
            lo, hi = mad_bounds(obs.loc[idx, col].values, nm); r[col + "_lo"] = lo; r[col + "_hi"] = hi; r[col + "_n_flag"] = int(f.sum())
        if mt_key:
            mt = obs.loc[idx, mt_key].values
            f = mad_outlier(mt, nmads=mt_nmads, side="higher") & (mt > mt_min_pct); detail.loc[idx, mt_key] = f
            r[mt_key + "_hi"] = max(mad_bounds(mt, mt_nmads)[1], mt_min_pct); r[mt_key + "_n_flag"] = int(f.sum())
        rows.append(r)
    flag[:] = detail.any(axis=1).values
    return (flag, detail, pd.DataFrame(rows)) if return_detail else flag

def expected_doublet_rate(n_cells, per_1k=0.008):
    return per_1k * n_cells / 1000.0
