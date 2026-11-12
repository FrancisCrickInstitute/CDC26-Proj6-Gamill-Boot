# GSE293791 — Seeding-competent early tau multimers are associated with cell type-specific transcriptional signatures

## Publication
- **DOI:** [10.1007/s00401-025-02869-4](https://doi.org/10.1007/s00401-025-02869-4) — Feleke R et al., *Acta Neuropathologica* (2025). "Seeding-competent early tau multimers are associated with cell type-specific transcriptional signatures" (PMID 40183825)
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE293791

## Study overview
- **Organism / tissue:** Human post-mortem **temporal cortex** (per GEO summary; GSM records only say "Brain Tissue").
- **Technology:** single-nucleus RNA-seq, 10x Chromium 3' v3, Illumina NovaSeq 6000; Cell Ranger 3.1.0, GRCh38 / Ensembl 93 (intronic + exonic).
- **Design:** 16 subjects **with no clinical history of AD**, grouped by tau pathology: tauPLA-/AT8- "Double-Negative" (n=6), tauPLA+/AT8- "Intermediate" (n=5), tauPLA+/AT8+ "Double-Positive" (n=5). One library per subject (16 GSMs).
- Tests whether early, seeding-competent tau multimers (detected by tau proximity ligation assay) are associated with transcriptional changes before NFTs form. Reports DEGs (APP, MAPT, PSEN1) enriched for AD heritability in excitatory neurons, astrocytes and oligodendrocytes, and a reactive-astrocyte trajectory along tau progression.

## Files
| File | Size | Format | Contents |
|---|---|---|---|
| GSE293791_RAW.tar | 1.26 GB | tar of 48 files | Per-sample 10x triplets `GSMxxxx_<lib>.{barcodes,features,matrix}` (.tsv.gz/.mtx.gz); library IDs C41, C79, P1, P39, P5, C46, C87, P107, P84, P85, P7, C83, P110, P68, P88, P59 |

## Dimensions
- **Cells/nuclei:** **raw / unfiltered Cell Ranger matrices only.** Every barcodes file has 6,794,880 barcodes (the full 10x v3 whitelist; all 16 barcodes files are byte-identical in size). Estimate of real nuclei from 3 samples (UMIs per barcode): C41 = 1,930 barcodes >=500 UMIs (1,519 >=1000); C79 = 2,137 (1,134); P1 = 10,506 (4,448). So **roughly 2k–10k nuclei per sample, ~50–100k in total (rough estimate; needs EmptyDrops/cell calling)**. No filtered matrix or processed object deposited.
- **Genes/features:** 20,613 (Ensembl ID + symbol, all "Gene Expression"). This is a reduced gene set (standard Cell Ranger refs have ~33–36k); e.g. MALAT1 and XIST are absent, so the reference was probably filtered (e.g. protein-coding/selected biotypes).

## Expression data
- **Raw counts:** yes — integer UMI counts (`%%MatrixMarket matrix coordinate integer`; checked all entries of 3 samples), but unfiltered droplets.
- **Normalised data:** no.
- Other: none.

## Metadata
- **Cell-level metadata:** no — no per-barcode table, no annotations, no embeddings.
- **Cell-type annotations:** no (GSM "cell type" field just lists the major classes: excitatory/inhibitory neurons, astrocytes, oligodendrocytes, OPCs, microglia, vascular).
- **Sample-level metadata (GEO characteristics):** tissue, pathology group (`treatment`: tauPLA-/AT8-, tauPLA+/AT8-, tauPLA+/AT8+), batch (all "Batch 1"). **No age, sex, PMI, Braak, APOE on GEO.**
- **Link cells → donors/clinical data:** via per-sample files (one GSM per subject) + GSM pathology group.
- Embeddings: none.

## Usability assessment
- **Usability score: 2/5**
- Strengths: human temporal cortex snRNA-seq, integer counts, 16 donors spanning pre-tangle tau stages.
- Caveats: unfiltered droplet matrices only (cell calling + QC + annotation from scratch); reduced 20.6k gene reference (MALAT1/XIST missing, so sex inference from XIST not possible); **no clinical AD cases** — all subjects lack clinical AD (pre-clinical tau pathology only); minimal donor metadata.
- **How to load:** (after `tar -xf` into a scratch dir and putting each sample's triplet in its own folder renamed to barcodes.tsv.gz/features.tsv.gz/matrix.mtx.gz)
  ```r
  m <- Seurat::Read10X("C41/"); m <- m[, Matrix::colSums(m) >= 500]  # or DropletUtils::emptyDrops
  ```
