"""Eight compact panels for the one-slide summary, drawn from the fast-track result tables.

Run from the package root:
    uv run --no-project --with matplotlib --with pandas --with numpy python slides/make_panels.py
Writes slides/panels/panel_[A-H].png (300 dpi, 3.0 x 2.15 in) and prints the numbers each panel shows.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
FT = ROOT / "fasttrack"
F8 = ROOT / "report" / "data" / "f8"
OUT = Path(__file__).resolve().parent / "panels"
OUT.mkdir(exist_ok=True)

INK, BLUE, RED, GREY, LIGHT, GREEN, ORANGE = "#1F2A44", "#3B6FB6", "#C8384A", "#8A94A6", "#EEF2F7", "#2E7D6B", "#D98E2B"
W, H = 3.0, 2.15
plt.rcParams.update({
    "font.size": 6.5, "axes.titlesize": 7, "axes.labelsize": 6.5, "xtick.labelsize": 6, "ytick.labelsize": 6,
    "legend.fontsize": 5.6, "axes.edgecolor": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
    "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.6,
    "xtick.major.width": 0.6, "ytick.major.width": 0.6, "font.family": "DejaVu Sans",
})


def save(fig, name):
    fig.savefig(OUT / f"panel_{name}.png", dpi=300)
    plt.close(fig)


def ratio_axis(ax, ticks=(0.125, 0.25, 0.5, 1, 2)):
    ax.set_xscale("log", base=2)
    ax.set_xticks(ticks)
    ax.set_xticklabels([f"{t:g}" for t in ticks])
    ax.minorticks_off()


# A. Pooled Jaccard against the authors, per study and labelling
sm = pd.read_csv(FT / "concordance/summary_metrics_vs_authors.tsv", sep="\t")
sm = sm[(sm.subset == "all") & (sm.denominator == "both_labelled") & (sm.metric == "pooled_jaccard")]
labs = [("custom curated", "custom", "o", BLUE, True), ("fable5.1 curated", "fable5.1", "s", BLUE, True),
        ("clawbio curated", "clawbio", "D", BLUE, True), ("Azimuth (ours, no metadata)", "Azimuth (ours, blind)", "^", RED, False)]
studies = ["GSE263468", "GSE243292", "GSE303823", "GSE284141", "GSE327289", "GSE138852"]
fig, ax = plt.subplots(figsize=(W, H), layout="constrained")
for j, (name, short, mk, col, filled) in enumerate(labs):
    d = sm[sm.labelling_name == name].set_index("study")
    for i, s in enumerate(studies):
        if s not in d.index:
            continue
        r = d.loc[s]
        y = i + (j - 1.5) * 0.17
        ax.errorbar(r.estimate, y, xerr=[[r.estimate - r.jk_lo], [r.jk_hi - r.estimate]] if pd.notna(r.jk_lo) else None,
                    fmt=mk, ms=3.2, color=col, mfc=col if filled else "white", mew=0.8, elinewidth=0.7, capsize=0,
                    label=short if i == 0 else None)
ax.axvline(0.75, color=GREY, ls="--", lw=0.7)
ax.text(0.755, -0.55, "0.75 verdict line", color=GREY, fontsize=5.5, va="center")
ax.set_yticks(range(len(studies)), studies)
ax.invert_yaxis()
ax.set_xlim(0.6, 1.005)
ax.set_ylim(len(studies) - 0.5, -0.8)
ax.set_xlabel("pooled Jaccard vs authors (95% CI)")
ax.legend(loc="lower left", frameon=False, handletextpad=0.2, borderaxespad=0.1)
save(fig, "A")
print("A", sm[sm.labelling_name.isin([l[0] for l in labs])].groupby("labelling_name").estimate.agg(["min", "max"]).round(3).to_dict())

# B. Cell-by-cell mapping heatmap, GSE263468, authors' class x custom curated class
tr = pd.read_csv(FT / "concordance/transitions_author_label.tsv", sep="\t")
tr = tr[(tr.study == "GSE263468") & (tr.labelling == "custom_curated") & (tr.source_level == "class")]
abbr = {"excitatory_neuron": "Exc", "inhibitory_neuron": "Inh", "astrocyte": "Ast", "oligodendrocyte": "Oli",
        "oligodendrocyte_precursor": "OPC", "microglia": "Mic", "mural": "Mur", "endothelial": "End",
        "fibroblast": "Fib", "ependymal": "Epe", "lymphoid": "Lym", "other_myeloid": "oMy",
        "[missing: outside_vocabulary]": "out", "[missing: dropped_by_qc]": "QC"}
tab = tr.groupby(["author_class", "labelling_value"]).n_cells.sum().unstack(fill_value=0)
rows = ["excitatory_neuron", "inhibitory_neuron", "astrocyte", "oligodendrocyte", "oligodendrocyte_precursor",
        "microglia", "mural", "endothelial"]
cols = rows + [c for c in ["fibroblast", "[missing: outside_vocabulary]", "[missing: dropped_by_qc]"] if c in tab.columns]
tab = tab.reindex(index=[r for r in rows if r in tab.index], columns=cols, fill_value=0)
nrow = tab.sum(axis=1)
pct = tab.div(nrow, axis=0) * 100
fig, ax = plt.subplots(figsize=(W, H), layout="constrained")
ax.imshow(pct.values, cmap="Blues", vmin=0, vmax=100, aspect="auto")
for i in range(pct.shape[0]):
    for j in range(pct.shape[1]):
        v = pct.values[i, j]
        if v >= 1:
            ax.text(j, i, f"{v:.0f}", ha="center", va="center", fontsize=5, color="white" if v > 55 else INK)
ax.set_xticks(range(len(cols)), [abbr[c] for c in cols], rotation=0)
ax.set_yticks(range(len(pct.index)), [f"{abbr[r]} (n={nrow[r]:,})" for r in pct.index])
ax.set_xlabel("custom team's class (row %)")
ax.set_ylabel("authors' class")
ax.tick_params(length=0)
for s in ax.spines.values():
    s.set_visible(False)
save(fig, "B")
print("B diag %", {abbr[r]: round(pct.loc[r, r], 1) for r in pct.index})

# C. Off-target share of the NeuN-sorted fraction, by labelling
ot = pd.read_csv(FT / "negative/tidy/offtarget_share.tsv", sep="\t")
ot = ot[(ot.study == "GSE263468") & (ot.denominator == "all") & (ot.stratum == "all")].set_index("labelling")
showC = [("cus", "custom curated", BLUE, True), ("fab", "fable5.1 curated", BLUE, True), ("cla", "clawbio curated", BLUE, True),
         ("author", "authors", INK, True), ("az", "Azimuth (ours)", RED, False), ("cus_mmc", "custom MapMyCells", ORANGE, True),
         ("f2_mmc", "MapMyCells (ours)", ORANGE, False), ("cus_ct_mtg", "CellTypist (fails control)", GREY, True)]
fig, ax = plt.subplots(figsize=(W, H), layout="constrained")
ax.axvspan(0.58, 0.72, color=GREEN, alpha=0.15, lw=0)
ax.text(0.65, -0.75, "marker-\nconfirmed", color=GREEN, fontsize=5.2, ha="center", va="bottom")
for i, (k, name, col, filled) in enumerate(showC):
    r = ot.loc[k]
    e, lo, hi = 100 * r.estimate, 100 * r.kg_lo, 100 * r.kg_hi
    ax.errorbar(e, i, xerr=[[e - lo], [hi - e]], fmt="o", ms=3.4, color=col, mfc=col if filled else "white",
                mew=0.8, elinewidth=0.8)
    ax.text(hi + 0.08, i, f"{e:.2f}%", va="center", fontsize=5.4, color=INK)
ax.set_yticks(range(len(showC)), [s[1] for s in showC])
ax.set_ylim(len(showC) - 0.5, -1.0)
ax.set_xlim(0, 4.9)
ax.set_xlabel("% not neurons, NeuN-sorted (95% CI)")
save(fig, "C")
print("C", {k: round(100 * ot.loc[k].estimate, 2) for k, *_ in showC})

# D. Positive control: glial depletion relative to neurons (A13 reading)
pc = pd.read_csv(FT / "positive/tables/a13/positive_control_f1_vs_a13.tsv", sep="\t")
pc = pc[pc.qc == "g300"]
glia = [("oligodendrocyte", "Oligodendrocyte"), ("oligodendrocyte_precursor", "OPC"), ("microglia", "Microglia"), ("astrocyte", "Astrocyte")]
series = [("cus", "10x", "custom, 10x", BLUE, "o", True), ("f2", "10x", "ours, 10x", RED, "o", False),
          ("cus", "dropseq", "custom, Drop-seq", GREY, "s", False)]
fig, ax = plt.subplots(figsize=(W, H), layout="constrained")
for j, (src, strat, lab, col, mk, filled) in enumerate(series):
    d = pc[(pc.source == src) & (pc.stratum == strat)].set_index("class")
    for i, (c, _) in enumerate(glia):
        r = d.loc[c]
        f, lo, hi = r.fold_depletion_a13, 2 ** (-r.t_hi_a13), 2 ** (-r.t_lo_a13)
        y = i + (j - 1) * 0.22
        ax.errorbar(f, y, xerr=[[f - lo], [hi - f]], fmt=mk, ms=3.2, color=col, mfc=col if filled else "white", mew=0.8,
                    elinewidth=0.8, label=lab if i == 0 else None)
ax.axvline(10, color=RED, ls="--", lw=0.7)
ax.text(10.5, -0.42, "tenfold pass line", color=RED, fontsize=5.4, va="center")
ax.set_xscale("log")
ax.set_xlim(3, 300)
ax.set_yticks(range(len(glia)), [g[1] for g in glia])
ax.set_ylim(4.55, -0.7)
ax.set_xlabel("glial depletion vs neurons (fold, 95% CI)")
ax.legend(loc="lower center", ncol=3, frameon=False, handletextpad=0.1, columnspacing=0.7, borderaxespad=0.1)
save(fig, "D")
print("D 10x cus", pc[(pc.source == "cus") & (pc.stratum == "10x")].set_index("class").fold_depletion_a13.round(1).to_dict())

# E. Relative capture per subclass (F5, labels), with the label-free depth-capped estimate (F8)
hp = pd.read_csv(FT / "positive/headline_paired_subclass.tsv", sep="\t")
hp = hp[(hp.source == "cus") & (hp.qc == "g300") & (hp.stratum == "10x") & hp.rc.notna()].sort_values("rc")
cap = pd.read_csv(F8 / "subclass_summary_cap.tsv", sep="\t")
cap = cap[(cap.analysis == "E1_k100") & (cap.labels == "cus")].set_index("subclass")
fig, ax = plt.subplots(figsize=(W, H), layout="constrained")
ax.axvspan(0.5, 2.2, color=LIGHT, lw=0)
for i, r in enumerate(hp.itertuples()):
    col = RED if r.label == "Chandelier" else BLUE
    ax.errorbar(r.rc, i, xerr=[[r.rc - 2 ** r.t_lo], [2 ** r.t_hi - r.rc]], fmt="o", ms=2.8, color=col, mew=0.6, elinewidth=0.8,
                label="labels (F5)" if i == 0 else None)
    if r.label in cap.index:
        ax.plot(cap.loc[r.label, "rc"], i + 0.32, marker="D", ms=2.2, color=GREY, ls="none",
                label="label-free (F8)" if i == 0 else None)
ax.axvline(0.5, color=RED, ls="--", lw=0.7)
ax.axvline(1, color=INK, ls=":", lw=0.6)
ratio_axis(ax, (0.25, 0.5, 1, 2))
ax.set_xlim(0.2, 2.2)
ax.set_yticks(range(len(hp)), hp.label)
ax.tick_params(axis="y", labelsize=5.2)
ax.set_ylim(len(hp) - 0.4, -0.7)
ax.set_xlabel("relative capture by the sort (95% CI; dashed: twofold)")
ax.legend(loc="lower left", frameon=False, handletextpad=0.2, borderaxespad=0.1)
save(fig, "E")
print("E", hp.set_index("label").rc.round(2).to_dict())

# F. Label-free check of chandelier cells across analyses, against the shuffled-label null
cv = pd.read_csv(F8 / "chandelier_verdict.tsv", sep="\t").query("labels == 'cus'").set_index("analysis")
cvc = pd.read_csv(F8 / "chandelier_verdict_cap.tsv", sep="\t").query("labels == 'cus'").set_index("analysis")
sh = pd.read_csv(F8 / "shuffle_labels.tsv", sep="\t").groupby("analysis").rc.agg(["min", "max"])
shc = pd.read_csv(F8 / "shuffle_labels_cap.tsv", sep="\t").groupby("analysis").rc.agg(["min", "max"])
f5 = hp.set_index("label").loc["Chandelier"]
rowsF = [("labels (F5)", f5.rc, 2 ** f5.t_lo, 2 ** f5.t_hi, None, "agrees, beyond the margin", INK)]
names = {"E1_k100": "own embedding, k=100 (primary)", "E1_k50": "own embedding, k=50", "E2_k100": "team embedding, k=100",
         "E2_k50": "team embedding, k=50", "E3_k100": "donor×region×chem, k=100", "E3_k50": "donor×region×chem, k=50"}
for a, nm in names.items():
    r = cv.loc[a]
    rowsF.append((nm, r.rc, r.rc_lo, r.rc_hi, sh.loc[a], r.verdict, RED))
for a, nm in {"E1_k100": "depth-capped, k=100", "E1_k50": "depth-capped, k=50"}.items():
    r = cvc.loc[a]
    rowsF.append((nm, r.rc, r.rc_lo, r.rc_hi, shc.loc[a], r.verdict, RED))
fig, ax = plt.subplots(figsize=(W, H), layout="constrained")
for i, (nm, rc, lo, hi, null, verdict, col) in enumerate(rowsF):
    if null is not None:
        ax.plot([null["min"], null["max"]], [i, i], color=GREY, lw=3.2, alpha=0.35, solid_capstyle="butt",
                label="shuffled null" if i == 1 else None)
    filled = verdict.startswith("agrees, beyond")
    ax.errorbar(rc, i, xerr=[[rc - lo], [hi - rc]], fmt="o", ms=3, color=col, mfc=col if filled else "white", mew=0.8, elinewidth=0.8)
ax.axvline(0.5, color=RED, ls="--", lw=0.7)
ax.axvline(1, color=INK, ls=":", lw=0.6)
ratio_axis(ax, (0.125, 0.25, 0.5, 1, 2))
ax.set_xlim(0.14, 2.0)
ax.set_yticks(range(len(rowsF)), [r[0] for r in rowsF])
ax.set_ylim(len(rowsF) - 0.4, -0.6)
ax.set_xlabel("chandelier capture (95% CI)")
ax.legend(loc="upper right", frameon=False, handletextpad=0.3, borderaxespad=0.1)
save(fig, "F")
print("F", {r[0]: round(r[1], 2) for r in rowsF})

# G. RBFOX3 by class in unsorted nuclei: fold below all neurons (median over datasets), with chandelier cells
rb = pd.read_csv(FT / "profiles/rbfox3_by_class.tsv", sep="\t")
# As F6's REPORT.md 5.3: custom labelling, the six 10x sources, classes with at least 30 nuclei
rb = rb[(rb.labelling == "class_custom") & (rb.source != "GSE263468_unsorted_dropseq") & (rb.n_cells >= 30)]
med = rb.groupby("class").fold_below_all_neurons.agg(["median", "min", "max", "count"])
sub = pd.read_csv(FT / "profiles/rbfox3_by_subtype.tsv", sep="\t").set_index("subtype")
neu = rb.drop_duplicates("source").set_index("source").neurons_cpm_pooled_same_labelling
pairs = {"GSE243292": "U243292", "GSE284141": "U284141", "GSE303823": "U303823", "GSE263468_unsorted_10x": "U263_frontal10x"}
chf = [neu[s] / sub.loc["Chandelier", f"cpm_{u}"] for s, u in pairs.items() if s in neu.index and sub.loc["Chandelier", f"cpm_{u}"] > 0]
order = [("excitatory_neuron", "Excitatory"), ("inhibitory_neuron", "Inhibitory"), ("CHANDELIER", "Chandelier"),
         ("endothelial", "Endothelial"), ("mural", "Mural"), ("microglia", "Microglia"), ("astrocyte", "Astrocyte"),
         ("oligodendrocyte", "Oligodendrocyte"), ("oligodendrocyte_precursor", "OPC")]
fig, ax = plt.subplots(figsize=(W, H), layout="constrained")
for i, (c, nm) in enumerate(order):
    if c == "CHANDELIER":
        m, lo, hi, col = np.median(chf), min(chf), max(chf), RED
    else:
        m, lo, hi = med.loc[c, "median"], med.loc[c, "min"], med.loc[c, "max"]
        col = BLUE if "neuron" in c else GREY
    ax.barh(i, m, color=col, height=0.62, left=0 if m >= 1 else 0)
    ax.plot([lo, hi], [i, i], color=INK, lw=0.7)
    ax.text(max(hi, m) * 1.12, i, f"{m:.1f}×", va="center", fontsize=5.4)
ax.set_xscale("log")
ax.set_xlim(0.5, 200)
ax.axvline(1, color=INK, ls=":", lw=0.6)
ax.set_yticks(range(len(order)), [o[1] for o in order])
ax.invert_yaxis()
ax.set_xlabel("RBFOX3 fold below neurons (median, range)")
save(fig, "G")
print("G", {c: round(med.loc[c, "median"], 1) for c, _ in order if c in med.index}, "chandelier", [round(x, 1) for x in chf])

# H. RBFOX3 score against relative capture per subclass
rs = pd.read_csv(FT / "profiles/rbfox3_by_subtype.tsv", sep="\t").set_index("subtype")
hpi = hp.set_index("label")
fig, ax = plt.subplots(figsize=(W, H), layout="constrained")
ax.axhspan(-1, 1.2, color=LIGHT, lw=0)
for s, r in hpi.iterrows():
    if s not in rs.index:
        continue
    x, xl, xh = rs.loc[s, ["score_median_centred_log2cpm", "score_min", "score_max"]]
    exc = rs.loc[s, "broad"] == "excitatory_neuron"
    col = BLUE if exc else RED
    filled = s == "Chandelier"
    ax.errorbar(x, r.log2_rc, xerr=[[x - xl], [xh - x]], yerr=[[r.log2_rc - r.t_lo], [r.t_hi - r.log2_rc]], fmt="o", ms=3,
                color=col, mfc=col if filled else "white", mew=0.8, elinewidth=0.6, alpha=0.95)
    if s in ("Chandelier", "Pvalb"):
        ax.annotate(s, (x, r.log2_rc), xytext=(-24 if s == "Pvalb" else 5, 5), textcoords="offset points", fontsize=5.8, fontweight="bold", color=INK)
ax.axhline(-1, color=RED, ls="--", lw=0.7)
ax.axhline(0, color=INK, ls=":", lw=0.6)
ax.plot([], [], "o", ms=3, color=BLUE, mfc="white", label="excitatory")
ax.plot([], [], "o", ms=3, color=RED, mfc="white", label="inhibitory")
ax.legend(loc="upper left", frameon=False, handletextpad=0.1, borderaxespad=0.1)
ax.set_xlim(-3.5, 1.0)
ax.set_ylim(-2.2, 0.9)
ax.set_xlabel("RBFOX3, unsorted (log2 vs average neuron)")
ax.set_ylabel("log2 relative capture")
save(fig, "H")
print("H chandelier", rs.loc["Chandelier", "score_median_centred_log2cpm"], hpi.loc["Chandelier", "log2_rc"])
