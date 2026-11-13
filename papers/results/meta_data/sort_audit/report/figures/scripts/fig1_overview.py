"""Figure 1: which labellings exist for which cells.

Rows: the seven studies, GSE263468 split into its NeuN-sorted and unsorted fractions.
Columns: the authors, the four team labellings, and ours.
Shading and number: share of the deposited nuclei given one of the twelve broad classes.

Reads: data/f4/source_coverage.tsv (whole studies), data/f4/cell_accounting_vs_authors.tsv
(GSE263468 by fraction; the authors give every GSE263468 nucleus a class, so a labelling's
"absent" and "outside vocabulary / unplaced" statuses are exactly the nuclei it does not place).
"""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

from _common import CLASSES, DATA, LABELLINGS, SHORT, num, read_tsv, save

cov = num(read_tsv(DATA / "f4/source_coverage.tsv"), ["n_cells"] + CLASSES)
acc = num(read_tsv(DATA / "f4/cell_accounting_vs_authors.tsv"), ["n_cells", "n_subset_cells"])

COLS = ["authors"] + LABELLINGS
ROWS = [
    ("GSE263468", "neun_sorted", "GSE263468  NeuN-sorted", "NeuN-sorted"),
    ("GSE263468", "unsorted", "GSE263468  unsorted", "unsorted"),
    ("GSE327289", None, "GSE327289", "depletion-sorted"),
    ("GSE243292", None, "GSE243292", "unsorted"),
    ("GSE303823", None, "GSE303823", "unsorted"),
    ("GSE284141", None, "GSE284141", "unsorted"),
    ("GSE138852", None, "GSE138852", "unsorted"),
    ("GSE287652", None, "GSE287652", "unsorted (DNA dye only)"),
]
SORT_COLOUR = {"NeuN-sorted": "#c0392b", "depletion-sorted": "#e67e22", "unsorted": "#7f8c8d",
               "unsorted (DNA dye only)": "#7f8c8d"}
NOT_RUN = {("azimuth", s) for s in ["GSE327289", "GSE138852", "GSE287652"]} | {
    ("f2_mmc", s) for s in ["GSE327289", "GSE138852", "GSE287652", "GSE243292", "GSE303823", "GSE284141"]}


def placed_share(study, fraction, lab):
    """Return (share placed in one of the twelve classes, n deposited) or (None, n) if not run."""
    if fraction is None:
        r = cov[(cov.study == study) & (cov.source == lab)].iloc[0]
        n = r.n_cells
        if (lab, study) in NOT_RUN:
            return None, n
        return r[CLASSES].sum() / n, n
    sub = acc[(acc.study == study) & (acc.subset == f"fraction={fraction}")]
    n = sub.n_subset_cells.iloc[0]
    if lab == "authors":
        return 1.0, n  # authors place every GSE263468 nucleus (source_coverage: 0 outside, 0 absent)
    s = sub[sub.labelling == lab]
    lost = s[s.status.isin([f"absent_from_{lab}", f"outside_vocabulary_{lab}"])].n_cells.sum()
    return 1 - lost / n, n


mat = np.full((len(ROWS), len(COLS)), np.nan)
ns = []
for i, (study, frac, _, _) in enumerate(ROWS):
    for j, lab in enumerate(COLS):
        v, n = placed_share(study, frac, lab)
        mat[i, j] = np.nan if v is None else v
    ns.append(int(n))

fig, ax = plt.subplots(figsize=(7.2, 3.6))
cmap = plt.get_cmap("Blues")
for i in range(len(ROWS)):
    for j in range(len(COLS)):
        v = mat[i, j]
        if np.isnan(v):
            ax.add_patch(Rectangle((j, i), 1, 1, facecolor="#f2f2f2", edgecolor="white", hatch="///", lw=0))
            ax.text(j + 0.5, i + 0.5, "not run", ha="center", va="center", fontsize=6, color="#888888")
        else:
            ax.add_patch(Rectangle((j, i), 1, 1, facecolor=cmap(0.15 + 0.85 * v), edgecolor="white", lw=1.5))
            ax.text(j + 0.5, i + 0.5, f"{100 * v:.0f}%" if v < 0.995 or v == 1 else f"{100 * v:.1f}%",
                    ha="center", va="center", fontsize=7, color="white" if v > 0.6 else "black")
ax.set_xlim(0, len(COLS))
ax.set_ylim(len(ROWS), 0)
ax.set_xticks(np.arange(len(COLS)) + 0.5)
ax.set_xticklabels([SHORT[c] for c in COLS], fontsize=7)
ax.xaxis.tick_top()
ax.set_yticks(np.arange(len(ROWS)) + 0.5)
ax.set_yticklabels([f"{r[2]}  (n = {n:,})" for r, n in zip(ROWS, ns)], fontsize=7)
for i, r in enumerate(ROWS):
    ax.add_patch(Rectangle((-0.1, i + 0.1), 0.07, 0.8, facecolor=SORT_COLOUR[r[3]], clip_on=False, lw=0))
for s in ["top", "right", "left", "bottom"]:
    ax.spines[s].set_visible(False)
ax.tick_params(length=0)
ax.tick_params(axis="y", pad=12)
ax.axvline(1, color="black", lw=0.8)
ax.axvline(5, color="black", lw=0.8)
ax.text(3, len(ROWS) + 0.55, "teams (could see the sort column; primary)", ha="center", fontsize=7)
ax.text(6, len(ROWS) + 0.55, "ours (no metadata)", ha="center", fontsize=7)
handles = [Rectangle((0, 0), 1, 1, facecolor=SORT_COLOUR[k]) for k in ["NeuN-sorted", "depletion-sorted", "unsorted"]]
ax.legend(handles, ["NeuN-sorted", "depletion-sorted", "unsorted"], loc="upper left",
          bbox_to_anchor=(1.01, 1.0), frameon=False, title="Fraction", title_fontsize=7)
save(fig, "fig1_overview")
