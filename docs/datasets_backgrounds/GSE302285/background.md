# GSE302285 — Single Cell Transcriptomics of Refractory Epilepsy (RE) patients in Colombia

## Publication
- **DOI:** none. No publication is linked on GEO (no PMID). One web search found no preprint, so treat it as unpublished. Contributors on GEO: Diaz-Riaño J, Duitama J.
- Related: BioProject PRJNA1289806
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE302285

## Study overview
- **Organism / tissue:** Human **neocortex from neurosurgical resection** (epileptogenic regions) in **pediatric** patients. **NOT AD, NOT post-mortem, NOT aged.**
- **Regions (sample titles):**
  - P010: frontal and parietal (2 samples)
  - P018: frontal
  - P020: frontotemporal
  - P024: not reported
  - P025: frontocentral
- **Technology:** snRNA-seq, 10x Chromium 3' v3.1 (Nuc-Seq protocol), NovaSeq X. GEO says STARsolo v2.7.11a against GRCh38-2020-A, but the MTX headers say `cellranger-7.1.0`.
- **Design:** 5 refractory/drug-resistant epilepsy patients, 6 samples. **No controls.** PacBio HiFi genomes were used for variant integration (not on GEO).
- The authors report glia-driven synaptic signalling dysregulation and aberrant taste-receptor expression in neurons in pediatric drug-resistant epilepsy.

## Files
| File | Size | Format | Contents |
|---|---|---|---|
| GSE302285_RAW.tar | 460 MB | tar of 6 x 10x MTX triplets | `GSM*_<patient>[_region]_{barcodes,features,matrix}`: filtered (cell-called) matrices |

## Dimensions
- **Cells/nuclei:** 34,760 in total (summed barcodes):
  - P010_frontal: 5,333
  - P010_parietal: 4,934
  - P018: 5,768
  - P020: 6,055
  - P024: 8,247
  - P025: 4,423
- The matrices are filtered: every barcode in P010_frontal has ≥500 UMI.
- **Genes/features:** 36,601 (Ensembl ID plus symbol; the GRCh38-2020-A gene set)

## Expression data
- **Raw counts:** yes (integer MTX; no non-integer values found)
- **Normalised data:** no
- Other: none

## Metadata
- **Cell-level metadata:** no
- **Cell-type annotations:** no
- **Sample-level metadata (GEO characteristics):** tissue ("Brain cortex"), cell type ("Glial and neuronal cells"), and region / patient ID in the sample titles. No age, sex or clinical fields.
- **Link cells → donors:** via the per-sample files (one GSM per sample, patient ID in the file name)
- **Embeddings:** none

## Usability assessment
- **Usability score: 1/5**
- Strengths:
  - Clean filtered 10x matrices of human neocortex.
- Caveats:
  - Wrong disease (pediatric refractory epilepsy) and surgical rather than post-mortem tissue.
  - No controls and no AD.
  - Small (5 patients) with no annotations.
  - Could serve at most as an external neocortex reference.
- **How to load:**
```r
library(Seurat)
# extract one sample's triplet into its own dir, renamed to barcodes.tsv.gz/features.tsv.gz/matrix.mtx.gz
s <- CreateSeuratObject(Read10X("P018/"), project = "P018")
```
