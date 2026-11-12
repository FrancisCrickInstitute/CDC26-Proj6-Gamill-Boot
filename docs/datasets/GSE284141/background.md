# GSE284141 — Increased APOE abundance in the brain in Down syndrome-Alzheimer's disease compared with early onset-Alzheimer's disease is associated with elevated APP and C-terminal fragment abundance

## Publication
- **DOI:** [10.1007/s00401-025-02889-0](https://doi.org/10.1007/s00401-025-02889-0) — Farrell C et al., *Acta Neuropathologica* (2025). "Apolipoprotein E abundance is elevated in the brains of individuals with Down syndrome-Alzheimer's disease" (PMID 40387921)
- Related: bioRxiv preprint of the same study, [10.1101/2025.02.24.639862](https://doi.org/10.1101/2025.02.24.639862) (PMID 40060680)
- Sister dataset from the same lab/pipeline: GSE288106 (Lashley, FTLD frontal cortex). **No overlap:** different donors (control ages/PMDs differ; see below) and no shared 10x libraries (max 157 shared barcodes between any pair of libraries, i.e. chance level). The two `features.tsv.gz` files have identical content only because both use the standard Cell Ranger GRCh38 (2020-A) reference (36,601 genes).
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE284141

## Study overview
- **Organism / tissue:** Human post-mortem **frontal cortex grey matter** (UK brain bank cases).
- **Technology:** single-nucleus RNA-seq, 10x Chromium 3' v3, NovaSeq 6000 (~100k reads/nucleus); Cell Ranger 7.1.0; Seurat 4.4, SCTransform, scDblFinder.
- **Design:** 16 donors / 16 GSMs: 8 Down syndrome-AD (DSAD), 4 early-onset AD (EOAD), 4 healthy controls; 2 sequencing batches.
- Proteomics showed several chr21-encoded proteins and APOE are elevated in DSAD vs EOAD; snRNA-seq on the same cases localised raised APOE transcription to astrocyte, endothelial and pericyte subtypes.

## Files
| File | Size | Format | Contents |
|---|---|---|---|
| GSE284141_Farrell_seurat_object.rds.gz | 3.0 GB | Seurat v4.1.3 RDS, **double-gzipped** | QC'd, SCT-normalised, clustered object with donor metadata |
| GSE284141_Farrell_matrix.mtx.gz | 1.08 GB | 10x MatrixMarket (integer) | Combined count matrix, 36,601 x 178,406 |
| GSE284141_Farrell_barcodes.tsv.gz | 0.9 MB | 10x barcodes | 178,406 barcodes, suffix `-1`..`-16` = sample number |
| GSE284141_Farrell_features.tsv.gz | 0.3 MB | 10x features | 36,601 genes (Ensembl ID + symbol) |

## Dimensions
- **Cells/nuclei:** 89,649 in the Seurat object (post-QC, all scDblFinder singlets; 1,494–7,888 per donor). Combined mtx: 178,406 barcodes (Cell Ranger filtered, pre-QC; 3,457–17,275 per sample).
- **Genes/features:** Seurat RNA assay 33,738 genes (symbols); SCT 31,743; mtx 36,601 (Ensembl + symbol).

## Expression data
- **Raw counts:** yes — RNA `counts` integer UMIs; mtx integer (`matrix coordinate integer`).
- **Normalised data:** yes — SCT assay (`data` log1p of corrected counts; `scale.data` 3,000 HVGs). Note: RNA `data` slot is a copy of raw counts (no LogNormalize).
- Other: none.

## Metadata
- **Cell-level metadata:** yes, 15 columns: `sample_number` (1–16 = donor), `Disease_subtype` (ADDS 48,324 / EOAD 16,658 / ctrl 24,667 cells), `sex`, `AAD` (age at death, 45–67), `PMD` (post-mortem delay, h), `batch` (Batch1/2), `nCount_RNA`, `nFeature_RNA`, `percent.mt`, `percent.rb`, `nCount_SCT`, `nFeature_SCT`, `seurat_clusters` (38), `scDblFinder.class` (all singlet). Note `sample` column is just the cell barcode (useless).
- **Cell-type annotations:** **no** — only 38 unlabelled Seurat clusters (SCT_snn). Annotation must be redone (marker genes / label transfer).
- **Sample-level metadata (GEO characteristics):** tissue, sex, disease (Down Syndrome / Early-onset AD / Healthy control). GSM order = `sample_number` (GSM8678741 = 1 ... GSM8678756 = 16; sex verified to match). No Braak/APOE in GEO or object.
- **Link cells → donors/clinical data:** directly via `sample_number` / barcode suffix in the object.
- Embeddings: PCA (50), UMAP.

| sample_number | group | sex | AAD | PMD | nuclei |
|---|---|---|---|---|---|
| 1,3,4,6,9,11,12,14 | DSAD | M,F,M,F,M,M,F,F | 55,60,53,45,67,63,48,58 | 77,13,84,9,4,40,24,48 | 4.4k–7.9k |
| 2,8,10,16 | EOAD | M,F,F,F | 59,67,58,63 | 44,47,70,11 | 1.5k–6.7k |
| 5,7,13,15 | ctrl | M,M,M,F | 53,46,47,59 | 19,24,29,19 | 5.1k–7.9k |

## Usability assessment
- **Usability score: 4/5**
- Strengths: human AD frontal cortex; raw counts + SCT + donor/diagnosis/sex/age/PMD in cell metadata; also full Cell Ranger filtered matrix for re-QC.
- Caveats: **no cell-type labels**; AD cases are DSAD (trisomy 21) and EOAD, not sporadic late-onset AD; only 4 controls; controls are relatively young (46–59). The RDS is gzip-compressed twice — plain `readRDS()` fails with "unknown input format".
- **How to load:**
  ```r
  con <- gzcon(gzfile("GSE284141_Farrell_seurat_object.rds.gz", "rb")); o <- readRDS(con); close(con)
  # or: gunzip -c file.rds.gz > file.rds ; readRDS("file.rds")
  ```
