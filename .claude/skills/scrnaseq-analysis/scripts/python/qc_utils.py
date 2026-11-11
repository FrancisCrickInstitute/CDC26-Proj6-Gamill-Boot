"""QC helpers for scRNA-seq (scanpy / AnnData).

Functions
---------
mad_outlier(x, nmads, side)           boolean mask of MAD outliers for one vector
flag_outliers_mad(adata, ...)         per-sample MAD flags on several QC metrics
qc_summary(adata, sample_key, flag)   cells before/after per sample
expected_doublet_rate(n_cells, per_1k) platform doublet rate for Scrublet

The thresholds follow sc-best-practices (Heumos et al. 2023): 5 MADs on log1p total
counts, log1p genes detected and top-20-gene fraction; mitochondrial fraction flagged
when > 3 MADs above the median AND above a floor (8% by default). Thresholds are
computed within each sample because depth and chemistry differ between captures.

Usage
-----
    import sys; sys.path.append("<skill>/scripts/python")
    from qc_utils import flag_outliers_mad, qc_summary
    adata.obs["qc_outlier"] = flag_outliers_mad(adata, sample_key="sample")
    print(qc_summary(adata, "sample", "qc_outlier"))

No external dependency beyond numpy and pandas (AnnData is only used for .obs).
"""
from __future__ import annotations

import numpy as np
import pandas as pd


def mad_outlier(x, nmads: float = 5.0, side: str = "both") -> np.ndarray:
    """Return a boolean mask of values more than `nmads` MADs from the median.

    side: "both", "lower" or "higher". NaNs are never flagged.
    The MAD is not scaled by 1.4826; nmads is interpreted on the raw MAD, matching
    scanpy/sc-best-practices usage. (scuttle::isOutlier uses the scaled MAD; its
    nmads=3 roughly corresponds to nmads≈4.4 here.)
    """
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


def flag_outliers_mad(
    adata,
    sample_key: str = "sample",
    metrics: dict[str, float] | None = None,
    mt_key: str | None = "pct_counts_mt",
    mt_nmads: float = 3.0,
    mt_min_pct: float = 8.0,
    min_cells_per_sample: int = 50,
) -> pd.Series:
    """Per-sample MAD outlier flag combining several QC metrics.

    metrics: {obs column: nmads}, flagged on both sides. Defaults to the
             sc-best-practices trio. Columns come from sc.pp.calculate_qc_metrics(
             log1p=True, percent_top=[20]).
    mt_key:  mitochondrial percentage column; flagged only on the high side and only
             when also above mt_min_pct. Set mt_key=None to skip (e.g. nuclei handled
             separately).
    Samples with fewer than min_cells_per_sample cells get no MAD thresholds (too few
    cells to estimate a median robustly); they are left unflagged and reported.
    Returns a boolean Series aligned to adata.obs_names.
    """
    if metrics is None:
        metrics = {
            "log1p_total_counts": 5.0,
            "log1p_n_genes_by_counts": 5.0,
            "pct_counts_in_top_20_genes": 5.0,
        }
    obs = adata.obs
    missing = [m for m in list(metrics) + ([mt_key] if mt_key else []) if m not in obs]
    if missing:
        raise KeyError(f"Missing QC columns in adata.obs: {missing}. "
                       "Run sc.pp.calculate_qc_metrics(..., log1p=True, percent_top=[20]) first.")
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


def qc_summary(adata, sample_key: str = "sample", flag_key: str = "qc_outlier") -> pd.DataFrame:
    """Cells per sample before and after removing flagged cells."""
    obs = adata.obs
    tab = obs.groupby(sample_key, observed=True)[flag_key].agg(
        n_cells="size", n_flagged="sum")
    tab["n_kept"] = tab["n_cells"] - tab["n_flagged"]
    tab["pct_flagged"] = (100 * tab["n_flagged"] / tab["n_cells"]).round(1)
    return tab


def expected_doublet_rate(n_cells: int, per_1k: float = 0.008) -> float:
    """Platform-derived expected doublet rate for one capture.

    per_1k: 0.008 for 10x standard 3'/5' chemistry and Flex, 0.004 for HT / GEM-X.
    """
    return per_1k * n_cells / 1000.0


if __name__ == "__main__":
    # self-test on synthetic data (no scanpy needed)
    rng = np.random.default_rng(0)
    n = 2000
    obs = pd.DataFrame({
        "sample": rng.choice(["s1", "s2"], n),
        "log1p_total_counts": rng.normal(8, 0.3, n),
        "log1p_n_genes_by_counts": rng.normal(7, 0.3, n),
        "pct_counts_in_top_20_genes": rng.normal(30, 3, n),
        "pct_counts_mt": np.abs(rng.normal(3, 1.5, n)),
    })
    obs.loc[:9, "pct_counts_mt"] = 40           # 10 dying cells
    obs.loc[10:14, "log1p_total_counts"] = 4    # 5 empty-ish cells

    class _A:  # minimal stand-in for AnnData
        pass
    a = _A(); a.obs = obs; a.obs_names = obs.index
    f = flag_outliers_mad(a)
    assert f.iloc[:15].all(), "planted outliers must be flagged"
    assert f.sum() < 60, f"too many flagged: {f.sum()}"
    a.obs["qc_outlier"] = f
    print(qc_summary(a))
    print("expected doublet rate for 10k cells:", expected_doublet_rate(10_000))
    print("qc_utils self-test passed")
