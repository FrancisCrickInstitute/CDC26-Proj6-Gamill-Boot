"""Step 10 (after the review): assemble the corrected (v2) tables.

  tables/covariate_tests_design_fixed.tsv  per object x donor-level / library-level covariate:
      R^2 inside unit with the design held fixed (the reviewer's rerun, analyses/review/B1_checks/rv_perm_all_objects.tsv,
      taken as the corrected result), and the neighbour statistics of step 08 (mixing ratio, same-value enrichment,
      cNMI) under the same scheme; BH q within object for each statistic; a verdict per statistic and overall.
  tables/neighbour_enrichment_all_edges.tsv  same-value neighbour enrichment over all within-class edges (descriptive)
  tables/clusters_defined_by_metadata.tsv   v1 columns unchanged; v2 columns appended (see README)
Usage: python 10_v2_tables.py <results_v2_dir> <review_tsv> <tables_dir>
"""
import glob
import os
import sys

import numpy as np
import pandas as pd

RV2, REV, TAB = sys.argv[1:4]


def bh(p):
    p = np.asarray(p, float)
    out = np.full(len(p), np.nan)
    ok = ~np.isnan(p)
    if ok.sum():
        pp = p[ok]
        o = np.argsort(pp)
        q = pp[o] * ok.sum() / np.arange(1, ok.sum() + 1)
        q = np.minimum.accumulate(q[::-1])[::-1]
        r = np.empty_like(q)
        r[o] = np.minimum(q, 1)
        out[ok] = r
    return out


# ---------------------------------------------------------------- R^2 (reviewer's design-fixed rerun)
rv = pd.read_csv(REV, sep="\t")
DON_VAR = "strata study x design cell; donors within study x batch"
r2 = rv[rv["variant"].eq(DON_VAR) | rv["variant"].str.startswith("strata and blocks")].copy()
r2 = r2.rename(columns={"r2": "r2_within_unit", "null_mean": "r2_null_mean", "p": "p_r2"})[
    ["object", "covariate", "variant", "r2_within_unit", "r2_null_mean", "p_r2"]]
r2["r2_excess_over_null"] = r2["r2_within_unit"] - r2["r2_null_mean"]

# ---------------------------------------------------------------- neighbours (step 08)
mx = pd.concat([pd.read_csv(f, sep="\t") for f in glob.glob(os.path.join(RV2, "*", "mixing_design_null.tsv"))])
mx = mx[mx["scheme"].str.startswith(("design+batch", "partial"))].copy()
mx = mx[["object", "covariate", "scheme", "obs_same", "exp_same", "mixing", "mixing_null_mean", "p_mixing", "enrichment",
         "enrichment_null_mean", "p_enrichment", "cnmi", "cnmi_null_mean", "p_cnmi"]]
t = r2.merge(mx, on=["object", "covariate"], how="outer")
for col in ["p_r2", "p_mixing", "p_enrichment", "p_cnmi"]:
    t[col.replace("p_", "q_")] = np.nan
    for o_, idx in t.groupby("object").groups.items():
        t.loc[idx, col.replace("p_", "q_")] = bh(t.loc[idx, col])


def verdict(r):
    parts = []
    parts.append("R2 beyond null" if r["p_r2"] <= 0.05 else "R2 within null")
    nb = (r["p_mixing"] <= 0.05) and (r["p_enrichment"] <= 0.05)
    parts.append("neighbours beyond null (both statistics)" if nb else
                 ("neighbours: one statistic only" if (r["p_mixing"] <= 0.05) or (r["p_enrichment"] <= 0.05) else "neighbours within null"))
    parts.append("clusters beyond null" if r["p_cnmi"] <= 0.05 else "clusters within null")
    return "; ".join(parts)


t["verdict_raw_p"] = t.apply(verdict, axis=1)
t["any_q_below_0.05"] = (t[["q_r2", "q_mixing", "q_enrichment", "q_cnmi"]] < 0.05).any(axis=1)
t.sort_values(["object", "covariate"]).to_csv(os.path.join(TAB, "covariate_tests_design_fixed.tsv"), sep="\t", index=False)
e = pd.concat([pd.read_csv(f, sep="\t") for f in glob.glob(os.path.join(RV2, "*", "neighbour_enrichment_all_edges.tsv"))])
e.to_csv(os.path.join(TAB, "neighbour_enrichment_all_edges.tsv"), sep="\t", index=False)

# ---------------------------------------------------------------- cluster table: v2 columns appended
d = pd.read_csv(os.path.join(TAB, "clusters_defined_by_metadata.tsv"), sep="\t", dtype={"cluster": str})
comp = pd.read_csv(os.path.join(TAB, "cluster_composition_all.tsv"), sep="\t", dtype={"cluster": str})
PARENT = {"Neuron_unresolved", "QC_unresolved", "Ependymal"}
d["below_100_nuclei"] = d["n_cells"] < 100
d["passed_via_parent_group_exception"] = False
for i, r in d.iterrows():
    if r["majority_class"] in PARENT and r["covariate"] not in ("donor", "library"):
        c = comp[(comp["object"] == r["object"]) & (comp["cluster"] == r["cluster"])].iloc[0]
        d.loc[i, "passed_via_parent_group_exception"] = c.get(f"{r['covariate']}_expected_share", np.nan) >= 0.75
V2 = {  # object, cluster: (defined_by_v2, reading_v2)
    ("EXC_fable", "5"): ("study x condition (below threshold)", "GSE303823 DLB/PDD neurons: 87% GSE303823, 86% non-AD dementia; the same population as EXC custom 34 (Jaccard 0.73). Listed by the table under chemistry because study is just under 90%"),
    ("ALL_custom", "22"): ("region inside GSE263468", "BA17 L2/3 IT neurons (21,600 of 24,533 from BA17), 20 donors; region varies inside GSE263468 donors. The expectation is broad-class level; subtype abundance differs by area, so the excess is modest"),
    ("EXC_custom", "4"): ("QC artefact, two donors", "Doublet/ambient, 60% GSE284141; 82% of those from two short-PMI donors (D03, D06). Not a PMI-defined cluster: it passed only through the parent-group exception (class make-up gives 0.94 against 0.945 observed)"),
    ("EXC_clawbio", "33"): ("study", "PVM, 89% GSE327289, the vascular-sorted temporal-cortex study; listed under region because study is just under 90%"),
    ("EXC_clawbio", "27"): ("donor (2 donors)", "Astrocytes of GSE284141 D04 and one other donor. Has a counterpart: 99% inside custom's GFAP-high astrocyte cluster 8 (Jaccard 0.18)"),
    ("EXC_clawbio", "28"): ("donor", "Astrocytes of GSE243292 D3. Has a counterpart: 96% inside custom's GFAP-high astrocyte cluster 8 (Jaccard 0.18)"),
}
d["defined_by_v2"] = [V2.get((o, c), (r, None))[0] for o, c, r in zip(d["object"], d["cluster"], d["defined_by"])]
d["reading_v2"] = [V2.get((o, c), (None, ""))[1] for o, c in zip(d["object"], d["cluster"])]
d.to_csv(os.path.join(TAB, "clusters_defined_by_metadata.tsv"), sep="\t", index=False)
print(t[["object", "covariate", "r2_within_unit", "r2_null_mean", "p_r2", "q_r2", "p_mixing", "p_enrichment", "p_cnmi", "verdict_raw_p"]].round(4).to_string())
print(d[d["passed_via_parent_group_exception"] | d["below_100_nuclei"]][["object", "cluster", "n_cells", "covariate", "defined_by_v2"]])

# ---------------------------------------------------------------- simple-format files for downstream readers
# design_null_r2.tsv: object, covariate, r2, null_mean, p_design, q   (q = BH within object)
s1 = t[t["r2_within_unit"].notna()][["object", "covariate", "variant", "r2_within_unit", "r2_null_mean", "p_r2", "q_r2"]]
s1 = s1.rename(columns={"r2_within_unit": "r2", "r2_null_mean": "null_mean", "p_r2": "p_design", "q_r2": "q",
                        "variant": "design_scheme"})
s1.to_csv(os.path.join(TAB, "design_null_r2.tsv"), sep="\t", index=False)
# design_null_neighbours.tsv: object, covariate, statistic, value, null_mean, p_design, q
rows = []
for _, r in t[t["p_mixing"].notna()].iterrows():
    for stat, v, nm, p, q in [("mixing", "mixing", "mixing_null_mean", "p_mixing", "q_mixing"),
                              ("enrichment", "enrichment", "enrichment_null_mean", "p_enrichment", "q_enrichment"),
                              ("cnmi", "cnmi", "cnmi_null_mean", "p_cnmi", "q_cnmi")]:
        rows.append(dict(object=r["object"], covariate=r["covariate"], statistic=stat, value=r[v], null_mean=r[nm],
                         p_design=r[p], q=r[q], design_scheme=r["scheme"],
                         beyond_null_both_neighbour_statistics=bool(r["p_mixing"] <= 0.05 and r["p_enrichment"] <= 0.05)))
pd.DataFrame(rows).to_csv(os.path.join(TAB, "design_null_neighbours.tsv"), sep="\t", index=False)

# ---------------------------------------------------------------- v3 (after the review's follow-up): combined neighbour p
# Mixing and enrichment are two normalisations of the same quantity (o vs e). The primary neighbour result is now the
# standard valid combination of two tests of one null: twice the smaller p (Bonferroni over two), capped at 1.
# BH q within object over the neighbour tests of that object. Columns appended; existing columns unchanged.
t["p_combined"] = np.minimum(1.0, 2 * np.minimum(t["p_mixing"], t["p_enrichment"]))
t["q_combined"] = np.nan
for o_, idx in t.groupby("object").groups.items():
    t.loc[idx, "q_combined"] = bh(t.loc[idx, "p_combined"])
t["verdict_v3"] = [("R2 beyond null" if pr <= 0.05 else "R2 within null") + "; " +
                   ("" if np.isnan(pc) else ("neighbours beyond null (combined p)" if pc <= 0.05 else "neighbours within null"))
                   for pr, pc in zip(t["p_r2"], t["p_combined"])]
t.sort_values(["object", "covariate"]).to_csv(os.path.join(TAB, "covariate_tests_design_fixed.tsv"), sep="\t", index=False)
nb = pd.read_csv(os.path.join(TAB, "design_null_neighbours.tsv"), sep="\t")
nb = nb.merge(t[["object", "covariate", "p_combined", "q_combined"]], on=["object", "covariate"], how="left")
nb.to_csv(os.path.join(TAB, "design_null_neighbours.tsv"), sep="\t", index=False)
d = pd.read_csv(os.path.join(TAB, "clusters_defined_by_metadata.tsv"), sep="\t", dtype={"cluster": str})
d["classification_final"] = d["defined_by_v2"]
d.loc[(d["object"] == "EXC_custom") & (d["cluster"] == "4"), "classification_final"] = \
    "QC artefact, two donors (GSE284141 D03, D06); not PMI-defined"
d.to_csv(os.path.join(TAB, "clusters_defined_by_metadata.tsv"), sep="\t", index=False)
