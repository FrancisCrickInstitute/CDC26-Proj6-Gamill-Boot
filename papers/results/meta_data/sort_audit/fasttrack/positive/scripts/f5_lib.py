"""F5: statistics for the positive sort test (spec section 7), on count tables only.

Every function works on counts per unit (donor x region x chemistry x fraction), never on cells:
the donor is the unit of replication.

Taken from the celltype-concordance skill's statistics module
(/Users/mj/Documents/ClawBio-worktrees/celltype-concordance/skills/celltype-concordance/
celltype_concordance_stats.py, read 2026-11-13): the delete-one-donor jackknife on pseudo-values with a t
quantile (its `_pseudo_value_interval`), and the Wilson interval. Everything else is written here.
"""
from __future__ import annotations

import math

import numpy as np
import pandas as pd
from scipy import stats

LN2 = math.log(2.0)
NAN = float("nan")
NEURON_CLASSES = ("excitatory_neuron", "inhibitory_neuron")
GLIA_CONTROL = ("oligodendrocyte", "oligodendrocyte_precursor", "microglia", "astrocyte")


# --------------------------------------------------------------------------- small helpers


def wmedian(values, weights) -> float:
    """Abundance-weighted median: after sorting by value, the smallest value whose cumulative
    normalised weight reaches 0.5."""
    v = np.asarray(values, float)
    w = np.asarray(weights, float)
    ok = ~np.isnan(v) & (w > 0)
    v, w = v[ok], w[ok]
    if v.size == 0:
        return NAN
    o = np.argsort(v, kind="mergesort")
    v, w = v[o], w[o]
    cw = np.cumsum(w) / w.sum()
    return float(v[int(np.searchsorted(cw, 0.5 - 1e-12, side="left"))])


def clr(counts: np.ndarray, pc: float) -> np.ndarray:
    """Centred log-ratio of each row after adding the half-count pc to every entry."""
    x = np.log(np.asarray(counts, float) + pc)
    return x - x.mean(axis=1, keepdims=True)


def bh(p) -> np.ndarray:
    """Benjamini-Hochberg adjusted p-values (nan entries are left out and returned as nan)."""
    p = np.asarray(p, float)
    out = np.full(p.shape, NAN)
    ok = ~np.isnan(p)
    m = int(ok.sum())
    if m == 0:
        return out
    pv = p[ok]
    o = np.argsort(pv)
    ranked = pv[o] * m / np.arange(1, m + 1)
    adj = np.minimum.accumulate(ranked[::-1])[::-1]
    res = np.empty(m)
    res[o] = np.minimum(adj, 1.0)
    out[ok] = res
    return out


def t_interval(values, alpha=0.05):
    """Mean, se, lo, hi, df of per-donor values (rows = donors); works column-wise on 2-D input."""
    v = np.asarray(values, float)
    if v.ndim == 1:
        v = v[:, None]
    n = v.shape[0]
    mean = v.mean(axis=0)
    if n < 2:
        nanv = np.full(v.shape[1], NAN)
        return mean, nanv, nanv, nanv, n - 1
    se = v.std(axis=0, ddof=1) / math.sqrt(n)
    q = stats.t.ppf(1 - alpha / 2, n - 1)
    return mean, se, mean - q * se, mean + q * se, n - 1


def jackknife(theta: np.ndarray, leave_out: np.ndarray, alpha=0.05):
    """Delete-one-donor jackknife, column-wise. theta (K,), leave_out (D, K).
    Returns estimate (mean of pseudo-values), se, lo, hi, and the leave-one-out min and max."""
    leave_out = np.asarray(leave_out, float)
    d = leave_out.shape[0]
    if d < 2:
        nanv = np.full(theta.shape, NAN)
        return nanv, nanv, nanv, nanv, nanv, nanv
    pseudo = d * theta[None, :] - (d - 1) * leave_out
    est = pseudo.mean(axis=0)
    se = pseudo.std(axis=0, ddof=1) / math.sqrt(d)
    q = stats.t.ppf(1 - alpha / 2, d - 1)
    se = np.where(se <= 1e-12, NAN, se)
    return est, se, est - q * se, est + q * se, leave_out.min(axis=0), leave_out.max(axis=0)


def p_two_sided(est, se, df, null):
    est, se = np.asarray(est, float), np.asarray(se, float)
    with np.errstate(invalid="ignore", divide="ignore"):
        t = (est - null) / se
    return 2 * stats.t.sf(np.abs(t), df)


def verdict_from_interval(lo, hi, margin):
    out = []
    for a, b in zip(np.atleast_1d(lo), np.atleast_1d(hi)):
        if np.isnan(a) or np.isnan(b):
            out.append("not assessable")
        elif a > margin:
            out.append("captured")
        elif b < margin:
            out.append("depleted")
        else:
            out.append("inconclusive")
    return np.array(out, dtype=object)


def verdict_bh(est, p_adj, margin, q=0.05):
    out = []
    for e, p in zip(np.atleast_1d(est), np.atleast_1d(p_adj)):
        if np.isnan(e) or np.isnan(p):
            out.append("not assessable")
        elif p < q:
            out.append("captured" if e > margin else "depleted")
        else:
            out.append("inconclusive")
    return np.array(out, dtype=object)


def fcr_interval(est, se, df, n_rejected, m, q=0.05):
    """Benjamini-Yekutieli (2005) false-coverage-rate adjusted interval: level 1 - R q / m."""
    if n_rejected <= 0 or m <= 0:
        nanv = np.full(np.shape(est), NAN)
        return nanv, nanv
    a = n_rejected * q / m
    qt = stats.t.ppf(1 - a / 2, df)
    return est - qt * se, est + qt * se


# --------------------------------------------------------------------------- unit tables


UNIT_COLS = ["donor", "region", "chemistry"]


def unit_wide(counts: pd.DataFrame, labels=None, extra_index=("fraction",)) -> pd.DataFrame:
    """Long counts (rows: library x label with column n) -> wide (index: donor, region, chemistry,
    fraction; columns: label), summed over libraries."""
    idx = UNIT_COLS + list(extra_index)
    w = counts.pivot_table(index=idx, columns="label", values="n", aggfunc="sum", fill_value=0)
    if labels is not None:
        w = w.reindex(columns=list(labels), fill_value=0)
    w.columns.name = None
    return w.astype(float)


def paired_units(wide: pd.DataFrame, min_cells: int, a="neun_sorted", b="unsorted", total=None):
    """Units with both fractions, each holding at least min_cells cells (total over all columns, or
    the supplied total Series indexed like wide). Returns (kept unit index list, set-aside table)."""
    tot = wide.sum(axis=1) if total is None else total.reindex(wide.index).fillna(0)
    t = tot.unstack("fraction")
    for f in (a, b):
        if f not in t.columns:
            t[f] = np.nan
    t = t[[a, b]]
    both = t.notna().all(axis=1)
    big = (t[a].fillna(0) >= min_cells) & (t[b].fillna(0) >= min_cells)
    keep = t.index[both & big]
    aside = t[both & ~big].reset_index()
    aside["reason"] = f"fewer than {min_cells} cells on one side"
    return list(keep), aside


def stack_pairs(wide: pd.DataFrame, units, a="neun_sorted", b="unsorted"):
    """Arrays S (n_units, K), U (n_units, K) and donor ids for the given units."""
    S = np.vstack([wide.loc[tuple(u) + (a,)].values for u in units])
    U = np.vstack([wide.loc[tuple(u) + (b,)].values for u in units])
    donors = np.array([u[0] for u in units], dtype=object)
    return S, U, donors


def donor_sum(X: np.ndarray, donors: np.ndarray):
    df = pd.DataFrame(X).groupby(donors, sort=True).sum()
    return df.index.values, df.values


def assessable(U_all: np.ndarray, donors: np.ndarray, labels, min_median: float):
    """Subtypes whose median over donors of the unsorted-side count (summed over the donor's paired
    units) is at least min_median. Decided from the unsorted side only."""
    _, du = donor_sum(U_all, donors)
    med = np.median(du, axis=0)
    return [l for l, m in zip(labels, med) if m >= min_median], dict(zip(labels, med))


# --------------------------------------------------------------------------- the paired estimator


class Paired:
    """The simple paired estimator of spec 7.5 for one stratum and one label level.

    S, U: counts over the assessable subtypes (n_units, K); S_tot, U_tot: total target-set cells per
    unit; donors: donor of each unit; w_share: per-unit unsorted share of each subtype among all
    target-set cells (for the abundance weights).
    """

    def __init__(self, S, U, donors, labels, pc=0.5, S_tot=None, U_tot=None):
        self.labels = list(labels)
        self.S, self.U = np.asarray(S, float), np.asarray(U, float)
        self.pc = pc
        self.S_tot = self.S.sum(1) if S_tot is None else np.asarray(S_tot, float)
        self.U_tot = self.U.sum(1) if U_tot is None else np.asarray(U_tot, float)
        unit_delta = clr(self.S, pc) - clr(self.U, pc)
        unit_share_logratio = (np.log(self.S + pc) - np.log(self.S_tot[:, None])) - (
            np.log(self.U + pc) - np.log(self.U_tot[:, None]))
        unit_ushare = self.U / self.U_tot[:, None]
        g = pd.DataFrame(unit_delta).groupby(donors, sort=True)
        self.donors = np.array(list(g.groups.keys()), dtype=object)
        self.delta = g.mean().values  # (D, K) per-donor mean over units of the CLR difference (ln)
        self.share_lr = pd.DataFrame(unit_share_logratio).groupby(donors, sort=True).mean().values
        self.ushare = pd.DataFrame(unit_ushare).groupby(donors, sort=True).mean().values
        self.n_units = pd.Series(donors).value_counts().reindex(self.donors).values
        self.D = self.delta.shape[0]

    # theta for a subset of donors under a reference
    def _theta(self, rows, ref):
        d = self.delta[rows]
        m = d.mean(0)
        if ref == "wmedian":
            w = self.ushare[rows].mean(0)
            return (m - wmedian(m, w)) / LN2
        if ref == "median":
            return (m - float(np.median(m))) / LN2
        if ref == "gmean":
            return m / LN2
        if ref == "wmean_capture":
            return self.share_lr[rows].mean(0) / LN2
        if ref.startswith("single:"):
            j = self.labels.index(ref.split(":", 1)[1])
            return (m - m[j]) / LN2
        raise ValueError(ref)

    def _donor_values(self, ref):
        """Per-donor values whose mean is theta; the reference is held at its all-donor value."""
        m = self.delta.mean(0)
        if ref == "wmedian":
            return (self.delta - wmedian(m, self.ushare.mean(0))) / LN2
        if ref == "median":
            return (self.delta - float(np.median(m))) / LN2
        if ref == "gmean":
            return self.delta / LN2
        if ref == "wmean_capture":
            return self.share_lr / LN2
        if ref.startswith("single:"):
            j = self.labels.index(ref.split(":", 1)[1])
            return (self.delta - self.delta[:, [j]]) / LN2
        raise ValueError(ref)

    def estimate(self, ref="wmedian", margin=-1.0, q=0.05, alpha=0.05) -> pd.DataFrame:
        allrows = np.arange(self.D)
        theta = self._theta(allrows, ref)
        vals = self._donor_values(ref)
        mean_t, se_t, lo_t, hi_t, df = t_interval(vals, alpha)
        loo = np.vstack([self._theta(np.delete(allrows, i), ref) for i in range(self.D)]) if self.D > 1 else \
            np.full((1, len(self.labels)), NAN)
        jk_est, jk_se, jk_lo, jk_hi, loo_min, loo_max = jackknife(theta, loo, alpha)
        out = pd.DataFrame({"label": self.labels, "reference": ref, "n_donors": self.D,
                            "n_units": int(self.n_units.sum()),
                            "log2_rc": theta, "rc": 2.0 ** theta,
                            "t_se": se_t, "t_lo": lo_t, "t_hi": hi_t,
                            "jk_est": jk_est, "jk_se": jk_se, "jk_lo": jk_lo, "jk_hi": jk_hi,
                            "loo_min": loo_min, "loo_max": loo_max})
        out["sd_donor"] = vals.std(axis=0, ddof=1) if self.D > 1 else NAN
        out["unsorted_share"] = self.ushare.mean(0)
        out["n_sorted"] = self.S.sum(0)
        out["n_unsorted"] = self.U.sum(0)
        # verdicts against the margin
        out["verdict_t_95"] = verdict_from_interval(lo_t, hi_t, margin)
        out["verdict_jk_95"] = verdict_from_interval(jk_lo, jk_hi, margin)
        p_t = p_two_sided(theta, se_t, df, margin)
        p_j = p_two_sided(jk_est, jk_se, df, margin)
        out["p_margin_t"], out["p_margin_jk"] = p_t, p_j
        out["q_margin_t"], out["q_margin_jk"] = bh(p_t), bh(p_j)
        out["verdict_t_bh"] = verdict_bh(theta, out["q_margin_t"].values, margin, q)
        out["verdict_jk_bh"] = verdict_bh(jk_est, out["q_margin_jk"].values, margin, q)
        # The subtype that is itself the weighted median in every leave-one-out sample has relative capture
        # 0 by definition there, so its pseudo-values do not vary and the jackknife gives no interval.
        is_ref = np.isnan(np.asarray(jk_se, float)) & ~np.isnan(np.asarray(se_t, float))
        out["is_reference_subtype"] = is_ref
        out.loc[is_ref, "verdict_jk_bh"] = out.loc[is_ref, "verdict_t_bh"]
        same = out["verdict_t_bh"] == out["verdict_jk_bh"]
        out["verdict"] = np.where(same, out["verdict_t_bh"], "inconclusive (estimators disagree)")
        r_t = int((out["q_margin_t"] < q).sum())
        out["fcr_t_lo"], out["fcr_t_hi"] = fcr_interval(theta, se_t, df, r_t, len(self.labels), q)
        p0 = p_two_sided(theta, se_t, df, 0.0)
        out["p_even_t"], out["q_even_t"] = p0, bh(p0)
        out["enriched_beyond_margin"] = (lo_t > -margin) & (jk_lo > -margin)
        out["abs_capture_upper_bound"] = out["rc"] / out["rc"].max()
        return out


# --------------------------------------------------------------------------- positive control


def positive_control(S, U, donors, classes, ref_class="neuron", pc=0.5, alpha=0.05, pass_line=math.log2(0.1)):
    """Full composition over broad classes, each class against neurons (spec 7.4)."""
    classes = list(classes)
    j = classes.index(ref_class)
    lr = (np.log(S + pc) - np.log(S[:, [j]] + pc)) - (np.log(U + pc) - np.log(U[:, [j]] + pc))
    g = pd.DataFrame(lr).groupby(donors, sort=True).mean()
    vals = g.values / LN2
    D = vals.shape[0]
    theta = vals.mean(0)
    mean_t, se_t, lo_t, hi_t, df = t_interval(vals, alpha)
    loo = np.vstack([np.delete(vals, i, axis=0).mean(0) for i in range(D)])
    jk_est, jk_se, jk_lo, jk_hi, loo_min, loo_max = jackknife(theta, loo, alpha)
    out = pd.DataFrame({"class": classes, "n_donors": D, "n_units": len(donors),
                        "log2_rc_vs_neuron": theta, "fold_depletion": 2.0 ** (-theta),
                        "t_lo": lo_t, "t_hi": hi_t, "jk_lo": jk_lo, "jk_hi": jk_hi,
                        "loo_min": loo_min, "loo_max": loo_max,
                        "n_sorted": S.sum(0), "n_unsorted": U.sum(0),
                        "sorted_share": S.sum(0) / S.sum(), "unsorted_share": U.sum(0) / U.sum()})
    out["pass_tenfold"] = (out["t_hi"] < pass_line) & (out["jk_hi"] < pass_line)
    return out


# --------------------------------------------------------------------------- rarefied presence


def rarefy(donor_counts: np.ndarray, n: int, draws: int, rng: np.random.Generator):
    """Thin each donor (row) to n cells without replacement, `draws` times. Rows below n are dropped.
    Returns (kept row indices, array draws x kept x K)."""
    tot = donor_counts.sum(1)
    keep = np.where(tot >= n)[0]
    out = np.zeros((draws, keep.size, donor_counts.shape[1]), dtype=np.int64)
    for r in range(draws):
        for i, d in enumerate(keep):
            out[r, i] = rng.multivariate_hypergeometric(donor_counts[d].astype(np.int64), n)
    return keep, out


def present(thinned: np.ndarray, min_cells: int, min_donors: int) -> np.ndarray:
    """thinned: draws x donors x K -> draws x K boolean."""
    return ((thinned >= min_cells).sum(axis=1) >= min_donors)


def overlap_stats(ps: np.ndarray, pu: np.ndarray):
    """Per draw: coverage |S and U| / |U|, Jaccard |S and U| / |S or U|. ps, pu: draws x K."""
    inter = (ps & pu).sum(1).astype(float)
    nu = pu.sum(1).astype(float)
    union = (ps | pu).sum(1).astype(float)
    with np.errstate(invalid="ignore", divide="ignore"):
        cov = np.where(nu > 0, inter / nu, NAN)
        jac = np.where(union > 0, inter / union, NAN)
    return cov, jac


def presence_analysis(S_d: np.ndarray, U_d: np.ndarray, labels, n: int, draws: int, seed: int,
                      min_cells=10, min_donors=3, alpha=0.05):
    """S_d, U_d: donor x K counts (each side's donors separately). Leave-one-donor-out on the sorted side."""
    rng = np.random.default_rng(seed)
    ks, ts = rarefy(S_d, n, draws, rng)
    ku, tu = rarefy(U_d, n, draws, rng)
    ps, pu = present(ts, min_cells, min_donors), present(tu, min_cells, min_donors)
    cov, jac = overlap_stats(ps, pu)
    stat = np.array([np.nanmean(cov), np.nanmean(jac),
                     np.mean((pu & ~ps).sum(1)), np.mean((ps & ~pu).sum(1)),
                     np.mean(pu.sum(1)), np.mean(ps.sum(1))])
    D = ks.size
    loo = []
    for i in range(D):
        psi = present(np.delete(ts, i, axis=1), min_cells, min_donors)
        c, j = overlap_stats(psi, pu)
        loo.append([np.nanmean(c), np.nanmean(j), np.mean((pu & ~psi).sum(1)), np.mean((psi & ~pu).sum(1)),
                    np.mean(pu.sum(1)), np.mean(psi.sum(1))])
    loo = np.array(loo) if D > 1 else np.full((1, 6), NAN)
    est, se, lo, hi, lmin, lmax = jackknife(stat, loo, alpha)
    # Presence needs >= min_donors donors, so removing a donor can only remove subtypes: the jackknife's bias
    # correction then extrapolates past the bounds (coverage above 1). The interval is therefore centred on
    # the plug-in estimate with the jackknife standard error, and clipped; the bias-corrected value is kept.
    q = stats.t.ppf(1 - alpha / 2, max(D - 1, 1))
    upper = np.array([1, 1, np.inf, np.inf, np.inf, np.inf])
    lo_c = np.clip(stat - q * se, 0, upper)
    hi_c = np.clip(stat + q * se, 0, upper)
    names = ["coverage", "jaccard", "n_unsorted_only", "n_sorted_only", "n_present_unsorted", "n_present_sorted"]
    summ = pd.DataFrame({"statistic": names, "estimate": stat, "jk_se": se, "jk_lo": lo_c, "jk_hi": hi_c,
                         "jk_bias_corrected": est,
                         "loo_min": lmin, "loo_max": lmax, "n_donors_sorted": D, "n_donors_unsorted": ku.size,
                         "rarefy_n": n, "draws": draws})
    per = pd.DataFrame({"label": list(labels), "freq_present_sorted": ps.mean(0), "freq_present_unsorted": pu.mean(0),
                        "n_sorted": S_d.sum(0), "n_unsorted": U_d.sum(0)})
    return summ, per


# --------------------------------------------------------------------------- comparison between studies


def study_clr(donor_counts: np.ndarray, pc=0.5, alpha=0.05):
    """Donor x K counts -> per-donor CLR (log2), study mean, se, t interval, mean donor share."""
    c = clr(donor_counts, pc) / LN2
    mean, se, lo, hi, df = t_interval(c, alpha)
    share = (donor_counts / donor_counts.sum(1, keepdims=True)).mean(0)
    return dict(clr=c, mean=mean, se=se, lo=lo, hi=hi, n=c.shape[0], share=share)


def deviation(treated: dict, controls: list[dict]):
    """Treated study's mean CLR minus the equal-weight centre of the controls, re-centred on the
    abundance-weighted median over subtypes (weights: mean share over the controls). log2."""
    centre = np.mean([c["mean"] for c in controls], axis=0)
    w = np.mean([c["share"] for c in controls], axis=0)
    raw = treated["mean"] - centre
    ref = wmedian(raw, w)
    dev = raw - ref
    se = np.sqrt(treated["se"] ** 2 + np.sum([c["se"] ** 2 for c in controls], axis=0) / len(controls) ** 2)
    return dev, se, centre, w


def aitchison(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.sqrt(np.sum((a - b) ** 2)))


def ruzicka(a_share: np.ndarray, b_share: np.ndarray) -> float:
    a = a_share / a_share.sum()
    b = b_share / b_share.sum()
    return float(np.minimum(a, b).sum() / np.maximum(a, b).sum())
