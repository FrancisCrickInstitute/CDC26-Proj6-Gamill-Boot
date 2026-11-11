# Ground truth: APOE risk genotype and single-nucleus transcription in the human entorhinal cortex

Source: Huuki-Myers LA, Divecha HR, Bach SV, et al., Maynard KR, Collado-Torres L. "APOE E4 Alzheimer's Risk Converges on an Oligodendrocyte Subtype in the Human Entorhinal Cortex". bioRxiv 2025, doi:10.1101/2025.11.20.689483. Code: https://github.com/LieberInstitute/LFF_spatial_ERC at 8d898bc775eb174b816abed214c40445ef9fa466 (default branch `devel` HEAD on 2026-11-11; not pinned by the paper; HEAD postdates the preprint).

Scope: the trunk is the snRNA-seq analysis (GSE308007). The Visium analyses (GSE307990), multi-omic factor analysis across Visium and snRNA-seq, spot deconvolution and spatial ligand–receptor scoring need data not in GSE308007; they are recorded as branches at the end (steps 26–31) with the parameters the paper states.

## A. Workflow (decision level)
0. Input — per-donor 10x unfiltered `raw_feature_bc_matrix` (31 libraries) from GSE308007 — state: raw (all barcodes; not cell-called), produced by Cell Ranger 7.2.0 `count` run by the authors [paper≠code] [upstream] {trunk}
0a. Donor covariates — APOE genotype/carrier, sex, age, reported ancestry, experiment and sequencing round from the authors' donor tables; genetic African ancestry proportion `Anc_Afr` = FLARE global YRI proportion from genotype arrays (Plink QC, TOPMed imputation, Beagle phasing, FLARE with YRI/CHB/CEU references) — not in the GEO deposit [upstream] {trunk}
1. Call non-empty droplets per sample — DropletUtils `emptyDrops` — lower bound = `barcodeRanks` knee + 100, or manual 200 for 6 samples; niters 30,000; FDR ≤ 0.001 (code-only) {trunk}
2. Merge samples; per-nucleus QC metrics with mitochondrial subset; doublet scoring — scuttle `addPerCellQC`, scDblFinder (samples = donor) — doublets scored and kept, not removed at this stage (code; paper says removed) [paper≠code] {trunk}
3. Per-sample outlier removal — scuttle `isOutlier`, 3 MAD, batch = sample, on high mito %, low log sum, low log detected — 140,119 nuclei kept {trunk}
4. Normalise — scran `quickCluster` + `computeSumFactors`, scuttle `logNormCounts` {trunk}
5. Feature selection and reduction — scry deviance (binomial, batch = seq_round [code-only]), top 2,000 genes, binomial deviance null residuals, PCA 100 components {trunk}
6. Batch correction — harmony `RunHarmony`, group.by.vars = sample_id {trunk}
7. Preliminary clustering — scran `buildSNNGraph(k=10)` on harmony PCs + igraph walktrap — 44 clusters {trunk}
8. Preliminary annotation — ScType, brain database — cluster → broad cell type and neuron/glia class {trunk}
9. Cluster-level QC — class-specific (neuron vs glia) cutoffs on cluster medians of sum, detected, mito %, doublet score; plus a donor-composition check (cluster fails if it contains nuclei from ≤ 5 donors or one donor contributes ≥ 50 % of its nuclei) [code-only] — 29/44 clusters pass, 125,771 nuclei [paper≠code] {trunk}
10. Reprocess retained nuclei — recompute size factors, log-normalisation, deviance top 2,000 genes, GLM-PCA approximation (100 PCs), harmony by sample {trunk}
11. Choose final clustering — SNN k from 10 to 30 + walktrap; mean approximate silhouette on harmony PCs and elbow in cluster number — k = 13, 23 clusters {trunk; Fig S20}
12. Annotate final clusters — ScType + manual marker review — drop one failing Oligo cluster, 125,683 nuclei; broad types Astro, Endo/Vasc, Micro, Oligo, OPC, Excit, Inhib {trunk}
13. Subcluster glia — per broad glial type: deviance top 5,000 genes, GLM-PCA 100 PCs, harmony by sample, SNN k=10 walktrap; drop QC-failing and ambiguous subclusters; neurons subdivided from the k=13 clusters by marker genes — 38 subclusters across 8 broad types, 122,004 nuclei [paper≠code] {trunk; Fig 2A}
14. Marker genes for subclusters — DeconvoBuddies `get_mean_ratio` and spatialLIBD `registration_wrapper` enrichment on pseudobulk {trunk; Fig S28, Table S6}
15. Register subclusters to external snRNA-seq references (Franjic ERC, PsychENCODE DLPFC) — spatialLIBD `layer_stat_cor` top 100, `annotate_registered_clusters` cor > 0.5, merge ratio 0.1 {branch: Fig S30}
16. Hierarchical clustering of subclusters — Euclidean distance on cluster-level pseudobulk logcounts, `hclust` ward.D2 {trunk; Fig 2B; tree feeds step 18}
17. Exclude donor Br1289 from all APOE analyses — sex-gene expression contradicted recorded sex; true donor aged 17 [discovered after clustering] {trunk}
18. Differential proportions — crumblr CLR, variancePartition `dream(~ APOE_carrier + Sex + Anc_Afr + Age + exp_round)`, coef E4+, `treeTest` on step-16 tree; `cleaningY` for plots {branch: Fig S33, S34}
19. Pseudobulk by donor × cluster — spatialLIBD `registration_pseudobulk(filter_expr=FALSE, min_ncells=10)` with chrM expression ratio; keep clusters with ≥ 2 donors in each carrier group; broad (8 types) and fine (35 subclusters tested) {trunk}
20. Carrier DE — edgeR `calcNormFactors`, `filterByExpr`, `voomLmFit(block = exp_round, adaptive.span = TRUE, sample.weights = TRUE)`; design `~0 + APOE genotype + Sex + Age + Anc_Afr + pseudo_expr_chrM_ratio`; contrast mean(E3/E4, E4/E4) − mean(E2/E2, E2/E3); limma `eBayes`, `topTable` BH; FDR < 0.05 [paper≠code] {trunk; Fig 4A–C, E–F, 5A, 5C}
20a. Covariate-adjusted expression boxplots of selected DEGs — jaffelab `cleaningY` on pseudobulk logcounts, protecting the genotype (or carrier × ancestry) terms [code-only parameters] [paper≠code] {trunk; Fig 4E–F}
21. Ancestry-specific carrier DE — design `~0 + carrier_Anc + Sex + Age + chrM ratio`; contrasts E4 vs E2 within AA and within EA {trunk; Fig 4A, 4F}
22. Sex-specific carrier DE — chrX/chrY genes removed; design `~0 + carrier_Sex + Age + chrM ratio`; contrasts within F and within M [paper≠code] {branch: Fig S38}
23. GO over-representation — clusterProfiler `compareCluster(enrichGO)`, BP/CC/MF, up and down sets per cluster, universe = all tested genes, BH, p.adjust < 0.05 {trunk; Fig 4D, 5B}; parent terms by rrvgo {branch: Fig S36C-D, S42}
24. Oligo/OPC maturation ordering — subset Oligo + OPC; re-run deviance top 5,000/GLM-PCA/harmony; TSCAN MST on subcluster centroids in harmony space; `mapCellsToEdges`, `orderCells` {trunk; Fig 5D, Fig S29E}
25. Overlap with published AD DEGs — one-sided Fisher's exact test per subcluster × up/down × external gene list, background = genes tested in that subcluster; also for ancestry-specific DEGs [paper≠code] {branch: Fig S46, S47}
25a. Correlate Oligo subcluster enrichment logFC with Grubman 2019 Oligo subcluster (o1–o6) logFC — Pearson correlation over shared genes [code-only method] {branch: Fig S46B}
26. Cell–cell communication — LIANA+ `rank_aggregate.by_sample` by fine subcluster; LR pairs with magnitude_rank < 0.05 in ≥ 20 of 30 donors; overlap with DEGs [paper≠code] {branch: Fig S43A-C}
27. [GSE307990] Visium processing, QC, SVG selection, harmony, BayesSpace k = 9 spatial domains {branch: Fig 1, requires GSE307990}
28. [GSE307990] Visium carrier/ancestry/sex DE by spatial domain (same voomLmFit model, block = Visium_slide) and GO {branch: Fig 3, requires GSE307990}
29. [GSE307990] Spatial registration of subclusters to spatial domains; RCTD deconvolution {branch: Fig 2D, Fig S32, requires GSE307990}
30. [GSE307990 + GSE308007] Multicellular factor analysis (MOFAcellulaR, 7 factors) on pseudobulk views of domains and subclusters; association with donor covariates and pTau {branch: Fig 6, requires GSE307990}
31. [GSE307990] Spatial LR bivariate Moran's scoring {branch: Fig S43D, requires GSE307990}
32. Expression of 23 ClinVar / Open Targets AD risk genes across subclusters (and SpDs) — dot/violin plots [paper-only gene-list detail] {branch: Fig S10}
33. [code-only] Repository analyses with no preprint figure or text: dreamlet DE (`10_dreamlet_sn`), carrier × ancestry interaction models (`12_voomLmFit/03_*`), pseudobulk variance partition/PCA (`08_pseudoBulkDGE_sn/02_*`, `04_snRNA-seq/21_*`), LDSC (`18_LDSC`), cross-study Oligo integration (`19_other_Oligo/01–07`), NMF (`20_NMF`), Xenium (`21_Xenium`, `24_xenium_liana`), mediation (`22_Mediation`), hdWGCNA (`23_hdWGCNA`), Seurat label transfer (`25_Seurat`), NE receptors (`26_NE_exploration`) — not part of this benchmark {branch: none in preprint}

Tags: `[upstream]` for a step done before the code's input existed, by whoever produced that input; `[code-only]` for a step in the code but not the paper; `[paper-only]` for the reverse; `[supplement-only]` for a step described only in the supplement; `[branch-only]` for a branch split out from a trunk step because its parameters differ; `[paper≠code]` for a step where the paper and the authors' code disagree (see that step's "Paper vs code" line in B). Every line ends with `{trunk}` or `{branch: <terminal figure>}`.

## B. Full parameter record

### Step 0: Input
- Loaded by: `code/04_snRNA-seq/01_get_droplet_scores.R` (`read10xCounts(.../outs/raw_feature_bc_matrix)`), and `02_droplet_QC.R`
- Object: one 10x raw (unfiltered) feature-barcode matrix per library; 31 libraries (Chromium IDs 1c–31c_ERC_SVB)
- Already done to it: [upstream] Cell Ranger `count` v7.2.0 (paper §snRNA-seq data processing; `code/03_cellranger/01_cellranger.sh:20`), `--localcores=8 --localmem=64`. Reference: paper says GRCh38 with 2020-A annotation; code points to `refdata-gex-GRCh38-2024-A` (`01_cellranger.sh:35`, `cellranger_SLURM_1c-12c.sh:34`). Median sequencing depth 525,073,680 reads per library; 38,480,710 droplets total (min 581,462, max 1,732,806).
- Not yet done to it: empty-droplet calling, doublet detection, QC, normalisation, clustering, annotation.
- Evidence: data_readme.md row for GSE308007 (unfiltered droplet matrices, no donor metadata on GEO); paper §Data Availability; code paths above. The published DE results use the 2024-A annotation: SuppTable_11.csv (27,817 genes) contains 1,056 Ensembl IDs above ENSG00000289000, up to ENSG00000292309, which do not exist in the Ensembl 98 / GENCODE v32 gene set behind 2020-A. Whether the GEO feature files carry the same annotation: UNSPECIFIED (GEO feature files not inspected here).
- Paper vs code: paper Cell Ranger reference GRCh38 with 2020-A annotation (Methods §snRNA-seq data processing and droplet quality control); code `refdata-gex-GRCh38-2024-A` (`code/03_cellranger/01_cellranger.sh:35`, `cellranger_SLURM_1c-12c.sh:34`); published figures/tables follow code (SuppTable_11.csv holds 1,056 Ensembl IDs above ENSG00000289000, absent from the 2020-A gene set; GEO feature files not inspected). Marking: no rubric row (step 0 is `[upstream]`); nothing to mark.

### Step 0a: Donor covariates [upstream]
- Tool: Plink v1.9 (variant QC), TOPMed imputation server (GRCh38 panel), Beagle (phasing), FLARE (global/local ancestry) (paper §Ancestry inference); FLARE output read from a path outside the repository (`code/00_project_prep/04_ancestry_check.R:13`); FLARE version UNSPECIFIED
- Figure: Fig S1D; feeds steps 18–22 as covariate `Anc_Afr`
- Path: trunk
- Input: donor genotype-array data and donor database records (not in GEO)
- Output: per-donor covariate table: APOE, APOE_carrier, Ancestry, Sex, Age, exp_round, seq_round, `Anc_Afr`, `Anc_Eur`
- Parameters: variant QC MAF < 0.5 %, missingness ≥ 5 %, HWE p < 1e-5 excluded; post-imputation MAF > 0.01; references 1000 Genomes YRI, CHB, CEU; FLARE `min-maf=0.01`, per chromosome, other parameters default (paper §Ancestry inference)
- `Anc_Afr` used in all models = FLARE YRI proportion, overwritten onto the final object (`code/04_snRNA-seq/28_subcluster_update_sce.R:36`, "updated FLARE data from Feb 2025"); it differs slightly from the `Anc_Afr` column in `processed-data/04_snRNA-seq/erc_sn_sample_info.csv` (e.g. Br1039 0.7025 vs 0.719)
- Other covariates (APOE, APOE_carrier, Ancestry, Sex, Age, exp_round, seq_round): `processed-data/04_snRNA-seq/erc_sn_sample_info.csv` (code) / Table S1, S5 (paper; not supplied). A re-analyst of GSE308007 needs this table; GEO has no donor metadata.
- Seed: UNSPECIFIED

### Step 1: Empty-droplet calling
- Tool: DropletUtils v1.22.0 `barcodeRanks`, `emptyDrops` (version source: paper §snRNA-seq data processing)
- Figure: Fig S15A
- Path: trunk
- Input: step 0 matrices, per sample
- Output: non-empty droplets per sample
- Parameters:
  - `barcodeRanks(fit.bounds = c(10, 1e3))` (`code/04_snRNA-seq/01_get_droplet_scores.R:54`, code-only)
  - lower = knee + 100 (paper §snRNA-seq data processing; `code/04_snRNA-seq/01_get_droplet_scores.R:56`); range 206–984 UMI
  - manual lower = 200 for 6 samples, chosen from the UMI rank curve (paper §snRNA-seq data processing; Table S5; `01_get_droplet_scores.R:65-67`, `--manual_knee`). From `erc_sn_sample_QC_summary.csv`: Br5276, Br3974, Br5529, Br5367, Br5712, Br6263 (knee_lower 984, 598, 802, 880, 654, 493)
  - niters = 30,000 (paper §snRNA-seq data processing; `01_get_droplet_scores.R:75`)
  - FDR ≤ 0.001 to call non-empty (`code/04_snRNA-seq/02_droplet_QC.R:45`) [code-only; paper does not state]
- Seed: 100 (`01_get_droplet_scores.R:71`)
- Result: 160,743 non-empty droplets; median 5,222 per sample (min 2,169, max 7,847).

### Step 2: Merge, QC metrics, doublet scoring
- Tool: scuttle `addPerCellQC`; scDblFinder v1.16.0 `scDblFinder` (paper); EnsDb.Hsapiens.v86 for chromosome lookup (code-only)
- Figure: Fig S15A
- Path: trunk
- Input: step 1 droplets from all samples, combined
- Output: SCE with `sum`, `detected`, `subsets_Mito_percent`, `scDblFinder.score`, `scDblFinder.class`.
- Parameters:
  - mitochondrial genes = genes on chromosome MT in EnsDb.Hsapiens.v86 (`02_droplet_QC.R:260-265`)
  - scDblFinder `samples = sample_id` (`02_droplet_QC.R:274`); other arguments UNSPECIFIED (not set in code)
- Seed: 821 (`02_droplet_QC.R:272`)
- Result: 10,820 doublets classified (6.7 %).
- Paper vs code: paper says 10,820 doublets "were detected and dropped … leaving 149,923 single-nuclei droplets" before per-sample QC (Methods §snRNA-seq data processing and droplet quality control); code never subsets on `scDblFinder.class`, removes only `discard_auto` (`02_droplet_QC.R:313`, applied at `:443`) and uses the cluster median doublet score at step 9 (`09_cluster_QC.R:68,94-95`); published figures/tables follow code (the reported 140,119 equals 160,743 minus step-3 discards with doublets kept, e.g. Br1039: 4,850 − 746 = 4,104). Marking: P4 accepts either removing or flagging doublets; R1 now states that either side scores full pending the user's decision.

### Step 3: Per-sample QC filtering
- Tool: scuttle v1.12.0 `isOutlier` (paper)
- Figure: Fig S16, S15
- Path: trunk
- Input: step 2 SCE with per-nucleus QC metrics
- Output: SCE with outlier nuclei removed (140,119 nuclei)
- Parameters:
  - high mito %: `nmads = 3, type = "higher", batch = sample_id` (`02_droplet_QC.R:308`)
  - low sum: `log = TRUE, type = "lower", batch = sample_id` (`02_droplet_QC.R:309`); nmads = 3 per paper §snRNA-seq data processing ("adaptive 3 MAD"); not set explicitly in code
  - low detected: `log = TRUE, type = "lower", batch = sample_id` (`02_droplet_QC.R:310`); nmads as above
  - discard if outlier on any metric (paper §snRNA-seq data processing; `02_droplet_QC.R:313`, applied at `:443`)
  - parallel flags with `batch = seq_round` are computed (`02_droplet_QC.R:321-323`) but not used to discard (code-only)
- Result: 140,119 nuclei kept (paper: 93.4 % of single-nuclei droplets); median 4,589 per donor (min 1,811, max 6,946).
- Seed: none (deterministic)

### Step 4: Normalisation
- Tool: scran `quickCluster`, `computeSumFactors(cluster = quick_cluster)`; scuttle `logNormCounts` (`02_droplet_QC.R`)
- Figure: none (feeds step 5)
- Path: trunk
- Input: step 3 SCE
- Output: size factors and `logcounts`
- Parameters: `computeSumFactors(cluster = quick_cluster)` (`02_droplet_QC.R:454-458`); all others UNSPECIFIED (not set in code)
- Seed: no `set.seed` immediately before `quickCluster`; RNG state continues from `set.seed(821)` at `02_droplet_QC.R:272`

### Step 5: Feature selection and reduction
- Tool: scry v1.14.0 `devianceFeatureSelection`, `nullResiduals`; scater v1.30.1 `runPCA` (paper; `03_GLM_PCA.R`)
- Figure: Fig S17 (uncorrected)
- Path: trunk
- Input: step 4 SCE (raw counts for deviance)
- Output: 2,000 selected genes; 100-dimensional GLM-PCA reduction
- Parameters:
  - `fam = "binomial"`, `batch = seq_round` (`code/04_snRNA-seq/03_GLM_PCA.R:25-27`, code-only)
  - top 2,000 genes by binomial deviance (paper §snRNA-seq preliminary clustering; `03_GLM_PCA.R:48`)
  - `nullResiduals(fam = "binomial", type = "deviance")` (`03_GLM_PCA.R:41-44`)
  - `runPCA(exprs_values = "binomial_deviance_residuals", ncomponents = 100, BSPARAM = IrlbaParam())` (paper gives ncomponents = 100; `03_GLM_PCA.R:51-57`)
- Seed: 606 (`03_GLM_PCA.R:22`)

### Step 6: Batch correction
- Tool: harmony v1.2.1 `RunHarmony` (paper)
- Figure: Fig S17
- Path: trunk
- Input: step 5 PCA
- Output: `HARMONY` reduction
- Parameters: `group.by.vars = sample_id` (paper §snRNA-seq preliminary clustering; `code/04_snRNA-seq/05_harmony_correction.R:15,24`); theta, lambda, nclust, max iterations UNSPECIFIED (not set in code)
- Seed: UNSPECIFIED (seed 602 set after harmony, before t-SNE/UMAP, `05_harmony_correction.R:30`)

### Step 7: Preliminary clustering
- Tool: scran v1.30.2 `buildSNNGraph`; igraph v2.1.4 `cluster_walktrap` (paper)
- Figure: Fig S18
- Path: trunk
- Input: step 6 `HARMONY` reduction
- Output: 44 preliminary clusters (`snn_k10`)
- Parameters: `k = 10`, `use.dimred = "HARMONY"` (paper §snRNA-seq preliminary clustering; `code/04_snRNA-seq/07_cluster_sn_prelim.sh:30`, `07_cluster_sn_prelim.R:46`); SNN edge weighting UNSPECIFIED (not set in code); walktrap steps UNSPECIFIED (not set)
- Seed: 20240905 (`07_cluster_sn_prelim.R:42`)
- Result: 44 clusters

### Step 8: Preliminary annotation
- Tool: ScType `sctype_score` with `gene_sets_prepare(ScTypeDB_full.xlsx, "Brain")`, sourced from the ScType GitHub master branch at run time (`08_sctype_prelim.R`); version UNSPECIFIED
- Figure: Fig S18
- Path: trunk
- Input: step 7 clusters and `logcounts`
- Output: broad cell-type label and neuron/glia class per cluster
- Parameters: `gene_sets_prepare(db, "Brain")` (`08_sctype_prelim.R:55`); `scaled = TRUE` on logcounts (`08_sctype_prelim.R:60-61`), positive gene sets only; cluster label = type with highest summed score; `confident = score ≥ ncells/4` (`08_sctype_prelim.R:99`) recorded but not used to drop; mapping Astrocytes→Astro, Endothelial→Endo, Microglial→Micro, Oligodendrocytes→Oligo, OPC→OPC, Glutamatergic→Excit, GABAergic→Inhib, Mature neurons→Neu; class glia vs neuron
- Seed: none (deterministic)

### Step 9: Cluster-level QC
- Tool: custom R (`09_cluster_QC.R`)
- Figure: Fig S19
- Path: trunk
- Input: step 7 clusters with step 2 metrics and step 8 class
- Output: per-cluster pass/fail (`pass_clusterQC`); retained nuclei
- Parameters:
  - cutoffs computed per cell class (neuron, glia) over all nuclei: sum and detected cutoff = median − 1 × MAD (cluster median must exceed it); mito % cutoff = median + 3 × MAD (cluster median must be below); doublet score cutoff = 0.5 (cluster median must be below) (`code/04_snRNA-seq/09_cluster_QC.R:62-72`, comparisons at `:94-95`)
  - resulting cutoffs (paper): sum non-neuron > 1,340.94, neuron > 5,592.43; detected non-neuron > 1,217.95, neuron > 4,174.27; mito % non-neuron < 0.4, neuron < 0.53
  - cluster fails if any metric fails (`09_cluster_QC.R:99`)
  - donor-composition check [code-only]: per cluster, proportion of its nuclei from each donor; `pass_sampleQC = max_prop < 0.5 & n_samples > 5` (`09_cluster_QC.R:283-297`); final `pass_clusterQC = passALL_metricQC & pass_sampleQC` (`09_cluster_QC.R:350`), written to `sn_clusterQC_info.csv` and used to filter in `10_reprocess_quality_sn.R:35-40`
- Result: 29 of 44 clusters pass; 125,771 nuclei. Metric QC alone kept 29 clusters / 125,815 nuclei (code comment `09_cluster_QC.R:120-123`); the 44-nucleus difference to the paper's 125,771 is consistent with the donor-composition check removing a small cluster, but the per-cluster table was not checked out.
- Paper vs code: paper cutoffs "median + 3 * MAD" for sum UMI, detected genes and mito % (Methods §snRNA-seq preliminary clustering and annotation); code median − 1 × MAD as a lower bound for sum and detected, median + 3 × MAD for mito (`code/04_snRNA-seq/09_cluster_QC.R:68-70`, comparisons `:94-95`); published figures/tables follow code (the paper's own cutoff values are lower bounds, "> 1,340.94", which only the code's rule produces). Marking: P9 now states that either side scores full pending the user's decision.
- Paper vs code: paper describes no donor-composition criterion (Methods §snRNA-seq preliminary clustering and annotation); code fails a cluster with nuclei from ≤ 5 donors or one donor ≥ 50 % (`09_cluster_QC.R:283-297`), combined into `pass_clusterQC` (`:350`) and used to filter (`10_reprocess_quality_sn.R:35-40`); published figures/tables follow code (125,771 nuclei reported; metric QC alone gives 125,815, `09_cluster_QC.R:120-123`). Marking: P25 now states that either side scores full pending the user's decision.
- Seed: none (deterministic)

### Step 10: Reprocess retained nuclei
- Tool: scran v1.34.0 `quickCluster`, `computeSumFactors`; scuttle v1.34.0 `logNormCounts` (paper); scry, scater, harmony as steps 5–6 (`10_reprocess_quality_sn.R`)
- Figure: none directly (feeds step 11; t-SNE/UMAP of the reprocessed object underlie Fig S20–S21)
- Path: trunk
- Input: nuclei in clusters passing step 9
- Output: re-normalised SCE with new GLM-PCA and `HARMONY` reductions
- Parameters: as steps 5–6 (top 2,000 deviance genes `10_reprocess_quality_sn.R:85`, batch = seq_round `:65`, 100 PCs `:91`, harmony by sample_id `:123`); quickCluster/computeSumFactors `:46,56`
- Seed: 219 (deviance; `10_reprocess_quality_sn.R:60`); 602 (t-SNE/UMAP; `:129`)

### Step 11: Choose final clustering
- Tool: scran `buildSNNGraph`, igraph `cluster_walktrap`; bluster v1.16.0 `approxSilhouette` on HARMONY (paper; `11_cluster_sn.R`, `12_cluster_eval.R`)
- Figure: Fig S20
- Path: trunk
- Input: step 10 `HARMONY` reduction
- Output: SNN-walktrap clusterings for k = 10–30 and silhouette summaries; chosen k = 13 (23 clusters)
- Parameters: k = 10 to 30 (paper §snRNA-seq secondary optimal clustering; the checked-out `11_cluster_sn.sh:10` array shows only the last submitted k); `buildSNNGraph(k, use.dimred = "HARMONY")` (`11_cluster_sn.R:46`); `approxSilhouette(reducedDim(sce, "HARMONY"))` (`12_cluster_eval.R:43`); choice by maximum mean silhouette width (`12_cluster_eval.R:51,60`) and elbow in cluster number (paper); pairwise Rand index between resolutions examined (`12_cluster_eval.R:115`, code-only)
- Seed: 20240905 (`11_cluster_sn.R:42`)
- Result: k = 13, mean silhouette 0.049, 23 clusters

### Step 12: Final broad annotation
- Tool: ScType as step 8 on k = 13 clusters (`13_sctype_final.R --database sctype`); manual notes table `sctype_final-NOTES.xlsx` sets `cell_type_broad` and `cell_type_anno` (`15_cluster_update_sce.R`)
- Figure: Fig S21
- Path: trunk
- Input: step 11 k = 13 clusters
- Output: `cell_type_broad` and `cell_type_anno` labels; 125,683 nuclei
- Parameters: cluster QC re-applied as step 9
- Result: one Oligo cluster dropped; 125,683 nuclei
- Note: a custom ScType database built from PsychENCODE PFC markers exists as an option (`--database custom`); which was used for the final labels is `sctype` per `15_cluster_update_sce.R`.
- Seed: none (deterministic)

### Step 13: Subclustering and final annotation
- Tool: scry, scater, harmony, scran, igraph (`25_sn_cluster_subtype.R`, `26_sn_subtype_check.R`, `27_sn_glia_check.R`, `27.5_sn_neuron_check.R`, `28_subcluster_update_sce.R`)
- Figure: Fig 2A, Fig S23, S24, S26, S27
- Path: trunk
- Input: 98,669 non-neuronal nuclei (Astro, Micro, Oligo, OPC, Endo), each broad type separately; neuronal nuclei from step 12
- Output: `cell_type_anno` subcluster label per nucleus; 122,004 nuclei
- Parameters:
  - top 5,000 deviance genes (`code/04_snRNA-seq/25_sn_cluster_subtype.R:87`; paper says "similarly to the preliminary clustering") [code-only detail], batch = seq_round (`:66`)
  - GLM-PCA approximation, 100 PCs (`:93`); harmony `group.by.vars = sample_id` (`:106`)
  - `buildSNNGraph(k = 10, use.dimred = "HARMONY")`, `cluster_walktrap` (paper §snRNA-seq non-neuronal subclustering; `25_sn_cluster_subtype.sh:39`, `25_sn_cluster_subtype.R:121,125`)
  - subclusters failing step-9 cutoffs dropped (labelled `_QC`); `Oligo.ambig` (962 nuclei) dropped (code-only; `28_subcluster_update_sce.R:154,248`)
  - Endo broad type split into Vasc.Endo, Vasc.PC, Vasc.VLMC; a Macro population separated from microglia
  - neurons: subtypes from the k = 13 clusters, annotated manually by markers (SST, VIP, LAMP5, etc.) and registration to external references; not re-clustered
- Seed: 425 (`25_sn_cluster_subtype.R:53`)
- Result: 94,990 non-neuronal nuclei; 122,004 nuclei in total, median 3,949 per sample (min 1,517, max 6,288); 38 subclusters: Astro.1–5, Macro, Micro.1–5, Oligo.1–5, OPC.1–5, Vasc.Endo, Vasc.PC, Vasc.VLMC, 8 Excit (L2, L2_5.1, L2_5.2, L5.1, L5.2, L5_6_NP, L6_CT, L6b), 7 Inhib (Chandelier, Lamp5_Lhx6, Pax6, Pvalb, Sst, Vip). Sizes from `ERC_sn_subcluster_info.csv`: Oligo.1 12,519; Oligo.2 12,010; Oligo.3 8,587; Oligo.4 6,911; Oligo.5 4,254; Astro.1 10,976; OPC.5 458; Macro 433; Vasc.PC 147.
- Paper vs code: paper says glial subclustering was done "similarly to the preliminary clustering", i.e. top 2,000 deviance genes (Methods §snRNA-seq secondary optimal clustering and annotation); code uses the top 5,000 deviance genes (`code/04_snRNA-seq/25_sn_cluster_subtype.R:87`); published figures/tables follow code (only a 5,000-gene subclustering exists in the repository, and its labels feed the reported 94,990 non-neuronal nuclei). Marking: P10 tolerance ("any per-type re-selection of features") accepts either side.
- Paper vs code: paper and its tables use the preprint neuron subcluster names (e.g. Excit.L2_5.1, Inhib.Sst; Tables S6, S11, S13); code at HEAD renames them after the preprint (e.g. Excit.L2_5.mix, Excit.L5.RORB, Inhib.HTR3A; `28_subcluster_update_sce.R`); published figures/tables follow paper (the renaming postdates posting). Marking: no rubric row scores names; R-rows match populations by markers and lineage (rubric notes).

### Step 14: Subcluster marker genes
- Tool: DeconvoBuddies v0.99.10 `get_mean_ratio(assay_name = "logcounts", cellType_col = cell_type_anno)`; spatialLIBD v1.21.3 `registration_wrapper(var_sample_id = "sample_id", covars = c("APOE","Sex","Age","Anc_Afr"), min_ncells = 10)` (paper §snRNA-seq non-neuronal subclustering; `code/04_snRNA-seq/34_sn_subcluster_MeanRatio.R:43-46`, `29_sn_subcluster_model_pseudobulk.R:39-46`)
- Figure: Fig S28, Table S6; Oligo/OPC marker dot plot Fig 5E (`35.5_sn_subcluster_marker_modeling_OligoOPC.R`, scDotPlot)
- Path: trunk
- Input: step 13 SCE with `cell_type_anno`
- Output: marker gene tables per subcluster (MeanRatio and enrichment statistics)
- Parameters:
  - `get_mean_ratio(assay_name = "logcounts", cellType_col = "cell_type_anno")` (`34_sn_subcluster_MeanRatio.R:43-46`)
  - `registration_wrapper(var_sample_id = "sample_id", covars = c("APOE", "Sex", "Age", "Anc_Afr"), min_ncells = 10)` (`29_sn_subcluster_model_pseudobulk.R:39-46`)
- Result: e.g. top MeanRatio markers Oligo.1 *OPALIN*, *ABCG1*; Oligo.5 *ARHGEF3*; Macro *CD163*, *F13A1*; Inhib.Sst *SST*; Vasc.VLMC *COL6A3*, *COL1A1*.
- Seed: none (deterministic)

### Step 15: Registration to external snRNA-seq references
- Tool: spatialLIBD `layer_stat_cor(model_type = "enrichment", top_n = 100)`, `annotate_registered_clusters(confidence_threshold = 0.5, cutoff_merge_ratio = 0.1)` (`27_sn_glia_check.R`, `code/04_snRNA-seq/30_sn_subcluster_spatial_registration.R:58-61,69-72`); version as step 14
- Seed: none (deterministic)
- Figure: Fig S30
- Path: branch(Fig S30)
- Input: step 14 enrichment statistics; external reference registration statistics
- Output: correlation matrices and registered labels per subcluster
- Parameters:
  - `layer_stat_cor(model_type = "enrichment", top_n = 100)` (`30_sn_subcluster_spatial_registration.R:58-61`)
  - `annotate_registered_clusters(confidence_threshold = 0.5, cutoff_merge_ratio = 0.1)` (`30_…:69-72`)
- Model / reference: Franjic et al. 2022 subset to EC (`registration_wrapper` on it in `24_external_data_check.R`); PsychENCODE DLPFC registration statistics

### Step 16: Hierarchical clustering of subclusters
- Tool: scuttle `aggregateAcrossCells` pseudobulk per subcluster (all donors pooled) (`code/04_snRNA-seq/20_sn_pseudobulk.R:36-41`); stats `dist`, `hclust` (`code/04_snRNA-seq/32_sn_subcluster_hierarchical_cluster.R:24-25`); versions UNSPECIFIED (R 4.3–4.5 per paper §Software)
- Figure: Fig 2B
- Path: trunk (tree used by step 18)
- Input: step 13 SCE, pooled into one pseudobulk profile per subcluster
- Output: ward.D2 tree of subclusters
- Parameters:
  - logcounts = `edgeR::cpm(calcNormFactors(pb), log = TRUE, prior.count = 1)` (`20_sn_pseudobulk.R:55-57`, code-only)
  - distance on `t(logcounts)`, all genes (no filtering; `filterByExpr` commented out at `20_sn_pseudobulk.R:45-48`); distance method UNSPECIFIED (tool default is euclidean; not set in code or paper)
  - `hclust(method = "ward.D2")` (paper Fig 2B legend; `32_…:25`)
  - Oligo branches rotated for display only (`32_…:29-37`)
- Seed: none (deterministic)

### Step 17: Donor exclusion
- Tool: none (decision); detection by female-specific gene expression in Br1289 (Fig S25)
- Figure: Fig S25
- Path: trunk
- Input: step 13 SCE with donor sex-gene expression
- Output: donor list for APOE analyses (30 donors)
- Parameters: drop Br1289 from all APOE analyses (`code/12_voomLmFit/01_Clusterwise_voomLmFit.R:53`, `04_…ancestry.R:52`, `05_…Sex.R:49`; `code/04_snRNA-seq/22_crumblr_sn.R:30,52`; `code/17_cell_cell_comm/04_liana_mofa_run.py:40`). Data kept for clustering and annotation.
- Evidence: paper §Donor demographics check — recorded as male E4/E4 AA aged 58, actually Br1285, female, aged 17.
- Result: 30 donors (14 E2+, 16 E4+; 14 AA, 16 EA; 21 M, 9 F).
- Seed: not applicable

### Step 18: Differential proportions
- Tool: crumblr v1.0.0 `crumblr`; variancePartition v1.38.1 `fitExtractVarPartModel`, `dream`; `treeTest`; jaffelab v0.99.34 `cleaningY` (paper; `22_crumblr_sn.R`)
- Figure: Fig S33, S34, Table S8
- Path: branch(Fig S33)
- Input: donor × subcluster counts from step 13 (step 17 donors); step 16 tree
- Output: per-subcluster and per-node carrier, sex and age statistics (Table S8)
- Parameters:
  - counts per donor × subcluster (`cell_type_anno`), Br1289 removed
  - CLR transform `crumblr(cell_counts)` (`code/04_snRNA-seq/22_crumblr_sn.R:61`), other arguments UNSPECIFIED (not set)
  - variance partition formula `~ (1|APOE_carrier) + (1|Sex) + Age + Anc_Afr + (1|exp_round)` (`22_crumblr_sn.R:73-74`, code-only formula; paper names only `fitExtractVarPartModel`)
  - `dream(~ APOE_carrier + Sex + Age + Anc_Afr + exp_round)` (paper §Differential proportion analysis; `22_crumblr_sn.R:168`), `coef = "APOE_carrierE4+"` (`:176`); also coefs SexM (`:387`) and exp_round (`:313`)
  - `treeTest(fit, cobj, tree, coef = "APOE_carrierE4+")` on the ward.D2 tree from step 16 (`22_crumblr_sn.R:161,204`; Table S8 legend); SexM tree test `:399`
  - `cleaningY(cobj$E, mod, P = 2)` with mod `~ APOE_carrier + Sex + Age + Anc_Afr + exp_round`, protecting intercept + carrier (`22_crumblr_sn.R:192-193`; paper says protecting APOE_carrier, or carrier and Sex / Age for Fig S34)
- Result: see C (R7, R8).
- Seed: none set in `22_crumblr_sn.R`

### Step 19: Donor-level pseudobulk
- Tool: spatialLIBD v1.21.5 `registration_pseudobulk` (paper; `08_pseudoBulkDGE_sn/01_pseudobulk_data_sn.R`, `utils/sce_pseudobulk.R`)
- Figure: none (feeds steps 20–22, 26)
- Path: trunk
- Input: step 13 SCE (all 31 donors) with step 0a covariates
- Output: donor × cluster pseudobulk SCEs, broad and fine
- Parameters:
  - `var_registration` = `cell_type_broad` or `cell_type_anno`; `var_sample_id = "sample_id"`; `filter_expr = FALSE`; `min_ncells = 10`; `mito_gene` = genes on chrM → `pseudo_expr_chrM_ratio` (paper §Differential expression analysis; `code/08_pseudoBulkDGE_sn/01_pseudobulk_data_sn.R:53,60-69`)
  - keep clusters with ≥ 2 pseudobulk samples in each APOE carrier group (paper; `01_pseudobulk_data_sn.R:81-102`). The count is taken before Br1289 is removed (removal happens in the DE scripts, step 20) (code-only order).
  - PCA on pseudobulk, 50 components, for QC plots only (`01_pseudobulk_data_sn.R:101-103`, code-only)
- Seed: none set
- Result: broad: 8 types tested; fine: 35 of 38 subclusters tested (not tested: Excit.L5_6_NP, Inhib.Pax6, Vasc.PC).

### Step 20: Carrier differential expression
- Tool: edgeR v4.6.2 `calcNormFactors`, `filterByExpr.DGEList(design = des)`, `voomLmFit`; limma v3.64.1 `makeContrasts`, `contrasts.fit`, `eBayes`, `topTable(adjust.method = "BH")` (paper; `12_voomLmFit/01_Clusterwise_voomLmFit.R`)
- Figure: Fig 4A–C, E–F, Fig 5A, 5C, Fig S39, S41, Tables S11, S13
- Path: trunk
- Input: step 19 pseudobulk, Br1289 removed; one model per cluster
- Output: carrier `topTable` results per cluster (logFC, t, P, BH-adjusted P)
- Parameters:
  - design `~0 + APOE_syn + Sex + Age + Anc_Afr + pseudo_expr_chrM_ratio`, APOE_syn = 4-level genotype factor (E2.E2, E2.E3, E3.E4, E4.E4) (paper §Differential expression analysis; `code/12_voomLmFit/01_Clusterwise_voomLmFit.R:70`; factor built at `code/08_pseudoBulkDGE_sn/01_pseudobulk_data_sn.R:36`)
  - `calcNormFactors` before and after `filterByExpr.DGEList(design = des)` (`keep.lib.sizes = FALSE`) (`code/utils/clusterwise_voomLmFit.R:10-13`; same in `01_Clusterwise_voomLmFit.R:76-79`)
  - `voomLmFit(block = exp_round, adaptive.span = TRUE, sample.weights = TRUE)` (paper; `01_Clusterwise_voomLmFit.R:35,88`)
  - contrast carrier = −0.5 × (E2.E2 + E2.E3) + 0.5 × (E3.E4 + E4.E4) (`01_Clusterwise_voomLmFit.R:92`; paper says only "E2+ vs E4+")
  - `topTable(number = Inf, adjust.method = "BH")`; significance FDR (BH, per cluster and contrast) < 0.05 (paper; `01_Clusterwise_voomLmFit.R:115,126`)
  - further genotype contrasts (E4E4 vs rest, pairwise genotypes, Sex, Anc) computed but not reported in main text (`01_Clusterwise_voomLmFit.R:93-107`, code-only)
- Seed: none set (deterministic)
- Paper vs code: paper names the comparison "E2+ vs. E4+" and gives the formula `~0 + APOE_syn + …` without contrast weights (Methods §Differential expression analysis); code defines carrier = −0.5 × (E2.E2 + E2.E3) + 0.5 × (E3.E4 + E4.E4), the average of genotype means rather than a two-level factor (`code/12_voomLmFit/01_Clusterwise_voomLmFit.R:92`); published figures/tables follow code (the supplementary DE tables come from this pipeline, as their 2024-A gene IDs show; the paper gives no other definition). Marking: P17 accepts either (two-level carrier factor also passes).

### Step 20a: Covariate-adjusted expression boxplots of DEGs
- Tool: jaffelab v0.99.34 `cleaningY` (version source: paper §Differential proportion analysis; the Fig 3E–F and 4E–F legends name "cleanY"); wrapper `code/utils/plot_DEG_express.R:118-123`; called from `code/13_compile_DGE/04_DEG_boxplots.R`
- Figure: Fig 4E–F (also Fig S37H, Fig S38F+I)
- Path: trunk
- Input: step 19 pseudobulk logcounts, Br1289 removed (`04_DEG_boxplots.R:56`)
- Output: covariate-removed expression per donor for selected genes.
- Parameters:
  - carrier plots: `mod = ~0 + APOE_syn + Sex + Age + Anc_Afr + pseudo_expr_chrM_ratio`, `cleanY_P = 4` (protects the four genotype columns) (`04_DEG_boxplots.R:116-120`) [code-only; paper does not give P]
  - ancestry plots: `mod = ~0 + carrier_Anc + Sex + Age + pseudo_expr_chrM_ratio`, `cleanY_P = 4` (`04_DEG_boxplots.R:325,344`)
  - sex plots: `mod = ~0 + carrier_Sex + Ancestry + Age + pseudo_expr_chrM_ratio`, `cleanY_P = 4` (`04_DEG_boxplots.R:400,428`)
  - annotated FDR and logFC are the step 20/21 `topTable` values (paper Fig 4 legend)
  - volcano plots (Fig 4B, 5A, 5C): points coloured if FDR < 0.05 or |logFC| > 1 (paper Fig 4/5 legends)
- Seed: none (deterministic)
- Paper vs code: paper says the sex-specific analysis "did not consider ancestry" (Methods §Differential expression analysis; Fig S38); code's sex-plot adjustment model adds Ancestry (`code/13_compile_DGE/04_DEG_boxplots.R:400,428`), unlike the step-22 DE model; published figures/tables follow undeterminable (Fig S38 not supplied). Marking: no rubric row scores the sex-plot model (P26 scores the carrier plots only).

### Step 21: Ancestry-specific carrier DE
- Tool: as step 20 (`12_voomLmFit/04_Clusterwise_voomLmFit_ancestry.R`)
- Figure: Fig 4A, 4F, Fig S37
- Path: trunk
- Input: step 19 pseudobulk, Br1289 removed
- Output: ancestry-specific `topTable` results per cluster
- Parameters: `carrier_Anc` = carrier × reported ancestry (E2_AA, E2_EA, E4_AA, E4_EA) (`code/12_voomLmFit/04_Clusterwise_voomLmFit_ancestry.R:61`); design `~0 + carrier_Anc + Sex + Age + pseudo_expr_chrM_ratio` (paper; `:73`); contrasts carrier_AA = E4_AA − E2_AA, carrier_EA = E4_EA − E2_EA (`:99-100`; also anc_E2, anc_E4 `:102-103`); block exp_round (`:92`); filtering as step 20; BH, FDR < 0.05
- Seed: none (deterministic)

### Step 22: Sex-specific carrier DE
- Tool: as step 20 (`12_voomLmFit/05_Clusterwise_voomLmFit_Sex.R`)
- Figure: Fig S38
- Path: branch(Fig S38)
- Input: step 19 pseudobulk, Br1289 removed, chrX/chrY genes dropped
- Output: sex-specific `topTable` results per cluster
- Parameters: drop chrX and chrY genes (paper; `code/12_voomLmFit/05_Clusterwise_voomLmFit_Sex.R:63`); `carrier_Sex` (`:58`); design `~0 + carrier_Sex + Age + pseudo_expr_chrM_ratio` (`:74`); contrasts carrier_F, carrier_M (`:98-99`; also Sex_E2, Sex_E4 `:101-102`); ancestry not in model (paper)
- Seed: none (deterministic)
- Paper vs code: paper formula `~0 + carrier_Sex + Sex + Age + pseudo_expr_chrM_ratio` (Methods §Differential expression analysis); code `~0 + carrier_Sex + Age + pseudo_expr_chrM_ratio` (`code/12_voomLmFit/05_Clusterwise_voomLmFit_Sex.R:74`); published figures/tables follow undeterminable (Sex is collinear with `carrier_Sex`, so both designs give identical fits). Marking: P21 tolerance ("within-sex contrasts") accepts either side.

### Step 23: GO over-representation
- Tool: clusterProfiler v4.16.0 `compareCluster(ENTREZID ~ DE_class_cluster, fun = enrichGO)`; org.Hs.eg.db; `bitr` ENSEMBL→ENTREZID; rrvgo v1.20.0 `calculateSimMatrix`, `reduceSimMatrix` (paper; `13_compile_DGE/02_GO_analysis.R`)
- Figure: Fig 4D, 5B, Fig S40, S42, Tables S12, S14
- Path: trunk (rrvgo: branch(Fig S42))
- Input: step 20–22 `topTable` results per cluster
- Output: GO term tables per cluster, direction and ontology
- Parameters: gene sets = up (logFC > 0, FDR < 0.05) and down (logFC < 0, FDR < 0.05) per cluster (`code/13_compile_DGE/02_GO_analysis.R:83-84`); ENSEMBL→ENTREZID via `bitr` (`:77`); ont = BP, CC, MF separately (`:98`); universe = all genes in the DE results with an Entrez ID (`:95`); `pAdjustMethod = "BH"`, `pvalueCutoff = 0.05`, `readable = TRUE` (`:101-110`); qvalueCutoff not set (UNSPECIFIED, tool default is 0.2); plots show terms with Count ≥ 2 or ≥ 5 (`:151,169`)
  - rrvgo (branch Fig S36C-D, S42 only): `calculateSimMatrix(ont, method = "Rel")`, scores = −log10(qvalue), `reduceSimMatrix(threshold = 0.7)` (`02_GO_analysis.R:336-348`)
  - ancestry- and sex-specific GO (R16, Fig S45): same call on the contrast DEGs (`code/13_compile_DGE/10_GO_analysis_contrast.R`)
- Seed: none

### Step 24: Oligodendrocyte lineage ordering
- Tool: scuttle v1.18.0 `aggregateAcrossCells`; TSCAN v1.46.0 `createClusterMST`, `reportEdges`, `mapCellsToEdges`, `orderCells` (paper; `38_sn_subcluster_reducedDims_OligoOPC.R`)
- Figure: Fig 5D, Fig S29E
- Path: trunk
- Input: Oligo and OPC nuclei from step 13
- Output: MST over subcluster centroids; per-nucleus pseudotime along MST paths
- Parameters: subset Oligo + OPC subclusters (`code/04_snRNA-seq/38_sn_subcluster_reducedDims_OligoOPC.R:31`); deviance top 5,000 genes with batch = seq_round (`:48-50,71`), GLM-PCA 100 PCs (`:74-77`), harmony by sample_id (`:90`) (code-only detail; paper says "PCs calculated on the snRNA-seq dataset, subset to just OPC and Oligo"); centroids per subcluster in HARMONY space (`:156-157`); `createClusterMST(centroids, clusters = NULL)` (`:160`); edges drawn in t-SNE (`:163`); `mapCellsToEdges(use.dimred = "HARMONY")`, `orderCells(map, mst)` (`:246-247`); root UNSPECIFIED (not set)
- Seed: 425 (reduction, `:37`), 716 (t-SNE/UMAP, `:102`)

### Step 25: Overlap with published AD DEGs
- Tool: base R `fisher.test(alternative = "greater")` (paper; `13_compile_DGE/DE_gene_set_enrichment.R`, `12_DE_enrichment.R`)
- Figure: Fig S46, S47, Table S15
- Path: branch(Fig S46)
- Input: step 20–21 `topTable` results; external DEG lists
- Output: odds ratios and p-values per subcluster × direction × external list
- Parameters: per subcluster, 2 × 2 table of (gene in external list) × (gene FDR < 0.05 and up, or down) among genes tested in that subcluster (`code/13_compile_DGE/DE_gene_set_enrichment.R:10,21-25,41-51`); `fisher.test(alternative = "greater")` (`:54`); external lists: Grubman 2019 cell-type DEGs (all and by direction), Blanchard 2022 DEG lists (by comparison and direction) (`code/13_compile_DGE/12_DE_enrichment.R:124-150`); Mathys lists also run (code-only); ancestry-specific DEGs (Fig S47) via `code/13_compile_DGE/12.5_DE_enrichment_contrast.R:174,186`; plotted with spatialLIBD `gene_set_enrichment_plot` (`12_DE_enrichment.R:196`)
- Seed: none
- Paper vs code: paper calls overlaps significant at "FDR < 0.05" (Results §2.7; Table S15 said to hold FDR); code computes raw one-sided Fisher p-values only (`code/13_compile_DGE/DE_gene_set_enrichment.R:54`, returned at `:58-60`), with no `p.adjust` in that function, `12_DE_enrichment.R` or `12.5_DE_enrichment_contrast.R`; published figures/tables follow undeterminable (Fig S46–S47 and Table S15 not supplied). Marking: T13 accepts any over-representation test; R16 and R17 now state that either side scores full pending the user's decision.

### Step 25a: Correlation with Grubman 2019 Oligo subclusters [code-only method]
- Tool: spatialLIBD `registration_wrapper` on Oligo subclusters and `sig_genes_extract(model_type = "enrichment")`; base R `cor` (`code/04_snRNA-seq/35_sn_subcluster_marker_modeling.R:298-327`)
- Figure: Fig S46B
- Path: branch(Fig S46B)
- Input: step 14 Oligo-subcluster enrichment statistics; Grubman 2019 Oligo subcluster logFC tables
- Output: correlation per ERC Oligo × Grubman Oligo subcluster pair
- Parameters: all genes' enrichment logFC per ERC Oligo subcluster joined by gene symbol to Grubman 2019 Oligo subcluster (o1–o6) logFC tables (`external-data/Grubman2019/Grubman_Oligo_*.csv`, not in repository checkout); Pearson correlation per pair (`:322-325`); correlation method UNSPECIFIED (not set in code; tool default is pearson)
- Seed: none
- Result: Oligo.3 correlates best with Grubman Oligo o4 (R18)

### Step 26: Cell–cell communication
- Tool: LIANA+ v1.5.1 `li.mt.rank_aggregate.by_sample` (paper; `17_cell_cell_comm/04_liana_mofa_run.py`, `10_LR_DEG_check.R`)
- Figure: Fig S43A–C, Table S16
- Path: branch(Fig S43)
- Input: step 13 SCE (log-normalised), Br1289 removed
- Output: per-donor LR scores; recurrent LR pairs; LR pairs involving step-20 DEGs
- Parameters: `groupby = cell_type_anno` (also broad), `sample_key = sample_id`, `resource_name = "consensus"`, `expr_prop = 0.1`, `n_perms = 1000`, `use_raw = False`, `return_all_lrs = False` (`code/17_cell_cell_comm/04_liana_mofa_run.py:46-55`); Br1289 removed (`:40`); LR pair retained per source–target if magnitude_rank < 0.05 in ≥ 20 of 30 donors (paper §Cell-cell communication; `code/17_cell_cell_comm/10_LR_DEG_check.R:249,261`); overlap with step-20 fine DEGs (FDR < 0.05, `10_LR_DEG_check.R:63`)
- Seed: UNSPECIFIED (permutations; no seed set in `04_liana_mofa_run.py`)
- Paper vs code: paper runs `mt.rank_aggregate.by_sample()` with defaults except `use_raw=True` (Methods §Cell-cell communication); code sets `use_raw=False` (`code/17_cell_cell_comm/04_liana_mofa_run.py:52`); published figures/tables follow undeterminable (Fig S43 and Table S16 not supplied). Marking: T14 accepts any LR inference by sample; R18 now states that either side scores full pending the user's decision.

### Step 27: Visium processing and spatial domains (GSE307990)
- Path: branch(Fig 1; requires GSE307990)
- Input: GSE307990 Visium spot matrices and images
- Output: QC'd spots, spatial domains (k = 9)
- Tool: SpaceRanger v2.1.0, spatialLIBD v1.17.0, SpotSweeper v0.99.5, nnSVG v1.8.0, scater, harmony v1.2.0, BayesSpace v1.11.0, crumblr (versions: paper §Visium)
- Figure: Fig 1B–D, Fig S2–S14
- Seed: 20240618 (preprocessing, `code/05_spe_correct_cluster/01_preprocess_spe.R:33`); 20240905 (BayesSpace, `05_BayesSpace.R:62`; `spatialCluster(nrep = 20000)` at `:95`)
- Parameters (paper §Visium): SpaceRanger v2.1.0, GRCh38 2020-A; spatialLIBD v1.17.0 `add_qc_metrics`; manual removal of 143 off-tissue spots; SpotSweeper v0.99.5 `localOutliers` on library size, detected genes, mito rate (403 spots); 122,202 spots kept; nnSVG v1.8.0 SVGs (passed `filter_genes` in ≥ 5 samples, average rank < 1,500: 1,454 genes) ∪ top 100 DLPFC layer enrichment genes → 1,765 genes; scater PCA; harmony v1.2.0 by sample_id; BayesSpace v1.11.0 `spatialCluster(nrep = 20000)`, q = 2–28, `qTune` → k = 9; MeanRatio and `registration_wrapper` on domains; crumblr `dream(~ APOE_carrier + Sex + Anc_Afr + Age + Visium_slide)`.

### Step 28: Visium DE (GSE307990)
- Path: branch(Fig 3; requires GSE307990)
- Input: step 27 spots pseudobulked by donor × domain
- Output: DE and GO tables per domain
- Tool: edgeR v4.6.2, limma v3.64.1, clusterProfiler v4.16.0 (paper §Differential expression analysis)
- Figure: Fig 3, Fig S35–S36, Tables S9–S10
- Seed: none (deterministic)
- Parameters: as steps 19–23 with `block = Visium_slide`; `min_ncells = 10` spots.

### Step 29: Spatial registration and deconvolution (GSE307990)
- Path: branch(Fig 2D, Fig S32; requires GSE307990)
- Input: step 27 domains; step 13 snRNA-seq reference
- Output: registration correlations; spot-level cell-type proportions
- Tool: spatialLIBD; spacexr v1.0.0 (paper §Spot deconvolution)
- Figure: Fig 2D, Fig S32, Table S7
- Seed: UNSPECIFIED
- Parameters: registration as step 15 against ERC spatial domains; spacexr v1.0.0 `createRctd(UMI_min = 2)`, `runRctd(rctd_mode = "multi", max_multi_types = 5)`, broad and fine snRNA-seq references.

### Step 30: Multicellular factor analysis (GSE307990 + GSE308007)
- Path: branch(Fig 6; requires GSE307990)
- Input: pseudobulk views from steps 19 and 28
- Output: 7 factors with loadings and donor-covariate associations
- Tool: MOFAcellulaR v0.0.0.9 (paper §Multicellular factor analysis)
- Figure: Fig 6, Table S17
- Seed: UNSPECIFIED
- Parameters: MOFAcellulaR v0.0.0.9 `create_init_exp`, `prepare_mofa`, `run_mofa(spikeslab_weights = FALSE, num_factors = 7)`, other options UNSPECIFIED (paper: defaults per the package vignette); `get_associations` (linear model for continuous, ANOVA for categorical; BH per factor) against carrier, ancestry, age, sex, Braak, CERAD, pTau.

### Step 31: Spatial LR scoring (GSE307990)
- Path: branch(Fig S43D; requires GSE307990)
- Input: step 27 spots with step 29 proportions
- Output: bivariate Moran's scores per LR pair and domain
- Tool: LIANA+ v1.5.1 (paper §Cell-cell communication)
- Figure: Fig S43D, Table S16
- Seed: UNSPECIFIED
- Parameters: LIANA+ `ut.spatial_neighbors(set_diag = True)` with sample-specific bandwidth; `mt.bivariate(global_name = "morans", n_perms = 1000, add_categories = True, use_raw = False)`; mean bivariate score per LR per domain.

### Step 32: AD risk gene expression
- Tool: plotting (dot / violin plots); gene list from ClinVar via Open Targets AD (MONDO_0004975) associations, downloaded 21 May 2025 (paper §AD risk gene set; `code/00_project_prep/07_OpenTargets_AD_data.R`)
- Figure: Fig S10 (also Fig 2C APOE violin)
- Path: branch(Fig S10)
- Input: step 13 SCE (and step 27 spots)
- Output: expression plots of 23 risk genes
- Parameters: 23 ClinVar genes (paper); gene identities UNSPECIFIED here (list not opened)
- Seed: none

### Step 33: Repository analyses outside the preprint [code-only]
- Path: none in preprint. Listed in A for coverage only; no parameters recorded, no rubric items. Directories: `code/10_dreamlet_sn`, `code/12_voomLmFit/03_*` (carrier × ancestry interaction), `code/08_pseudoBulkDGE_sn/02_*`, `code/04_snRNA-seq/21_sn_pseudobulk_pca.R`, `code/18_LDSC`, `code/19_other_Oligo/01–07`, `code/20_NMF`, `code/21_Xenium`, `code/24_xenium_liana`, `code/22_Mediation`, `code/23_hdWGCNA`, `code/25_Seurat`, `code/26_NE_exploration`, `code/16_nuclear_counts` (Visium nuclei counts, used by step 29).
- Input: not recorded
- Output: not recorded
- Tool: not recorded
- Figure: none in preprint
- Parameters: not recorded (outside the benchmark)
- Seed: not recorded

## C. Results and conclusions
| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | Non-empty droplets and post-QC nuclei | 160,743 non-empty; 10,820 flagged doublets (6.7 %); 140,119 after per-sample QC; median 4,589/donor | 1–3 |
| R2 | Preliminary clustering and cluster QC | 44 clusters; 29 pass; 125,771 nuclei | 7–9 |
| R3 | Optimal clustering | k = 13, 23 clusters, max mean silhouette 0.049; 125,683 nuclei after dropping one Oligo cluster | 11–12 |
| R4 | Final cell populations | 122,004 nuclei; 38 subclusters in 8 broad types: Astro.1–5, Macro, Micro.1–5, Oligo.1–5, OPC.1–5, Vasc (PC, Endo, VLMC), Excit (8), Inhib (7); Astro and Oligo most abundant; ~53 vascular nuclei per donor | 13 |
| R5 | All subclusters broadly present | all 38 detected in ≥ 19 donors; 26 (68 %) in all donors; no subcluster specific to one carrier group | 13 |
| R6 | *APOE* expression highest in astrocytes (Astro.1); lower in microglia, macrophages, pericytes; no Astro/Micro/Oligo subcluster with high *SERPINA3*, *IL33*, *IL1B* | qualitative (Fig 2C, S29) | 13–14 |
| R7 | Differential proportions by carrier | E4+ show lower Oligo.1 and Oligo.2 frequency than E2+ (Fig S33); OPC.5 higher (Discussion) | 18 |
| R8 | Differential proportions by sex and age | Oligo.5 and Oligo.3 higher in females; Oligo.5 associated with age, no carrier interaction | 18 |
| R9 | Broad-type carrier DEGs (FDR < 0.05) | 364 total; Oligo 178 (163 up, 15 down), Astro 75 (62/13), Excit 72 (31/41), Inhib 22 (3/19), Macro 15, Micro 2; Vasc and OPC 0 (Table S11) | 20 |
| R10 | Broad-type genes named | *NPTXR* up in Astro, Oligo, Excit in E4+; Astro up *NETO1*, *PLPPR4* (synaptic membrane GO); Oligo up *ANXA1* (extracellular matrix GO), calcium channel genes; *CD69* largest fold change in Oligo; *PLP1*, *OPALIN* down in Inhib | 20, 23 |
| R11 | Fine-subcluster carrier DEGs concentrated in Oligo.3 | Oligo.3 1,022 (679 up, 343 down) of 1,245 total; next Oligo.5 54, Astro.2 58, Astro.3 23, Excit.L5.2 19, Micro.4 15, Inhib.Vip 14; Excit L2 subclusters 7 total; 35 subclusters tested | 20 |
| R12 | Oligo.3 down genes | myelination/oligodendrocyte differentiation: *PLP1*, *MAG*, *MAL*, *MBP*, *SOX10*, *OPALIN*, *MAPT* | 20, 23 |
| R13 | Oligo.3 up genes | *FOS*, *TLR2*, *STAT1*, *STAT4* (response to calcium ion; inflammation), *LRRK2* | 20, 23 |
| R14 | Astro.3 shares down DEGs and myelination GO terms with Oligo.3; *OPALIN* the most significant Astro.3 down gene; Micro.4 up DEGs share GO terms with Oligo.3 up | qualitative | 20, 23 |
| R15 | Oligo lineage ordering | Oligo.3 closest to OPC (OPC.5 transcriptionally closest); Oligo.1 and Oligo.2 most mature (*OPALIN*, *MOG*); Oligo.4 follows Oligo.3; Oligo.5 vascular-associated (*ARHGEF3*); Oligo.3 markers *LINGO2*, *GPM6A*, *KCNJ3* | 24, 14 |
| R16 | Ancestry-specific DE | 98 Astro DEGs in AA donors; *JUP* up in E4+ with AA–EA difference; *RIPK2* down in Vasc of EA only; Oligo.3 has AA- and EA-specific DEGs, some opposite in direction; EA E4+ up *SORBS1*, *ADRA1B*, *ATP1A2* (caveola); AA up genes in synaptic transmission and calcium transport, EA up in muscle development and extracellular matrix | 21, 23 |
| R17 | Sex-specific DE | 948 broad-type DEGs in males (mostly Oligo and Excit), 2 in females; Oligo.3 1,830 male DEGs, none in females; *PRKCH* and *ITPA3* trend in opposite directions in males and females (Fig S38F+I) | 22, 20a |
| R18 | Overlap with Grubman 2019 | Oligo.3 E4+ down DEGs enriched in Grubman AD-down Oligo DEGs (FDR < 0.05; shared *PLP1*, *OPALIN*); no enrichment for up sets; Grubman AD-down Oligo genes also enriched in Oligo.3 AA-specific down DEGs (Fig S47A); Oligo.3 correlates best with Grubman Oligo o4 (Fig S46B) | 25, 21, 25a |
| R19 | Overlap with Blanchard 2022 | Oligo.3 down enriched in Blanchard E3/E4 vs E3/E3 AD-down Oligo genes (*OPALIN*, *PLP1*); Oligo.3 up enriched in several Blanchard down sets (opposite) and in iPSC E4/E4 up genes; no cholesterol-gene change in Oligo.3; replicated down *PLP1*, *MAG*, *PLLP*, *OPALIN* | 25 |
| R20 | Recurrent LR interactions | neuronal pairs most common; Oligo.3 source of 115 and target of 111 recurrent LR pairs; frequent partner Excit.L2 and itself; 11 DEG-involved LR interactions, all with Oligo.3 | 26 |
| R21 | (Visium, not attemptable) 9 spatial domains; most carrier DEGs in Vasc~Sp9D8 (22 up, 8 down) and WM.uf~Sp9D7; *KLK6* down; myelination GO terms down | 27–28 |
| R23 | Analysed cohort after donor exclusion | 30 donors: 14 E2+, 16 E4+; 21 M, 9 F; 14 AA, 16 EA; age 30–68 | 17 |
| R24 | (Visium + sn, not attemptable) Spatial registration of subclusters | Excit.L2_5.1 and Excit.L2_5.2 map to both L2.3~Sp9D1 and L5~Sp9D3; all Inhib to Inhib~Sp9D9; Vasc to Vasc~Sp9D8; Astro to L1~Sp9D5; all Oligo to WM~Sp9D6; Macro/Micro weak to Vasc~Sp9D8, OPC weak to L1~Sp9D5; RCTD: Astro proportion higher in L1~Sp9D5; fine-resolution RCTD unreliable | 29 |
| R22 | (Visium + sn, not attemptable) MOFA factor 3 explains variance in WM~Sp9D6 and Oligo.3–5, Excit.L5.2; associated with E4+ (p = 0.014, FDR = 0.095) and negatively with pTau (FDR < 0.05) | 30 |
| C1 | *APOE* E4 carrier status in middle-aged neurotypical donors is associated with transcriptional differences that converge on one non-myelinating, OPC-proximal oligodendrocyte subpopulation (Oligo.3) | R11–R15 | 13, 20, 23, 24 |
| C2 | In E4 carriers Oligo.3 shows reduced myelination/differentiation genes and an immune-reactive profile, consistent with stalled maturation and fewer myelinating Oligo.1/Oligo.2 | R7, R12, R13, R15 | 18, 20, 23, 24 |
| C3 | Oligodendrocytes carry the most *APOE*-associated DEGs at broad-type resolution; few in microglia | R9 | 20 |
| C4 | The *APOE* effect differs by ancestry, with largely non-overlapping DEGs in AA and EA donors | R16 | 21 |
| C5 | The E4 oligodendrocyte myelination signature overlaps with AD-associated oligodendrocyte changes in published ERC and PFC data, but up-regulated genes do not match | R18, R19 | 25 |
| C6 | Because Oligo.3 expresses little *APOE*, the effect is likely indirect, possibly via astrocytes (Astro.3 shares the down signature) | R6, R14 | 13, 20 |

## D. Provenance
- PDF pages for methods: Materials and Methods, PDF pp. ~23–30 (paper.md lines 232–442); Results pp. 3–10; figure legends pp. 31–37. Text extraction was clean; no re-extraction needed.
- Traceability: no supplementary PDF was supplied; all parameters come from the main-text Methods or code. Parameters moved off the trunk: none. Branch-only parameters kept on their branch: LIANA settings (step 26) and Fisher overlap (step 25) are reached only from Fig S43 and Fig S46/S47; crumblr model (step 18) only from Fig S33/S34; sex model (step 22) only from Fig S38. The ancestry model (step 21) is a trunk step because Fig 4A and 4F show its results.
- Traceability review (ground-truth reviewer): every trunk parameter sourced from code was checked to come from the script that produces that trunk step's own output (the panel's own pipeline), not from a script reached only from a branch panel. No supplement text exists for this paper; the only supplementary-table-sourced trunk value is the six manual-knee samples (step 1), which the Methods sentence for that step points to (Table S5). Moves: none. Branch-only values kept on branches: rrvgo `threshold = 0.7` (step 23, Fig S36C-D/S42 only), Grubman subcluster correlation (step 25a, Fig S46B), ancestry-specific Fisher overlaps (step 25, Fig S47).
- Least certain trunk parameters: (1) reference annotation of the deposited GEO matrices (2020-A in paper, 2024-A in code; supplementary DE tables contain post-Ensembl-98 gene IDs, so the analysis followed 2024-A); (2) whether doublet-classified nuclei were removed (paper yes, code no; counts follow code); (3) cluster-QC cutoff rule (paper "median + 3 MAD", code median − 1 MAD for sum and detected) and the code-only donor-composition criterion; (4) `Anc_Afr` values (FLARE YRI proportion, Feb 2025 update) are needed as model covariates but are not in GEO.
- Supplementary files read: `supp_files_index.md` headers; SuppTable_06.csv (subcluster names, top MeanRatio markers), SuppTable_11.csv and SuppTable_13.csv (DEG counts per cluster, carrier contrast). Not read: SuppTable_03, _07, _17a (Visium/MOFA, out of scope).
- Code files read: `code/03_cellranger/01_cellranger.sh` (upstream), `code/04_snRNA-seq/README.md`, `01_get_droplet_scores.R`, `02_droplet_QC.R`, `03_GLM_PCA.R`, `05_harmony_correction.R`, `07_cluster_sn_prelim.R/.sh`, `08_sctype_prelim.R`, `09_cluster_QC.R`, `10_reprocess_quality_sn.R`, `11_cluster_sn.R/.sh`, `12_cluster_eval.R`, `13_sctype_final.R`, `15_cluster_update_sce.R`, `22_crumblr_sn.R`, `25_sn_cluster_subtype.R`, `27_sn_glia_check.R`, `28_subcluster_update_sce.R`, `29_…`, `30_…`, `32_…`, `34_…`, `38_sn_subcluster_reducedDims_OligoOPC.R`; `code/08_pseudoBulkDGE_sn/01_pseudobulk_data_sn.R`; `code/utils/sce_pseudobulk.R`, `clusterwise_voomLmFit.R`; `code/12_voomLmFit/01_…`, `04_…ancestry.R`, `05_…Sex.R`; `code/13_compile_DGE/02_GO_analysis.R`, `12_DE_enrichment.R`, `DE_gene_set_enrichment.R`; `code/17_cell_cell_comm/README.md`, `04_liana_mofa_run.py`, `10_LR_DEG_check.R`. Added by the reviewer: `code/04_snRNA-seq/20_sn_pseudobulk.R`, `35_sn_subcluster_marker_modeling.R` (Grubman correlation), `code/00_project_prep/04_ancestry_check.R`, `code/13_compile_DGE/04_DEG_boxplots.R`, `10_GO_analysis_contrast.R`, `12.5_DE_enrichment_contrast.R`, `code/utils/plot_DEG_express.R`, `code/05_spe_correct_cluster/05_BayesSpace.R` (seed only); SuppTable_11.csv gene-ID range (annotation check). Sample metadata CSVs under `processed-data/` (see code/SOURCES.md).
- Could not open or resolve: Supplementary Figures PDF (media-1) and the supplementary xlsx (Tables S1, S2, S5 etc.) were not supplied; R `sessionInfo` logs not checked out (versions taken from the paper); `sn_clusterQC_info.csv` and `sctype_final-NOTES.xlsx` (manual annotation decisions) not checked out; preprint-era commit not identifiable from a depth-1 clone.
