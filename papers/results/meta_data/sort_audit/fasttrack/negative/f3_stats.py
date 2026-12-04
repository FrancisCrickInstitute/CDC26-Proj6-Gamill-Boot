"""Interval methods for the negative sort test (fast track, agent F3).

The donor is the unit. Every function takes donor-level counts, never cells.

Taken from the celltype-concordance skill's statistics module
(/Users/mj/Documents/ClawBio-worktrees/celltype-concordance/skills/celltype-concordance/
celltype_concordance_stats.py, read 2026-11-13, not edited): `wilson`, `clopper_pearson` and
`donor_design` are copied unchanged. Written here: the Korn-Graubard interval exactly as the
fast-track brief (section 4) and spec 6.5 define it, the zero-count and concentration fallbacks,
the donor-level statements, and the log-ratio t interval of spec 6.5.
"""

from __future__ import annotations

import math

import numpy as np
from scipy import stats

ALPHA = 0.05
NAN = float("nan")


# ---------------------------------------------------------------- copied from celltype_concordance_stats.py


def wilson(p: float, n: float, alpha: float = ALPHA) -> tuple[float, float]:
    """Wilson score interval for a proportion p on (possibly non-integer) sample size n."""
    if not n > 0 or math.isnan(p):
        return NAN, NAN
    z = stats.norm.ppf(1 - alpha / 2)
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z / denom * math.sqrt(max(p * (1 - p) / n + z * z / (4 * n * n), 0.0))
    lo = 0.0 if p <= 0 else max(0.0, centre - half)
    hi = 1.0 if p >= 1 else min(1.0, centre + half)
    return lo, hi


def clopper_pearson(p: float, n: float, alpha: float = ALPHA) -> tuple[float, float]:
    """Clopper-Pearson limits with x = p*n, as Korn & Graubard (1998) use them with an effective n."""
    if not n > 0 or math.isnan(p):
        return NAN, NAN
    x = min(max(p * n, 0.0), n)
    lo = 0.0 if x <= 0 else float(stats.beta.ppf(alpha / 2, x, n - x + 1))
    hi = 1.0 if x >= n else float(stats.beta.ppf(1 - alpha / 2, x + 1, n - x))
    return lo, hi


def donor_design(m) -> tuple[float, float]:
    """(variance factor, degrees of freedom) for a ratio estimate over donors of sizes m.

    Bias-reduced linearisation (Bell & McCaffrey 2002) with Satterthwaite degrees of freedom.
    Equal sizes give exactly K/(K-1) and K-1.
    """
    m = np.asarray(m, dtype=float)
    k = m.size
    w = m / m.sum()
    r = np.eye(k) - np.outer(np.ones(k), w)
    a = r.T @ (w[:, None] ** 2 * r)
    trace = float(np.trace(a))
    return float(w @ w) / trace, trace**2 / float((a * a).sum())


# ---------------------------------------------------------------- written for F3


def exact_binomial(k: int, n: int, alpha: float = ALPHA) -> tuple[float, float]:
    """Clopper-Pearson on integer counts (for 'k of D donors')."""
    if n <= 0:
        return NAN, NAN
    return clopper_pearson(k / n, n, alpha)


def donor_zero_bound(d: int, alpha: float = ALPHA) -> float:
    """One-sided upper bound on the fraction of donors (sorts) showing the contaminant, none seen in d."""
    return NAN if d <= 0 else 1 - alpha ** (1 / d)


def clustered_proportion(y, m, alpha: float = ALPHA, concentration_max: float = 0.5,
                         share_thresholds=(0.01, 0.05)) -> dict:
    """Ratio estimate sum(y)/sum(m) over donors with every interval and donor statement F3 reports.

    Primary: Korn-Graubard as the brief defines it. v = D/(D-1) sum((y_d - p m_d)^2) / M^2;
    n* = p(1-p)/v; n*_df = n* (t_{M-1}/t_{D-1})^2, truncated at M; Clopper-Pearson with x = p n*_df.
    Wilson on the same n*_df. Secondary: Clopper-Pearson on the bias-reduced, Satterthwaite n_eff.
    Zero observed: donor bound 1 - alpha^(1/D) and the cell-level bound 1 - alpha^(1/M).
    The pooled interval is marked suppressed when the top donor holds more than concentration_max
    of the events.
    """
    y, m = np.asarray(y, dtype=float), np.asarray(m, dtype=float)
    keep = m > 0
    y, m = y[keep], m[keep]
    d, total, events = int(m.size), float(m.sum()), float(y.sum())
    out = {
        "n_events": int(round(events)), "n_cells": int(round(total)), "n_donors": d,
        "estimate": NAN, "variance": NAN, "n_eff_kg": NAN,
        "kg_lo": NAN, "kg_hi": NAN, "wilson_lo": NAN, "wilson_hi": NAN,
        "kg_bm_lo": NAN, "kg_bm_hi": NAN, "n_eff_bm": NAN,
        "zero_donor_bound": NAN, "zero_cell_bound": NAN,
        "donors_with_events": 0, "top_donor_share": NAN, "top2_donor_share": NAN, "suppressed": False,
        "donor_median": NAN, "donor_min": NAN, "donor_max": NAN,
        "loo_min": NAN, "loo_max": NAN, "interval_note": "",
    }
    for t_ in share_thresholds:
        tag = f"{t_ * 100:g}pct"
        out.update({f"donors_above_{tag}": 0, f"donors_above_{tag}_lo": NAN, f"donors_above_{tag}_hi": NAN})
    if total <= 0:
        out["interval_note"] = "no cells"
        return out
    p = events / total
    out["estimate"] = p
    per_donor = y / m
    out["donor_median"], out["donor_min"], out["donor_max"] = (
        float(np.median(per_donor)), float(per_donor.min()), float(per_donor.max()))
    out["donors_with_events"] = int((y > 0).sum())
    for t_ in share_thresholds:
        tag = f"{t_ * 100:g}pct"
        k = int((per_donor > t_).sum())
        lo, hi = exact_binomial(k, d, alpha)
        out.update({f"donors_above_{tag}": k, f"donors_above_{tag}_lo": lo, f"donors_above_{tag}_hi": hi})
    if d >= 2:
        loo = (events - y) / (total - m)
        loo = loo[np.isfinite(loo)]
        if loo.size:
            out["loo_min"], out["loo_max"] = float(loo.min()), float(loo.max())
    if events <= 0:
        out["zero_donor_bound"] = donor_zero_bound(d, alpha)  # one-sided 95%
        out["zero_cell_bound"] = 1 - alpha ** (1 / total)
        out["interval_note"] = "none observed: donor-level bound only"
        return out
    srt = np.sort(y)[::-1]
    out["top_donor_share"] = float(srt[0] / events)
    out["top2_donor_share"] = float(srt[:2].sum() / events)
    out["suppressed"] = bool(out["top_donor_share"] > concentration_max)
    if d < 2:
        out["interval_note"] = "one donor: no between-donor variance"
        out["suppressed"] = True
        return out
    resid = y - p * m
    raw = float(resid @ resid) / total**2
    var = raw * d / (d - 1)
    out["variance"] = var
    pq = p * (1 - p)
    if pq <= 0 or var <= 1e-18:
        out["interval_note"] = "zero variance estimate: no pooled interval"
        return out
    t_m = stats.t.ppf(1 - alpha / 2, max(total - 1, 1))
    t_d = stats.t.ppf(1 - alpha / 2, d - 1)
    n_kg = min(pq / var * (t_m / t_d) ** 2, total)
    out["n_eff_kg"] = n_kg
    out["kg_lo"], out["kg_hi"] = clopper_pearson(p, n_kg, alpha)
    out["wilson_lo"], out["wilson_hi"] = wilson(p, n_kg, alpha)
    factor, df_s = donor_design(m)
    var_bm = raw * factor
    t_s = stats.t.ppf(1 - alpha / 2, df_s)
    n_bm = min(pq / var_bm * (t_m / t_s) ** 2, total)
    out["n_eff_bm"] = n_bm
    out["kg_bm_lo"], out["kg_bm_hi"] = clopper_pearson(p, n_bm, alpha)
    if out["suppressed"]:
        out["interval_note"] = "top donor holds more than the fixed share: pooled interval suppressed"
    return out


def log_ratio_t(xs, ns, xu, nu, alpha: float = ALPHA) -> dict:
    """Per-donor ratio of off-target share, sorted over unsorted; t interval on the mean log ratio.

    When either count of a donor is zero, 0.5 is added to both counts of that donor (spec 6.5).
    """
    xs, ns, xu, nu = (np.asarray(a, dtype=float) for a in (xs, ns, xu, nu))
    keep = (ns > 0) & (nu > 0)
    xs, ns, xu, nu = xs[keep], ns[keep], xu[keep], nu[keep]
    d = int(xs.size)
    out = {"n_donors": d, "n_corrected": 0, "ratio": NAN, "ratio_lo": NAN, "ratio_hi": NAN,
           "loo_min": NAN, "loo_max": NAN, "donor_ratio_median": NAN, "donor_ratio_min": NAN,
           "donor_ratio_max": NAN, "pooled_ratio": NAN}
    if d == 0:
        return out
    if xu.sum() > 0 and ns.sum() > 0:
        out["pooled_ratio"] = float((xs.sum() / ns.sum()) / (xu.sum() / nu.sum()))
    zero = (xs == 0) | (xu == 0)
    out["n_corrected"] = int(zero.sum())
    xs_c, xu_c = xs + 0.5 * zero, xu + 0.5 * zero
    lr = np.log((xs_c / ns) / (xu_c / nu))
    r = np.exp(lr)
    out["donor_ratio_median"], out["donor_ratio_min"], out["donor_ratio_max"] = (
        float(np.median(r)), float(r.min()), float(r.max()))
    mean = float(lr.mean())
    out["ratio"] = math.exp(mean)
    if d >= 2:
        se = float(lr.std(ddof=1)) / math.sqrt(d)
        t = stats.t.ppf(1 - alpha / 2, d - 1)
        out["ratio_lo"], out["ratio_hi"] = math.exp(mean - t * se), math.exp(mean + t * se)
        loo = np.exp((lr.sum() - lr) / (d - 1))
        out["loo_min"], out["loo_max"] = float(loo.min()), float(loo.max())
    return out


def floor_quantile(values, q: float = 0.95, min_donors_for_quantile: int = 20) -> float:
    """95th percentile across donors (linear interpolation); the maximum with fewer than 20 donors."""
    v = np.asarray(values, dtype=float)
    v = v[np.isfinite(v)]
    if v.size == 0:
        return NAN
    if v.size < min_donors_for_quantile:
        return float(v.max())
    return float(np.quantile(v, q))


def auroc(pos, neg) -> float:
    """Area under the ROC curve (Mann-Whitney U / (n1 n0)), ties counted half."""
    pos, neg = np.asarray(pos, dtype=float), np.asarray(neg, dtype=float)
    if pos.size == 0 or neg.size == 0:
        return NAN
    ranks = stats.rankdata(np.concatenate([pos, neg]))
    u = ranks[: pos.size].sum() - pos.size * (pos.size + 1) / 2
    return float(u / (pos.size * neg.size))
