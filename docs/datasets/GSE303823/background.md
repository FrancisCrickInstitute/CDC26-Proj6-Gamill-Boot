# GSE303823 — Single-nucleus transcriptomics reveals distinct myelin-enriched microglia and increased MSR1-mediated phagocytosis as common features across dementia subtypes

## Publication
- **DOI:** [10.1186/s13073-025-01519-4](https://doi.org/10.1186/s13073-025-01519-4) — Chia SY et al., *Genome Medicine* (2025). "Single-nucleus transcriptomics reveals a distinct microglial state and increased MSR1-mediated phagocytosis as common features across dementia subtypes" (PMID 40826098)
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE303823

## Study overview
- **Organism / tissue:** Human post-mortem **prefrontal cortex**.
- **Technology:** snRNA-seq, 10x Chromium Single Cell 3' v3; Illumina HiSeq 4000; Cell Ranger 3.1.0, GRCh38 (GEO).
- **Design:** 20 donors / 20 GEO samples: 4 AD (ADD_4–7), 4 non-cognitively-impaired controls (CTRL_4–7), 6 dementia with Lewy bodies (DLB), 6 Parkinson's disease dementia (PDD). Ages 73–92 (GEO; individual ages not provided).
- Compares cell-type-specific transcriptomes across three dementia subtypes vs controls; reports increased microglial proportions in all dementias and a myelin-enriched microglia (MEM) subcluster with elevated MSR1. Only 4 AD + 4 control donors; the rest are Lewy-body dementias.

## Files
| File | Size | Format | Contents |
|---|---|---|---|
| GSE303823_rna_annotated.rds | 14.6 GB | Seurat v4 object (.rds, uncompressed) | Integrated, annotated object for all 20 samples (RNA + SCT assays, PCA/UMAP, metadata) |

No per-sample count files on GEO (GSM supplementary = NONE).

## Dimensions
- **Cells/nuclei:** 87,470 (post-QC; DoubletFinder/scDblFinder singlets only).
  Per sample: ADD_4 10,796; ADD_5 5,985; ADD_6 9,511; ADD_7 7,200; CTRL_4 7,804; CTRL_5 3,642; CTRL_6 9,568; CTRL_7 1,121; DLB_2 6,783; DLB_4 281; DLB_5 848; DLB_6 4,883; DLB_7 4,987; DLB_8 3,882; PDD_1 390; PDD_2 303; PDD_4 327; PDD_5 3,060; PDD_7 2,051; PDD_9 4,048.
  By group: AD 33,492; CTRL 22,135; DLB 21,664; PDD 10,179.
- **Genes/features:** RNA assay 33,538 (gene symbols, 10x GRCh38 reference); SCT assay 27,139.

## Expression data (verified by loading in Seurat 5.0.0 container; object version 4.1.4)
- **Raw counts:** yes — `RNA` assay `counts` slot, integer UMI counts (33,538 x 87,470, dgCMatrix).
  Note: `RNA@data` is identical to counts (not log-normalised).
- **Normalised data:** yes — `SCT` assay (active): `counts` (corrected integer), `data` (log1p), `scale.data` (5,735 genes x 87,470).
- Reductions: `pca` (20 dims), `umap`.

## Metadata
- **Cell-level metadata:** yes — 35 columns. Key ones:
  - `sample` (20 levels, e.g. ADD_4, CTRL_5, DLB_2, PDD_9) — note naming differs slightly from GEO titles (e.g. `DLB_4` vs GEO "DLB4", `PDD_1` vs "PDD1").
  - `group` (factor: CTRL, ADD, DLB, PDD) — diagnosis.
  - `sex` (F/M; 48,246 F / 39,224 M nuclei).
  - `cell.type` (8 major types).
  - QC: `nCount_RNA`, `nFeature_RNA`, `percent.mt`, `nCount_SCT`, `nFeature_SCT`.
  - Clusters: `seurat_clusters` / `RNA_snn_res.0.8` (47), `SCT_snn_res.0.8` (25).
  - Doublet calls: `DoubletFinder`, `scDblFinder` (all "Singlet"), plus ~20 per-sample `pANN_*` columns (mostly NA).
  - `orig.ident` uninformative ("SeuratProject"). Idents = seurat_clusters (0–46).
- **Cell-type annotations:** yes, major class only — Oligodendrocyte 32,021; Inhibitory neuron 19,215; Excitatory neuron 17,671; Astrocyte 8,905; OPC 3,852; Microglia 3,620; Ependymal cell 1,139; Endothelial cell 1,047. (Microglial subclusters e.g. MEM from the paper are not in the metadata.)
- **Sample-level metadata (GEO characteristics):** tissue, disease group only. Submitters state individual age/sex are unavailable (though `sex` is in the object).
- **Link cells → donors/clinical data:** directly via `sample` / `group` / `sex` columns. No age, PMI, Braak or APOE.
- Embeddings: PCA (20), UMAP present. Cell names `<barcode>-1--<sample>`.

## Usability assessment
- **Usability score: 4/5**
- Strengths: human prefrontal cortex; one-step load; raw integer counts + SCT; cell-type labels; diagnosis and sex per cell.
- Caveats: only 4 AD vs 4 control donors (remaining 12 are DLB/PDD — subset by `group`); no Braak/age/APOE; several DLB/PDD samples have very few nuclei (<400); coarse annotation only; large file (14.6 GB, ~35 s to load, needs ~60+ GB RAM).
- **How to load:**
```r
library(Seurat)
so <- readRDS("data/GSE303823/GSE303823_rna_annotated.rds")
ad <- subset(so, subset = group %in% c("ADD", "CTRL"))
counts <- GetAssayData(ad, assay = "RNA", slot = "counts")
table(ad$sample, ad$cell.type)
```
