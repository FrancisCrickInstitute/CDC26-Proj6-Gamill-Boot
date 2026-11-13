"""B3 step 7: figures from the tables of steps 5 and 6 (no new statistics).

fig1_full_effects.png        full-data effect per class, three labellings, sorted excluded vs included, both pools
fig2_flag_halves_<pool>.png  each assessable flag: full data and the two halves, custom labelling
fig3_calibration.png         every half: distance from the full data, observed vs matched random subsets
fig4_labelling_differences.png  paired differences between labellings on shared donors
fig5_sort_contrast.png       shift in each effect when sorted libraries are included
"""
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

OUT = "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_composition"
if len(sys.argv) > 1:
    OUT = sys.argv[1]
LN2 = np.log(2)
CLASS_IDS = ["glut", "gaba", "astro", "oligo", "opc", "micro", "endo", "vasc", "tcell", "epend"]
CLASS_LAB = ["glutamatergic", "GABAergic", "astrocyte", "oligodendrocyte", "OPC", "microglia (+PVM)", "endothelial",
             "mural/fibroblast", "T (+NK)", "ependymal"]
TEAMS = [("cus", "custom", "#1b9e77"), ("fab", "fable5.1", "#d95f02"), ("cla", "ClawBio", "#7570b3")]
POOL_LAB = {"exc": "TIER1+TIER2 excGSE263468 (six studies)", "all": "TIER1+TIER2 ALL (seven studies)"}
y = np.arange(len(CLASS_IDS))


def fig1(eff):
    fig, axes = plt.subplots(1, 2, figsize=(12, 6), sharey=True)
    for ax, pool in zip(axes, ["exc", "all"]):
        for j, (p, name, col) in enumerate(TEAMS):
            for var, mk, off in [("primary", "o", -0.12), ("with_sorted", "s", 0.12)]:
                e = eff[(eff.source == f"{p}_{pool}") & (eff.variant == var) & (eff.flag == "none")].set_index("cls").loc[CLASS_IDS]
                yy = y + (j - 1) * 0.25 + off * 0.5
                ax.errorbar(e.effect / LN2, yy, xerr=[(e.effect - e.ci_lo) / LN2, (e.ci_hi - e.effect) / LN2], fmt=mk,
                            color=col, mfc=col if var == "primary" else "white", ms=4, lw=0.8,
                            label=f"{name}, sorted {'excluded' if var == 'primary' else 'included'}")
        ax.axvline(0, color="grey", lw=0.6)
        ax.set_title(POOL_LAB[pool], fontsize=10)
        ax.set_xlabel("AD − control: change in log2 ratio to geometric mean")
    axes[0].set_yticks(y, CLASS_LAB)
    axes[0].invert_yaxis()
    axes[1].legend(fontsize=7, loc="lower right")
    fig.suptitle("Full-data composition findings, 95% donor-bootstrap intervals", fontsize=11)
    fig.tight_layout()
    fig.savefig(f"{OUT}/figures/fig1_full_effects.png", dpi=150)


def fig2(v, pool):
    vv = v[(v.pool == pool) & (v.team == "custom") & (v.verdict.isin(["matters", "does not matter detectably"])) &
           ~v.flag.str.startswith("study:")]
    flags = list(dict.fromkeys(vv.flag))
    if not flags:
        return
    fig, axes = plt.subplots(1, len(flags), figsize=(3.2 * len(flags), 5.5), sharey=True, squeeze=False)
    for ax, flag in zip(axes[0], flags):
        g = vv[vv.flag == flag].set_index("cls").loc[CLASS_IDS]
        ax.errorbar(g.full, y - 0.2, xerr=[g.full - g.full_lo, g.full_hi - g.full], fmt="o", color="black", ms=3, lw=0.8, label="full data")
        ax.errorbar(g.h1, y, xerr=[g.h1 - g.h1_lo, g.h1_hi - g.h1], fmt="o", color="#e7298a", ms=3, lw=0.8, label=g.level1.iloc[0])
        ax.errorbar(g.h2, y + 0.2, xerr=[g.h2 - g.h2_lo, g.h2_hi - g.h2], fmt="o", color="#66a61e", ms=3, lw=0.8, label=g.level2.iloc[0])
        ax.axvline(0, color="grey", lw=0.6)
        ax.set_title(f"{flag} ({'sorted included' if flag == 'sort' else 'sorted excluded'})", fontsize=9)
        ax.legend(fontsize=6, loc="lower right")
        ax.set_xlabel("log2 ratio change, AD − control", fontsize=8)
    axes[0][0].set_yticks(y, CLASS_LAB)
    axes[0][0].invert_yaxis()
    fig.suptitle(f"{POOL_LAB[pool]}: each flag's halves against the full data (custom labelling)", fontsize=10)
    fig.tight_layout()
    fig.savefig(f"{OUT}/figures/fig2_flag_halves_{pool}.png", dpi=150)


def fig3(cal, v):
    # only halves of flags that are assessable and separable: for the others the matched random subsets are
    # (nearly) the same donors as the half, so the comparison says nothing
    ok = v[(v.team == "custom") & v.verdict.isin(["matters", "does not matter detectably"])][["pool", "flag"]].drop_duplicates()
    cal = cal.merge(ok, on=["pool", "flag"])
    c = cal[(cal.cls == "ALL_CLASSES") & (cal.source.str.startswith("cus")) &
            (((cal.matching == "strat") & ~cal.flag.str.startswith("study:")) | ((cal.matching == "cond") & cal.flag.str.startswith("study:")))].copy()
    c["lab"] = c.pool + " · " + c.flag.str.replace("study:", "w/o ") + " · " + c.level
    c = c[~((c.flag.str.startswith("study:")) & (c.level == "only"))].sort_values(["pool", "flag", "level"])
    fig, ax = plt.subplots(figsize=(7, 0.28 * len(c) + 1.5))
    yy = np.arange(len(c))
    ax.hlines(yy, 0, c.random_abs_diff_q95 / LN2, color="#bbbbbb", lw=4, label="random subsets: 0 to 95th percentile")
    ax.plot(c.random_abs_diff_median / LN2, yy, "|", color="grey", ms=10, label="random subsets: median")
    hit = c.p_cal < 0.05
    ax.plot(c.abs_diff[~hit] / LN2, yy[~hit], "o", color="black", ms=4, label="this half (p_cal ≥ 0.05)")
    ax.plot(c.abs_diff[hit] / LN2, yy[hit], "o", color="red", ms=5, label="this half (p_cal < 0.05)")
    ax.set_yticks(yy, c.lab, fontsize=7)
    ax.invert_yaxis()
    ax.set_xlabel("root-mean-square distance from the full-data effects over ten classes (log2)")
    ax.legend(fontsize=7, loc="lower right")
    ax.set_title("Does a subset depart from the full data more than a random subset of the same size? (custom labels)", fontsize=9)
    fig.tight_layout()
    fig.savefig(f"{OUT}/figures/fig3_calibration.png", dpi=150)


def fig4(lc):
    fig, axes = plt.subplots(1, 2, figsize=(12, 6), sharey=True)
    pairs = list(dict.fromkeys(zip(lc.a, lc.b)))
    cols = ["#1b9e77", "#d95f02", "#7570b3"]
    for ax, pool in zip(axes, ["exc", "all"]):
        for j, (a, b) in enumerate(pairs):
            g = lc[(lc.pool == pool) & (lc.variant == "primary") & (lc.a == a) & (lc.b == b)].set_index("cls").loc[CLASS_IDS]
            ax.errorbar(g["diff"], y + (j - 1) * 0.25, xerr=[g["diff"] - g.diff_lo, g.diff_hi - g["diff"]], fmt="o",
                        color=cols[j], ms=4, lw=0.8, label=f"{a} − {b}")
        ax.axvline(0, color="grey", lw=0.6)
        ax.set_title(f"{POOL_LAB[pool]}, sorted excluded", fontsize=10)
        ax.set_xlabel("difference in effect between labellings (log2), same donors")
    axes[0].set_yticks(y, CLASS_LAB)
    axes[0].invert_yaxis()
    axes[1].legend(fontsize=8)
    fig.suptitle("How much the finding depends on whose labels: paired donor bootstrap, 95% intervals", fontsize=11)
    fig.tight_layout()
    fig.savefig(f"{OUT}/figures/fig4_labelling_differences.png", dpi=150)


def fig5(sc):
    fig, axes = plt.subplots(1, 2, figsize=(12, 6), sharey=True)
    for ax, pool in zip(axes, ["exc", "all"]):
        for j, (p, name, col) in enumerate(TEAMS):
            g = sc[(sc.source == f"{p}_{pool}")].set_index("cls").loc[CLASS_IDS]
            ax.errorbar(g["shift"], y + (j - 1) * 0.25, xerr=[g["shift"] - g.shift_lo, g.shift_hi - g["shift"]], fmt="o",
                        color=col, ms=4, lw=0.8, label=name)
        ax.axvline(0, color="grey", lw=0.6)
        ax.set_title(POOL_LAB[pool], fontsize=10)
        ax.set_xlabel("effect with sorted libraries included − effect without (log2)")
    axes[0].set_yticks(y, CLASS_LAB)
    axes[0].invert_yaxis()
    axes[1].legend(fontsize=8)
    fig.suptitle("What the sorted material does to the finding (exc: GSE327289; ALL: also GSE263468 NeuN+)", fontsize=11)
    fig.tight_layout()
    fig.savefig(f"{OUT}/figures/fig5_sort_contrast.png", dpi=150)


def main():
    import os
    os.makedirs(f"{OUT}/figures", exist_ok=True)
    eff = pd.read_csv(f"{OUT}/tables/effects.tsv", sep="\t")
    v = pd.read_csv(f"{OUT}/tables/verdicts.tsv", sep="\t", keep_default_na=False, na_values=[""])
    cal = pd.read_csv(f"{OUT}/tables/calibration.tsv", sep="\t", keep_default_na=False, na_values=[""])
    lc = pd.read_csv(f"{OUT}/tables/labelling_comparison.tsv", sep="\t")
    sc = pd.read_csv(f"{OUT}/tables/sort_contrast.tsv", sep="\t")
    fig1(eff)
    for pool in ("exc", "all"):
        fig2(v, pool)
    fig3(cal, v)
    fig4(lc)
    fig5(sc)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
