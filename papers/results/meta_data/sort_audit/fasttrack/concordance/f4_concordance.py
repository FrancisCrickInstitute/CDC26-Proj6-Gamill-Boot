#!/usr/bin/env python3
"""F4 concordance: how far two labellings of the same cells agree, per broad class and overall.

Input: F1's harvested per-cell table (one row per deposited cell, every source's labels and broad
class) and, optionally, F2's MapMyCells labels for GSE263468. Output: per-cell calls, cell
accounting, transition tables, per-class Jaccard with donor-level intervals, summary measures
(agreement, pooled and mean Jaccard, kappa, ARI, AMI) with delete-one-donor jackknife intervals,
and paired contrasts of each labelling's agreement with the authors.

Every statistic is computed from a donor x state(A) x state(B) count table. The rules are fixed in
ANALYSIS_PLAN.md beside this file. The interval code is the celltype-concordance skill's statistics
module, copied unchanged (celltype_concordance_stats.py).

    python f4_concordance.py --cells cells.tsv.gz [--f2-labels labels.tsv.gz] --out DIR [--workers N]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import platform
import sys
import time
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import celltype_concordance_stats as st  # noqa: E402  (the skill's module, copied unchanged)

CLASSES = ["excitatory_neuron", "inhibitory_neuron", "astrocyte", "oligodendrocyte", "oligodendrocyte_precursor",
           "microglia", "other_myeloid", "lymphoid", "endothelial", "mural", "fibroblast", "ependymal"]
NC = len(CLASSES)
OUTSIDE, NO_LABEL, ABSENT = NC, NC + 1, NC + 2
STATES = CLASSES + ["outside_vocabulary", "no_label", "absent"]
NS = len(STATES)
STATE_INDEX = {s: i for i, s in enumerate(STATES)}

# name, broad-class column, raw-label column, presence rule
SOURCES = [
    ("authors", "author_class", "author_label", "author_in_object"),
    ("azimuth", "az_class", "az_final", "azimuth"),
    ("custom_curated", "cus_class", "cus_cell_type", "cus_in_final"),
    ("custom_mmc", "cus_mmc_broad", "cus_mmc_subclass", "cus_in_final"),
    ("fable", "fab_class", "fab_type", "fab_in_final"),
    ("clawbio", "cla_class", "cla_major", "cla_in_final"),
    ("f2_mmc", "mmc_broad", "mmc_subclass", "f2"),
]
SOURCE_ORDER = [s[0] for s in SOURCES]
META = ["cell_key", "study", "library", "donor", "fraction", "chemistry_family", "chemistry", "region_group"]
NAN = float("nan")


# --------------------------------------------------------------------------- loading


def read_table(path: str | Path, usecols=None) -> pd.DataFrame:
    return pd.read_csv(path, sep="\t", dtype=str, keep_default_na=False, na_filter=False, usecols=usecols)


def is_true(col: pd.Series) -> np.ndarray:
    return col.str.strip().str.lower().isin(("true", "1", "yes")).to_numpy()


def source_states(df: pd.DataFrame, name: str, class_col: str, rule: str | None,
                  checks: list[dict]) -> np.ndarray | None:
    """One state code per cell for one source, or None when the source is not in the table."""
    if class_col not in df.columns:
        checks.append({"check": "source_missing", "source": name, "value": class_col, "n_cells": 0,
                       "action": "source skipped: column not in the input"})
        return None
    values = df[class_col].str.strip()
    codes = values.map(STATE_INDEX).astype("float")
    codes[values == ""] = NO_LABEL
    # A value that is neither a class nor a known state is counted outside the vocabulary, and listed.
    bad = codes.isna() | values.isin(("no_label", "absent"))
    if bad.any():
        for v, n in values[bad].value_counts().items():
            checks.append({"check": "unexpected_class_value", "source": name, "value": v, "n_cells": int(n),
                           "action": "counted as outside_vocabulary"})
        codes[bad] = OUTSIDE
    codes = codes.to_numpy().astype(np.int8)
    if rule == "azimuth":
        present = ((df["az_final"].str.strip() != "") if "az_final" in df.columns else values != "")
        present = present.to_numpy() | (values != "").to_numpy()
        if "az_unplaced" in df.columns:
            unplaced = is_true(df["az_unplaced"]) & present
            moved = int((unplaced & (codes < NC)).sum())
            checks.append({"check": "azimuth_unplaced", "source": name, "value": "az_unplaced=true",
                           "n_cells": int(unplaced.sum()),
                           "action": f"set to outside_vocabulary ({moved} of them carried a class)"})
            codes[unplaced] = OUTSIDE
    elif rule == "f2":
        present = df["_in_f2"].to_numpy()
    elif rule == "author_in_object":
        # F1's column: 'false' only where the deposit holds cells the authors' own object does not
        # (GSE284141, before the authors' QC). Without the column every cell counts as in the object.
        if rule in df.columns:
            present = df[rule].str.strip().str.lower() != "false"
            present = present.to_numpy()
        else:
            present = np.ones(len(df), bool)
    elif rule is not None:
        if rule not in df.columns:
            checks.append({"check": "presence_column_missing", "source": name, "value": rule, "n_cells": 0,
                           "action": "source skipped"})
            return None
        present = is_true(df[rule])
        labelled_absent = int(((~present) & (values != "").to_numpy()).sum())
        if labelled_absent:
            checks.append({"check": "label_on_cell_not_in_object", "source": name, "value": rule,
                           "n_cells": labelled_absent, "action": "treated as absent (presence column wins)"})
    else:
        present = np.ones(len(df), bool)
    codes[~present] = ABSENT
    if not (codes < NC).any():
        checks.append({"check": "source_without_labels", "source": name, "value": class_col, "n_cells": 0,
                       "action": "source skipped: no cell carries one of the twelve classes"})
        return None
    return codes


def load(cells_path: str, f2_path: str | None, studies: list[str] | None = None):
    checks: list[dict] = []
    header = pd.read_csv(cells_path, sep="\t", nrows=0).columns
    wanted = set(META)
    for _, ccol, rcol, rule in SOURCES:
        wanted |= {ccol, rcol}
        if rule not in (None, "azimuth", "f2"):
            wanted.add(rule)
    wanted.add("author_cluster")
    wanted |= {"az_unplaced", "az_final", "author_label_major"}
    use = [c for c in header if c in wanted]
    for c in META:
        if c not in header:
            raise SystemExit(f"input lacks required column {c}")
    df = read_table(cells_path, usecols=use)
    checks.append({"check": "rows_read", "source": "cells", "value": cells_path, "n_cells": len(df), "action": ""})
    if studies:
        df = df[df["study"].isin(studies)].reset_index(drop=True)
    dup = int(df["cell_key"].duplicated().sum())
    if dup:
        raise SystemExit(f"{dup} duplicated cell_key values in the input")
    empty_donor = df["donor"].str.strip() == ""
    if empty_donor.any():
        for s, n in df.loc[empty_donor, "study"].value_counts().items():
            checks.append({"check": "empty_donor", "source": "cells", "value": s, "n_cells": int(n),
                           "action": "donor set to 'library:<library>'"})
        df.loc[empty_donor, "donor"] = "library:" + df.loc[empty_donor, "library"]
    df["_in_f2"] = False
    if f2_path and Path(f2_path).exists():
        f2 = read_table(f2_path)
        dup2 = int(f2["cell_key"].duplicated().sum())
        if dup2:
            raise SystemExit(f"{dup2} duplicated cell_key values in F2's labels")
        f2 = f2.set_index("cell_key")
        hit = df["cell_key"].isin(f2.index)
        checks.append({"check": "f2_join", "source": "f2_mmc", "value": f2_path, "n_cells": int(hit.sum()),
                       "action": f"{len(f2) - int(hit.sum())} F2 cells not in the harvested table"})
        for col in ("mmc_broad", "mmc_subclass"):
            if col in f2.columns:
                df[col] = df["cell_key"].map(f2[col]).fillna("")
        df["_in_f2"] = hit.to_numpy()
    else:
        checks.append({"check": "f2_missing", "source": "f2_mmc", "value": str(f2_path), "n_cells": 0,
                       "action": "F2 labels not available: source skipped"})
    states = {}
    for name, ccol, _, rule in SOURCES:
        if name == "f2_mmc" and not df["_in_f2"].any():
            continue
        codes = source_states(df, name, ccol, rule, checks)
        if codes is not None:
            states[name] = codes
    return df, states, checks


# --------------------------------------------------------------------------- count tables


def pair_table(donor_idx: np.ndarray, n_donors: int, a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Donor x state(A) x state(B) counts."""
    code = donor_idx.astype(np.int64) * NS * NS + a.astype(np.int64) * NS + b.astype(np.int64)
    return np.bincount(code, minlength=n_donors * NS * NS).reshape(n_donors, NS, NS).astype(float)


def triple_table(donor_idx, n_donors, a, x, y) -> np.ndarray:
    code = ((donor_idx.astype(np.int64) * NS + a) * NS + x) * NS + y
    return np.bincount(code, minlength=n_donors * NS ** 3).reshape(n_donors, NS, NS, NS).astype(float)


def expressible(codes: np.ndarray) -> set[int]:
    return {int(c) for c in np.unique(codes) if c < NC}


def all_cells_partition(t: np.ndarray, shared: list[int]) -> np.ndarray:
    """(D, s+2, s+2) table: classes in S, then a 'none' row for A and a 'none' column for B.

    A state outside S on one side goes to that side's 'none'. The two 'none' labels have different
    indices, so a cell neither side placed in S never counts as agreement.
    """
    s = len(shared)
    d = t.shape[0]
    out = np.zeros((d, s + 2, s + 2))
    pos = {c: i for i, c in enumerate(shared)}
    for a in range(NS):
        ra = pos.get(a, s)
        for b in range(NS):
            out[:, ra, pos.get(b, s + 1)] += t[:, a, b]
    return out


# --------------------------------------------------------------------------- metrics


def _class_sets(part: np.ndarray, s: int):
    """Intersections, unions and the two sides' counts for the first s labels of a square table."""
    inter = np.array([part[k, k] for k in range(s)])
    rows, cols = part.sum(axis=1)[:s], part.sum(axis=0)[:s]
    return inter, rows + cols - inter, rows, cols


def agreement_kappa(part: np.ndarray) -> dict:
    """Overall agreement and Cohen's kappa from a square table (as partition_metrics computes them)."""
    n = float(part.sum())
    if n <= 0:
        return {"agreement": NAN, "kappa": NAN}
    agreement = float(np.trace(part)) / n
    chance = float(part.sum(axis=1) @ part.sum(axis=0)) / n ** 2
    return {"agreement": agreement, "kappa": NAN if 1 - chance < 1e-12 else (agreement - chance) / (1 - chance)}


def metrics(part: np.ndarray, s: int, keep: np.ndarray, label_free: bool) -> dict:
    """Summary measures from one total table; the first s labels are the shared classes.

    ARI and AMI (label_free) come from the skill's partition_metrics; they are only computed where
    they are reported, because AMI's expected mutual information is the costly step.
    """
    if label_free:
        out = st.partition_metrics(part)
    else:
        out = {**agreement_kappa(part), "ari": NAN, "ami": NAN}
    inter, union, na, nb = _class_sets(part, s)
    out["pooled_jaccard"] = float(inter.sum() / union.sum()) if union.sum() > 0 else NAN
    ok = keep & (union > 0)
    if ok.any():
        j = inter[ok] / union[ok]
        w = (na[ok] + nb[ok]) / 2
        out["macro_jaccard"] = float(j.mean())
        out["weighted_jaccard"] = float(j @ w / w.sum()) if w.sum() > 0 else NAN
    else:
        out["macro_jaccard"] = out["weighted_jaccard"] = NAN
    return out


SUMMARY = ("agreement", "pooled_jaccard", "macro_jaccard", "weighted_jaccard", "kappa", "ari", "ami")


def jackknife(theta: float, leave_out: np.ndarray, df: float | None, lower: float) -> dict:
    est, lo, hi = st._pseudo_value_interval(theta, leave_out, st.ALPHA, lower, 1.0, df)
    _, lo1, hi1 = st._pseudo_value_interval(theta, leave_out, st.ALPHA, lower, 1.0, None)
    finite = leave_out[~np.isnan(leave_out)]
    return {"jk_estimate": est, "jk_lo": lo, "jk_hi": hi, "jk_dm1_lo": lo1, "jk_dm1_hi": hi1,
            "loo_min": float(finite.min()) if finite.size else NAN,
            "loo_max": float(finite.max()) if finite.size else NAN}


def summarise(parts: np.ndarray, s: int, keep: np.ndarray, label_free: bool) -> list[dict]:
    """Every summary measure for one donor table, with delete-one-donor jackknife intervals."""
    sizes = parts.sum(axis=(1, 2))
    parts = parts[sizes > 0]
    sizes = sizes[sizes > 0]
    k = parts.shape[0]
    total = parts.sum(axis=0)
    point = metrics(total, s, keep, label_free)
    loo = [metrics(total - parts[d], s, keep, label_free) for d in range(k)] if k >= 2 else []
    df = st.donor_design(sizes)[1] if k >= 2 else None
    diag = np.array([parts[:, i, i] for i in range(s)]).sum(axis=0) if s else np.zeros(k)
    agree = st.clustered_proportion(diag, sizes)
    inter = diag
    union = np.array([(parts[:, i, :].sum(axis=1) + parts[:, :, i].sum(axis=1) - parts[:, i, i])
                      for i in range(s)]).sum(axis=0) if s else np.zeros(k)
    pooled_ratio = st.clustered_proportion(inter, union)
    rows = []
    for name in SUMMARY:
        theta = point[name]
        row = {"metric": name, "estimate": theta, "n_cells": int(round(total.sum())), "n_donors": k, "df": df}
        lower = -1.0 if name in ("kappa", "ari", "ami") else 0.0
        if math.isnan(theta) or k < 2:
            row.update({x: NAN for x in ("jk_estimate", "jk_lo", "jk_hi", "jk_dm1_lo", "jk_dm1_hi", "loo_min",
                                         "loo_max")})
        else:
            row.update(jackknife(theta, np.array([r[name] for r in loo], dtype=float), df, lower))
        row["wilson_lo"] = row["wilson_hi"] = NAN
        row["wilson_method"] = ""
        if name == "agreement":
            row["wilson_lo"], row["wilson_hi"] = agree["wilson_lo"], agree["wilson_hi"]
            row["wilson_method"] = "wilson_n_eff"
        elif name == "pooled_jaccard" and label_free:
            to_j = lambda a: a / (2 - a)  # noqa: E731
            row["wilson_lo"], row["wilson_hi"] = to_j(agree["wilson_lo"]), to_j(agree["wilson_hi"])
            row["wilson_method"] = "wilson_n_eff_of_agreement_transformed"
        elif name == "pooled_jaccard":
            row["wilson_lo"], row["wilson_hi"] = pooled_ratio["wilson_lo"], pooled_ratio["wilson_hi"]
            row["wilson_method"] = "wilson_n_eff_ratio_of_intersections_to_unions"
        rows.append(row)
    return rows


def verdict(lo: float, hi: float, threshold: float) -> str:
    return st.verdict(lo, hi, threshold)


def per_class(y_all: np.ndarray, m_all: np.ndarray, na: np.ndarray, nb: np.ndarray, args) -> dict:
    """Per-class Jaccard and every interval, from per-donor intersections and unions."""
    r = st.clustered_proportion(y_all, m_all)
    keep = m_all > 0
    y, m = y_all[keep], m_all[keep]
    row = {"n_a": int(na.sum()), "n_b": int(nb.sum()), "n_intersection": int(y.sum()), "n_union": int(m.sum()),
           "n_donors": int(keep.sum()), "df": r["df"], "n_eff": r["n_eff"], "zero_variance": r["zero_variance"],
           "jaccard": r["estimate"]}
    for name in ("wilson", "clopper_pearson", "donor_unit", "naive"):
        row[f"{name}_lo"], row[f"{name}_hi"] = r[f"{name}_lo"], r[f"{name}_hi"]
    if keep.sum() >= 2 and m.sum() > 0:
        leave_out = np.where(m.sum() - m > 0, (y.sum() - y) / np.maximum(m.sum() - m, 1e-300), np.nan)
        row.update(jackknife(r["estimate"], leave_out, r["df"], 0.0))
    else:
        row.update({x: NAN for x in ("jk_estimate", "jk_lo", "jk_hi", "jk_dm1_lo", "jk_dm1_hi", "loo_min", "loo_max")})
    with np.errstate(invalid="ignore", divide="ignore"):
        per_donor = y / m
    row["donor_min_jaccard"] = float(per_donor.min()) if per_donor.size else NAN
    row["donor_median_jaccard"] = float(np.median(per_donor)) if per_donor.size else NAN
    notes = [r["note"]] if r["note"] else []
    if row["n_union"] < args.min_union:
        notes.append(f"suppressed: union of {row['n_union']} cells is below {args.min_union}")
        for key in ("jaccard", "wilson_lo", "wilson_hi", "clopper_pearson_lo", "clopper_pearson_hi",
                    "donor_unit_lo", "donor_unit_hi", "naive_lo", "naive_hi", "jk_estimate", "jk_lo", "jk_hi",
                    "jk_dm1_lo", "jk_dm1_hi", "loo_min", "loo_max", "donor_min_jaccard", "donor_median_jaccard"):
            row[key] = NAN
        row["suppressed"] = True
    else:
        row["suppressed"] = False
    row["verdict"] = verdict(row["wilson_lo"], row["wilson_hi"], args.threshold)
    row["verdict_jackknife"] = verdict(row["jk_lo"], row["jk_hi"], args.threshold)
    row["verdict_085"] = verdict(row["wilson_lo"], row["wilson_hi"], args.threshold2)
    row["note"] = "; ".join(notes)
    return row


# --------------------------------------------------------------------------- one comparison


def status_of(a: int, b: int, shared: set[int], na: str, nb: str) -> str:
    if a < NC and b < NC:
        return "compared" if (a in shared and b in shared) else "class_not_shared"
    if a == ABSENT and b == ABSENT:
        return "absent_from_both"
    if a == ABSENT:
        return f"absent_from_{na}"
    if b == ABSENT:
        return f"absent_from_{nb}"
    if a >= NC and b >= NC:
        return "unlabelled_by_both"
    if a >= NC:
        return f"{STATES[a]}_{na}"
    return f"{STATES[b]}_{nb}"


def compare(t: np.ndarray, shared: list[int], ea: set[int], eb: set[int], key: dict, args) -> dict:
    """All outputs for one (study, subset, source A, source B)."""
    total = t.sum(axis=0)
    n_cells = int(round(total.sum()))
    sset = set(shared)
    acc: dict[str, float] = {}
    for a in range(NS):
        for b in range(NS):
            if total[a, b]:
                s = status_of(a, b, sset, key["source_a"], key["source_b"])
                acc[s] = acc.get(s, 0) + total[a, b]
    assert abs(sum(acc.values()) - n_cells) < 0.5, "statuses do not partition the cells"
    accounting = [{**key, "status": s, "n_cells": int(round(v)), "share": v / n_cells if n_cells else NAN,
                   "n_subset_cells": n_cells} for s, v in sorted(acc.items(), key=lambda kv: -kv[1])]
    rt, ct = total.sum(axis=1), total.sum(axis=0)
    transitions = [{**key, "state_a": STATES[a], "state_b": STATES[b], "n_cells": int(round(total[a, b])),
                    "share_of_a": total[a, b] / rt[a], "share_of_b": total[a, b] / ct[b]}
                   for a in range(NS) for b in range(NS) if total[a, b]]

    s = len(shared)
    both = t[:, shared][:, :, shared]
    allp = all_cells_partition(t, shared)
    classes_rows, summary_rows = [], []
    used = sorted({c for c in range(NC) if rt[c] > 0 or ct[c] > 0} | sset)
    for den, part in (("both_labelled", both), ("all_cells", allp)):
        keep = np.zeros(s, bool)
        for i, c in enumerate(shared):
            y = part[:, i, i]
            na_d, nb_d = part[:, i, :].sum(axis=1), part[:, :, i].sum(axis=1)
            m = na_d + nb_d - y
            row = per_class(y, m, na_d, nb_d, args)
            keep[i] = not row["suppressed"] and row["n_union"] > 0
            if not math.isnan(row["jaccard"]) and row["jaccard"] > 0.95:
                row["note"] = "; ".join(x for x in (row["note"], "J > 0.95: read the donor-unit interval too") if x)
            classes_rows.append({**key, "denominator": den, "class": CLASSES[c], "in_shared_set": True, **row})
        for c in used:
            if c in sset:
                continue
            who = []
            if c not in ea:
                who.append(f"{key['source_a']} never uses this class in this study")
            if c not in eb:
                who.append(f"{key['source_b']} never uses this class in this study")
            classes_rows.append({**key, "denominator": den, "class": CLASSES[c], "in_shared_set": False,
                                 "n_a": int(total[c, :].sum()), "n_b": int(total[:, c].sum()),
                                 "n_intersection": int(total[c, c]),
                                 "n_union": int(total[c, :].sum() + total[:, c].sum() - total[c, c]),
                                 "jaccard": NAN, "suppressed": False, "verdict": "not_comparable",
                                 "verdict_jackknife": "not_comparable", "verdict_085": "not_comparable",
                                 "note": "not comparable: " + "; ".join(who)})
        rows = summarise(part, s, keep, label_free=(den == "both_labelled"))
        cls = ",".join(CLASSES[c] for i, c in enumerate(shared) if keep[i])
        for r in rows:
            if den == "all_cells" and r["metric"] in ("ari", "ami"):
                r["note"] = "not defined on all_cells (see ANALYSIS_PLAN.md)"
            summary_rows.append({**key, "denominator": den, **r, "n_classes_shared": s,
                                 "n_classes_in_means": int(keep.sum()), "classes_in_means": cls})
    return {"accounting": accounting, "transitions": transitions, "per_class": classes_rows,
            "summary": summary_rows}


def contrast(t3: np.ndarray, shared: list[int], key: dict) -> list[dict]:
    """Agreement of X with the authors minus that of Y, on the same cells, paired jackknife."""
    out = []
    s = len(shared)
    if s == 0:
        return out
    tx, ty = t3.sum(axis=3), t3.sum(axis=2)
    common = t3[:, shared][:, :, shared][:, :, :, shared]
    cx, cy = common.sum(axis=3), common.sum(axis=2)
    for den, px, py in (("common_cells", cx, cy),
                        ("all_cells", all_cells_partition(tx, shared), all_cells_partition(ty, shared))):
        sizes = px.sum(axis=(1, 2))
        ok = sizes > 0
        px, py = px[ok], py[ok]
        k = px.shape[0]
        keep = np.ones(s, bool)
        fx = lambda p: metrics(p, s, keep, label_free=False)  # noqa: E731
        totx, toty = px.sum(axis=0), py.sum(axis=0)
        mx, my = fx(totx), fx(toty)
        df = st.donor_design(sizes[ok])[1] if k >= 2 else None
        for name in ("pooled_jaccard", "kappa", "agreement"):
            theta = mx[name] - my[name]
            row = {**key, "denominator": den, "metric": name, "x_estimate": mx[name], "y_estimate": my[name],
                   "difference": theta, "n_cells": int(round(totx.sum())), "n_donors": k, "df": df,
                   "classes": ",".join(CLASSES[c] for c in shared)}
            if k >= 2 and not math.isnan(theta):
                loo = np.array([fx(totx - px[d])[name] - fx(toty - py[d])[name] for d in range(k)])
                row.update(jackknife(theta, loo, df, -1.0))
                lo, hi = row["jk_lo"], row["jk_hi"]
                row["reading"] = ("x_higher" if lo > 0 else "y_higher" if hi < 0 else "no_difference_shown") \
                    if not (math.isnan(lo) or math.isnan(hi)) else "no_interval"
            else:
                row["reading"] = "no_interval"
            out.append(row)
    return out


# --------------------------------------------------------------------------- driving


def subsets_of(meta: pd.DataFrame) -> list[tuple[str, np.ndarray]]:
    out = [("all", np.ones(len(meta), bool))]
    fr = sorted(v for v in meta["fraction"].unique() if v != "")
    ch = sorted(v for v in meta["chemistry_family"].unique() if v != "")
    if len(fr) > 1:
        out += [(f"fraction={f}", (meta["fraction"] == f).to_numpy()) for f in fr]
    if len(ch) > 1:
        out += [(f"chemistry={c}", (meta["chemistry_family"] == c).to_numpy()) for c in ch]
    if len(fr) > 1 and len(ch) > 1:
        out += [(f"fraction={f}&chemistry={c}", ((meta["fraction"] == f) & (meta["chemistry_family"] == c)).to_numpy())
                for f in fr for c in ch]
    return [(n, m) for n, m in out if m.any()]


_G: dict = {}


def _task(job):
    study, subset, a, b = job
    g = _G[study]
    mask = g["subsets"][subset]
    t = pair_table(g["donor_idx"][mask], g["n_donors"], g["states"][a][mask], g["states"][b][mask])
    ea, eb = g["express"][a], g["express"][b]
    shared = sorted(ea & eb)
    key = {"study": study, "subset": subset, "source_a": a, "source_b": b}
    res = compare(t, shared, ea, eb, key, _G["args"])
    return res


def _contrast_task(job):
    study, subset, x, y = job
    g = _G[study]
    mask = g["subsets"][subset]
    t3 = triple_table(g["donor_idx"][mask], g["n_donors"], g["states"]["authors"][mask], g["states"][x][mask],
                      g["states"][y][mask])
    shared = sorted(g["express"]["authors"] & g["express"][x] & g["express"][y])
    key = {"study": study, "subset": subset, "source_x": x, "source_y": y}
    return contrast(t3, shared, key)


def prepare(df: pd.DataFrame, states: dict, args) -> list:
    jobs, cjobs = [], []
    for study in sorted(df["study"].unique()):
        idx = np.flatnonzero((df["study"] == study).to_numpy())
        meta = df.iloc[idx]
        donors, donor_idx = np.unique(meta["donor"].to_numpy(), return_inverse=True)
        st_states = {n: c[idx] for n, c in states.items()}
        covering = [n for n in SOURCE_ORDER if n in st_states and (st_states[n] < NC).any()]
        express = {n: expressible(st_states[n]) for n in covering}
        subs = subsets_of(meta)
        _G[study] = {"donor_idx": donor_idx, "n_donors": len(donors), "states": st_states, "express": express,
                     "subsets": dict(subs), "donors": list(donors), "covering": covering}
        for name, _ in subs:
            for a, b in combinations(covering, 2):
                jobs.append((study, name, a, b))
            if "authors" in covering and (name == "all" or name.startswith("fraction=") and "&" not in name):
                others = [n for n in covering if n != "authors"]
                for x, y in combinations(others, 2):
                    cjobs.append((study, name, x, y))
    return jobs, cjobs


def run_jobs(func, jobs, workers):
    if workers > 1:
        import multiprocessing as mp
        with mp.get_context("fork").Pool(workers) as pool:
            return pool.map(func, jobs, chunksize=1)
    return [func(j) for j in jobs]


def write_tsv(frame: pd.DataFrame, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(path, sep="\t", index=False, float_format="%.10g", na_rep="NA")


def per_cell_outputs(df: pd.DataFrame, states: dict, out: Path, write_cells: bool) -> dict:
    cols = {n: np.array(STATES, dtype=object)[c] for n, c in states.items()}
    calls = df[META].copy()
    for name, ccol, rcol, _ in SOURCES:
        if name in cols:
            calls[f"{name}_state"] = cols[name]
            calls[f"{name}_label"] = df[rcol] if rcol in df.columns else ""
    if write_cells:
        calls.to_csv(out / "per_cell_calls.tsv.gz", sep="\t", index=False, compression={"method": "gzip",
                                                                                         "compresslevel": 6})
    state_cols = [f"{n}_state" for n in SOURCE_ORDER if n in cols]
    patterns = calls.groupby(["study", *state_cols], sort=False).size().reset_index(name="n_cells")
    patterns = patterns.sort_values(["study", "n_cells"], ascending=[True, False])
    write_tsv(patterns, out / "label_patterns.tsv")
    rows = []
    for name in cols:
        if name == "authors":
            continue
        g = calls.groupby(["study", "authors_label", "authors_state", f"{name}_state"]).size().reset_index(
            name="n_cells")
        g = g.rename(columns={"authors_label": "author_label", "authors_state": "author_class",
                              f"{name}_state": "state"})
        g.insert(3, "source", name)
        tot = g.groupby(["study", "author_label"])["n_cells"].transform("sum")
        g["share_of_author_label"] = g["n_cells"] / tot
        rows.append(g)
    if rows:
        write_tsv(pd.concat(rows, ignore_index=True), out / "author_label_to_class.tsv")
    return {"n_patterns": len(patterns)}


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--cells", required=True)
    p.add_argument("--f2-labels", default=None)
    p.add_argument("--out", required=True)
    p.add_argument("--workers", type=int, default=1)
    p.add_argument("--threshold", type=float, default=0.75)
    p.add_argument("--threshold2", type=float, default=0.85)
    p.add_argument("--min-union", type=int, default=30)
    p.add_argument("--studies", nargs="*", default=None)
    p.add_argument("--no-per-cell", action="store_true", help="skip per_cell_calls.tsv.gz")
    args = p.parse_args(argv)
    t0 = time.time()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    df, states, checks = load(args.cells, args.f2_labels, args.studies)
    print(f"read {len(df)} cells, sources {list(states)} ({time.time() - t0:.0f} s)", flush=True)
    _G["args"] = args
    jobs, cjobs = prepare(df, states, args)
    print(f"{len(jobs)} comparisons, {len(cjobs)} contrasts", flush=True)
    results = run_jobs(_task, jobs, args.workers)
    print(f"comparisons done ({time.time() - t0:.0f} s)", flush=True)
    cres = run_jobs(_contrast_task, cjobs, args.workers)
    print(f"contrasts done ({time.time() - t0:.0f} s)", flush=True)
    tables = {k: pd.DataFrame([r for res in results for r in res[k]]) for k in
              ("accounting", "transitions", "per_class", "summary")}
    tables["contrasts"] = pd.DataFrame([r for res in cres for r in res])
    names = {"accounting": "cell_accounting", "transitions": "transitions", "per_class": "per_class_jaccard",
             "summary": "summary_metrics", "contrasts": "contrasts_vs_authors"}
    for k, frame in tables.items():
        write_tsv(frame, out / f"{names[k]}.tsv")
        if "study" in frame.columns:
            for study, sub in frame.groupby("study"):
                write_tsv(sub, out / "per_study" / study / f"{names[k]}.tsv")
    info = per_cell_outputs(df, states, out, not args.no_per_cell)
    coverage = []
    for study, g in _G.items():
        if study == "args":
            continue
        for n in SOURCE_ORDER:
            if n not in g["states"]:
                continue
            c = g["states"][n]
            coverage.append({"study": study, "source": n, "n_cells": len(c),
                             **{STATES[i]: int((c == i).sum()) for i in range(NS)},
                             "classes_used": ",".join(CLASSES[i] for i in sorted(g["express"].get(n, set()))),
                             "n_donors": g["n_donors"]})
    write_tsv(pd.DataFrame(coverage), out / "source_coverage.tsv")
    write_tsv(pd.DataFrame(checks), out / "input_checks.tsv")
    run_info = {"cells": args.cells, "cells_sha256": sha256(args.cells), "f2_labels": args.f2_labels,
                "f2_labels_sha256": sha256(args.f2_labels) if args.f2_labels and Path(args.f2_labels).exists() else None,
                "stats_module_sha256": sha256(str(HERE / "celltype_concordance_stats.py")),
                "script_sha256": sha256(__file__), "threshold": args.threshold, "threshold2": args.threshold2,
                "min_union": args.min_union, "alpha": st.ALPHA, "n_cells": len(df), "sources": list(states),
                "n_comparisons": len(jobs), "n_contrasts": len(cjobs), "python": platform.python_version(),
                "numpy": np.__version__, "pandas": pd.__version__, "scipy": __import__("scipy").__version__,
                "sklearn": __import__("sklearn").__version__, "seconds": round(time.time() - t0, 1),
                "finished_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), **info}
    (out / "run_info.json").write_text(json.dumps(run_info, indent=2))
    print(json.dumps(run_info, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
