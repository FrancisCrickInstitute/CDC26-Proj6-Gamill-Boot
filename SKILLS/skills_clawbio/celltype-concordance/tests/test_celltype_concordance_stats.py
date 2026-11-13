"""Tests for the statistics behind celltype-concordance.

Run with: pytest skills/celltype-concordance/tests/ -v

Everything here works on count tables, never on per-cell data, so it is fast
and needs no ontology.
"""

from __future__ import annotations

import importlib.util
import math
import sys
from pathlib import Path

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st
from sklearn.metrics import adjusted_mutual_info_score, adjusted_rand_score, cohen_kappa_score

SKILL_DIR = Path(__file__).resolve().parents[1]


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, SKILL_DIR / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


s = _load("celltype_concordance_stats")

INTERVALS = ("wilson", "clopper_pearson", "donor_unit", "wilson_uncorrected", "wilson_design", "wilson_kish",
             "wald_t", "jackknife", "naive")


def _expand(table: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    a, b = np.nonzero(table)
    n = table[a, b].astype(int)
    return np.repeat(a, n), np.repeat(b, n)


# --------------------------------------------------------------------------- Jaccard


def test_jaccard_is_missing_when_both_sets_are_empty():
    assert math.isnan(s.jaccard(0, 0))
    assert s.jaccard(0, 5) == 0.0
    assert s.jaccard(5, 5) == 1.0
    assert s.jaccard(3, 4) == 0.75


# --------------------------------------------------------------------------- binomial intervals


def test_wilson_matches_the_textbook_value():
    lo, hi = s.wilson(0.5, 100)
    assert lo == pytest.approx(0.40383, abs=1e-4)
    assert hi == pytest.approx(0.59617, abs=1e-4)


def test_wilson_does_not_collapse_at_one():
    lo, hi = s.wilson(1.0, 20)
    assert hi == 1.0
    assert lo == pytest.approx(20 / (20 + 1.959964**2), abs=1e-5)


def test_clopper_pearson_closed_forms_at_the_boundaries():
    lo, hi = s.clopper_pearson(0.0, 10)
    assert lo == 0.0 and hi == pytest.approx(1 - 0.025 ** (1 / 10))
    lo, hi = s.clopper_pearson(1.0, 10)
    assert hi == 1.0 and lo == pytest.approx(0.025 ** (1 / 10))


def test_clopper_pearson_takes_a_fractional_count():
    w = s.wilson(0.93, 37.4)
    c = s.clopper_pearson(0.93, 37.4)
    assert c[0] < w[0] and c[1] > w[1]


def test_clopper_pearson_is_not_always_the_wider_interval():
    # At a perfect sample the Wilson lower bound n/(n+z^2) falls below Clopper-Pearson's
    # (alpha/2)^(1/n) once n is large, so "conservative" does not mean "contains Wilson".
    assert s.wilson(1.0, 100)[0] < s.clopper_pearson(1.0, 100)[0]
    assert s.wilson(1.0, 5)[0] > s.clopper_pearson(1.0, 5)[0]


# --------------------------------------------------------------------------- clustered proportion


def test_clustered_proportion_hand_computed():
    # Four donors, 10 cells each: 9, 7, 8, 4 agree. p = 28/40 = 0.7.
    y, m = np.array([9, 7, 8, 4]), np.array([10, 10, 10, 10])
    r = s.clustered_proportion(y, m)
    assert r["estimate"] == pytest.approx(0.7)
    assert (r["n_donors"], r["n_cells"]) == (4, 40)
    assert r["df"] == pytest.approx(3)
    # residuals 2, 0, 1, -3 -> sum of squares 14; variance = 4/3 * 14 / 40^2
    var = 4 / 3 * 14 / 1600
    assert r["variance"] == pytest.approx(var)
    n_design = 0.7 * 0.3 / var
    assert r["n_eff_design"] == pytest.approx(n_design)
    t3 = 3.182446305
    assert r["n_eff"] == pytest.approx(n_design * (1.959963985 / t3) ** 2, rel=1e-6)
    assert r["wilson_lo"] == pytest.approx(s.wilson(0.7, r["n_eff"])[0])
    assert r["clopper_pearson_hi"] == pytest.approx(s.clopper_pearson(0.7, r["n_eff"])[1])
    assert r["wald_t_lo"] == pytest.approx(0.7 - t3 * math.sqrt(var))
    assert not r["zero_variance"]


def test_effective_sample_size_is_truncated_at_the_cell_count():
    # Donor proportions closer together than binomial sampling would give: design effect < 1.
    y, m = np.array([50, 50, 50, 51] * 10), np.array([100] * 40)
    r = s.clustered_proportion(y, m)
    assert r["estimate"] * (1 - r["estimate"]) / r["variance"] > r["n_cells"]
    assert r["n_eff"] == r["n_eff_design"] == r["n_cells"]


@pytest.mark.parametrize("rule, expected", [("donors", 5), ("cells", 500)])
def test_zero_variance_rule_is_explicit(rule, expected):
    y = m = np.array([100] * 5)
    r = s.clustered_proportion(y, m, zero_variance=rule)
    assert r["zero_variance"] and r["estimate"] == 1.0
    assert r["n_eff"] == expected
    assert r["wilson_hi"] == 1.0
    assert r["wilson_lo"] == pytest.approx(expected / (expected + 1.959963985**2), rel=1e-6)
    assert r["wilson_lo"] < 1.0, "a perfect sample must not give a zero-width interval"


def test_donors_without_cells_of_the_class_do_not_add_degrees_of_freedom():
    y, m = np.array([9, 7, 8, 4]), np.array([10, 10, 10, 10])
    padded = s.clustered_proportion(np.r_[y, 0, 0, 0], np.r_[m, 0, 0, 0])
    plain = s.clustered_proportion(y, m)
    assert padded["df"] == pytest.approx(plain["df"]) == pytest.approx(3)
    assert padded["wilson_lo"] == pytest.approx(plain["wilson_lo"])


def test_equal_sized_donors_recover_the_textbook_correction():
    factor, df = s.donor_design(np.full(7, 250))
    assert factor == pytest.approx(7 / 6)
    assert df == pytest.approx(6)
    r = s.clustered_proportion(np.array([9, 7, 8, 4, 6]), np.full(5, 10))
    for end in ("lo", "hi"):
        assert r[f"wilson_{end}"] == pytest.approx(r[f"wilson_uncorrected_{end}"])


def test_unequal_donor_sizes_raise_the_variance_and_cut_the_degrees_of_freedom():
    # One donor holds half the cells: w = (1/2, 1/6, 1/6, 1/6).
    m = np.array([300, 100, 100, 100])
    factor, df = s.donor_design(m)
    w = m / m.sum()
    s2, s3 = (w**2).sum(), (w**3).sum()
    assert factor == pytest.approx(s2 / (s2 - 2 * s3 + s2**2))
    assert factor > 4 / 3 and df < 3
    r = s.clustered_proportion(np.array([270, 80, 95, 70]), m)
    assert r["n_eff"] < r["n_eff_uncorrected"] < r["n_eff_design"]
    assert r["wilson_hi"] - r["wilson_lo"] > r["wilson_uncorrected_hi"] - r["wilson_uncorrected_lo"]


@settings(deadline=None, max_examples=100)
@given(st.lists(st.integers(1, 5000), min_size=2, max_size=30))
def test_property_correction_never_falls_below_the_equal_size_case(sizes):
    k = len(sizes)
    factor, df = s.donor_design(np.array(sizes))
    assert factor >= k / (k - 1) - 1e-9
    assert 0 < df <= k - 1 + 1e-9


def test_donor_unit_interval_treats_each_donor_as_one_observation():
    y, m = np.array([900, 700, 850, 600, 950, 800]), np.array([1000] * 6)
    r = s.clustered_proportion(y, m)
    assert (r["donor_unit_lo"], r["donor_unit_hi"]) == pytest.approx(s.wilson(y.sum() / m.sum(), 6))
    assert r["donor_unit_lo"] < r["wilson_lo"] and r["donor_unit_hi"] > r["wilson_hi"]


def test_a_single_donor_gives_no_interval():
    r = s.clustered_proportion(np.array([8]), np.array([10]))
    assert r["estimate"] == pytest.approx(0.8)
    assert math.isnan(r["wilson_lo"]) and math.isnan(r["wilson_hi"])
    assert "donor" in r["note"]


def test_empty_class_is_missing_not_zero_or_one():
    r = s.clustered_proportion(np.array([0, 0]), np.array([0, 0]))
    assert math.isnan(r["estimate"])
    assert all(math.isnan(r[f"{k}_lo"]) for k in INTERVALS)


def test_jackknife_of_equal_sized_donors_is_the_t_interval_on_donor_proportions():
    y, m = np.array([9, 7, 8, 4, 6]), np.array([10] * 5)
    r = s.clustered_proportion(y, m)
    p = y / m
    half = 2.776445105 * p.std(ddof=1) / math.sqrt(5)
    assert r["jackknife_lo"] == pytest.approx(p.mean() - half)
    assert r["jackknife_hi"] == pytest.approx(min(1.0, p.mean() + half))


def test_jackknife_with_no_spread_gives_no_interval_rather_than_a_zero_width_one():
    counts = s.LevelCounts.from_partition(np.stack([np.diag([30.0, 20.0, 10.0])] * 5))
    out = {r["metric"]: r for r in s.summarise_level(counts, n_boot=0, seed=0)}
    assert out["macro_jaccard"]["estimate"] == 1.0
    assert math.isnan(out["macro_jaccard"]["primary_lo"]) and math.isnan(out["macro_jaccard"]["primary_hi"])
    assert out["agreement"]["primary_lo"] < 1.0 == out["agreement"]["primary_hi"]


def test_naive_interval_ignores_donors_and_is_much_narrower():
    rng = np.random.default_rng(0)
    m = np.full(15, 5000)
    y = rng.binomial(m, rng.beta(18, 2, size=15))
    r = s.clustered_proportion(y, m)
    assert (r["naive_hi"] - r["naive_lo"]) < 0.2 * (r["wilson_hi"] - r["wilson_lo"])


_donor = st.tuples(st.integers(0, 400), st.floats(0, 1))


@settings(deadline=None, max_examples=200)
@given(st.lists(_donor, min_size=1, max_size=12), st.sampled_from(["donors", "cells"]))
def test_property_every_bound_is_a_probability_and_ordered(donors, rule):
    m = np.array([d[0] for d in donors])
    y = np.array([int(round(d[0] * d[1])) for d in donors])
    r = s.clustered_proportion(y, m, zero_variance=rule)
    if m.sum() == 0:
        assert math.isnan(r["estimate"])
        return
    assert 0.0 <= r["estimate"] <= 1.0
    for k in INTERVALS:
        lo, hi = r[f"{k}_lo"], r[f"{k}_hi"]
        if math.isnan(lo):
            assert math.isnan(hi)
            continue
        assert 0.0 <= lo <= hi <= 1.0, k
    for k in ("wilson", "clopper_pearson", "donor_unit", "wilson_uncorrected", "wilson_design", "naive"):
        if not math.isnan(r[f"{k}_lo"]):
            assert r[f"{k}_lo"] - 1e-12 <= r["estimate"] <= r[f"{k}_hi"] + 1e-12, k
    if not math.isnan(r["wilson_lo"]):
        assert r["wilson_hi"] - r["wilson_lo"] > 0, "primary interval never has zero width"
        assert r["clopper_pearson_hi"] - r["clopper_pearson_lo"] > 0


@settings(deadline=None, max_examples=100)
@given(st.lists(_donor, min_size=2, max_size=10), st.randoms(use_true_random=False))
def test_property_result_does_not_depend_on_donor_order(donors, rnd):
    m = np.array([d[0] for d in donors])
    y = np.array([int(round(d[0] * d[1])) for d in donors])
    order = list(range(len(donors)))
    rnd.shuffle(order)
    a, b = s.clustered_proportion(y, m), s.clustered_proportion(y[order], m[order])
    for k in a:
        if isinstance(a[k], float):
            assert (math.isnan(a[k]) and math.isnan(b[k])) or a[k] == pytest.approx(b[k], abs=1e-9), k


@settings(deadline=None, max_examples=100)
@given(st.lists(st.integers(1, 300), min_size=2, max_size=10))
def test_property_identical_labellings_give_one(sizes):
    m = np.array(sizes)
    r = s.clustered_proportion(m, m)
    assert r["estimate"] == 1.0
    for k in ("wilson", "clopper_pearson", "naive"):
        assert r[f"{k}_hi"] == 1.0 and r[f"{k}_lo"] < 1.0


def test_degrees_of_freedom_adjustment_widens_the_interval():
    y, m = np.array([90, 70, 85, 60, 95, 80]), np.array([100] * 6)
    r = s.clustered_proportion(y, m)
    assert r["n_eff"] < r["n_eff_design"]
    assert r["wilson_hi"] - r["wilson_lo"] > r["wilson_design_hi"] - r["wilson_design_lo"]


def test_correction_for_unequal_donors_restores_coverage_the_plain_version_loses():
    rng = np.random.default_rng(21)
    truth, rho, reps = 0.9, 0.02, 500
    a, b = truth * (1 - rho) / rho, (1 - truth) * (1 - rho) / rho
    hits = {"wilson": 0, "wilson_uncorrected": 0}
    for _ in range(reps):
        m = rng.poisson(3000 * rng.lognormal(0.0, 0.8, size=15)) + 1
        r = s.clustered_proportion(rng.binomial(m, rng.beta(a, b, size=15)), m)
        for k in hits:
            hits[k] += r[f"{k}_lo"] <= truth <= r[f"{k}_hi"]
    assert hits["wilson"] / reps >= 0.925
    assert hits["wilson"] > hits["wilson_uncorrected"]


def test_kish_effective_size_uses_the_intracluster_correlation():
    # All-or-nothing donors: ICC is 1, so each donor is worth one observation.
    y, m = np.array([100, 0, 100, 100, 0, 100]), np.array([100] * 6)
    r = s.clustered_proportion(y, m)
    assert r["icc"] == pytest.approx(1.0, abs=0.02)
    assert r["n_eff_kish"] == pytest.approx(6 * 5 / 6, rel=0.05)


def test_bootstrap_is_reproducible_and_inside_the_unit_interval():
    y, m = np.array([90, 70, 85, 60, 95, 80]), np.array([100, 120, 80, 100, 90, 110])
    a = s.bootstrap_proportion(y, m, n_boot=500, rng=np.random.default_rng(3))
    b = s.bootstrap_proportion(y, m, n_boot=500, rng=np.random.default_rng(3))
    assert a == b
    assert 0 <= a[0] < y.sum() / m.sum() < a[1] <= 1


# --------------------------------------------------------------------------- partition metrics

_tables = st.lists(st.lists(st.integers(0, 30), min_size=4, max_size=4), min_size=4, max_size=4).map(
    lambda rows: np.array(rows, dtype=float))


@settings(deadline=None, max_examples=80)
@given(_tables)
def test_property_partition_metrics_match_scikit_learn(table):
    if table.sum() < 2:
        return
    a, b = _expand(table)
    got = s.partition_metrics(table)
    assert got["agreement"] == pytest.approx(float((a == b).mean()))
    assert got["pooled_jaccard"] == pytest.approx(got["agreement"] / (2 - got["agreement"]))
    if len(set(a)) > 1 or len(set(b)) > 1:
        assert got["ari"] == pytest.approx(adjusted_rand_score(a, b), abs=1e-9)
        assert got["ami"] == pytest.approx(adjusted_mutual_info_score(a, b), abs=1e-7)
    expected = cohen_kappa_score(a, b, labels=list(range(4)))
    if math.isnan(expected):
        assert math.isnan(got["kappa"])
    else:
        assert got["kappa"] == pytest.approx(expected, abs=1e-9)


def test_pooled_jaccard_is_the_ratio_of_summed_intersections_to_summed_unions():
    table = np.array([[50, 5, 0], [3, 30, 2], [0, 1, 9]], dtype=float)
    inter = np.diag(table)
    union = table.sum(0) + table.sum(1) - inter
    assert s.partition_metrics(table)["pooled_jaccard"] == pytest.approx(inter.sum() / union.sum())


def test_perfect_agreement_scores_one_everywhere():
    got = s.partition_metrics(np.diag([40.0, 25.0, 10.0]))
    for k in ("agreement", "pooled_jaccard", "kappa", "ari", "ami"):
        assert got[k] == pytest.approx(1.0), k


def test_single_class_has_no_chance_corrected_value():
    got = s.partition_metrics(np.array([[30.0]]))
    assert got["agreement"] == 1.0
    assert math.isnan(got["kappa"])


@settings(deadline=None, max_examples=50)
@given(_tables, st.permutations([0, 1, 2, 3]))
def test_property_metrics_survive_a_consistent_renaming(table, perm):
    if table.sum() < 2:
        return
    perm = list(perm)
    a, b = s.partition_metrics(table), s.partition_metrics(table[np.ix_(perm, perm)])
    for k in a:
        assert (math.isnan(a[k]) and math.isnan(b[k])) or a[k] == pytest.approx(b[k], abs=1e-9), k


# --------------------------------------------------------------------------- level summaries


def _level(rng, donors=8, classes=3, n=200, agree=0.9):
    """Donor x class counts and a donor x label x label partition table from one confusion model."""
    part = np.zeros((donors, classes, classes))
    for d in range(donors):
        a = rng.integers(0, classes, size=n)
        b = np.where(rng.random(n) < agree, a, (a + 1) % classes)
        np.add.at(part[d], (a, b), 1)
    return s.LevelCounts.from_partition(part)


def test_level_counts_from_a_partition_reproduce_the_set_definition():
    part = np.array([[[50, 5, 0], [3, 30, 2], [0, 1, 9]]], dtype=float)
    counts = s.LevelCounts.from_partition(part)
    inter = np.diag(part[0])
    assert np.array_equal(counts.inter[0], inter)
    assert np.array_equal(counts.union[0], part[0].sum(0) + part[0].sum(1) - inter)
    assert np.array_equal(counts.author_n[0], part[0].sum(1))
    assert np.array_equal(counts.partition, part)


def test_summary_metrics_have_all_three_intervals_and_stay_in_range():
    counts = _level(np.random.default_rng(1))
    out = s.summarise_level(counts, n_boot=200, seed=1)
    names = {r["metric"] for r in out}
    assert names == {"agreement", "pooled_jaccard", "macro_jaccard", "weighted_jaccard", "kappa", "ari", "ami"}
    for r in out:
        lo_bound = -1.0 if r["metric"] in ("kappa", "ari", "ami") else 0.0
        for k in ("primary", "bootstrap", "naive"):
            assert lo_bound <= r[f"{k}_lo"] <= r["estimate"] + 1e-9, (r["metric"], k)
            assert r["estimate"] - 1e-9 <= r[f"{k}_hi"] <= 1.0, (r["metric"], k)
        assert r["n_donors"] == 8


def test_pooled_jaccard_interval_is_the_transformed_agreement_interval():
    out = {r["metric"]: r for r in s.summarise_level(_level(np.random.default_rng(2)), n_boot=50, seed=2)}
    a, j = out["agreement"], out["pooled_jaccard"]
    assert j["primary_method"] == "wilson_effective_n_transformed"
    assert j["primary_lo"] == pytest.approx(a["primary_lo"] / (2 - a["primary_lo"]))
    assert j["primary_hi"] == pytest.approx(a["primary_hi"] / (2 - a["primary_hi"]))


def test_same_seed_gives_identical_summaries():
    counts = _level(np.random.default_rng(5))
    assert s.summarise_level(counts, n_boot=100, seed=9) == s.summarise_level(counts, n_boot=100, seed=9)


def test_donor_order_does_not_change_the_jackknife():
    counts = _level(np.random.default_rng(6))
    order = [3, 1, 7, 0, 2, 6, 5, 4]
    shuffled = counts.take(order)
    a = {r["metric"]: r for r in s.summarise_level(counts, n_boot=0, seed=0)}
    b = {r["metric"]: r for r in s.summarise_level(shuffled, n_boot=0, seed=0)}
    for k in a:
        assert a[k]["primary_lo"] == pytest.approx(b[k]["primary_lo"], abs=1e-9)
        assert a[k]["primary_hi"] == pytest.approx(b[k]["primary_hi"], abs=1e-9)


def test_macro_mean_skips_classes_that_are_empty_on_both_sides():
    # Two label pairs: agree on class 0, or the authors say class 0 and we say something
    # that is not a reported class. Class 1 has no cells on either side.
    counts = s.LevelCounts(pair_counts=np.array([[10.0, 10.0], [10.0, 0.0]]),
                           pair_inter=np.array([[1.0, 0.0], [0.0, 0.0]]),
                           pair_union=np.array([[1.0, 0.0], [1.0, 0.0]]),
                           pair_author=np.array([[1.0, 0.0], [1.0, 0.0]]),
                           pair_row=np.array([0, 0]), pair_col=np.array([0, 1]), n_labels=2)
    out = {r["metric"]: r for r in s.summarise_level(counts, n_boot=0, seed=0)}
    assert out["macro_jaccard"]["estimate"] == pytest.approx(20 / 30)


# --------------------------------------------------------------------------- verdicts and permutation


@pytest.mark.parametrize("lo, hi, expected", [
    (0.80, 0.95, "concordant"), (0.40, 0.70, "discordant"), (0.70, 0.90, "inconclusive"),
    (float("nan"), float("nan"), "inconclusive"),
])
def test_verdict_uses_the_interval_not_the_point_estimate(lo, hi, expected):
    assert s.verdict(lo, hi, threshold=0.75) == expected


def test_permutation_floor_is_far_below_real_agreement_and_reproducible():
    counts = _level(np.random.default_rng(7), agree=0.95)
    a = s.permutation_floor(counts.partition, n_perm=50, seed=4)
    b = s.permutation_floor(counts.partition, n_perm=50, seed=4)
    assert a == b
    assert a["agreement"]["observed"] > 0.9
    assert a["agreement"]["null_mean"] < 0.5
    assert a["agreement"]["p_value"] == pytest.approx(1 / 51)


# --------------------------------------------------------------------------- coverage


def test_primary_interval_covers_near_nominal_in_a_small_simulation():
    rng = np.random.default_rng(11)
    truth, rho, hits, reps = 0.8, 0.05, 0, 400
    a, b = truth * (1 - rho) / rho, (1 - truth) * (1 - rho) / rho
    for _ in range(reps):
        m = rng.integers(200, 2000, size=20)
        y = rng.binomial(m, rng.beta(a, b, size=20))
        r = s.clustered_proportion(y, m)
        hits += r["wilson_lo"] <= truth <= r["wilson_hi"]
    assert 0.90 <= hits / reps <= 0.99


# --------------------------------------------------------------------------- the simulation script


def test_coverage_simulation_split_over_jobs_merges_to_the_unsplit_result(tmp_path):
    spec = importlib.util.spec_from_file_location("coverage_simulation",
                                                  SKILL_DIR / "validation" / "coverage_simulation.py")
    sim = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sim)
    assert sim.main(["--output", str(tmp_path / "whole"), "--grid", "tiny", "--n-boot", "50"]) == 0
    parts = {"a": ["--part", "A"], "b8": ["--part", "B", "--donors", "8"],
             "b20": ["--part", "B", "--donors", "20", "--accuracy", "0.9"]}
    for name, extra in parts.items():
        assert sim.main(["--output", str(tmp_path / name), "--grid", "tiny", "--n-boot", "50", *extra]) == 0
        assert not (tmp_path / name / "coverage_report.md").exists(), "a partial run must not write a report"
    assert sim.main(["--output", str(tmp_path / "merged"), "--merge", *(str(tmp_path / n) for n in parts)]) == 0
    for name in ("coverage_per_class.tsv", "coverage_summary_metrics.tsv"):
        assert (tmp_path / "merged" / name).read_text() == (tmp_path / "whole" / name).read_text()
    report = (tmp_path / "merged" / "coverage_report.md").read_text()
    assert "Where the primary interval" in report and "0.925 to 0.975" in report
    with pytest.raises(SystemExit):
        sim.main(["--output", str(tmp_path / "bad"), "--merge", str(tmp_path / "a"), str(tmp_path / "b8")])
