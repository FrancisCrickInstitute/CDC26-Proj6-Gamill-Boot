"""Loading F1's harvested table and turning each labelling into one category per cell (agent F3).

The rules are those of THRESHOLDS.md sections 1 to 3. Every cell of every labelling ends in exactly
one category: a broad class, `outside_vocabulary`, `unplaced`, `empty_label` or `not_in_object`.
Unexpected values are counted in `warnings`, never dropped.
"""

from __future__ import annotations

import gzip
import os

import numpy as np
import pandas as pd

BROAD = ["excitatory_neuron", "inhibitory_neuron", "astrocyte", "oligodendrocyte",
         "oligodendrocyte_precursor", "microglia", "other_myeloid", "lymphoid", "endothelial",
         "mural", "fibroblast", "ependymal"]
NEURON = ["excitatory_neuron", "inhibitory_neuron"]
OTHER_CATS = ["outside_vocabulary", "unplaced", "empty_label", "not_in_object"]
CATEGORIES = BROAD + OTHER_CATS

# Target sets (THRESHOLDS.md section 1)
TARGET = {
    "GSE263468": NEURON,
    "GSE327289": ["endothelial", "mural", "fibroblast", "other_myeloid", "lymphoid"],
}
TARGET_SECONDARY = {
    "GSE327289": ["endothelial", "mural", "fibroblast", "other_myeloid", "lymphoid", "microglia"],
}

# Labellings (THRESHOLDS.md section 2). source groups variants of one labelling.
AZ_THRESHOLDS = {"az": 0.5, "az_raw": None, "az_c0.3": 0.3, "az_c0.7": 0.7}
LABELLINGS = {
    "az": dict(source="az", blind=True, cls="az_class", final=None),
    "az_raw": dict(source="az", blind=True, cls="az_class", final=None),
    "az_c0.3": dict(source="az", blind=True, cls="az_class", final=None),
    "az_c0.7": dict(source="az", blind=True, cls="az_class", final=None),
    "cus_mmc": dict(source="cus_mmc", blind=True, cls="cus_mmc_broad", final="cus_in_final"),
    "f2_mmc": dict(source="f2_mmc", blind=True, cls="mmc_broad", final=None),
    "cus": dict(source="cus", blind=False, cls="cus_class", final="cus_in_final"),
    "fab": dict(source="fab", blind=False, cls="fab_class", final="fab_in_final"),
    "cla": dict(source="cla", blind=False, cls="cla_class", final="cla_in_final"),
    "author": dict(source="author", blind=False, cls="author_class", final=None),
}
# The teams' per-cell CellTypist labels (THRESHOLDS.md section 12): analysed as labellings, never used as the
# "other labelling" of rule 4 or of the agreement table; their own team's labels are excluded from their rule 4.
_TEAM_PARTS = {"cus": ("cus", "cus_mmc"), "fab": ("fab",), "cla": ("cla",)}
for _t, _p in _TEAM_PARTS.items():
    for _m in ("mtg", "pfc"):
        LABELLINGS[f"{_t}_ct_{_m}"] = dict(source=f"{_t}_ct_{_m}", blind=True, ct=True, cls=f"{_t}_ct_{_m}_class",
                                          final=f"{_t}_in_final", parts=_p + (f"{_t}_ct_{_m}",))
# Rows of vocab_to_class.tsv that hold each labelling's vocabulary, as F1's 01_build_table.py writes them:
# (source, list of `column` values; None = every row of that source). F2 uses the same SEA-AD taxonomy as the
# custom team's MapMyCells run, so its vocabulary is read from the custom team's mmc_subclass rows.
VOCAB_COLUMNS = {
    "az": ("azimuth", ["level path -> az_class"]),
    "cus_mmc": ("custom", ["mmc_subclass"]),
    "f2_mmc": ("custom", ["mmc_subclass"]),
    "cus": ("custom", ["cell_type"]),
    "fab": ("fable", None),
    "cla": ("clawbio", ["major_celltype"]),
    "author": ("authors", None),
}

BASE_COLS = ["cell_key", "study", "library", "donor", "region", "region_group", "chemistry",
             "chemistry_family", "fraction", "n_counts", "n_genes", "pct_mito"]
LABEL_COLS = ["author_label", "author_class", "cus_in_final", "cus_class", "cus_mmc_broad",
              "cus_mmc_subclass", "cus_mmc_subclass_prob", "fab_in_final", "fab_class", "cla_in_final",
              "cla_class", "az_final", "az_confidence", "az_unplaced", "az_class",
              "cus_ct_mtg_class", "cus_ct_pfc_class", "fab_ct_mtg_class", "fab_ct_pfc_class", "cla_ct_mtg_class",
              "cla_ct_pfc_class"]


def read_header(path: str) -> list[str]:
    opener = gzip.open if path.endswith(".gz") else open
    with opener(path, "rt") as fh:
        return fh.readline().rstrip("\n").split("\t")


def load_cells(path: str, studies=None, chunksize: int = 200_000,
               mito_scale: str = "auto") -> tuple[pd.DataFrame, list[str]]:
    """Read the needed columns as strings (keep_default_na=False); keep rows of `studies`.

    pct_mito is converted to percent. mito_scale: 'percent', 'fraction', or 'auto' (fraction when
    no value exceeds 1); the decision is stored in df.attrs['mito_scale'].
    """
    header = read_header(path)
    missing_base = [c for c in BASE_COLS if c not in header]
    if missing_base:
        raise SystemExit(f"cells table lacks required columns: {missing_base}")
    use = [c for c in BASE_COLS + LABEL_COLS if c in header]
    absent = [c for c in LABEL_COLS if c not in header]
    parts = []
    for chunk in pd.read_csv(path, sep="\t", usecols=use, dtype=str, keep_default_na=False,
                             chunksize=chunksize):
        if studies is not None:
            chunk = chunk[chunk["study"].isin(studies)]
        parts.append(chunk)
    df = pd.concat(parts, ignore_index=True)
    for c in absent:
        df[c] = ""
    for c in ["n_counts", "n_genes", "pct_mito", "az_confidence", "cus_mmc_subclass_prob"]:
        df[c] = pd.to_numeric(df[c].replace("", np.nan), errors="coerce")
    mx = float(np.nanmax(df["pct_mito"].to_numpy())) if df["pct_mito"].notna().any() else float("nan")
    scale = mito_scale if mito_scale != "auto" else ("fraction" if mx <= 1.0 else "percent")
    if scale == "fraction":
        df["pct_mito"] = df["pct_mito"] * 100.0
    df.attrs["mito_scale"] = f"{scale} (requested {mito_scale}; max raw value {mx:.4g})"
    for c in ["study", "library", "donor", "region", "region_group", "chemistry", "chemistry_family",
              "fraction"]:
        df[c] = df[c].astype("category")
    return df, absent


def attach_f2(df: pd.DataFrame, path: str | None) -> tuple[pd.DataFrame, dict]:
    """Left-join F2's labels (cell_key, mmc_broad) if the file exists; report coverage."""
    info = {"f2_path": path, "f2_present": False, "f2_rows": 0, "f2_matched": 0}
    df["mmc_broad"] = ""
    df["f2_in"] = False
    if not path or not os.path.exists(path):
        return df, info
    f2 = pd.read_csv(path, sep="\t", dtype=str, keep_default_na=False,
                     usecols=lambda c: c in ("cell_key", "mmc_broad", "mmc_subclass"))
    info.update(f2_present=True, f2_rows=int(len(f2)))
    f2 = f2.drop_duplicates("cell_key")
    m = df["cell_key"].map(f2.set_index("cell_key")["mmc_broad"])
    df["f2_in"] = m.notna().to_numpy()
    df["mmc_broad"] = m.fillna("").to_numpy()
    info["f2_matched"] = int(df["f2_in"].sum())
    return df, info


def _as_bool(s: pd.Series) -> np.ndarray:
    return (s.astype(str).str.lower() == "true").to_numpy()


def categorise(df: pd.DataFrame, name: str, warnings: list) -> pd.Series:
    """One category per cell for labelling `name` (THRESHOLDS.md sections 1 and 2)."""
    spec = LABELLINGS[name]
    raw = df[spec["cls"]].astype(str).to_numpy()
    n = len(df)
    out = np.full(n, "not_in_object", dtype=object)
    if spec["source"] == "az":
        in_obj = (df["az_final"].astype(str) != "").to_numpy() | (raw != "")
    elif spec["source"] == "f2_mmc":
        in_obj = df["f2_in"].to_numpy()
    elif spec["source"] == "author":
        in_obj = (df["author_label"].astype(str) != "").to_numpy() | (raw != "")
    else:
        in_obj = _as_bool(df[spec["final"]])
    known = np.isin(raw, BROAD + ["outside_vocabulary"])
    out[in_obj & known] = raw[in_obj & known]
    out[in_obj & (raw == "")] = "empty_label"
    odd = in_obj & ~known & (raw != "")
    if odd.any():
        vals = pd.Series(raw[odd]).value_counts().head(10).to_dict()
        warnings.append(f"{name}: {int(odd.sum())} cells with a class value outside the twelve and "
                        f"outside_vocabulary, counted as outside_vocabulary: {vals}")
        out[odd] = "outside_vocabulary"
    off_obj_label = ~in_obj & (raw != "")
    if off_obj_label.any():
        warnings.append(f"{name}: {int(off_obj_label.sum())} cells carry a class but are not in the "
                        f"object by its in-final flag; counted as not_in_object")
    if spec["source"] == "az":
        thr = AZ_THRESHOLDS[name]
        unpl = _as_bool(df["az_unplaced"]) & in_obj
        if thr is not None:
            conf = df["az_confidence"].to_numpy()
            nan_conf = in_obj & np.isnan(conf) & ~unpl
            if nan_conf.any() and name == "az":
                warnings.append(f"az: {int(nan_conf.sum())} placed cells have no confidence value; "
                                f"the confidence rule cannot be applied to them and they stay placed")
            unpl = unpl | (in_obj & (conf < thr))
        out[unpl] = "unplaced"
    return pd.Series(pd.Categorical(out, categories=CATEGORIES), index=df.index, name=name)


TEAMS = ["cus", "cus_mmc", "fab", "cla"]
FILLERS = {"f2": "f2_mmc", "az": "az"}


def parts(name: str) -> tuple:
    spec = LABELLINGS[name]
    return spec.get("parts", (spec["source"],))


def same_source(a: str, b: str) -> bool:
    """True when two labellings share a source (variants of one labelling, or a composite and its parts)."""
    return bool(set(parts(a)) & set(parts(b)))


def is_composite(name: str) -> bool:
    return bool(LABELLINGS[name].get("composite", False))


def is_ct(name: str) -> bool:
    return bool(LABELLINGS[name].get("ct", False))


def add_composites(cats: dict) -> dict:
    """THRESHOLDS.md section 11: <team>+f2 and <team>+az, the team's category where the nucleus is in its object,
    else the filler's. Registers each in LABELLINGS (not blind; no `final` denominator)."""
    for t in TEAMS:
        if t not in cats:
            continue
        for tag, filler in FILLERS.items():
            if filler not in cats:
                continue
            name = f"{t}+{tag}"
            tv = cats[t].astype(str).to_numpy()
            fv = cats[filler].astype(str).to_numpy()
            v = np.where(tv != "not_in_object", tv, fv)
            cats[name] = pd.Series(pd.Categorical(v, categories=CATEGORIES), index=cats[t].index, name=name)
            LABELLINGS[name] = dict(source=name, blind=False, cls=None, final=None, composite=True,
                                    parts=(LABELLINGS[t]["source"], LABELLINGS[filler]["source"]))
    return cats


def present_labellings(df: pd.DataFrame, cats: dict, study: str) -> list[str]:
    """Labellings that label at least one cell of `study` with something other than not_in_object."""
    m = (df["study"] == study).to_numpy()
    return [k for k, s in cats.items() if (s.to_numpy()[m] != "not_in_object").any()]


def vocab_classes(vocab_path: str | None, df: pd.DataFrame, cats: dict, warnings: list) -> dict:
    """Broad classes each source's vocabulary can produce (for skipping rule 4).

    From vocab_to_class.tsv where a column of the source can be matched; otherwise the classes the
    labelling produces anywhere in the loaded table, with a warning.
    """
    out = {}
    vocab = None
    if vocab_path and os.path.exists(vocab_path):
        vocab = pd.read_csv(vocab_path, sep="\t", dtype=str, keep_default_na=False)
    for name, spec in LABELLINGS.items():
        src = spec["source"]
        got = None
        if vocab is not None and {"source", "column", "broad_class"} <= set(vocab.columns) and src in VOCAB_COLUMNS:
            vsrc, vcols = VOCAB_COLUMNS[src]
            rows = vocab[vocab["source"] == vsrc]
            if vcols is not None:
                rows = rows[rows["column"].isin(vcols)]
            if len(rows):
                got = set(rows["broad_class"]) & set(BROAD)
        if got is None:
            s = cats.get(name)
            got = set(s.astype(str).unique()) & set(BROAD) if s is not None else set()
            if s is not None and not spec.get("ct") and (s.astype(str) != "not_in_object").any():
                warnings.append(f"vocabulary of {name}: not matched in vocab_to_class.tsv; using the "
                                f"classes it produces in the loaded studies ({len(got)} classes)")
        out[name] = sorted(got)
    return out


def denominator_masks(df: pd.DataFrame, name: str, study: str) -> dict:
    """all / final / qc masks for labelling `name` (THRESHOLDS.md section 3)."""
    masks = {"all": np.ones(len(df), dtype=bool)}
    fin = LABELLINGS[name]["final"]
    if fin is not None:
        masks["final"] = _as_bool(df[fin])
    genes = df["n_genes"].to_numpy()
    mito = df["pct_mito"].to_numpy()
    if np.isfinite(genes).any():
        q = np.nan_to_num(genes, nan=-1) >= 300
        if study != "GSE327289":
            q &= np.nan_to_num(mito, nan=np.inf) <= 5.0
        masks["qc"] = q
    return masks


def strata_masks(df: pd.DataFrame, study: str) -> dict:
    """Chemistry strata: all, each chemistry family, each chemistry value (if more than one)."""
    out = {"all": np.ones(len(df), dtype=bool)}
    fam = df["chemistry_family"].astype(str).to_numpy()
    for f in sorted(set(fam)):
        if f and len(set(fam)) > 1:
            out[f] = fam == f
    chem = df["chemistry"].astype(str).to_numpy()
    if len(set(chem)) > 1:
        for c in sorted(set(chem)):
            if c and c not in out:
                out[f"chem:{c}"] = chem == c
    return out
