"""Stage 1b/2a: harmonise metadata across studies and compute per-cell QC metrics PER STUDY (own gene set).

Usage: python 02a_harmonise_metadata.py <GSE>
In : objects/01_raw/<GSE>_raw.h5ad (+ objects/01_raw/GSE284141_author_obs.csv.gz)
Out: objects/02a_harmonised/<GSE>.h5ad, objects/02a_harmonised/<GSE>_cells.csv (cell,sample for R),
     tables/02_qc/<GSE>_sample_sheet.csv (one row per sample)
Harmonised columns (same names in every study; NA when not available):
  study, technology, chemistry, cellranger_version, sequencer, intron_counting, enrichment, tissue_region, region_group,
  sample (capture unit, study-prefixed), donor_id (study-prefixed), donor_pooled, batch_within_study,
  diagnosis_original, diagnosis, disease_subtype, ad_pathology_stage, sex, age_at_death, pmi_hours, apoe_genotype,
  trem2_genotype, amyloid_tau_status, braak_stage, cerad, thal_phase, cognitive_status, author_cell_type, author_qc_pass,
  metadata_source
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd, scanpy as sc, anndata as ad

OUT = Path("/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/TIER1_TIER2_nobig")
gse = sys.argv[1]
a = ad.read_h5ad(OUT / "objects/01_raw" / f"{gse}_raw.h5ad")
o = a.obs
n0 = a.n_obs

# ---- study-level technical metadata (from background.md; not computed) ----
TECH = {
 "GSE243292": dict(technology="10x Chromium 3-prime snRNA-seq", chemistry="10x 3-prime (version not stated)", cellranger_version="3.0.2",
                   sequencer="HiSeq 2500", intron_counting="yes (intronic reads counted)", enrichment="none (unsorted nuclei)",
                   tissue_region="dorsolateral prefrontal cortex", region_group="frontal cortex"),
 "GSE303823": dict(technology="10x Chromium 3-prime snRNA-seq", chemistry="10x 3-prime v3", cellranger_version="3.1.0",
                   sequencer="HiSeq 4000", intron_counting="not stated", enrichment="none (unsorted nuclei)",
                   tissue_region="prefrontal cortex", region_group="frontal cortex"),
 "GSE284141": dict(technology="10x Chromium 3-prime snRNA-seq", chemistry="10x 3-prime v3", cellranger_version="7.1.0",
                   sequencer="NovaSeq 6000", intron_counting="yes (Cell Ranger 7 default)", enrichment="none (unsorted nuclei)",
                   tissue_region="frontal cortex grey matter", region_group="frontal cortex"),
 "GSE327289": dict(technology="10x Chromium 3-prime snRNA-seq", chemistry="10x 3-prime v3", cellranger_version="3.0.0",
                   sequencer="NovaSeq 6000", intron_counting="yes (pre-mRNA reference)", enrichment="FACS NeuN-/OLIG2- (vascular/immune enriched)",
                   tissue_region="inferior temporal gyrus (BA20)", region_group="temporal cortex"),
 "GSE138852": dict(technology="10x Chromium 3-prime snRNA-seq", chemistry="10x 3-prime v2", cellranger_version="not stated",
                   sequencer="NextSeq 500", intron_counting="yes (pre-mRNA reference)", enrichment="none (unsorted nuclei)",
                   tissue_region="entorhinal cortex", region_group="entorhinal cortex"),
 "GSE287652": dict(technology="10x Chromium 3-prime snRNA-seq", chemistry="10x 3-prime v3", cellranger_version="5.0.0",
                   sequencer="NovaSeq 6000", intron_counting="not stated", enrichment="partial FACS (DyeCycle Ruby) for some samples",
                   tissue_region="entorhinal cortex", region_group="entorhinal cortex"),
}
H = pd.DataFrame(index=o.index)
for k, v in TECH[gse].items():
    H[k] = v
H["study"] = gse
NA = np.nan
cols = ["sample", "donor_id", "batch_within_study", "diagnosis_original", "diagnosis", "disease_subtype", "ad_pathology_stage",
        "sex", "age_at_death", "pmi_hours", "apoe_genotype", "trem2_genotype", "amyloid_tau_status", "braak_stage", "cerad",
        "thal_phase", "cognitive_status", "author_cell_type", "metadata_source"]
for c in cols:
    H[c] = NA
H["donor_pooled"] = False
H["author_qc_pass"] = True

def apoe_fmt(x):
    s = str(x).replace("E", "").replace("e", "").strip()
    if "/" not in s:
        return NA
    p = sorted(s.split("/"))
    return f"E{p[0]}/E{p[1]}"

ROMAN = {"0": 0, "I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6}
def braak_num(x):
    s = str(x).strip().upper().replace("BRAAK", "").strip()
    if s in ROMAN:
        return ROMAN[s]
    try:
        return float(s)
    except ValueError:
        return NA

if gse == "GSE243292":
    H["sample"] = gse + "_S" + o["orig_sampleID"].astype(str)
    H["donor_id"] = H["sample"]
    lib = pd.Series(o.index, index=o.index).str.split("-").str[2]
    H["batch_within_study"] = lib.fillna("nosuffix")
    at = o["orig_atscore"].astype(str)
    H["diagnosis_original"] = "AT score " + at
    H["diagnosis"] = at.map({"A-T-": "Control", "A+T-": "Pathological aging (amyloid only)", "A+T+": "AD"})
    H["disease_subtype"] = at.map({"A-T-": "Control", "A+T-": "Amyloid+ Tau- (pathological aging)", "A+T+": "Sporadic AD (A+T+)"})
    H["amyloid_tau_status"] = at
    H["apoe_genotype"] = o["orig_apoe"].astype(str).map(apoe_fmt)
    H["trem2_genotype"] = o["orig_trem2"].astype(str)
    H["author_cell_type"] = o["orig_final_celltype"].astype(str)
    H["metadata_source"] = "h5ad obs (sampleID, atscore, apoe, trem2)"
elif gse == "GSE303823":
    H["sample"] = gse + "_" + o["orig_sample"].astype(str)
    H["donor_id"] = H["sample"]
    g = o["orig_group"].astype(str)
    H["diagnosis_original"] = g
    H["diagnosis"] = g.map({"CTRL": "Control", "ADD": "AD", "DLB": "DLB", "PDD": "PDD"})
    H["disease_subtype"] = g.map({"CTRL": "Control", "ADD": "Sporadic AD (clinical dementia)", "DLB": "Dementia with Lewy bodies", "PDD": "Parkinson disease dementia"})
    H["sex"] = o["orig_sex"].astype(str)
    H["cognitive_status"] = g.map({"CTRL": "non-cognitively impaired", "ADD": "dementia", "DLB": "dementia", "PDD": "dementia"})
    H["author_cell_type"] = o["orig_cell.type"].astype(str)
    H["metadata_source"] = "Seurat meta.data (sample, group, sex)"
elif gse == "GSE284141":
    auth = pd.read_csv(OUT / "objects/01_raw/GSE284141_author_obs.csv.gz", index_col=0, low_memory=False)
    snum = pd.Series(o.index, index=o.index).str.rsplit("-", n=1).str[-1].astype(int)   # suffix = sample_number (background.md)
    don = auth.groupby("sample_number").agg({"Disease_subtype": "first", "sex": "first", "AAD": "first", "PMD": "first", "batch": "first"})
    H["sample"] = gse + "_" + snum.astype(str).str.zfill(2)
    H["donor_id"] = H["sample"]
    d = don.reindex(snum.values)
    d.index = o.index
    H["batch_within_study"] = d["batch"].astype(str)
    H["diagnosis_original"] = d["Disease_subtype"].astype(str)
    H["diagnosis"] = d["Disease_subtype"].map({"ADDS": "DSAD", "EOAD": "EOAD", "ctrl": "Control"})
    H["disease_subtype"] = d["Disease_subtype"].map({"ADDS": "Down syndrome AD", "EOAD": "Early-onset AD", "ctrl": "Control"})
    H["sex"] = d["sex"].astype(str)
    H["age_at_death"] = d["AAD"].astype(float)
    H["pmi_hours"] = d["PMD"].astype(float)
    H["author_qc_pass"] = o["orig_author_qc_pass"].astype(str).str.upper().eq("TRUE")
    H["metadata_source"] = "Seurat meta.data per sample_number (Disease_subtype, sex, AAD, PMD, batch); barcode suffix = sample_number"
elif gse == "GSE327289":
    H["sample"] = gse + "_" + o["orig_Sample"].astype(str)
    H["donor_id"] = gse + "_" + o["orig_Donor"].astype(str)
    H["batch_within_study"] = o["orig_Batch"].astype(str)
    dx = o["orig_Diagnosis"].astype(str)
    H["diagnosis_original"] = dx
    H["diagnosis"] = dx.map({"CTRL": "Control", "AD": "AD", "PSP": "PSP", "PiD": "PiD", "CBD": "CBD"})
    H["disease_subtype"] = dx.map({"CTRL": "Control", "AD": "AD", "PSP": "Progressive supranuclear palsy",
                                    "PiD": "Pick disease", "CBD": "Corticobasal degeneration"})
    H["sex"] = o["orig_Sex"].astype(str)
    H["age_at_death"] = pd.to_numeric(o["orig_Age"], errors="coerce")
    H["apoe_genotype"] = o["orig_APOE"].astype(str).map(apoe_fmt)
    H["braak_stage"] = o["orig_Braak"].map(braak_num)
    H["cerad"] = o["orig_CERAD"].astype(str).str.lower().replace({"nan": NA, "not assessed": NA, "na": NA})
    H["thal_phase"] = o["orig_Thal"].astype(str)
    H["author_cell_type"] = o["orig_CellTypeFinalAll"].astype(str)
    H["metadata_source"] = "Seurat meta.data (Sample, Donor, Batch, Diagnosis, Age, Sex, APOE, Braak, CERAD, Thal)"
elif gse == "GSE138852":
    lib = pd.Series(o.index, index=o.index).str.split("_", n=1).str[1]
    H["sample"] = gse + "_" + lib
    H["donor_id"] = H["sample"]                    # 2 donors pooled per library, not demultiplexed
    H["donor_pooled"] = True
    c = o["orig_oupSample.batchCond"].astype(str)
    H["diagnosis_original"] = c
    H["diagnosis"] = c.map({"AD": "AD", "ct": "Control"})
    H["disease_subtype"] = c.map({"AD": "Sporadic AD", "ct": "Control"})
    H["author_cell_type"] = o["orig_oupSample.cellType"].astype(str)
    H["metadata_source"] = "covariates.csv (batchCond); library = barcode suffix (pool of 2 donors)"
elif gse == "GSE287652":
    s = o["orig_sample"].astype(str)
    H["sample"] = gse + "_" + s
    H["donor_id"] = H["sample"]
    # CERAD/Braak per library from background.md (GEO sample titles); all donors asymptomatic at death
    cer = {"C1": "0", "C2": "0", "C3": "0", "C4": "0", "C5": "B", "AD1": "0", "AD2b": "B", "AD3b": "B", "AD4": "B", "AD5": "B"}
    brk = {"C1": 0, "C2": 0, "C3": 0, "C4": 0, "C5": 0, "AD1": 2, "AD2b": 2, "AD3b": 2, "AD4": 2, "AD5": 2}
    H["cerad"] = s.map(cer)
    H["braak_stage"] = s.map(brk).astype(float)
    ctrl = s.map(lambda x: cer.get(x) == "0" and brk.get(x) == 0)
    H["diagnosis_original"] = s.map(lambda x: f"{x} (CERAD {cer.get(x)}, Braak {brk.get(x)})")
    H["diagnosis"] = np.where(ctrl, "Control", "Preclinical AD neuropathology")
    sub = {"C5": "Amyloid only (CERAD B, Braak 0)", "AD1": "Tau only (CERAD 0, Braak II)"}
    H["disease_subtype"] = [("Control" if c else sub.get(x, "Incipient AD (CERAD B, Braak II)")) for x, c in zip(s, ctrl)]
    H["cognitive_status"] = "asymptomatic at death"
    H["author_cell_type"] = o["orig_author_major_from_subsets"].astype(str).replace({"nan": "not in subset objects", "": "not in subset objects"})
    H["metadata_source"] = "Seurat meta.data (sample); CERAD/Braak from background.md (GEO titles)"

# ---- cross-study harmonised AD pathology stage (user request: one clinical-stage column) ----
STAGE = {"Control": "1_Control",
         "Pathological aging (amyloid only)": "2_Intermediate/preclinical AD pathology",
         "Preclinical AD neuropathology": "2_Intermediate/preclinical AD pathology",
         "AD": "3_AD", "EOAD": "3_AD", "DSAD": "3_AD",
         "DLB": "4_Other neurodegenerative", "PDD": "4_Other neurodegenerative", "PSP": "4_Other neurodegenerative",
         "PiD": "4_Other neurodegenerative", "CBD": "4_Other neurodegenerative"}
H["ad_pathology_stage"] = H["diagnosis"].map(STAGE)
assert H["diagnosis"].notna().all(), H.loc[H["diagnosis"].isna(), "diagnosis_original"].unique()
assert H["sample"].notna().all()

# ---- per-study QC metrics on the study own gene set ----
a.obs = pd.concat([H, o.drop(columns=[c for c in o.columns if c in H.columns])], axis=1)
assert a.obs.columns.is_unique
a.var["mt"] = a.var_names.str.upper().str.startswith("MT-")
a.var["ribo"] = a.var_names.str.match(r"^RP[SL][0-9]")
a.var["hb"] = a.var_names.str.match(r"^HB[ABDEGMQZ][0-9]?$")
sc.pp.calculate_qc_metrics(a, qc_vars=["mt", "ribo", "hb"], percent_top=[20], log1p=True, inplace=True)
a.obs["n_genes_measured_in_study"] = a.n_vars
# only the obviously empty (skill template: min_genes=100) before doublet scoring
keep = a.obs["n_genes_by_counts"] >= 100
print(f"{gse}: {n0} cells loaded; {int((~keep).sum())} with <100 genes removed")
a = a[keep.values].copy()
a.obs_names = gse + ":" + a.obs_names.astype(str)
for c in a.obs.columns:
    if a.obs[c].dtype == object or str(a.obs[c].dtype) in ("str", "string"):
        a.obs[c] = a.obs[c].astype(str).replace({"nan": "NA"}).astype("category")
a.write_h5ad(OUT / "objects/02a_harmonised" / f"{gse}.h5ad", compression="gzip")
pd.DataFrame({"cell": a.obs_names, "sample": a.obs["sample"].astype(str).values}).to_csv(
    OUT / "objects/02a_harmonised" / f"{gse}_cells.csv", index=False)
sample_cols = ["donor_id", "donor_pooled", "batch_within_study", "diagnosis_original", "diagnosis",
               "disease_subtype", "ad_pathology_stage", "sex", "age_at_death", "pmi_hours", "apoe_genotype", "trem2_genotype",
               "amyloid_tau_status", "braak_stage", "cerad", "thal_phase", "cognitive_status", "technology", "chemistry",
               "cellranger_version", "sequencer", "intron_counting", "enrichment", "tissue_region", "region_group", "metadata_source"]
grp = a.obs.groupby("sample", observed=True)
ss = grp[sample_cols].first()
ss.insert(0, "study", gse)
ss["n_cells_loaded_min100genes"] = grp.size()
ss["n_author_qc_pass"] = grp["author_qc_pass"].sum()
ss["median_total_counts"] = grp["total_counts"].median()
ss["median_genes"] = grp["n_genes_by_counts"].median()
ss["median_pct_mt"] = grp["pct_counts_mt"].median()
ss.to_csv(OUT / "tables/02_qc" / f"{gse}_sample_sheet.csv")
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40)
print(ss.drop(columns=["technology", "sequencer", "metadata_source", "tissue_region"]).to_string())
print("DONE", gse, a.shape)
