# GSE327289 — Cerebrovascular Single-Nucleus RNA-Seq Reveals Heat Shock Activation and Vascular Remodeling in Alzheimer's Disease and Primary Tauopathies

## Publication
- **DOI:** [10.21203/rs.3.rs-10197270/v1](https://doi.org/10.21203/rs.3.rs-10197270/v1). Estrella LD et al., *Research Square* (2026, preprint). "Cerebrovascular Single-Nucleus RNA-Seq Reveals Heat Shock Activation and Vascular Remodeling…" (PMID 42523523)
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE327289

## Study overview
- **Organism / tissue:** Human post-mortem **inferior temporal gyrus (BA20)**, which is cortex. The data are **vascular / non-neuronal nuclei only**: NeuN-/OLIG2- FACS-enriched, keeping endothelial cells, pericytes, SMCs, fibroblasts, PVMs and immune cells.
- **Technology:** snRNA-seq, 10x Chromium 3' v3, NovaSeq 6000, Cell Ranger 3.0.0 (pre-mRNA reference).
- **Design:** 71 donors in 2 batches:
  - "AD Progression": 16 AD + 7 controls
  - "Tauopathy": 7 CBD + 8 Pick's disease + 33 PSP + 5 controls (re-used from the AD batch)
  - 76 GSMs in total. Control donors 1–5 have a GSM in each batch.
- The authors find disease-specific vascular transcriptional programs, a heat-shock response shared across AD and tauopathies, and stronger vascular remodelling in AD. AD-GWAS genes are dysregulated in vascular cells.

## Files
| File | Size | Format | Contents |
|---|---|---|---|
| GSE327289_Vascular_Cells.rds | 509 MB | Seurat v5 object (5.0.2) | All 37,265 vascular/immune nuclei with counts, normalised data, harmony/UMAP, and clinical plus cell-type metadata |
| GSE327289_RAW.tar | 273 MB | tar of 76 x 10x MTX triplets | Per-GSM filtered matrices: features file has symbol + type only (17,191 genes); barcodes like `AD_<bc>-1_6289-MW-0029` or `Tauopathy_7MG_<bc>` |

## Dimensions
- **Cells/nuclei:** 37,265 in the RDS. The RAW.tar per-GSM files sum to 43,648 barcodes, but 37,265 are unique. The 5 control donors' GSM pairs (e.g. H77 / 7MG) contain **identical matrices**: both batches are merged into each file, so 6,383 barcodes are duplicates.
- **Genes/features:** 17,191 gene symbols (already filtered; no Ensembl IDs)

## Expression data
- **Raw counts:** yes. The RNA `counts` layer is dgCMatrix integer (1–634), and the MTX files are integer with a minimum of 1,040 UMI per cell (post-QC).
- **Normalised data:** yes. The `data` layer is log-normalised, and `scale.data` covers 2,000 HVGs.
- Other: reductions pca (30), harmony (20) and umap (2).

## Metadata
- **Cell-level metadata:** yes (31 columns):
  - Sample identity: orig.ident, Barcode, Sample (76 levels), Batch, Donor (71)
  - Clinical: PathGroup, Age, Sex, APOE (3/3, 3/4, 2/3, 4/4), Region (BA20), Diagnosis (CTRL 8,430 / AD 9,182 / PSP 14,333 / PiD 3,008 / CBD 2,312 cells)
  - Neuropathology: ADNC_A, ADNC_B, ADNC_C, Thal, Braak (0–VI), CERAD, HT7_SIMOA_Aggregated_Tau, IR_3D6_Averaged (Aβ)
  - QC: nCount_RNA, nFeature_RNA, percent.mt, doublet_scores, predicted_doublets
  - Clusters: RNA_snn_res.0.1 to 0.4
  - Cell types: MajorCellType, CellTypeFinalAll
- **Cell-type annotations:** yes:
  - MajorCellType (7): Endothelial, PVM, Immune, Pericytes, Fibroblasts, SMC, Unknown
  - CellTypeFinalAll (12): Capillary EC, Venous EC, Arterial EC, PVM, Pericytes, Fibroblasts, SMC, CD8 T, CD4 T, other T, NK, Unknown
- **Sample-level metadata (GEO characteristics):** age, sex, batch, tissue and cell type, with diagnosis and donor number in the sample title
- **Link cells → donors/clinical data:** directly, through the Donor / Diagnosis / Braak / APOE columns in meta.data
- **Embeddings:** PCA, Harmony, UMAP

## Usability assessment
- **Usability score: 3/5**
- Strengths:
  - Human AD temporal cortex with a polished Seurat v5 object: raw plus normalised data, rich clinical and neuropathology metadata, and fine vascular annotation.
  - Includes AD vs control plus other tauopathies.
- Caveats:
  - Covers vascular and immune cells only (no neurons or glia).
  - Moderate AD numbers: 16 AD donors with ~9k cells.
  - Gene set is filtered to 17,191 symbols.
  - In the RAW.tar, the control GSM pairs are duplicates, so use the RDS.
- **How to load:**
```r
library(Seurat)
so <- readRDS("GSE327289_Vascular_Cells.rds")   # Seurat v5, Assay5 'RNA'
counts <- LayerData(so, assay = "RNA", layer = "counts"); table(so$Diagnosis, so$CellTypeFinalAll)
```
