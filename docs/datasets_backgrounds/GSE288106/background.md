# GSE288106 — Alterations in single-cell transcriptomic levels and cellular localisation of hnRNP proteins in Frontotemporal Lobar Degeneration

## Publication
- **DOI:** [10.1093/braincomms/fcag197](https://doi.org/10.1093/braincomms/fcag197) — Gatt A et al., *Brain Communications* (2026). "Transcriptomic and pathological analysis of the hnRNP network reveals glial involvement in ..." (PMID 42327368)
- Related: sister dataset GSE284141 (Farrell, DSAD/EOAD) from the same lab (Lashley group, UCL), same protocol and pipeline. **No overlap with it:** no shared 10x libraries (max 157 shared barcodes between any library pair = chance) and control donors differ (Lashley controls aged 69–101 vs Farrell 46–59, different PMDs). Identical `features.tsv.gz` content is simply the standard Cell Ranger GRCh38-2020-A reference.
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE288106

## Study overview
- **Organism / tissue:** Human post-mortem **frontal cortex grey matter**. **Disease is FTLD-TDP, NOT Alzheimer's disease.**
- **Technology:** single-nucleus RNA-seq, 10x Chromium 3' v3, NovaSeq 6000; Cell Ranger 7.1.0; Seurat 4.4 + SCTransform + scDblFinder.
- **Design:** 16 donors / 16 GSMs: 3 FTLD-TDP type A, 3 FTLD-TDP A with C9orf72 expansion, 5 FTLD-TDP type C, 5 controls; 3 batches.
- Examines hnRNP gene expression across cell types in FTLD-TDP subtypes, plus immunohistochemistry of hnRNP localisation.

## Files
| File | Size | Format | Contents |
|---|---|---|---|
| GSE288106_Lashley_seurat_object.rds.gz | 3.0 GB | Seurat v4.1.3 RDS, **double-gzipped** | QC'd, SCT-normalised, annotated object |
| GSE288106_Lashley_matrix.mtx.gz | 0.99 GB | 10x MatrixMarket (integer) | Combined counts, 36,601 x 200,550 |
| GSE288106_Lashley_barcodes.tsv.gz | 1.0 MB | 10x barcodes | 200,550 barcodes, suffix `-1`..`-18` |
| GSE288106_Lashley_features.tsv.gz | 0.3 MB | 10x features | 36,601 genes (Ensembl + symbol) |

## Dimensions
- **Cells/nuclei:** 93,833 in Seurat object (post-QC; 2,364–13,178 per donor). Combined mtx: 200,550 barcodes from **18** libraries (suffixes 1–18); libraries 3 and 4 (21,235 and 7,735 barcodes) are absent from the object and have no GSM.
- **Genes/features:** RNA assay 33,021 genes (symbols); SCT 30,584; mtx 36,601.

## Expression data
- **Raw counts:** yes — RNA `counts` integer; mtx integer.
- **Normalised data:** yes — SCT (`data`, `scale.data` 3,000 HVGs). RNA `data` = copy of counts.

## Metadata
- **Cell-level metadata:** yes, 18 columns: `sample_number` (1,2,5–18), `Sample_Group` (ctrl/ftd), `ftd_subtype` (ctrl 17,458 / TDPA 17,237 / C9 17,608 / TDPC 41,530), `sex`, `AAD` (age at death 53–101), `PMD`, `batch` (1–3), QC (`nCount_RNA`, `nFeature_RNA`, `percent.mt`, `percent.rb`, SCT counts), `SCT_snn_res.1`/`seurat_clusters` (41), `scDblFinder.class`, `cell_type`. `sample` column = barcode (useless).
- **Cell-type annotations:** yes — `cell_type`, 19 types: L2-3_intra_neuron, L3-5_intra_neuron, L5_extra neuron, L5-6_near_projecting_neuron, L6_intra neuron, L6/L6B_neuron, LAMP5/PVALB/SST/VIP_Interneurons, RELN_Interneuron, GFAP_Pos/GFAP_Neg_Astrocytes, Mature_Ols (26,813), OPCs, Microglia (8,932), Endothelial_cells, Pericytes, Fibroblasts.
- **Sample-level metadata (GEO characteristics):** tissue, sex (subtype in GSM title). GSM order matches `sample_number` 1,2,5,6,...,18 (subtype and sex verified).
- **Link cells → donors/clinical data:** directly in object.
- Embeddings: PCA (50), UMAP.

## Usability assessment
- **Usability score: 1/5** (for an AD atlas)
- The object itself is excellent (raw counts, SCT, 19 cell types, donor/sex/age/PMD in one object) but the disease is **FTLD-TDP, not AD**. Only the 5 control donors (17,458 nuclei, frontal cortex, aged 69–101) could serve as extra non-AD controls; it could also be a non-AD neurodegeneration comparator.
- Double-gzipped RDS (plain `readRDS()` fails).
- **How to load:**
  ```r
  con <- gzcon(gzfile("GSE288106_Lashley_seurat_object.rds.gz", "rb")); o <- readRDS(con); close(con)
  ctrl <- subset(o, ftd_subtype == "ctrl")
  ```
