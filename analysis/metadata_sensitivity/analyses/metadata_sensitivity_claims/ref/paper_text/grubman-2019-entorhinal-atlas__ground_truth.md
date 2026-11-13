# Ground truth: Single-nucleus atlas of entorhinal cortex in Alzheimer's disease

Source: Grubman A, Chew G, Ouyang JF, et al. (2019) A single-cell atlas of entorhinal cortex from individuals with Alzheimer's disease reveals cell-type-specific gene expression regulation. Nature Neuroscience 22, 2087–2097. DOI 10.1038/s41593-019-0539-4. Code: none public for the authors' analysis ("available from the authors by reasonable request"). Two third-party tool repositories linked in the Methods were cloned for reference only: https://github.com/edroaldo/CellRouter at e6fabdd9ba9a64783311a228b97148c9800eff3b (pinned by paper by date, "as of 14 December 2018"; this is also the default-branch HEAD on 2026-11-10) and https://github.com/huangyh09/vireo-manual at 0e40ea542889d23d9d5c4c3b616c5016492c10a7 (default branch HEAD on 2026-11-10; not pinned by paper).

Because no author code exists, every step below comes from the paper text, figure legends, the Reporting Summary and the supplementary tables. Every parameter the text does not state is UNSPECIFIED; none is filled from a tool default. All sequencing data are from GEO GSE138852. Steps that also need data from elsewhere say so in their Input line.

Figure panel letters follow the Fig. 1 legend and the printed figure (b diagnosis, c individual, d cell type, e proportions, f marker heatmap, g cell-type GSEA, h DEG1–9 heatmap, i AD-versus-control GSEA). The Results text cites Fig. 1 with letters that are shifted relative to the legend (see section D).

## A. Workflow (decision level)

0. Input — the GEO GSE138852 count table: raw UMI counts, 13,214 nuclei by 10,850 genes, with a per-nucleus covariate table — state: cell-called, donor-demultiplexed, cross-donor doublets excluded, gene-filtered, cell-filtered (QC'd), carrying the authors' cell-type and subcluster labels; produced by the authors {trunk}
1. `[upstream]` Align reads and count UMIs per gene — Cell Ranger 2.1.1 `count` — a pre-mRNA reference built from the 10x GRCh38 1.2.0 reference, so that intronic reads from nuclei are counted {trunk}
2. `[upstream]` Separate the two donors pooled in each library and flag cross-donor doublets — cellSNP 0.1.6 then vireo 0.1.2 — genotype-free demultiplexing into two anonymous donors per library; cells with features of both donors are doublets, cells failing the criteria are unassigned {trunk}
3. `[upstream]` Exclude two of the eight libraries (AD7_AD8 and Ct7_Ct8) — judged from cell-type proportions per library — excluded for high neuronal proportion, leaving three AD and three control libraries {trunk}
4. `[upstream]` Filter genes — custom — drop genes with no counts; a gene counts as detected with two or more transcripts in at least ten cells; remove the detected post-mortem-interval-associated genes of Zhu et al. (2017) {trunk}
5. `[upstream]` Filter cells — custom — keep cells between the 5th and 95th percentile for both genes detected and UMIs, and with at most 10 % mitochondrial UMIs; 14,876 to 13,214 cells {trunk}
6. Normalise, find variable genes, scale — Seurat 2.3.4 — scale factor 10,000; `FindVariableGenes` with x.low.cutoff 0.0125, x.high.cutoff 3, y.cutoff 0.5; `ScaleData` to centre; no batch correction or integration across libraries {trunk}
7. Assign each cell a cell type by marker-set score — BRETIGEA 1.0.0 gene sets scored with Seurat `AddModuleScore` — highest of six scores wins; "hybrid" if the top two scores are within 20 % of the top score; "unidentified" if the score is at or below the 5th percentile for that cell type; cell types are assigned per cell, not per cluster {trunk}
8. Global embedding — Seurat PCA then UMAP — 19 principal components chosen at the elbow {trunk}
9. Subcluster within each cell type — Seurat `SubsetData`, re-normalise, re-scale, new variable genes, PCA, `FindClusters` — resolution 0.8 for every cell type; principal components per type chosen at the elbow (15 to 18 for the six cell types; 7 and 9 for unidentified and hybrid) {trunk}
10. Cell-type-specific genes — edgeR 3.20.8 quasi-likelihood F-test — one cell type against the average of the other seven groups by a contrast; cells are the observations; absolute log fold change > 0.5 and FDR < 0.01 {trunk}
11. Novel cell-type markers — set difference — cell-type DEGs with log fold change > 2 that are not in the BRETIGEA human marker lists {branch: Supplementary Table 2}
12. AD versus control within each cell type — edgeR 3.20.8 quasi-likelihood F-test — cells from AD libraries against cells from control libraries ("a priori" labels); cells are the observations; no donor or library term stated; absolute log fold change > 0.5 and FDR < 0.01 {trunk}
13. Group the AD-versus-control DEGs by their pattern across cell types — hierarchical clustering of log fold changes — DEGs with absolute log fold change > 1 and FDR < 0.01; nine groups, DEG1–DEG9 {trunk}
14. Label each subcluster AD, control or undetermined — custom rule — AD (or control) if more than 80 % of its cells come from AD (or control) libraries {trunk}
15. Subcluster-level differential expression — edgeR 3.20.8 quasi-likelihood F-test — three comparisons per cell type: AD-labelled against control-labelled subclusters; each subcluster against the average of the others; every pair of subclusters {trunk}
16. Gene set enrichment for every differential-expression comparison — fgsea 1.4.1 — 100,000 permutations; enrichment shown where FDR < 0.1 {trunk}
17. Individual-associated and sex-associated genes — edgeR 3.20.8 — within each of five cell types and within AD and control cells separately, because individual and sex are confounded with disease; endothelial cells omitted; each cell type's AD-versus-control DEGs (step 12) are then counted as also individual-associated, also sex-associated, or neither {branch: ED Fig. 5}
18. Variance explained by each covariate — scater 1.10.1 `getVarianceExplained` — on all genes differentially expressed between AD and control in any cell type {branch: ED Fig. 5}
19. Assemble AD GWAS genes — NHGRI-EBI GWAS Catalog download of 25 February 2019 — four AD traits, P ≤ 9 × 10^-6, "Reported Gene(s)", intergenic loci and duplicates removed; 980 genes {trunk}
20. Cell-type specificity of GWAS genes — EWCE method (Skene and Grant 2016) — ANOVA filter at P < 0.00001, specificity as the share of a gene's expression in each cell type; cell-type-specific if at or above the 99th percentile; 30 genes {trunk}
21. Compare the 30 cell-type-specific GWAS genes with bulk microarray AD studies — custom — overlap with Blalock et al. (hippocampus) and Tan et al. (neocortex) gene lists where the gene is also differentially expressed (FDR < 0.10) between AD-labelled and control-labelled subclusters; log fold changes scaled by the maximum absolute value {trunk}
22. Subcluster-specific GWAS hits — set overlap — subcluster-against-rest DEGs at FDR < 0.05 (no fold-change cut-off) intersected with the 980 GWAS genes; top three by absolute log fold change shown per subcluster {trunk}
23. Trajectories between subclusters and gene regulatory networks — CellRouter (repository state of 14 December 2018) — per cell type, from raw counts; k-nearest-neighbour graph with k = 10; paths from control subclusters to AD subclusters; genes correlated with path position by Spearman; networks built at z-score 1.65; GRN scores kept in the top and bottom deciles {trunk}
24. Prune networks and filter regulators — custom — drop targets that are not differentially expressed (FDR > 0.05); keep a network only if its targets score higher than the other DEGs of that transition by a one-sided Wilcoxon test; keep only regulators in the human transcription factor list of Lambert et al. (2018) {trunk}
25. Select and display networks — pheatmap 1.0.10, Cytoscape 3.5.1 with yFiles — up to the top five GRN scores per transition, inducer transcription factors only; networks shown are those with the highest average log fold change of their GWAS targets {trunk}
26. Functional annotation of networks — `moduleGO` from DGCA 1.0.1 with GOstats 2.44.0 — hypergeometric test, Benjamini–Hochberg correction, top five Gene Ontology terms per transition (TFEB networks) or per network {trunk}
27. Relate neuronal subclusters to published neuronal subtypes — RCA 2.0 projection onto Lake et al. (2016) subtype averages — Pearson correlation raised to the fourth power, z-scored; AD-versus-control differential expression in excitatory and inhibitory neurons {branch: ED Fig. 7 and 9b}
28. Compare astrocyte subclusters with published astrocyte signatures — module average expression — John Lin et al. (2017) five populations and Liddelow et al. (2017) pan-reactive, A1 and A2 sets, mouse genes mapped to human with biomaRt 2.34.2 {branch: ED Fig. 9a}
29. Compare cell-type AD-versus-control DEGs with Mathys et al. (2019) — hypergeometric test (`phyper`), VennDiagram 1.6.20, clusterProfiler 3.6.0 — overlap significance, direction concordance, Gene Ontology enrichment of shared and study-specific DEGs {branch: ED Fig. 3 and 4}

Tags: `[upstream]` for a step done before the code's input existed, by whoever produced that input; `[code-only]` for a step in the code but not the paper; `[paper-only]` for the reverse; `[supplement-only]` for a step described only in the supplement; `[branch-only]` for a branch split out from a trunk step because its parameters differ. Every line ends with `{trunk}` or `{branch: <terminal figure>}`. Here "input" is the GEO deposit, since there is no code; steps 1 to 5 were done by the authors before the deposited table existed. No step is tagged `[code-only]` or `[paper-only]` because there is no author code to compare with. The R shiny web application (shiny 1.1.0, adsn.ddnetbio.com) is a delivery vehicle, not an analysis step, and has no entry.

## B. Full parameter record

### Step 0: Input
- Loaded by: no author code is public. The paper's own analysis starts from the Cell Ranger output of step 1. For this benchmark the input is the GEO GSE138852 deposit.
- Object: one dense CSV of raw integer UMI counts for all six libraries combined (13,214 nuclei by 10,850 genes) and one covariates CSV with per-nucleus disease group (AD or control), cell-type label (six major types plus the two residual classes) and subcluster label (43 subclusters). No normalised matrix. Source: /home/claude/cdc/data_readme.md row for GSE138852, from inspection of the downloaded files.
- Already done to it:
  - Alignment and UMI counting against a pre-mRNA GRCh38 reference, Cell Ranger cell calling (authors; paper §Methods "Mapping single-nuclei reads").
  - Exclusion of two libraries (authors; paper §Methods "Nuclei isolation", ED Fig. 2a).
  - Donor demultiplexing and exclusion of cross-donor doublets (authors; paper §Methods "Mapping single-nuclei reads"; Results "filtering and quality control (in which doublets were excluded)"). Per-nucleus donor identity is not listed among the deposited covariates in data_readme.md.
  - Gene filtering and removal of post-mortem-interval genes (authors; paper §Methods "Quality control for the expression matrix"). The dimensions 13,214 by 10,850 equal the paper's "resulting filtered matrix".
  - Cell filtering on genes detected, UMIs and mitochondrial fraction (authors; same section).
  - Cell-type and subcluster labelling (authors; steps 7 and 9). These are results, not inputs.
- Not yet done to it: normalisation, variable-gene selection, scaling, dimensionality reduction, any differential expression.
- Evidence: the matrix dimensions in data_readme.md match the post-QC dimensions in paper §Methods exactly; data_readme.md describes the deposit as "gene-filtered" with raw counts and no normalised matrix. Whether cells that vireo left unassigned are present is implied by Fig. 1c, which has "AD-un" and "Ct-un" classes; whether any vireo doublet remains is UNSPECIFIED.

### Step 1: Read alignment and counting `[upstream]`
- Tool: Cell Ranger 2.1.1, `cellranger count` (version source: Reporting Summary, PDF p. 25; the Methods give no version)
- Figure: none (feeds steps 2 and 4)
- Path: trunk
- Input: FASTQ files of the eight 10x libraries (GSE138852 holds the six retained libraries; raw reads are not part of the processed deposit)
- Output: "raw expression matrix" of 33,694 genes and 14,876 cells (paper §Methods)
- Parameters:
  - reference = pre-mRNA reference made from the 10x Genomics GRCh38 1.2.0 reference following the 10x "advanced/references" instructions (paper §Methods)
  - expected cells / forced cell number = UNSPECIFIED
  - chemistry = UNSPECIFIED (the kit is Single Cell 3′ v2)
  - filtered or unfiltered barcode matrix taken forward = UNSPECIFIED ("Cellranger count was used to obtain raw counts")
  - how the libraries were combined (aggregation tool, depth equalisation) = UNSPECIFIED
  - whether 14,876 counts six or eight libraries = UNSPECIFIED (Results: "We sampled 14,876 cells" in the sentence about six plus six donors)
- Model / reference: GRCh38 1.2.0 (10x Genomics), pre-mRNA (paper §Methods)
- Seed: not applicable

### Step 2: Donor demultiplexing `[upstream]`
- Tool: cellSNP 0.1.6 and vireo 0.1.2 (version source: paper §Methods and Reporting Summary); pipeline as documented at code/vireo-manual (analysis/about.Rmd, analysis/examples.Rmd)
- Figure: Fig. 1c, Fig. 1e (individual labels); feeds steps 17 and 18
- Path: trunk
- Input: per-library alignments from step 1
- Output: for each cell, donor 1 or donor 2 of its library, "doublet", or "unassigned". Vireo separates the two donors but cannot say which clinical donor is which.
- Parameters:
  - cellSNP minimum allele frequency = 0.1 (paper §Methods)
  - cellSNP minimum UMIs = 20 (paper §Methods)
  - reference variant list = pre-compiled 1000 Genomes SNP list from the vireo authors (sourceforge cellsnp/files/SNPlist), GRCh38 build, chromosomes 1–22 and X, minimum allele frequency 0.05 (paper §Methods)
  - number of donors = 2 per library (paper §Methods)
  - vireo assignment thresholds (posterior probability for assignment, doublet probability) = UNSPECIFIED
  - whether unassigned cells were kept = kept, shown as "AD-un" and "Ct-un" in Fig. 1c (figure legend)
  - at which point doublets were removed = UNSPECIFIED (Results say doublets were excluded during filtering and quality control; the QC subsection of the Methods does not mention them)
- Model / reference: none (no donor genotypes)
- Seed: UNSPECIFIED

### Step 3: Library exclusion `[upstream]`
- Tool: none named; cell-type proportions per library (ED Fig. 2a), presumably from the scoring of step 7 applied to all eight libraries (UNSPECIFIED)
- Figure: ED Fig. 2a
- Path: trunk
- Input: eight libraries
- Output: six libraries (AD1_AD2, AD3_AD4, AD5_AD6, Ct1_Ct2, Ct3_Ct4, Ct5_Ct6)
- Parameters:
  - criterion = "high neuronal enrichment ... possibly indicating neuronal contamination or technical artefacts" (paper §Methods)
  - numeric threshold = UNSPECIFIED (ED Fig. 2a shows AD7_AD8 and Ct7_Ct8 with roughly a third and three fifths neurons, against under about 10 % in the others; read from the figure)
  - excluded libraries = AD7_AD8 and Ct7_Ct8 (inferred: retained individuals are labelled AD1–6 and Ct1–6, and ED Fig. 2a shows these two as neuron-rich; the text does not name them)
  - order relative to steps 4 and 5 = UNSPECIFIED
  - comparison with other studies = ED Fig. 2a also plots, beside the eight libraries, the cell-type proportions reported by two other single-nucleus studies (refs 24 and 52 of the paper, Lake et al. 2016 and Habib et al. 2017), by sequencing library where available (ED Fig. 2a legend); how those proportions were obtained = UNSPECIFIED
- Seed: not applicable

### Step 4: Gene filtering `[upstream]`
- Tool: UNSPECIFIED (custom R implied)
- Figure: none (feeds step 6)
- Path: trunk
- Input: 33,694 genes by 14,876 cells
- Output: 10,850 genes
- Parameters:
  - remove genes with zero counts in all cells (paper §Methods)
  - detection rule = two or more transcripts in at least ten cells (paper §Methods; the sentence defines "detected" and the reduction to 10,850 genes implies undetected genes were dropped)
  - remove post-mortem-interval genes = the 100 PMI-associated genes defined for cerebral cortex by Zhu et al. (2017) that were detected in the data (paper §Methods); how many of the 100 were detected = UNSPECIFIED
  - whether the detection rule was applied before or after cell filtering = UNSPECIFIED
- Model / reference: Zhu et al. 2017, Sci. Rep. 7, 5435, cerebral cortex PMI gene list
- Seed: not applicable

### Step 5: Cell filtering `[upstream]`
- Tool: UNSPECIFIED (custom R or Seurat implied)
- Figure: ED Fig. 2b,c show UMI and gene distributions after filtering
- Path: trunk
- Input: 14,876 cells
- Output: 13,214 cells, median 646 detected genes per cell (Results)
- Parameters:
  - number of genes detected: discard cells below the 5th or above the 95th percentile (paper §Methods; Reporting Summary)
  - number of UMIs: discard cells below the 5th or above the 95th percentile (paper §Methods; Reporting Summary)
  - mitochondrial UMI fraction: discard cells above 10 % (paper §Methods)
  - percentiles computed over all cells pooled or per library = UNSPECIFIED
  - a separate expression-based doublet-detection tool = none stated
- Seed: not applicable

### Step 6: Normalisation, variable genes, scaling
- Tool: Seurat 2.3.4 (version source: Reporting Summary; Methods cite Butler et al. 2018)
- Figure: none (feeds steps 7, 8, 9)
- Path: trunk
- Input: raw counts, 10,850 genes by 13,214 cells (GSE138852)
- Output: normalised and centred expression; variable gene list
- Parameters:
  - normalisation scale factor = 10,000 (paper §Methods)
  - normalisation method = UNSPECIFIED ("as recommended by the Seurat pipeline")
  - `FindVariableGenes` x.low.cutoff = 0.0125 (paper §Methods)
  - `FindVariableGenes` x.high.cutoff = 3 (paper §Methods)
  - `FindVariableGenes` y.cutoff = 0.5 (paper §Methods)
  - `FindVariableGenes` mean and dispersion functions = UNSPECIFIED
  - number of variable genes obtained = UNSPECIFIED
  - `ScaleData` = "used to center the gene expression" (paper §Methods); variables regressed = UNSPECIFIED (none stated)
  - batch correction or integration across libraries or donors = none stated anywhere in the paper
- Seed: not applicable

### Step 7: Cell-type identification
- Tool: BRETIGEA 1.0.0 marker gene sets (McKenzie et al. 2018) and Seurat 2.3.4 `AddModuleScore` (versions: Reporting Summary)
- Figure: Fig. 1d, Fig. 1e; ED Fig. 2b–e
- Path: trunk
- Input: normalised expression from step 6
- Output: one label per cell: microglia, astrocyte, neuron, oligodendrocyte, OPC, endothelial, hybrid or unidentified, plus the two highest scores
- Parameters:
  - gene sets = BRETIGEA sets for six cell types: neurons, astrocytes, oligodendrocytes, microglia, OPCs, endothelial cells (paper §Methods)
  - species of the marker sets = human for the novel-marker overlap of step 11 (paper §Methods "Obtaining novel cell type markers"); for scoring, UNSPECIFIED in the text
  - markers per set = UNSPECIFIED in the text; ED Fig. 2e (UpSet plot of the BRETIGEA markers) shows set sizes of 1,000 per cell type with exclusive intersections of 1,000, 1,000, 1,000, 998 and 935 and shared intersections of 433, 65 and 2
  - `AddModuleScore` control-set size, number of bins, seed = UNSPECIFIED
  - first rule: assign the cell type with the highest of the six scores (paper §Methods)
  - hybrid rule: (x1 − x2) / x1 < 0.2, where x1 is the highest and x2 the second-highest score (paper §Methods, displayed equation)
  - second rule: z-score transform of the score distribution for each cell type; cells with score at or below the 5th percentile for that cell type are relabelled unidentified (paper §Methods)
  - population over which the 5th percentile is taken (cells assigned to that type, or all cells) = UNSPECIFIED (unidentified cells are 7.0 % of all cells, so it is not simply the lowest 5 % of all cells)
  - precedence when a cell meets both the hybrid and the unidentified rule = UNSPECIFIED
  - normality of score distributions = assumed, not tested (paper §Methods); distributions shown in Supplementary Fig. 1, not supplied
  - hybrid and unidentified cells = retained and analysed as two further groups (Results)
  - hybrid-cell summary = for hybrid cells, the pair of the two highest-scoring cell types is tallied, separately for AD and control libraries (ED Fig. 2d legend); histograms of UMIs and of detected genes are drawn for all eight groups (ED Fig. 2b,c legends)
  - cluster-level annotation = not used; labels are per cell (paper §Methods)
- Model / reference: BRETIGEA 1.0.0 marker sets, built from Zeisel et al. 2015 and Darmanis et al. 2015 among others (paper §Methods)
- Seed: UNSPECIFIED

### Step 8: Global PCA and UMAP
- Tool: Seurat 2.3.4 (PCA, UMAP) (version source: Reporting Summary); UMAP implementation = UNSPECIFIED
- Figure: Fig. 1b–d, Fig. 2a–h
- Path: trunk
- Input: scaled variable-gene expression from step 6
- Output: two-dimensional embedding of 13,214 cells
- Parameters:
  - number of principal components = 19 for the global dataset (paper §Methods)
  - selection of the number = elbow of the variance-explained plot (paper §Methods)
  - UMAP neighbours, minimum distance, metric = UNSPECIFIED
  - global clustering = none described; the global embedding is coloured by per-cell labels
- Seed: UNSPECIFIED

### Step 9: Per-cell-type subclustering
- Tool: Seurat 2.3.4 `SubsetData`, normalisation, `FindVariableGenes`, `ScaleData`, PCA, UMAP, `FindClusters` (version source: Reporting Summary)
- Figure: Fig. 2a–h (location on the global UMAP), Fig. 3a,e,i, ED Fig. 8a,e,i
- Path: trunk
- Input: cells of each of the eight groups from step 7
- Output: subcluster label per cell: microglia m1–m5, astrocytes a1–a8, neurons n1–n6, oligodendrocytes o1–o6, OPCs O1–O4, endothelial e1–e2, unidentified u1–u7, hybrid h1–h5
- Parameters:
  - re-processing = each cell type "underwent the same procedure of normalization, scaling, and finding of variable genes" as step 6 (paper §Methods)
  - principal components: microglia 15, astrocytes 16, neurons 15, oligodendrocytes 15, OPCs 16, endothelial cells 18, unidentified 7, hybrid 9 (paper §Methods), chosen at the elbow
  - `FindClusters` resolution = 0.8 for every cell type (paper §Methods)
  - `FindClusters` neighbours (k), algorithm, number of starts = UNSPECIFIED
  - UMAP parameters = UNSPECIFIED
  - batch correction within cell type = none stated
- Seed: UNSPECIFIED

### Step 10: Cell-type-specific genes
- Tool: edgeR 3.20.8, empirical Bayes quasi-likelihood F-test, `glmQLFTest` (paper §Methods)
- Figure: Fig. 1f (marker heatmap); Fig. 1g through step 16; Supplementary Table 2 through step 11
- Path: trunk
- Input: raw counts of all 13,214 cells with the eight group labels of step 7
- Output: per cell type, log fold change, F, P and FDR per gene
- Parameters:
  - comparison = the cell type of interest against the average of the other seven groups, including unidentified and hybrid: `contrast = c(1, −1/7, −1/7, −1/7, −1/7, −1/7, −1/7, −1/7)` (paper §Methods)
  - unit of observation = single cells (implied by the group contrast over cell labels and by "between cells"; no aggregation to donor or library is described)
  - design matrix = UNSPECIFIED (the contrast implies a no-intercept model with one coefficient per group); covariates = none stated
  - library-size normalisation method, dispersion estimation options, gene pre-filter = UNSPECIFIED
  - significance = absolute log fold change > 0.5 and FDR < 0.01 (paper §Methods)
  - multiple-testing correction = UNSPECIFIED (branch step 11 uses Benjamini–Hochberg, Supplementary Table 2 legend; not shown to apply here. The Methods say only "FDR")
  - genes shown in Fig. 1f = selection rule UNSPECIFIED
- Seed: not applicable
- Discrepancy: the same Methods paragraph first says "the average of the remaining five other cell types" and then gives a seven-group contrast "including unidentified and hybrid cells"; the novel-marker paragraph also says "all seven other cell types". The supplementary table follows the seven-group version.

### Step 11: Novel cell-type markers
- Tool: set operations on step 10 output
- Figure: Supplementary Table 2
- Path: branch(Supplementary Table 2)
- Input: step 10 DEGs; BRETIGEA human marker lists
- Output: 91 genes in Supplementary Table 2 (microglia 27, astrocytes 7, neurons 7, oligodendrocytes 3, OPCs 30, endothelial 17; counted from the table)
- Parameters:
  - log fold change > 2 (paper §Methods and table legend)
  - FDR < 0.05 (paper §Methods) or < 0.01 (Supplementary Table 2 legend)
  - novel = not in the human marker genes from BRETIGEA (paper §Methods)
  - multiple-testing correction = Benjamini–Hochberg (Supplementary Table 2 legend)
- Seed: not applicable
- Discrepancy: Methods say FDR < 0.05, the table legend says FDR < 0.01. The largest FDR in the table is about 2 × 10^-40, so the table is consistent with either.

### Step 12: AD versus control within each cell type
- Tool: edgeR 3.20.8, empirical Bayes quasi-likelihood F-test (paper §Methods)
- Figure: Fig. 1h through step 13; Fig. 1i through step 16; ED Fig. 5b,c denominators; ED Fig. 6; Supplementary Tables 3 and 6
- Path: trunk
- Input: raw counts of the cells of each cell type; disease label from the library ("a priori" AD or control)
- Output: per cell type, log fold change and FDR per gene, AD relative to control
- Parameters:
  - comparison = cells from AD libraries against cells from control libraries, for each cell type (paper §Methods)
  - unit of observation = single cells (implied; no pseudobulk described)
  - design matrix and covariates = UNSPECIFIED; no donor, library or sex term is stated
  - library-size normalisation, dispersion options, gene pre-filter = UNSPECIFIED
  - significance = absolute log fold change > 0.5 and FDR < 0.01 (paper §Methods)
  - multiple-testing correction = UNSPECIFIED (branch steps 17 and 29 use Benjamini–Hochberg: Supplementary Table 6 legend, which restates the 0.5 and 0.01 cut-offs for this comparison, and paper §Methods "Comparison with Mathys et al."; not shown to apply here. The Methods say only "FDR")
  - cell types tested = eight groups appear in Fig. 1h,i; Supplementary Table 6 reports five (endothelial, hybrid and unidentified cells have too few cells for the individual and sex analyses)
- Seed: not applicable

### Step 13: Clustering of AD-versus-control DEGs into DEG1–DEG9
- Tool: hierarchical clustering; package UNSPECIFIED (pheatmap 1.0.10, gplots 3.0.1, flashClust 1.1.2 and WGCNA 1.6.1 are all in the Reporting Summary software list)
- Figure: Fig. 1h; ED Fig. 6a–i (top 15 genes per group as bubble plots)
- Path: trunk
- Input: matrix of AD-versus-control log fold changes, genes by eight cell-type groups
- Output: nine gene groups, DEG1–DEG9
- Parameters:
  - genes included = absolute log fold change > 1 and FDR < 0.01 between AD and control (Fig. 1h legend); in how many cell types the gene must pass = UNSPECIFIED
  - distance, linkage = UNSPECIFIED
  - rule for cutting the tree into nine groups = UNSPECIFIED
  - ED Fig. 6 = top 15 DEGs per group, ranking rule UNSPECIFIED
- Seed: not applicable
- Discrepancy: the Methods give absolute log fold change > 0.5 as the DEG threshold; the Fig. 1h legend uses > 1. The heatmap follows the legend.

### Step 14: Subcluster designation
- Tool: custom rule
- Figure: Fig. 3b,f,j, ED Fig. 8b,f,j (composition bars); Fig. 4b–g and Fig. 5a colour bars
- Path: trunk
- Input: subcluster labels from step 9; disease label per cell
- Output: each subcluster labelled AD, control or undetermined
- Parameters:
  - AD if more than 80 % of cells are from AD libraries; control if more than 80 % are from control libraries; otherwise undetermined (paper §Methods; Fig. 4 legend)
- Seed: not applicable

### Step 15: Subcluster-level differential expression
- Tool: edgeR 3.20.8, empirical Bayes quasi-likelihood F-test (paper §Methods; Fig. 4 legend)
- Figure: (a) Fig. 4a right panels through step 21; (b) Fig. 3c,g,k, ED Fig. 8c,g,k, Fig. 4b–g and Supplementary Table 9 through step 22, Fig. 3d,h,l through step 16; (c) feeds steps 24 and 25
- Path: trunk
- Input: raw counts of the cells of each cell type with subcluster labels and step 14 designations
- Output: three sets of results per cell type
- Parameters:
  - (a) AD-designated subclusters against control-designated subclusters, per cell type ("subcluster-driven" AD versus control) (paper §Methods)
  - (b) each subcluster against the average of the remaining subclusters of the same cell type (paper §Methods)
  - (c) every pair of subclusters of the same cell type (paper §Methods)
  - general significance = absolute log fold change > 0.5 and FDR < 0.01 (paper §Methods, stated for all comparisons)
  - significance used for GWAS overlaps and Fig. 4b–g = FDR < 0.05, no fold-change cut-off (Fig. 4 legend; Supplementary Table 9 legend)
  - significance used for Fig. 4a right = FDR < 0.10 (paper §Methods "Comparison of single-cell data to bulk")
  - Fig. 3c,g,k and ED Fig. 8c,g,k = top eight genes per subcluster ordered by log fold change, hierarchical clustering of the heatmap (Fig. 3 legend); clustering settings UNSPECIFIED
  - multiple-testing correction = Benjamini–Hochberg for comparison (b) (Supplementary Table 9 legend, which the Results cite together with Fig. 4b–g); for comparisons (a) and (c) UNSPECIFIED
  - design, normalisation, dispersion options = UNSPECIFIED
- Seed: not applicable

### Step 16: Gene set enrichment analysis
- Tool: fgsea 1.4.1 (paper §Methods; Reporting Summary)
- Figure: Fig. 1g (cell-type-specific), Fig. 1i (AD versus control), Fig. 3d,h,l and ED Fig. 8d,h,l (subcluster-specific), Supplementary Table 7
- Path: trunk
- Input: gene-level results of steps 10, 12 and 15
- Output: normalised enrichment score, P and adjusted P per gene set per comparison
- Parameters:
  - permutations = 100,000 (paper §Methods; Supplementary Table 7 legend)
  - gene ranking statistic = UNSPECIFIED
  - gene set collection = UNSPECIFIED in the Methods; Supplementary Table 7 names "KEGG_ALZHEIMERS_DISEASE" (165 genes, hsa05010), and the figure rows mix Gene Ontology terms with KEGG pathways
  - minimum and maximum gene set size = UNSPECIFIED
  - multiple-testing correction = Benjamini–Hochberg for the subcluster-level enrichment (Supplementary Table 7 legend, which the Results cite for the n6 finding); for Fig. 1g and Fig. 1i UNSPECIFIED (the legends say only "FDR")
  - display threshold = FDR < 0.1 (Fig. 1 and Fig. 3 legends)
  - choice of the gene sets shown in the figures = "selected gene ontologies" (Fig. 3 legend); rule UNSPECIFIED
- Seed: UNSPECIFIED

### Step 17: Individual-associated and sex-associated genes
- Tool: edgeR 3.20.8, quasi-likelihood F-test (paper §Methods; Supplementary Tables 4 and 5 legends)
- Figure: ED Fig. 5b,c; Supplementary Tables 4a–f, 5a–f, 6
- Path: branch(ED Fig. 5)
- Input: raw counts per cell type, split into AD cells and control cells; donor identity from step 2; sex from the donor table. Not reproducible from the processed GSE138852 tables, which list no per-cell donor identity.
- Output: ten gene sets for individual and ten for sex (five cell types by two conditions)
- Parameters:
  - cell types = microglia, astrocytes, neurons, oligodendrocytes, OPCs; endothelial cells omitted for low numbers (paper §Methods)
  - split = AD cells and control cells analysed separately because individual and sex are confounded with disease (paper §Methods)
  - sex = cells from male against cells from female individuals; positive log fold change means higher in females (Supplementary Table 5 legend)
  - individual = the individual of interest against the average expression of the remaining individuals (paper §Methods)
  - significance = absolute log fold change > 0.5 and FDR < 0.01 (paper §Methods), Benjamini–Hochberg
  - overlap with disease DEGs = for each of the five cell types, the step 12 AD-versus-control DEGs are counted as also individual-associated or not, also sex-associated or not, and associated with neither (ED Fig. 5b,c legend; Supplementary Table 6 column headings)
  - which individual-associated and sex-associated sets are pooled for that overlap (the AD-cell set, the control-cell set or their union; all individuals or any) = UNSPECIFIED
  - handling of cells unassigned to a donor = UNSPECIFIED (per-individual cell counts in Supplementary Table 4f sum to fewer cells than the per-sex counts in Supplementary Table 5f, so unassigned cells appear to be left out of the individual analysis only)
- Seed: not applicable
- Discrepancy: the Supplementary Table 4 legend says "log fold change > 0.5" without "absolute"; the Methods say absolute. Tables 4a–e contain genes of both signs with a smallest absolute value of 0.5, so the tables follow the Methods.

### Step 18: Variance explained by covariates
- Tool: scater 1.10.1, `getVarianceExplained` (paper §Methods; Reporting Summary); SingleCellExperiment 1.0.0
- Figure: ED Fig. 5a
- Path: branch(ED Fig. 5)
- Input: expression of all genes differentially expressed between AD and control in any major cell type (step 12); per-cell covariates. Needs donor identity, so not reproducible in full from the processed GSE138852 tables.
- Output: percentage of variance explained per gene per covariate
- Parameters:
  - covariates = cell type, individual, AD versus control, number of detected genes, number of total UMIs, sex (paper §Methods)
  - expression values used (normalisation) = UNSPECIFIED
- Seed: not applicable

### Step 19: AD GWAS gene list
- Tool: download from the NHGRI-EBI GWAS Catalog (Buniello et al. 2019) on 25 February 2019 (paper §Methods)
- Figure: Supplementary Table 8a–d; feeds Fig. 4 and Fig. 5b
- Path: trunk
- Input: external, not in GSE138852: GWAS Catalog associations for "Alzheimer's Disease" (EFO-0000249), "Alzheimer's Disease Biomarker Measurements" (EFO-0006514), "Late-Onset Alzheimer's Disease" (EFO-1001870) and "Alzheimer's Disease Neuropathologic Change" (EFO-0006801)
- Output: 980 GWAS-reported genes (Supplementary Table 8 lists 492, 607, 64 and 16 distinct genes for the four traits; union 980, counted from the table)
- Parameters:
  - remove gene duplicates and loci in intergenic regions (paper §Methods)
  - significance = P ≤ 9 × 10^-6 (paper §Methods)
  - gene assignment = the catalogue's "Reported Gene(s)" field (paper §Methods)
- Seed: not applicable

### Step 20: Cell-type specificity of GWAS genes
- Tool: EWCE method of Skene and Grant (2016), function `generate.celltype.data`; EWCE version UNSPECIFIED (EWCE is not in the Reporting Summary software list)
- Figure: Fig. 4a left
- Path: trunk
- Input: single-nucleus expression with cell-type labels (GSE138852); 980 GWAS genes (step 19, external)
- Output: specificity score per gene per cell type; 30 cell-type-specific GWAS genes
- Parameters:
  - ANOVA filter = remove genes whose expression does not vary across cell types, F-statistic P threshold 0.00001, stated by the authors to be the EWCE package default (paper §Methods)
  - specificity = proportion of a gene's expression found in each cell type (Results; paper §Methods)
  - cell-type-specific = specificity score at or above the 99th percentile of the specificity distribution across all cell types over all GWAS genes (paper §Methods; Fig. 4 legend ">99th percentile")
  - cell-type levels used (six, or eight with hybrid and unidentified) = UNSPECIFIED (Fig. 4a shows six)
  - expression values supplied (raw or normalised) = UNSPECIFIED; Fig. 4a plots average log2(CPM)
- Seed: UNSPECIFIED

### Step 21: Comparison with bulk microarray AD studies
- Tool: custom overlap
- Figure: Fig. 4a right four panels
- Path: trunk
- Input: the 30 genes of step 20; step 15(a) results (GSE138852); external, not in GSE138852: the hippocampal gene list of Blalock et al. (2011) and the neocortical DEGs of Tan et al. (2010)
- Output: genes changed in bulk and in a cell type, with normalised log fold changes
- Parameters:
  - Blalock list: "UP" genes given log fold change +1, "DOWN" genes −1 (paper §Methods)
  - Tan list: DEGs at FDR < 0.10 (paper §Methods)
  - single-nucleus criterion: differentially expressed between subcluster-driven AD and control clusters at FDR < 0.10 (paper §Methods)
  - normalisation: log fold changes divided by the maximum absolute log fold change within each dataset (paper §Methods)
- Seed: not applicable

### Step 22: Subcluster-specific GWAS hits
- Tool: custom overlap
- Figure: Fig. 4b–g; Supplementary Table 9
- Path: trunk
- Input: step 15(b) results (GSE138852); 980 GWAS genes (step 19, external)
- Output: GWAS genes differentially expressed per subcluster (Supplementary Table 9: 2,759 gene-by-subcluster rows, of which 2,231 are in the six cell types, 298 in unidentified and 230 in hybrid subclusters; counted from the table)
- Parameters:
  - DEG criterion = FDR < 0.05 between each subcluster and the other subclusters of the cell type (paper §Methods; table legend)
  - shown in Fig. 4b–g = up to the top three genes by absolute log fold change per subcluster (paper §Methods; Fig. 4 legend)
- Seed: not applicable

### Step 23: Trajectories and gene regulatory networks
- Tool: CellRouter, repository state of 14 December 2018 (paper §Methods; Reporting Summary); code/CellRouter at e6fabdd, functions in code/CellRouter/CellRouter_Class.R; igraph 1.2.2
- Figure: Fig. 5a; feeds Fig. 5b,c, ED Fig. 9c and ED Fig. 10
- Path: trunk
- Input: raw counts per cell type with subcluster labels (GSE138852)
- Output: for each transition from a control subcluster to an AD subcluster, genes correlated with the trajectory, transcription-factor-centred networks and a GRN score per transcription factor
- Parameters:
  - run separately for each cell type, from raw counts (paper §Methods)
  - normalisation = CellRouter built-in (paper §Methods); the pinned code divides by library size, multiplies by 10,000 and applies log1p (code/CellRouter/CellRouter_Class.R:347–358)
  - scaling, PCA = CellRouter `scaleData`, `computePCA` (paper §Methods); arguments UNSPECIFIED (tool defaults are genes.use = NULL, scale.max = 10, vars.regress = NULL at code/CellRouter/CellRouter_Class.R:194 and genes.use = NULL at code/CellRouter/CellRouter_Class.R:246; `num.pcs` has no default)
  - t-SNE = perplexity 20, 1,000 iterations (paper §Methods; these map to the `perplexity` and `max_iter` arguments of `computeTSNE` at code/CellRouter/CellRouter_Class.R:283, mapping inferred; both differ from the function's defaults, so they are the authors' settings)
  - `buildKNN` = k = 10, Jaccard similarity, number of principal components per cell type as in step 9 (paper §Methods; arguments `k`, `sim.type`, `num.pcs` at code/CellRouter/CellRouter_Class.R:561)
  - `findPaths` = from one subcluster to another (paper §Methods); the `method` argument = UNSPECIFIED (no default; at code/CellRouter/CellRouter_Class.R:1492–1509 the values "euclidean", "maximum", "manhattan", "canberra" and "binary" pick source and target cells by distance in the reduced-dimension space, and any other value by shortest-path distance on the KNN graph)
  - transitions = control-designated to AD-designated subclusters of the same cell type (Fig. 5a column labels; Results)
  - `processTrajectories` = ranked by minimising path cost; minimum number of cells in a trajectory 2, neighbours 3 (paper §Methods; these map to the `path.rank`, `num.cells` and `neighs` arguments at code/CellRouter/CellRouter_Class.R:1589; `path.rank = "path_cost"` is the only value that sorts paths by ascending cost, code/CellRouter/CellRouter_Class.R:1603–1604, mapping inferred); the `genes` argument = UNSPECIFIED
  - `correlationPseudotime` = Spearman (paper §Methods; the `type` argument at code/CellRouter/CellRouter_Class.R:2358)
  - genes kept for networks = top 75th percentile (positively correlated) and bottom 25th percentile (negatively correlated) (paper §Methods; the matching function is `topGenes(max.quantile, min.quantile)` at code/CellRouter/CellRouter_Class.R:2404, mapping inferred)
  - `smoothDynamics`, `clusterGenesPseudotime` = run (paper §Methods); number of clusters UNSPECIFIED (`num.clusters` has no default, code/CellRouter/CellRouter_Class.R:2261)
  - `buildGRN` = z-score threshold 1.65, species "Hs" (paper §Methods; arguments `zscore` and `species` at code/CellRouter/CellRouter_Class.R:1078); gene universe UNSPECIFIED (tool default is genes.use = NULL, which takes every gene in the normalised matrix, code/CellRouter/CellRouter_Class.R:1078–1083)
  - GRN scores = only the top 90th and bottom 10th percentile kept (paper §Methods; the matching arguments are `q.up` and `q.down` of `grnscores` at code/CellRouter/CellRouter_Class.R:1957, mapping inferred); `direction` = UNSPECIFIED (no default); `dir.targets` = UNSPECIFIED (tool default is 'up')
- Model / reference: CellRouter's built-in human transcription factor list (`find_tfs(species)`, called from `buildGRN` at code/CellRouter/CellRouter_Class.R:1086)
- Seed: UNSPECIFIED (tool default is seed = 1 for `computePCA`, code/CellRouter/CellRouter_Class.R:246, and seed = 7 for `computeTSNE`, code/CellRouter/CellRouter_Class.R:283)

### Step 24: Network pruning and regulator filtering
- Tool: custom R; Wilcoxon test
- Figure: none directly (feeds steps 25 and 26; Fig. 5a legend notes transitions lost at this step)
- Path: trunk
- Input: networks from step 23; step 15(c) differential expression for the matching pair of subclusters
- Output: pruned networks; some transitions (for example m4 to m2 and m5 to m2) have none left
- Parameters:
  - remove downstream targets that are not differentially expressed (FDR > 0.05) (paper §Methods)
  - gene score = absolute log2 fold change × −log10(FDR) (paper §Methods)
  - keep a network only if its targets' gene scores are significantly higher than those of all other DEGs of that transition, one-sided Wilcoxon non-parametric test (paper §Methods)
  - P threshold and multiple-testing correction for that test = UNSPECIFIED
  - transcription factors must be in the human transcription factor list of Lambert et al. (2018) (paper §Methods)
- Model / reference: Lambert et al. 2018, Cell, "The human transcription factors"
- Seed: not applicable
- Discrepancy: the Methods describe the test's assumptions as those of a paired test ("assumes that data are paired"), while the comparison is between a network's targets and the other DEGs, which are unpaired sets of different size. Which form was run is UNSPECIFIED.

### Step 25: Network selection and display
- Tool: pheatmap 1.0.10 (heatmap), Cytoscape 3.5.1 with yFiles 1.0.1 hierarchical layout (networks), ggplot2 3.0.0 (web application) (paper §Methods; Reporting Summary)
- Figure: Fig. 5a, Fig. 5b, ED Fig. 10
- Path: trunk
- Input: pruned networks from step 24; GWAS genes from step 19 (external); step 15(c) log fold changes
- Output: heatmap of GRN scores by transition; network diagrams
- Parameters:
  - heatmap = up to the top five GRN scores per trajectory (paper §Methods)
  - only inducer transcription factors, that is those whose up-regulation goes with mostly up-regulated targets (paper §Methods)
  - networks drawn = for each cell type, those with the highest average log fold change of GWAS hits between the source subcluster and each of its target subclusters; GWAS hits coloured by average log fold change (paper §Methods; ED Fig. 10 legend); only GWAS targets with FDR < 0.05 shown (ED Fig. 10 legend)
- Seed: not applicable
- Discrepancy: the Methods say "For Fig. 4a, pheatmap was used to plot up to the top five GRN scores"; the GRN-score heatmap is Fig. 5a.

### Step 26: Functional annotation of networks
- Tool: `moduleGO` from DGCA 1.0.1 with GOstats 2.44.0; org.Hs.eg.db 3.5.0 (paper §Methods; Reporting Summary)
- Figure: Fig. 5c (TFEB networks); ED Fig. 9c (top networks)
- Path: trunk
- Input: pruned network gene sets from step 24
- Output: enriched Gene Ontology terms per network
- Parameters:
  - TFEB networks = transitions a3 to a1 (139 genes), a6 to a1 (57), a7 to a1 (166), a8 to a1 (126), and the conserved set common to all four (37) (Fig. 5 legend)
  - test = hypergeometric (Fig. 5 legend; ED Fig. 9 legend)
  - multiple-testing correction = Benjamini–Hochberg (paper §Methods)
  - terms shown = top five per transition (Fig. 5c) or per network (ED Fig. 9c) (paper §Methods)
  - for ED Fig. 9c, each network's gene set is the union over its trajectories in ED Fig. 10 (paper §Methods)
  - gene universe, ontology branches, P cut-off = UNSPECIFIED
- Seed: not applicable

### Step 27: Neuronal subtype projection
- Tool: RCA 2.0 (reference component analysis, Li et al. 2017) (paper §Methods; Reporting Summary); edgeR 3.20.8 for the differential expression
- Figure: ED Fig. 7, ED Fig. 9b
- Path: branch(ED Fig. 7 and 9b)
- Input: neuronal cells and neuronal subclusters (GSE138852); external, not in GSE138852: processed Lake et al. (2016) expression from hemberg-lab.github.io/scRNA.seq.datasets/human/brain/, log(CPM), 25,051 genes by 3,042 cells, 16 neuronal subtypes
- Output: z-scored similarity of each neuronal subcluster to Ex1–8 and In1–8; AD-versus-control DEGs in excitatory and in inhibitory neurons
- Parameters:
  - reference = mean log(CPM) per gene for each of the 16 subtypes, a 25,051 by 16 matrix (paper §Methods)
  - projection = Pearson correlation between projected and reference data, raised to the fourth power, then z-score transformed (paper §Methods)
  - genes used for the projection = UNSPECIFIED
  - rule assigning a neuron to excitatory or inhibitory for ED Fig. 7 = UNSPECIFIED
  - DEG cut-off in ED Fig. 7 = absolute log fold change > 0.5 and FDR < 0.01 (ED Fig. 7 legend)
- Seed: not applicable

### Step 28: Astrocyte signature comparison
- Tool: biomaRt 2.34.2 for orthologue mapping; average module expression (paper §Methods)
- Figure: ED Fig. 9a
- Path: branch(ED Fig. 9a)
- Input: astrocyte subclusters a1–a8 (GSE138852); external, not in GSE138852: marker modules of five astrocyte populations (John Lin et al. 2017, FDR < 0.10) and the pan-reactive, A1-specific and A2-specific gene sets of Liddelow et al. (2017)
- Output: normalised module expression per astrocyte subcluster
- Parameters:
  - mouse gene names converted to human orthologues with biomaRt (paper §Methods)
  - genes appearing in more than one module removed (paper §Methods)
  - value plotted = average expression of each module in each subcluster, divided by the maximum across the eight subclusters (paper §Methods)
  - test for "overlapped significantly" between a1/a2 and A1/A2 = UNSPECIFIED
- Seed: not applicable

### Step 29: Comparison with Mathys et al. (2019)
- Tool: `phyper` (hypergeometric test), VennDiagram 1.6.20, clusterProfiler 3.6.0, org.Hs.eg.db 3.5.0, pheatmap (paper §Methods)
- Figure: ED Fig. 3a–i, ED Fig. 4a–i; Supplementary Table 3
- Path: branch(ED Fig. 3 and 4)
- Input: step 12 DEGs (GSE138852); external, not in GSE138852: Supplementary Table 2 of Mathys et al. (2019), "Alzheimer pathology" against "no Alzheimer pathology", 24 against 24 individuals
- Output: overlap size and significance, direction concordance, Gene Ontology terms per gene set, per cell type
- Parameters:
  - this study's DEGs = FDR < 0.01 and absolute log fold change > 0.5 (paper §Methods)
  - Mathys DEG criteria = as in their table; UNSPECIFIED here
  - overlap significance = hypergeometric test (`phyper`); universe UNSPECIFIED
  - concordant = same direction in both studies (paper §Methods)
  - Gene Ontology = biological process, adjusted P from clusterProfiler, on three sets: overlapping, Mathys-only, this-study-only (paper §Methods)
  - redundancy removal = `simplify` with select_fun = min, by = "p.adjust", similarity cutoff 0.5 (paper §Methods)
  - gene identifiers = `bitr` with org.Hs.eg.db (paper §Methods)
  - display = up to the ten most significant terms per set, adjusted P < 0.05 (paper §Methods)
  - neurons = this study's neuron DEGs compared with both the excitatory and the inhibitory neuron DEGs of Mathys et al. (paper §Methods)
  - multiple-testing correction = Benjamini–Hochberg (paper §Methods)
- Seed: not applicable
- Discrepancy: the Methods sentence reads "with inputs of 'p.adjust' and 'min' for the arguments 'select_fun' and 'by', respectively", which taken literally sets select_fun = 'p.adjust' and by = 'min'. The pairing recorded above (select_fun = min, by = "p.adjust") is the reverse of the printed order and is the only one that keeps, among similar terms, the one with the smallest adjusted P; which was typed is not verifiable without the code.

## C. Results and conclusions

Subcluster names (a1, m1 and so on) are the authors'. A reproduction will number its groups differently; match them by cell type, by disease composition and by the genes named.

| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | Cells and genes after quality control | 14,876 cells before, 13,214 after; 10,850 genes of 33,694; median 646 detected genes per cell | 1, 4, 5 |
| R2 | Donor demultiplexing success | Singlets assigned to a donor: 88.8–99.2 % in the three AD libraries, 94.0–97.6 % in the three control libraries | 2 |
| R3 | Cell-type composition | 7,432 oligodendrocytes (56 %), 2,171 astrocytes (16 %), 1,078 OPCs (8 %), 656 neurons (5 %), 449 microglia (3 %), 98 endothelial cells (0.7 %), 925 unidentified (7 %), 405 hybrid (3 %) | 7 |
| R4 | Composition by group, five cell types (Supplementary Table 5f) | AD: astrocytes 472, microglia 172, neurons 249, oligodendrocytes 4,655, OPCs 179. Control: astrocytes 1,699, microglia 277, neurons 407, oligodendrocytes 2,777, OPCs 899 | 7 |
| R5 | Hybrid and unidentified cells | Many come from library AD1_AD2 (median 473 genes per cell); the commonest hybrid pairs are oligodendrocyte–OPC, oligodendrocyte–neuron and oligodendrocyte–astrocyte (ED Fig. 2d, roughly 100–135 cells each) | 7 |
| R6 | Cell types separate on the global embedding, and within each cell type AD cells sit apart from control cells | Fig. 1b,d (qualitative) | 8 |
| R7 | Cell-type marker genes recovered | Microglia HLA-DRA, CX3CR1, C1QB, CSF1R; astrocytes AQP4, SLC1A2; neurons SYT1, GRIK2, GRIA1, GRIN2B, RBFOX1; oligodendrocytes MOBP, MBP, PLP1; OPCs PCDH15, MEGF11; endothelial FLT1, CLDN5 | 10 |
| R8 | Novel cell-type markers | 91 genes (Supplementary Table 2), including KCNQ3 in microglia (log2 fold change 2.79) and ADGRV1 in astrocytes (3.60) | 11 |
| R9 | AD-versus-control DEGs per cell type | 1,726 in total: microglia 193, astrocytes 700, neurons 285, oligodendrocytes 228, OPCs 320 (Supplementary Table 6) | 12 |
| R10 | Nine DEG groups | DEG1 and DEG6 in endothelial cells, DEG2 and DEG9 in astrocytes, DEG4 and DEG8 in microglia; DEG5 and DEG7 up in AD across several cell types | 13 |
| R11 | Shared stress response | DEG5 and DEG7 are enriched for response to topologically incorrect protein and cell stress: MT-ND1–4, MT-CO2, MT-CO3, MT-ATP6, HSPA1A, HSP90AA1, DNAJA1 | 13, 16 |
| R12 | Synaptic gene group DEG2 down in AD | GABRA2, GABRB1, GRIA2, GRID2, NRXN1, NRXN3; down in AD neurons, astrocytes, oligodendrocytes and OPCs; enriched for behaviour, cognition and synapse organisation | 13, 16 |
| R13 | Microglia in AD | Homeostatic genes down (CX3CR1, P2RY12, P2RY13; DEG4); also down CD86, CD83, LPAR6, GPR183 | 12, 13 |
| R14 | Endothelial cells in AD | Up: cytokine secretion and immune response genes (HLA-E, MEF2C, NFKBIA); enriched with microglia for ribosomal processes and translation initiation (RPS19, RPS28); up for neurodegeneration pathways (Huntington's, Alzheimer's, Parkinson's disease), which are down in AD neurons | 12, 16 |
| R15 | Myelination and glial development genes up in AD neurons, astrocytes and oligodendrocytes | BIN1, CNTN2 | 12, 16 |
| R16 | Negative regulation of cell death enriched in AD oligodendrocytes, astrocytes, OPCs and endothelial cells | Fig. 1i | 16 |
| R17 | Subclusters per cell type | Microglia 5, astrocytes 8, neurons 6, oligodendrocytes 6, OPCs 4, endothelial 2 (31 in the six cell types); unidentified 7, hybrid 5; 43 in all | 9 |
| R18 | Subclusters split by disease in every cell type except neurons | AD: a1, a2, m1, m2, n1, o1, o2, o3, O1, e1. Control: a3–a8, m3–m5, n6, o5, o6, O2–O4, e2. Undetermined: n2–n5 and o4 (Fig. 4b–g colour bars; Supplementary Table 7 header) | 9, 14 |
| R19 | Astrocyte subclusters | a1 (AD) enriched for ribosomal, mitochondrial, neuron differentiation and heat shock responses; a2 (AD) lower for these and enriched for TGFβ signalling and immune responses; a1 lies nearer oligodendrocytes than astrocytes on the global embedding; control a4 respiratory and mitochondrial, a3 and a8 response to lipids and hormones, a6 synapse organisation | 9, 15, 16 |
| R20 | Neuronal subclusters | n1 (AD): autophagy, responses to hormones, lipids and topologically incorrect protein. n6 (control): ribosomal and oxidative phosphorylation genes. n2 excitatory (Ex1–7); n3 NDNF and CCK interneurons (In1, In4–5); n4 PVALB and SST (In6–8); n5 VIP (In1–3); n1 and n6 mix Ex3 and In6–8 | 9, 16, 27 |
| R21 | KEGG Alzheimer's disease gene set in n6 | Normalised enrichment score 1.73, adjusted P 0.014; mitochondrial complex I–V genes (NDUF, SDH, UQCR, COX, ATP5 families) are about 60 % of the leading edge (Supplementary Table 7) | 16 |
| R22 | Oligodendrocyte subclusters | Control o5 and o6 mix cells from all samples; AD o1–o3 separate by sample | 9 |
| R23 | Subcluster-specific genes across diseases | LINGO1 up in a1, a2, m1, n1, o1, o3; NEAT1 high in a1, a2, o2; GRID1 up in o2 and down in a1 | 15 |
| R24 | Sources of variation | Median variance explained across DEGs: cell type 2.9 %, individual 1.6 %; share of AD-versus-control DEGs not also individual-associated: 29.8 % (oligodendrocytes) to 84.5 % (microglia) | 17, 18 |
| R25 | Individual- and sex-associated gene counts (Supplementary Table 6) | Individual, AD cells / control cells: microglia 92 / 28, astrocytes 647 / 441, neurons 253 / 101, oligodendrocytes 823 / 231, OPCs 67 / 232. Sex: 146 / 7, 997 / 65, 547 / 19, 868 / 63, 80 / 24 | 17 |
| R26 | GWAS genes | 980 GWAS-reported genes; 30 are cell-type-specific | 19, 20 |
| R27 | Cell-type-specific GWAS genes | Microglia: INPP5D, HLA-DRB5, PLCG2, HLA-DRB1, CSF3R, MS4A6A, and newly RIN3 and TBXAS1. Neurons: NRG1, GABRG3, PCDH8, SRRM4, ELAVL2 | 20 |
| R28 | Agreement with bulk microarray studies | ADAMTS18 up in AD microglia, astrocytes, oligodendrocytes and OPCs, down in neurons; MYT1 up in oligodendrocytes; MS4A6A up in microglia; KCNN3 up in astrocytes; VSNL1 down in neurons; RGS20 down in astrocytes | 21 |
| R29 | APOE across subclusters | Down in AD subclusters O1 (log2 fold change −1.03), o2 (−1.14), a1 (−0.62), a2 (−1.33); up in AD microglial subcluster m1 (+1.15). Values from Supplementary Table 9, subcluster against the rest of its cell type | 15, 22 |
| R30 | GWAS genes higher in control subclusters | APOE in a4 (+1.80) and a8 (+0.72); APOC1 in m4 (+1.11); HLA-DRB1 in m5 (+1.18) | 22 |
| R31 | BIN1 and FRMD4A | BIN1 up in a1 (+1.19) and n1 (+1.58). FRMD4A down in AD subclusters of microglia (m1 −2.10), astrocytes (a1 −0.70, a2 −1.17) and oligodendrocytes (o1 −0.56, o2 −0.44) | 22 |
| R32 | Transcription factors across transitions | AEBP1 has a high GRN score for the transition from every control astrocyte subcluster to a1; SOX10, MYRF and NKX6-2 are predicted for the generation of n1, o1/o2 and a1; no transcription factor found for endothelial cells; no network survives for m4 to m2 or m5 to m2 | 23, 24, 25 |
| R33 | HIF3A | Regulates GWAS genes NPAS3, BIN1, MOBP, CLDN11 and ADARB2 and drives n6 to n1; also in transitions towards o1, a1, a2, m1 and O1 | 23, 24, 25 |
| R34 | TFEB network in astrocytes | TFEB is upstream of ten GWAS genes, BIN1, CLDN11, POLN, STK32B, EDIL3, AKAP12, HECW1, WDR5, LEMD2 and DLC1, in transitions a3, a6, a7 and a8 to a1; network sizes 139, 57, 166 and 126 genes, 37 shared; enriched for chaperone-mediated protein complex assembly, protein refolding and response to unfolded protein; TFEB itself is up in a1 (+0.83) | 23–26 |
| R35 | Comparison with Mathys et al. | 1,115 DEGs there, 1,726 here. Overlapping DEGs (Supplementary Table 3): astrocytes 32 (32 concordant), microglia 11 (10), oligodendrocytes 22 (20), OPCs 4 (4), excitatory neurons 21 (20), inhibitory neurons 4 (3); 89 of 94 rows concordant, above 90 %. The text's "24" for neurons is the 21 and 4 with DHFR, which is in both lists, counted once | 29 |
| R36 | Astrocyte signatures | Neither a1 nor a2 overlaps significantly with the A1 or A2 reactive profiles; C3 is up in AD astrocytes, specifically in a2 | 28 |
| R37 | Neuronal AD changes by class | Excitatory neurons: synaptic transmission genes down (SNAP25, RIMS1). Inhibitory neurons: ion transport and learning or memory genes down (CCK, SST, RELN, VIP, KCNIP4) | 27 |
| R38 | Sequencing saturation (paper §Methods "Nuclei isolation") | 83.2 % to 97.4 % across libraries | 1 |
| R39 | AD-versus-control DEGs that are also individual- or sex-associated (Supplementary Table 6; ED Fig. 5b,c) | Also individual-associated / also sex-associated / associated with neither: microglia 30 (16 %) / 42 (22 %) / 143 (74 %) of 193; astrocytes 272 (39 %) / 246 (35 %) / 369 (53 %) of 700; neurons 90 (32 %) / 115 (40 %) / 157 (55 %) of 285; oligodendrocytes 160 (70 %) / 132 (58 %) / 61 (27 %) of 228; OPCs 71 (22 %) / 42 (13 %) / 239 (75 %) of 320 | 12, 17 |
| R40 | Overlap with Mathys et al. by cell type: this study only / shared / Mathys only, and hypergeometric P (ED Fig. 3a,d,g and ED Fig. 4a,d,g, read from the printed figure, PDF pp. 17–18) | Microglia 182 / 11 / 24, P = 3.60 × 10^-12; OPCs 316 / 4 / 24, P = 0.00580; oligodendrocytes 206 / 22 / 151, P = 5.81 × 10^-12; astrocytes 668 / 32 / 37, P = 1.14 × 10^-20; excitatory neurons 264 / 21 / 735, P = 0.192 (not significant); inhibitory neurons 281 / 4 / 50, P = 0.0476. The exponents of the three smallest P values are at the limit of legibility in the PDF. The Mathys totals (35, 28, 173, 69, 756, 54) sum to the 1,115 of the Results | 29 |
| R41 | Transitions with at least one surviving transcription factor (columns of Fig. 5a) | 26 control-to-AD transitions: a3–a8 to a1 (6), a3–a8 to a2 (6), m3, m4 and m5 to m1 and m3 to m2 (4), n6 to n1 (1), o5 and o6 to each of o1, o2 and o3 (6), O2, O3 and O4 to O1 (3); none for e2 to e1, m4 to m2 or m5 to m2 | 23, 24, 25 |
| R42 | Sizes of the top networks annotated in ED Fig. 9c (ED Fig. 9 legend) | ETS2 9 genes, GTF2IRD1 339, HIF3A in neurons 112, HIF3A in OPCs 96, KDM5B 44, MAX 273, NKX6-2 332, RELA 224, SOX10 114, ZKSCAN1 37; enriched for glial and neuronal development (SOX10), myelination (MYRF) and the unfolded protein response (NKX6-2) according to the Results | 26 |
| R43 | Cell types with the most coordinated AD-versus-control changes | Astrocytes, endothelial cells and microglia (Results, with Fig. 1h) | 13 |
| C1 | AD is associated with strong, penetrant transcriptional change in almost every cell type: AD and control cells form separate subclusters in all cell types except neurons, where four of six subclusters are mixed | R17, R18 | 9, 14 |
| C2 | AD changes are partly cell-type-specific and partly shared; the shared part is a stress and chaperone response to misfolded protein, alongside loss of synaptic genes and of microglial homeostatic genes | R10–R13 | 12, 13, 16 |
| C3 | APOE is regulated in opposite directions in different cell populations: repressed in AD OPC, oligodendrocyte and astrocyte subclusters and raised in an AD microglial subcluster | R29 | 15, 22 |
| C4 | AD GWAS genes are expressed in a cell-type-specific and subcluster-specific way, with microglia prominent among the cell-type-specific genes | R26–R31 | 20–22 |
| C5 | TFEB drives a network containing ten GWAS genes that underlies the transition of control astrocytes to the AD astrocyte subcluster a1, so several GWAS loci may act together through TFEB in astrocytes | R34; TFEB up-regulation in diseased astrocytes was known from earlier wet-lab work the authors cite (Martini-Stoica et al. 2018), not tested here | 23–26 |
| C6 | Transcription factors can be named for most control-to-AD transitions; some (AEBP1, HIF3A, SOX10, MYRF, NKX6-2) recur across transitions | R32, R33 | 23–25 |
| C7 | Disease, not individual or sex, explains most AD-versus-control DEGs in most cell types, but oligodendrocytes show the greatest inter-individual differences | R24, R25, R22 | 17, 18 |
| C8 | Cell-type-level AD changes replicate across studies and brain regions: DEGs shared with a prefrontal cortex study agree in direction in more than 90 % of cases | R35 | 29 |
| C9 | Specific neuronal subsets are more susceptible to AD-related change (n1 against n6), while subclusters defined by excitatory or inhibitory identity contain both AD and control cells | R20 | 9, 27 |

## D. Provenance
- PDF pages for methods: s41593-019-0539-4.pdf pp. 12–14 (Online Methods, data and code availability); pp. 15–24 (Extended Data Figs 1–10 and legends); pp. 25–27 (Reporting Summary, software versions on p. 25); main-figure legends on pp. 3, 5, 6, 7, 9.
- Traceability: no Supplementary Information PDF was supplied and the main text's "(see Methods)" pointers all resolve to the Online Methods in the same PDF. Two parameters were moved off the trunk at review, and two were narrowed to the comparison their source describes (rows marked "moved" and "narrowed" below). Every other trunk parameter that cites an Extended Data legend or a supplementary table was checked against the Results sentence or legend of its trunk panel and kept: step 3 (ED Fig. 2a, cited by the Methods sentence on library exclusion), step 7 markers per set (ED Fig. 2e, cited in the Results sentence on cell-type scoring), step 13 (ED Fig. 6, cited with Fig. 1h), step 19 (Supplementary Table 8, cited in the Results and Methods for the GWAS list), step 22 (Supplementary Table 9, cited with Fig. 4b–g), step 25 (ED Fig. 10, cited with Fig. 5) and step 26 (ED Fig. 9c, cited in the Results on Fig. 5a). Thresholds that differ by panel were attributed to the panel whose own legend states them:

  | Step | Parameter | Value | Source | Applies to | Reason |
  |---|---|---|---|---|---|
  | 13 | DEG fold-change cut-off | absolute log fold change > 1 | Fig. 1h legend | Fig. 1h and DEG1–9 only | Methods give > 0.5 as the general cut-off; the trunk panel's own legend overrides it for this panel |
  | 15, 22 | subcluster DEG cut-off | FDR < 0.05, no fold-change cut-off | Fig. 4 legend, Supplementary Table 9 legend, Methods "Finding subcluster-specific GWAS hits" | Fig. 4b–g and Supplementary Table 9 | Methods give FDR < 0.01 and > 0.5 as the general cut-off; the GWAS overlap uses its own |
  | 21 | DEG cut-off | FDR < 0.10 | Methods "Comparing with public datasets" | Fig. 4a right only | stated for this comparison only |
  | 27 | DEG cut-off | absolute log fold change > 0.5, FDR < 0.01 | ED Fig. 7 legend | branch (ED Fig. 7) | same value as the trunk, stated independently |
  | 11 | FDR | 0.05 or 0.01 | Methods against Supplementary Table 2 legend | branch (Supplementary Table 2) | sources disagree; left as both |
  | 10 → 11 | multiple-testing correction | Benjamini–Hochberg | Supplementary Table 2 legend | branch (Supplementary Table 2) | moved: the table is cited only for the novel markers of step 11; the trunk panel Fig. 1f and its Results sentence do not point at it. Step 10 restored to UNSPECIFIED |
  | 12 → 17, 29 | multiple-testing correction | Benjamini–Hochberg | Supplementary Table 6 legend; Methods "Comparison with Mathys et al." | branches (ED Fig. 5; ED Fig. 3 and 4) | moved: Supplementary Table 6 is cited in the Results only for the individual, sex and variance analysis; the Fig. 1h and 1i legends do not point at it. Step 12 restored to UNSPECIFIED |
  | 15 | multiple-testing correction | Benjamini–Hochberg | Supplementary Table 9 legend | Fig. 4b–g, comparison (b) only | narrowed: added at review for the comparison the table reports |
  | 16 | multiple-testing correction | Benjamini–Hochberg | Supplementary Table 7 legend | subcluster-level enrichment only | narrowed: the table reports subcluster enrichment; Fig. 1g,i legends give no method |

- Least certain trunk parameters:
  1. The edgeR model of steps 10, 12 and 15. Cells as observations and a group-only design are inferred from the contrast example and from the absence of any pseudobulk or covariate statement; the design matrix is not given.
  2. The "unidentified" rule of step 7. The text gives "5th percentile and below" of a z-scored distribution per cell type but not the population the percentile is taken over, nor its order relative to the hybrid rule; 7.0 % of cells end up unidentified.
  3. The gene ranking and gene set collection of step 16, on which every enrichment statement rests; neither is stated.
- Figure lettering: the Results cite the cell-type embedding as Fig. 1c, cell-type markers as Fig. 1d, cell-type functional annotation as Fig. 1e and the DEG groups and their enrichment as Fig. 1f,g. In the printed figure and its legend these are Fig. 1d, 1f, 1g and 1h,i. This file uses the legend's letters.
- Supplementary files read: 41593_2019_539_MOESM3_ESM.xlsx: Supplementary Table 1 (donors), 2 (novel markers), 3 (Mathys overlap), 4a and 4f (individual genes, cells per individual), 5a and 5f (sex genes, cells per sex), 6 (DEG counts), 7 (KEGG AD gene set enrichment by subcluster), 8a–d (GWAS genes), 9 (subcluster GWAS DEGs). Tables 4b–e were scanned for the sign and size of their fold changes; tables 5b–e were opened for their headers only.
- Code files read: code/CellRouter/CellRouter_Class.R (tool library; `Normalize`, `buildKNN`, `findPaths`, `processTrajectories`, `pathsinfo`, `correlationPseudotime`, `topGenes`, `buildGRN`, `globalGRN`, `grnscores` signatures, and at review `scaleData`, `computePCA`, `computeTSNE`, `clusterGenesPseudotime`, to map the paper's wording to arguments and to record which stated values differ from the function defaults); code/CellRouter/stemid/StemID_BM_CellRouter.R (tutorial; call order only, its values are not the authors'); code/vireo-manual/README.md, analysis/about.Rmd, analysis/examples.Rmd (manual for the demultiplexing pipeline). None of these is the authors' analysis code.
- Could not open or resolve:
  - The authors' analysis code (not public).
  - Supplementary Fig. 1 (score distributions for step 7), cited in the Methods; no Supplementary Information PDF was supplied.
  - The GEO deposit itself was not opened here; its description is taken from /home/claude/cdc/data_readme.md. Exact file names and covariate column names are therefore not recorded.
  - Whether the deposit keeps vireo-unassigned cells, and whether cell identifiers carry the library name, were not checked.
  - The hypergeometric P values and Venn counts of ED Fig. 3 and 4 did not survive conversion in paper.md; they were read at review from the rendered PDF pages 17 and 18 (row R40).
