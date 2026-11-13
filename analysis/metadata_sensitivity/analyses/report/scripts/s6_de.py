"""Section 6, differential expression (B2): does each cell type's AD-against-control differential expression hold
in each half of each flag?

Reads B2's tables (analyses/metadata_sensitivity_de/tables/), written by B2's scripts/05_summarise.py from the
summary tables of scripts/04_de_sensitivity.R, one set per pool (exc, all):
  verdicts_<pool>.tsv      one row per class and flag (or class and study left out): donors per half, r of each
                           half with the full data against the null B2's rule uses, the interaction and its
                           permutation null, criteria (a) and (b), verdict
  full_de_<pool>.tsv       the full-data fit per class (donors, genes at FDR < 0.05, limma against edgeR, reference
                           genes)
  interactions_<pool>.tsv  the flag-by-condition interaction per class and flag (estimable, permutation quantiles)
  subsets_<pool>.tsv, crosstabs_<pool>.tsv (listed as sources)
A pool whose tables are absent is left out, and the text says so. The verdicts are recomputed here from B2's numbers
with B2's rule (methods.md section 6) and any disagreement is reported, not overridden.
Writes table 6.1, figures 6.1-6.3 (and, once registered in NUMBERING, fig de-full and table de-full-table), values
s6.*, the section body (frag s6_body), build/plotdata/s6.tsv and build/verdicts/B2.tsv for the summary. Until B2 is
included (analyses.json) the body is the pending block.
Test mode reads the synthetic tables of scripts/test_data/s6/ (see make_test_tables.py there).
"""
from __future__ import annotations

import re
import sys
from collections import Counter

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

import rstyle as S
from rcommon import (MIN_DONORS, NUMBER_WORDS, NUMBERS, TEST_DATA, Values, analysis_dir, build_root, f_int, f_num, f_p, f_range,
                     fig_block, figures_dir, file_stem, frag, included, num, pending_block, read_tsv, table_block,
                     test_mode, words_list)

KEY = "B2"
FOLDER = "metadata_sensitivity_de"
D = (TEST_DATA / "s6") if test_mode() else analysis_dir(FOLDER)
T = D / "tables"
POOLS = ["exc", "all"]
POOL_LONG = {"exc": "excGSE263468", "all": "ALL"}
KINDS = ["verdicts", "full_de", "subsets", "interactions", "crosstabs"]
P = {(k, p): T / f"{k}_{p}.tsv" for k in KINDS for p in POOLS}

ALPHA = 0.05
ALPHA_HALF = 0.025  # criterion (a) for a two-level flag: 0.05 split over the two levels (B2 methods, section 6)
LIB_FLAGS = {"chemistry", "region", "sort"}
DECIDED = ["matters", "no detectable effect"]
CLASS_ORDER = ["glutamatergic neuron", "GABAergic interneuron", "astrocyte", "oligodendrocyte",
               "oligodendrocyte precursor cell", "microglial cell", "endothelial cell", "pericyte", "fibroblast",
               "T cell", "smooth muscle cell", "ependymal cell"]
CLS_SHORT = {"glutamatergic neuron": "Glutamatergic", "GABAergic interneuron": "GABAergic", "astrocyte": "Astrocyte",
             "oligodendrocyte": "Oligodendrocyte", "oligodendrocyte precursor cell": "OPC",
             "microglial cell": "Microglia (+PVM)", "endothelial cell": "Endothelial", "pericyte": "Pericyte",
             "fibroblast": "Fibroblast", "T cell": "T cell (+NK)", "smooth muscle cell": "Smooth muscle",
             "ependymal cell": "Ependymal"}
POOL_MARKER = {"exc": "o", "all": "s"}
POOL_OFFSET = {"exc": -0.18, "all": 0.18}
VCOLS = (["pool", "class", "flag", "contrast", "AD_A", "C_A", "AD_B", "C_B", "repeated_donors", "null_used"]
         + [f"{m}_{s}" for s in "AB" for m in ["r", "null_med", "null_q05", "p", "J_lo", "J_hi", "J", "pi1", "sign",
                                                "p_study", "p_size"]]
         + ["int_nsig", "int_perm_q95", "int_p_nsig", "int_pi1_ref", "int_p_pi1", "r_AB", "r_AB_perm_q05", "p_r_AB",
            "crit_a", "crit_b", "verdict", "note"])

PLOT: list[dict] = []


# ------------------------------------------------------------------------------------------------ helpers
def short(cl):
    return CLS_SHORT.get(cl, str(cl)[:1].upper() + str(cl)[1:])


def cls_key(cl):
    return CLASS_ORDER.index(cl) if cl in CLASS_ORDER else len(CLASS_ORDER)


def flag_base(fid):
    return "study" if str(fid).startswith("study") else fid


def flag_label(fid):
    return f"Study left out: {fid.split(':', 1)[1]}" if fid.startswith("study:") else S.FLAG_LABELS.get(fid, fid)


def flag_key(fid):
    b = flag_base(fid)
    st = fid.split(":", 1)[1] if fid.startswith("study:") else ""
    return (S.FLAG_ORDER.index(b) if b in S.FLAG_ORDER else 99,
            S.STUDY_ORDER.index(st) if st in S.STUDY_ORDER else 0, fid)


def half_label(level):
    return S.HALF_LABELS.get(level, str(level).replace("_", " "))


def levels_of(contrast):
    """'female vs male' (or '... x AD') -> ('female', 'male')."""
    parts = re.sub(r"\s*x AD$", "", str(contrast)).split(" vs ")
    return (parts[0].strip(), parts[1].strip()) if len(parts) == 2 else (str(contrast), "")


def fin(x) -> bool:
    try:
        return x is not None and np.isfinite(float(x))
    except (TypeError, ValueError):
        return False


def as_bool(x) -> bool:
    return str(x).strip().lower() in ("true", "1", "1.0", "yes")


def as_int(x):
    return int(round(float(x))) if fin(x) else None


def genes(n) -> str:
    k = as_int(n)
    return "NA genes" if k is None else f"{f_int(k)} gene{'' if k == 1 else 's'}"


def count_words(n: int, noun: str) -> str:
    """'no tests', 'one test', '12 tests' (number words up to ten, as the report's prose)."""
    w = NUMBER_WORDS.get(n, f_int(n))
    return f"{w} {noun}{'' if n == 1 else 's'}"


def rng_int(values) -> str:
    v = [int(round(float(x))) for x in values if fin(x)]
    if not v:
        return "–"
    lo, hi = min(v), max(v)
    return str(lo) if lo == hi else f"{lo}–{hi}"


def tables_present(pool) -> bool:
    return all(P[(k, pool)].exists() for k in ["verdicts", "full_de", "interactions"])


def pools_present():
    return [p for p in POOLS if tables_present(p)]


def sources(pools, kinds):
    return [P[(k, p)] for p in pools for k in kinds if P[(k, p)].exists()]


# ------------------------------------------------------------------------------------------------ load and check
def load(pools):
    vs, its, fulls = [], [], []
    for pool in pools:
        v = read_tsv(P[("verdicts", pool)])
        v["pool"] = pool
        vs.append(v)
        it = read_tsv(P[("interactions", pool)])
        it["pool"] = pool
        its.append(it)
        f = read_tsv(P[("full_de", pool)])
        f["pool"] = pool
        fulls.append(f)
    v = pd.concat(vs, ignore_index=True)
    for c in VCOLS:
        if c not in v.columns:
            v[c] = np.nan
    it = pd.concat(its, ignore_index=True)
    full = pd.concat(fulls, ignore_index=True)
    v["note"] = v["note"].fillna("").astype(str)
    v["fid"] = [f"study:{str(c).replace('leave out ', '').strip()}" if f == "study" else f
                for f, c in zip(v["flag"], v["contrast"])]
    v["verdict_r"] = v["verdict"].map(S.VERDICT_SYNONYMS)
    assert v["verdict_r"].notna().all(), f"unknown verdict words: {set(v.loc[v['verdict_r'].isna(), 'verdict'])}"
    for c in ["crit_a", "crit_b"]:
        v[c] = v[c].map(as_bool)
    v["one"] = ""
    nde = v["verdict_r"] == "no detectable effect"
    v.loc[nde & v["crit_a"] & ~v["crit_b"], "one"] = "a"
    v.loc[nde & v["crit_b"] & ~v["crit_a"], "one"] = "b"
    v["lev_A"] = [levels_of(c)[0] if f != "study" else "" for f, c in zip(v["flag"], v["contrast"])]
    v["lev_B"] = [levels_of(c)[1] if f != "study" else "" for f, c in zip(v["flag"], v["contrast"])]
    # interaction details the verdict table does not carry
    it_flags = it[it["flag"] != "study"].copy()
    it_flags["estimable_b"] = it_flags["estimable"].map(as_bool)
    keep = ["pool", "class", "flag", "estimable_b"] + [c for c in ["perm_pi1_ref_q95", "n_perm", "repeated_donors",
                                                                    "dup_cor", "n_sig_int_fdr10"] if c in it.columns]
    v = v.merge(it_flags[keep].rename(columns={"repeated_donors": "it_repeated"}), on=["pool", "class", "flag"],
                how="left")
    v = v.sort_values(["pool", "fid", "class"], key=lambda s: s.map(
        {"pool": lambda x: POOLS.index(x), "fid": flag_key, "class": cls_key}[s.name]))
    v = v.reset_index(drop=True)
    return v, it, full


def rule(r):
    """B2's verdict rule (methods.md section 6), applied to B2's numbers: (verdict, a, b)."""
    if r["flag"] == "study":
        if not fin(r["r_A"]):
            return "not assessable", False, False
        a = fin(r["p_A"]) and r["p_A"] < ALPHA
        b = fin(r["int_nsig"]) and r["int_nsig"] >= 1
    else:
        cnt = [r["AD_A"], r["C_A"], r["AD_B"], r["C_B"]]
        if not all(fin(x) and x >= MIN_DONORS for x in cnt):
            return "not assessable", False, False
        if not bool(r.get("estimable_b", True)):
            return "not separable", False, False
        a = any(fin(r[f"p_{s}"]) and r[f"p_{s}"] < ALPHA_HALF for s in "AB")
        b = bool((fin(r["int_p_nsig"]) and r["int_p_nsig"] < ALPHA and fin(r["int_nsig"]) and r["int_nsig"] >= 1)
                 or (fin(r["int_p_pi1"]) and r["int_p_pi1"] < ALPHA))
    return ("matters" if a and b else "no detectable effect"), bool(a), bool(b)


def check(v, V):
    """Recompute each verdict and check the null each row used; report disagreements with B2's table."""
    out = [rule(r) for _, r in v.iterrows()]
    v["verdict_check"] = [o[0] for o in out]
    mism = v[v["verdict_check"] != v["verdict_r"]]
    crit = v[v["verdict_r"].isin(DECIDED) & ((v["crit_a"] != [o[1] for o in out]) |
                                             (v["crit_b"] != [o[2] for o in out]))]
    want_study = (v["pool"] == "all") & v["flag"].isin(LIB_FLAGS)
    used_study = v["null_used"].fillna("").astype(str).str.startswith("study")
    nulls = v[(v["flag"] != "study") & (want_study != used_study)]
    V["n_rule_mismatch"] = str(len(mism))
    V["n_crit_mismatch"] = str(len(crit))
    V["n_null_mismatch"] = str(len(nulls))
    V["rule_mismatches"] = words_list([f"{POOL_LONG[r.pool]} {flag_label(r.fid)} {short(r['class'])} (B2: "
                                       f"{r.verdict_r}; rule: {r.verdict_check})" for _, r in mism.iterrows()])
    for what, x in [("verdict", mism), ("criteria", crit), ("null", nulls)]:
        if len(x):
            print(f"s6_de.py: WARNING {len(x)} {what} disagreement(s) between B2's table and its rule:", file=sys.stderr)
            print(x[["pool", "class", "fid", "verdict", "verdict_check"]].to_string(index=False), file=sys.stderr)
    return v


# ------------------------------------------------------------------------------------------------ table 6.1
def halves_cell(g):
    """Donors (AD/control) per half, as a range over the classes of this flag."""
    r0 = g.iloc[0]
    if r0["flag"] == "study":
        return f"without it {rng_int(g['AD_A'])}/{rng_int(g['C_A'])}"
    return (f"{half_label(r0['lev_A'])} {rng_int(g['AD_A'])}/{rng_int(g['C_A'])}; "
            f"{half_label(r0['lev_B'])} {rng_int(g['AD_B'])}/{rng_int(g['C_B'])}")


def verdict_cell(g):
    n = len(g)
    parts = []
    for cat in ["matters", "no detectable effect", "not separable", "not assessable"]:
        x = g[g["verdict_r"] == cat]
        if not len(x):
            continue
        if cat == "matters":
            parts.append(f"matters for {words_list([short(c) for c in x['class']])}")
        elif len(x) == n:
            parts.append(f"{cat} ({'the one class' if n == 1 else f'all {n} classes'})")
        else:
            parts.append(f"{cat} ({len(x)} {'class' if len(x) == 1 else 'classes'})")
    return "; ".join(parts)


def crit_a_text(r):
    if r["flag"] == "study":
        return f"{short(r['class'])} (r {f_num(r['r_A'])}, random 5th pct {f_num(r['null_q05_A'])}, P {f_p(r['p_A'])})"
    bits = []
    for s in "AB":
        if fin(r[f"p_{s}"]) and r[f"p_{s}"] < ALPHA_HALF:
            bits.append(f"{half_label(r[f'lev_{s}'])}: r {f_num(r[f'r_{s}'])}, random 5th pct "
                        f"{f_num(r[f'null_q05_{s}'])}, P {f_p(r[f'p_{s}'])}")
    return f"{short(r['class'])} ({'; '.join(bits)})"


def crit_b_text(r):
    if r["flag"] == "study":
        return f"{short(r['class'])} ({genes(r['int_nsig'])}; no permutation null)"
    bits = []
    if fin(r["int_p_nsig"]) and r["int_p_nsig"] < ALPHA and fin(r["int_nsig"]) and r["int_nsig"] >= 1:
        bits.append(f"{genes(r['int_nsig'])}, permutation 95th pct {f_num(r['int_perm_q95'], 0)}, "
                    f"P {f_p(r['int_p_nsig'])}")
    if fin(r["int_p_pi1"]) and r["int_p_pi1"] < ALPHA:
        q = f", permutation 95th pct {f_num(r['perm_pi1_ref_q95'])}" if fin(r.get("perm_pi1_ref_q95")) else ""
        bits.append(f"π1 {f_num(r['int_pi1_ref'])}{q}, P {f_p(r['int_p_pi1'])}")
    return f"{short(r['class'])} ({'; '.join(bits)})"


def headline_table(v, pools):
    rows = []
    for pool in pools:
        x = v[v["pool"] == pool]
        for fid in sorted(x["fid"].unique(), key=flag_key):
            g = x[x["fid"] == fid]
            dec = g[g["verdict_r"].isin(DECIDED)]
            a = [crit_a_text(r) for _, r in dec.iterrows() if r["crit_a"]]
            b = [crit_b_text(r) for _, r in dec.iterrows() if r["crit_b"]]
            r0 = g.iloc[0]
            name = flag_label(fid) if fid.startswith("study:") else \
                f"{flag_label(fid)} ({half_label(r0['lev_A'])}; {half_label(r0['lev_B'])})"
            if r0["flag"] in LIB_FLAGS and pool == "all":
                name += " †"
            rows.append({"Pool": POOL_LONG[pool], "Flag (half 1; half 2)": name,
                         "AD/control donors per half (range over classes)": halves_cell(g),
                         "Verdict by cell type": verdict_cell(g),
                         "(a) Half replicates the full data worse than random subsets": "; ".join(a) or "–",
                         "(b) Interaction beyond its permutation null": "; ".join(b) or "–"})
    t = pd.DataFrame(rows)
    full = v[["pool", "class", "fid", "contrast", "AD_A", "C_A", "AD_B", "C_B", "null_used", "r_A", "null_med_A",
              "null_q05_A", "p_A", "r_B", "null_med_B", "null_q05_B", "p_B", "int_nsig", "int_perm_q95", "int_p_nsig",
              "int_pi1_ref", "int_p_pi1", "r_AB", "p_r_AB", "crit_a", "crit_b", "verdict", "note", "verdict_r",
              "verdict_check"]].rename(columns={"fid": "flag", "verdict": "verdict_B2", "verdict_r": "verdict_report",
                                                "verdict_check": "verdict_rule_recomputed"})
    notes = (f"Verdict rule (B2, written down before any sensitivity result was seen): a flag matters for a cell type "
             f"only if (a) the correlation r of a half's log fold changes with the full data's, over the full data's "
             f"reference genes, is below that of random donor subsets of the same numbers of AD and control donors "
             f"(one-sided P < {ALPHA_HALF} for either half; for a study left out, P < {ALPHA}), and (b) the flag-by-"
             f"condition interaction, fitted within studies in one model of all donors, has more genes at FDR < 0.05 "
             f"(at least one) or a larger π1 over the reference genes than 95% of 100 permutations of the flag "
             f"within study and condition (a study against the rest: at least one gene at FDR < 0.05, no "
             f"permutation null). Not assessable: a half has fewer than {MIN_DONORS} AD or {MIN_DONORS} control "
             f"donors. Not separable: the interaction cannot be estimated within any study holding both conditions. "
             f"†: library flags of the ALL pool, where a half's unit is a donor's libraries at that level, so "
             f"criterion (a) uses the flag permuted within donor (depth-matched) instead of random donor subsets "
             f"(amended before the full runs). Each entry under (a) and (b) is a cell type meeting that criterion, "
             f"whatever the verdict: one criterion alone leaves the verdict at 'no detectable effect'. P values are "
             f"from 100 draws (resolution about 0.01); no correction across the verdicts. Units: donors "
             f"(GSE138852: pooled libraries) with at least 10 nuclei of the class. Custom team's labels. The table "
             f"file holds every class and flag.")
    table_block("de-headline", t, "Differential expression: verdict for each flag and pool, over the cell types, with "
                "the cell types meeting either criterion of the rule.",
                sources(pools, ["verdicts", "interactions", "subsets", "crosstabs"]), notes=notes, landscape=True,
                small=True, tsv=full, widths=[11, 22, 24, 30, 46, 46])
    return t


def full_table_appendix(v, pools):
    """Every class and flag (registered as tab de-full-table in the appendix, when BR adds it)."""
    if ("tab", "de-full-table") not in NUMBERS:
        return
    rows = []
    for _, r in v.iterrows():
        def half(s):
            if not fin(r[f"r_{s}"]) or r["verdict_r"] not in DECIDED:  # untested flags: no number shown as an effect
                return "–"
            return (f"{half_label(r[f'lev_{s}']) + ' ' if r['flag'] != 'study' else ''}"
                    f"{as_int(r[f'AD_{s}'])}/{as_int(r[f'C_{s}'])}: r {f_num(r[f'r_{s}'])} (random "
                    f"{f_num(r[f'null_med_{s}'])} [{f_num(r[f'null_q05_{s}'])}]), P {f_p(r[f'p_{s}'])}")
        decided = r["verdict_r"] in DECIDED
        if r["flag"] == "study":
            inter = f"{genes(r['int_nsig'])} (no permutation null)" if fin(r["int_nsig"]) else "–"
        elif decided:
            inter = (f"{genes(r['int_nsig'])} (perm. 95th {f_num(r['int_perm_q95'], 0)}, P "
                     f"{f_p(r['int_p_nsig'])}); π1 {f_num(r['int_pi1_ref'])} (P {f_p(r['int_p_pi1'])})")
        else:
            inter = "–"
        vt = r["verdict_r"] + (" (a only)" if r["one"] == "a" else " (b only)" if r["one"] == "b" else "")
        rows.append({"Pool": POOL_LONG[r["pool"]], "Flag": flag_label(r["fid"]), "Class": short(r["class"]),
                     "Half 1 (or the data without the study)": half("A"),
                     "Half 2": half("B") if r["flag"] != "study" else "",
                     "Interaction": inter,
                     "Halves agree, r (perm. P)": f"{f_num(r['r_AB'])} ({f_p(r['p_r_AB'])})"
                     if fin(r["r_AB"]) and decided else "–",
                     "Verdict": vt})
    table_block("de-full-table", pd.DataFrame(rows), "Differential expression: every flag, cell type and pool.",
                sources(pools, ["verdicts", "interactions"]), landscape=True, small=True,
                notes="Half: AD/control donors, r of the half's log fold changes with the full data's over the "
                      "reference genes, the median and 5th percentile of r over the random subsets the rule uses, "
                      "and the one-sided P. Interaction and verdict as in the headline table of section 6. Halves "
                      "agree: correlation of the two halves' log fold changes (they share no donor), with its "
                      "permutation P. 'a only', 'b only': one criterion of the rule met.",
                widths=[10, 18, 14, 34, 34, 34, 12, 20])


# ------------------------------------------------------------------------------------------------ figures
def fig_verdicts(v, pools):
    flags = {p: sorted(v[v["pool"] == p]["fid"].unique(), key=flag_key) for p in pools}
    classes = {p: sorted(v[v["pool"] == p]["class"].unique(), key=cls_key) for p in pools}
    heights = [len(flags[p]) for p in pools]
    fig, axes = plt.subplots(len(pools), 1, figsize=(S.TEXT_WIDTH_IN, 0.19 * sum(heights) + 1.1 * len(pools)),
                             gridspec_kw={"height_ratios": heights, "hspace": 0.55}, squeeze=False)
    for ax, pool in zip(axes[:, 0], pools):
        fl, cl = flags[pool], classes[pool]
        x = v[v["pool"] == pool].set_index(["fid", "class"])
        for i, fid in enumerate(fl):
            for j, c in enumerate(cl):
                if (fid, c) not in x.index:
                    ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, facecolor="white", edgecolor="#E3E3E3",
                                               linewidth=0.5))
                    continue
                r = x.loc[(fid, c)]
                cat = "one criterion only" if r["one"] else r["verdict_r"]
                ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, facecolor=S.VERDICT_COLOURS[cat],
                                           edgecolor="white", linewidth=0.8, hatch=S.VERDICT_HATCH.get(cat, "")))
                if r["one"]:
                    ax.text(j, i, r["one"], ha="center", va="center", fontsize=6.5, color="black",
                            fontweight="bold")
                PLOT.append({"figure": "de-verdicts", "pool": pool, "class": c, "flag": fid, "level": "",
                             "quantity": "verdict", "value": r["verdict_r"] + (f" ({r['one']} only)" if r["one"]
                                                                                else ""),
                             "axis_label": flag_label(fid), "x_label": short(c)})
        ax.set_xlim(-0.5, len(cl) - 0.5)
        ax.set_ylim(len(fl) - 0.5, -0.5)
        ax.set_yticks(range(len(fl)), [flag_label(f) for f in fl], fontsize=6.3)
        ax.set_xticks(range(len(cl)), [short(c) for c in cl], rotation=35, ha="right", fontsize=6.5)
        ax.tick_params(length=0)
        ax.spines[:].set_visible(False)
        ax.set_title(S.POOL_LABELS[pool], fontsize=7.5)
        for i, fid in enumerate(fl):
            ax.add_patch(plt.Rectangle((-0.62, i - 0.5), 0.1, 1, color=S.FLAG_COLOURS.get(flag_base(fid), "#999999"),
                                       clip_on=False))
    handles = [S.verdict_patch(c) for c in ["matters", "one criterion only", "no detectable effect", "not separable",
                                            "not assessable"]]
    handles.append(Patch(facecolor="white", edgecolor="#BBBBBB", linewidth=0.5, label="not applicable"))
    fig.legend(handles=handles, loc="lower center", ncol=3, bbox_to_anchor=(0.55, -0.05))
    stem = S.save(fig, figures_dir() / file_stem("fig", "de-verdicts"))
    fig_block("de-verdicts", stem,
              "Differential expression verdicts. One row per flag (and per study left out), one column per cell "
              "type, one panel per pool. Colour: the verdict of B2's rule, which needs both (a) a half replicating "
              "the full data's log fold changes worse than random donor subsets of its size and (b) a flag-by-"
              "condition interaction beyond its permutation null. 'One criterion only' (letter: which) leaves the "
              "verdict at 'no detectable effect'. Not separable: the interaction cannot be estimated within any "
              "study holding both conditions. Not assessable: a half has fewer than 3 AD or 3 control donors. "
              "Not applicable: the study holds no AD and control donors of that cell type, so there is nothing to "
              "leave out. Cell types: the custom team's labels mapped to the common class names (microglia include "
              "perivascular macrophages and T cells NK cells; in excGSE263468 smooth muscle cells are counted with "
              "pericytes). Donors per half are in the headline table of this section; no interval: verdicts. Units: "
              "donors (GSE138852: pooled libraries) with at least 10 nuclei of the class. Source: B2 "
              "`verdicts_<pool>.tsv` (custom team's pooled objects and labels).",
              sources(pools, ["verdicts"]))


def half_records(v):
    recs = []
    for _, r in v[v["verdict_r"].isin(DECIDED)].iterrows():
        if r["flag"] == "study":
            if fin(r["r_A"]):
                st = r["fid"].split(":", 1)[1]
                recs.append({"pool": r["pool"], "class": r["class"], "fid": r["fid"], "level": "",
                             "row": (flag_key(r["fid"]), 0), "label": f"without {st}", "r": r["r_A"],
                             "med": r["null_med_A"], "q05": r["null_q05_A"], "p": r["p_A"], "thr": ALPHA,
                             "nAD": r["AD_A"], "nC": r["C_A"], "null": str(r["null_used"])})
            continue
        for k, s in enumerate("AB"):
            if fin(r[f"r_{s}"]):
                recs.append({"pool": r["pool"], "class": r["class"], "fid": r["fid"], "level": r[f"lev_{s}"],
                             "row": (flag_key(r["fid"]), k),
                             "label": f"{flag_label(r['fid'])}: {half_label(r[f'lev_{s}'])}", "r": r[f"r_{s}"],
                             "med": r[f"null_med_{s}"], "q05": r[f"null_q05_{s}"], "p": r[f"p_{s}"],
                             "thr": ALPHA_HALF, "nAD": r[f"AD_{s}"], "nC": r[f"C_{s}"], "null": str(r["null_used"])})
    return pd.DataFrame(recs)


def empty_figure(ident, message, caption, srcs):
    fig, ax = plt.subplots(figsize=(S.TEXT_WIDTH_IN, 1.2))
    ax.axis("off")
    ax.text(0.5, 0.5, message, ha="center", va="center", fontsize=8)
    stem = S.save(fig, figures_dir() / file_stem("fig", ident))
    fig_block(ident, stem, caption, srcs)


def fig_replication(v, pools, V):
    h = half_records(v)
    srcs = sources(pools, ["verdicts", "subsets"])
    if not len(h):
        empty_figure("de-replication", "No half of any flag could be tested (all not assessable or not separable).",
                     "Replication of the full data by each half: nothing to show, because no flag half was both "
                     "assessable and separable. Source: B2 `verdicts_<pool>.tsv`.", srcs)
        return h
    rows = sorted(h["row"].unique())
    labels = {rw: h[h["row"] == rw]["label"].iloc[0] for rw in rows}
    ypos = {rw: i for i, rw in enumerate(rows)}
    cls = sorted(h["class"].unique(), key=cls_key)
    ncol = min(4, len(cls))
    nrow = int(np.ceil(len(cls) / ncol))
    fig, axes = plt.subplots(nrow, ncol, figsize=(S.TEXT_WIDTH_IN, (0.075 * len(rows) + 0.55) * nrow + 0.5),
                             sharey=True, squeeze=False, gridspec_kw={"wspace": 0.12, "hspace": 0.45})
    axes = axes.ravel()
    for ax, c in zip(axes, cls):
        g = h[h["class"] == c]
        for _, r in g.iterrows():
            y = ypos[r["row"]] + POOL_OFFSET[r["pool"]]
            col = S.FLAG_COLOURS.get(flag_base(r["fid"]), "#999999")
            if fin(r["q05"]) and fin(r["med"]):
                ax.hlines(y, r["q05"], r["med"], color=S.NULL_COLOUR, linewidth=2.0, zorder=1)
                ax.scatter(r["med"], y, marker="|", s=14, color="#777777", linewidth=0.8, zorder=2)
            below = fin(r["p"]) and r["p"] < r["thr"]
            ax.scatter(r["r"], y, marker=POOL_MARKER[r["pool"]], s=12, facecolor=col if below else "white",
                       edgecolor=col, linewidth=0.8, zorder=3)
            PLOT.append({"figure": "de-replication", "pool": r["pool"], "class": c, "flag": r["fid"],
                         "level": r["level"], "quantity": "r", "value": r["r"], "axis_label": labels[r["row"]],
                         "x_label": short(c)})
        n_ad = rng_int(g["nAD"])
        n_c = rng_int(g["nC"])
        ax.set_title(f"{short(c)}\n{n_ad} AD / {n_c} control", fontsize=6.3)
        ax.tick_params(axis="x", labelsize=5.5)
        ax.tick_params(axis="y", labelsize=5.6)
        ax.grid(axis="x", color="#EEEEEE", linewidth=0.5)
        for i in range(len(rows)):
            ax.axhline(i, color="#F4F4F4", linewidth=0.4, zorder=0)
    for ax in axes[len(cls):]:
        ax.axis("off")
    axes[0].set_yticks(range(len(rows)), [labels[rw] for rw in rows], fontsize=5.6)
    axes[0].set_ylim(len(rows) - 0.5, -0.6)
    fig.supxlabel("r: correlation of the half's log fold changes with the full data's, over the reference genes",
                  fontsize=6.8, y=0.0)
    handles = [Line2D([], [], marker=POOL_MARKER[p], color="#555555", linestyle="", markersize=4,
                      markerfacecolor="#555555", label=f"{POOL_LONG[p]}") for p in pools]
    handles += [Line2D([], [], marker="o", color="#555555", markerfacecolor="white", linestyle="", markersize=4,
                       label="open: within the random subsets"),
                Line2D([], [], marker="o", color="#555555", linestyle="", markersize=4,
                       label="filled: below them (criterion a)"),
                Line2D([], [], color=S.NULL_COLOUR, linewidth=2.0, label="random subsets: 5th pct to median")]
    fig.legend(handles=handles, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.07 if nrow > 1 else -0.18),
               fontsize=6.2)
    stem = S.save(fig, figures_dir() / file_stem("fig", "de-replication"))
    V["rep_n_halves"] = str(len(h))
    V["rep_r_range"] = f_range(h["r"], 2)
    V["rep_med_range"] = f_range(h["med"], 2)
    lib = "; for chemistry, region and sort in ALL, the flag permuted within donor (depth-matched)" \
        if any(h["null"].str.startswith("study")) else ""
    fig_block("de-replication", stem,
              f"Does each half replicate the full data's differential expression as well as random donor subsets of "
              f"its size? One panel per cell type (with the range of AD and control donors in its halves), one row "
              f"per half of each flag that could be tested there (assessable and separable) and per study left out; "
              f"circles excGSE263468, squares ALL; colour: the flag. Point: r, the correlation of the half's AD-"
              f"against-control log fold changes with the full data's over the full data's reference genes (genes "
              f"at FDR < 0.05, or the 100 smallest P values where fewer than 20 reach it). Grey bar: 5th percentile "
              f"to median (tick) of r over 100 random subsets with the half's numbers of AD and control donors, "
              f"drawn from all the cell type's donors{lib}. Filled: r below the random subsets, one-sided P < "
              f"{ALPHA_HALF} (a study left out: P < {ALPHA}), criterion (a) of the rule; it decides nothing alone. "
              f"Units: donors (GSE138852: pooled libraries) with at least 10 nuclei of the class. Source: B2 "
              f"`verdicts_<pool>.tsv`, from `subsets_<pool>.tsv` (custom team's pooled objects and labels).", srcs)
    return h


def fig_interaction(v, it, pools, V):
    x = v[(v["flag"] != "study") & v["verdict_r"].isin(DECIDED)].copy()
    srcs = sources(pools, ["verdicts", "interactions"])
    if not len(x):
        empty_figure("de-interaction", "No flag could be tested for an interaction (none assessable and separable).",
                     "Flag-by-condition interaction: nothing to show, because no flag was both assessable and "
                     "separable in any cell type. Source: B2 `interactions_<pool>.tsv`.", srcs)
        return x
    x["row"] = [(flag_key(f), cls_key(c)) for f, c in zip(x["fid"], x["class"])]
    rows = sorted(x["row"].unique())
    ypos = {rw: i for i, rw in enumerate(rows)}
    labels = {rw: f"{flag_label(g['fid'].iloc[0])} · {short(g['class'].iloc[0])}"
              for rw, g in x.groupby("row")}
    fig, axes = plt.subplots(1, 2, figsize=(S.TEXT_WIDTH_IN, 0.11 * len(rows) + 1.3), sharey=True,
                             gridspec_kw={"wspace": 0.08})
    panels = [("int_nsig", "int_perm_q95", "int_p_nsig", "Genes with flag × AD at FDR < 0.05"),
              ("int_pi1_ref", "perm_pi1_ref_q95", "int_p_pi1", "π1 of the interaction P values, reference genes")]
    for ax, (val, q95, pcol, title) in zip(axes, panels):
        for _, r in x.iterrows():
            y = ypos[r["row"]] + POOL_OFFSET[r["pool"]]
            col = S.FLAG_COLOURS.get(r["flag"], "#999999")
            if fin(r.get(q95)):
                ax.hlines(y, 0, r[q95], color=S.NULL_COLOUR, linewidth=2.0, zorder=1)
                ax.scatter(r[q95], y, marker="|", s=14, color="#777777", linewidth=0.8, zorder=2)
            if not fin(r[val]):
                continue
            hit = fin(r[pcol]) and r[pcol] < ALPHA and (val != "int_nsig" or r[val] >= 1)
            ax.scatter(r[val], y, marker=POOL_MARKER[r["pool"]], s=12, facecolor=col if hit else "white",
                       edgecolor=col, linewidth=0.8, zorder=3)
            PLOT.append({"figure": "de-interaction", "pool": r["pool"], "class": r["class"], "flag": r["fid"],
                         "level": "", "quantity": val, "value": r[val], "axis_label": labels[r["row"]],
                         "x_label": ""})
        ax.set_title(title, fontsize=7)
        ax.grid(axis="x", color="#EEEEEE", linewidth=0.5)
        ax.tick_params(axis="x", labelsize=6)
        for i in range(len(rows)):
            ax.axhline(i, color="#F4F4F4", linewidth=0.4, zorder=0)
    axes[0].set_xscale("symlog", linthresh=1)
    axes[0].set_xlim(left=-0.3)
    top = np.nanmax(np.r_[x["int_nsig"].to_numpy(float), x["int_perm_q95"].to_numpy(float), 1.0])
    ticks = [t for t in [0, 1, 3, 10, 30, 100, 300, 1000, 3000, 10000] if t <= top * 1.5] or [0, 1]
    axes[0].set_xticks(ticks, [str(t) for t in ticks])
    axes[0].xaxis.set_minor_locator(plt.NullLocator())
    axes[1].set_xlim(-0.02, 1.0)
    axes[0].set_yticks(range(len(rows)), [labels[rw] for rw in rows], fontsize=5.8)
    axes[0].set_ylim(len(rows) - 0.5, -0.6)
    handles = [Line2D([], [], marker=POOL_MARKER[p], color="#555555", linestyle="", markersize=4,
                      label=POOL_LONG[p]) for p in pools]
    handles += [Line2D([], [], marker="o", color="#555555", linestyle="", markersize=4,
                       label="filled: beyond the permutation null (P < 0.05)"),
                Line2D([], [], color=S.NULL_COLOUR, linewidth=2.0, label="permutations: 0 to 95th percentile")]
    fig.legend(handles=handles, loc="lower center", ncol=4, bbox_to_anchor=(0.5, -0.06 if len(rows) > 20 else -0.14),
               fontsize=6.2)
    stem = S.save(fig, figures_dir() / file_stem("fig", "de-interaction"))
    nd = [f"{POOL_LONG[p]} {rng_int(pd.concat([g['AD_A'], g['AD_B']]))} AD and "
          f"{rng_int(pd.concat([g['C_A'], g['C_B']]))} control donors per half"
          for p, g in x.groupby("pool", sort=False)]
    fig_block("de-interaction", stem,
              f"The direct test: does the AD effect differ between the two halves of a flag? One row per flag and "
              f"cell type that could be tested (assessable and separable; {'; '.join(nd)}); circles excGSE263468, "
              f"squares ALL. Model: limma-voom on donor pseudobulk, ~ 0 + study + study:AD + flag + flag:AD, so the "
              f"flag-by-AD term is estimated within studies (library flags of ALL: a donor's libraries at each "
              f"level, donor as a block). Left: genes with flag:AD at FDR < 0.05 (symmetric log axis); right: π1 = "
              f"1 − π0 (Storey, λ = 0.5) of the flag:AD P values over the full data's reference genes. Grey bar: "
              f"0 to the 95th percentile (tick) over 100 permutations of the flag within study and condition. "
              f"Filled: beyond the permutations (one-sided P < 0.05; left, with at least one gene), criterion (b) of "
              f"the rule. The test of a study against the rest has no permutation null and is in the headline "
              f"table. Source: B2 `verdicts_<pool>.tsv`, `interactions_<pool>.tsv` (custom team's pooled objects "
              f"and labels).", srcs)
    return x


def fig_full(full, pools, V):
    """The finding being tested (registered as fig de-full when BR adds it)."""
    if ("fig", "de-full") not in NUMBERS:
        return
    f = full[full["status"] == "tested"].copy()
    cls = sorted(f["class"].unique(), key=cls_key)
    fig, axes = plt.subplots(1, len(pools), figsize=(S.TEXT_WIDTH_IN, 2.8), sharey=True, squeeze=False,
                             gridspec_kw={"wspace": 0.08})
    for ax, pool in zip(axes[0], pools):
        g = f[f["pool"] == pool].set_index("class")
        present = set(full[full["pool"] == pool]["class"])
        for i, c in enumerate(cls):
            if c not in g.index:
                ax.text(0, i, "  not tested" if c in present else "  not a class of this pool", va="center",
                        fontsize=5.5, color="#777777")
                continue
            r = g.loc[c]
            ax.barh(i, r["n_up"], color=S.CONDITION_COLOURS["AD"], height=0.6)
            ax.barh(i, -r["n_down"], color=S.CONDITION_COLOURS["Control"], height=0.6)
            ax.text(max(r["n_up"], 1) * 1.1, i, f" {f_int(r['n_sig'])} ({int(r['n_AD'])}/{int(r['n_Control'])})",
                    va="center", fontsize=5.3)
            PLOT.append({"figure": "de-full", "pool": pool, "class": c, "flag": "", "level": "",
                         "quantity": "n_sig", "value": r["n_sig"], "axis_label": short(c), "x_label": ""})
        ax.axvline(0, color="#999999", linewidth=0.6)
        ax.set_xscale("symlog", linthresh=10)
        top = max(10.0, float(f[["n_up", "n_down"]].to_numpy(float).max()))
        ax.set_xlim(-top * 1.3, top * 40)  # room on the right for the labels
        ticks = [t for t in [10, 100, 1000, 10000] if t <= top * 1.3]
        ticks = [-t for t in reversed(ticks)] + [0] + ticks
        ax.set_xticks(ticks, [f_int(abs(t)) for t in ticks])
        ax.xaxis.set_minor_locator(plt.NullLocator())
        ax.set_title(S.POOL_LABELS[pool], fontsize=7)
        ax.tick_params(axis="x", labelsize=6)
    axes[0, 0].set_yticks(range(len(cls)), [short(c) for c in cls])
    axes[0, 0].set_ylim(len(cls) - 0.5, -0.5)
    fig.supxlabel("Genes at FDR < 0.05, AD against control: lower in AD (left), higher in AD (right)", fontsize=6.8)
    stem = S.save(fig, figures_dir() / file_stem("fig", "de-full"))
    fig_block("de-full", stem,
              "The finding being tested: genes differentially expressed between AD and control donors in each cell "
              "type, full data (limma-voom on donor pseudobulk, TMM, robust empirical Bayes, ~ study + condition, "
              "over the studies holding both conditions in that cell type). Bars: genes at Benjamini-Hochberg FDR < "
              "0.05, higher (right) and lower (left) in AD; label: total, with AD/control donors. Counts, no "
              "interval. Source: B2 `full_de_<pool>.tsv` (custom team's pooled objects and labels).",
              sources(pools, ["full_de"]))


# ------------------------------------------------------------------------------------------------ values and text
def values(v, full, pools, V):
    V["pools"] = words_list([POOL_LONG[p] for p in pools])
    V["pools_missing"] = words_list([POOL_LONG[p] for p in POOLS if p not in pools])
    for pool in pools:
        f = full[full["pool"] == pool]
        ft = f[f["status"] == "tested"].copy()
        ft = ft.sort_values("class", key=lambda s: s.map(cls_key))
        V[f"n_classes_{pool}"] = str(len(ft))
        V[f"classes_untested_{pool}"] = words_list([short(c) for c in f[f["status"] != "tested"]["class"]])
        V[f"full_list_{pool}"] = "; ".join(f"{short(r['class'])} {f_int(r['n_sig'])} ({f_int(r['n_up'])} higher, "
                                           f"{f_int(r['n_down'])} lower in AD)" for _, r in ft.iterrows())
        V[f"n_classes_with_de_{pool}"] = str(int((ft["n_sig"] > 0).sum()))
        V[f"donors_{pool}"] = f"{rng_int(ft['n_AD'])} AD and {rng_int(ft['n_Control'])} control donors per cell type"
        V[f"limma_edger_r_{pool}"] = f_range(ft["r_logFC_limma_edgeR"], 2) if len(ft) else "NA"
        V[f"limma_edger_j_{pool}"] = f_range(ft["jaccard_limma_edgeR"], 2) if len(ft) else "NA"
        top = ft[~ft["ref_set"].astype(str).str.startswith("FDR")]
        V[f"top100_{pool}"] = words_list([short(c) for c in top["class"]])
        x = v[v["pool"] == pool]
        cnt = Counter(x["verdict_r"])
        V[f"n_rows_{pool}"] = str(len(x))
        for cat, k in [("matters", "matters"), ("no detectable effect", "nde"), ("not separable", "ns"),
                       ("not assessable", "na")]:
            V[f"n_{k}_{pool}"] = str(cnt.get(cat, 0))
        dec = x[x["verdict_r"].isin(DECIDED)]
        V[f"n_decided_{pool}"] = str(len(dec))
        V[f"exp_a_{pool}"] = f_num(ALPHA * len(dec), 1)
        V[f"n_crit_a_{pool}"] = str(int(dec["crit_a"].sum()))
        V[f"n_crit_b_{pool}"] = str(int(dec["crit_b"].sum()))
        m = x[x["verdict_r"] == "matters"]
        V[f"matters_{pool}"] = words_list([f"{flag_label(f)} for {short(c)}" for f, c in
                                           zip(m["fid"], m["class"])]) if len(m) else "none"
        for o in "ab":
            y = x[x["one"] == o]
            V[f"n_one_{o}_{pool}"] = str(len(y))
            V[f"one_{o}_{pool}"] = words_list([f"{flag_label(f)} for {short(c)}" for f, c in
                                               zip(y["fid"], y["class"])]) if len(y) else "none"
        nonstudy = x[x["flag"] != "study"]
        byflag = nonstudy.groupby("flag")["verdict_r"].agg(lambda s: set(s))
        order = sorted(byflag.index, key=flag_key)
        V[f"flags_ns_{pool}"] = words_list([S.FLAG_LABELS.get(f, f) for f in order if byflag[f] == {"not separable"}])
        V[f"flags_na_{pool}"] = words_list([S.FLAG_LABELS.get(f, f) for f in order
                                            if byflag[f] == {"not assessable"}])
        V[f"flags_mixed_na_ns_{pool}"] = words_list([S.FLAG_LABELS.get(f, f) for f in order
                                                     if byflag[f] == {"not assessable", "not separable"}])
        V[f"flags_tested_{pool}"] = words_list([S.FLAG_LABELS.get(f, f) for f in order if byflag[f] & set(DECIDED)])
        st = x[x["flag"] == "study"]
        V[f"n_study_rows_{pool}"] = str(len(st))
        V[f"n_study_tested_{pool}"] = str(int(st["verdict_r"].isin(DECIDED).sum()))
        V[f"n_study_int_{pool}"] = str(int((st["int_nsig"].fillna(0) >= 1).sum()))
        q = dec[dec["flag"] != "study"]
        if len(q) and q["int_perm_q95"].notna().any():
            r = q.loc[q["int_perm_q95"].idxmax()]
            V[f"perm_q95_max_{pool}"] = f"{f_num(r['int_perm_q95'], 0)} ({flag_label(r['fid'])}, {short(r['class'])})"
        else:
            V[f"perm_q95_max_{pool}"] = "NA"


def write_verdicts(v, pools):
    """Per pool and flag, the summary category for the report's flag-by-finding matrix."""
    rows = []
    for pool in pools:
        x = v[v["pool"] == pool].copy()
        x["base"] = x["fid"].map(flag_base)
        for flag in [f for f in S.FLAG_ORDER if f in set(x["base"])]:
            g = x[x["base"] == flag]
            cats = Counter(g["verdict_r"])
            npart = int((g["one"] != "").sum())
            unit = "leave-outs" if flag == "study" else "classes"
            if cats.get("matters"):
                cat = "matters"
                m = g[g["verdict_r"] == "matters"]
                detail = "for " + words_list(sorted({short(c) for c in m["class"]}))
            elif cats.get("no detectable effect"):
                cat = "no detectable effect"
                detail = f"{cats['no detectable effect']} {unit} tested" + (f"; 1 crit. in {npart}" if npart else "")
            else:
                ns, na = cats.get("not separable", 0), cats.get("not assessable", 0)
                cat = "not separable" if ns >= na else "not assessable"
                detail = "split along study lines" if cat == "not separable" else \
                    f"< {MIN_DONORS} donors of a condition in a half"
            rows.append({"analysis": KEY, "pool": POOL_LONG[pool], "flag": flag, "flag_detail": flag, "category": cat,
                         "detail": detail, "partial": npart})
    out = build_root() / "verdicts"
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(out / f"{KEY}.tsv", sep="\t", index=False)


def write_plotdata():
    out = build_root() / "plotdata"
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(PLOT).to_csv(out / "s6.tsv", sep="\t", index=False)


def body(V, pools):
    """The section text. Every number comes from V (B2's tables); placeholders {{fig:}}, {{tab:}} and {{insert:}}
    are filled by assemble.py."""
    def pool_para(p):
        lp = POOL_LONG[p]
        s = (f"In {lp}, {V[f'n_classes_{p}']} cell types could be tested ({V[f'donors_{p}']}); genes at FDR < 0.05: "
             f"{V[f'full_list_{p}']}.")
        if V[f"classes_untested_{p}"] != "none":
            s += f" Not tested (fewer than 3 AD or 3 control donors with 10 nuclei): {V[f'classes_untested_{p}']}."
        return s

    def verdict_para(p):
        lp = POOL_LONG[p]
        def n(k):
            return int(V[f"{k}_{p}"])
        matters = (f"both criteria of the rule are met in {count_words(n('n_matters'), 'case')} "
                   f"({V[f'matters_{p}']})" if n("n_matters") else "no flag meets both criteria of the rule in any "
                                                                  "cell type")
        s = (f"In {lp}, B2 set up {n('n_rows')} tests of a flag in a cell type (each study left out counts as a "
             f"flag): {matters}; {n('n_nde')} show no detectable effect, {n('n_ns')} are not separable from study "
             f"and {n('n_na')} are not assessable. One criterion alone is met in "
             f"{count_words(n('n_one_a'), 'case')} for replication ({V[f'one_a_{p}']}) and "
             f"{count_words(n('n_one_b'), 'case')} for the interaction ({V[f'one_b_{p}']}). If no flag mattered, "
             f"about {V[f'exp_a_{p}']} of the {n('n_decided')} tested rows would meet the replication criterion by "
             f"chance at the 5% level.")
        if V[f"flags_ns_{p}"] != "none":
            s += f" Not separable from study in every cell type: {V[f'flags_ns_{p}']}."
        if V[f"flags_na_{p}"] != "none":
            s += f" Not assessable in every cell type: {V[f'flags_na_{p}']}."
        return s

    missing = (f"\n\nThe {V['pools_missing']} pool's tables are not in yet; this section shows "
               f"{V['pools']} only." if V["pools_missing"] != "none" else "")
    check = ("The verdicts were recomputed for this report from B2's numbers with B2's rule and agree in every row."
             if V["n_rule_mismatch"] == "0" and V["n_crit_mismatch"] == "0" and V["n_null_mismatch"] == "0" else
             f"**Check:** recomputing the verdicts from B2's numbers with B2's rule disagrees with B2's table in the "
             f"verdict of {count_words(int(V['n_rule_mismatch']), 'row')} ({V['rule_mismatches']}), in the criteria "
             f"of {count_words(int(V['n_crit_mismatch']), 'row')} and in the null used in "
             f"{count_words(int(V['n_null_mismatch']), 'row')}; B2's verdicts are shown, and the disagreement has "
             f"been reported to B2.")
    figs = {"de-verdicts": "{{fig:de-verdicts}} shows every verdict; the rows behind it, with donors and the "
                           "criteria met, are in {{tab:de-headline}}.",
            "de-replication": "Criterion (a), replication of the full data by each half against random donor subsets "
                              "of the same size, is in {{fig:de-replication}}.",
            "de-interaction": "Criterion (b), the direct test of whether the AD effect differs between the halves, is "
                              "in {{fig:de-interaction}}.",
            "de-full": "The full-data differential expression being tested is in {{fig:de-full}}."}
    order = sorted([k for k in figs if ("fig", k) in NUMBERS], key=lambda k: NUMBERS[("fig", k)])
    parts = [
        "**The finding being tested.** For each cell type, the genes that differ between AD and control donors in "
        "the pooled data: donor pseudobulk of the custom team's labels, limma-voom with study as a covariate, AD "
        "against control (B2 `methods.md`). " + " ".join(pool_para(p) for p in pools) + missing,
        "**Does it hold in each half?** " + " ".join(verdict_para(p) for p in pools) + " " + check,
        "{{insert:tab:de-headline}}",
    ]
    for k in order:
        parts += [figs[k], "{{insert:fig:" + k + "}}"]
    parts.append(
        "**Caveats specific to this analysis.**\n\n"
        "- The labels are the custom team's, made by a pipeline that saw study, sort and diagnosis; nothing here is "
        "blind. Only one team's labels were used.\n"
        "- The random subsets of criterion (a) match each half's numbers of AD and control donors, not their "
        "studies; B2's study-matched permutations, which do, are its secondary null (in its tables).\n"
        "- P values come from 100 draws or permutations (resolution about 0.01) and are not corrected across the "
        f"{sum(int(V[f'n_decided_{p}']) for p in pools)} tested rows.\n"
        "- A flag that is not separable or not assessable is untested, not robust.")
    return "\n\n".join(parts) + "\n"


# ------------------------------------------------------------------------------------------------ main
def main():
    V = Values("s6")
    pools = pools_present()
    if not included(KEY) or not pools:
        if included(KEY):
            print(f"s6_de.py: B2 is marked included but its tables are missing in {T}; section 6 stays pending",
                  file=sys.stderr)
        frag("s6_body", pending_block(KEY))
        V["status"] = "pending"
        V.write()
        return
    v, it, full = load(pools)
    v = check(v, V)
    values(v, full, pools, V)
    headline_table(v, pools)
    full_table_appendix(v, pools)
    fig_full(full, pools, V)
    fig_verdicts(v, pools)
    fig_replication(v, pools, V)
    fig_interaction(v, it, pools, V)
    write_verdicts(v, pools)
    write_plotdata()
    V["status"] = "included"
    frag("s6_body", body(V, pools))
    V.write()


if __name__ == "__main__":
    main()
