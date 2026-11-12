# GSE308007 — Spatial and single cell transcriptomics in the human Entorhinal Cortex across diverse risk of Alzheimer's disease

## Publication
- **DOI:** [10.1101/2025.11.20.689483](https://doi.org/10.1101/2025.11.20.689483). Huuki-Myers LA et al., *bioRxiv* (2025, preprint). "APOE E4 Alzheimer's Risk Converges on an Oligodendrocyte Subtype in the Human Entorhinal Cortex" (PMID 41332786)
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE308007

## Study overview
- **Organism / tissue:** Human post-mortem **entorhinal cortex (ERC)**. The donors are **neurotypical, with no AD diagnosis**. The contrast is **APOE E2 vs E4 carriers** (AD *risk*), in African- and European-ancestry donors of both sexes.
- **Technology:** snRNA-seq, 10x Chromium 3' v3.1, NovaSeq 6000, Cell Ranger 7.2.0.
- **Design:** 31 donors and 31 GEO samples (one snRNA-seq library per donor), sequenced in two batches (round1 = 12, round2 = 19).
- The paper pairs 10x Visium and snRNA-seq from the same 31 donors. It reports 38 snRNA subtypes across 8 broad types and 9 Visium spatial domains, and an APOE4-associated pre-myelinating oligodendrocyte subcluster.

### Modalities: what is on GEO and what is not
- **snRNA-seq (on GEO):** all 31 GSMs (`*_ERC_SVB_*`) are Chromium snRNA-seq libraries. The extract protocol describes nuclei isolation and 3' v3.1 libraries.
- **Spatial / Visium (not on GEO):** the RAW.tar holds no spatial files (no tissue positions, images or spot matrices), and the series links to no sub- or super-series. The Visium data are described only in the summary; they are presumably released elsewhere (dbGaP / web apps per GEO).
- Raw FASTQs are in dbGaP (controlled access).

## Files
| File | Size | Format | Contents |
|---|---|---|---|
| GSE308007_RAW.tar | 3.7 GB | tar of 31 x 10x MTX triplets | `GSM*_<N>c_ERC_SVB_{barcodes.tsv.gz, features.tsv.gz, matrix.mtx.gz}`: **raw/unfiltered** Cell Ranger matrices |

## Dimensions
- **Cells/nuclei:**
  - The matrices are **unfiltered droplet matrices**: 38,480,710 barcodes in total across 31 samples (0.58–1.73 M per sample).
  - **Estimated** cells: in 2 samples, 2,819 (5c) and 4,956 (1c) barcodes have ≥500 UMIs (3,721 / 5,745 at ≥200). Extrapolating gives roughly **~120k nuclei** in total. This is a rough estimate; the authors' final QC count was not verified.
- **Genes/features:** 38,606 (Ensembl ID plus symbol, all Gene Expression; no peaks)

## Expression data
- **Raw counts:** yes. The MatrixMarket header is `integer`, and all sampled values are integers.
- **Normalised data:** no
- Other: no processed object. There are no spatial data in this GEO series.

## Metadata
- **Cell-level metadata:** **no.** There are no cluster or cell-type tables.
- **Cell-type annotations:** no (the 38 subtypes from the paper are not provided here)
- **Sample-level metadata (GEO characteristics):** tissue and batch (round1/round2) only. **APOE genotype, ancestry, sex and age are NOT on GEO.** They must come from the paper's supplement or the dbGaP release.
- **Link cells → donors/clinical data:** per-sample files map 1:1 to a donor/GSM (library name `<N>c_ERC_SVB`). The clinical join needs the supplementary donor table.
- **Embeddings:** none

## Usability assessment
- **Usability score: 2/5**
- Strengths:
  - Relevant region: ERC, one of the earliest AD-affected cortical regions.
  - Large cohort: 31 donors with diverse ancestry, and integer counts.
- Caveats:
  - Only unfiltered droplet matrices (~38 M barcodes): cell calling, ambient removal, QC and annotation are needed from scratch.
  - No donor metadata on GEO, so the APOE / ancestry / sex mapping must come from the paper.
  - The donors are not AD (neurotypical APOE E2 vs E4 carriers).
  - The spatial modality is absent from this series.
- **How to load:**
```r
library(Seurat); library(DropletUtils)
# after extracting one sample's triplet into its own dir (rename to barcodes.tsv.gz/features.tsv.gz/matrix.mtx.gz)
m <- Read10X("GSM9235546_1c/")              # unfiltered
e <- emptyDrops(m); m <- m[, which(e$FDR < 0.001)]
s <- CreateSeuratObject(m, project = "1c_ERC")
```
