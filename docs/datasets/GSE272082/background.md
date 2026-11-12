# GSE272082 — Single-nucleus multiomics reveals the regulatory programs in three brain regions of sporadic early-onset Alzheimer's Disease

## Publication
- **DOI:** [10.1126/sciadv.adw4917](https://doi.org/10.1126/sciadv.adw4917) — Liu A et al., *Science Advances* (2025). "Single-nucleus multiomics reveals the disrupted regulatory programs in three brain regions ..." (PMID 41406216)
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE272082

## Study overview
- **Organism / tissue:** Human post-mortem brain — prefrontal cortex (PFC), entorhinal cortex (EC) and hippocampus (HIP; not cortex).
- **Disease:** **sporadic early-onset AD (sEOAD)**, donors aged 59–65 at death — not typical late-onset AD.
- **Technology:** single-nucleus **10x Multiome (ATAC + Gene Expression)**, Cell Ranger ARC v2.0.2, GRCh38; Illumina NovaSeq X.
- **Design (GEO):** 4 sEOAD vs 5 controls; 21 GEX libraries (+21 ATAC GSMs, 42 GSMs total): PFC n=9, EC n=6, HIP n=6 (series text says HIP n=5; NIH30 hippocampus was added in Nov 2025).
- Summary: multiome atlas (>70k nuclei after QC per paper) of three regions in sEOAD; cell-type-specific DEGs, linked cCREs, TFs (e.g. RFX4 in astrocytes, IKZF1 in microglia), cell–cell signalling, and LOAD GWAS enrichment in microglial cCREs.

## Files
Only `GSE272082_RAW.tar` (38 GB) + `filelist.txt`. Per GSM (Cell Ranger ARC outputs):

| File | Size | Format | Contents |
|---|---|---|---|
| `GSM*_<lib>_filtered_feature_bc_matrix.h5` (x21) | 6–81 MB each | 10x HDF5 | Cell-called nuclei; GEX (36,601 genes) + ATAC peaks (24k–161k per sample) |
| `GSM*_<lib>_raw_feature_bc_matrix.h5` (x21) | 29–107 MB each | 10x HDF5 | Unfiltered droplets, same features |
| `GSM*_<lib>_atac_fragments.tsv.gz` (+ `.tbi.gz`) (x21) | 1.3–2.7 GB each | fragments | snATAC fragments (bulk of the 38 GB) |

Note: GEX matrices sit under the GEX-library GSMs (GSM8392674–93, GSM9294031) and fragments under the ATAC GSMs (GSM8392654–73, GSM9294032); same library name (NIHxx/UTxx) links them.

## Dimensions (verified from the 21 filtered h5 files)
- **Cells/nuclei:** 96,498 Cell Ranger ARC-called barcodes (filtered, pre-QC; per sample 1,955–7,662). Paper reports >70k after QC.
- **Genes/features:** 36,601 genes (Ensembl IDs + symbols, GRCh38 / 10x 2020-A). Peaks are additional rows (per-sample peak sets, not harmonised) — exclude them from the gene count.

## Expression data
- **Raw counts:** yes — integer (int32) UMI counts in filtered and raw h5.
- **Normalised data:** no.
- Other: ATAC fragments + per-sample peak counts (multiome); no processed/integrated object.

## Metadata
- **Cell-level metadata:** no (no per-barcode table, no cell-type labels, no clusters/UMAP).
- **Cell-type annotations:** no.
- **Sample-level metadata (GEO characteristics):** tissue (region), disease state (Control/sEOAD), sex, age at death, PMI (hours).
- **Link cells → donors/clinical data:** via per-sample file (GSM / library name) + GSM characteristics. Donor IDs are not given explicitly; triplets NIH01–03, 04–06, 10–12, 13–15, 16–18, 28–30 share sex/age/PMI (= one donor across PFC/EC/HIP); UT04, UT09, UT2105 are PFC-only donors.
- Caveat: GSM titles for UT04 and UT09 say "sEOAD" but their `disease state` characteristic is "Control" (consistent with 5 controls / 4 sEOAD only if they are controls) — verify against the paper.
- Embeddings: none.

## Usability assessment
- **Usability score: 3/5**
- Strengths: clean Cell Ranger ARC filtered matrices with integer counts for every library; includes PFC and EC (cortex) and matched hippocampus; paired ATAC for regulatory analyses; clear sample metadata.
- Caveats: early-onset sporadic AD only (n=4 AD), small cohort; no annotations or cell-level metadata — QC, doublet removal and annotation from scratch; peaks must be dropped when reading GEX; 38 GB tar mostly fragments (extract only the h5 files); UT04/UT09 label inconsistency.
- **How to load:**
```bash
tar -xf GSE272082_RAW.tar --wildcards '*filtered_feature_bc_matrix.h5'
```
```python
import scanpy as sc
a = sc.read_10x_h5("GSM8392674_NIH01_filtered_feature_bc_matrix.h5")  # gex_only=True by default drops Peaks
```
```r
x <- Seurat::Read10X_h5("GSM8392674_NIH01_filtered_feature_bc_matrix.h5")$`Gene Expression`
```
