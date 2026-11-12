# GSE233567 — Spatially and temporally distinct patterns of expression for VPS10P domain receptors in human cerebral organoids

> **NOTE: NOT human AD tissue.** Single-cell RNA-seq of **iPSC-derived cerebral organoids** (wild-type line, day 100). No AD donors, no post-mortem cortex.

## Publication
- **DOI:** [10.3389/fcell.2023.1229584](https://doi.org/10.3389/fcell.2023.1229584) — Febbraro F et al., *Frontiers in Cell and Developmental Biology* (2023). "Spatially and temporally distinct patterns of expression for VPS10P domain receptors in human cerebral organoids" (PMID 37842085)
- Related: companion series **GSE240153** (same paper; organoids at day 21) — the paper's organoid scRNA-seq is split across the two series.
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE233567

## Study overview
- **Organism / tissue:** Human iPSC (line HMGUi001, WT) → cerebral organoids (Lancaster/Giandomenico protocols), **day 100**; GEO cell type: "mainly neurons". Not cortex tissue, not post-mortem, not AD.
- **Technology:** single-**cell** RNA-seq (dissociated organoids, TrypLE), 10x Chromium Next GEM 3' v3.1 Dual Index; Cell Ranger 3.1.0, GRCh38; NovaSeq 6000.
- **Design:** 1 GSM (GSM7430627): pool of 5–6 organoids, WT genotype, no conditions/replicates.
- Summary: characterises expression of VPS10P-domain sorting receptors (SORL1, SORT1, SORCS1/2/3 — AD/psychiatric risk genes) across organoid development and cell types. Relevance to AD is only via SORL1/SORCS genes.

## Files
| File | Size | Format | Contents |
|---|---|---|---|
| `GSE233567_RAW.tar` | 28 MB | tar | contains the 3 files below |
| `GSM7430627_WT_day100_barcodes.tsv.gz` | 13 KB | TSV | cell barcodes |
| `GSM7430627_WT_day100_features.tsv.gz` | 333 KB | TSV | genes (Ensembl, symbol, type) |
| `GSM7430627_WT_day100_matrix.mtx.gz` | 27 MB | MatrixMarket integer | filtered UMI counts |

## Dimensions (verified)
- **Cells:** 2,339 (Cell Ranger filtered; all have ≥500 UMIs). 7,421,905 non-zero entries.
- **Genes/features:** 36,601 (Ensembl IDs + symbols; Gene Expression only).

## Expression data
- **Raw counts:** yes — integer UMI counts (mtx `integer`, checked).
- **Normalised data:** no.
- Other: none.

## Metadata
- **Cell-level metadata:** no.
- **Cell-type annotations:** no (paper describes clusters, not deposited).
- **Sample-level metadata (GEO):** tissue (cerebral organoids), cell line (HMGUi001), cell type, genotype (WT), treatment (differentiation day).
- **Link cells → donors/clinical data:** N/A (single iPSC line, single sample).
- Embeddings: none.

## Usability assessment
- **Usability score: 1/5**
- Not appropriate for an AD cortex scRNA-seq atlas: iPSC organoid, no disease, single sample, no annotations.
- Fine as a small clean 10x matrix (e.g. developmental reference or SORL1/SORCS expression).
- **How to load:**
```python
import scanpy as sc
a = sc.read_10x_mtx(".", prefix="GSM7430627_WT_day100_")
```
```r
x <- Seurat::ReadMtx(mtx="GSM7430627_WT_day100_matrix.mtx.gz", cells="GSM7430627_WT_day100_barcodes.tsv.gz", features="GSM7430627_WT_day100_features.tsv.gz")
```
