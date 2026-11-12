# GSE138852 — A single-cell atlas of the human cortex reveals drivers of transcriptional changes in Alzheimer's disease in specific cell subpopulations

## Publication
- **DOI:** [10.1038/s41593-019-0539-4](https://doi.org/10.1038/s41593-019-0539-4) — Grubman A et al., *Nature Neuroscience* (2019). "A single-cell atlas of entorhinal cortex from individuals with Alzheimer's disease reveals cell-type-specific gene expression regulation." (PMID 31768052)
- Interactive browser (per GEO): http://adsn.ddnetbio.com
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE138852

## Study overview
- **Organism / tissue:** Human, post-mortem **entorhinal cortex** (Victorian Brain Bank).
- **Technology:** single-nucleus RNA-seq, 10x Chromium 3' v2, NextSeq 500; Cell Ranger with GRCh38 pre-mRNA reference (per GEO).
- **Design:** AD vs age-matched control. 8 GEO samples = 8 10x libraries, each pooling 2 individuals (16 total); only 6 libraries / 12 individuals (AD1–AD6, Ct1–Ct6) are in the supplied matrix ("count matrix for final 6 libraries analyzed").
- Identifies cell-type-specific AD changes, e.g. APOE repression in AD OPCs/astrocyte subpopulations and upregulation in an AD-specific microglial subpopulation; integrates TF regulatory modules with AD risk loci.

## Files
| File | Size | Format | Contents |
|---|---|---|---|
| `GSE138852_counts.csv.gz` | 12.5 MB | dense CSV (genes × cells) | UMI counts, 10,850 genes × 13,214 nuclei |
| `GSE138852_covariates.csv.gz` | 87 KB | CSV | Per-nucleus metadata (condition, cell type, subcluster) |

## Dimensions
- **Cells/nuclei:** 13,214 (post-QC; matches paper). Per library: AD1_AD2 3,028; AD3_AD4 2,605; AD5_AD6 1,040; Ct1_Ct2 1,122; Ct3_Ct4 3,043; Ct5_Ct6 2,376.
- **Genes/features:** 10,850 (gene symbols; already a filtered gene set, not the full transcriptome).

## Expression data
- **Raw counts:** yes — all 143.4 M values are non-negative integers (max 768).
- **Normalised data:** no.
- Other: none.

## Metadata
- **Cell-level metadata:** yes (`covariates.csv`, row names = `<barcode>_<library>`, e.g. `AAACCTGGTAGAAAGG_AD5_AD6`):
  | Column | Values |
  |---|---|
  | `oupSample.batchCond` | AD 6,673 / ct 6,541 |
  | `oupSample.cellType` | oligo 7,432; astro 2,171; OPC 1,078; unID 925; neuron 656; mg 449; doublet 405; endo 98 |
  | `oupSample.cellType_batchCond` | cell type × condition |
  | `oupSample.subclustID` | 43 subclusters (a1–a8, o1–o6, O1–O4, m1–m5, n1–n6, e1–e2, u1–u7, d1–d5) |
  | `oupSample.subclustCond` | condition of the subcluster (AD / ct / mixed) |
- **Cell-type annotations:** yes — 6 major types (+ unidentified, doublet) and 43 subclusters.
- **Sample-level metadata (GEO characteristics):** tissue, sample type, individuals (pair, e.g. AD5-AD6), disease state. Age/sex/Braak only in paper supplement.
- **Link cells → donors/clinical data:** only to **library (pair of donors)** via the barcode suffix; individuals within a library were not demultiplexed in the supplied data, so per-donor analysis is not possible.
- Embeddings: none.

## Usability assessment
- **Usability score: 3/5**
- Strengths: small, ready-to-use count matrix with cell-type and subcluster labels and AD/control; loads in seconds.
- Caveats: entorhinal cortex (AD-relevant but not neocortex); small (13k nuclei, 12 donors); only 10,850 genes kept; neurons strongly under-represented (656); donors pooled 2 per library, so donor-level pseudobulk/statistics are not possible; 10x v2 low depth.
- **How to load:**
```r
library(Seurat)
m  <- as.matrix(read.csv("GSE138852_counts.csv.gz", row.names = 1, check.names = FALSE))
md <- read.csv("GSE138852_covariates.csv.gz", row.names = 1)
obj <- CreateSeuratObject(as(m, "dgCMatrix"), meta.data = md[colnames(m), ])
```
