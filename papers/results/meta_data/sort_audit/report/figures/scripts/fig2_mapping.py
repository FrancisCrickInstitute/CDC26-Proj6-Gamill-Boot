"""Figure 2: the cell-by-cell mapping.

2a-2d: for each Tier 1 study, a row-normalised heatmap of the authors' labels (rows) against the custom
team's curated labels (`cell_type`; columns), the team labelling that covers most cells and comes first in
F4's "best available" order. Each row sums to 1 over the columns, including the cells the team dropped in QC
or put outside the twelve classes.
2e: GSE263468, alluvial plots from the authors' broad classes to each labelling's broad class.

Reads: data/f4/transitions_author_label.tsv (F4, every authors' label x labelling x value, counts and shares),
data/f1/vocab_to_class.tsv (F1, broad class of each custom `cell_type`, to order the columns).
"""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import PathPatch, Rectangle
from matplotlib.path import Path as MPath

from _common import (CLASS_COLOUR, CLASS_NAME, CLASSES, DATA, LABEL_NAME, LABELLINGS, TIER1, num,
                     read_tsv, save)

tr = num(read_tsv(DATA / "f4/transitions_author_label.tsv"), ["n_cells", "n_author_cells", "share"])
voc = read_tsv(DATA / "f1/vocab_to_class.tsv")
cus_class = dict(zip(voc[(voc.source == "custom") & (voc.column == "cell_type")].value,
                     voc[(voc.source == "custom") & (voc.column == "cell_type")].broad_class))
MISSING_ORDER = ["[missing: outside_vocabulary]", "[missing: unplaced]", "[missing: dropped_by_qc]",
                 "[missing: not_in_object]", "[missing: no_class]", "[missing: no_label]"]
MISSING_NAME = {
    "[missing: outside_vocabulary]": "outside the 12 classes",
    "[missing: unplaced]": "unplaced (Azimuth)",
    "[missing: dropped_by_qc]": "removed by the team's QC",
    "[missing: not_in_object]": "not loaded",
    "[missing: no_class]": "no class",
    "[missing: no_label]": "no label",
}
AUTH_CLASS_ORDER = CLASSES + ["[authors: outside_vocabulary]", "[authors: no_class]", "[authors: dropped_by_qc]",
                              "[authors: no_label]"]

cmap = LinearSegmentedColormap.from_list("w2b", ["#ffffff", "#c6dbef", "#4292c6", "#08306b"])


def heatmap(study, labelling="custom_curated"):
    d = tr[(tr.study == study) & (tr.labelling == labelling) & (tr.source_level == "fine")].copy()
    # rows: authors' labels ordered by broad class, then by size
    rows = (d.groupby(["author_label", "author_class"]).n_author_cells.first().reset_index())
    rows["ci"] = rows.author_class.map(lambda c: AUTH_CLASS_ORDER.index(c) if c in AUTH_CLASS_ORDER else 99)
    rows = rows.sort_values(["ci", "n_author_cells"], ascending=[True, False])
    # columns: the team's labels ordered by broad class, then by size; missing categories last
    cols = d.groupby("labelling_value").n_cells.sum().reset_index()
    cols["cls"] = cols.labelling_value.map(lambda v: cus_class.get(v, ""))
    cols["ci"] = cols.apply(lambda r: (100 + MISSING_ORDER.index(r.labelling_value)) if r.labelling_value in MISSING_ORDER
                            else (CLASSES.index(r.cls) if r.cls in CLASSES else 50), axis=1)
    cols = cols.sort_values(["ci", "n_cells"], ascending=[True, False])
    rlab, clab = list(rows.author_label), list(cols.labelling_value)
    M = np.zeros((len(rlab), len(clab)))
    piv = d.pivot_table(index="author_label", columns="labelling_value", values="share", aggfunc="sum").fillna(0)
    for i, r in enumerate(rlab):
        for j, c in enumerate(clab):
            M[i, j] = piv.loc[r, c] if (r in piv.index and c in piv.columns) else 0
    h = max(2.6, 0.15 * len(rlab) + 1.9)
    w = max(4.5, 0.2 * len(clab) + 3.4)
    fig, ax = plt.subplots(figsize=(w, h))
    ax.imshow(M, aspect="auto", cmap=cmap, vmin=0, vmax=1, interpolation="nearest")
    ax.set_xticks(range(len(clab)))
    ax.set_xticklabels([MISSING_NAME.get(c, c) for c in clab], rotation=60, ha="right", fontsize=6)
    ax.set_yticks(range(len(rlab)))
    ns = list(rows.n_author_cells.astype(int))
    ax.set_yticklabels([f"{(r if r else '(not in the authors’ object)')[:38]}  ({n:,})" for r, n in zip(rlab, ns)],
                       fontsize=5.5 if len(rlab) > 30 else 6.5)
    for j, c in enumerate(clab):  # class colour strip above the columns
        colr = "#bbbbbb" if c in MISSING_ORDER else CLASS_COLOUR.get(cus_class.get(c, ""), "#bbbbbb")
        ax.add_patch(Rectangle((j - 0.5, 1.008), 1, 0.022, color=colr, clip_on=False,
                               transform=ax.get_xaxis_transform()))
    for i, r in enumerate(rlab):  # class colour strip beside the rows
        colr = CLASS_COLOUR.get(rows.author_class.iloc[i], "#bbbbbb")
        ax.add_patch(Rectangle((len(clab) - 0.5 + 0.3, i - 0.5), 0.6, 1, color=colr, clip_on=False))
    for i in range(len(rlab)):
        for j in range(len(clab)):
            if M[i, j] >= 0.10:
                ax.text(j, i, f"{M[i, j]:.2f}"[1:] if M[i, j] < 1 else "1", ha="center", va="center",
                        fontsize=4.5, color="white" if M[i, j] > 0.55 else "black")
    ax.set_xlabel("Custom team, curated label (cell_type)")
    ax.set_ylabel("Authors' label (cells)")
    ax.set_title(f"{study}: where each authors' population went (row shares)", pad=16)
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0)
    sm = plt.cm.ScalarMappable(cmap=cmap, norm=plt.Normalize(0, 1))
    cb = fig.colorbar(sm, ax=ax, fraction=0.03, pad=0.06)
    cb.set_label("share of the authors' label", fontsize=7)
    return fig


for i, s in enumerate(TIER1):
    save(heatmap(s), f"fig2{'abcd'[i]}_mapping_heatmap_{s}")


# ---- 2e: alluvial, GSE263468, authors' broad class -> each labelling's broad class --------------------
ABBR = {"excitatory_neuron": "Exc", "inhibitory_neuron": "Inh", "astrocyte": "Astro", "oligodendrocyte": "Oligo",
        "oligodendrocyte_precursor": "OPC", "microglia": "Micro", "other_myeloid": "Myeloid", "lymphoid": "Lymph",
        "endothelial": "Endo", "mural": "Mural", "fibroblast": "Fibro", "ependymal": "Epend",
        "[missing: outside_vocabulary]": "outside 12 classes", "[missing: unplaced]": "unplaced",
        "[missing: dropped_by_qc]": "removed by QC", "[missing: not_in_object]": "not loaded"}


def spread(items, min_gap):
    """Push label positions apart so that neighbours are at least min_gap apart (keeps order)."""
    items = sorted(items, key=lambda t: t[0])
    out = []
    for y, txt in items:
        if out and y - out[-1][0] < min_gap:
            y = out[-1][0] + min_gap
        out.append([y, txt])
    return out


def alluvial(ax, flows, left_order, right_order, title):
    total = flows.n.sum()
    gap = total * 0.012
    def stack(order, key):
        pos, y = {}, 0.0
        for k in order:
            v = flows[flows[key] == k].n.sum()
            if v == 0:
                continue
            pos[k] = [y, y + v]
            y += v + gap
        return pos
    L, R = stack(left_order, "a"), stack(right_order, "b")
    xl, xr, wbar = 0.0, 1.0, 0.05
    for k, (y0, y1) in L.items():
        ax.add_patch(Rectangle((xl - wbar, y0), wbar, y1 - y0, color=CLASS_COLOUR.get(k, "#999999"), lw=0))
    for k, (y0, y1) in R.items():
        ax.add_patch(Rectangle((xr, y0), wbar, y1 - y0, color=CLASS_COLOUR.get(k, "#bdbdbd"), lw=0))
    lcur = {k: v[0] for k, v in L.items()}
    rcur = {k: v[0] for k, v in R.items()}
    for a in left_order:
        for b in right_order:
            v = flows[(flows.a == a) & (flows.b == b)].n.sum()
            if v == 0 or a not in L or b not in R:
                continue
            y0l, y0r = lcur[a], rcur[b]
            lcur[a] += v
            rcur[b] += v
            verts = [(xl, y0l), (0.5, y0l), (0.5, y0r), (xr, y0r), (xr, y0r + v), (0.5, y0r + v), (0.5, y0l + v),
                     (xl, y0l + v), (xl, y0l)]
            codes = [MPath.MOVETO, MPath.CURVE4, MPath.CURVE4, MPath.CURVE4, MPath.LINETO, MPath.CURVE4,
                     MPath.CURVE4, MPath.CURVE4, MPath.CLOSEPOLY]
            ax.add_patch(PathPatch(MPath(verts, codes), facecolor=CLASS_COLOUR.get(a, "#999999"),
                                   alpha=0.25 if a == b else 0.85, lw=0))
    for side, nodes, x, ha in [("L", L, xl - wbar - 0.03, "right"), ("R", R, xr + wbar + 0.03, "left")]:
        lab = [((y0 + y1) / 2, f"{ABBR.get(k, k)} {(y1 - y0) / total:.1%}") for k, (y0, y1) in nodes.items()
               if (y1 - y0) / total >= 0.004]
        for y, t in spread(lab, total * 0.035):
            ax.text(x, y, t, va="center", ha=ha, fontsize=5.8)
    ax.set_xlim(-0.75, 1.75)
    ax.set_ylim(max(v[1] for v in list(L.values()) + list(R.values())) + gap * 3, -gap)
    ax.axis("off")
    ax.set_title(title, fontsize=7.5)


d = tr[(tr.study == "GSE263468") & (tr.source_level == "class")]
fig, axes = plt.subplots(3, 2, figsize=(7.0, 9.6))
for ax, lab in zip(axes.flat, LABELLINGS):
    f = d[d.labelling == lab].groupby(["author_class", "labelling_value"]).n_cells.sum().reset_index()
    f.columns = ["a", "b", "n"]
    alluvial(ax, f, CLASSES, CLASSES + MISSING_ORDER, LABEL_NAME[lab])
fig.suptitle("GSE263468 (424,528 nuclei): authors' broad class (left of each panel) to the labelling's (right).\n"
             "Pale ribbons: same class; solid ribbons: a different class or no class.", fontsize=8)
fig.tight_layout(rect=(0, 0, 1, 0.97))
save(fig, "fig2e_alluvial_GSE263468")
