# GSE295998 — Single-cell profiling of limbic excitatory neurons reveals dysregulation of metabolic pathways in Parkinson's disease

## Publication
- **DOI:** none. No publication is linked on GEO (no PMID). One web search found no preprint, so treat it as unpublished. Contributors on GEO: Glock C, Watanabe TH, Smith JH, Friedman BA, Mordes DA.
- Related: BioProject PRJNA1257284
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE295998

## Study overview
- **Organism / tissue:** Human post-mortem **amygdala**. This is **NOT cortex and NOT an AD study**: the disease is **Parkinson's disease (PD)**. Some donors have mild AD neuropathologic change (ADNC), with Braak NFT stage 0–4.
- **Technology:** snRNA-seq, 10x Chromium 3' v3.1, NovaSeq 6000. Cell Ranger v6 (GRCh38, introns included), then CellBender v0.2.
- **Design:** 15 PD vs 9 control libraries (GEO), from 23 donors in 3 cohorts. Subject01 (control) has two libraries, L1 and K1. 24 GSMs in total.
- The study profiled amygdala nuclei from late-onset PD and age-matched controls (168,270 nuclei after QC). It reports metabolic-pathway perturbation (including TFEB up) in limbic excitatory neurons and a shift toward activated microglia in PD.

## Files
| File | Size | Format | Contents |
|---|---|---|---|
| GSE295998_RAW.tar | 5.2 GB | tar of 48 10x HDF5 files | Per library: `*_cellbender_filtered.h5` (CellBender output, cell-called barcodes) and `*_raw_feature_bc_matrix.h5` (Cell Ranger unfiltered droplets, ~1.09 M barcodes each) |
| GSE295998_UmapCoordinatesAndClusterAssignments.txt.gz | 24 MB | TSV, 168,270 rows x 47 cols | Per-nucleus metadata for the post-QC cells, with annotations and UMAPs |

## Dimensions
- **Cells/nuclei:** 168,270 post-QC nuclei, from the metadata table; all are scDblFinder singlets. The CellBender-filtered h5s hold 305,729 barcodes in total (summed over 24 files) before the authors' QC.
- **Genes/features:** 58,302 (Ensembl IDs plus symbols, all "Gene Expression"; a larger-than-standard annotation)

## Expression data
- **Raw counts:** yes. The CellBender h5 `data` is uint32 integers (ambient-corrected counts). The raw Cell Ranger h5 has integer UMIs.
- **Normalised data:** no
- Other: CellBender latent encodings and cell probabilities sit inside the h5. No processed object (Seurat/h5ad) is provided.

## Metadata
- **Cell-level metadata:** yes (`UmapCoordinatesAndClusterAssignments.txt.gz`). Columns:
  - Barcode, e.g. `Library01_ACACGCGTCCTAAACG-1`. LibraryNN maps to L1–L8, K1–K8, J1–J8 in order; the suffix matches the barcodes in the CellBender h5.
  - Library, Subject (23), Cohort (3), Sex, Age
  - Condition (PD / Control), Pathology (Lewy body limbic / diffuse, mild ADNC…), Braak_braak_nft_stage (0–4)
  - QC: nCount_RNA, nFeature_RNA, percent.mt, percent.malat1, percent.ribo, splice_ratio, scDblFinder score/class
  - SingleR label transfers with scores: celltype (7), orig_anno (45 Allen-like subtypes), space_anno (amygdala subregions such as BLA, CEA), cellType (19), vineseq (vascular)
  - Celltype.l1, Celltype.l2, Celltype.l3
- **Cell-type annotations:** yes, at 3 levels:
  - l1 (7): Oligodendroglia, Neuron, Astrocyte, Micro_PVM, Ciliated_glia, Vascular, Lymphocyte
  - l2 (11): adds Excitatory/Inhibitory, OPC, COP, Precursor
  - l3 (56 subclusters): Ex.1–5, In.1–10, Oligo.1–5, Astro.1–6, MG/PVM.1–10, …
- **Sample-level metadata (GEO characteristics):** tissue, disease state, sex, age, cohort, pathology, Braak NFT stage (also present in the cell table)
- **Link cells → donors/clinical data:** directly, via the Subject / Condition / Braak columns in the cell table. Join to the h5 via library + barcode.
- **Embeddings:** UMAP coordinates for all nuclei plus 8 lineage-specific UMAPs (microglia, astrocyte, oligodendroglia, neuronal, ciliated glia, vascular, ExN, InN). No PCA.

## Usability assessment
- **Usability score: 2/5**
- Strengths:
  - Clean, well-annotated data: CellBender counts, rich per-cell metadata with multi-level cell types, and donor clinical data including Braak stage.
- Caveats:
  - Wrong disease (PD) and wrong region (amygdala, subcortical/limbic). Only a few donors carry mild ADNC.
  - No single object: you must assemble 24 h5 files and subset to the 168,270 annotated barcodes.
  - Possibly usable only as a non-AD comparison or for Braak-stage covariates.
- **How to load:**
```python
import scanpy as sc, pandas as pd, tarfile
meta = pd.read_csv("GSE295998_UmapCoordinatesAndClusterAssignments.txt.gz", sep="\t", index_col=0)
# after extracting the *_cellbender_filtered.h5 files from the RAW.tar to a scratch dir:
libs = {f"Library{i+1:02d}": l for i, l in enumerate([f"{p}{n}" for p in "LKJ" for n in range(1, 9)])}
ad = sc.read_10x_h5("GSM8963184_L1_cellbender_filtered.h5"); ad.obs_names = "Library01_" + ad.obs_names
# concat all libraries, then: ad = ad[ad.obs_names.isin(meta.index)]; ad.obs = meta.loc[ad.obs_names]
```
