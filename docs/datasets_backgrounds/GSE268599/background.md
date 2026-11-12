# GSE268599 — Astrocyte transcriptomic changes along the spatiotemporal progression of Alzheimer's disease

## Publication
- **DOI:** [10.1038/s41593-024-01791-4](https://doi.org/10.1038/s41593-024-01791-4) — Serrano-Pozo A et al., *Nature Neuroscience* (2024). "Astrocyte transcriptomic changes along the spatiotemporal progression of Alzheimer's disease" (PMID 39528672)
- Interactive atlas (per GEO): https://ad-progression-atlas.partners.org
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE268599 (BioProject PRJNA916657)

## Study overview
- **Organism / tissue:** Human post-mortem brain (MADRC brain bank), 5 cortical regions along the Braak NFT hierarchy: entorhinal cortex (EC), inferior temporal gyrus (BA20), dorsolateral PFC (BA46), visual association cortex (V2, BA18/19), primary visual cortex (V1, BA17).
- **Technology:** single-nucleus RNA-seq, 10x Chromium 3' v3, Illumina NovaSeq 6000; Cell Ranger (GEO says 3.0.0, mtx header says cellranger-4.0.0), pre-mRNA reference, GRCh38.
- **Enrichment:** FANS depletion of NeuN+ neurons and OLIG2+ oligodendrocytes → **astrocyte-enriched (NeuN−/OLIG2−) nuclei**, so neurons and oligodendrocytes are largely absent by design.
- **Design:** 32 donors spanning normal ageing → severe AD (Braak/CERAD continuum, per paper); 146 GEO samples = donor × region (EC 23, BA20 31, BA46 28, V2 32, V1 32).
- Summary: 628,943 astrocyte nuclei (after QC/annotation, per paper) used to map astrocyte trajectories and subclusters along the spatial (region) and temporal (pathology stage) axes of AD.

## Files
`GSE268599_RAW.tar` (10.9 GB) + `filelist.txt`; 146 × 3 files:

| File | Size | Format | Contents |
|---|---|---|---|
| `GSM*_6289-MW-XXXX_matrix.mtx.gz` | 12–165 MB each | MatrixMarket (integer) | Filtered gene × barcode UMI counts |
| `GSM*_6289-MW-XXXX_barcodes.tsv.gz` | 13–83 KB | TSV | Cell barcodes (`AAAC...-1`) |
| `GSM*_6289-MW-XXXX_features.tsv.gz` | 333 KB | TSV | 36,601 genes (Ensembl ID, symbol, type); identical across all samples |

File names carry only the sequencing library ID; donor and region come from the GSM title (`<donor>_<region>`, e.g. `2021_BA46`).

## Dimensions (verified)
- **Cells/nuclei:** 1,230,371 barcodes summed over 146 filtered matrices (2,357–16,959 per sample). These are Cell Ranger-called nuclei *before* the authors' QC; all NeuN−/OLIG2− nuclei (astrocytes + microglia, OPCs, vascular, residual neurons/oligos). Paper's final astrocyte set = 628,943.
- **Genes/features:** 36,601 (Ensembl IDs + symbols; all "Gene Expression").

## Expression data
- **Raw counts:** yes — `matrix coordinate integer`, integer UMI counts (checked ~20k entries).
- **Normalised data:** no.
- Other: none (no processed object, no annotations on GEO).

## Metadata
- **Cell-level metadata:** no (no per-barcode table, no cluster / astrocyte-subcluster labels on GEO).
- **Cell-type annotations:** no on GEO (paper/atlas website have astrocyte subclusters).
- **Sample-level metadata (GEO characteristics):** tissue (region), age (capped "90+"), sex, isolate (= donor ID, 32 donors), plus SRA bookkeeping fields. **No diagnosis, Braak, CERAD, APOE or PMI on GEO** — these must be taken from the paper's supplementary tables (donor IDs should match).
- **Link cells → donors/clinical data:** per-sample files → GSM → donor (`isolate`) + region; clinical/neuropathology via paper supplement.
- Embeddings: none.

## Usability assessment
- **Usability score: 3/5**
- Strengths: large, well-structured multi-region human cortex cohort spanning the full AD pathology continuum; clean filtered integer counts; donor and region clearly encoded; consistent features across samples.
- Caveats: astrocyte-enriched sort — not a whole-tissue census (neurons/oligodendrocytes depleted); no cell-level metadata or annotations on GEO; disease stage/Braak not in GEO (need paper supplement); 1.23M nuclei require QC + annotation from scratch; 10.9 GB tar.
- **How to load:**
```bash
tar -xf GSE268599_RAW.tar   # 438 files
```
```python
import scanpy as sc
a = sc.read_10x_mtx(".", prefix="GSM8295014_6289-MW-0197_")  # one sample (2021_BA46)
```
```r
x <- Seurat::ReadMtx(mtx="GSM8295014_6289-MW-0197_matrix.mtx.gz",
                     cells="GSM8295014_6289-MW-0197_barcodes.tsv.gz",
                     features="GSM8295014_6289-MW-0197_features.tsv.gz")
```
