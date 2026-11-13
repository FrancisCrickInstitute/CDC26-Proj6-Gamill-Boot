"""QC helpers copied verbatim from the scrnaseq-analysis skill (scripts/python/qc_utils.py):
mad_outlier and flag_outliers_mad. The MAD is NOT scaled by 1.4826 (sc-best-practices usage)."""
from __future__ import annotations
import numpy as np
import pandas as pd


def mad_outlier(x, nmads: float = 5.0, side: str = "both") -> np.ndarray:
    x = np.asarray(x, dtype=float)
    med = np.nanmedian(x)
    mad = np.nanmedian(np.abs(x - med))
    if not np.isfinite(mad) or mad == 0:
        return np.zeros_like(x, dtype=bool)
    lo = x < med - nmads * mad
    hi = x > med + nmads * mad
    if side == "lower":
        return lo
    if side == "higher":
        return hi
    return lo | hi


def flag_outliers_mad(adata, sample_key="sample", metrics=None, mt_key="pct_counts_mt",
                      mt_nmads=3.0, mt_min_pct=8.0, min_cells_per_sample=50) -> pd.Series:
    if metrics is None:
        metrics = {"log1p_total_counts": 5.0, "log1p_n_genes_by_counts": 5.0, "pct_counts_in_top_20_genes": 5.0}
    obs = adata.obs
    flag = pd.Series(False, index=obs.index, name="qc_outlier")
    for s, idx in obs.groupby(sample_key, observed=True).groups.items():
        if len(idx) < min_cells_per_sample:
            print(f"[qc_utils] sample {s!r} has {len(idx)} cells; no MAD thresholds applied")
            continue
        f = np.zeros(len(idx), dtype=bool)
        for col, nm in metrics.items():
            f |= mad_outlier(obs.loc[idx, col].values, nmads=nm, side="both")
        if mt_key:
            mt = obs.loc[idx, mt_key].values
            f |= mad_outlier(mt, nmads=mt_nmads, side="higher") & (mt > mt_min_pct)
        flag.loc[idx] = f
    return flag
