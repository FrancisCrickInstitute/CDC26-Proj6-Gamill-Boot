"""Figure 4: the negative sort test (F3), GSE263468's NeuN-sorted fraction (259,454 nuclei, 46 donors).

a. Composition: the share of the sorted nuclei each labelling places in each non-neuronal class (stacked),
   with the nuclei it does not place written beside the bar.
b. Off-target share (all ten non-neuronal classes together) with the Korn-Graubard interval (primary) and the
   Wilson interval on the same effective sample size, all chemistries, 10x and Drop-seq.
c. Within-donor ratio of the sorted to the unsorted off-target share: one point per donor (41 donors with both
   fractions), the geometric mean with its 95% t interval, and the tenfold positive-control line.
d. Per-cell marker statuses (spec 6.4, F7's evidence) of the off-target calls, each labelling taken as primary:
   confirmed single nuclei, hybrids, unsupported calls, as % of the sorted nuclei; Korn-Graubard interval on confirmed.
e. RBFOX3 (NeuN) by status: share of nuclei with any RBFOX3 count (Korn-Graubard 95%), against the share expected if
   they carried RBFOX3 at the sorted neurons' rate at their own depth.

Denominator: every deposited nucleus. All on A13's class tables. Reads data/f3/offtarget_share.tsv,
neun_sorted_composition.tsv, ratio_by_donor.tsv, status_counts.tsv, rbfox3_by_status.tsv (F3's tidy tables).
"""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

from _common import CLASS_COLOUR, CLASS_NAME, DATA, num, read_tsv, save

LABS = [("cus", "Custom team, curated"), ("fab", "fable5.1, curated"), ("cla", "clawbio, curated"),
        ("cus_mmc", "Custom team, MapMyCells"), ("az", "Ours: Azimuth"), ("f2_mmc", "Ours: MapMyCells (F2)"),
        ("author", "Authors (comparator)")]
LABS_B = LABS[:3] + [("cus+f2", "Custom curated + F2 for QC-dropped"), ("fab+f2", "fable5.1 + F2 for QC-dropped"),
                     ("cla+f2", "clawbio + F2 for QC-dropped")] + LABS[3:]
OFF = ["astrocyte", "oligodendrocyte", "oligodendrocyte_precursor", "microglia", "other_myeloid", "lymphoid",
       "endothelial", "mural", "fibroblast", "ependymal"]

comp = num(read_tsv(DATA / "f3/neun_sorted_composition.tsv"), ["n_events", "n_cells", "estimate"])
comp = comp[(comp.denominator == "all") & (comp.stratum == "all")]
off = num(read_tsv(DATA / "f3/offtarget_share.tsv"),
          ["estimate", "kg_lo", "kg_hi", "wilson_lo", "wilson_hi", "ratio", "ratio_lo", "ratio_hi", "n_events"])
off = off[off.denominator == "all"]
rd = num(read_tsv(DATA / "f3/ratio_by_donor.tsv"), ["ratio", "n_sorted", "n_unsorted", "share_sorted"])
rd = rd[(rd.denominator == "all") & (rd.stratum == "all")]

fig = plt.figure(figsize=(7.4, 13.0))
gs = fig.add_gridspec(4, 2, height_ratios=[1.0, 1.15, 1.0, 0.95], hspace=0.62, wspace=0.75)

# ---- a: composition --------------------------------------------------------------------------------
ax = fig.add_subplot(gs[0, :])
for i, (lab, name) in enumerate(LABS):
    d = comp[comp.labelling == lab].set_index("class_or_category")
    left = 0.0
    for c in OFF:
        v = 100 * d.estimate.get(c, 0.0)
        if v > 0:
            ax.barh(i, v, left=left, color=CLASS_COLOUR[c], height=0.65, lw=0)
            left += v
    tot = 100 * d.estimate.get("off_target", 0.0)
    notes = []
    for cat, word in [("not_in_object", "removed by QC"), ("outside_vocabulary", "outside the classes"),
                      ("unplaced", "unplaced")]:
        v = 100 * d.estimate.get(cat, 0.0)
        if v >= 0.005:
            notes.append(f"{word} {v:.1f}%" if v >= 0.1 else f"{word} {v:.2f}%")
    ax.text(left + 0.03, i, f"{tot:.2f}%" + (f"   ({'; '.join(notes)})" if notes else ""), va="center", fontsize=6)
ax.set_yticks(range(len(LABS)))
ax.set_yticklabels([n for _, n in LABS], fontsize=6.5)
ax.set_ylim(len(LABS) - 0.5, -0.6)
ax.set_xlim(0, 3.3)
ax.set_xlabel("share of the 259,454 NeuN-sorted nuclei placed in a non-neuronal class (%)")
ax.set_title("a  What the NeuN-sorted fraction contains besides neurons, by labelling", loc="left", fontsize=8)
ax.legend(handles=[Patch(color=CLASS_COLOUR[c], label=CLASS_NAME[c].replace(" (incl. VLMC)", "")) for c in OFF],
          ncol=5, fontsize=5.5, frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.22))

# ---- b: off-target share with intervals --------------------------------------------------------------
ax = fig.add_subplot(gs[1, :])
STRATA = [("all", "all chemistries (46 donors)", "o", 0.0, "#222222"), ("10x", "10x (25 donors)", "s", -0.22, "#2c7fb8"),
          ("dropseq", "Drop-seq (37 donors)", "^", 0.22, "#e08214")]
for i, (lab, name) in enumerate(LABS_B):
    for st, _, mk, dy, col in STRATA:
        r = off[(off.labelling == lab) & (off.stratum == st)]
        if r.empty:
            continue
        r = r.iloc[0]
        y = i + dy
        ax.plot([100 * r.kg_lo, 100 * r.kg_hi], [y, y], color=col, lw=2.6, alpha=0.45, solid_capstyle="butt")
        ax.plot([100 * r.wilson_lo, 100 * r.wilson_hi], [y + 0.08, y + 0.08], color=col, lw=0.7)
        ax.plot(100 * r.estimate, y, mk, color=col, ms=3.6)
ax.axvline(0.856, color="#999999", ls=":", lw=0.8)
ax.set_yticks(range(len(LABS_B)))
ax.set_yticklabels([n for _, n in LABS_B], fontsize=6.5)
ax.set_ylim(len(LABS_B) - 0.5, -0.6)
ax.set_xlabel("off-target share of NeuN-sorted nuclei (%), 95% Korn-Graubard (thick) and Wilson (thin) intervals")
ax.set_title("b  Off-target share with intervals over donors", loc="left", fontsize=8)
ax.legend(handles=[Line2D([], [], ls="", marker=mk, color=col, label=lab) for _, lab, mk, _, col in STRATA]
          + [Line2D([], [], ls=":", color="#999999", label="authors' own labels, all chemistries")],
          fontsize=6, frameon=False, loc="upper right")

# ---- c: within-donor ratio -------------------------------------------------------------------------
ax = fig.add_subplot(gs[2, :])
rng = np.random.default_rng(0)
for i, (lab, name) in enumerate(LABS):
    d = rd[rd.labelling == lab]
    jit = rng.uniform(-0.18, 0.18, len(d))
    ax.scatter(d.ratio, i + jit, s=6, color="#888888", alpha=0.6, lw=0)
    d91 = d[d.donor.str.endswith("_D91")]
    if not d91.empty:
        ax.scatter(d91.ratio, [i] * len(d91), s=14, facecolor="none", edgecolor="#c0392b", lw=0.9)
    r = off[(off.labelling == lab) & (off.stratum == "all")].iloc[0]
    ax.plot([r.ratio_lo, r.ratio_hi], [i - 0.3, i - 0.3], color="black", lw=1.4)
    ax.plot(r.ratio, i - 0.3, "D", color="black", ms=3.5)
    ax.text(1.6, i, f"{r.ratio:.3f} ({r.ratio_lo:.3f} to {r.ratio_hi:.3f})", va="center", fontsize=5.8)
ax.axvline(0.1, color="#c0392b", ls="--", lw=0.8)
ax.text(0.105, -0.55, "tenfold line", color="#c0392b", fontsize=6)
ax.set_xscale("log")
ax.set_xlim(0.001, 1.5)
ax.set_yticks(range(len(LABS)))
ax.set_yticklabels([n for _, n in LABS], fontsize=6.5)
ax.set_ylim(len(LABS) - 0.5, -0.8)
ax.set_xlabel("within-donor ratio, sorted to unsorted off-target share (log scale; 41 donors)")
ax.set_title("c  How strongly the sort removed non-neurons, donor by donor", loc="left", fontsize=8)
ax.legend(handles=[Line2D([], [], ls="", marker="o", color="#888888", ms=3, label="one donor"),
                   Line2D([], [], ls="", marker="o", mfc="none", mec="#c0392b", label="donor D91"),
                   Line2D([], [], color="black", marker="D", ms=3.5, lw=1.4,
                          label="geometric mean, 95% t interval (value at right)")],
          fontsize=6, frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=3)

# ---- d: per-cell marker statuses -------------------------------------------------------------------
sc = num(read_tsv(DATA / "f3/status_counts.tsv"), ["estimate", "kg_lo", "kg_hi", "n_events"])
sc = sc[(sc.fraction == "neun_sorted") & (sc.denominator == "all") & (sc.stratum == "all")
        & (sc["class"] == "all_classes") & (sc.reference == "internal_GSE263468") & (sc.quantiles == "q05_95")]
ax = fig.add_subplot(gs[3, 0])
ST = [("confirmed", "confirmed single nucleus", "#2c7fb8"), ("hybrid", "hybrid", "#fdae61"),
      ("unsupported", "unsupported call", "#d7191c")]
for i, (lab, name) in enumerate(LABS):
    d = sc[sc.labelling == lab].set_index("status")
    left = 0.0
    for st, _, col in ST:
        v = 100 * d.estimate.get(st, 0.0)
        ax.barh(i, v, left=left, color=col, height=0.6, lw=0)
        left += v
    c = d.loc["confirmed"]
    ax.plot([100 * c.kg_lo, 100 * c.kg_hi], [i + 0.38, i + 0.38], color="#2c7fb8", lw=1)
ax.set_yticks(range(len(LABS)))
ax.set_yticklabels([n for _, n in LABS], fontsize=6)
ax.set_ylim(len(LABS) - 0.4, -0.6)
ax.set_xlabel("% of NeuN-sorted nuclei", fontsize=7)
ax.set_title("d  Marker evidence per nucleus (each labelling primary)", loc="left", fontsize=8)
ax.legend(handles=[Patch(color=c, label=n) for _, n, c in ST]
          + [Line2D([], [], color="#2c7fb8", lw=1, label="confirmed: 95% KG interval")],
          fontsize=5.5, frameon=False, loc="upper center", bbox_to_anchor=(0.4, -0.2), ncol=2)

# ---- e: RBFOX3 by status ---------------------------------------------------------------------------
rb = num(read_tsv(DATA / "f3/rbfox3_by_status.tsv"),
         ["share_detected", "kg_lo", "kg_hi", "expected_share_at_neuron_rate", "n"])
rb = rb[(rb.stratum == "all") & (rb["class"] == "all_classes")]
ROWS = [("cus", "neun_sorted", "on_target", "sorted neurons (custom curated)"),
        ("cus", "neun_sorted", "confirmed", "sorted, confirmed off-target"),
        ("cus", "neun_sorted", "hybrid", "sorted, hybrid"),
        ("f2_mmc", "neun_sorted", "unsupported", "sorted, unsupported (F2 primary)"),
        ("cus", "unsorted", "confirmed", "unsorted, confirmed glia (reference)")]
ax = fig.add_subplot(gs[3, 1])
for i, (lab, frac, st, name) in enumerate(ROWS):
    r = rb[(rb.labelling == lab) & (rb.fraction == frac) & (rb.status == st)].iloc[0]
    col = "#3b6fb6" if st == "on_target" else ("#d7191c" if st == "unsupported" else "#555555")
    ax.barh(i, 100 * r.share_detected, color=col, alpha=0.35, height=0.6, lw=0)
    ax.plot([100 * r.kg_lo, 100 * r.kg_hi], [i, i], color=col, lw=1.2)
    if st != "on_target":
        ax.plot(100 * r.expected_share_at_neuron_rate, i, "|", color="black", ms=9, mew=1.3)
    xt = 100 * max(r.kg_hi, r.expected_share_at_neuron_rate if st != "on_target" else 0) + 2
    ax.text(xt, i, f"{100 * r.share_detected:.1f}% (n = {int(r.n):,})", va="center", fontsize=5.5)
ax.set_yticks(range(len(ROWS)))
ax.set_yticklabels([n for *_, n in ROWS], fontsize=6)
ax.set_ylim(len(ROWS) - 0.5, -0.6)
ax.set_xlim(0, 125)
ax.set_xlabel("% with any RBFOX3 count (KG 95%)", fontsize=7)
ax.set_title("e  RBFOX3 (NeuN) by status", loc="left", fontsize=8)
ax.legend(handles=[Line2D([], [], ls="", marker="|", color="black", ms=9, mew=1.3,
                          label="expected if RBFOX3 like neurons, at their depth")],
          fontsize=5.5, frameon=False, loc="upper center", bbox_to_anchor=(0.3, -0.2))
save(fig, "fig4_negative_test")
