"""Markdown tables for REPORT.md from F3's output tables (no computation beyond selecting and formatting).

Usage: python f3_tables.py --outdir out [--status-dir out_status] [--sim out/sim/interval_coverage.tsv] > tables.md
"""

from __future__ import annotations

import argparse
import os

import numpy as np
import pandas as pd

ORDER = ["cus", "cus_mmc", "fab", "cla", "cus_ct_mtg", "cus_ct_pfc", "fab_ct_mtg", "fab_ct_pfc", "cla_ct_mtg",
         "cla_ct_pfc", "cus+f2", "cus_mmc+f2", "fab+f2", "cla+f2", "cus+az", "cus_mmc+az",
         "fab+az", "cla+az", "az", "f2_mmc", "az_raw", "az_c0.3", "az_c0.7", "author"]
NAMES = {"az": "Azimuth (ours, blind, conf ≥ 0.5)", "az_raw": "Azimuth (ours, raw calls)", "az_c0.3": "Azimuth conf ≥ 0.3",
         "az_c0.7": "Azimuth conf ≥ 0.7", "cus_mmc": "Custom team, MapMyCells per cell",
         "f2_mmc": "F2 MapMyCells per cell (blind)", "cus": "Custom team, curated", "fab": "fable5.1, curated",
         "cla": "clawbio, curated", "author": "Authors (comparator)",
         "cus+f2": "Custom curated, QC-dropped filled by F2", "cus_mmc+f2": "Custom MapMyCells, QC-dropped filled by F2",
         "fab+f2": "fable5.1, QC-dropped filled by F2", "cla+f2": "clawbio, QC-dropped filled by F2",
         "cus+az": "Custom curated + Azimuth fill", "cus_mmc+az": "Custom MapMyCells + Azimuth fill",
         "fab+az": "fable5.1 + Azimuth fill", "cla+az": "clawbio + Azimuth fill",
         **{f"{t}_ct_{m}": f"{n}, CellTypist {M} per cell" for t, n in (("cus", "Custom team"), ("fab", "fable5.1"),
            ("cla", "clawbio")) for m, M in (("mtg", "MTG"), ("pfc", "PFC"))}}
SHORT = {"excitatory_neuron": "exc", "inhibitory_neuron": "inh", "astrocyte": "astro", "oligodendrocyte": "oligo",
         "oligodendrocyte_precursor": "OPC", "microglia": "micro", "other_myeloid": "oth.myel",
         "lymphoid": "lymph", "endothelial": "endo", "mural": "mural", "fibroblast": "fibro", "ependymal": "epend"}


def pct(x, d=2):
    return "" if x is None or (isinstance(x, float) and np.isnan(x)) else f"{100 * x:.{d}f}"


def md(df: pd.DataFrame) -> str:
    cols = list(df.columns)
    out = ["| " + " | ".join(map(str, cols)) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        out.append("| " + " | ".join("" if (isinstance(v, float) and np.isnan(v)) else str(v) for v in r) + " |")
    return "\n".join(out)


def ci(r, lo="kg_lo", hi="kg_hi", d=2):
    if r.get("n_events", 1) == 0 and not np.isnan(r.get("zero_donor_bound", np.nan)):
        return f"0 (donor bound ≤ {pct(r['zero_donor_bound'], 1)})"
    s = f"{pct(r['estimate'], d)} ({pct(r[lo], d)}–{pct(r[hi], d)})"
    if r.get("suppressed") in (True, "True"):
        s += " †"
    elif r.get("top_donor_share", 0) == r.get("top_donor_share", 0) and r.get("top_donor_share", 0) > 0.25:
        s += " ‡"
    return s


def sort_lab(df, col="labelling"):
    return df.assign(_o=df[col].map({k: i for i, k in enumerate(ORDER)})).sort_values("_o").drop(columns="_o")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--status-dir", default=None)
    ap.add_argument("--sim", default=None)
    a = ap.parse_args()
    R = lambda f: pd.read_csv(os.path.join(a.outdir, f), sep="\t")  # noqa: E731
    comp, ratio, det, floor = R("composition.tsv"), R("ratio.tsv"), R("detection.tsv"), R("floor.tsv")
    agree, cons, cov = R("agreement.tsv"), R("consensus.tsv"), R("coverage.tsv")
    depth = R("depth.tsv") if os.path.getsize(os.path.join(a.outdir, "depth.tsv")) > 2 else pd.DataFrame()
    g = comp[comp.study == "GSE263468"]
    S = g[(g.fraction == "neun_sorted")]
    U = g[(g.fraction == "unsorted")]

    print("## T1. Headline: off-target share of the NeuN-sorted nuclei, denominator all deposited, all chemistries\n")
    rows = []
    for lab in [x for x in ORDER if x in set(S.labelling)]:
        r = S[(S.labelling == lab) & (S.denominator == "all") & (S.stratum == "all") & (S.category == "off_target")].iloc[0]
        nv = S[(S.labelling == lab) & (S.denominator == "all") & (S.stratum == "all")].set_index("category")
        rr = ratio[(ratio.labelling == lab) & (ratio.denominator == "all") & (ratio.stratum == "all")
                   & (ratio["class"] == "off_target") & (ratio.pairing == "donor")].iloc[0]
        dd = det[(det.study == "GSE263468") & (det.labelling == lab) & (det.denominator == "all") & (det.stratum == "all")]
        detected = ", ".join(f"{SHORT[c]}{'' if q.startswith('detected, quantified') else '*'}"
                             for c, q in zip(dd["class"], dd["call"]) if q.startswith("detected"))
        rows.append({"Labelling": NAMES[lab], "Off-target n / N": f"{int(r.n_events):,} / {int(r.n_cells):,}",
                     "Off-target %, KG 95%": ci(r), "Wilson": f"{pct(r.wilson_lo)}–{pct(r.wilson_hi)}",
                     "Top donor share": pct(r.top_donor_share, 0), "LOO range %": f"{pct(r.loo_min)}–{pct(r.loo_max)}",
                     "Neuron, type unknown (on-target by rule) n": int(nv.loc["neuron_unspecified", "n_events"])
                     if "neuron_unspecified" in nv.index else 0,
                     "Not placed %": pct(nv.loc["not_placed", "estimate"]),
                     "Not in object %": pct(nv.loc["not_in_object", "estimate"]),
                     "Sorted/unsorted ratio (95% t)": f"{rr.ratio:.3f} ({rr.ratio_lo:.3f}–{rr.ratio_hi:.3f}), D={int(rr.n_donors)}",
                     "Tenfold control": rr.positive_control, "Detected (rules 1, 2, 4)": detected or "none"})
    print(md(pd.DataFrame(rows)))
    print("\n† pooled interval suppressed (top donor > 50% of off-target cells). ‡ top donor holds 25–50%: the interval may under-cover (simulation, THRESHOLDS 13). * detected, not quantified (30–49 cells).\n")

    print("## T1b. Where the teams agree: NeuN-sorted nuclei called the same off-target class (share of all sorted "
          "nuclei, KG 95%)\n")
    tsets = ["curated_all3", "curated_ge2", "teams4_all_that_labelled", "blind_az_and_f2_mmc", "blind_az_and_cus_mmc"]
    c = cons[(cons.stratum == "all") & cons.set.isin(tsets)]
    rows = []
    for k in ["off_target"] + [x for x in SHORT if x not in ("excitatory_neuron", "inhibitory_neuron")]:
        row = {"Class": SHORT.get(k, "any off-target")}
        for s_ in tsets:
            y = c[(c["class"] == k) & (c.set == s_)]
            if not y.empty:
                r = y.iloc[0]
                row[s_] = f"{int(r.n_events)}: {ci(r, d=3)}; {int(r.k_donors)}/{int(r.D_donors)} donors"
        rows.append(row)
    print(md(pd.DataFrame(rows)))
    if os.path.exists(os.path.join(a.outdir, "dropped.tsv")):
        dr = R("dropped.tsv")
        print("\n## T1c. NeuN-sorted nuclei each team's QC dropped, labelled by the blind labellings "
              "(stratum all; off-target %, KG 95%)\n")
        rows = []
        for (t, b), y in dr[dr.stratum == "all"].groupby(["team", "labelled_by"], sort=False):
            y = y.set_index(["side", "category"])
            rows.append({"Team": t, "Labelled by": b,
                         "Dropped n (% of sorted)": f"{int(y.loc[('dropped', 'off_target'), 'n_cells']):,} "
                                                     f"({pct(y.loc[('dropped', 'off_target'), 'share_of_sorted'], 1)})",
                         "Off-target among dropped": ci(y.loc[("dropped", "off_target")]),
                         "Off-target among kept": ci(y.loc[("kept", "off_target")]),
                         "Not placed among dropped %": pct(y.loc[("dropped", "not_placed"), "estimate"], 1),
                         "Dropped: astro/oligo/OPC/micro %": "/".join(
                             pct(y.loc[("dropped", c_), "estimate"], 2) for c_ in
                             ("astrocyte", "oligodendrocyte", "oligodendrocyte_precursor", "microglia"))})
        print(md(pd.DataFrame(rows)))

    print("## T2. By chemistry and denominator: off-target % (KG 95%)\n")
    rows = []
    for lab in [x for x in ORDER if x in set(S.labelling)]:
        for den in ("all", "final", "qc"):
            x = S[(S.labelling == lab) & (S.denominator == den) & (S.category == "off_target")]
            if x.empty:
                continue
            row = {"Labelling": lab, "Denominator": den}
            chem_strata = sorted(s for s in set(x.stratum) if s.startswith("chem:"))
            for s in ["all", "10x", "dropseq"] + chem_strata:
                y = x[x.stratum == s]
                if not y.empty:
                    r = y.iloc[0]
                    row[s.replace("chem:", "")] = f"{ci(r)} [{int(r.n_events)}/{int(r.n_cells)}, D={int(r.n_donors)}]"
            rows.append(row)
    print(md(pd.DataFrame(rows)))

    print("\n## T3. Per class, NeuN-sorted, denominator all, all chemistries: n and % (KG 95%)\n")
    cls = [c for c in SHORT if c not in ("excitatory_neuron", "inhibitory_neuron")] + ["outside_vocabulary", "unplaced",
                                                                                      "empty_label", "not_in_object"]
    rows = []
    for lab in [x for x in ORDER if x in set(S.labelling)]:
        x = S[(S.labelling == lab) & (S.denominator == "all") & (S.stratum == "all")].set_index("category")
        row = {"Labelling": lab}
        for c in cls:
            r = x.loc[c]
            if r.n_events > 0 or c in SHORT:
                row[SHORT.get(c, c)] = f"{int(r.n_events)}: {ci(r, d=3)}"
        rows.append(row)
    print(md(pd.DataFrame(rows)))

    print("\n## T4. Unsorted fraction (same donors), off-target % by labelling, denominator all\n")
    rows = []
    for lab in [x for x in ORDER if x in set(U.labelling)]:
        x = U[(U.labelling == lab) & (U.denominator == "all") & (U.category == "off_target")].set_index("stratum")
        rows.append({"Labelling": lab, **{s: ci(x.loc[s]) for s in ("all", "10x", "dropseq") if s in x.index}})
    print(md(pd.DataFrame(rows)))

    print("\n## T5. Within-donor ratio sorted/unsorted, by class (classes with ≥ 30 sorted cells), denominator all\n")
    rr = ratio[(ratio.denominator == "all") & (ratio.pairing == "donor") & ratio.ratio.notna()]
    rows = []
    for _, r in sort_lab(rr).iterrows():
        rows.append({"Labelling": r.labelling, "Stratum": r.stratum, "Class": SHORT.get(r["class"], r["class"]),
                     "Sorted n": int(r.n_sorted_offtarget), "D": int(r.n_donors), "0.5 added": int(r.n_corrected),
                     "Ratio (95% t)": f"{r.ratio:.3f} ({r.ratio_lo:.3f}–{r.ratio_hi:.3f})",
                     "LOO": f"{r.loo_min:.3f}–{r.loo_max:.3f}", "Pooled ratio": f"{r.pooled_ratio:.3f}",
                     "Verdict": r.positive_control if isinstance(r.positive_control, str) else ""})
    print(md(pd.DataFrame(rows)))
    pu = ratio[(ratio.pairing == "paired_units") & (ratio.denominator == "all") & (ratio.stratum == "all")]
    print("\nPaired units only (donor × region × chemistry with both fractions):\n")
    print(md(pd.DataFrame([{"Labelling": r.labelling, "Units": int(r.n_units), "D": int(r.n_donors),
                            "Ratio (95% t)": f"{r.ratio:.3f} ({r.ratio_lo:.3f}–{r.ratio_hi:.3f})",
                            "Verdict": r.positive_control} for _, r in sort_lab(pu).iterrows()])))

    print("\n## T6. False-positive floor (95th percentile across donors of the share of the authors' unsorted neurons "
          "called each class), denominator all, against the sorted share\n")
    f = floor[(floor.denominator == "all") & (floor.donor_set == "all_donors")]
    rows = []
    for lab in [x for x in ORDER if x in set(f.labelling)]:
        for s in ("all", "10x", "dropseq"):
            x = f[(f.labelling == lab) & (f.stratum == s)].set_index("class")
            if x.empty:
                continue
            sx = S[(S.labelling == lab) & (S.denominator == "all") & (S.stratum == s)].set_index("category")
            row = {"Labelling": lab, "Stratum": s, "D": int(x.loc["off_target", "n_donors"])}
            for c in ["off_target", "astrocyte", "oligodendrocyte", "oligodendrocyte_precursor", "microglia",
                      "endothelial", "mural", "fibroblast", "other_myeloid", "lymphoid", "ependymal"]:
                fl = x.loc[c, "floor"]
                sv = sx.loc[c if c != "off_target" else "off_target", "estimate"]
                mark = ">" if sv > fl else "≤"
                row[SHORT.get(c, c)] = f"{pct(sv, 3)} {mark} {pct(fl, 3)}"
            rows.append(row)
    print(md(pd.DataFrame(rows)))
    f2 = floor[(floor.denominator == "all") & (floor.donor_set == "donors_ge200") & (floor.stratum == "all") & (floor["class"] == "off_target")]
    print("\nSensitivity, donors with ≥ 200 author-labelled unsorted neurons, all off-target classes: " +
          "; ".join(f"{r.labelling} {pct(r.floor, 3)}% (D={int(r.n_donors)})" for _, r in sort_lab(f2).iterrows()))

    print("\n## T7. Detection calls (label version), denominator all, by stratum\n")
    d = det[(det.study == "GSE263468") & (det.denominator == "all") & (det.n_called > 0)]
    rows = []
    for _, r in sort_lab(d).iterrows():
        rows.append({"Labelling": r.labelling, "Stratum": r.stratum, "Class": SHORT[r["class"]], "n": int(r.n_called),
                     "% (KG)": ci(pd.Series({"estimate": r.estimate, "kg_lo": r.kg_lo, "kg_hi": r.kg_hi,
                                              "suppressed": r.suppressed, "n_events": r.n_called,
                                              "zero_donor_bound": r.zero_donor_bound}), d=3),
                     "Floor %": pct(r.floor, 3), "R1": "✓" if r.rule1_above_floor else "✗",
                     "R2": "≥50" if r.rule2_ge50 else ("≥30" if r.rule2_ge30 else "✗"),
                     "R4 agreeing": r.rule4_agreeing if isinstance(r.rule4_agreeing, str) else "",
                     "Donors": f"{int(r.k_donors)}/{int(r.D_donors)}", "Top donor %": pct(r.top_donor_share, 0),
                     "Protocol": "✓" if r.protocol_level_claim else "", "Call": r.call})
    print(md(pd.DataFrame(rows)))

    print("\n## T8. Agreement on the off-target cells of the NeuN-sorted fraction (stratum all)\n")
    ag = agree[(agree.study == "GSE263468") & (agree.stratum == "all")]
    rows = []
    for _, r in ag.iterrows():
        rows.append({"A": r.A, "B": r.B, "A off-target": int(r.n_A_offtarget), "not in B": int(r.n_not_labelled_by_B),
                     "B also off-target % (KG)": f"{pct(r.B_offtarget_share, 1)} ({pct(r.B_offtarget_kg_lo, 1)}–{pct(r.B_offtarget_kg_hi, 1)})",
                     "B same class % (KG)": f"{pct(r.B_sameclass_share, 1)} ({pct(r.B_sameclass_kg_lo, 1)}–{pct(r.B_sameclass_kg_hi, 1)})",
                     "Jaccard of off-target sets % (KG)": f"{pct(r.jaccard_offtarget, 1)} ({pct(r.jaccard_kg_lo, 1)}–{pct(r.jaccard_kg_hi, 1)})"})
    print(md(pd.DataFrame(rows)))

    print("\n## T9. Consensus candidates (NeuN-sorted, share of all sorted nuclei)\n")
    c = cons[(cons.stratum.isin(["all", "10x", "dropseq"])) & (cons.n_events > 0)]
    rows = []
    for _, r in c.iterrows():
        rows.append({"Stratum": r.stratum, "Class": SHORT.get(r["class"], r["class"]), "Set": r.set, "n": int(r.n_events),
                     "% (KG)": ci(r, d=3), "Donors": f"{int(r.k_donors)}/{int(r.D_donors)}",
                     "Top donor %": pct(r.top_donor_share, 0)})
    print(md(pd.DataFrame(rows)))

    if not depth.empty:
        print("\n## T10. What the off-target cells look like (log2 of n_counts relative to the neurons of the same "
              "library; median [IQR])\n")
        dp = depth[(depth.stratum == "all") & (depth.n >= 10)]
        rows = []
        for _, r in sort_lab(dp).iterrows():
            rows.append({"Labelling": r.labelling, "Fraction": r.fraction, "Group": SHORT.get(r.group, r.group),
                         "n": int(r.n), "median counts": f"{r.median_n_counts:.0f}", "median genes": f"{r.median_n_genes:.0f}",
                         "median % mito": f"{r.median_pct_mito:.2f}" if r.median_pct_mito == r.median_pct_mito else "",
                         "rel. counts": f"{r.rel_counts_median:.2f} [{r.rel_counts_q25:.2f}, {r.rel_counts_q75:.2f}]",
                         "rel. genes": f"{r.rel_genes_median:.2f} [{r.rel_genes_q25:.2f}, {r.rel_genes_q75:.2f}]"})
        print(md(pd.DataFrame(rows)))

    print("\n## T11. GSE327289: share outside the target set, by labelling\n")
    g2 = comp[comp.study == "GSE327289"]
    rows = []
    for lab in [x for x in ORDER if x in set(g2.labelling)]:
        for den in ("all", "final", "qc"):
            x = g2[(g2.labelling == lab) & (g2.denominator == den) & (g2.stratum == "all")].set_index("category")
            if x.empty:
                continue
            row = {"Labelling": lab, "Denominator": den, "N": f"{int(x.loc['off_target', 'n_cells']):,}",
                   "D": int(x.loc["off_target", "n_donors"]),
                   "Outside target %, KG (microglia off)": ci(x.loc["off_target"]),
                   "Outside target %, KG (microglia on)": ci(x.loc["off_target_secondary"]),
                   "Not placed %": pct(x.loc["not_placed", "estimate"]),
                   "Not in object %": pct(x.loc["not_in_object", "estimate"])}
            for c in ["endothelial", "mural", "fibroblast", "other_myeloid", "lymphoid", "microglia", "astrocyte",
                      "oligodendrocyte", "oligodendrocyte_precursor", "excitatory_neuron", "inhibitory_neuron", "ependymal"]:
                row[SHORT[c]] = pct(x.loc[c, "estimate"], 2)
            rows.append(row)
    print(md(pd.DataFrame(rows)))

    print("\n## T12. Coverage of each labelling (cells per category), by study and fraction\n")
    cv = cov[cov.study.isin(["GSE263468", "GSE327289"])]
    print(md(cv[["study", "fraction", "labelling", "n_cells", "not_in_object", "outside_vocabulary", "unplaced",
                 "empty_label"]]))

    if a.status_dir and os.path.exists(os.path.join(a.status_dir, "status_composition.tsv")):
        sc = pd.read_csv(os.path.join(a.status_dir, "status_composition.tsv"), sep="\t")
        sd = pd.read_csv(os.path.join(a.status_dir, "status_detection.tsv"), sep="\t")
        print("\n## T13. Per-cell statuses (spec 6.4), NeuN-sorted, denominator all, all chemistries, quantiles 5/95\n")
        x = sc[(sc.study == "GSE263468") & (sc.fraction == "neun_sorted") & (sc.denominator == "all")
               & (sc.stratum == "all") & (sc["class"] == "all_classes")]
        rows = []
        for (ref, q, lab), y in x.groupby(["reference", "quantiles", "labelling"]):
            y = y.set_index("status")
            rows.append({"Reference": ref, "Quantiles": q, "Labelling": lab,
                         "On-target %": pct(y.loc["on_target", "estimate"]),
                         "Confirmed % (KG)": ci(y.loc["confirmed"], d=3),
                         "Hybrid %": pct(y.loc["hybrid", "estimate"], 3),
                         "Unsupported %": pct(y.loc["unsupported", "estimate"], 3),
                         "Unresolved %": pct(y.loc["unresolved", "estimate"], 3),
                         "Unlabelled %": pct(y.loc["unlabelled", "estimate"], 2),
                         "Purity bounds % (lower–upper)": f"{pct(y.loc['lower_bound_confirmed', 'estimate'], 3)}–"
                                                         f"{pct(y.loc['upper_bound_conf_hyb_unres', 'estimate'], 3)}"})
        print(md(sort_lab(pd.DataFrame(rows), "Labelling")))
        print("\n## T14. Detection calls, status version (rules 1, 2, 3e, 4), NeuN-sorted, denominator all\n")
        z = sd[(sd.study == "GSE263468") & (sd.denominator == "all") & (sd.n_calls > 0)
               & (sd.stratum.isin(["all", "10x", "dropseq"]))]
        rows = []
        for _, r in z.iterrows():
            rows.append({"Ref": r.reference.split("_")[0], "Q": r.quantiles, "Lab": r.labelling, "Stratum": r.stratum,
                         "Class": SHORT[r["class"]], "Calls": int(r.n_calls), "Confirmed": int(r.n_confirmed),
                         "Confirmed % (KG)": ci(pd.Series({"estimate": r.confirmed_share, "kg_lo": r.kg_lo, "kg_hi": r.kg_hi,
                                                           "suppressed": r.suppressed, "n_events": r.n_confirmed,
                                                           "zero_donor_bound": r.zero_donor_bound}), d=3),
                         "Floor %": pct(r.floor, 3), "3e share": pct(r.rule3e_share_conf_or_hybrid, 0),
                         "3e AUROC": f"{r.rule3e_auroc:.2f}" if r.rule3e_auroc == r.rule3e_auroc else "",
                         "R4 share": pct(r.rule4_share, 0), "Donors": f"{int(r.k_donors)}/{int(r.D_donors)}",
                         "Call": r.call})
        print(md(pd.DataFrame(rows)))
        print("\n## T15. GSE327289 statuses (pool reference), denominator all\n")
        x = sc[(sc.study == "GSE327289") & (sc.denominator == "all") & (sc.stratum == "all") & (sc["class"] == "all_classes")
               & (sc.quantiles == "q05_95")]
        rows = []
        for (ts, lab), y in x.groupby(["target_set", "labelling"]):
            y = y.set_index("status")
            rows.append({"Target set": ts, "Labelling": lab, "On-target %": pct(y.loc["on_target", "estimate"]),
                         "Confirmed % (KG)": ci(y.loc["confirmed"], d=3), "Hybrid %": pct(y.loc["hybrid", "estimate"], 3),
                         "Unsupported %": pct(y.loc["unsupported", "estimate"], 3),
                         "Unresolved %": pct(y.loc["unresolved", "estimate"], 3)})
        print(md(pd.DataFrame(rows)))

    if a.sim and os.path.exists(a.sim):
        sim = pd.read_csv(a.sim, sep="\t")
        print("\n## T16. Interval simulation (no data): coverage of nominal 95% intervals\n")
        print(md(sim[["D", "p", "scenario", "kg_coverage", "wilson_coverage", "kg_bm_coverage", "share_suppressed",
                      "kg_coverage_not_suppressed", "kg_median_width", "kg_bm_median_width"]].round(4)))


if __name__ == "__main__":
    main()
