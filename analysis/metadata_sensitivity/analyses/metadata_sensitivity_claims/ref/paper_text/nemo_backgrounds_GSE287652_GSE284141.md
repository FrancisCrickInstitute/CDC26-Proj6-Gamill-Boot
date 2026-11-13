# GSE287652 — Cell-type specific profiling of human entorhinal cortex at the onset of Alzheimer's disease neuropathology [scRNA-seq]

## Publication
- **No publication linked on GEO** (no PMID in the series record).
- Preprint found by web search: bioRxiv [10.1101/2024.12.31.630881](https://doi.org/10.1101/2024.12.31.630881) — "Cell-type specific profiling of human entorhinal cortex at the onset of Alzheimer's disease neuropathology" (2024/2025; title identical to GEO series; PMC11722323). A possibly related later paper: "Neuronal transcriptional changes associated with incipient Alzheimer's disease neuropathology in entorhinal cortex" (PMC12727228) — not verified to use this series.
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE287652

## Study overview
- **Organism / tissue:** Human post-mortem **entorhinal cortex** (EC). All donors were **asymptomatic at death** — "AD" here means incipient AD neuropathology (CERAD B / Braak II), not clinical AD.
- **Technology:** single-nucleus RNA-seq, 10x 3' v3, NovaSeq 6000; Cell Ranger 5.0.0, Seurat 4.0.3, Scrublet; SCT integration. Some nuclei FACS-sorted (DyeCycle Ruby), protocols differ between samples.
- **Design:** 10 donors / 10 GSMs: C1–C4 (CERAD 0, Braak 0), C5 (CERAD B, Braak 0), AD1 (CERAD 0, Braak II), AD2b–AD5 (CERAD B, Braak II). Per GEO, C5 and AD1 were used for clustering but excluded from DE (amyloid levels did not match group).
- Finds early microglial/oligodendrocyte response to amyloid and impaired Reelin signalling in EC layer II neurons.

## Files
| File | Size | Format | Contents |
|---|---|---|---|
| GSE287652_General_clusters.RDS.gz | 2.6 GB | Seurat v4.0.1 RDS, **double-gzipped** | All nuclei, SCT-integrated, 34 clusters |
| GSE287652_Astro.rds.gz | 264 MB | Seurat v4.0.1, double-gzipped | Astrocyte subclustering (2,586) |
| GSE287652_Exc_neu_integrated_with_Leng.rds.gz | 578 MB | Seurat **v5.0.2**, double-gzipped | Excitatory neurons integrated with Leng et al. 2021 EC (12,924: 8,814 this study + 4,110 Leng) |
| GSE287652_Inh_neu.rds.gz | 259 MB | Seurat v4.0.1, double-gzipped | Inhibitory neurons (2,258) |
| GSE287652_Micro.rds.gz | 154 MB | Seurat v4.0.1, double-gzipped | Microglia (1,530) |
| GSE287652_Oligo.rds.gz | 675 MB | Seurat v4.0.1, double-gzipped | Oligodendrocytes (7,209) |
| GSE287652_OPC.rds.gz | 131 MB | Seurat v4.0.1, double-gzipped | OPCs (1,149) |

No per-sample raw matrices (GSM supplementary = NONE).

## Dimensions
- **Cells/nuclei:** 27,706 in General_clusters (post-QC; per donor: AD1 2,011, AD2b 1,140, AD3b 2,809, AD4 5,124, AD5 2,785, C1 2,054, C2 1,278, C3 1,700, C4 2,094, C5 6,711). All cells of the 6 subset objects (this-study cells) are contained in General_clusters (23,546 of 27,706; remaining 4,160 not in any subset, presumably vascular/other).
- **Genes/features:** RNA assay 36,601 (symbols; standard Cell Ranger GRCh38 2020-A); SCT 29,795; integrated 3,000. Exc/Leng object RNA has 48,361 features (union with Leng's older GENCODE annotation, e.g. RP11-… names).

## Expression data
- **Raw counts:** yes — RNA `counts` integer in every object.
- **Normalised data:** yes — RNA `data` log-normalised; SCT (`counts`, `data`, `scale.data`; 10 SCT models = per sample); `integrated` assay (3,000 genes, Seurat anchor integration). Exc object: Seurat v5 Assay5 with per-sample `data.N` layers.

## Metadata
- **Cell-level metadata:** yes but minimal: `sample` (AD1…C5), `nCount_RNA`, `nFeature_RNA`, `percent.mt`, `scrubletScore`, `nCount_SCT`, `nFeature_SCT`, `seurat_clusters`. Exc object adds Leng columns (`SampleID`, `PatientID`, `BraakStage`, `SampleBatch`, `subclusterAssignment` — Leng cells only) and `set` (Leng/Rodriguez).
- **Cell-type annotations:** **no explicit labels.** General_clusters has 34 numeric clusters only. Major class can be derived by membership in the subset objects (barcodes match exactly: Astro, Exc, Inh, Micro, Oligo, OPC); subclusters in each subset are numeric (Astro 5, Inh 9, Micro 7, Oligo 8, OPC 4, Exc 15).
- **Sample-level metadata (GEO characteristics):** tissue, cell type (all), treatment ("no AD symptoms at death"); CERAD and Braak stage in GSM title; library name (C1…AD5) in `!Sample_description`. No age/sex/PMD/APOE.
- **Link cells → donors/clinical data:** `sample` column (= GEO library name) → GSM title (CERAD/Braak).
- Embeddings: PCA (50), UMAP, tSNE in each object.

## Usability assessment
- **Usability score: 3/5**
- Strengths: human EC (AD-relevant early region), raw counts in a ready object, 10 donors with CERAD/Braak staging.
- Caveats: preclinical/incipient pathology only (no clinical AD, Braak ≤ II); small (27.7k nuclei); no cell-type labels (must reconstruct from subset objects or re-annotate); no age/sex in metadata; no peer-reviewed paper linked on GEO; all RDS files are gzip-compressed twice.
- **How to load:**
  ```r
  rd <- function(f) { con <- gzcon(gzfile(f, "rb")); on.exit(close(con)); readRDS(con) }
  o <- rd("GSE287652_General_clusters.RDS.gz"); DefaultAssay(o) <- "RNA"
  for (s in c("Astro","Exc_neu_integrated_with_Leng","Inh_neu","Micro","Oligo","OPC")) {
    x <- rd(paste0("GSE287652_", s, ".rds.gz")); o$major[colnames(o) %in% colnames(x)] <- s }
  ```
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
