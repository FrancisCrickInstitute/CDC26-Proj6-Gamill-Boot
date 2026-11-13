"""Section 4, clustering sensitivity (B4): do the cell populations that one fixed embedding-and-clustering protocol
finds in the full data come back in each half of each flag, as well as in random subsets matched on donors per
study and condition?

Reads B4's tables, one folder per pooled object (analyses/metadata_sensitivity_clustering/tables/<object>/, objects
EXC_custom, ALL_custom, EXC_fable; flat names <object>_<table>.tsv are accepted too): headline.tsv (one row per
half), all_runs.tsv (every run: halves, matched and size-only random subsets, cell-subsample baseline),
cluster_recovery.tsv (each reference cluster in each half), ceiling.tsv and ceiling_per_cluster.tsv (other seeds of
the full data; all donors at 50,000 nuclei), reference_clusters.tsv, and any table with an `ami_*_vs_team*` column
(the reference against the team's own clustering). For the UMAP figure: analyses/report/inputs/b4_layouts/<object>.parquet
(columns panel, x, y, ref_cluster; made from B4's NEMO run files by `python s4_clustering.py --fetch-umaps`, read
only on NEMO), or failing that B4's own figures/<object>/umap_<flag>.png.
Writes figures 4.1-4.3, tables 4.1-4.2, values s4.*, the whole section body (fragment s4_body: text with value
placeholders, and the figure and table inserts) and build/verdicts/B4.tsv for the summary.
Pending (reserved numbers only) until B4's headline table exists and B4 has written its report.md or is marked
included in analyses.json. Test mode (REPORT_TEST_MODE=1) reads scripts/test_data/s4/ (make_test_data.py there).
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import Patch, Rectangle

import rstyle as S
from rcommon import (NEMO_ANALYSES, REPORT, TEST_DATA, Values, analysis_dir, build_root, f_int, f_num, f_p, f_range,
                     fig_block, figures_dir, file_stem, frag, included, num, pending_block, read_tsv, table_block,
                     test_mode, words_list)

KEY = "B4"
FOLDER = "metadata_sensitivity_clustering"
D = (TEST_DATA / "s4" / FOLDER) if test_mode() else analysis_dir(FOLDER)
T = D / "tables"
LAYOUTS = (TEST_DATA / "s4" / "report_inputs" if test_mode() else REPORT / "inputs") / "b4_layouts"
TMP = Path("/private/var/folders/bz/mcd91b7943dgjb_pkmry9wtc0000gn/T/opencode")

OBJECTS = ["EXC_custom", "ALL_custom", "EXC_fable"]
PRIMARY = {"excGSE263468": "EXC_custom", "ALL": "ALL_custom"}
OBJ_POOL = {"EXC_custom": "excGSE263468", "ALL_custom": "ALL", "EXC_fable": "excGSE263468"}
OBJ_TEAM = {"EXC_custom": "custom", "ALL_custom": "custom", "EXC_fable": "fable5.1"}
OBJ_LABEL = {"EXC_custom": "custom, excGSE263468", "ALL_custom": "custom, ALL", "EXC_fable": "fable5.1, excGSE263468"}
OBJ_SHORT = {"EXC_custom": "exc", "ALL_custom": "all", "EXC_fable": "fable"}
TABLES = ["headline", "all_runs", "cluster_recovery", "ceiling", "ceiling_per_cluster", "reference_clusters"]
ARM_LABEL = {"H": "Harmony (team's protocol)", "U": "no integration"}
MEAS = [("ami", "AMI with the reference"), ("knn_pres", "Neighbourhood preservation"),
        ("mean_best_jaccard", "Mean best Jaccard")]
CEIL_COL = {"ami": "ami", "ari": "ari", "knn_pres": "knn_pres_50k_sample", "mean_best_jaccard": "mean_best_jaccard"}
SEEDS, CELLSUB = "full data, other seed", "all donors, 50k cells"
P_CUT = 0.025          # B4's rule: p <= 0.025 for AMI or neighbourhood preservation (Bonferroni over the two)
J_LOST = 0.5           # Hennig's cut-off: best Jaccard <= 0.5 is dissolved
BAND_COLOUR = "#E8ECFB"
VERDICT_MAP = {"structure changes": "matters", "structure holds": "no detectable effect"}
# reference clusters coloured in the UMAPs: Tol muted, bright, light and vibrant, cycled (each also numbered)
CLUSTER_PALETTE = ["#CC6677", "#332288", "#DDCC77", "#117733", "#88CCEE", "#882255", "#44AA99", "#999933", "#AA4499",
                   "#4477AA", "#EE6677", "#228833", "#CCBB44", "#66CCEE", "#AA3377", "#77AADD", "#EE8866", "#EEDD88",
                   "#FFAABB", "#99DDFF", "#44BB99", "#BBCC33", "#0077BB", "#33BBEE", "#009988", "#EE7733", "#CC3311",
                   "#EE3377", "#555555", "#AAAA00", "#BBBBBB", "#000000"]


# ------------------------------------------------------------------------------------------------ inputs
def table_path(tag: str, name: str) -> Path | None:
    for p in (T / tag / f"{name}.tsv", T / f"{tag}_{name}.tsv", T / f"{name}_{tag}.tsv", T / f"{tag}__{name}.tsv"):
        if p.exists():
            return p
    return None


def load_table(name: str) -> tuple[pd.DataFrame | None, list[Path]]:
    """One of B4's tables for every object that has it, with a `tag` column."""
    frames, paths = [], []
    for tag in OBJECTS:
        p = table_path(tag, name)
        if p is not None:
            frames.append(read_tsv(p).assign(tag=tag))
            paths.append(p)
    if not frames and (T / f"{name}.tsv").exists():
        x = read_tsv(T / f"{name}.tsv")
        col = next((c for c in ("tag", "object") if c in x.columns), None)
        if col:
            frames.append(x.rename(columns={col: "tag"}))
            paths.append(T / f"{name}.tsv")
    if not frames:
        return None, []
    return pd.concat(frames, ignore_index=True), paths


def reference_check() -> tuple[pd.DataFrame | None, list[Path]]:
    """Any B4 table that compares the reference with the team's own clustering (a column ami_<arm>_vs_team...)."""
    rows, paths = [], []
    for tag in OBJECTS:
        d = T / tag
        if not d.is_dir():
            continue
        for p in sorted(d.glob("*.tsv")):
            x = read_tsv(p)
            cols = [c for c in x.columns if c.startswith("ami") and "vs_team" in c]
            if not cols:
                continue
            paths.append(p)
            if "arm" in x.columns:
                for _, r in x.iterrows():
                    rows.append({"tag": tag, "arm": r["arm"], "ami": float(r[cols[0]])})
            else:
                for c in cols:
                    arm = "U" if "_U_" in c else "H"
                    rows.append({"tag": tag, "arm": arm, "ami": float(x[c].iloc[0])})
            break
    return (pd.DataFrame(rows) if rows else None), paths


def ready() -> bool:
    if not any(table_path(t, "headline") for t in OBJECTS) and not (T / "headline.tsv").exists():
        return False
    return test_mode() or included(KEY) or (D / "report.md").exists()


def s(x) -> str:
    return "" if x is None or (isinstance(x, float) and np.isnan(x)) else str(x)


def load():
    H, hp = load_table("headline")
    H["duplicate_of"] = H["duplicate_of"].map(s) if "duplicate_of" in H.columns else ""
    H["run_id"] = [d or h for d, h in zip(H["duplicate_of"], H["half_id"])]
    for c in ("null_kind", "studies_split", "studies_whole", "hvg_fallback", "n_by_condition"):
        H[c] = H[c].map(s) if c in H.columns else ""
    for arm in ("H", "U"):
        if f"verdict_{arm}" not in H.columns:
            H[f"verdict_{arm}"] = "not run"
        H[f"verdict_{arm}"] = H[f"verdict_{arm}"].map(s).replace("", "not run")
        H[f"cat_{arm}"] = H[f"verdict_{arm}"].map(category)
    H["_o"] = [OBJECTS.index(t) * 1000 + flag_rank(f) * 50 + i for i, (t, f) in enumerate(zip(H["tag"], H["flag"]))]
    H = H.sort_values("_o").reset_index(drop=True)
    tabs = {"headline": (H, hp)}
    for n in TABLES[1:]:
        tabs[n] = load_table(n)
    tabs["refcheck"] = reference_check()
    return tabs


# ------------------------------------------------------------------------------------------------ words
def category(v: str) -> str:
    v = s(v)
    if v in VERDICT_MAP:
        return VERDICT_MAP[v]
    if v.startswith("not separable"):
        return "not separable"
    if v.startswith("not assessable"):
        return "not assessable"
    return "awaiting result"


def flag_rank(f) -> int:
    return S.FLAG_ORDER.index(f) if f in S.FLAG_ORDER else len(S.FLAG_ORDER)


def study_of(group: str) -> str:
    return s(group).replace("leave out ", "").strip()


FLAG_WORD = {"sex": "sex", "chemistry": "chemistry", "region": "region", "sort": "sort", "apoe4": "APOE4", "age": "age",
             "pmi": "PMI", "study": "study"}


def half_name(flag: str, group: str) -> str:
    """'female', 'ε4 carrier', 'without GSE243292'."""
    if flag == "study":
        return f"without {study_of(group)}"
    return S.HALF_LABELS.get(group, group)


def half_label(flag: str, group: str) -> str:
    """'Sex: female', 'Without GSE243292'."""
    if flag == "study":
        return f"Without {study_of(group)}"
    return f"{S.FLAG_LABELS.get(flag, flag)}: {half_name(flag, group)}"


def conditions(r) -> dict:
    try:
        return json.loads(r["n_by_condition"]) if r["n_by_condition"] else {}
    except (TypeError, ValueError):
        return {}


def units_text(r, short=False) -> str:
    nb = conditions(r)
    ad, ct = int(nb.get("AD", 0)), int(nb.get("Control", 0))
    n = int(r["n_units"])
    other = n - ad - ct
    unit = ("donor" if r["unit"] == "donor" else "library") if n == 1 else \
        ("donors" if r["unit"] == "donor" else "libraries")
    if short:
        return f"{n} {unit}"
    return f"{n} {unit} ({ad} AD, {ct} control" + (f", {other} other" if other else "") + ")"


def ordinal(x) -> str:
    if x is None or not np.isfinite(x):
        return "NA"
    n = int(round(x))
    suf = "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suf}"


def has(r, col) -> bool:
    return col in r.index and r[col] is not None and isinstance(r[col], (int, float, np.floating, np.integer)) \
        and np.isfinite(r[col])


def measure_cell(r, m, arm, with_p=True) -> str:
    if not has(r, f"{m}_{arm}"):
        return "–"
    out = f_num(r[f"{m}_{arm}"], 3)
    if has(r, f"{m}_{arm}_pct"):
        inner = ordinal(r[f"{m}_{arm}_pct"])
        if with_p and has(r, f"{m}_{arm}_p"):
            inner += f"; p {f_p(r[f'{m}_{arm}_p'])}"
        out += f" ({inner})"
    return out


def null_text(r) -> str:
    n = int(r["n_null"]) if has(r, "n_null") else 0
    if not n or not r["null_kind"]:
        return "–"
    return f"{n} matched" if r["null_kind"] == "match" else f"{n} size-only"


def low_p(r, arm) -> list[str]:
    """The global measures on which a half falls at or below B4's cut-off."""
    return [m for m in ("ami", "knn_pres") if has(r, f"{m}_{arm}_p") and r[f"{m}_{arm}_p"] <= P_CUT]


def med_range(x, d=3) -> str:
    x = pd.to_numeric(pd.Series(x), errors="coerce").dropna()
    if not len(x):
        return "–"
    if len(x) == 1 or f_num(x.min(), d) == f_num(x.max(), d):
        return f_num(x.iloc[0], d)
    return f"{f_num(x.median(), d)} ({f_num(x.min(), d)} to {f_num(x.max(), d)})"


# ------------------------------------------------------------------------------------------------ tables
def table_headline(H, paths):
    rows = []
    for _, r in H.iterrows():
        cells = f_int(r["n_cells"])
        if has(r, "n_cells_run"):
            cells += f" ({f_int(r['n_cells_run'])})"
        ss = [x for x in r["studies_split"].split(",") if x]
        sw = [x for x in r["studies_whole"].split(",") if x]
        u = r["verdict_U"] if r["cat_H"] in ("matters", "no detectable effect", "awaiting result") else "–"
        if r["cat_U"] in ("matters", "no detectable effect"):
            u = f"{u.replace('structure ', '')} (AMI {ordinal(r.get('ami_U_pct'))}, kNN {ordinal(r.get('knn_pres_U_pct'))})"
        note = f" (= {half_label(*r['duplicate_of'].split('=', 1))})" if r["duplicate_of"] and "=" in \
            r["duplicate_of"] else ""
        rows.append({"Object": OBJ_LABEL[r["tag"]], "Half": half_label(r["flag"], r["group"]) + note,
                     "Units": units_text(r), "Nuclei (run)": cells, "Random subsets": null_text(r),
                     "AMI (pct; p)": measure_cell(r, "ami", "H"),
                     "kNN preservation (pct; p)": measure_cell(r, "knn_pres", "H"),
                     "Mean best Jaccard (pct)": measure_cell(r, "mean_best_jaccard", "H", with_p=False),
                     "Verdict, Harmony": r["verdict_H"],
                     "Without integration": u,
                     "Studies split / whole": f"{len(ss)} / {len(sw)}"})
    t = pd.DataFrame(rows)
    full = H.drop(columns=["_o"]).rename(columns={"tag": "object"})
    notes = ("Each half is run through one fixed protocol (the team's own: highly variable genes, PCA, Harmony by "
             "batch, k-nearest-neighbour graph, Leiden at resolution 1) and compared with the same protocol on all "
             "the object's nuclei (the reference, seed 0), restricted to the half's nuclei. AMI: adjusted mutual "
             "information between the half's clusters and the reference clusters. kNN preservation: the share of each "
             "nucleus's nearest neighbours in the reference embedding that stay its neighbours in the half's own "
             "embedding. Mean best Jaccard: the mean, over reference clusters with at least 30 nuclei in the half, of "
             "the best Jaccard index with any of the half's clusters (descriptive; not part of the verdict). "
             "Brackets: the half's percentile among the random subsets (low: the half does worse than most) and the "
             "one-sided p, (1 + subsets at or below the half) / (subsets + 1). Matched random subsets draw the same "
             "number of units (donors; libraries for chemistry, region and sort) from each study and condition; "
             "size-only subsets, used where the flag splits no study, keep only the number per condition. Every run "
             "uses at most 50,000 nuclei, the half and its random subsets the same number. Verdict (B4's rule, fixed "
             "before any result): structure changes if p <= 0.025 for AMI or for kNN preservation; not separable "
             "from study if the flag splits no study (every study wholly in or out) and for each study left out; "
             "not assessable with fewer than 3 units, 2,000 nuclei or 20 distinct matched draws. Without "
             "integration: the same rule on the protocol without Harmony. Studies split / whole: how many of the "
             "half's studies the flag divides, and how many it takes whole; where some are whole, the test speaks "
             "for the divided studies only (whole studies are identical in the half and in every random subset). "
             "Units: AD and control counts from B1's harmonised condition; 'other': intermediate pathology and "
             "non-AD dementia.")
    table_block("clustering-headline", t, "Clustering: each flag half against matched random subsets, by pooled "
                "object (arm H, the team's protocol with Harmony).", paths, notes=notes, landscape=True, small=True,
                tsv=full, widths=[14, 22, 22, 13, 10, 18, 18, 14, 16, 22, 8])


def table_ceiling(C, RC, ref, paths, V):
    rows = []
    for tag in [t for t in OBJECTS if t in set(C["tag"])]:
        for arm in ("H", "U"):
            if ref is not None:
                x = ref[(ref["tag"] == tag) & (ref["arm"] == arm)]
                nref = RC[(RC["tag"] == tag) & (RC["arm"] == arm)] if RC is not None else None
                if len(x):
                    rows.append({"Object": OBJ_LABEL[tag], "Arm": ARM_LABEL[arm],
                                 "Comparison with the reference (seed 0)": "the team's own clustering", "Runs": "1",
                                 "Clusters": f_int(len(nref)) + " in the reference" if nref is not None and len(nref)
                                 else "–", "AMI": f_num(x["ami"].iloc[0], 3), "ARI": "–", "kNN preservation": "–",
                                 "Mean best Jaccard": "–", "Dissolved clusters": "–"})
            for kind, label in ((SEEDS, "full data, other seeds"), (CELLSUB, "all donors, 50,000 nuclei")):
                x = C[(C["tag"] == tag) & (C["arm"] == arm) & (C["kind"] == kind)]
                if not len(x):
                    continue
                rows.append({"Object": OBJ_LABEL[tag], "Arm": ARM_LABEL[arm],
                             "Comparison with the reference (seed 0)": label, "Runs": str(len(x)),
                             "Clusters": med_range(x["n_clusters"], 0), "AMI": med_range(x["ami"]),
                             "ARI": med_range(x["ari"]), "kNN preservation": med_range(x[CEIL_COL["knn_pres"]]),
                             "Mean best Jaccard": med_range(x["mean_best_jaccard"]),
                             "Dissolved clusters": med_range(x["n_dissolved"], 0)})
    t = pd.DataFrame(rows)
    table_block("clustering-ceiling", t, "Clustering: how much the full-data clustering varies with itself (the "
                "ceiling for every half).", paths, landscape=True, small=True,
                notes="Median (range) over runs. Full data, other seeds: the protocol rerun on every nucleus with "
                      "another seed, compared with seed 0 (neighbourhood preservation on a fixed random sample of "
                      "50,000 nuclei). All donors, 50,000 nuclei: the protocol on 50,000 random nuclei from all "
                      "donors, compared with seed 0 on those nuclei; this is the ceiling at the size every half is run "
                      "at, and a half cannot be expected to do better. The team's own clustering: the AMI between B4's "
                      "reference and the clustering the team deposited, a check that the protocol was reproduced. "
                      "Dissolved: reference clusters (at least 30 nuclei in the run) whose best Jaccard is 0.5 or "
                      "less.", widths=[18, 18, 24, 6, 14, 22, 22, 22, 22, 12])
    for tag in set(C["tag"]):
        o = OBJ_SHORT[tag]
        for arm in ("H", "U"):
            for kind, k in ((SEEDS, "seed"), (CELLSUB, "cellsub")):
                x = C[(C["tag"] == tag) & (C["arm"] == arm) & (C["kind"] == kind)]
                if len(x):
                    V[f"{o}_{k}_n_{arm}"] = str(len(x))
                    for m in ("ami", "knn_pres", "mean_best_jaccard"):
                        V[f"{o}_{k}_{m}_{arm}"] = med_range(x[CEIL_COL[m]])
                        xx = pd.to_numeric(x[CEIL_COL[m]], errors="coerce").dropna()
                        V[f"{o}_{k}_{m}_median_{arm}"] = f_num(xx.median(), 2)
                        V[f"{o}_{k}_{m}_mr_{arm}"] = f"{f_num(xx.median(), 3)}" + (
                            f" (range {f_num(xx.min(), 3)} to {f_num(xx.max(), 3)})" if len(xx) > 1 else "")
        if ref is not None:
            for arm in ("H", "U"):
                x = ref[(ref["tag"] == tag) & (ref["arm"] == arm)]
                if len(x):
                    V[f"{o}_ref_vs_team_{arm}"] = f_num(x["ami"].iloc[0], 2)
        if RC is not None:
            for arm in ("H", "U"):
                V[f"{o}_n_ref_clusters_{arm}"] = str(int(((RC["tag"] == tag) & (RC["arm"] == arm)).sum()))


# ------------------------------------------------------------------------------------------------ figures
def row_ylabel(r) -> str:
    lab = half_label(r["flag"], r["group"])
    return f"{lab} ({units_text(r, short=True)})"


def flag_strip(ax, y, flag):
    ax.add_patch(Rectangle((-0.035, y - 0.42), 0.022, 0.84, transform=ax.get_yaxis_transform(), clip_on=False,
                           facecolor=S.FLAG_COLOURS.get(flag, S.GREY), edgecolor="none"))


def fig_calibration(H, R, C, paths):
    tags = [t for t in OBJECTS if t in set(H["tag"])]
    nrows = [int((H["tag"] == t).sum()) for t in tags]
    fig, axes = plt.subplots(len(tags), len(MEAS), figsize=(S.TEXT_WIDTH_IN, 0.145 * sum(nrows) + 0.5 * len(tags)
                                                               + 1.1),
                             sharex="col", squeeze=False,
                             gridspec_kw={"height_ratios": nrows, "hspace": 0.32 if len(tags) > 1 else 0.1,
                                          "wspace": 0.07})
    rng = np.random.default_rng(0)
    lims = {m: [np.inf, -np.inf] for m, _ in MEAS}
    drew = {"dots": False, "bars": False}

    def grow(m, vals):
        v = pd.to_numeric(pd.Series(vals), errors="coerce").dropna()
        if len(v):
            lims[m][0] = min(lims[m][0], v.min())
            lims[m][1] = max(lims[m][1], v.max())

    for i, tag in enumerate(tags):
        h = H[H["tag"] == tag].reset_index(drop=True)
        c = C[(C["tag"] == tag) & (C["arm"] == "H")] if C is not None else None
        for j, (m, lab) in enumerate(MEAS):
            ax = axes[i, j]
            if c is not None:
                band = pd.to_numeric(c[c["kind"] == CELLSUB][CEIL_COL[m]], errors="coerce").dropna()
                if len(band):
                    ax.axvspan(band.min(), band.max(), color=BAND_COLOUR, zorder=0, linewidth=0)
                    grow(m, band)
                sd = pd.to_numeric(c[c["kind"] == SEEDS][CEIL_COL[m]], errors="coerce").dropna()
                if len(sd):
                    ax.axvline(sd.median(), color="black", linestyle="--", linewidth=0.6, zorder=1)
                    grow(m, [sd.median()])
            for y, r in h.iterrows():
                if j == 0:
                    flag_strip(ax, y, r["flag"])
                nk = r["null_kind"]
                drawn = False
                if R is not None and nk:
                    nv = pd.to_numeric(R[(R["tag"] == tag) & (R["kind"] == nk) & (R["half_id"] == r["run_id"])]
                                       [f"{m}_H"], errors="coerce").dropna()
                    if len(nv):
                        jit = rng.uniform(-0.28, 0.28, len(nv))
                        ax.scatter(nv, y + jit, s=1.6, linewidths=0.3, zorder=2,
                                   facecolor=S.NULL_COLOUR if nk == "match" else "none", edgecolor=S.NULL_COLOUR)
                        grow(m, nv)
                        drawn = drew["dots"] = True
                if not drawn and has(r, f"{m}_H_null_p05"):
                    ax.hlines(y, r[f"{m}_H_null_p05"], r[f"{m}_H_null_p95"], color=S.NULL_COLOUR, linewidth=2.4,
                              zorder=2)
                    ax.plot([r[f"{m}_H_null_median"]] * 2, [y - 0.3, y + 0.3], color="#888888", linewidth=0.8,
                            zorder=2)
                    grow(m, [r[f"{m}_H_null_p05"], r[f"{m}_H_null_p95"]])
                    drew["bars"] = True
                if has(r, f"{m}_H"):
                    col = S.FLAG_COLOURS.get(r["flag"], S.GREY)
                    filled = r["cat_H"] in ("matters", "no detectable effect")
                    ax.scatter([r[f"{m}_H"]], [y], s=16, marker="D", zorder=4, linewidth=0.6,
                               facecolor=col if filled else "white", edgecolor="black" if filled else col)
                    if r["cat_H"] == "matters" and m in low_p(r, "H"):
                        ax.scatter([r[f"{m}_H"]], [y], s=70, marker="o", facecolor="none",
                                   edgecolor=S.VERDICT_COLOURS["matters"], linewidth=1.1, zorder=5)
                    grow(m, [r[f"{m}_H"]])
                elif j == 1:
                    ax.text(0.5, y, r["verdict_H"], transform=ax.get_yaxis_transform(), ha="center", va="center",
                            fontsize=5.5, color=S.GREY, style="italic")
            ax.set_ylim(len(h) - 0.5, -0.5)
            ax.grid(axis="x", color="#EEEEEE", linewidth=0.5)
            ax.set_axisbelow(True)
            if j == 0:
                ax.set_yticks(range(len(h)), [row_ylabel(r) for _, r in h.iterrows()], fontsize=5.6)
                ax.tick_params(axis="y", length=0, pad=7)
                ax.set_title(OBJ_LABEL[tag], fontsize=7, loc="left", x=-0.95 if i else -0.95, pad=4)
            else:
                ax.set_yticks(range(len(h)), [""] * len(h))
                ax.tick_params(axis="y", length=0)
            if i == 0:
                ax.text(0.5, 1.0 + 4.0 / max(1, nrows[0]) * 0.12, lab, transform=ax.transAxes, ha="center",
                        va="bottom", fontsize=7, fontweight="bold")
            if i == len(tags) - 1:
                ax.tick_params(axis="x", labelsize=6)
    for j, (m, _) in enumerate(MEAS):
        lo, hi = lims[m]
        if np.isfinite(lo):
            pad = (hi - lo) * 0.06 + 0.005
            axes[0, j].set_xlim(lo - pad, hi + pad)
    handles = [Line2D([], [], marker="D", color="#666666", markeredgecolor="black", linestyle="", markersize=4,
                      label="the half (colour: flag)"),
               Line2D([], [], marker="D", markerfacecolor="white", markeredgecolor="#666666", linestyle="",
                      markersize=4, label="half not separable from study or not assessable"),
               Line2D([], [], marker="o", markerfacecolor="none", markeredgecolor=S.VERDICT_COLOURS["matters"],
                      linestyle="", markersize=7, label=f"p ≤ {P_CUT} (structure changes)"),
               *([Line2D([], [], marker="o", color=S.NULL_COLOUR, linestyle="", markersize=2.5,
                         label="matched random subsets"),
                  Line2D([], [], marker="o", markerfacecolor="none", markeredgecolor=S.NULL_COLOUR, linestyle="",
                         markersize=2.5, label="size-only random subsets")] if drew["dots"] else []),
               *([Line2D([], [], color=S.NULL_COLOUR, linewidth=2.4, marker="|", markeredgecolor="#888888",
                         label="random subsets: 5th to 95th percentile, median")] if drew["bars"] else []),
               Patch(facecolor=BAND_COLOUR, label="all donors, 50,000 nuclei (range over seeds)"),
               Line2D([], [], color="black", linestyle="--", linewidth=0.6, label="full data, other seeds (median)")]
    bottom = axes[-1, 0].get_position().y0
    fig.legend(handles=handles, loc="upper center", ncol=3, fontsize=6,
               bbox_to_anchor=(0.5, bottom - 0.32 / fig.get_figheight()))
    stem = S.save(fig, figures_dir() / file_stem("fig", "clustering-calibration"))
    nnull = H.loc[H["null_kind"] == "match", "n_null"]
    nsize = H.loc[H["null_kind"] == "size", "n_null"]
    fig_block("clustering-calibration", stem,
              "Each flag half against random subsets, for the three measures (arm H: the team's protocol with "
              "Harmony). One row per half, with its units (donors; libraries for chemistry, region and sort); the "
              "colour strip and diamond colour give the flag. Diamond: the half's value against the full-data "
              "reference restricted to its nuclei. "
              + ("Grey dots" if drew["dots"] else "Grey bars (5th to 95th percentile, with the median)") +
              ": the same measure for random subsets of the same size "
              f"({med_range(nnull, 0)} matched on units per study and condition for testable halves; "
              f"{med_range(nsize, 0) if len(nsize) else 'no'} size-only subsets"
              + (", open dots," if drew["dots"] else "") +
              " for halves not separable from study, which are shown but given no verdict). Ringed: the half falls at or below the cut-off "
              f"(p ≤ {P_CUT}) on that measure. Blue band: the range of the same measure for 50,000 random nuclei from "
              "all donors (the ceiling at the size every half is run at); dashed line: the median over other seeds "
              "of the full data. Every run has at most 50,000 nuclei. The spread of the random subsets is the "
              "interval against which each half is read. Source: B4 `headline.tsv`, `all_runs.tsv`, `ceiling.tsv` (custom team's "
              "excGSE263468 and ALL objects; fable5.1 team's excGSE263468 object, sex only, with the fable5.1 "
              "protocol).", paths)


def fig_recovery(CR, RC, H, paths):
    tags = [t for t in ("EXC_custom", "ALL_custom") if t in set(CR["tag"])]
    if not tags:
        return False
    cols = {t: H[H["tag"] == t].reset_index(drop=True) for t in tags}
    rcs = {t: RC[(RC["tag"] == t) & (RC["arm"] == "H")].sort_values("ref_cluster").reset_index(drop=True)
           if RC is not None else
           CR[(CR["tag"] == t) & (CR["arm"] == "H")][["ref_cluster", "name"]].drop_duplicates()
           .sort_values("ref_cluster").reset_index(drop=True) for t in tags}
    nmax = max(len(r) for r in rcs.values())
    fig, axes = plt.subplots(1, len(tags), figsize=(S.TEXT_WIDTH_IN, 0.105 * nmax + 2.3), squeeze=False,
                             gridspec_kw={"width_ratios": [len(cols[t]) for t in tags], "wspace": 0.95})
    cmap = plt.get_cmap("cividis")
    for ax, tag in zip(axes[0], tags):
        h, rc = cols[tag], rcs[tag]
        cr = CR[(CR["tag"] == tag) & (CR["arm"] == "H")].set_index(["ref_cluster", "half_id"])
        for i, rr in rc.iterrows():
            c = int(rr["ref_cluster"])
            for j, hr in h.iterrows():
                key = (c, hr["half_id"])
                if key not in cr.index or hr["verdict_H"] == "not run":
                    ax.add_patch(Rectangle((j - 0.5, i - 0.5), 1, 1, facecolor="white", edgecolor="#EEEEEE",
                                           linewidth=0.2))
                    continue
                x = cr.loc[key]
                J = x.get("best_J", np.nan)
                fate = s(x.get("fate"))
                if fate.startswith("absent") or not np.isfinite(J):
                    ax.add_patch(Rectangle((j - 0.5, i - 0.5), 1, 1, facecolor="#EFEFEF", edgecolor="#BBBBBB",
                                           linewidth=0, hatch="...."))
                    continue
                ax.add_patch(Rectangle((j - 0.5, i - 0.5), 1, 1, facecolor=cmap(float(J)), edgecolor="white",
                                       linewidth=0.3))
                if fate == "lost with the flag":
                    ax.add_patch(Rectangle((j - 0.45, i - 0.45), 0.9, 0.9, facecolor="none",
                                           edgecolor=S.VERDICT_COLOURS["matters"], linewidth=1.3, zorder=5))
                elif fate == "lost with size":
                    ax.scatter([j], [i], s=3, marker="o", color="white", zorder=5, linewidths=0)
                elif fate.startswith("dissolved"):
                    ax.scatter([j], [i], s=5, marker="x", color="white", zorder=5, linewidths=0.5)
        # flag strip and status above the columns
        for j, hr in h.iterrows():
            ns = hr["cat_H"] not in ("matters", "no detectable effect")
            ax.add_patch(Rectangle((j - 0.5, -1.6), 1, 0.9, facecolor=S.FLAG_COLOURS.get(hr["flag"], S.GREY),
                                   edgecolor="white", linewidth=0.3, clip_on=False, hatch="////" if ns else ""))
            if hr["cat_H"] == "matters":
                ax.text(j, -2.0, "▼", ha="center", va="bottom", fontsize=5, color=S.VERDICT_COLOURS["matters"],
                        clip_on=False)
        prev = None
        for j, hr in h.iterrows():
            if prev is not None and hr["flag"] != prev:
                ax.axvline(j - 0.5, color="black", linewidth=0.5)
            prev = hr["flag"]
        ax.set_xlim(-0.5, len(h) - 0.5)
        ax.set_ylim(len(rc) - 0.5, -1.7)
        ax.set_xticks(range(len(h)), [half_label(r["flag"], r["group"]) for _, r in h.iterrows()], rotation=90,
                      fontsize=5.2)
        ylab = []
        for _, rr in rc.iterrows():
            tagm = ""
            if "top_study_frac" in rr.index and has(rr, "top_study_frac") and rr["top_study_frac"] >= 0.9:
                tagm += " ◆"
            if "top_donor_frac" in rr.index and has(rr, "top_donor_frac") and rr["top_donor_frac"] >= 0.9:
                tagm += " ●"
            n = f" ({rr['n_cells'] / 1000:.0f}k)" if has(rr, "n_cells") and rr["n_cells"] >= 1000 else \
                (f" ({int(rr['n_cells'])})" if has(rr, "n_cells") else "")
            ylab.append(f"{s(rr['name'])[:24]}{n}{tagm}")
        ax.set_yticks(range(len(rc)), ylab, fontsize=4.9)
        ax.tick_params(length=0)
        ax.spines[:].set_visible(False)
        ax.set_title(f"{OBJ_LABEL[tag]}: {len(rc)} reference clusters", fontsize=7, pad=12)
    sm = plt.cm.ScalarMappable(cmap=cmap, norm=plt.Normalize(0, 1))
    cb = fig.colorbar(sm, ax=list(axes[0]), orientation="horizontal", fraction=0.025, pad=0.17, aspect=45)
    cb.set_label("Best Jaccard of the reference cluster with any of the half's clusters (0.5 or less: dissolved)",
                 fontsize=6.2)
    cb.ax.tick_params(labelsize=6)
    cb.ax.axvline(J_LOST, color="white", linewidth=0.8)
    handles = [Patch(facecolor="none", edgecolor=S.VERDICT_COLOURS["matters"], linewidth=1.3,
                     label="lost with the flag (below the 5th percentile of matched subsets, whose median > 0.5)"),
               Line2D([], [], marker="o", color="#00204D", markerfacecolor="white", markeredgecolor="#00204D",
                      linestyle="", markersize=3, label="lost with size (matched subsets lose it too)"),
               Line2D([], [], marker="x", color="#00204D", linestyle="", markersize=3,
                      label="dissolved, within the random range or no matched null"),
               Patch(facecolor="#EFEFEF", hatch="....", edgecolor="#BBBBBB", label="absent: < 30 nuclei in the half"),
               Patch(facecolor="white", edgecolor="#DDDDDD", label="blank column: half not run"),
               Patch(facecolor="#999999", hatch="////", edgecolor="white",
                     label="strip hatched: half not separable from study or not assessable (no verdict)")]
    fig.legend(handles=handles, loc="upper center", ncol=2, fontsize=5.8,
               bbox_to_anchor=(0.5, cb.ax.get_position().y0 - 0.45 / fig.get_figheight()))
    stem = S.save(fig, figures_dir() / file_stem("fig", "clustering-recovery"))
    donor_mark = " ●: at least 90% from one donor." if RC is not None and "top_donor_frac" in RC.columns else ""
    fig_block("clustering-recovery", stem,
              "Which full-data populations come back in which half. Rows: the reference clusters (Leiden, resolution "
              "1, on every nucleus of the custom team's object, arm H), named by the team's majority label, with "
              f"their size; ◆: at least 90% of the cluster's nuclei from one study.{donor_mark} Columns: the halves, "
              "grouped by "
              "flag (colour strip; ▼ structure changes for the whole partition). Shade: the cluster's best Jaccard "
              "with any of the half's clusters, on the shared nuclei (Hennig 2007: 0.5 or less is dissolved, above "
              "0.75 recovered). Orange box: lost with the flag, by B4's rule (Jaccard 0.5 or less, below the 5th "
              "percentile of the same cluster across the matched random subsets, whose median is above 0.5). A "
              "cluster missing from a half for lack of nuclei is a matter of composition, not structure: a cluster "
              "made by one study or donor disappears from every half without them. One run per half and up to "
              "50,000 nuclei; the random subsets give the reference range. Source: B4 `cluster_recovery.tsv`, "
              "`reference_clusters.tsv` (custom team's excGSE263468 and ALL objects).", paths)
    return True


def umap_panels(H, L):
    """(object, panel id, title) for the UMAP figure: the primary object's full data and testable halves, and in
    ALL the full data and any half whose structure changes."""
    out = []
    for tag in ("EXC_custom", "ALL_custom"):
        if tag not in L:
            continue
        h = H[(H["tag"] == tag)]
        if tag == "EXC_custom":
            sel = h[h["cat_H"].isin(["matters", "no detectable effect"])]
        else:
            sel = h[h["cat_H"] == "matters"]
            if not len(sel) and out:
                continue
        avail = set(L[tag]["panel"])
        if "full data" in avail:
            out.append((tag, "full data", f"{OBJ_LABEL[tag]}\nfull data (reference)"))
        for _, r in sel.iterrows():
            if r["run_id"] in avail:
                out.append((tag, r["run_id"], f"{OBJ_LABEL[tag]}\n{half_label(r['flag'], r['group'])} "
                                              f"({units_text(r, short=True)})"))
    return out


def fig_umap(H, paths_extra):
    L = {}
    for tag in ("EXC_custom", "ALL_custom"):
        fp = LAYOUTS / f"{tag}.parquet"
        if fp.exists():
            L[tag] = pd.read_parquet(fp)
    panels = umap_panels(H, L) if L else []
    if panels:
        ncol = 3
        nrow = int(np.ceil(len(panels) / ncol))
        fig, axes = plt.subplots(nrow, ncol, figsize=(S.TEXT_WIDTH_IN, 2.15 * nrow + 0.3), squeeze=False,
                                 gridspec_kw={"wspace": 0.04, "hspace": 0.16})
        for ax, (tag, pid, title) in zip(axes.ravel(), panels):
            d = L[tag][L[tag]["panel"] == pid]
            d = d.sample(frac=1, random_state=0)
            cols = [CLUSTER_PALETTE[int(c) % len(CLUSTER_PALETTE)] for c in d["ref_cluster"]]
            ax.scatter(d["x"], d["y"], s=0.12, c=cols, linewidths=0, rasterized=True)
            med = d.groupby("ref_cluster")[["x", "y"]].median()
            nper = d["ref_cluster"].value_counts()
            for c, xy in med.iterrows():
                if nper.get(c, 0) >= max(30, 0.004 * len(d)):
                    ax.text(xy["x"], xy["y"], str(int(c)), fontsize=3.9, ha="center", va="center", color="black",
                            bbox=dict(boxstyle="round,pad=0.05", facecolor="white", edgecolor="none", alpha=0.6))
            ax.set_title(title, fontsize=6, loc="center", fontweight="normal")
            ax.set_xticks([])
            ax.set_yticks([])
            for sp in ax.spines.values():
                sp.set_visible(False)
        for ax in axes.ravel()[len(panels):]:
            ax.axis("off")
        stem = S.save(fig, figures_dir() / file_stem("fig", "clustering-umap"))
        n = int(L[panels[0][0]].groupby("panel").size().median())
        fig_block("clustering-umap", stem,
                  "The full data and each testable half of the custom team's excGSE263468 object (and, in ALL, the "
                  "full data and any half whose structure changes), each half in its own UMAP (computed on the "
                  "half's own Harmony embedding), every nucleus coloured and numbered by its full-data reference "
                  f"cluster (numbers as in the recovery figure; colours repeat, numbers do not). About {n:,} random "
                  "nuclei per panel. A picture only: UMAP distorts distances and neighbourhoods, and no conclusion is "
                  "drawn from it; the measures in the calibration figure decide. Source: B4's UMAP coordinates on "
                  "NEMO (`work/<object>/reference/seed0/umap_H.npy` and each half's `results/half__*_umap.npz`), "
                  "subsampled into `analyses/report/inputs/b4_layouts/`.",
                  [LAYOUTS / f"{t}.parquet" for t in L] + paths_extra)
        return "layouts"
    # fallback: B4's own figures, composed
    pngs = []
    h = H[(H["tag"] == "EXC_custom") & H["cat_H"].isin(["matters", "no detectable effect"])]
    for flag in [f for f in S.FLAG_ORDER if f in set(h["flag"])]:
        p = D / "figures" / "EXC_custom" / f"umap_{flag}.png"
        if p.exists():
            pngs.append((flag, p))
    if not pngs:
        return ""
    imgs = [plt.imread(p) for _, p in pngs]
    hts = [im.shape[0] / im.shape[1] for im in imgs]
    fig, axes = plt.subplots(len(imgs), 1, figsize=(S.TEXT_WIDTH_IN, S.TEXT_WIDTH_IN * sum(hts) + 0.2),
                             gridspec_kw={"height_ratios": hts, "hspace": 0.05}, squeeze=False)
    for ax, im in zip(axes[:, 0], imgs):
        ax.imshow(im, interpolation="lanczos")
        ax.axis("off")
    stem = S.save(fig, figures_dir() / file_stem("fig", "clustering-umap"))
    fig_block("clustering-umap", stem,
              "B4's UMAPs of the custom team's excGSE263468 object: in each row the full data (reference) and the two "
              f"halves of one flag ({words_list([S.FLAG_LABELS[f] for f, _ in pngs])}), each half in its own UMAP, "
              "every nucleus coloured by its full-data reference cluster (B4's colours, which repeat). A picture "
              "only: UMAP distorts distances and neighbourhoods, and no conclusion is drawn from it. Source: B4 "
              "`figures/EXC_custom/umap_<flag>.png`, composed unchanged.", [p for _, p in pngs])
    return "B4 figures"


# ------------------------------------------------------------------------------------------------ values and text
def changes_clause(h, arm) -> str:
    ch = h[h[f"cat_{arm}"] == "matters"]
    if not len(ch):
        return "in no half"
    items = [f"{half_label(r['flag'], r['group'])} (AMI {ordinal(r.get(f'ami_{arm}_pct'))} percentile, p "
             f"{f_p(r.get(f'ami_{arm}_p'))}; neighbourhood preservation {ordinal(r.get(f'knn_pres_{arm}_pct'))}, "
             f"p {f_p(r.get(f'knn_pres_{arm}_p'))})" for _, r in ch.iterrows()]
    return f"in {len(ch)}: {words_list(items)}"


def values(H, CR, RC, V):
    tags = [t for t in OBJECTS if t in set(H["tag"])]
    cus = [OBJ_POOL[t] for t in ("EXC_custom", "ALL_custom") if t in tags]
    desc = []
    if cus:
        desc.append(f"the custom team's {' and '.join(cus)} object{'s' if len(cus) > 1 else ''}")
    if "EXC_fable" in tags:
        fl = words_list([FLAG_WORD.get(f, f) for f in S.FLAG_ORDER if f in set(H[H["tag"] == "EXC_fable"]["flag"])])
        desc.append(f"the fable5.1 team's excGSE263468 object ({fl} only, with that team's own protocol)")
    V["objects_desc"] = words_list(desc)
    missing = [OBJ_LABEL[t] for t in OBJECTS if t not in tags]
    V["objects_missing"] = words_list(missing) if missing else "none"
    m = H[H["null_kind"] == "match"]
    V["r_match"] = med_range(m["n_null"], 0) if len(m) else "–"
    sz = H[H["null_kind"] == "size"]
    V["r_size"] = med_range(sz["n_null"], 0) if len(sz) else "–"
    V["n_target_max"] = f_int(pd.to_numeric(H["n_target"]).max())
    V["n_null_short"] = str(int(pd.to_numeric(H.get("null_cells_short", pd.Series(dtype=float))).fillna(0).sum()))
    fb = H[H["hvg_fallback"] != ""]
    V["n_hvg_fallback"] = str(len(fb))
    V["hvg_fallback_clause"] = (
        f"In {len(fb)} half run{'s' if len(fb) > 1 else ''} the per-batch selection of variable genes failed and "
        f"fell back to study as the batch, as the fixed protocol provides "
        f"({words_list([f'{half_label(r.flag, r.group)}, {OBJ_LABEL[r.tag]}' for r in fb.itertuples()])})."
        if len(fb) else "The per-batch selection of variable genes never needed its fallback in a half run.")
    for tag in OBJECTS:
        o = OBJ_SHORT[tag]
        h = H[H["tag"] == tag]
        if not len(h):
            continue
        te = h[h["status"] == "testable"]
        V[f"{o}_n_halves"] = str(len(h))
        V[f"{o}_n_testable"] = str(len(te))
        V[f"{o}_n_ns"] = str(int((h["cat_H"] == "not separable").sum()))
        V[f"{o}_n_na"] = str(int((h["cat_H"] == "not assessable").sum()))
        nr = h[h["cat_H"] == "awaiting result"]
        V[f"{o}_n_notrun"] = str(len(nr))
        V[f"{o}_notrun_clause"] = (f" ({words_list([half_label(r.flag, r.group) for r in nr.itertuples()])} "
                                   f"{'was' if len(nr) == 1 else 'were'} not run)") if len(nr) else ""
        V[f"{o}_expected_chance"] = f_num(0.05 * len(te), 1)
        V[f"{o}_testable_flags"] = words_list([FLAG_WORD.get(f, f) for f in S.FLAG_ORDER if f in set(te["flag"])])
        nsf = [FLAG_WORD.get(f, f) for f in S.FLAG_ORDER if f != "study" and
               f in set(h[h["cat_H"] == "not separable"]["flag"])]
        V[f"{o}_ns_flags"] = words_list(nsf) if nsf else "no flag"
        V[f"{o}_ns_flags_cap"] = V[f"{o}_ns_flags"][:1].upper() + V[f"{o}_ns_flags"][1:]
        V[f"{o}_n_ns_flags"] = str(len(nsf))
        for arm in ("H", "U"):
            V[f"{o}_n_changes_{arm}"] = str(int((h[f"cat_{arm}"] == "matters").sum()))
            V[f"{o}_changes_clause_{arm}"] = changes_clause(h, arm)
            V[f"{o}_n_hold_{arm}"] = str(int((h[f"cat_{arm}"] == "no detectable effect").sum()))
            tt = h[h[f"cat_{arm}"].isin(["matters", "no detectable effect"])]
            for mm in ("ami", "knn_pres", "mean_best_jaccard"):
                if f"{mm}_{arm}_pct" in tt.columns and tt[f"{mm}_{arm}_pct"].notna().any():
                    V[f"{o}_{mm}_pct_range_{arm}"] = f"{ordinal(tt[f'{mm}_{arm}_pct'].min())} and " \
                                                     f"{ordinal(tt[f'{mm}_{arm}_pct'].max())}"
                    V[f"{o}_{mm}_range_{arm}"] = f_range(tt[f"{mm}_{arm}"], 3)
                else:
                    V[f"{o}_{mm}_pct_range_{arm}"] = V[f"{o}_{mm}_range_{arm}"] = "–"
        both = h[h["cat_H"].isin(["matters", "no detectable effect"]) & h["cat_U"].isin(["matters",
                                                                                          "no detectable effect"])]
        dis = both[both["cat_H"] != both["cat_U"]]
        V[f"{o}_n_arm_disagree"] = str(len(dis))
        V[f"{o}_arm_disagree"] = words_list([f"{half_label(r.flag, r.group)} ({r.verdict_H.replace('structure ', '')}"
                                             f" with Harmony, {r.verdict_U.replace('structure ', '')} without)"
                                             for r in dis.itertuples()]) if len(dis) else "no half"
        part = te[[len(r["studies_whole"]) > 0 for _, r in te.iterrows()]]
        V[f"{o}_partial_split"] = words_list([f"{half_label(r.flag, r.group)} (whole: "
                                              f"{r.studies_whole.replace(',', ', ')})" for r in part.itertuples()]) \
            if len(part) else "none"
        one = te[[len([x for x in r["studies_split"].split(",") if x]) == 1 for _, r in te.iterrows()]]
        by_st = {}
        for r in one.itertuples():
            by_st.setdefault(r.studies_split, [])
            if FLAG_WORD.get(r.flag, r.flag) not in by_st[r.studies_split]:
                by_st[r.studies_split].append(FLAG_WORD.get(r.flag, r.flag))
        V[f"{o}_one_study_split"] = "; ".join(f"{words_list(fl)}, within {st}" for st, fl in by_st.items()) \
            if by_st else "none"
        V[f"{o}_units_range"] = f_range(te["n_units"], 0) if len(te) else "–"
        if CR is not None:
            c = CR[(CR["tag"] == tag) & (CR["arm"] == "H")]
            fate = c["fate"].map(s)
            V[f"{o}_n_ref_clusters_seen"] = str(c["ref_cluster"].nunique())
            lf = c[fate == "lost with the flag"]
            V[f"{o}_n_lost_flag"] = str(len(lf))
            V[f"{o}_lost_flag_clause"] = (
                f"{len(lf)} (" + words_list([f"{r.name} in {half_label(r.flag, r.group)} (best Jaccard "
                                             f"{f_num(r.best_J, 2)}; matched subsets' median {f_num(r.null_median_J, 2)})"
                                             for r in lf.itertuples()]) + ")") if len(lf) else "none"
            ls_ = c[fate == "lost with size"]
            V[f"{o}_n_lost_size_clusters"] = str(ls_["ref_cluster"].nunique())
            V[f"{o}_lost_size_clause"] = (
                f"{ls_['ref_cluster'].nunique()} cluster{'s' if ls_['ref_cluster'].nunique() > 1 else ''} "
                f"({words_list(sorted(set(ls_['name'].map(s))))}) dissolve{'' if ls_['ref_cluster'].nunique() > 1 else 's'}"
                f" in most matched random subsets too, in {len(ls_)} cluster-and-half pair{'s' if len(ls_) > 1 else ''}"
                f": lost with size, not with the flag") if len(ls_) else \
                "No cluster dissolves in a half because the matched random subsets lose it too"
            dr = c[fate == "dissolved, within the null range"]
            V[f"{o}_n_dissolved_in_range"] = str(len(dr))
            ab_te = c[fate.str.startswith("absent") & (c["status"] == "testable")]
            V[f"{o}_n_absent_testable"] = str(len(ab_te))
            V[f"{o}_absent_testable"] = words_list([f"{r.name} in {half_label(r.flag, r.group)}"
                                                    for r in ab_te.itertuples()]) if len(ab_te) else "none"
            held = c[(c["status"] == "testable") & (fate == "held")]
            ass = c[(c["status"] == "testable") & ~fate.str.startswith("absent")]
            V[f"{o}_n_held"] = str(len(held))
            V[f"{o}_n_assessable_pairs"] = str(len(ass))
            V[f"{o}_share_held"] = f"{100 * len(held) / len(ass):.0f}%" if len(ass) else "–"
            dn = c[(c["status"] != "testable") & fate.str.startswith("dissolved")]
            V[f"{o}_n_dissolved_ns"] = str(len(dn))
            if RC is not None:
                rc = RC[(RC["tag"] == tag) & (RC["arm"] == "H")]
                if "top_study_frac" in rc.columns:
                    one_st = rc[pd.to_numeric(rc["top_study_frac"], errors="coerce") >= 0.9]
                    V[f"{o}_n_one_study_clusters"] = str(len(one_st))
                    V[f"{o}_one_study_clusters"] = words_list([f"{r.name} ({r.top_study})"
                                                               for r in one_st.itertuples()]) if len(one_st) else "none"
    # the team check: fable5.1's sex halves against the custom team's
    fx, cx = H[(H["tag"] == "EXC_fable")], H[(H["tag"] == "EXC_custom")]
    if len(fx) and len(cx):
        pairs = []
        for _, r in fx.iterrows():
            q = cx[cx["half_id"] == r["half_id"]]
            pairs.append((half_name(r["flag"], r["group"]), r["cat_H"], q["cat_H"].iloc[0] if len(q) else ""))
        same = all(a == b for _, a, b in pairs)
        word = {"matters": "changes", "no detectable effect": "holds", "not separable": "not separable",
                "not assessable": "not assessable", "awaiting result": "not run"}
        groups = {}
        for n, a, _ in pairs:
            groups.setdefault(word[a], []).append(n)
        V["fable_clause"] = (
            "On the fable5.1 team's own object, with that team's own protocol, " +
            words_list([f"the {words_list(ns)} half {w}" if len(ns) == 1 else f"the {words_list(ns)} halves "
                        f"{'hold' if w == 'holds' else 'change' if w == 'changes' else 'are ' + w}"
                        for w, ns in groups.items()]) +
            (": the same verdicts as on the custom team's object, so the answer does not depend on the team's "
             "processing." if same else
             ": not the same verdicts as on the custom team's object (" +
             words_list([f"{n} {word[b]}" for n, _, b in pairs]) + "), so the answer depends on the team's "
                                                                   "processing."))
    else:
        V["fable_clause"] = ""


def body(V, made_umap: str) -> str:
    """The section text. Every number is a {{v:s4.*}} placeholder filled by assemble.py from values/s4.json."""
    d = V.d

    def v(k):
        return "{{v:s4." + k + "}}"

    has_exc = "exc_n_halves" in d
    has_all = "all_n_halves" in d
    out = [
        f"The most basic finding of the pooled data is its cell populations: the clusters that an embedding and "
        f"clustering find. B4 asked whether they come back when the data are cut by a flag. It ran one fixed "
        f"protocol, the team's own (variable genes, normalisation, PCA, Harmony by batch, a nearest-neighbour graph, "
        f"Leiden at the team's resolution; fixed before any result), on every nucleus of an object, which gives the "
        f"*reference* clusters; then on each half of each flag; and compared each half with the reference "
        f"restricted to the same nuclei. A smaller dataset clusters differently whatever the flag, so each half was "
        f"judged against random subsets with the same number of donors (libraries, for chemistry, region and sort) "
        f"from each study and condition: {v('r_match')} per half, every run on at most {v('n_target_max')} nuclei. A "
        f"flag changes the structure only if its half does worse than these matched subsets: p ≤ 0.025 for the "
        f"agreement of the whole partition (adjusted mutual information, AMI) or for the share of each nucleus's "
        f"neighbours that it keeps. Objects: {v('objects_desc')}.", ""]
    if not has_exc:
        out += [f"B4's tables for the custom team's excGSE263468 object are not yet in; objects missing: "
                f"{v('objects_missing')}.", ""]
    ans = ["**The answer.**"]
    if has_exc:
        ans.append(
            f"In the custom team's excGSE263468 object, {v('exc_n_hold_H')} of {v('exc_n_testable')} testable halves "
            f"({v('exc_testable_flags')}) keep the structure as well as matched random subsets do, and the structure "
            f"changes {v('exc_changes_clause_H')}{v('exc_notrun_clause')}. About {v('exc_expected_chance')} "
            f"would be expected by chance alone: the rule allows a 5% false-positive rate per half and nothing is "
            f"corrected across halves. The testable halves sit between the {v('exc_ami_pct_range_H')} percentiles of "
            f"their random subsets for AMI, and between the {v('exc_knn_pres_pct_range_H')} for neighbourhood "
            f"preservation. {v('exc_ns_flags_cap')} take whole studies in this pool, so a half differs from the full "
            f"data in study as much as in the flag: not separable from study (measured against size-only random "
            f"subsets and shown, but given no verdict), as is leaving out a study.")
    if has_all:
        ans.append(
            f"In ALL, where GSE263468's libraries divide chemistry, region and sort inside that one study, "
            f"{v('all_n_hold_H')} of {v('all_n_testable')} testable halves hold and the structure changes "
            f"{v('all_changes_clause_H')}{v('all_notrun_clause')}; about {v('all_expected_chance')} would be expected "
            f"by chance.")
    if d.get("fable_clause"):
        ans.append(v("fable_clause"))
    out += [" ".join(ans), "", "{{insert:tab:clustering-headline}}", "", "{{insert:fig:clustering-calibration}}", ""]
    if has_exc:
        out += [f"**With and without integration.** Without Harmony, in excGSE263468 the structure changes "
                f"{v('exc_changes_clause_U')}"
                + (f"; in ALL it changes {v('all_changes_clause_U')}" if has_all else "")
                + f". The two versions of the protocol disagree on {v('exc_arm_disagree')} in excGSE263468"
                + (f" and on {v('all_arm_disagree')} in ALL" if has_all else "")
                + ". Integration across batches is part of the team's protocol, so the version with Harmony carries "
                  "the verdict.", ""]
    if "exc_n_ref_clusters_seen" in d:
        txt = (f"**Which populations.** In the testable halves of the excGSE263468 object, "
               f"{v('exc_share_held')} of the {v('exc_n_assessable_pairs')} pairs of a reference cluster "
               f"({v('exc_n_ref_clusters_seen')} clusters) and a half in which it has at least 30 nuclei keep a best "
               f"Jaccard above 0.5. By B4's rule a cluster is lost with a flag when its best Jaccard in the half is "
               f"0.5 or less, below the 5th percentile of the same cluster in the matched random subsets, whose median "
               f"is above 0.5. Cases in excGSE263468: {v('exc_lost_flag_clause')}")
        if "all_n_lost_flag" in d:
            txt += f"; in ALL: {v('all_lost_flag_clause')}"
        txt += (f". With about {v('exc_n_ref_clusters_seen')} clusters per half and no correction across them, a few "
                f"such cases are expected by chance; each needs reading against what makes the cluster. "
                f"{v('exc_lost_size_clause')}. A cluster with fewer than 30 nuclei in a half is absent there, a "
                f"matter of composition rather than structure ({v('exc_n_absent_testable')} pairs in the testable "
                f"halves). Clusters made by one study (◆ in the figure"
                + (f"; {v('exc_n_one_study_clusters')} in excGSE263468" if "exc_n_one_study_clusters" in d else "")
                + ") or by one donor (section 3) vanish from every half that lacks them, and their loss says nothing "
                  "about the flag.")
        out += [txt, "", "{{insert:fig:clustering-recovery}}", ""]
    if "exc_seed_ami_H" in d or "exc_cellsub_ami_H" in d:
        txt = "**The ceiling.** The clustering is not exactly reproducible even on the same data."
        if "exc_seed_ami_H" in d:
            txt += (f" Rerun on every nucleus of the excGSE263468 object with {v('exc_seed_n_H')} other seeds, the "
                    f"reference agrees with itself at a median AMI of {v('exc_seed_ami_mr_H')}.")
        if "exc_cellsub_ami_H" in d:
            txt += (f" On {v('n_target_max')} random nuclei from all donors, the size every half is run at, the median AMI "
                    f"is {v('exc_cellsub_ami_mr_H')} over {v('exc_cellsub_n_H')} seeds: the most a half can be "
                    f"expected to reach. The testable halves reach {v('exc_ami_range_H')}.")
        if "exc_ref_vs_team_H" in d:
            txt += (f" B4's reference agrees with the clustering the custom team deposited at an AMI of "
                    f"{v('exc_ref_vs_team_H')}, so the protocol was reproduced.")
        out += [txt, "", "{{insert:tab:clustering-ceiling}}", ""]
    if made_umap:
        out += ["{{insert:fig:clustering-umap}}", ""]
    else:
        out += [f"{num('fig', 'clustering-umap')}, the UMAPs (a picture only), awaits B4's UMAP coordinates.", ""]
    cav = ["**Caveats specific to this analysis.**", "",
           "- The labels that name the clusters are the teams' own, not made blind, and every object is after its "
           "team's quality control.",
           "- Chemistry, region and sort take whole studies in excGSE263468 and cannot be separated from study there"
           + (f"; in ALL they are tested only inside the one study they divide ({v('all_one_study_split')})."
              if has_all else "."),
           f"- Where a flag divides some studies and takes others whole, the test speaks for the divided studies only "
           f"(the whole ones are identical in the half and in every random subset): {v('exc_partial_split')}."
           if has_exc else None,
           f"- Every run uses at most {v('n_target_max')} nuclei, a compute limit fixed before any run; the ceiling "
           f"at that size is in the ceiling table.",
           "- Each half is run once, with its own seed; each random subset has its own seed too, so their spread "
           "includes the seed-to-seed variation.",
           f"- {v('hvg_fallback_clause')}",
           "- The UMAPs are pictures; every conclusion here rests on the three measures."]
    out += [c for c in cav if c is not None]
    return "\n".join(out) + "\n"


def write_verdicts(H, CR):
    rows = []
    for pool, tag in PRIMARY.items():
        h = H[H["tag"] == tag]
        if not len(h):
            continue
        for flag in [f for f in S.FLAG_ORDER if f in set(h["flag"])]:
            g = h[h["flag"] == flag]
            cats = set(g["cat_H"])
            if "matters" in cats:
                cat = "matters"
            elif "no detectable effect" in cats:
                cat = "no detectable effect"
            elif cats == {"not separable"}:
                cat = "not separable"
            elif "not assessable" in cats:
                cat = "not assessable"
            else:
                cat = "awaiting result"
            te = g[g["cat_H"].isin(["matters", "no detectable effect"])]
            if cat == "matters":
                det = "structure changes in " + ", ".join(half_name(r.flag, r.group) for r in g.itertuples()
                                                          if r.cat_H == "matters")
            elif cat == "no detectable effect":
                det = f"{len(te)} of {len(g)} halves hold against matched subsets"
                nr = int((g["cat_H"] == "awaiting result").sum())
                if nr:
                    det += f", {nr} not run"
            elif cat == "not separable":
                det = "each study left out" if flag == "study" else "takes whole studies"
            elif cat == "not assessable":
                det = "too few units or nuclei in a half"
            else:
                det = "not run"
            ones = sorted({x for r in te.itertuples() for x in r.studies_split.split(",") if x})
            if len(te) and len(ones) == 1:
                det += f" (within {ones[0]} only)"
            partial = 0
            if CR is not None:
                lf = CR[(CR["tag"] == tag) & (CR["arm"] == "H") & (CR["flag"] == flag) &
                        (CR["fate"].map(s) == "lost with the flag")]
                partial = len(lf)
                if partial:
                    det += f"; {partial} cluster(s) lost with the flag"
            u = g[g["cat_U"] == "matters"]
            if cat == "no detectable effect" and len(u):
                det += "; changes without integration in " + ", ".join(half_name(r.flag, r.group)
                                                                      for r in u.itertuples())
            if pool == "excGSE263468" and flag == "sex":
                fb = H[(H["tag"] == "EXC_fable") & (H["flag"] == "sex")]
                if len(fb):
                    fc = set(fb["cat_H"])
                    det += "; fable5.1 check: " + ("changes" if "matters" in fc else "holds" if
                                                   "no detectable effect" in fc else "not run")
            rows.append({"analysis": KEY, "pool": pool, "flag": flag, "flag_detail": flag, "category": cat,
                         "detail": det, "partial": partial})
    out = build_root() / "verdicts"
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(out / f"{KEY}.tsv", sep="\t", index=False)


# ------------------------------------------------------------------------------------------------ UMAP inputs
def fetch_umaps(n_per_panel: int = 30000):
    """Copy B4's UMAP coordinates from NEMO (read only) and keep a random subsample per panel in
    analyses/report/inputs/b4_layouts/<object>.parquet. Run by hand once B4's half runs exist; the build never
    connects to NEMO."""
    if test_mode():
        sys.exit("--fetch-umaps does not run in test mode")
    work = f"{NEMO_ANALYSES}/{FOLDER}/work"
    LAYOUTS.mkdir(parents=True, exist_ok=True)
    for tag in ("EXC_custom", "ALL_custom"):
        tmp = Path(tempfile.mkdtemp(prefix=f"b4umap_{tag}_", dir=TMP if TMP.exists() else None))
        cmd = (f"cd {work}/{tag} && ls reference/seed0/umap_H.npy reference/seed0/clusters_H.npy design/halves.tsv "
               f"$(ls results/half__*__r000_umap.npz 2>/dev/null) 2>/dev/null | tar cf - -T -")
        with open(tmp / "x.tar", "wb") as fh:
            r = subprocess.run(["ssh", "-o", "ConnectTimeout=20", "nemo", cmd], stdout=fh)
        if r.returncode != 0 or (tmp / "x.tar").stat().st_size == 0:
            print(f"{tag}: nothing fetched")
            continue
        subprocess.run(["tar", "xf", "x.tar"], cwd=tmp, check=True)
        if not (tmp / "reference/seed0/umap_H.npy").exists():
            print(f"{tag}: no reference UMAP yet")
            continue
        rng = np.random.default_rng(0)
        um = np.load(tmp / "reference/seed0/umap_H.npy")
        cl = np.load(tmp / "reference/seed0/clusters_H.npy")
        idx = np.sort(rng.choice(len(um), min(n_per_panel, len(um)), replace=False))
        parts = [pd.DataFrame({"panel": "full data", "x": um[idx, 0], "y": um[idx, 1], "ref_cluster": cl[idx]})]
        halves = pd.read_csv(tmp / "design/halves.tsv", sep="\t", keep_default_na=False)
        for hid in halves.loc[halves["duplicate_of"] == "", "half_id"]:
            f = tmp / "results" / (f"half__{hid}__r000".replace(" ", "_").replace("/", "-") + "_umap.npz")
            if not f.exists():
                continue
            z = np.load(f)
            rows, xy = z["rows"], z["umap_H"]
            k = np.sort(rng.choice(len(rows), min(n_per_panel, len(rows)), replace=False))
            parts.append(pd.DataFrame({"panel": hid, "x": xy[k, 0], "y": xy[k, 1], "ref_cluster": cl[rows[k]]}))
        out = pd.concat(parts, ignore_index=True)
        out["x"] = out["x"].astype("float32")
        out["y"] = out["y"].astype("float32")
        out["ref_cluster"] = out["ref_cluster"].astype("int32")
        out.to_parquet(LAYOUTS / f"{tag}.parquet", index=False)
        print(f"{tag}: {out['panel'].nunique()} panels, {len(out):,} points -> {LAYOUTS / f'{tag}.parquet'}")


# ------------------------------------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fetch-umaps", action="store_true", help="copy B4's UMAP coordinates from NEMO (read only)")
    a = ap.parse_args()
    if a.fetch_umaps:
        fetch_umaps()
        return
    V = Values("s4")
    if not ready():
        frag("s4_body", pending_block(KEY))
        V.write()
        return
    tabs = load()
    H, hp = tabs["headline"]
    R, rp = tabs["all_runs"]
    CR, crp = tabs["cluster_recovery"]
    C, cp = tabs["ceiling"]
    CPC, cpcp = tabs["ceiling_per_cluster"]
    RC, rcp = tabs["reference_clusters"]
    ref, refp = tabs["refcheck"]
    table_headline(H, hp)
    fig_calibration(H, R, C, hp + rp + cp)
    if CR is not None:
        fig_recovery(CR, RC, H, crp + rcp + hp)
    if C is not None:
        table_ceiling(C, RC, ref, cp + cpcp + refp + rcp, V)
    made_umap = fig_umap(H, hp)
    values(H, CR, RC, V)
    V["umap_source"] = made_umap or "none"
    write_verdicts(H, CR)
    frag("s4_body", body(V, made_umap))
    V.write()


if __name__ == "__main__":
    main()
