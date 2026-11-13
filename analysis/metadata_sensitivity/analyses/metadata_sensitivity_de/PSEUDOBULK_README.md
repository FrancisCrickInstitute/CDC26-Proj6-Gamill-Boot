# Pseudobulk matrices from B2 (metadata sensitivity of differential expression)

Written by B2 on 2026-11-13 for B5 (the 59 published claims) and anyone else who needs donor pseudobulk. Read-only for everyone but B2. The original lives on NEMO; this copy sits beside B2's local `report.md`.

NEMO folder: `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_de/pseudobulk/`

- `exc/`: the custom team's six-study pool, `skills_custom/TIER1n2excGSE263468/final/TIER1n2excGSE263468_annotated.h5ad` (401,767 nuclei × 35,707 genes).
- `all/`: the custom team's seven-study pool, `skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad` (831,505 nuclei × 45,019 genes).

Checks: `validation.tsv` in each folder (every column sum equals the group's library size; counts are non-negative integers; every group is present). Jobs 63971604 (exc) and 63971605 (all) built the matrices; 63971826 and 63971827 the group tables; 63973161 ran the checks. Code: `scripts/01_pseudobulk.py`, `02_sample_tables.py`, `03_validate_pb.py`.

## What a column is

**One column = one sample (library) × one cell-type label: the sum of the raw counts of every nucleus in it.** Counts come from `layers/counts` (raw UMI counts, checked integer), read in 20,000-row chunks. Nothing is normalised, nothing is filtered by gene. Donor-level pseudobulk is the sum of a donor's columns for one label; most donors have one sample, but:

- GSE263468 (in `all/` only): 1 to 17 samples per donor (region × sort fraction × assay). Sum them for a donor-level profile, or keep them apart for region / sort / chemistry.
- GSE327289: five donors have two samples, one in each sub-study batch (`15MG`/`H85`, `107MG`/`H117`, `59MG`/`H257`, `7MG`/`H77`, `33MG`/`H299`). They share no barcodes (`check_multi_sample_donors_barcodes.tsv`), so they are separate libraries, not duplicate uploads; B2 sums them per donor.
- GSE138852: each library pools two donors; the library is the unit (B1's convention: `donor_id` = library).
- **GSE327289 batch (added 14:50 UTC):** every AD donor was sequenced in the AD-progression batch; the five two-library donors above are controls whose second library (`15MG`, `107MG`, `59MG`, `7MG`, `33MG`) is in the tauopathy batch. For AD against control, B2 leaves those five libraries out (list: `ref/exclude_gse327289_tauopathy_batch_controls.txt`, matched on `sample_id_harmonised`), so that AD and control are compared within one batch; no donor is lost. Summing them in moved endothelial, microglial and pericyte results substantially (`tables/batch_restriction_effect.tsv` in B2's local folder).
- GSE138852's pooled libraries have a sex since B1's 13:18 tables (the `pb_groups_*.tsv` were rebuilt then).
- **GSE327289's "microglial cell" columns are perivascular macrophages (added 15:45 UTC, after the review of B2):** the custom label is Microglia/PVM; GSE327289's authors label no microglia (7,172 PVM); PVM markers are 2-8 log2 higher and microglial markers 1-5 log2 lower than in the other studies. B2 leaves GSE327289 out of microglia and analyses it apart (`ref/exclude_all_gse327289.txt`, `ref/exclude_all_but_gse327289_shared_batch.txt`).

## Files

| File | Shape and orientation | What |
|---|---|---|
| `pb_class13__<class>.tsv.gz` | genes × groups; first column `gene` (symbol); one file per broad class | Counts per sample for that class. Genes with no count in that class are left out of the file |
| `pb_groups_class13.tsv` | one row per group | The sample table (below) for all class13 columns |
| `counts_class13.npz` | groups × genes (scipy CSR, `scipy.sparse.load_npz`) | The same counts, every gene; rows in `groups_class13.tsv` order, columns in `genes.tsv` order |
| `genes.tsv` | one row per gene | `var_index`, `symbol`, `ensembl_id`, `gene_key` of the object |
| `pb_author_<column>.tsv.gz` (exc only) | genes × groups | Counts per sample × **authors' label**, for each authors' label column held in the exc object |
| `pb_groups_author__<column>.tsv` (exc only) | one row per group | Sample table for those columns |
| `counts_author__<column>.npz` (exc only) | groups × genes | Same counts, every gene |
| `values_<column>.tsv` (exc only) | label × study | Nuclei per authors' label value and study |
| `class_map.tsv` | | Custom team `cell_type` → class13 name, nuclei per label |
| `sample_metadata.tsv` | one row per sample | The object's per-sample `obs` fields (constant within sample, checked) |
| `check_*.tsv`, `pseudobulk_log.json` | | QC cross-tabs, the cell filter used, totals |

Gene symbols can repeat (the objects' outer gene joins); sum rows with the same symbol before fitting. A gene absent from a study's matrix is zero there, not missing: in pooled models, give that study zero weight for the gene, or restrict to genes measured in every study used (`genes.tsv` does not carry the per-study `present_in_*` flags; zero total counts within a study is the practical test).

## The sample table (`pb_groups_*.tsv`)

| Column | Meaning |
|---|---|
| `group_id` | Column name in the count files |
| `sample_id` | The object's sample (library) ID |
| `sample_id_harmonised`, `donor_id` | B1's harmonised keys (`library_flags.tsv`, `donor_flags.tsv` in `analyses/metadata_structure/tables/`) |
| `study` | GEO series |
| `cell_type_label` | class13 name, or the authors' label value |
| `n_cells`, `lib_size` | Nuclei summed into the column; its total count |
| `condition` | B1's shared definition: `AD` (ad_path_stage High), `Control` (Low), `Intermediate`, `Non-AD dementia`, `Unknown` |
| `control_strict` | B1: whether a Control donor was diagnosed Control or only has low pathology |
| `diagnosis_b1`, `diagnosis_object` | Harmonised diagnosis (B1); the object's own `diagnosis` field (finer: DSAD, EOAD, DLB, PDD, Preclinical AD pathology, ...) |
| `sex_flag`, `apoe4_flag`, `age`, `age_flag`, `pmi_h`, `pmi_flag` | B1's donor flags (age/PMI split at the pool's median: exc 72 y / 26.5 h, all 73 y / 15.5 h) |
| `chemistry_flag`, `region_flag`, `sort_flag` | B1's library flags (per sample) |
| `donor_pooled` | True for GSE138852's two-donor libraries |

Condition in the exc object's own `ad_stage` field differs from B1's for GSE287652 only (5 of its 10 donors are "Early AD pathology" there, Control under the shared rule). GSE287652 has no AD donor, so it does not enter an AD-against-control contrast.

## Cell-type labels

**class13** = the custom team's `cell_type` mapped onto the thirteen common names of `cell_type_names.json` (branch `evals-technical`), through its spelling table plus explicit overrides (in `01_pseudobulk.py`):

| Custom label (exc / all) | class13 |
|---|---|
| Excitatory neuron / L2/3 IT, L4 IT, L5 IT, L5/6 NP, L6 CT, L6 IT, L6 IT Car3, L6b | glutamatergic neuron |
| Inhibitory neuron / Pvalb, Sst, Vip, Lamp5, Chandelier | GABAergic interneuron |
| Astrocyte | astrocyte |
| Oligodendrocyte | oligodendrocyte |
| OPC | oligodendrocyte precursor cell |
| Microglia/PVM / Microglia-PVM | microglial cell (perivascular macrophages included) |
| Endothelial | endothelial cell |
| Pericyte/SMC / Pericyte | pericyte (exc: smooth muscle cells included) |
| — / SMC | smooth muscle cell (all only) |
| VLMC/Fibroblast / VLMC | fibroblast |
| T/NK lymphocyte / Lymphocyte (T/NK) | T cell (NK cells included) |
| Ependymal / Ependymal-like | ependymal cell |
| Doublet/ambient, Low quality/stress / Doublet (neuron-glia), Doublet (astro-oligo), Low-quality / mixed, Neuron, unresolved | left out |

Cell filter for class13: exc `qc_recommended_keep == true` (384,354 nuclei kept); all `predicted_doublet != true` (778,005 kept; that object has no keep column). "brain vascular cell" is not produced (no label maps to it).

**Authors' labels (exc only)**, every nucleus carrying the label, whatever the team's QC flag (the authors' own QC made those sets): `author_cell_type` (all six studies, the custom team's copy of each study's author label), and the source columns `orig_final_celltype` (GSE243292), `orig_cell.type` (GSE303823), `orig_MajorCellType` and `orig_CellTypeFinalAll` (GSE327289), `orig_oupSample.cellType` and `orig_oupSample.subclustID` (GSE138852), `orig_seurat_clusters` (GSE287652). Which value is which is in `values_<column>.tsv`. Labels were not checked against the papers by B2. These are not blind labels.

## Donors per condition with at least 10 nuclei (class13)

| Class | exc AD | exc Control | all AD | all Control |
|---|---|---|---|---|
| glutamatergic neuron | 24 | 20 | 44 | 39 |
| GABAergic interneuron | 26 | 23 | 44 | 40 |
| astrocyte | 35 | 29 | 48 | 40 |
| oligodendrocyte | 27 | 23 | 44 | 35 |
| oligodendrocyte precursor cell | 27 | 23 | 44 | 34 |
| microglial cell | 43 | 30 | 60 | 40 |
| endothelial cell | 40 | 23 | 40 | 23 |
| pericyte | 39 | 22 | 42 | 27 |
| fibroblast | 27 | 18 | 14 | 6 |
| T cell | 18 | 7 | 20 | 10 |
| smooth muscle cell | — | — | 16 | 6 |
| ependymal cell | 0 | 0 | 0 | 0 |

(Counts include GSE287652's controls, which have no AD donor in their study.)
