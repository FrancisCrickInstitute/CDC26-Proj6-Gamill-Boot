"""Figure 7: expression profiles of NeuN-sorted against unsorted neurons, subclass by subclass (F6).

a. Within GSE263468 (10x, 26 paired units, 21 donors): centred Spearman similarity of each subclass's sorted
   profile to its unsorted counterpart (point, delete-one-donor jackknife 95% interval), against the floor (similarity
   to the nearest different subclass between unsorted studies) and the ceiling (two halves of one fraction's donors).
b. Across studies: the change in similarity that the sort makes, delta-rho = rho(sorted GSE263468, study X) -
   rho(unsorted GSE263468, study X), for the three other frontal 10x studies; a cross marks a comparison whose verdict
   is "does not match".
Reads data/f6/verdicts_by_subtype.tsv (analysis "main", tier "primary").
"""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D

from _common import DATA, num, read_tsv, save

v = read_tsv(DATA / "f6/verdicts_by_subtype.tsv")
v = num(v[(v.analysis == "main") & (v.tier == "primary")],
        ["rho_same", "ci_low", "ci_high", "floor_nearest_other", "ceiling", "position_floor_to_ceiling",
         "delta_sorted_minus_unsorted263"])
w = v[v.comparison == "within_paired_10x"].copy()
INH = {"Chandelier", "Pvalb", "Vip", "Sst", "Sst Chodl", "Sncg", "Pax6", "Lamp5", "Lamp5 Lhx6"}
w = w.sort_values("rho_same", ascending=False)
order = list(w.group)
fig, axes = plt.subplots(1, 2, figsize=(7.4, 5.0), sharey=True, gridspec_kw=dict(width_ratios=[1.3, 1]))
ax = axes[0]
for i, (_, r) in enumerate(w.iterrows()):
    col = "#d1495b" if r.group in INH else "#3b6fb6"
    ax.plot([r.floor_nearest_other, r.ceiling], [i, i], color="#dddddd", lw=4, solid_capstyle="butt", zorder=0)
    ax.plot(r.floor_nearest_other, i, "|", color="#777777", ms=7)
    ax.plot(r.ceiling, i, "|", color="black", ms=9, mew=1.4)
    ax.plot([r.ci_low, r.ci_high], [i, i], color=col, lw=1.2)
    ax.plot(r.rho_same, i, "o", color=col, ms=4)
ax.set_yticks(range(len(order)))
ax.set_yticklabels(order, fontsize=6.5)
ax.set_ylim(len(order) - 0.5, -0.6)
ax.set_xlim(0.15, 0.95)
ax.set_xlabel("similarity, sorted vs unsorted (centred Spearman ρ)")
ax.set_title("a  Within GSE263468 (10x, same donors)", loc="left", fontsize=8)
ax.legend(handles=[Line2D([], [], ls="", marker="|", color="#777777", ms=7, label="floor: nearest other subclass"),
                   Line2D([], [], ls="", marker="|", color="black", ms=9, mew=1.4, label="ceiling: halves of one fraction"),
                   Line2D([], [], color="grey", marker="o", lw=1.2, label="sorted vs unsorted, 95% jackknife")],
          fontsize=5.8, frameon=False, loc="upper center", bbox_to_anchor=(0.45, -0.11), ncol=2)
ax = axes[1]
STUD = [("cross_frontal_vs_U243292", "GSE243292", "s"), ("cross_frontal_vs_U303823", "GSE303823", "^"),
        ("cross_frontal_vs_U284141", "GSE284141", "D")]
for k, (comp, name, mk) in enumerate(STUD):
    c = v[v.comparison == comp].set_index("group")
    for i, g in enumerate(order):
        if g not in c.index or not np.isfinite(c.loc[g, "delta_sorted_minus_unsorted263"]):
            if g in c.index and c.loc[g, "verdict"] == "does not match":
                ax.plot(0.0, i + (k - 1) * 0.22, "x", color="#c0392b", ms=4)
            continue
        r = c.loc[g]
        y = i + (k - 1) * 0.22
        bad = r.verdict == "does not match"
        ax.plot(r.delta_sorted_minus_unsorted263, y, "x" if bad else mk, color="#c0392b" if bad else "#555555",
                ms=4 if bad else 3.4, mfc="white", mew=1)
ax.axvline(0, color="black", ls=":", lw=0.7)
ax.set_xlim(-0.06, 0.06)
ax.set_xlabel("Δρ = ρ(sorted, study) − ρ(GSE263468 unsorted, study)")
ax.set_title("b  Across studies: what the sort adds", loc="left", fontsize=8)
ax.legend(handles=[Line2D([], [], ls="", marker=m, color="#555555", mfc="white", label=n) for _, n, m in STUD]
          + [Line2D([], [], ls="", marker="x", color="#c0392b", label="does not match (sorted and unsorted alike)")],
          fontsize=5.8, frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.11), ncol=2)
fig.tight_layout()
save(fig, "fig7_profiles")
