"""B3 review corrections, step 14: verdicts by the revised rule (log, 13:50Z), the report's tables and the figures.

Revised rule, per labelling x pool x flag x core class (within-study interaction from step 12):
  not separable  : no study holds all four level x condition cells (continuous: no study with >= 3 AD and >= 3
                   control units and a recorded spread of the covariate)
  not assessable : such studies exist but give < 3 AD or < 3 control units at a level, or the test is not estimable;
                   study flags: the study has < 3 AD or < 3 control units
  matters        : BH q < 0.05 within the flag (six classes) AND pool-wide BH q < 0.05
  candidate      : q < 0.05 within the flag only
  no detectable modification : otherwise; the minimum detectable interaction (80% power) is reported beside it
Inputs: tables/corr_*.tsv (step 12), neun_paired.tsv, sort_decomposition_all.tsv, gse327289_descriptive.tsv,
        rare_classes_descriptive.tsv, gse303823_neuron_check.tsv (step 13), core_calibration.tsv (step 5 --set core,
        optional), astro_within_study.tsv
Outputs: tables/corr_verdicts.tsv, tables/md_*.md (spliced into report.md), figures/fig1-5
"""
import os
import sys

import numpy as np
import pandas as pd

OUT = "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_composition"
if len(sys.argv) > 1:
    OUT = sys.argv[1]
T = f"{OUT}/tables"
LN2 = np.log(2)
CORE = ["glut", "gaba", "astro", "oligo", "opc", "micro"]
CN = dict(zip(CORE, ["glutamatergic neuron", "GABAergic interneuron", "astrocyte", "oligodendrocyte",
                     "oligodendrocyte precursor cell", "microglial cell (incl. PVM)"]))
RN = {"endo": "endothelial cell", "vasc": "mural/fibroblast", "tcell": "T cell (incl. NK)", "epend": "ependymal cell"}
TEAM = {"cus": "custom", "fab": "fable5.1", "cla": "ClawBio"}
FLAGS = ["sex", "apoe4", "chemistry", "region", "age_continuous", "pmi_continuous"]
FLAGLAB = {"sex": "sex", "apoe4": "APOE4", "chemistry": "chemistry", "region": "region",
           "age_continuous": "age (continuous)", "pmi_continuous": "PMI (continuous)"}
HALVES = {"sex": ("female", "male"), "apoe4": ("no_e4", "e4_carrier"), "chemistry": ("10x_v3", "other"),
          "region": ("frontal", "other"), "age_continuous": ("lt_median", "ge_median"), "pmi_continuous": ("lt_median", "ge_median")}


def f(x, nd=2):
    return "–" if pd.isna(x) else f"{x:+.{nd}f}".replace("-", "−")


def fu(x, nd=2):
    return "–" if pd.isna(x) else f"{x:.{nd}f}"


def fp(p):
    return "–" if pd.isna(p) else (f"{p:.3f}" if p >= 0.001 else "<0.001")


def ci(r, a="ci_lo", b="ci_hi"):
    return f"[{f(r[a])}, {f(r[b])}]"


def L2(df, cols):
    for c in cols:
        if c in df.columns:
            df[c] = df[c] / LN2
    return df


def verdict(r):
    fl, st, sep = r["flag"], str(r.get("studies") or ""), str(r.get("separable"))
    if fl.startswith("study:") or fl.endswith("_continuous"):
        if sep in ("False", "FALSE", "nan") or pd.isna(r["p"]):
            return "not assessable"
    else:
        if st in ("", "nan"):
            return "not separable"
        if sep in ("False", "FALSE") or pd.isna(r["p"]):
            return "not assessable"
    if r["q_within"] < 0.05 and r["q_pool"] < 0.05:
        return "matters"
    if r["q_within"] < 0.05:
        return "candidate"
    return "no detectable modification"


def main():
    os.makedirs(f"{OUT}/figures", exist_ok=True)
    full = L2(pd.read_csv(f"{T}/corr_full.tsv", sep="\t"), ["estimate", "se", "ci_lo", "ci_hi", "mde_05", "mde_bh"])
    halves = L2(pd.read_csv(f"{T}/corr_halves.tsv", sep="\t"), ["estimate", "se", "ci_lo", "ci_hi"])
    ir = L2(pd.read_csv(f"{T}/corr_interactions.tsv", sep="\t", keep_default_na=False, na_values=["", "NA"]),
            ["estimate", "se", "ci_lo", "ci_hi", "mde_05", "mde_bh"])
    ir["studies"] = ir["studies"].fillna("")
    ir["verdict"] = ir.apply(verdict, axis=1)
    ir["team"] = ir.source.str[:3].map(TEAM)
    cal = None
    if os.path.exists(f"{T}/core_calibration.tsv"):
        cal = pd.read_csv(f"{T}/core_calibration.tsv", sep="\t")
    ir.to_csv(f"{T}/corr_verdicts.tsv", sep="\t", index=False)

    # ---- Table 1: one table per pool
    for pool in ("exc", "all"):
        rows = ["| Flag: interaction tested | Studies holding every cell (units per cell) | Cell type | Full data, custom: log2 [95% CI] | Half 1 · Half 2, custom | Interaction log2 [95% CI], custom | q within flag · q pool-wide, custom | Detectable at 80% power (log2), custom | Verdict: custom; fable5.1; ClawBio |",
                "|---|---|---|---|---|---|---|---|---|"]
        studies_flags = sorted(f for f in set(ir[ir.pool == pool].flag) if f.startswith("study:"))
        for flag in FLAGS + studies_flags:
            g = ir[(ir.pool == pool) & (ir.flag == flag)]
            c = g[g.team == "custom"]
            if c.empty:
                continue
            vs = {t: g[g.team == t].set_index("cls")["verdict"] for t in TEAM.values()}
            per = {k: [vs[t].get(k, "–") for t in TEAM.values()] for k in CORE}
            same = len({tuple(v) for v in per.values()}) == 1 and len(set(per[CORE[0]])) == 1
            c0 = c.iloc[0]
            lab = (flag.replace("study:", "study ") + ": " + c0.contrast) if flag.startswith("study:") else f"{FLAGLAB[flag]}: {c0.contrast}"
            cells = c0.cells if isinstance(c0.cells, str) else ""
            st = c0.studies if c0.studies else "none"
            if same and per[CORE[0]][0] in ("not separable", "not assessable"):
                rows.append(f"| {lab} | {st} ({cells}) | all six | | | | | | {per[CORE[0]][0]} with every labelling |")
                continue
            for k in CORE:
                r = c[c.cls == k].iloc[0]
                fr = full[(full.source == c0.source) & (full.model == "clr") & (full.cls == k)].iloc[0]
                if flag.startswith("study:"):
                    h1 = halves[(halves.source == c0.source) & (halves.flag == flag) & (halves.level == "without") & (halves.cls == k)]
                    h2 = halves[(halves.source == c0.source) & (halves.flag == flag) & (halves.level == "only") & (halves.cls == k)]
                else:
                    base = flag.replace("_continuous", "")
                    h1 = halves[(halves.source == c0.source) & (halves.flag == base) & (halves.level == HALVES[flag][0]) & (halves.cls == k)]
                    h2 = halves[(halves.source == c0.source) & (halves.flag == base) & (halves.level == HALVES[flag][1]) & (halves.cls == k)]
                hh = f"{f(h1.estimate.iloc[0]) if len(h1) else '–'} · {f(h2.estimate.iloc[0]) if len(h2) else '–'}"
                vt = "; ".join(per[k]) if len(set(per[k])) > 1 else per[k][0] + " (same with each labelling)"
                rows.append(f"| {lab} | {st} ({cells}) | {CN[k]} | {f(fr.estimate)} {ci(fr)} | {hh} | {f(r.estimate)} {ci(r)} | "
                            f"{fp(r.q_within)} · {fp(r.q_pool)} | {fu(r.mde_05)} | {vt} |")
        open(f"{T}/md_table1_{pool}.md", "w").write("\n".join(rows) + "\n")

    # ---- full-data effects by labelling
    rows = ["| Pool | Cell type | " + " | ".join(f"{t}: log2 [95% CI], q (log-ratio); q (propeller)" for t in TEAM.values()) + " |",
            "|---|---|---|---|---|"]
    for pool in ("exc", "all"):
        for k in CORE:
            cells = []
            for p in TEAM:
                a = full[(full.source == f"{p}_{pool}") & (full.model == "clr") & (full.cls == k)].iloc[0]
                b = full[(full.source == f"{p}_{pool}") & (full.model == "propeller_logit") & (full.cls == k)].iloc[0]
                cells.append(f"{f(a.estimate)} {ci(a)}, q={fp(a.q_within)}; {fp(b.q_within)}")
            rows.append(f"| {pool} | {CN[k]} | " + " | ".join(cells) + " |")
    n = full[full.model == "clr"].groupby("source")[["n_ad", "n_ctrl"]].first()
    rows.append("\nAD/control units: " + "; ".join(f"{TEAM[s[:3]]} {s[4:]} {int(r.n_ad)}/{int(r.n_ctrl)}" for s, r in n.iterrows()))
    open(f"{T}/md_full.md", "w").write("\n".join(rows) + "\n")

    # ---- power summary
    t = ir[ir.verdict.isin(["matters", "candidate", "no detectable modification"])]
    pw = t.groupby(["pool", "flag", "team"]).agg(mde05=("mde_05", "median"), mdebh=("mde_bh", "median")).reset_index()
    rows = ["| Pool | Flag | Median detectable interaction, α = 0.05 (custom; fable5.1; ClawBio) | at α = 0.05/6 |", "|---|---|---|---|"]
    for (pool, flag), g in pw.groupby(["pool", "flag"]):
        g = g.set_index("team")
        rows.append(f"| {pool} | {flag} | " + "; ".join(fu(g.mde05.get(tm)) for tm in TEAM.values()) + " | " +
                    "; ".join(fu(g.mdebh.get(tm)) for tm in TEAM.values()) + " |")
    open(f"{T}/md_power.md", "w").write("\n".join(rows) + "\n")

    # ---- labelling differences
    lab = L2(pd.read_csv(f"{T}/corr_labelling.tsv", sep="\t"), ["estimate", "se", "ci_lo", "ci_hi", "effect_a", "effect_b"])
    rows = ["| Pool | Pair | Shared donors | r of the six effects | Same sign (of 6) | Cell type | Effect a | Effect b | Difference a − b [95% CI] | q |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    for _, r in lab.iterrows():
        rows.append(f"| {r.pool} | {TEAM[r.a[:3]]} − {TEAM[r.b[:3]]} | {r.n_common} | {r.pearson_r:.2f} | {r.same_sign} | {CN[r.cls]} | "
                    f"{f(r.effect_a)} | {f(r.effect_b)} | {f(r.estimate)} {ci(r)} | {fp(r.q_within)} |")
    open(f"{T}/md_labelling.md", "w").write("\n".join(rows) + "\n")

    # ---- meta-analysis
    me = L2(pd.read_csv(f"{T}/corr_meta.tsv", sep="\t"), ["re_estimate", "se_hksj", "ci_lo", "ci_hi", "covariate_estimate"])
    rows = ["| Pool | Cell type | " + " | ".join(f"{t}: covariate model; random effects [95% HKSJ CI], I²" for t in TEAM.values()) + " |",
            "|---|---|---|---|---|"]
    for pool in ("exc", "all"):
        for k in CORE:
            cells = []
            for p in TEAM:
                r = me[(me.source == f"{p}_{pool}") & (me.cls == k)].iloc[0]
                cells.append(f"{f(r.covariate_estimate)}; {f(r.re_estimate)} {ci(r)}, {r.I2:.0%}")
            rows.append(f"| {pool} | {CN[k]} | " + " | ".join(cells) + " |")
    rows.append("\nStudies: " + "; ".join(f"{p}: {me[me.pool == p].studies.iloc[0]} (k = {me[me.pool == p].k_studies.iloc[0]})" for p in ("exc", "all")))
    open(f"{T}/md_meta.md", "w").write("\n".join(rows) + "\n")

    # ---- GSE327289
    gs = L2(pd.read_csv(f"{T}/corr_gse327289.tsv", sep="\t"), ["estimate", "se", "ci_lo", "ci_hi", "mde_05"])
    rows = ["| Labelling (pool) | What | AD/control units | AD effect on log2(microglia/astrocyte) [95% CI] | p |", "|---|---|---|---|---|"]
    for _, r in gs.iterrows():
        rows.append(f"| {TEAM[r.source[:3]]} ({r.pool}) | {r.what} | {int(r.n_ad)}/{int(r.n_ctrl)} | {f(r.estimate)} {ci(r)} | {fp(r.p)} |")
    open(f"{T}/md_gse327289.md", "w").write("\n".join(rows) + "\n")
    gd = pd.read_csv(f"{T}/gse327289_descriptive.tsv", sep="\t")
    gd = gd[gd.source.str.endswith("exc")]
    pv = gd.pivot_table(index=["cls"], columns=["group", "source"], values="share_units_zero", aggfunc="max")
    md = gd.pivot_table(index=["cls"], columns=["group"], values="median_share_pct", aggfunc="median")
    rows = ["| Class | Median share, GSE327289 (%) | Median share, unsorted studies (%) | Units with zero, GSE327289 (custom; fable5.1; ClawBio) |", "|---|---|---|---|"]
    for k in ["glut", "gaba", "oligo", "opc", "astro", "micro", "endo", "vasc", "tcell", "epend"]:
        z = [pv.loc[k, ("GSE327289", s)] if ("GSE327289", s) in pv.columns else np.nan for s in ("cus_exc", "fab_exc", "cla_exc")]
        rows.append(f"| {CN.get(k, RN.get(k))} | {md.loc[k, 'GSE327289']:.1f} | {md.loc[k, 'unsorted studies']:.1f} | " + "; ".join(f"{x:.0%}" for x in z) + " |")
    open(f"{T}/md_gse327289_desc.md", "w").write("\n".join(rows) + "\n")

    # ---- NeuN paired
    nb = pd.read_csv(f"{T}/neun_paired.tsv", sep="\t")
    rows = ["| Labelling | Paired on | Pairs | Donors AD/control | Quantity | AD effect, NeuN+ | AD effect, All nuclei | Difference [95% CI] | p (q over the six classes) |",
            "|---|---|---|---|---|---|---|---|---|"]
    for _, r in nb.iterrows():
        if r.quantity != "log2(glut/GABA)" and r.pairing != "donor_id+region":
            continue
        q = "" if pd.isna(r.q_bh_core) else f" ({fp(r.q_bh_core)})"
        rows.append(f"| {TEAM[r.source[:3]]} | {r.pairing.replace('donor_id', 'donor').replace('+', ' × ')} | {r.n_pairs} | {r.n_ad}/{r.n_ctrl} | {r.quantity} | "
                    f"{f(r.ad_effect_neun)} | {f(r.ad_effect_allnuclei)} | {f(r.difference)} {ci(r)} | {fp(r.p)}{q} |")
    open(f"{T}/md_neun.md", "w").write("\n".join(rows) + "\n")

    # ---- decomposition
    dc = pd.read_csv(f"{T}/sort_decomposition_all.tsv", sep="\t")
    pv = dc.pivot_table(index=["source", "step"], columns="cls", values="effect_log2").reindex(columns=CORE)
    rows = ["| Labelling | Step | " + " | ".join(CN[k] for k in CORE) + " |", "|---|---|" + "---|" * len(CORE)]
    for (s, step), r in pv.iterrows():
        rows.append(f"| {TEAM[s[:3]]} | {step[2:]} | " + " | ".join(f(r[k]) for k in CORE) + " |")
    open(f"{T}/md_decomposition.md", "w").write("\n".join(rows) + "\n")

    # ---- GSE263468 sensitivity
    sv = L2(pd.read_csv(f"{T}/corr_g63_sensitivity.tsv", sep="\t"), ["estimate", "ci_lo", "ci_hi"])
    rows = ["| Labelling | Fit | " + " | ".join(CN[k] for k in CORE) + " |", "|---|---|" + "---|" * len(CORE)]
    for (s, fit), g in sv.groupby(["source", "fit"], sort=False):
        g = g.set_index("cls")
        rows.append(f"| {TEAM[s[:3]]} | {fit} | " + " | ".join(f(g.estimate.get(k)) + ("*" if g.p.get(k, 1) < 0.05 else "") for k in CORE) + " |")
    open(f"{T}/md_g63.md", "w").write("\n".join(rows) + "\n")

    # ---- rare classes
    rc = pd.read_csv(f"{T}/rare_classes_descriptive.tsv", sep="\t")
    rc = rc[rc.group == "unsorted studies"]
    rows = ["| Pool | Class | Labelling | Units with zero | Median share AD (%) | Median share control (%) |", "|---|---|---|---|---|---|"]
    for (pool, k, s), g in rc.groupby(["pool", "cls", "source"]):
        g = g.set_index("condition")
        z = (g.share_units_zero * g.n_units).sum() / g.n_units.sum()
        rows.append(f"| {pool} | {RN[k]} | {TEAM[s[:3]]} | {z:.0%} | {g.median_share_pct.get('AD', np.nan):.2f} | {g.median_share_pct.get('Control', np.nan):.2f} |")
    open(f"{T}/md_rare.md", "w").write("\n".join(rows) + "\n")

    # ---- astro within study
    aw = L2(pd.read_csv(f"{T}/astro_within_study.tsv", sep="\t", keep_default_na=False, na_values=["", "NA"]),
            ["estimate", "se", "ci_lo", "ci_hi", "mde_05"])
    rows = ["| Teams' clusters | Flag | Studies holding every cell (units) | Interaction log2 [95% CI] | p | Detectable at 80% power | Verdict (revised rule) |", "|---|---|---|---|---|---|---|"]
    for _, r in aw.iterrows():
        st = r.studies if isinstance(r.studies, str) and r.studies else "none"
        if st == "none":
            v = "not separable" if not r.flag.startswith("study:") else "not assessable"
        elif str(r.separable) in ("False", "FALSE") or pd.isna(r.get("p")):
            v = "not assessable"
        else:
            v = "matters" if r.p < 0.05 else "no detectable modification"
        rows.append(f"| {TEAM[r.source[:3]]} | {r.flag}: {r.contrast} | {st} ({r.cells}) | {f(r.get('estimate'))} {ci(r) if pd.notna(r.get('ci_lo')) else ''} | {fp(r.get('p'))} | {fu(r.get('mde_05'))} | {v} |")
    open(f"{T}/md_astro_within.md", "w").write("\n".join(rows) + "\n")

    # ---- calibration (descriptive; donor-level flags and study leave-outs only)
    if cal is not None:
        c = cal[(cal.cls == "ALL_CLASSES") & ((cal.flag.isin(["sex", "apoe4"]) & (cal.matching == "strat")) |
                                               (cal.flag.str.startswith("study:") & (cal.level == "without") & (cal.matching == "cond")))]
        c = c[c.variant == "primary"]
        rows = ["| Pool | Labelling | Flag | Half | RMS distance from full data (log2) | Random subsets: median · 95th percentile | p |", "|---|---|---|---|---|---|---|"]
        for _, r in c.iterrows():
            rows.append(f"| {r.pool} | {TEAM[r.source[:3]]} | {r.flag} | {r.level} | {r.abs_diff / LN2:.2f} | {r.random_abs_diff_median / LN2:.2f} · {r.random_abs_diff_q95 / LN2:.2f} | {fp(r.p_cal)} |")
        open(f"{T}/md_calibration.md", "w").write("\n".join(rows) + "\n")

    # ---- figures
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not available: figures skipped", flush=True)
        print("DONE", flush=True)
        return
    y = np.arange(len(CORE)); cols = {"custom": "#1b9e77", "fable5.1": "#d95f02", "ClawBio": "#7570b3"}
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5), sharey=True)
    for ax, pool in zip(axes, ("exc", "all")):
        for j, (p, tm) in enumerate(TEAM.items()):
            g = full[(full.source == f"{p}_{pool}") & (full.model == "clr")].set_index("cls").loc[CORE]
            ax.errorbar(g.estimate, y + (j - 1) * 0.22, xerr=[g.estimate - g.ci_lo, g.ci_hi - g.estimate], fmt="o", ms=4, lw=0.9, color=cols[tm], label=tm)
        ax.axvline(0, color="grey", lw=0.6); ax.set_title({"exc": "excGSE263468", "all": "ALL"}[pool] + ", sorted excluded", fontsize=10)
        ax.set_xlabel("AD − control, log2 ratio to the geometric mean of six classes")
    axes[0].set_yticks(y, [CN[k] for k in CORE]); axes[0].invert_yaxis(); axes[1].legend(fontsize=8)
    fig.suptitle("Corrected full-data findings: six-class log-ratio basis, 95% moderated-t intervals", fontsize=10)
    fig.tight_layout(); fig.savefig(f"{OUT}/figures/fig1_full_effects.png", dpi=150); plt.close(fig)
    # fig2: interactions with CI and MDE, every testable flag, three labellings
    t = ir[ir.verdict.isin(["matters", "candidate", "no detectable modification"])].copy()
    for pool in ("exc", "all"):
        tt = t[t.pool == pool]
        flags = [fl for fl in FLAGS + sorted(set(tt.flag) - set(FLAGS)) if fl in set(tt.flag)]
        if not flags:
            continue
        fig, axes = plt.subplots(1, len(flags), figsize=(2.7 * len(flags), 4.6), sharey=True, squeeze=False)
        for ax, fl in zip(axes[0], flags):
            for j, tm in enumerate(TEAM.values()):
                g = tt[(tt.flag == fl) & (tt.team == tm)].set_index("cls").reindex(CORE)
                ax.errorbar(g.estimate, y + (j - 1) * 0.22, xerr=[g.estimate - g.ci_lo, g.ci_hi - g.estimate], fmt="o", ms=3, lw=0.8, color=cols[tm], label=tm)
            m = tt[tt.flag == fl].mde_05.median()
            ax.axvspan(-m, m, color="#eeeeee", zorder=0); ax.axvline(0, color="grey", lw=0.6)
            ax.set_title(FLAGLAB.get(fl, fl.replace("study:", "study ")), fontsize=8)
            ax.set_xlabel("interaction, log2", fontsize=7)
        axes[0][0].set_yticks(y, [CN[k] for k in CORE], fontsize=7); axes[0][0].invert_yaxis(); axes[0][-1].legend(fontsize=6)
        fig.suptitle(f"{'excGSE263468' if pool == 'exc' else 'ALL'}: within-study flag × condition interactions, 95% CI; grey band = ± median detectable size (80% power, α 0.05)", fontsize=9)
        fig.tight_layout(); fig.savefig(f"{OUT}/figures/fig2_interactions_{pool}.png", dpi=150); plt.close(fig)
    # fig3: labelling differences
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5), sharey=True)
    for ax, pool in zip(axes, ("exc", "all")):
        g0 = lab[lab.pool == pool]
        for j, ((a, b), g) in enumerate(g0.groupby(["a", "b"])):
            g = g.set_index("cls").loc[CORE]
            ax.errorbar(g.estimate, y + (j - 1) * 0.22, xerr=[g.estimate - g.ci_lo, g.ci_hi - g.estimate], fmt="o", ms=4, lw=0.9, label=f"{TEAM[a[:3]]} − {TEAM[b[:3]]}")
        ax.axvline(0, color="grey", lw=0.6); ax.set_title({"exc": "excGSE263468", "all": "ALL"}[pool], fontsize=10)
        ax.set_xlabel("difference in AD effect between labellings (log2), shared donors")
    axes[0].set_yticks(y, [CN[k] for k in CORE]); axes[0].invert_yaxis(); axes[1].legend(fontsize=8)
    fig.tight_layout(); fig.savefig(f"{OUT}/figures/fig3_labelling_differences.png", dpi=150); plt.close(fig)
    # fig4: sorted material: GSE327289 microglia/astrocyte, NeuN+ paired glut/GABA
    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    g = gs[gs.what.isin(["GSE327289 alone", "unsorted studies (primary)"])].reset_index(drop=True)
    labs = [f"{TEAM[r.source[:3]]} {r.pool}: {r.what.replace(' (primary)', '')}" for _, r in g.iterrows()]
    axes[0].errorbar(g.estimate, np.arange(len(g)), xerr=[g.estimate - g.ci_lo, g.ci_hi - g.estimate], fmt="o", color="black", ms=4)
    axes[0].set_yticks(np.arange(len(g)), labs, fontsize=7); axes[0].invert_yaxis(); axes[0].axvline(0, color="grey", lw=0.6)
    axes[0].set_xlabel("AD effect on log2(microglia/astrocyte)"); axes[0].set_title("GSE327289 against the unsorted studies", fontsize=9)
    n2 = nb[(nb.quantity == "log2(glut/GABA)") & (nb.pairing == "donor_id+region")].reset_index(drop=True)
    axes[1].errorbar(n2.difference, np.arange(len(n2)), xerr=[n2.difference - n2.ci_lo, n2.ci_hi - n2.difference], fmt="o", color="black", ms=4)
    axes[1].set_yticks(np.arange(len(n2)), [TEAM[s[:3]] for s in n2.source]); axes[1].invert_yaxis(); axes[1].axvline(0, color="grey", lw=0.6)
    axes[1].set_xlabel("AD effect in NeuN+ minus in All nuclei, log2(glut/GABA)"); axes[1].set_title("GSE263468, paired within donor × region", fontsize=9)
    fig.tight_layout(); fig.savefig(f"{OUT}/figures/fig4_sorted_material.png", dpi=150); plt.close(fig)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
