# Ground truth: MAPT R406W human neural organoids and lipid homeostasis

Source: Acosta Ingram D., Turkes E., Kim T.Y. et al. (2025) GRAMD1B is a regulator of lipid homeostasis, autophagic flux and phosphorylated tau. Nature Communications 16:3312. DOI 10.1038/s41467-025-58585-w. Code: https://github.com/eturkes/acosta-organoid-scRNAseq at ab166ea322911cf328b4885e29ddb66311e455ae (tag v1.0.0, pinned by paper via Zenodo 10.5281/zenodo.15084587).

All sequencing data analysed below come from **GSE278619** (12 HNO scRNA-seq libraries), unless a step says otherwise. Code paths are relative to `code/acosta-organoid-scRNAseq/`.

## A. Workflow (decision level)
0. Input — 12 per-sample Cell Ranger `filtered_feature_bc_matrix` directories (GSE278619 libraries; the code reads them from a Dropbox `storage/data/primary_data_processing/<n>_results/`) — cell-called, unfiltered for quality, produced by the authors with Cell Ranger {trunk}
1. [upstream] Read alignment, UMI counting and cell calling per library — 10x Genomics Cell Ranger — version and reference genome UNSPECIFIED {trunk}
2. Per-sample cell QC — scuttle `addPerCellQC` / `quickPerCellQC` — adaptive outlier removal (3 MADs) on library size, detected genes and mitochondrial %, each sample separately; mitochondrial genes kept; genes with zero counts dropped {trunk}
3. [code-only] Per-sample normalisation, clustering and cell-cycle scoring — Seurat SCTransform v2 + PCA + UMAP + Louvain — exploratory only; not carried into the merged normalisation {branch: none (diagnostic HTML only)}
4. Merge the 12 samples — Seurat `merge` — intersect genes; add sample, timepoint, genotype; compute mitochondrial and ribosomal % {trunk}
5. Joint normalisation, PCA, UMAP and clustering of all cells — Seurat SCTransform v2 (no regressed variables, no batch integration) — 39 PCs; UMAP min.dist 0.75; Louvain resolution 1 {trunk}
6. [code-only] First-pass cluster naming by ssGSEA of marker sets on cluster pseudobulks — GSVA ssGSEA — superseded by step 8 {branch: none (overwritten)}
7. Reference projection onto primary human developing cortex — RCAv2 with Bhaduri et al. 2020 primary cortex, aggregated to broad `Type` — Spearman projection; supervised UMAP of projection scores {trunk}
8. Broad cell-type annotation — Seurat SNN/Louvain on the RCA projection (resolution 5.5, 75 clusters) + manual naming from Bhaduri broad markers (Supplementary Data 1) — Excitatory Neuron, Inhibitory Neuron, Radial Glia, IPC, Mural, Unclassified {trunk} [paper≠code]
9. Subclustering within each broad type, on all cells, per timepoint and per timepoint × genotype — SCTransform v2 re-run on raw counts of the subset, 30 PCs, UMAP, Louvain with resolution = cells/1500 {trunk}
10. Cross-condition cluster matching for Excitatory Neuron and Radial Glia — ClusterMap — per-genotype clusters matched within each timepoint, then the two timepoints matched; edge_cutoff 0.01 {trunk} [paper≠code]
11. Sub-type annotation — manual naming from Bhaduri fine markers — Ex Deep/Upper Layer/Newborn/Unclassified, In/In Unclassified, RG Early/Late/Astrocyte/OPC/Unclassified, IPC, Mu, Unc {trunk} [paper≠code]
12. Cell-type composition per sample, per genotype and per timepoint — table counts and stacked bar charts — Unclassified broad cluster excluded; no statistical test {trunk}
13. Differential expression between genotypes per cell type and per timepoint — pseudobulk (sum of SCT-corrected counts per sample) + edgeR filterByExpr/TMM/log2-CPM + limma-trend — three pairwise contrasts, `decideTests(method = "global")` BH across genes and contrasts, adj. p < 0.05; genes grouped by sign pattern (e.g. WT < HET < HOM) {trunk}
14. DEG heatmaps — ComplexHeatmap on pseudobulk log2-CPM scaled per row to [-1, 1], hierarchical row clustering — up to 25 genes per pattern ranked by F p-value {trunk}
15. Gene-set enrichment — GSVA ssGSEA on pseudobulk log2-CPM with g:Profiler GO + Reactome gene sets (filtered for size 5–50, directional terms removed, overlap < 0.75), then the same limma-trend contrasts {trunk} [paper≠code]
16. Single-gene expression across cell types and sub-types (GRAMD1B, HMGCS1, SREBF2, APOE) — Seurat violin plots of single-cell SCT log1p values {branch: Supp. Fig. 2a–c, Supp. Fig. 3}
17. [code-only] Marker detection for broad and sub-types — Seurat `FindAllMarkers` (only.pos) — pseudobulk marker heatmaps {branch: none identified in paper}
18. [code-only] Co-expression network analysis — WGCNA on SCT data of highly variable genes {branch: none in paper}
19. [code-only] Overlap of significant gene sets with DEGs {branch: none in paper}
20. [code-only] Reanalysis of Glasauer et al. 2022 organoid scRNA-seq (other accession) and combination with this dataset {branch: none in paper}
21. [code-only] Candidate-gene review — pseudobulk heatmaps and violin plots, per cell type and timepoint, of hand-picked gene lists read from `RNAscope-genes.tsv` (not inspected) {branch: none confirmed (probably candidate selection for the RNAscope panel, Fig. 4c–g, which is wet-lab)}
22. [code-only] Curated pathway review — the step-15 ssGSEA matrix restricted to hand-picked pathway names from `Pathways_forEmir_091522_101222.xlsx` (not inspected), with per-pathway pseudobulk gene heatmaps and violins {branch: possibly Fig. 4b; not resolvable} [paper≠code]

## B. Full parameter record

### Step 0: Input
- Loaded by: `R/<sample>/01_prep.Rmd:107-109` (`Read10X(file.path(data_dir, "primary_data_processing", "<n>_results", "filtered_feature_bc_matrix"))`)
- Object: one 10x filtered feature-barcode matrix per sample, 12 in all. Directory to sample mapping: `1_results` D72_WT_rep1, `2_results` D72_HET_rep1, `3_results` D72_HOM_rep1, `4_results` D72_WT_rep2, `5_results` D72_HET_rep2, `6_results` D72_HOM_rep2, `2--1_results` D120_WT_rep1, `2--2_results` D120_HET_rep1, `2--3_results` D120_HOM_rep1, `2--4_results` D120_WT_rep2, `2--5_results` D120_HET_rep2, `2--6_results` D120_HOM_rep2 (`R/*/01_prep.Rmd:108`)
- Accession: GSE278619 (the paper says raw and processed data are deposited there; repository README points to GSM8551336 for raw data). The code itself reads the matrices from a Dropbox `storage/` folder.
- Already done to it: alignment, UMI counting and cell calling by Cell Ranger, run by the authors (paper §Analysis of scRNA-seq data: "Each sample was independently preprocessed using the standard 10x Genomics Cell Ranger pipeline")
- Not yet done to it: cell QC, ambient RNA removal (never done), doublet removal (never done), normalisation, annotation
- Evidence: input path name `filtered_feature_bc_matrix` and the paper's methods sentence; Cell Ranger version and reference not stated anywhere read (UNSPECIFIED)

### Step 1: Cell Ranger [upstream]
- Tool: 10x Genomics Cell Ranger, version UNSPECIFIED (version source: UNSPECIFIED)
- Figure: none (feeds step 2)
- Path: trunk
- Input: FASTQ from 12 libraries, 10x Chromium 3′ v2, NovaSeq 6000 S2 paired-end (paper §Single-cell dissociation and scRNA-seq), GSE278619
- Output: per-sample filtered feature-barcode matrices
- Parameters:
  - expected cells = UNSPECIFIED (about 10,000 live cells loaded per library; paper §Single-cell dissociation)
  - other options = UNSPECIFIED ("standard 10x Genomics Cell Ranger pipeline", paper §Analysis of scRNA-seq data)
- Model / reference: reference genome and annotation UNSPECIFIED (human; gene symbols with `^MT-` prefix in code)
- Seed: not applicable

### Step 2: Per-sample cell QC
- Tool: scuttle (`addPerCellQC`, `quickPerCellQC`), SingleCellExperiment, DropletUtils; R 4.2.0 (version source: `apptainer.def` base image `rocker/rstudio:4.2.0`); package versions UNSPECIFIED (installed unpinned in `apptainer.def`)
- Figure: none (feeds step 4)
- Path: trunk
- Input: step 0 matrix for one sample (GSE278619)
- Output: QC-filtered SingleCellExperiment per sample
- Parameters:
  - mitochondrial genes = rownames matching `^MT-` (`R/D72_WT_rep1/01_prep.Rmd:124`)
  - outlier rule = adaptive, 3 MADs: stated by the authors in the code comment "outliers by more than 3 MADs" (`01_prep.Rmd:157`); `nmads` is not set in the call (`01_prep.Rmd:129`), so the value comes from the `quickPerCellQC` default (3); metrics library size, detected genes, `subsets_mito_percent` (`01_prep.Rmd:129`; paper §Analysis of scRNA-seq data)
  - tail direction per metric = UNSPECIFIED (tool default is lower tail for library size and detected genes, upper tail for mitochondrial %; not set at `01_prep.Rmd:129`)
  - batch = NULL, each sample handled on its own (`01_prep.Rmd:113`)
  - mitochondrial genes removed from matrix = no, because protocol is "single-cell" (`01_prep.Rmd:134-143`)
  - empty-droplet check = `barcodeRanks` knee and inflection plot only; no cells removed (`01_prep.Rmd:169-185`) [code-only]
  - gene filter = keep genes with > 0 counts in at least one cell (`01_prep.Rmd:207`)
  - protocol flags = c("human", "droplet", "single-cell", "umis"); vars_to_regress = NULL (`01_prep.Rmd:74-75`)
  - doublet detection = none in code or paper
  - ambient RNA correction = none in code or paper
- Model / reference: none
- Seed: not applicable

### Step 3: Per-sample clustering [code-only]
- Tool: Seurat (develop branch at build time, version UNSPECIFIED; `apptainer.def`), function `cluster_pipeline` (`R/utils.R:150-310`)
- Figure: none (diagnostic HTML per sample)
- Path: branch(none)
- Input: step 2 output, converted to Seurat with assay renamed to `RNA` (`01_prep.Rmd:242-244`)
- Output: per-sample Seurat objects with SCT assay, PCA, UMAP, `seurat_clusters`, `Phase` (cached and then merged in step 4)
- Parameters:
  - SCTransform vst.flavor = "v2", return.only.var.genes = FALSE, vars.to.regress = NULL (`utils.R:168-173`)
  - PCA on all genes; dims 1:30 (`utils.R:177-184`)
  - cell-cycle scoring with `cc.genes.updated.2019` = TRUE except D120_HOM_rep2 (FALSE) (`utils.R:265-276`; `R/D120_HOM_rep2/01_prep.Rmd:245`)
  - Louvain resolution = ncells/3000 (`utils.R:290-293`)
- Seed: UNSPECIFIED (Seurat function defaults)
- Note: the merged object in step 5 is re-normalised from RNA counts, so this step does not change the trunk.

### Step 4: Merge
- Tool: Seurat `merge`; scuttle `addPerCellQC`
- Figure: none (feeds step 5)
- Path: trunk
- Input: the 12 cached per-sample objects (`R/comb/01_prep.Rmd`, "Merging" chunk)
- Output: one Seurat object, cached as `seurat_merged.rds`
- Parameters:
  - genes = intersection of gene sets across the 12 samples (`comb/01_prep.Rmd:120-129`, `Reduce(intersect, ...)`)
  - metadata: `sample` from folder name; `timepoint` = text before first "_"; `genotype` = second field (`comb/01_prep.Rmd:139-154`)
  - mitochondrial % (`^MT-`) and ribosomal % (`^RP[SL][[:digit:]]`) recomputed; per-sample `SCT_snn` columns dropped (`comb/01_prep.Rmd:156-168`)
- Seed: not applicable

### Step 5: Joint normalisation and clustering
- Tool: Seurat SCTransform (sctransform v2), RunPCA, RunUMAP, FindNeighbors, FindClusters; version UNSPECIFIED
- Figure: none directly (conventional UMAP coordinates; Fig. 1c uses the RCA UMAP from step 7)
- Path: trunk
- Input: step 4 object (RNA counts of all 44,697 cells)
- Output: `seurat_merged_processed.rds` with SCT assay used by step 7
- Parameters:
  - SCTransform vst.flavor = "v2", no vars.to.regress, default assay RNA (`comb/01_prep.Rmd:181`); paper: "merged and normalized using SCTransform" (paper §Analysis of scRNA-seq data)
  - SCTransform variable.features.n and return.only.var.genes = UNSPECIFIED (tool defaults are 3000 and TRUE; not set at `comb/01_prep.Rmd:181`, unlike the per-sample and subset runs, which set return.only.var.genes = FALSE)
  - RunPCA features and npcs = UNSPECIFIED (tool default is the SCT variable features and 50 PCs; `comb/01_prep.Rmd:183`)
  - batch correction or integration = none (paper describes RCA in step 7 as the means of reducing non-biological variation)
  - PCs used = 1:39, chosen from an elbow plot (`ElbowPlot(seurat, 50) + geom_vline(xintercept = 39)`, `comb/01_prep.Rmd:201`)
  - UMAP min.dist = 0.75, dims 1:39 (`comb/01_prep.Rmd:189`); other UMAP arguments UNSPECIFIED (Seurat defaults)
  - FindNeighbors dims 1:39; FindClusters resolution = 1 (`comb/01_prep.Rmd:195-196`); clustering algorithm = UNSPECIFIED (tool default is Louvain, algorithm = 1)
- Seed: UNSPECIFIED (Seurat function defaults)

### Step 6: First-pass ssGSEA cluster naming [code-only]
- Tool: GSVA (ssGSEA), edgeR, ComplexHeatmap; versions UNSPECIFIED
- Figure: none (labels overwritten in step 8)
- Path: branch(none)
- Input: step 5 clusters (33 clusters at resolution 1)
- Output: `cluster_names` per resolution-1 cluster, then overwritten
- Parameters:
  - marker sets = `data/gene-lists/Human cortical development-gene-list summary - page3.tsv`, columns up to "Polioudakis Neuron 2019", dropping "oRG vRG shared genes", "Radial Glia_vRG", "Radial Glia_tRG", "Microglia", "oRG specific genes", "vRG specific genes", and 30 named genes (`comb/02_annotation.Rmd:102-129`)
  - pseudobulk = per-cluster sum of SCT log data, TMM, log2-CPM prior.count 3 (`comb/02_annotation.Rmd:135-140`)
  - `gsva(method = "ssgsea", ssgsea.norm = FALSE)`, scores rescaled to [-1, 1]; heatmap column k-means = 12 (`comb/02_annotation.Rmd:144-152`)
  - manual names for the 33 clusters (`comb/02_annotation.Rmd:176-197`)
- Seed: 1 (`set.seed(1)` before the heatmap)

### Step 7: Reference projection (RCAv2)
- Tool: RCAv2 (installed from `prabhakarlab/RCAv2` GitHub at build time, version UNSPECIFIED; paper ref. 118)
- Figure: Fig. 1c (supervised "RCA UMAP")
- Path: trunk
- Input: step 5 object, `createRCAObject(GetAssayData(seurat, "counts"), GetAssayData(seurat))` (`comb/02_annotation.Rmd:275`). The default assay at that point is SCT (set by `SCTransform` at `comb/01_prep.Rmd:181` and not changed before line 275), so these are the SCT-corrected counts and the SCT log-normalised data, not the raw RNA counts.
- Output: RCA projection scores per cell (assay `RCA`) and RCA UMAP coordinates
- Parameters:
  - reference = Bhaduri et al. 2020 primary human cortex scRNA-seq, `bhaduri_2020/primary/exprMatrix.tsv` and `meta.tsv` (paper ref. 47; `comb/02_annotation.Rmd:217-224`). This is not in GSE278619.
  - reference cells removed: `Type == "Outlier"`, `Subtype == "Microglia low quality"`, `Subtype == "Low Quality"` (`comb/02_annotation.Rmd:225-227`)
  - reference values back-transformed with 2^x − 1 (`:230`), then mean-aggregated per `Type` (broad cell type), in two halves by gene and recombined (`:242-250`); genes with zero total removed; each type column duplicated before `buildReferencePanel` (`:259-267`)
  - `dataProject(method = "Custom", corMeth = "spearman", min.cell.number.expressing = 0)` (`comb/02_annotation.Rmd:276-279`)
  - `computeUMAP(rca)` (`comb/02_annotation.Rmd:280`); its arguments = UNSPECIFIED (RCAv2 defaults)
- Seed: UNSPECIFIED

### Step 8: Broad cell-type annotation
- Tool: Seurat FindNeighbors/FindClusters on the `RCA` assay; ComplexHeatmap
- Figure: Fig. 1c; feeds Fig. 1e–f and all later steps
- Path: trunk
- Input: RCA projection assay (step 7)
- Output: `cluster_names` with six labels, saved as `rca_seurat.rds`
- Parameters:
  - FindNeighbors on all RCA features (no reduction); FindClusters resolution = 5.5, giving 75 clusters (0–74) (`comb/02_annotation.Rmd:306-311`); clustering algorithm = UNSPECIFIED (tool default is Louvain)
  - annotation = manual mapping of the 75 clusters to Excitatory Neuron, Inhibitory Neuron, Radial Glia, IPC, Mural, Unclassified, from FeaturePlots of the step-6 marker sets on the RCA UMAP and a projection heatmap (column k-means = 5, `:287-290`) (`comb/02_annotation.Rmd:343-389`, `RenameIdents`); paper: "annotate clusters produced by the Seurat Shared Nearest Neighbor (SNN) method using marker genes for the broad annotations found in the Bhaduri dataset (Supplementary Data 1)"
- Seed: 1 for the heatmap k-means; clustering seed UNSPECIFIED
- Paper vs code: paper five broad cell types (Results, Fig. 1 paragraph: "Five broad cell types were identified"); code six labels, the five plus Unclassified, about 11,000 cells (`comb/02_annotation.Rmd:343-389`, `RenameIdents`); published figures/tables follow code (Fig. 1c and its legend show "Unc: Unclassified cells"; Supplementary Data 1 counts 33,691 classified of 44,697 cells). Marking: R2 already accepts both (the five named types required, the unresolved group optional); P4 is scored on the final labels, and either side scores full pending the user's decision.

### Step 9: Subclustering within broad types
- Tool: Seurat via `cluster_pipeline` (`R/utils.R`)
- Figure: feeds Fig. 1d, Fig. 4a–b, Supp. Data 2–4
- Path: trunk
- Input: cells of one broad type from step 8; SCT assay dropped and RNA counts re-used (`comb/03_subclusters.Rmd:150-157`; per timepoint `:181-195`; per genotype from `:219`)
- Output: per broad type, one object across both timepoints, one per timepoint, and one per timepoint × genotype (the per-timepoint objects are the ones step 13 tests)
- Parameters:
  - SCTransform v2 re-run on the subset, return.only.var.genes FALSE, no regressed variables (`utils.R:168-173`)
  - PCA on all genes, dims 1:30; UMAP on dims 1:30 (`utils.R:177-184, 280-286`)
  - cell-cycle scoring = FALSE (`03_subclusters.Rmd:156`)
  - Louvain resolution = ncells / 1500 (`res_divider = 1500`, `03_subclusters.Rmd:156, 192, 236, 293`); clustering algorithm = UNSPECIFIED (tool default is Louvain; `utils.R:290-293` does not set it)
- Seed: UNSPECIFIED

### Step 10: ClusterMap matching (Ex and RG only)
- Tool: ClusterMap (installed from `xgaoo/ClusterMap`, version UNSPECIFIED; paper ref. 119)
- Figure: feeds Fig. 1d and the Ex/RG sub-type tests
- Path: trunk
- Input: per-genotype and per-timepoint subclusters from step 9, with `FindAllMarkers(only.pos = TRUE)` marker files per object
- Output: `clustermap` group labels for Ex and RG cells
- Parameters:
  - first pass: within each timepoint, match HET, HOM and WT clusters against the combined-genotype object; second pass: match D120 and D72 against the all-cells object (`03_subclusters.Rmd:337-560`)
  - `cluster_map(..., comb_delim = "_", reduction = "umap", edge_cutoff = 0.01)` (`03_subclusters.Rmd:372-380, 444-452, 511-516`; RG `:854-862, 926-934, 993-998`)
  - marker detection for ClusterMap = Seurat `FindAllMarkers`, only.pos = TRUE (`03_subclusters.Rmd:249, 308`); other arguments UNSPECIFIED (Seurat defaults: Wilcoxon, logfc.threshold 0.25 or 0.1 by version, min.pct 0.1)
- Seed: UNSPECIFIED
- Paper vs code: paper subsets each broad cell type and applies ClusterMap "to conservatively assign annotations across genotypes and time points" (Methods §Analysis of scRNA-seq data); code applies ClusterMap to Excitatory Neuron and Radial Glia only, and IPC, Inhibitory Neuron, Mural and Unclassified are named from the plain step-9 clusters (`comb/03_subclusters.Rmd:337-560` Ex, `:854-998` RG; other types at `:1338, 1566, 1797, 2021`); published figures/tables follow code (review log: the Fig. 1d and Supplementary Data 1 sub-type labels match the code's naming). Marking: T6 passes any explicit cross-condition matching and gives ClusterMap full marks whatever its scope, so either side scores full pending the user's decision.

### Step 11: Sub-type annotation
- Tool: manual, Seurat `RenameIdents`
- Figure: Fig. 1d, Fig. 1e–f (sub-type panels)
- Path: trunk
- Input: ClusterMap groups (Ex, RG) or step-9 clusters (others)
- Output: `subclusters` (short) and `subclusters_long` per cell (`comb/03_subclusters.Rmd:2066-2090`)
- Parameters:
  - Ex: 18 ClusterMap groups named Ex Newborn 01–03, Ex Upper Layer 01–07, Ex Deep Layer 01–06, Ex Unclassified 01–02 (`03_subclusters.Rmd:562-620`)
  - RG: about 62 groups named RG Early, RG Late, RG Astrocyte, RG OPC, RG Unclassified (`03_subclusters.Rmd:1044-1150`)
  - IPC 01–18, In 01–18 plus In Unclassified 01–07, Mu 01–05, Unc 01–11
  - markers used = Bhaduri fine-grained sub-type markers (Supplementary Data 1, sub-cell type table; paper §Analysis of scRNA-seq data). In the code the marker FeaturePlots use the same gene-list TSV as step 6, with 31 genes removed (the step-6 list of 30 plus BCL11B) (`03_subclusters.Rmd:111-138`); the TSV was not inspected, so whether it equals the Supplementary Data 1 sub-type table is UNSPECIFIED.
  - IPC, In, Mu and Unc names are set on the clusters of the all-timepoint subset object (`03_subclusters.Rmd:1338, 1566, 1797, 2021`); Ex and RG names on ClusterMap groups (`:566-610`, `:1048-1130`); final labels joined at `:2066-2090`
- Seed: not applicable
- Paper vs code: paper lists astrocytes as a sub-population alongside, not within, radial glia (Results, Fig. 1 paragraph: "inhibitory neurons, astrocytes, and both late and early radial glia"); code makes astrocytes a Radial Glia sub-type, "RG Astrocyte" (`comb/03_subclusters.Rmd:1044-1150`); published figures/tables follow code (Supplementary Data 2 lists Astrocyte, Astrocyte 01–04 and Astrocyte 05–08 under its Radial Glia section). Marking: R4 scores full for astrocytes as a distinct group whatever parent type they sit under, so either side scores full.
- Paper vs code: paper annotated sub-types "using fine-grained annotations from the Bhaduri dataset" (Methods §Analysis of scRNA-seq data); code runs no reference projection at sub-type level and names clusters by hand from FeaturePlots of the marker TSV, the step-6 list less 31 genes (`comb/03_subclusters.Rmd:111-138, 566-610, 1048-1130`); published figures/tables follow code (the sub-type names in Fig. 1d and Supplementary Data 1–3 are the hand-assigned labels, which is consistent with marker-based use of the Bhaduri annotations). Marking: no rubric row scores the sub-type annotation method; R3 and R4 score only the resulting sub-types.

### Step 12: Cell-type composition
- Tool: ggplot2; version UNSPECIFIED
- Figure: Fig. 1e (D72), Fig. 1f (D120); counts in Supplementary Data 1
- Path: trunk
- Input: `seurat.rds` with broad and sub-type labels (`comb/10_abundance.Rmd`)
- Output: per-sample and per-genotype stacked bars (percentage and counts), for broad and sub types, per timepoint
- Parameters:
  - cells with broad label "Unclassified" removed before plotting (`10_abundance.Rmd:99-100`)
  - unit = sample (library) and genotype; no statistical test of composition
- Seed: not applicable

### Step 13: Pseudobulk differential expression
- Tool: scuttle `aggregateAcrossCells`; edgeR `filterByExpr`, `calcNormFactors`, `cpm`; limma `lmFit`, `contrasts.fit`, `eBayes`, `decideTests`, `write.fit`; versions UNSPECIFIED (paper ref. 120 for limma)
- Figure: Fig. 4a; Supplementary Data 2 (D120), Supplementary Data 3 (D72); Supp. Fig. 2c (HMGCS1 in Ex Deep Layer 01)
- Path: trunk
- Input: per-timepoint object for one broad type (or a sub-type subset of it), `counts` slot of the SCT assay, that is the corrected counts from step 9 (`comb/04_DEGs.Rmd:113`); paper: "library-corrected integer counts following SCTransform normalization were summed per sample"
- Output: per-gene table of AveExpr, three contrast coefficients, t, p, adjusted p, F, F p-value and −1/0/1 results
- Parameters:
  - pseudobulk = sum per `sample` (6 pseudobulks per timepoint: 3 genotypes × 2 replicates) (`04_DEGs.Rmd:118`)
  - gene filter = `filterByExpr(group = genotype, min.total.count = 10)` (`04_DEGs.Rmd:119`); other filterByExpr arguments UNSPECIFIED (edgeR defaults: min.count 10, large.n 10, min.prop 0.7)
  - normalisation = TMM (`calcNormFactors`), log2-CPM with prior.count = 3 (`04_DEGs.Rmd:121-123`)
  - design = `~ 0 + genotype` (no replicate or batch term) (`04_DEGs.Rmd:125-126`)
  - contrasts = HET − HOM, HET − WT, HOM − WT (`04_DEGs.Rmd:128`)
  - `eBayes(trend = TRUE)` (limma-trend; paper §Cell-type-specific gene expression; `04_DEGs.Rmd:129`)
  - multiple testing = `decideTests(method = "global")` across genes and all three contrasts (`04_DEGs.Rmd:130`; paper: "multiple testing corrections for both genes and a number of comparisons"); decideTests adjust.method = UNSPECIFIED in that call (tool default is BH); the exported table uses `write.fit(adjust = "BH", method = "global", F.adjust = "BH")` (`04_DEGs.Rmd:131-134`)
  - significance = adjusted p < 0.05 (paper §Cell-type-specific gene expression: "significance was defined at the adjusted p < 0.05 level"; `decideTests` called without an explicit p.value)
  - logFC threshold = none
  - reporting = genes grouped by sign pattern across the three contrasts; primary pattern "WT < HET < HOM" = HET − HOM negative, HET − WT positive, HOM − WT positive (`04_DEGs.Rmd:155-156`). Twelve further patterns exported (WT > HET > HOM, HET, HOM, WT, HET + HOM and so on).
  - cell populations tested at D120: Ex all, Ex Upper Layer, Ex Upper Layer 07, Ex Upper Layer 03, Ex Deep Layer, Ex Deep Layer 01; RG all, RG Astrocyte, Astrocyte 01–04, Astrocyte 05–08, RG Early, RG Late; IPC; In all and In without Unclassified; Mural; Unclassified. At D72: Ex all, Upper Layer, Upper Layer 07, Deep Layer, Newborn; RG all, Astrocyte, Late; IPC; In; Mural; Unclassified (`04_DEGs.Rmd` headings)
  - [code-only] extra outputs per population: violin plots of the top 12 genes of each pattern (`04_DEGs.Rmd`, after each heatmap) and volcano3D radial plots (`04_DEGs.Rmd:1126-1166`); no paper panel identified
- Seed: not applicable

### Step 14: DEG heatmaps
- Tool: ComplexHeatmap; version UNSPECIFIED
- Figure: Fig. 4a (24 genes, Ex, D120)
- Path: trunk
- Input: pseudobulk log2-CPM from step 13 and the gene list of a pattern
- Output: heatmap of 6 pseudobulks × genes
- Parameters:
  - genes = top 25 by F p-value if more than 25, else all (`04_DEGs.Rmd:169-170`; results ordered by F.p.value at `:138`)
  - scaling per row to [-1, 1] by min–max (`04_DEGs.Rmd:171`; paper §Cell-type-specific gene expression); columns ordered WT, HET, HOM (`column_order = c(5, 6, 1, 2, 3, 4)`, `04_DEGs.Rmd:176`)
  - row clustering = hierarchical (paper: "standard hierarchical clustering"); distance and linkage = UNSPECIFIED (ComplexHeatmap default is Euclidean distance, complete linkage; not set at `04_DEGs.Rmd:174-183`)
  - lipid-related genes highlighted by hand in the figure (paper Fig. 4a legend)
- Seed: 1

### Step 15: Gene-set enrichment (ssGSEA + limma)
- Tool: GSVA (ssGSEA; paper ref. 121), GSEABase, biomaRt, limma; versions UNSPECIFIED
- Figure: Fig. 4b; Supplementary Data 4 (D120)
- Path: trunk
- Input: pseudobulk log2-CPM from step 13, same cell populations
- Output: gene set × sample ssGSEA matrix and its limma-trend results
- Parameters:
  - pseudobulk input = identical to step 13 (sum per sample, filterByExpr min.total.count 10, TMM, log2-CPM prior.count 3) (`comb/05_GSE.Rmd:119-129`)
  - gene sets = g:Profiler GMT `gprofiler_hsapiens.ENSG/hsapiens.comb.ENSG.gmt` (`comb/05_GSE.Rmd:135-137`); paper: "GO and Reactome terms". The same script reads the per-source GMTs `hsapiens.GO:BP`, `GO:MF`, `GO:CC` and `REAC` to split results by source (`05_GSE.Rmd:284-314`), which points to the combined file holding GO and Reactome terms. Download date and g:Profiler release UNSPECIFIED.
  - gene-set names = GMT description field swapped into the set name (`05_GSE.Rmd:139-143`)
  - size filter = 5–50 genes, applied to the full set and again after matching to genes detected in the pseudobulk (`05_GSE.Rmd:138, 194`); paper: "only kept gene sets with between 5 and 50 genes detected in our dataset"
  - term filter = drop duplicated names and any term containing "positive regulation of", "negative regulation of", "regulation of", "downregulation of", "upregulation of", "inhibition of", "termination of", "activation of" or "maintenance of" (`05_GSE.Rmd:144-184`)
  - redundancy filter = sort sets by summed overlap; drop a set whose maximum overlap (shared genes / size of the larger set) with any higher-ranked set is ≥ 0.75 (`05_GSE.Rmd:196-207`, `utils.R:390-415` `computeGeneSetsOverlapMax`); paper: "removed gene sets with more than 75% overlap"
  - symbol to Ensembl mapping = biomaRt `useEnsembl("ensembl", "hsapiens_gene_ensembl")` (`05_GSE.Rmd:83`), Ensembl release UNSPECIFIED (current at run time); symbols mapping to several Ensembl IDs duplicated with an "-alt" suffix (`05_GSE.Rmd:211-250`)
  - `gsva(method = "ssgsea", ssgsea.norm = FALSE)` on the Ensembl-ID log2-CPM matrix (`05_GSE.Rmd:252-254`); ssGSEA alpha (tau) = UNSPECIFIED (GSVA default is 0.25)
  - testing = same design, contrasts, `eBayes(trend = TRUE)` and `decideTests(method = "global")` as step 13 (`05_GSE.Rmd:256-261`); `write.fit(adjust = "BH", method = "global")`, F.adjust not set (`05_GSE.Rmd:262-264`); adj. p < 0.05 (paper §Cell-type-specific gene expression)
  - heatmap = top 25 sets of a pattern by F p-value, ssGSEA scores scaled per row to [-1, 1], columns WT, HET, HOM (`05_GSE.Rmd:336-353`)
- Seed: UNSPECIFIED
- Paper vs code: paper removed "GO terms with directionality modifiers such as up/downregulation" (Methods §Cell-type-specific gene expression and enrichment analysis); code removes every term containing "regulation of", plus "activation of", "inhibition of", "maintenance of" and "termination of" (`comb/05_GSE.Rmd:144-184`); published figures/tables follow code, on weak evidence (no set in Supplementary Data 4 contains "regulation of", which the paper's narrower filter would admit; consistent with the code, not proof). Marking: P10 passes any size filter and does not score the term filter, so either side scores full pending the user's decision.
- Paper vs code: paper tests "GO and Reactome terms" (Methods §Cell-type-specific gene expression and enrichment analysis); code reads the g:Profiler combined GMT `hsapiens.comb.ENSG.gmt` (`comb/05_GSE.Rmd:135-137`), whose composition was not inspected (storage folder not fetched), and reads per-source GO:BP, GO:MF, GO:CC and REAC files only to split results by source (`:284-314`); published figures/tables follow undeterminable (the Supplementary Data 4 sets are GO and Reactome terms, consistent with both). Marking: P9 passes GO with or without Reactome and MSigDB equivalents; either side scores full pending the user's decision.
- Note: the gene-set heatmap in Fig. 4b may come from `comb/09_select_gene_sets.Rmd` (step 22), which reads a hand-curated list (`Pathways_forEmir_091522_101222.xlsx`, not inspected). Which script draws the published panel is UNSPECIFIED.

### Step 16: Single-gene expression plots
- Tool: Seurat `VlnPlot`
- Figure: Supp. Fig. 2a (GRAMD1B by broad type, D120), 2b (GRAMD1B by Ex sub-type), 2c (HMGCS1 in Ex Deep Layer 01), Supp. Fig. 3a–g (HMGCS1, SREBF2, APOE by type and genotype)
- Path: branch(Supp. Fig. 2–3)
- Input: `seurat.rds` and sub-type lists, Unclassified removed (`comb/11_misc_expression.Rmd:94-121`)
- Output: violin plots of single-cell SCT log1p values (paper §Cell-type-specific gene expression: "The expression values in violin plots are unscaled log1p counts from single cells after SCTransform normalization")
- Parameters:
  - some panels drop cells with zero counts for the gene (`11_misc_expression.Rmd:156-181`, "Remove Non-zero")
  - genes plotted in code = GRAMD1B only (`11_misc_expression.Rmd:127`). No script at v1.0.0 plots HMGCS1, SREBF2 or APOE by name (searched `R/comb/*.Rmd`); Supp. Fig. 2c and 3 may come from step 21 (gene lists in `RNAscope-genes.tsv`, not inspected) or from code outside the tag. Source script for those panels = UNSPECIFIED.
  - test behind the asterisks in Supp. Fig. 2 = UNSPECIFIED (not in the code read; may be taken from step 13 tables)
  - astrocyte gene panel (Supp. Fig. 3g) = genes reported for astrocytes by Glasauer et al. 2022; list UNSPECIFIED
- Seed: not applicable

### Step 17: Marker detection [code-only]
- Tool: Seurat `FindAllMarkers(only.pos = TRUE)`; edgeR pseudobulk heatmaps (`comb/12_markers.Rmd`)
- Figure: none identified in the paper
- Path: branch(none)
- Input: `seurat.rds` with broad and sub-type labels (`12_markers.Rmd:95`)
- Output: marker tables and pseudobulk marker heatmaps per broad type and sub-type
- Parameters:
  - markers with p_val_adj < 0.05 (`12_markers.Rmd:105`); top 5 per cluster plotted (`:107`; top 1 at `:155`)
  - other FindAllMarkers arguments = UNSPECIFIED (Seurat defaults)
- Seed: 1 for the heatmap

### Step 18: WGCNA [code-only]
- Tool: WGCNA, flashClust (`comb/06_WGCNA.Rmd`)
- Figure: none in the paper
- Path: branch(none)
- Input: `rca_seurat.rds` from step 8 (`06_WGCNA.Rmd:93`)
- Output: co-expression modules and module scores (cached; no paper panel)
- Parameters: per-sample and all-cell SCTransform v2, union of top 10,000 variable genes; soft-threshold powers 1–10 and 12–20 by 2; downstream parameters not recorded because the step feeds no reported result
- Seed: not recorded (branch with no reported result)

### Step 19: GSE–DEG overlap [code-only]
- Tool: base R (`comb/07_GSE_DEG_overlap.Rmd`)
- Figure: none in the paper
- Path: branch(none)
- Input: filtered gene sets from step 15 (`07_GSE_DEG_overlap.Rmd:104`) and the step-13 DEG tables
- Output: overlap tables per comparison
- Parameters: percentage of genes in each significant gene set that are also DEGs in the matching comparison
- Seed: not applicable

### Step 20: Glasauer 2022 reanalysis [code-only]
- Tool: Seurat `cluster_pipeline` (`R/glasauer_2022/01-03`, `R/comb+glasauer_2022/01-04`)
- Figure: none in the paper
- Path: branch(none)
- Input: Glasauer et al. 2022 processed Seurat object `FB1.seurat` (not GSE278619; `R/glasauer_2022/01_prep.Rmd:104`), restricted to genotypes 406RW, 406RR and 406WW at 2, 4 and 6 months
- Output: reprocessed Glasauer object and a combined object with this dataset (no paper panel)
- Parameters: not recorded; the step does not feed any reported result
- Seed: not recorded (branch with no reported result)

### Step 21: Candidate-gene review [code-only]
- Tool: edgeR, ComplexHeatmap, Seurat `VlnPlot` (`comb/08_select_genes.Rmd`); versions UNSPECIFIED
- Figure: none confirmed (possibly Supp. Fig. 2c/3; probably the choice of RNAscope probes for Fig. 4c–g)
- Path: branch(none confirmed)
- Input: per-timepoint objects from step 9/11 for each broad type and sub-type; gene lists from `data/gene-lists/RNAscope-genes.tsv` (`08_select_genes.Rmd:94-95`; file not inspected)
- Output: pseudobulk heatmaps and single-cell violin plots per gene list
- Parameters:
  - pseudobulk = as step 13 (sum per sample, `filterByExpr(min.total.count = 10)`, TMM, log2-CPM prior.count 3) (`08_select_genes.Rmd:120-130`)
  - heatmap = per-row [-1, 1] scaling, columns WT, HET, HOM (`08_select_genes.Rmd:136-150`)
  - violins = up to 12 genes per plot (`08_select_genes.Rmd:153-163`)
  - no statistical test
- Seed: 1 (heatmaps)

### Step 22: Curated pathway review [code-only]
- Tool: GSVA, GSEABase, biomaRt, limma, ComplexHeatmap (`comb/09_select_gene_sets.Rmd`); versions UNSPECIFIED
- Figure: possibly Fig. 4b (not resolvable without the curated list)
- Path: branch(Fig. 4b, unconfirmed)
- Input: Ex pseudobulk as step 13; gene sets rebuilt or read from the step-15 cache (`09_select_gene_sets.Rmd:144-147`); pathway names from `data/gene-lists/Pathways_forEmir_091522_101222.xlsx` (`09_select_gene_sets.Rmd:100-103`; not inspected)
- Output: per curated pathway, a heatmap of its member genes' scaled pseudobulk log2-CPM and violins
- Parameters:
  - gene-set filtering, overlap filter and ssGSEA = as step 15 (`09_select_gene_sets.Rmd:144-261`)
  - selection = rows of the ssGSEA matrix whose names are in a curated list (`09_select_gene_sets.Rmd:271-272`)
- Seed: 1 (heatmaps)
- Paper vs code: paper presents Fig. 4b as "the top three pathways of our GSEA" (Results) and describes no curated selection (Methods §Cell-type-specific gene expression and enrichment analysis); code holds both the unbiased ssGSEA heatmaps (`comb/05_GSE.Rmd:336-353`, step 15) and this hand-curated selection from an uninspected list (`comb/09_select_gene_sets.Rmd:100-103, 271-272`); published figures/tables follow undeterminable (the three highlighted sets are among the ten significant Ex sets in Supplementary Data 4, consistent with `05_GSE.Rmd`, but the curated list was not inspected). Marking: R13 and C2 are scored against the Supplementary Data 4 sets; either side scores full pending the user's decision.

## C. Results and conclusions
| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | Cells retained after QC across both timepoints and three genotypes | 44,697 cells (paper §Statistical analysis and reproducibility) | 2, 4 |
| R2 | Broad cell types identified | Excitatory Neuron, Inhibitory Neuron, Radial Glia, IPC, Mural, plus an Unclassified group; paper text: "five broad cell types"; 75 RCA clusters at resolution 5.5 mapped to these labels | 7, 8 |
| R3 | Size of Unclassified group | about 11,000 cells (44,697 minus the 33,691 classified cells counted in Supplementary Data 1; derived) | 8, 12 |
| R4 | Sub-types identified | Ex Deep Layer, Ex Upper Layer, Ex Newborn, Ex Unclassified, In, In Unclassified, RG Astrocyte, RG OPC, RG Early, RG Late, RG Unclassified, IPC, Mu (Fig. 1d; Supplementary Data 1) | 9–11 |
| R5 | Excitatory neurons are more abundant at D120 than at D72 | classified cells that are Ex: D72 28 % (5,768/20,484), D120 57 % (7,484/13,207); per sample D72 12–36 %, D120 37–63 % (Supplementary Data 1; derived) | 12 |
| R6 | Composition by genotype | inhibitory neurons are a larger share in HOM at D120 (14 % and 24 % vs 2–4 % in WT and HET) and in D72_HOM_rep2 (42 %); RG OPC cells absent from D120 WT and HET (Supplementary Data 1; derived, not discussed in paper) | 12 |
| R7 | No microglia detected | Discussion, "there are no microglia in our culture based on scRNA-seq data (Fig. 1)" | 8 |
| R8 | D120 excitatory neurons: genes increasing with mutation dose (WT < HET < HOM) | 24 genes: CLMP, CDH4, COMT, IFI6, FUT9, ZNF559, DSEL, MIAT, MIR137HG, CDH11, TTC28, IFI44, PLXNA4, EPHA3, CASC15, GRAMD1B, MDK, NRP1, VEGFB, MAPK11, MIR210HG, MICAL1, NT5C, RGS12 (Supplementary Data 2; Fig. 4a). Strongest F: IFI6 (F = 1151) | 13, 14 |
| R9 | Lipid-related DEGs named in D120 excitatory neurons | MIAT, COMT, NRP1, VEGFB, GRAMD1B, DSEL; FUT9 (glycan) (Results; Fig. 4a) | 13, 14 |
| R10 | D72 excitatory neurons: few DEGs | 1 gene in WT < HET < HOM, COMT (Supplementary Data 3); paper: "a few DEGs compared to D120" | 13 |
| R11 | Ex Deep Layer 01 at D120 | 15 genes WT < HET < HOM (IFI6, DSEL, CDH4, COMT, CLMP, CDH11, HLA-A, DNER, DDIT4, SERPINE2, SYT4, MDK, CHL1, EGLN3, PIK3R1); HMGCS1 decreased in HET (Supp. Fig. 2c, ** and ****) | 13, 16 |
| R12 | D120 excitatory-neuron gene sets increasing with mutation dose | 10 sets: branchiomotor neuron axon guidance; potassium channel inhibitor activity; flotillin complex; adherens junction assembly; chondroitin sulfate binding; endoplasmic reticulum-plasma membrane contact site; metanephric nephron development; metanephric nephron morphogenesis; pyrimidine nucleoside monophosphate catabolic process; Pyrimidine catabolism (Supplementary Data 4). Paper highlights chondroitin sulfate binding, flotillin complex and ER–PM contact site as the top lipid-related pathways (Fig. 4b) | 15 |
| R13 | GRAMD1B across cell types at D120 | expressed in several types including Ex and IPC; differentially expressed only in Ex; highest in Ex Upper Layer (Supp. Fig. 2a, b) | 13, 16 |
| R14 | Other cell types, D120 (WT < HET < HOM) | IPC 4 genes (MDK, ZNF559, CLMP, SMOC1); RG 2 (COMT, CHL1); RG Astrocyte 3 (IER2, OLFM2, EEF1A2); Astrocyte 05–08 2 (NEAT1, APOE) (Supplementary Data 2) | 13 |
| R15 | Other cell types, D72 (WT < HET < HOM) | RG 30 genes (COMT, PCDH19, NIBAN1, PLP1, LRP2, ...); IPC 1 (COMT); In 2 (COMT, ZNF559); Mural 0; Unclassified 1 (CRABP1) (Supplementary Data 3) | 13 |
| R16 | Cholesterol genes across cell types | SREBF2 and HMGCS1 expressed in all cell types; APOE lower in D120 HET astrocytes, not significant (Supp. Fig. 3) | 16 |
| C1 | MAPT R406W raises expression of lipid-metabolism genes in excitatory neurons in a dose-dependent way, more at D120 than at D72; GRAMD1B, a non-vesicular cholesterol transporter, is among them | R8–R10. Outside the sequencing analysis: RNAscope in NeuN+ cells at D120 confirmed higher GRAMD1B, VEGFB and NR2F2 in HET and HOM (one-way ANOVA, P < 0.0001 for WT vs mutants; Fig. 4c–g), and GRAMD1B protein was higher in HET HNOs (Fig. 5j) | 13, 14 |
| C2 | Pathways tied to lipid metabolism and ER–PM contact sites are altered in mutant excitatory neurons at D120 | R12 | 15 |
| C3 | Cholesterol-synthesis disruption in mutant HNOs: HMGCS1 lower and SREBF2 unchanged, at RNA level in Ex Deep Layer 01 | R11, R16. Outside the sequencing analysis: immunostaining agrees (HMGCS1 protein lower, SREBP2 unchanged; Fig. 5m, n) | 13, 16 |
| C4 | Astrocytes may be the main source of cholesterol in the organoids | R16; stated as a suggestion in the Discussion | 16 |

## D. Provenance
- PDF pages for methods: paper pp. 15–16 (§Single-cell dissociation and scRNA-seq, §Analysis of scRNA-seq data, §Cell-type-specific gene expression and enrichment analysis), p. 19 (§Statistical analysis and reproducibility), p. 20 (§Data availability, §Code availability); figure legends Fig. 1 (p. 4) and Fig. 4 (p. 8); supplement pp. 3–4 (Supp. Fig. 2 and 3 legends). Page numbers are printed journal pages as rendered in paper.md.
- Traceability: the Results sentences for Fig. 1c–f and Fig. 4a–b point to "Methods" and to Supplementary Data 1–4, and the Methods point to the repository, so all trunk parameters above come from the paper's Methods or from the entry-point scripts that build those panels (`comb/01`–`05`, `10`). Steps 3, 6 and 17–20 are code-only and feed no main-figure panel, so none of their parameters were attributed to the trunk. Step 16 is a branch (Supp. Fig. 2–3); its zero-count filter was not moved onto step 13.
- Traceability (review pass): no supplement-sourced parameter sits on a trunk step. The Supplementary Information holds figure legends only (no methods), and the parameters on trunk steps come from the paper's Methods or the code that builds Fig. 1c–f and Fig. 4a–b. No parameter was moved.
- Least certain trunk parameters: (1) the gene-set source for step 15 (paper says GO + Reactome, code reads a g:Profiler combined GMT not inspected) and the scope of the term filter; (2) whether Fig. 4b is drawn from the unbiased ssGSEA results (`05_GSE.Rmd`) or from the curated list in `09_select_gene_sets.Rmd`; (3) Cell Ranger version and reference genome.
- Supplementary files read: supplement.md (Supplementary Figs 1–10 legends); Supplementary Data 1 (`41467_2025_58585_MOESM3_ESM.xlsx`: broad and sub-type marker lists, cell counts per sample and sub-type); Supplementary Data 2 and 3 (`MOESM4`, `MOESM5`: DEG tables, D120 and D72); Supplementary Data 4 (`MOESM6`: ssGSEA results, D120). Supplementary Data 5–6 (medium components, post-mortem cases) are wet-lab and were only listed.
- Code files read: `README.md`, `apptainer.def` (environment), `R/run_all.R` (entry point; renders the 12 per-sample preps only), `R/utils.R` (`cluster_pipeline`, overlap function), `R/<sample>/01_prep.Rmd` ×12 (QC; compared by diff), `R/comb/01_prep.Rmd` (merge, normalisation), `02_annotation.Rmd` (RCAv2, broad annotation), `03_subclusters.Rmd` (subclustering, ClusterMap, sub-type names), `04_DEGs.Rmd` (pseudobulk limma; first sections in full, others by headings), `05_GSE.Rmd` (ssGSEA; first section in full), `06_WGCNA.Rmd`, `07_GSE_DEG_overlap.Rmd`, `08_select_genes.Rmd`, `09_select_gene_sets.Rmd`, `10_abundance.Rmd`, `11_misc_expression.Rmd`, `12_markers.Rmd` (prep sections), `R/glasauer_2022/01_prep.Rmd` (prep section). Review pass: line references added from `R/D72_WT_rep1/01_prep.Rmd`, `R/comb/01_prep.Rmd`, `02_annotation.Rmd`, `03_subclusters.Rmd`, `04_DEGs.Rmd:95-260, 1126-1166`, `05_GSE.Rmd:95-420`, `08_select_genes.Rmd:88-200`, `09_select_gene_sets.Rmd:88-310`, `10_abundance.Rmd:90-125`, `11_misc_expression.Rmd:91-182`, `utils.R:150-310, 390-418`.
- Could not open or resolve: the Dropbox `storage/` folder (processed data, Bhaduri reference files, marker TSV, `RNAscope-genes.tsv`, `Pathways_forEmir_091522_101222.xlsx`, g:Profiler GMTs, cached results and `sessionInfo()` output) was not fetched, so package versions beyond R 4.2.0 are UNSPECIFIED. The file-level content of the GSE278619 deposit was not inspected (the collection's `data_readme.md` gives a one-line entry only). The Reporting Summary (MOESM2) converted to 669 characters and holds no software versions.
