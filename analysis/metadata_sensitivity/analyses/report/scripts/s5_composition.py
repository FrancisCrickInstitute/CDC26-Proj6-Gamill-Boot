"""Section 5, composition (B3): does the AD-against-control change in cell-class composition hold in each half
of each flag?

Reads B3's tables (analyses/metadata_sensitivity_composition/tables/): verdicts.tsv, verdicts_consensus.tsv,
effects.tsv, limma_results.tsv, sort_contrast.tsv, labelling_comparison.tsv, labelling_summary.tsv,
global_checks.tsv, units_per_analysis.tsv; and, for the version check of B1's flags, B3's frozen copy
work/b1/donor_flags.tsv against B1's current table.
Writes figures 5.1-5.6, tables 5.1-5.4 and A.3, values s5.*, and build/verdicts/B3.tsv for the summary.
"""
from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

import rstyle as S
from rcommon import (MIN_DONORS, Values, analysis_dir, build_root, tables_of, f_ci, f_num, f_p, f_range, fig_block,
                     figures_dir, file_stem, frag, included, pending_block, read_tsv, source_record, table_block,
                     words_list)

KEY = "B3"
D = analysis_dir("metadata_sensitivity_composition")
T = tables_of("B3")
P = {n: T / f"{n}.tsv" for n in ["verdicts", "verdicts_consensus", "effects", "limma_results", "sort_contrast",
                                 "labelling_comparison", "labelling_summary", "global_checks",
                                 "units_per_analysis", "flag_design"]}
B1_NOW = analysis_dir("metadata_structure") / "tables" / "donor_flags.tsv"
B1_USED = D / "work" / "b1" / "donor_flags.tsv"

POOLS = ["exc", "all"]
POOL_LONG = {"exc": "excGSE263468", "all": "ALL"}
CLS = ["glut", "gaba", "astro", "oligo", "opc", "micro", "endo", "vasc", "tcell", "epend"]
CLS_SHORT = {"glut": "Glutamatergic", "gaba": "GABAergic", "astro": "Astrocyte", "oligo": "Oligodendrocyte",
             "opc": "OPC", "micro": "Microglia (+PVM)", "endo": "Endothelial", "vasc": "Mural/fibroblast",
             "tcell": "T cell (+NK)", "epend": "Ependymal"}
VERDICT_MAP = {"does not matter detectably": "no detectable effect", "not assessable": "not assessable",
               "not separable": "not separable", "matters": "matters"}
TEAMS = S.TEAM_ORDER
ALPHA = 0.05


def flag_base(f):
    return "study" if f.startswith("study:") else f


def flag_label(f):
    return f"Study left out: {f.split(':')[1]}" if f.startswith("study:") else S.FLAG_LABELS[f]


def flag_order(flags):
    def k(f):
        b = flag_base(f)
        return (S.FLAG_ORDER.index(b), f)
    return sorted(flags, key=k)


def half_label(level):
    return {"without": "without", "only": "alone"}.get(level, S.HALF_LABELS.get(level, level))


def halves_text(h: str) -> str:
    """'female: 10 AD / 7 control;male: 14 AD / 13 control' -> 'female 10/7, male 14/13'."""
    parts = []
    for part in str(h).split(";"):
        if ":" not in part:
            continue
        lev, rest = part.split(":", 1)
        rest = rest.strip().replace(" AD / ", "/").replace(" control", "")
        parts.append(f"{half_label(lev.strip())} {rest}")
    return ", ".join(parts)


def load():
    v = read_tsv(P["verdicts"])
    v["verdict_r"] = v["verdict"].map(VERDICT_MAP)
    assert v["verdict_r"].notna().all(), set(v["verdict"])
    v["is_study"] = v["flag"].str.startswith("study:")
    # one criterion only: calibration p < alpha in a half (for a study flag, the leave-out half), interaction q >= alpha
    pc = np.where(v["is_study"], v["h1_pcal"], np.fmin(v["h1_pcal"].fillna(1), v["h2_pcal"].fillna(1)))
    v["cal_hit"] = (pc < ALPHA) & (v["verdict_r"] == "no detectable effect")
    v["int_hit"] = (v["inter_q"] < ALPHA) & (v["verdict_r"] == "no detectable effect")
    v["min_pcal"] = pc
    return v


# ------------------------------------------------------------------------------------------------ tables
def headline_table(v, V):
    rows, full = [], []
    for pool in POOLS:
        for flag in flag_order(v[v["pool"] == pool]["flag"].unique()):
            g = v[(v["pool"] == pool) & (v["flag"] == flag)]
            cu = g[g["team"] == "custom"]
            verdicts = g.groupby("team")["verdict_r"].apply(lambda s: tuple(sorted(set(s))))
            agree = len(set(verdicts)) == 1
            cats = g["verdict_r"].value_counts()
            vtxt = "; ".join(f"{c}" + (f" ({n // 3} of 10 classes)" if 0 < n // 3 < 10 else "")
                             for c, n in cats.items())
            if not agree:
                vtxt += " (labellings differ)"
            partial = []
            for cls in CLS:
                x = g[g["cls"] == cls]
                nc, ni = int(x["cal_hit"].sum()), int(x["int_hit"].sum())
                if nc:
                    partial.append(f"{CLS_SHORT[cls]} (calibration, {nc} of 3)")
                if ni:
                    partial.append(f"{CLS_SHORT[cls]} (interaction, {ni} of 3)")
            testable = g[g["verdict_r"] == "no detectable effect"]
            qmin = testable["inter_q"].min() if len(testable) else np.nan
            variant = "sorted included" if flag == "sort" else "sorted excluded"
            halves = halves_text(cu["halves"].iloc[0])
            rows.append({"Pool": POOL_LONG[pool], "Flag": flag_label(flag), "Data": variant,
                         "Halves (AD/control units)": halves, "Verdict, all three labellings": vtxt,
                         "One criterion only (labellings meeting it)": "; ".join(partial) or "–",
                         "Smallest interaction q": f_p(qmin) if np.isfinite(qmin) else "–"})
            full.append({"pool": pool, "flag": flag, "variant": variant, "halves": cu["halves"].iloc[0],
                         "verdicts": vtxt, "partial": "; ".join(partial), "min_inter_q": qmin, "agree": agree})
    t = pd.DataFrame(rows)
    notes = ("Verdict rule (B3, written down after the full-data effects were seen and before any interaction or "
             "calibration result was read): a flag matters for a class only if the flag-by-condition interaction has "
             "BH q < 0.05 across the ten classes and a half departs from the full-data effect more than matched "
             "random subsets do (calibration p < 0.05; 1,000 subsets matched on donors per study and condition). "
             "Not assessable: a half has fewer than 3 AD or 3 control units. Not separable: counting only studies "
             "that hold both levels and both conditions, a level has fewer than 3 units of a condition. "
             "One criterion only: calibration p < 0.05 without interaction q < 0.05 (or the reverse), with the "
             "number of the three labellings (custom, fable5.1, ClawBio) in which it occurs; the labellings share "
             "donors, so agreement among them is not independent replication. Units: donors (GSE138852: pooled "
             "libraries); for chemistry, region and sort, a donor's libraries at one level. Halves as counted with "
             "the custom labels (identical for the three labellings except one GSE263468 control in the sorted-"
             "included data).")
    table_block("comp-headline", t, "Composition: verdict for each flag and pool, over the ten cell classes and the "
                "three teams' labels.", [P["verdicts"], P["flag_design"]], notes=notes, landscape=True,
                tsv=pd.DataFrame(full), widths=[12, 22, 14, 34, 34, 50, 10])
    return pd.DataFrame(full)


def one_criterion_table(v, V):
    x = v[v["cal_hit"] | v["int_hit"]].copy()
    rows = []
    for (pool, flag, cls), g in x.groupby(["pool", "flag", "cls"], sort=False):
        allg = v[(v["pool"] == pool) & (v["flag"] == flag) & (v["cls"] == cls)]
        teams = [t for t in TEAMS if g["team"].eq(t).any()]
        cu = allg[allg["team"] == "custom"].iloc[0]
        if flag.startswith("study:"):
            which = "leave-out half"
            pcs = ", ".join(f"{t} {f_p(allg[allg.team == t]['h1_pcal'].iloc[0])}" for t in TEAMS)
        else:
            def side(t):
                r = allg[allg.team == t].iloc[0]
                return "half 1" if (r["h1_pcal"] if np.isfinite(r["h1_pcal"]) else 1) <= \
                    (r["h2_pcal"] if np.isfinite(r["h2_pcal"]) else 1) else "half 2"
            which = ", ".join(sorted({f"{half_label(cu['level1']) if side(t) == 'half 1' else half_label(cu['level2'])}"
                                      for t in teams}))
            pcs = ", ".join(f"{t} {f_p(allg[allg.team == t]['min_pcal'].iloc[0])}" for t in TEAMS)
        qs = ", ".join(f"{t} {f_p(allg[allg.team == t]['inter_q'].iloc[0])}" for t in TEAMS)
        rows.append({"Pool": POOL_LONG[pool], "Flag": flag_label(flag), "Class": CLS_SHORT[cls],
                     "Criterion met": "calibration only" if g["cal_hit"].any() else "interaction only",
                     "Labellings": f"{len(teams)} of 3 ({', '.join(teams)})", "Half departing": which,
                     "Calibration p (custom, fable5.1, ClawBio)": pcs.replace("custom ", "").replace(
                         "fable5.1 ", "").replace("ClawBio ", ""),
                     "Interaction q (same order)": qs.replace("custom ", "").replace("fable5.1 ", "").replace(
                         "ClawBio ", ""),
                     "_n": len(teams), "_pool": pool, "_flag": flag})
    t = pd.DataFrame(rows).sort_values(["_pool", "_n", "_flag"], ascending=[False, False, True])
    t3 = t[t["_n"] == 3]
    for pool in POOLS:
        y = t3[t3["_pool"] == pool]
        V[f"partial3_{pool}"] = words_list([f"{r.Flag} ({r.Class})" for r in y.itertuples()])
        V[f"n_partial3_{pool}"] = str(len(y))
        z = t[(t["_pool"] == pool)]
        V[f"n_partial_any_{pool}"] = str(len(z))
    V["n_partial_interaction_only"] = str(int((t["Criterion met"] == "interaction only").sum()))
    show = t.drop(columns=["_n", "_pool", "_flag"])
    notes = ("Each row is a flag and class in which one criterion of the verdict rule is met in at least one "
             "labelling and the other is not, so the verdict stays 'no detectable effect'. Calibration p: share of "
             "1,000 matched random subsets departing from the full-data effect at least as much as the half "
             "(for a study flag, the half without the study). Interaction q: BH over the ten classes of that flag. "
             "Rows met in all three labellings come first. Partial evidence is listed, not promoted.")
    table_block("comp-one-criterion", show, "Composition: flags and classes that meet one criterion of the "
                "verdict rule only.", [P["verdicts"]], notes=notes, landscape=True, tsv=t,
                widths=[12, 24, 16, 14, 24, 14, 22, 22])
    return t


def labelling_table(V):
    ls = read_tsv(P["labelling_summary"])
    show = pd.DataFrame({
        "Pool": ls["pool"].map(POOL_LONG), "Data": ls["variant"].map({"primary": "sorted excluded",
                                                                      "with_sorted": "sorted included"}),
        "Pair": ls["a"] + " vs " + ls["b"], "Shared donors": ls["n_common_donors"],
        "Pearson r, ten effects": ls["pearson_r"].map(lambda x: f_num(x, 2)),
        "Same sign (of 10)": ls["same_sign"], "Largest difference (log2)": ls["max_abs_diff"].map(
            lambda x: f_num(x, 2)), "Classes whose difference interval excludes 0": ls["classes_diff_ci_excludes_0"]})
    table_block("comp-labelling", show, "Composition: agreement between the three teams' labels on the same donors.",
                [P["labelling_summary"], P["labelling_comparison"]],
                notes="Differences between labellings with 95% intervals from a paired bootstrap of donors (the same "
                      "donors drawn for both labellings), 1,000 resamples (B3 `labelling_comparison.tsv`). The "
                      "pairs share donors; each team ran its own quality control, so they kept different nuclei.",
                widths=[12, 14, 20, 8, 10, 8, 10, 12])
    prim = ls[ls["variant"] == "primary"]
    V["lab_r_range_primary"] = f_range(prim["pearson_r"])
    V["lab_r_range_all"] = f_range(ls["pearson_r"])
    V["lab_maxdiff_primary"] = f_num(prim["max_abs_diff"].max(), 2)
    V["lab_maxclasses_primary"] = str(int(prim["classes_diff_ci_excludes_0"].max()))
    return ls


def units_table(V):
    u = read_tsv(P["units_per_analysis"])
    cu = u[u["source"].str.startswith("cus") & (u["variant"] == "primary")]
    rows = []
    for st in S.STUDY_ORDER:
        r = {"Study": st}
        for pool in POOLS:
            x = cu[(cu["pool"] == pool) & (cu["flag"] == f"study:{st}") & (cu["level"] == "only")]
            r[POOL_LONG[pool]] = f"{int(x['AD'].iloc[0])}/{int(x['Control'].iloc[0])}" if len(x) else "–"
        rows.append(r)
    full = cu[cu["analysis"] == "full"]
    tot = {"Study": "All (primary analysis)"}
    for pool in POOLS:
        x = full[full["pool"] == pool]
        tot[POOL_LONG[pool]] = f"{int(x['AD'].iloc[0])}/{int(x['Control'].iloc[0])}"
    rows.append(tot)
    srt = u[u["source"].str.startswith("cus") & (u["variant"] == "with_sorted") & (u["analysis"] == "full")]
    tot2 = {"Study": "All, sorted material included"}
    for pool in POOLS:
        x = srt[srt["pool"] == pool]
        tot2[POOL_LONG[pool]] = f"{int(x['AD'].iloc[0])}/{int(x['Control'].iloc[0])}"
    rows.append(tot2)
    t = pd.DataFrame(rows)
    table_block("comp-units", t, "Composition: AD/control units per study in B3's analysis (custom labels).",
                [P["units_per_analysis"]],
                notes="A unit is a donor (GSE138852: a library pooling two donors) with at least 200 classed nuclei. "
                      "The primary analysis excludes sorted libraries: all of GSE327289 and GSE263468's NeuN+ "
                      "fraction, so GSE327289 is '–' here and enters only the sorted-included contrast. A study "
                      "with fewer than 3 units of a condition cannot be tested alone. Units can be fewer than the "
                      "deposited donors of section 1 because of these filters.",
                widths=[24, 14, 14])
    st = cu[(cu["flag"].str.startswith("study:")) & (cu["level"] == "only") & (cu["pool"] == "all")]
    few = st[(st["Control"] < 5) & (st["Control"] > 0)]
    V["few_control_units"] = words_list([f"{r.flag.split(':')[1]} ({r.Control})" for r in few.itertuples()])
    for pool in POOLS:
        x = full[full["pool"] == pool]
        V[f"units_{pool}"] = f"{int(x['AD'].iloc[0])} AD and {int(x['Control'].iloc[0])} control"


def full_table_appendix(v):
    """Every flag and class (custom numbers; verdicts of all three labellings)."""
    rows = []
    for pool in POOLS:
        for flag in flag_order(v[v["pool"] == pool]["flag"].unique()):
            g = v[(v["pool"] == pool) & (v["flag"] == flag)]
            cu = g[g["team"] == "custom"].set_index("cls")
            vset = set(g["verdict_r"])
            if vset <= {"not separable", "not assessable"} and len(vset) == 1:
                rows.append({"Pool": POOL_LONG[pool], "Flag": flag_label(flag), "Class": "all ten",
                             "Full data": "", "Half 1": "", "Half 2": "", "Calibration p (h1; h2)": "",
                             "Interaction log2, q": "", "Verdict (custom; fable5.1; ClawBio)": f"{vset.pop()} (all three)"})
                continue
            for cls in CLS:
                r = cu.loc[cls]
                vs = [g[(g.team == t) & (g.cls == cls)]["verdict_r"].iloc[0] for t in TEAMS]
                vtxt = f"{vs[0]} (all three)" if len(set(vs)) == 1 else "; ".join(vs)
                if r["cal_hit"]:
                    vtxt += "; custom: calibration only"
                pcal = (f_p(r["h1_pcal"]) + " (leave-out half)") if r["is_study"] else \
                    f"{f_p(r['h1_pcal'])}; {f_p(r['h2_pcal'])}"
                rows.append({"Pool": POOL_LONG[pool], "Flag": flag_label(flag) + f" ({half_label(r['level1'])}; "
                                                                                  f"{half_label(r['level2'])})",
                             "Class": CLS_SHORT[cls],
                             "Full data": f_ci(r["full"], r["full_lo"], r["full_hi"]),
                             "Half 1": f_ci(r["h1"], r["h1_lo"], r["h1_hi"]),
                             "Half 2": f_ci(r["h2"], r["h2_lo"], r["h2_hi"]),
                             "Calibration p (h1; h2)": pcal,
                             "Interaction log2, q": f"{f_num(r['inter'], 2, True)}, q {f_p(r['inter_q'])}",
                             "Verdict (custom; fable5.1; ClawBio)": vtxt})
    t = pd.DataFrame(rows)
    table_block("comp-full-table", t, "Composition: every flag and cell class. Effects with the custom labels; "
                "verdicts with all three.", [P["verdicts"]], landscape=True, small=True,
                notes="Effects: study-adjusted change in the class's centred log-ratio, AD minus control, log2, with "
                      "95% intervals from 1,000 bootstrap resamples of units within study and condition. Half 1 and "
                      "half 2 are named after the flag (for a study, the data without it and the study alone). "
                      "Calibration p and interaction q as in the composition headline table. Rows of flags that are "
                      "not separable or not assessable for every class are collapsed.",
                widths=[11, 26, 14, 18, 18, 18, 18, 14, 28])


# ------------------------------------------------------------------------------------------------ figures
def fig_verdicts(v, hl):
    pools = POOLS
    flags = {p: flag_order(v[v["pool"] == p]["flag"].unique()) for p in pools}
    heights = [len(flags[p]) for p in pools]
    fig, axes = plt.subplots(2, 1, figsize=(S.TEXT_WIDTH_IN, 0.21 * sum(heights) + 1.6),
                             gridspec_kw={"height_ratios": heights, "hspace": 0.35})
    for ax, pool in zip(axes, pools):
        fl = flags[pool]
        for i, flag in enumerate(fl):
            for j, cls in enumerate(CLS):
                g = v[(v["pool"] == pool) & (v["flag"] == flag) & (v["cls"] == cls)]
                vs = set(g["verdict_r"])
                vr = "matters" if "matters" in vs else sorted(vs)[0] if len(vs) == 1 else "no detectable effect"
                ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, facecolor=S.VERDICT_COLOURS[vr],
                                           edgecolor="white", linewidth=0.8, hatch=S.VERDICT_HATCH.get(vr, "")))
                nc, ni = int(g["cal_hit"].sum()), int(g["int_hit"].sum())
                label = ""
                if nc:
                    label += f"c{nc}"
                if ni:
                    label += f"i{ni}"
                if len(vs) > 1:
                    label += "≠"
                if label:
                    ax.text(j, i, label, ha="center", va="center", fontsize=6, color="black",
                            bbox=dict(boxstyle="round,pad=0.12", facecolor="white", edgecolor="none", alpha=0.9))
        ax.set_xlim(-0.5, len(CLS) - 0.5)
        ax.set_ylim(len(fl) - 0.5, -0.5)
        ylabels = []
        for flag in fl:
            h = hl[(hl["pool"] == pool) & (hl["flag"] == flag)]["halves"].iloc[0]
            h = halves_text(h)
            ylabels.append(f"{flag_label(flag)}  ({h})")
        ax.set_yticks(range(len(fl)), ylabels, fontsize=6.3)
        for lab, flag in zip(ax.get_yticklabels(), fl):
            lab.set_color("#222222")
        ax.set_xticks(range(len(CLS)), [CLS_SHORT[c] for c in CLS], rotation=35, ha="right", fontsize=6.5)
        ax.tick_params(length=0)
        ax.spines[:].set_visible(False)
        ax.set_title(S.POOL_LABELS[pool], fontsize=7.5)
        for i, flag in enumerate(fl):
            ax.add_patch(plt.Rectangle((-0.62, i - 0.5), 0.1, 1, color=S.FLAG_COLOURS[flag_base(flag)],
                                       clip_on=False))
    handles = [S.verdict_patch(x) for x in ["matters", "no detectable effect", "not separable", "not assessable"]]
    fig.legend(handles=handles, loc="lower center", ncol=4, bbox_to_anchor=(0.55, -0.02))
    stem = S.save(fig, figures_dir() / file_stem("fig", "comp-verdicts"))
    nd_exc = v[(v.pool == "exc")]["flag"].nunique()
    fig_block("comp-verdicts", stem,
              "Composition verdicts. One row per flag and pool, one column per cell class; colour: the verdict, the "
              "same with all three teams' labels (custom, fable5.1, ClawBio) in every cell. 'c' followed by a number: "
              "a half departs from the full data more than matched random subsets (calibration p < 0.05) in that many "
              "labellings, but the interaction is not significant, so the rule's second criterion is not met "
              "(one criterion only). Row labels give the AD/control units of each half (custom labels). Halves: "
              "donors (GSE138852: pooled libraries) with at least 200 classed nuclei; sorted material excluded "
              "except for the sort flag. No interval: verdicts; the numbers behind them are in the composition "
              "tables. Source: B3 `verdicts.tsv` (pooled objects of the custom, fable5.1 and ClawBio teams; "
              "ClawBio's ALL labels are its per-study labels).", [P["verdicts"]])


def by_class(df: pd.DataFrame) -> pd.DataFrame:
    """One row per class, in CLS order. Fails loudly on a duplicate or a missing class: a duplicate would shift
    every value onto the wrong row label (the fault found in the first draft of the full-effects figure)."""
    dup = df["cls"][df["cls"].duplicated()].tolist()
    assert not dup, f"duplicate rows for classes {dup}"
    missing = [c for c in CLS if c not in set(df["cls"])]
    assert not missing, f"missing classes {missing}"
    return df.set_index("cls").loc[CLS]


PLOTDATA: list[dict] = []


def record(fig_id, ax, points):
    """Record what was plotted, with the y tick label the axis shows at each point's row, for check_outputs."""
    labels = {int(round(t)): lab.get_text() for t, lab in zip(ax.get_yticks(), ax.get_yticklabels())}
    for p in points:
        PLOTDATA.append({"figure": fig_id, **p, "axis_label": labels.get(int(round(p["y"])), "")})


def write_plotdata():
    out = build_root() / "plotdata"
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(PLOTDATA).to_csv(out / "s5.tsv", sep="\t", index=False)


def forest(ax, y, est, lo, hi, color, marker, filled=True, size=11, lw=0.8, z=3):
    ax.hlines(y, lo, hi, color=color, linewidth=lw, zorder=z)
    ax.scatter(est, y, s=size, marker=marker, facecolor=color if filled else "white", edgecolor=color,
               linewidth=0.8, zorder=z + 1)


def full_effects(v, V):
    """Full-data effects in log2, taken from verdicts.tsv (log2, as B3's report). B3's effects.tsv holds the same
    estimates in natural-log units (no unit column): checked here and recorded."""
    lr = read_tsv(P["limma_results"])
    q = lr[(lr["analysis"] == "full") & (lr["model"] == "clr") & (lr["coef_name"] == "conditionAD")
           & (lr["variant"] == "primary")]
    assert not q.duplicated(["source", "class"]).any(), "limma_results: more than one primary full fit per class"
    e = v[(v["flag"] == "sex")][["source", "team", "pool", "cls", "full", "full_lo", "full_hi", "full_n"]].copy()
    e = e.rename(columns={"full": "effect", "full_lo": "ci_lo", "full_hi": "ci_hi"})
    e["n_ad"] = e["full_n"].str.split("/").str[0].astype(int)
    e["n_ctrl"] = e["full_n"].str.split("/").str[1].astype(int)
    e = e.merge(q[["source", "class", "q_bh"]].rename(columns={"class": "cls"}), on=["source", "cls"], how="left",
                validate="one_to_one")
    assert not e.duplicated(["source", "cls"]).any()
    ef = read_tsv(P["effects"])
    ef = ef[(ef["flag"] == "none") & (ef["variant"] == "primary")][["source", "cls", "effect"]]
    m = e.merge(ef, on=["source", "cls"], suffixes=("", "_effects_tsv"))
    ratio = (m["effect"] / m["effect_effects_tsv"]).median()
    V["effects_tsv_unit_ratio"] = f_num(ratio, 3)
    V["effects_tsv_is_ln"] = "yes" if abs(ratio - 1 / np.log(2)) < 0.01 else "no"
    return e


def fig_full(V, v):
    e = full_effects(v, V)
    fig, axes = plt.subplots(1, 2, figsize=(S.TEXT_WIDTH_IN, 3.0), sharey=True, gridspec_kw={"wspace": 0.08})
    off = {"custom": -0.22, "fable5.1": 0.0, "ClawBio": 0.22}
    pts = []
    for ax, pool in zip(axes, POOLS):
        g = e[e["pool"] == pool]
        for t in TEAMS:
            x = by_class(g[g["team"] == t])
            ys = np.arange(len(CLS)) + off[t]
            for yy, (cls, r) in zip(ys, x.iterrows()):
                forest(ax, yy, r["effect"], r["ci_lo"], r["ci_hi"], S.TEAM_COLOURS[t], S.TEAM_MARKERS[t],
                       filled=r["q_bh"] < ALPHA)
                pts.append((ax, {"pool": pool, "team": t, "cls": cls, "flag": "none", "quantity": "full",
                                 "value": r["effect"], "y": yy}))
        ax.axvline(0, color="#999999", linewidth=0.6, zorder=0)
        n = g.iloc[0]
        ax.set_title(f"{S.POOL_LABELS[pool]}\n{int(n['n_ad'])} AD, {int(n['n_ctrl'])} control units", fontsize=7.2)
        ax.grid(axis="x", color="#EEEEEE", linewidth=0.5)
    fig.supxlabel("AD − control: log2 change in the class's centred log-ratio", fontsize=7, y=0.02)
    axes[0].set_yticks(range(len(CLS)), [CLS_SHORT[c] for c in CLS])
    axes[0].set_ylim(len(CLS) - 0.5, -0.5)
    handles = [Line2D([], [], marker=S.TEAM_MARKERS[t], color=S.TEAM_COLOURS[t], linestyle="-", markersize=4,
                      label=f"{t} labels") for t in TEAMS]
    handles += [Line2D([], [], marker="o", color="#444444", linestyle="", markersize=4, label="filled: BH q < 0.05"),
                Line2D([], [], marker="o", markerfacecolor="white", color="#444444", linestyle="", markersize=4,
                       label="open: q ≥ 0.05")]
    fig.legend(handles=handles, loc="lower center", ncol=5, bbox_to_anchor=(0.5, -0.12))
    for ax, p in pts:
        record("comp-full", axes[0], [p])
    stem = S.save(fig, figures_dir() / file_stem("fig", "comp-full"))
    fig_block("comp-full", stem,
              "The finding being tested: the change in each class's share, AD against control, in the full data "
              "with sorted material excluded, by whose labels are used. Effect: study-adjusted change in the "
              "class's log-ratio to the geometric mean of the ten classes, log2. Bars: 95% intervals from 1,000 "
              "bootstrap resamples of units (donors; GSE138852 pooled libraries) within study and condition. Filled "
              "markers: BH q < 0.05 across the ten classes (limma, robust empirical Bayes). The three labellings "
              "share donors. Source: B3 `verdicts.tsv` (effects, log2) and `limma_results.tsv` (q) (custom, "
              "fable5.1 and ClawBio pooled objects; ClawBio's ALL labels are its per-study labels).",
              [P["verdicts"], P["limma_results"], P["effects"]])
    # values
    for pool in POOLS:
        g = e[e["pool"] == pool]
        for cls in ("gaba", "micro"):
            x = g[g["cls"] == cls]
            V[f"full_{cls}_{pool}_range"] = f_range(x["effect"], 2, True)
            sig = x[x["q_bh"] < ALPHA]["team"].tolist()
            V[f"full_{cls}_{pool}_sig"] = words_list(sig) if sig else "none of the three"
            V[f"full_{cls}_{pool}_nsig"] = str(len(sig))
            for t in TEAMS:
                y = x[x["team"] == t].iloc[0]
                V[f"full_{cls}_{pool}_{t}"] = f_ci(y["effect"], y["ci_lo"], y["ci_hi"])
                V[f"q_{cls}_{pool}_{t}"] = f_p(y["q_bh"])
        others = g[~g["cls"].isin(["gaba", "micro"])]
        V[f"n_other_sig_{pool}"] = str(int((others["q_bh"] < ALPHA).sum()))
    return e


def fig_halves(v, pool, ident, ncol):
    cu = v[(v["team"] == "custom") & (v["pool"] == pool) & (v["verdict_r"] == "no detectable effect")]
    flags = flag_order(cu["flag"].unique())
    n = len(flags)
    nrow = int(np.ceil(n / ncol))
    fig, axes = plt.subplots(nrow, ncol, figsize=(S.TEXT_WIDTH_IN, 2.5 * nrow + 0.4), sharey=True,
                             gridspec_kw={"wspace": 0.1, "hspace": 0.75})
    axes = np.atleast_1d(axes).ravel()
    pts = []
    for ax, flag in zip(axes, flags):
        g = by_class(cu[cu["flag"] == flag])
        col = S.FLAG_COLOURS[flag_base(flag)]
        ys = np.arange(len(CLS))
        for yy, (cls, r) in zip(ys, g.iterrows()):
            for qn, dy in (("full", -0.22), ("h1", 0.0), ("h2", 0.22)):
                pts.append({"pool": pool, "team": "custom", "cls": cls, "flag": flag, "quantity": qn,
                            "value": r[qn], "y": yy + dy})
            forest(ax, yy - 0.22, r["full"], r["full_lo"], r["full_hi"], "black", "D", size=9)
            forest(ax, yy, r["h1"], r["h1_lo"], r["h1_hi"], col, "o", filled=True)
            forest(ax, yy + 0.22, r["h2"], r["h2_lo"], r["h2_hi"], col, "o", filled=False)
            pc = [r["h1_pcal"]] if r["is_study"] else [r["h1_pcal"], r["h2_pcal"]]
            for k, p in enumerate(pc):
                if np.isfinite(p) and p < ALPHA:
                    ax.scatter(r["h1"] if k == 0 else r["h2"], yy + (0 if k == 0 else 0.22), s=55,
                               facecolor="none", edgecolor="black", linewidth=0.7, zorder=6)
        ax.axvline(0, color="#999999", linewidth=0.6, zorder=0)
        r0 = g.iloc[0]
        title = flag_label(flag).replace("Study left out: ", "")
        h1n, h2n = r0["h1_n"], r0["h2_n"]
        ax.set_title(f"{title}\n● {half_label(r0['level1'])} {h1n}\n○ {half_label(r0['level2'])} {h2n}",
                     fontsize=6.3, color="black")
        ax.tick_params(axis="x", labelsize=6)
        ax.grid(axis="x", color="#EEEEEE", linewidth=0.5)
    for ax in axes[n:]:
        ax.axis("off")
    axes[0].set_yticks(range(len(CLS)), [CLS_SHORT[c] for c in CLS])
    axes[0].set_ylim(len(CLS) - 0.5, -0.6)
    for k in range(0, n, ncol):
        axes[k].set_yticks(range(len(CLS)), [CLS_SHORT[c] for c in CLS])
    fig.supxlabel("AD − control, log2 change in centred log-ratio", fontsize=7, y=0.0)
    record(ident, axes[0], pts)
    handles = [Line2D([], [], marker="D", color="black", markersize=3.5, label="full data"),
               Line2D([], [], marker="o", color="#555555", markersize=4, label="half 1 (●)"),
               Line2D([], [], marker="o", color="#555555", markerfacecolor="white", markersize=4,
                      label="half 2 (○)"),
               Line2D([], [], marker="o", markerfacecolor="none", markeredgecolor="black", linestyle="",
                      markersize=7, label="calibration p < 0.05")]
    fig.legend(handles=handles, loc="lower center", ncol=4, bbox_to_anchor=(0.5, -0.06 if nrow > 1 else -0.12))
    stem = S.save(fig, figures_dir() / file_stem("fig", ident))
    fig_block(ident, stem,
              f"Each half against the full data, {S.POOL_LABELS[pool]}, for the flags that can be tested there "
              f"(assessable and separable), custom labels. Diamond: full data; filled and open circles: the flag's "
              f"two halves (for a study: the data without it, and the study alone), with their AD/control units in "
              f"the panel title. Bars: 95% intervals from 1,000 bootstrap resamples of units within study and "
              f"condition. Ringed: the half departs from the full data more than in 95% of 1,000 random subsets "
              f"matched on donors per study and condition (for a study, the half without it, matched per "
              f"condition). Sorted material excluded, except in the sort panel, where the full data include it. A "
              f"half's estimate differing from the full data is not by itself evidence that the flag matters: the "
              f"interaction test decides (composition headline table). Source: B3 `verdicts.tsv`, custom team's "
              f"pooled object.", [P["verdicts"]])


def fig_calibration(v):
    rows = []
    for pool in POOLS:
        cu = v[(v["pool"] == pool) & (v["verdict_r"] == "no detectable effect")]
        for flag in flag_order(cu["flag"].unique()):
            g = cu[cu["flag"] == flag]
            levels = ["h1"] if flag.startswith("study:") else ["h1", "h2"]
            for h in levels:
                lev = g[f"level{h[1]}"].iloc[0]
                n = g[g.team == "custom"][f"{h}_n"].iloc[0]
                rows.append((pool, flag, h, f"{flag_label(flag).replace('Study left out: ', 'without ')}"
                             + ("" if flag.startswith("study:") else f": {half_label(lev)}") + f" ({n})"))
    fig, axes = plt.subplots(1, 2, figsize=(S.TEXT_WIDTH_IN, 0.17 * max(
        sum(1 for r in rows if r[0] == p) for p in POOLS) + 1.4), gridspec_kw={"wspace": 0.95,
                                                                              "width_ratios": [1, 1]})
    cmap = plt.get_cmap("Blues")
    for ax, pool in zip(axes, POOLS):
        rr = [r for r in rows if r[0] == pool]
        for i, (_, flag, h, lab) in enumerate(rr):
            for j, cls in enumerate(CLS):
                g = v[(v["pool"] == pool) & (v["flag"] == flag) & (v["cls"] == cls)].set_index("team")
                pcs = g[f"{h}_pcal"]
                pc = pcs.loc["custom"]
                k = int((pcs < ALPHA).sum())
                val = -np.log10(max(pc, 1e-3))
                ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, facecolor=cmap(min(val / 3, 1) * 0.85 + 0.05),
                                           edgecolor="white", linewidth=0.6))
                if k:
                    ax.text(j, i, str(k), ha="center", va="center", fontsize=6,
                            color="white" if val > 1.6 else "black", fontweight="bold")
        ax.set_xlim(-0.5, len(CLS) - 0.5)
        ax.set_ylim(len(rr) - 0.5, -0.5)
        ax.set_yticks(range(len(rr)), [r[3] for r in rr], fontsize=6)
        ax.set_xticks(range(len(CLS)), [CLS_SHORT[c] for c in CLS], rotation=40, ha="right", fontsize=6)
        ax.tick_params(length=0)
        ax.spines[:].set_visible(False)
        ax.set_title(S.POOL_LABELS[pool], fontsize=7.2)
    sm = plt.cm.ScalarMappable(cmap=cmap, norm=plt.Normalize(0, 3))
    cb = fig.colorbar(sm, ax=axes, orientation="horizontal", fraction=0.04, pad=0.22, aspect=40)
    cb.set_ticks([0, 1, np.log10(20), 2, 3], labels=["1", "0.1", "0.05", "0.01", "≤ 0.001"])
    cb.set_label("Calibration p, custom labels (share of matched random subsets departing at least as far)",
                 fontsize=6.5)
    cb.ax.tick_params(labelsize=6)
    stem = S.save(fig, figures_dir() / file_stem("fig", "comp-calibration"))
    fig_block("comp-calibration", stem,
              "How far each half departs from the full data, against matched random subsets. Rows: the halves of "
              "the assessable, separable flags (for a study, the half without it), with their AD/control units; "
              "columns: cell classes. Shade: calibration p with the custom labels, the share of 1,000 random subsets "
              "(matched on units per study and condition; per condition for a study left out) whose effect departs "
              "from the full-data effect at least as much as the half's. Number: how many of the three labellings "
              "give p < 0.05 in that cell. With about 20 halves and 10 classes per labelling, some p < 0.05 are "
              "expected by chance; B3 reports the share per labelling against the 5% expected. No interval: p "
              "values; effects with intervals are in the half figures. Source: B3 `verdicts.tsv`.", [P["verdicts"]])


def fig_sort(V):
    sc = read_tsv(P["sort_contrast"])
    fig, axes = plt.subplots(1, 2, figsize=(S.TEXT_WIDTH_IN, 3.0), sharey=True, gridspec_kw={"wspace": 0.08})
    off = {"custom": -0.22, "fable5.1": 0.0, "ClawBio": 0.22}
    pts = []
    for ax, pool in zip(axes, POOLS):
        g = sc[sc["pool"] == pool]
        for t in TEAMS:
            x = by_class(g[g["team"] == t])
            for yy, (cls, r) in zip(np.arange(len(CLS)) + off[t], x.iterrows()):
                forest(ax, yy, r["shift"], r["shift_lo"], r["shift_hi"], S.TEAM_COLOURS[t], S.TEAM_MARKERS[t],
                       filled=bool(r["ci_excludes_0"]))
                pts.append({"pool": pool, "team": t, "cls": cls, "flag": "sort", "quantity": "shift",
                            "value": r["shift"], "y": yy})
        ax.axvline(0, color="#999999", linewidth=0.6, zorder=0)
        n = g.iloc[0]
        ax.set_title(f"{S.POOL_LABELS[pool]}\nunits {int(n['n_units_sorted_excluded'])} without → "
                     f"{int(n['n_units_sorted_included'])} with sorted material", fontsize=7)
        ax.grid(axis="x", color="#EEEEEE", linewidth=0.5)
    fig.supxlabel("Shift in the AD − control effect (log2): with sorted material minus without", fontsize=7,
                  y=0.02)
    axes[0].set_yticks(range(len(CLS)), [CLS_SHORT[c] for c in CLS])
    axes[0].set_ylim(len(CLS) - 0.5, -0.5)
    record("comp-sort", axes[0], pts)
    handles = [Line2D([], [], marker=S.TEAM_MARKERS[t], color=S.TEAM_COLOURS[t], markersize=4, label=f"{t} labels")
               for t in TEAMS]
    handles += [Line2D([], [], marker="o", color="#444444", linestyle="", markersize=4,
                       label="filled: interval excludes 0")]
    fig.legend(handles=handles, loc="lower center", ncol=4, bbox_to_anchor=(0.5, -0.12))
    stem = S.save(fig, figures_dir() / file_stem("fig", "comp-sort"))
    fig_block("comp-sort", stem,
              "What including sorted material does to the composition finding. Shift: the AD-against-control effect "
              "with sorted libraries included (each GSE263468 donor's NeuN+ and all-nuclei libraries summed; "
              "GSE327289 added) minus the effect without them. Bars: 95% intervals from 1,000 paired bootstrap "
              "resamples of donors. In excGSE263468 the sorted material is GSE327289 alone, so this panel shows what "
              "adding that study does: sorting cannot be separated from GSE327289's other differences (region, "
              "cohort). In ALL, GSE263468's NeuN+ fraction is compared within donors. Source: B3 "
              "`sort_contrast.tsv` (custom, fable5.1 and ClawBio labels).", [P["sort_contrast"]])
    return sc


# ------------------------------------------------------------------------------------------------ values
def values_misc(v, sc, ls, V):
    V["n_rows"] = str(len(v))
    V["n_matters"] = str(int((v["verdict_r"] == "matters").sum()))
    cons = read_tsv(P["verdicts_consensus"])
    dis = int(((cons["verdict_custom"] != cons["verdict_fable5.1"]) |
               (cons["verdict_custom"] != cons["verdict_ClawBio"])).sum())
    V["n_verdict_disagreements"] = str(dis)
    V["n_flag_class_cells"] = str(len(cons))
    for pool in POOLS:
        x = v[(v["pool"] == pool) & (v["team"] == "custom")]
        byflag = x.groupby("flag")["verdict_r"].agg(lambda s: tuple(sorted(set(s))))
        V[f"flags_ns_{pool}"] = words_list([flag_label(f) for f, s in byflag.items() if s == ("not separable",)])
        V[f"flags_na_{pool}"] = words_list([flag_label(f) for f, s in byflag.items() if s == ("not assessable",)])
        V[f"flags_tested_{pool}"] = words_list([flag_label(f) for f in flag_order(byflag.index)
                                                if "no detectable effect" in byflag[f] or "matters" in byflag[f]])
    # sort: excGSE263468 is GSE327289 alone
    lib = read_tsv(analysis_dir("metadata_structure") / "tables" / "library_flags.tsv", dtype=str)
    srt = lib[(lib["sort_flag"] == "sorted") & (lib["study"] != "GSE263468")]["study"].unique()
    V["sorted_studies_exc"] = words_list(sorted(srt))
    sx = sc[sc["pool"] == "exc"]
    for cls in ("micro", "gaba", "opc"):
        g = sx[sx["cls"] == cls]
        V[f"sort_shift_exc_{cls}"] = f_range(g["shift"], 2, True)
        V[f"sort_excl0_exc_{cls}"] = str(int(g["ci_excludes_0"].sum()))
        V[f"sort_before_exc_{cls}"] = f_range(g["effect_sorted_excluded"], 2, True)
        V[f"sort_after_exc_{cls}"] = f_range(g["effect_sorted_included"], 2, True)
    g = sx[sx["cls"] == "gaba"]
    red = 1 - g["effect_sorted_included"] / g["effect_sorted_excluded"]
    V["sort_gaba_reduction_exc"] = f"{int(round(red.min() * 100))}% to {int(round(red.max() * 100))}%"
    V["sort_gaba_reduction_min_team"] = g.loc[red.idxmin(), "team"]
    sa = sc[sc["pool"] == "all"]
    excl = sa[sa["ci_excludes_0"]]
    by = excl.groupby("cls")["team"].nunique()
    V["sort_all_classes_excl0_all3"] = words_list([CLS_SHORT[c] for c, n in by.items() if n == 3])
    g = sa[sa["cls"] == "opc"]
    V["sort_shift_all_opc"] = f_range(g["shift"], 2, True)
    V["sort_all_opc_flips"] = str(int(g["sign_flips"].sum()))
    V["max_abs_shift"] = f_num(sc["shift"].abs().max(), 2)
    vs = v[(v["flag"] == "sort") & (v["pool"] == "exc")]
    for cls in ("micro", "gaba"):
        g = vs[vs["cls"] == cls]
        V[f"sort_inter_exc_{cls}"] = f_range(g["inter"], 1, True)
        V[f"sort_interq_exc_{cls}_max"] = f_p(g["inter_q"].max())
    va = v[(v["flag"] == "sort") & (v["pool"] == "all")]
    V["sort_all_min_q"] = f_p(va["inter_q"].min())
    for pool in POOLS:
        o = v[(v["pool"] == pool) & (v["flag"] != "sort")]
        V[f"min_q_nonsort_{pool}"] = f_p(o["inter_q"].min())
        oo = o[o["verdict_r"] == "no detectable effect"]
        V[f"min_q_tested_{pool}"] = f_p(oo["inter_q"].min())
    # largest half departure from the full data among testable flags (to compare with the sort shift)
    t = v[(v["verdict_r"] == "no detectable effect") & (v["flag"] != "sort") & (~v["is_study"])]
    dep = pd.concat([(t["h1"] - t["full"]).abs(), (t["h2"] - t["full"]).abs()])
    V["max_half_departure"] = f_num(dep.max(), 2)
    # labelling: custom stronger in exc
    lc = read_tsv(P["labelling_comparison"])
    x = lc[(lc["pool"] == "exc") & (lc["variant"] == "primary") & (lc["cls"].isin(["gaba", "micro"]))]
    x = x[(x["a"] == "custom") | (x["b"] == "custom")]
    diffs = np.where(x["a"] == "custom", x["diff"], -x["diff"]).astype(float)
    signed = [d if c == "micro" else -d for d, c in zip(diffs, x["cls"])]
    V["custom_stronger_exc"] = f_range(signed, 2)
    V["custom_stronger_exc_ci_excl0"] = f"{int(x['ci_excludes_0'].sum())} of {len(x)}"
    # global calibration rates
    gc = read_tsv(P["global_checks"])
    V["global_pcal_range"] = f"{int(round(gc['share_pcal_lt_005'].min() * 100))}% to " \
                             f"{gc['share_pcal_lt_005'].max() * 100:.1f}%".replace(".0%", "%")
    V["global_inter_q_hits"] = str(int(gc["n_inter_q_lt_005"].sum()))
    top = gc.sort_values("share_pcal_lt_005", ascending=False).iloc[0]
    V["global_top"] = f"{top['team']}, {POOL_LONG[top['pool']]} {top['kind']} tests: " \
                      f"{int(round(top['share_pcal_lt_005'] * top['n_tests_calibration']))} of " \
                      f"{int(top['n_tests_calibration'])}"
    # sort halves among ClawBio ALL calibration hits (B3 report says 8 of 21)
    cla = v[(v["team"] == "ClawBio") & (v["pool"] == "all") & (~v["is_study"]) &
            (v["verdict_r"] == "no detectable effect")]
    hits = ((cla["h1_pcal"] < ALPHA).astype(int) + (cla["h2_pcal"] < ALPHA).astype(int))
    V["clawbio_all_hits"] = str(int(hits.sum()))
    V["clawbio_all_sort_hits"] = str(int(hits[cla["flag"] == "sort"].sum()))


def b1_version(V):
    """Which version of B1's donor flags B3 used, and what has changed since."""
    if not B1_USED.exists():
        V["b1_version_note"] = "B3's copy of B1's flags was not found"
        return
    a = read_tsv(B1_USED, dtype=str).set_index("donor_id")
    b = read_tsv(B1_NOW, dtype=str).set_index("donor_id")
    V["b1_used_sha"] = source_record(B1_USED)["sha256"]
    V["b1_now_sha"] = source_record(B1_NOW)["sha256"]
    changes = []
    for c in ["condition", "sex_flag", "chemistry_flag", "region_flag", "sort_flag", "apoe4_flag",
              "age_flag_ALL", "age_flag_excGSE263468", "pmi_flag_ALL", "pmi_flag_excGSE263468"]:
        if c in a.columns and c in b.columns:
            x = a[c].fillna("") != b.loc[a.index, c].fillna("")
            if x.any():
                changes.append(f"`{c}` for {int(x.sum())} donors ({words_list(sorted(set(b.loc[x[x].index, 'study'])))})")
    V["b1_changes"] = words_list(changes) if changes else "no flag value"
    V["b1_changed"] = "yes" if changes else "no"


def write_verdicts(v):
    """Per pool and flag, the summary category for the report's flag-by-finding matrix."""
    rows = []
    for pool in POOLS:
        for flag in flag_order(v[v["pool"] == pool]["flag"].unique()):
            g = v[(v["pool"] == pool) & (v["flag"] == flag)]
            s = set(g["verdict_r"])
            if "matters" in s:
                cat = "matters"
            elif "no detectable effect" in s:
                cat = "no detectable effect"
            else:
                cat = sorted(s)[0]
            ncls = g[g["verdict_r"] == "no detectable effect"]["cls"].nunique()
            npart = g[g["cal_hit"] | g["int_hit"]]["cls"].nunique()
            detail = {"no detectable effect": f"{ncls} classes tested" + (f"; 1 crit. in {npart}" if npart else ""),
                      "not separable": "split along study lines", "not assessable": f"< {MIN_DONORS} units in a half",
                      "matters": ""}[cat]
            rows.append({"analysis": KEY, "pool": POOL_LONG[pool], "flag": flag_base(flag), "flag_detail": flag,
                         "category": cat, "detail": detail, "partial": npart})
    out = build_root() / "verdicts"
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(out / f"{KEY}.tsv", sep="\t", index=False)


def main():
    V = Values("s5")
    if not included(KEY):
        frag("s5_body", pending_block(KEY))
        V.write()
        return
    v = load()
    hl = headline_table(v, V)
    one_criterion_table(v, V)
    ls = labelling_table(V)
    units_table(V)
    full_table_appendix(v)
    fig_verdicts(v, hl)
    fig_full(V, v)
    fig_halves(v, "exc", "comp-halves-exc", ncol=4)
    fig_halves(v, "all", "comp-halves-all", ncol=5)
    fig_calibration(v)
    sc = fig_sort(V)
    values_misc(v, sc, ls, V)
    b1_version(V)
    write_verdicts(v)
    write_plotdata()
    frag("s5_body", "")
    V.write()


if __name__ == "__main__":
    main()
