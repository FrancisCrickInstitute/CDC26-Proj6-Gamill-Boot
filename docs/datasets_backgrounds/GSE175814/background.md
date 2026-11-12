# GSE175814 — Single cell RNA sequencing analysis of human Alzheimer's disease brain samples reveal neuronal and glial specific cells differential expression

## Publication
- **DOI:** [10.1371/journal.pone.0277630](https://doi.org/10.1371/journal.pone.0277630) — Soreq L et al., *PLoS One* (2023). "Single-cell RNA sequencing analysis of human Alzheimer's disease brain samples reveals neuronal and glial specific cells differential expression" (PMID 36827281)
- Raw reads: controlled access at ENA (PRJEB45359 / ERP129456).
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE175814

## Study overview
- **Organism / tissue:** Human post-mortem brain. AD samples annotated (GEO) as "BA41/42, BA 6/8, anterior hippocampal cortex" (i.e. auditory/temporal cortex, premotor/frontal cortex and hippocampal cortex — apparently pooled or unspecified per library); control samples only "Brain tissue" (region not stated).
- **Technology:** snRNA-seq ("single nuclei were isolated"), 10x Chromium 3' v3 kit; NovaSeq 6000; Cell Ranger 3.1.0 output (GEO processing text also mentions "Icell8 ranger" — inconsistent).
- **Design:** 4 GEO samples: 2 AD (A1, A3; Braak III–IV) and 2 controls (A2, A4). Donor count per GEO = 4 libraries (2 AD individuals + 2 controls).
- Small pilot study reporting AD-associated expression changes in astrocyte, oligodendrocyte and microglia markers (e.g. SOX2).

## Files
| File | Size | Format | Contents |
|---|---|---|---|
| GSE175814_RAW.tar | 284 MB | tar of 4 x 10x triplets | `GSM*_A{1-4}_barcodes.tsv.gz`, `_features.tsv.gz`, `_matrix.mtx.gz` |
| filelist.txt | 1 KB | text | GEO tar listing |

## Dimensions
- **Cells/nuclei:** 28,769 barcodes total (A1 6,223; A2 6,262; A3 5,332; A4 10,952). These are Cell Ranger *filtered* matrices (min 500–669 UMI per barcode; median 3.4k–5.6k UMI, 1.7k–2.5k genes per nucleus). Matches GEO-stated barcode counts.
- **Genes/features:** 33,538 (Ensembl IDs + symbols, all "Gene Expression"; 10x GRCh38 reference).

## Expression data
- **Raw counts:** yes — MatrixMarket `integer` header, all sampled values integer.
- **Normalised data:** no.
- Other: none.

## Metadata
- **Cell-level metadata:** no (barcodes only; no clusters/cell types/UMAP provided).
- **Cell-type annotations:** no.
- **Sample-level metadata (GEO characteristics):** sample title (AD vs control), tissue (AD: three regions listed; control: "Brain tissue"), Braak stage (AD only: III–IV). No age, sex, PMI, APOE.
- **Link cells → donors/clinical data:** via per-sample file names (A1–A4) + GSM titles.
- Embeddings: none.

## Usability assessment
- **Usability score: 2/5**
- Strengths: clean filtered 10x integer counts; easy to load.
- Caveats: only 2 AD vs 2 controls; brain regions mixed/poorly specified (controls region unknown); no cell-level annotation or clinical covariates; inconsistent processing description on GEO.
- **How to load:**
```r
library(Seurat)
# extract GSE175814_RAW.tar to a scratch dir first, then per sample:
m <- ReadMtx(mtx = "GSM5348374_A1_matrix.mtx.gz", cells = "GSM5348374_A1_barcodes.tsv.gz",
             features = "GSM5348374_A1_features.tsv.gz")
so <- CreateSeuratObject(m, project = "A1_AD")
```
