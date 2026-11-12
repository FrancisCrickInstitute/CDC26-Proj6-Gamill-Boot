# GSE202210 — Single-cell transcriptomic and proteomic analysis of Parkinson's disease brains

## Publication
- **DOI:** [10.1126/scitranslmed.abo1997](https://doi.org/10.1126/scitranslmed.abo1997) — Zhu B et al., *Science Translational Medicine* (2024). "Single-cell transcriptomic and proteomic analysis of Parkinson's disease brains." (PMID 39475571)
- Related: same lab/protocol as GSE188545 (AD middle temporal gyrus); the paper compares PD to a published AD prefrontal dataset.
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE202210

## Study overview
- **Organism / tissue:** Human post-mortem **prefrontal cortex** (all 12 samples; no other regions).
- **Disease: Parkinson's disease, NOT AD.** 6 late-stage PD + 6 controls. **No AD samples.**
- **Technology:** snRNA-seq (sucrose-gradient nuclei), 10x Chromium 3' v3; NovaSeq 6000 S4; Cell Ranger 3.1.0, GRCh38 (Ensembl 93) pre-mRNA reference.
- **Design:** 12 donors / 12 GEO samples. Controls: HSDG07HC, hsDG101HC, HSDG10HC, hsDG13HC, hsDG30HC, hsDG99HC. PD: hsDG142PD, HSDG148PD, hsDG151PD, hsDG197PD, HSDG199PD, hsDG208PD.
- Paper reports ~80k nuclei, 8 major cell types incl. brain-resident T cells, inverse correlation of α-synuclein pathology with chaperone expression in excitatory neurons, and no common DEGs with AD.

## Files
| File | Size | Format | Contents |
|---|---|---|---|
| GSE202210_RAW.tar | 719 MB | tar of 12 x 10x triplets | `GSM*_<ID>_barcodes.tsv.gz`, `_genes.tsv.gz`, `_matrix.mtx.gz` |
| filelist.txt | 3 KB | text | GEO tar listing |

## Dimensions
- **Cells/nuclei:** 77,983 barcodes (Cell Ranger *filtered*; min 500 UMI each; medians 3.6k–9.0k UMI). Per sample: HSDG07HC 4,813; hsDG101HC 5,863; HSDG10HC 7,455; hsDG13HC 5,092; hsDG142PD 8,316; HSDG148PD 9,071; hsDG151PD 1,891; hsDG197PD 10,440; HSDG199PD 7,365; hsDG208PD 5,633; hsDG30HC 6,246; hsDG99HC 5,798.
- **Genes/features:** 33,538 (Ensembl ID + symbol).

## Expression data
- **Raw counts:** yes — MatrixMarket `integer`; sampled values integer.
- **Normalised data:** no.

## Metadata
- **Cell-level metadata:** no (barcodes only).
- **Cell-type annotations:** no.
- **Sample-level metadata (GEO characteristics):** diagnosis (Control / Parkinson's disease), tissue (prefrontal cortex), cellular fraction, time point (postmortem). No age, sex, PMI, Braak or APOE.
- **Link cells → donors/clinical data:** per-sample files + GSM table.
- Embeddings: none.

## Usability assessment
- **Usability score: 1/5** (for an AD-cortex collection)
- Strengths: clean filtered integer counts from human prefrontal cortex; the 6 controls could serve as extra non-AD cortex controls (QC/annotation from scratch needed).
- Caveats: PD study — no AD donors; no cell-level metadata or covariates.
- **How to load:**
```r
library(Seurat)
m <- ReadMtx("GSM6106340_HSDG07HC_matrix.mtx.gz", cells = "GSM6106340_HSDG07HC_barcodes.tsv.gz",
             features = "GSM6106340_HSDG07HC_genes.tsv.gz")
so <- CreateSeuratObject(m, project = "HSDG07HC"); so$diagnosis <- "Control"
```
