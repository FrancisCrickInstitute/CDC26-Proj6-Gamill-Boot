# GSE188545 — A single-cell atlas of human brain middle temporal gyrus reveals sex-specific and cell-type-specific gene expression regulation in Alzheimer's disease

## Publication
- **DOI:** [10.1101/2023.02.18.23286037](https://doi.org/10.1101/2023.02.18.23286037) — Zhang L et al., *medRxiv* preprint (2023). "Single-cell transcriptomic atlas of Alzheimer's disease middle temporal gyrus reveals region, cell type and sex specificity …" (title truncated in PubMed lookup) (PMID 36865305; preprint)
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE188545

## Study overview
- **Organism / tissue:** Human post-mortem **middle temporal gyrus (MTG)** cortex.
- **Technology:** snRNA-seq (sucrose-gradient nuclei), 10x Chromium 3' v3; NovaSeq 6000 S4; Cell Ranger 3.0.2 (GEO) against GRCh38 pre-mRNA reference.
- **Design:** 12 donors / 12 GEO samples: 6 AD (AD02, AD04, AD12, AD16, AD17, AD30) and 6 healthy controls (HC03, HC07, HC14, HC19, HC35, HC37). Diagnosis is only encoded in sample titles. Same lab/protocol as GSE202210 (PD prefrontal cortex).
- Profiles MTG nuclei in AD vs controls with emphasis on sex-specific and cell-type-specific expression changes.

## Files
| File | Size | Format | Contents |
|---|---|---|---|
| GSE188545_RAW.tar | 670 MB | tar of 12 x 10x triplets | `GSM*_<ID>MTG_barcodes.tsv.gz`, `_genes.tsv.gz`, `_matrix.mtx.gz` |
| filelist.txt | 3 KB | text | GEO tar listing |

## Dimensions
- **Cells/nuclei:** 81,975 barcodes (Cell Ranger *filtered* matrices). Per sample: AD02 2,929; AD12 7,303; AD30 9,949; AD04 4,673; AD16 5,942; AD17 6,330; HC14 5,474; HC19 10,284; HC35 1,301; HC03 5,747; HC07 11,207; HC37 10,836.
  Min UMI/barcode 500 in all except AD02 (min 310, median 591 UMI, 419 genes — poor-quality library). Others: median 1.8k–8.5k UMI.
- **Genes/features:** 33,538 (Ensembl ID + symbol, "Gene Expression"; header says Cell Ranger 3.1.0).

## Expression data
- **Raw counts:** yes — `%%MatrixMarket ... integer`; all sampled values integer.
- **Normalised data:** no.
- Other: none.

## Metadata
- **Cell-level metadata:** no (barcodes only).
- **Cell-type annotations:** no.
- **Sample-level metadata (GEO characteristics):** sample type (total brain nuclei), tissue (MTG), state (postmortem); diagnosis only via title prefix (AD/HC). **No sex, age, PMI, Braak or APOE on GEO** despite the study's sex focus (would need paper supplementary tables).
- **Link cells → donors/clinical data:** via per-sample files + GSM titles.
- Embeddings: none.

## Usability assessment
- **Usability score: 3/5**
- Strengths: human AD cortex (MTG, strongly affected region), balanced 6 vs 6, clean filtered integer counts.
- Caveats: needs QC/annotation from scratch; no sex/age/pathology on GEO; AD02 and HC35 are low-quality/small libraries; publication is a preprint.
- **How to load:**
```r
library(Seurat)
# after extracting the tar to a scratch dir:
m <- ReadMtx("GSM5685288_AD12MTG_matrix.mtx.gz", cells = "GSM5685288_AD12MTG_barcodes.tsv.gz",
             features = "GSM5685288_AD12MTG_genes.tsv.gz")
so <- CreateSeuratObject(m, project = "AD12MTG"); so$diagnosis <- "AD"
```
