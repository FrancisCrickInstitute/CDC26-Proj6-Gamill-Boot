"""Figure 6: the gate's marker (spec 7.8) set beside the paired capture.

x: F6's RBFOX3 (NeuN transcript) score per SEA-AD subclass, from unsorted nuclei only: median over four frontal
   10x unsorted studies of log2(CPM + 1) centred on the study's mean over neuronal subclasses; bar = range
   over the four studies.
y: F5's relative capture (paired, 10x, custom team's per-cell MapMyCells, >= 300 genes), 95% t interval.
No statistic is computed here; the figure only places the two tables side by side.

Reads: data/f6/rbfox3_by_subtype.tsv, data/f5/headline_paired_subclass.tsv.
"""
import matplotlib.pyplot as plt
import numpy as np

from _common import DATA, num, read_tsv, save

rb = num(read_tsv(DATA / "f6/rbfox3_by_subtype.tsv"),
         ["score_median_centred_log2cpm", "score_min", "score_max", "rank"])
h = num(read_tsv(DATA / "f5/headline_paired_subclass.tsv"), ["rc", "t_lo", "t_hi", "log2_rc"])
p = h[(h.source == "cus") & (h.qc == "g300") & (h.stratum == "10x")].set_index("label")
d = rb.set_index("subtype").join(p[["rc", "t_lo", "t_hi", "verdict"]], how="left")

fig, ax = plt.subplots(figsize=(5.2, 4.2))
for name, r in d.iterrows():
    inh = r.broad == "inhibitory_neuron"
    col = "#d1495b" if inh else "#3b6fb6"
    x = r.score_median_centred_log2cpm
    ax.plot([r.score_min, r.score_max], [r.rc, r.rc] if not np.isnan(r.rc) else [np.nan, np.nan], color=col,
            lw=0.7, alpha=0.6)
    if np.isnan(r.rc):  # Sst Chodl: capture not assessable (F5), so not drawn
        continue
    ax.plot([x, x], [2 ** r.t_lo, 2 ** r.t_hi], color=col, lw=0.9)
    ax.plot(x, r.rc, "o", color=col, ms=4, mfc=col if r.verdict == "depleted" else "white", mew=1)
    if inh:
        ax.annotate(name, (x, r.rc), fontsize=6, xytext=(4, 2), textcoords="offset points")
ax.text(0.15, 1.33, "nine excitatory subclasses", fontsize=6, color="#3b6fb6")
ax.axhline(0.5, ls="--", color="#c0392b", lw=0.8)
ax.axhline(1.0, ls=":", color="black", lw=0.7)
ax.set_yscale("log", base=2)
ax.set_yticks([0.25, 0.5, 1, 2])
ax.set_yticklabels(["0.25", "0.5", "1", "2"])
ax.set_xlabel("RBFOX3 in unsorted nuclei (log2 CPM, centred on the mean neuronal subclass)")
ax.set_ylabel("relative capture by the NeuN sort (10x, paired)")
ax.plot([], [], "o", color="#3b6fb6", mfc="white", label="excitatory subclass")
ax.plot([], [], "o", color="#d1495b", mfc="white", label="inhibitory subclass")
ax.plot([], [], "o", color="#d1495b", label="filled: depleted (F5)")
ax.legend(fontsize=6, frameon=False, loc="lower right")
save(fig, "fig6_rbfox3_vs_capture")
