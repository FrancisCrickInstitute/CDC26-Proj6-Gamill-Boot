"""Figure 8: the label-free neighbourhood check (F8), GSE263468, 10x, NeuN-sorted against unsorted neurons.

a. Chandelier cells: relative capture of the median Chandelier-dominated neighbourhood in every embedding and
   at both neighbourhood sizes (delete-one-donor jackknife interval), beside F5's label-based estimate, with
   the five shuffled-fraction values of each analysis.
b. Library depth against capture, per paired unit: the 16 "loss groups" of E1 (which follow depth) and
   chandelier cells (which do not).
c. Relative capture per subclass: F5 (labels), F8 in its own embedding (E1) and after capping every nucleus at
   1,000 counts (E4), k = 100.

Neighbourhoods are named by the custom team's per-cell MapMyCells subclass (rows with labels == "cus").
Reads only data/f8/ and data/f5/. Draws what the tables hold; computes no statistic.
"""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D

from _common import DATA, num, read_tsv, save

RED, BLUE, GREY, ORANGE = "#c0392b", "#2c7fb8", "#9a9a9a", "#e08214"
NUMS = ["rc", "rc_lo", "rc_hi", "n_dominated", "n_depleted"]

# ---- data ---------------------------------------------------------------------------------------------
ver = num(read_tsv(DATA / "f8/chandelier_verdict.tsv"), NUMS)
ver = ver[ver.labels == "cus"].set_index("analysis")
cap = num(read_tsv(DATA / "f8/chandelier_verdict_cap.tsv"), NUMS)
cap = cap[cap.labels == "cus"].set_index("analysis")
sh = num(read_tsv(DATA / "f8/shuffle_labels.tsv"), ["rc"])
shc = num(read_tsv(DATA / "f8/shuffle_labels_cap.tsv"), ["rc"])
h = num(read_tsv(DATA / "f5/headline_paired_subclass.tsv"), ["rc", "t_lo", "t_hi", "jk_lo", "jk_hi"])
f5 = h[(h.source == "cus") & (h.qc == "g300") & (h.stratum == "10x")].set_index("label")

ROWS = [  # (label, table, analysis key, shuffles, primary?)
    ("E1, own embedding, k = 100 (primary)", ver, "E1_k100", sh[sh.analysis == "E1_k100"].rc, True),
    ("E1, k = 50", ver, "E1_k50", sh[sh.analysis == "E1_k50"].rc, False),
    ("E2, custom team's embedding, k = 100", ver, "E2_k100", sh[sh.analysis == "E2_k100"].rc, False),
    ("E2, k = 50", ver, "E2_k50", sh[sh.analysis == "E2_k50"].rc, False),
    ("E3, Harmony on unit, k = 100", ver, "E3_k100", sh[sh.analysis == "E3_k100"].rc, False),
    ("E3, k = 50", ver, "E3_k50", sh[sh.analysis == "E3_k50"].rc, False),
    ("E4, counts capped, k = 100", cap, "E1_k100", shc[shc.analysis == "E1_k100"].rc, False),
    ("E4, k = 50", cap, "E1_k50", shc[shc.analysis == "E1_k50"].rc, False),
]

fig = plt.figure(figsize=(7.4, 7.6))
gs = fig.add_gridspec(2, 2, width_ratios=[1.15, 1], height_ratios=[1.05, 1], hspace=0.5, wspace=0.75)


def log2_axis(ax, lo, hi, ticks):
    ax.set_xscale("log", base=2)
    ax.set_xticks(ticks)
    ax.set_xticklabels([f"{t:g}" for t in ticks])
    ax.set_xlim(lo, hi)
    ax.axvline(0.5, ls="--", color=RED, lw=0.8)
    ax.axvline(1.0, ls=":", color="black", lw=0.7)


# ---- a: chandelier, every analysis ---------------------------------------------------------------------
ax = fig.add_subplot(gs[0, 0])
r5 = f5.loc["Chandelier"]
ax.plot([2 ** r5.t_lo, 2 ** r5.t_hi], [0, 0], color="black", lw=3, alpha=0.35, solid_capstyle="butt")
ax.plot([2 ** r5.jk_lo, 2 ** r5.jk_hi], [0.28, 0.28], color="black", lw=0.8)
ax.plot(r5.rc, 0, "D", color="black", ms=4)
labels = [f"F5, labels, paired ({r5.verdict})"]
for i, (lab, tab, key, shuf, prim) in enumerate(ROWS, start=1):
    r = tab.loc[key]
    filled = r.verdict == "agrees, beyond the margin"
    ax.plot([r.rc_lo, r.rc_hi], [i, i], color=RED, lw=1.6 if prim else 1.0)
    ax.plot(r.rc, i, "o", color=RED, mfc=RED if filled else "white", ms=5 if prim else 4, mew=1.0)
    ax.plot(shuf, np.full(len(shuf), i), "|", color=GREY, ms=5, mew=0.9)
    labels.append(f"{lab}: {int(r.n_depleted)} of {int(r.n_dominated)} depleted")
    ax.text(2.35, i, r.verdict.replace("agrees, beyond the margin", "beyond margin")
            .replace("agrees in direction", "direction").replace("does not agree", "does not agree*"),
            fontsize=5.2, va="center", ha="left", color=RED if filled else "#555555", clip_on=False)
log2_axis(ax, 0.125, 2.3, [0.125, 0.25, 0.5, 1, 2])
ax.axhline(0.6, color="#cccccc", lw=0.6)
ax.set_yticks(range(len(labels)))
ax.set_yticklabels(labels, fontsize=5.6)
ax.get_yticklabels()[1].set_fontweight("bold")
ax.set_ylim(len(labels) - 0.5, -0.6)
ax.set_xlabel("chandelier relative capture (log scale)")
ax.set_title("a  Chandelier cells: labels (F5) and label-free (F8)", loc="left", fontsize=8)
ax.legend(handles=[Line2D([], [], color="black", marker="D", lw=3, alpha=0.5, ms=4, label="F5: t interval (bar), jackknife (line)"),
                   Line2D([], [], color=RED, marker="o", lw=1, ms=4, label="F8: median nhood, jackknife (too narrow)"),
                   Line2D([], [], color=RED, marker="o", mfc="white", lw=1, ms=4, label="F8: not beyond the margin"),
                   Line2D([], [], ls="", marker="|", color=GREY, ms=5, mew=0.9, label="F8: 5 shuffled-fraction runs")],
          loc="upper center", bbox_to_anchor=(0.3, -0.14), ncol=2, fontsize=5.2, frameon=False)

# ---- b: depth against capture per unit -----------------------------------------------------------------
ax = fig.add_subplot(gs[1, 0])
g = num(read_tsv(DATA / "f8/loss_groups_by_unit_depth.tsv"), ["log2_depth_ratio", "log2_group_capture"])
c = num(read_tsv(DATA / "f8/chandelier_by_unit_depth.tsv"),
        ["log2_depth_ratio", "log2_capture_ch_lab", "ch_lab_sorted", "ch_lab_unsorted"])
ax.axvspan(c.log2_depth_ratio.min() - 0.15, 0, color="#f0f0f0", zorder=0)
ax.axhline(0, ls=":", color="black", lw=0.7)
ax.axhline(-1, ls="--", color=RED, lw=0.8)
ax.scatter(g.log2_depth_ratio, g.log2_group_capture, s=14, color=BLUE, edgecolor="white", lw=0.4, zorder=3,
           label="the 16 E1 \"loss groups\" pooled")
sz = 6 + 1.2 * np.sqrt(c.ch_lab_sorted + c.ch_lab_unsorted)
ax.scatter(c.log2_depth_ratio, c.log2_capture_ch_lab, s=sz, color=RED, edgecolor="white", lw=0.4, zorder=3,
           label="chandelier (size: nuclei)")
ax.set_xlabel("library depth, unsorted over sorted (log2 counts per nucleus)")
ax.set_ylabel("log2 capture in the unit")
ax.text(c.log2_depth_ratio.min() - 0.1, 1.15, "sorted library\ndeeper", fontsize=5.2, color="#555555", va="top")
ax.set_ylim(-3.6, 1.3)
ax.set_title("b  Library depth against capture, 26 units", loc="left", fontsize=8)
ax.legend(loc="lower right", fontsize=5.4, frameon=False)

# ---- c: subclasses, F5 against E1 and E4 ---------------------------------------------------------------
ax = fig.add_subplot(gs[:, 1])
s1 = num(read_tsv(DATA / "f8/subclass_summary.tsv"), ["rc", "rc_lo", "rc_hi", "f5_rc"])
s1 = s1[(s1.analysis == "E1_k100") & (s1.labels == "cus")].set_index("subclass")
s4 = num(read_tsv(DATA / "f8/subclass_summary_cap.tsv"), ["rc", "rc_lo", "rc_hi"])
s4 = s4[(s4.analysis == "E1_k100") & (s4.labels == "cus")].set_index("subclass")
order = sorted(s1.index, key=lambda x: f5.loc[x, "rc"] if x in f5.index and not np.isnan(f5.loc[x, "rc"]) else 9)
for i, sc in enumerate(order):
    if sc in f5.index and not np.isnan(f5.loc[sc, "rc"]):
        r = f5.loc[sc]
        ax.plot([2 ** r.t_lo, 2 ** r.t_hi], [i - 0.27, i - 0.27], color="black", lw=2.4, alpha=0.3, solid_capstyle="butt")
        ax.plot(r.rc, i - 0.27, "D", color="black", ms=3)
    for tab, dy, col in ((s1, 0.0, ORANGE), (s4, 0.27, BLUE)):
        if sc in tab.index:
            r = tab.loc[sc]
            ax.plot([r.rc_lo, r.rc_hi], [i + dy, i + dy], color=col, lw=0.9)
            ax.plot(r.rc, i + dy, "o", color=col, ms=3.2)
log2_axis(ax, 0.2, 2.5, [0.25, 0.5, 1, 2])
ax.set_yticks(range(len(order)))
ax.set_yticklabels([s if s != "Sst Chodl" else "Sst Chodl (F5: not assessable)" for s in order], fontsize=6)
ax.set_ylim(len(order) - 0.4, -0.7)
ax.set_xlabel("relative capture (log scale)")
ax.set_title("c  Relative capture per subclass", loc="left", fontsize=8)
ax.legend(handles=[Line2D([], [], color="black", marker="D", lw=2.4, alpha=0.5, ms=3, label="F5, labels (t interval)"),
                   Line2D([], [], color=ORANGE, marker="o", lw=0.9, ms=3.2, label="F8 E1, own embedding"),
                   Line2D([], [], color=BLUE, marker="o", lw=0.9, ms=3.2, label="F8 E4, counts capped at 1,000")],
          loc="upper center", bbox_to_anchor=(0.4, -0.06), ncol=1, fontsize=5.6, frameon=False)

save(fig, "fig8_neighbourhood")
