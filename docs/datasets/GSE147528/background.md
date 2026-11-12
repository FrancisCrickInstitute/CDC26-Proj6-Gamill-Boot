# GSE147528 — Molecular characterization of selectively vulnerable neurons in Alzheimer's Disease

## Publication
- **DOI:** [10.1038/s41593-020-00764-7](https://doi.org/10.1038/s41593-020-00764-7) — Leng K et al., *Nature Neuroscience* (2021). "Molecular characterization of selectively vulnerable neurons in Alzheimer's disease." (PMID 33432193)
- Note (from the paper, not verified here): processed/annotated data were also released on Synapse (syn21788402).
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE147528

## Study overview
- **Organism / tissue:** Human, post-mortem caudal **entorhinal cortex (EC)** and **superior frontal gyrus (SFG)**; Brazilian Biobank for Aging Studies + UCSF Neurodegenerative Disease Brain Bank.
- **Technology:** single-nucleus RNA-seq, 10x Chromium 3' v2, NovaSeq 6000; Cell Ranger with custom GRCh38 pre-mRNA reference (h5 genome key `GRCh38-1.2.0_premrna`).
- **Design:** 10 male donors spanning AD progression: Braak 0 (n=3), Braak 2 (n=4), Braak 6 (n=3); each donor has EC and SFG → 20 GEO samples. Batches A–D.
- Identifies RORB+ excitatory neurons as selectively vulnerable in EC (depleted with Braak progression) and a reactive astrocyte subpopulation with reduced homeostatic gene expression.

## Files
| File | Size | Format | Contents |
|---|---|---|---|
| `GSE147528_RAW.tar` | 565 MB | tar of 20 × `raw_gene_bc_matrices_h5.h5` (Cell Ranger v2 h5) | Per-sample **unfiltered** UMI count matrices |
| `filelist.txt` | 1.7 KB | text | GEO file list |

## Dimensions
- **Cells/nuclei:** only **raw/unfiltered** droplet matrices: 737,280 barcodes per sample (14.7 M total; 8.36 M with ≥1 UMI). Estimated nuclei from column sums (all 20 samples, estimate): 221,872 barcodes ≥200 UMI; **109,961 ≥500 UMI**; 66,790 ≥1,000 UMI. Per-sample ≥500 UMI ranges from 769 (SFG7) to 12,055 (SFG8). (The paper reports roughly 106k post-QC nuclei, consistent with the ≥500 estimate.)
- **Genes/features:** 33,694 (symbols in `gene_names`, Ensembl IDs in `genes`).

## Expression data
- **Raw counts:** yes — integer UMI counts (int32), unfiltered.
- **Normalised data:** no.
- Other: pre-mRNA reference, so intronic reads are counted.

## Metadata
- **Cell-level metadata:** no.
- **Cell-type annotations:** no (not on GEO).
- **Sample-level metadata (GEO characteristics):** brain region, batch, donor id, Braak stage, sex (all male), age (50–91). Further clinical data only on request (per GEO).
- **Link cells → donors/clinical data:** via per-sample file (e.g. `EC9`) → GSM characteristics; the same donor ID links EC and SFG samples.
- Embeddings: none.

## Usability assessment
- **Usability score: 3/5** (strict rubric would give 2 because only unfiltered matrices are on GEO; raised because the design is clean and cell calling is routine)
- Strengths: paired EC + SFG from the same donors; Braak-staged progression; integer counts; clean, consistent files.
- Caveats: unfiltered droplets, so cell calling (EmptyDrops/CellBender), QC and annotation must be done from scratch; small cohort (10 donors, all male); only 3 Braak-6 donors; limited clinical metadata; 10x v2 chemistry. EC is AD-relevant cortex but not neocortex (SFG is).
- **How to load:**
```r
library(Seurat); library(DropletUtils)
m  <- Read10X_h5("GSM4432646_EC1_raw_gene_bc_matrices_h5.h5")
ed <- emptyDrops(m); m <- m[, which(ed$FDR < 0.01)]
obj <- CreateSeuratObject(m, project = "EC1")
```
