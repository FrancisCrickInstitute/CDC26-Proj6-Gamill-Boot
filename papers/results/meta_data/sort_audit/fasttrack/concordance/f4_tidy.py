#!/usr/bin/env python3
"""Tidy, plot-ready copies of F4's core tables (one row per study x labelling x class or metric).

Reads a run folder written by f4_cell_mapping.py, f4_trajectories.py and f4_concordance.py; computes
nothing new.

    python f4_tidy.py --run runs/real_r1 --out DIR
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

import pandas as pd

KIND = {"custom_curated": "team", "custom_mmc": "team", "fable": "team", "clawbio": "team",
        "mapped": "best_available", "azimuth": "ours", "f2_mmc": "ours"}
ORDER = ["custom_curated", "custom_mmc", "fable", "clawbio", "mapped", "azimuth", "f2_mmc"]
LABEL = {"custom_curated": "custom curated", "custom_mmc": "custom MapMyCells (per cell)",
         "fable": "fable5.1 curated", "clawbio": "clawbio curated",
         "mapped": "best available (teams first, ours for the rest)",
         "azimuth": "Azimuth (ours, no metadata)", "f2_mmc": "F2 MapMyCells (ours, no metadata)"}


def vs_authors(frame: pd.DataFrame) -> pd.DataFrame:
    f = frame[frame["source_a"] == "authors"].drop(columns="source_a").rename(columns={"source_b": "labelling"})
    f.insert(f.columns.get_loc("labelling") + 1, "labelling_kind", f["labelling"].map(KIND))
    f.insert(f.columns.get_loc("labelling") + 2, "labelling_name", f["labelling"].map(LABEL))
    f["_o"] = f["labelling"].map({k: i for i, k in enumerate(ORDER)})
    return f


def write(f: pd.DataFrame, path: Path, sort: list[str]) -> None:
    f = f.sort_values(sort).drop(columns=[c for c in f.columns if c.startswith("_")])
    f.to_csv(path, sep="\t", index=False, float_format="%.6g", na_rep="NA")
    print(f"{path.name}: {len(f):,} rows")


def main(argv=None) -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--run", required=True)
    p.add_argument("--out", required=True)
    a = p.parse_args(argv)
    run, out = Path(a.run), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    # (1) mapping summary from the README's source: count relations from the trajectories (class level)
    fwd = pd.read_csv(run / "trajectories" / "trajectories_authors_to_source.tsv.gz", sep="\t",
                      dtype={"author_label": str, "value": str}, keep_default_na=False)
    rel = fwd[fwd["source_level"] == "relation"].copy()
    rel["relation"] = rel["value"].str.replace(r" \(.*\)$", "", regex=True)
    rel["reason"] = rel["value"].str.extract(r"\((.*)\)$")[0].fillna("")
    summ = rel.groupby(["study", "source", "relation", "reason"], as_index=False)["n_cells"].sum()
    # missing reasons sit in the class level as "[missing: reason]"
    cls = fwd[(fwd["source_level"] == "class") & fwd["value"].str.startswith("[missing:")]
    miss = cls.groupby(["study", "source", "value"], as_index=False)["n_cells"].sum()
    miss["reason"] = miss["value"].str.extract(r"\[missing: (.*)\]")[0]
    summ = summ[summ["relation"] != "missing"]
    summ = pd.concat([summ, miss.assign(relation="missing").drop(columns="value")], ignore_index=True)
    summ["n_study_cells"] = summ.groupby(["study", "source"])["n_cells"].transform("sum")
    summ["share"] = summ["n_cells"] / summ["n_study_cells"]
    summ = summ.rename(columns={"source": "labelling"})
    summ.insert(2, "labelling_kind", summ["labelling"].map(KIND))
    summ["_o"] = summ["labelling"].map({k: i for i, k in enumerate(ORDER)})
    write(summ, out / "cell_mapping_summary.tsv", ["study", "_o", "relation", "reason"])

    # (1b) per-label transitions: author label x each labelling, counts and shares (tidy, long)
    t = fwd.rename(columns={"source": "labelling", "value": "labelling_value"})
    t.insert(4, "labelling_kind", t["labelling"].map(KIND))
    t["_o"] = t["labelling"].map({k: i for i, k in enumerate(ORDER)})
    write(t, out / "transitions_author_label.tsv",
          ["study", "author_class", "author_label", "_o", "source_level", "n_cells"])
    rev = pd.read_csv(run / "trajectories" / "trajectories_source_to_authors.tsv.gz", sep="\t",
                      dtype={"source_value": str, "author_value": str}, keep_default_na=False)
    rev = rev.rename(columns={"source": "labelling", "source_value": "labelling_value"})
    rev.insert(2, "labelling_kind", rev["labelling"].map(KIND))
    rev["_o"] = rev["labelling"].map({k: i for i, k in enumerate(ORDER)})
    write(rev, out / "transitions_labelling_to_author.tsv",
          ["study", "_o", "source_level", "labelling_value", "author_level", "n_cells"])

    # (2) per-class Jaccard against the authors, both intervals
    pc = vs_authors(pd.read_csv(run / "per_class_jaccard.tsv", sep="\t"))
    keep = ["study", "subset", "labelling", "labelling_kind", "labelling_name", "denominator", "class",
            "in_shared_set", "n_a", "n_b", "n_intersection", "n_union", "n_donors", "df", "jaccard",
            "wilson_lo", "wilson_hi", "jk_estimate", "jk_lo", "jk_hi", "jk_dm1_lo", "jk_dm1_hi",
            "clopper_pearson_lo", "clopper_pearson_hi", "donor_unit_lo", "donor_unit_hi", "loo_min", "loo_max",
            "n_eff", "zero_variance", "suppressed", "verdict", "verdict_jackknife", "verdict_085", "note", "_o"]
    pc = pc[[c for c in keep if c in pc.columns]].rename(columns={"n_a": "n_authors", "n_b": "n_labelling"})
    write(pc, out / "per_class_jaccard_vs_authors.tsv", ["study", "subset", "denominator", "_o", "class"])

    # (3) summary measures against the authors
    sm = vs_authors(pd.read_csv(run / "summary_metrics.tsv", sep="\t"))
    keep = ["study", "subset", "labelling", "labelling_kind", "labelling_name", "denominator", "metric", "estimate",
            "jk_estimate", "jk_lo", "jk_hi", "jk_dm1_lo", "jk_dm1_hi", "wilson_lo", "wilson_hi", "wilson_method",
            "loo_min", "loo_max", "n_cells", "n_donors", "df", "n_classes_shared", "n_classes_in_means",
            "classes_in_means", "note", "_o"]
    sm = sm[[c for c in keep if c in sm.columns]]
    write(sm, out / "summary_metrics_vs_authors.tsv", ["study", "subset", "denominator", "metric", "_o"])
    # every other pair (teams against each other, ours against the teams)
    allsm = pd.read_csv(run / "summary_metrics.tsv", sep="\t")
    other = allsm[allsm["source_a"] != "authors"]
    write(other, out / "summary_metrics_between_labellings.tsv",
          ["study", "subset", "denominator", "metric", "source_a", "source_b"])
    cr = pd.read_csv(run / "contrasts_vs_authors.tsv", sep="\t")
    write(cr, out / "contrasts_vs_authors.tsv", ["study", "subset", "denominator", "metric", "source_x", "source_y"])
    acc = vs_authors(pd.read_csv(run / "cell_accounting.tsv", sep="\t"))
    write(acc, out / "cell_accounting_vs_authors.tsv", ["study", "subset", "_o", "status"])
    sens = pd.read_csv(run / "sensitivity_az_unplaced_kept" / "summary_metrics.tsv", sep="\t")
    sens = sens[(sens["source_a"] == "authors") & (sens["source_b"] == "azimuth")]
    write(sens, out / "sensitivity_azimuth_unplaced_kept_summary.tsv", ["study", "subset", "denominator", "metric"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
