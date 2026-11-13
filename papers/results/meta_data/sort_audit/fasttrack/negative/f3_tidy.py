"""Tidy extracts of F3's outputs for the report agent (selection and renaming only, no new statistics).

Usage: python f3_tidy.py --labels out/labels_v3 [--status out/status] --outdir out/tidy
Writes (one row per labelling x class, or per donor):
  neun_sorted_composition.tsv   GSE263468 NeuN-sorted: every labelling x denominator x stratum x class/category
  offtarget_share.tsv           off-target share (all off-target classes together) per labelling x denominator x
                                stratum, sorted and unsorted, with every interval, donor statements and the ratio
  ratio_by_class.tsv            within-donor sorted/unsorted ratio per labelling x class x denominator x stratum
  ratio_by_donor.tsv            per donor x labelling (denominator all, all chemistries): counts, shares, ratio
  detection_labels.tsv          detection rules 1, 2, 4 per labelling x class x denominator x stratum
  floor.tsv                     false-positive floor per labelling x class x denominator x stratum
  gse327289_composition.tsv     GSE327289 per labelling x denominator x class, both target sets
  status_counts.tsv             (if --status) per-cell statuses of spec 6.4 per labelling x class x status
  status_detection.tsv          (if --status) detection, status version
"""

from __future__ import annotations

import argparse
import os

import numpy as np
import pandas as pd

KEEP = ["n_events", "n_cells", "n_donors", "estimate", "kg_lo", "kg_hi", "wilson_lo", "wilson_hi", "kg_bm_lo",
        "kg_bm_hi", "n_eff_kg", "zero_donor_bound", "zero_cell_bound", "donors_with_events", "top_donor_share",
        "top2_donor_share", "suppressed", "donor_median", "donor_min", "donor_max", "loo_min", "loo_max",
        "donors_above_1pct", "donors_above_1pct_lo", "donors_above_1pct_hi", "donors_above_5pct",
        "donors_above_5pct_lo", "donors_above_5pct_hi", "interval_note"]
KIND = {"cus": "team curated", "fab": "team curated", "cla": "team curated", "cus_mmc": "team per-cell MapMyCells",
        "cus_ct_mtg": "team per-cell CellTypist", "cus_ct_pfc": "team per-cell CellTypist",
        "fab_ct_mtg": "team per-cell CellTypist", "fab_ct_pfc": "team per-cell CellTypist",
        "cla_ct_mtg": "team per-cell CellTypist", "cla_ct_pfc": "team per-cell CellTypist",
        "az": "ours blind (Azimuth)", "az_raw": "ours blind (Azimuth)", "az_c0.3": "ours blind (Azimuth)",
        "az_c0.7": "ours blind (Azimuth)", "f2_mmc": "ours blind (MapMyCells)", "author": "authors (comparator)"}


def kind(lab: str) -> str:
    if "+" in lab:
        return "team, QC-dropped nuclei filled by " + ("F2 MapMyCells" if lab.endswith("+f2") else "Azimuth")
    return KIND.get(lab, "")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--labels", required=True)
    ap.add_argument("--status", default=None)
    ap.add_argument("--outdir", required=True)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    R = lambda f: pd.read_csv(os.path.join(a.labels, f), sep="\t", keep_default_na=False, na_values=[""])  # noqa: E731
    comp = R("composition.tsv")
    comp["labelling_kind"] = comp["labelling"].map(kind)
    base = ["study", "fraction", "labelling", "labelling_kind", "denominator", "stratum", "category"]
    g = comp[comp.study == "GSE263468"]
    g[g.fraction == "neun_sorted"][base + KEEP].rename(columns={"category": "class_or_category"}).to_csv(
        os.path.join(a.outdir, "neun_sorted_composition.tsv"), sep="\t", index=False, float_format="%.6g")
    off = g[g.category == "off_target"][base[:-1] + KEEP]
    s = off[off.fraction == "neun_sorted"].drop(columns="fraction")
    u = off[off.fraction == "unsorted"][["labelling", "denominator", "stratum", "n_events", "n_cells", "estimate",
                                         "kg_lo", "kg_hi"]].add_prefix("unsorted_").rename(
        columns={"unsorted_labelling": "labelling", "unsorted_denominator": "denominator", "unsorted_stratum": "stratum"})
    rt = R("ratio.tsv")
    r0 = rt[(rt["class"] == "off_target")]
    rd = r0[r0.pairing == "donor"][["labelling", "denominator", "stratum", "n_donors", "n_corrected", "ratio", "ratio_lo",
                                    "ratio_hi", "loo_min", "loo_max", "pooled_ratio", "positive_control"]]
    rd = rd.rename(columns={c: f"ratio_{c}" if not c.startswith("ratio") and c not in ("labelling", "denominator", "stratum",
                                                                                         "positive_control") else c
                            for c in rd.columns})
    rp = r0[r0.pairing == "paired_units"][["labelling", "denominator", "stratum", "ratio", "ratio_lo", "ratio_hi",
                                           "positive_control", "n_units"]].rename(
        columns={"ratio": "paired_ratio", "ratio_lo": "paired_ratio_lo", "ratio_hi": "paired_ratio_hi",
                 "positive_control": "paired_positive_control", "n_units": "paired_n_units"})
    out = s.merge(u, on=["labelling", "denominator", "stratum"], how="left").merge(
        rd, on=["labelling", "denominator", "stratum"], how="left").merge(rp, on=["labelling", "denominator", "stratum"], how="left")
    out.to_csv(os.path.join(a.outdir, "offtarget_share.tsv"), sep="\t", index=False, float_format="%.6g")
    rt.assign(labelling_kind=rt.labelling.map(kind)).to_csv(os.path.join(a.outdir, "ratio_by_class.tsv"), sep="\t",
                                                            index=False, float_format="%.6g")
    dn = R("donor_offtarget.tsv")
    dn["share_sorted"] = dn.offtarget_sorted / dn.n_sorted.replace(0, np.nan)
    dn["share_unsorted"] = dn.offtarget_unsorted / dn.n_unsorted.replace(0, np.nan)
    both = (dn.n_sorted > 0) & (dn.n_unsorted > 0)
    zero = both & ((dn.offtarget_sorted == 0) | (dn.offtarget_unsorted == 0))
    dn["half_cell_added"] = zero
    xs = dn.offtarget_sorted + 0.5 * zero
    xu = dn.offtarget_unsorted + 0.5 * zero
    dn["ratio"] = np.where(both, (xs / dn.n_sorted) / (xu / dn.n_unsorted.replace(0, np.nan)), np.nan)
    dn.insert(1, "labelling_kind", dn.labelling.map(kind))
    dn.insert(0, "study", "GSE263468")
    dn.assign(denominator="all", stratum="all").to_csv(os.path.join(a.outdir, "ratio_by_donor.tsv"), sep="\t", index=False,
                                                       float_format="%.6g")
    det = R("detection.tsv")
    det.assign(labelling_kind=det.labelling.map(kind)).to_csv(os.path.join(a.outdir, "detection_labels.tsv"), sep="\t",
                                                              index=False, float_format="%.6g")
    fl = R("floor.tsv")
    fl.assign(labelling_kind=fl.labelling.map(kind)).to_csv(os.path.join(a.outdir, "floor.tsv"), sep="\t", index=False,
                                                            float_format="%.6g")
    g2 = comp[comp.study == "GSE327289"]
    g2[base + KEEP].rename(columns={"category": "class_or_category"}).to_csv(
        os.path.join(a.outdir, "gse327289_composition.tsv"), sep="\t", index=False, float_format="%.6g")
    if a.status and os.path.exists(os.path.join(a.status, "status_composition.tsv")):
        sc = pd.read_csv(os.path.join(a.status, "status_composition.tsv"), sep="\t", keep_default_na=False, na_values=[""])
        cols = ["study", "target_set", "reference", "quantiles", "labelling", "fraction", "denominator", "stratum", "class",
                "status", "n_events", "n_cells", "n_donors", "estimate", "kg_lo", "kg_hi", "wilson_lo", "wilson_hi",
                "kg_bm_lo", "kg_bm_hi", "zero_donor_bound", "top_donor_share", "suppressed", "donors_with_events"]
        sc = sc[cols].assign(labelling_kind=sc.labelling.map(kind))
        sc.to_csv(os.path.join(a.outdir, "status_counts.tsv"), sep="\t", index=False, float_format="%.6g")
        sd = pd.read_csv(os.path.join(a.status, "status_detection.tsv"), sep="\t", keep_default_na=False, na_values=[""])
        sd.assign(labelling_kind=sd.labelling.map(kind)).to_csv(os.path.join(a.outdir, "status_detection.tsv"), sep="\t",
                                                                index=False, float_format="%.6g")
    print("done:", sorted(os.listdir(a.outdir)))


if __name__ == "__main__":
    main()
