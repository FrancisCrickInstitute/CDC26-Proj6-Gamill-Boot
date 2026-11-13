"""Tests for F3's statistics and pipeline. Run: python test_f3.py <synthetic dir with out/ and truth.json>."""

from __future__ import annotations

import json
import math
import os
import sys

import numpy as np
import pandas as pd
from scipy import stats

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f3_stats as st  # noqa: E402


def close(a, b, tol=1e-9):
    assert abs(a - b) <= tol * max(1.0, abs(b)), (a, b)


def test_korn_graubard_by_hand():
    y, m = [1, 0, 3, 0], [100, 200, 150, 50]
    r = st.clustered_proportion(y, m)
    p = 4 / 500
    resid = np.array([1, 0, 3, 0]) - p * np.array(m)
    var = (resid @ resid) / 500**2 * 4 / 3
    close(var, 3.2e-5)
    n_star = p * (1 - p) / var
    close(n_star, 248.0)
    n_df = n_star * (stats.t.ppf(0.975, 499) / stats.t.ppf(0.975, 3)) ** 2
    close(r["n_eff_kg"], n_df)
    x = p * n_df
    close(r["kg_lo"], stats.beta.ppf(0.025, x, n_df - x + 1))
    close(r["kg_hi"], stats.beta.ppf(0.975, x + 1, n_df - x))
    assert r["kg_lo"] < p < r["kg_hi"]
    assert r["wilson_lo"] < p < r["wilson_hi"]
    close(r["top_donor_share"], 0.75)
    assert r["suppressed"] is True  # 0.75 > 0.5
    close(r["loo_min"], 1 / 350)  # leave out donor 3
    close(r["loo_max"], 4 / 300)  # leave out donor 2 (200 cells, none positive)


def test_zero_observed():
    r = st.clustered_proportion([0] * 46, [100] * 46)
    close(r["zero_donor_bound"], 1 - 0.05 ** (1 / 46))
    assert abs(r["zero_donor_bound"] - 0.0630) < 1e-3
    assert math.isnan(r["kg_lo"]) and r["interval_note"].startswith("none observed")


def test_donor_thresholds():
    r = st.clustered_proportion([0, 2, 10, 1], [100, 100, 100, 100])
    assert r["donors_above_1pct"] == 2 and r["donors_above_5pct"] == 1
    lo, hi = st.exact_binomial(2, 4)
    close(r["donors_above_1pct_lo"], lo)


def test_log_ratio():
    r = st.log_ratio_t([0, 2], [100, 100], [10, 20], [100, 100])
    close(r["ratio"], math.sqrt((0.5 / 10.5) * 0.1))
    assert r["n_corrected"] == 1
    lr = np.log([0.5 / 10.5, 0.1])
    half = stats.t.ppf(0.975, 1) * lr.std(ddof=1) / math.sqrt(2)
    close(r["ratio_hi"], math.exp(lr.mean() + half))


def test_floor_quantile():
    v = np.arange(1, 41) / 1000
    close(st.floor_quantile(v), float(np.quantile(v, 0.95)))
    close(st.floor_quantile(v[:10]), 0.010)  # fewer than 20 donors: maximum


def test_auroc():
    close(st.auroc([3, 4], [1, 2]), 1.0)
    close(st.auroc([1, 2], [1, 2]), 0.5)


def test_pipeline(syn: str):
    out = os.path.join(syn, "out")
    truth = json.load(open(os.path.join(syn, "truth.json")))
    c = pd.read_csv(os.path.join(out, "composition.tsv"), sep="\t")
    cats = ["excitatory_neuron", "inhibitory_neuron", "astrocyte", "oligodendrocyte", "oligodendrocyte_precursor",
            "microglia", "other_myeloid", "lymphoid", "endothelial", "mural", "fibroblast", "ependymal", "neuron_unspecified",
            "outside_vocabulary", "unplaced", "empty_label", "not_in_object"]
    tot = c[c.category.isin(cats)].groupby(["study", "labelling", "denominator", "stratum", "fraction"]).n_events.sum()
    cells = c[c.category == "off_target"].set_index(["study", "labelling", "denominator", "stratum", "fraction"]).n_cells
    assert (tot == cells.loc[tot.index]).all(), "categories do not partition the cells"
    a = c[(c.study == "GSE263468") & (c.labelling == "author") & (c.denominator == "all") & (c.stratum == "all")
          & (c.fraction == "neun_sorted") & (c.category == "off_target")].iloc[0]
    assert a.kg_lo < truth["true_sorted_offtarget_share"] < a.kg_hi + 0.002, (a.kg_lo, a.kg_hi)
    r = pd.read_csv(os.path.join(out, "ratio.tsv"), sep="\t")
    pc = r[(r["class"] == "off_target") & (r.denominator == "all") & (r.stratum == "all") & (r.pairing == "donor")]
    assert (pc.positive_control == "passes").all()
    fin = c[(c.denominator == "final") & (c.category == "not_in_object")]
    assert (fin.n_events == 0).all(), "final denominator must contain no cell outside the object"
    d = pd.read_csv(os.path.join(out, "detection.tsv"), sep="\t")
    assert not d.call.str.contains("absent").any()
    print("pipeline checks passed")


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_") and name != "test_pipeline":
            fn()
            print(name, "ok")
    if len(sys.argv) > 1:
        test_pipeline(sys.argv[1])
