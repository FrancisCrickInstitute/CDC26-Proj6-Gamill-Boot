"""Figure 6: the gate's marker (spec 7.8) set beside the paired capture.

x: F6's RBFOX3 (NeuN transcript) score per SEA-AD neuronal subclass, from unsorted nuclei only: median over
   four frontal 10x unsorted studies of log2(CPM + 1), centred on each study's mean over neuronal
   subclasses; horizontal bar = range over the four studies.
y: F5's log2 relative capture (paired, 10x, custom team's per-cell MapMyCells, >= 300 genes), 95% t interval.
Shaded band: within twofold of even capture (log2 between -1 and +1); the dashed line at -1 is F5's margin.
No statistic is computed here: the figure only places the two tables side by side. F6's formal comparison
(rbfox3_vs_capture.tsv) is pending.

Reads: data/f6/rbfox3_by_subtype.tsv, data/f5/headline_paired_subclass.tsv.
"""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D

from _common import DATA, num, read_tsv, save

rb = num(read_tsv(DATA / "f6/rbfox3_by_subtype.tsv"),
         ["score_median_centred_log2cpm", "score_min", "score_max", "rank"])
h = num(read_tsv(DATA / "f5/headline_paired_subclass.tsv"), ["log2_rc", "t_lo", "t_hi"])
p = h[(h.source == "cus") & (h.qc == "g300") & (h.stratum == "10x")].set_index("label")
d = rb.set_index("subtype").join(p[["log2_rc", "t_lo", "t_hi", "verdict"]], how="left")

fig, ax = plt.subplots(figsize=(5.4, 4.3))
ax.axhspan(-1, 1, color="#eef3f8", zorder=0)
ax.axhline(-1, ls="--", color="#c0392b", lw=0.8, zorder=1)
ax.axhline(0, ls=":", color="black", lw=0.7, zorder=1)
ax.text(-3.45, -0.97, "twofold margin (relative capture 0.5)", color="#c0392b", fontsize=6, va="bottom")
for name, r in d.iterrows():
    if np.isnan(r.log2_rc):  # Sst Chodl: capture not assessable (F5), so it has no y value
        continue
    col = "#d1495b" if r.broad == "inhibitory_neuron" else "#3b6fb6"
    x = r.score_median_centred_log2cpm
    ax.plot([r.score_min, r.score_max], [r.log2_rc, r.log2_rc], color=col, lw=0.7, alpha=0.7, zorder=2)
    ax.plot([x, x], [r.t_lo, r.t_hi], color=col, lw=0.9, zorder=2)
    ax.plot(x, r.log2_rc, "o", color=col, ms=4.2, mfc=col if r.verdict == "depleted" else "white", mew=1, zorder=3)
    if name in ("Chandelier", "Pvalb"):
        off = (6, 4) if name == "Chandelier" else (-120, 28)
        ax.annotate(f"{name}\nRBFOX3 {x:+.2f}, capture log2 {r.log2_rc:+.2f}", (x, r.log2_rc), fontsize=6.3,
                    xytext=off, textcoords="offset points", weight="bold",
                    arrowprops=None if name == "Chandelier" else dict(arrowstyle="-", color="#888888", lw=0.5))
    elif r.broad == "inhibitory_neuron":
        ax.annotate(name, (x, r.log2_rc), fontsize=5.5, xytext=(4, -7), textcoords="offset points",
                    color="#555555")
ax.set_xlim(-3.5, 1.0)
ax.set_ylim(-2.2, 1.2)
ax.set_xlabel("RBFOX3 in unsorted nuclei (log2 CPM, centred on the mean neuronal subclass; F6)")
ax.set_ylabel("log2 relative capture by the NeuN sort (10x, paired; F5)")
ax.legend(handles=[Line2D([], [], ls="", marker="o", color="#3b6fb6", mfc="white", label="excitatory subclass"),
                   Line2D([], [], ls="", marker="o", color="#d1495b", mfc="white", label="inhibitory subclass"),
                   Line2D([], [], ls="", marker="o", color="#d1495b", label="depleted (F5 verdict)")],
          fontsize=6, frameon=False, loc="lower right")
save(fig, "fig6_rbfox3_vs_capture")
