# GSE278619 — GRAMD1B is a novel regulator of lipid homeostasis, autophagic flux, and phosphorylated tau

## Publication
- **DOI:** [10.1038/s41467-025-58585-w](https://doi.org/10.1038/s41467-025-58585-w) — Acosta Ingram D et al., *Nature Communications* (2025). "GRAMD1B is a regulator of lipid homeostasis, autophagic flux and phosphorylated tau." (PMID 40204713)
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE278619

## Study overview
- **Organism / tissue:** **Human iPSC-derived neural organoids (HNOs)** — **NOT post-mortem brain, NOT AD tissue.** Model of FTLD-tau (MAPT R406W).
- **Technology:** single-cell RNA-seq (dissociated organoids), 10x Chromium 3' (Cell Ranger 6.1.2), NovaSeq (GPL24676).
- **Design:** 3 iPSC lines — WT (CRISPR-corrected isogenic control F11362.11C11), HET (MAPT R406W/+, F11362.11F10), HOM (MAPT R406W/R406W, GIH-143) — at day 72 and day 120; 2 replicates each (5 organoids pooled per library) = 12 GSMs.
- scRNA-seq found GRAMD1B up-regulated in excitatory neurons of MAPT-mutant organoids; the paper validates GRAMD1B increase in human FTLD/AD brain and PS19 mice by other methods (not deposited here).

## Files
| File | Size | Format | Contents |
|---|---|---|---|
| GSE278619_annotated_processed_seurat.rds.gz | 2.0 GB | Seurat v4.1.0 RDS (gzip) | Merged, QC'd, SCT-normalised, annotated object (all 12 samples) |
| GSE278619_RAW.tar | 488 MB | tar of 36 files | Per-sample Cell Ranger filtered 10x triplets (GSM*_S1..S12_{barcodes,features,matrix}) |

## Dimensions
- **Cells:** 36,782 in the Seurat object (post-QC). Per-sample filtered matrices in RAW.tar: 44,697 barcodes total (1,714–6,866 per sample).
- **Genes/features:** 17,074 in Seurat object (gene symbols; filtered); 36,601 in raw triplets (Ensembl ID + symbol, Gene Expression only).

## Expression data
- **Raw counts:** yes — RNA `counts` integer (sampled values 1–1901). Raw triplets also integer (`matrix coordinate integer`).
- **Normalised data:** yes — SCT assay (`counts` corrected integer, `data` log1p, `scale.data` 3,000 HVGs). Note RNA `data` slot equals raw counts (not log-normalised).
- Other: `RCA` assay (8 reference-component-analysis scores: Endothelial, Excitatory Neuron, Inhibitory Neuron, IPC, Microglia, Mural, OPC, Radial Glia).

## Metadata
- **Cell-level metadata:** yes, 29 columns: `sample` (12, e.g. D72_WT_rep1), `timepoint` (D72/D120), `genotype` (WT/HET/HOM), QC (`nCount_RNA`, `nFeature_RNA`, `subsets_mito_percent`, `subsets_ribo_percent`, `nCount/nFeature_originalexp`), cell cycle (`S.Score`, `G2M.Score`, `Phase`), `seurat_clusters`, `SCT_snn_res.1` (34), `RCA_snn_res.5.5` (75), `cluster_names`, `subclusters`, `subclusters_long`, umap/pca/rca_umap coordinates.
- **Cell-type annotations:** yes — `cluster_names` (6: Excitatory Neuron 13,252, Radial Glia 11,195, Inhibitory Neuron 4,940, IPC 3,434, Unclassified 3,091, Mural 870); `subclusters` (14, e.g. Ex Deep Layer, Ex Upper Layer, Ex Newborn, RG Astrocyte, RG OPC, RG Early/Late); `subclusters_long` (139). No microglia/oligodendrocytes (organoid).
- **Sample-level metadata (GEO characteristics):** cell line, genotype, timepoint (in title), technical replication.
- **Link cells → donors/clinical data:** `sample`/`genotype`/`timepoint` columns in meta.data (no donors — cell lines).
- Embeddings: PCA (50), UMAP, RCA-UMAP.

## Usability assessment
- **Usability score: 1/5**
- Well-curated object (raw counts, SCT, annotations, sample info; loads in one step), **but** it is iPSC-derived neural organoid data modelling MAPT-R406W FTLD-tau — no human AD tissue, no cortex, no microglia. Not appropriate for an AD-cortex atlas.
- Possible use only as an in vitro tauopathy reference.
- **How to load:** `o <- readRDS("GSE278619_annotated_processed_seurat.rds.gz")` (single-gzipped; loads directly, ~25 s).
