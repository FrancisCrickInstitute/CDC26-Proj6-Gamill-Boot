# GSE157827 — Single-nucleus transcriptome analysis reveals dysregulation of angiogenic endothelial cells and neuroprotective glia in Alzheimer's disease

## Publication
- **DOI:** [10.1073/pnas.2008762117](https://doi.org/10.1073/pnas.2008762117) — Lau SF et al., *PNAS* (2020). "Single-nucleus transcriptome analysis reveals dysregulation of angiogenic endothelial cells and neuroprotective glia in Alzheimer's disease." (PMID 32989152)
- Related: PMID 37117777 — Jiang Y et al., *Nature Aging* (2022), [10.1038/s43587-022-00241-9](https://doi.org/10.1038/s43587-022-00241-9) (IL1RL1 variant / sST2 and APOE-ε4; reuses these data). GEO also notes that the "endothelial" cluster in the PNAS paper includes pericytes, SMCs and fibroblasts (Sun et al., *Nat Neurosci* 2023).
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE157827

## Study overview
- **Organism / tissue:** Human, post-mortem **prefrontal cortex**.
- **Technology:** single-nucleus RNA-seq, 10x Chromium Single Cell 3' v3 (per GEO), NovaSeq 6000; Cell Ranger (3.0.1, per mtx header) with hg38 pre-mRNA reference.
- **Design:** 12 AD vs 9 normal controls (NC); 21 GEO samples, one per donor.
- 169,496 nuclei were analysed in the paper; AD brains show fewer neuroprotective astrocytes and oligodendrocytes and an induced angiogenic endothelial subpopulation (EGFL7, FLT1, VWF; B2M, HLA-E).

## Files
| File | Size | Format | Contents |
|---|---|---|---|
| `GSE157827_RAW.tar` | 1.3 GB | tar of 21 × 10x MEX triplets (`barcodes.tsv.gz`, `features.tsv.gz`, `matrix.mtx.gz`) | Per-donor Cell Ranger **filtered** counts |
| `filelist.txt` | 4 KB | text | GEO file list |

## Dimensions
- **Cells/nuclei:** 179,392 barcodes across 21 filtered matrices (verified; per sample 1,829 [AD13] – 16,156 [AD10]). Paper: 169,496 after QC.
- **Genes/features:** 33,538 (Ensembl ID + symbol, all "Gene Expression").

## Expression data
- **Raw counts:** yes — `matrix.mtx` header "coordinate integer"; sampled values all integers.
- **Normalised data:** no.
- Other: none.

## Metadata
- **Cell-level metadata:** no.
- **Cell-type annotations:** no (not on GEO).
- **Sample-level metadata (GEO characteristics):** tissue and diagnosis (AD / healthy control) only. Age, sex, PMI and APOE genotype are only in the paper supplement.
- **Link cells → donors/clinical data:** via per-sample file (AD1…AD21, NC3…NC18) → GSM diagnosis; one sample = one donor.
- Embeddings: none.

## Usability assessment
- **Usability score: 3/5**
- Strengths: prefrontal cortex AD vs control; filtered, integer per-donor counts in standard 10x format; reasonably large (~179k nuclei, 21 donors); 10x v3.
- Caveats: no cell-level metadata or annotations (QC, doublet removal, clustering and annotation from scratch); GEO sample metadata limited to diagnosis (covariates must be taken from the paper supplement); uneven nuclei numbers per donor.
- **How to load:**
```r
library(Seurat)
ids <- sub("_matrix.mtx.gz", "", list.files("extract/GSE157827", "matrix.mtx.gz$"))
objs <- lapply(ids, function(s) CreateSeuratObject(ReadMtx(
  mtx = file.path("extract/GSE157827", paste0(s, "_matrix.mtx.gz")),
  cells = file.path("extract/GSE157827", paste0(s, "_barcodes.tsv.gz")),
  features = file.path("extract/GSE157827", paste0(s, "_features.tsv.gz"))), project = s))
obj <- merge(objs[[1]], objs[-1])
```
