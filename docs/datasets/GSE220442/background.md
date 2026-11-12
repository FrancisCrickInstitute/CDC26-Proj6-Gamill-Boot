# GSE220442 — Spatially resolved transcriptomics reveals genes associated with the vulnerability of middle temporal gyrus in Alzheimer's disease

> **NOTE: this is a SPATIAL TRANSCRIPTOMICS dataset (10x Visium, 55 µm spots), NOT single-cell / single-nucleus RNA-seq.** Each "observation" is a Visium spot containing several cells.

## Publication
- **DOI:** [10.1186/s40478-022-01494-6](https://doi.org/10.1186/s40478-022-01494-6) — Chen S et al., *Acta Neuropathologica Communications* (2022). "Spatially resolved transcriptomics reveals genes associated with the vulnerability of middle temporal gyrus in Alzheimer's disease" (PMID 36544231)
- Related: PMID 41331787, [10.1186/s13024-025-00903-3](https://doi.org/10.1186/s13024-025-00903-3) — Chen H et al., *Mol Neurodegener* (2025), "DAP12 deletion reduces neuronal SLIT2 and demyelination…" (re-uses these data)
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE220442

## Study overview
- **Organism / tissue:** Human post-mortem **middle temporal gyrus (MTG)** — cortex.
- **Technology:** **10x Visium Spatial Gene Expression** (CG000239 Rev A), 10 µm cryosections; Space Ranger 1.2.2, GRCh38-2020-A; Illumina NovaSeq 6000.
- **Design:** 3 AD ("Mid-AD" stage) vs 3 controls, one section per donor (6 GSMs).
- Summary: spatial profiling of AD vs control MTG; cortical layer/white-matter markers, layer-specific DEGs, spot deconvolution, co-expression modules, smFISH validation (KIF5A, PAQR6, SLC1A3).

## Files
| File | Size | Format | Contents |
|---|---|---|---|
| `GSE220442_counts_and_images.tar.gz` | 473 MB | tar.gz | 6 Space Ranger output folders (`1-1`, `18-64`, `2-3`, `2-5`, `2-8`, `T4857`): `filtered_feature_bc_matrix/` (mtx triplet), `filtered_feature_bc_matrix.h5` (gzipped for 4 samples), `spatial/` (tissue images, `tissue_positions_list.csv`, `scalefactors_json.json`; most files individually gzipped), `metrics_summary.csv` (1-1 only) |
| `GSE220442_metadata.csv.gz` | 0.5 MB | CSV | Per-spot metadata (25,293 spots) from the authors' Seurat analysis |

GSM records have no per-sample files (all in the series tar).

## Dimensions (verified)
- **Spots (not cells):** 25,293 tissue-covered spots (1-1: 3,742; 18-64: 4,225; 2-3: 4,348; 2-5: 4,701; 2-8: 3,445; T4857: 4,832). Metadata table has the same 25,293 rows.
- **Genes/features:** 36,601 (Ensembl IDs + symbols).

## Expression data
- **Raw counts:** yes — integer UMI counts (Space Ranger filtered matrices; checked).
- **Normalised data:** no matrix; metadata includes SCT-derived `nCount_SCT`/`nFeature_SCT` only.
- Other: H&E images (hires/lowres), spot coordinates, scale factors — full Visium spatial inputs.

## Metadata
- **Spot-level metadata:** yes (`GSE220442_metadata.csv.gz`). Columns: barcode (`<barcode>-<sample>`), `orig.ident`, `nCount_Spatial`, `nFeature_Spatial`, `nCount_SCT`, `nFeature_SCT`, `category` (AD/control), `stage` (Mid-AD/control), `patientID` (1_1, 18_64, 2_3, 2_5, 2_8, T4857), `Layer` (Layer 1–6, White Matter, Noise), `seurat_clusters` / `integrated_snn_res.0.17` (8 clusters).
- **Cell-type annotations:** no (spots annotated by cortical layer, not cell type; deconvolution results not provided).
- **Sample-level metadata (GEO characteristics):** only "tissue: Human postmortem brain"; AD/control in GSM titles. No age/sex/Braak/APOE on GEO.
- **Link spots → donors/diagnosis:** yes, via `patientID` + `category` in the metadata CSV. Controls: 1-1, 18-64, 2-5; AD: 2-3, 2-8, T4857. (Folder names use `-`, metadata uses `_`.)
- Embeddings: none provided.

## Usability assessment
- **Usability score: 1/5** for the scRNA-seq AD-cortex collection (not single-cell). As a Visium dataset it is good quality (raw counts, images, layer annotation, diagnosis).
- Strengths: human AD MTG cortex; complete Space Ranger outputs; spot metadata with layer labels and diagnosis.
- Caveats: spatial spots (multi-cell), not scRNA/snRNA; only 6 donors; minimal clinical metadata; several files individually gzipped inside the tar (gunzip before `Load10X_Spatial`).
- **How to load:**
```bash
tar -xzf GSE220442_counts_and_images.tar.gz && gunzip -r counts_and_images/*/spatial counts_and_images/*/*.h5.gz
```
```python
import scanpy as sc
a = sc.read_visium("counts_and_images/T4857", count_file="filtered_feature_bc_matrix.h5")
```
```r
x <- Seurat::Load10X_Spatial("counts_and_images/T4857")
```
