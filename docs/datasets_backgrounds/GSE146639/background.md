# GSE146639 — Bulk and single cell sequencing (bc-Smart-seq2 and 10XGenomics) of human microglia from post mortem AD CNS tissue

## Publication
- **DOI:** [10.3389/fnmol.2020.00134](https://doi.org/10.3389/fnmol.2020.00134) — Alsema AM et al., *Frontiers in Molecular Neuroscience* (2020). "Profiling Microglia From Alzheimer's Disease Donors and Non-demented Elderly in Acute Human Postmortem Cortical Tissue." (PMID 33192286)
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE146639

## Study overview
- **Organism / tissue:** Human, acute post-mortem cortex — superior parietal lobe (LPS) and superior frontal gyrus (GFS); Netherlands Brain Bank / NeuroBiobank Born-Bunge. **Microglia only** (FACS CD11B+CD45+ live cells from mechanically dissociated tissue).
- **Technology:** single **cells** (not nuclei). Three distinct data types in one series:
  1. **Bulk RNA-seq** of sorted microglia (NEXTflex, HISAT2 + featureCounts): 25 samples (13 LPS, 12 GFS) from 17 donors.
  2. **bc-Smart-seq2** (plate-based, cell barcode + UMI, UMI-tools): 162 pool files from 14 donors (LPS only).
  3. **10x Genomics Chromium** (Cell Ranger 3.0.1): 2 donors (LPS), also profiled by Smart-seq2.
  All on NextSeq 550.
- **Design:** groups CTR (no dementia, no plaques/tangles), CTR+ (no dementia, plaques and/or PHF-tau), AD, plus 1 MCI donor (single-cell only). 189 GEO samples. Single-cell donors: Smart-seq2 4 AD, 4 CTR, 5 CTR+, 1 MCI; 10x 1 AD (2018-135) + 1 MCI (2019-010).
- Found 7 microglial subpopulations; no differences in microglial expression or subcluster composition between AD and non-demented donors at bulk or single-cell level.

## Files
| File | Size | Format | Contents |
|---|---|---|---|
| `GSE146639_RAW.tar` | 47 MB | tar | 162 bc-Smart-seq2 `*_completeCounts.txt.gz` (one per pool); 25 bulk `*featureCounts.genes.txt.gz`; 2 × 10x MEX triplets (`barcodes/genes/matrix`) |
| `GSE146639_readinCBC.csv.gz` | 405 B | text | 84 custom 10-nt cell barcodes used for Smart-seq2 pools |
| `GSE146639_UMItools_GEO.py.gz` | 3 KB | Python script | Demultiplexing/alignment pipeline (reference only; not executed) |
| `filelist.txt` | 18 KB | text | GEO file list |

## Dimensions
- **bc-Smart-seq2:** 11,775 cell-barcode columns across 162 pool files (~73 per pool, Ensembl IDs as rows; each file lists only detected genes, 36,226 Ensembl genes in the union). Pre-QC; GEO flags 9 samples as `passedpreprocessingqc: NO`; the paper's post-QC cell number is far lower.
- **10x:** **unfiltered** raw matrices — 737,280 barcodes each (full v2 whitelist). Estimated cells (verified by column sums): donor 2019-010 3,825 barcodes ≥100 UMI / 2,171 ≥500; donor 2018-135 3,311 ≥100 / 1,833 ≥500 (estimate). 33,538 genes (Ensembl + symbol).
- **Bulk:** 25 samples, featureCounts gene tables (~15.7k Ensembl gene rows in the first file inspected).

## Expression data
- **Raw counts:** yes — integer UMI counts for Smart-seq2 and 10x; integer read counts (deduplicated) for bulk.
- **Normalised data:** no.
- Other: none.

## Metadata
- **Cell-level metadata:** no (no per-cell table, clusters or annotations). Smart-seq2 columns are only cell barcodes within a pool.
- **Cell-type annotations:** no (all cells are sorted microglia; the paper's 7 subclusters are not provided).
- **Sample-level metadata (GEO characteristics):** donor id, donor group (CTR/CTR+/AD/MCI), brain bank, brain region (LPS/GFS), sequencing pool, age, sex, CSF pH, post-mortem delay, sorter, passed preprocessing QC.
- **Link cells → donors/clinical data:** via file name (e.g. `2018-135_AD_50-1_S9_completeCounts`, `10X_Donor2018-135`) → GSM characteristics.
- Embeddings: none.

## Usability assessment
- **Usability score: 2/5**
- Strengths: AD-staged donors with CTR vs CTR+ distinction; acute (short PMD) tissue; matched bulk data.
- Caveats: microglia only; small single-cell cohort (14 + 2 donors, few thousand QC-passing cells); Smart-seq2 data split into 162 pool files with only detected genes (needs merging on the union of genes); 10x data unfiltered (needs EmptyDrops/thresholding) and only 2 donors (no control); no annotations; parietal/frontal cortex but not snRNA-seq of tissue.
- **How to load (10x example):**
```r
library(Seurat)
m <- ReadMtx(mtx = "GSM4403286_10X_Donor2018-135_matrix.mtx.gz",
             cells = "GSM4403286_10X_Donor2018-135_barcodes.tsv.gz",
             features = "GSM4403286_10X_Donor2018-135_genes.tsv.gz")
m <- m[, Matrix::colSums(m) >= 500]   # or DropletUtils::emptyDrops
# Smart-seq2: read.delim(each *_completeCounts.txt.gz, row.names = 1), merge on gene IDs
```
