"""B3 step 2: per-sample cell counts in the shared broad classes, for every team labelling, joined to one
set of sample and donor identifiers.

Inputs (written by step 1, under work/obs/):
  prep_<GSE>.tsv.gz   custom team's per-study prepared objects: every deposited nucleus with its harmonised
                      sample_id, donor_id and per-cell metadata. This is the reference for sample and donor.
  cus_exc, fab_exc, cla_exc      the three teams' six-study (excGSE263468) objects
  cus_all, fab_all, cla_all      the three teams' seven-study (ALL) labels; cla_all is clawbio's per-study
                                 final labels (its cross-study object was not final)
  cell_type_names.json           the team's spelling table (evals-technical branch), copied to work/

Join key: <accession>:<barcode as deposited>, where the barcode is the cell ID with the accession and one
separator (':', '_' or '|') removed. Every source and study is reported: cells, matched, unmatched.

Outputs:
  tables/label_to_class.tsv       every label value of every source, its count, the class and the basis
  tables/join_report.tsv          per source and study: cells, matched to the reference, classed, excluded
  tables/donor_crosswalk.tsv      per source: its own donor ID -> reference donor ID (cells, purity)
  work/counts_sample.tsv.gz       source, pool, study, sample_id, donor_id, class, n
  work/sample_meta.tsv            one row per reference sample (library): study, donor and metadata
  work/sex_inferred_custom.tsv    custom team's XIST/chrY sex call per reference donor (six studies)
"""
import json
import os
import re
import sys

import numpy as np
import pandas as pd

OUT = "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_composition"
if len(sys.argv) > 1:
    OUT = sys.argv[1]
OBS = f"{OUT}/work/obs"
STUDIES = ["GSE263468", "GSE243292", "GSE303823", "GSE284141", "GSE327289", "GSE138852", "GSE287652"]

# analysis classes: the thirteen common names of cell_type_names.json, with pericyte, smooth muscle cell and
# fibroblast reported together under their parent because not every labelling separates them
VASC = "brain vascular cell (mural/fibroblast)"
CLASSES = ["glutamatergic neuron", "GABAergic interneuron", "astrocyte", "oligodendrocyte",
           "oligodendrocyte precursor cell", "microglial cell", "endothelial cell", VASC, "T cell", "ependymal cell"]
EXCL = "EXCLUDED"

SOURCES = {  # name: (pool, file, label column, own donor column, own sample column)
    "cus_exc": ("exc", "cus_exc", "cell_type", "donor_id", "sample_id"),
    "fab_exc": ("exc", "fab_exc", "cell_type_coarse", "donor_id", "sample"),
    "cla_exc": ("exc", "cla_exc", "cell_type", "donor", "sample"),
    "cus_all": ("all", "cus_all", "cell_type", "donor_id", "sample_id"),
    "fab_all": ("all", "fab_all", "cell_type_coarse", "donor_id", "sample_id"),
    "cla_all": ("all", "cla_all", "major_celltype", "donor", "sample"),
}

# labels the spelling table does not cover, decided from the label's meaning (basis recorded per value)
EXTRA = {
    # lumped microglia + perivascular macrophages: all three teams lump or split them differently
    "microglia/pvm": ("microglial cell", "microglia and perivascular macrophages lumped by the team; PVM counted with microglia"),
    "microglia-pvm": ("microglial cell", "SEA-AD subclass Microglia-PVM; PVM counted with microglia"),
    "pvm": ("microglial cell", "perivascular macrophage; counted with microglia so all teams agree"),
    "perivascular macrophage": ("microglial cell", "perivascular macrophage; counted with microglia so all teams agree"),
    "micro": ("microglial cell", "abbreviation of microglia"),
    "pericyte/smc": (VASC, "pericyte or smooth muscle cell; both roll up to brain vascular cell"),
    "mural cell": (VASC, "mural cell (pericyte/SMC); rolls up to brain vascular cell"),
    "vlmc/fibroblast": (VASC, "fibroblast/VLMC; rolls up to brain vascular cell"),
    "fibroblast/vlmc": (VASC, "fibroblast/VLMC; rolls up to brain vascular cell"),
    "t/nk lymphocyte": ("T cell", "T and NK cells not separated by the team; counted as T cell"),
    "t/nk cell": ("T cell", "T and NK cells not separated by the team; counted as T cell"),
    "t_nk": ("T cell", "T and NK cells not separated by the team; counted as T cell"),
    "lymphocyte (t/nk)": ("T cell", "T and NK cells not separated by the team; counted as T cell"),
    "ependymal-like": ("ependymal cell", "team's ependymal-like population"),
    "endothelial cell": ("endothelial cell", "spelling of endothelial cell"),
    "smooth muscle cell": (VASC, "smooth muscle cell; rolls up to brain vascular cell"),
    "fibroblast/vlmc ": (VASC, "fibroblast/VLMC"),
    "doublet/ambient": (EXCL, "QC label"), "low quality/stress": (EXCL, "QC label"),
    "low-quality / mixed": (EXCL, "QC label"), "doublet (neuron-glia)": (EXCL, "QC label"),
    "doublet (astro-oligo)": (EXCL, "QC label"), "low quality": (EXCL, "QC label"), "lowquality": (EXCL, "QC label"),
    "doublet": (EXCL, "QC label"), "unresolved": (EXCL, "no class assigned by the team"),
    "neuron (unresolved)": (EXCL, "neuron of unresolved type: neither class can be assigned"),
    "neuron, unresolved (study-specific)": (EXCL, "neuron of unresolved type: neither class can be assigned"),
}
SEAAD_GLUT = {"l2/3 it", "l4 it", "l5 it", "l6 it", "l6 ct", "l6b", "l5/6 np", "l6 it car3", "l5 et"}
SEAAD_GABA = {"vip", "pvalb", "sst", "lamp5", "chandelier", "sncg", "pax6", "lamp5 lhx6", "sst chodl"}


def load_names(path):
    data = json.load(open(path))
    lookup = {}
    for common, spellings in data["names"].items():
        for s in [common] + spellings:
            lookup[s.strip().lower()] = common
    return lookup, data.get("parents", {}), {s.strip().lower() for s in data.get("exclude", [])}


def to_class(label, lookup, parents, exclude):
    raw = str(label).strip()
    low = raw.lower()
    if low in EXTRA:
        return EXTRA[low][0], "B3 table: " + EXTRA[low][1]
    if low in exclude:
        return EXCL, "spelling table: exclude list"
    if low in SEAAD_GLUT:
        return "glutamatergic neuron", "SEA-AD subclass of the glutamatergic class"
    if low in SEAAD_GABA:
        return "GABAergic interneuron", "SEA-AD subclass of the GABAergic class"
    if low in lookup:
        c = lookup[low]
        if c in ("pericyte", "smooth muscle cell", "fibroblast", "brain vascular cell"):
            return VASC, f"spelling table: {c}, reported under brain vascular cell"
        return c, "spelling table"
    return EXCL, "NOT IN ANY TABLE: excluded (unknown label)"


SPLIT = re.compile(r"^(GSE\d+)[:_|](.*)$")


def keyify(ids):
    s = pd.Series(ids, dtype=str)
    m = s.str.extract(SPLIT)
    return m[0], m[0] + ":" + m[1]


def main():
    lookup, parents, exclude = load_names(f"{OUT}/work/cell_type_names.json")

    # ---- reference: every deposited nucleus, with harmonised sample/donor and metadata
    ref_parts = []
    for g in STUDIES:
        d = pd.read_csv(f"{OBS}/prep_{g}.tsv.gz", sep="\t", dtype=str, keep_default_na=False)
        st, key = keyify(d["obs_name"])
        assert (st == g).all(), g
        bc = key.str.split(":", n=1).str[1]
        mism = (bc != d["orig_barcode"]).sum()
        print(f"prep {g}: {len(d)} cells; index barcode != orig_barcode for {mism}", flush=True)
        d["key"] = key
        ref_parts.append(d)
    ref = pd.concat(ref_parts, ignore_index=True)
    assert ref["key"].is_unique
    meta_cols = ["study", "sample_id", "donor_id", "donor_pooled", "technology", "chemistry", "region", "region_broad",
                 "sort_fraction", "sex", "age", "age_orig", "pmi_h", "apoe", "braak_stage", "diagnosis", "ad_status",
                 "disease_category", "ad_path_stage", "ad_path_stage_source"]
    for c in meta_cols:
        if c not in ref.columns:
            ref[c] = ""
    smeta = ref.groupby("sample_id")[meta_cols].agg(lambda s: "|".join(sorted(set(s))))
    smeta["n_deposited"] = ref.groupby("sample_id").size()
    multi = [c for c in meta_cols if smeta[c].str.contains(r"\|").any()]
    print("sample-level columns with more than one value inside a sample:", multi, flush=True)
    smeta.drop(columns=["sample_id"]).to_csv(f"{OUT}/work/sample_meta.tsv", sep="\t")
    ref_idx = ref.set_index("key")[["study", "sample_id", "donor_id"]]

    labels_rows, join_rows, cw_rows, count_parts = [], [], [], []
    for src, (pool, fname, labcol, dcol, scol) in SOURCES.items():
        d = pd.read_csv(f"{OBS}/{fname}.tsv.gz", sep="\t", dtype=str, keep_default_na=False)
        if src == "cla_all":
            # the per-study CSVs name their barcode column either 'Unnamed: 0' or 'index'
            bc = pd.Series("", index=d.index)
            for c in ("Unnamed: 0", "index"):
                if c in d.columns:
                    bc = bc.where(bc != "", d[c])
            assert (bc != "").all(), "cla_all: cells without a barcode"
            d["study_src"] = d["source_study"]
            d["key"] = d["source_study"] + ":" + bc
            if "keep_final" in d.columns:
                drop = d["keep_final"].str.lower() == "false"
                print(f"{src}: keep_final False for {drop.sum()} cells (dropped; labels: "
                      f"{d.loc[drop, labcol].value_counts().to_dict()})", flush=True)
                d = d[~drop]
        else:
            st, key = keyify(d["obs_name"])
            d["study_src"] = st
            d["key"] = key
        assert d["key"].notna().all(), src
        # label -> class
        vc = d[labcol].value_counts()
        cmap = {}
        for v, n in vc.items():
            c, basis = to_class(v, lookup, parents, exclude)
            cmap[v] = c
            labels_rows.append(dict(source=src, column=labcol, value=v, n_cells=int(n), b3_class=c, basis=basis))
        d["class"] = d[labcol].map(cmap)
        # join
        j = d.join(ref_idx, on="key", how="left", rsuffix="_ref")
        rd = "donor_id_ref" if "donor_id" in d.columns else "donor_id"
        rs = "sample_id_ref" if "sample_id" in d.columns else "sample_id"
        for g, sub in j.groupby("study_src"):
            join_rows.append(dict(source=src, pool=pool, study=g, n_cells=len(sub), n_matched=int(sub[rd].notna().sum()),
                                  n_unmatched=int(sub[rd].isna().sum()),
                                  n_classed=int((sub["class"] != EXCL).sum()), n_excluded_label=int((sub["class"] == EXCL).sum()),
                                  unmatched_examples=";".join(sub.loc[sub[rd].isna(), "key"].head(3))))
        # crosswalk own donor -> reference donor
        own = j[dcol].astype(str) if dcol in j.columns else pd.Series("", index=j.index)
        cw = pd.DataFrame({"study": j["study_src"], "own_donor": own, "ref_donor": j[rd]}).dropna()
        tab = cw.groupby(["study", "own_donor", "ref_donor"]).size().rename("n").reset_index()
        tot = tab.groupby(["study", "own_donor"])["n"].transform("sum")
        tab["share_of_own_donor"] = tab["n"] / tot
        tab.insert(0, "source", src)
        cw_rows.append(tab)
        # counts
        m = j[j[rd].notna()]
        cnt = m.groupby(["study_src", rs, rd, "class"]).size().rename("n").reset_index()
        cnt.columns = ["study", "sample_id", "donor_id", "class", "n"]
        cnt.insert(0, "pool", pool)
        cnt.insert(0, "source", src)
        count_parts.append(cnt)
        print(f"{src}: {len(d)} cells, matched {m.shape[0]}", flush=True)

    os.makedirs(f"{OUT}/tables", exist_ok=True)
    pd.DataFrame(labels_rows).to_csv(f"{OUT}/tables/label_to_class.tsv", sep="\t", index=False)
    pd.DataFrame(join_rows).to_csv(f"{OUT}/tables/join_report.tsv", sep="\t", index=False)
    cwt = pd.concat(cw_rows, ignore_index=True)
    cwt.to_csv(f"{OUT}/tables/donor_crosswalk.tsv", sep="\t", index=False)
    pd.concat(count_parts, ignore_index=True).to_csv(f"{OUT}/work/counts_sample.tsv.gz", sep="\t", index=False,
                                                     compression="gzip")
    # custom team's inferred sex per reference donor (XIST/chrY), for donors without a recorded sex
    ce = pd.read_csv(f"{OBS}/cus_exc.tsv.gz", sep="\t", dtype=str, keep_default_na=False,
                     usecols=["obs_name", "sex_inferred", "sex_source", "sex_harmonised"])
    _, ce["key"] = keyify(ce["obs_name"])
    ce = ce.join(ref_idx, on="key", how="inner")
    sx = ce.groupby("donor_id").agg(sex_inferred=("sex_inferred", lambda s: s.value_counts().index[0]),
                                    sex_inferred_share=("sex_inferred", lambda s: s.value_counts(normalize=True).iloc[0]),
                                    sex_source=("sex_source", lambda s: "|".join(sorted(set(s)))))
    sx.to_csv(f"{OUT}/work/sex_inferred_custom.tsv", sep="\t")
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
