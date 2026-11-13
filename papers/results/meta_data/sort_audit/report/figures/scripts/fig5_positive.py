"""Figure 5: the positive sort test (F5), GSE263468, NeuN-sorted against unsorted nuclei of the same donors.

a. Positive control: how strongly each glial class is depleted relative to neurons (10x and Drop-seq).
b. Relative capture of each neuronal subclass, 10x, paired (21 donors, 26 units), against the
   abundance-weighted median subclass, with the twofold margin.
c. The pool comparison (frontal x 10x) beside the paired result: sorted fraction against three unsorted
   studies, GSE263468's own unsorted fraction against the same studies, the placebo range, and the paired
   estimate. Shows the study effects against the one sort effect.
d. Capture of six interneuron subclasses by pathology group (10x).

Labels: custom team's per-cell MapMyCells subclass, nuclei with >= 300 genes (F5's primary), with F2's
labels overlaid in a and b. Reads only data/f5/.
"""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D

from _common import CLASS_NAME, DATA, num, read_tsv, save

VERDICT_COLOUR = {"depleted": "#c0392b", "captured": "#2c7fb8", "inconclusive": "#999999",
                  "not assessable": "#cccccc"}
fig = plt.figure(figsize=(7.4, 9.8))
gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.15], hspace=0.42, wspace=0.62)

# ---- a: positive control ---------------------------------------------------------------------------
ax = fig.add_subplot(gs[0, 0])
pc = num(read_tsv(DATA / "f5/positive_control_cus_g300.tsv"),
         ["log2_rc_vs_neuron", "t_lo", "t_hi", "fold_depletion", "n_sorted", "n_unsorted"])
pc2 = num(read_tsv(DATA / "f5/positive_control_f2_g300.tsv"), ["log2_rc_vs_neuron", "t_lo", "t_hi"])
main = ["oligodendrocyte", "oligodendrocyte_precursor", "microglia", "astrocyte"]
rare = ["endothelial", "mural", "fibroblast", "lymphoid"]
order = main + rare
for si, (stratum, dy, mk) in enumerate([("10x", -0.17, "o"), ("dropseq", 0.17, "s")]):
    for i, c in enumerate(order):
        r = pc[(pc.stratum == stratum) & (pc["class"] == c)]
        if r.empty:
            continue
        r = r.iloc[0]
        col = "#333333" if c in main else "#aaaaaa"
        lo, hi = 2 ** (-r.t_hi), 2 ** (-r.t_lo)
        ax.plot([lo, hi], [i + dy, i + dy], color=col, lw=1.2)
        ax.plot(r.fold_depletion, i + dy, mk, color=col, ms=4, mfc=col if stratum == "10x" else "white")
        r2 = pc2[(pc2.stratum == stratum) & (pc2["class"] == c)]
        if not r2.empty:
            ax.plot(2 ** (-r2.iloc[0].log2_rc_vs_neuron), i + dy, "|", color="#ff7f0e", ms=6, mew=1.2)
ax.axvline(10, ls="--", color="#c0392b", lw=0.8)
ax.text(10.5, -0.75, "tenfold pass line", color="#c0392b", fontsize=6)
ax.set_xscale("log")
ax.set_yticks(range(len(order)))
ax.set_yticklabels([CLASS_NAME[c].replace(" (incl. VLMC)", "") for c in order], fontsize=6.5)
ax.set_ylim(len(order) - 0.5, -1.0)
ax.axhline(3.5, color="#dddddd", lw=0.8)
ax.text(25, 3.75, "below the line: rare classes,\nnot part of the pass line", fontsize=5.3, color="#888888", va="top")
ax.set_xlabel("depletion relative to neurons (fold, log scale)")
ax.set_title("a  Positive control: glia removed by the sort", loc="left", fontsize=8)
ax.legend(handles=[Line2D([], [], ls="", marker="o", color="#333333", label="10x (21 donors, 26 units)"),
                   Line2D([], [], ls="", marker="s", mfc="white", color="#333333",
                          label="Drop-seq (32 donors, 54 units)"),
                   Line2D([], [], ls="", marker="|", color="#ff7f0e", ms=6, mew=1.2, label="F2's labels")],
          loc="upper center", bbox_to_anchor=(0.45, -0.13), ncol=2, fontsize=5.5, frameon=False)

# ---- b: relative capture per subclass, 10x ---------------------------------------------------------
ax = fig.add_subplot(gs[0, 1])
h = num(read_tsv(DATA / "f5/headline_paired_subclass.tsv"),
        ["log2_rc", "rc", "t_lo", "t_hi", "jk_lo", "jk_hi", "n_sorted", "n_unsorted", "unsorted_share"])
p = h[(h.source == "cus") & (h.qc == "g300") & (h.stratum == "10x")].copy()
f2 = h[(h.source == "f2") & (h.qc == "g300") & (h.stratum == "10x")].set_index("label")
p["sortkey"] = p.log2_rc.fillna(9)
p = p.sort_values("sortkey")
for i, (_, r) in enumerate(p.iterrows()):
    v = r.verdict if r.verdict in VERDICT_COLOUR else ("not assessable" if np.isnan(r.log2_rc) else "inconclusive")
    col = VERDICT_COLOUR.get(v, "#999999")
    if np.isnan(r.log2_rc):
        ax.text(1.0, i, "not assessable", fontsize=5.5, color="#888888", va="center", ha="center")
        continue
    ax.plot([2 ** r.t_lo, 2 ** r.t_hi], [i, i], color=col, lw=3, alpha=0.45, solid_capstyle="butt")
    if not np.isnan(r.jk_lo):
        ax.plot([2 ** r.jk_lo, 2 ** r.jk_hi], [i + 0.3, i + 0.3], color=col, lw=0.8)
    ax.plot(r.rc, i, "o", color=col, ms=4)
    if r.label in f2.index and not np.isnan(f2.loc[r.label, "rc"]):
        ax.plot(f2.loc[r.label, "rc"], i, "|", color="#ff7f0e", ms=6, mew=1.2)
ax.axvline(0.5, ls="--", color="#c0392b", lw=0.8)
ax.axvline(1.0, ls=":", color="black", lw=0.7)
ax.set_xscale("log", base=2)
ax.set_xticks([0.25, 0.5, 1, 2])
ax.set_xticklabels(["0.25", "0.5", "1", "2"])
ax.set_xlim(0.2, 2.0)
ax.set_yticks(range(len(p)))
ax.set_yticklabels([f"{r.label}  ({int(r.n_sorted):,} / {int(r.n_unsorted):,})" for _, r in p.iterrows()],
                   fontsize=6)
ax.set_ylim(len(p) - 0.5, -0.7)
ax.set_xlabel("relative capture (sorted vs unsorted, log scale)")
ax.set_title("b  Relative capture per subclass, 10x", loc="left", fontsize=8)
ax.text(0.49, len(p) - 0.6, "twofold margin", color="#c0392b", fontsize=5.5, ha="right", va="bottom")
ax.legend(handles=[Line2D([], [], color=VERDICT_COLOUR["depleted"], marker="o", lw=3, alpha=0.6, label="depleted"),
                   Line2D([], [], color=VERDICT_COLOUR["captured"], marker="o", lw=3, alpha=0.6, label="captured"),
                   Line2D([], [], color="grey", lw=3, alpha=0.45, label="95% t interval"),
                   Line2D([], [], color="grey", lw=0.8, label="95% jackknife"),
                   Line2D([], [], ls="", marker="|", color="#ff7f0e", ms=6, mew=1.2, label="F2's labels")],
          loc="upper center", bbox_to_anchor=(0.4, -0.13), ncol=3, fontsize=5.5, frameon=False)

# ---- c: pool against paired ------------------------------------------------------------------------
ax = fig.add_subplot(gs[1, 0])
k = num(read_tsv(DATA / "f5/known_answer_frontal_10x_subclass_vs_paired_10x.tsv"),
        ["dev_sorted", "dev_sorted_lo", "dev_sorted_hi", "dev_own_unsorted", "placebo_min", "placebo_max",
         "log2_rc", "t_lo", "t_hi"])
k = k.sort_values("dev_sorted")
for i, (_, r) in enumerate(k.iterrows()):
    ax.add_patch(plt.Rectangle((r.placebo_min, i - 0.35), r.placebo_max - r.placebo_min, 0.7, color="#e5e5e5", lw=0))
    ax.plot([r.dev_sorted_lo, r.dev_sorted_hi], [i - 0.12, i - 0.12], color="#c0392b", lw=1)
    ax.plot(r.dev_sorted, i - 0.12, "o", color="#c0392b", ms=3.8)
    ax.plot(r.dev_own_unsorted, i, "D", color="#7f8c8d", ms=3.4, mfc="white", mew=1)
    if not np.isnan(r.log2_rc):
        ax.plot([r.t_lo, r.t_hi], [i + 0.17, i + 0.17], color="#2c7fb8", lw=1)
        ax.plot(r.log2_rc, i + 0.17, "^", color="#2c7fb8", ms=3.8)
ax.axvline(-1, ls="--", color="#c0392b", lw=0.8)
ax.axvline(0, ls=":", color="black", lw=0.7)
ax.set_yticks(range(len(k)))
ax.set_yticklabels(k.label, fontsize=6)
ax.set_ylim(len(k) - 0.5, -0.6)
ax.set_xlabel("log2 deviation (frontal, 10x)")
ax.set_title("c  Against the pool, beside the paired result", loc="left", fontsize=8)
ax.legend(handles=[Line2D([], [], color="#c0392b", marker="o", lw=1, label="NeuN-sorted vs 3 unsorted studies"),
                   Line2D([], [], ls="", marker="D", mfc="white", color="#7f8c8d",
                          label="GSE263468's own unsorted vs the same studies"),
                   plt.Rectangle((0, 0), 1, 1, color="#e5e5e5", label="placebo range (each study vs the other two)"),
                   Line2D([], [], color="#2c7fb8", marker="^", lw=1, label="paired estimate (b), log2")],
          loc="upper center", bbox_to_anchor=(0.45, -0.1), ncol=1, fontsize=5.5, frameon=False)

# ---- d: by pathology group ---------------------------------------------------------------------------
ax = fig.add_subplot(gs[1, 1])
pa = num(read_tsv(DATA / "f5/pathology_subclass_10x_cus_g300.tsv"), ["log2_rc", "t_lo", "t_hi", "n_donors", "q_bh"])
subs = ["Chandelier", "Sncg", "Pax6", "Vip", "Sst", "Pvalb"]
groups = [("low", "#74a9cf"), ("intermediate", "#2b8cbe"), ("high", "#023858")]
for i, s in enumerate(subs):
    for gi, (g, col) in enumerate(groups):
        r = pa[(pa.label == s) & (pa.pathology_group == g)]
        if r.empty:
            continue
        r = r.iloc[0]
        y = i + (gi - 1) * 0.25
        ax.plot([2 ** r.t_lo, 2 ** r.t_hi], [y, y], color=col, lw=1)
        ax.plot(2 ** r.log2_rc, y, "o", color=col, ms=3.6)
    q = pa[(pa.label == s) & (pa.pathology_group == "high_minus_low")]
    if not q.empty:
        ax.text(2.05, i, f"q = {q.iloc[0].q_bh:.2f}", fontsize=5.5, va="center", color="#555555")
ax.axvline(0.5, ls="--", color="#c0392b", lw=0.8)
ax.axvline(1, ls=":", color="black", lw=0.7)
ax.set_xscale("log", base=2)
ax.set_xticks([0.125, 0.25, 0.5, 1, 2])
ax.set_xticklabels(["0.125", "0.25", "0.5", "1", "2"])
ax.set_xlim(0.1, 2.0)
ax.set_yticks(range(len(subs)))
ax.set_yticklabels(subs, fontsize=6.5)
ax.set_ylim(len(subs) - 0.5, -0.6)
ax.set_xlabel("relative capture (log scale); right: q, high vs low (BH)")
ax.set_title("d  By pathology group (10x; estimate only)", loc="left", fontsize=8)
ax.legend(handles=[Line2D([], [], color=c, marker="o", lw=1, label=f"{g} (n donors: {n})")
                   for (g, c), n in zip(groups, [7, 6, 8])],
          loc="upper center", bbox_to_anchor=(0.45, -0.1), ncol=1, fontsize=5.5, frameon=False)
save(fig, "fig5_positive_test")
