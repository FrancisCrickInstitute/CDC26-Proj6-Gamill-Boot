"""Figure 3: per-class Jaccard index against the authors' broad classes, per study and labelling.

Cells both sides place in a class (F4's "both labelled" denominator), whole study. For each class that the
authors and the labelling both use: the estimate (marker), the Wilson interval on the design-adjusted
effective sample size (thick bar, F4's primary interval) and the delete-one-donor jackknife interval (thin
line). Classes whose union is under 30 cells are suppressed by F4 and not drawn. Dashed line: the 0.75
verdict threshold fixed in advance.

Reads: data/f4/per_class_jaccard_vs_authors.tsv.
"""
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

from _common import (CLASS_NAME, CLASSES, COLOUR, DATA, LABEL_NAME, LABELLINGS, STUDIES_WITH_AUTHOR_CLASSES,
                     num, read_tsv, save)

pj = read_tsv(DATA / "f4/per_class_jaccard_vs_authors.tsv")
pj = pj[(pj.subset == "all") & (pj.denominator == "both_labelled") & (pj.in_shared_set == "True")
        & (pj.suppressed == "False") & pj.labelling.isin(LABELLINGS)]
pj = num(pj, ["jaccard", "wilson_lo", "wilson_hi", "jk_lo", "jk_hi", "n_union", "n_donors"])
MARK = {"concordant": dict(marker="o", fill=True), "inconclusive": dict(marker="o", fill=False),
        "discordant": dict(marker="X", fill=True)}

fig, axes = plt.subplots(3, 2, figsize=(7.4, 11.0))
for ax, study in zip(axes.flat, STUDIES_WITH_AUTHOR_CLASSES):
    d = pj[pj.study == study]
    classes = [c for c in CLASSES if c in set(d["class"])]
    labs = [lab for lab in LABELLINGS if lab in set(d.labelling)]
    step = len(labs) + 1.2
    yt = []
    for ci, c in enumerate(classes):
        base = ci * step
        yt.append(base + (len(labs) - 1) / 2)
        if ci % 2 == 0:
            ax.axhspan(base - 0.6, base + len(labs) - 0.4, color="#f4f4f4", zorder=0)
        for li, lab in enumerate(labs):
            r = d[(d["class"] == c) & (d.labelling == lab)]
            if r.empty:
                continue
            r = r.iloc[0]
            y = base + li
            col = COLOUR[lab]
            ax.plot([r.wilson_lo, r.wilson_hi], [y, y], color=col, lw=3.2, alpha=0.45, solid_capstyle="butt")
            ax.plot([r.jk_lo, r.jk_hi], [y + 0.28, y + 0.28], color=col, lw=0.8)
            m = MARK.get(r.verdict, MARK["inconclusive"])
            ax.plot(r.jaccard, y, m["marker"], ms=3.6, mec=col, mfc=col if m["fill"] else "white", mew=0.9)
    ax.axvline(0.75, ls="--", color="black", lw=0.7)
    ax.set_xlim(-0.02, 1.02)
    ax.set_ylim(len(classes) * step - 0.8, -1.0)
    ax.set_yticks(yt)
    ax.set_yticklabels([CLASS_NAME[c].replace(" (incl. VLMC)", "") for c in classes], fontsize=6.5)
    ax.tick_params(axis="y", length=0)
    nd = int(d.n_donors.max()) if len(d) else 0
    unit = "libraries" if study == "GSE138852" else "donors"
    ax.set_title(f"{study} ({nd} {unit})", fontsize=8)
    ax.set_xlabel("Jaccard index with the authors' class")
handles = [Line2D([], [], color=COLOUR[lab], lw=3, alpha=0.6, label=LABEL_NAME[lab]) for lab in LABELLINGS]
handles += [Line2D([], [], color="grey", lw=3.2, alpha=0.45, label="Wilson interval (n_eff; primary)"),
            Line2D([], [], color="grey", lw=0.8, label="jackknife interval (donors)"),
            Line2D([], [], ls="", marker="o", color="grey", label="concordant (Wilson > 0.75)"),
            Line2D([], [], ls="", marker="o", mfc="white", color="grey", label="inconclusive (spans 0.75)"),
            Line2D([], [], ls="", marker="X", color="grey", label="discordant (Wilson < 0.75)")]
fig.legend(handles=handles, loc="lower center", ncol=3, frameon=False, fontsize=6.5, bbox_to_anchor=(0.5, -0.005))
fig.tight_layout(rect=(0, 0.07, 1, 1))
save(fig, "fig3_jaccard_forest")
