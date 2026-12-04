"""Status sensitivity analyses against the primary configuration (agent F3; selection and comparison only).

Usage: python f3_sensitivity.py --full out/a13/status_full --primary out/a13/status_primary --outdir tidy
Primary = reference internal_GSE263468 (GSE327289: pool), quantiles 5/95. Sensitivities (spec 6.4, 6.8):
the second reference (unsorted studies) and quantiles 1/99 and 10/90.
Writes:
  status_sensitivity.tsv            per study x target set x labelling x reference x quantiles x stratum (denominator
                                    all, sorted fraction, all classes): confirmed, hybrid, unsupported, unresolved share
                                    with KG for confirmed, and the difference from the primary configuration
  status_sensitivity_detection.tsv  per labelling x class x stratum: detection call and protocol-level claim under each
                                    configuration, and whether either differs from the primary
  status_full_vs_primary_check.tsv  the primary rows of the full run against the primary-only run (should be equal)
"""

from __future__ import annotations

import argparse
import os

import pandas as pd


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--full", required=True)
    ap.add_argument("--primary", required=True)
    ap.add_argument("--outdir", required=True)
    a = ap.parse_args()
    rd = lambda d, f: pd.read_csv(os.path.join(d, f), sep="\t", keep_default_na=False, na_values=[""])  # noqa: E731
    fc, fd = rd(a.full, "status_composition.tsv"), rd(a.full, "status_detection.tsv")
    pc = rd(a.primary, "status_composition.tsv")
    key = ["study", "target_set", "reference", "quantiles", "labelling", "fraction", "denominator", "stratum", "class",
           "status"]
    m = fc.merge(pc, on=key, suffixes=("_full", "_primary"))
    chk = m.assign(diff_n=m.n_events_full - m.n_events_primary)
    chk = chk.groupby(["study", "reference", "quantiles"]).agg(rows=("diff_n", "size"),
                                                                rows_differing=("diff_n", lambda s: int((s != 0).sum())))
    chk.reset_index().to_csv(os.path.join(a.outdir, "status_full_vs_primary_check.tsv"), sep="\t", index=False)
    print(chk.to_string())

    sel = fc[(fc["class"] == "all_classes") & (fc.denominator == "all") & fc.fraction.isin(["neun_sorted", "depletion_sorted"])
             & fc.stratum.isin(["all", "10x", "dropseq"])]
    wide = sel.pivot_table(index=["study", "target_set", "labelling", "reference", "quantiles", "stratum"], columns="status",
                           values="estimate").reset_index()
    kg = sel[sel.status == "confirmed"][["study", "target_set", "labelling", "reference", "quantiles", "stratum", "n_events",
                                         "kg_lo", "kg_hi"]].rename(columns={"n_events": "n_confirmed", "kg_lo": "confirmed_kg_lo",
                                                                            "kg_hi": "confirmed_kg_hi"})
    wide = wide.merge(kg, on=["study", "target_set", "labelling", "reference", "quantiles", "stratum"], how="left")
    prim_ref = {"GSE263468": "internal_GSE263468", "GSE327289": "pool_unsorted_studies"}
    prim = wide[(wide.quantiles == "q05_95") & (wide.reference == wide.study.map(prim_ref))]
    cols = [c for c in ["confirmed", "hybrid", "unsupported", "unresolved"] if c in wide.columns]
    wide = wide.merge(prim[["study", "target_set", "labelling", "stratum"] + cols].rename(
        columns={c: f"{c}_primary" for c in cols}), on=["study", "target_set", "labelling", "stratum"], how="left")
    for c in cols:
        wide[f"{c}_minus_primary"] = wide[c] - wide[f"{c}_primary"]
    wide["is_primary"] = (wide.quantiles == "q05_95") & (wide.reference == wide.study.map(prim_ref))
    wide.to_csv(os.path.join(a.outdir, "status_sensitivity.tsv"), sep="\t", index=False, float_format="%.6g")

    d = fd[(fd.denominator == "all") & fd.stratum.isin(["all", "10x", "dropseq"])].copy()
    d["detected"] = d.call.str.startswith("detected")
    d["config"] = d.reference.str.split("_").str[0] + "|" + d.quantiles
    base = d[(d.quantiles == "q05_95") & (d.reference == d.study.map(prim_ref))][
        ["study", "target_set", "labelling", "class", "stratum", "detected", "protocol_level_claim", "n_confirmed", "call"]]
    out = d.merge(base, on=["study", "target_set", "labelling", "class", "stratum"], suffixes=("", "_primary"), how="left")
    out["detected_changed"] = out.detected != out.detected_primary
    out["protocol_changed"] = out.protocol_level_claim != out.protocol_level_claim_primary
    out = out[["study", "target_set", "labelling", "class", "stratum", "reference", "quantiles", "n_calls", "n_confirmed",
               "n_confirmed_primary", "confirmed_share", "kg_lo", "kg_hi", "floor", "rule1", "rule3e", "rule4", "detected",
               "detected_primary", "detected_changed", "protocol_level_claim", "protocol_level_claim_primary",
               "protocol_changed", "call", "call_primary"]]
    out.to_csv(os.path.join(a.outdir, "status_sensitivity_detection.tsv"), sep="\t", index=False, float_format="%.6g")
    ch = out[(out.detected_changed | out.protocol_changed) & (out.n_calls >= 30)]
    print(f"detection rows {len(out)}; changed vs primary (classes with >= 30 calls): {len(ch)}")


if __name__ == "__main__":
    main()
