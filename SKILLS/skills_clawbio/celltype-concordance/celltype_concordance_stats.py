"""Agreement statistics for celltype-concordance.

Every function here works on counts, never on per-cell data: the unit of
inference is the donor, so a study is reduced to a donor x label-pair count
table once and all estimates, intervals and resamples are computed from it.

Interval design (sources, what each was verified to say, and the coverage
simulation behind the choices are in references/interval_design.md):

* A per-class Jaccard index is a clustered proportion: among the cells in the
  union of the two sets, the proportion in both, summed over donors. Its
  variance comes from donor-level residuals (linearisation of the ratio
  estimator), which gives an effective sample size n_eff = p(1-p)/var. n_eff is
  deflated for the degrees of freedom by (z/t)^2 as Dean & Pagano (2015) define
  it, truncated at the cell count as Korn & Graubard (1998) recommend, and used
  in the Wilson score interval. Clopper-Pearson on the same n_eff is reported
  beside it.
* Donors differ in size, and with unequal sizes the usual K/(K-1) linearisation
  variance is biased low and K-1 overstates the degrees of freedom (Bell &
  McCaffrey 2002). The variance is therefore scaled to be unbiased when donor
  proportions are exchangeable, and the degrees of freedom come from
  Satterthwaite's approximation. With equal-sized donors both reduce to the
  textbook K/(K-1) and K-1.
* Summary measures with no such form (mean Jaccard, kappa, ARI, AMI) use the
  delete-one-donor jackknife on pseudo-values with a t quantile on the same
  degrees of freedom.
* The donor-level percentile bootstrap is a cross-check, and the cell-level
  interval is shown only to make its narrowness visible.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np
from scipy import stats
from sklearn.metrics.cluster import expected_mutual_information

ALPHA = 0.05
CLUSTERED_INTERVALS = ("wilson", "clopper_pearson", "donor_unit", "wilson_uncorrected", "wilson_design",
                       "wilson_kish", "wald_t", "jackknife", "naive")
ZERO_VARIANCE_RULES = ("donors", "cells")
SUMMARY_METRICS = ("agreement", "pooled_jaccard", "macro_jaccard", "weighted_jaccard", "kappa", "ari", "ami")
_SIGNED = ("kappa", "ari", "ami")
NAN = float("nan")


def jaccard(intersection: float, union: float) -> float:
    """|A and B| / |A or B|. Missing (nan), never 0 or 1, when both sets are empty."""
    return NAN if union <= 0 else float(intersection) / float(union)


# --------------------------------------------------------------------------- binomial intervals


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


# --------------------------------------------------------------------------- clustered proportion


def donor_design(m) -> tuple[float, float]:
    """(variance factor, degrees of freedom) for a ratio estimate over donors of sizes m.

    With weights w = m / sum(m) and donor proportions p_d, the raw sum
    sum(w^2 (p_d - p)^2) underestimates var(p) = sigma^2 sum(w^2). Under
    exchangeable donor proportions its expectation is sigma^2 tr(A), with
    A = R' diag(w^2) R and R = I - 1 w', so multiplying by sum(w^2) / tr(A)
    removes the bias (the bias-reduced linearisation idea of Bell & McCaffrey
    2002). Satterthwaite's degrees of freedom for that quadratic form are
    tr(A)^2 / tr(A^2). Equal sizes give exactly K/(K-1) and K-1.
    """
    m = np.asarray(m, dtype=float)
    k = m.size
    w = m / m.sum()
    r = np.eye(k) - np.outer(np.ones(k), w)
    a = r.T @ (w[:, None] ** 2 * r)
    trace = float(np.trace(a))
    return float(w @ w) / trace, trace**2 / float((a * a).sum())


def clustered_proportion(y, m, alpha: float = ALPHA, zero_variance: str = "donors") -> dict:
    """Ratio estimate sum(y)/sum(m) over donors, with every interval the skill reports.

    y[d] is the number of events and m[d] the number of cells for donor d. Donors
    with m[d] == 0 carry no information about this proportion and are dropped
    before anything is counted, so they add no degrees of freedom.

    zero_variance decides the effective sample size when the donor-level variance
    estimate is zero (always the case when the estimate is exactly 0 or 1):
    "donors" uses the number of contributing donors, "cells" the cell count.

    Intervals: wilson (primary) and clopper_pearson on the corrected, adjusted
    effective sample size; donor_unit, which treats each donor as one observation
    and so holds whatever the intracluster correlation; wilson_uncorrected, the
    same construction with the K/(K-1) variance and K-1 degrees of freedom;
    wilson_design, that without the degrees-of-freedom adjustment; wilson_kish,
    on a model-based design effect; wald_t; jackknife; and naive, which ignores
    donors.
    """
    if zero_variance not in ZERO_VARIANCE_RULES:
        raise ValueError(f"zero_variance must be one of {ZERO_VARIANCE_RULES}")
    y, m = np.asarray(y, dtype=float), np.asarray(m, dtype=float)
    keep = m > 0
    y, m = y[keep], m[keep]
    k, total, events = int(m.size), float(m.sum()), float(y.sum())
    out: dict = {"estimate": NAN, "n_events": int(round(events)), "n_cells": int(round(total)), "n_donors": k,
                 "df": NAN, "variance": NAN, "n_eff": NAN, "n_eff_uncorrected": NAN, "n_eff_design": NAN,
                 "n_eff_kish": NAN, "icc": NAN, "zero_variance": False, "jackknife_estimate": NAN, "note": ""}
    for name in CLUSTERED_INTERVALS:
        out[f"{name}_lo"] = out[f"{name}_hi"] = NAN
    if total <= 0:
        out["note"] = "no cells: the proportion is undefined"
        return out
    p = events / total
    out["estimate"] = p
    out["naive_lo"], out["naive_hi"] = wilson(p, total, alpha)
    if k < 2:
        out["note"] = "fewer than 2 donors: between-donor variance cannot be estimated"
        return out

    resid = y - p * m
    raw = float(resid @ resid) / total**2
    factor, df = donor_design(m)
    var, var_plain = raw * factor, raw * k / (k - 1)
    z = stats.norm.ppf(1 - alpha / 2)
    t, t_plain = stats.t.ppf(1 - alpha / 2, df), stats.t.ppf(1 - alpha / 2, k - 1)
    out["variance"], out["df"] = var, df
    pq = p * (1 - p)
    if raw <= 1e-15 or pq <= 0:
        floor = float(k) if zero_variance == "donors" else total
        n_eff = n_plain = n_design = n_kish = floor
        out["zero_variance"] = True
        out["note"] = (f"zero variance estimate: effective sample size set to the number of "
                       f"{'donors' if zero_variance == 'donors' else 'cells'}")
    else:
        n_eff = min(pq / var * (z / t) ** 2, total)
        n_design = min(pq / var_plain, total)
        n_plain = min(pq / var_plain * (z / t_plain) ** 2, total)
        pairs = float((m * (m - 1)).sum())
        icc = max(0.0, 1 - (total - 1) / total * float((y * (m - y)).sum()) / (pq * pairs)) if pairs > 0 else 0.0
        deff = k / (k - 1) * (1 + icc * (float(m @ m) / total - 1))
        n_kish = min(total, total / deff)
        out["icc"] = icc
    out.update(n_eff=n_eff, n_eff_uncorrected=n_plain, n_eff_design=n_design, n_eff_kish=n_kish)
    out["wilson_lo"], out["wilson_hi"] = wilson(p, n_eff, alpha)
    out["clopper_pearson_lo"], out["clopper_pearson_hi"] = clopper_pearson(p, n_eff, alpha)
    out["donor_unit_lo"], out["donor_unit_hi"] = wilson(p, k, alpha)
    out["wilson_uncorrected_lo"], out["wilson_uncorrected_hi"] = wilson(p, n_plain, alpha)
    out["wilson_design_lo"], out["wilson_design_hi"] = wilson(p, n_design, alpha)
    out["wilson_kish_lo"], out["wilson_kish_hi"] = wilson(p, n_kish, alpha)
    half = t * math.sqrt(var)
    out["wald_t_lo"], out["wald_t_hi"] = max(0.0, p - half), min(1.0, p + half)

    leave_out = (events - y) / (total - m)
    est, lo, hi = _pseudo_value_interval(p, leave_out, alpha, 0.0, 1.0, df)
    out["jackknife_estimate"], out["jackknife_lo"], out["jackknife_hi"] = est, lo, hi
    return out


def _pseudo_value_interval(theta: float, leave_out: np.ndarray, alpha: float, lower: float,
                           upper: float, df: float | None = None) -> tuple[float, float, float]:
    """Delete-one jackknife interval from pseudo-values, t quantile on df (default len - 1)."""
    k = leave_out.size
    if k < 2 or math.isnan(theta) or np.isnan(leave_out).any():
        return NAN, NAN, NAN
    pseudo = k * theta - (k - 1) * leave_out
    est = float(pseudo.mean())
    spread = float(pseudo.std(ddof=1))
    if spread <= 1e-12:
        # Every leave-one-out value is the same: the resamples carry no information about the
        # variance, and a zero-width interval would claim a certainty the data do not give.
        return est, NAN, NAN
    half = stats.t.ppf(1 - alpha / 2, df or k - 1) * spread / math.sqrt(k)
    clip = lambda v: min(max(v, lower), upper)  # noqa: E731
    return est, clip(est - half), clip(est + half)


def bootstrap_proportion(y, m, n_boot: int, rng: np.random.Generator,
                         alpha: float = ALPHA) -> tuple[float, float]:
    """Percentile interval from resampling whole donors with replacement (a cross-check only)."""
    y, m = np.asarray(y, dtype=float), np.asarray(m, dtype=float)
    keep = m > 0
    y, m = y[keep], m[keep]
    if m.size < 2 or n_boot <= 0:
        return NAN, NAN
    idx = rng.integers(0, m.size, size=(n_boot, m.size))
    theta = y[idx].sum(axis=1) / m[idx].sum(axis=1)
    lo, hi = np.quantile(theta, [alpha / 2, 1 - alpha / 2])
    return float(lo), float(hi)


# --------------------------------------------------------------------------- partition metrics


def _comb2(x) -> float:
    x = np.asarray(x, dtype=float)
    return float((x * (x - 1) / 2).sum())


def _entropy(counts: np.ndarray) -> float:
    counts = counts[counts > 0]
    n = counts.sum()
    return float(-(counts / n * (np.log(counts) - math.log(n))).sum())


def partition_metrics(table) -> dict:
    """Agreement, pooled Jaccard, Cohen's kappa, ARI and AMI from a square label x label count table.

    Rows are the authors' harmonised labels, columns ours, on one shared label
    index. Pooled Jaccard is sum of intersections over sum of unions across every
    label, which equals a / (2 - a) for overall agreement a.
    """
    table = np.asarray(table, dtype=float)
    n = float(table.sum())
    if n <= 0:
        return dict.fromkeys(("agreement", "pooled_jaccard", "kappa", "ari", "ami"), NAN)
    rows, cols = table.sum(axis=1), table.sum(axis=0)
    agreement = float(np.trace(table)) / n
    chance = float(rows @ cols) / n**2
    kappa = NAN if 1 - chance < 1e-12 else (agreement - chance) / (1 - chance)

    sum_cells, sum_rows, sum_cols, total = _comb2(table), _comb2(rows), _comb2(cols), n * (n - 1) / 2
    expected = sum_rows * sum_cols / total if total > 0 else 0.0
    maximum = (sum_rows + sum_cols) / 2
    ari = 1.0 if abs(maximum - expected) < 1e-12 else (sum_cells - expected) / (maximum - expected)

    dense = table[np.ix_(rows > 0, cols > 0)]
    if dense.shape[0] <= 1 and dense.shape[1] <= 1:
        ami = 1.0
    else:
        r, c = dense.sum(axis=1), dense.sum(axis=0)
        nz = dense > 0
        outer = np.outer(r, c)
        mi = float((dense[nz] / n * (np.log(dense[nz]) + math.log(n) - np.log(outer[nz]))).sum())
        emi = float(expected_mutual_information(np.rint(dense).astype(np.int64), int(round(n))))
        denom = (_entropy(r) + _entropy(c)) / 2 - emi
        eps = np.finfo(float).eps
        denom = min(denom, -eps) if denom < 0 else max(denom, eps)
        ami = (mi - emi) / denom
    return {"agreement": agreement, "pooled_jaccard": agreement / (2 - agreement), "kappa": float(kappa),
            "ari": float(ari), "ami": float(ami)}


# --------------------------------------------------------------------------- one level of comparison


@dataclass
class LevelCounts:
    """Donor x label-pair counts for one comparison level, and what each pair means.

    pair_counts[d, r] is the number of donor d's cells with label pair r. For
    class c, pair_inter[r, c] is 1 when such a cell is in both the authors' and
    our set, pair_union[r, c] when it is in either and both sides are specific
    enough to say, pair_author[r, c] when it is in the authors' set. pair_row and
    pair_col index the pair's harmonised labels in the partition table.
    """

    pair_counts: np.ndarray
    pair_inter: np.ndarray
    pair_union: np.ndarray
    pair_author: np.ndarray
    pair_row: np.ndarray
    pair_col: np.ndarray
    n_labels: int

    @classmethod
    def from_partition(cls, partition) -> "LevelCounts":
        """The plain case: one flat vocabulary, classes are the partition's own labels."""
        partition = np.asarray(partition, dtype=float)
        k, n, _ = partition.shape
        row, col = (a.ravel() for a in np.indices((n, n)))
        labels = np.arange(n)
        return cls(pair_counts=partition.reshape(k, n * n),
                   pair_inter=((row == col)[:, None] & (row[:, None] == labels)).astype(float),
                   pair_union=((row[:, None] == labels) | (col[:, None] == labels)).astype(float),
                   pair_author=(row[:, None] == labels).astype(float),
                   pair_row=row, pair_col=col, n_labels=n)

    def take(self, donors) -> "LevelCounts":
        return LevelCounts(self.pair_counts[donors], self.pair_inter, self.pair_union, self.pair_author,
                           self.pair_row, self.pair_col, self.n_labels)

    @property
    def inter(self) -> np.ndarray:
        return self.pair_counts @ self.pair_inter

    @property
    def union(self) -> np.ndarray:
        return self.pair_counts @ self.pair_union

    @property
    def author_n(self) -> np.ndarray:
        return self.pair_counts @ self.pair_author

    @property
    def partition(self) -> np.ndarray:
        out = np.zeros((self.pair_counts.shape[0], self.n_labels, self.n_labels))
        for r in range(self.pair_counts.shape[1]):
            out[:, self.pair_row[r], self.pair_col[r]] += self.pair_counts[:, r]
        return out

    def summary(self, pair_totals: np.ndarray) -> dict:
        """Every summary metric from one vector of cells per label pair."""
        part = np.zeros((self.n_labels, self.n_labels))
        np.add.at(part, (self.pair_row, self.pair_col), pair_totals)
        out = partition_metrics(part)
        inter, union, author = (pair_totals @ a for a in (self.pair_inter, self.pair_union, self.pair_author))
        ok = union > 0
        if ok.any():
            j = inter[ok] / union[ok]
            out["macro_jaccard"] = float(j.mean())
            out["weighted_jaccard"] = float(j @ author[ok] / author[ok].sum()) if author[ok].sum() > 0 else NAN
        else:
            out["macro_jaccard"] = out["weighted_jaccard"] = NAN
        return out


def summarise_level(counts: LevelCounts, n_boot: int = 2000, seed: int = 0, alpha: float = ALPHA,
                    zero_variance: str = "donors", n_naive: int = 500) -> list[dict]:
    """Summary metrics with a donor-level primary interval, a bootstrap cross-check and a naive interval.

    Overall agreement is a clustered proportion, so it takes the Wilson interval
    on the adjusted effective sample size, and pooled Jaccard a / (2 - a) takes
    that interval transformed. The other metrics take the delete-one-donor
    jackknife, with a t quantile on the Satterthwaite degrees of freedom of the
    donor sizes. Donors with no compared cells are left out.
    """
    pc = counts.pair_counts[counts.pair_counts.sum(axis=1) > 0]
    k = pc.shape[0]
    totals = pc.sum(axis=0) if k else np.zeros(counts.pair_counts.shape[1])
    point = counts.summary(totals)
    agree_pair = (counts.pair_row == counts.pair_col).astype(float)
    prop = clustered_proportion(pc @ agree_pair, pc.sum(axis=1), alpha, zero_variance)
    to_j = lambda a: a / (2 - a)  # noqa: E731

    leave_out = [counts.summary(totals - pc[d]) for d in range(k)] if k >= 2 else []
    df = donor_design(pc.sum(axis=1))[1] if k >= 2 else None
    rng = np.random.default_rng(seed)
    boot: list[dict] = []
    if k >= 2 and n_boot > 0:
        weights = rng.multinomial(k, np.full(k, 1 / k), size=n_boot)
        boot = [counts.summary(w @ pc) for w in weights]
    naive: list[dict] = []
    n_cells = int(round(totals.sum()))
    if n_cells > 0 and n_naive > 0:
        draws = rng.multinomial(n_cells, totals / totals.sum(), size=n_naive)
        naive = [counts.summary(d.astype(float)) for d in draws]

    def percentile(samples: list[dict], name: str) -> tuple[float, float]:
        vals = np.array([s[name] for s in samples], dtype=float)
        vals = vals[~np.isnan(vals)]
        if vals.size < 2:
            return NAN, NAN
        lo, hi = np.quantile(vals, [alpha / 2, 1 - alpha / 2])
        return float(lo), float(hi)

    rows = []
    for name in SUMMARY_METRICS:
        row = {"metric": name, "estimate": point[name], "n_donors": k, "n_cells": n_cells}
        if name == "agreement":
            row.update(primary_method="wilson_effective_n", primary_lo=prop["wilson_lo"],
                       primary_hi=prop["wilson_hi"])
            row["naive_lo"], row["naive_hi"] = prop["naive_lo"], prop["naive_hi"]
        elif name == "pooled_jaccard":
            row.update(primary_method="wilson_effective_n_transformed", primary_lo=to_j(prop["wilson_lo"]),
                       primary_hi=to_j(prop["wilson_hi"]))
            row["naive_lo"], row["naive_hi"] = to_j(prop["naive_lo"]), to_j(prop["naive_hi"])
        else:
            lower = -1.0 if name in _SIGNED else 0.0
            _, lo, hi = _pseudo_value_interval(point[name], np.array([s[name] for s in leave_out], dtype=float),
                                               alpha, lower, 1.0, df)
            row.update(primary_method="jackknife_t", primary_lo=lo, primary_hi=hi)
            row["naive_lo"], row["naive_hi"] = percentile(naive, name)
        row["bootstrap_lo"], row["bootstrap_hi"] = percentile(boot, name)
        rows.append(row)
    return rows


# --------------------------------------------------------------------------- verdict and chance floor


def verdict(lo: float, hi: float, threshold: float) -> str:
    """Concordant when the whole interval clears the threshold, discordant when it falls below."""
    if math.isnan(lo) or math.isnan(hi):
        return "inconclusive"
    if lo >= threshold:
        return "concordant"
    if hi < threshold:
        return "discordant"
    return "inconclusive"


def permutation_floor(partition, n_perm: int = 200, seed: int = 0) -> dict:
    """Agreement expected by chance: our labels shuffled among the cells of each donor.

    A sanity check, not evidence of equivalence. With thousands of cells any real
    signal rejects, so read the size of the gap, not the p-value.
    """
    partition = np.asarray(partition, dtype=float)
    k, n, _ = partition.shape
    rng = np.random.default_rng(seed)
    observed = partition_metrics(partition.sum(axis=0))
    labels = np.arange(n)
    donors = []
    for d in range(k):
        a = np.repeat(labels, np.rint(partition[d].sum(axis=1)).astype(int))
        b = np.repeat(labels, np.rint(partition[d].sum(axis=0)).astype(int))
        if a.size:
            donors.append((a, b))
    null = {"agreement": [], "kappa": [], "ari": []}
    for _ in range(n_perm):
        table = np.zeros(n * n)
        for a, b in donors:
            table += np.bincount(a * n + rng.permutation(b), minlength=n * n)
        got = partition_metrics(table.reshape(n, n))
        for name in null:
            null[name].append(got[name])
    out = {}
    for name, vals in null.items():
        vals = np.array(vals, dtype=float)
        vals = vals[~np.isnan(vals)]
        obs = observed[name]
        out[name] = {
            "observed": obs,
            "null_mean": float(vals.mean()) if vals.size else NAN,
            "null_max": float(vals.max()) if vals.size else NAN,
            "p_value": NAN if math.isnan(obs) or not vals.size else float((1 + (vals >= obs).sum()) / (vals.size + 1)),
            "n_perm": int(vals.size),
        }
    return out
