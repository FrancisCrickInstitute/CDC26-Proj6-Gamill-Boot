# GSE244209 — INPP5D/SHIP1 regulates inflammasome activation in human microglia

## Publication
- **DOI:** [10.1038/s41467-023-42819-w](https://doi.org/10.1038/s41467-023-42819-w) — Chou V et al., *Nature Communications* (2023). "INPP5D regulates inflammasome activation in human microglia." (PMID 38016942)
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE244209

## Study overview
- **Organism / tissue:** Human **iPSC-derived microglia (iMGLs)** in vitro — **NOT brain tissue, NOT cortex, NOT single-cell.** (The paper also contains human brain snRNA-seq/immunostaining, but none of it is deposited in this series.)
- **Technology:** **Bulk** polyA RNA-seq (Genewiz/Azenta), Illumina HiSeq 1000 (GPL15433); kallisto v0.43.1 + sleuth.
- **Design (GEO):** 28 GSMs. iMGLs from lines BR01, BR33 (WT, ± 3AC INPP5D inhibitor 1.25 µM 6 h), BR33.7 (INPP5D-het), BR33.47 (WT), BR24 (WT, INPP5D overexpression by retrovirus, INPP5D bi-allelic LOF "KD").
- INPP5D is an AD GWAS gene; reducing its activity in iMGLs (pharmacologically or genetically) up-regulates innate immune signalling and activates the NLRP3 inflammasome (IL-1β/IL-18 secretion).

## Files
| File | Size | Format | Contents |
|---|---|---|---|
| GSE244209_VC101-116_XpresMatrix_CBdiff.csv.gz | 4.2 MB | CSV, genes x samples | 43,122 genes (Ensembl IDs) x 16 samples (VC101–VC116); normalised TPM (decimal values) |
| GSE244209_full.NA1-12.XM.filt.csv.gz | 1.6 MB | CSV, genes x samples | 15,552 genes (Ensembl IDs) x 12 samples (NA01–NA12); normalised TPM, low-expression filtered |

## Dimensions
- **Cells/nuclei:** N/A — bulk RNA-seq, 28 samples (16 + 12 columns).
- **Genes/features:** 43,122 (matrix 1) and 15,552 (matrix 2), Ensembl gene IDs only (no symbols).

## Expression data
- **Raw counts:** no — values are non-integer normalised TPM (verified from file head; GEO says "gene-level normalized TPM counts", batch-controlled).
- **Normalised data:** yes (TPM).
- Other: none.

## Metadata
- **Cell-level metadata:** no (bulk).
- **Cell-type annotations:** no (all samples are iPSC-derived microglia).
- **Sample-level metadata (GEO characteristics):** cell line, cell type, genotype (WT / INPP5D-het / INPP5D-OE / INPP5D-KD), treatment (vehicle / 3AC / retrovirus / untreated). Column names (VCxxx / NAxx) map to GSMs via `!Sample_description` (e.g. GSM7808618 = VC101).
- Embeddings: none.

## Usability assessment
- **Usability score: 1/5**
- Not single-cell, not tissue: bulk RNA-seq of iPSC-derived microglia in vitro. Not appropriate for an AD-cortex scRNA-seq atlas.
- Only normalised TPM; no raw counts; Ensembl IDs only.
- Could serve only as an external reference for INPP5D-loss microglial signatures.
- **How to load:** `pd.read_csv("GSE244209_VC101-116_XpresMatrix_CBdiff.csv.gz", index_col=0)`
