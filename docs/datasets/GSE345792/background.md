# GSE345792 — ABCA7 deficiency compromises astrocytic lipid homeostasis and impairs neuronal support

## Publication
- **DOI:** none. No publication is linked on GEO (no PMID). One web search found only the GEO/OmicsDI record and no preprint, so treat it as unpublished.
- Related work (not this dataset): earlier ABCA7-KO neuron and organoid studies, e.g. PMC11153016.
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE345792

## Study overview
- **Organism / tissue:** Human **iPSC-derived glia-enriched cerebral (cortical) organoids**. **NOT post-mortem tissue and NOT AD patients.** The model is an isogenic **ABCA7 knockout** (an AD risk gene).
- **Technology:** scRNA-seq on fixed whole cells with Parse Biosciences Evercode WT Mini v2 (split-pool combinatorial barcoding), NovaSeq X, split-pipe v1.3.1 (GRCh38).
- **Design:** 6 samples, each pooling 2 organoids: 3 isogenic controls (A1–A6) and 3 ABCA7-/- (A7–A12). GEO has a **single GSM (GSM10016411) that carries all 6 samples' files**; genotype per sample is in `GSE345792_supplementary_info_on_samples.txt.gz`.
- ABCA7 loss gives astrocyte-specific mitochondrial and stress signatures in the organoids, lipid remodelling, ferroptosis, and impaired neuronal support. The latter findings come mainly from iPSC-astrocyte follow-up experiments.

## Files
| File | Size | Format | Contents |
|---|---|---|---|
| GSE345792_RAW.tar | 2.1 GB | tar of 24 files (4 per sample) | `sampleN_anndata.h5ad`: processed AnnData. `sampleN_count_matrix.mtx.gz`: raw counts, **cells x genes**. `sampleN_cell_metadata.csv.gz`: Parse per-cell QC. `sampleN_all_genes.csv.gz`: 58,395 genes |
| GSE345792_supplementary_info_on_samples.txt.gz | <1 KB | TSV | sample → title / genotype (Control vs ABCA7) |
| GSE345792_readme.txt | <1 KB | text | link to Parse demultiplexing instructions |

## Dimensions
- **Cells:** 14,599 in total (cell_metadata rows):
  - sample1: 2,374
  - sample2: 2,631
  - sample3: 3,474
  - sample4: 2,164
  - sample5: 1,721
  - sample6: 2,235
- The h5ad for sample5 holds the same 1,721 cells.
- **Genes/features:** 58,395 in the count MTX / all_genes.csv (Ensembl ID plus symbol). The h5ad keeps 29,171 genes (filtered).

## Expression data
- **Raw counts:** yes, in `*_count_matrix.mtx.gz`: integer, header `Rows=cells, Cols=genes`.
- **Normalised data:** yes, in the h5ad. `X` and layer `norm10k` hold non-integer normalised values (range 0.1–10; log1p / normalise-10k per `uns`). There are no raw counts in the h5ad.
- Other: the h5ad has PCA, UMAP, neighbours and HVGs, each computed **per sample** (one h5ad per sample, not integrated).

## Metadata
- **Cell-level metadata:** yes, but QC only:
  - bc_wells (cell ID)
  - sample, species
  - gene_count, tscp_count, mread_count
  - bc1/2/3_well and _wind (Parse barcoding wells)
  - The h5ad obs adds `leiden` (per-sample clusters; 15 in sample5).
- **Cell-type annotations:** **no.** Only per-sample unlabelled Leiden clusters.
- **Sample-level metadata:** genotype (Control / ABCA7-/-) and organoid IDs, from the supplementary info file / sample titles
- **Link cells → samples/genotype:** the `sample` column (sample1–3 = Control, sample4–6 = ABCA7-/-)
- **Embeddings:** X_pca, X_umap (per sample)

## Usability assessment
- **Usability score: 1/5**
- Strengths:
  - Clean Parse counts plus genotype labels; a decent ABCA7-KO organoid resource.
- Caveats:
  - Organoid / iPSC model, not human AD cortex tissue.
  - No cell-type labels, and the per-sample processing is unintegrated.
  - Small (6 pools, ~14.6k cells).
- **How to load:**
```python
import scanpy as sc, pandas as pd, scipy.io as sio, anndata as ad
X = sio.mmread("GSM10016411_sample1_count_matrix.mtx.gz").tocsr()          # cells x genes, raw counts
obs = pd.read_csv("GSM10016411_sample1_cell_metadata.csv.gz", index_col=0)
var = pd.read_csv("GSM10016411_sample1_all_genes.csv.gz", index_col=0)
a = ad.AnnData(X, obs=obs, var=var)
```
