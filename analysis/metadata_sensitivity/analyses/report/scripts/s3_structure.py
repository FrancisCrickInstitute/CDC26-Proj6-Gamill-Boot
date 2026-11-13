"""Section 3, metadata structure (B1): which metadata structures each team's embedding and clustering, and
which clusters one metadata value defines.

Reads B1's tables (analyses/metadata_structure/tables/): covariate_ranking.tsv, covariate_ranking_wide.tsv,
integration_effect.tsv, clusters_defined_by_metadata.tsv, cluster_composition_all.tsv,
cluster_donor_level_tests_all.tsv, cross_team_agreement.tsv, cross_team_cluster_match.tsv, pr542_cross_check.tsv,
donor_flags.tsv; and the 60,000-nucleus layout subsamples B1 wrote on NEMO
(results/<object>/layout_subsample.parquet), copied read-only to analyses/report/inputs/b1_layouts/.
Writes figures 3.1-3.4, tables 3.1-3.3, the section text (fragment s3_body), values s3.*, and
build/verdicts/B1.tsv for the summary.

Every number in the text is computed here from those tables. Where B1's report.md says something its tables do
not bear out, the text says so ("Checked against B1's tables").
"""
from __future__ import annotations

import re
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

import rstyle as S
from rcommon import (ANALYSES, NUMBERS, NUMBER_WORDS, REPORT, Values, analysis_dir, build_root, f_num, f_p, f_range,
                     fig_block, figures_dir, file_stem, frag, included, pending_block, read_tsv, table_block,
                     test_mode, words_list)

KEY = "B1"
D = analysis_dir("metadata_structure")
T = D / "tables"
P = {n: T / f"{n}.tsv" for n in ["covariate_ranking", "covariate_ranking_wide", "integration_effect",
                                 "clusters_defined_by_metadata", "clusters_dominated_by_composition",
                                 "cluster_composition_all", "cluster_donor_level_tests_all", "cross_team_agreement",
                                 "cross_team_cluster_match", "pr542_cross_check", "donor_flags"]}
LAYOUTS = (analysis_dir("report_inputs") if test_mode() else REPORT / "inputs") / "b1_layouts"
REVIEW_DIR = ANALYSES / "review"
REVIEW = REVIEW_DIR / "B1_structure_review.md"
RCHK = REVIEW_DIR / "B1_checks"
RP = {n: RCHK / f"{n}.tsv" for n in ["rv_perm_all_objects", "astro_checks", "astro_per_donor_both_teams",
                                     "cluster_rule_null"]}
# the review's design-fixed variants (rv_perm_all_objects.tsv, column `variant`)
V_DONOR_DESIGN = "strata study x design cell; donors within study x batch"
V_DONOR_STRATA = "strata study x design cell; donors within study"
V_LIB_PREFIX = "strata and blocks donor"
V_DEPTH_LIB = "slope within class x library"
NEMO_B1 = "results/sort_audit/analyses/metadata_structure"

ALPHA = 0.05
OBJECTS = ["EXC_custom", "EXC_fable", "EXC_clawbio", "ALL_custom", "ALL_fable"]
EXC = OBJECTS[:3]
ALL = OBJECTS[3:]
OBJ_TEAM = {"EXC_custom": "custom", "EXC_fable": "fable5.1", "EXC_clawbio": "ClawBio", "ALL_custom": "custom",
            "ALL_fable": "fable5.1"}
OBJ_POOL = {o: ("excGSE263468" if o.startswith("EXC") else "ALL") for o in OBJECTS}
OBJ_LABEL = {o: f"{OBJ_TEAM[o]}, {OBJ_POOL[o]}" for o in OBJECTS}
OBJ_TXT = {o: f"{OBJ_POOL[o]} {OBJ_TEAM[o]}" for o in OBJECTS}
OBJ_SHORT = {"EXC_custom": "cu", "EXC_fable": "fa", "EXC_clawbio": "cb", "ALL_custom": "cu", "ALL_fable": "fa"}
REP = {"EXC_custom": "Harmony PCA", "EXC_fable": "Harmony PCA", "EXC_clawbio": "scVI", "ALL_custom": "Harmony PCA",
       "ALL_fable": "Harmony PCA"}
OFFSET = dict(zip(OBJECTS, [-0.3, -0.15, 0.0, 0.15, 0.3]))
COV_LABEL = {"library": "Library", "donor": "Donor", "qc_n_genes": "Genes per nucleus (log)",
             "qc_total_counts": "Counts per nucleus (log)", "batch_within_study": "Batch within study",
             "region_detail": "Region (detailed)", "study": "Study", "qc_pct_mt": "Mitochondrial %",
             "condition": "Condition (4 levels)", "chemistry": "Chemistry", "age": "Age (numeric)",
             "qc_g2m_score": "G2/M score", "age_flag": "Age (median split)", "qc_s_score": "S score",
             "region": "Region (frontal/other)", "qc_doublet": "Doublet score", "pmi_flag": "PMI (median split)",
             "sort": "Sort", "pmi": "PMI (numeric)", "apoe4": "APOE ε4", "AD_vs_Control": "AD vs control",
             "sex": "Sex"}
COV_TXT = {"donor": "donor", "study": "study", "chemistry": "chemistry", "region": "region", "sort": "sort",
           "pmi_flag": "the PMI median split", "condition": "condition", "AD_vs_Control": "AD vs control",
           "sex": "sex", "apoe4": "APOE ε4", "age_flag": "the age median split", "age": "age",
           "batch_within_study": "batch within study", "region_detail": "detailed region", "pmi": "PMI"}
GROUP_COVS = ["AD_vs_Control", "condition", "sex", "apoe4", "age", "age_flag", "pmi", "pmi_flag"]
SEX_COLOURS = {"female": "#AA3377", "male": "#4477AA"}
DEFINED_COLOUR = "#EE7733"
CLASS_TXT = {"Inh": "inhibitory", "Exc": "excitatory", "Astro": "astrocyte", "Oligo": "oligodendrocyte",
             "QC_unresolved": "unresolved or low-quality", "Neuron_unresolved": "unresolved neuronal"}


# ------------------------------------------------------------------------------------------------ helpers
def pc(x, d=1) -> str:
    return "NA" if x is None or not np.isfinite(x) else f"{f_num(x * 100, d)}%"


def pv(p, name="p") -> str:
    s = f_p(p)
    return f"{name} {s}" if s.startswith("<") or s == "NA" else f"{name} = {s}"


def pc_range(values, d=1) -> str:
    return f_range([v * 100 for v in values], d) + "%"


def kind_of(verdict: str) -> str:
    v = str(verdict)
    for prefix, k in (("unit of replication", "unit"), ("per-cell QC", "qc"), ("not separable", "not separable"),
                      ("study", "study"), ("reference", "reference"), ("exceeds", "tested"),
                      ("within", "tested")):
        if v.startswith(prefix):
            return k
    return "other"


def nw(n: int) -> str:
    return NUMBER_WORDS.get(int(n), str(int(n)))


def obj_marker(ax, x, y, o, size=14, ring=False, z=3, ring2=False):
    """ring: beyond the main null (black); ring2: beyond B1's original null only (grey, dashed)."""
    t = OBJ_TEAM[o]
    ax.scatter(x, y, s=size, marker=S.TEAM_MARKERS[t], facecolor=S.TEAM_COLOURS[t] if o in ALL else "white",
               edgecolor=S.TEAM_COLOURS[t], linewidth=0.8, zorder=z)
    if ring:
        ax.scatter(x, y, s=size * 4.2, marker="o", facecolor="none", edgecolor="black", linewidth=0.6, zorder=z + 1)
    elif ring2:
        ax.scatter(x, y, s=size * 4.2, marker="o", facecolor="none", edgecolor="#999999", linewidth=0.7,
                   linestyle=(0, (2, 1.5)), zorder=z + 1)


def object_handles():
    return [Line2D([], [], marker=S.TEAM_MARKERS[OBJ_TEAM[o]], linestyle="", markersize=4.2,
                   markerfacecolor=S.TEAM_COLOURS[OBJ_TEAM[o]] if o in ALL else "white",
                   markeredgecolor=S.TEAM_COLOURS[OBJ_TEAM[o]], label=OBJ_LABEL[o]) for o in OBJECTS]


def parse_other_teams(s: str) -> list[dict]:
    """'EXC_fable cl 0 holds 90% (Jaccard 0.03); study=GSE287652 there 7% | ...' -> list of dicts."""
    out = []
    for part in str(s).split("|"):
        m = re.search(r"(\w+) cl (\S+) holds (\d+)% \(Jaccard ([\d.]+)\)(?:; (\S+?)=(\S+) there (\d+)%)?", part)
        if m:
            out.append({"object": m.group(1), "cluster": m.group(2), "holds": int(m.group(3)) / 100,
                        "jaccard": float(m.group(4)), "value_share": int(m.group(7)) / 100 if m.group(7) else np.nan})
    return out


def donors_per_object() -> dict:
    df = read_tsv(P["donor_flags"])
    return {o: int((df[f"cells_{o}"] > 0).sum()) for o in OBJECTS}


def load():
    c = read_tsv(P["covariate_ranking"])
    c["kind"] = c["verdict"].map(kind_of)
    w = read_tsv(P["covariate_ranking_wide"])
    d = read_tsv(P["clusters_defined_by_metadata"])
    return c, w, d


def bh(p: pd.Series) -> pd.Series:
    """Benjamini-Hochberg q-values within one family (NaN kept out)."""
    x = p.dropna().sort_values()
    m = len(x)
    if not m:
        return p * np.nan
    q = (x * m / np.arange(1, m + 1)).iloc[::-1].cummin().iloc[::-1].clip(upper=1)
    return q.reindex(p.index)


def b1_corrected():
    """B1's corrected, design-fixed tests, once B1 publishes them: a table in B1's tables/ whose name contains
    'design' (columns object, covariate and a p column), or design columns added to covariate_ranking.tsv.
    Returns (table, source path) or (None, None)."""
    cands = [T / "design_null_r2.tsv"] + [f for f in sorted(T.glob("*design*.tsv"))
                                           if f.name not in ("design_null_r2.tsv", "design_null_neighbours.tsv",
                                                             "covariate_tests_design_fixed.tsv")]
    for f in cands:
        if not f.exists():
            continue
        x = read_tsv(f)
        pcol = next((k for k in ["p_design", "p_r2_design", "p"] if k in x.columns), None)
        if {"object", "covariate"} <= set(x.columns) and pcol and x.groupby(["object", "covariate"]).size().max() == 1:
            out = x.rename(columns={pcol: "p"})
            qcol = next((k for k in ["q_design", "q_r2_design", "q_r2", "q"] if k in x.columns), None)
            out["q_b1"] = x[qcol] if qcol else np.nan
            for k, alts in (("r2", ["r2_design", "r2_within_unit", "r2"]),
                            ("null_mean", ["r2_null_mean_design", "null_mean_design", "r2_null_mean", "null_mean"])):
                src = next((a for a in alts if a in x.columns), None)
                out[k] = x[src] if src else np.nan
            return out, f
    c = read_tsv(P["covariate_ranking"])
    pcol = next((k for k in c.columns if "design" in k and k.startswith("p")), None)
    if pcol:
        out = c[c[pcol].notna()].rename(columns={pcol: "p"})
        qcol = next((k for k in c.columns if "design" in k and k.startswith("q")), None)
        out["q_b1"] = c.loc[out.index, qcol] if qcol else np.nan
        rcol = next((k for k in c.columns if "design" in k and k.startswith("r2") and "null" not in k), None)
        ncol = next((k for k in c.columns if "design" in k and "null_mean" in k), None)
        out["r2"] = c.loc[out.index, rcol] if rcol else np.nan
        out["null_mean"] = c.loc[out.index, ncol] if ncol else np.nan
        return out, P["covariate_ranking"]
    return None, None


def design_tests():
    """The tests with the design held fixed (strata study x batch x chemistry x region x sort; donors permuted
    within study x batch; library-level covariates with the other two held fixed). From B1's corrected table when
    it exists, otherwise from the independent review's rerun. BH q within object over the tested covariates."""
    b, src = b1_corrected()
    if b is not None:
        x = b[["object", "covariate", "r2", "null_mean", "p", "q_b1"]].copy()
        x["p_strata"] = np.nan
        x["source"] = "B1"
        label = (f"B1's `{Path(src).name}`" + (" (the independent review's rerun, adopted by B1 in its version 2)"
                                                 if Path(src).name == "design_null_r2.tsv" else ""))
    elif RP["rv_perm_all_objects"].exists():
        r = read_tsv(RP["rv_perm_all_objects"])
        don = r[r["variant"] == V_DONOR_DESIGN]
        lib = r[r["variant"].astype(str).str.startswith(V_LIB_PREFIX)]
        x = pd.concat([don, lib])[["object", "covariate", "r2", "null_mean", "p", "variant"]].copy()
        st = r[r["variant"] == V_DONOR_STRATA][["object", "covariate", "p"]].rename(columns={"p": "p_strata"})
        x = x.merge(st, on=["object", "covariate"], how="left")
        x["q_b1"] = np.nan
        x["source"] = "review"
        label = "the independent review's rerun (`analyses/review/B1_checks/rv_perm_all_objects.tsv`)"
        src = RP["rv_perm_all_objects"]
    else:
        return None, "", None
    x["q"] = x["q_b1"] if x["q_b1"].notna().any() else x.groupby("object")["p"].transform(bh)
    return x.reset_index(drop=True), label, src


def design_neighbours():
    """B1's own rerun of the neighbour statistics with the design held fixed (version 2, step 08): one row per
    object, covariate and statistic (mixing, enrichment, cnmi). Wide: one row per object and covariate."""
    f = T / "design_null_neighbours.tsv"
    if not f.exists():
        return None, None
    n = read_tsv(f)
    w = n.pivot_table(index=["object", "covariate"], columns="statistic",
                      values=["value", "null_mean", "p_design", "q"], aggfunc="first")
    w.columns = [f"{a}_{b}" for a, b in w.columns]
    w = w.reset_index()
    both = n.groupby(["object", "covariate"])["beyond_null_both_neighbour_statistics"].first().reset_index()
    w = w.merge(both, on=["object", "covariate"], how="left")
    w["both"] = w["beyond_null_both_neighbour_statistics"].astype(str).str.lower() == "true"
    w["mix_only"] = (w["p_design_mixing"] <= ALPHA) & ~(w["p_design_enrichment"] <= ALPHA)
    if "p_combined" in n.columns:
        comb = n.groupby(["object", "covariate"])[["p_combined", "q_combined"]].first().reset_index()
        w = w.merge(comb.rename(columns={"p_combined": "p_comb", "q_combined": "q_comb"}), on=["object", "covariate"],
                    how="left")
    else:
        w["p_comb"] = np.nan
        w["q_comb"] = np.nan
    return w, f


def review_text() -> str:
    return REVIEW.read_text() if REVIEW.exists() else ""


def review_find(pattern: str, default=None):
    """A number the review reports only in its prose (no table behind it), read from the review file."""
    m = re.search(pattern, review_text())
    return m.groups() if m else default


def cv_obj(c, cv, o, col):
    x = c[(c["covariate"] == cv) & (c["object"] == o)]
    return x[col].iloc[0] if len(x) else np.nan


# ------------------------------------------------------------------------------------------------ figures
def status_text(c, cv) -> tuple[str, str]:
    """What panel b says for a covariate without a permutation test in some objects."""
    g = c[c["covariate"] == cv]
    kinds = set(g["kind"])
    if kinds == {"unit"}:
        return "no null: unit of replication", "left"
    if kinds == {"qc"}:
        return "no null: per-nucleus quantity", "left"
    if kinds == {"study"}:
        return "no null: top of the design", "left"
    ns = g[g["kind"] == "not separable"]["object"]
    if len(ns) and set(ns) == set(EXC):
        return "exc: not separable", "left"
    if len(ns):
        return "not separable from study in " + ", ".join(OBJ_LABEL[o] for o in ns), "right"
    return "", ""


def fig_ranking(c, covs, donors, dt=None, dlabel="", dsrc_fig=None):
    x = c[c["covariate"].isin(covs)]
    fig, axes = plt.subplots(1, 2, figsize=(S.TEXT_WIDTH_IN, 4.6), sharey=True,
                             gridspec_kw={"width_ratios": [1, 1.15], "wspace": 0.06})
    ys = {cv: i for i, cv in enumerate(covs)}
    ax = axes[0]
    for r in x.itertuples():
        if np.isfinite(r.r2_within_class):
            obj_marker(ax, max(r.r2_within_class, 1e-4) * 100, ys[r.covariate] + OFFSET[r.object], r.object)
    ax.set_xscale("log")
    ax.set_xlim(0.05, 40)
    ax.set_xlabel("% of within-class variance (log scale)")
    ax.set_title("a  Variance explained within cell class", fontsize=7.2)
    ax.grid(axis="x", color="#EEEEEE", linewidth=0.5)
    ax.set_yticks(range(len(covs)), [COV_LABEL[v] for v in covs])
    ax.set_ylim(len(covs) - 0.5, -0.5)
    for i in range(len(covs)):
        if i % 2 == 0:
            for a in axes:
                a.axhspan(i - 0.5, i + 0.5, color="#F6F6F6", zorder=0, linewidth=0)
    ax = axes[1]
    done = set()
    if dt is not None:
        # corrected test: B1 v2's design-fixed table (observed R² inside the design cells, null mean, p, q)
        for r in dt[dt["covariate"].isin(covs)].itertuples():
            if not (np.isfinite(r.r2) and np.isfinite(r.null_mean)):
                continue
            y = ys[r.covariate] + OFFSET[r.object]
            ax.hlines(y, min(r.null_mean, r.r2) * 100, max(r.null_mean, r.r2) * 100, color="#999999",
                      linewidth=0.6, zorder=1)
            ax.scatter(r.null_mean * 100, y, marker="|", s=22, color="#777777", linewidth=1.0, zorder=2)
            sig_p = np.isfinite(r.p) and r.p <= ALPHA
            sig_q = sig_p and np.isfinite(r.q) and r.q < ALPHA
            obj_marker(ax, r.r2 * 100, y, r.object, ring=sig_q, ring2=sig_p and not sig_q)
            done.add(r.covariate)
    else:
        p = x[x["permutation"].notna()]
        for r in p.itertuples():
            y = ys[r.covariate] + OFFSET[r.object]
            ax.hlines(y, r.r2_null_mean * 100, r.r2_null_q95 * 100, color=S.NULL_COLOUR, linewidth=2.4, zorder=1)
            obj_marker(ax, r.r2_within_unit * 100, y, r.object, ring=r.p_r2 < ALPHA)
            done.add(r.covariate)
    ax.set_xscale("log")
    lo, hi = 0.005, 30
    ax.set_xlim(lo, hi)
    for cv in covs:
        txt, side = status_text(c, cv)
        if not txt and cv not in done:
            txt, side = "not retested with the design fixed", "left"
        elif txt.startswith("exc:") and cv not in done and dt is not None:
            txt += "; ALL: not retested"
        if txt:
            ax.text(hi * 0.9 if side == "right" else lo * 1.15, ys[cv], txt, ha=side, va="center", fontsize=5.5,
                    color="#555555", style="italic")
    ax.set_xlabel("% inside the design cells (log scale)" if dt is not None else "% inside study or donor (log scale)")
    ax.set_title("b  Against the design-fixed null" if dt is not None else "b  Against the restricted permutation null",
                 fontsize=7.2)
    ax.grid(axis="x", color="#EEEEEE", linewidth=0.5)
    handles = object_handles()
    if dt is not None:
        handles += [Line2D([], [], marker="|", color="#777777", linestyle="", markersize=6, label="null mean"),
                    Line2D([], [], marker="o", linestyle="", markersize=7, markerfacecolor="none",
                           markeredgecolor="black", markeredgewidth=0.6, label="ringed: p ≤ 0.05 and q < 0.05"),
                    Line2D([], [], marker="o", linestyle="", markersize=7, markerfacecolor="none",
                           markeredgecolor="#999999", markeredgewidth=0.7, label="grey: p ≤ 0.05, q ≥ 0.05")]
    else:
        handles += [Line2D([], [], color=S.NULL_COLOUR, linewidth=2.4, label="null: mean to 95th percentile"),
                    Line2D([], [], marker="o", linestyle="", markersize=7, markerfacecolor="none",
                           markeredgecolor="black", markeredgewidth=0.6, label="ringed: p < 0.05")]
    fig.legend(handles=handles, loc="lower center", ncol=4, bbox_to_anchor=(0.5, -0.075), fontsize=6.2)
    stem = S.save(fig, figures_dir() / file_stem("fig", "structure-ranking"))
    dtxt = ", ".join(f"{OBJ_LABEL[o]} {donors[o]}" for o in OBJECTS)
    fig_block("structure-ranking", stem,
              "Which metadata structures the teams' embeddings. (a) Share of the embedding's variance that each "
              "covariate explains within broad cell class (cell-type-adjusted principal component regression, on the "
              "representation each team built its neighbour graph on: Harmony PCA for custom and fable5.1, scVI for "
              "ClawBio). Rows in B1's order (mean over the five objects). (b) The test: the variance the covariate "
              "explains inside study (donor-level covariates; batch: libraries within study) or inside donor "
              "(chemistry, region and sort in ALL, which vary between a GSE263468 donor's libraries), against 999 "
              "restricted permutations"
              + (": B1 version 2's design-fixed test, from " + dlabel + ". The covariate's variance is computed "
                 "inside study × batch × chemistry × region × sort cells; donors are permuted within study × batch; "
                 "chemistry, region and sort are each tested with the other two held fixed. Tick: null mean. Black "
                 "ring: p ≤ 0.05 and BH q < 0.05 within object (the summary's criterion); dashed grey ring: p ≤ 0.05 "
                 "but q ≥ 0.05. Within-study batch and detailed region were not retested. B1's version-1 null, which "
                 "ignored the design, is not shown; its p-values are in Table 3.1. The review ran ClawBio with 199 "
                 "permutations (smallest p 0.005), the others with 999 (smallest p 0.001). "
                 if dt is not None else " (donors shuffled within study, libraries within donor). Grey bar: null "
                 "mean to 95th percentile; ringed: p < 0.05. ")
              + "Italic: covariates with no valid null ('exc: not separable': constant within every study of the "
              "excGSE263468 pool, tested in ALL only). Open markers: excGSE263468 pool; filled: ALL. Donors per "
              f"object: {dtxt}. Point estimates, cell-weighted; no interval (no donor resampling). Drawn here from "
              "the tables; B1's own figure still shows the version-1 null. Source: B1 `covariate_ranking.tsv` "
              "(panel a)" + (f" and `{Path(dsrc_fig).name}` (panel b)." if dt is not None else "."),
              [P["covariate_ranking"], P["covariate_ranking_wide"], P["donor_flags"]]
              + ([dsrc_fig] if dt is not None and dsrc_fig else []))


def fig_mixing(c, covs, donors, nb=None, nb_src=None):
    """(a) Same-value neighbour enrichment over all edges (B1 version 2: comparable across covariates), or B1's
    version-1 mixing ratio if the enrichment table is absent. (b) Neighbour mixing inside study or donor against
    the design-fixed null (B1's step 08), or B1's version-1 null if that table is absent."""
    enr_f = T / "neighbour_enrichment_all_edges.tsv"
    enr = read_tsv(enr_f) if enr_f.exists() else None
    if enr is not None:
        covs = [cv for cv in covs if cv in set(enr["covariate"])]
    else:
        covs = [cv for cv in covs if c[(c["covariate"] == cv)]["mixing"].notna().any()]
    x = c[c["covariate"].isin(covs)]
    fig, axes = plt.subplots(1, 2, figsize=(S.TEXT_WIDTH_IN, 3.6), sharey=True, gridspec_kw={"wspace": 0.06})
    ys = {cv: i for i, cv in enumerate(covs)}
    for i in range(len(covs)):
        if i % 2 == 0:
            for a in axes:
                a.axhspan(i - 0.5, i + 0.5, color="#F6F6F6", zorder=0, linewidth=0)
    ax = axes[0]
    if enr is not None:
        for r in enr[enr["covariate"].isin(covs)].itertuples():
            obj_marker(ax, r.enrichment, ys[r.covariate] + OFFSET[r.object], r.object)
        ax.set_xscale("log")
        ax.axvline(1, color="#999999", linestyle="--", linewidth=0.6)
        ax.set_xlabel("Same-value neighbours vs chance (log scale)")
        ax.set_title("a  Enrichment over all edges, descriptive", fontsize=7.2)
    else:
        for r in x.itertuples():
            if np.isfinite(r.mixing):
                obj_marker(ax, r.mixing, ys[r.covariate] + OFFSET[r.object], r.object)
        ax.axvline(1, color="#999999", linestyle="--", linewidth=0.6)
        ax.set_xlim(0, 1.08)
        ax.set_xlabel("Mixing within class (1 = as by chance)")
        ax.set_title("a  Whole pool, descriptive", fontsize=7.2)
    ax.set_yticks(range(len(covs)), [COV_LABEL[v] for v in covs])
    ax.set_ylim(len(covs) - 0.5, -0.5)
    ax.grid(axis="x", color="#EEEEEE", linewidth=0.5)
    ax = axes[1]
    if nb is not None:
        comb = nb["p_comb"].notna().any()
        rows = []
        for r in nb[nb["covariate"].isin(covs)].itertuples():
            if comb:
                ring = bool(r.p_comb <= ALPHA)
                ring2 = (not ring) and bool((r.p_design_mixing <= ALPHA) or (r.p_design_enrichment <= ALPHA))
            else:
                ring, ring2 = bool(r.both), bool(r.mix_only)
            rows.append((r.object, r.covariate, r.value_mixing, r.null_mean_mixing, ring, ring2))
    else:
        p = x[x["permutation"].notna() & x["mixing_within_unit"].notna()]
        rows = [(r.object, r.covariate, r.mixing_within_unit, r.mixing_null_mean, r.p_mixing < ALPHA, False)
                for r in p.itertuples()]
    done = set()
    for o, cv, val, nm, ring, ring2 in rows:
        if not (np.isfinite(val) and np.isfinite(nm)):
            continue
        y = ys[cv] + OFFSET[o]
        ax.hlines(y, min(nm, val), max(nm, val), color="#999999", linewidth=0.6, zorder=1)
        ax.scatter(nm, y, marker="|", s=22, color="#777777", linewidth=1.0, zorder=2)
        obj_marker(ax, val, y, o, ring=ring, ring2=ring2)
        done.add(cv)
    ax.axvline(1, color="#999999", linestyle="--", linewidth=0.6)
    ax.set_xlim(0, 1.08)
    for cv in covs:
        if cv not in done:
            txt, _ = status_text(c, cv)
            if not txt:
                txt = "not retested with the design fixed" if nb is not None else "no null"
            ax.text(0.03, ys[cv], txt, ha="left", va="center", fontsize=5.5, color="#555555", style="italic")
    ax.set_xlabel("Mixing inside study or donor (1 = as by chance)")
    ax.set_title("b  Against the design-fixed null" if nb is not None else "b  Inside study or donor, against the null",
                 fontsize=7.2)
    ax.grid(axis="x", color="#EEEEEE", linewidth=0.5)
    handles = object_handles()
    handles += [Line2D([], [], marker="|", color="#777777", linestyle="", markersize=6, label="null mean")]
    if nb is not None:
        comb = nb["p_comb"].notna().any()
        handles += [Line2D([], [], marker="o", linestyle="", markersize=7, markerfacecolor="none",
                           markeredgecolor="black", markeredgewidth=0.6,
                           label="ringed: combined neighbour p ≤ 0.05" if comb else
                           "ringed: both neighbour statistics p ≤ 0.05"),
                    Line2D([], [], marker="o", linestyle="", markersize=7, markerfacecolor="none",
                           markeredgecolor="#999999", markeredgewidth=0.7,
                           label="grey: one statistic alone, not the combination" if comb else
                           "grey: mixing ratio only")]
    else:
        handles += [Line2D([], [], marker="o", linestyle="", markersize=7, markerfacecolor="none",
                           markeredgecolor="black", markeredgewidth=0.6, label="ringed: p < 0.05")]
    fig.legend(handles=handles, loc="lower center", ncol=4, bbox_to_anchor=(0.5, -0.12), fontsize=6.2)
    stem = S.save(fig, figures_dir() / file_stem("fig", "structure-mixing"))
    dtxt = ", ".join(f"{OBJ_LABEL[o]} {donors[o]}" for o in OBJECTS)
    a_txt = ("(a) Over all edges of the pool: the share of a nucleus's same-class neighbours that carry the same "
             "value, divided by the share expected by chance (B1 version 2; unlike the mixing ratio, comparable "
             "across covariates with different numbers of values). " if enr is not None else
             "(a) Over the whole pool, the mixing ratio, descriptive. ")
    b_txt = ("(b) On edges inside one study (or one donor, for chemistry, region and sort in ALL): the mixing ratio "
             "(share of same-class neighbours with a different value over the share expected by chance; 1: as by "
             "chance) against the mean of B1's design-fixed null (999 permutations; tick: null mean). "
             + ("Ringed: B1's combined neighbour test (version 3: twice the smaller of the mixing and same-value "
                "enrichment p-values) at p ≤ 0.05; dashed grey: one statistic alone below 0.05, not their "
                "combination. Whether both statistics pass (version 2's rule) is in the table file and the text. "
                if nb["p_comb"].notna().any() else
                "Ringed: both of B1's neighbour statistics (mixing and same-value enrichment) beyond their null at "
                "p ≤ 0.05; dashed grey: the mixing ratio only. ") if nb is not None else
             "(b) On edges inside one study (or donor) against B1's version-1 null; ringed: p < 0.05. ")
    fig_block("structure-mixing", stem,
              "Neighbourhoods on each team's own nearest-neighbour graph, keeping only neighbours of the same broad "
              f"class. {a_txt}{b_txt}Open markers: excGSE263468; filled: ALL. Donors per object: {dtxt}. Point "
              "estimates; no interval (B1 gives the null mean, p and q). Source: B1 "
              + ("`neighbour_enrichment_all_edges.tsv`" if enr is not None else "`covariate_ranking.tsv`")
              + (", `design_null_neighbours.tsv`." if nb is not None else "."),
              [x for x in [enr_f if enr is not None else P["covariate_ranking"], nb_src, P["donor_flags"]] if x])


def fig_dominance(d):
    cc = read_tsv(P["cluster_composition_all"])
    covs = ["study", "donor", "chemistry", "region", "sort", "condition", "sex", "apoe4", "age_flag", "pmi_flag"]
    col_label = {"study": "study", "donor": "donor", "chemistry": "chemistry", "region": "region", "sort": "sort",
                 "condition": "condition", "sex": "sex", "apoe4": "APOE ε4", "age_flag": "age split",
                 "pmi_flag": "PMI split"}
    fig, axes = plt.subplots(1, len(OBJECTS), figsize=(S.LANDSCAPE_WIDTH_IN, 5.9), gridspec_kw={"wspace": 0.95})
    cmap = plt.get_cmap("Greys")
    v2 = v2_class(d)
    col_of = {"donor": "donor", "donor (2 donors)": "donor", "study": "study",
              "study x condition (below threshold)": "study", "region inside GSE263468": "region",
              "QC artefact, two donors": "donor"}
    defined, reclass = {}, set()
    for r, k in zip(d.itertuples(), v2):
        key = (r.object, str(r.cluster))
        defined[key] = col_of.get(k, r.covariate)
        if V2_LABEL.get(k, k) != V2_LABEL.get(str(r.defined_by), str(r.defined_by)):
            reclass.add(key)
    for ax, obj in zip(axes, OBJECTS):
        g = cc[cc["object"] == obj].copy()
        g = g.sort_values("cluster", key=lambda s: pd.to_numeric(s, errors="coerce")).reset_index(drop=True)
        for i, r in g.iterrows():
            for j, cv in enumerate(covs):
                v = r.get(f"{cv}_top_share", np.nan)
                v = 0 if not np.isfinite(v) else v
                ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, facecolor=cmap(0.04 + 0.86 * v),
                                           edgecolor="white", linewidth=0.3))
            dc = defined.get((obj, str(r["cluster"])))
            if dc is not None:
                j = covs.index(dc) if dc in covs else None
                if j is not None:
                    ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, facecolor="none",
                                               edgecolor=DEFINED_COLOUR, linewidth=1.4,
                                               linestyle=(0, (2, 1)) if (obj, str(r["cluster"])) in reclass else "-"))
            n90 = r.get("donor_n_for_90pct", np.nan)
            ax.text(len(covs) - 0.2, i, "" if not np.isfinite(n90) else str(int(n90)), fontsize=4.4, va="center",
                    ha="left", color=DEFINED_COLOUR if dc is not None else "#444444")
        ax.set_xlim(-0.5, len(covs) - 0.5)
        ax.set_ylim(len(g) - 0.5, -0.5)
        labels = [f"{cl} {str(lab)[:14]}" for cl, lab in zip(g["cluster"], g["team_label"].fillna(""))]
        ax.set_yticks(range(len(g)), labels, fontsize=4.4)
        for lab, cl in zip(ax.get_yticklabels(), g["cluster"]):
            if (obj, str(cl)) in defined:
                lab.set_color(DEFINED_COLOUR)
                lab.set_fontweight("bold")
        ax.set_xticks(range(len(covs)), [col_label[c] for c in covs], rotation=70, ha="right", fontsize=5.2)
        ax.tick_params(length=0, pad=1)
        ax.spines[:].set_visible(False)
        ax.set_title(f"{OBJ_LABEL[obj]}\n{len(g)} clusters", fontsize=6.6)
        ax.text(len(covs) - 0.2, -1.0, "n90", fontsize=4.6, ha="left", va="bottom", color="#444444")
    sm = plt.cm.ScalarMappable(cmap=plt.matplotlib.colors.LinearSegmentedColormap.from_list(
        "g", [cmap(0.04), cmap(0.9)]), norm=plt.Normalize(0, 1))
    cb = fig.colorbar(sm, ax=axes, orientation="horizontal", fraction=0.022, pad=0.11, aspect=60)
    cb.set_label("Share of the cluster's nuclei (with a recorded value) that carry the covariate's most common value",
                 fontsize=6.3)
    cb.ax.tick_params(labelsize=6)
    fig.legend(handles=[Patch(facecolor="none", edgecolor=DEFINED_COLOUR, linewidth=1.4,
                              label="cluster defined by this covariate under B1's rule (cluster name in orange)"),
                        Patch(facecolor="none", edgecolor=DEFINED_COLOUR, linewidth=1.4, linestyle=(0, (2, 1)),
                              label="reclassified by B1's version 2")],
               loc="lower center", bbox_to_anchor=(0.5, -0.045), fontsize=6.3, ncol=2)
    stem = S.save(fig, figures_dir() / file_stem("fig", "structure-dominance"))
    fig_block("structure-dominance", stem,
              "Cluster-by-covariate composition. One row per resolution-1 Leiden cluster of each team's object "
              "(number and the team's label), one column per covariate; shade: the share of the cluster's nuclei, "
              "among those with a recorded value, that carry the covariate's most common value (a donor column near "
              "1 means one donor makes the cluster; APOE, age and PMI are recorded for a few studies only, so their "
              "shares rest on those studies; white: no value recorded). n90: donors needed to make up 90% of the cluster. Orange: the 48 "
              "clusters B1's rule calls defined by one value, boxed on the covariate that defines them (at least 90% "
              "one value, a share expected from the cluster's own cell classes below 75%, the value recorded for at "
              "least half its nuclei; or one or two donors holding 90%), as B1's version 2 classifies them; dashed: "
              "reclassified in version 2 (custom excGSE263468 cluster 4, listed by version 1 as defined by the PMI "
              "split, is boxed on donor as a two-donor quality-control artefact). Counts of nuclei; no intervals. Source: B1 "
              "`cluster_composition_all.tsv`, `clusters_defined_by_metadata.tsv` (five pooled objects: custom, "
              "fable5.1 and ClawBio excGSE263468; custom and fable5.1 ALL).",
              [P["cluster_composition_all"], P["clusters_defined_by_metadata"]], landscape=True)


def fig_umaps(donors):
    objs = EXC
    covs = ["donor", "study", "condition", "sex"]
    data = {}
    for o in objs:
        fp = LAYOUTS / f"{o}.parquet"
        if fp.exists():
            data[o] = pd.read_parquet(fp).sample(frac=1, random_state=0)
    if len(data) < len(objs):
        return False
    fig, axes = plt.subplots(len(covs), len(objs), figsize=(S.TEXT_WIDTH_IN, 7.7),
                             gridspec_kw={"wspace": 0.04, "hspace": 0.1})
    rng = np.random.default_rng(1)
    all_donors = sorted(set().union(*[set(d["donor"].astype(str)) for d in data.values()]))
    pal = plt.get_cmap("tab20")
    perm = rng.permutation(len(all_donors))
    donor_col = {dn: pal(perm[k] % 20) for k, dn in enumerate(all_donors)}
    studies = sorted(set().union(*[set(d["study"].astype(str)) for d in data.values()]),
                     key=lambda s: S.STUDY_ORDER.index(s) if s in S.STUDY_ORDER else 99)
    for j, o in enumerate(objs):
        d = data[o]
        for i, cv in enumerate(covs):
            ax = axes[i, j]
            vals = d[cv].astype(str)
            m = {"donor": donor_col, "study": S.STUDY_COLOURS, "condition": S.CONDITION_COLOURS,
                 "sex": SEX_COLOURS}[cv]
            cols = vals.map(m)
            cols = cols.where(cols.notna(), "#DDDDDD")
            ax.scatter(d["x"], d["y"], s=0.12, c=list(cols), linewidths=0, rasterized=True)
            ax.set_xticks([])
            ax.set_yticks([])
            for sp in ax.spines.values():
                sp.set_visible(False)
            if i == 0:
                ax.set_title(f"{OBJ_TEAM[o]}\n{REP[o]}, {donors[o]} donors", fontsize=6.8, loc="center")
            if j == 0:
                ax.set_ylabel(cv.capitalize(), fontsize=7.5)
    leg = {"study": [Patch(color=S.STUDY_COLOURS[s], label=s) for s in studies],
           "condition": [Patch(color=S.CONDITION_COLOURS[c], label=c) for c in S.CONDITION_ORDER],
           "sex": [Patch(color=SEX_COLOURS[s], label=s) for s in SEX_COLOURS]}
    for i, cv in enumerate(covs):
        if cv in leg:
            axes[i, -1].legend(handles=leg[cv], loc="center left", bbox_to_anchor=(1.0, 0.5), fontsize=5.6,
                               handlelength=0.8)
        else:
            axes[i, -1].text(1.03, 0.5, "one colour per donor\n(colours repeat;\nno legend)", fontsize=5.6,
                             transform=axes[i, -1].transAxes, va="center")
    stem = S.save(fig, figures_dir() / file_stem("fig", "structure-umap"))
    n = len(next(iter(data.values())))
    missing = {o: [x for x in S.CONDITION_ORDER if x not in set(data[o]["condition"].astype(str))] for o in objs}
    miss_txt = " ".join(f"{OBJ_TEAM[o]}'s object has no {words_list(m)} nuclei (those donors were removed)."
                        for o, m in missing.items() if m)
    fig_block("structure-umap", stem,
              f"The three teams' UMAPs of the excGSE263468 pool, side by side, coloured by donor, study, condition "
              f"and sex ({n:,} random nuclei per object, as B1 sampled them; donors per object in the column "
              f"titles). A picture only: distances and cluster sizes in a UMAP are not measurements, and no "
              f"conclusion of this section rests on these panels; the measurements are in the ranking and mixing "
              f"figures. {miss_txt} The ALL "
              f"layouts are in B1's `figures/fig3_layout_<object>.png`. No interval. Source: B1 "
              f"`{NEMO_B1}/results/<object>/layout_subsample.parquet` on NEMO, copied read-only to "
              f"`analyses/report/inputs/b1_layouts/` (custom, fable5.1 and ClawBio excGSE263468 objects).",
              [LAYOUTS / f"{o}.parquet" for o in objs])
    return True


# ------------------------------------------------------------------------------------------------ tables
def table_ranking(c, covs, V, dt=None, dlabel_tab="", dsrc_tab=None):
    def dlook(o, cv, col):
        if dt is None:
            return np.nan
        m = dt[(dt["object"] == o) & (dt["covariate"] == cv)]
        return m[col].iloc[0] if len(m) else np.nan

    rows, full = [], []
    for rank, cv in enumerate(covs, 1):
        g = c[c["covariate"] == cv].set_index("object")
        lev = []
        for pool, objs in (("excGSE263468", EXC), ("ALL", ALL)):
            levs = sorted(set(g.loc[[o for o in objs if o in g.index], "effective_level"].dropna()) - {
                "constant in object"})
            lev.append(f"{'/'.join(levs)} ({'exc' if pool != 'ALL' else 'ALL'})")
        levels = sorted(set(g["effective_level"].dropna()) - {"constant in object"})
        r = {"#": str(rank), "Covariate": COV_LABEL[cv],
             "Varies at": levels[0] if len(levels) == 1 else "; ".join(lev)}
        for o in OBJECTS:
            v = g.loc[o, "r2_within_class"] if o in g.index else np.nan
            if not np.isfinite(v):
                r[OBJ_LABEL[o]] = "–"
                continue
            cell = f_num(v * 100, 1)
            if o in g.index and pd.notna(g.loc[o, "permutation"]):
                p = g.loc[o, "p_r2"]
                pdz = dlook(o, cv, "p")
                if np.isfinite(pdz):
                    qdz = dlook(o, cv, "q")
                    cell += f" (p {f_p(p)} → {f_p(pdz)})"
                    if pdz <= ALPHA and np.isfinite(qdz) and qdz < ALPHA:
                        cell = f"**{cell}**"
                    elif pdz <= ALPHA:
                        cell += " †"
                else:
                    cell += f" (p {f_p(p)})"
                    if p < ALPHA and dt is None:
                        cell = f"**{cell}**"
            r[OBJ_LABEL[o]] = cell
        kinds = set(g["kind"])
        perm = g[g["permutation"].notna()]
        if len(perm):
            nulls = sorted(set(perm["permutation"]))
            null = "; ".join(nulls)
            if "not separable" in kinds:
                null += " (ALL); excGSE263468: not separable from study"
        else:
            null = {"unit": "none: unit of replication", "qc": "none: per nucleus",
                    "study": "none: top of the design",
                    "not separable": "none: not separable from study"}.get(sorted(kinds)[0], "")
        r["Null (999 restricted permutations)"] = null
        rows.append(r)
        for o in OBJECTS:
            if o in g.index:
                x = g.loc[o]
                full.append({"rank": rank, "covariate": cv, "object": o, "team": OBJ_TEAM[o], "pool": OBJ_POOL[o],
                             "effective_level": x["effective_level"], "r2_within_class": x["r2_within_class"],
                             "permutation": x["permutation"], "r2_within_unit": x["r2_within_unit"],
                             "r2_null_mean": x["r2_null_mean"], "r2_null_q95": x["r2_null_q95"], "p_r2": x["p_r2"],
                             "q_r2": x["q_r2"], "r2_design": dlook(o, cv, "r2"),
                             "null_mean_design": dlook(o, cv, "null_mean"), "p_design": dlook(o, cv, "p"),
                             "q_design": dlook(o, cv, "q"), "mixing_within_unit": x["mixing_within_unit"],
                             "mixing_null_mean": x["mixing_null_mean"], "p_mixing": x["p_mixing"],
                             "q_mixing": x["q_mixing"], "b1_verdict": x["verdict"]})
    t = pd.DataFrame(rows)
    design_note = (f" 'p a → b': a under B1's version-1 null (superseded), b with the design held fixed (strata study × batch × chemistry × "
                   f"region × sort, donors permuted within study × batch; chemistry, region and sort each with the "
                   f"other two held fixed), from {dlabel_tab}; bold: b ≤ 0.05 and BH q < 0.05 within object; †: b ≤ 0.05 but q ≥ 0.05. The review ran ClawBio with 199 "
                   f"permutations (smallest p 0.005). Rank: B1's, by the mean over objects; the independent review "
                   f"notes that it mostly orders nested quantities (library ⊇ donor ⊇ study), not strength."
                   if dt is not None else " Bold: p < 0.05. Rank: B1's (mean over the five objects).")
    table_block("structure-ranking", t, "Covariates ranked by the share of within-class embedding variance they "
                "explain (%), with the p-values of the restricted permutation tests where one exists.",
                [P["covariate_ranking"], P["covariate_ranking_wide"]]
                + ([dsrc_tab] if dt is not None and dsrc_tab else []),
                landscape=True, tsv=pd.DataFrame(full),
                notes="Columns: the five pooled objects (team, pool). Statistic: cell-type-adjusted principal "
                      "component regression (scIB definition) on each team's graph representation, as % of the "
                      "embedding's within-class variance; point estimates, cell-weighted. p: one-sided restricted "
                      "permutation test of the variance the covariate explains inside study (donor-level covariates; "
                      "within-study batch: libraries within study) or inside donor (chemistry, region and sort in "
                      "ALL: libraries within donor); 999 permutations, so p = 0.001 is the smallest possible."
                      + design_note + " B1's and the design-fixed BH q within object, the observed and null values, "
                      "and the mixing test are in the table file. A covariate constant within every study of a pool "
                      "has no valid null and is not separable from study.",
                widths=[3, 22, 16, 13, 13, 13, 13, 13, 40])


def short_reading(r) -> str:
    s = str(r["reading"])
    if r["defined_by"] == "donor":
        return "one or two donors: artefact or the donor's own state; no group meaning"
    if r["defined_by"] == "study":
        extra = []
        m = re.findall(r"holds only (\w+)=([^ ]+(?: [^ (]+)*) donors \((\d+)% of nuclei", s)
        for cv, val, sh in m:
            extra.append(f"inside the study only {cv} = {val} donors ({sh}%)")
        if "separable from study there" in s:
            extra.append("inside GSE263468 a region split, separable from study")
        return "one study: not separable from study" + ("; " + "; ".join(extra) if extra else "")
    if r["defined_by"] == "design":
        m = re.search(r"spans (\d+) studies", s)
        return f"design variable across {m.group(1) if m else 'several'} studies: technical or regional"
    if r["defined_by"] == "donor-level covariate":
        return "donor-level covariate across donors: candidate biology or a donor-level confound"
    return s.split(";")[0]


V2_ORDER = ["donor", "donor (2 donors)", "study", "study x condition (below threshold)", "region inside GSE263468",
            "design", "QC artefact, two donors", "donor-level covariate"]
V2_LABEL = {"donor": "one donor (or two)", "donor (2 donors)": "one donor (or two)", "study": "one study",
            "study x condition (below threshold)": "study × condition (just under the threshold)",
            "region inside GSE263468": "region inside GSE263468 donors", "design": "design variable",
            "QC artefact, two donors": "two-donor QC artefact", "donor-level covariate": "donor-level covariate"}


def v2_class(d: pd.DataFrame) -> pd.Series:
    """B1 version 2's classification of each defined cluster (`defined_by_v2`), or v1's if the column is absent."""
    out = d["defined_by"].astype(str)
    for col in ("defined_by_v2", "classification_final"):
        if col in d.columns:
            out = d[col].where(d[col].notna(), out).astype(str)
    return out.map(lambda k: "QC artefact, two donors" if k.startswith("QC artefact") else k)


def table_defined(d):
    d = d.copy()
    d["reading_short"] = d.apply(short_reading, axis=1)
    d["class_v2"] = v2_class(d)
    if "reading_v2" in d.columns:
        d["reading_show"] = np.where(d["reading_v2"].notna(), "B1: " + d["reading_v2"].astype(str),
                                     d["reading_short"])
    else:
        d["reading_show"] = d["reading_short"]
    changed = d[d["class_v2"].map(lambda k: V2_LABEL.get(k, k)) !=
                d["defined_by"].astype(str).map(lambda k: V2_LABEL.get(k, k))]

    def others(s):
        parts = []
        for x in parse_other_teams(s):
            parts.append(f"{OBJ_TEAM.get(x['object'], x['object'])} {x['cluster']}: J {x['jaccard']:.2f}")
        return "; ".join(parts) if parts else "–"

    def defined_txt(r):
        rule = (f"{COV_TXT.get(r['covariate'], r['covariate'])} = {r['value']} ({r['share'] * 100:.0f}%; "
                f"{r['expected_share_from_class'] * 100:.0f}%)")
        if V2_LABEL.get(r["class_v2"], r["class_v2"]) != V2_LABEL.get(str(r["defined_by"]), str(r["defined_by"])):
            return f"**{V2_LABEL.get(r['class_v2'], r['class_v2'])}** (v1 table: {rule}) ‡"
        return rule

    d["other_teams_short"] = d["in_other_teams"].map(others)
    d["_o"] = d["class_v2"].map({k: i for i, k in enumerate(V2_ORDER)}).fillna(99)
    d["_obj"] = d["object"].map({o: i for i, o in enumerate(OBJECTS)})
    d = d.sort_values(["_o", "covariate", "_obj", "cluster"]).drop(columns=["_o", "_obj"])
    flags = []
    for r in d.itertuples():
        f = []
        if getattr(r, "passed_via_parent_group_exception", False) is True or \
                str(getattr(r, "passed_via_parent_group_exception", "")).lower() == "true":
            f.append("§")
        if str(getattr(r, "below_100_nuclei", "")).lower() == "true":
            f.append("<100")
        flags.append(" ".join(f))
    show = pd.DataFrame({
        "Object": d["object"].map(OBJ_LABEL),
        "Cluster (team label)": d["cluster"].astype(str) + " (" + d["team_label"].astype(str) + ")"
        + pd.Series(flags, index=d.index).map(lambda x: f" {x}" if x else ""),
        "Nuclei": d["n_cells"].map(lambda x: f"{int(x):,}"),
        "Defined by (share; expected)": d.apply(defined_txt, axis=1),
        "Donors for 90%": d["donors_for_90pct"].map(lambda x: str(int(x)) if np.isfinite(x) else "–"),
        "Top study (share)": d["top_study"] + " (" + (d["top_study_share"] * 100).round(0).astype(int).astype(str)
        + "%)",
        "Best match in other teams (Jaccard)": d["other_teams_short"],
        "B1's reading (inferred, not measured)": d["reading_show"]})
    ch_txt = words_list([f"{OBJ_LABEL[r.object]} cluster {r.cluster} (v1: {r.defined_by}"
                         + (f", {COV_TXT.get(r.covariate, r.covariate)}" if r.defined_by != r.covariate else "")
                         + f"; v2: {V2_LABEL.get(r.class_v2, r.class_v2)})" for r in changed.itertuples()])
    table_block("structure-defined", show, "The clusters one metadata value defines, by B1's rule, as B1's "
                "version 2 classifies them, with the donors and studies behind them and B1's reading of each.",
                [P["clusters_defined_by_metadata"]], landscape=True, small=True,
                tsv=d.drop(columns=["reading_short"]),
                notes="Rule (B1): at least 90% of the cluster's nuclei with a recorded value carry one value, the "
                      "share expected from the cluster's own cell classes is below 75%, and the value is recorded "
                      "for at least half its nuclei; or one donor holds 90%, or two donors do. The thresholds were "
                      "tuned on these data (B1 version 2). Each cluster gets one explanation, following the nesting "
                      "of the design: donor, then study, then design variables that vary between libraries, then "
                      "donor-level covariates. 'Expected': the share predicted from the cluster's class make-up. "
                      "‡: B1 has reclassified the cluster since version 1; the `defined_by` column of "
                      "`clusters_defined_by_metadata.tsv` keeps version 1's label as a record, and the "
                      "`classification_final` column (version 3) the current one, which this table uses: "
                      f"{ch_txt}. In particular, custom excGSE263468 cluster 4 is listed by "
                      "version 1 as defined by the PMI median split; it is a doublet/ambient cluster, 60% GSE284141, "
                      "most of that from two short-PMI donors, and passed the rule only through the parent-group "
                      "exception added after the results were seen, so it is shown here as a two-donor "
                      "quality-control artefact. §: passed only through that exception. <100: fewer than 100 nuclei "
                      "(the rule has no minimum size). Best match: the other team's cluster holding most of these "
                      "nuclei, with the Jaccard index. Readings are B1's interpretation, not measurements.",
                widths=[12, 24, 7, 30, 6, 15, 24, 46])
    return changed


def table_teams():
    a = read_tsv(P["cross_team_agreement"])
    ncl = f_range(read_tsv(P["cluster_composition_all"]).groupby("object").size(), 0)
    show = pd.DataFrame({"Pool": a["pool"].map({"EXC": "excGSE263468", "ALL": "ALL"}),
                         "Pair": a["object_a"].map(OBJ_TEAM) + " vs " + a["object_b"].map(OBJ_TEAM),
                         "Shared nuclei": a["n_shared"].map(lambda x: f"{int(x):,}"),
                         "ARI of clusters": a["ari_clusters"].map(lambda x: f_num(x, 2)),
                         "NMI of clusters": a["nmi_clusters"].map(lambda x: f_num(x, 2)),
                         "Broad class agreement": a["broad_class_agreement"].map(lambda x: pc(x, 1))})
    table_block("structure-teams", show, "Agreement between the teams' clusterings and broad classes on the nuclei "
                "they share.", [P["cross_team_agreement"]],
                notes="Nuclei matched across objects by study and barcode (the teams kept different nuclei after "
                      f"their own quality control). Clusters: each team's resolution-1 Leiden clusters ({ncl} per "
                      "object). Broad class: the teams' own labels mapped to common classes by B1. Point values on "
                      "all shared nuclei; no interval.", widths=[12, 22, 10, 8, 8, 10])
    return a


# ------------------------------------------------------------------------------------------------ text
B3_DIR = analysis_dir("metadata_sensitivity_composition") / "tables"
B3_LABEL = {"cus_all": "custom clusters", "cus_all_mmc": "custom MapMyCells", "fab_all": "fable5.1",
            "cla_all": "ClawBio"}


def b3_lamp5_note(n_tests_obj: int) -> str:
    """B3's re-estimate of B1's Lamp5 candidate (composition report, Addendum B), as a short note after B1's
    numbers. Reads B3's lamp5_full.tsv and lamp5_studies.tsv; empty if B3 has not published them."""
    f, fs = B3_DIR / "lamp5_full.tsv", B3_DIR / "lamp5_studies.tsv"
    if not f.exists():
        return ""
    x = read_tsv(f)
    prim = x[x["basis"] == "primary"]
    share = prim[(prim["part"] == "lamp5") & (prim["frame"] == "share of GABAergic, pp")].set_index("source")
    outside = ["against glutamatergic, log2", "share of all neurons, log2", "share of six-class nuclei, log2",
               "ten-part CLR (six classes, GABAergic split), log2"]
    l_out = prim[(prim["part"] == "lamp5") & prim["frame"].isin(outside)]["estimate"]
    s_out = prim[(prim["part"] == "sst") & prim["frame"].isin(outside)]["estimate"]
    order = [k for k in B3_LABEL if k in share.index]
    shifts = " / ".join(f_num(share.loc[k, "estimate"], 1, True) for k in order)
    cu = share.loc["cus_all"] if "cus_all" in share.index else None
    txt = (f"**B3's re-estimate** (composition analysis, section 5; B3 report Addendum B, `lamp5_full.tsv`). "
           f"At donor level in the unsorted ALL data, the within-GABAergic shift is {shifts} percentage points "
           f"with {words_list([B3_LABEL[k] for k in order])} labels")
    if cu is not None:
        txt += (f" ({cu['n_ad']:.0f} AD, {cu['n_ctrl']:.0f} control donors with custom's clusters; "
                f"{pv(cu['p'])}, about {f_p(min(1.0, cu['p'] * n_tests_obj))} once multiplied by the "
                f"{n_tests_obj} AD tests of ALL custom it was selected from)")
    txt += (f". Against references outside GABAergic neurons (glutamatergic neurons, all neurons, the six-class "
            f"nuclei, a ten-part log-ratio basis), Lamp5 is flat ({f_range(l_out, 2, True)} log2 across labellings) "
            f"while Sst falls ({f_range(s_out, 2, True)}). **B3's verdict: not a Lamp5 gain, and not a finding**; "
            f"the data favour relative sparing of Lamp5 as Sst and Vip lose ground, and the shift depends on the "
            f"labelling.")
    if fs.exists():
        st = read_tsv(fs)
        c_ = st[st["source"] == "cus_all"]
        g = c_[c_["study"] == "GSE263468"]
        if len(g):
            g = g.iloc[0]
            sh = g["lamp5_nuclei"] / c_["lamp5_nuclei"].sum()
            txt += (f" Two corrections to B1's numbers above: the GSE263468 share of the cluster's nuclei counts its "
                    f"NeuN+ sorted libraries, and in the unsorted data GSE263468 holds {pc(sh, 0)} of the Lamp5 "
                    f"nuclei; and B3 could not reproduce B1's GSE263468-only estimate, finding "
                    f"{f_num(g['diff_pp'], 1, True)} points ({pv(g['p'])}; {g['n_ad']:.0f} AD, {g['n_ctrl']:.0f} "
                    f"controls) in the unsorted data.")
    ref = " ({{tab:comp-lamp5}})" if ("tab", "comp-lamp5") in NUMBERS else ""
    return txt + f" Section 5 gives the full re-estimate{ref}."


def build_text(c, w, d, covs, donors, V, vt, dt=None, dlabel="", nb=None) -> str:
    g = lambda cv: c[c["covariate"] == cv].set_index("object")  # noqa: E731
    ie = read_tsv(P["integration_effect"])
    dn, lib, st = g("donor"), g("library"), g("study")
    depth = pd.concat([g("qc_n_genes")["r2_within_class"], g("qc_total_counts")["r2_within_class"]])
    pre = ie[(~ie["is_graph_embedding"].astype(bool)) & ie["embedding"].isin(["X_pca_unintegrated", "X_pca"]) &
             (ie["covariate"] == "study")]
    cls = c[c["covariate"] == "cell_class (reference)"].set_index("object")["r2_global"]
    a = read_tsv(P["cross_team_agreement"])
    cc = read_tsv(P["cluster_composition_all"])
    tests = read_tsv(P["cluster_donor_level_tests_all"])
    match = read_tsv(P["cross_team_cluster_match"])
    pr = read_tsv(P["pr542_cross_check"])

    def r2(cv, o, col="r2_within_class"):
        return cv_obj(c, cv, o, col)

    def per_obj(cv, objs, col="r2_within_class"):
        return ", ".join(f"{OBJ_TEAM[o]} {pc(r2(cv, o, col))}" for o in objs)

    def test_list(cv, objs):
        return "; ".join(f"{OBJ_TXT[o]} {pc(r2(cv, o, 'r2_within_unit'))} against a null mean of "
                         f"{pc(r2(cv, o, 'r2_null_mean'))} ({pv(r2(cv, o, 'p_r2'))}, {pv(r2(cv, o, 'q_r2'), 'q')})"
                         for o in objs)

    def sig_objs(cv, col="p_r2"):
        x = c[(c["covariate"] == cv) & c["permutation"].notna()]
        return [o for o in OBJECTS if o in set(x[x[col] < ALPHA]["object"])]

    def p_range(cv, objs=OBJECTS):
        x = c[(c["covariate"] == cv) & c["object"].isin(objs) & c["permutation"].notna()]
        return x["p_r2"]

    ns = c[c["kind"] == "not separable"]
    ns_covs = [cv for cv in covs if cv in set(ns["covariate"])]
    ns_pools = sorted({OBJ_POOL[o] for o in ns["object"]})
    tested = c[c["permutation"].notna()]
    V["donor_range"] = f_range(dn["r2_within_class"] * 100, 1)  # no % sign: the template adds it
    V["study_range"] = pc_range(st["r2_within_class"])
    V["study_pre_range"] = pc_range(pre["r2_within_class"])
    V["depth_range"] = pc_range(depth)
    V["class_range"] = pc_range(cls, 0)
    V["not_separable_exc"] = words_list([COV_LABEL[x].lower() for x in ns_covs])

    # ---- AD vs control, condition, flags
    ad_sig = sig_objs("AD_vs_Control")
    ad_sig_q = sig_objs("AD_vs_Control", "q_r2")
    V["ad_sig_objects"] = words_list([OBJ_TXT[o] for o in ad_sig])
    V["ad_sig_teams"] = words_list(sorted({OBJ_TEAM[o] for o in ad_sig}))
    V["ad_q_sig_objects"] = words_list([OBJ_TXT[o] for o in ad_sig_q])
    cond_sig = sig_objs("condition")
    cond_ns = [o for o in OBJECTS if o not in cond_sig]
    sex_p = p_range("sex")
    apoe_p = p_range("apoe4")
    age_p = p_range("age")
    agef_p = p_range("age_flag")
    pmi_p = p_range("pmi")
    pmif_sig = sig_objs("pmi_flag")
    pmif_q = sig_objs("pmi_flag", "q_r2")
    pmif_q_txt = words_list([f"{OBJ_TXT[o]} ({pv(r2('pmi_flag', o, 'q_r2'), 'q')})" for o in pmif_q])
    batch_sig = sig_objs("batch_within_study")
    batch_ns = [o for o in OBJECTS if o not in batch_sig]
    V["sex_p_min"] = f_p(sex_p.min())
    V["n_sex_sig"] = str(int((sex_p < ALPHA).sum()))

    # ---- the design-fixed tests (independent review's rerun, or B1's corrected table when it lands)
    SORT = "sort"
    PMIF = "pmi_flag"
    PADC = "AD_vs_Control"
    PROV = "they are provisional until B1 publishes its corrected tables, which this section will then use"
    CORR = "they come from B1's corrected tables"
    EXC_COND_NOTE = "; in excGSE263468 custom the signal is B1's GSE303823 DLB/PDD study-by-condition cluster"
    have_d = dt is not None
    d_review = have_d and bool((dt["source"] == "review").all())

    def dget(o, cv, col="p"):
        if not have_d:
            return np.nan
        m_ = dt[(dt["object"] == o) & (dt["covariate"] == cv)]
        return m_[col].iloc[0] if len(m_) else np.nan

    def dsig(cv, q=False, objs=OBJECTS):
        out = []
        for o in objs:
            p_, q_ = dget(o, cv), dget(o, cv, "q")
            if np.isfinite(p_) and p_ < ALPHA and (not q or (np.isfinite(q_) and q_ < ALPHA)):
                out.append(o)
        return out

    def dtxt(o, cv, strata=True):
        s_ = f"{OBJ_TXT[o]} {pv(dget(o, cv))}"
        if strata and np.isfinite(dget(o, cv, "p_strata")):
            s_ += f" ({f_p(dget(o, cv, 'p_strata'))} without batch blocks)"
        return s_ + f", {pv(dget(o, cv, 'q'), 'q')}"

    if have_d:
        ad_d_q = dsig("AD_vs_Control", q=True)
        V["ad_sig_teams"] = words_list(sorted({OBJ_TEAM[o] for o in ad_d_q}))
        V["n_sex_sig"] = str(len(dsig("sex")))
        V["ad_sig_null"] = "design held fixed"
    else:
        V["ad_sig_null"] = "B1's null"
    if nb is not None and nb["p_comb"].notna().any():
        V["n_sex_mixing_q"] = str(int(((nb["covariate"] == "sex") & (nb["p_comb"] <= ALPHA)).sum()))
    else:
        V["n_sex_mixing_q"] = str(int(((tested["covariate"] == "sex") & (tested["q_mixing"] < ALPHA)).sum()))
    D_SRC = ("the independent review's rerun" if d_review else "B1's corrected tables") if have_d else ""
    chem_ratio = [r2("chemistry", "ALL_custom", "r2_within_unit") / r2("chemistry", "ALL_fable", "r2_within_unit"),
                  r2("region", "ALL_custom", "r2_within_unit") / r2("region", "ALL_fable", "r2_within_unit")]

    # discordance between the two statistics
    disc = tested[(tested["p_mixing"] < ALPHA) & ~(tested["p_r2"] < ALPHA)]
    disc = disc[disc["covariate"].isin(GROUP_COVS)]
    disc_q = disc[disc["q_mixing"] < ALPHA]
    V["n_mixing_only"] = str(len(disc))
    V["mixing_only_q"] = words_list([f"{COV_TXT[r.covariate]} in {OBJ_TXT[r.object]}" for r in disc_q.itertuples()])

    # ---- defined clusters
    n_def = len(d)
    by = d["defined_by"].value_counts()
    bycov = d["covariate"].value_counts()
    per = d.groupby("object").size()
    grp = d[d["covariate"].isin(GROUP_COVS)]
    df_pmi = read_tsv(P["donor_flags"])

    def pmi_cluster_txt(r):
        """The one cluster defined by a donor-level covariate: what the definition rests on."""
        comp = cc[(cc["object"] == r.object) & (cc["cluster"] == r.cluster)].iloc[0]
        pool_col = "pmi_flag_excGSE263468" if r.object in EXC else "pmi_flag_ALL"
        x = df_pmi[(df_pmi[f"cells_{r.object}"] > 0) & df_pmi[pool_col].notna()]
        studies = sorted(x["study"].unique())
        halves = x[pool_col].value_counts()
        cov_name = COV_TXT.get(r.covariate, r.covariate)
        exp_comp = comp.get(f"{r.covariate}_expected_share", np.nan)
        txt = (f"The one cluster defined by a donor-level covariate is {OBJ_TXT[r.object]} cluster {r.cluster} "
               f"({r.team_label}, {int(r.n_cells):,} nuclei), defined by {cov_name}: {r.share * 100:.0f}% of its "
               f"nuclei with a recorded value come from donors {'below' if 'lt' in str(r.value) else 'at or above'} "
               f"the median.")
        half_txt = " and ".join(f"{n} {S.HALF_LABELS.get(k, k)}" for k, n in halves.items())
        if r.covariate.startswith("pmi") and len(studies) == 1:
            txt += (f" **This is a {studies[0]} effect, not a PMI one.** In this pool PMI is recorded only for "
                    f"{studies[0]}'s {len(x)} donors ({half_txt}), "
                    f"so the split is a split of that study's donors. Only the cluster's {studies[0]} nuclei carry a "
                    f"value ({r.coverage * 100:.0f}% of the cluster; {nw(int(comp['study_n_ge5pct']))} studies "
                    f"contribute at least 5% each), and the {r.share * 100:.0f}% is computed on them: the rule detects "
                    f"that this cluster's {studies[0]} nuclei come mostly from that study's shorter-PMI donors, which "
                    f"cannot be told apart from anything else that distinguishes those donors within {studies[0]}. "
                    f"B1's summary that no cluster is defined by PMI should be read with this: under its rule one "
                    f"cluster is, and that rests on one study.")
        if np.isfinite(exp_comp) and abs(exp_comp - r.expected_share_from_class) > 0.05:
            txt += (f" It passes the rule only through an exception B1 added after seeing the results: for its "
                    f"majority class ({CLASS_TXT.get(r.majority_class, r.majority_class)}) the expected share is taken "
                    f"over all nuclei, {r.expected_share_from_class * 100:.0f}% (`clusters_defined_by_metadata.tsv`). "
                    f"The cluster's own class make-up gives {exp_comp * 100:.0f}% (`cluster_composition_all.tsv`) "
                    f"against {r.share * 100:.1f}% observed, so under the rule as first written it would "
                    f"{'have gone to the clusters dominated by composition' if exp_comp >= 0.75 else 'still pass'} "
                    f"(independent review, finding 6).")
        if two_donors and r.covariate.startswith("pmi"):
            txt += (f" Inside {studies[0]}, two short-PMI donors, {two_donors[1]} ({two_donors[2]} h) and "
                    f"{two_donors[3]} ({two_donors[4]} h), supply {two_donors[0]}% of its nuclei (the review's count, "
                    f"in its text only): a two-donor QC artefact that happens to fall below the PMI median, which the "
                    f"donor rule misses because the other studies dilute it.")
        return txt

    V["n_defined"] = str(n_def)
    for k, n in by.items():
        V[f"n_defined_{re.sub(r'[^a-z]+', '_', k)}"] = str(int(n))
    V["n_defined_group_cov"] = str(len(grp))
    nonad = d[d["reading"].str.contains("condition=Non-AD dementia", na=False)]
    epend = d[d["team_label"].str.contains("pendym", case=False, na=False)]
    donor_def = d[(d["defined_by"] == "donor") & ~d.index.isin(epend.index)]
    dj = []
    for r in donor_def.itertuples():
        for x in parse_other_teams(r.in_other_teams):
            dj.append((r.object, r.cluster, x["object"], x["cluster"], x["jaccard"], x["holds"], x["value_share"]))
    dj = pd.DataFrame(dj, columns=["object", "cluster", "other", "other_cluster", "jaccard", "holds", "donor_there"])
    dj_best = dj.sort_values("jaccard").groupby(["object", "cluster"]).tail(1)
    hi_j = dj[dj["jaccard"] > 0.06]
    ep_j = [x["jaccard"] for s in epend["in_other_teams"] for x in parse_other_teams(s) if x["jaccard"] > 0.5]
    design = d[d["defined_by"] == "design"]

    # ---- astrocytes
    astro_tests = tests[(tests["majority_class"] == "Astro") & (tests["covariate"] == "AD_vs_Control")]
    astro = {}
    for o in EXC:
        y = astro_tests[(astro_tests["object"] == o) & (astro_tests["diff_prop_a_minus_b"] > 0) &
                        (astro_tests["p_perm"] < ALPHA)].sort_values("diff_prop_a_minus_b", ascending=False)
        if len(y):
            astro[o] = y.iloc[0]
    acl = cc[cc["majority_class"] == "Astro"].copy()
    acl["share_of_astro"] = acl["n_cells"] / acl.groupby("object")["n_cells"].transform("sum")
    big_astro = acl[acl["share_of_astro"] >= 0.10].groupby("object").size()
    other_assoc = tests[(tests["covariate"] == "AD_vs_Control") & (tests["q_bh"] < ALPHA) &
                        (tests["majority_class"] != "Astro")].merge(
        cc[["object", "cluster", "team_label", "n_cells"]], on=["object", "cluster"], how="left")
    sex_q_min = tests[tests["covariate"] == "sex"]["q_bh"].min()

    # ---------------------------------------------------------------- text
    def pool_donors(objs):
        groups = {}
        for o in objs:
            groups.setdefault(donors[o], []).append(OBJ_TEAM[o])
        parts = [f"{words_list(t)} {n}" + (" donors" if k == 0 else "") + (" each" if len(t) > 1 else "")
                 for k, (n, t) in enumerate(groups.items())]
        return ", ".join(parts)

    flags_q = {pool: [r.flag for r in vt.itertuples() if r.pool == pool and r.category == "matters"]
               for pool in ("excGSE263468", "ALL")}
    lib_ge = all(lib.loc[o, "r2_within_class"] >= dn.loc[o, "r2_within_class"] - 1e-9 for o in OBJECTS)
    mixmean = c[c["mixing"].notna()].groupby("covariate")["mixing"].mean().sort_values()
    low3 = list(mixmean.index[:3])
    df_ = read_tsv(P["donor_flags"])
    exc_d = df_[df_["cells_EXC_custom"] > 0]

    def recorded(col):
        n_all = exc_d.groupby("study").size()
        n_rec = exc_d[exc_d[col].notna()].groupby("study").size()
        parts = [f"{s}" + ("" if n_rec[s] == n_all[s] else f", {n_rec[s]} of {n_all[s]} donors") for s in n_rec.index]
        return f"{nw(len(n_rec))} {'study' if len(n_rec) == 1 else 'studies'} ({'; '.join(parts)})"

    L = []
    # ---- inputs for the text: the review's checks (tables; prose only where no table exists) and B1 version 2
    rv = read_tsv(RP["rv_perm_all_objects"]) if RP["rv_perm_all_objects"].exists() else None
    lib_part = {}
    if have_d:
        for o in ALL:
            for cv in ("chemistry", "region"):
                lib_part[(o, cv)] = (dget(o, cv, "r2"), dget(o, cv, "null_mean"), r2(cv, o, "r2_within_unit"))
    half = [v[0] / v[2] for v in lib_part.values() if np.isfinite(v[0]) and np.isfinite(v[2]) and v[2] > 0]
    chem_ratio_d = [lib_part[("ALL_custom", cv)][0] / lib_part[("ALL_fable", cv)][0] for cv in ("chemistry", "region")
                    if ("ALL_custom", cv) in lib_part and ("ALL_fable", cv) in lib_part]
    depth_lib = {}
    if rv is not None:
        x = rv[(rv["variant"] == V_DEPTH_LIB)]
        depth_lib = dict(zip(x["object"], x["r2"]))
    ssb = None
    if rv is not None:
        x = rv[(rv["object"] == "ALL_custom") & (rv["covariate"] == "AD_vs_Control") &
               rv["variant"].astype(str).str.contains(r"share of SSB .* \(design strata\)", regex=True)].copy()
        if len(x):
            x["study"] = x["variant"].str.extract(r"from (\S+) ")[0]
            x["share"] = x["r2"] / x["r2"].sum()
            ssb = x.sort_values("share", ascending=False)
    crn = read_tsv(RP["cluster_rule_null"]) if RP["cluster_rule_null"].exists() else None
    if crn is not None:
        crn = crn[~crn["covariate"].astype(str).str.startswith("(")]
    ac = read_tsv(RP["astro_checks"]) if RP["astro_checks"].exists() else None
    apd = read_tsv(RP["astro_per_donor_both_teams"]) if RP["astro_per_donor_both_teams"].exists() else None
    indep = review_find(r"In GSE263468's (\d+) donors \((\d+) AD, (\d+) controls[^)]*\) it is \*\*([−-]?[\d.]+) pp, "
                        r"p = ([\d.]+)\*\*")
    two_donors = review_find(r"two short-PMI donors supply (\d+)% of its nuclei: (D\d+) \(PMI (\d+) h;.*?\) and "
                             r"(D\d+) \((\d+) h")
    review_verdict = review_find(r"## Verdict\s+\*\*(.+?)\*\*")
    followup_verdict = review_find(r"### Verdict on version 2\s+\*\*(.+?)\*\*")
    b1_rep = (D / "report.md").read_text() if (D / "report.md").exists() else ""
    m_ = re.search(r"\*\*Version (\d+), ([^*]+?)\*\*", b1_rep)
    b1_version = m_.groups() if m_ else None
    v2 = b1_version is not None and int(b1_version[0]) >= 2
    v3 = b1_version is not None and int(b1_version[0]) >= 3
    cad_f = T / "cluster_ad_design_check_ALL_custom.tsv"
    cad = read_tsv(cad_f) if cad_f.exists() else None
    enr_f = T / "neighbour_enrichment_all_edges.tsv"
    enr = read_tsv(enr_f) if enr_f.exists() else None

    def astro_row(o, analysis):
        if ac is None:
            return None
        x = ac[(ac["object"] == o) & (ac["analysis"] == analysis)]
        return x.iloc[0] if len(x) else None

    def dex(o, cv):
        """Excess over the design-fixed null, in percentage points."""
        return (dget(o, cv, "r2") - dget(o, cv, "null_mean")) * 100

    def dfull(o, cv):
        return f"{OBJ_TXT[o]} {f_num(dex(o, cv), 1, True)} points, {pv(dget(o, cv))}, {pv(dget(o, cv, 'q'), 'q')}"

    pmi_d = dsig("pmi_flag")
    pmi_dq = dsig("pmi_flag", q=True)
    ad_d = dsig("AD_vs_Control")
    cond_d = dsig("condition")
    age_d = dsig("age")
    all_custom_other = [cv for cv in ("age", "age_flag", "pmi_flag", "pmi", "apoe4", "sex")
                        if "ALL_custom" in dsig(cv)]
    sexp_d = [dget(o, "sex") for o in OBJECTS]
    apoep_d = [dget(o, "apoe4") for o in OBJECTS]

    # GSE263468 in ALL: is age, or PMI, aligned with condition? (B1 v2 §4 and §8)
    g63 = df_[(df_["study"] == "GSE263468") & (df_["cells_ALL_custom"] > 0) & df_["condition"].isin(["AD", "Control"])]
    g63_age = g63.groupby("condition")["age"].median()
    g63_age_hi = g63.groupby("condition")["age_flag_ALL"].apply(lambda s: (s == "ge_median").sum())
    g63_pmi_hi = g63.groupby("condition")["pmi_flag_ALL"].apply(lambda s: (s == "ge_median").sum())
    g63_n = g63.groupby("condition").size()
    age_txt = (f"GSE263468's AD donors are older (median {f_num(g63_age['AD'], 1)} against "
               f"{f_num(g63_age['Control'], 1)} years; {g63_age_hi['AD']} of {g63_n['AD']} AD donors and "
               f"{g63_age_hi['Control']} of {g63_n['Control']} controls at or above the pool's age median)")
    pmi_txt = (f"{g63_pmi_hi['AD']} of {g63_n['AD']} AD donors and {g63_pmi_hi['Control']} of {g63_n['Control']} "
               f"controls of GSE263468 are at or above the PMI median")
    # APOE ε4 and disease in excGSE263468
    ap = exc_d[exc_d["apoe4_flag"].notna() & exc_d["condition"].isin(["AD", "Control"])]
    ap_ctrl = ap[ap["condition"] == "Control"].groupby("study")["apoe4_flag"].apply(
        lambda s: f"{(s == 'e4_carrier').sum()} of {len(s)}")
    # neighbour statistics with the design fixed (B1 v2, step 08)
    if nb is not None:
        nbd = nb[nb["covariate"].isin(GROUP_COVS)]
        nb_both = nbd[nbd["both"]]
        nb_mix = nbd[nbd["mix_only"]]
        has_comb = nbd["p_comb"].notna().any()
        nb_comb = nbd[nbd["p_comb"] <= ALPHA] if has_comb else nb_both
        nb_prim = nb_comb  # the primary neighbour result: combined p (B1 v3), or both statistics (v2)
        nb_enr_only = nbd[(nbd["p_design_enrichment"] <= ALPHA) & ~(nbd["p_design_mixing"] <= ALPHA)]

        def nbr(o, cv):
            x = nb[(nb["object"] == o) & (nb["covariate"] == cv)]
            return x.iloc[0] if len(x) else None
        apoe_nb = nb_prim[nb_prim["covariate"] == "apoe4"]
        sex_nb = nbr("ALL_custom", "sex")
        ad_nb_both = nb_prim[nb_prim["covariate"] == "AD_vs_Control"]
        ad_nb_mix = nb_mix[nb_mix["covariate"] == "AD_vs_Control"]
        age_nb = nb_prim[nb_prim["covariate"] == "age_flag"]
        pmi_nb = nb_prim[nb_prim["covariate"] == PMIF]

        def cp(o, cv):
            r_ = nbr(o, cv)
            return f"{OBJ_TXT[o]} {pv(r_['p_comb'])}" if r_ is not None else OBJ_TXT[o]
    # the cluster table as B1 version 2 classifies it
    cls_v2 = v2_class(d).map(lambda k: V2_LABEL.get(k, k))
    by_v2 = cls_v2.value_counts()
    qc_v2 = d[v2_class(d) == "QC artefact, two donors"]
    exc_rows = d[d.get("passed_via_parent_group_exception", pd.Series(False, index=d.index)).astype(str).str.lower()
                 == "true"] if "passed_via_parent_group_exception" in d.columns else d.iloc[0:0]
    small_rows = d[d["below_100_nuclei"].astype(str).str.lower() == "true"] if "below_100_nuclei" in d.columns \
        else d[d["n_cells"] < 100]
    # Lamp5 and the low-quality cluster (B1 v2, step 09)
    lamp = low = None
    if cad is not None:
        des = cad[cad["scheme"].astype(str).str.startswith("design: unit")]
        b1s = cad[cad["scheme"].astype(str).str.startswith("B1:")]
        for cl, maj in des[["cluster", "majority_class"]].itertuples(index=False):
            dd = des[des["cluster"] == cl].iloc[0]
            per_st = [(m.group(1), float(m.group(2))) for m in
                      re.finditer(r"(GSE\d+) ([+-][\d.]+)", str(dd["per_study"]))]
            sub = cad[cad["cluster"] == cl]
            loso = sub[sub["scheme"].astype(str).str.startswith("design, leave out")]
            alone = sub[sub["scheme"].astype(str).str.endswith(" only")].copy()
            alone["study"] = alone["scheme"].str.extract(r"(GSE\d+)")[0]
            info = {"cluster": cl, "maj": maj, "diff": dd["diff_AD_minus_Control"], "p": dd["p"],
                    "per": per_st, "loso_max": loso["p"].max(), "alone": alone,
                    "v1": b1s[b1s["cluster"] == cl].iloc[0] if len(b1s[b1s["cluster"] == cl]) else None}
            if maj == "Inh":
                lamp = info
            else:
                low = info
    lamp_lab = None
    if lamp is not None:
        x = cc[(cc["object"] == "ALL_custom") & (cc["cluster"] == lamp["cluster"])]
        lamp_lab = (x["team_label"].iloc[0], int(x["n_cells"].iloc[0])) if len(x) else (str(lamp["cluster"]), 0)
        lamp_g63_share = (x["study_top_share"].iloc[0] if len(x) and x["study_top"].iloc[0] == "GSE263468"
                          else np.nan)
        # the same population in the other objects: ALL fable5.1's best match, and the excGSE263468 inhibitory
        # cluster with the largest AD shift in custom, followed to fable5.1 and ClawBio
        same = []
        mm = match[(match["object"] == "ALL_custom") & (match["cluster"] == lamp["cluster"])]
        for r in mm.itertuples():
            same.append((r.other_object, r.best_match, r.jaccard))
        ex = tests[(tests["object"] == "EXC_custom") & (tests["majority_class"] == "Inh") &
                   (tests["covariate"] == "AD_vs_Control") & (tests["diff_prop_a_minus_b"] > 0)].sort_values(
            "diff_prop_a_minus_b", ascending=False)
        if len(ex):
            cu = ex.iloc[0]["cluster"]
            same.append(("EXC_custom", cu, np.nan))
            for r in match[(match["object"] == "EXC_custom") & (match["cluster"] == cu)].itertuples():
                same.append((r.other_object, r.best_match, r.jaccard))
        same_txt = []
        for o, cl, jac in same:
            t_ = tests[(tests["object"] == o) & (tests["cluster"] == cl) & (tests["covariate"] == "AD_vs_Control")]
            if len(t_):
                same_txt.append(f"{OBJ_TXT[o]} {cl} ({f_num(t_['diff_prop_a_minus_b'].iloc[0] * 100, 1, True)} "
                                f"points, {pv(t_['p_perm'].iloc[0])}"
                                + (f"; Jaccard {f_num(jac, 2)}" if np.isfinite(jac) else "") + ")")
    n_cluster_tests = len(tests)
    ad_tests = tests[tests["covariate"] == "AD_vs_Control"]
    n_ad_obj = int((ad_tests["object"] == "ALL_custom").sum())
    fw_obj = fw_all = sign_p = np.nan
    inh_other = pd.DataFrame()
    if lamp is not None:
        fw_obj = min(1.0, n_ad_obj * lamp["p"])
        fw_all = min(1.0, len(ad_tests) * lamp["p"])
        signs = [v for _, v in lamp["per"]]
        if signs and (all(v > 0 for v in signs) or all(v < 0 for v in signs)):
            sign_p = min(1.0, 2 * 0.5 ** len(signs))
        inh_other = ad_tests[(ad_tests["object"] == "ALL_custom") & (ad_tests["majority_class"] == "Inh") &
                             (ad_tests["cluster"] != lamp["cluster"]) & (ad_tests["p_perm"] <= 0.1)].merge(
            cc[["object", "cluster", "team_label"]], on=["object", "cluster"], how="left").sort_values(
            "diff_prop_a_minus_b")

    # ---------------------------------------------------------------- intro
    L.append(
        f"B1 asked which metadata variables structure each team's embedding and clustering, how strongly, and which "
        f"clusters a single metadata value defines. It worked on the teams' own objects: the excGSE263468 pool from "
        f"all three teams ({pool_donors(EXC)}) and the ALL pool from custom and fable5.1 "
        f"({pool_donors(ALL)}). "
        f"The ClawBio ALL object did not exist when B1 ran, and is not covered. Everything here uses the teams' "
        f"embeddings, clusters and labels, which were made with knowledge of the design: these are not blind "
        f"analyses. Methods in brief are in section 2; B1's `methods.md` has the detail."
        + (f" This section follows B1's report version {b1_version[0]} ({b1_version[1]}), which applies the "
           f"independent statistical review; B1's §0 lists every change from version 1, which is kept under "
           f"`superseded/`. All figures here are drawn by the report's own script from B1's corrected tables, not "
           f"copied from B1's `figures/`, which still show the version-1 null." if v2 else ""))

    # ---------------------------------------------------------------- in short
    L.append("**In short.**")
    bl = [f"The donor is the largest structure in every embedding ({V['donor_range']}% of the within-class "
          f"variance), and the NeuN sort does not move nuclei of the same class within a donor. Study remains at "
          f"{V['study_range']} after integration, against {V['study_pre_range']} before it. How much donor and "
          f"study remain depends on how each team integrated."]
    if have_d:
        bl.append(
            f"With batch and library design held fixed (the corrected null), the four-level condition exceeds the "
            f"null in {nw(len(cond_d))} objects ({words_list([OBJ_TXT[o] for o in cond_d])})"
            + (", and in excGSE263468 custom that is the GSE303823 dementia-neuron artefact cluster" if "EXC_custom"
               in cond_d else "")
            + f". AD against control exceeds it on variance only in {words_list([dfull(o, 'AD_vs_Control') for o in ad_d])}"
            + (f", and there it is not separable from age: {age_txt}" if ad_d == ["ALL_custom"] else "")
            + (f"; in neighbourhoods it exceeds the null in {words_list([cp(o, 'AD_vs_Control') for o in ad_nb_both['object']])}"
               f" and in no fable5.1 or ClawBio object, so custom's lighter integration keeps a small AD signal and "
               f"the others do not" if nb is not None and len(ad_nb_both) and has_comb else "") + ".")
        bl.append(
            f"The PMI median split exceeds the null on p in {words_list([OBJ_TXT[o] for o in pmi_d])} "
            f"({'; '.join(f'{pv(dget(o, chr(112) * 0 + PMIF))}' for o in pmi_d)}), but BH q is "
            f"{f_range([dget(o, PMIF, 'q') for o in pmi_d], 3)}, so under the summary's rule (p and q < 0.05) the "
            f"verdict is **no detectable effect** for the embedding. B1 reads it as a post-mortem axis of the ALL "
            f"pool, separate from disease ({pmi_txt})"
            + (f"; neighbourhoods support it in {words_list([cp(o, PMIF) for o in pmi_nb['object']])}" if nb is not None
               and len(pmi_nb) else "")
            + (", and B1 version 3 calls it a candidate axis" if v3 else "") + ".")
    bl.append(
        f"Sex and APOE ε4 explain no variance beyond the null anywhere."
        + (f" In neighbourhoods (B1's combined neighbour test, version 3), sex in ALL custom is a **local "
           f"neighbourhood signal, not a variance axis** ({pv(sex_nb['p_comb'])}); APOE ε4 exceeds the null in "
           f"{words_list([cp(o, 'apoe4') for o in apoe_nb['object']])} but cannot be told from disease (no control "
           f"carries ε4 in {words_list(list(ap_ctrl[ap_ctrl.str.startswith('0 ')].index))}); the age split in "
           f"{words_list([cp(o, 'age_flag') for o in age_nb['object']])}. Of the {len(nbd)} donor-level neighbour "
           f"tests, {len(nb_comb)} exceed the null by the combined test, {nw(len(nb_both))} by version 2's stricter "
           f"rule requiring both statistics." if nb is not None and sex_nb is not None and has_comb else ""))
    bl.append(
        f"Chemistry and region structure nuclei of the same GSE263468 donor (ALL pool, both teams), at "
        f"{f_range([h * 100 for h in half], 0)}% of the size version 1 stated once each is tested with the other "
        f"held fixed; in excGSE263468 they, and the sort, are constant within every study and not separable from "
        f"study." if half else
        "Chemistry and region structure nuclei of the same GSE263468 donor (ALL pool, both teams).")
    bl.append(
        f"{n_def} clusters are defined by one metadata value under B1's rule, whose thresholds were tuned on these "
        f"data. None is defined by AD against control, sex, APOE or age"
        + (f", which is what chance gives ({f_range(crn['null_mean_after_nesting'], 1)} such clusters per object)"
           if crn is not None else "")
        + ". The cluster version 1 listed as defined by the PMI split is a two-donor quality-control artefact.")
    if lamp is not None:
        bl.append(
            f"Among B1's {n_cluster_tests} donor-level cluster tests, the strongest AD association is ALL custom "
            f"cluster {lamp['cluster']} ({lamp_lab[0]} interneurons): {f_num(lamp['diff'] * 100, 1, True)} points of AD "
            f"donors' inhibitory neurons with the design held fixed ({pv(lamp['p'])}; about {f_p(fw_obj)} after "
            f"selection within the object, about {f_p(fw_all)} across objects). It is a **credible post hoc "
            f"candidate**, weakest in GSE263468, where most of the data are, and as likely relative sparing as a "
            f"gain, since Vip and Sst shares fall. The astrocyte GFAP-high shift is a weak, unreplicated candidate; "
            f"B3 (section 5) tests both as composition.")
    L.append("\n".join(f"- {b}" for b in bl))

    # ---------------------------------------------------------------- 3.1 variance
    L.append("## How strongly each covariate structures the embedding")
    L.append(
        "B1 measures, for each covariate, the share of the embedding's variance it explains *within broad cell "
        "class*: cell-type-adjusted principal component regression (the scIB definition) on the representation each "
        "team built its neighbour graph and clusters on (Harmony PCA for custom and fable5.1, scVI for ClawBio). "
        "Adjusting for class removes 'the covariate changes the cell-type mix' and keeps 'the covariate moves nuclei "
        "of the same type'. "
        + ("**The null holds the design fixed** (B1 version 2, adopting the review's correction): the variance is "
           "computed inside study × batch × chemistry × region × sort cells, donors are permuted within study × "
           "batch, and chemistry, region and sort are each tested with the other two held fixed. Version 1 permuted "
           "donors across all of a study, which treated them as exchangeable although batch and library design "
           "differ by group (in GSE327289 every AD donor was sequenced in one batch; in GSE263468 donors' "
           "libraries differ in chemistry, region and sort mix, differently by condition). "
           if have_d else "The null permutes donors within study and libraries within donor. ")
        + "A covariate constant within every study of a pool has no valid null: it is **not separable from study**. "
          "Donor and library are the units of replication, study is the top of the design, and per-nucleus quality "
          "measures have effect sizes only. B1 calls a result beyond the null at p ≤ 0.05 and shows BH q within "
          "object; the report's summary requires both p and q < 0.05. {{fig:structure-ranking}} and "
          "{{tab:structure-ranking}} show the result; the table also gives version 1's p-values for comparison.")
    L.append(
        f"**Donor, depth and study.** Within cell class, donor explains {per_obj('donor', EXC)} of the variance in "
        f"the excGSE263468 objects and {per_obj('donor', ALL)} in ALL; library, the unit nested in donor, "
        + ("as much or slightly more in each object" if lib_ge else f"{pc_range(lib['r2_within_class'])}")
        + f". Study explains {per_obj('study', EXC)} in excGSE263468 and {per_obj('study', ALL)} in ALL, against "
          f"{V['study_pre_range']} in the unintegrated PCA of the same objects (B1 `integration_effect.tsv`). For "
          f"scale, broad cell class explains {V['class_range']} of the total variance."
        + (f" Nuclear depth (genes per nucleus) explains {pc_range(g('qc_n_genes')['r2_within_class'])} within class, "
           f"but that mixes differences between libraries and studies with per-nucleus depth; within class and "
           f"library it explains {', '.join(f'{OBJ_TXT[o]} {pc(depth_lib[o])}' for o in OBJECTS if o in depth_lib)}"
           f" (the review's rerun, `B1_checks/rv_perm_all_objects.tsv`): above donor in fable5.1, under half the "
           f"within-class figure in ClawBio. Within a class, gene count also tracks subtype, so not all of it is "
           f"technical." if depth_lib else ""))
    if have_d:
        L.append(
            f"**Donor-level covariates, design held fixed.** "
            f"*Condition (4 levels):* {words_list([dfull(o, 'condition') for o in cond_d])}; within the null in "
            f"{words_list([OBJ_TXT[o] for o in OBJECTS if o not in cond_d])}. Version 1 had found it in "
            f"{nw(len(cond_sig))} objects."
            + (" In excGSE263468 custom the signal is the GSE303823 DLB/PDD neuron cluster, an artefact of one study's "
               "non-AD dementia donors (below)." if "EXC_custom" in cond_d else "")
            + f" *AD against control:* {words_list([dfull(o, 'AD_vs_Control') for o in ad_d])}; elsewhere "
              f"{', '.join(f'{OBJ_TXT[o]} {pv(dget(o, PADC))}' for o in OBJECTS if o not in ad_d)}."
            + (f" In ALL custom {words_list([f'{r.study} gives {r.share * 100:.0f}%' for r in ssb.head(2).itertuples()])} "
               f"of its sum of squares (the review's decomposition)" if ssb is not None else "")
            + (f", and {age_txt}, so disease and age cannot be separated there (numeric age: "
               f"{dfull('ALL_custom', 'age')})" if ad_d == ["ALL_custom"] else "")
            + f". *PMI median split:* {words_list([dfull(o, PMIF) for o in pmi_d])}; within the null in excGSE263468. "
              f"Numeric PMI stays within its null everywhere. In the ALL pool PMI is recorded for "
              f"{words_list(sorted(df_[(df_['cells_ALL_custom'] > 0) & df_['pmi_h'].notna()]['study'].unique()))} "
              f"only. The review read PMI, age and AD as one inseparable GSE263468 axis; B1 disagrees for PMI, because "
              f"{pmi_txt}, unlike age. *Sex* (p {f_range(sexp_d, 2)}) and *APOE ε4* (p {f_range(apoep_d, 2)}) are "
              f"within the null in every object; so is the age split.")
    if lib_part:
        L.append(
            "**Library-level covariates inside GSE263468 donors (ALL only).** Chemistry, region and sort vary together "
            "inside these donors, so each is now tested with the other two held fixed: "
            + "; ".join(f"{OBJ_TXT[o]} {COV_TXT[cv]} {pc(v[0], 2)} against a null mean of {pc(v[1], 2)} "
                        f"({pv(dget(o, cv))}; version 1: {pc(v[2], 2)})" for (o, cv), v in lib_part.items())
            + f". Both remain beyond the null, at {f_range([h * 100 for h in half], 0)}% of the size version 1 stated. "
              f"The sort does not: {'; '.join(f'{OBJ_TXT[o]} {pv(dget(o, SORT))}' for o in ALL)}. The sort changes "
              f"which cells are captured, not where a captured cell of a given class sits. Chemistry and region are "
              f"{f_range(chem_ratio_d, 0)} times larger in custom than in fable5.1, a description rather than a "
              f"calibrated comparison, since the embeddings differ in size and construction.")
    L.append(
        f"**Not separable from study.** In the {words_list(ns_pools)} pool, {V['not_separable_exc']} are constant "
        f"within every study, so they have no valid null and their within-class variance "
        f"({', '.join(f'{COV_LABEL[cv].lower()} {pc_range(ns[ns.covariate == cv].r2_within_class)}' for cv in ns_covs)}) "
        f"cannot be told apart from study. The within-class variance of within-study batch includes study, so its "
        f"size is mostly study's; inside study it adds {pc_range(g('batch_within_study')['r2_within_unit'])}.")
    L.append("{{insert:fig:structure-ranking}}")
    L.append("{{insert:tab:structure-ranking}}")

    # ---------------------------------------------------------------- neighbours
    if nb is not None:
        both_txt = words_list([f"{COV_TXT[r.covariate]} in {OBJ_TXT[r.object]}" for r in nb_both.itertuples()])
        dl = enr[enr["covariate"] == "donor"]["enrichment"] if enr is not None else None
        sl = enr[enr["covariate"] == "study"]["enrichment"] if enr is not None else None
        L.append(
            "**Neighbourhoods** ({{fig:structure-mixing}}). On each team's own neighbour graph, among neighbours of "
            "the same class, B1 computes two statistics with the design held fixed (its step 08): the mixing ratio "
            "(share of neighbours with a different value, relative to chance) and the same-value enrichment (share "
            "with the same value, relative to chance). They are two normalisations of one quantity. "
            + ("**The primary neighbour result is now their valid combination, twice the smaller of the two "
               "p-values** (B1 version 3, `p_combined`); version 2's stricter rule, requiring both statistics, is "
               "reported beside it. Variance remains the primary test overall. " if has_comb else
               "**A neighbour result counts only when both exceed their null.** ")
            + (f"To compare covariates, enrichment is used, because the mixing ratio compresses covariates with many "
               f"values: same-donor neighbours are {f_range(dl, 1)} times their chance rate and same-study neighbours "
               f"{f_range(sl, 1)} times, which puts donor first, as the variance does. " if dl is not None else "")
            + (f"Of {len(nbd)} donor-level tests, {len(nb_comb)} exceed the null by the combined test and "
               f"{nw(len(nb_both))} pass both statistics; in every disagreement it is the mixing ratio alone that "
               f"exceeds its null. By covariate: "
               f"*AD against control* in {words_list([cp(o, 'AD_vs_Control') for o in ad_nb_both['object']])}, not in "
               f"{words_list([cp(o, 'AD_vs_Control') for o in OBJECTS if o not in set(ad_nb_both['object'])])}"
               + (f" (in ClawBio both statistics are below 0.05 separately, but not their combination)"
                  if "EXC_clawbio" in set(nb_both[nb_both.covariate == 'AD_vs_Control']['object']) and
                  "EXC_clawbio" not in set(ad_nb_both['object']) else "")
               + f"; *condition* in {words_list([cp(o, 'condition') for o in nb_comb[nb_comb.covariate == 'condition']['object']])}; "
               f"*the age split* in {words_list([cp(o, 'age_flag') for o in age_nb['object']])}, collinear with AD in "
               f"GSE263468; *the PMI split* in {words_list([cp(o, PMIF) for o in pmi_nb['object']])}; *APOE ε4* in "
               f"{words_list([cp(o, 'apoe4') for o in apoe_nb['object']])}, confounded with disease (no control "
               f"carries ε4 in {words_list([f'{s_} ({v_} controls)' for s_, v_ in ap_ctrl.items() if v_.startswith('0 ')])}); "
               f"*sex* in ALL custom only ({pv(sex_nb['p_comb'])}; mixing {pv(sex_nb['p_design_mixing'])}, enrichment "
               f"{pv(sex_nb['p_design_enrichment'])}, variance {pv(dget('ALL_custom', 'sex'))}): a local "
               f"neighbourhood signal, not a variance axis. chrY genes are among every team's highly variable genes "
               f"(B1 `hvg_sex_genes.tsv`), a plausible source. " if has_comb else "")
            + "For the sort in ALL, same-class nuclei of a donor's NeuN+ and all-nuclei libraries mix at "
            + f"{f_range(nb[(nb.covariate == 'sort')]['value_mixing'], 2)} of chance, no less than the null: about as "
              "mixed as chance, and less segregated than region or chemistry.")
    L.append("{{insert:fig:structure-mixing}}")

    # ---------------------------------------------------------------- 3.2 clusters
    L.append("## Clusters that one metadata value defines")
    L.append(
        f"B1 calls a cluster (the team's resolution-1 Leiden clusters, {f_range(cc.groupby('object').size(), 0)} per "
        f"object) *defined* by a value when that value makes up at least 90% of its nuclei, the share expected from "
        f"the cluster's own cell classes is below 75%, and the value is recorded for at least half its nuclei; or "
        f"when one donor holds 90% of it, or two donors do. Each cluster gets one explanation, following the nesting "
        f"donor, study, design, donor-level covariate. **The thresholds were tuned on these data**: B1 tightened the "
        f"rule twice after seeing the results, once adding a 'parent-group' exception for some classes "
        f"({len(exc_rows)} of the defined clusters pass only through it). The rule has no minimum size "
        f"({len(small_rows)} defined clusters hold fewer than 100 nuclei). {{{{fig:structure-dominance}}}} shows every "
        f"cluster of every object; {{{{tab:structure-defined}}}} lists the {n_def} defined ones as B1 now "
        f"classifies them.")
    if crn is not None:
        bef = crn[["observed_pass_before_nesting", "null_mean_before_nesting"]]
        top = crn.sort_values("p_any_after_nesting_under_null", ascending=False).iloc[0]
        L.append(
            f"**What chance gives.** With sex, condition and APOE values permuted across donors within study (the "
            f"review's `B1_checks/cluster_rule_null.tsv`), the rule before nesting fires about as often as on the real "
            f"values (observed {f_range(bef['observed_pass_before_nesting'], 0)} clusters per object and covariate, "
            f"chance means {f_range(bef['null_mean_before_nesting'], 1)}), every hit inherited from a donor- or "
            f"study-specific cluster. After nesting, chance gives {f_range(crn['null_mean_after_nesting'], 1)} "
            f"defined clusters per object and covariate (at most a {pc(top['p_any_after_nesting_under_null'], 0)} "
            f"chance of at least one, {OBJ_TXT[top['object']]} {COV_TXT.get(top['covariate'], top['covariate'])}). "
            f"So 'no cluster is defined by AD, sex or APOE' is the chance result: the rule detects only near-exclusive "
            f"states, and weaker associations are tested at donor level (below). B1 agrees (its §8).")
    L.append(
        f"**What the table shows (measured, as B1 now classifies the clusters).** {n_def} clusters across the five objects "
        f"({', '.join(f'{OBJ_TXT[o]} {int(per.get(o, 0))}' for o in OBJECTS)}): "
        + ", ".join(f"{int(n)} {k}" for k, n in by_v2.items())
        + ". No cluster is defined by AD against control, by the four-level condition, by sex, by APOE ε4, by age or "
          "by PMI."
        + (" " + " ".join(
            f"{OBJ_TXT[r.object]} cluster {r.cluster} ({r.team_label}, {int(r.n_cells):,} nuclei), which version 1's "
            f"table listed as defined by {COV_TXT.get(r.covariate, r.covariate)}, is **a two-donor quality-control "
            f"artefact**: {r.top_study_share * 100:.0f}% of it is {r.top_study}, the one study of the pool with PMI, "
            + (f"and two short-PMI donors, {two_donors[1]} and {two_donors[3]}, supply {two_donors[0]}% of those "
               f"nuclei; " if two_donors else "")
            + f"it passed the rule only through the parent-group exception (its own class make-up predicts "
              f"{cc[(cc.object == r.object) & (cc.cluster == r.cluster)][r.covariate + '_expected_share'].iloc[0] * 100:.0f}% "
              f"against {r.share * 100:.1f}% observed). It is a study and donor effect, not a PMI one, and Table 3.2 "
              f"shows it as B1's `classification_final` column does (the `defined_by` column keeps version 1's "
              f"label as a record)." for r in qc_v2.itertuples()) if len(qc_v2) else "")
        + f" Within study, {nw(len(nonad))} of the study-defined clusters "
          f"({words_list([f'{OBJ_TXT[r.object]} {r.cluster}' for r in nonad.itertuples()])}) hold only GSE303823's "
          f"non-AD dementia donors.")
    L.append(
        "**B1's readings (interpretation, not measurement).** These are B1's inference from the composition, the QC "
        "medians and the teams' labels, not results of a test.")
    rd = [
        f"*One donor (or two):* artefact or that donor's own state, not a property of any group. Each is mostly one "
        f"team's own (best match in another team: Jaccard {f_range(dj_best['jaccard'], 2)})"
        + (f"; the exceptions are {words_list([f'{OBJ_TXT[r.object]} {r.cluster}' for r in hi_j.itertuples()])}, "
           f"which lie inside custom's GFAP-high astrocyte cluster (Jaccard {f_range(hi_j['jaccard'], 2)})"
           if len(hi_j) else "") + ".",
        f"*Ependymal nuclei of one GSE303823 donor* ({words_list([f'{OBJ_TXT[r.object]} {r.cluster}' for r in epend.itertuples()])}; "
        f"the top donor holds {pc_range(epend['share'], 0)}; Jaccard {f_range(ep_j, 2)} across teams): dissection "
        f"that included ventricle lining. The donor rule has no expectation check, and the class itself is mostly "
        f"this donor.",
        "*GSE303823's DLB/PDD neurons:* not separable from study and condition; likely artefact. They drive the "
        "condition result above. Not AD-related; a filter on non-AD dementia removes them.",
        "*GSE287652's entorhinal excitatory neurons, GSE327289's sorted vascular and immune nuclei:* not separable "
        "from study; plausibly regional biology or enrichment by the sort.",
        "*Region inside GSE263468 (ALL custom's visual-cortex L2/3 IT neurons) and frontal L4 IT neurons:* biology "
        "likely (areal identity), the first separable from study; the expectation is set at broad-class level, so "
        "the excess over what subtype abundance by area predicts is modest.",
        "*Chemistry splits (ClawBio's oligodendrocytes by 10x v3 against v2):* technical most likely.",
        "*Quality-control classes* (custom's doublet clusters, including the former 'PMI-defined' one): artefact.",
    ]
    L.append("\n".join(f"- {x}" for x in rd))
    L.append("{{insert:tab:structure-defined}}")
    L.append("{{insert:fig:structure-dominance}}")

    # ---------------------------------------------------------------- 3.3 teams
    has_teams = ("tab", "structure-teams") in NUMBERS
    ari, nmi, bca = f_range(a["ari_clusters"], 2), f_range(a["nmi_clusters"], 2), pc_range(a["broad_class_agreement"])
    V["ari_range"], V["nmi_range"], V["class_agree_range"] = ari, nmi, bca
    L.append("## Where the three teams agree and disagree")
    L.append(
        f"**They agree** on cell types (broad class agreement on shared nuclei {bca}"
        + (", {{tab:structure-teams}})" if has_teams else ", B1 `cross_team_agreement.tsv`)")
        + ", on the donor as the largest structure, on the sort not moving same-class nuclei, on sex and APOE "
          "explaining no variance beyond the null, on the artefact clusters (ependymal; GSE303823 DLB/PDD neurons "
          "where those donors are kept)"
        + (", and on the Lamp5 shift, seen in every object with the same sign, but in the same donors, so this is "
           "agreement between clusterings, not replication" if lamp is not None else "") + ".")
    L.append(
        f"**They disagree on how much donor and study remain**: donor explains {per_obj('donor', EXC)} of the "
        f"within-class variance in excGSE263468, study {per_obj('study', EXC)}. fable5.1 integrated by sample, "
        f"custom by study-chemistry batch, ClawBio by library with scVI on the genes all six studies share. "
        f"**On whether disease structures the embedding**: on variance, AD against control only in "
        f"{words_list([OBJ_TXT[o] for o in ad_d]) if have_d else V['ad_sig_teams']}"
        + (f"; in neighbourhoods in {words_list([OBJ_TXT[o] for o in ad_nb_both['object']])}" if nb is not None
           and len(ad_nb_both) else "")
        + (". One picture: custom's lighter integration keeps a small AD signal, and fable5.1's and ClawBio's do "
           "not" if nb is not None and set(ad_nb_both["object"]) <= {"EXC_custom", "ALL_custom"} and len(ad_nb_both)
           else "")
        + (f"; fable5.1's ALL object shows the four-level condition and the PMI split in neighbourhoods" if nb is not
           None and len(nb_prim[(nb_prim.object == 'ALL_fable') & nb_prim.covariate.isin(['condition', PMIF])]) == 2
           else "")
        + f". The embeddings alone cannot say which integration is right. **On which clusters exist**: the resolution-1 "
          f"clusterings agree only moderately (ARI {ari}, NMI {nmi} on shared nuclei); the donor-defined clusters "
          f"are each team's own, ClawBio alone splits oligodendrocytes by chemistry, custom and fable5.1 alone "
          f"split astrocytes in two.")
    if has_teams:
        L.append("{{insert:tab:structure-teams}}")

    # ---------------------------------------------------------------- 3.4 donor-level AD associations
    L.append("## Donor-level associations with AD")
    L.append(
        f"No cluster is defined by AD, which is the question the rule asks. The weaker question, whether AD donors "
        f"have a larger share of their nuclei of a class in a given cluster, B1 tests per donor, within study, with "
        f"labels permuted within study (`cluster_donor_level_tests_all.tsv`). There are {n_cluster_tests} such tests "
        f"across the five objects, so any cluster singled out is post hoc.")
    if lamp is not None:
        al = lamp["alone"]
        g63a = al[al["study"] == "GSE263468"]
        v1r = lamp["v1"]
        L.append(
            f"**ALL custom cluster {lamp['cluster']}, {lamp_lab[0]} interneurons ({lamp_lab[1]:,} nuclei): the "
            f"strongest AD association, a credible post hoc candidate.** With the design held fixed (B1 step 09, "
            f"`cluster_ad_design_check_ALL_custom.tsv`, 4,999 permutations), AD donors have "
            f"{f_num(lamp['diff'] * 100, 1, True)} points more of their inhibitory neurons in it ({pv(lamp['p'])}"
            + (f"; version 1: {f_num(v1r['diff_AD_minus_Control'] * 100, 1, True)} points, {pv(v1r['p'])}" if v1r is not None else "")
            + f"). The shift is positive in each of the {nw(len(lamp['per']))} studies with both groups "
              f"({f_range([v * 100 for _, v in lamp['per']], 1, True)} points), and leaving out any one study keeps "
              f"p ≤ {f_p(lamp['loso_max'])}"
            + f". The same population appears in the other objects with the same sign: "
              f"{words_list(same_txt)}; but these are the same donors, so that is agreement between clusterings, not "
              f"replication. **How strong it is after selection** (B1 version 3, from the review's follow-up): it was "
              f"picked as one of the two smallest AD p-values among {n_cluster_tests} cluster tests, "
              f"{len(ad_tests)} of them AD against control ({n_ad_obj} in ALL custom). A Bonferroni bound over ALL "
              f"custom's {n_ad_obj} gives about {f_p(fw_obj)}, and over all {len(ad_tests)} about {f_p(fw_all)}, "
              f"which is conservative because the objects re-cluster the same donors. It is **weakest where most of "
              f"the data are**"
            + (f": GSE263468, {pc(lamp_g63_share, 0)} of the cluster's nuclei, gives "
               f"{f_num(g63a['diff_AD_minus_Control'].iloc[0] * 100, 1, True)} points ({pv(g63a['p'].iloc[0])})"
               if len(g63a) else "")
            + (f"; {nw(len(lamp['per']))} of {nw(len(lamp['per']))} studies positive is a sign-test p of "
               f"{f_p(sign_p)}, partly implied by selecting on the pooled sign" if np.isfinite(sign_p) else "")
            + ". **Shares sum to one:** "
            + (f"in the same object, the shares of the other inhibitory types shift too "
               f"({'; '.join(f'{r.team_label} {f_num(r.diff_prop_a_minus_b * 100, 1, True)} points, {pv(r.p_perm)}' for r in inh_other.itertuples())}; "
               f"version-1 scheme): Vip and Sst fall while Pvalb rises, so " if len(inh_other) else "")
            + "relative sparing of Lamp5 is at least as likely as a gain, given fewer GABAergic neurons in AD (section "
              "5) and the well-replicated loss of Sst neurons. A credible candidate, not a finding. B3 (section 5) can "
              "test the inhibitory composition as a whole.")
        b3_note = b3_lamp5_note(n_ad_obj)
        if b3_note:
            L.append(b3_note)
    if low is not None:
        al = low["alone"]
        L.append(
            f"**ALL custom cluster {low['cluster']}, low-quality/mixed nuclei**, had the other version-1 association "
            f"at q < 0.05. With the design held fixed it disappears ({f_num(low['diff'] * 100, 1, True)} points, "
            f"{pv(low['p'])}), and its sign differs between studies ("
            + "; ".join(f"{r.study} {f_num(r.diff_AD_minus_Control * 100, 1, True)} points, {pv(r.p)}"
                        for r in al[al["diff_AD_minus_Control"].abs() > 0].itertuples())
            + "). B1 reads it as library quality, not AD.")
    if len(astro) >= 2:
        o1, o2 = [o for o in EXC if o in astro][:2]
        r1, r2_ = astro[o1], astro[o2]
        V["astro_custom"] = f"+{r1['diff_prop_a_minus_b'] * 100:.0f} percentage points"
        V["astro_fable"] = f"+{r2_['diff_prop_a_minus_b'] * 100:.0f} percentage points"
        mm = match[(match["object"] == o1) & (match["cluster"] == r1["cluster"]) & (match["other_object"] == o2)]
        jac = mm["jaccard"].iloc[0] if len(mm) else np.nan
        L.append(
            f"**The astrocyte GFAP-high shift: a weak, unreplicated candidate.** In excGSE263468, custom and fable5.1 "
            f"each split astrocytes into a protoplasmic and a GFAP-high cluster (Jaccard {f_num(jac, 2)} between the "
            f"GFAP-high ones), and AD donors have more of their astrocytes in the GFAP-high one: custom "
            f"{f_num(r1['diff_prop_a_minus_b'] * 100, 0, True)} points ({pv(r1['p_perm'])}, {pv(r1['q_bh'], 'q')}), "
            f"fable5.1 {f_num(r2_['diff_prop_a_minus_b'] * 100, 0, True)} points ({pv(r2_['p_perm'])}, "
            f"{pv(r2_['q_bh'], 'q')}). B1 and the review agree on why it is weak:")
        if ac is not None and apd is not None:
            both = apd.dropna(subset=["prop_hi_custom", "prop_hi_fable"])
            r_p = both["prop_hi_custom"].corr(both["prop_hi_fable"])
            lo = ac[ac["analysis"].astype(str).str.startswith("leave out ")].copy()
            lo["study"] = lo["analysis"].str.replace("leave out ", "", regex=False)
            lo_c, lo_f = lo[lo["object"] == o1], lo[lo["object"] == o2]
            lo_c_fail = lo_c[lo_c["p"] >= ALPHA]
            adj = {o: astro_row(o, "OLS prop ~ study + AD + oligo_frac") for o in (o1, o2)}
            whole = apd[(apd["cond"] == "AD") & (apd["prop_hi_custom"] >= 0.98)]
            claw_n = int((acl["object"] == "EXC_clawbio").sum())
            items = [
                f"the two teams' tests use the same donors (per-donor GFAP-high shares correlate at r = "
                f"{f_num(r_p, 2)}, {len(both)} donors), so their agreement is not replication;",
                f"custom's version loses p < 0.05 without "
                f"{words_list([f'{r.study} (p = {f_p(r.p)})' for r in lo_c_fail.itertuples()])} (fable5.1's stays at "
                f"p ≤ {f_p(lo_f['p'].max())}), and its GFAP-high cluster absorbs {nw(len(whole))} AD donors whole "
                f"(at least 98% of their astrocytes);",
                (f"both versions partly track the donor's oligodendrocyte share, a dissection proxy: adjusted for it, "
                 f"{'; '.join(f'{OBJ_TEAM[o]} {adj[o][chr(100) + chr(105) + chr(102) + chr(102)] * 100:+.1f} points ({pv(adj[o][chr(112)])})' for o in (o1, o2))};"
                 if all(v is not None for v in adj.values()) else ""),
                (f"in GSE263468's {indep[0]} independent donors the shift is {indep[3]} points (p = {indep[4]}; the "
                 f"review's exploratory test at a finer resolution, reported in its text only);" if indep else ""),
                f"ClawBio keeps one large astrocyte cluster and {nw(claw_n - 1)} small ones, none with an AD shift "
                f"(p ≥ {f_p(tests[(tests.object == 'EXC_clawbio') & (tests.majority_class == 'Astro') & (tests.covariate == 'AD_vs_Control')]['p_perm'].min())}); "
                f"neither ALL clustering splits astrocytes.",
            ]
            L.append("\n".join(f"- {x}" for x in items if x))
    L.append(f"No cluster shows a sex association below q = {f_p(sex_q_min)}.")

    # ---------------------------------------------------------------- 3.5 umap
    L.append("## The teams' embeddings, as pictures")
    L.append(
        "{{fig:structure-umap}} shows the three teams' UMAPs of the excGSE263468 pool coloured by donor, study, "
        "condition and sex. It is there to orient the reader. Distances and apparent separations in a UMAP are not "
        "measurements, and nothing in this section is concluded from it.")
    L.append("{{insert:fig:structure-umap}}")

    # ---------------------------------------------------------------- 3.6 caveats
    L.append("## What was not covered, and what to keep in mind")
    cav = [
        "**Not covered.** The ClawBio ALL object (absent when B1 ran). A donor-weighted variance test (the statistic "
        "is cell-weighted, so donors with many nuclei count more). kBET, silhouette by covariate and gene-level "
        "variance partitioning (reasons in B1's `methods.md`). No re-embedding or re-clustering: that is section 4.",
        f"**Cross-check.** ClawBio PR #542's scIB re-implementation (cell-type-adjusted iLISI on 30,000 nuclei per "
        f"object; B1 `pr542_cross_check.tsv`) puts donor among the least-mixed covariates (scaled CiLISI "
        f"{f_range(pr[pr.covariate == 'donor'].cilisi_scaled, 2)}); it used version 1's scheme and is descriptive.",
        "**The classes come from the teams' labels**, made from the same clusters. Adjusting for them removes "
        "composition, and also any covariate effect large enough to have changed a cluster's label.",
        f"**Thin and collinear covariates.** In excGSE263468, PMI is recorded for {recorded('pmi_h')}, age for "
        f"{recorded('age')} and APOE for {recorded('apoe4_flag')}: tests of these speak for those studies only. In "
        f"GSE263468 age is collinear with AD; in GSE243292 and GSE327289 APOE ε4 is (no control carrier). In "
        f"GSE327289 every AD donor and every non-AD dementia donor sit in different sequencing batches, so AD against "
        f"control should be made within the AD Progression batch or with batch in the model (B1 `donor_flags.tsv`, "
        f"column `batch`).",
        f"**Multiplicity.** Each object has {f_range(tested.groupby('object').size(), 0)} covariates with a "
        f"permutation null; BH q within object is in the table file of {{{{tab:structure-ranking}}}}. The cluster "
        f"thresholds and the Lamp5 result are provisional (B1 §7).",
    ]
    L.append("\n".join(f"- {x}" for x in cav))

    # ---------------------------------------------------------------- checks
    rev = sorted(REVIEW_DIR.glob("B1*review*.md")) if REVIEW_DIR.exists() else []
    if v2:
        L.append(
            "**Checked against B1's tables.** Every number above is computed from B1's tables (and, where marked, "
            "the review's). The discrepancies this section found between B1's version-1 report and its tables (the "
            "PMI-defined cluster, the claim that neighbour mixing agrees with the ranking, the one-donor clusters "
            "without counterparts, ClawBio's single astrocyte cluster, two omitted AD associations) are all "
            "corrected in version 2. The numbers of B1's current version used here agree with its tables. Custom "
            "excGSE263468 cluster 4 keeps its version-1 label (PMI-defined) in the `defined_by` column of "
            "`clusters_defined_by_metadata.tsv` as a record; B1's `classification_final` column marks it as a "
            "two-donor quality-control artefact, and Table 3.2 uses that column.")
    else:
        L.append("**Checked against B1's tables.** Every number above is computed from B1's tables.")

    # ---------------------------------------------------------------- review and reply
    if rev:
        L.append(
            "::: {.callout}\n**Independent statistical review of B1** "
            f"(`analyses/review/{rev[0].name}`, checks in `analyses/review/B1_checks/`). "
            + (f"Verdict on version 1: *{review_verdict[0]}* " if review_verdict else "")
            + "Every R² and permutation p in B1's version-1 tables reproduced exactly. Its corrections (a null that "
              "holds the design fixed; the neighbour statistics; the astrocyte shift as a candidate; chemistry and "
              "region at about half the size; the cluster rule's chance calibration and tuning; the PMI cluster as a "
              "quality-control artefact; metadata facts other sections rely on: GSE243292's XIST is measured, "
              "GSE327289's AD against control is confounded with batch, and the condition field differs between "
              "objects, so `donor_flags.tsv` should be used) were applied in B1's version 2."
            + (f"\n\n**Follow-up on version 2** (the review's addendum): *{followup_verdict[0]}* The two corrections "
               "were that the 'both neighbour statistics' rule, chosen after the disagreement was seen, should give "
               "way to a valid combination of the two (twice the smaller p), and that the Lamp5 candidate should "
               "carry its strength after selection and the composition reading (relative sparing as likely as a "
               "gain). The reviewer also corrected its own count of GSE327289's controls (7, all in the AD "
               "Progression batch, 5 also in Tauopathy). **B1's version 3 makes both corrections**, and this section "
               "follows it." if v3 and followup_verdict else "")
            + ("\n\n**B1's reply** (its §8): B1 accepts the review's findings and, after version 3, reports no "
               "remaining disagreement. Of its version-2 reply, one point stands and the review accepted it: PMI is "
               f"not part of one inseparable GSE263468 axis with AD and age, because {pmi_txt}, unlike age. Its "
               "other points: GSE243292's barcodes prove a v2-generation 10x kit and the GEO record describes 3′ "
               "libraries, so 3′ v2 remains the most likely reading; and the cluster rule answers the brief's "
               "question about near-exclusive states, while the donor-level tests answer the weaker one. Its "
               "version-2 positions on sex ('unresolved') and on requiring both neighbour statistics are superseded "
               "by version 3." if v3 else
               ("\n\n**B1's reply to the review** (its §8): it accepts the findings and differs on PMI (not one "
                f"axis with AD and age, because {pmi_txt}), on sex in ALL custom (unresolved), and on requiring "
                "both neighbour statistics." if v2 else ""))
            + "\n:::")
    else:
        L.append("::: {.pending}\n**Independent statistical review of B1: under way.** Its findings will be placed "
                 "here, and any that change a verdict will be marked in the summary and in section 9.\n:::")
    V["review_present"] = "yes" if rev else "no"
    V["b1_version"] = b1_version[0] if b1_version else "1"
    if lamp is not None:
        V["lamp5_diff"] = f_num(lamp["diff"] * 100, 1, True)
        V["lamp5_p"] = f_p(lamp["p"])
        V["lamp5_cluster"] = f"ALL custom cluster {lamp['cluster']}"
    V["pmi_q_all"] = f_range([dget(o, PMIF, "q") for o in ALL], 3) if have_d else "NA"
    V["n_defined_qc_artefact"] = str(len(qc_v2))
    V["n_defined_group_cov_v2"] = str(int(cls_v2.isin(["donor-level covariate"]).sum()))
    return "\n\n".join(L)


# ------------------------------------------------------------------------------------------------ verdicts
def write_verdicts(c, dt=None, dlabel="", nb=None):
    """Per pool and flag: does the flag structure the embedding inside study beyond the restricted null?
    One criterion for every covariate: 'matters' needs p < 0.05 and BH q < 0.05 within object in at least one
    team's object. The test is the design-fixed one (B1's corrected table, or the independent review's rerun until
    then); without it, B1's original null and B1's q."""
    m = {"sex": ["sex"], "chemistry": ["chemistry"], "region": ["region"], "sort": ["sort"], "apoe4": ["apoe4"],
         "age": ["age_flag", "age"], "pmi": ["pmi_flag", "pmi"], "study": ["study"]}
    which = ("design held fixed" + (", review's rerun; provisional until B1's corrected tables" if dt is not None
                                    and (dt["source"] == "review").all() else ", B1")
             if dt is not None else "B1's null")
    rows = []

    def teams_of(x):
        return ", ".join(t for t in S.TEAM_ORDER if t in {OBJ_TEAM[o] for o in x["object"]})

    def tests(objs, cv):
        g = c[c["object"].isin(objs) & (c["covariate"] == cv) & c["permutation"].notna()]
        out = g[["object", "covariate", "p_r2", "q_r2", "p_mixing", "q_mixing"]].rename(
            columns={"p_r2": "p", "q_r2": "q"})
        if dt is not None:
            d_ = dt[dt["object"].isin(objs) & (dt["covariate"] == cv)][["object", "p", "q"]]
            out = out.drop(columns=["p", "q"]).merge(d_, on="object", how="left")
        return out

    for pool, objs in (("excGSE263468", EXC), ("ALL", ALL)):
        for flag, covs in m.items():
            g = c[c["object"].isin(objs) & (c["covariate"] == covs[0])]
            partial = 0
            if flag == "study":
                cat = "not separable"
                det = f"study itself: no null; {pc_range(g['r2_within_class'])} of within-class variance"
            elif len(g) and (g["kind"] == "not separable").all():
                cat, det = "not separable", "constant within every study"
            else:
                perm = tests(objs, covs[0])
                sig = perm[(perm["p"] < ALPHA) & (perm["q"] < ALPHA)]
                nom = perm[(perm["p"] < ALPHA) & ~(perm["q"] < ALPHA)]
                mix = perm[(perm["p_mixing"] < ALPHA) & ~(perm["p"] < ALPHA)]
                pq = lambda x: "; ".join(f"{OBJ_TEAM[r.object]} (p {f_p(r.p)}, q {f_p(r.q)})"  # noqa: E731
                                         for r in x.itertuples())
                if len(sig):
                    cat = "matters"
                    det = f"beyond the null ({which}; q < 0.05) in {pq(sig)}"
                    rest = perm[~perm["object"].isin(sig["object"])]
                    if len(rest):
                        det += f"; not in {pq(rest)}"
                elif len(nom):
                    cat = "no detectable effect"
                    det = f"p < 0.05 but q ≥ 0.05 ({which}) in {pq(nom)}"
                    partial = len(nom)
                else:
                    cat = "no detectable effect"
                    det = (f"within the null ({which}) in "
                           + ("both objects" if len(perm) == 2 else f"all {nw(len(perm))} objects"))
                if nb is not None:
                    nn = nb[nb["object"].isin(objs) & (nb["covariate"] == covs[0])]
                    if nn["p_comb"].notna().any():
                        nsig = nn[nn["p_comb"] <= ALPHA]
                        if len(nsig):
                            det += ("; neighbourhoods beyond the design-fixed null (combined test) in "
                                    + "; ".join(f"{OBJ_TEAM[r.object]} (p {f_p(r.p_comb)}, q {f_p(r.q_comb)}"
                                                + ("; both statistics" if r.both else "") + ")"
                                                for r in nsig.itertuples()))
                            partial += len(nsig) if cat != "matters" else 0
                    else:
                        nboth, nmix = nn[nn["both"]], nn[nn["mix_only"]]
                        if len(nboth):
                            det += ("; neighbourhoods beyond the design-fixed null on both statistics in "
                                    + "; ".join(f"{OBJ_TEAM[r.object]} (mixing q {f_p(r.q_mixing)}, enrichment q "
                                                f"{f_p(r.q_enrichment)})" for r in nboth.itertuples()))
                            partial += len(nboth) if cat != "matters" else 0
                        if len(nmix):
                            det += "; mixing ratio only (unresolved) in " + teams_of(nmix)
                elif len(mix) and cat != "matters":
                    det += "; B1's neighbour-mixing test below its null (p < 0.05) in " + teams_of(mix)
                    q2 = mix[mix["q_mixing"] < ALPHA]
                    if len(q2):
                        det += f" (q < 0.05 in {teams_of(q2)})"
                    partial += len(mix)
                if len(covs) > 1:
                    num = tests(objs, covs[1])
                    nsig = num[(num["p"] < ALPHA) & (num["q"] < ALPHA)]
                    nnom = num[(num["p"] < ALPHA) & ~(num["q"] < ALPHA)]
                    if len(nsig):
                        det += f"; numeric {flag} beyond it in {pq(nsig)}"
                    elif len(nnom):
                        det += f"; numeric {flag} p < 0.05 but q ≥ 0.05 in {pq(nnom)}"
                    elif len(num):
                        det += f"; numeric {flag} within its null (q {f_range(num['q'], 2)})"
                if flag in ("pmi", "age", "apoe4"):
                    col = {"pmi": "pmi_h", "age": "age", "apoe4": "apoe4_flag"}[flag]
                    df_ = read_tsv(P["donor_flags"])
                    x = df_[(df_[f"cells_{objs[0]}"] > 0) & df_[col].notna()].groupby("study").size()
                    det += f"; recorded for {int(x.sum())} donors of {nw(len(x))} " \
                           f"{'study' if len(x) == 1 else 'studies'} ({', '.join(x.index)})"
            rows.append({"analysis": KEY, "pool": pool, "flag": flag, "flag_detail": covs[0],
                         "category": cat, "detail": det, "partial": partial})
    out = build_root() / "verdicts"
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(out / f"{KEY}.tsv", sep="\t", index=False)
    return pd.DataFrame(rows)


def main():
    V = Values("s3")
    if not included(KEY):
        frag("s3_body", pending_block(KEY))
        V.write()
        return
    c, w, d = load()
    covs = [x for x in w["covariate"] if x in COV_LABEL]
    donors = donors_per_object()
    for o in OBJECTS:
        V[f"donors_{o}"] = str(donors[o])
    dt, dlabel, dsrc = design_tests()
    fig_ranking(c, covs, donors, dt, dlabel, dsrc)
    nb, nb_src = design_neighbours()
    fig_mixing(c, covs, donors, nb, nb_src)
    fig_dominance(d)
    V["umap_made"] = "yes" if fig_umaps(donors) else "no"
    table_ranking(c, covs, V, dt, dlabel, dsrc)
    v2_changed = table_defined(d)
    if ("tab", "structure-teams") in NUMBERS:
        table_teams()
    vt = write_verdicts(c, dt, dlabel, nb)
    text = build_text(c, w, d, covs, donors, V, vt, dt, dlabel, nb)
    if V["umap_made"] == "no":
        text = text.replace("{{insert:fig:structure-umap}}", "::: {.pending}\nThe layout subsamples were not found "
                            "in `analyses/report/inputs/b1_layouts/`; the UMAP figure is not drawn.\n:::")
    for r in vt.itertuples():
        V[f"verdict_{r.pool}_{r.flag}"] = r.category
    frag("s3_body", text)
    V.write()


if __name__ == "__main__":
    main()
