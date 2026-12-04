"""F1 harvest: one per-cell table of every existing cell-type label for the seven Tier 1 and Tier 2 studies.

Reads only obs (h5py) of the source objects, the authors' sidecars and the Azimuth label tables.
Writes into --out-dir:
  cells.tsv.gz               one row per deposited cell (891,195), the columns of fast-track plan section 3
  vocab_to_class.tsv         every label value of every source with n_cells, broad_class, basis
  match_counts.tsv           per source and study: cells in source, matched, unmatched, deposit cells absent
  unmatched_examples.tsv     example keys of anything that did not join
  dropped_cells_profile.tsv  QC metrics of deposit cells absent from each team object vs present ones
  fraction_crosscheck.tsv    our `fraction` against each team's sort field
  pathology_crosscheck.tsv   our `pathology_group` against the custom team's ad_path_stage
  author_crosscheck.tsv      our authors' label counts against config/ingest/author_label_values.tsv,
                             and against fable5.1's author_cell_type on shared cells
  gse284141_cluster_names.tsv  cluster number -> name, by per-diagnosis cell counts
  build_summary.json
Usage: python 01_build_table.py --out-dir DIR --sources custom,authors,azimuth,fable,clawbio [--counts-dir DIR]
"""
import argparse
import gzip
import json
import os
import re
import sys
import time
from collections import Counter

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
import h5obs  # noqa: E402
import vocab as V  # noqa: E402

RES = "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results"
PREP = f"{RES}/skills_custom/TIER1n2/data_prep"
CUSTOM = f"{RES}/skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad"
FABLE = f"{RES}/fable5.1_skill/TIER1_TIER2/objects/06_annotated.h5ad"
CLAWBIO = f"{RES}/clawbio_skill/TIER1_TIER2/data/ATLAS/08_combined_counts.h5ad"
AZ = f"{RES}/azimuth_panhuman/{{g}}/{{g}}_panhuman_azimuth_labels.csv.gz"
STUDIES = ["GSE263468", "GSE243292", "GSE303823", "GSE284141", "GSE327289", "GSE138852", "GSE287652"]
TIER1 = STUDIES[:4]
EXPECTED = {"GSE263468": 424528, "GSE284141": 178406, "GSE243292": 122606, "GSE303823": 87470,
            "GSE327289": 37265, "GSE287652": 27706, "GSE138852": 13214}

REGION_GROUP = {
    "Prefrontal cortex (BA9)": "frontal", "Prefrontal cortex (DLPFC)": "frontal", "Prefrontal cortex": "frontal",
    "Frontal cortex": "frontal", "Precuneus (BA7)": "parietal", "Primary visual cortex (BA17)": "occipital",
    "Inferior temporal gyrus (BA20)": "temporal", "Entorhinal cortex": "entorhinal"}

COLUMNS = ["cell_key", "study", "library", "donor", "region", "region_group", "chemistry", "chemistry_family",
           "fraction", "pathology_group", "n_counts", "n_genes", "pct_mito",
           "author_label", "author_label_major", "author_class",
           "cus_in_final", "cus_cell_class", "cus_cell_type", "cus_class",
           "cus_mmc_class", "cus_mmc_subclass", "cus_mmc_supertype", "cus_mmc_subclass_prob",
           "cus_mmc_supertype_prob", "cus_mmc_broad",
           "fab_in_final", "fab_coarse", "fab_type", "fab_fine", "fab_cl_id", "fab_class",
           "cla_in_final", "cla_major", "cla_fine", "cla_class",
           "az_final", "az_path", "az_confidence", "az_unplaced", "az_class",
           # extras, after the contract columns
           "diagnosis", "pathology_basis", "author_in_object", "author_cluster",
           # version 2: the finest labels and the per-cell CellTypist labels the teams already stored
           "author_subcluster", "cus_cell_state",
           "cus_ct_mtg", "cus_ct_mtg_conf", "cus_ct_mtg_class", "cus_ct_pfc", "cus_ct_pfc_conf", "cus_ct_pfc_class",
           "fab_ct_mtg", "fab_ct_mtg_conf", "fab_ct_mtg_class", "fab_ct_pfc", "fab_ct_pfc_conf", "fab_ct_pfc_class",
           "cla_ct_mtg", "cla_ct_mtg_conf", "cla_ct_mtg_class", "cla_ct_pfc", "cla_ct_pfc_conf", "cla_ct_pfc_class"]
CLASS_COLUMNS = ["author_class", "cus_class", "cus_mmc_broad", "fab_class", "cla_class", "az_class",
                 "cus_ct_mtg_class", "cus_ct_pfc_class", "fab_ct_mtg_class", "fab_ct_pfc_class",
                 "cla_ct_mtg_class", "cla_ct_pfc_class"]


def conf4(x):
    return np.array(["" if v == "" else f"{float(v):.4f}" for v in x], dtype=object)


def add_ct(out, d, prefix, source, mtg_col, pfc_col):
    """Per-cell CellTypist labels as stored by a team, with confidence and broad class."""
    for tag, col, fn in [("mtg", mtg_col, V.ct_mtg), ("pfc", pfc_col, V.ct_pfc)]:
        lab = d[col].values
        out[f"{prefix}_ct_{tag}"] = lab
        out[f"{prefix}_ct_{tag}_conf"] = conf4(d[col.replace("_label", "") + "_conf"].values) \
            if col.endswith("_label") else conf4(d[col + "_conf"].values)
        out[f"{prefix}_ct_{tag}_class"] = [fn(v)[0] for v in lab]
        vocab_rows(source, col, lab, fn)


def parent_mapper(values, parents, parent_fn, parent_col):
    """Class of a finer label = class of its coarser label, where all its cells share one."""
    by = {}
    for v, p in zip(values, parents):
        by.setdefault(v, set()).add(p)

    def f(v):
        ps = sorted(by.get(v, []))
        cs = sorted({parent_fn(p)[0] for p in ps})
        if len(cs) == 1:
            return cs[0], f"class of {parent_col} for every cell with this value ({', '.join(ps[:4])}{' ...' if len(ps) > 4 else ''})"
        return "", f"cells with this value have {parent_col} of several classes: {ps}"
    return f

LOG = []


def log(msg):
    line = f"[{time.strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)
    LOG.append(line)


def tf(b):
    return np.where(b, "true", "false")


# ------------------------------------------------------------------ base: every deposited cell
def fraction_rule(study, sort_fraction):
    if study == "GSE263468":
        m = {"NeuN+ (FANS)": "neun_sorted", "All nuclei": "unsorted"}
        return m.get(sort_fraction, "UNKNOWN")
    if study == "GSE327289":
        return "depletion_sorted"
    return "unsorted"


def pathology_rule(study, braak_group, diagnosis, diagnosis_orig):
    """(group, basis). Written before any result was seen; see README."""
    bg = {"Braak 0-II": "low", "Braak III-IV": "intermediate", "Braak V-VI": "high"}
    if braak_group in bg:
        return bg[braak_group], "Braak stage"
    if study == "GSE243292":
        at = {"A-T-": "low", "A+T-": "intermediate", "A+T+": "high"}
        if diagnosis_orig in at:
            return at[diagnosis_orig], "amyloid/tau (AT) score"
    if study in ("GSE138852", "GSE284141", "GSE303823"):
        if diagnosis == "Control":
            return "low", "clinical diagnosis (control; stage assumed)"
        if diagnosis in ("AD", "DSAD", "EOAD"):
            return "high", "clinical diagnosis (AD; stage assumed)"
    return "", "none recorded"


def build_base():
    frames = []
    for g in STUDIES:
        p = f"{PREP}/{g}/{g}_prepared.h5ad"
        cols = ["study", "sample_id", "donor_id", "region", "chemistry", "sort_fraction", "diagnosis",
                "diagnosis_orig", "braak_group", "ad_path_stage", "ad_path_stage_source", "orig_barcode"]
        d = h5obs.read_obs(p, cols)
        assert set(d["study"]) == {g}, (g, set(d["study"]))
        assert len(d) == EXPECTED[g], (g, len(d))
        bad = (d.index.values != (g + "_" + d["orig_barcode"]).values).sum()
        assert bad == 0, f"{g}: {bad} obs names are not <study>_<orig_barcode>"
        d["cell_key"] = g + ":" + d["orig_barcode"]
        d["prep_order"] = np.arange(len(d))
        frames.append(d.reset_index(drop=True))
        log(f"base {g}: {len(d)} cells; obs_name == {g}_<orig_barcode> for all")
    b = pd.concat(frames, ignore_index=True)
    assert b["cell_key"].is_unique
    assert len(b) == sum(EXPECTED.values()) == 891195
    out = pd.DataFrame({"cell_key": b["cell_key"], "study": b["study"], "library": b["sample_id"],
                        "donor": b["donor_id"], "region": b["region"]})
    out["region_group"] = b["region"].map(REGION_GROUP).fillna("UNKNOWN")
    out["chemistry"] = b["chemistry"]
    out["chemistry_family"] = np.where(b["chemistry"] == "dropseq", "dropseq",
                                       np.where(b["chemistry"].str.startswith("10x"), "10x", "UNKNOWN"))
    out["fraction"] = [fraction_rule(s, f) for s, f in zip(b["study"], b["sort_fraction"])]
    pg = [pathology_rule(s, bg, dx, dxo) for s, bg, dx, dxo in
          zip(b["study"], b["braak_group"], b["diagnosis"], b["diagnosis_orig"])]
    out["pathology_group"] = [x[0] for x in pg]
    out["pathology_basis"] = [x[1] for x in pg]
    out["diagnosis"] = b["diagnosis"]
    for c in ["region_group", "chemistry_family", "fraction"]:
        assert not (out[c] == "UNKNOWN").any(), (c, out.loc[out[c] == "UNKNOWN", ["study", c]].value_counts())
    # checks
    lib_frac = out.groupby("library")["fraction"].nunique()
    assert (lib_frac == 1).all(), "a library holds more than one fraction"
    log(f"every one of {len(lib_frac)} libraries holds a single fraction")
    pc = pd.crosstab([b["study"], b["ad_path_stage"].replace("", "(empty)")],
                     out["pathology_group"].replace("", "(empty)"))
    agree = (b["ad_path_stage"].str.lower() == out["pathology_group"]).mean()
    log(f"pathology_group equals the custom team's ad_path_stage (lower case) for {agree:.6f} of cells")
    return out, b, pc


# ------------------------------------------------------------------ matching helper
MATCH_ROWS, UNMATCHED_ROWS = [], []


def match(source, keys, studies, base):
    """keys: array of cell_key strings derived from a source; studies: study per source row."""
    keys = pd.Series(keys)
    dup = int(keys.duplicated().sum())
    inbase = keys.isin(set(base["cell_key"]))
    present = base["cell_key"].isin(set(keys))
    for g in STUDIES:
        sm = (np.asarray(studies) == g)
        n_src = int(sm.sum())
        n_dep = int((base["study"] == g).sum())
        if n_src == 0 and source not in ("custom", "fable", "clawbio", "authors"):
            continue
        n_m = int((sm & inbase.values).sum())
        n_um = n_src - n_m
        n_abs = int(((base["study"] == g) & ~present).sum())
        MATCH_ROWS.append(dict(source=source, study=g, n_deposit=n_dep, n_source=n_src, n_matched=n_m,
                               n_source_unmatched=n_um, n_deposit_not_in_source=n_abs,
                               pct_deposit_covered=round(100 * n_m / n_dep, 3) if n_dep else None,
                               duplicate_keys_in_source=dup))
        if n_um:
            ex = keys[sm & ~inbase.values].head(10).tolist()
            for e in ex:
                UNMATCHED_ROWS.append(dict(source=source, study=g, key=e))
    unmatched_other = int((~np.isin(np.asarray(studies), STUDIES)).sum())
    if unmatched_other:
        log(f"WARNING {source}: {unmatched_other} rows from studies outside the seven")
    log(f"{source}: {len(keys)} rows, {int(inbase.sum())} matched, {int((~inbase).sum())} unmatched, {dup} duplicate keys")
    return inbase.values


def strip_prefix(names, studies, sep):
    names = np.asarray(names, dtype=object)
    studies = np.asarray(studies, dtype=object)
    out = np.empty(len(names), dtype=object)
    bad = 0
    for i, (n, s) in enumerate(zip(names, studies)):
        p = s + sep
        if n.startswith(p):
            out[i] = s + ":" + n[len(p):]
        else:
            out[i] = s + ":" + n
            bad += 1
    return out, bad


# ------------------------------------------------------------------ sources
VOCAB_ROWS = []


def vocab_rows(source, column, values, mapper, note_fn=None):
    cnt = Counter(values)
    for v, n in sorted(cnt.items(), key=lambda kv: -kv[1]):
        c, basis = mapper(v)
        VOCAB_ROWS.append(dict(source=source, column=column, value=v, n_cells=n, broad_class=c, basis=basis))


def load_top4(ref_dir):
    t = pd.read_csv(f"{ref_dir}/cell_types_top4_with_cl.tsv", sep="\t", keep_default_na=False, dtype=str)
    top4 = {(r.gse, r.cell_type_label): r.harmonised_class for r in t.itertuples()}
    return t, top4


def gse284141_names(sidecar, base, ref_dir):
    """Map seurat cluster numbers to the authors' cluster names by per-diagnosis cell counts."""
    t = pd.read_csv(f"{ref_dir}/cell_types_top4.tsv", sep="\t", keep_default_na=False, dtype=str)
    t = t[(t.gse == "GSE284141") & (t.level == "cluster")]
    rx = re.compile(r"HA (\d+) / EOAD (\d+) / DSAD (\d+)")
    fp = {}
    for r in t.itertuples():
        m = rx.search(r.n_basis)
        fp.setdefault((int(m.group(1)), int(m.group(2)), int(m.group(3))), []).append((r.cell_type_label, r.parent_class))
    tm = pd.read_csv(f"{ref_dir}/cell_types_top4.tsv", sep="\t", keep_default_na=False, dtype=str)
    major_labels = tm[(tm.gse == "GSE284141") & (tm.level == "major")].cell_type_label.tolist()
    dx = base.set_index("cell_key").loc[sidecar["cell_key"], "diagnosis"].values
    s = sidecar.assign(dx=dx)
    s = s[s["in_author_object"] == "True"]
    rows, mapping = [], {}
    for cl, grp in s.groupby("seurat_clusters"):
        c = Counter(grp["dx"])
        trip = (c.get("Control", 0), c.get("EOAD", 0), c.get("DSAD", 0))
        cand = fp.get(trip, [])
        status = "exact" if len(cand) == 1 else ("ambiguous" if cand else "no match")
        name, parent = (cand[0] if len(cand) == 1 else ("", ""))
        major = next((m for m in major_labels if parent and m.startswith(parent)), "")
        if name:
            mapping[cl] = (name, major)
        rows.append(dict(seurat_cluster=cl, n_cells=len(grp), HA=trip[0], EOAD=trip[1], DSAD=trip[2],
                         name=name, major=major, status=status))
    tab = pd.DataFrame(rows)
    log(f"GSE284141 clusters: {len(tab)}; matched exactly by (HA, EOAD, DSAD) counts: {(tab.status == 'exact').sum()}")
    return mapping, tab


def load_authors(base, ref_dir, top4):
    cfg = {"GSE263468": ("author_annotation", "Major_celltypes"),
           "GSE243292": ("final_celltype", None), "GSE303823": ("cell.type", None),
           "GSE284141": (None, None), "GSE327289": ("CellTypeFinalAll", "MajorCellType"),
           "GSE138852": ("oupSample.cellType", None), "GSE287652": (None, None)}
    parts, keys_all, studies_all, side_counts = [], [], [], []
    tab284 = None
    for g in STUDIES:
        sc = pd.read_csv(f"{PREP}/{g}/author_labels_sidecar_NOT_USED.csv.gz", index_col=0, dtype=str,
                         keep_default_na=False)
        keys, bad = strip_prefix(sc.index.values, [g] * len(sc), "_")
        assert bad == 0, (g, bad)
        sc["cell_key"] = keys
        keys_all.extend(keys)
        studies_all.extend([g] * len(sc))
        for col in sc.columns:
            if col == "cell_key":
                continue
            for v, n in Counter(sc[col]).items():
                side_counts.append(dict(accession=g, column=col, value=v, n_cells_ours=n))
        lab, maj = cfg[g]
        p = pd.DataFrame({"cell_key": sc["cell_key"]})
        p["author_in_object"] = "true"
        p["author_cluster"] = ""
        p["author_subcluster"] = sc["oupSample.subclustID"].values if g == "GSE138852" else ""
        if g == "GSE138852":
            vocab_rows("authors", f"{g}:oupSample.subclustID", sc["oupSample.subclustID"],
                       parent_mapper(sc["oupSample.subclustID"], sc["oupSample.cellType"],
                                     lambda v: V.author_label_class(g, "oupSample.cellType", v, top4),
                                     "oupSample.cellType"))
        if g == "GSE284141":
            mapping, tab284 = gse284141_names(sc, base, ref_dir)
            inobj = sc["in_author_object"] == "True"
            p["author_in_object"] = tf(inobj.values)
            p["author_cluster"] = np.where(inobj, sc["seurat_clusters"], "")
            p["author_label"] = [mapping.get(c, ("UNNAMED_" + c, ""))[0] if i else "" for c, i in zip(sc["seurat_clusters"], inobj)]
            p["author_label_major"] = [mapping.get(c, ("", ""))[1] if i else "" for c, i in zip(sc["seurat_clusters"], inobj)]
            labcol, majcol = "cluster_name", "major_name"
        elif g == "GSE287652":
            p["author_cluster"] = sc["seurat_clusters"].values
            p["author_label"] = sc["seurat_clusters"].values
            p["author_label_major"] = ""
            labcol, majcol = "seurat_clusters", None
        else:
            p["author_label"] = sc[lab].values
            p["author_label_major"] = sc[maj].values if maj else sc[lab].values
            labcol, majcol = lab, maj
        # classes
        if g == "GSE287652":
            p["author_class"] = ""
            vocab_rows("authors", f"{g}:seurat_clusters", p["author_label"],
                       lambda v: ("", "cluster number only; the deposit names no cell types"))
        else:
            fine_map = {v: V.author_label_class(g, labcol if g != "GSE284141" else "cluster_name", v, top4)
                        for v in set(p["author_label"])}
            maj_map = {v: V.author_label_class(g, majcol if majcol else labcol, v, top4) for v in set(p["author_label_major"])}
            if g == "GSE284141":
                maj_map = {v: V.author_label_class(g, "major_name", v, top4) for v in set(p["author_label_major"])}
            cls = []
            for f, m in zip(p["author_label"], p["author_label_major"]):
                if f == "" and m == "":
                    cls.append("")
                    continue
                c = fine_map[f][0]
                if c == V.GENERIC:
                    c = maj_map[m][0]
                    if c == V.GENERIC:
                        c = V.OUT
                cls.append(c)
            p["author_class"] = cls
            vocab_rows("authors", f"{g}:{labcol}" if g != "GSE284141" else f"{g}:seurat_clusters->cluster name",
                       [v for v in p["author_label"] if v != ""], lambda v: fine_map[v])
            if majcol or g == "GSE284141":
                vocab_rows("authors", f"{g}:{majcol}" if g != "GSE284141" else f"{g}:cluster name->major class",
                           [v for v in p["author_label_major"] if v != ""], lambda v: maj_map[v])
        parts.append(p)
        log(f"authors {g}: {len(sc)} rows; label column {labcol!r}, major {majcol!r}")
    a = pd.concat(parts, ignore_index=True)
    inb = match("authors", np.array(keys_all, dtype=object), studies_all, base)
    return a[inb], pd.DataFrame(side_counts), tab284


def load_custom(base):
    cols = ["study", "orig_barcode", "cell_class", "cell_type", "mmc_class", "mmc_subclass", "mmc_supertype",
            "mmc_subclass_prob", "mmc_supertype_prob", "sort_fraction", "cell_state",
            "celltypist_Adult_Human_MTG_label", "celltypist_Adult_Human_MTG_conf",
            "celltypist_Adult_Human_PrefrontalCortex_label", "celltypist_Adult_Human_PrefrontalCortex_conf"]
    d = h5obs.read_obs(CUSTOM, cols)
    bad = (d.index.values != (d["study"] + "_" + d["orig_barcode"]).values).sum()
    log(f"custom: {len(d)} cells; obs names not <study>_<orig_barcode>: {bad}")
    d["cell_key"] = d["study"] + ":" + d["orig_barcode"]
    inb = match("custom", d["cell_key"].values, d["study"].values, base)
    vocab_rows("custom", "cell_type", d["cell_type"], V.cus_cell_type)
    vocab_rows("custom", "cell_class", d["cell_class"], lambda v: V.CUS_CELL_CLASS.get(v, ("UNMAPPED", "no rule")))
    vocab_rows("custom", "mmc_class", d["mmc_class"], lambda v: V.MMC_CLASS.get(v, ("UNMAPPED", "no rule")))
    vocab_rows("custom", "mmc_subclass", d["mmc_subclass"], V.seaad_subclass)
    sub_of = d.groupby("mmc_supertype")["mmc_subclass"].agg(lambda s: Counter(s).most_common(1)[0][0]).to_dict()
    vocab_rows("custom", "mmc_supertype", d["mmc_supertype"], lambda v: V.seaad_supertype(v, sub_of.get(v, "")))
    st = {}
    for sup, sub in set(zip(d["mmc_supertype"], d["mmc_subclass"])):
        st[(sup, sub)] = V.seaad_supertype(sup, sub)[0]
    out = pd.DataFrame({"cell_key": d["cell_key"].values,
                        "cus_cell_class": d["cell_class"].values, "cus_cell_type": d["cell_type"].values,
                        "cus_class": [V.cus_cell_type(v)[0] for v in d["cell_type"]],
                        "cus_mmc_class": d["mmc_class"].values, "cus_mmc_subclass": d["mmc_subclass"].values,
                        "cus_mmc_supertype": d["mmc_supertype"].values,
                        "cus_mmc_subclass_prob": d["mmc_subclass_prob"].values,
                        "cus_mmc_supertype_prob": d["mmc_supertype_prob"].values,
                        "cus_mmc_broad": [st[(a, b)] for a, b in zip(d["mmc_supertype"], d["mmc_subclass"])],
                        "_cus_sort": d["sort_fraction"].values})
    out["cus_cell_state"] = d["cell_state"].values
    vocab_rows("custom", "cell_state", d["cell_state"],
               parent_mapper(d["cell_state"], d["cell_type"], V.cus_cell_type, "cell_type"))
    add_ct(out, d, "cus", "custom", "celltypist_Adult_Human_MTG_label", "celltypist_Adult_Human_PrefrontalCortex_label")
    return out[inb]


def load_fable(base):
    cols = ["study", "cell_type_coarse", "cell_type", "cell_type_fine", "cell_type_ontology_id", "sort_fraction",
            "author_cell_type", "ct_Adult_Human_MTG", "ct_Adult_Human_MTG_conf",
            "ct_Adult_Human_PrefrontalCortex", "ct_Adult_Human_PrefrontalCortex_conf"]
    d = h5obs.read_obs(FABLE, cols)
    keys, bad = strip_prefix(d.index.values, d["study"].values, ":")
    log(f"fable: {len(d)} cells; obs names not <study>:<barcode>: {bad}")
    inb = match("fable", keys, d["study"].values, base)
    vocab_rows("fable", "cell_type_coarse", d["cell_type_coarse"], V.fab_label)
    vocab_rows("fable", "cell_type", d["cell_type"], V.fab_label)
    vocab_rows("fable", "cell_type_fine", d["cell_type_fine"], V.fab_label)
    out = pd.DataFrame({"cell_key": keys, "fab_coarse": d["cell_type_coarse"].values, "fab_type": d["cell_type"].values,
                        "fab_fine": d["cell_type_fine"].values, "fab_cl_id": d["cell_type_ontology_id"].values,
                        "fab_class": [V.fab_label(v)[0] for v in d["cell_type_fine"]],
                        "_fab_sort": d["sort_fraction"].values, "_fab_author": d["author_cell_type"].values})
    add_ct(out, d, "fab", "fable", "ct_Adult_Human_MTG", "ct_Adult_Human_PrefrontalCortex")
    # consistency of the fine-derived class with the coarse label's class
    cc = np.array([V.fab_label(v)[0] for v in d["cell_type_coarse"]])
    dis = (cc != out["fab_class"].values).sum()
    log(f"fable: class from cell_type_fine differs from class of cell_type_coarse in {dis} cells")
    return out[inb]


def load_clawbio(base):
    cols = ["dataset", "major_celltype", "fine_celltype", "meta_sort", "diagnosis_harmonised",
            "ct_mtg_label", "ct_mtg_conf", "ct_pfc_label", "ct_pfc_conf"]
    d = h5obs.read_obs(CLAWBIO, cols)
    keys, bad = strip_prefix(d.index.values, d["dataset"].values, ":")
    log(f"clawbio: {len(d)} cells; obs names not <study>:<barcode>: {bad}")
    inb = match("clawbio", keys, d["dataset"].values, base)
    vocab_rows("clawbio", "major_celltype", d["major_celltype"], lambda v: V.CLA_MAJOR.get(v, ("UNMAPPED", "no rule")))
    maj_of = d.groupby("fine_celltype")["major_celltype"].agg(lambda s: sorted(set(s))).to_dict()

    def fine_map(v):
        ms = maj_of.get(v, [])
        if len(ms) == 1:
            return V.CLA_MAJOR.get(ms[0], ("UNMAPPED", ""))[0], f"cla_class comes from cla_major; every cell with this fine label has major {ms[0]!r}"
        return "", f"cla_class comes from cla_major; this fine label occurs under majors {ms}"
    vocab_rows("clawbio", "fine_celltype", d["fine_celltype"], fine_map)
    out = pd.DataFrame({"cell_key": keys, "cla_major": d["major_celltype"].values, "cla_fine": d["fine_celltype"].values,
                        "cla_class": [V.CLA_MAJOR.get(v, ("UNMAPPED", ""))[0] for v in d["major_celltype"]],
                        "_cla_sort": d["meta_sort"].values, "_cla_dx": d["diagnosis_harmonised"].values})
    add_ct(out, d, "cla", "clawbio", "ct_mtg_label", "ct_pfc_label")
    return out[inb]


def load_azimuth(base):
    lv = [f"level_{i}_labels" for i in range(1, 9)]
    cols = ["cell_id", "final_level_labels", "full_hierarchical_labels", "final_level_confidence",
            "full_consistent_hierarchy", "label_status", "n_counts", "n_genes_detected"] + lv
    frames = []
    for g in TIER1:
        d = pd.read_csv(AZ.format(g=g), usecols=cols, dtype=str, keep_default_na=False)
        d["study"] = g
        frames.append(d)
        log(f"azimuth {g}: {len(d)} rows")
    d = pd.concat(frames, ignore_index=True)
    keys = d["cell_id"].values
    inb = match("azimuth", keys, d["study"].values, base)
    L = d[lv].values
    cls = [V.az_cell_class(list(r)) for r in L]
    chain = ["|".join([x for x in r if x not in ("NA", "")]) for r in L]
    same_path = (np.array(chain, dtype=object) == d["full_hierarchical_labels"].values).mean()
    log(f"azimuth: full_hierarchical_labels equals the joined level_k labels for {same_path:.6f} of cells")
    unplaced = ((d["final_level_labels"] == "Unassigned") | (d["level_1_labels"] == "Unassigned")
                | (d["label_status"] == "model_unassigned") | (d["full_consistent_hierarchy"] != "True"))
    for i, c in enumerate(lv):
        vocab_rows("azimuth", c, d[c], V.az_label)
    vocab_rows("azimuth", "level path -> az_class", chain, lambda v: (V.az_cell_class(v.split("|")), "deepest level that names a class (or is outside the vocabulary); outside_vocabulary if none"))
    out = pd.DataFrame({"cell_key": keys, "az_final": d["final_level_labels"].values,
                        "az_path": d["full_hierarchical_labels"].values,
                        "az_confidence": d["final_level_confidence"].values,
                        "az_unplaced": tf(unplaced.values), "az_class": cls,
                        "_az_n_counts": d["n_counts"].values, "_az_n_genes": d["n_genes_detected"].values})
    return out[inb]


# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--ref-dir", required=True)
    ap.add_argument("--sources", default="custom,authors,azimuth,fable,clawbio")
    ap.add_argument("--counts-dir", default="")
    a = ap.parse_args()
    t0 = time.time()
    os.makedirs(a.out_dir, exist_ok=True)
    srcs = a.sources.split(",")
    base, braw, pc = build_base()
    pc.to_csv(f"{a.out_dir}/pathology_crosscheck.tsv", sep="\t")
    t = base.copy()
    for c in COLUMNS:
        if c not in t.columns:
            t[c] = ""
    t["cus_in_final"] = "false"
    t["fab_in_final"] = "false"
    t["cla_in_final"] = "false"
    t = t.set_index("cell_key", drop=False)

    def put(df, flag=None):
        pos = t.index.get_indexer(df["cell_key"].values)
        assert (pos >= 0).all()
        for c in df.columns:
            if c == "cell_key":
                continue
            arr = t[c].values.astype(object).copy() if c in t.columns else np.full(len(t), "", dtype=object)
            arr[pos] = df[c].values
            t[c] = arr
        if flag:
            arr = t[flag].values.astype(object).copy()
            arr[pos] = "true"
            t[flag] = arr

    top4_tab, top4 = load_top4(a.ref_dir)
    summary = {"sources": srcs, "inputs": {"prepared": PREP, "custom": CUSTOM, "fable": FABLE, "clawbio": CLAWBIO,
                                           "azimuth": AZ}}
    if "authors" in srcs:
        au, side_counts, tab284 = load_authors(braw.assign(cell_key=base["cell_key"].values), a.ref_dir, top4)
        put(au)
        tab284.to_csv(f"{a.out_dir}/gse284141_cluster_names.tsv", sep="\t", index=False)
        ing = pd.read_csv(f"{a.ref_dir}/author_label_values.tsv", sep="\t", dtype=str, keep_default_na=False)
        ing["n_cells"] = ing["n_cells"].astype(int)
        side_counts["value"] = side_counts["value"].astype(str)
        cmp_ = ing.merge(side_counts, on=["accession", "column", "value"], how="outer")
        cmp_["agree"] = cmp_["n_cells"].fillna(-1).astype(int) == cmp_["n_cells_ours"].fillna(-2).astype(int)
        cmp_.to_csv(f"{a.out_dir}/author_crosscheck_ingest.tsv", sep="\t", index=False)
        log(f"authors vs ingest table: {int(cmp_['agree'].sum())} of {len(cmp_)} (accession, column, value) rows agree")
    if "custom" in srcs:
        put(load_custom(base), "cus_in_final")
    if "fable" in srcs:
        put(load_fable(base), "fab_in_final")
    if "clawbio" in srcs:
        put(load_clawbio(base), "cla_in_final")
    if "azimuth" in srcs:
        put(load_azimuth(base))
    # counts
    have_counts = False
    if a.counts_dir:
        cs = []
        for g in STUDIES:
            f = f"{a.counts_dir}/{g}_counts.tsv.gz"
            if os.path.exists(f):
                cs.append(pd.read_csv(f, sep="\t", dtype=str, keep_default_na=False))
        if len(cs) == len(STUDIES):
            c = pd.concat(cs, ignore_index=True)
            assert c["cell_key"].is_unique and len(c) == len(t)
            assert c["cell_key"].isin(t.index).all()
            put(c)
            have_counts = True
            log("counts: all seven studies added")
        else:
            log(f"counts: only {len(cs)} of 7 studies available; columns left empty")
    summary["counts_included"] = have_counts

    # ---------------- cross-checks
    rows = []
    for src, col, flag in [("custom", "_cus_sort", "cus_in_final"), ("fable", "_fab_sort", "fab_in_final"),
                           ("clawbio", "_cla_sort", "cla_in_final")]:
        if col in t.columns:
            m = t[t[flag] == "true"]
            ct = m.groupby(["study", "fraction", col]).size().reset_index(name="n_cells")
            ct.insert(0, "source", src)
            ct = ct.rename(columns={col: "team_sort_value"})
            rows.append(ct)
    if rows:
        fc = pd.concat(rows, ignore_index=True)
        fc.to_csv(f"{a.out_dir}/fraction_crosscheck.tsv", sep="\t", index=False)
    if "_fab_author" in t.columns and "authors" in srcs:
        m = t[(t["fab_in_final"] == "true")]
        ok = m["_fab_author"] != ""
        eq = (m.loc[ok, "_fab_author"] == m.loc[ok, "author_label"]) | (m.loc[ok, "_fab_author"] == m.loc[ok, "author_label_major"])
        fa = m.loc[ok].assign(eq=eq.values).groupby("study")["eq"].agg(["size", "sum"]).reset_index()
        fa.columns = ["study", "n_cells_fable_has_author_label", "n_equal_to_our_author_label_or_major"]
        fa.to_csv(f"{a.out_dir}/author_crosscheck_fable.tsv", sep="\t", index=False)
        log("authors vs fable author_cell_type: " + "; ".join(f"{r.study} {r.n_equal_to_our_author_label_or_major}/{r.n_cells_fable_has_author_label}" for r in fa.itertuples()))

    # dropped-cell profile
    if have_counts:
        nc = pd.to_numeric(t["n_counts"], errors="coerce")
        ng = pd.to_numeric(t["n_genes"], errors="coerce")
        pm = pd.to_numeric(t["pct_mito"].replace("", np.nan), errors="coerce")
        msrc = "our counts"
    else:
        nc = pd.to_numeric(t.get("_az_n_counts", pd.Series("", index=t.index)).replace("", np.nan), errors="coerce")
        ng = pd.to_numeric(t.get("_az_n_genes", pd.Series("", index=t.index)).replace("", np.nan), errors="coerce")
        pm = pd.Series(np.nan, index=t.index)
        msrc = "Azimuth run's n_counts / n_genes_detected (Tier 1 only)"
    prof = []
    # the custom team's stated QC rule, approximated on our counts: floors, 5% mitochondrial (we count 13 genes,
    # the team counted every MT- gene, so ours is the more lenient), per-library 99.5th percentile of counts/genes
    gfloor = np.where(t["study"] == "GSE138852", 200, 300)
    cfloor = np.where(t["study"] == "GSE138852", 400, 500)
    q_c = nc.groupby(t["library"].values).transform(lambda s: s.quantile(0.995)).values
    q_g = ng.groupby(t["library"].values).transform(lambda s: s.quantile(0.995)).values
    fail_rule = ((ng.values < gfloor) | (nc.values < cfloor) | (np.nan_to_num(pm.values) > 5)
                 | (nc.values > q_c) | (ng.values > q_g))
    for flag in ["cus_in_final", "fab_in_final", "cla_in_final"]:
        for g in STUDIES:
            sm = (t["study"] == g).values
            for state in ["false", "true"]:
                mm = sm & (t[flag] == state).values
                if mm.sum() == 0:
                    continue
                r = dict(source_flag=flag, study=g, in_object=state, n_cells=int(mm.sum()),
                         median_n_counts=float(np.nanmedian(nc[mm])) if np.isfinite(nc[mm]).any() else None,
                         median_n_genes=float(np.nanmedian(ng[mm])) if np.isfinite(ng[mm]).any() else None,
                         median_pct_mito=float(np.nanmedian(pm[mm])) if np.isfinite(pm[mm]).any() else None,
                         frac_genes_lt_300=float(np.mean(ng[mm] < 300)) if np.isfinite(ng[mm]).any() else None,
                         frac_counts_lt_500=float(np.mean(nc[mm] < 500)) if np.isfinite(nc[mm]).any() else None,
                         frac_mito_gt_5=float(np.nanmean(pm[mm] > 5)) if np.isfinite(pm[mm]).any() else None,
                         frac_fail_custom_stated_rule=float(np.mean(fail_rule[mm])),
                         metrics_from=msrc)
                if flag == "cla_in_final":
                    r["diagnoses"] = "; ".join(f"{k}:{v}" for k, v in Counter(t.loc[mm, "diagnosis"]).most_common())
                prof.append(r)
    pd.DataFrame(prof).to_csv(f"{a.out_dir}/dropped_cells_profile.tsv", sep="\t", index=False)

    # ---------------- vocab table
    vt = pd.DataFrame(VOCAB_ROWS)
    vt.to_csv(f"{a.out_dir}/vocab_to_class.tsv", sep="\t", index=False)
    unm = vt[vt["broad_class"] == "UNMAPPED"]
    log(f"vocab rows: {len(vt)}; UNMAPPED values: {len(unm)}")
    for r in unm.itertuples():
        log(f"  UNMAPPED {r.source} {r.column} {r.value!r} n={r.n_cells}")

    # ---------------- checks on the table
    t = t.reset_index(drop=True)
    checks = {}
    checks["rows"] = int(len(t))
    checks["rows_ok"] = len(t) == 891195
    checks["unique_keys"] = bool(t["cell_key"].is_unique)
    allowed = set(V.CLASSES) | {V.OUT, ""}
    for c in CLASS_COLUMNS:
        bad = sorted(set(t[c]) - allowed)
        checks[f"{c}_values_ok"] = not bad
        if bad:
            log(f"CHECK FAIL {c} has values {bad}")
    for flag, lab in [("cus_in_final", "cus_cell_type"), ("fab_in_final", "fab_fine"), ("cla_in_final", "cla_major")]:
        checks[f"{flag}_equals_label_present"] = bool(((t[flag] == "true") == (t[lab] != "")).all())
    checks["az_present_equals_tier1"] = bool(((t["az_final"] != "") == t["study"].isin(TIER1)).all())
    checks["fraction_counts"] = t.groupby(["study", "fraction"]).size().to_dict()
    checks["fraction_counts"] = {f"{k[0]}|{k[1]}": int(v) for k, v in checks["fraction_counts"].items()}
    summary["checks"] = checks
    summary["class_counts"] = {c: {k: int(v) for k, v in Counter(t[c]).items()} for c in CLASS_COLUMNS}
    pd.DataFrame(MATCH_ROWS).to_csv(f"{a.out_dir}/match_counts.tsv", sep="\t", index=False)
    pd.DataFrame(UNMATCHED_ROWS, columns=["source", "study", "key"]).to_csv(
        f"{a.out_dir}/unmatched_examples.tsv", sep="\t", index=False)

    # ---------------- write
    order = {g: i for i, g in enumerate(STUDIES)}
    t = t.assign(_o=t["study"].map(order)).sort_values("_o", kind="stable")
    tmp = f"{a.out_dir}/cells.tsv.gz.tmp"
    t[COLUMNS].to_csv(tmp, sep="\t", index=False, compression={"method": "gzip", "compresslevel": 4})
    os.replace(tmp, f"{a.out_dir}/cells.tsv.gz")
    # read the written file back the way users will, and compare with what was meant to be written
    rb = pd.read_csv(f"{a.out_dir}/cells.tsv.gz", sep="\t", dtype=str, keep_default_na=False)
    want = t[COLUMNS].reset_index(drop=True).astype(str)
    checks["readback_shape_ok"] = rb.shape == want.shape
    checks["readback_columns_ok"] = list(rb.columns) == COLUMNS
    checks["readback_identical"] = bool(rb.shape == want.shape and (rb.values == want.values).all())
    for flag in ["cus_in_final", "fab_in_final", "cla_in_final", "author_in_object"]:
        checks[f"readback_{flag}_boolean"] = set(rb[flag]) <= {"true", "false"}
    checks["readback_az_unplaced_values"] = sorted(set(rb["az_unplaced"]))
    log("readback: " + ", ".join(f"{k}={v}" for k, v in checks.items() if k.startswith("readback")))
    summary["checks"] = checks
    summary["all_checks_pass"] = all(v is True for k, v in checks.items()
                                     if isinstance(v, bool))
    log(f"all boolean checks pass: {summary['all_checks_pass']}")
    summary["columns"] = COLUMNS
    summary["seconds"] = round(time.time() - t0, 1)
    summary["log"] = LOG
    with open(f"{a.out_dir}/build_summary.json", "w") as fh:
        json.dump(summary, fh, indent=2, default=str)
    log(f"wrote {a.out_dir}/cells.tsv.gz ({len(t)} rows, {len(COLUMNS)} columns) in {summary['seconds']} s")


if __name__ == "__main__":
    main()
