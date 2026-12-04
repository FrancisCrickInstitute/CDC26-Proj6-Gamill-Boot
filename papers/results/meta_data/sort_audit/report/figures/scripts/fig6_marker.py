"""Figure 6: the gate's marker, RBFOX3 (the NeuN transcript), from F6. Three files:

6a  RBFOX3 by broad class, unsorted nuclei: share of nuclei with any RBFOX3 at a common depth of 1,000 counts and
    the fold below all neurons, one point per study (10x sources, custom team's labels read through A13), with the
    chandelier subclass beside the classes. Reads data/f6/rbfox3_by_class.tsv, rbfox3_by_subtype.tsv.
6b  RBFOX3 score per neuronal subclass (unsorted nuclei) against F5's log2 relative capture (paired, 10x), with
    F6's prespecified rank test in the corner. Reads data/f6/rbfox3_by_subtype.tsv, rbfox3_vs_capture.tsv and
    data/f5/headline_paired_subclass.tsv (log2 capture and its 95% t interval, log2 scale).
6c  GSE263468, NeuN-sorted against unsorted nuclei of the same donors: donor-paired mean log2 ratio of RBFOX3 per
    neuronal subclass and per glial class, 95% t interval. Reads data/f6/rbfox3_sorted_vs_unsorted.tsv.
No statistic is computed here; every number drawn is in the files.
"""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D

from _common import CLASS_COLOUR, CLASS_NAME, DATA, num, read_tsv, save

SRC10X = ["GSE263468_unsorted_10x", "GSE243292", "GSE303823", "GSE284141", "GSE138852", "GSE287652"]
SRC_MARK = dict(zip(SRC10X, ["o", "s", "^", "D", "v", "P"]))

# ---- 6a: by class ----------------------------------------------------------------------------------
bc = num(read_tsv(DATA / "f6/rbfox3_by_class.tsv"), ["n_cells", "detect_at_1000", "fold_below_all_neurons"])
bc = bc[(bc.labelling == "class_custom") & bc.source.isin(SRC10X) & (bc.assessable == "True")]
sub = num(read_tsv(DATA / "f6/rbfox3_by_subtype.tsv"), [])
ORDER = ["excitatory_neuron", "inhibitory_neuron", "CHANDELIER", "endothelial", "mural", "microglia", "astrocyte",
         "oligodendrocyte", "oligodendrocyte_precursor", "ependymal"]
fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.9), sharey=True)
for k, (ax, col, xl) in enumerate([(axes[0], "detect_at_1000", "nuclei with any RBFOX3 count at 1,000 counts (%)"),
                                   (axes[1], "fold_below_all_neurons", "RBFOX3 fold below all neurons (pooled CPM)")]):
    for i, c in enumerate(ORDER):
        if c == "CHANDELIER":
            if col != "detect_at_1000":
                continue
            r = sub[sub.subtype == "Chandelier"].iloc[0]
            vals = []
            for src, colname in [("GSE263468_unsorted_10x", "detect_at_1000_U263_frontal10x"),
                                 ("GSE243292", "detect_at_1000_U243292"), ("GSE303823", "detect_at_1000_U303823"),
                                 ("GSE284141", "detect_at_1000_U284141")]:
                v = float(r[colname]) * 100
                vals.append(v)
                ax.plot(v, i, SRC_MARK[src], color="#d1495b", ms=4, mfc="white", mew=1)
            ax.plot([np.median(vals)] * 2, [i - 0.3, i + 0.3], color="#d1495b", lw=2)
            continue
        d = bc[bc["class"] == c]
        colr = CLASS_COLOUR.get(c, "#999999")
        vals = []
        for _, r in d.iterrows():
            v = r[col] * (100 if col == "detect_at_1000" else 1)
            if not np.isfinite(v) or v <= 0:
                continue
            vals.append(v)
            ax.plot(v, i, SRC_MARK[r.source], color=colr, ms=4, mfc="white", mew=1)
        if vals:
            ax.plot([np.median(vals)] * 2, [i - 0.3, i + 0.3], color=colr, lw=2)
    ax.set_xscale("log")
    ax.set_xlabel(xl, fontsize=7)
    if k == 1:
        ax.axvline(1, color="black", ls=":", lw=0.7)
ax0 = axes[0]
ax0.set_yticks(range(len(ORDER)))
ax0.set_yticklabels(["Chandelier (neuronal subclass)" if c == "CHANDELIER" else CLASS_NAME[c] for c in ORDER],
                    fontsize=6.5)
ax0.set_ylim(len(ORDER) - 0.5, -0.6)
ax0.axhspan(1.5, 2.5, color="#fbe9ec", zorder=0)
axes[1].axhspan(1.5, 2.5, color="#fbe9ec", zorder=0)
axes[1].text(1.05, 2, "fold vs all neurons not tabulated\nfor subclasses (see 6b)", fontsize=5.5, va="center",
             color="#888888")
fig.legend(handles=[Line2D([], [], ls="", marker=m, color="#555555", mfc="white", label=s.replace("_unsorted_10x",
           " unsorted 10x")) for s, m in SRC_MARK.items()] + [Line2D([], [], color="#555555", lw=2, label="median")],
           loc="lower center", ncol=7, fontsize=6, frameon=False, bbox_to_anchor=(0.5, -0.03))
fig.suptitle("RBFOX3 (NeuN) transcript by broad class, unsorted nuclei, custom team's labels (A13 classes)", fontsize=8)
fig.tight_layout(rect=(0, 0.06, 1, 0.96))
save(fig, "fig6a_rbfox3_by_class")

# ---- 6b: RBFOX3 against capture --------------------------------------------------------------------
rb = num(read_tsv(DATA / "f6/rbfox3_by_subtype.tsv"), ["score_median_centred_log2cpm", "score_min", "score_max"])
# F5's capture, all on the log2 scale, straight from F5's own table (F6's copy holds the interval on the ratio scale)
h = num(read_tsv(DATA / "f5/headline_paired_subclass.tsv"), ["log2_rc", "t_lo", "t_hi"])
h = h[(h.source == "cus") & (h.qc == "g300") & (h.stratum == "10x")].set_index("label")
h = h.rename(columns={"log2_rc": "f5_log2_rc", "t_lo": "f5_t_lo", "t_hi": "f5_t_hi", "verdict": "f5_verdict"})
d = rb.set_index("subtype").join(h[["f5_log2_rc", "f5_t_lo", "f5_t_hi", "f5_verdict"]])
ok = d.dropna(subset=["f5_log2_rc"])
assert ((ok.f5_t_lo <= ok.f5_log2_rc) & (ok.f5_log2_rc <= ok.f5_t_hi)).all(), "capture interval does not span its point"
test = read_tsv(DATA / "f6/rbfox3_vs_capture.tsv")
def stat(subset, statistic="spearman", pred="prespecified_score"):
    r = test[(test.predictor == pred) & (test.subset == subset) & (test.statistic == statistic)].iloc[0]
    return float(r.estimate), float(r.perm_p_one_sided)
rho_all, p_all = stat("all_assessable")
rho_wo, p_wo = stat("without_Chandelier")
fig, ax = plt.subplots(figsize=(5.4, 4.3))
ax.axhspan(-1, 1, color="#eef3f8", zorder=0)
ax.axhline(-1, ls="--", color="#c0392b", lw=0.8, zorder=1)
ax.axhline(0, ls=":", color="black", lw=0.7, zorder=1)
ax.text(-3.45, -0.97, "twofold margin (relative capture 0.5)", color="#c0392b", fontsize=6, va="bottom")
for name, r in d.iterrows():
    if not np.isfinite(r.f5_log2_rc):  # Sst Chodl: capture not assessable (F5)
        continue
    col = "#d1495b" if r.broad == "inhibitory_neuron" else "#3b6fb6"
    x = r.score_median_centred_log2cpm
    ax.plot([r.score_min, r.score_max], [r.f5_log2_rc] * 2, color=col, lw=0.7, alpha=0.7, zorder=2)
    ax.plot([x, x], [r.f5_t_lo, r.f5_t_hi], color=col, lw=0.9, zorder=2)
    ax.plot(x, r.f5_log2_rc, "o", color=col, ms=4.2, mfc=col if r.f5_verdict == "depleted" else "white", mew=1,
            zorder=3)
    if name in ("Chandelier", "Pvalb"):
        off = (6, 4) if name == "Chandelier" else (-120, 28)
        ax.annotate(f"{name}\nRBFOX3 {x:+.2f}, capture log2 {r.f5_log2_rc:+.2f}", (x, r.f5_log2_rc), fontsize=6.3,
                    xytext=off, textcoords="offset points", weight="bold",
                    arrowprops=None if name == "Chandelier" else dict(arrowstyle="-", color="#888888", lw=0.5))
    elif r.broad == "inhibitory_neuron":
        ax.annotate(name, (x, r.f5_log2_rc), fontsize=5.5, xytext=(4, -7), textcoords="offset points",
                    color="#555555")
ax.text(0.98, 0.04, f"prespecified rank test (F6), 17 subclasses:\nSpearman {rho_all:.2f}, one-sided permutation "
        f"p = {p_all:.3f}\nwithout chandelier: {rho_wo:.2f} (p = {p_wo:.2f})", transform=ax.transAxes, ha="right",
        va="bottom", fontsize=6, bbox=dict(facecolor="white", edgecolor="#cccccc", lw=0.5))
ax.set_xlim(-3.5, 1.0)
ax.set_ylim(-2.2, 1.2)
ax.set_xlabel("RBFOX3 in unsorted nuclei (log2 CPM, centred on the mean neuronal subclass; F6)")
ax.set_ylabel("log2 relative capture by the NeuN sort (10x, paired; F5)")
ax.legend(handles=[Line2D([], [], ls="", marker="o", color="#3b6fb6", mfc="white", label="excitatory subclass"),
                   Line2D([], [], ls="", marker="o", color="#d1495b", mfc="white", label="inhibitory subclass"),
                   Line2D([], [], ls="", marker="o", color="#d1495b", label="depleted (F5 verdict)")],
          fontsize=6, frameon=False, loc="upper left")
save(fig, "fig6b_rbfox3_vs_capture")

# ---- 6c: sorted against unsorted -------------------------------------------------------------------
sv = num(read_tsv(DATA / "f6/rbfox3_sorted_vs_unsorted.tsv"),
         ["paired_donor_mean_log2_ratio", "paired_t_lo", "paired_t_hi", "n_paired_donors_ge10_both",
          "paired_donors_sorted_higher", "log2_ratio_pooled_sorted_vs_unsorted"])
pv = sv.dropna(subset=["paired_donor_mean_log2_ratio", "paired_t_lo", "paired_t_hi"])
assert ((pv.paired_t_lo <= pv.paired_donor_mean_log2_ratio) & (pv.paired_donor_mean_log2_ratio <= pv.paired_t_hi)).all()
rows = []
s = sv[(sv.labelling == "seaad_subclass") & (sv.n_paired_donors_ge10_both >= 10)].copy()
s = s.sort_values("paired_donor_mean_log2_ratio", ascending=False)
for _, r in s.iterrows():
    rows.append((r.group, r, "#d1495b" if r.group in ("Chandelier", "Pvalb", "Vip", "Sst", "Sncg", "Pax6", "Lamp5",
                                                        "Lamp5 Lhx6") else "#3b6fb6"))
g = sv[(sv.labelling == "class_custom") & (sv.n_paired_donors_ge10_both >= 10)
       & ~sv.group.isin(["excitatory_neuron", "inhibitory_neuron"])]
for _, r in g.iterrows():
    rows.append((CLASS_NAME.get(r.group, r.group) + " (class)", r, CLASS_COLOUR.get(r.group, "#888888")))
fig, ax = plt.subplots(figsize=(5.6, 5.0))
for i, (name, r, col) in enumerate(rows):
    ax.plot([r.paired_t_lo, r.paired_t_hi], [i, i], color=col, lw=1.2)
    ax.plot(r.paired_donor_mean_log2_ratio, i, "o", color=col, ms=4)
    ax.text(3.05, i, f"{int(r.paired_donors_sorted_higher)}/{int(r.n_paired_donors_ge10_both)}", va="center",
            fontsize=5.8, color="#555555")
ax.axvline(0, color="black", ls=":", lw=0.7)
ax.set_xlim(-3.2, 3.6)
ax.set_yticks(range(len(rows)))
ax.set_yticklabels([n for n, _, _ in rows], fontsize=6.3)
ax.set_ylim(len(rows) - 0.5, -0.8)
ax.text(3.05, -0.55, "donors sorted\nhigher / paired", fontsize=5.3, color="#555555", va="bottom")
ax.set_xlabel("RBFOX3, NeuN-sorted vs unsorted nuclei of the same donor: mean log2 ratio (95% t)")
ax.set_title("Within a type, does the sort keep RBFOX3-higher nuclei? (GSE263468, 10x)", fontsize=7.5, loc="left", pad=18)
save(fig, "fig6c_rbfox3_sorted_vs_unsorted")
