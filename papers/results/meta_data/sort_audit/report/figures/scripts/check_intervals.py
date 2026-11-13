"""Check that every interval a figure draws spans its point estimate, in the tables the figures read (data/).
Run after 00_collect_data.sh: uv run --no-project python report/figures/scripts/check_intervals.py"""
import csv
import math
from pathlib import Path

D = Path(__file__).resolve().parents[2] / "data"


def rd(f):
    return list(csv.DictReader(open(D / f), delimiter="\t"))


def fl(v):
    try:
        return float(v)
    except ValueError:
        return math.nan


def chk(name, rows, est, lo, hi):
    ok = [r for r in rows if all(math.isfinite(fl(r[c])) for c in (est, lo, hi))]
    bad = [r for r in ok if not fl(r[lo]) - 1e-9 <= fl(r[est]) <= fl(r[hi]) + 1e-9]
    print(f"{name}: {len(ok)} intervals, {len(bad)} not spanning their point")
    return not bad


res = []
pj = [r for r in rd("f4/per_class_jaccard_vs_authors.tsv") if r["subset"] == "all" and r["denominator"] == "both_labelled"
      and r["suppressed"] == "False" and r["in_shared_set"] == "True"]
res += [chk("fig3 Wilson", pj, "jaccard", "wilson_lo", "wilson_hi"), chk("fig3 jackknife", pj, "jaccard", "jk_lo", "jk_hi")]
o = [r for r in rd("f3/offtarget_share.tsv") if r["denominator"] == "all"]
res += [chk("fig4b KG", o, "estimate", "kg_lo", "kg_hi"), chk("fig4b Wilson", o, "estimate", "wilson_lo", "wilson_hi"),
        chk("fig4c ratio", o, "ratio", "ratio_lo", "ratio_hi")]
h = [r for r in rd("f5/headline_paired_subclass.tsv") if r["source"] in ("cus", "f2") and r["qc"] == "g300"]
res += [chk("fig5b/6b t (log2)", h, "log2_rc", "t_lo", "t_hi"), chk("fig5b jackknife (log2)", h, "log2_rc", "jk_lo", "jk_hi")]
res += [chk("fig5a t (log2)", rd("f5/positive_control_cus_g300.tsv"), "log2_rc_vs_neuron", "t_lo", "t_hi")]
k = rd("f5/known_answer_frontal_10x_subclass_vs_paired_10x.tsv")
res += [chk("fig5c pool", k, "dev_sorted", "dev_sorted_lo", "dev_sorted_hi"), chk("fig5c paired", k, "log2_rc", "t_lo", "t_hi")]
res += [chk("fig5d t", rd("f5/pathology_subclass_10x_cus_g300.tsv"), "log2_rc", "t_lo", "t_hi")]
res += [chk("fig6c t", rd("f6/rbfox3_sorted_vs_unsorted.tsv"), "paired_donor_mean_log2_ratio", "paired_t_lo", "paired_t_hi")]
v = [r for r in rd("f6/verdicts_by_subtype.tsv") if r["analysis"] == "main" and r["comparison"] == "within_paired_10x"]
res += [chk("fig7a jackknife", v, "rho_same", "ci_low", "ci_high")]
raise SystemExit(0 if all(res) else 1)
