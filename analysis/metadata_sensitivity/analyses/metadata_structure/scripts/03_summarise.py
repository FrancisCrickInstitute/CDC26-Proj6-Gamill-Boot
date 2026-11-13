"""Step 03: combine the per-object results of step 02 into the report tables.

Writes (tables/):
  covariate_ranking.tsv          per object x covariate on the team's graph embedding: effect sizes, nulls, verdict
  covariate_ranking_wide.tsv     cell-type-adjusted variance explained, covariates x objects
  integration_effect.tsv         variance explained before (unintegrated PCA) and after integration
  clusters_defined_by_metadata.tsv  clusters in which one covariate value makes up >= 90% of nuclei, classified
  cluster_composition_all.tsv    every cluster of every object (step 02 E)
  cluster_donor_level_tests_all.tsv  donor-level AD/Control and sex tests per cluster (step 02 F)
  pr542_cross_check.tsv          CiLISI / BRAS from ClawBio PR #542's implementation (step 02 G)
Usage: python 03_summarise.py <results_dir> <tables_dir>
"""
import os
import sys

import numpy as np
import pandas as pd

RES, TAB = sys.argv[1], sys.argv[2]
TAGS = ["EXC_custom", "EXC_fable", "EXC_clawbio", "ALL_custom", "ALL_fable"]
THRESH = 0.90          # "nearly all": at most 1 nucleus in 10 has another value
COMPOSITION_EXP = 0.75  # if the cluster's own cell classes already carry the value at >= 75%, dominance is composition

cs, comp, tests, lis = [], [], [], []
for t in TAGS:
    d = os.path.join(RES, t)
    if not os.path.exists(os.path.join(d, "covariate_structure.tsv")):
        print("missing", t)
        continue
    cs.append(pd.read_csv(os.path.join(d, "covariate_structure.tsv"), sep="\t"))
    comp.append(pd.read_csv(os.path.join(d, "cluster_composition.tsv"), sep="\t"))
    tests.append(pd.read_csv(os.path.join(d, "cluster_donor_level_tests.tsv"), sep="\t"))
    if os.path.exists(os.path.join(d, "pr542_cilisi_bras_subsample.tsv")):
        lis.append(pd.read_csv(os.path.join(d, "pr542_cilisi_bras_subsample.tsv"), sep="\t"))
cs = pd.concat(cs, ignore_index=True)
comp = pd.concat(comp, ignore_index=True)
tests = pd.concat(tests, ignore_index=True)

# ---------------------------------------------------------------- ranking on the graph embedding
g = cs[cs["is_graph_embedding"] == True].copy()  # noqa: E712


def verdict(r):
    if r["covariate"].startswith("qc_"):
        return "per-cell QC: effect size only (no replicate-level null)"
    if r["covariate"].startswith("cell_class"):
        return "reference (biology)"
    if r["covariate"] == "study":
        return "study (the coarsest unit; no null)"
    if r["covariate"] in ("donor", "library"):
        return "unit of replication (upper bound for donor-level covariates)"
    if r["effective_level"] == "study":
        return "not separable from study"
    p = r.get("p_r2")
    if pd.isna(p):
        return "no null"
    unit = "study" if r["permutation"] in ("donors within study", "libraries within study") else "donor"
    if p <= 0.05:
        return f"exceeds the {r['permutation']} null (p={p:.3f})"
    return f"within the {r['permutation']} null (p={p:.2f})"


g["verdict"] = g.apply(verdict, axis=1)
g["r2_within_unit_display"] = g["r2_within_unit"]
cols = ["object", "pool", "team", "embedding", "covariate", "effective_level", "n_levels", "n_cells", "r2_global",
        "r2_within_class", "r2_beyond_study", "r2_beyond_donor", "permutation", "r2_within_unit", "r2_null_mean",
        "r2_null_q95", "p_r2", "mixing", "mixing_within_unit", "mixing_null_mean", "p_mixing", "nmi", "ari", "cnmi_class",
        "cnmi_within_unit", "cnmi_null_mean", "p_cnmi", "verdict"]
g = g[[c for c in cols if c in g.columns]].sort_values(["object", "r2_within_class"], ascending=[True, False])
g.to_csv(os.path.join(TAB, "covariate_ranking.tsv"), sep="\t", index=False)
w = g.pivot_table(index="covariate", columns="object", values="r2_within_class")
w = w[[t for t in TAGS if t in w.columns]]
w["mean"] = w.mean(axis=1)
w.sort_values("mean", ascending=False).round(4).to_csv(os.path.join(TAB, "covariate_ranking_wide.tsv"), sep="\t")

# ---------------------------------------------------------------- integration effect (study, donor, condition...)
ie = cs[~cs["covariate"].str.startswith(("qc_", "cell_class"))][["object", "embedding", "is_graph_embedding", "covariate",
                                                                    "r2_global", "r2_within_class", "r2_beyond_study"]]
ie.to_csv(os.path.join(TAB, "integration_effect.tsv"), sep="\t", index=False)

# ---------------------------------------------------------------- clusters defined by one covariate value
comp.to_csv(os.path.join(TAB, "cluster_composition_all.tsv"), sep="\t", index=False)
tests.to_csv(os.path.join(TAB, "cluster_donor_level_tests_all.tsv"), sep="\t", index=False)
COVS = ["donor", "library", "study", "chemistry", "region", "sort", "batch_within_study", "condition", "sex", "apoe4",
        "age_flag", "pmi_flag"]
MIN_COVERAGE = 0.5      # the value must be recorded for at least half the cluster's nuclei
longs = []
for t in TAGS:
    fp = os.path.join(RES, t, "cluster_covariate_shares_long.tsv.gz")
    if os.path.exists(fp):
        longs.append(pd.read_csv(fp, sep="\t", dtype={"cluster": str}))
lg = pd.concat(longs)
cov_n = lg.groupby(["object", "cluster", "covariate"])["n_cells"].sum()
match = pd.read_csv(os.path.join(TAB, "cross_team_cluster_match.tsv"), sep="\t", dtype={"cluster": str, "best_match": str}) \
    if os.path.exists(os.path.join(TAB, "cross_team_cluster_match.tsv")) else None
share_of = lg.set_index(["object", "cluster", "covariate", "value"])["share"]
comp["cluster"] = comp["cluster"].astype(str)
tests["cluster"] = tests["cluster"].astype(str)
LEVEL_ORDER = {"donor": 0, "library": 0, "study": 1, "chemistry": 2, "region": 2, "sort": 2, "batch_within_study": 2,
               "condition": 3, "sex": 3, "apoe4": 3, "age_flag": 3, "pmi_flag": 3}
rows, comp_expl = [], []
for _, r in comp.iterrows():
    q = []
    for c in COVS:
        if f"{c}_top_share" not in r or pd.isna(r[f"{c}_top_share"]):
            continue
        cover = cov_n.get((r["object"], r["cluster"], c), 0) / r["n_cells"]
        sh, exp = r[f"{c}_top_share"], r[f"{c}_expected_share"]
        if sh >= THRESH and cover >= MIN_COVERAGE:
            (q if exp < COMPOSITION_EXP else comp_expl).append(
                (c, r[f"{c}_top"], sh, exp, cover) if exp < COMPOSITION_EXP else
                dict(object=r["object"], cluster=r["cluster"], n_cells=r["n_cells"], team_label=r["team_label"], covariate=c,
                     value=r[f"{c}_top"], share=sh, expected_share_from_class=exp, coverage=round(cover, 3)))
    don_defined = (r["donor_top_share"] >= THRESH) or (r["donor_n_for_90pct"] <= 2)
    if not q and not don_defined:
        continue
    if don_defined and not any(c in ("donor", "library") for c, *_ in q):
        q.append(("donor", r["donor_top"], r["donor_top_share"], r["donor_expected_share"], 1.0))
    q.sort(key=lambda z: (LEVEL_ORDER[z[0]], -z[2]))
    c0, v0, sh0, exp0, cov0 = q[0]
    lvl = LEVEL_ORDER[c0]
    n_don90 = int(r["donor_n_for_90pct"])
    qc_note = []
    if pd.notna(r.get("median_n_genes")) and pd.notna(r.get("class_median_n_genes")) and r["class_median_n_genes"] > 0:
        ratio = r["median_n_genes"] / r["class_median_n_genes"]
        if ratio < 0.6:
            qc_note.append(f"median genes {ratio:.0%} of its class")
        if ratio > 1.6:
            qc_note.append(f"median genes {ratio:.0%} of its class (doublet-like)")
    if pd.notna(r.get("median_doublet")) and pd.notna(r.get("class_median_doublet")) and r["median_doublet"] > max(2 * r["class_median_doublet"], 0.2):
        qc_note.append("doublet score high")
    if pd.notna(r.get("median_pct_mt")) and pd.notna(r.get("class_median_pct_mt")) and r["median_pct_mt"] > max(2 * r["class_median_pct_mt"], 1):
        qc_note.append("mitochondrial fraction high")
    if lvl == 0:
        reading = (f"{'one donor' if n_don90 == 1 else f'{n_don90} donors'}: a sample-level cluster; every covariate of "
                   "that donor follows. Artefact or that donor's own state, not a property of a group")
        kind = "donor"
    elif lvl == 1:
        reading = ("one study: a study-specific split of a class the other studies share; not separable from study "
                   "(lab, protocol, chemistry, region, cohort)")
        kind = "study"
    elif lvl == 2:
        reading = ("a design variable that varies between libraries (chemistry / region / sort / batch) and spans "
                   f"{int(r['study_n_ge5pct'])} studies: technical or regional")
        kind = "design"
    else:
        reading = ("a donor-level covariate across studies and donors: candidate biology or a donor-level confound; "
                   "see the donor-level test")
        kind = "donor-level covariate"
    others = [f"{c}={v} ({sh:.2f})" for c, v, sh, *_ in q[1:]]
    row = dict(object=r["object"], pool=r["pool"], team=r["team"], cluster=r["cluster"], n_cells=r["n_cells"],
               team_label=r["team_label"], majority_class=r["majority_class"], defined_by=kind,
               covariate=c0, value=v0, share=round(sh0, 3), expected_share_from_class=round(exp0, 3), coverage=round(cov0, 3),
               also_dominant=", ".join(others), top_study=r["study_top"], top_study_share=r["study_top_share"],
               studies_ge5pct=int(r["study_n_ge5pct"]), top_donor_share=r["donor_top_share"], donors_for_90pct=n_don90,
               qc_flags="; ".join(qc_note), reading=reading)
    for nm in ("AD_vs_Control", "sex"):
        m = tests[(tests["object"] == r["object"]) & (tests["cluster"] == r["cluster"]) & (tests["covariate"] == nm)]
        row[f"donor_test_{nm}_diff"] = float(m["diff_prop_a_minus_b"].iloc[0]) if len(m) else np.nan
        row[f"donor_test_{nm}_q"] = float(m["q_bh"].iloc[0]) if len(m) else np.nan
    if match is not None:
        mm = match[(match["object"] == r["object"]) & (match["cluster"] == r["cluster"])]
        notes = []
        for _, x in mm.iterrows():
            same = share_of.get((x["other_object"], x["best_match"], c0, v0), np.nan)
            notes.append(f"{x['other_object']} cl {x['best_match']} holds {x['share_in_best']:.0%} (Jaccard {x['jaccard']:.2f}); "
                         f"{c0}={v0} there {same:.0%}" if pd.notna(same) else
                         f"{x['other_object']} cl {x['best_match']} holds {x['share_in_best']:.0%} (Jaccard {x['jaccard']:.2f})")
        row["in_other_teams"] = " | ".join(notes)
    rows.append(row)
dfc = pd.DataFrame(rows)
dfc.to_csv(os.path.join(TAB, "clusters_defined_by_metadata.tsv"), sep="\t", index=False)
pd.DataFrame(comp_expl).to_csv(os.path.join(TAB, "clusters_dominated_by_composition.tsv"), sep="\t", index=False)
if lis:
    pd.concat(lis).to_csv(os.path.join(TAB, "pr542_cross_check.tsv"), sep="\t", index=False)
print(w.sort_values("mean", ascending=False).round(3).to_string())
print(dfc[["object", "cluster", "n_cells", "team_label", "defined_by", "covariate", "value", "share",
           "expected_share_from_class", "top_study", "donors_for_90pct", "also_dominant", "qc_flags"]].to_string() if len(dfc) else "no defined clusters")
