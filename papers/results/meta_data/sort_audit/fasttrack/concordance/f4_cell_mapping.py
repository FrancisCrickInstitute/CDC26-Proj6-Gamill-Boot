#!/usr/bin/env python3
"""The cell-by-cell mapping: for every deposited cell, what the authors called it and what each other
labelling called it, and how the two labels relate.

One row per cell of the seven deposits. For the authors: their label (fine and major where both exist)
and broad class. For each other labelling: its label (finest it gives, and the next level up), broad
class, the relation of its label to the authors' (same, finer, coarser, different, not_comparable,
missing) and the reason behind a `missing` or `not_comparable`. Every later table of F4 is computed from
this file and nothing else.

    python f4_cell_mapping.py --cells harvest/cells.tsv.gz [--f2-dir mmc_gse263468] --out DIR
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

CLASSES = ["excitatory_neuron", "inhibitory_neuron", "astrocyte", "oligodendrocyte", "oligodendrocyte_precursor",
           "microglia", "other_myeloid", "lymphoid", "endothelial", "mural", "fibroblast", "ependymal"]
META = ["cell_key", "study", "library", "donor", "region_group", "chemistry", "chemistry_family", "fraction"]

# name, class column, finest label, next level up, score, presence rule, kind. Teams first (primary,
# Mrinal 2026-11-13); ours after: the only labels made without access to metadata.
SOURCES = [
    ("custom_curated", "cus_class", "cus_cell_type", "cus_cell_class", None, "cus_in_final", "team"),
    ("custom_mmc", "cus_mmc_broad", "cus_mmc_supertype", "cus_mmc_subclass", "cus_mmc_supertype_prob",
     "cus_in_final", "team"),
    ("fable", "fab_class", "fab_fine", "fab_type", None, "fab_in_final", "team"),
    ("clawbio", "cla_class", "cla_fine", "cla_major", None, "cla_in_final", "team"),
    ("azimuth", "az_class", "az_final", None, "az_confidence", "azimuth", "ours"),
    ("f2_mmc", "mmc_broad_f1rule", "mmc_supertype", "mmc_subclass", "mmc_supertype_prob", "f2", "ours"),
]
SOURCE_NAMES = [s[0] for s in SOURCES]
TEAMS = [s[0] for s in SOURCES if s[6] == "team"]
# Which label fills `mapped_*` for a cell: the first source in this order that gives it a class. Fixed
# 2026-11-13 before any real number was looked at: teams' curated labels first (custom covers the most
# cells), the custom team's per-cell MapMyCells next, then ours (F2's per-cell MapMyCells, then Azimuth)
# for cells no team labels.
MAPPED_ORDER = ["custom_curated", "fable", "clawbio", "custom_mmc", "f2_mmc", "azimuth"]
RELATIONS = ("same", "finer", "coarser", "different", "not_comparable", "missing")
ABSENT_REASONS = ("dropped_by_qc", "not_in_object")
OUTSIDE_REASONS = ("outside_vocabulary", "unplaced")
NOLABEL_REASONS = ("no_label", "no_class")

# Names that denote a broad class itself (normalised: lower case, letters and digits only, a final plural s
# removed). A label not in this list is a subtype unless it is its source's only label for that class.
SYNONYMS = {
    "excitatory_neuron": {"excitatoryneuron", "excitatory", "ex", "exc", "glutamatergicneuron", "glutamatergic"},
    "inhibitory_neuron": {"inhibitoryneuron", "inhibitory", "in", "inh", "gabaergicneuron", "gabaergic",
                          "gabaergicinterneuron", "interneuron"},
    "astrocyte": {"astrocyte", "ast", "astro", "astroglia"},
    "oligodendrocyte": {"oligodendrocyte", "oli", "oligo", "olig", "odc", "oligodendroctye", "oligodendroglia"},
    "oligodendrocyte_precursor": {"opc", "oligodendrocyteprecursorcell", "oligodendrocyteprecursor",
                                  "oligodendrocyteprogenitorcell", "oligodendrocyteprogenitor", "polydendrocyte"},
    "microglia": {"microglia", "microglium", "microglialcell", "mic", "mg", "micro"},
    "other_myeloid": {"myeloid", "myeloidcell", "othermyeloid"},
    "lymphoid": {"lymphoid", "lymphocyte", "lymphoidcell"},
    "endothelial": {"endothelial", "endothelialcell", "end", "endo", "ec"},
    "mural": {"mural", "muralcell"},
    "fibroblast": {"fibroblast", "fib"},
    "ependymal": {"ependymal", "ependymalcell", "epen", "ependyma"},
}


def norm(label: str) -> str:
    s = re.sub(r"[^a-z0-9]", "", str(label).lower())
    return s[:-1] if len(s) > 3 and s.endswith("s") else s


def read_table(path, usecols=None) -> pd.DataFrame:
    return pd.read_csv(path, sep="\t", dtype=str, keep_default_na=False, na_filter=False, usecols=usecols)


def is_true(col: pd.Series) -> np.ndarray:
    return col.str.strip().str.lower().isin(("true", "1", "yes")).to_numpy()


def side(df: pd.DataFrame, class_col: str, label_col: str, present: np.ndarray, absent_reason) -> tuple:
    """(class or '', reason or '') per cell. A class is kept only for cells that carry one of the twelve."""
    cls = df[class_col].str.strip() if class_col in df.columns else pd.Series("", index=df.index)
    lab = df[label_col].str.strip() if label_col in df.columns else pd.Series("", index=df.index)
    reason = np.full(len(df), "", dtype=object)
    reason[(cls == "").to_numpy() & (lab == "").to_numpy()] = "no_label"
    reason[(cls == "").to_numpy() & (lab != "").to_numpy()] = "no_class"
    reason[(cls == "outside_vocabulary").to_numpy()] = "outside_vocabulary"
    odd = ~cls.isin(CLASSES + ["outside_vocabulary", ""])
    if odd.any():
        raise SystemExit(f"{class_col}: values outside the vocabulary contract: {sorted(set(cls[odd]))[:10]}")
    absent = ~present
    reason[absent] = absent_reason[absent] if isinstance(absent_reason, np.ndarray) else absent_reason
    out_cls = np.where(np.isin(cls.to_numpy(), CLASSES) & (reason == ""), cls.to_numpy(), "")
    return out_cls.astype(object), reason


def levels(labels: pd.Series, classes: pd.Series, scope: pd.Series) -> pd.Series:
    """'class' or 'subtype' for each cell's label: a known name of its class, an '<x>_unresolved' label, or its
    source's only label for that class within the scope (the study for the authors, everything otherwise)."""
    frame = pd.DataFrame({"label": labels.to_numpy(), "cls": classes.to_numpy(), "scope": scope.to_numpy()})
    frame = frame[frame["cls"] != ""]
    uniq = frame.drop_duplicates()
    sole = uniq.groupby(["scope", "cls"])["label"].transform("size") == 1
    named = np.array([norm(lb) in SYNONYMS.get(c, ()) for lb, c in zip(uniq["label"], uniq["cls"])], dtype=bool)
    unresolved = uniq["label"].str.lower().str.contains("unresolved").to_numpy()
    uniq = uniq.assign(level=np.where(sole.to_numpy() | unresolved | named, "class", "subtype"))
    key = pd.MultiIndex.from_frame(pd.DataFrame({"label": labels.to_numpy(), "cls": classes.to_numpy(),
                                                 "scope": scope.to_numpy()}))
    lut = uniq.set_index(["label", "cls", "scope"])["level"]
    return pd.Series(lut.reindex(key).to_numpy(), index=labels.index).fillna("")


def relation(a_lab, a_cls, a_lvl, a_reason, s_lab, s_cls, s_lvl, s_reason) -> tuple[str, str]:
    if s_reason:
        return "missing", s_reason
    if a_reason:
        return "not_comparable", f"authors_{a_reason}"
    if a_cls != s_cls:
        return "different", ""
    if norm(a_lab) == norm(s_lab):
        return "same", ""
    if a_lvl == "class" and s_lvl == "class":
        return "same", "both_class_level"
    if a_lvl == "class":
        return "finer", ""
    if s_lvl == "class":
        return "coarser", ""
    return "not_comparable", f"both_subtypes_of_{a_cls}_no_crosswalk"


def c8_read(levels_deepest_first: list[tuple[str, str]], lookup: dict) -> tuple[str, int]:
    """Contract C8: the deepest label that maps to one of the twelve classes wins; a label mapped
    outside the vocabulary is not a veto (move up to its parent). Returns (class, n values not in the
    table). '' when every level is empty; 'outside_vocabulary' when no level maps to a class."""
    unknown, seen = 0, False
    for key, value in levels_deepest_first:
        if value == "":
            continue
        seen = True
        cls = lookup.get((key, value))
        if cls is None:
            unknown += 1
            continue
        if cls in CLASSES:
            return cls, unknown
    return ("outside_vocabulary" if seen else ""), unknown


def apply_c8(df: pd.DataFrame, cols: list[tuple[str, str]], lookup: dict) -> tuple[np.ndarray, int, int]:
    """C8 class for every cell from its label columns [(level key, column)], deepest first."""
    present = [(k, c) for k, c in cols if c in df.columns]
    frame = df[[c for _, c in present]].astype(str)
    uniq = frame.drop_duplicates()
    res = [c8_read([(k, v) for (k, _), v in zip(present, row)], lookup) for row in uniq.itertuples(index=False)]
    uniq = uniq.assign(_cls=[r[0] for r in res], _unk=[r[1] for r in res])
    merged = frame.merge(uniq, on=list(frame.columns), how="left")
    unknown_cells = int((merged["_unk"] > 0).sum())
    unknown_values = int(sum(r[1] > 0 for r in res))
    return merged["_cls"].to_numpy().astype(object), unknown_cells, unknown_values


def a13_classes(df: pd.DataFrame, ddir: Path, info: dict) -> None:
    """Replace F1's provisional class columns with A13's definitive tables, read by contract C8.

    The provisional columns are kept as <column>_f1. clawbio has no A13 table and keeps F1's class.
    """
    lt = ddir / "label_to_class"
    az = read_table(lt / "panhuman_azimuth" / "label_to_class.tsv")
    se = read_table(lt / "seaad_mtg" / "label_to_class.tsv")
    tm = read_table(lt / "team_labels" / "label_to_class.tsv")
    au = read_table(ddir / "author_labels" / "author_labels.tsv")
    lut = {"azimuth": {(r.level, r.label): r.broad_class for r in az.itertuples()},
           "seaad": {(r.level, r.label): r.broad_class for r in se.itertuples()},
           "custom": {(r.level, r.label): r.broad_class for r in tm[tm["classifier"] == "team_custom"].itertuples()},
           "fable": {(r.level, r.label): r.broad_class for r in tm[tm["classifier"] == "team_fable5.1"].itertuples()}}
    out: dict = {"tables": {p: str(ddir / p) for p in (
        "label_to_class/panhuman_azimuth/label_to_class.tsv", "label_to_class/seaad_mtg/label_to_class.tsv",
        "label_to_class/team_labels/label_to_class.tsv", "author_labels/author_labels.tsv")}}
    # Azimuth: the path's segments are levels 1..8
    path = df["az_path"].astype(str)
    maxlev = int(path.str.count(r"\|").max()) + 1 if (path != "").any() else 0
    seg = path.str.split("|", expand=True).fillna("") if maxlev else pd.DataFrame(index=df.index)
    for i in range(maxlev):
        df[f"_az_l{i + 1}"] = seg[i] if i in seg.columns else ""
    plan = {
        "az_class": ("azimuth", [(f"level_{i}", f"_az_l{i}") for i in range(maxlev, 0, -1)]),
        "cus_mmc_broad": ("seaad", [("level_3", "cus_mmc_supertype"), ("level_2", "cus_mmc_subclass"),
                                    ("level_1", "cus_mmc_class")]),
        "cus_class": ("custom", [("level_3", "cus_cell_state"), ("level_2", "cus_cell_type"),
                                 ("level_1", "cus_cell_class")]),
        "fab_class": ("fable", [("level_3", "fab_fine"), ("level_2", "fab_type"), ("level_1", "fab_coarse")]),
    }
    if "mmc_supertype" in df.columns and df["_in_f2"].any():
        plan["mmc_broad_f1rule"] = ("seaad", [("level_3", "mmc_supertype"), ("level_2", "mmc_subclass"),
                                              ("level_1", "mmc_class")])
    if "cus_cell_state" not in df.columns:
        out["warning"] = "cus_cell_state absent: custom curated read from cell_type"
    for col, (table, cols) in plan.items():
        new, unk_cells, unk_values = apply_c8(df, cols, lut[table])
        df[f"{col}_f1"] = df[col]
        df[col] = new
        out[col] = {"table": table, "levels": [c for _, c in cols],
                    "cells_with_a_value_not_in_the_table": unk_cells, "distinct_combinations_with_unknown": unk_values,
                    "cells_class_differs_from_f1": int((df[col] != df[f"{col}_f1"]).sum())}
    # Authors: A13 says no class differs from F1; check it (C8: fine label, then major), keep F1's column.
    fine_cols = {"author_annotation", "final_celltype", "cell.type", "CellTypeFinalAll", "oupSample.cellType",
                 "cluster_name"}
    major_cols = {"Major_celltypes", "MajorCellType", "major_class_name"}
    fine = {(r.accession, r.author_label): r.broad_class for r in au.itertuples() if r.column in fine_cols}
    major = {(r.accession, r.author_label): r.broad_class for r in au.itertuples() if r.column in major_cols}
    groups = df.groupby(["study", "author_label", "author_label_major"])["author_class"].agg(["unique", "size"])
    diff_cells = 0
    for (study, lab, maj), row in groups.iterrows():
        c, _ = c8_read([("f", lab), ("m", maj)],
                       {**{("f", k[1]): v for k, v in fine.items() if k[0] == study},
                        **{("m", k[1]): v for k, v in major.items() if k[0] == study}})
        f1v = set(row["unique"])
        same = (f1v == {c}) or (c in ("", "outside_vocabulary") and f1v <= {"", "outside_vocabulary"})
        if not same:
            diff_cells += int(row["size"])
    out["authors"] = {"kept": "F1's author_class", "cells_where_A13_C8_class_differs": diff_cells}
    info["a13"] = out


def f1_rule_for_f2(df: pd.DataFrame, f2_dir: Path, info: dict) -> None:
    """F2's broad class by F1's rule, for consistency with every other source.

    F1's rule for the custom team's MapMyCells labels is read from the harvested table itself: the class
    F1 gave each observed (subclass, supertype) pair. A pair the custom team never produced keeps F2's
    own class (counted). Also counted: cells whose class differs between F2's two rules.
    """
    lut = (df.loc[df["cus_mmc_broad"] != "", ["cus_mmc_subclass", "cus_mmc_supertype", "cus_mmc_broad"]]
           .drop_duplicates())
    if lut.duplicated(["cus_mmc_subclass", "cus_mmc_supertype"]).any():
        raise SystemExit("F1's class is not a function of (subclass, supertype)")
    lut = lut.set_index(["cus_mmc_subclass", "cus_mmc_supertype"])["cus_mmc_broad"]
    f2 = df["_in_f2"].to_numpy()
    key = pd.MultiIndex.from_arrays([df["mmc_subclass"], df["mmc_supertype"]])
    f1cls = pd.Series(lut.reindex(key).to_numpy(), index=df.index)
    unseen = f2 & f1cls.isna().to_numpy() & (df["mmc_broad"] != "").to_numpy()
    df["mmc_broad_f1rule"] = np.where(f1cls.isna(), df["mmc_broad"], f1cls.fillna(""))
    df.loc[~df["_in_f2"], "mmc_broad_f1rule"] = ""
    differ = f2 & (df["mmc_broad_f1rule"] != df["mmc_broad"]).to_numpy()
    alt = {}
    vpath = f2_dir / "vocab_to_class.tsv"
    if vpath.exists():
        v = read_table(vpath)
        if {"column", "value", "broad_class_from_subclass_only"} <= set(v.columns):
            v = v[v["column"] == "mmc_supertype"].drop_duplicates("value").set_index("value")
            sub_only = df["mmc_supertype"].map(v["broad_class_from_subclass_only"]).fillna("")
            moved = f2 & (sub_only != df["mmc_broad_f1rule"]).to_numpy() & (sub_only != "").to_numpy()
            alt = {"cells_whose_class_changes_under_f2_subclass_only_rule": int(moved.sum()),
                   "by_supertype": {k: int(n) for k, n in df.loc[moved, "mmc_supertype"].value_counts().items()}}
    info["f2_class_rule"] = {"rule": "F1's (as in harvest cus_mmc_broad: subclass, with the supertype deciding "
                                     "where it names another class)",
                             "f2_pairs_not_seen_in_custom_kept_f2_class": int(unseen.sum()),
                             "cells_where_f1_rule_differs_from_f2_mmc_broad": int(differ.sum()), **alt}


def build(cells_path: str, f2_dir: str | None, classes: str = "f1",
          decisions: str | None = None) -> tuple[pd.DataFrame, dict]:
    t0 = time.time()
    header = pd.read_csv(cells_path, sep="\t", nrows=0).columns
    df = read_table(cells_path, usecols=[c for c in header])
    info: dict = {"cells": cells_path, "n_cells": len(df), "f2": "not used"}
    if df["cell_key"].duplicated().any():
        raise SystemExit("duplicated cell_key")
    f2_ready = bool(f2_dir) and (Path(f2_dir) / "READY").exists() and (Path(f2_dir) / "labels.tsv.gz").exists()
    if f2_ready:
        f2 = read_table(Path(f2_dir) / "labels.tsv.gz").set_index("cell_key")
        if f2.index.duplicated().any():
            raise SystemExit("duplicated cell_key in F2's labels")
        hit = df["cell_key"].isin(f2.index)
        for col in ("mmc_broad", "mmc_class", "mmc_supertype", "mmc_subclass", "mmc_supertype_prob"):
            df[col] = df["cell_key"].map(f2[col]).fillna("") if col in f2.columns else ""
        df["_in_f2"] = hit
        info["f2"] = {"labels": str(Path(f2_dir) / "labels.tsv.gz"), "matched": int(hit.sum()),
                      "unmatched_f2_rows": int(len(f2) - hit.sum())}
        f1_rule_for_f2(df, Path(f2_dir), info)
    else:
        info["f2"] = f"not used: {f2_dir}/READY absent" if f2_dir else "not used"
        df["_in_f2"] = False
    info["classes"] = classes
    if classes == "a13":
        if not decisions:
            raise SystemExit("--classes a13 needs --decisions")
        a13_classes(df, Path(decisions), info)

    out = df[META].copy()
    # authors
    a_present = (df["author_in_object"].str.strip().str.lower() != "false").to_numpy() \
        if "author_in_object" in df.columns else np.ones(len(df), bool)
    a_cls, a_reason = side(df, "author_class", "author_label", a_present, "dropped_by_qc")
    out["authors_label"] = df["author_label"]
    out["authors_label_major"] = df.get("author_label_major", "")
    out["authors_class"] = a_cls
    out["authors_reason"] = a_reason
    a_lvl = levels(out["authors_label"], out["authors_class"], out["study"])
    out["authors_level"] = a_lvl
    info["sources"] = {}
    for name, ccol, fcol, ccol2, score, rule, kind in SOURCES:
        if ccol not in df.columns and name != "f2_mmc":
            continue
        if name == "f2_mmc" and not f2_ready:
            continue
        if rule == "azimuth":
            present = (df["az_final"].str.strip() != "").to_numpy() | (df["az_class"].str.strip() != "").to_numpy()
            absent_reason = "not_in_object"
        elif rule == "f2":
            present = df["_in_f2"].to_numpy()
            absent_reason = "not_in_object"
        else:
            present = is_true(df[rule])
            absent_reason = "dropped_by_qc"
            if name == "clawbio":
                # clawbio loaded only some donors (AD and control of GSE303823 and GSE327289): a donor with no
                # cell in its object was not loaded; a donor with some lost the rest to its QC.
                loaded = pd.Series(present).groupby([df["study"].to_numpy(), df["donor"].to_numpy()]).transform("any")
                absent_reason = np.where(loaded.to_numpy(), "dropped_by_qc", "not_in_object").astype(object)
        s_cls, s_reason = side(df, ccol, fcol, present, absent_reason)
        if name == "azimuth" and "az_unplaced" in df.columns:
            unplaced = is_true(df["az_unplaced"]) & present & (s_reason == "")
            s_reason[unplaced] = "unplaced"
            info["azimuth_unplaced_with_class"] = int((unplaced & (s_cls != "")).sum())
            s_cls = np.where(s_reason == "", s_cls, "")
        if f"{ccol}_f1" in df.columns:
            c1, r1 = side(df, f"{ccol}_f1", fcol, present, absent_reason)
            if name == "azimuth" and "az_unplaced" in df.columns:
                r1[is_true(df["az_unplaced"]) & present & (r1 == "")] = "unplaced"
                c1 = np.where(r1 == "", c1, "")
            st_f1 = np.where(c1 != "", c1, pd.Series(r1).map(lambda v: f"[{v}]").to_numpy())
            st_new = np.where(s_cls != "", s_cls, pd.Series(s_reason).map(lambda v: f"[{v}]").to_numpy())
            out[f"{name}_state_f1"] = st_f1
            info.setdefault("analysis_state_changed_vs_f1", {})[name] = int((st_f1 != st_new).sum())
        out[f"{name}_label"] = df[fcol] if fcol in df.columns else ""
        out[f"{name}_label_coarse"] = df[ccol2] if ccol2 and ccol2 in df.columns else ""
        out[f"{name}_class"] = s_cls
        if name == "azimuth":
            # Azimuth's own class for unplaced cells, kept so the rule can be undone (sensitivity)
            out["azimuth_class_if_placed"] = np.where(df["az_class"].isin(CLASSES), df["az_class"], "")
            out["azimuth_path"] = df.get("az_path", "")
        lvl = levels(out[f"{name}_label"], out[f"{name}_class"], pd.Series("all", index=df.index))
        combos = pd.DataFrame({"a_lab": out["authors_label"], "a_cls": out["authors_class"], "a_lvl": a_lvl,
                               "a_reason": out["authors_reason"], "s_lab": out[f"{name}_label"],
                               "s_cls": out[f"{name}_class"], "s_lvl": lvl, "s_reason": s_reason})
        uniq = combos.drop_duplicates().copy()
        rel = [relation(*r) for r in uniq.itertuples(index=False)]
        uniq["relation"] = [r[0] for r in rel]
        uniq["reason"] = [r[1] for r in rel]
        merged = combos.merge(uniq, on=list(combos.columns), how="left")
        assert len(merged) == len(out) and merged["relation"].notna().all()
        out[f"{name}_level"] = lvl.to_numpy()
        out[f"{name}_relation"] = merged["relation"].to_numpy()
        out[f"{name}_reason"] = merged["reason"].to_numpy()
        if score and score in df.columns:
            out[f"{name}_score"] = df[score]
        info["sources"][name] = {"kind": kind, "class_column": ccol, "label": fcol, "label_coarse": ccol2,
                                 "presence": rule, "n_with_class": int((out[f"{name}_class"] != "").sum())}
        print(f"[{time.time() - t0:.0f} s] {name}", flush=True)

    # The best available label for each cell, and which source supplied it (MAPPED_ORDER).
    present = [s for s in MAPPED_ORDER if f"{s}_class" in out.columns]
    src = np.full(len(out), "", dtype=object)
    for s in reversed(present):
        has = (out[f"{s}_class"] != "").to_numpy()
        src[has] = s
    out["mapped_source"] = src
    for col in ("label", "class", "relation", "reason"):
        vals = np.full(len(out), "", dtype=object)
        for s in present:
            sel = src == s
            vals[sel] = out.loc[sel, f"{s}_{col}"].to_numpy()
        out[f"mapped_{col}"] = vals
    none = src == ""
    out.loc[none, "mapped_relation"] = "missing"
    out.loc[none, "mapped_reason"] = "no_source_gives_a_class"
    # Do the teams agree with each other on the broad class?
    teams = [s for s in TEAMS if f"{s}_class" in out.columns]
    tc = out[[f"{s}_class" for s in teams]].to_numpy()
    labelled = tc != ""
    n_lab = labelled.sum(axis=1)
    distinct = np.array([len(set(r[m])) for r, m in zip(tc, labelled)])
    out["teams_n_labelled"] = n_lab
    out["teams_agree"] = np.select([n_lab == 0, n_lab == 1, distinct == 1], ["no_team", "one_team", "all_agree"],
                                   default="disagree")
    info["mapped_order"] = present
    info["seconds"] = round(time.time() - t0, 1)
    return out, info


def readme(m: pd.DataFrame, info: dict) -> str:
    srcs = [s for s in SOURCE_NAMES + ["mapped"] if f"{s}_relation" in m.columns]
    lines = ["# `cell_mapping.tsv.gz`: what each source called every deposited cell", "",
             f"Written by `f4_cell_mapping.py` (agent F4, fast track) from `{info['cells']}`"
             f"{'' if not isinstance(info['f2'], dict) else ' and ' + info['f2']['labels']}. "
             f"{len(m):,} rows, one per cell of the seven deposits. Tab-separated, gzip, header row; read with "
             "`pd.read_csv(path, sep='\\t', dtype=str, keep_default_na=False)`. Every other F4 table "
             "(trajectories, cell accounting, transitions, Jaccard, kappa, ARI, AMI) is computed from this file "
             "and nothing else.", "",
             "**Broad classes**: " + (
                 "A13's definitive tables (`decisions/label_to_class/{panhuman_azimuth,seaad_mtg,team_labels}/"
                 "label_to_class.tsv`, `decisions/author_labels/author_labels.tsv`), read by contract C8: the deepest "
                 "label that maps to one of the twelve classes wins, and a label mapped outside the vocabulary is not "
                 "a veto (the reader moves up to its parent). Azimuth is read along its label path, MapMyCells "
                 "(custom team and F2) through the supertype, custom curated through `cell_state`, then `cell_type`, "
                 "then `cell_class`, fable5.1 through `cell_type_fine`, `cell_type`, `cell_type_coarse`. clawbio keeps "
                 "F1's class (no A13 table). The authors keep F1's class (A13 found no class that differs; checked "
                 "again here, see `a13.authors` under Provenance). `<source>_state_f1` gives each cell's state under "
                 "F1's provisional classes (a class, or the reason in brackets)."
                 if info.get("classes") == "a13" else "F1's provisional mappings (`harvest/vocab_to_class.tsv`)."),
             "",
             "## Whose labels", "",
             "- **Authors**: the deposit's labels (`authors_label` fine, `authors_label_major` where the deposit "
             "has a second level), broad class from F1 (`harmonised_class` of the ontology mapping for Tier 1).",
             "- **Ours, made without metadata**: Pan-human Azimuth (`azimuth_*`) for the four Tier 1 studies "
             "(GSE263468, GSE243292, GSE303823, GSE284141), every nucleus; F2's MapMyCells on the SEA-AD taxonomy "
             "(`f2_mmc_*`) for GSE263468, "
             + ("included." if isinstance(info["f2"], dict) else
                "**not included in this version: `mmc_gse263468/READY` did not exist when it was written**."),
             "- **For the three Tier 2 studies (GSE327289, GSE138852, GSE287652) we have no labels of our own**: "
             "their mapping is against the teams' labels only.",
             "- **Teams'**, made by pipelines that could see the sort column and the study: custom team's per-cell "
             "MapMyCells (`custom_mmc_*`, per cell, no metadata used by the classifier itself), custom curated "
             "(`custom_curated_*`, per cluster), fable5.1 curated (`fable_*`), clawbio curated (`clawbio_*`).",
             "- GSE287652's deposit gives the authors' Seurat cluster numbers only (`authors_label` is the number, "
             "no class), so every relation there is `not_comparable`.",
             "- **Primary comparison: the authors against each team, separately.** Our labels are secondary; their "
             "main use is the cells no team labels (chiefly cells a team's QC dropped), so that every cell of a "
             "paper still gets a mapping.",
             "- `mapped_source`, `mapped_label`, `mapped_class`, `mapped_relation`, `mapped_reason`: the best "
             "available label for the cell and **which source supplied it**: the first source in the order "
             f"{', '.join(info.get('mapped_order', []))} that gives the cell a class (fixed before any result was "
             "seen). `teams_agree`: whether the teams' labellings that gave the cell a class agree on it "
             "(`all_agree`, `disagree`, `one_team`, `no_team`; custom curated and custom MapMyCells count as two); "
             "`teams_n_labelled` how many did.",
             "- F2's broad class is F1's rule (subclass, the supertype deciding where it names another class), "
             "the same rule as the custom team's MapMyCells column; see `f2_class_rule` under Provenance for the "
             "number of cells the alternative (subclass only) rule would move.", "",
             "## Columns", "",
             "| Column | Meaning |", "|---|---|",
             "| `cell_key`, `study`, `library`, `donor`, `region_group`, `chemistry`, `chemistry_family`, `fraction` | "
             "From F1's table. `donor` is the library where a library pools donors (GSE138852) |",
             "| `authors_label`, `authors_label_major` | The authors' labels as deposited |",
             "| `authors_class` | Broad class (one of twelve), empty when there is none |",
             "| `authors_reason` | Empty when there is a class; otherwise `dropped_by_qc` (cell in the deposit but not "
             "in the authors' own object: GSE284141), `outside_vocabulary` (doublet, unknown, generic 'neuron'), "
             "`no_class` (a label that names no single class: cluster numbers, 'Vascular'), `no_label` |",
             "| `authors_level` | `class` or `subtype` (rule below) |",
             "| `<source>_label` | The source's finest label: Azimuth `final_level_labels`; MapMyCells supertype; custom "
             "`cell_type`; fable5.1 `cell_type_fine`; clawbio `fine_celltype` |",
             "| `<source>_label_coarse` | The next level up: MapMyCells subclass; custom `cell_class`; fable5.1 "
             "`cell_type`; clawbio `major_celltype`; empty for Azimuth (its full path is `azimuth_path`) |",
             "| `<source>_class` | Broad class, empty when the source gives none (then `<source>_reason` says why) |",
             "| `<source>_level` | `class` or `subtype` |",
             "| `<source>_relation` | `same`, `finer`, `coarser`, `different`, `not_comparable`, `missing` (below) |",
             "| `<source>_reason` | For `missing`: `dropped_by_qc` (the source had the cell and its QC or doublet step "
             "removed it), `not_in_object` (the source never had it: Azimuth not run on Tier 2, F2 not run outside "
             "GSE263468, clawbio did not load the donor), `outside_vocabulary` (a QC label, doublet, unassigned or "
             "another organ's cell type), `unplaced` (Azimuth: `Unassigned` or a label path that is not one chain), "
             "`no_class`, `no_label`. For `not_comparable`: `authors_<their reason>`, or "
             "`both_subtypes_of_<class>_no_crosswalk`. For `same`: `both_class_level` when the names differ |",
             "| `<source>_score` | Azimuth `final_level_confidence`; MapMyCells supertype bootstrap probability |",
             "| `azimuth_class_if_placed`, `azimuth_path` | Azimuth's class before the `unplaced` rule; its full label path |",
             "", "## How the relation is decided", "",
             "Without an ontology crosswalk between vocabularies, the relation is judged from the broad class and "
             "the resolution of each label. In order:", "",
             "1. The source has no class for the cell: `missing`, with the reason.",
             "2. The authors have no class for the cell: `not_comparable`, reason `authors_<reason>`.",
             "3. Different broad classes: `different`.",
             "4. Same class and the same name after normalisation (case, punctuation, a plural s): `same`.",
             "5. Same class, both labels at class level: `same` (reason `both_class_level`).",
             "6. Same class, authors at class level, source a subtype: `finer`; the reverse: `coarser`.",
             "7. Same class, both subtypes with different names: `not_comparable`, reason "
             "`both_subtypes_of_<class>_no_crosswalk` (whether, say, 'Ex1:[CUX2-SERPINE2-LAMP5]' is 'L2/3 IT' "
             "cannot be decided from the names; the trajectory tables show how the two subdivide each other).", "",
             "A label is at **class level** when its normalised name is a name of its broad class (for example "
             "'Ast', 'Astrocytes', 'OPC', 'Endothelial cell'), when it is an '..._unresolved' label, or when it is "
             "its source's only label for that class (in that study, for the authors). Otherwise it is a "
             "**subtype**. The last rule treats a label such as GSE284141's 'T cells', the authors' only lymphoid "
             "label, as class level, so a source's 'NK cell' would be called `finer` there although it is a "
             "sibling. `finer` and `coarser` are statements about resolution within a broad class, not about "
             "ontology.", "",
             "Azimuth cells marked unplaced are `missing` (reason `unplaced`) whatever class their last label "
             f"implies: rule fixed in advance (spec 6.4, rule 1). {info.get('azimuth_unplaced_with_class', 0):,} "
             "such cells carried a class; `azimuth_class_if_placed` keeps it for a sensitivity analysis.", "",
             "## Counts: relation to the authors' label, per study and source", ""]
    head = ["Study", "Source", "Cells"] + list(RELATIONS)
    rows = []
    for study, g in m.groupby("study"):
        for s in srcs:
            vc = g[f"{s}_relation"].value_counts()
            rows.append([study, s, f"{len(g):,}"] + [f"{int(vc.get(r, 0)):,}" for r in RELATIONS])
    lines += ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    lines += ["| " + " | ".join(r) + " |" for r in rows]
    lines += ["", "## Best available label: which source supplied it, and whether the teams agree", ""]
    rows = []
    for study, g in m.groupby("study"):
        ms = g["mapped_source"].replace("", "none").value_counts()
        ta = g["teams_agree"].value_counts()
        rows.append([study, f"{len(g):,}", "; ".join(f"{k} {v:,}" for k, v in ms.items()),
                     "; ".join(f"{k} {v:,}" for k, v in ta.items())])
    lines += ["| Study | Cells | Label supplied by | Teams on the broad class |", "|---|---|---|---|"]
    lines += ["| " + " | ".join(r) + " |" for r in rows]
    lines += ["", "## Reasons for `missing` and `not_comparable`", ""]
    rows = []
    for study, g in m.groupby("study"):
        for s in srcs:
            vc = g.loc[g[f"{s}_relation"].isin(("missing", "not_comparable")), f"{s}_reason"].value_counts()
            if len(vc):
                rows.append([study, s, "; ".join(f"{k} {v:,}" for k, v in vc.items())])
    lines += ["| Study | Source | Reasons |", "|---|---|---|"] + ["| " + " | ".join(r) + " |" for r in rows]
    lines += ["", "## The authors' side", ""]
    rows = []
    for study, g in m.groupby("study"):
        vc = g["authors_reason"].replace("", "has a class").value_counts()
        rows.append([study, f"{len(g):,}", "; ".join(f"{k} {v:,}" for k, v in vc.items())])
    lines += ["| Study | Cells | Authors' status |", "|---|---|---|"] + ["| " + " | ".join(r) + " |" for r in rows]
    lines += ["", "## Provenance", "", "```json", json.dumps(info, indent=2), "```", ""]
    return "\n".join(lines)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--cells", required=True)
    p.add_argument("--f2-dir", default=None)
    p.add_argument("--out", required=True)
    p.add_argument("--classes", choices=("f1", "a13"), default="f1",
                   help="f1: F1's provisional class columns; a13: A13's definitive tables read by contract C8")
    p.add_argument("--decisions", default=None, help="folder holding label_to_class/ and author_labels/ (A13)")
    args = p.parse_args(argv)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    m, info = build(args.cells, args.f2_dir, args.classes, args.decisions)
    m.to_csv(out / "cell_mapping.tsv.gz", sep="\t", index=False, compression={"method": "gzip", "compresslevel": 6})
    (out / "cell_mapping_README.md").write_text(readme(m, info))
    (out / "cell_mapping_info.json").write_text(json.dumps(info, indent=2))
    print(json.dumps(info, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
