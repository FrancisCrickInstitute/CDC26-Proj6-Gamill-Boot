"""Section 5, composition (B3, version 2, after the independent review): does the AD-against-control change in
cell-class composition hold, and does any flag modify it?

Reads B3's version-2 tables (analyses/metadata_sensitivity_composition/tables/):
  corr_full.tsv (full-data effects, six-class log-ratio), corr_meta.tsv (random effects, HKSJ),
  corr_g63_sensitivity.tsv (GSE263468's region and chemistry mix), corr_verdicts.tsv (within-study interactions,
  power, verdicts), corr_robustness.tsv (leave one donor out), corr_gse327289.tsv (GSE327289 on
  log2(microglia/astrocyte)), neun_paired.tsv (NeuN+ against all nuclei within donor and region),
  corr_labelling.tsv, core_units_per_analysis.tsv, astro_models.tsv, astro_within_study.tsv.
Units: B3's tables give effects in natural-log units except corr_verdicts.tsv, corr_robustness.tsv,
neun_paired.tsv and sort_decomposition_all.tsv, which are in log2 (checked here: corr_verdicts / corr_interactions
= 1/ln 2). Everything shown is log2, as in B3's report.
Writes the section's figures and tables, values s5.*, build/plotdata/s5.tsv and build/verdicts/B3.tsv.
"""
from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

import rstyle as S
from rcommon import (ANALYSES, MIN_DONORS, Values, analysis_dir, build_root, f_ci, f_num, f_p, f_range, fig_block,
                     figures_dir, file_stem, frag, included, pending_block, read_tsv, table_block, tables_of,
                     words_list)

KEY = "B3"
D = analysis_dir("metadata_sensitivity_composition")
T = tables_of("B3")
NAMES = ["corr_full", "corr_meta", "corr_g63_sensitivity", "corr_verdicts", "corr_interactions", "corr_robustness",
         "corr_gse327289", "neun_paired", "corr_labelling", "core_units_per_analysis", "astro_models",
         "astro_within_study", "sort_decomposition_all", "astro_checks", "mincount_comparison_studymin20", "lamp5_full"]
P = {n: T / f"{n}.tsv" for n in NAMES}
LOG2 = 1 / np.log(2)

POOLS = ["exc", "all"]
POOL_LONG = {"exc": "excGSE263468", "all": "ALL"}
CLS = ["glut", "gaba", "astro", "oligo", "opc", "micro"]
CLS_SHORT = {"glut": "Glutamatergic", "gaba": "GABAergic", "astro": "Astrocyte", "oligo": "Oligodendrocyte",
             "opc": "OPC", "micro": "Microglia (+PVM)"}
TEAMS = S.TEAM_ORDER
TEAM_OF = {"cus": "custom", "fab": "fable5.1", "cla": "ClawBio"}
VORDER = ["matters", "candidate", "no detectable effect", "not separable", "not assessable"]
VMAP = {"matters": "matters", "candidate": "candidate", "no detectable modification": "no detectable effect",
        "not separable": "not separable", "not assessable": "not assessable"}
ALPHA = 0.05


def team_of(source):
    return TEAM_OF[str(source)[:3]]


def flag_base(f):
    f = str(f)
    if f.startswith("study:"):
        return "study"
    return f.replace("_continuous", "")


def flag_label(f):
    f = str(f)
    if f.startswith("study:"):
        return f"Study left out: {f.split(':')[1]}"
    lab = S.FLAG_LABELS[flag_base(f)]
    return lab + (" (continuous)" if f.endswith("_continuous") else "")


def flag_order(flags):
    return sorted(flags, key=lambda f: (S.FLAG_ORDER.index(flag_base(f)), f))


# ------------------------------------------------------------------------------------------------ helpers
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


def load(V):
    cf = read_tsv(P["corr_full"])
    cf = cf[cf["model"] == "clr"].copy()
    for c in ("estimate", "ci_lo", "ci_hi"):
        cf[c] = cf[c] * LOG2
    cf["team"] = cf["source"].map(team_of)
    assert not cf.duplicated(["source", "cls"]).any()
    cm = read_tsv(P["corr_meta"])
    for c in ("re_estimate", "ci_lo", "ci_hi", "covariate_estimate"):
        cm[c] = cm[c] * LOG2
    cm["team"] = cm["source"].map(team_of)
    v = read_tsv(P["corr_verdicts"])
    v["verdict_r"] = v["verdict"].map(VMAP)
    assert v["verdict_r"].notna().all(), set(v["verdict"])
    it = read_tsv(P["corr_interactions"])
    m = v.merge(it, on=["source", "pool", "flag", "cls"], suffixes=("", "_i"))
    ratio = (m["estimate"] / m["estimate_i"]).dropna()
    V["unit_ratio"] = f_num(ratio.median(), 3)
    assert abs(ratio.median() - LOG2) < 1e-3, "corr_verdicts is not log2 of corr_interactions"
    return cf, cm, v


# ------------------------------------------------------------------------------------------------ figures
def fig_full(cf, cm, V):
    fig, axes = plt.subplots(1, 4, figsize=(S.TEXT_WIDTH_IN, 2.6), sharey=True, gridspec_kw={"wspace": 0.1})
    off = {"custom": -0.22, "fable5.1": 0.0, "ClawBio": 0.22}
    pts = []
    for k, pool in enumerate(POOLS):
        for j, model in enumerate(("fixed", "random")):
            ax = axes[2 * k + j]
            for t in TEAMS:
                if model == "fixed":
                    x = by_class(cf[(cf["pool"] == pool) & (cf["team"] == t)])
                    est, lo, hi, filled = x["estimate"], x["ci_lo"], x["ci_hi"], x["q_within"] < ALPHA
                else:
                    x = by_class(cm[(cm["pool"] == pool) & (cm["team"] == t)])
                    est, lo, hi = x["re_estimate"], x["ci_lo"], x["ci_hi"]
                    filled = (x["ci_lo"] > 0) | (x["ci_hi"] < 0)
                for yy, cls in zip(np.arange(len(CLS)) + off[t], CLS):
                    forest(ax, yy, est[cls], lo[cls], hi[cls], S.TEAM_COLOURS[t], S.TEAM_MARKERS[t],
                           filled=bool(filled[cls]))
                    pts.append((ax, {"pool": pool, "team": t, "cls": cls, "flag": model, "quantity": "effect",
                                     "value": float(est[cls]), "y": yy}))
            ax.axvline(0, color="#999999", linewidth=0.6, zorder=0)
            ax.grid(axis="x", color="#EEEEEE", linewidth=0.5)
            n = cf[(cf["pool"] == pool)].iloc[0]
            short = {"exc": "exc", "all": "ALL"}[pool]
            title = (f"{short}: study fixed\n{int(n['n_ad'])}/{int(n['n_ctrl'])} units"
                     if model == "fixed" else
                     f"{short}: study random\n{int(cm[cm['pool'] == pool]['k_studies'].iloc[0])} studies")
            ax.set_title(title, fontsize=6.6)
            ax.tick_params(axis="x", labelsize=6)
    axes[0].set_yticks(range(len(CLS)), [CLS_SHORT[c] for c in CLS])
    axes[0].set_ylim(len(CLS) - 0.5, -0.5)
    fig.supxlabel("AD − control: log2 change in the class's log-ratio to the six-class geometric mean", fontsize=7,
                  y=0.02)
    for ax, p in pts:
        record("comp-full", axes[0], [p])
    handles = [Line2D([], [], marker=S.TEAM_MARKERS[t], color=S.TEAM_COLOURS[t], markersize=4, label=f"{t} labels")
               for t in TEAMS]
    handles += [Line2D([], [], marker="o", color="#444444", linestyle="", markersize=4,
                       label="filled: q < 0.05 (fixed) / interval excludes 0 (random)")]
    fig.legend(handles=handles, loc="lower center", ncol=4, bbox_to_anchor=(0.5, -0.14), fontsize=6.2)
    stem = S.save(fig, figures_dir() / file_stem("fig", "comp-full"))
    fig_block("comp-full", stem,
              "The finding being tested, after the review: the change in each core class's share, AD against "
              "control, with sorted material excluded, measured over the six classes present in every unit "
              "(glutamatergic, GABAergic, astrocyte, oligodendrocyte, OPC, microglia), by whose labels are used. "
              "Left of each pair: study as a fixed covariate (limma; bars: 95% moderated-t intervals; filled: BH "
              "q < 0.05 over the six classes). Right: study as random (DerSimonian–Laird estimate with 95% "
              "Hartung–Knapp–Sidik–Jonkman intervals over the four or five studies with both conditions; filled: "
              "interval excludes 0). Units: donors (GSE138852: pooled libraries) with at least 200 nuclei of the six "
              "classes. Source: B3 `corr_full.tsv`, `corr_meta.tsv`, version 2 (custom, fable5.1 and ClawBio "
              "pooled objects; ClawBio's ALL labels are its per-study labels).", [P["corr_full"], P["corr_meta"]])
    # values
    for pool in POOLS:
        for cls in ("gaba", "micro"):
            x = cf[(cf["pool"] == pool) & (cf["cls"] == cls)]
            V[f"full_{cls}_{pool}_range"] = f_range(x["estimate"], 2, True)
            V[f"full_{cls}_{pool}_qmax"] = f_p(x["q_within"].max())
            V[f"full_{cls}_{pool}_nsig"] = str(int((x["q_within"] < ALPHA).sum()))
            for t in TEAMS:
                y = x[x["team"] == t].iloc[0]
                V[f"full_{cls}_{pool}_{t}"] = f_ci(y["estimate"], y["ci_lo"], y["ci_hi"])
            r = cm[(cm["pool"] == pool) & (cm["cls"] == cls)]
            V[f"re_{cls}_{pool}_excl0"] = str(int(((r["ci_lo"] > 0) | (r["ci_hi"] < 0)).sum()))
            V[f"re_{cls}_{pool}_I2"] = f"{r['I2'].min() * 100:.0f}% to {r['I2'].max() * 100:.0f}%"
        other = cf[(cf["pool"] == pool) & ~cf["cls"].isin(["gaba", "micro"])]
        V[f"n_other_sig_{pool}"] = str(int((other["q_within"] < ALPHA).sum()))
    V["full_gaba_range"] = f_range(cf[cf["cls"] == "gaba"]["estimate"], 2, True)
    V["full_micro_range"] = f_range(cf[cf["cls"] == "micro"]["estimate"], 2, True)
    V["full_both_qmax"] = f_p(cf[cf["cls"].isin(["gaba", "micro"])]["q_within"].max())
    V["re_any_excl0"] = str(int(((cm["cls"].isin(["gaba", "micro"])) & ((cm["ci_lo"] > 0) | (cm["ci_hi"] < 0))).sum()))
    V["re_n_fits"] = str(int(cm["cls"].isin(["gaba", "micro"]).sum()))
    V["re_I2_max"] = f"{cm[cm['cls'].isin(['gaba', 'micro'])]['I2'].max() * 100:.0f}%"
    V["n_core"] = str(len(CLS))


def verdict_cell(g):
    """Most severe verdict among the three labellings, and per-team initials when they differ."""
    vs = {r.team: r.verdict_r for r in g.itertuples()}
    worst = min(vs.values(), key=VORDER.index)
    differ = len(set(vs.values())) > 1
    code = {"matters": "M", "candidate": "c", "no detectable effect": "–", "not separable": "s", "not assessable": "a"}
    return worst, ("·".join(code[vs[t]] for t in TEAMS) if differ else "")


def fig_verdicts(v):
    flags = {p: flag_order(v[v["pool"] == p]["flag"].unique()) for p in POOLS}
    heights = [len(flags[p]) for p in POOLS]
    fig, axes = plt.subplots(2, 1, figsize=(S.TEXT_WIDTH_IN, 0.2 * sum(heights) + 1.5),
                             gridspec_kw={"height_ratios": heights, "hspace": 0.35})
    for ax, pool in zip(axes, POOLS):
        fl = flags[pool]
        for i, flag in enumerate(fl):
            for j, cls in enumerate(CLS):
                g = v[(v["pool"] == pool) & (v["flag"] == flag) & (v["cls"] == cls)]
                assert len(g) == 3, (pool, flag, cls, len(g))
                worst, txt = verdict_cell(g)
                ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, facecolor=S.VERDICT_COLOURS[worst],
                                           edgecolor="white", linewidth=0.8, hatch=S.VERDICT_HATCH.get(worst, "")))
                if txt:
                    ax.text(j, i, txt, ha="center", va="center", fontsize=5.8,
                            bbox=dict(boxstyle="round,pad=0.12", facecolor="white", edgecolor="none", alpha=0.9))
        ax.set_xlim(-0.5, len(CLS) - 0.5)
        ax.set_ylim(len(fl) - 0.5, -0.5)
        lab = []
        for flag in fl:
            g = v[(v["pool"] == pool) & (v["flag"] == flag) & (v["team"] == "custom")]
            mde = g["mde_05"].median()
            lab.append(flag_label(flag) + (f"  (detectable ≈ {mde:.1f})" if np.isfinite(mde) else ""))
        ax.set_yticks(range(len(fl)), lab, fontsize=6.2)
        ax.set_xticks(range(len(CLS)), [CLS_SHORT[c] for c in CLS], fontsize=6.5)
        ax.tick_params(length=0)
        ax.spines[:].set_visible(False)
        ax.set_title(S.POOL_LABELS[pool], fontsize=7.5)
    handles = [S.verdict_patch(x) for x in ["matters", "candidate", "no detectable effect", "not separable",
                                            "not assessable"]]
    fig.legend(handles=handles, loc="lower center", ncol=5, bbox_to_anchor=(0.55, -0.02), fontsize=6.3)
    stem = S.save(fig, figures_dir() / file_stem("fig", "comp-verdicts"))
    fig_block("comp-verdicts", stem,
              "Does any flag modify the composition finding? B3's revised verdict for each flag and core class, both "
              "pools. The interaction is fitted only within studies that hold every level-by-condition cell (age and "
              "PMI as continuous variables, centred within study). Matters: BH q < 0.05 both within the flag and "
              "pool-wide; candidate: within the flag only. Colour: the most severe verdict among the three "
              "labellings; where they differ, the cell shows custom·fable5.1·ClawBio (M matters, c candidate, – no "
              "detectable modification). Row labels give the median interaction (log2) the design could detect with "
              "80% power at α = 0.05, custom labels. Both 'matters' verdicts come from one labelling; the PMI one loses "
              "q < 0.05 when one donor is left out (composition robustness table). Source: B3 `corr_verdicts.tsv`, "
              "version 2.", [P["corr_verdicts"]])


def fig_interactions(v, pool, ident, ncol):
    cu = v[(v["team"] == "custom") & (v["pool"] == pool) & v["verdict_r"].isin(["matters", "candidate",
                                                                                 "no detectable effect"])]
    flags = flag_order(cu["flag"].unique())
    n = len(flags)
    nrow = int(np.ceil(n / ncol))
    fig, axes = plt.subplots(nrow, ncol, figsize=(S.TEXT_WIDTH_IN, 1.75 * nrow + 0.5), sharey=True,
                             gridspec_kw={"wspace": 0.1, "hspace": 0.7})
    axes = np.atleast_1d(axes).ravel()
    pts = []
    for ax, flag in zip(axes, flags):
        g = by_class(cu[cu["flag"] == flag])
        col = S.FLAG_COLOURS[flag_base(flag)]
        for yy, cls in enumerate(CLS):
            r = g.loc[cls]
            mde = r["mde_05"]
            if np.isfinite(mde):
                ax.add_patch(plt.Rectangle((-mde, yy - 0.3), 2 * mde, 0.6, color="#EEEEEE", zorder=0, linewidth=0))
            sig = r["verdict_r"] in ("matters", "candidate")
            forest(ax, yy, r["estimate"], r["ci_lo"], r["ci_hi"], col, "o", filled=sig)
            pts.append({"pool": pool, "team": "custom", "cls": cls, "flag": flag, "quantity": "interaction",
                        "value": r["estimate"], "y": yy})
        ax.axvline(0, color="#999999", linewidth=0.6, zorder=1)
        title = flag_label(flag).replace("Study left out: ", "Study: ")
        ax.set_title(title, fontsize=6.5)
        ax.tick_params(axis="x", labelsize=6)
    for ax in axes[n:]:
        ax.axis("off")
    for k in range(0, n, ncol):
        axes[k].set_yticks(range(len(CLS)), [CLS_SHORT[c] for c in CLS])
    axes[0].set_ylim(len(CLS) - 0.5, -0.5)
    fig.supxlabel("Interaction, log2 (second level minus first; per 10 years of age; per doubling of PMI; "
                  "study minus the rest)", fontsize=6.6, y=0.0)
    record(ident, axes[0], pts)
    stem = S.save(fig, figures_dir() / file_stem("fig", ident))
    fig_block(ident, stem,
              f"Every testable within-study interaction, {S.POOL_LABELS[pool]}, custom labels. Point and bar: the "
              f"flag-by-condition interaction with its 95% moderated-t interval (filled: 'matters' or 'candidate'). "
              f"Grey band: ± the interaction the design could detect with 80% power at α = 0.05; anything inside it "
              f"could have been missed. The sign is the level named second minus the level named first (female·male, "
              f"no ε4·ε4 carrier, 10x v3·other, frontal·other), the change per 10 years of age or per doubling of "
              f"PMI, or the study's AD effect minus the other studies'. Units: donors (GSE138852: pooled "
              f"libraries); for chemistry and region, a donor's libraries at one level. Source: B3 "
              f"`corr_verdicts.tsv`, version 2.", [P["corr_verdicts"]])


def fig_sort(V):
    g = read_tsv(P["corr_gse327289"])
    for c in ("estimate", "ci_lo", "ci_hi"):
        g[c] = g[c] * LOG2
    g["team"] = g["source"].map(team_of)
    npd = read_tsv(P["neun_paired"])
    npd["team"] = npd["source"].map(team_of)
    npd = npd[npd["pairing"] == "donor_id+region"]
    whats = ["GSE327289 alone", "unsorted studies (primary)", "unsorted studies + GSE327289",
             "GSE327289 minus the unsorted studies"]
    qs = ["log2(glut/GABA)"] + [f"CLR {c}" for c in CLS]
    fig, axes = plt.subplots(1, 3, figsize=(S.TEXT_WIDTH_IN, 2.6), gridspec_kw={"wspace": 0.12,
                                                                                 "width_ratios": [1, 1, 1.1]})
    off = {"custom": -0.22, "fable5.1": 0.0, "ClawBio": 0.22}
    for ax, pool in zip(axes[:2], POOLS):
        for t in TEAMS:
            x = g[(g["pool"] == pool) & (g["team"] == t)].set_index("what")
            assert not x.index.duplicated().any()
            for k, w in enumerate(whats):
                r = x.loc[w]
                forest(ax, k + off[t], r["estimate"], r["ci_lo"], r["ci_hi"], S.TEAM_COLOURS[t], S.TEAM_MARKERS[t],
                       filled=r["p"] < ALPHA)
        ax.axvline(0, color="#999999", linewidth=0.6, zorder=0)
        ax.set_ylim(len(whats) - 0.5, -0.5)
        ax.set_title(f"a{'' if pool == 'exc' else 'ʹ'}  {POOL_LONG[pool]}: log2(microglia/astrocyte)", fontsize=6.5)
        ax.set_xlabel("AD − control (log2)", fontsize=6.5)
        ax.tick_params(axis="x", labelsize=6)
    axes[0].set_yticks(range(len(whats)), ["GSE327289 alone", "unsorted studies", "unsorted + GSE327289",
                                           "GSE327289 − unsorted"], fontsize=6.3)
    axes[1].set_yticks(range(len(whats)), [""] * len(whats))
    ax = axes[2]
    for t in TEAMS:
        x = npd[npd["team"] == t].set_index("quantity")
        assert not x.index.duplicated().any()
        for k, q in enumerate(qs):
            r = x.loc[q]
            forest(ax, k + off[t], r["difference"], r["ci_lo"], r["ci_hi"], S.TEAM_COLOURS[t], S.TEAM_MARKERS[t],
                   filled=r["p"] < ALPHA)
    ax.axvline(0, color="#999999", linewidth=0.6, zorder=0)
    ax.set_yticks(range(len(qs)), ["glut/GABA"] + [CLS_SHORT[c] for c in CLS], fontsize=6.3)
    ax.yaxis.tick_right()
    ax.set_ylim(len(qs) - 0.5, -0.5)
    ax.set_title("b  GSE263468: NeuN+ minus all nuclei", fontsize=6.5)
    ax.set_xlabel("Difference in the AD effect (log2)", fontsize=6.5)
    ax.tick_params(axis="x", labelsize=6)
    handles = [Line2D([], [], marker=S.TEAM_MARKERS[t], color=S.TEAM_COLOURS[t], markersize=4, label=f"{t} labels")
               for t in TEAMS] + [Line2D([], [], marker="o", color="#444444", linestyle="", markersize=4,
                                         label="filled: p < 0.05")]
    fig.legend(handles=handles, loc="lower center", ncol=4, bbox_to_anchor=(0.5, -0.12), fontsize=6.2)
    stem = S.save(fig, figures_dir() / file_stem("fig", "comp-sort"))
    nn = npd.iloc[0]
    fig_block("comp-sort", stem,
              f"Sorted material, corrected. (a) GSE327289's NeuN−/OLIG2− selected nuclei, compared only on what "
              f"they contain, log2(microglia/astrocyte): AD effect in GSE327289 alone, in the unsorted studies, in "
              f"both together, and the difference (GSE327289 minus the unsorted studies); 95% t intervals. One "
              f"study, so not separable from study. (b) GSE263468's NeuN+ fraction against its all-nuclei fraction, "
              f"paired within donor and region ({int(nn['n_pairs'])} pairs; {int(nn['n_ad'])} AD and "
              f"{int(nn['n_ctrl'])} control donors): the difference in the AD effect, for log2(glutamatergic/"
              f"GABAergic) and each core class; 95% t intervals. Source: B3 `corr_gse327289.tsv`, "
              f"`neun_paired.tsv`, version 2.", [P["corr_gse327289"], P["neun_paired"]])
    al = g[g["what"] == "GSE327289 alone"]
    V["g327_alone_range"] = f_range(al["estimate"], 2, True)
    d = g[g["what"] == "GSE327289 minus the unsorted studies"]
    V["g327_int_range"] = f_range(d["estimate"], 1, True)
    V["g327_p_range"] = f_range(d["p"], 3)
    V["g327_n_sig"] = str(int((d["p"] < ALPHA).sum()))
    V["g327_n_fits"] = str(len(d))
    w = d.loc[d["p"].idxmax()]
    V["g327_weakest"] = f"{w['team']} in {POOL_LONG[w['pool']]} ({f_num(w['estimate'], 1, True)}, p {f_p(w['p'])})"
    cl = npd[npd["quantity"].str.startswith("CLR")]
    V["neun_min_q"] = f_p(cl["q_bh_core"].min())
    gg = npd[npd["quantity"] == "log2(glut/GABA)"]
    V["neun_gg_diff"] = f_range(gg["difference"], 2, True)
    V["neun_gg_p"] = f_range(gg["p"], 2)


# ------------------------------------------------------------------------------------------------ tables
def table_headline(v, V):
    rows = []
    for pool in POOLS:
        for flag in flag_order(v[v["pool"] == pool]["flag"].unique()):
            g = v[(v["pool"] == pool) & (v["flag"] == flag)]
            cu = g[g["team"] == "custom"]
            vs = g["verdict_r"].value_counts()
            if set(g["verdict_r"]) <= {"not separable"}:
                vt = "not separable (all three labellings)"
            elif set(g["verdict_r"]) <= {"not assessable"}:
                vt = "not assessable (all three labellings)"
            else:
                special = g[g["verdict_r"].isin(["matters", "candidate"])]
                vt = "no detectable modification otherwise" if len(special) else \
                    "no detectable modification (all six classes, all three labellings)"
                if len(special):
                    vt = "; ".join(f"{r.verdict_r}: {CLS_SHORT[r.cls]} ({r.team})" for r in special.itertuples()) + \
                        "; " + vt
            mdes = "; ".join(f_num(g[g["team"] == t]["mde_05"].median(), 1) for t in TEAMS) \
                if g["mde_05"].notna().any() else "–"
            qmin = cu["q_within"].min()
            rows.append({"Pool": POOL_LONG[pool], "Flag": flag_label(flag),
                         "Interaction tested": str(cu["contrast"].iloc[0]),
                         "Studies holding every cell (units per cell)":
                             f"{cu['studies'].iloc[0] if isinstance(cu['studies'].iloc[0], str) else 'none'} "
                             f"({cu['cells'].iloc[0]})",
                         "Verdicts": vt, "Smallest q within flag, custom": f_p(qmin) if np.isfinite(qmin) else "–",
                         "Median detectable (log2), custom; fable5.1; ClawBio": mdes})
    t = pd.DataFrame(rows)
    table_block("comp-headline", t, "Composition: verdict for each flag and pool, over the six core classes and the "
                "three teams' labels (B3 version 2).", [P["corr_verdicts"]], landscape=True, small=True,
                notes="Revised rule (B3, written after the review and after version 1's results were known, before "
                      "any corrected result was computed): matters = interaction BH q < 0.05 within the flag (six "
                      "classes) and pool-wide (every testable flag × class of the pool and labelling); candidate = "
                      "within the flag only; no detectable modification otherwise; not separable = no study holds "
                      "every level × condition cell; not assessable = fewer than 3 AD or 3 control units at a level "
                      "in those studies, or a study left out with fewer than 3 of a condition. Detectable: the "
                      "interaction detectable with 80% power at α = 0.05, median over the six classes. Calibration "
                      "against matched random subsets is no longer part of the rule (review finding 3).",
                widths=[11, 22, 26, 40, 46, 9, 14])
    for pool in POOLS:
        x = v[(v["pool"] == pool) & (v["team"] == "custom")]
        by = x.groupby("flag")["verdict_r"].agg(lambda s: tuple(sorted(set(s))))
        V[f"flags_ns_{pool}"] = words_list([flag_label(f) for f in flag_order(by.index) if by[f] == ("not separable",)])
        V[f"flags_na_{pool}"] = words_list([flag_label(f) for f in flag_order(by.index) if by[f] == ("not assessable",)])
        V[f"flags_tested_{pool}"] = words_list([flag_label(f) for f in flag_order(by.index)
                                                if set(by[f]) & {"no detectable effect", "matters", "candidate"}])
    cat = v[v["flag"].isin(["sex", "apoe4", "chemistry", "region"])]
    V["mde_cat_all"] = f_range(cat[cat["pool"] == "all"].groupby(["flag", "team"])["mde_05"].median(), 1)
    V["mde_any"] = f_range(v.groupby(["pool", "flag", "team"])["mde_05"].median().dropna(), 1)
    V["n_matters"] = str(int((v["verdict_r"] == "matters").sum()))
    V["n_candidate"] = str(int((v["verdict_r"] == "candidate").sum()))
    V["n_cells"] = str(len(v))
    mt = v[v["verdict_r"] == "matters"]
    V["matters_list"] = words_list([f"{flag_label(r.flag)} × {CLS_SHORT[r.cls]} in {POOL_LONG[r.pool]} ({r.team})"
                                    for r in mt.itertuples()])
    V["matters_teams"] = words_list(sorted(set(mt["team"])))
    cd = v[v["verdict_r"] == "candidate"]
    V["candidate_list"] = words_list([f"{flag_label(r.flag)} × {CLS_SHORT[r.cls]} in {POOL_LONG[r.pool]} ({r.team})"
                                      for r in cd.itertuples()])


def table_robust(V):
    r = read_tsv(P["corr_robustness"])
    r["team"] = r["source"].map(team_of)
    show = pd.DataFrame({
        "Result": [f"{flag_label(f)} × {CLS_SHORT[c]}, {POOL_LONG[p]}" for f, c, p in zip(r["flag"], r["cls"], r["pool"])],
        "Labelling": r["team"],
        "Interaction (log2)": r["estimate_log2"].map(lambda x: f_num(x, 2, True)),
        "q within · pool-wide": [f"{f_p(a)} · {f_p(b)}" for a, b in zip(r["q_within"], r["q_pool"])],
        "Leave one donor out: estimate range": [f"{f_num(a, 2, True)} to {f_num(b, 2, True)}"
                                                for a, b in zip(r["loo_est_min"], r["loo_est_max"])],
        "Largest q within flag": r["loo_q_within_max"].map(f_p),
        "Share of leave-outs with q < 0.05": r["loo_share_q_lt_005"].map(lambda x: f"{x * 100:.0f}%"),
        "Donors": r["n_loo"]})
    table_block("comp-robust", show, "Composition: the results with q < 0.05 within their flag, each re-fitted "
                "leaving out one donor at a time.", [P["corr_robustness"]],
                notes="A result that loses q < 0.05 when one donor is left out rests on that donor. B3's own reading: "
                      "the PMI result rests on one GSE284141 control donor (its controls span a narrow PMI range), "
                      "and GSE138852's glutamatergic result on very few glutamatergic nuclei per library with custom "
                      "labels (B3 `report.md`, section 1d).", widths=[34, 9, 9, 14, 18, 9, 9, 6])
    pm = r[(r["flag"] == "pmi_continuous") & (r["team"] == "custom")].iloc[0]
    V["pmi_loo_qmax"] = f_p(pm["loo_q_within_max"])
    V["pmi_est"] = f_num(pm["estimate_log2"], 2, True)
    g138 = r[(r["flag"] == "study:GSE138852")].iloc[0]
    V["g138_loo_qmax"] = f_p(g138["loo_q_within_max"])
    V["g138_loo_share"] = f"{g138['loo_share_q_lt_005'] * 100:.0f}%"
    V["pmi_loo_share"] = f"{pm['loo_share_q_lt_005'] * 100:.0f}%"
    V["n_robust_fail"] = str(int((r["loo_q_within_max"] >= ALPHA).sum()))
    V["n_robust"] = str(len(r))


def table_labelling(V):
    lab = read_tsv(P["corr_labelling"])
    for c in ("estimate", "ci_lo", "ci_hi", "effect_a", "effect_b"):
        lab[c] = lab[c] * LOG2
    rows = []
    for (a, b, pool), g in lab.groupby(["a", "b", "pool"], sort=False):
        sig = g[g["q_within"] < ALPHA]
        rows.append({"Pool": POOL_LONG[pool], "Pair": f"{team_of(a)} − {team_of(b)}", "Shared donors": int(g["n_common"].iloc[0]),
                     "r of the six effects": f_num(g["pearson_r"].iloc[0], 2), "Same sign (of 6)": int(g["same_sign"].iloc[0]),
                     "Largest difference (log2)": f_num(g["estimate"].abs().max(), 2),
                     "Classes differing at q < 0.05": words_list([CLS_SHORT[c] for c in sig["cls"]]) if len(sig) else "none"})
    t = pd.DataFrame(rows)
    table_block("comp-labelling", t, "Composition: agreement between the three teams' labels on the same donors "
                "(six-class basis).", [P["corr_labelling"]],
                notes="Differences from limma on each unit's log-ratio difference between two labellings, with "
                      "moderated-t intervals; BH over the six classes. The labellings share donors; each team ran its "
                      "own quality control.", widths=[12, 20, 8, 8, 8, 10, 30])
    V["lab_r_all"] = f_range(lab[lab["pool"] == "all"]["pearson_r"], 2)
    V["lab_r_exc"] = f_range(lab[lab["pool"] == "exc"]["pearson_r"], 2)
    ex = lab[(lab["pool"] == "exc") & lab["cls"].isin(["gaba", "micro"]) &
             ((lab["a"] == "cus_exc") | (lab["b"] == "cus_exc"))].copy()
    ex["custom_stronger"] = [(-d if c == "gaba" else d) * (1 if a == "cus_exc" else -1)
                             for d, c, a in zip(ex["estimate"], ex["cls"], ex["a"])]
    V["custom_stronger_exc"] = f_range(ex["custom_stronger"], 2)
    V["n_all_diff"] = str(int((lab[lab["pool"] == "all"]["q_within"] < ALPHA).sum()))


def table_units(V):
    u = read_tsv(P["core_units_per_analysis"])
    cu = u[u["source"].str.startswith("cus") & (u["variant"] == "primary")]
    rows = []
    for st in S.STUDY_ORDER:
        r = {"Study": st}
        for pool in POOLS:
            x = cu[(cu["pool"] == pool) & (cu["flag"] == f"study:{st}") & (cu["level"] == "only")]
            r[POOL_LONG[pool]] = f"{int(x['AD'].iloc[0])}/{int(x['Control'].iloc[0])}" if len(x) else "–"
        rows.append(r)
    full = cu[cu["analysis"] == "full"]
    rows.append({"Study": "All (primary analysis)", **{POOL_LONG[p]: f"{int(full[full.pool == p]['AD'].iloc[0])}/"
                                                       f"{int(full[full.pool == p]['Control'].iloc[0])}" for p in POOLS}})
    table_block("comp-units", pd.DataFrame(rows), "Composition: AD/control units per study in B3's analysis (custom "
                "labels).", [P["core_units_per_analysis"]],
                notes="A unit is a donor (GSE138852: a library pooling two donors) with at least 200 nuclei of the six "
                      "core classes. Sorted libraries are excluded (all of GSE327289, which enters only the sorted-"
                      "material comparison, and GSE263468's NeuN+ fraction). A study with fewer than 3 units of a "
                      "condition cannot be tested alone.", widths=[24, 14, 14])
    st = cu[cu["flag"].str.startswith("study:") & (cu["level"] == "only") & (cu["pool"] == "all")]
    few = st[(st["Control"] < 5) & (st["Control"] > 0)]
    V["few_control_units"] = words_list([f"{r.flag.split(':')[1]} ({r.Control})" for r in few.itertuples()])
    for pool in POOLS:
        x = full[full["pool"] == pool]
        V[f"units_{pool}"] = f"{int(x['AD'].iloc[0])} AD and {int(x['Control'].iloc[0])} control"


def astro_checks(V):
    """B3's re-test of the astrocyte signal after the review of B1 (Addendum A.2), and the cross-team correlation of
    per-donor shares from the review's own check (analyses/review/B1_checks/astro_per_donor_both_teams.tsv)."""
    from rcommon import ANALYSES
    c = read_tsv(P["astro_checks"])
    rows = []
    for r in c.itertuples():
        rows.append({"Teams' clusters": r.team, "Check": r.check, "AD/control donors": f"{r.n_ad}/{r.n_ctrl}",
                     "Share, percentage points [95% CI]": f_ci(r.share_pp, r.share_lo, r.share_hi, 1),
                     "p (linear)": f_p(r.share_p),
                     "Quasi-binomial (log2), p": f"{f_num(r.quasibinomial_log2, 2, True)}, p {f_p(r.quasibinomial_p)}"})
    pr = ANALYSES / "review" / "B1_checks" / "astro_per_donor_both_teams.tsv"
    table_block("comp-astro", pd.DataFrame(rows), "Composition addendum: the GFAP-high astrocyte share, AD against "
                "control, excGSE263468, with B3's checks after the review of B1.", [P["astro_checks"], P["astro_models"]]
                + ([pr] if pr.exists() else []),
                notes="A candidate, not a finding: the signal was selected in these data, so this donor-level "
                      "re-estimate cannot confirm it and its p-values are not confirmatory. Donor-level, study as "
                      "covariate, donors with at least 20 astrocytes; clusters are B1's (custom cluster 8, fable5.1 "
                      "cluster 11). The 'whole-donor' AD donors are three whose astrocytes sit almost entirely in "
                      "custom's GFAP-high cluster; the oligodendrocyte share is a proxy for white-matter content. "
                      "Leave-one-study-out rows test robustness to a single study. Source: B3 `astro_checks.tsv`.",
                small=True, widths=[9, 30, 8, 22, 8, 18])
    cu = c[c["team"] == "custom"].set_index("check")
    fa = c[c["team"] == "fable5.1"].set_index("check")
    V["astro_cus_all"] = f"{f_num(cu.loc['all donors (as in the addendum)', 'share_pp'], 1, True)}"
    V["astro_cus_oligo"] = f_num(cu.loc["+ oligodendrocyte share as covariate", "share_pp"], 1, True)
    V["astro_cus_no3"] = f_num(cu.loc["without the 3 whole-donor AD donors", "share_pp"], 1, True)
    both = cu.loc["without them, + oligodendrocyte share"]
    V["astro_cus_both"] = f"{f_num(both['share_pp'], 1, True)} (p {f_p(both['share_p'])})"
    fb = fa.loc["without them, + oligodendrocyte share"]
    V["astro_fab_both"] = f"{f_num(fb['share_pp'], 1, True)} (p {f_p(fb['share_p'])})"
    lo = c[c["check"].str.startswith("leave out")]
    V["astro_loso_pmax"] = f_p(lo["share_p"].max())
    lc = lo[lo["team"] == "custom"]
    V["astro_cus_qb_ns"] = f"{int((lc['quasibinomial_p'] >= ALPHA).sum())} of {len(lc)}"
    if pr.exists():
        d = read_tsv(pr)
        V["astro_team_r"] = f_num(np.corrcoef(d["prop_hi_custom"], d["prop_hi_fable"])[0, 1], 2)
        V["astro_team_n"] = str(len(d))
    m = read_tsv(P["mincount_comparison_studymin20"])
    g = m[(m["source"] == "cus_exc") & (m["cls"] == "glut") & (m["model"] == "clr")].iloc[0]
    V["min20_glut_exc_custom"] = f"{f_num(g['estimate_min20'] * LOG2, 2, True)} (q {f_p(g['q_within_min20'])})"
    V["min20_glut_exc_custom_v2"] = f"{f_num(g['estimate_v2'] * LOG2, 2, True)} (q {f_p(g['q_within_v2'])})"


def lamp5(V):
    """B3's Addendum B: the Lamp5 share (B1's post hoc candidate) re-estimated within GABAergic neurons and against
    references outside them, with four labellings."""
    import re
    from rcommon import ANALYSES
    if not P["lamp5_full"].exists():
        return
    d = read_tsv(P["lamp5_full"])
    d = d[d["basis"] == "primary"]
    lab = {"cus_all": "custom clusters", "cus_all_mmc": "custom MapMyCells", "fab_all": "fable5.1",
           "cla_all": "ClawBio"}
    outside = ["against glutamatergic, log2", "share of all neurons, log2", "share of six-class nuclei, log2",
               "ten-part CLR (six classes, GABAergic split), log2"]
    rows = []
    for src, name in lab.items():
        x = d[(d["source"] == src)]
        def cell(frame, part):
            y = x[(x["frame"] == frame) & (x["part"] == part)]
            if not len(y):
                return "–"
            y = y.iloc[0]
            return f"{f_num(y['estimate'], 1 if frame.endswith('pp') else 2, True)} (p {f_p(y['p'])})"
        rows.append({"Labelling": name, "Lamp5 share of GABAergic, pp": cell("share of GABAergic, pp", "lamp5"),
                     "Lamp5 against glutamatergic": cell(outside[0], "lamp5"),
                     "Lamp5 share of all neurons": cell(outside[1], "lamp5"),
                     "Lamp5 share of six-class nuclei": cell(outside[2], "lamp5"),
                     "Sst share of all neurons": cell(outside[1], "sst"),
                     "Sst share of six-class nuclei": cell(outside[2], "sst")})
    n = d.iloc[0]
    table_block("comp-lamp5", pd.DataFrame(rows), "Composition addendum: Lamp5 interneurons, AD against control, "
                "within GABAergic neurons and against references outside them (ALL, sorted material excluded).",
                [P["lamp5_full"]], landscape=True,
                notes=f"B3's Addendum B. Donor-level, study as covariate; log2 unless marked pp (percentage points); "
                      f"p in brackets. A shift within GABAergic neurons can be a gain of Lamp5 or a loss of the "
                      f"other subtypes; the columns against references outside GABAergic neurons tell them apart, as "
                      f"ratios only (no absolute counts exist). Post hoc: selected by B1 from its donor-level cluster "
                      f"tests. The Sst columns are descriptive, noticed during this work. Units: up to {int(n['n_units'])} "
                      f"donors ({int(n['n_ad'])} AD, {int(n['n_ctrl'])} control in the first fit). Source: B3 "
                      f"`lamp5_full.tsv`.", widths=[16, 16, 16, 16, 16, 16, 16])
    lp = d[d["part"] == "lamp5"]
    sh = lp[lp["frame"] == "share of GABAergic, pp"].set_index("source")
    V["lamp5_within"] = "; ".join(f"{lab[s_]} {f_num(sh.loc[s_, 'estimate'], 1, True)} (p {f_p(sh.loc[s_, 'p'])})"
                                  for s_ in lab if s_ in sh.index)
    out = lp[lp["frame"].isin(outside)]
    V["lamp5_outside_range"] = f_range(out["estimate"], 2, True)
    V["lamp5_outside_pos_sig"] = str(int(((out["estimate"] > 0) & (out["p"] < ALPHA)).sum()))
    sst = d[(d["part"] == "sst") & d["frame"].isin(outside)]
    V["sst_neg_labellings"] = f"{sst[sst['estimate'] < 0]['source'].nunique()} of {sst['source'].nunique()}"
    # after selection: B1's design-fixed AD tests in ALL custom
    b1t = ANALYSES / "metadata_structure" / "tables" / "cluster_donor_level_tests_all.tsv"
    if b1t.exists():
        tt = read_tsv(b1t)
        n_all = int(((tt["covariate"] == "AD_vs_Control") & (tt["object"] == "ALL_custom")).sum())
        p0 = sh.loc["cus_all", "p"]
        V["lamp5_after_sel"] = f"{min(1, p0 * n_all):.2f} ({f_p(p0)} × {n_all})"
    md = T / "md_lamp5_flags.md"
    if md.exists():
        det = []
        for line in md.read_text().splitlines():
            if line.startswith("| ") and any(line.startswith(f"| {f}:") for f in ("sex", "apoe4", "chemistry", "region")):
                cells = [c.strip() for c in line.strip("|").split("|")]
                try:
                    det.append(float(cells[4]))
                except (ValueError, IndexError):
                    pass
        if det:
            V["lamp5_flag_mde"] = f"{min(det):.0f} to {max(det):.0f}"
    mds = T / "md_lamp5_studies.md"
    if mds.exists():
        m = re.search(r"\| GSE263468 \|[^|]*\|[^|]*\((\d+%)\)", mds.read_text())
        V["lamp5_g263_share"] = m.group(1) if m else "not stated"


def g327_pvm(V):
    """GSE327289's immune nuclei. Which labels the three teams give them and which class B3 puts them in come from
    B3's label_to_class.tsv. The authors' label count and the marker difference are stated only in prose (B3's report,
    section 2.1, from B2's review), so they are read from both texts and used only if the two agree."""
    import re
    lt = read_tsv(T / "label_to_class.tsv") if (T / "label_to_class.tsv").exists() else \
        pd.DataFrame(columns=["source", "value", "b3_class"])
    pvm = lt[lt["value"].astype(str).str.contains(r"PVM|[Pp]erivascular", regex=True)]
    teams = [TEAM_OF[t] for t in TEAM_OF if pvm["source"].str.startswith(t + "_").any()]
    if len(teams) == len(TEAM_OF) and pvm["b3_class"].eq("microglial cell").all():
        V["g327_pvm_labellings"] = "all three labellings"
    else:
        print("WARN s5: not every labelling puts its PVM label in the microglial class; check label_to_class.tsv")
        ok = sorted({TEAM_OF[s.split("_")[0]] for s in pvm[pvm["b3_class"] == "microglial cell"]["source"]})
        V["g327_pvm_labellings"] = f"the {words_list(ok)} labels"
    b3 = (D / "report.md").read_text() if (D / "report.md").exists() else ""
    rv = ANALYSES / "review" / "B2_de_review.md"
    rv = rv.read_text() if rv.exists() else ""
    n3 = re.search(r'"PVM" \(([\d,]+) nuclei\)', b3)
    n2 = re.search(r"PVM \(([\d,]+) nuclei\)", rv)
    m3 = re.search(r"macrophage markers (?:are )?(\d+[–-]\d+) log2 higher", b3)
    m2 = re.search(r"PVM markers are (\d+[–-]\d+) log2 higher", rv)
    if n3 and n2 and n3.group(1) == n2.group(1):
        V["g327_pvm_n"] = f', but {n3.group(1)} nuclei as "PVM"'
    else:
        print("WARN s5: GSE327289 PVM nuclei count not found in, or not the same in, B3's report and B2's review")
        V["g327_pvm_n"] = ""
    if m3 and m2 and m3.group(1).replace("-", "–") == m2.group(1).replace("-", "–"):
        V["g327_pvm_markers"] = m3.group(1).replace("-", "–") + " log2"
    else:
        print("WARN s5: GSE327289 macrophage-marker range not found in, or not the same in, B3's report and B2's review")
        V["g327_pvm_markers"] = "much"


def astro(V):
    a = read_tsv(P["astro_models"])
    a = a[(a["analysis"] == "full") & a["source"].isin(["cus_exc", "fab_exc"])].copy()
    rows = []
    for (src, var), g in a.groupby(["source", "variant"], sort=False):
        lr = g[g["model"] == "ols_logratio"].iloc[0]
        sh = g[g["model"] == "ols_share"].iloc[0]
        qb = g[g["model"] == "quasibinomial"].iloc[0]
        rows.append({"Teams' clusters": team_of(src),
                     "Data": "sorted excluded (primary)" if var == "primary" else "GSE327289 included (B1's setting)",
                     "AD/control donors": f"{int(lr['n_ad'])}/{int(lr['n_ctrl'])}",
                     "Log-ratio GFAP-high : other (log2), p": f"{f_num(lr['estimate'] * LOG2, 2, True)}, p {f_p(lr['p'])}",
                     "Share (percentage points), p": f"{f_num(sh['estimate'] * 100, 1, True)}, p {f_p(sh['p'])}",
                     "Quasi-binomial (log2), p": f"{f_num(qb['estimate'] * LOG2, 2, True)}, p {f_p(qb['p'])}"})
        if var == "primary":
            V[f"astro_{team_of(src)}"] = f"{f_num(sh['estimate'] * 100, 0, True)} percentage points (p {f_p(sh['p'])})"
    if True:
        return
    table_block("comp-astro-old", pd.DataFrame(rows), "Composition addendum: the share of a donor's astrocytes in the "
                "GFAP-high state, AD against control (B1's signal), excGSE263468.", [P["astro_models"]],
                notes="Chosen after B1 saw the signal, in the same data: a confirmation, not an independent "
                      "replication. Donor-level, study as covariate, donors with at least 20 astrocytes; clusters are "
                      "B1's (custom cluster 8, fable5.1 cluster 11, against the team's other astrocytes). ClawBio "
                      "keeps one astrocyte class and no team's ALL labels split astrocytes this way, so it is not "
                      "testable there. Log-ratio and quasi-binomial estimates converted to log2 from B3's natural-log "
                      "table. Source: B3 `astro_models.tsv`.", widths=[10, 26, 10, 20, 18, 18])


def g63_values(V):
    g = read_tsv(P["corr_g63_sensitivity"])
    g["team"] = g["source"].map(team_of)
    x = g[(g["cls"] == "micro") & g["fit"].str.startswith("ALL pool, GSE263468 as library groups")]
    V["g63_micro_all"] = f_range(x["estimate"] * LOG2, 2, True)
    ns = x[x["p"] >= ALPHA]
    V["g63_micro_ns_teams"] = words_list(list(ns["team"])) if len(ns) else "none"
    y = g[(g["cls"] == "gaba") & g["fit"].str.startswith("ALL pool, GSE263468 as library groups")]
    V["g63_gaba_all_nsig"] = str(int((y["p"] < ALPHA).sum()))


def full_table_appendix(v):
    rows = []
    for pool in POOLS:
        for flag in flag_order(v[v["pool"] == pool]["flag"].unique()):
            g = v[(v["pool"] == pool) & (v["flag"] == flag)]
            if set(g["verdict_r"]) <= {"not separable", "not assessable"} and g["verdict_r"].nunique() == 1:
                rows.append({"Pool": POOL_LONG[pool], "Flag": flag_label(flag), "Class": "all six", "Interaction log2 [95% CI]": "",
                             "q within · pool-wide": "", "Detectable": "",
                             "Verdict (custom; fable5.1; ClawBio)": f"{g['verdict_r'].iloc[0]} (all three)"})
                continue
            for cls in CLS:
                x = g[g["cls"] == cls].set_index("team")
                r = x.loc["custom"]
                vs = [x.loc[t, "verdict_r"] for t in TEAMS]
                rows.append({"Pool": POOL_LONG[pool], "Flag": flag_label(flag), "Class": CLS_SHORT[cls],
                             "Interaction log2 [95% CI]": f_ci(r["estimate"], r["ci_lo"], r["ci_hi"]),
                             "q within · pool-wide": f"{f_p(r['q_within'])} · {f_p(r['q_pool'])}",
                             "Detectable": f_num(r["mde_05"], 2),
                             "Verdict (custom; fable5.1; ClawBio)": f"{vs[0]} (all three)" if len(set(vs)) == 1 else "; ".join(vs)})
    table_block("comp-full-table", pd.DataFrame(rows), "Composition: every flag and core class, within-study "
                "interaction with the custom labels, verdicts with all three (B3 version 2).", [P["corr_verdicts"]],
                landscape=True, small=True,
                notes="Interaction: within-study flag-by-condition coefficient, log2, 95% moderated-t interval; sign as "
                      "in the interaction figures. Detectable: interaction detectable with 80% power at α = 0.05. "
                      "Rows of flags that are not separable or not assessable for every class are collapsed.",
                widths=[11, 26, 14, 24, 14, 8, 36])


def write_verdicts(v):
    """Per pool and flag: the summary category. A 'matters' that occurs in one labelling only, or fails B3's
    leave-one-donor-out check, is summarised as 'candidate', following B3's own reading (no flag robustly changes
    the finding) and the review's; a 'matters' in at least two labellings that survives the check stays 'matters'."""
    rob = read_tsv(P["corr_robustness"])
    fragile = {(r.pool, r.flag, r.cls) for r in rob.itertuples() if r.loo_q_within_max >= ALPHA}
    loo = {(r.pool, r.flag, r.cls, team_of(r.source)): r.loo_q_within_max for r in rob.itertuples()}
    rows = []
    v = v.copy()
    v["base"] = v["flag"].map(flag_base)
    for pool in POOLS:
        for base, g in v[v["pool"] == pool].groupby("base"):
            s = set(g["verdict_r"])
            mt = g[g["verdict_r"] == "matters"]
            robust_mt = [r for r in mt.itertuples() if (r.pool, r.flag, r.cls) not in fragile
                         and (g[(g["flag"] == r.flag) & (g["cls"] == r.cls)]["verdict_r"] == "matters").sum() >= 2]
            if robust_mt:
                cat, det = "matters", f"{len(robust_mt)} robust"
            elif len(mt) or "candidate" in s:
                cat = "candidate"
                det = "; ".join(f"{r.verdict_r}: {CLS_SHORT[r.cls]} ({r.team})"
                                for r in g[g["verdict_r"].isin(["matters", "candidate"])].itertuples())
                for r in mt.itertuples():
                    q = loo.get((r.pool, r.flag, r.cls, r.team))
                    if q is not None:
                        det += f"; leave-one-donor-out largest q {q:.2f}"
                if len(mt):
                    det += "; 'matters' in one labelling only"
            elif "no detectable effect" in s:
                cat = "no detectable effect"
                n = g[g["verdict_r"] == "no detectable effect"]
                det = f"{n['cls'].nunique()} classes; detectable ≥ {g['mde_05'].min():.1f} log2"
            else:
                cat = sorted(s, key=VORDER.index)[0]
                det = {"not separable": "split along study lines", "not assessable": f"< {MIN_DONORS} units"}[cat]
            rows.append({"analysis": KEY, "pool": POOL_LONG[pool], "flag": base, "flag_detail": base, "category": cat,
                         "detail": det, "partial": 0})
    # sort: GSE327289 (excGSE263468) and GSE263468's NeuN+ (ALL)
    npd = read_tsv(P["neun_paired"])
    rows.append({"analysis": KEY, "pool": "excGSE263468", "flag": "sort", "flag_detail": "sort",
                 "category": "not separable", "detail": "sorted material is GSE327289 alone", "partial": 0})
    qmin = npd["q_bh_core"].min()
    rows.append({"analysis": KEY, "pool": "ALL", "flag": "sort", "flag_detail": "sort",
                 "category": "no detectable effect",
                 "detail": f"NeuN+ within donor and region: no class changes (q ≥ {qmin:.2f})", "partial": 0})
    out = build_root() / "verdicts"
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(out / f"{KEY}.tsv", sep="\t", index=False)


def main():
    V = Values("s5")
    if not included(KEY):
        frag("s5_body", pending_block(KEY))
        V.write()
        return
    cf, cm, v = load(V)
    fig_full(cf, cm, V)
    fig_verdicts(v)
    table_headline(v, V)
    table_robust(V)
    fig_interactions(v, "exc", "comp-int-exc", ncol=4)
    fig_interactions(v, "all", "comp-int-all", ncol=5)
    fig_sort(V)
    table_labelling(V)
    table_units(V)
    g327_pvm(V)
    astro(V)
    astro_checks(V)
    lamp5(V)
    g63_values(V)
    full_table_appendix(v)
    write_verdicts(v)
    write_plotdata()
    frag("s5_body", "")
    V.write()


if __name__ == "__main__":
    main()
