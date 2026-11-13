"""Step 01: metadata inventory and donor flags (B1 step 1).

Inputs: work/<tag>/obs.parquet (step 00) for each pooled object; the custom team's harmonised sample tables;
the custom excGSE263468 object's per-cell inferred sex (for donors whose sex is not recorded).
Outputs (tables/):
  metadata_inventory.tsv   one row per object x obs column: concept, category, level at which it varies,
                           values with cell and donor counts, missingness, what the team's inventory says
  donor_flags.tsv          one row per donor (GSE138852: per pooled library), harmonised metadata, condition,
                           the eight binary flags of the shared definitions, cells per object
  library_flags.tsv        one row per library (library-level flags: chemistry, region, sort)
  flag_donor_counts.tsv    donors per condition in each group of each flag, per pool, deposited and per object
  object_keys.tsv          per object: which columns are study, donor, library, clusters, labels, embeddings
Usage: python 01_inventory.py <workdir> <prep_dir> <outdir>
"""
import json
import os
import re
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import OBJECTS, STUDIES, condition_of, harmonised_sample_id, load_harmonised  # noqa: E402

WORK, PREP, OUTD = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(OUTD, exist_ok=True)
MAXLEV = 30

# ---------------------------------------------------------------- concept and category of each obs column
CONCEPTS = [
    ("study", r"^(study|dataset|study_label|study_concat)$"),
    ("donor", r"^(donor_id|donor|orig_Donor|orig_sampleID)$"),
    ("library", r"^(sample|sample_id|library_id|orig_sample|orig_Sample|orig_sample_number|orig_orig\.ident|batch_atlas)$"),
    ("pooled library flag", r"^donor_pooled$"),
    ("batch", r"^(batch|seq_batch|batch_within_study|dataset_batch|orig_batch|orig_Batch|orig_oupSample\.batchCond)$"),
    ("chemistry / platform", r"^(technology|chemistry|assay|seq_platform|sequencer|cellranger_version|intron_counting|quantification)$"),
    ("sort / enrichment", r"^(nuclei_enrichment|enrichment|sort_fraction)$"),
    ("brain region", r"^(region|brain_region|brain_region_broad|region_broad|region_orig|tissue_original|tissue_region|region_group|orig_Region)$"),
    ("sex", r"^(sex|sex_harmonised|sex_inferred|sex_source|orig_sex|orig_Sex)$"),
    ("age", r"^(age|age_orig|age_at_death|age_note|orig_Age|orig_AAD)$"),
    ("PMI", r"^(pmi_h|pmi_hours|orig_PMD)$"),
    ("APOE", r"^(apoe|apoe_genotype|orig_apoe|orig_APOE)$"),
    ("TREM2", r"^(trem2|trem2_genotype|orig_trem2)$"),
    ("race", r"^(race|self_reported_race)$"),
    ("RIN", r"^rin$"),
    ("diagnosis / condition", r"^(diagnosis|diagnosis_original|diagnosis_orig|diagnosis_harmonised|diagnosis_note|ad_status|ad_stage|ad_subtype|ad_path_stage|ad_path_stage_source|ad_pathology_stage|disease_category|disease_subtype|disease_group|cognitive_status|orig_Diagnosis|orig_group|orig_PathGroup|orig_Disease_subtype)$"),
    ("neuropathology", r"^(braak_stage|braak_numeric|braak_group|cerad|cerad_score|cerad_harmonised|thal|thal_phase|amyloid_status|tau_status|amyloid_tau_status|amyloid_orig|adnc_orig|orig_atscore|orig_ADNC_.|orig_Thal|orig_Braak|orig_CERAD|orig_HT7_SIMOA_Aggregated_Tau|orig_IR_3D6_Averaged)$"),
    ("provenance", r"^(metadata_source|orig_cellname|orig_barcode|orig_Barcode|in_author_object|author_qc_pass|orig_author_qc_pass|doublets_removed_by_authors|n_genes_measured_in_study)$"),
    ("QC metric", r"^(n_genes_by_counts|log1p_n_genes_by_counts|total_counts|log1p_total_counts|pct_counts_.*|total_counts_.*|log1p_total_counts_.*|orig_nCount_.*|orig_nFeature_.*|orig_percent\.mt|pct_mt_for_qc)$"),
    ("doublet / ambient", r"^(doublet_score|doublet_class|predicted_doublet|scDblFinder_.*|decontX_contamination|orig_doublefinder|orig_DoubletFinder|orig_scDblFinder|orig_pANN_.*|orig_scrubletScore|orig_doublet_scores|orig_predicted_doublets.*|cluster_doublet_flag)$"),
    ("QC flag", r"^(qc_.*|flag_.*|keep_downstream|annotation_flag|cluster_outlier)$"),
    ("cell cycle", r"^(S_score|G2M_score|phase|cc_diff|cycle_state)$"),
    ("team cluster", r"^(leiden.*|cluster|atlas_leiden|scvi_latent_group|cl_id|subcluster_vascular_immune|orig_seurat_clusters|orig_SCT_snn_res.*|orig_RNA_snn_res.*)$"),
    ("author cell label", r"^(author_.*|orig_final_celltype|orig_cell\.type|orig_MajorCellType|orig_CellTypeFinalAll|orig_oupSample\.cellType.*|orig_oupSample\.subclust.*|orig_author_major_from_subsets)$"),
    ("integration diagnostic", r"^(knn_same_study_frac.*|cross_dataset_flag|xds_knn_label_agreement|agrees_with_atlas_cluster_majority)$"),
    ("team cell label", r"^(cell_type.*|cell_class|cell_state|cell_subtype|mmc_.*|celltypist_.*|ct_.*|score_.*|annotation_confidence|coarse_firstpass|cl_name|atlas_cluster_majority_label)$"),
]
CATEGORY = {
    "study": "design", "donor": "design", "library": "design", "pooled library flag": "design", "batch": "technical",
    "chemistry / platform": "technical", "sort / enrichment": "technical", "brain region": "design",
    "sex": "donor", "age": "donor", "PMI": "donor", "APOE": "donor", "TREM2": "donor", "race": "donor", "RIN": "donor (tissue)",
    "diagnosis / condition": "donor", "neuropathology": "donor", "provenance": "provenance",
    "QC metric": "per-cell QC", "doublet / ambient": "per-cell QC", "QC flag": "per-cell QC", "cell cycle": "per-cell state",
    "team cluster": "clustering", "author cell label": "cell label (authors)", "team cell label": "cell label (team)",
    "integration diagnostic": "integration diagnostic",
}
DESCRIPTIONS = {
    "study": "GEO series the nucleus comes from",
    "donor": "donor (GSE138852: pooled library of two donors, the unit of replication there)",
    "library": "sequencing library / sample",
    "pooled library flag": "True where a library pools two donors (GSE138852)",
    "batch": "processing or sequencing batch as the team or authors recorded it",
    "chemistry / platform": "library chemistry, platform, sequencer or quantification",
    "sort / enrichment": "whether and how nuclei were selected by FANS before capture",
    "brain region": "brain region sampled",
    "sex": "donor sex (recorded, harmonised or inferred from XIST/chrY)",
    "age": "age at death (years) or its source text",
    "PMI": "post-mortem interval (hours)",
    "APOE": "APOE genotype", "TREM2": "TREM2 genotype (GSE243292 only)", "race": "self-reported race (GSE263468 only)",
    "RIN": "RNA integrity number (GSE263468 only)",
    "diagnosis / condition": "diagnosis or AD stage, original or harmonised",
    "neuropathology": "Braak, CERAD, Thal, amyloid / tau scores",
    "provenance": "where a value came from, original barcodes, author QC",
    "QC metric": "per-nucleus count / gene / mitochondrial / ribosomal metric",
    "doublet / ambient": "doublet or ambient-RNA score or call",
    "QC flag": "per-nucleus QC flag set by the team",
    "cell cycle": "cell-cycle score or phase",
    "team cluster": "Leiden (or authors') cluster ID",
    "author cell label": "the authors' cell-type label or subcluster",
    "team cell label": "the team's cell-type label, classifier output, marker score or confidence",
    "integration diagnostic": "the team's per-cell integration diagnostic",
}
TEAM_NOTES = {
    "sex": "Team xlsx: recorded for GSE263468, GSE303823 (not on GEO, but in object), GSE284141; 'not listed' for GSE243292 (infer from XIST/chrY). uos_notes: GSE138852 4M/2F per group (Supp. Table 1) but libraries pool two donors; GSE287652 sex in Supp. Table 1.",
    "age": "Team xlsx: GSE263468 yes; GSE243292 in Dai 2023 only; GSE303823 not listed; GSE284141 yes. uos_notes: GSE284141 HA donors younger (46-59) than EOAD (58-67).",
    "PMI": "Team xlsx: GSE263468 PMI.hr.; GSE284141 PMD; others not listed. uos_notes: GSE138852 PMI confounded with diagnosis (controls median 35.5 h vs AD 15.5 h); GSE327289 only group means.",
    "APOE": "Team xlsx: GSE263468 APOE_class; GSE243292 yes; GSE303823 not listed; GSE284141 per group in paper only.",
    "TREM2": "Team xlsx: GSE243292 only (R47H vs WT).",
    "race": "Team xlsx: GSE263468 only.", "RIN": "Team xlsx: GSE263468 RIN; GSE284141 measured, in Supp. Info 2 only.",
    "sort / enrichment": "Team xlsx / uos_notes: GSE263468 FANS All Nuclei 165,074 + NeuN+ 259,454; GSE327289 NeuN-/OLIG2- FANS (vascular/immune); GSE138852 DAPI+ FACS (nuclei, not cell types); GSE287652 DyeCycle Ruby sort for C1-C3 and AD1 (nuclei only), others unsorted; others unsorted.",
    "chemistry / platform": "Team xlsx: GSE263468 Drop-seq 132,305 / 10x v2 61,873 / 10x v3 230,350; GSE243292 version not stated (to determine from barcode whitelist); GSE284141, GSE303823, GSE327289, GSE287652 v3; GSE138852 v2.",
    "brain region": "Team xlsx: GSE263468 BA9/BA7/BA17; GSE243292 DLPFC; GSE303823 PFC (grey + white matter); GSE284141 BA10 (some white matter); GSE327289 ITG BA20; GSE138852 and GSE287652 entorhinal cortex.",
    "diagnosis / condition": "Team uos_notes: AD state Yes = Braak III-VI, A+T+, sporadic/EO/DS AD; Other pathology = DLB, PDD, CBD, PiD, PSP, A+T- pathological aging, GSE287652 asymptomatic groups. GSE138852 diagnosis equals library.",
    "neuropathology": "Team xlsx: Braak in GSE263468 (0-VI), GSE284141 (paper), GSE327289; AT score in GSE243292; CERAD in GSE287652 / GSE327289.",
    "batch": "Team xlsx: GSE263468 batch via Assay; GSE284141 batch number in metadata; GSE327289 two batches (AD Progression, Tauopathy), 5 control donors in both.",
    "donor": "uos_notes: GSE138852 libraries pool two donors, not demultiplexed; GSE327289 5 control donors sequenced twice.",
}


def concept_of(col):
    for name, rx in CONCEPTS:
        if re.match(rx, col):
            return name
    return "other"


def fmt_num(x):
    if pd.isna(x):
        return ""
    return f"{x:.4g}"


def is_missing(series):
    if series.dtype.kind in "biuf":
        return series.isna().to_numpy()
    s = series.astype(str)
    return s.isin(["", "nan", "NaN", "NA", "None", "unknown", "not stated", "Not Assessed"]).to_numpy()


def level_of(values, study, donor, lib, missing):
    """Coarsest unit within which the column is constant (missing counted as a value)."""
    v = pd.Series(values).astype(str).to_numpy(dtype=object)
    v[missing] = "__missing__"
    df = pd.DataFrame({"v": v, "s": study, "d": donor, "l": lib})
    if (df.groupby("s")["v"].nunique() <= 1).all():
        return "study"
    if (df.groupby("d")["v"].nunique() <= 1).all():
        return "donor"
    if (df.groupby("l")["v"].nunique() <= 1).all():
        return "library"
    return "cell"


# ---------------------------------------------------------------- harmonised sample and donor tables
h = load_harmonised(PREP)
h = h.set_index("sample_id", drop=False)
lib2donor = h["donor_id"].to_dict()

inv_rows, keys_rows = [], []
cells_per_donor = {}
sex_inferred = None
for tag, (pool, team, path, sc, dc, lc) in OBJECTS.items():
    fp = os.path.join(WORK, tag, "obs.parquet")
    if not os.path.exists(fp):
        print("missing", fp)
        continue
    obs = pd.read_parquet(fp)
    st = json.load(open(os.path.join(WORK, tag, "structure.json")))
    study = obs[sc].astype(str).to_numpy()
    lib = np.array([harmonised_sample_id(tag, a, b) for a, b in zip(study, obs[lc].astype(str))], dtype=object)
    unmapped = sorted(set(lib) - set(h.index))
    if unmapped:
        raise SystemExit(f"{tag}: {len(unmapped)} libraries not in the harmonised table, e.g. {unmapped[:5]}")
    donor = np.array([lib2donor[x] for x in lib], dtype=object)
    cells_per_donor[tag] = pd.Series(donor).value_counts()
    if tag == "EXC_custom":
        sex_inferred = pd.DataFrame({"donor": donor, "sex_inferred": obs["sex_inferred"].astype(str).to_numpy()})
    print(tag, obs.shape, "libraries", len(set(lib)), "donors", len(set(donor)), flush=True)
    clusters = [c for c in obs.columns if concept_of(c) == "team cluster"]
    labels = [c for c in obs.columns if concept_of(c) == "team cell label" and obs[c].dtype.kind not in "biuf"]
    uns = st.get("uns", {})
    nb = uns.get("neighbors", {}).get("params", {}) if isinstance(uns.get("neighbors"), dict) else {}
    if tag == "EXC_clawbio":
        nb = {"use_rep": uns["clawbio_scrna_embedding"]["neighbors_rep"], "n_neighbors": uns["clawbio_scrna_embedding"]["params"]["n_neighbors"]}
    work_key = (uns.get("cluster", {}) or {}).get("working_key") or (uns.get("annotation", {}) or {}).get("cluster_key") or ""
    x_note = (uns.get("annotation", {}) or {}).get("note") or (uns.get("analysis", {}) or {}).get("X") or \
        (uns.get("normalisation", {}) or {}).get("method", "")
    keys_rows.append({"object": tag, "pool": pool, "team": team, "path": path, "n_cells": obs.shape[0],
                      "n_genes": st.get("n_var"), "study_col": sc, "donor_col": dc, "library_col": lc,
                      "n_studies": len(set(study)), "n_donors": len(set(donor)), "n_libraries": len(set(lib)),
                      "X": f"{st.get('X', {}).get('encoding', '')} {st.get('X', {}).get('children', {}).get('data', '')}",
                      "layers": "; ".join(f"{k} ({v.get('encoding', v.get('kind'))})" for k, v in st.get("layers", {}).items()),
                      "X_and_layers_note": x_note,
                      "obsm": "; ".join(f"{k} {v.get('shape')}" for k, v in st["obsm"].items()),
                      "obsp": "; ".join(st["obsp"].keys()),
                      "graph_built_on": f"{nb.get('use_rep', '')} (k={nb.get('n_neighbors', '')})",
                      "cluster_column_used_for_annotation": work_key,
                      "cluster_columns": "; ".join(clusters),
                      "label_columns": "; ".join(labels)})
    for col in obs.columns:
        s = obs[col]
        miss = is_missing(s)
        concept = concept_of(col)
        numeric = s.dtype.kind in "biuf"
        lvl = level_of(s.to_numpy(), study, donor, lib, miss)
        nonmiss = s[~miss]
        nval = nonmiss.nunique()
        d_all = pd.Series(miss).groupby(donor).all()
        st_all = pd.Series(miss).groupby(study).all()
        row = {"object": tag, "pool": pool, "team": team, "column": col, "concept": concept,
               "category": CATEGORY.get(concept, "other"), "description": DESCRIPTIONS.get(concept, ""),
               "dtype": "numeric" if numeric else ("boolean" if set(nonmiss.astype(str).unique()) <= {"True", "False", "true", "false"} else "categorical"),
               "varies_at": lvl, "n_values": int(nval), "n_cells": int(len(s)), "n_missing_cells": int(miss.sum()),
               "frac_missing": round(float(miss.mean()), 4), "n_donors_all_missing": int(d_all.sum()),
               "studies_all_missing": ",".join(sorted(st_all[st_all].index)),
               "studies_with_values": ",".join(sorted(st_all[~st_all].index))}
        if numeric and nval > MAXLEV:
            row["values"] = f"cells: min {fmt_num(nonmiss.min())}, median {fmt_num(nonmiss.median())}, max {fmt_num(nonmiss.max())}"
            if lvl in ("study", "donor", "library"):
                per = pd.Series(s.to_numpy()[~miss]).groupby(donor[~miss]).first()
                row["values"] += f"; donors (n={len(per)}): min {fmt_num(per.min())}, median {fmt_num(per.median())}, max {fmt_num(per.max())}"
        elif nval <= MAXLEV:
            df = pd.DataFrame({"v": s.astype(str).to_numpy()[~miss], "d": donor[~miss]})
            g = df.groupby("v").agg(cells=("d", "size"), donors=("d", "nunique")).sort_values("cells", ascending=False)
            row["values"] = " | ".join(f"{v} ({r.cells:,} cells; {r.donors} donors)" for v, r in g.iterrows())
        else:
            top = nonmiss.astype(str).value_counts().head(5)
            row["values"] = f"{nval} distinct; most frequent: " + " | ".join(f"{v} ({n:,})" for v, n in top.items())
        row["team_inventory_note"] = TEAM_NOTES.get(concept, "")
        inv_rows.append(row)

inv = pd.DataFrame(inv_rows)
inv.to_csv(os.path.join(OUTD, "metadata_inventory.tsv"), sep="\t", index=False)
pd.DataFrame(keys_rows).to_csv(os.path.join(OUTD, "object_keys.tsv"), sep="\t", index=False)

# ---------------------------------------------------------------- donor and library flags
def chem_flag(c):
    return "10x_v3" if c == "10x_3p_v3" else ("unknown" if c == "" else "other")


FRONTAL = re.compile(r"(BA9|BA46|BA10|prefrontal|frontal|DLPFC)", re.I)


def region_flag(r):
    return "frontal" if FRONTAL.search(r) else ("unknown" if r == "" else "other")


def sort_flag(row):
    sf = row["sort_fraction"]
    if row["study"] == "GSE327289" or sf.startswith("NeuN+"):
        return "sorted"
    return "unsorted"


lib = h.copy()
bc = pd.read_csv(os.path.join(OUTD, "chemistry_barcode_whitelist_check.tsv"), sep="\t").set_index("sample_id")
lib["chemistry_from_barcodes"] = lib["sample_id"].map(bc["chemistry_from_barcodes"]).fillna("")
lib["chemistry_flag"] = lib["chemistry"].map(chem_flag)
lib["region_flag"] = lib["region"].map(region_flag)
lib["sort_flag"] = lib.apply(sort_flag, axis=1)
WL = {"10x_3p_v2": "737K-august-2016 (10x v2 generation: 3' v2, or 5' v1/v2, which use the same list)",
      "10x_3p_v3": "3M-february-2018 (10x 3' v3)", "not 10x (no 16-nt barcode)": "none (no 16-nt barcode)",
      "undetermined": "undetermined", "": ""}
lib["barcode_whitelist"] = lib["chemistry_from_barcodes"].map(WL).fillna("")
lib_out = lib[["study", "sample_id", "donor_id", "donor_pooled", "chemistry", "chemistry_from_barcodes", "chemistry_flag", "region", "region_flag",
               "sort_fraction", "sort_flag", "batch", "barcode_whitelist"]].copy()


def first_nonempty(x):
    x = [v for v in x if v not in ("", None)]
    return x[0] if x else ""


def collapse(x):
    u = sorted(set(x))
    return u[0] if len(u) == 1 else "mixed(" + "+".join(u) + ")"


don = h.groupby("donor_id").agg(
    study=("study", "first"), donor_pooled=("donor_pooled", "first"), n_libraries=("sample_id", "nunique"),
    sex_recorded=("sex", first_nonempty), age=("age", first_nonempty), pmi_h=("pmi_h", first_nonempty),
    apoe=("apoe", first_nonempty), diagnosis=("diagnosis", "first"), disease_category=("disease_category", "first"),
    ad_path_stage=("ad_path_stage", "first"), ad_path_stage_source=("ad_path_stage_source", "first"),
    braak_stage=("braak_stage", first_nonempty))
for f in ["chemistry_flag", "region_flag", "sort_flag"]:
    don[f] = lib.groupby("donor_id")[f].agg(collapse)
don["chemistry"] = lib.groupby("donor_id")["chemistry"].agg(collapse)
don["chemistry_from_barcodes"] = lib.groupby("donor_id")["chemistry_from_barcodes"].agg(collapse)
don["batch"] = lib.groupby("donor_id")["batch"].agg(collapse)
don["barcode_whitelist"] = lib.groupby("donor_id")["barcode_whitelist"].agg(collapse)
don["region"] = lib.groupby("donor_id")["region"].agg(collapse)
don["condition"] = don.apply(condition_of, axis=1)
don["control_strict"] = np.where(don["condition"] == "Control", np.where(don["diagnosis"] == "Control", "Control (diagnosis Control)", "Low pathology (not diagnosed Control)"), "")

# sex: recorded, else inferred from expression (custom team, XIST/chrY, majority of the donor's nuclei); never for pooled libraries
si = sex_inferred.groupby("donor")["sex_inferred"].agg(lambda x: x.value_counts(normalize=True).to_dict())
sex_flag, sex_src, sex_agree = [], [], []
for d, r in don.iterrows():
    inf = si.get(d, {})
    inf_major = max(inf, key=inf.get) if inf else ""
    inf_frac = inf.get(inf_major, np.nan) if inf else np.nan
    if r["donor_pooled"] == "True":
        sex_flag.append(""); sex_src.append("pooled library of two donors: not assigned")
    elif r["sex_recorded"] in ("F", "M"):
        sex_flag.append({"F": "female", "M": "male"}[r["sex_recorded"]]); sex_src.append("recorded")
    elif inf_major in ("F", "M"):
        sex_flag.append({"F": "female", "M": "male"}[inf_major]); sex_src.append("inferred from XIST/chrY expression (custom team's sex_inferred, a donor-level call)")
    else:
        sex_flag.append(""); sex_src.append("not recorded, not inferred")
    sex_agree.append("" if not inf or r["sex_recorded"] not in ("F", "M") else
                     ("agrees" if inf_major == r["sex_recorded"] else f"DISAGREES (inferred {inf_major})"))
don["sex_flag"] = sex_flag
don["sex_source"] = sex_src
don["sex_inferred_check"] = sex_agree
# step 07 (XIST / chrY detection per library in the raw deposits), where it has run
sg_p = os.path.join(OUTD, "sex_gene_detection_by_library.tsv")
don["sex_gene_detection"] = ""
if os.path.exists(sg_p):
    sg = pd.read_csv(sg_p, sep="\t")
    sg["donor_id"] = sg["sample_id"].map(lib2donor)
    sg["n_xist"] = (sg["frac_XIST"] * sg["n_nuclei"]).round().astype(int)
    sg["n_chrY"] = (sg["frac_any_chrY"] * sg["n_nuclei"]).round().astype(int)
    don["sex_gene_counts"] = ""
    for d, sub in sg.groupby("donor_id"):
        don.loc[d, "sex_gene_counts"] = (f"XIST in {sub['n_xist'].sum()} of {sub['n_nuclei'].sum()} nuclei; "
                                         f"chrY (5 genes) in {sub['n_chrY'].sum()} of {sub['n_nuclei'].sum()}")
    for d, sub in sg.groupby("donor_id"):
        x, y = sub["frac_XIST"].mean(), sub["frac_any_chrY"].mean()
        don.loc[d, "sex_gene_detection"] = f"XIST in {x:.1%} of nuclei, chrY (5 genes) in {y:.1%}"
        call = "female" if (x > 0.2 and y < 0.02) else ("male" if (x < 0.02 and y > 0.1) else "")
        if don.loc[d, "donor_pooled"] == "True" and call:
            # both donors of the library are of one sex (no nucleus expresses the other sex's genes at scale)
            don.loc[d, "sex_flag"] = call
            don.loc[d, "sex_source"] = "pooled library, single-sex by XIST/chrY detection (B1 step 07)"
        elif don.loc[d, "sex_flag"] and call and call != don.loc[d, "sex_flag"]:
            don.loc[d, "sex_inferred_check"] = f"DISAGREES with XIST/chrY detection ({call})"


def apoe4(a):
    if a == "":
        return ""
    return "e4_carrier" if "4" in a else "no_e4"


don["apoe4_flag"] = don["apoe"].map(apoe4)
for col, flag in [("age", "age_flag"), ("pmi_h", "pmi_flag")]:
    v = pd.to_numeric(don[col], errors="coerce")
    v[don["donor_pooled"] == "True"] = np.nan  # a pooled library has no single age / PMI
    for pool, mask in [("ALL", np.ones(len(don), bool)), ("excGSE263468", (don["study"] != "GSE263468").to_numpy())]:
        med = float(np.nanmedian(v[mask])) if np.isfinite(v[mask]).any() else np.nan
        out = np.where(~mask, "", np.where(v.isna(), "", np.where(v >= med, "ge_median", "lt_median")))
        don[f"{flag}_{pool}"] = out
        don.attrs[f"{flag}_{pool}_median"] = med
        print(f"{flag} {pool}: median {med} over {int(np.isfinite(v[mask]).sum())} donors")
don["in_ALL"] = True
don["in_excGSE263468"] = don["study"] != "GSE263468"
for tag in OBJECTS:
    if tag in cells_per_donor:
        don[f"cells_{tag}"] = don.index.map(cells_per_donor[tag]).fillna(0).astype(int)
don = don.reset_index()
cols = ["donor_id", "study", "donor_pooled", "n_libraries", "condition", "control_strict", "diagnosis", "disease_category",
        "ad_path_stage", "ad_path_stage_source", "braak_stage", "sex_flag", "sex_source", "sex_recorded", "sex_inferred_check",
        "sex_gene_detection",
        "chemistry", "chemistry_from_barcodes", "chemistry_flag", "region", "region_flag", "sort_flag", "apoe", "apoe4_flag", "age",
        "age_flag_ALL", "age_flag_excGSE263468", "pmi_h", "pmi_flag_ALL", "pmi_flag_excGSE263468", "in_ALL", "in_excGSE263468"] + \
       [c for c in don.columns if c.startswith("cells_")] + \
       ["batch", "barcode_whitelist", "sex_gene_counts"]  # appended 2026-11-13 after the review (additions only)
don[cols].to_csv(os.path.join(OUTD, "donor_flags.tsv"), sep="\t", index=False)
lib_out = lib_out.merge(don[["donor_id", "condition"]], on="donor_id", how="left")
lib_out = lib_out[[c for c in lib_out.columns if c != "barcode_whitelist"] + ["barcode_whitelist"]]  # appended column (post-review)
lib_out.to_csv(os.path.join(OUTD, "library_flags.tsv"), sep="\t", index=False)
medians = {k: v for k, v in don.attrs.items()}
json.dump(medians, open(os.path.join(OUTD, "flag_medians.json"), "w"), indent=1)

# ---------------------------------------------------------------- donors per condition in each flag group
FLAG_LEVEL = {"sex_flag": "donor", "apoe4_flag": "donor", "age_flag": "donor", "pmi_flag": "donor",
              "chemistry_flag": "library", "region_flag": "library", "sort_flag": "library"}
rows = []
conds = ["AD", "Control", "Intermediate", "Non-AD dementia"]
for pool, pmask in [("ALL", don["in_ALL"]), ("excGSE263468", don["in_excGSE263468"])]:
    for scope in ["deposited"] + [t for t in OBJECTS if t in cells_per_donor and (t.startswith("ALL") == (pool == "ALL"))]:
        dsub = don[pmask].copy()
        if scope != "deposited":
            dsub = dsub[dsub[f"cells_{scope}"] > 0]
        present = set(dsub["donor_id"])
        lsub = lib_out[lib_out["donor_id"].isin(present)]
        for flag, lvl in FLAG_LEVEL.items():
            fcol = f"{flag}_{pool}" if flag in ("age_flag", "pmi_flag") else flag
            if lvl == "donor":
                groups = dsub.groupby(fcol)
                for g, sub in groups:
                    r = {"pool": pool, "scope": scope, "flag": flag.replace("_flag", ""), "group": g if g else "(not recorded)",
                         "unit": "donor"}
                    for c in conds:
                        r[f"n_{c}"] = int((sub["condition"] == c).sum())
                    r["n_donors"] = len(sub)
                    rows.append(r)
            else:
                for g, sub in lsub.groupby(fcol):
                    dd = dsub[dsub["donor_id"].isin(set(sub["donor_id"]))]
                    r = {"pool": pool, "scope": scope, "flag": flag.replace("_flag", ""), "group": g, "unit": "donor with >=1 library in group"}
                    for c in conds:
                        r[f"n_{c}"] = int((dd["condition"] == c).sum())
                    r["n_donors"] = len(dd)
                    rows.append(r)
        for s_ in sorted(dsub["study"].unique()):
            rest = dsub[dsub["study"] != s_]
            r = {"pool": pool, "scope": scope, "flag": "study", "group": f"leave out {s_}", "unit": "donor"}
            for c in conds:
                r[f"n_{c}"] = int((rest["condition"] == c).sum())
            r["n_donors"] = len(rest)
            rows.append(r)
fc = pd.DataFrame(rows)
fc["testable_AD_vs_Control"] = np.where(fc["group"] == "(not recorded)", "",
                                        ((fc["n_AD"] >= 3) & (fc["n_Control"] >= 3)).map({True: "yes", False: "no"}))
fc.to_csv(os.path.join(OUTD, "flag_donor_counts.tsv"), sep="\t", index=False)
print("done", inv.shape, don.shape, fc.shape)
