# Ground truth: Microglia across AD, DLB and PDD in human prefrontal cortex

Source: Chia S-Y, Li M, Li Z, et al. Single-nucleus transcriptomics reveals a distinct microglial state and increased MSR1-mediated phagocytosis as common features across dementia subtypes. Genome Medicine (2025) 17:92. doi 10.1186/s13073-025-01519-4. Code: https://github.com/JinmiaoChenLab/NNI_paper at 74a1a4c0eb987b6004d1471d68244027b2f7ca5f (default branch HEAD on 2026-11-11; not pinned by the paper).

Code paths below are relative to `code/NNI_paper/`. The repository is a revision-stage set of 15 R scripts; it starts from intermediate objects that are not in the repository, has no driver, no session information and no environment file, and omits several analyses the paper reports (noted per step as `[paper-only]`). All data in the trunk come from GEO GSE303823 unless stated.

## A. Workflow (decision level)

0. Input — the authors' code starts from per-sample Cell Ranger `filtered_feature_bc_matrix` folders (20 samples); the agent under test starts from the GSE303823 Seurat v4 object (87,470 nuclei × 33,538 genes, raw counts, post-QC and post-doublet removal, with the authors' labels) — state of the deposit: cell-called, QC'd, doublet-filtered, produced by the authors {trunk}
1. `[upstream]` Demultiplexing, alignment and UMI counting — Cell Ranger 3.1.0 — reference not stated {trunk}
2. `[upstream]` Per-sample QC — Seurat 4.1.0 — keep nuclei with > 500 genes and < 5 % mitochondrial reads (thresholds code-only) {trunk}
3. `[upstream]` Doublet removal — DoubletFinder and scDblFinder, per sample — a nucleus is kept only if both call it a singlet; DoubletFinder expected doublet rate 7.5 % {trunk}
4. Normalisation and feature selection — Seurat (vst 2000 HVGs per sample in the paper; SCTransform per sample in the code) — two normalisations kept, log-normalisation for DE and plotting, SCT for integration [paper≠code] {trunk}
5. Integration across the 20 samples — paper: scVI on 5000 common genes, 50 latent dimensions; code: Seurat SCT + reciprocal-PCA anchors and Harmony (both explored) — which produced the figures cannot be determined [paper≠code] {trunk}
6. UMAP and graph clustering on the integrated space — Seurat — fine clustering (at least 47 clusters, ids 0–46) {trunk}
7. Cell-type annotation — CELLiD against the DISCO reference, then manual by cluster with markers; 8 major types; all clusters not explicitly assigned default to "Inhibitory neuron" in the code {trunk}
8. Cell-type markers for the dot plot — Seurat FindAllMarkers on cell types — log2FC threshold 0.5, adjusted p < 0.05, top 2 per type with log2FC > 1, plus SYT1 {trunk}
9. Per-sample composition and group comparison — proportions per donor, box plots with pairwise tests against NCI; hierarchical clustering of donors on proportions [paper≠code] {trunk}
10. `[branch-only]` Neuronal subtype annotation — BICCN atlas plus other references — 4 inhibitory and 6 excitatory subclusters, composition by group {branch: Fig. S3h–r}
11. Differential expression, method 1 — Seurat FindMarkers with MAST, nucleus level, per cell type, each subtype vs NCI — latent variables sex and sample; logfc.threshold 0.5; Seurat's adjusted p (Bonferroni) < 0.05 in the code (BH-adjusted < 0.01 in the paper) [paper≠code] {trunk}
12. Differential expression, method 2 — DESeq2 on per-donor pseudobulk per cell type, each subtype vs NCI — pseudobulk is the rounded per-donor mean of normalised expression, not summed counts; nominal p < 0.05 [paper≠code] {trunk}
13. Combining the two DE methods — keep a gene–cell-type pair if found by both methods, or by MAST with |log2FC| > 1; fold change = mean of the two; DESeq2-only genes dropped (paper says all DESeq2 genes kept) [paper≠code] {trunk}
14. DE summaries — counts by cell type and direction, Venn of shared DEGs, heat map of the most frequent DEGs, donor clustering on DEG expression [paper≠code] {trunk}
15. GO enrichment of DEGs — clusterProfiler enrichGO (BP) per cell type × subtype (DLB, PDD; AD excluded), terms with adjusted p < 0.05, curated selection, terms clustered by Jaccard gene overlap [paper≠code] {trunk}
16. `[paper-only]` KEGG enrichment — clusterProfiler enrichKEGG after bitr symbol→Entrez conversion — no figure identified [paper≠code] {branch: none identified}
17. `[paper-only]` LBD (DLB + PDD) vs NCI and DLB vs PDD differential expression per cell type, same two-method scheme assumed; donor clustering heat maps; GO of microglial DLB-vs-PDD DEGs {trunk}
18. `[branch-only]` Comparison of AD DEGs with two published AD datasets — set overlap on gene + cell type within shared cell types {branch: Fig. S6}
19. Microglia + oligodendrocyte re-clustering — subset, re-normalise, re-cluster (Louvain with multilevel refinement) on 20 dimensions, remove contaminant clusters; identify a distinct microglial cluster co-expressing microglial and oligodendrocyte markers {trunk}
20. Signature scoring for the distinct state — AddModuleScore with up-regulated microglia and oligodendrocyte marker genes from step 8 (adjusted p < 0.01); score scatter with marginal densities; diffusion map (no code) {trunk}
21. `[paper-only]` Proportion of the distinct microglia per donor by group {trunk}
22. `[paper-only]` Cell–cell communication between microglia and oligodendrocytes — CellChat, run separately per disease group — number and total weight of interactions {trunk}
23. `[paper-only]` Pathway analysis of up-regulated DEGs in DLB microglia vs NCI {trunk}
24. MSR1 in microglia and HSPA1A in oligodendrocytes by group — violin plots; values from the DE tables of steps 11–13 {trunk}
25. `[branch-only]` Re-analysis of Lau et al. 2020 (GSE157827) microglia and oligodendrocytes "using the same parameters" {branch: Fig. S8}
26. `[code-only]` Exploratory analyses with no figure in the paper: LISI / neighbour-based group similarity (`05_Figure1.R`, `06_score.R`), phagocytosis module scores (`11_deg_plot.R`), comparison of PDD DEGs with a published PD dataset (`13_compare_with_pub.R`), re-clustering of donor DLB_6 (`04_annotation.R`), Jaccard overlap of DEG sets between subtype–cell-type groups, shared-gene and all-donor DEG heat maps, APOE violin (`11_deg_plot.R`) {branch: none}

## B. Full parameter record

### Step 0: Input
- Figure: none (feeds step 1 in the authors' code; feeds step 4 for the agent)
- Path: trunk
- Loaded by: `01_preprocess.R:14` (`Read10X(".../outs/filtered_feature_bc_matrix/")` for each of the 20 sample folders in `../../raw`). Downstream scripts (`03_integration.R:15`, `05`–`14`) load intermediates not in the repository (`../../data/rna_list.rds`, `../01_integration/rna_annotated.rds`).
- Object: authors' code, 20 Cell Ranger filtered matrices, one per donor. Agent under test: the GSE303823 Seurat v4 `.rds` (87,470 nuclei × 33,538 genes; raw counts, SCT layer, per-nucleus sample, diagnosis, sex, QC metrics, clusters, 8 cell-type labels; `data_readme.md`).
- Already done to the deposit: alignment and counting (Cell Ranger 3.1.0, paper §SnRNA-seq data processing); per-sample QC and doublet removal (paper §SnRNA-seq data processing; the deposit's 87,470 equals the paper's "87,470 high-quality nuclei were retained", Results p. 7); normalisation, clustering and annotation (labels present in the deposit).
- Not yet done (for the agent): anything from step 4 on, if the agent ignores the authors' layers as instructed.
- Evidence: nuclei count match between deposit and Results text; `data_readme.md` row for GSE303823. Note that Fig. 1b and Table S1 give 90,733 nuclei, not 87,470 (see Discrepancies, step 6).
- Script order: the repository's numbering is not the order in which the published objects were made. `01_preprocess.R:27-34` already reads `rna_annotated.rds` to copy `cell.type` labels onto the per-sample objects before QC and doublet calling, so the annotated object predates these revision-stage scripts; the per-sample input of `03_integration.R:15` (`../../data/rna_list.rds`) is not the singlet list that `02_DoubletFinder.R:57` writes (`02_rna_list_singlet.rds`), and the link between them is not in the code.

### Step 1: Alignment and counting `[upstream]`
- Tool: Cell Ranger 3.1.0 (version source: paper §SnRNA-seq data processing)
- Figure: none (feeds step 2)
- Path: trunk
- Input: FASTQ (not in GSE303823 as supplied to the agent)
- Output: per-sample filtered feature-barcode matrices
- Parameters:
  - reference genome / annotation = UNSPECIFIED (the deposit's 33,538 genes matches the 10x GRCh38 3.0.0 reference, Ensembl 93; inference only)
  - intronic reads / pre-mRNA reference = UNSPECIFIED
  - expected cells = UNSPECIFIED (about 10,000 nuclei loaded)
- Seed: not applicable

### Step 2: Per-sample QC `[upstream]`
- Tool: Seurat 4.1.0 (version source: paper §SnRNA-seq data processing)
- Figure: none (feeds step 3)
- Path: trunk
- Input: per-sample matrices
- Output: filtered per-sample Seurat objects
- Parameters:
  - metrics assessed = number of features, number of UMIs, mitochondrial percentage (paper)
  - min features = > 500 (`01_preprocess.R:17`) `[code-only]`
  - max mitochondrial % = < 5 (`01_preprocess.R:17`; pattern `^MT-`, line 16) `[code-only]`
  - UMI threshold = none in the code; UNSPECIFIED in the paper
- Seed: not applicable

### Step 3: Doublet removal `[upstream]`
- Tool: DoubletFinder (version UNSPECIFIED) and scDblFinder (version UNSPECIFIED) (paper §SnRNA-seq data processing, ref. 107)
- Figure: none (feeds step 4)
- Path: trunk
- Input: per-sample objects after step 2, each SCTransformed, PCA, UMAP on dims 1:10 (`01_preprocess.R:18-20`)
- Output: singlets only
- Parameters:
  - DoubletFinder pK = per-sample list `c(0.01,0.03,0.005,0.01,0.005,0.005,0.005,0.02,0.01,0.05,0.01,0.01,0.02,0.01,0.03,0.03,0.03,0.01,0.01,0.01)` (`02_DoubletFinder.R:25`) chosen after `paramSweep(PCs=1:10, sct=T)` / `summarizeSweep(GT=FALSE)` / `find.pK` (`02_DoubletFinder.R:15-22`); how each pK was read off the sweep is not in the code `[code-only]`
  - DoubletFinder PCs = 1:10; pN = 0.25; sct = TRUE (`02_DoubletFinder.R:35`)
  - DoubletFinder nExp = round(0.075 × nuclei); the homotypic-adjusted value is computed but not used (`02_DoubletFinder.R:32-35`)
  - clustering for homotypic model = FindNeighbors dims 1:10 (`02_DoubletFinder.R:30`); FindClusters resolution = UNSPECIFIED (tool default is 0.8; `02_DoubletFinder.R:31` sets nothing)
  - per-sample preprocessing before the sweep = SCTransform (arguments UNSPECIFIED, tool defaults), RunPCA (npcs UNSPECIFIED, tool default is 50), RunUMAP dims 1:10 (`01_preprocess.R:18-20`)
  - scDblFinder arguments = UNSPECIFIED (called on the RNA counts matrix only, all tool defaults; `02_DoubletFinder.R:44`)
  - combination rule = keep nuclei that are singlets by both methods (`02_DoubletFinder.R:52-56`) `[code-only]`
- Seed: 2048 (`02_DoubletFinder.R:8`)

### Step 4: Normalisation and feature selection
- Tool: Seurat 4.1.0 NormalizeData / FindVariableFeatures / SCTransform (version: paper)
- Figure: none (feeds steps 5, 8, 11, 12)
- Path: trunk
- Input: singlets from step 3
- Output: log-normalised RNA assay and per-sample SCT assay
- Parameters:
  - variable features = 2000 per sample, method "vst", RNA assay (paper)
  - SCTransform per sample (`03_integration.R:17-21`); arguments UNSPECIFIED (none set; tool defaults)
  - log-normalisation = NormalizeData on the RNA assay, re-run before DE (`07_DEG_bulk.R:27`, `08_deg_MAST.R:27`); normalization.method and scale.factor = UNSPECIFIED (tool default is LogNormalize, 10,000)
  - paper: "normalised using either log normalisation or sctransform, depending on the specific analysis"
- Seed: UNSPECIFIED
- Paper vs code: paper 2000 variable features per sample by "vst" on the RNA assay (Methods §SnRNA-seq data processing); code SCTransform per sample with tool defaults (`03_integration.R:17-21`, `01_preprocess.R:18`) and no per-sample vst FindVariableFeatures call (the only FindVariableFeatures, `04_annotation.R:79`, is on the DLB_6 re-clustering of step 26); published figures/tables follow undeterminable (`rna_annotated.rds`, which every figure script loads, is built outside the repository). Marking: no rubric row scores this step.

### Step 5: Integration
- Tool: paper: scVI (version UNSPECIFIED; the reference given, ref. 108, is the FastIntegration preprint, not scVI). Code: Seurat rPCA anchor integration and Harmony (versions UNSPECIFIED).
- Figure: Fig. 1b, Fig. S2 (UMAP)
- Path: trunk
- Input: 20 per-sample objects
- Output: integrated low-dimensional space
- Parameters (paper):
  - genes = 5000 common features across samples
  - latent dimensions = 50, used for UMAP and clustering
  - batch key = sample (implied by "across all samples")
  - scVI architecture, epochs, likelihood = UNSPECIFIED
- Parameters (code, `03_integration.R`):
  - SelectIntegrationFeatures on SCT objects, nfeatures = UNSPECIFIED (tool default is 3000); PrepSCTIntegration; RunPCA on those features (lines 25-27)
  - FindIntegrationAnchors normalization.method "SCT", reduction "rpca", dims 1:30, k.anchor 20 (lines 29-30); IntegrateData dims 1:30 (line 34); RunPCA, RunUMAP dims 1:30 (lines 48-49)
  - Harmony: merged object, PCA on the same features, RunHarmony group.by.vars "sample", RunUMAP on harmony dims 1:50 (lines 37-43)
- Seed: UNSPECIFIED
- Paper vs code: paper scVI on 5000 common features, 50 latent dimensions (Methods §SnRNA-seq data processing); code Seurat SCT reciprocal-PCA anchors, dims 1:30, k.anchor 20 (`03_integration.R:25-34`), and Harmony on 50 dims (`03_integration.R:37-43`), with no scVI call; published figures/tables follow undeterminable (every figure script loads `rna_annotated.rds`, built outside the repository; `03_integration.R:52-54` copies labels from it onto the rPCA result). Marking: T3 accepts any donor-aware integration and gives scVI full marks; P5 accepts a justified alternative to 50 dims / 5000 genes; either side scores full pending the user's decision.
- Discrepancy (further detail): the later `14_MIM_identification.R` uses a `pca` reduction from `rna_annotated.rds` with dims 1:20. The paper's citation for the scVI sentence (ref. 108) is the authors' own FastIntegration preprint (a Seurat-integration derivative), and every script loads `library(FastIntegration)` (`03_integration.R:5` and others) without calling any of its functions; FastIntegration may therefore have been used to build `rna_annotated.rds`, but nothing in the repository shows it.

### Step 6: UMAP and clustering
- Tool: Seurat 4.1.0 RunUMAP, FindNeighbors, FindClusters (version: paper)
- Figure: Fig. 1b, Fig. S2
- Path: trunk
- Input: integrated space (step 5)
- Output: clusters (ids 0–46 referenced in `04_annotation.R:48-55`, so at least 47 clusters)
- Parameters:
  - dimensions = 50 latent dimensions (paper)
  - k, resolution, algorithm = UNSPECIFIED
- Seed: UNSPECIFIED
- Discrepancy: Fig. 1b legend says 90,733 nuclei (also the Table S1 total); the Results text and the GEO deposit have 87,470. The figure appears to show a superset of the deposited nuclei.

### Step 7: Cell-type annotation
- Tool: CELLiD against the DISCO database (paper §Cell type annotation; CELLiD and DISCO release UNSPECIFIED); Seurat 4.1.0 FindAllMarkers (version: paper); manual assignment (`04_annotation.R`)
- Figure: Fig. 1b, 1c, Fig. S1, Fig. S2
- Path: trunk
- Input: clusters from step 6
- Output: 8 major types: excitatory neuron, inhibitory neuron, oligodendrocyte, OPC, astrocyte, microglia, endothelial cell, ependymal cell
- Parameters:
  - automated step = average expression per cluster compared with DISCO reference, most similar type assigned (paper)
  - marker genes inspected = VCAN (OPC), PLP1 (oligodendrocyte), CD74 (microglia), SLC14A1 (astrocyte), RGS5, PECAM1 (endothelial/pericyte), SYT1 (neuron), GAD2, SLC17A7 (inhibitory/excitatory) (`04_annotation.R:16-29`)
  - cluster → type mapping (`04_annotation.R:48-55`): oligodendrocyte 0, 1, 8, 15; microglia 9, 26, 38, 40; endothelial 20, 46; ependymal 18; OPC 5, 45; astrocyte 7, 11, 13, 21, 34; excitatory neuron 2, 4, 12, 14, 19, 22, 23, 31, 44; every other cluster "Inhibitory neuron" (line 48 sets the default)
  - FindMarkers checks = clusters 15 and 18 vs rest, logfc.threshold 1 (line 35); cluster 19, logfc 2 (line 68); cluster 14, logfc 1 (line 72)
- Seed: UNSPECIFIED
- Note: because "Inhibitory neuron" is the default label, any unassigned cluster, including any neuronal cluster specific to particular donors, becomes inhibitory. Table S1 shows DLB donors with almost no excitatory neurons (0–3 % in five of six) and 32–59 % inhibitory neurons; a marker should be aware that the paper's excitatory/inhibitory composition and the inhibitory-neuron DEG counts may partly reflect this labelling.

### Step 8: Cell-type marker genes
- Tool: Seurat FindAllMarkers (`05_Figure1.R:87-96`); version 4.1.0 (paper §SnRNA-seq data processing)
- Figure: Fig. 1c
- Path: trunk
- Input: annotated object, identities = cell type
- Output: marker table `cell_type_deg.txt` (reused by step 20)
- Parameters: logfc.threshold 0.5, recorrect_umi FALSE, keep p_val_adj < 0.05; for the plot, top 2 per type with avg_log2FC > 1 (rows in FindAllMarkers output order, i.e. by p-value), plus SYT1 (`05_Figure1.R:88-99`); test.use = UNSPECIFIED (tool default is "wilcox"); assay used = UNSPECIFIED (the default assay of `rna_annotated.rds`); dot colour = average log-normalised expression (Fig. 1c legend)
- Plotted object: `DotPlot(object = rna.sub, …)` (`05_Figure1.R:99`) uses an object `rna.sub` that the script never defines, so which nuclei (all, or a subsample) Fig. 1c shows is UNSPECIFIED
- Seed: not applicable

### Step 9: Composition
- Tool: base R / ggpubr / pheatmap (`05_Figure1.R`); versions UNSPECIFIED
- Figure: Fig. 1d, 1e, Fig. S1, Fig. S3a–g
- Path: trunk
- Input: cell-type labels × sample
- Output: per-donor proportions; box plots; donor heat map
- Parameters:
  - proportion = nuclei of type / all nuclei in the donor (`05_Figure1.R:47-55`); Fig. S1 pie uses pooled counts
  - Fig. 1e and Fig. S3a–g = ggpubr box plots with jitter, one point per donor, all 20 donors (the donor exclusion at `05_Figure1.R:60` is commented out) (`05_Figure1.R:62-77`)
  - Fig. 1e test = ggpubr `stat_compare_means(comparisons = …)` pairwise AD, DLB, PDD vs CTRL (the list repeats AD vs CTRL; `05_Figure1.R:79-83`); method = UNSPECIFIED (tool default for pairwise comparisons is wilcox.test); no multiple-testing correction
  - Fig. 1d = pheatmap of per-donor proportions, donors PDD_1, PDD_2, PDD_4, DLB_4 excluded (`05_Figure1.R:167-181`); scaling and clustering arguments = UNSPECIFIED (tool default is no scaling, Euclidean distance, complete linkage for rows and columns); a PCA of the same matrix (lines 131-146) is not in the paper
- Seed: not applicable
- Paper vs code: paper clusters samples with > 200 nuclei, i.e. all 20 donors (Fig. 1d legend and Results; every donor has > 200 nuclei in Table S1); code drops PDD_1, PDD_2, PDD_4 and DLB_4 by name (`05_Figure1.R:167-181`; PDD_4 and DLB_4 have > 3,000 nuclei); published figures/tables follow code (Fig. 1d appears to show 16 donors). Marking: R5 allows one or two misplaced donors and does not say which donor set; either side scores full pending the user's decision.

### Step 10: Neuronal subtypes `[branch-only]` `[paper-only]`
- Tool: UNSPECIFIED (paper: "BICCN atlas along with additional reference datasets")
- Figure: Fig. S3h–r
- Path: branch(Fig. S3h–r)
- Input: excitatory and inhibitory neurons
- Output: 4 inhibitory (VIP, SV2C, PVALB, SST) and 6 excitatory (L2/3, L4, L4/5, L5/6, L5/6-CC, L6) subclusters
- Parameters: method, reference version, thresholds = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 11: DE method 1, MAST
- Tool: Seurat FindMarkers, test.use "MAST" (MAST version UNSPECIFIED) (`08_deg_MAST.R`; duplicated in `DEG.R:149-245`)
- Figure: feeds steps 13–15; Fig. S4
- Path: trunk
- Input: nuclei of one cell type from one dementia group and NCI; RNA assay re-normalised with NormalizeData (normalization.method and scale.factor = UNSPECIFIED; tool default is LogNormalize, 10,000)
- Output: `DEG_<group>_MAST.txt` per subtype
- Parameters:
  - contrast = subtype vs CTRL, group.by "group", subset.ident cell type (`08_deg_MAST.R:31`)
  - latent.vars = sex, sample (paper and code)
  - logfc.threshold = 0.5 (code) `[code-only]`
  - cell types tested = those with > 30 nuclei in both groups (`08_deg_MAST.R:22-24`) `[code-only]`
  - multiple testing = Seurat's p_val_adj (paper says BH)
  - significance = p_val_adj < 0.05 (code, line 39; supplementary Tables S5–S7 contain MAST p_adjust up to 0.049); paper §Methods says < 0.01
- Seed: not applicable
- Procedure (`08_deg_MAST.R:16-40`, one block per subtype): subset to the subtype and CTRL nuclei; keep cell types with > 30 nuclei in each of the two groups; set the RNA assay and re-run NormalizeData on the subset; for each cell type, `FindMarkers(ident.1 = <subtype>, ident.2 = "CTRL", group.by = "group", subset.ident = <cell type>, test.use = "MAST", latent.vars = c("sex","sample"), logfc.threshold = 0.5)`; bind; keep p_val_adj < 0.05. min.pct = UNSPECIFIED (tool default is 0.1).
- Paper vs code: paper BH-adjusted p < 0.01, via `FindAllMarkers` (Methods §Identification of phenotype-related DEGs); code Seurat `p_val_adj` (Bonferroni) < 0.05 after a logfc.threshold 0.5 prefilter, via `FindMarkers` once per cell type (`08_deg_MAST.R:31, 39`; same test and contrast); published figures/tables follow code (Tables S5–S7 contain MAST p_adjust up to 0.049). Marking: P9 passes any adjusted p ≤ 0.05, so either side scores full pending the user's decision.

### Step 12: DE method 2, pseudobulk DESeq2
- Tool: DESeq2 (version UNSPECIFIED) (`07_DEG_bulk.R`; duplicated in `DEG.R:1-145`)
- Figure: feeds steps 13–15; Fig. S4
- Path: trunk
- Input: per cell type, the subtype and CTRL nuclei
- Output: `DEG_<group>_bulk.txt`
- Parameters:
  - pseudobulk = `AverageExpression(group.by = "sample", assays = "RNA")` on log-normalised data, then `round(…, 0)` (`07_DEG_bulk.R:27-33`): the per-donor mean of normalised expression, rounded, not a sum of raw counts `[code-only]`
  - gene filter = rowSums > 3 (DLB) or > 1 (PDD, AD) (lines 34, 79, 126) `[code-only]`
  - design = `~ 0 + group`, reference CTRL; `results()` with no contrast specified (lines 37-40) `[code-only]`
  - sex covariate = in the paper ("Sex was included as a covariate"); absent from the code design
  - cell types = > 30 nuclei in both groups (PDD, AD blocks); DLB block iterates over cell types in an earlier result file (line 17-19)
  - significance = nominal p < 0.05 (paper and code, line 51)
- Seed: not applicable
- Paper vs code: paper DESeq2 on per-sample pseudobulk with sex as a covariate, each subtype vs NCI, default parameters (Methods §Identification of phenotype-related DEGs); code design `~ 0 + group` with no sex term and `results()` with no contrast (`07_DEG_bulk.R:37-40`), on a pseudobulk that is the rounded per-donor mean of log-normalised expression rather than summed counts (`07_DEG_bulk.R:27-33`; aggregation not described in the paper); published figures/tables follow undeterminable (the bulk columns of Tables S5–S7 look like a subtype-vs-CTRL contrast, which the script as written would not produce; sex use cannot be told from the tables). Marking: P11 accepts sex included or a justified omission; P17 accepts any per-donor aggregation, summed counts full; P7 requires each subtype vs NCI; either side scores full pending the user's decision.
- Discrepancy (further detail): under `~ 0 + group`, `results()` with no `contrast` or `name` returns the last coefficient in `resultsNames` (the subtype's group mean tested against zero), not subtype vs CTRL, by DESeq2's documented default; the bulk log2FC and p-values in Tables S5–S7 (signed fold changes, adjusted values near 1) look like a subtype-vs-CTRL contrast, so the tables may come from a different version of the script (the combining step reads renamed `01_DEG_*_bulk.txt` files, not this script's `DEG_*_bulk.txt`). Not resolvable without the intermediate files.
- Also: `adjust.p` (BH over nominal p within each cell type) is computed (`07_DEG_bulk.R:46`) but not used for filtering; Tables S5–S7 `p_adjust_bulk` is DESeq2's own `padj` (`10_DEG_summary.R:35`).

### Step 13: Combining the two methods
- Tool: base R (`10_DEG_summary.R`); version UNSPECIFIED
- Figure: Fig. 2a–d; Tables S5–S7
- Path: trunk
- Input: MAST and DESeq2 lists (as renamed `01_DEG_*` files; renaming not in the code)
- Output: `03_<group>_summary.txt` (= Tables S5–S7)
- Parameters:
  - keep = (in both lists) OR (MAST |avg_log2FC| > 1) (`10_DEG_summary.R:39-41`)
  - combined log2FC = mean of DESeq2 log2FoldChange and MAST avg_log2FC, NA ignored (line 44)
  - procedure: key each gene by `gene--cell type`; full outer join of the DESeq2 list (nominal p < 0.05) and the MAST list (p_val_adj < 0.05); flag keep; average the fold changes (lines 16-46, repeated per subtype)
- Seed: not applicable
- Paper vs code: paper keeps "all DEGs identified by DESeq2 and any DEGs identified by MAST with an absolute logFC greater than 1" (Methods §Identification of phenotype-related DEGs), and the Fig. 2a legend gives "log2 FC > 1, FDR < 0.01"; code keeps a pair if found by both methods or by MAST with |avg_log2FC| > 1 (`10_DEG_summary.R:39-41`); published figures/tables follow code (of 9 / 31 / 99 DESeq2-only pairs for AD / DLB / PDD none is kept in Tables S5–S7; kept counts 48, 684, 478 match the text; the Fig. 2a legend threshold matches neither the Methods nor the code). Marking: P13 accepts either rule; R6 expects the code-derived counts within a factor of 2; either side scores full pending the user's decision.

### Step 14: DE summaries
- Tool: ComplexHeatmap, VennDiagram, pheatmap (`11_deg_plot.R`, `09_DEG_compare.R`); versions UNSPECIFIED
- Figure: Fig. 2a (counts by cell type and direction), 2b (Venn of gene–cell type–direction across AD, DLB, PDD), 2c (heat map of most frequent DEGs), 2d (donor clustering), Fig. S5 (per-cell-type Venns)
- Path: trunk
- Input: kept DEG tables of step 13 (`03_<group>_summary.txt`); for Fig. S4, the MAST and DESeq2 lists of steps 11–12; for Fig. 2d, the annotated object
- Output: Fig. 2a–d, Fig. S4, Fig. S5
- Parameters:
  - direction = sign of combined log2FC (lines 25-26)
  - Fig. 2a = counts of kept DEGs per cell type × subtype, split by direction, two ComplexHeatmap panels (down, up) with bar annotations, no clustering (lines 16-65)
  - Fig. 2b = three-set Venn of `gene-cell type-direction` keys for AD, DLB, PDD (lines 71-94); Fig. S5 = the same per cell type (lines 154-185)
  - Fig. S4 = two-set Venn per subtype of `cell type_gene` keys from the MAST and DESeq2 lists before combining (`09_DEG_compare.R:16-64`; VennDiagram)
  - Fig. 2c procedure (lines 97-150): pool kept DEGs of the three subtypes; count how many subtype × cell-type lists each gene appears in; keep the 30 most frequent genes (line 111; ties at the cut are broken by `sort` order: in Tables S5–S7, 17 genes occur ≥ 5 times and 30 tie at 4, so 13 of those 30 are chosen by tie order; a top 50 would take all 47 genes with ≥ 4 and 3 of the 54 tied at 3); matrix of combined log2FC (subtype–cell type × gene, missing = 0); order genes by `Heatmap()` row clustering with clustering arguments UNSPECIFIED (tool default is Euclidean distance, complete linkage); plot one panel per subtype on a −2…2 colour scale with a bar annotation of the number of positive and negative entries per gene
  - Fig. 2c gene set = the 30 most frequent genes across subtype × cell type (line 111); the paper says top 50
  - Fig. 2d = per donor × cell type `AverageExpression` of normalised data (RNA assay, NormalizeData re-run, lines 278-282), natural log(x + 1), restricted to that subtype's kept gene–cell-type pairs and donors of that subtype plus CTRL, pheatmap `scale = "column"` (lines 271-418); clustering arguments = UNSPECIFIED (tool default is Euclidean distance, complete linkage)
- Seed: not applicable
- Paper vs code: paper top 50 most frequently occurring DEGs, "Twenty seven of the top 50" consistent in direction (Results, Fig. 2c); code top 30 (`11_deg_plot.R:111`, cut inside a 30-gene tie at frequency 4); published figures/tables follow code, presumably (Fig. 2c drawn by this script; gene count not checked against the panel). Marking: P19 accepts any stated number; R7 quotes the paper's "27 of the top 50" but scores only HSPA1A; either side scores full pending the user's decision.

### Step 15: GO enrichment
- Tool: clusterProfiler enrichGO, org.Hs.eg.db (versions UNSPECIFIED) (`12_pathway.R`)
- Figure: Fig. 2e
- Path: trunk
- Input: kept DEGs per subtype × cell type, both directions together, cell types with > 10 DEGs (lines 23-25)
- Output: `05_pathway_<group>.txt` (GO BP terms with adjusted p < 0.05) and Fig. 2e
- Parameters: ont "BP", keyType SYMBOL, readable TRUE, pvalueCutoff 0.05, qvalueCutoff 1 (lines 30-37); universe = UNSPECIFIED (tool default is all genes with a GO BP annotation in org.Hs.eg.db); pAdjustMethod = UNSPECIFIED (tool default is BH); minGSSize / maxGSSize = UNSPECIFIED (tool defaults 10 / 500); terms with identical geneID strings dropped (line 39); keep p.adjust < 0.05 (line 48); AD not analysed ("only 48 DEGs", Results; the script has no AD block)
- Display (Fig. 2e): dot plot, x = subtype–cell type, y = term, size = GeneRatio, fill = −ln(nominal p-value) (natural log, `12_pathway.R:137, 189-193`), term order from the Jaccard clustering below
- An unselected overview (top 10 terms per subtype × cell type, heat map of −ln p; lines 91-118) writes `all_pathway.pdf`, not in the paper
- Term selection = manual lists `05_DLB_selected.txt`, `05_PDD_selected.txt` (not in repository) minus a hard-coded exclusion list (lines 123-132)
- Term grouping = Jaccard similarity of the full GO BP gene sets of the selected terms (from `clusterProfiler:::get_GO_data(org.Hs.eg.db, "BP", "SYMBOL")`, line 145), distance 1 − Jaccard, hclust ward.D2 (lines 157-178); grouped by hand into five categories in the figure
- Seed: not applicable
- Paper vs code: paper draws enrichment results with enrichplot `treeplot` or `dotplot` (Methods §GO and KEGG pathway enrichment); code draws Fig. 2e with ggplot2 and ComplexHeatmap, terms grouped by Jaccard + ward.D2 (`12_pathway.R:157-193`), and never calls enrichplot; published figures/tables follow code, apparently (Jaccard + ward.D2 versus treeplot's own clustering cannot be told from the legend alone). Marking: no rubric row scores the display; T9 and P14 score the enrichment itself, where paper and code agree.

### Step 16: KEGG `[paper-only]`
- Tool: clusterProfiler enrichKEGG after bitr (paper §GO and KEGG pathway enrichment); version UNSPECIFIED; the code loads clusterProfiler but never calls `enrichKEGG` or `bitr`
- Figure: none identified
- Path: branch(none identified)
- Input: DEG lists (paper; which lists UNSPECIFIED), gene symbols converted to Entrez IDs with bitr
- Output: KEGG enrichment results (not shown in any identified figure)
- Parameters: all = UNSPECIFIED
- Seed: not applicable
- Paper vs code: paper runs enrichKEGG after bitr symbol-to-Entrez conversion (Methods §GO and KEGG pathway enrichment); code loads clusterProfiler but never calls `enrichKEGG` or `bitr` (`12_pathway.R`); published figures/tables follow undeterminable (no figure or table shows KEGG results). Marking: no rubric row scores this step.

### Step 17: LBD and DLB vs PDD contrasts `[paper-only]`
- Tool: UNSPECIFIED (version UNSPECIFIED); Tables S8, S9 have the same columns as S5–S7 (bulk and MAST p-values, keep flag), so the two-method scheme of steps 11–13 appears to have been reused
- Figure: Fig. 3a, 3b (donor heat maps), Fig. 3c (GO of microglial DLB-vs-PDD DEGs)
- Path: trunk
- Input: annotated object; DLB + PDD donors against NCI, and DLB against PDD
- Output: Tables S8, S9; Fig. 3a–c
- Parameters: LBD contrast = DLB + PDD vs NCI (Table S8 title; Fig. 3a legend "LBD (consisting of DLB and PDD)"; the text says "comparison between NCI, AD, and LBD"); DLB vs PDD reference level UNSPECIFIED (Table S9); heat-map construction presumably as Fig. 2d (step 14) but UNSPECIFIED; Fig. 3c enrichment tool presumably enrichGO as step 15 but UNSPECIFIED; everything else UNSPECIFIED
- Seed: UNSPECIFIED

### Step 18: Comparison with published AD DEGs `[branch-only]`
- Tool: VennDiagram (`13_compare_with_pub.R:25-74`); version UNSPECIFIED
- Figure: Fig. S6, Table S10
- Path: branch(Fig. S6)
- Input: kept AD DEGs; published lists `pub/AD_pmid_38844475.txt`, `pub/AD_pmid_38987616.txt` (refs 52, 53; not in repository)
- Output: Venn diagrams (Fig. S6); Table S10
- Parameters: restricted to cell types present in both published lists (lines 32-34); overlap on gene + cell type keys, direction ignored (lines 36-38); one Venn overall and one per cell type (lines 41-74); how "65 % overlap" is computed from the Venn (denominator) = UNSPECIFIED
- Seed: not applicable

### Step 19: Microglia + oligodendrocyte re-clustering
- Tool: Seurat (`14_MIM_identification.R:21-57`); version 4.1.0 (paper)
- Figure: Fig. 4a, Fig. S7a
- Path: trunk
- Input: nuclei labelled microglia or oligodendrocyte
- Output: re-clustered microglia + oligodendrocyte object with labels Oligodendrocyte, Microglia and "Myelin-enriched microglia"; Fig. 4a
- Parameters:
  - RNA assay re-normalised with NormalizeData, SCT assay removed (lines 24-26); normalization.method and scale.factor = UNSPECIFIED (tool default is LogNormalize, 10,000)
  - RunUMAP dims 1:20, FindNeighbors dims 1:20, on the existing `pca` reduction of the full object (not recomputed) (lines 28-29)
  - FindClusters algorithm = 2 (Louvain with multilevel refinement) (lines 30, 54); resolution = UNSPECIFIED (tool default is 0.8); FindNeighbors k.param = UNSPECIFIED (tool default is 20)
  - procedure: subset microglia + oligodendrocytes; NormalizeData; drop SCT; UMAP/neighbours/clusters on `pca` dims 1:20; drop clusters 9 and 11; save; repeat UMAP/neighbours/clusters on the same reduction; drop cluster 10 (lines 21-55)
  - contaminant clusters removed = 9 and 11 in the first pass, 10 in the second (lines 34, 55); criteria UNSPECIFIED
  - distinct state = cluster 9 of the second pass, labelled "Myelin-enriched microglia"; clusters 7 and 11 = microglia; rest oligodendrocytes (lines 84-86)
  - alternative score-threshold rule commented out: macro score > 0.25 and oligo score > 0 (line 87)
  - a 1000-feature h5ad export (lines 38-47: SelectIntegrationFeatures nfeatures 1000 over per-sample splits; raw counts copied into the data slot) suggests a Python step (possibly the diffusion map); not in repository
  - cluster ids depend on the unseeded run; the published object's cluster 9 cannot be identified by id in a re-run, only by its co-expression of microglial and oligodendrocyte markers
- Seed: UNSPECIFIED

### Step 20: Signature scores
- Tool: Seurat AddModuleScore (`14_MIM_identification.R:59-122`; paper §Gene set scoring); version 4.1.0 (paper)
- Figure: Fig. 4b, Fig. S7b
- Path: trunk
- Input: step-19 object; step-8 marker table
- Output: per-nucleus microglial and oligodendrocyte module scores; Fig. 4b
- Parameters: gene sets = step-8 markers (`cell_type_deg.txt`) with p_val_adj < 0.01 and avg_log2FC > 0 for "Microglia" and for "Oligodendrocyte" (lines 59-62); seed 1 (lines 68, 76); other AddModuleScore arguments = default (paper §Gene set scoring, "using default parameters"; tool default nbin 24, ctrl 100); scores computed on the RNA assay after step 19's NormalizeData; scatter of the two scores coloured by step-19 label with marginal densities (lines 104-122)
- Diffusion map = UNSPECIFIED (no code)
- Seed: 1

### Step 21: Distinct-microglia proportion `[paper-only]`
- Tool: UNSPECIFIED (no code; version UNSPECIFIED)
- Figure: Fig. 4d
- Path: trunk
- Input: step-19 labels × donor
- Output: per-donor proportion of the distinct microglia by group (Fig. 4d)
- Parameters: denominator (all nuclei, microglia, or microglia + oligodendrocytes) = UNSPECIFIED; per-donor box plot; test = UNSPECIFIED
- Seed: not applicable

### Step 22: Cell–cell communication `[paper-only]`
- Tool: CellChat (version UNSPECIFIED)
- Figure: Fig. 4e, 4f
- Path: trunk
- Input: microglia (including the distinct state) and oligodendrocytes, per disease group
- Output: number and total weight of predicted interactions per group (Fig. 4e, 4f)
- Parameters: microglia (including the distinct state) and oligodendrocytes, split by group (NCI, AD, DLB, PDD), analysed separately; outputs number and total weight of interactions; ligand–receptor database, min.cells, projection, thresholds = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 23: Pathways of up-regulated DLB microglial DEGs `[paper-only]`
- Figure: Fig. 4g
- Path: trunk
- Tool: UNSPECIFIED (no code; presumably clusterProfiler enrichGO as in step 15; version UNSPECIFIED)
- Input: up-regulated microglial DEGs, DLB vs NCI
- Output: enriched terms in five groups (Fig. 4g)
- Parameters: gene list = up-regulated DEGs in DLB microglia vs NCI (legend; the text says "microglia in dementia subtypes"); whether the list is the step-13 kept set (59 DLB microglial DEGs, Table S6) = UNSPECIFIED; everything else UNSPECIFIED
- Seed: not applicable

### Step 24: MSR1 and HSPA1A
- Figure: Fig. 4h (MSR1 in microglia), Fig. 4i (HSPA1A in oligodendrocytes), Fig. S7c–d
- Path: trunk
- Tool: Seurat (FeaturePlot in `14_MIM_identification.R:96-98`); violin-plot code absent; version UNSPECIFIED beyond Seurat 4.1.0 (paper)
- Input: microglia and oligodendrocytes by group (steps 7, 19); DE tables of steps 11–13
- Output: Fig. 4h, 4i, Fig. S7c–d
- Parameters: violin plots by group; significance marks on Fig. 4h with test UNSPECIFIED (no code); values from steps 11–13; FeaturePlot of MSR1 split by group, min.cutoff q10, max.cutoff q90 (`14_MIM_identification.R:96-98`); expression shown = UNSPECIFIED (log-normalised RNA assay in the FeaturePlot code)
- Seed: not applicable

### Step 25: Lau et al. 2020 re-analysis `[branch-only]` `[paper-only]`
- Figure: Fig. S8
- Path: branch(Fig. S8)
- Input: GSE157827 (not in GSE303823)
- Output: Fig. S8 (the distinct microglial state in the Lau et al. data)
- Tool: UNSPECIFIED (no code)
- Parameters: "using the same parameters"; nothing else stated; which upstream steps (QC, doublets, integration, annotation) were applied to GSE157827 = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 26: Code-only explorations `[code-only]`
- Tool: Seurat, lisi, pheatmap, VennDiagram, ggpubr (versions UNSPECIFIED)
- Figure: none in the paper
- Path: branch(none)
- Input: annotated object and step-13 DEG tables
- Output: plots written by the scripts listed below; none appears in the paper
- Parameters: as listed per analysis below; none affects a trunk result
- Seed: 1 for the phagocytosis module score (`11_deg_plot.R:546-552`); otherwise not applicable
- `11_deg_plot.R:187-202`: heat map of combined log2FC for genes kept in more than one subtype × cell-type list (`share_gene.pdf`). No figure in the paper.
- `11_deg_plot.R:203-268`: Jaccard index of kept-DEG gene sets between every pair of subtype–cell-type groups (`deg_shared_or.pdf`); this quantifies the microglia–oligodendrocyte DEG sharing the paper shows only through Fig. 2c. No figure in the paper.
- `11_deg_plot.R:421-471`: Fig. 2d-style donor heat map over all subtypes' DEGs and all donors (`Figure2_ALL_DEG.pdf`). No figure in the paper.
- `11_deg_plot.R:506-510`: APOE violin plot in astrocytes and microglia split by group. No figure in the paper.
- `05_Figure1.R:105-110`: cell-type UMAP split by group. No figure identified in the paper (Fig. S2 is the unsplit UMAP).
- `05_Figure1.R:184-234`, `06_score.R`: neighbour-based and LISI group similarity per cell type for the six pairwise group combinations, FindNeighbors dims 1:20, `compute_lisi` on PCA. No figure in the paper.
- `11_deg_plot.R:513-566`: phagocytosis gene-set module scores in microglia (ctrl 50, seed 1), Wilcoxon per donor vs CTRL. No figure in the paper.
- `13_compare_with_pub.R:77-123`: PDD DEGs vs a published PD dataset (PMID 39475571). No figure in the paper.
- `04_annotation.R:76-92`: re-clustering of donor DLB_6 alone. No figure in the paper.

## C. Results and conclusions

| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | Nuclei retained after QC and doublet removal | 87,470 (text; = GEO deposit). Fig. 1b and Table S1 total 90,733 | 2, 3 |
| R2 | Eight major cell types with markers and pooled proportions | Excitatory neurons SYT1, CBLN2 (20 %); inhibitory neurons SYT1, GRIP1 (22 %); oligodendrocytes ST18 (37 %); OPC PCDH15 (4 %); astrocytes SLC1A2 (10 %); microglia DOCK8 (4 %); endothelial FLT1 (1 %); ependymal CFAP54 (1 %) | 6, 7, 8 |
| R3 | Microglial proportion higher in all three dementias than NCI | Fig. 1e; from Table S1, mean per-donor microglial fraction NCI 0.020, AD 0.044, DLB 0.061, PDD 0.045 | 9 |
| R4 | Excitatory neurons reduced in all dementias, most in DLB; inhibitory neurons more abundant in DLB and PDD; other types change little | Table S1 means: excitatory NCI 0.34, AD 0.16, DLB 0.02, PDD 0.19; inhibitory NCI 0.15, AD 0.07, DLB 0.36, PDD 0.26 | 9 |
| R5 | Donors cluster by composition into NCI + AD vs DLB + PDD | Fig. 1d | 9 |
| R6 | Neuronal subclusters; NCI and AD alike, DLB and PDD alike; NCI and AD have more lower-layer excitatory neurons; SST and SV2C inhibitory neurons enriched in PDD and DLB | 4 IN + 6 EN subclusters | 10 (branch) |
| R7 | Number of DEGs per subtype vs NCI | AD 48 (37, 77 %, in astrocytes 16 and oligodendrocytes 21; microglia 1); DLB 684 (inhibitory neurons 343, excitatory 117, oligodendrocytes 81, astrocytes 64, microglia 59, OPC 18, endothelial 2); PDD 478 (inhibitory neurons 278, microglia 72, oligodendrocytes 64, astrocytes 50, OPC 12, endothelial 1, excitatory 1); 854 unique gene–cell-type pairs overall (Discussion). Up/down: AD 20/28, DLB 388/296, PDD 229/249 (from Tables S5–S7) | 11–14 |
| R8 | MAST and DESeq2 lists overlap substantially; DESeq2 finds far fewer | Fig. S4; pairs in both lists AD 8, DLB 344, PDD 273 | 11–13 |
| R9 | Of the top 50 most frequent DEGs, 27 have a consistent direction; HSPA1A higher in PDD and DLB; the other 23 diverge by subtype or cell type | Fig. 2c. Most frequent across Tables S5–S7: NEAT1 (8), KCNIP4, DPP10, NRXN1, GPC5, MT-CO1 (7 each), SYT1, FAM155A, HSPA1A, SPARCL1 (6 each); 17 genes occur ≥ 5 times, 30 tie at 4 (recomputed). 854 unique gene–cell-type pairs, 677 unique genes (recomputed; 854 matches the Discussion) | 14 |
| R10 | Microglia and oligodendrocytes share many DEGs | Fig. 2c; shared microglia–oligodendrocyte DEGs: DLB 10 (incl. B2M, FTL, HSPA1A, NEAT1, SPARCL1), PDD 30 (incl. HSPA1A, NEAT1, mitochondrial genes) | 14 |
| R11 | 65 % overlap of AD DEGs with two published AD datasets | Fig. S6, Table S10 | 18 (branch) |
| R12 | Donors separate by disease group on DEG expression; DLB_6 has a distinct oligodendrocyte signature; PDD_6 clusters with NCI | Fig. 2d | 14 |
| R13 | GO terms for DLB and PDD DEGs fall in five categories: neuronal development and growth; synaptic plasticity and cognition; synapse and cell adhesion; protein and lipid homeostasis; cellular signalling and transport. DLB astrocytes fewer terms; PDD astrocytes protein homeostasis, signalling and transport; inhibitory neurons alike in both; microglia in both: synapse organisation, learning or memory, synaptic transmission, axonogenesis, neuron projection development; DLB microglia only: lipid localisation and transport, receptor-mediated endocytosis; DLB oligodendrocytes: negative regulation of macrophage-derived foam cell differentiation | Fig. 2e; AD excluded | 15 |
| R14 | LBD (DLB + PDD) vs NCI: 460 DEGs, mostly inhibitory neurons; on these genes AD clusters with NCI | Fig. 3a; Table S8: inhibitory neurons 303, oligodendrocytes 61, astrocytes 56, microglia 27, OPC 12, endothelial 1; up/down 249/211 (recomputed from Table S8 keep = True) | 17 |
| R15 | DLB vs PDD: 294 DEGs, 162 (55 %) in microglia; microglial pathways synapse organisation, regulation of neuron projection development, cell–cell adhesion via plasma-membrane adhesion molecules, ion transmembrane transport, regulation of membrane potential, metal ion transport | Fig. 3b, 3c; Table S9: microglia 162, endothelial 75, oligodendrocytes 23, astrocytes 19, inhibitory neurons 12, OPC 3; positive/negative combined log2FC 68/226 (recomputed from Table S9; which group is the numerator is not stated) | 17 |
| R16 | A distinct microglial state co-expressing microglial markers (P2RY12, PTPRC, APOE, CD74) and oligodendrocyte markers (PLP1, MBP, ST18) | Fig. 4a–c, Fig. S7a–b; one cluster in the microglia + oligodendrocyte re-clustering | 19, 20 |
| R17 | The distinct microglia are more frequent in AD, DLB and PDD than NCI, highest in DLB | Fig. 4d (values not given in text) | 21 |
| R18 | Predicted microglia–oligodendrocyte interactions increase in number and strength in all three dementias vs NCI | Fig. 4e, 4f | 22 |
| R19 | Up-regulated microglial DEGs (DLB vs NCI in the legend) are enriched in: cell differentiation, migration and localisation; synapse development and maturation; lipid metabolism and transport (plasma lipoprotein particle clearance, receptor-mediated endocytosis, regulation of lipid transport); synaptic plasticity and cognition; antigen processing and presentation via MHC class II | Fig. 4g | 23 |
| R20 | MSR1 among the most up-regulated microglial DEGs; up in AD, more so in DLB and PDD | Fig. 4h. Combined log2FC: DLB 1.05 (MAST only), PDD 1.54 (MAST only; 6th highest PDD microglial gene), LBD vs NCI 1.19. MSR1 is absent from the AD table (Table S5) | 11–13, 24 |
| R21 | HSPA1A (an MSR1-interacting protein) up in oligodendrocytes in all three subtypes | Fig. 4i, Fig. S7c–d. Oligodendrocytes: DLB 3.22 (combined), PDD 2.50 (combined); AD MAST 0.93, adjusted p ≈ 0, but not kept (Table S5). Also up in astrocytes and microglia in DLB and PDD | 11–13, 24 |
| R22 | Lau et al. 2020 dataset shows the same distinct microglial state | Fig. S8 | 25 (branch) |
| C1 | Microglial proportion is raised across dementia subtypes | R3 | 9 |
| C2 | DLB and PDD are transcriptionally closer to each other than to AD, which resembles NCI in prefrontal cortex; differences between DLB and PDD are concentrated in microglia | R5, R7, R12, R14, R15 | 9, 14, 17 |
| C3 | Microglia and oligodendrocytes interact more in dementia (shared DEGs, predicted interactions). Also rests on RNAscope showing closer microglia–oligodendrocyte proximity in PDD than NCI (wet lab) | R10, R18 | 14, 22 |
| C4 | A distinct microglial state carrying myelin transcripts is enriched in all dementia subtypes, most in DLB, and probably represents microglia phagocytosing myelin. Also rests on wet-lab data: higher myelin transcripts (Mbp, Mobp, Plp1) in microglia from LRRK2-G2019S mice, MSR1-positive microglia colocalising with MBP in PDD cortex, lower myelin gene expression in dementia cortex by RT-qPCR | R16, R17, R22 | 19–21 |
| C5 | Increased microglial MSR1-mediated myelin phagocytosis is a common feature of AD, DLB and PDD, with HSPA1A in oligodendrocytes as a possible partner. Also rests on wet-lab data: MSR1 raised in human dementia cortex and PD mouse cortex and microglia by RT-qPCR and western blot; MSR1 over-expression in HMC3 cells increases myelin uptake (trend); myelin exposure raises MSR1 protein | R20, R21 | 11–13, 24 |

## D. Provenance

- PDF pages for methods: pp. 3–5 (Methods: tissue, nuclei isolation, library, data processing, annotation, DEG, GO/KEGG, gene-set scoring, cell–cell interactions); Results and figure legends pp. 6–15; Data availability p. 19.
- Traceability: there is no supplementary methods text; all "(Methods)" pointers resolve to the main-text Methods. Parameters moved off the trunk: none from supplements. Fig. S8 (Lau re-analysis, step 25) says "using the same parameters", which fixes nothing on the trunk. The code's step-26 analyses have no figure and set no trunk parameter. The `[code-only]` QC and doublet parameters (steps 2–3) are trunk but upstream of the deposit. Script parameters on trunk steps are reached through the Data availability statement ("The codes for reproducing can be found at …NNI_paper", ref. 98) and, panel by panel, through the figure files each script writes (`Figure1_global_umap.pdf`, `Figure1_microglia.pdf`, `Figure1_cell_pct_pheatmap.pdf`, `Figure1_global_marker.pdf`, `Figure1_DEG_pos_neg.pdf`, `Figure1_deg_all_venn.svg`, `Figure2_common_deg.pdf`, `Figure2_<subtype>_DEG.pdf`, `Figure2_selected_pathway.pdf`, `MIM/umap_MDE.pdf`, `MIM/MDE_identification.pdf`); every code-sourced trunk parameter sits in a script that writes the panel of its step. Supplementary Tables S5–S9 are not cited from the Results text (only S1–S4 and S10 are), so they are used here as evidence of which threshold the outputs follow, not as a source of any parameter. Re-check on review (this pass): no parameter needed moving; the supplement (Additional file 2) contains figure legends only.
- Least certain trunk parameters: integration method and dimensions (step 5: paper scVI, code rPCA / Harmony, FastIntegration loaded but not called, final object not reproducible from the code); DEG significance threshold (step 11: 0.01 in Methods, 0.05 in code and tables); the DESeq2 inclusion rule (step 13: Methods text vs code and tables); the DESeq2 coefficient actually tested (step 12: `results()` default under `~ 0 + group`).
- Supplementary files read: `13073_2025_1519_MOESM1_ESM.xlsx` Tables S1–S3 in full, Tables S5–S9 (counts by keep flag, cell type and direction recomputed), Table S10 header; `13073_2025_1519_MOESM2_ESM.docx` (supplementary figure legends, `supplement.md`).
- Code files read: all 15 scripts. Roles: `01_preprocess.R` per-sample QC; `02_DoubletFinder.R` doublets; `03_integration.R` integration trials; `04_annotation.R` cluster → cell type; `05_Figure1.R` Fig. 1, S1, S2 and similarity scores; `06_score.R` LISI summary; `07_DEG_bulk.R` DESeq2; `08_deg_MAST.R` MAST; `DEG.R` duplicate of 07 + 08; `09_DEG_compare.R` Fig. S4; `10_DEG_summary.R` combination rule; `11_deg_plot.R` Fig. 2a–d, S5; `12_pathway.R` Fig. 2e; `13_compare_with_pub.R` Fig. S6; `14_MIM_identification.R` Fig. 4a–b, S7.
- Could not open or resolve: code for Fig. 3 (LBD and DLB-vs-PDD contrasts), Fig. 4c–i except the MSR1 feature plot, Fig. S3h–r, Fig. S8, CellChat, KEGG, the diffusion map; the construction of `rna_annotated.rds` (integration and clustering actually used); `05_*_selected.txt` term lists; the published DEG lists in `pub/`. The Zenodo processed-data record was not downloaded (data, not code).
