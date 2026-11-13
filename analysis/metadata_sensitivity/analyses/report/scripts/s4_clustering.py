"""Section 4, clustering sensitivity (B4): do the cell populations that one fixed embedding-and-clustering protocol
finds in the full data come back in each half of each flag, as well as in random subsets matched on donors per
study and condition?

Reads B4's tables, one folder per pooled object (analyses/metadata_sensitivity_clustering/tables/<object>/, objects
EXC_custom, ALL_custom, EXC_fable; flat names <object>_<table>.tsv are accepted too): headline.tsv (one row per
half), all_runs.tsv (every run), cluster_recovery.tsv (each reference cluster in each half), ceiling.tsv and
ceiling_per_cluster.tsv (other seeds of the full data; all donors at 50,000 nuclei), reference_clusters.tsv; the
reference against the team's own clustering from any table with an `ami_*vs_team*` column or, failing that, from
B4's reference info.json fetched with the UMAPs. For the UMAP figure: analyses/report/inputs/b4_layouts/<object>.parquet
(made from B4's NEMO run files by `python s4_clustering.py --fetch-umaps`, read only on NEMO; the build itself never
connects), or failing that B4's own figures/<object>/umap_<flag>.png. Also B4's report.md (its date) and B1's
flag_medians.json (the age and PMI medians in the half labels).
Writes figures 4.1-4.3, tables 4.1-4.2, values s4.*, the whole section body (fragment s4_body: text with value
placeholders and the figure and table inserts) and build/verdicts/B4.tsv for the summary.

No B4 file is read until B4 is marked included in analyses.json (or `--assume-included`, to check a build before
that); empty or missing tables count as not there. Until a headline table exists the section is the pending block.
While parts of B4 are unfinished the section is marked interim, part by part (final, interim with subset counts,
pending with B4's expected time); every output of this script is cleared at the start of each run, so the section
refreshes cleanly when B4's final tables replace the interim ones.
Test mode (REPORT_TEST_MODE=1) reads scripts/test_data/s4/ (make_test_data.py there).
"""
from __future__ import annotations

import argparse
import json
import re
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
from rcommon import (ANALYSES, NEMO_ANALYSES, REPORT, TEST_DATA, Values, analysis_dir, build_root, f_int, f_num, f_p,
                     f_range, fig_block, figures_dir, file_stem, frag, included, num, out_root, pending_block, read_tsv,
                     table_block, test_mode, words_list)

KEY = "B4"
FOLDER = "metadata_sensitivity_clustering"
D = (TEST_DATA / "s4" / FOLDER) if test_mode() else analysis_dir(FOLDER)
T = D / "tables"
LAYOUTS = (TEST_DATA / "s4" / "report_inputs" if test_mode() else REPORT / "inputs") / "b4_layouts"
MEDIANS = analysis_dir("metadata_structure") / "tables" / "flag_medians.json"
TMP = Path("/private/var/folders/bz/mcd91b7943dgjb_pkmry9wtc0000gn/T/opencode")

OBJECTS = ["EXC_custom", "ALL_custom", "EXC_fable"]
PRIMARY = {"excGSE263468": "EXC_custom", "ALL": "ALL_custom"}
OBJ_POOL = {"EXC_custom": "excGSE263468", "ALL_custom": "ALL", "EXC_fable": "excGSE263468"}
OBJ_TEAM = {"EXC_custom": "custom", "ALL_custom": "custom", "EXC_fable": "fable5.1"}
OBJ_LABEL = {"EXC_custom": "custom, excGSE263468", "ALL_custom": "custom, ALL", "EXC_fable": "fable5.1, excGSE263468"}
OBJ_SHORT = {"EXC_custom": "exc", "ALL_custom": "all", "EXC_fable": "fable"}
TABLES = ["headline", "all_runs", "cluster_recovery", "ceiling", "ceiling_per_cluster", "reference_clusters",
          "adjusted_percentiles", "run_covariates", "null_covariates", "cluster_recovery_libmatch"]
# B4's reading of a flag whose structure changes, carried into the summary matrix (with †) only while it changes
FLAG_READINGS = {
    ("ALL", "chemistry"): "† technical: Drop-seq and 10x v2 against 10x v3 (depth and the donor sets run on each)",
    ("ALL", "region"): "† biological: region-specific neuron populations (the frontal L4 IT cluster, lost from the "
                       "'other' half; the non-frontal L2–4 IT CUX2/RORB cluster, lost from the frontal half, which holds "
                       "overall)",
}
OWN_IDS = [("tab", "clustering-headline"), ("fig", "clustering-calibration"), ("fig", "clustering-recovery"),
           ("tab", "clustering-ceiling"), ("fig", "clustering-umap")]
ARM_LABEL = {"H": "Harmony (team's protocol)", "U": "no integration"}
MEAS = [("ami", "AMI with the reference"), ("knn_pres", "Neighbourhood preservation"),
        ("mean_best_jaccard", "Mean best Jaccard")]
MEAS_WORD = {"ami": "AMI", "knn_pres": "neighbourhood preservation", "mean_best_jaccard": "mean best Jaccard"}
CEIL_COL = {"ami": "ami", "ari": "ari", "knn_pres": "knn_pres_50k_sample", "mean_best_jaccard": "mean_best_jaccard"}
SEEDS, CELLSUB = "full data, other seed", "all donors, 50k cells"
# B4's design (methods.md 1.5 and section 4, 13:48): matched random subsets per half when complete; size-only nulls
R_TARGET = {"EXC_custom": 100, "ALL_custom": 50, "EXC_fable": 100}
R_SIZE_TARGET = 20
# B4's expected finishing times (interim hand-back, 14:40 UTC). Shown only while the part is unfinished.
SCHEDULE = {"subsets": "about 15:40 UTC", "ceiling": "about 15:00 UTC", "ALL": "about 16:40–17:00 UTC",
            "ns": "after the matched random subsets"}
V1 = D / "superseded" / "tables_v1_1430"  # B4's version-1 tables (interim, 14:30), for the history of a verdict
P_CUT = 0.025          # B4's rule: p <= 0.025 for AMI or neighbourhood preservation (Bonferroni over the two)
P_BORDER = 0.05        # a half that holds with p <= 0.05 on a measure is called borderline (B4's word)
J_LOST = 0.5           # Hennig's cut-off: best Jaccard <= 0.5 is dissolved
MIN_CELLS = 30         # B4: a reference cluster needs 30 nuclei in a run to be assessed
# The independent review of B4 (analyses/review/B4_clustering_review.md, checks in B4_checks/out/). Its corrections are
# carried until B4's corrected tables say the same; the override below applies only while B4's verdict differs.
RV = (TEST_DATA / "s4" / "review") if test_mode() else ANALYSES / "review"
RV_MD = RV / "B4_clustering_review.md"
RV_OUT = RV / "B4_checks" / "out"
REVIEW_OVERRIDES: dict = {}  # none: B4's version 2 carries the review's verdicts itself
# Review S1: in ALL the library-level halves (chemistry, region, sort) differ from donor-matched library draws in cell
# content by construction. B4 judges them against library-type-stratified draws (methods 1.8; headline_libmatch.tsv);
# until that table is brought in here, they are shown as pending.
ALL_LIBRARY_PENDING = True
BAND_COLOUR = "#E8ECFB"
VERDICT_MAP = {"structure changes": "matters", "structure holds": "no detectable effect"}
CLUSTER_PALETTE = ["#CC6677", "#332288", "#DDCC77", "#117733", "#88CCEE", "#882255", "#44AA99", "#999933", "#AA4499",
                   "#4477AA", "#EE6677", "#228833", "#CCBB44", "#66CCEE", "#AA3377", "#77AADD", "#EE8866", "#EEDD88",
                   "#FFAABB", "#99DDFF", "#44BB99", "#BBCC33", "#0077BB", "#33BBEE", "#009988", "#EE7733", "#CC3311",
                   "#EE3377", "#555555", "#AAAA00", "#BBBBBB", "#000000"]
FLAG_WORD = {"sex": "sex", "chemistry": "chemistry", "region": "region", "sort": "sort", "apoe4": "APOE4", "age": "age",
             "pmi": "PMI", "study": "study"}


# ------------------------------------------------------------------------------------------------ inputs
def read_b4(p: Path | None) -> pd.DataFrame | None:
    """A B4 table, or None if it is missing, empty or has no rows (a table still being written counts as absent)."""
    if p is None or not p.exists() or p.stat().st_size == 0:
        return None
    try:
        x = read_tsv(p)
    except pd.errors.EmptyDataError:
        return None
    return x if len(x) and len(x.columns) > 1 else None


def table_path(tag: str, name: str) -> Path | None:
    for p in (T / tag / f"{name}.tsv", T / f"{tag}_{name}.tsv", T / f"{name}_{tag}.tsv", T / f"{tag}__{name}.tsv"):
        if p.exists():
            return p
    return None


def load_table(name: str) -> tuple[pd.DataFrame | None, list[Path]]:
    """One of B4's tables for every object that has a non-empty one, with a `tag` column."""
    frames, paths = [], []
    for tag in OBJECTS:
        p = table_path(tag, name)
        x = read_b4(p)
        if x is not None:
            frames.append(x.assign(tag=tag))
            paths.append(p)
    if not frames:
        x = read_b4(T / f"{name}.tsv")
        col = next((c for c in ("tag", "object") if x is not None and c in x.columns), None)
        if col:
            frames.append(x.rename(columns={col: "tag"}))
            paths.append(T / f"{name}.tsv")
    if not frames:
        return None, []
    return pd.concat(frames, ignore_index=True), paths


def reference_check() -> tuple[pd.DataFrame | None, list[Path]]:
    """B4's reference against the team's own clustering: a table column ami_<arm>_vs_team..., or B4's info.json."""
    rows, paths = [], []
    for tag in OBJECTS:
        found = False
        d = T / tag
        for p in (sorted(d.glob("*.tsv")) if d.is_dir() else []):
            x = read_b4(p)
            cols = [c for c in x.columns if c.startswith("ami") and "vs_team" in c] if x is not None else []
            if not cols:
                continue
            paths.append(p)
            found = True
            if "arm" in x.columns:
                rows += [{"tag": tag, "arm": r["arm"], "ami": float(r[cols[0]])} for _, r in x.iterrows()]
            else:
                rows += [{"tag": tag, "arm": "U" if "_U_" in c else "H", "ami": float(x[c].iloc[0])} for c in cols]
            break
        j = LAYOUTS / f"{tag}_reference_info.json"
        if not found and j.exists():
            info = json.loads(j.read_text())
            for k, val in info.items():
                if k.startswith("ami_") and "_vs_team" in k:
                    rows.append({"tag": tag, "arm": k.split("_")[1], "ami": float(val)})
            paths.append(j)
    return (pd.DataFrame(rows) if rows else None), paths


def ready(force: bool = False) -> bool:
    if not (included(KEY) or force):
        return False  # nothing of B4's is read before this point
    return load_table("headline")[0] is not None


def clear_outputs():
    """Remove every output this script writes, so that a part that is no longer produced leaves nothing behind."""
    for kind, ident in OWN_IDS:
        stem = file_stem(kind, ident)
        for p in [build_root() / "fragments" / f"{kind}__{ident}.md", build_root() / "sources" / f"{kind}__{ident}.json",
                  out_root() / "figures" / f"{stem}.png", out_root() / "figures" / f"{stem}.svg",
                  out_root() / "tables" / f"{stem}.tsv"]:
            p.unlink(missing_ok=True)
    (build_root() / "verdicts" / f"{KEY}.tsv").unlink(missing_ok=True)


def s(x) -> str:
    return "" if x is None or (isinstance(x, float) and np.isnan(x)) else str(x)


def load():
    H, hp = load_table("headline")
    H["duplicate_of"] = H["duplicate_of"].map(s) if "duplicate_of" in H.columns else ""
    H["run_id"] = [d or h for d, h in zip(H["duplicate_of"], H["half_id"])]
    for c in ("null_kind", "studies", "studies_split", "studies_whole", "hvg_fallback", "n_by_condition"):
        H[c] = H[c].map(s) if c in H.columns else ""
    for arm in ("H", "U"):
        if f"verdict_{arm}" not in H.columns:
            H[f"verdict_{arm}"] = "not run"
        H[f"verdict_{arm}"] = H[f"verdict_{arm}"].map(s).replace("", "not run")
    H["has_values"] = pd.to_numeric(H["ami_H"], errors="coerce").notna() if "ami_H" in H.columns else False
    H["n_null"] = pd.to_numeric(H["n_null"], errors="coerce").fillna(0) if "n_null" in H.columns else 0
    H["r_target"] = [R_TARGET[t] if st == "testable" else R_SIZE_TARGET for t, st in zip(H["tag"], H["status"])]
    H["interim"] = H["has_values"] & (H["n_null"] < H["r_target"])
    for arm in ("H", "U"):
        H[f"cp_{arm}"] = H[f"cp_label_{arm}"].map(s) if f"cp_label_{arm}" in H.columns else ""
    H["libmatched"], H["msuf"], H["lib_primary"], H["lib_desc"] = False, "", "", ""
    L, lp = load_table("headline_libmatch")
    if L is not None:
        H = apply_libmatch(H, L)
    rv = load_review()
    H["verdict_H_b4"] = H["verdict_H"]
    H["rv_override"] = False
    if rv:
        for (tag, hid), verdict in REVIEW_OVERRIDES.items():
            m = (H["tag"] == tag) & (H["half_id"] == hid) & (H["verdict_H"] != verdict) & H["has_values"]
            H.loc[m, "verdict_H"] = verdict
            H.loc[m, "rv_override"] = True
    H["lib_pending"] = ALL_LIBRARY_PENDING & (H["tag"] == "ALL_custom") & (H["unit"] == "library") & \
        (H["status"] == "testable") & ~H["libmatched"]
    H.loc[H["lib_pending"], "has_values"] = False
    for arm in ("H", "U"):
        H[f"cat_{arm}"] = H[f"verdict_{arm}"].map(category)
        H.loc[H["lib_pending"], f"cat_{arm}"] = "awaiting result"
    H["_o"] = [OBJECTS.index(t) * 1000 + flag_rank(f) * 50 + i for i, (t, f) in enumerate(zip(H["tag"], H["flag"]))]
    H = H.sort_values("_o").reset_index(drop=True)
    tabs = {"headline": (H, hp + lp), "review": rv, "headline_libmatch": (L, lp)}
    for n in TABLES[1:]:
        tabs[n] = load_table(n)
    tabs["refcheck"] = reference_check()
    CR, crp = tabs["cluster_recovery"]
    CRL, crlp = tabs["cluster_recovery_libmatch"]
    if CR is not None and CRL is not None:
        keys = set(zip(CRL["tag"], CRL["half_id"]))
        CR = pd.concat([CR[[(t, h) not in keys for t, h in zip(CR["tag"], CR["half_id"])]], CRL], ignore_index=True)
        tabs["cluster_recovery"] = (CR, crp + crlp)
    return tabs


def apply_libmatch(H, L):
    """Library-level ALL halves are judged against library-type-matched draws (B4 methods 1.8): their verdicts and
    primary measures (whole structure, or within neurons for sort) replace the study x condition rows, which B4
    declared uninformative by construction."""
    H = H.copy()
    for _, x in L.iterrows():
        m_ = (H["tag"] == x["tag"]) & (H["half_id"] == x["half_id"])
        if not m_.any():
            continue
        neu = "_neu" if s(x.get("primary")) == "within neurons" else ""
        for arm in ("H", "U"):
            for m in ("ami", "knn_pres", "mean_best_jaccard"):
                for suf in ("", "_null_median", "_pct", "_p", "_tail_ci"):
                    col = f"{m}_{arm}{neu}{suf}"
                    H.loc[m_, f"{m}_{arm}{suf}"] = x[col] if col in x.index else np.nan
                for suf in ("_null_p05", "_null_p95", "_z"):
                    if f"{m}_{arm}{suf}" in H.columns:
                        H.loc[m_, f"{m}_{arm}{suf}"] = np.nan
            H.loc[m_, f"verdict_{arm}"] = s(x.get(f"verdict_{arm}")) or "not run"
            H.loc[m_, f"cp_{arm}"] = s(x.get(f"cp_label_{arm}"))
        H.loc[m_, "n_null"] = float(x["n_null"])
        H.loc[m_, "null_kind"] = "matchlib"
        H.loc[m_, "has_values"] = True
        H.loc[m_, "interim"] = float(x["n_null"]) < R_TARGET.get(x["tag"], 0)
        H.loc[m_, "libmatched"] = True
        H.loc[m_, "msuf"] = neu
        H.loc[m_, "lib_primary"] = s(x.get("primary"))
        lab = s(x.get("label"))
        H.loc[m_, "lib_desc"] = lab.split(": ", 1)[1] if ": " in lab else ""
    return H


def hl_full(r) -> str:
    """The half's label with what the library-type-matched comparison adds: the sorted half's content, within neurons."""
    t = hl(r)
    if r.get("lib_desc"):
        t += f" ({r['lib_desc'].replace('(NeuN-/OLIG2-)', '').strip()})"
    if r.get("lib_primary") == "within neurons":
        t += ", within neurons"
    return t


def load_review() -> dict:
    """The review's verdict and the check tables behind the numbers this section quotes from it."""
    if not RV_MD.exists():
        return {}
    md = RV_MD.read_text()
    rv = {"paths": [RV_MD]}
    m = re.search(r"## Verdict\s+\*\*(.+?)\*\*", md)
    rv["verdict"] = m.group(1).strip().rstrip(".") if m else "see the review"
    m = re.search(r"(\d{4}-\d{2}-\d{2}, [\d:]+[–-][\d:]+ UTC)", md)
    rv["date"] = m.group(1) if m else ""
    m = re.search(r"copied read-only from NEMO at \*\*([\d:]+ UTC)\*\*", md)
    rv["snapshot"] = m.group(1) if m else ""
    for key, name in (("snap", "out_EXC_custom_headline_recomputed.tsv"), ("pres", "out_EXC_custom_pvalue_resolution.tsv"),
                      ("reruns", "out_rerun_summary.tsv"), ("screen", "out_EXC_custom_cluster_screen.tsv"),
                      ("amisens", "out_ami_sensitivity_female.tsv")):
        x = read_b4(RV_OUT / name)
        if x is not None:
            rv[key] = x
            rv["paths"].append(RV_OUT / name)
    t = RV_OUT / "c6_pvalue_resolution.txt"
    if t.exists():
        txt = t.read_text()
        m = re.search(r"(\d+) of (\d+) used fewer than the half", txt)
        if m:
            rv["n_fewer"], rv["n_draws"] = int(m.group(1)), int(m.group(2))
        m = re.search(r"kNN_H vs n_cells:.*?draws with n_cells >= ([\d,]+): n = (\d+), half percentile among them (\d+)",
                      txt)
        if m:
            rv["cmp_cells"], rv["cmp_n"], rv["cmp_pct"] = m.group(1), int(m.group(2)), int(m.group(3))
        rv["paths"].append(t)
    t = RV_OUT / "c7_rerun_summary.txt"
    if t.exists():
        rv["cluster_reruns"] = {}
        for half, clus, vals in re.findall(r"^(\S+) (\S+ \S+): rerun best Jaccard ([\d. ]+)", t.read_text(), re.M):
            rv["cluster_reruns"][(half, clus)] = [float(v) for v in vals.split()]
        rv["paths"].append(t)
    return rv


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


_MED = json.loads(MEDIANS.read_text()) if MEDIANS.exists() else {}


def half_name(flag: str, group: str, tag: str | None = None) -> str:
    """'female', 'ε4 carrier', '≥ 72 y', 'without GSE243292'."""
    if flag == "study":
        return f"without {study_of(group)}"
    if flag in ("age", "pmi") and tag and group in ("ge_median", "lt_median"):
        m = _MED.get(f"{flag}_flag_{OBJ_POOL[tag]}_median")
        if m is not None:
            unit = "y" if flag == "age" else "h"
            return f"{'≥' if group == 'ge_median' else '<'} {m:g} {unit}"
    return S.HALF_LABELS.get(group, group)


def half_label(flag: str, group: str, tag: str | None = None) -> str:
    """'Sex: female', 'Age: < 72 y', 'Without GSE243292'."""
    if flag == "study":
        return f"Without {study_of(group)}"
    return f"{S.FLAG_LABELS.get(flag, flag)}: {half_name(flag, group, tag)}"


def hl(r) -> str:
    return half_label(r["flag"], r["group"], r["tag"])


def conditions(r) -> dict:
    try:
        return json.loads(r["n_by_condition"]) if r["n_by_condition"] else {}
    except (TypeError, ValueError):
        return {}


def unit_word(r, n) -> str:
    if r["unit"] == "donor":
        return "donor" if n == 1 else "donors"
    return "library" if n == 1 else "libraries"


def units_text(r, short=False) -> str:
    nb = conditions(r)
    ad, ct = int(nb.get("AD", 0)), int(nb.get("Control", 0))
    n = int(r["n_units"])
    if short:
        return f"{n} {unit_word(r, n)}"
    other = n - ad - ct
    return f"{n} {unit_word(r, n)} ({ad} AD, {ct} control" + (f", {other} other" if other else "") + ")"


def ordinal(x) -> str:
    try:
        x = float(x)
    except (TypeError, ValueError):
        return "NA"
    if not np.isfinite(x):
        return "NA"
    if x < 5 and abs(x - round(x)) >= 0.05:
        return f"{x:.1f}th"
    n = int(round(x))
    suf = "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suf}"


def has(r, col) -> bool:
    return col in r.index and isinstance(r[col], (int, float, np.floating, np.integer)) and np.isfinite(r[col])


def measure_cell(r, m, arm, with_p=True) -> str:
    if not has(r, f"{m}_{arm}"):
        return "–"
    out = f_num(r[f"{m}_{arm}"], 3)
    if has(r, f"{m}_{arm}_pct"):
        inner = ordinal(r[f"{m}_{arm}_pct"])
        if with_p and has(r, f"{m}_{arm}_p"):
            inner += f"; p {f_p(r[f'{m}_{arm}_p'])}"
            ci = s(r.get(f"{m}_{arm}_tail_ci"))
            if ci and r[f"{m}_{arm}_p"] <= 0.1 and r["status"] == "testable":
                inner += f" {ci}"
        out += f" ({inner})"
    return out


def null_text(r) -> str:
    n = int(r["n_null"])
    if not n or not r["null_kind"]:
        return "–"
    kind = NULL_WORD.get(r["null_kind"], r["null_kind"])
    return f"{n} of {int(r['r_target'])} {kind}" if n < r["r_target"] else f"{n} {kind}"


NULL_WORD = {"match": "matched", "size": "size-only", "matchlib": "library-type-matched"}


def low_p(r, arm, cut=P_CUT) -> list[str]:
    return [m for m in ("ami", "knn_pres") if has(r, f"{m}_{arm}_p") and r[f"{m}_{arm}_p"] <= cut]


def med_range(x, d=3) -> str:
    x = pd.to_numeric(pd.Series(x), errors="coerce").dropna()
    if not len(x):
        return "–"
    if len(x) == 1 or f_num(x.min(), d) == f_num(x.max(), d):
        return f_num(x.iloc[0], d)
    return f"{f_num(x.median(), d)} ({f_num(x.min(), d)} to {f_num(x.max(), d)})"


def int_range(x) -> str:
    x = pd.to_numeric(pd.Series(x), errors="coerce").dropna().astype(int)
    if not len(x):
        return "–"
    return str(x.min()) if x.min() == x.max() else f"{x.min()}–{x.max()}"


def short_name(n) -> str:
    n = s(n).split(" (")[0].strip()
    if len(n) <= 30:
        return n
    return n[:30].rsplit(" ", 1)[0].rstrip("/+-;,") + "…"


def tested(h):
    return h[h["cat_H"].isin(["matters", "no detectable effect"])]


# ------------------------------------------------------------------------------------------------ status
def b4_report_date() -> str:
    p = D / "report.md"
    if not p.exists():
        return ""
    m = re.search(r"\*\*((?:Interim report|Version \d+),[^*]+?)\.?\*\*", p.read_text())
    if not m:
        return ""
    t = m.group(1).strip()
    return t[:1].lower() + t[1:]


def status_parts(H, C):
    """What is final, interim (with subset counts) and pending (with B4's expected time)."""
    final, interim, pending = [], [], []
    for tag in OBJECTS:
        h = H[H["tag"] == tag]
        if not len(h):
            if tag == "ALL_custom":
                pending.append(f"the ALL pool (custom team's object; {R_TARGET[tag]} matched random subsets per half, "
                               f"decided before any ALL subset ran), expected {SCHEDULE['ALL']}")
            continue
        te = h[h["status"] == "testable"]
        lp = te[te["lib_pending"]]
        te = te[~te["lib_pending"]]
        if len(lp):
            pending.append(f"{OBJ_LABEL[tag]}: the {len(lp)} library-level halves (chemistry, region, sort), expected "
                           f"to change by construction, until B4 compares them with draws stratified by library type")
        run = te[te["has_values"]]
        if len(run):
            if run["interim"].any():
                interim.append(f"{OBJ_LABEL[tag]}: the {len(run)} testable halves, with {int_range(run['n_null'])} of "
                               f"{R_TARGET[tag]} matched random subsets per half so far (the rest expected "
                               f"{SCHEDULE['subsets']})")
            else:
                final.append(f"{OBJ_LABEL[tag]}: the {len(run)} testable halves ({R_TARGET[tag]} matched random "
                             f"subsets each)")
        if len(te) > len(run):
            pending.append(f"{OBJ_LABEL[tag]}: {len(te) - len(run)} testable halves not yet run")
        ns = h[h["status"] != "testable"]
        if len(ns):
            done = ns[ns["has_values"] & ~ns["interim"]]
            part = ns[ns["has_values"] & ns["interim"]]
            todo = ns[~ns["has_values"]]
            fl = words_list([FLAG_WORD.get(f, f) for f in S.FLAG_ORDER if f in set(ns["flag"])])
            if len(todo):
                pending.append(f"{OBJ_LABEL[tag]}: the measures of the {len(todo)} halves not separable from study "
                               f"({fl}; their verdict is fixed by design), expected {SCHEDULE['ns']}")
            if len(part):
                interim.append(f"{OBJ_LABEL[tag]}: {len(part)} halves not separable from study, with "
                               f"{int_range(part['n_null'])} of {R_SIZE_TARGET} size-only subsets so far")
            if len(done) and not len(todo) and not len(part):
                final.append(f"{OBJ_LABEL[tag]}: the {len(done)} halves not separable from study")
    for tag in [t for t in ("EXC_custom", "ALL_custom") if t in set(H["tag"])]:
        c = C[C["tag"] == tag] if C is not None else pd.DataFrame()
        if len(c) and (c["kind"] == SEEDS).any():
            final.append(f"{OBJ_LABEL[tag]}: the seed-to-seed ceiling")
        elif len(c) and (c["kind"] == CELLSUB).any() and not H[H["tag"] == tag]["interim"].any():
            final.append(f"{OBJ_LABEL[tag]}: the ceiling at 50,000 nuclei (its extra full-data seeds were not run)")
        else:
            pending.append(f"{OBJ_LABEL[tag]}: the seed-to-seed ceiling (other seeds of the full data, and all donors "
                           f"at 50,000 nuclei), expected {SCHEDULE['ceiling']}")
    if C is not None and "EXC_fable" in set(C["tag"]):
        c = C[C["tag"] == "EXC_fable"]
        if (c["kind"] == CELLSUB).any():
            final.append("fable5.1, excGSE263468: the ceiling at 50,000 nuclei" +
                         ("" if (c["kind"] == SEEDS).any() else " (its other seeds of the full data are pending)"))
    return final, interim, pending


def not_run(H, C) -> list[str]:
    out = []
    if "ALL_custom" in set(H["tag"]):
        c = C[(C["tag"] == "ALL_custom")] if C is not None else pd.DataFrame()
        if not len(c) or not (c["kind"] == SEEDS).any():
            out.append("ALL: the extra full-data seeds (its ceiling is the cell-subsample baseline only)")
        out.append("ALL: the chance level of the per-cluster screen")
    out.append("the nuclei-matched random subsets the independent review recommends")
    return out


# ------------------------------------------------------------------------------------------------ tables
def verdict_display(r) -> str:
    v = {"structure holds": "no detectable change", "structure changes": "changes"}.get(r["verdict_H"], r["verdict_H"])
    if r["cp_H"] == "unresolved" and r["cat_H"] in ("matters", "no detectable effect"):
        v += " (unresolved)"
    if r["rv_override"]:
        v += f" § (B4 interim: {r['verdict_H_b4'].replace('structure ', '')})"
    elif r["interim"] and r["cat_H"] in ("matters", "no detectable effect"):
        v += " (interim)"
    return v


def u_display(r) -> str:
    if r["cat_U"] not in ("matters", "no detectable effect"):
        return "–"
    v = "changes by the rule" if r["cat_U"] == "matters" else "no detectable change"
    if r["cp_U"] == "unresolved":
        v += " (unresolved" + ("; not a result)" if r["cat_U"] == "matters" and r["cat_H"] != "matters" else ")")
    return f"{v}: AMI {ordinal(r.get('ami_U_pct'))}, kNN {ordinal(r.get('knn_pres_U_pct'))}"


def adj_rows(r, A):
    if A is None:
        return None
    x = A[(A["tag"] == r["tag"]) & (A["half_id"] == r["half_id"]) & (A["measure"] == f"knn_pres_H{r.get('msuf', '')}")]
    if "null" in A.columns:
        x = x[x["null"] == ("matchlib" if r.get("null_kind") == "matchlib" else "match")]
    return x


def adjusted_cell(r, A) -> str:
    """B4's post-hoc kNN percentile with Harmony, adjusted within the null: technical covariates / with class mix."""
    x = adj_rows(r, A)
    if x is None:
        return ""
    if not len(x):
        return "–"
    t = x[x["covariates"] == "technical"]["adj_pct"]
    c = x[x["covariates"] != "technical"]["adj_pct"]
    return " / ".join(ordinal(v.iloc[0]) for v in (t, c) if len(v))


def review_cell(r, rv) -> str:
    """The review's recomputation at its later snapshot, while B4's own table has fewer random subsets."""
    snap = rv.get("snap") if rv else None
    if snap is None or r["tag"] != "EXC_custom":
        return ""
    x = snap[(snap["half"] == r["half_id"]) & (snap["arm"] == "H")].set_index("measure")
    if not {"ami", "knn_pres"} <= set(x.index) or int(x.loc["ami", "R"]) <= int(r["n_null"]):
        return ""
    pa, pk = float(x.loc["ami", "p_lower"]), float(x.loc["knn_pres", "p_lower"])
    v = "changes" if min(pa, pk) <= P_CUT else "no detectable change"
    return f"{int(x.loc['ami', 'R'])}: {v} (AMI p {f_p(pa)}; kNN p {f_p(pk)})"


def table_headline(H, paths, interim, rv, A=None, ap=()):
    rows = []
    rv_col = bool(rv) and any(review_cell(r, rv) for _, r in H[H["has_values"]].iterrows())
    for tag in [t for t in OBJECTS if t in set(H["tag"])]:
        h = H[H["tag"] == tag]
        for _, r in h[h["has_values"]].iterrows():
            cells = f_int(r["n_cells"])
            if has(r, "n_cells_run"):
                cells += f" ({f_int(r['n_cells_run'])})"
            ss = [x for x in r["studies_split"].split(",") if x]
            sw = [x for x in r["studies_whole"].split(",") if x]
            u = u_display(r)
            row = {"Object": OBJ_LABEL[tag], "Half": hl_full(r) + (" §" if r["rv_override"] else ""),
                   "Units": units_text(r), "Nuclei (run)": cells, "Random subsets": null_text(r),
                   "AMI (pct; p)": measure_cell(r, "ami", "H"),
                   "kNN preservation (pct; p)": measure_cell(r, "knn_pres", "H"),
                   "Mean best Jaccard (pct)": measure_cell(r, "mean_best_jaccard", "H", with_p=False),
                   "Verdict, Harmony (primary)": verdict_display(r), "Without integration": u}
            if A is not None:
                row["kNN pct, adjusted (post hoc)"] = ("not used" if r["libmatched"] else adjusted_cell(r, A)) \
                    if r["status"] == "testable" else "–"
            if rv_col:
                row["Review's recount (subsets: verdict)"] = review_cell(r, rv) or "–"
            row["Studies split / whole"] = f"{len(ss)} / {len(sw)}"
            rows.append(row)
        todo = h[~h["has_values"]]
        for flag in [f for f in S.FLAG_ORDER if f in set(todo["flag"])]:
            g = todo[todo["flag"] == flag]
            if flag == "study":
                half = f"each study left out ({len(g)})"
                units = " / ".join(str(int(r["n_units"])) for _, r in g.iterrows()) + " donors"
            else:
                half = f"{S.FLAG_LABELS[flag]}: " + " / ".join(half_name(r["flag"], r["group"], tag)
                                                              for _, r in g.iterrows())
                units = " / ".join(str(int(r["n_units"])) for _, r in g.iterrows()) + \
                    f" {unit_word(g.iloc[0], 2)}"
            if g["lib_pending"].any():
                verdict = "pending: expected to change by construction (review)"
            elif (g["status"] != "testable").all():
                verdict = "not separable from study (by design)"
            else:
                verdict = "not run"
            row = {"Object": OBJ_LABEL[tag], "Half": half, "Units": units,
                   "Nuclei (run)": " / ".join(f_int(x) for x in g["n_cells"]), "Random subsets": "pending",
                   "AMI (pct; p)": "pending", "kNN preservation (pct; p)": "pending",
                   "Mean best Jaccard (pct)": "pending", "Verdict, Harmony (primary)": verdict,
                   "Without integration": "–"}
            if A is not None:
                row["kNN pct, adjusted (post hoc)"] = "–"
            if rv_col:
                row["Review's recount (subsets: verdict)"] = "–"
            row["Studies split / whole"] = f"{len([x for x in g['studies_split'].iloc[0].split(',') if x])} / " \
                                           f"{len([x for x in g['studies_whole'].iloc[0].split(',') if x])}"
            rows.append(row)
    t = pd.DataFrame(rows)
    full = H.drop(columns=["_o"]).rename(columns={"tag": "object"})
    lib_note = ("Library-level halves in ALL (chemistry, region, sort) are judged, as B4 fixed before any ALL result "
                "(methods 1.8), against draws of libraries matched on study, condition and library type (the other two "
                "library attributes), 50 per half, with the measures computed on the whole structure or, for sort, within "
                "neurons (5,000 per run); their study-and-condition draws are uninformative by construction and not "
                "shown. With 50 subsets a half below every subset has p 0.020, and its Clopper–Pearson interval can never "
                "lie wholly below 0.025, so such a change is labelled unresolved. Library-type matching does not match "
                "library size. ") if H["libmatched"].any() else ""
    notes = (lib_note + "Each half is run through one fixed protocol (the team's own: highly variable genes, PCA, Harmony, "
             "k-nearest-neighbour graph, Leiden) and compared with the same protocol on all the object's nuclei (the "
             "reference, seed 0), restricted to the half's nuclei. AMI: adjusted mutual information between the half's "
             "clusters and the reference clusters. kNN preservation: the share of each nucleus's nearest neighbours in "
             "the reference embedding that stay its neighbours in the half's own embedding. Mean best Jaccard: the "
             f"mean, over reference clusters with at least {MIN_CELLS} nuclei in the half, of the best Jaccard index "
             "with any of the half's clusters (descriptive). Brackets: the half's percentile among its random subsets "
             "(low: the half does worse than most) and the one-sided p, (1 + subsets at or below the half) / "
             "(subsets + 1). Random subsets draw the same number of donors (libraries for chemistry, region and sort) "
             "from each study and condition; they do not match the number of nuclei per donor or the cell-type mix. "
             "'x of y': x run so far of the y planned. Verdict (B4's rule, fixed before any result; the version with "
             "Harmony is the primary): changes if p ≤ 0.025 for AMI or for kNN preservation. 'No detectable change' "
             "means no detectable change in the overall partition or neighbourhoods; it cannot see one population "
             "merging, and AMI's spread among random subsets is mostly seed noise, so kNN preservation is the more "
             "informative of the two (independent review). Not separable from study: the flag splits no study, and "
             "each study left out. Without integration: the same rule without Harmony, shown beside the primary. "
             "Studies split / whole: how many of the half's studies the flag divides and how many it takes whole; "
             "where some are whole, the test speaks for the divided ones only. Units: AD and control from B1's "
             "condition; 'other': intermediate pathology and non-AD dementia. Age and PMI halves are split at B1's "
             "medians in the pool.")
    if A is not None:
        notes = ("kNN pct, adjusted (post hoc): B4's percentile of the half's kNN preservation with Harmony after "
                 "adjusting, within its random subsets, for nuclei available and used, effective donors and study shares, "
                 "and (second number) also the cell-class mix; added after the independent review, rough (3 to 8 "
                 "covariates on 100 subsets). 'Not used': for the library-level halves the adjustment extrapolates "
                 "beyond the range of their draws, and B4 does not use it to read them. ") + notes
    if H["cp_H"].eq("unresolved").any() or H["cp_U"].eq("unresolved").any():
        notes = ("Unresolved: the 95% Clopper–Pearson interval for the half's tail probability (in brackets after p, "
                 "where p ≤ 0.1) straddles 0.025 on AMI or kNN preservation, so 100 subsets cannot place it on either "
                 "side of the cut-off; 'changes by the rule' when unresolved is not a result. ") + notes
    if rv_col:
        notes = ("Review's recount: the independent review's recomputation of the same rule from B4's runs at a later "
                 f"snapshot ({rv.get('snapshot', '')}), with more random subsets per half; the number before the colon. "
                 "A verdict at the margin can flip as subsets arrive. ") + notes
    if H["rv_override"].any():
        notes = ("§: verdict from the independent review, until B4's corrected tables give it: the half's label "
                 "flipped with the number of random subsets, and reruns of the half with new seeds spread widely "
                 "(see text). ") + notes
    if interim:
        notes = "Interim: verdicts marked interim rest on fewer random subsets than planned. " + notes
    widths = [13, 18, 19, 12, 10, 19, 19, 12, 18, 22] + ([10] if A is not None else []) + ([24] if rv_col else []) \
        + [7]
    table_block("clustering-headline", t, "Clustering: each flag half against matched random subsets, by pooled "
                "object" + (", interim" if interim else "") + ".", paths + list(ap) + (rv.get("paths", []) if rv_col else []),
                notes=notes, landscape=True, small=True, tsv=full, widths=widths)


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
                                 "Clusters": f"{len(nref)} in the reference" if nref is not None and len(nref) else
                                 "–", "AMI": f_num(x["ami"].iloc[0], 3), "ARI": "–", "kNN preservation": "–",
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
    table_block("clustering-ceiling", pd.DataFrame(rows), "Clustering: how much the full-data clustering varies with "
                "itself (the ceiling for every half).", paths, landscape=True, small=True,
                notes="Median (range) over runs. Full data, other seeds: the protocol rerun on every nucleus with "
                      "another seed, compared with seed 0 (neighbourhood preservation on a fixed random sample of "
                      "50,000 nuclei). All donors, 50,000 nuclei: the protocol on 50,000 random nuclei from all "
                      "donors, compared with seed 0 on those nuclei; the ceiling at the size every half is run at. The "
                      "team's own clustering: the AMI between B4's reference and the clustering the team deposited, a "
                      "check that the protocol was reproduced. Dissolved: reference clusters (at least 30 nuclei in the "
                      "run) whose best Jaccard is 0.5 or less.", widths=[18, 18, 24, 6, 14, 22, 22, 22, 22, 12])


def ceiling_values(C, ref, RC, V):
    if C is not None:
        for tag in set(C["tag"]):
            o = OBJ_SHORT[tag]
            for arm in ("H", "U"):
                for kind, k in ((SEEDS, "seed"), (CELLSUB, "cellsub")):
                    x = C[(C["tag"] == tag) & (C["arm"] == arm) & (C["kind"] == kind)]
                    if not len(x):
                        continue
                    V[f"{o}_{k}_n_{arm}"] = str(len(x))
                    for m in ("ami", "knn_pres", "mean_best_jaccard"):
                        xx = pd.to_numeric(x[CEIL_COL[m]], errors="coerce").dropna()
                        V[f"{o}_{k}_{m}_{arm}"] = med_range(xx)
                        V[f"{o}_{k}_{m}_median_{arm}"] = f_num(xx.median(), 2)
                        V[f"{o}_{k}_{m}_mr_{arm}"] = f_num(xx.median(), 3) + (
                            f" (range {f_num(xx.min(), 3)} to {f_num(xx.max(), 3)})" if len(xx) > 1 else "")
    if ref is not None:
        for _, r in ref.iterrows():
            V[f"{OBJ_SHORT[r['tag']]}_ref_vs_team_{r['arm']}"] = f_num(r["ami"], 2)
    if RC is not None:
        for tag in set(RC["tag"]):
            for arm in ("H", "U"):
                V[f"{OBJ_SHORT[tag]}_n_ref_clusters_{arm}"] = str(int(((RC["tag"] == tag) & (RC["arm"] == arm)).sum()))


# ------------------------------------------------------------------------------------------------ figures
def row_ylabel(r) -> str:
    lab = hl(r) + (", within neurons" if r.get("lib_primary") == "within neurons" else "")
    return f"{lab}{' §' if r['rv_override'] else ''} ({units_text(r, short=True)})"


def flag_strip(ax, y, flag):
    ax.add_patch(Rectangle((-0.035, y - 0.42), 0.022, 0.84, transform=ax.get_yaxis_transform(), clip_on=False,
                           facecolor=S.FLAG_COLOURS.get(flag, S.GREY), edgecolor="none"))


def fig_calibration(H, R, C, paths, interim):
    Hv = H[H["has_values"]]
    tags = [t for t in OBJECTS if t in set(Hv["tag"])]
    nrows = [int((Hv["tag"] == t).sum()) for t in tags]
    fig, axes = plt.subplots(len(tags), len(MEAS), figsize=(S.TEXT_WIDTH_IN, 0.16 * sum(nrows) + 0.5 * len(tags)
                                                               + 1.0),
                             sharex="col", squeeze=False,
                             gridspec_kw={"height_ratios": nrows, "hspace": 0.32 if len(tags) > 1 else 0.1,
                                          "wspace": 0.07})
    rng = np.random.default_rng(0)
    lims = {m: [np.inf, -np.inf] for m, _ in MEAS}
    drew = {"dots": False, "bars": False, "band": False, "seeds": False}

    def grow(m, vals):
        v = pd.to_numeric(pd.Series(vals), errors="coerce").dropna()
        if len(v):
            lims[m][0] = min(lims[m][0], v.min())
            lims[m][1] = max(lims[m][1], v.max())

    for i, tag in enumerate(tags):
        h = Hv[Hv["tag"] == tag].reset_index(drop=True)
        c = C[(C["tag"] == tag) & (C["arm"] == "H")] if C is not None else None
        for j, (m, lab) in enumerate(MEAS):
            ax = axes[i, j]
            if c is not None and len(c):
                band = pd.to_numeric(c[c["kind"] == CELLSUB][CEIL_COL[m]], errors="coerce").dropna()
                if len(band):
                    ax.axvspan(band.min(), band.max(), color=BAND_COLOUR, zorder=0, linewidth=0)
                    grow(m, band)
                    drew["band"] = True
                sd = pd.to_numeric(c[c["kind"] == SEEDS][CEIL_COL[m]], errors="coerce").dropna()
                if len(sd):
                    ax.axvline(sd.median(), color="black", linestyle="--", linewidth=0.6, zorder=1)
                    grow(m, [sd.median()])
                    drew["seeds"] = True
            for y, r in h.iterrows():
                if j == 0:
                    flag_strip(ax, y, r["flag"])
                nk = r["null_kind"]
                drawn = False
                if R is not None and nk:
                    rr = R[(R["tag"] == tag) & (R["kind"] == nk) & (R["half_id"] == r["run_id"])]
                    col = f"{m}_H{r['msuf']}"
                    nv = pd.to_numeric(rr[col], errors="coerce").dropna() if col in rr.columns else pd.Series(dtype=float)
                    if len(nv):
                        jit = rng.uniform(-0.28, 0.28, len(nv))
                        ax.scatter(nv, y + jit, s=1.8, linewidths=0.3, zorder=2,
                                   facecolor="none" if nk == "size" else S.NULL_COLOUR, edgecolor=S.NULL_COLOUR)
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
            ax.set_ylim(len(h) - 0.5, -0.5)
            ax.grid(axis="x", color="#EEEEEE", linewidth=0.5)
            ax.set_axisbelow(True)
            if j == 0:
                ax.set_yticks(range(len(h)), [row_ylabel(r) for _, r in h.iterrows()], fontsize=5.8)
                ax.tick_params(axis="y", length=0, pad=7)
                ax.set_title(OBJ_LABEL[tag] + (" (interim)" if h["interim"].any() else ""), fontsize=7, loc="left",
                             x=-0.95, pad=4)
            else:
                ax.set_yticks(range(len(h)), [""] * len(h))
                ax.tick_params(axis="y", length=0)
            if i == 0:
                ax.annotate(lab, xy=(0.5, 1.0), xycoords="axes fraction", xytext=(0, 17), textcoords="offset points",
                            ha="center", va="bottom", fontsize=7, fontweight="bold")
            if i == len(tags) - 1:
                ax.tick_params(axis="x", labelsize=6)
    for j, (m, _) in enumerate(MEAS):
        lo, hi = lims[m]
        if np.isfinite(lo):
            pad = (hi - lo) * 0.06 + 0.005
            axes[0, j].set_xlim(lo - pad, hi + pad)
    handles = [Line2D([], [], marker="D", color="#666666", markeredgecolor="black", linestyle="", markersize=4,
                      label="the half (colour: flag)")]
    if (Hv["cat_H"] == "matters").any():
        handles.append(Line2D([], [], marker="o", markerfacecolor="none", markeredgecolor=S.VERDICT_COLOURS["matters"],
                              linestyle="", markersize=7, label=f"p ≤ {P_CUT} (structure changes)"))
    if (~Hv["cat_H"].isin(["matters", "no detectable effect"])).any():
        handles.append(Line2D([], [], marker="D", markerfacecolor="white", markeredgecolor="#666666", linestyle="",
                              markersize=4, label="half not separable from study or not assessable"))
    if drew["dots"]:
        handles.append(Line2D([], [], marker="o", color=S.NULL_COLOUR, linestyle="", markersize=2.5,
                              label="matched random subsets"))
        if (Hv["null_kind"] == "size").any():
            handles.append(Line2D([], [], marker="o", markerfacecolor="none", markeredgecolor=S.NULL_COLOUR,
                                  linestyle="", markersize=2.5, label="size-only random subsets"))
    if drew["bars"]:
        handles.append(Line2D([], [], color=S.NULL_COLOUR, linewidth=2.4, marker="|", markeredgecolor="#888888",
                              label="random subsets: 5th to 95th percentile, median"))
    if drew["band"]:
        handles.append(Patch(facecolor=BAND_COLOUR, label="all donors, 50,000 nuclei (range over seeds)"))
    if drew["seeds"]:
        handles.append(Line2D([], [], color="black", linestyle="--", linewidth=0.6,
                              label="full data, other seeds (median)"))
    bottom = axes[-1, 0].get_position().y0
    fig.legend(handles=handles, loc="upper center", ncol=3, fontsize=6,
               bbox_to_anchor=(0.5, bottom - 0.32 / fig.get_figheight()))
    stem = S.save(fig, figures_dir() / file_stem("fig", "clustering-calibration"))
    m = Hv[Hv["null_kind"].isin(["match", "matchlib"])]
    counts = "; ".join(f"{OBJ_LABEL[t]}: {int_range(g['n_null'])} of {R_TARGET[t]}"
                       for t, g in m.groupby("tag", sort=False)) if len(m) else "none"
    ceil_txt = []
    if drew["band"]:
        ceil_txt.append("Blue band: the range of the same measure for 50,000 random nuclei from all donors (the "
                        "ceiling at the size every half is run at)" +
                        ("" if drew["seeds"] else ", available so far for the objects where it is drawn") + ".")
    if drew["seeds"]:
        ceil_txt.append("Dashed line: the median over other seeds of the full data.")
    if not drew["seeds"]:
        ceil_txt.append("The seed-to-seed ceiling of the full data is pending.")
    shown = words_list([OBJ_LABEL[t] for t in tags])
    fig_block("clustering-calibration", stem,
              ("Interim. " if interim else "") +
              "Each flag half against random subsets, for the three measures (the team's protocol with Harmony). "
              "One row per half that has been run, with its units (donors; libraries for chemistry, region and sort); "
              "the colour strip and diamond colour give the flag. Diamond: the half's value against the full-data "
              "reference restricted to its nuclei. "
              + ("Grey dots" if drew["dots"] else "Grey bars (5th to 95th percentile, with the median)") +
              f": the same measure for random subsets matched on units per study and condition ({counts} per half"
              + (" so far" if interim else "") + ")"
              + ("; open dots, for halves not separable from study: subsets with the same donors per condition from "
                 "any study, shown without a verdict" if (Hv["null_kind"] == "size").any() else "")
              + ("; for ALL's chemistry, region and sort halves: 50 draws matched on library type as well, with the "
                 "measures for sort within neurons" if Hv["libmatched"].any() else "") + ". Ringed: the half falls at or below the cut-off (p ≤ "
              f"{P_CUT}) on that measure. "
              + ("§: verdict from the independent review (see text). " if Hv["rv_override"].any() else "") +
              "kNN preservation is "
              "the more informative measure: AMI's spread among random subsets is mostly seed noise (review). "
              "Random subsets match donors, not nuclei: where a half runs on more nuclei than its subsets (halves "
              "under the 50,000 cap), its kNN preservation is lower for that reason alone. " + " ".join(ceil_txt) + " Every run has at most 50,000 "
              "nuclei. The spread of the random subsets is the interval against which each half is read. Objects: "
              f"{shown}. Source: B4 `headline.tsv`, `all_runs.tsv`, `ceiling.tsv`.", paths)


def fig_recovery(CR, RC, H, paths, interim):
    tags = [t for t in ("EXC_custom", "ALL_custom") if t in set(CR["tag"])]
    cols = {t: H[(H["tag"] == t) & (H["verdict_H"] != "not run")].reset_index(drop=True) for t in tags}
    tags = [t for t in tags if len(cols[t])]
    if not tags:
        return False

    def ref_rows(t):
        if RC is not None and t in set(RC["tag"]):
            return RC[(RC["tag"] == t) & (RC["arm"] == "H")].sort_values("ref_cluster").reset_index(drop=True)
        x = CR[(CR["tag"] == t) & (CR["arm"] == "H")]
        return x.drop_duplicates("ref_cluster").sort_values("ref_cluster").reset_index(drop=True)
    rcs = {t: ref_rows(t) for t in tags}
    nmax = max(len(r) for r in rcs.values())
    ncols = sum(len(cols[t]) for t in tags)
    width = min(S.TEXT_WIDTH_IN, 2.2 * len(tags) + 0.17 * ncols + 0.6)
    fig, axes = plt.subplots(1, len(tags), figsize=(width, 0.105 * nmax + 2.4), squeeze=False,
                             gridspec_kw={"width_ratios": [len(cols[t]) for t in tags], "wspace": 0.95})
    cmap = plt.get_cmap("cividis")
    for ax, tag in zip(axes[0], tags):
        h, rc = cols[tag], rcs[tag]
        cr = CR[(CR["tag"] == tag) & (CR["arm"] == "H")].set_index(["ref_cluster", "half_id"])
        for i, rr in rc.iterrows():
            c = int(rr["ref_cluster"])
            for j, hr in h.iterrows():
                key = (c, hr["half_id"])
                if key not in cr.index:
                    ax.add_patch(Rectangle((j - 0.5, i - 0.5), 1, 1, facecolor="white", edgecolor="#EEEEEE",
                                           linewidth=0.2))
                    continue
                x = cr.loc[key]
                J = pd.to_numeric(x.get("best_J", np.nan), errors="coerce")
                fate = s(x.get("fate"))
                if fate.startswith("absent") or not np.isfinite(J):
                    ax.add_patch(Rectangle((j - 0.5, i - 0.5), 1, 1, facecolor="#EFEFEF", edgecolor="#BBBBBB",
                                           linewidth=0, hatch="...."))
                    continue
                ax.add_patch(Rectangle((j - 0.5, i - 0.5), 1, 1, facecolor=cmap(float(J)), edgecolor="white",
                                       linewidth=0.3))
                if fate.startswith("lost with the flag"):
                    ax.add_patch(Rectangle((j - 0.45, i - 0.45), 0.9, 0.9, facecolor="none",
                                           edgecolor=S.VERDICT_COLOURS["matters"], linewidth=1.3, zorder=5))
                elif fate.startswith("lost with size"):
                    ax.scatter([j], [i], s=4, marker="o", color="white", zorder=5, linewidths=0)
                elif fate.startswith("dissolved"):
                    ax.scatter([j], [i], s=6, marker="x", color="white", zorder=5, linewidths=0.6)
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
        ax.set_xticks(range(len(h)), [hl(r) + (" §" if r["rv_override"] else "") for _, r in h.iterrows()], rotation=90,
                      fontsize=5.4)
        ylab = []
        for _, rr in rc.iterrows():
            mk = ""
            if s(rr.get("one_or_two_donor_cluster")).lower() == "true":
                mk += " ●"
            if has(rr, "top_study_frac") and rr["top_study_frac"] >= 0.9:
                mk += " ◆"
            nc = rr["n_cells"] if has(rr, "n_cells") else (rr["ref_n_cells"] if has(rr, "ref_n_cells") else None)
            n = "" if nc is None else (f" ({nc / 1000:.0f}k)" if nc >= 1000 else f" ({int(nc)})")
            ylab.append(f"{short_name(rr['name'])}{n}{mk}")
        ax.set_yticks(range(len(rc)), ylab, fontsize=5.0)
        ax.tick_params(length=0)
        ax.spines[:].set_visible(False)
        ax.set_title(f"{OBJ_LABEL[tag]}: {len(rc)} reference clusters" + (" (interim)" if h["interim"].any() else ""),
                     fontsize=7, pad=12)
    sm = plt.cm.ScalarMappable(cmap=cmap, norm=plt.Normalize(0, 1))
    cb = fig.colorbar(sm, ax=list(axes[0]), orientation="horizontal", fraction=0.025, pad=0.17, aspect=30)
    cb.set_label("Best Jaccard with any of the half's clusters (0.5 or less: dissolved)", fontsize=6.2)
    cb.ax.tick_params(labelsize=6)
    cb.ax.axvline(J_LOST, color="white", linewidth=0.8)
    handles = [Patch(facecolor="none", edgecolor=S.VERDICT_COLOURS["matters"], linewidth=1.3,
                     label="flagged by B4's rule (lost with the flag)"),
               Line2D([], [], marker="o", color="#00204D", markerfacecolor="white", markeredgecolor="#00204D",
                      linestyle="", markersize=3, label="lost with size (matched subsets lose it too)"),
               Line2D([], [], marker="x", color="#00204D", linestyle="", markersize=3,
                      label="dissolved, within the random range or with no matched null"),
               Patch(facecolor="#EFEFEF", hatch="....", edgecolor="#BBBBBB",
                     label=f"absent: < {MIN_CELLS} nuclei, or its donor or study not in the half")]
    if any((~cols[t]["cat_H"].isin(["matters", "no detectable effect"])).any() for t in tags):
        handles.append(Patch(facecolor="#999999", hatch="////", edgecolor="white",
                             label="hatched strip: half not separable from study (no verdict)"))
    fig.legend(handles=handles, loc="upper center", ncol=1 if width < 5 else 2, fontsize=5.8,
               bbox_to_anchor=(0.5, cb.ax.get_position().y0 - 0.45 / fig.get_figheight()))
    stem = S.save(fig, figures_dir() / file_stem("fig", "clustering-recovery"))
    fig_block("clustering-recovery", stem,
              ("Interim. " if interim else "") +
              "Which full-data populations come back in which half. Rows: the reference clusters (Leiden on every "
              "nucleus of the custom team's object, with Harmony), named by the team's majority label, with their "
              "size; ●: one or two donors hold at least 90% of the cluster's nuclei (B1's rule); ◆: at least 90% come "
              "from one study. Columns: the halves that have been run, grouped by flag (colour strip; ▼: structure "
              "changes for the whole partition" + ("; § as in the headline table" if H["rv_override"].any() else "")
              + "). Shade: the cluster's best Jaccard with any "
              "of the half's clusters, on the shared nuclei (Hennig 2007: 0.5 or less is dissolved). Orange box: lost "
              "with the flag, by B4's rule fixed in advance: best Jaccard 0.5 or less, below the 5th percentile of the "
              "same cluster across the matched random subsets, whose median is above 0.5. A screen, not a finding: "
              "with Harmony it flags about as many pairs as chance gives, and a flagged merge can be a seed event "
              "(see text). A cluster absent from a half for lack of nuclei, or because its donor "
              "or study is not there, is a matter of composition, not structure. One run per half; up to 50,000 "
              "nuclei. Source: B4 `cluster_recovery.tsv`, `reference_clusters.tsv`.", paths)
    return True


def umap_panels(H, L):
    out = []
    for tag in ("EXC_custom", "ALL_custom"):
        if tag not in L:
            continue
        h = H[(H["tag"] == tag)]
        if tag == "EXC_custom":
            sel = tested(h)
        else:
            sel = h[h["cat_H"] == "matters"]
            if not len(sel) and out:
                continue
        avail = set(L[tag]["panel"])
        missing = [r["run_id"] for _, r in sel.iterrows() if r["run_id"] not in avail]
        if missing:
            print(f"s4: UMAP coordinates missing for {tag}: {', '.join(missing)} (rerun --fetch-umaps)")
        if "full data" in avail:
            out.append((tag, "full data", f"{OBJ_LABEL[tag]}\nfull data (reference)"))
        for _, r in sel.iterrows():
            if r["run_id"] in avail:
                out.append((tag, r["run_id"], f"{OBJ_LABEL[tag]}\n{hl(r)} ({units_text(r, short=True)})"))
    return out


def fig_umap(H, paths_extra):
    L = {}
    for tag in ("EXC_custom", "ALL_custom"):
        fp = LAYOUTS / f"{tag}.parquet"
        if fp.exists() and tag in set(H["tag"]):
            L[tag] = pd.read_parquet(fp)
    panels = umap_panels(H, L) if L else []
    if len(panels) > 1:
        ncol = 3
        nrow = int(np.ceil(len(panels) / ncol))
        fig, axes = plt.subplots(nrow, ncol, figsize=(S.TEXT_WIDTH_IN, 2.15 * nrow + 0.3), squeeze=False,
                                 gridspec_kw={"wspace": 0.04, "hspace": 0.16})
        for ax, (tag, pid, title) in zip(axes.ravel(), panels):
            d = L[tag][L[tag]["panel"] == pid].sample(frac=1, random_state=0)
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
            for sp_ in ax.spines.values():
                sp_.set_visible(False)
        for ax in axes.ravel()[len(panels):]:
            ax.axis("off")
        stem = S.save(fig, figures_dir() / file_stem("fig", "clustering-umap"))
        n = int(L[panels[0][0]].groupby("panel").size().median())
        fig_block("clustering-umap", stem,
                  "The full data and each half of the custom team's excGSE263468 object that has been tested (and, "
                  "in ALL, any half whose structure changes), each half in its own UMAP (computed on the half's own "
                  "Harmony embedding), every nucleus coloured and numbered by its full-data reference cluster "
                  f"(numbers as in the recovery figure, H prefix dropped; colours repeat, numbers do not). About {n:,} "
                  "random nuclei per panel. A picture only: UMAP distorts distances and neighbourhoods, and no "
                  "conclusion is drawn from it; the measures decide. Source: B4's UMAP coordinates on NEMO "
                  "(`work/<object>/reference/seed0/umap_H.npy` and each half's `results/half__*_umap.npz`), "
                  "subsampled into `analyses/report/inputs/b4_layouts/`.",
                  [LAYOUTS / f"{t}.parquet" for t in L] + paths_extra)
        return "layouts"
    pngs = []
    h = tested(H[H["tag"] == "EXC_custom"])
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
              "only: no conclusion is drawn from it. Source: B4 `figures/EXC_custom/umap_<flag>.png`, composed "
              "unchanged.", [p for _, p in pngs])
    return "B4 figures"


# ------------------------------------------------------------------------------------------------ values
def changes_clause(h, arm) -> str:
    ch = h[h[f"cat_{arm}"] == "matters"]
    if not len(ch):
        return "in no half"
    items = []
    for _, r in ch.iterrows():
        on = words_list([MEAS_WORD[m] for m in low_p(r, arm)])
        items.append(f"{hl(r)} (on {on}: AMI {ordinal(r.get(f'ami_{arm}_pct'))} percentile, p "
                     f"{f_p(r.get(f'ami_{arm}_p'))}; neighbourhood preservation "
                     f"{ordinal(r.get(f'knn_pres_{arm}_pct'))}, p {f_p(r.get(f'knn_pres_{arm}_p'))}"
                     + (", interim" if r["interim"] else "") + ")")
    return f"in {len(ch)}: {words_list(items)}"


def pct_p(r, m, arm) -> str:
    return f"{ordinal(r.get(f'{m}_{arm}_pct'))} percentile, p {f_p(r.get(f'{m}_{arm}_p'))}"


def verdict_word(c) -> str:
    return {"matters": "changes", "no detectable effect": "holds", "not separable": "not separable",
            "not assessable": "not assessable", "awaiting result": "not run"}[c]


def values(H, R, CR, RC, C, V, final, interim, pending, rv, A=None, RCOV=None, CPC=None, ref_genes=None):
    tags = [t for t in OBJECTS if t in set(H["tag"])]
    if rv:
        V["rv_verdict"] = rv["verdict"]
        V["rv_date"] = rv["date"]
        V["rv_snapshot"] = rv["snapshot"]
    V["is_interim"] = "yes" if (interim or pending) else "no"
    V["b4_date"] = b4_report_date() or "its latest hand-back"
    V["status_final"] = "; ".join(final) if final else "nothing yet"
    V["status_interim"] = "; ".join(interim) if interim else "nothing"
    V["status_pending"] = "; ".join(pending) if pending else "nothing"
    desc = []
    cus = [OBJ_POOL[t] for t in ("EXC_custom", "ALL_custom") if t in tags]
    if cus:
        desc.append(f"the custom team's {' and '.join(cus)} object{'s' if len(cus) > 1 else ''}")
    if "EXC_fable" in tags:
        fl = words_list([FLAG_WORD.get(f, f) for f in S.FLAG_ORDER if f in set(H[H["tag"] == "EXC_fable"]["flag"])])
        desc.append(f"the fable5.1 team's excGSE263468 object ({fl} only, with that team's own protocol)")
    V["objects_desc"] = words_list(desc)
    V["r_design"] = f"{R_TARGET['EXC_custom']} per half ({R_TARGET['ALL_custom']} in the ALL pool)"
    V["n_target_max"] = f_int(pd.to_numeric(H["n_target"]).max())
    V["min_share_run"] = f"{100 * MIN_CELLS / pd.to_numeric(H['n_target']).max():.2f}%"
    fb = H[H["hvg_fallback"] != ""]
    V["hvg_fallback_clause"] = (
        f"In {len(fb)} half run{'s' if len(fb) > 1 else ''} the per-batch selection of variable genes fell back to "
        f"study as the batch, as the fixed protocol provides "
        f"({words_list([f'{hl(r)}, {OBJ_LABEL[r.tag]}' for _, r in fb.iterrows()])})."
        if len(fb) else "No half run needed the protocol's fallback for the per-batch selection of variable genes.")
    for tag in tags:
        o = OBJ_SHORT[tag]
        h = H[H["tag"] == tag]
        te = tested(h)
        V[f"{o}_n_testable"] = str(int((h["status"] == "testable").sum()))
        V[f"{o}_n_tested"] = str(len(te))
        ov = te[te["rv_override"]]
        V[f"{o}_override_note"] = (" (counting " + words_list([hl(r) for _, r in ov.iterrows()]) +
                                   " as the independent review reads it, §)") if len(ov) else ""
        V[f"{o}_tested_flags"] = words_list([FLAG_WORD.get(f, f) for f in S.FLAG_ORDER if f in set(te["flag"])])
        V[f"{o}_expected_chance"] = f_num(0.05 * len(te), 1)
        V[f"{o}_nnull_range"] = int_range(te["n_null"])
        for arm in ("H", "U"):
            V[f"{o}_n_changes_{arm}"] = str(int((te[f"cat_{arm}"] == "matters").sum()))
            V[f"{o}_changes_clause_{arm}"] = changes_clause(te, arm)
            V[f"{o}_n_hold_{arm}"] = str(int((te[f"cat_{arm}"] == "no detectable effect").sum()))
        both_hold = te[(te["cat_H"] == "no detectable effect") & (te["cat_U"] == "no detectable effect")]
        V[f"{o}_n_hold_both"] = str(len(both_hold))
        dis = te[te["cat_H"] != te["cat_U"]]
        V[f"{o}_arm_disagree"] = words_list([f"{hl(r)} ({verdict_word(r['cat_H'])} with Harmony, "
                                             f"{verdict_word(r['cat_U'])} without)" for _, r in dis.iterrows()]) \
            if len(dis) else "no half"
        nsf = [FLAG_WORD.get(f, f) for f in S.FLAG_ORDER if f != "study" and
               f in set(h[h["status"] != "testable"]["flag"])]
        V[f"{o}_ns_flags_cap"] = (words_list(nsf)[:1].upper() + words_list(nsf)[1:]) if nsf else ""
        V[f"{o}_ns_pending"] = "yes" if (~h[h["status"] != "testable"]["has_values"]).any() else "no"
        part = te[[len(r["studies_whole"]) > 0 for _, r in te.iterrows()]]
        V[f"{o}_partial_split"] = words_list([f"{hl(r)} (whole: {r['studies_whole'].replace(',', ', ')})"
                                              for _, r in part.iterrows()]) if len(part) else "none"
        by_st = {}
        for _, r in te.iterrows():
            sp_ = [x for x in r["studies_split"].split(",") if x]
            if len(sp_) == 1:
                by_st.setdefault(sp_[0], [])
                if FLAG_WORD.get(r["flag"], r["flag"]) not in by_st[sp_[0]]:
                    by_st[sp_[0]].append(FLAG_WORD.get(r["flag"], r["flag"]))
        V[f"{o}_one_study_split"] = "; ".join(f"{words_list(fl)}, within {st}" for st, fl in by_st.items()) \
            if by_st else "none"
        if len(te):
            V[f"{o}_ami_range_H"] = f_range(te["ami_H"], 2)
            spread = ((pd.to_numeric(te["ami_H_null_p95"]) - pd.to_numeric(te["ami_H_null_p05"])) / 2).median()
            V[f"{o}_ami_null_halfwidth_H"] = f_num(spread, 2)
            V[f"{o}_ami_pct_range_H"] = f"{ordinal(te['ami_H_pct'].min())} and {ordinal(te['ami_H_pct'].max())}"
            V[f"{o}_knn_pct_range_H"] = f"{ordinal(te['knn_pres_H_pct'].min())} and " \
                                        f"{ordinal(te['knn_pres_H_pct'].max())}"
            V[f"{o}_knn_range_H"] = f_range(te["knn_pres_H"], 2)
    V["has_interim"] = "yes" if interim else "no"
    chance_values(H, V)
    sex_paragraph(H, V)
    female_reruns(V, rv, A)
    changes_paragraph(H, V, rv)
    borderline_paragraph(H, V, rv, RCOV, A)
    gene_universe(H, R, V, ref_genes)
    ceiling_text_values(C, CPC, V)
    small_flags(H, V)
    fable_clause(H, V)
    integration_values(H, R, V)
    cluster_values(CR, RC, V, rv)


def sex_paragraph(H, V):
    sx = H[(H["flag"] == "sex") & H["tag"].isin(["EXC_custom", "EXC_fable"]) & H["has_values"]]
    if not len(sx) or sx["tag"].nunique() < 2:
        V["sex_paragraph"] = ""
        return
    allhold = (sx["cat_H"] == "no detectable effect").all() and (sx["cat_U"] == "no detectable effect").all()
    pc = pd.concat([sx[f"{m}_{a}_pct"] for m in ("ami", "mean_best_jaccard") for a in ("H", "U")
                    if f"{m}_{a}_pct" in sx.columns])
    cu = sx[sx["tag"] == "EXC_custom"]
    lows = [(r[f"{m}_{a}_pct"], r, m, a) for _, r in cu.iterrows() for m in ("ami", "knn_pres") for a in ("H", "U")
            if has(r, f"{m}_{a}_pct")]
    lows.sort(key=lambda x: x[0])
    _, r, m, _ = lows[0]
    fb = sx[(sx["tag"] == "EXC_fable") & (sx["group"] == r["group"])]
    fbt = (f"; in the fable5.1 object the same half and measure sit at the {ordinal(fb[f'{m}_H_pct'].iloc[0])} and "
           f"{ordinal(fb[f'{m}_U_pct'].iloc[0])} percentiles") if len(fb) else ""
    if allhold:
        V["sex_paragraph"] = (
            "**Sex: no detectable change, in either team's object.** The female and male halves show no detectable "
            "change in the custom team's object or in fable5.1's, each with its own protocol, with and without "
            "integration. On AMI "
            f"and mean best Jaccard they sit between the {ordinal(pc.min())} and {ordinal(pc.max())} percentiles of "
            f"their matched random subsets. The lowest value is the {half_name('sex', r['group'])} half's "
            f"{MEAS_WORD[m]} in the custom object ({pct_p(r, m, 'H')} with Harmony; {pct_p(r, m, 'U')} without), "
            f"above the cut-off{fbt}. The fable5.1 result is the clean one.")
    else:
        V["sex_paragraph"] = ("**Sex.** " + "; ".join(
            f"{OBJ_LABEL[r_['tag']]}, {half_name('sex', r_['group'])}: {verdict_word(r_['cat_H'])} with Harmony, "
            f"{verdict_word(r_['cat_U'])} without" for _, r_ in sx.iterrows()) + ".")




def changes_paragraph(H, V, rv):
    """A real change (with Harmony, resolved), or a 'changes by the rule' that is not a result (unresolved)."""
    out = []
    for _, r in tested(H).iterrows():
        arms = [a for a in ("H", "U") if r[f"cat_{a}"] == "matters"]
        if not arms or r["rv_override"]:
            continue
        if r["cat_H"] == "matters" and r["cp_H"] != "unresolved":
            on = low_p(r, "H")
            m = on[0] if on else "ami"
            out.append(f"**{hl(r)} ({OBJ_LABEL[r['tag']]}) changes{' (interim)' if r['interim'] else ''}.** With "
                       f"Harmony its {MEAS_WORD[m]} is {f_num(r[f'{m}_H'], 3)} against a matched median of "
                       f"{f_num(r[f'{m}_H_null_median'], 3)} ({pct_p(r, m, 'H')}); without integration it "
                       f"{verdict_word(r['cat_U'])} ({pct_p(r, m, 'U')}).")
        else:
            out.append(not_a_result(r, rv))
    for _, r in H[H["rv_override"]].iterrows():
        out.append(override_paragraph(r, rv))
    V["changes_paragraphs"] = "\n\n".join(out)


def straddles(r, m, a) -> bool:
    """Whether the Clopper-Pearson interval for the tail probability straddles the cut-off."""
    c = re.findall(r"[\d.]+", s(r.get(f"{m}_{a}_tail_ci")))
    return len(c) == 2 and float(c[0]) <= P_CUT <= float(c[1])


def ci(r, m, a) -> str:
    c = s(r.get(f"{m}_{a}_tail_ci"))
    return f", 95% interval for the tail {c}" if c else ""


def not_a_result(r, rv) -> str:
    m = "ami" if (has(r, "ami_U_p") and r["ami_U_p"] <= P_CUT) or (has(r, "ami_H_p") and r["ami_H_p"] <= 0.05) \
        else "knn_pres"
    txt = (f"**{hl(r)} ({OBJ_LABEL[r['tag']]}): not a result.** With Harmony, the primary, it shows no detectable change"
           f" ({MEAS_WORD[m]} {pct_p(r, m, 'H')}{ci(r, m, 'H')})"
           + (", but the interval straddles 0.025, so it is unresolved" if r["cp_H"] == "unresolved" else "") +
           f"; without integration it crosses the line ({pct_p(r, m, 'U')}{ci(r, m, 'U')})"
           + (", also unresolved" if r["cp_U"] == "unresolved" else "") + ".")
    v1 = read_b4(V1 / r["tag"] / "headline.tsv")
    if v1 is not None and "half_id" in v1.columns:
        x = v1[v1["half_id"] == r["half_id"]]
        if len(x) and s(x["verdict_H"].iloc[0]) != r["verdict_H"]:
            x = x.iloc[0]
            txt += (f" The label has moved as subsets arrived: with {int(x['n_null'])} subsets, in B4's version 1, it "
                    f"{verdict_word(category(x['verdict_H']))} with Harmony and {verdict_word(category(x['verdict_U']))}"
                    f" without; with {int(r['n_null'])} it {verdict_word(r['cat_H'])} with Harmony and "
                    f"{verdict_word(r['cat_U'])} without.")
    rr = rv.get("reruns") if rv else None
    if rr is not None:
        x = rr[(rr["half"] == r["half_id"]) & (rr["arm"] == "H") & (rr["measure"] == m)]
        if len(x):
            x = x.iloc[0]
            pcts = sorted(float(p) for p in str(x["rerun_pcts"]).split())
            vals = [float(x["original"])] + [float(v) for v in str(x["reruns"]).split()]
            below = all(v < float(x["null_median"]) for v in vals)
            txt += (f" Rerun {len(pcts)} times with new seeds by the independent review, its {MEAS_WORD[m]} with "
                    f"Harmony falls between the {ordinal(pcts[0])} and {ordinal(pcts[-1])} percentiles (median "
                    f"{ordinal(x['rerun_median_pct'])})" + (f", every one of the {len(vals)} runs below the subsets' "
                                                             f"median: a small, consistent shortfall with Harmony, "
                                                             f"below the cut-off, cause not identified" if below else "")
                    + ".")
    whole = [x for x in r["studies_whole"].split(",") if x]
    if whole and has(r, "cells_in_split_studies") and r["n_cells"]:
        share = 100 * (1 - r["cells_in_split_studies"] / r["n_cells"])
        txt += (f" The comparison is narrow: {share:.0f}% of the half's nuclei come from {words_list(whole)}, "
                f"identical in the half and in every subset, so only "
                f"{words_list([x for x in r['studies_split'].split(',') if x])} varies.")
    if r["tag"] == "EXC_custom" and r["half_id"] == "age=lt_median":
        txt += (" B4 has withdrawn the tauopathy-subtype reading of its version 1: the enrichment of corticobasal "
                "degeneration and Pick's disease among the younger GSE327289 donors is weak and does not predict AMI "
                "among the subsets (review, finding 1).")
    return txt


def override_paragraph(r, rv) -> str:
    """A half whose interim 'changes' the review shows is not a result, from the review's tables."""
    txt = (f"**{hl(r)} ({OBJ_LABEL[r['tag']]}): no detectable change, with a small AMI shortfall with Harmony, cause "
           f"not identified (§, from the independent review).** In B4's interim table it changes on AMI with Harmony "
           f"({pct_p(r, 'ami', 'H')}, {int(r['n_null'])} subsets) and holds without integration "
           f"({pct_p(r, 'ami', 'U')}).")
    snap, pres = rv.get("snap"), rv.get("pres")
    if snap is not None:
        x = snap[snap["half"] == r["half_id"]].set_index(["arm", "measure"])
        if ("H", "ami") in x.index and ("U", "ami") in x.index:
            ph, pu = float(x.loc[("H", "ami"), "p_lower"]), float(x.loc[("U", "ami"), "p_lower"])
            word = lambda p: "changes" if p <= P_CUT else "holds"  # noqa: E731
            txt += (f" With {int(x.loc[('H', 'ami'), 'R'])} subsets, at the review's snapshot, the labels had swapped: "
                    f"with Harmony it {word(ph)} (p {f_p(ph)}), without integration it {word(pu)} (p {f_p(pu)}).")
            if pres is not None:
                q = pres[(pres["half"] == r["half_id"]) & (pres["measure"] == "ami")].set_index("arm")
                if {"H", "U"} <= set(q.index):
                    txt += (f" The 95% intervals for the half's tail probability, {q.loc['H', 'tail_CI95']} with "
                            f"Harmony and {q.loc['U', 'tail_CI95']} without, straddle the 0.025 cut-off; the label "
                            f"depends on how many subsets have run.")
    rr = rv.get("reruns")
    if rr is not None:
        x = rr[(rr["half"] == r["half_id"]) & (rr["arm"] == "H") & (rr["measure"] == "ami")]
        if len(x):
            x = x.iloc[0]
            pcts = sorted(float(p) for p in str(x["rerun_pcts"]).split())
            vals = [float(x["original"])] + [float(v) for v in str(x["reruns"]).split()]
            below = all(v < float(x["null_median"]) for v in vals)
            txt += (f" Rerun {len(pcts)} times with new seeds (same protocol and code), the half's AMI with Harmony "
                    f"falls between the {ordinal(pcts[0])} and {ordinal(pcts[-1])} percentiles of its subsets (median "
                    f"{ordinal(x['rerun_median_pct'])})" + (f"; all {len(vals)} runs are below the subsets' median, so "
                                                             f"the half sits a little low, well short of the cut-off"
                                                             if below else "") + ".")
    whole = [x for x in r["studies_whole"].split(",") if x]
    if whole and has(r, "cells_in_split_studies") and r["n_cells"]:
        share = 100 * (1 - r["cells_in_split_studies"] / r["n_cells"])
        txt += (f" The comparison is narrow: {share:.0f}% of the half's nuclei come from {words_list(whole)}, "
                f"identical in the half and in every subset, so only "
                f"{words_list([x for x in r['studies_split'].split(',') if x])} varies.")
    txt += (" The tauopathy-subtype explanation in B4's interim report is not supported: the enrichment of "
            "corticobasal degeneration and Pick's disease among the younger donors is weak, and it does not predict "
            "AMI among the matched subsets (review, finding 1).")
    return txt


def borderline_paragraph(H, V, rv, RCOV=None, A=None):
    """Halves that show no detectable change but are unresolved (or borderline) with Harmony, with their readings."""
    out, sex_notes = [], []
    for _, r in tested(H[(H["cat_H"] == "no detectable effect") & ~H["rv_override"] &
                         (H["tag"] != "ALL_custom")]).iterrows():
        if any(r[f"cat_{a}"] == "matters" for a in ("H", "U")):
            continue  # handled as 'not a result'
        hits = [(m, a) for a in ("H", "U") for m in ("ami", "knn_pres")
                if straddles(r, m, a) or (m in low_p(r, a, P_BORDER) and m not in low_p(r, a, P_CUT))]
        if not hits:
            continue
        ms = sorted({m for m, _ in hits})
        if r["flag"] == "sex" and V.d.get("sex_paragraph"):
            sex_notes.append(f" The {half_name('sex', r['group'])} half is unresolved on "
                             f"{words_list([MEAS_WORD[m] for m in ms])} "
                             + " and ".join("with Harmony" if a == "H" else "without integration"
                                            for a in sorted({a for _, a in hits})) +
                             f" ({'; '.join(f'{pct_p(r, m, a)}{ci(r, m, a)}' for m, a in hits)}).")
            continue
        word = "unresolved" if any(straddles(r, m, a) for m, a in hits) else "borderline"
        txt = (f"{hl(r)} ({OBJ_LABEL[r['tag']]}) is {word} on {words_list([MEAS_WORD[m] for m in ms])} ("
               + "; ".join(f"{pct_p(r, m, a)}{ci(r, m, a)} {'with Harmony' if a == 'H' else 'without'}"
                           for m, a in hits) + ").")
        if RCOV is not None and has(r, "n_target") and r["n_cells"] <= r["n_target"]:
            x = RCOV[(RCOV["tag"] == r["tag"]) & (RCOV["half_id"] == r["half_id"])]
            hc, mc = x[x["kind"] == "half"]["n_cells"], x[x["kind"] == "match"]["n_cells"]
            if len(hc) and len(mc) and (mc < hc.iloc[0]).mean() > 0.9:
                txt += (f" B4 re-reads it as a matter of cell number: the half is under the 50,000 cap and runs on all "
                        f"its nuclei, and {int((mc < hc.iloc[0]).sum())} of its {len(mc)} subsets ran on fewer; "
                        f"neighbourhood preservation falls with cell number")
                if rv and "cmp_pct" in rv and r["half_id"] == "age=ge_median":
                    txt += (f", and among the {rv['cmp_n']} subsets with at least {rv['cmp_cells']} nuclei the half "
                            f"sits at the {ordinal(rv['cmp_pct'])} percentile (review)")
                txt += "."
        adj = adj_range(r, A)
        if adj:
            txt += f" Adjusted post hoc, its kNN percentile with Harmony is the {adj}."
        out.append(txt)
    V["borderline_paragraph"] = " ".join(out)
    V["sex_unresolved"] = "".join(sex_notes)
    un = tested(H[(H["cp_H"] == "unresolved") & (H["tag"] == "EXC_custom")])
    V["unresolved_H"] = words_list([hl(r) for _, r in un.iterrows()]) if len(un) else "none"
    V["n_unresolved_H"] = str(len(un))
    adj_low = []
    if A is not None:
        for _, r in tested(H[(H["cp_H"] != "unresolved") & (H["cat_H"] == "no detectable effect") &
                             (H["tag"] != "ALL_custom")]).iterrows():
            x = A[(A["tag"] == r["tag"]) & (A["half_id"] == r["half_id"]) & (A["measure"] == "knn_pres_H")]
            if len(x) and x["adj_pct"].min() < 10 and r.get("knn_pres_H_pct", 100) >= 10:
                adj_low.append(f"the {half_name(r['flag'], r['group'], r['tag'])} half's kNN percentile with Harmony "
                               f"falls from the {ordinal(r['knn_pres_H_pct'])} to the {adj_range(r, A)} "
                               f"({OBJ_LABEL[r['tag']]})")
    V["adjusted_low"] = ("After B4's post-hoc adjustment for nuclei, effective donors, study shares and cell-class "
                         "mix, " + words_list(adj_low) + ", still above the cut-off.") if adj_low else ""


def adj_range(r, A) -> str:
    x = adj_rows(r, A)
    if x is None or not len(x):
        return ""
    lo, hi = x["adj_pct"].min(), x["adj_pct"].max()
    return ordinal(lo) if ordinal(lo) == ordinal(hi) else f"{ordinal(lo)} to {ordinal(hi)}"


def chance_values(H, V):
    """Expected chance 'changes' per arm: each half is tested at size at most 2 x (b_max + 1)/(R + 1)."""
    for tag in [t for t in OBJECTS if t in set(H["tag"])]:
        te = tested(H[(H["tag"] == tag) & (H["unit"] == "donor")])
        if not len(te):
            continue
        R = int(te["n_null"].min())
        bmax = int(np.floor(P_CUT * (R + 1) - 1))
        size = min(1.0, 2 * (bmax + 1) / (R + 1))
        o = OBJ_SHORT[tag]
        V[f"{o}_expected_chance"] = f_num(size * len(te), 1)
        V[f"{o}_p_any_chance"] = f_num(1 - (1 - size) ** len(te), 2)
        V[f"{o}_size_per_half"] = f_num(size, 2)


def gene_universe(H, R, V, ref_genes):
    """Halves not separable from study: the gene universe of the half's own run against the reference's."""
    V["gene_paragraph"] = ""
    if R is None or "n_candidate_genes" not in R.columns or not ref_genes:
        return
    ns = H[(H["tag"] == "EXC_custom") & (H["status"] != "testable") & H["has_values"]]
    if not len(ns):
        return
    runs = R[R["tag"] == "EXC_custom"]
    rows = []
    for _, r in ns.iterrows():
        h = runs[(runs["kind"] == "half") & (runs["half_id"] == r["run_id"])]
        z = runs[(runs["kind"] == r["null_kind"]) & (runs["half_id"] == r["run_id"])]
        if not len(h) or not len(z):
            continue
        h = h.iloc[0]
        rows.append({"label": hl(r), "genes": int(h["n_candidate_genes"]), "hj": float(h["hvg_jaccard_vs_ref"]),
                     "knn": float(h["knn_pres_H"]), "zhj": z["hvg_jaccard_vs_ref"].astype(float),
                     "zknn": z["knn_pres_H"].astype(float), "studies": set(r["studies"].split(","))})
    big = [x for x in rows if x["genes"] >= 1.2 * ref_genes]
    rest = [x for x in rows if x["genes"] < 1.2 * ref_genes]
    if not big:
        return
    lim = set.intersection(*[x["studies"] for x in rest]) - set.union(*[x["studies"] for x in big]) if rest else set()
    zhj = pd.concat([x["zhj"] for x in big])
    lost = [x for x in rest if x["knn"] < x["zknn"].min()]
    V["gene_paragraph"] = (
        "**Halves not separable from study (descriptive).** Against random subsets with the same donors per condition "
        "from any study, several of these halves keep neighbourhoods far worse. B4 found that much of this is the "
        "protocol's gene universe, not biology: the candidate genes are those measured in every study present"
        + (f", and {words_list(sorted(lim))} measures the fewest" if len(lim) == 1 else "") +
        f". The {len(big)} halves without it ({words_list([x['label'] for x in big])}) run on "
        f"{f_int(min(x['genes'] for x in big))} to {f_int(max(x['genes'] for x in big))} candidate genes instead of the "
        f"reference's {f_int(ref_genes)}; their variable genes overlap the reference's by "
        f"{f_range([x['hj'] for x in big], 2)}, against {f_range(zhj, 2)} for their subsets, and their kNN preservation "
        f"is {f_range([x['knn'] for x in big], 2)}, against {f_range(pd.concat([x['zknn'] for x in big]), 2)}."
        + (f" Of the halves on the reference's gene universe, {words_list([x['label'] for x in lost])} still fall "
           f"below all their subsets on kNN preservation." if lost else "") +
        " These halves differ from the full data in study as much as in the flag, so no verdict is given.")


def ceiling_text_values(C, CPC, V):
    if C is None:
        return
    a = C[(C["tag"] == "ALL_custom") & (C["arm"] == "H")]
    if len(a) and not (a["kind"] == SEEDS).any() and (a["kind"] == CELLSUB).any():
        V["all_cellsub_dissolved"] = f_num(pd.to_numeric(a[a["kind"] == CELLSUB]["n_dissolved"]).median(), 0)
    x = C[(C["tag"] == "EXC_custom") & (C["arm"] == "H") & (C["kind"] == SEEDS)]
    if len(x):
        V["exc_seed_dissolved"] = int_range(x["n_dissolved"])
    if CPC is not None:
        y = CPC[(CPC["tag"] == "EXC_custom") & (CPC["arm"] == "H") & (CPC["kind"] == SEEDS)]
        un = y[pd.to_numeric(y["min"], errors="coerce") <= J_LOST]
        if len(un):
            V["exc_seed_unstable"] = words_list([short_name(n) for n in un.sort_values("ref_cluster")["name"]])


def pct_of(v) -> float:
    """'3.17e+05 (0.0)' -> 0.0 (B4's null_covariates cells: the half's value and its percentile among the draws)."""
    m = re.search(r"\(([\d.]+)\)", s(v))
    return float(m.group(1)) if m else np.nan


def rerun_pcts(R, tag, hid, col) -> list[float]:
    """Percentiles of the half's reruns (halflib) among its library-type-matched draws (matchlib)."""
    if R is None or col not in R.columns:
        return []
    x = R[(R["tag"] == tag) & (R["half_id"] == hid)]
    null = pd.to_numeric(x[x["kind"] == "matchlib"][col], errors="coerce").dropna().to_numpy()
    reps = pd.to_numeric(x[x["kind"] == "halflib"][col], errors="coerce").dropna().to_numpy()
    if not len(null) or not len(reps):
        return []
    return [100 * ((null < v).sum() + 0.5 * (null == v).sum()) / len(null) for v in reps]


def prange(p) -> str:
    if not p:
        return ""
    lo, hi = ordinal(min(p)), ordinal(max(p))
    return f"all {len(p)} reruns at the {lo}" if lo == hi else f"its {len(p)} reruns at the {lo} to {hi}"


LIB_READING = {
    # B4's reading of a library-level half that changes (report version 3, section 2), shown only while it changes
    ("ALL_custom", "chemistry=other"):
        "Its complement, the 10x v3 half, does better than every subset: the deeper 10x v3 libraries shape the pooled "
        "clustering more than the rest. Within GSE263468 chemistry largely follows donor, so B4 reads this as chemistry "
        "together with depth and the donor sets run on each: a technical axis, not biology.",
    ("ALL_custom", "region=other"):
        "B4 reads it as biology: the region-specific neuron structure B1 found (section 3), the populations named "
        "below.",
}


def lib_sentence(r, R, A) -> str:
    """One library-level ALL half against its library-type-matched draws."""
    neu = r["msuf"] == "_neu"
    where = " within neurons" if neu else ""
    lab = hl_full(r).replace(", within neurons", "")
    v = "changes by the rule" if r["cat_H"] == "matters" else "shows no detectable change"
    parts = []
    for m in ("ami", "knn_pres"):
        rp = rerun_pcts(R, r["tag"], r["half_id"], f"{m}_H{r['msuf']}")
        parts.append(f"{'AMI' if m == 'ami' else 'kNN preservation'} {ordinal(r[f'{m}_H_pct'])}"
                     + (f", {prange(rp)}" if rp else ""))
    txt = f"{lab}{where} {v} with Harmony ({'; '.join(parts)})"
    u = [ordinal(r.get(f"{m}_U_pct")) for m in ("ami", "knn_pres")]
    txt += f"; without integration AMI {u[0]}, kNN {u[1]}"
    if r["cat_U"] != r["cat_H"]:
        txt += f", where it {'changes by the rule' if r['cat_U'] == 'matters' else 'shows no detectable change'}"
    labels = [a for a in ("H", "U") if r[f"cp_{a}"] == "unresolved"]
    if labels:
        txt += "; unresolved " + (" and ".join("with Harmony" if a == "H" else "without integration" for a in labels))
    return txt


def all_values(H, R, CR, A, NC, V):
    h = H[H["tag"] == "ALL_custom"]
    if not len(h):
        return
    don = tested(h[h["unit"] == "donor"])
    lib = h[h["libmatched"]]
    # ---- donor-level
    if len(don):
        txt = (f"**ALL: donor-level flags** ({int(don['n_null'].min())} matched subsets per half). "
               f"{(don['cat_H'] == 'no detectable effect').sum()} of {len(don)} donor-level halves "
               f"({words_list([FLAG_WORD[f] for f in S.FLAG_ORDER if f in set(don['flag'])])}) show no detectable change "
               f"in the overall partition or neighbourhoods with Harmony, and "
               f"{(don['cat_U'] == 'no detectable effect').sum()} without integration; about "
               f"{V.d.get('all_expected_chance', '–')} \"changes\" would be expected by chance.")
        un = [(r, a) for _, r in don.iterrows() for a in ("H", "U") if r[f"cp_{a}"] == "unresolved"]
        if un:
            txt += (" Unresolved: " + words_list([f"{hl(r)} {'with Harmony' if a == 'H' else 'without integration'}"
                                                  for r, a in un]) + ".")
        low = don.sort_values("knn_pres_H_pct").iloc[0]
        exc = tested(H[(H["tag"] == "EXC_custom") & (H["unit"] == "donor")])
        same = len(exc) and exc.sort_values("knn_pres_H_pct").iloc[0]["half_id"] == low["half_id"]
        txt += (f" The lowest on neighbourhoods is the {half_name(low['flag'], low['group'], 'ALL_custom')} half "
                f"({pct_p(low, 'knn_pres', 'H')}{ci(low, 'knn_pres', 'H')})" + (", as in excGSE263468" if same else ""))
        if NC is not None:
            x = NC[(NC["tag"] == "ALL_custom") & (NC["half_id"] == low["half_id"]) & (NC["null"] == "match")]
            if len(x) and "eff_donors" in x.columns:
                txt += (f", and it has fewer effective donors than most of its subsets ("
                        f"{ordinal(pct_of(x['eff_donors'].iloc[0]))} percentile)")
        txt += "."
        if A is not None and "null" in A.columns:
            a = A[(A["tag"] == "ALL_custom") & A["half_id"].isin(don["half_id"]) & (A["null"] == "match")]
            if len(a):
                txt += (f" B4's post-hoc adjustment for nuclei, donors, study shares and cell-class mix moves no "
                        f"donor-level half below the {ordinal(a['adj_pct'].min())} percentile.")
        sx = H[(H["flag"] == "sex") & H["has_values"]]
        if len(sx) and (sx["cat_H"] == "no detectable effect").all():
            txt += " Sex gives the same answer in both pools and in both teams' objects."
        V["all_donor_paragraph"] = txt
    # ---- library-level
    if len(lib):
        r0 = lib.iloc[0]
        txt = (f"**ALL: library-level flags.** Chemistry, region and sort split GSE263468's libraries, which hold "
               f"different cells by design, so B4 judged them, as fixed in its methods (section 1.8) before any ALL "
               f"result was read, against {int(r0['n_null'])} draws of libraries matched on study, condition and library "
               f"type, on the whole structure for chemistry and region and within neurons (5,000 per run) for sort; each "
               f"half was also rerun with new seeds. With {int(r0['n_null'])} subsets a half below every one of them has "
               f"p {f_p(1 / (r0['n_null'] + 1))} and a Clopper–Pearson interval of "
               f"{s(lib.sort_values('ami_H_pct').iloc[0]['ami_H_tail_ci'])}, which can never lie wholly below 0.025, so "
               f"such a change is labelled unresolved by the interval rule. ")
        sent = []
        for flag in [f for f in S.FLAG_ORDER if f in set(lib["flag"])]:
            for _, r in lib[lib["flag"] == flag].iterrows():
                t = lib_sentence(r, R, A) + "."
                if r["cat_H"] == "matters" and (r["tag"], r["half_id"]) in LIB_READING:
                    t += " " + LIB_READING[(r["tag"], r["half_id"])]
                if r["cat_H"] == "matters":
                    x = adj_rows(r, A)
                    if x is not None and len(x) and x["adj_pct"].min() >= 50 and r["knn_pres_H_pct"] <= 5:
                        t += (f" Its kNN shortfall disappears after B4's post-hoc covariate adjustment "
                              f"({adj_range(r, A)} percentile), though that adjustment extrapolates beyond the range "
                              f"of the draws; its AMI shortfall does not.")
                sent.append(t)
        txt += " ".join(sent)
        ch = lib[lib["cat_H"] == "matters"]
        if len(ch):
            txt += (f" The {'two halves that change' if len(ch) == 2 else 'halves that change'} "
                    f"({words_list([hl(r) for _, r in ch.iterrows()])}) are, in B4's words, the strongest departures in "
                    f"the whole analysis, consistent across reruns, unlike the unresolved age < 72 y half of "
                    f"excGSE263468; under the rule fixed in advance they count as changes, labelled unresolved only "
                    f"because 50 subsets cannot resolve a tail below 0.025.")
        V["all_lib_paragraph"] = txt
        if NC is not None:
            x = NC[(NC["tag"] == "ALL_custom") & (NC["null"] == "matchlib")]
            cols = [c for c in ("n_avail", "sh_GSE263468") if c in x.columns]
            if len(x) and cols:
                ext = all(pct_of(v) in (0.0, 100.0) for c in cols for v in x[c])
                V["all_libsize"] = ("Library-type matching does not match library size: in every library-level half "
                                    "the nuclei available and GSE263468's share of the sampled nuclei lie at the 0th or "
                                    "100th percentile of the draws, because libraries of one chemistry or region are "
                                    "systematically larger or smaller." if ext else
                                    "Library-type matching does not match library size.")
        V["all_summary"] = (
            f" In ALL, {(don['cat_H'] == 'no detectable effect').sum()} of {len(don)} donor-level halves show no "
            f"detectable change; of the library-level flags, " + words_list(
                [f"{FLAG_WORD[f]} {'changes' if (lib[lib['flag'] == f]['cat_H'] == 'matters').any() else 'shows no detectable change'}"
                 + (" within neurons" if (lib[lib['flag'] == f]['msuf'] == '_neu').all() else "")
                 for f in S.FLAG_ORDER if f in set(lib["flag"])]) +
            " (both changes unresolved at 50 subsets; below)." if (lib["cat_H"] == "matters").sum() == 2 else "")
    # ---- per cluster
    if CR is not None:
        c = CR[(CR["tag"] == "ALL_custom") & (CR["arm"] == "H")].copy()
        c["fate"] = c["fate"].map(s)
        lf = c[c["fate"].str.startswith("lost with the flag")]
        dl = lf[lf["half_id"].isin(don["half_id"])]
        ll = lf[lf["half_id"].isin(lib["half_id"])]

        def item(r):
            n, nm = r["n_in_half"], r.get("null_median_n", np.nan)
            mark = ""
            if has(r, "null_median_n") and n < nm / 3:
                mark = "; a count artefact: the half holds far fewer of its nuclei than its subsets"
            b1 = s(r.get("b1_defined_by"))
            if b1:
                mark += f"; B1: defined by {b1.split(': ', 1)[-1]}"
            return (f"{short_name(r['name'])} in {half_label(r['flag'], r['group'], 'ALL_custom')} (best Jaccard "
                    f"{f_num(r['best_J'], 2)} against a subsets' median of {f_num(r['null_median_J'], 2)}; "
                    f"{f_int(n)} nuclei" + (f" against {f_int(nm)}" if has(r, "null_median_n") else "") + mark + ")")
        txt = "**ALL: which populations.** The screen's chance level was not estimated for ALL. "
        if len(dl):
            few = (dl["n_in_half"] < pd.to_numeric(dl.get("null_median_n"), errors="coerce") / 3).sum() \
                if "null_median_n" in dl.columns else 0
            txt += (f"In the donor-level halves, {len(dl)} pairs are flagged with Harmony, about the excGSE263468 "
                    f"count, though no chance level was estimated here "
                    f"({words_list([short_name(n) for n in dl.drop_duplicates('ref_cluster')['name']])})"
                    + ("" if few else ", none a count artefact") + "; B4 reads them as layer 2–4 IT and other clusters "
                    "that split differently from run to run, so no population was detectably lost with a donor-level "
                    "flag. ")
        if len(ll):
            txt += (f"Against library-type-matched draws, {len(ll)} pairs are flagged with Harmony: "
                    + words_list([item(r) for _, r in ll.iterrows()]) + ".")
            if ((ll["half_id"] == "chemistry=other") & ll["name"].str.contains("Chandelier")).any():
                txt += (" So the populations that depend on a library-level flag are the Chandelier interneurons on "
                        "chemistry (not separated from other interneurons without the 10x v3 libraries: in B4's "
                        "reading, a depth effect on a small, transcriptionally close population)")
                rg = ll[ll["flag"] == "region"]
                fr = rg[rg["b1_defined_by"].map(s).str.contains("region=frontal")]
                nf = rg[(rg["group"] == "frontal") & ~rg["b1_defined_by"].map(s).str.contains("region=")]
                bits = []
                for _, r in fr.iterrows():
                    bits.append(f"the frontal {short_name(r['name']).split(' ', 1)[1]} cluster "
                                f"({short_name(r['name']).split(' ', 1)[0]}, which B1 defines by region = frontal), lost "
                                f"from the '{half_name(r['flag'], r['group'], 'ALL_custom')}' half")
                for _, r in nf.iterrows():
                    hh = H[(H["tag"] == "ALL_custom") & (H["half_id"] == r["half_id"])]
                    holds = len(hh) and hh["cat_H"].iloc[0] == "no detectable effect"
                    bits.append(f"the {short_name(r['name']).split(' ', 1)[1]} cluster "
                                f"({short_name(r['name']).split(' ', 1)[0]}), which B1 found mostly in GSE263468's "
                                f"non-frontal libraries, lost from the frontal half"
                                + (", which holds overall" if holds else ""))
                if bits:
                    txt += "; and on region, " + "; and ".join(bits) + ". Both are region-specific populations"
                txt += "."
        V["all_cluster_paragraph"] = txt


def small_flags(H, V):
    out = []
    te = tested(H[H["tag"] == "EXC_custom"])
    for flag in [f for f in S.FLAG_ORDER if f in set(te["flag"]) and f != "sex"]:
        g = te[te["flag"] == flag]
        st = sorted({x for v in g["studies"] for x in v.split(",") if x})
        if len(st) <= 2:
            ns = [str(int(r["n_units"])) for _, r in g.iterrows()]
            out.append(f"{FLAG_WORD[flag]} in {words_list(st)} only ({' and '.join(ns)} {unit_word(g.iloc[0], 2)})")
    V["small_flags"] = (f"Some flags are recorded in one or two studies only, so their halves are small subsets of "
                        f"those studies: {'; '.join(out)}.") if out else ""


def female_reruns(V, rv, A=None):
    rr = rv.get("reruns") if rv else None
    V["female_knn_clause"] = ""
    if rr is None:
        return
    x = rr[(rr["half"] == "sex=female") & (rr["measure"] == "knn_pres")].set_index("arm")
    if not {"H", "U"} <= set(x.index):
        return

    def rng(a):
        p = [float(x.loc[a, "original_pct"])] + [float(v) for v in str(x.loc[a, "rerun_pcts"]).split()]
        vals = [float(x.loc[a, "original"])] + [float(v) for v in str(x.loc[a, "reruns"]).split()]
        return min(p), max(p), len(p), all(v < float(x.loc[a, "null_median"]) for v in vals)
    lo, hi, n, below = rng("H")
    lou, hiu, _, belowu = rng("U")
    adj = ""
    if A is not None:
        y = A[(A["tag"] == "EXC_custom") & (A["half_id"] == "sex=female") & (A["measure"] == "knn_pres_H")]
        if len(y):
            adj = (f"; adjusting for that and for study shares (and cell-class mix) moves it to the "
                   f"{ordinal(y['adj_pct'].min())} to {ordinal(y['adj_pct'].max())} percentile")
    V["female_knn_clause"] = (
        f" In the custom object the female half keeps neighbourhoods consistently a little worse than its subsets: over "
        f"{n} runs (B4's and the review's reruns with new seeds) its neighbourhood preservation is between the "
        f"{ordinal(lo)} and {ordinal(hi)} percentiles with Harmony and the {ordinal(lou)} and {ordinal(hiu)} without"
        + (", every run below the subsets' median" if below and belowu else "") +
        ", always above the cut-off. Part of it is that a few donors with large libraries dominate the half's nuclei"
        + adj + " (review, finding 7). \"No detectable change\" stands.")


def fable_clause(H, V):
    fx, cx = H[(H["tag"] == "EXC_fable")], H[(H["tag"] == "EXC_custom")]
    V["fable_clause"] = ""
    if not (len(fx) and len(cx)):
        return
    pairs = []
    for _, r in fx.iterrows():
        q = cx[cx["half_id"] == r["half_id"]]
        pairs.append((half_name(r["flag"], r["group"]), r["cat_H"], q["cat_H"].iloc[0] if len(q) else ""))
    same = all(a == b for _, a, b in pairs)
    groups = {}
    for n, a, _ in pairs:
        groups.setdefault(verdict_word(a), []).append(n)
    V["fable_clause"] = (
        "On the fable5.1 team's own object, with that team's own protocol, " +
        words_list([f"the {words_list(ns)} half {'shows no detectable change' if w == 'holds' else w}" if len(ns) == 1 else
                    f"the {words_list(ns)} halves {'show no detectable change' if w == 'holds' else 'change' if w == 'changes' else w}"
                    for w, ns in groups.items()]) +
        (": the same verdicts as on the custom team's object." if same else
         ": not the same verdicts as on the custom team's object."))


def integration_values(H, R, V):
    if R is not None:
        x = R[R["kind"].isin(["half", "match", "size", "cellsub"])]
        for m in ("ami", "knn_pres"):
            a, b = pd.to_numeric(x[f"{m}_U"], errors="coerce"), pd.to_numeric(x[f"{m}_H"], errors="coerce")
            ok = a.notna() & b.notna()
            V[f"share_U_higher_{m}"] = f"{100 * (a[ok] > b[ok]).mean():.0f}%" if ok.any() else "–"
        V["n_runs"] = f_int(len(x))


def cluster_values(CR, RC, V, rv):
    if CR is None:
        return
    for tag in set(CR["tag"]):
        o = OBJ_SHORT[tag]
        c = CR[(CR["tag"] == tag) & (CR["status"] == "testable")].copy()
        c["fate"] = c["fate"].map(s)
        for arm in ("H", "U"):
            x = c[c["arm"] == arm]
            elig = x[~x["fate"].str.startswith("absent") & (pd.to_numeric(x["null_median_J"], errors="coerce") > 0.5)]
            lf = x[x["fate"].str.startswith("lost with the flag")]
            V[f"{o}_n_eligible_{arm}"] = str(len(elig))
            V[f"{o}_n_lost_flag_{arm}"] = str(len(lf))
            V[f"{o}_lost_flag_list_{arm}"] = words_list([
                f"{short_name(r['name'])} in the {half_name(r['flag'], r['group'], tag)} half (best Jaccard "
                f"{f_num(r['best_J'], 2)}, {r['cls']}; matched median {f_num(r['null_median_J'], 2)})"
                for _, r in lf.iterrows()]) if len(lf) else "none"
            by_half = lf.groupby("half_id").size().sort_values(ascending=False)
            V[f"{o}_lost_flag_halves_{arm}"] = words_list([
                f"{n} in {half_label(*hid.split('=', 1), tag)}" for hid, n in by_half.items()])
            ls_ = x[x["fate"].str.startswith("lost with size")]
            V[f"{o}_n_lost_size_{arm}"] = str(len(ls_))
            per = ls_.groupby("ref_cluster").agg(name=("name", "first"), n=("half_id", "nunique")) \
                .sort_values(["n", "name"], ascending=[False, True])
            top = per.head(8)
            V[f"{o}_lost_size_clusters_{arm}"] = (
                "most often " + words_list([f"{short_name(r['name'])} ({r['n']} halves)" for _, r in top.iterrows()])
                + (f", and {len(per) - len(top)} other clusters in fewer halves" if len(per) > len(top) else "")) \
                if len(per) else "none"
            V[f"{o}_n_lost_size_clusters_{arm}"] = str(len(per))
            V[f"{o}_n_absent_donor_{arm}"] = str(int(x["fate"].str.startswith("absent: its defining").sum()))
            V[f"{o}_n_absent_study_{arm}"] = str(int(x["fate"].str.startswith("absent: its study").sum()))
    sc = rv.get("screen") if rv else None
    if sc is not None:
        for arm in ("H", "U"):
            x = sc[sc["arm"] == arm]
            V[f"rv_screen_expected_{arm}"] = f_num(pd.to_numeric(x["loo_fp_rate"]).sum(), 1)
            V[f"rv_screen_flagged_{arm}"] = str(int(x["flagged"].map(lambda v: str(v).lower() == "true").sum()))
            V[f"rv_screen_pairs_{arm}"] = str(len(x))
            f = x[x["flagged"].map(lambda v: str(v).lower() == "true")]
            few = f[pd.to_numeric(f["n_in_half"]) < pd.to_numeric(f["null_n_median"]) / 2]
            V[f"rv_screen_few_{arm}"] = str(len(few))
    if rv and rv.get("cluster_reruns"):
        for (half, clus), vals in rv["cluster_reruns"].items():
            if half == "sex=female" and clus.startswith("H") and clus.endswith("Sst"):
                V["rv_sst_reruns"] = str(len(vals))
                V["rv_sst_rerun_lost"] = str(sum(v <= J_LOST for v in vals))
    am = rv.get("amisens") if rv else None
    if am is not None:
        sst = am[am["name"].map(s) == "Sst"]
        if len(sst):
            V["rv_sst_ami_sd"] = f_num(float(sst["merge_drop_in_null_sd"].iloc[0]), 1)
        V["rv_max_merge_sd"] = f_num(pd.to_numeric(am["merge_drop_in_null_sd"]).max(), 1)
    if RC is not None and "EXC_custom" in set(RC["tag"]):
        rc = RC[(RC["tag"] == "EXC_custom") & (RC["arm"] == "H")]
        if "one_or_two_donor_cluster" in rc.columns:
            dn = rc[rc["one_or_two_donor_cluster"].map(s).str.lower() == "true"]
            V["exc_donor_clusters"] = words_list([short_name(n) for n in dn["name"]]) if len(dn) else "none"
        if "b1_defined_by" in rc.columns:
            st = rc[rc["b1_defined_by"].map(s).str.startswith("study")]
            V["exc_study_clusters"] = words_list([f"{short_name(r['name'])} ({s(r['b1_defined_by']).split('=')[-1]})"
                                                  for _, r in st.iterrows()]) if len(st) else "none"


# ------------------------------------------------------------------------------------------------ text
ALL_EXPECTATION = (
    "the chemistry, region and sort halves split GSE263468's libraries, which hold different cells by design (NeuN+ "
    "libraries hold neurons only, regions differ in neuron subtypes, chemistries in depth), so random draws of libraries "
    "within study and condition would make them change by construction. B4 therefore judges them against draws "
    "stratified by library type, with sort judged within neurons, as fixed in its methods (section 1.8) before any ALL "
    "result was read, and labels the sorted half for what it is: GSE263468's NeuN+ libraries plus all of GSE327289")


def body(V, made: dict) -> str:
    d = V.d

    def v(k):
        return "{{v:s4." + k + "}}"

    out = []
    if d.get("is_interim") == "yes" or d.get("status_notrun"):
        interim_part = d.get("has_interim") == "yes"
        pend = d.get("is_interim") == "yes"
        title = "Interim" if interim_part else ("Partly pending" if pend else "Status")
        out += ["::: {.callout}",
                f"**{title}.** This section is built from B4's report ({v('b4_date')}) and the tables behind it. "
                f"**Final:** {v('status_final')}."
                + (f" **Interim:** {v('status_interim')}." if interim_part else "")
                + (f" **Pending:** {v('status_pending')}." if pend else "")
                + (f" **Not run:** {v('status_notrun')}." if d.get("status_notrun") else "")
                + (" A verdict marked interim rests on fewer random subsets than planned and can still move."
                   if interim_part else ""), ":::", ""]
    if "rv_verdict" in d:
        out += ["::: {.caveat}",
                f"**Independent review of B4 ({v('rv_date')}): {v('rv_verdict')}.** The design, the code and every "
                f"verdict of no detectable change stand."
                + (" Carried into this section until B4's corrected tables arrive (§ where it overrides B4): the one "
                   "interim \"changes\" (age < 72 y) is not a result; \"no detectable change\" covers the overall "
                   "partition and neighbourhoods, not single populations; the random subsets match donors, not "
                   "nuclei; the version with Harmony stays the primary; the per-cluster screen is at chance with "
                   "Harmony but not without integration; and in ALL the library-level flags would change by "
                   "construction." if d.get("any_override") == "yes" else
                   " B4 has applied it in its version 2, and this section follows B4's revised verdicts: the interim "
                   "\"changes\" for age < 72 y is not a result; \"no detectable change\" covers the overall partition "
                   "and neighbourhoods, not single populations; each p carries a Clopper–Pearson interval, and a half "
                   "whose interval straddles the cut-off is unresolved; the random subsets match donors, not nuclei "
                   "(the nuclei-matched subsets the review recommends have not been run); the version with Harmony "
                   "is the only primary; the per-cluster screen is at chance with Harmony but not without "
                   "integration; and in ALL the library-level flags are judged against draws stratified by library "
                   "type.") +
                " The review and its checks: `analyses/review/B4_clustering_review.md` and `B4_checks/`.", ":::", ""]
    out += [f"The most basic finding of the pooled data is its cell populations: the clusters that an embedding and "
            f"clustering find. B4 asked whether they come back when the data are cut by a flag. It ran one fixed "
            f"protocol, the team's own (variable genes, normalisation, PCA, Harmony, a nearest-neighbour graph, Leiden "
            f"at the team's resolution; fixed before any result), on every nucleus of an object, which gives the "
            f"*reference* clusters; then on each half of each flag; and compared each half with the reference "
            f"restricted to the same nuclei. A smaller dataset clusters differently whatever the flag, so each half is "
            f"judged against random subsets with the same number of donors (libraries, for chemistry, region and sort) "
            f"from each study and condition, {v('r_design')}, every run on at most {v('n_target_max')} nuclei. A flag "
            f"changes the structure only if its half does worse than these subsets: p ≤ 0.025 for the agreement of "
            f"the whole partition (adjusted mutual information, AMI) or for the share of each nucleus's neighbours "
            f"that it keeps (kNN preservation). Otherwise there is no detectable change in the overall partition or "
            f"neighbourhoods. The version with Harmony, the team's own, is the primary, fixed in advance; the same "
            f"protocol without integration is shown beside it. Objects: {v('objects_desc')}.", ""]
    if "exc_n_tested" in d:
        ans = (f"**The answer so far.** In the custom team's excGSE263468 object, {v('exc_n_hold_H')} of "
               f"{v('exc_n_tested')} testable halves ({v('exc_tested_flags')}) show no detectable change in the "
               f"overall partition or neighbourhoods{v('exc_override_note')}, and the structure changes "
               f"{v('exc_changes_clause_H')}. By chance alone about {v('exc_expected_chance')} \"changes\" are "
               f"expected across the {v('exc_n_tested')} halves (each is tested at a size of at most "
               f"{v('exc_size_per_half')} over its two measures; the chance of at least one is "
               f"{v('exc_p_any_chance')}).")
        if d.get("n_unresolved_H", "0") != "0":
            ans += (f" {v('n_unresolved_H')} of them are unresolved with Harmony ({v('unresolved_H')}): the "
                    f"Clopper–Pearson interval for the tail probability straddles 0.025, so 100 subsets cannot place "
                    f"them on either side of the cut-off.")
        if d.get("exc_ns_flags_cap"):
            ans += (f" {v('exc_ns_flags_cap')} take whole studies in this pool, so they cannot be separated from "
                    f"study, nor can leaving out a study; their verdict is fixed by design"
                    + (" and their measures are still running." if d.get("exc_ns_pending") == "yes" else "."))
        if d.get("fable_clause"):
            ans += " " + v("fable_clause")
        if d.get("all_summary"):
            ans += v("all_summary")
        out += [ans, ""]
    if "all_donor_paragraph" not in d:
        out += [f"**ALL: pending** (B4 runs it with {R_TARGET['ALL_custom']} matched random subsets per half, decided "
                f"before any ALL subset ran; expected {SCHEDULE['ALL']}). In ALL {ALL_EXPECTATION}.", ""]
    out += ["{{insert:tab:clustering-headline}}", ""]
    for k in ("sex_paragraph",):
        if d.get(k):
            out += [v(k) + v("female_knn_clause") + v("sex_unresolved"), ""]
    if d.get("changes_paragraphs"):
        out += [v("changes_paragraphs"), ""]
    if "rv_sst_ami_sd" in d:
        out += [f"**What \"no detectable change\" covers.** AMI's spread among a half's random subsets is mostly the "
                f"seed noise of a single run, and AMI cannot see one population merging into another: in the female "
                f"half, merging the Sst interneurons into a neighbouring cluster moves AMI by "
                f"{v('rv_sst_ami_sd')} of the subsets' standard deviations, and no single merge moves it by more than "
                f"{v('rv_max_merge_sd')} (independent review, finding 2). kNN preservation varies little from seed to "
                f"seed and is the more informative of the two measures. A verdict of no detectable change therefore "
                f"means no detectable change in the overall partition or neighbourhoods; whether any single "
                f"population is lost rests on the per-cluster screen below.", ""]
    rest = ("**What the random subsets match.** They hold the number of donors per study and condition, not the "
            "number of nuclei each donor brings, nor the cell-type mix that follows, and halves often sit at the "
            "extremes of their subsets on these (independent review, finding 3). A verdict at the margin can turn on "
            "them.")
    rest += " " + " ".join(v(k) for k in ("borderline_paragraph", "adjusted_low", "small_flags") if d.get(k))
    if "exc_ami_range_H" in d:
        rest += (f" Size moves the measures far more than any flag does: AMI ranges over {v('exc_ami_range_H')} "
                 f"across the halves, because they differ in which studies and how many donors they hold, while the "
                 f"random subsets of one half spread by about ±{v('exc_ami_null_halfwidth_H')} (half the range from "
                 f"their 5th to 95th percentile, median over halves). That is why every half is read against its own "
                 f"subsets.")
    out += [rest.strip(), "", "{{insert:fig:clustering-calibration}}", ""]
    if d.get("gene_paragraph"):
        out += [v("gene_paragraph"), ""]
    for k in ("all_donor_paragraph", "all_lib_paragraph"):
        if d.get(k):
            out += [v(k) + (" " + v("all_libsize") if k == "all_lib_paragraph" and d.get("all_libsize") else ""), ""]
    integ = "**With and without integration.**"
    if "share_U_higher_ami" in d:
        integ += (f" Without integration, kNN preservation is higher than with Harmony in "
                  f"{v('share_U_higher_knn_pres')} of the {v('n_runs')} runs and AMI in {v('share_U_higher_ami')}.")
    if "exc_arm_disagree" in d:
        integ += f" In excGSE263468 the two versions disagree on {v('exc_arm_disagree')}."
    if "all_arm_disagree" in d and "all_donor_paragraph" in d:
        integ += f" In ALL they disagree on {v('all_arm_disagree')}."
    integ += (" In GSE327289 the AD and control donors share one sequencing batch and the tauopathy donors are in the "
              "other, with some controls' libraries in both. Harmony on batch removes the difference between the "
              "batches, mostly tauopathy against AD and control, but not differences within one condition. The random "
              "subsets are matched on condition, so every flag contrast inside GSE327289 is a contrast within a "
              "condition, which the version with Harmony can see. It therefore stays the primary for every half, as "
              "fixed in advance; B4's interim advice to read the version without integration for the age and APOE4 "
              "halves rested on misread batch facts (independent review, finding 5).")
    out += [integ, ""]
    if "exc_n_eligible_H" in d:
        txt = (f"**Which populations.** For each reference cluster in each half, B4 compared the cluster's best match "
               f"in the half with its best match in the matched random subsets. With Harmony, "
               f"{v('exc_n_lost_flag_H')} of {v('exc_n_eligible_H')} eligible pairs of a cluster and a half are flagged "
               f"as lost with the flag ({v('exc_lost_flag_list_H')}).")
        if "rv_screen_expected_H" in d:
            txt += (f" Applying the same rule to each random subset against the others, the independent review "
                    f"finds about {v('rv_screen_expected_H')} such flags expected by chance in each version, so with "
                    f"Harmony no population was detectably lost. Without integration {v('exc_n_lost_flag_U')} pairs "
                    f"are flagged, against about {v('rv_screen_expected_U')} expected: more than chance, concentrated "
                    f"in a few halves ({v('exc_lost_flag_halves_U')}), and in {v('rv_screen_few_U')} of them the half "
                    f"holds fewer than half as many of the cluster's nuclei as its subsets do, so the comparison is "
                    f"between unlike counts.")
        if "rv_sst_reruns" in d:
            txt += (f" The Sst merge in the female half, flagged in both versions, recurs in {v('rv_sst_rerun_lost')} "
                    f"of {v('rv_sst_reruns')} reruns with new seeds: a seed event, not a lost population.")
        if "fable_n_eligible_H" in d:
            txt += (f" In the fable5.1 object, {v('fable_n_lost_flag_H')} of {v('fable_n_eligible_H')} pairs are "
                    f"flagged with Harmony and {v('fable_n_lost_flag_U')} of {v('fable_n_eligible_U')} without.")
        txt += (f" Another {v('exc_n_lost_size_H')} pairs, over {v('exc_n_lost_size_clusters_H')} clusters, are lost "
                f"with size, not with the flag: the same clusters dissolve in subsets of the same size "
                f"({v('exc_lost_size_clusters_H')}). These are fragile partitions of the full data at the team's "
                f"resolution, such as an oligodendrocyte continuum split several ways, not populations a flag "
                f"removes.")
        if "exc_donor_clusters" in d:
            txt += (f" Clusters made by one or two donors ({v('exc_donor_clusters')}) or by one study "
                    f"({v('exc_study_clusters')}), which B1 also lists, are absent from every half that lacks their "
                    f"donor or study ({v('exc_n_absent_donor_H')} and {v('exc_n_absent_study_H')} pairs with "
                    f"Harmony): composition, not structure, and kept apart from the flags.")
        out += [txt, ""]
    if made.get("recovery"):
        out += ["{{insert:fig:clustering-recovery}}", ""]
    if d.get("all_cluster_paragraph"):
        out += [v("all_cluster_paragraph"), ""]
    if made.get("ceiling"):
        txt = "**The ceiling.** The clustering is not exactly reproducible even on the same data."
        if "exc_seed_ami_mr_H" in d:
            txt += (f" Rerun on every nucleus of the excGSE263468 object with {v('exc_seed_n_H')} other seeds, the "
                    f"reference agrees with itself at a median AMI of {v('exc_seed_ami_mr_H')} with Harmony"
                    + (f", and {v('exc_seed_dissolved')} of its {v('exc_n_ref_clusters_H')} clusters dissolve between "
                       f"seeds" if "exc_seed_dissolved" in d else "")
                    + (f" (those that do in at least one seed: {v('exc_seed_unstable')})" if "exc_seed_unstable" in d
                       else "") + ".")
        if "exc_seed_ami_mr_U" in d:
            txt += (f" Without integration the embedding is the same for every seed and only the neighbour search and "
                    f"Leiden vary: median AMI {v('exc_seed_ami_mr_U')}.")
        if "exc_cellsub_ami_mr_H" in d:
            txt += (f" On {v('n_target_max')} random nuclei from all donors the median AMI is "
                    f"{v('exc_cellsub_ami_mr_H')} over {v('exc_cellsub_n_H')} seeds. That baseline keeps every donor, "
                    f"so it is a reference for size, not the comparison for a half.")
        if "all_cellsub_dissolved" in d:
            txt += (f" For ALL the extra full-data seeds were not run, so its ceiling is the cell-subsample baseline "
                    f"only: a median AMI of {v('all_cellsub_ami_mr_H')} over {v('all_cellsub_n_H')} seeds, with "
                    f"{v('all_cellsub_dissolved')} of its {v('all_n_ref_clusters_H')} reference clusters dissolving at "
                    f"{v('n_target_max')} nuclei even with every donor present.")
        out += [txt, "", "{{insert:tab:clustering-ceiling}}", ""]
    else:
        txt = (f"**The ceiling: pending.** {num('tab', 'clustering-ceiling')}, the seed-to-seed variation of the "
               f"full-data clustering, awaits B4's reruns with other seeds (expected {SCHEDULE['ceiling']}).")
        if "fable_cellsub_ami_mr_H" in d:
            txt += (f" One part is in: on the fable5.1 object, {v('n_target_max')} random nuclei from all donors "
                    f"recover the full-data partition at a median AMI of {v('fable_cellsub_ami_mr_H')} with Harmony "
                    f"over {v('fable_cellsub_n_H')} seeds. That baseline keeps every donor, so it is a reference for "
                    f"size, not the comparison for a half, which is judged against its matched subsets.")
        if "exc_ref_vs_team_H" in d:
            txt += (f" B4's reference reproduces the teams' own clusterings: AMI {v('exc_ref_vs_team_H')} with the "
                    f"custom team's" + (f" and {v('fable_ref_vs_team_H')} with fable5.1's"
                                        if "fable_ref_vs_team_H" in d else "") + " (with Harmony).")
        out += [txt, ""]
    if made.get("umap"):
        out += ["{{insert:fig:clustering-umap}}", ""]
    else:
        out += [f"{num('fig', 'clustering-umap')}, the UMAPs (a picture only), awaits B4's UMAP coordinates.", ""]
    cav = ["**Caveats specific to this analysis.**", "",
           "- The labels that name the clusters are the teams' own, not made blind; they play no part in any measure. "
           "Every object is after its team's quality control.",
           "- Each half is run once. AMI's spread among the random subsets is mostly seed noise, so a verdict at the "
           "margin can flip with the seed or with the number of subsets that have run; the independent review "
           "recommends several runs per half.",
           "- No detectable change in the overall partition or neighbourhoods does not show that every single "
           "population is preserved: AMI cannot see one population merging, and the per-cluster screen is a screen.",
           "- The random subsets match donors per study and condition, not nuclei per donor or the cell-type mix; "
           "the nuclei-matched subsets the independent review recommends have not been run, and the adjusted "
           "percentiles in the headline table are post hoc and rough.",
           "- Chemistry, region and sort take whole studies in excGSE263468 and cannot be separated from study "
           "there. In ALL they divide only GSE263468's libraries and are judged against library-type-matched draws; "
           "that matching does not match library size.",
           ("- ALL: 50 subsets per half, so a tail probability below 0.025 can never be shown (the two library-level "
            "changes are unresolved for that reason); no extra full-data seeds; the per-cluster screen's chance level "
            "not estimated." if "all_donor_paragraph" in d else None),
           (f"- Where a flag divides some studies and takes others whole, the test speaks for the divided studies only "
            f"(the whole ones are identical in the half and in every random subset): {v('exc_partial_split')}."
            if "exc_partial_split" in d else None),
           f"- Every run uses at most {v('n_target_max')} nuclei, a compute limit fixed before any run, so a "
           f"population needs at least {MIN_CELLS} nuclei in a run (about {v('min_share_run')} of it) to be assessed. "
           f"A half under the cap runs on all its nuclei, and its subsets on as many as they have.",
           "- Neighbourhood preservation is low in absolute terms: a subset's own variable genes, PCA and Harmony "
           "differ from the full data's, so neighbour sets overlap only partly even when clusters agree. It is "
           "informative only against the random subsets.",
           f"- {v('hvg_fallback_clause')}",
           "- The UMAPs are pictures; every conclusion here rests on the measures."]
    if d.get("has_interim") == "yes":
        cav.insert(2, "- Interim: the verdicts rest on fewer random subsets than planned (see the box at the top of "
                      "this section).")
    out += [c for c in cav if c is not None]
    return "\n".join(out) + "\n"


# ------------------------------------------------------------------------------------------------ summary verdicts
def write_verdicts(H, CR):
    rows = []
    for pool, tag in PRIMARY.items():
        h = H[H["tag"] == tag]
        if not len(h):
            for flag in S.FLAG_ORDER:
                det = f"running (expected {SCHEDULE['ALL']})"
                if pool == "ALL" and flag in ("chemistry", "region", "sort"):
                    det += "; expected to change by construction (library type not matched; review)"
                rows.append({"analysis": KEY, "pool": pool, "flag": flag, "flag_detail": flag,
                             "category": "awaiting result", "detail": det, "partial": 0})
            continue
        for flag in [f for f in S.FLAG_ORDER if f in set(h["flag"])]:
            g = h[h["flag"] == flag]
            cats = set(g["cat_H"])
            te = tested(g)
            if g["lib_pending"].any():
                cat = "awaiting result"
            elif "matters" in cats:
                cat = "matters"
            elif "no detectable effect" in cats:
                cat = "no detectable effect"
            elif (g["status"] != "testable").all():
                cat = "not separable"
            elif "not assessable" in cats:
                cat = "not assessable"
            else:
                cat = "awaiting result"
            if g["lib_pending"].any():
                det = "expected to change by construction (library type not matched); pending stratified draws (review)"
            elif cat == "matters":
                ch = g[g["cat_H"] == "matters"]
                det = (FLAG_READINGS[(pool, flag)] + "; " if (pool, flag) in FLAG_READINGS else "") + \
                    "structure changes by the rule in the " + ", ".join(
                        f"'{half_name(r['flag'], r['group'], tag)}'" for _, r in ch.iterrows()) + " half"
                if ch["libmatched"].all():
                    det += " against library-type-matched subsets"
                if (ch["cat_U"] == "matters").all():
                    det += ", with and without integration"
                if (ch["cp_H"] == "unresolved").all():
                    det += f"; unresolved at {int(ch['n_null'].min())} subsets"
            elif cat == "no detectable effect":
                det = f"no detectable change in the overall partition or neighbourhoods in {len(te)} of {len(g)} halves"
                if (te["msuf"] == "_neu").all() and len(te):
                    det = f"no detectable change within neurons in {len(te)} of {len(g)} halves (library-type-matched)"
            elif cat == "not separable":
                det = "each study left out" if flag == "study" else "takes whole studies"
            elif cat == "not assessable":
                det = "too few units or nuclei in a half"
            else:
                det = "not run"
            if len(te) and te["interim"].any():
                det += f" (interim: {int_range(te['n_null'])} of {R_TARGET[tag]} subsets)"
            ov = g[g["rv_override"]]
            if len(ov):
                det += "; review: the interim 'changes' for " + ", ".join(half_name(r["flag"], r["group"], tag)
                                                                         for _, r in ov.iterrows()) + \
                    " flipped with the number of subsets (small AMI shortfall, cause unknown)"
            ones = sorted({x for _, r in te.iterrows() for x in r["studies_split"].split(",") if x})
            un = te[(te["cp_H"] == "unresolved") & (te["cat_H"] != "matters")]
            if len(un):
                det += "; unresolved with Harmony: " + ", ".join(half_name(r["flag"], r["group"], tag)
                                                                 for _, r in un.iterrows())
            if len(te) and len(ones) == 1:
                det += f"; within {ones[0]} only"
            partial = 0
            if CR is not None:
                lf = CR[(CR["tag"] == tag) & (CR["arm"] == "H") & (CR["flag"] == flag) &
                        (CR["fate"].map(s).str.startswith("lost with the flag"))]
                partial = len(lf)
                if partial:
                    det += (f"; {partial} cluster(s) flagged by the per-cluster screen ("
                            + ("chance level not estimated in this pool" if tag == "ALL_custom" else
                               "chance level with Harmony") + ")")
            u = g[(g["cat_U"] == "matters") & (g["cat_H"] != "matters")]
            if len(u):
                det += "; changes without integration by the rule in " + ", ".join(
                    half_name(r["flag"], r["group"], tag) + (" (unresolved, not a result)" if r["cp_U"] == "unresolved"
                                                             else "") for _, r in u.iterrows())
            if pool == "excGSE263468" and flag == "sex":
                fb = H[(H["tag"] == "EXC_fable") & (H["flag"] == "sex")]
                if len(fb):
                    fc = set(fb["cat_H"])
                    det += "; fable5.1 check: " + ("changes" if "matters" in fc else "no detectable change" if
                                                   "no detectable effect" in fc else "not run")
            rows.append({"analysis": KEY, "pool": pool, "flag": flag, "flag_detail": flag, "category": cat,
                         "detail": det, "partial": partial})
    out = build_root() / "verdicts"
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(out / f"{KEY}.tsv", sep="\t", index=False)


# ------------------------------------------------------------------------------------------------ UMAP inputs
def fetch_umaps(n_per_panel: int = 30000):
    """Copy B4's UMAP coordinates and reference info from NEMO (read only) and keep a random subsample per panel in
    analyses/report/inputs/b4_layouts/. Run by hand when B4's half runs exist; the build never connects to NEMO."""
    if test_mode():
        sys.exit("--fetch-umaps does not run in test mode")
    work = f"{NEMO_ANALYSES}/{FOLDER}/work"
    LAYOUTS.mkdir(parents=True, exist_ok=True)
    for tag in OBJECTS:
        tmp = Path(tempfile.mkdtemp(prefix=f"b4umap_{tag}_", dir=TMP if TMP.exists() else None))
        umap = tag != "EXC_fable"
        files = "reference/seed0/info.json" + (" reference/seed0/umap_H.npy reference/seed0/clusters_H.npy "
                                               "design/halves.tsv $(ls results/half__*__r000_umap.npz 2>/dev/null)"
                                               if umap else "")
        cmd = f"cd {work}/{tag} && ls {files} 2>/dev/null | tar cf - -T -"
        with open(tmp / "x.tar", "wb") as fh:
            r = subprocess.run(["ssh", "-o", "ConnectTimeout=20", "nemo", cmd], stdout=fh)
        if r.returncode != 0 or (tmp / "x.tar").stat().st_size == 0:
            print(f"{tag}: nothing fetched")
            continue
        subprocess.run(["tar", "xf", "x.tar"], cwd=tmp, check=True)
        if (tmp / "reference/seed0/info.json").exists():
            (LAYOUTS / f"{tag}_reference_info.json").write_text((tmp / "reference/seed0/info.json").read_text())
        if not umap or not (tmp / "reference/seed0/umap_H.npy").exists():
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
    ap.add_argument("--assume-included", action="store_true",
                    help="build as if B4 were marked included in analyses.json (to check a build before that)")
    a = ap.parse_args()
    if a.fetch_umaps:
        fetch_umaps()
        return
    clear_outputs()
    V = Values("s4")
    if not ready(a.assume_included):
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
    final, interim, pending = status_parts(H, C)
    is_interim = bool(interim or pending)
    made = {}
    rv = tabs["review"]
    A, ap = tabs["adjusted_percentiles"]
    RCOV, _ = tabs["run_covariates"]
    table_headline(H, hp, is_interim, rv, A, ap)
    if H["has_values"].any():
        fig_calibration(H, R, C, hp + rp + cp, is_interim)
    if CR is not None:
        made["recovery"] = fig_recovery(CR, RC, H, crp + rcp + hp, is_interim)
    if C is not None and (C["kind"] == SEEDS).any():
        table_ceiling(C, RC, ref, cp + cpcp + refp + rcp, V)
        made["ceiling"] = True
    made["umap"] = fig_umap(H, hp)
    ceiling_values(C, ref, RC, V)
    info = LAYOUTS / "EXC_custom_reference_info.json"
    ref_genes = json.loads(info.read_text()).get("n_candidate_genes") if info.exists() else None
    V["any_override"] = "yes" if H["rv_override"].any() else "no"
    values(H, R, CR, RC, C, V, final, interim, pending, rv, A, RCOV, CPC, ref_genes)
    NC, _ = tabs["null_covariates"]
    all_values(H, R, CR, A, NC, V)
    V["status_notrun"] = "; ".join(not_run(H, C))
    V["umap_source"] = made["umap"] or "none"
    write_verdicts(H, CR)
    frag("s4_body", body(V, made))
    V.write()


if __name__ == "__main__":
    main()
