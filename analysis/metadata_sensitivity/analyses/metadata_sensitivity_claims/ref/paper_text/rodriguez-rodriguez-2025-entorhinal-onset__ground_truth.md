# Ground truth: Cell-type-specific profiling of human entorhinal cortex at the onset of Alzheimer's disease neuropathology

Source: Rodriguez-Rodriguez P, Wang W, Tsagkogianni C, et al. (2025). Cell-type specific profiling of human entorhinal cortex at the onset of Alzheimer's disease neuropathology. bioRxiv, version 3 (posted 3 February 2025). DOI 10.1101/2024.12.31.630881. Code: none linked by the paper (no repository, no code archive; see `code/SOURCES.md`). Everything below comes from the paper text, the figure panels and Supplementary Data 1 and 2.

Datasets used by the paper and where they sit:

| Dataset | Accession | In the benchmark deposit? |
|---|---|---|
| snRNA-seq of entorhinal cortex (EC), donors C1 to C5 and ADN1 to ADN5 | GSE287652 | Yes. This is the deposit the agent is given |
| Bulk RNA-seq of sorted neuronal nuclei (FANS-seq), C1 to C4 and ADN2 to ADN5 | GSE287651 | No |
| EC snRNA-seq of Leng et al. 2021 (excitatory neurons, Braak 0 and II donors) | Not named in the paper; the collection's paper index files Leng et al. 2021 under GSE147528 | No |
| Mouse Reelin-pathway knock-out microarray, Dillon et al. 2017 | GSE94896 | No |

Conventions used below. "ADN" is the paper's early AD neuropathology group (Braak II); the figures label the same samples AD2 to AD5. "Observed in Supplementary Data 1" means the value was read off the supplied table and is not stated as a parameter anywhere in the paper.

## A. Workflow (decision level)

0. Input — the authors start from raw 10x 3' v3 snRNA-seq reads (FASTQ) for the EC samples (GSE287652). The agent under test starts later: from the deposited Seurat objects, which hold raw counts for the 27,706 nuclei the authors kept — state of the deposit: aligned, counted, cell-called, doublet-filtered and QC-filtered, produced by the authors {trunk}
1. Align reads and build gene-by-nucleus count matrices — Cell Ranger v5.0.0, hg38 — the choice that mattered: reference and (for nuclei) intron handling, the latter UNSPECIFIED `[upstream]` {trunk}
2. Remove doublets — Scrublet — parameters UNSPECIFIED `[upstream]` {trunk}
3. Filter nuclei — Seurat v4.0.3 — drop nuclei with more than 2.5 % mitochondrial RNA, fewer than 200 or more than 7,500 genes, or UMI counts in the top 1 %; 27,706 nuclei remain `[upstream]` {trunk}
4. Fix the comparison groups — histology of the EC, no software — C5 (extensive amyloid) and ADN1 (no amyloid) are left out of every group comparison; all tests are C1 to C4 against ADN2 to ADN5 (4 v 4) {trunk}
5. Integrate nuclei across samples — Seurat SCT integration — the choice to integrate at all; every parameter UNSPECIFIED {trunk}
6. Cluster the integrated data and find cluster marker genes — Seurat — 34 clusters (numbered 0 to 33 in Fig. 1b, d); resolution and dimensions UNSPECIFIED {trunk}
7. Annotate clusters as major cell types — manual, literature markers (Mathys et al. 2019) — eight types: excitatory neurons, inhibitory neurons, astrocytes, microglia, oligodendrocytes, OPCs, pericytes, endothelial cells {trunk}
8. Test for changes in major cell-type abundance — scCODA — each cell type used as reference in turn; an effect counts if credible in more than half of the runs at FDR < 0.05 {trunk}
9. Differential expression per major cell type, ADN v control — counts aggregated by sample and cluster (pseudobulk), DESeq2 — the sample, not the nucleus, is the unit {trunk}
10. Pathway analysis of each cell type's differentially expressed genes — Ingenuity Pathway Analysis, canonical pathways (tool named only in Supplementary Data 2) — unadjusted pathway P values reported {trunk}
11. Extract each major cell type into its own object, subcluster it and find subcluster markers — Seurat — astrocytes 5, microglia 7, oligodendrocytes 8, OPCs 4, inhibitory neurons 9 subclusters; parameters UNSPECIFIED {trunk}
12. Test for changes in subcluster abundance within each cell type — scCODA, same rule as step 8 {trunk}
13. Differential expression per subcluster, ADN v control — pseudobulk by sample, DESeq2 {trunk}
14. Compare the genes enriched in microglial subcluster Micro_s1 with published signatures (mouse DAM, mouse ARM, human MG3, mouse plaque-induced genes) — Wilcoxon rank-sum test on rank-ordered statistics, 1-to-1 orthologues from orthogene — which signatures {trunk}
15. Test whether genes upregulated in ADN microglia and oligodendrocytes are enriched for mouse plaque-induced genes (PIGs) and the plaque-associated oligodendrocyte module (OLIG) — Wilcoxon rank-sum test, orthogene {branch: ED Fig. 2e}
16. Integrate the study's excitatory neurons with excitatory neurons of Leng et al. 2021 (Braak 0, n = 3; Braak II, n = 4), subcluster and find markers — Seurat (method UNSPECIFIED) — 12,924 nuclei (8,814 from this study, 4,110 from Leng et al.), 15 subclusters. Needs the Leng et al. data, not in GSE287652 {trunk}
17. Test excitatory subcluster abundance, and compare the abundance of the RORB-enriched subclusters between this study and Leng et al. — scCODA for the first; method for the second UNSPECIFIED {branch: ED Fig. 4b-c}
18. FANS-seq read processing: trim, align, quantify — fastp, STAR 2.7.1a (hg38), RPKM with edgeR — data from GSE287651 {trunk}
19. FANS-seq differential expression between the two sorted fractions (NeuN+/RBFOX1+ v NeuN+/RBFOX1-) — DESeq2 — characterises what each fraction contains {branch: ED Fig. 5b}
20. Test which snRNA-seq excitatory subclusters' marker genes are enriched in each sorted fraction — Wilcoxon rank-sum test on P-value-significant genes and on log2FC — {branch: ED Fig. 5e}
21. FANS-seq differential expression, ADN v control, within each fraction — DESeq2, two-group comparison, C1 to C4 v ADN2 to ADN5 {trunk}
22. Test whether Reelin-induced genes (Telese et al. 2015) are shifted in the ADN v control FANS-seq results of each fraction — Wilcoxon rank-sum test on rank-ordered statistics, orthogene 1-to-1 orthologues {trunk}
23. Re-analyse the mouse knock-out microarray GSE94896 for Snx31 expression, grouping genotypes by intact or deficient Reelin signalling — method and test UNSPECIFIED {trunk}

Tags: `[upstream]` for a step done before the code's input existed, by whoever produced that input; `[code-only]` for a step in the code but not the paper; `[paper-only]` for the reverse; `[supplement-only]` for a step described only in the supplement; `[branch-only]` for a branch split out from a trunk step because its parameters differ. Every line ends with `{trunk}` or `{branch: <terminal figure>}`.

How `[upstream]` is used here: the paper released no code, so there is no "code's input". Steps 1 to 3 are tagged `[upstream]` because the authors ran them before producing the deposited objects that the agent under test starts from. They are the authors' own steps and are described in the paper's Methods. No step is `[code-only]`; because there is no code, every step is in effect paper-only and the tag is not repeated on each line.

Not given steps: tissue immunofluorescence, in situ hybridisation, western blot, flow sorting and the yeast interaction assay are wet-lab work. Their outcomes are noted in section C only where a conclusion also rests on them.

## B. Full parameter record

### Step 0: Input
- Loaded by: no code released. Paper §Methods "Single-nucleus RNA sequencing data analysis": "Raw sequencing reads in FASTQ format were processed using Cell Ranger".
- Object: for the authors, FASTQ files per 10x library (GSE287652 raw data). For the agent under test, the GSE287652 processed deposit: seven Seurat objects (`.rds.gz`, gzip-compressed twice). One holds all nuclei, 27,706 nuclei by 36,601 genes, with integer raw counts and normalised values; six hold subsets by cell class (`/home/claude/cdc/data_readme.md`, from inspection of the downloaded files).
- Already done to it (the deposit): alignment and counting (step 1), doublet removal (step 2), nucleus QC filtering (step 3), all by the authors, paper §Methods. Evidence that the deposit is post-filter: its 27,706 nuclei equal the paper's count "after filtering out low-quality nuclei" (Results; Fig. 1b). The objects also carry the authors' normalised data, cluster assignments and, through the split into six subset objects, implicit cell-type labels (data_readme: metadata "sample, QC, clusters"; cell types "implicit only").
- Not yet done to it, from the agent's side (raw counts of the full object): everything from step 4 on. The authors' own outputs of steps 5 to 7 and 11 are in the objects and must not be used.
- Evidence: paper §Methods and §Data availability; data_readme row for GSE287652. The deposit's gene count of 36,601 is the size of the 10x GRCh38 2020-A annotation; this is an inference from the number, not a statement in the paper. Which samples are in the 27,706 nuclei is UNSPECIFIED: the text says snRNA-seq was run on C1 to C5 and ADN1 to ADN5, but Fig. 1e and 1f show only C1 to C4 and AD2 to AD5.

### Step 1: Alignment and counting `[upstream]`
- Tool: Cell Ranger v5.0.0 (version source: paper §Methods)
- Figure: none (feeds step 2)
- Path: trunk
- Input: FASTQ, 10x 3' v3 libraries, GSE287652
- Output: gene expression matrices per library
- Parameters:
  - reference genome = hg38 (paper §Methods)
  - annotation release = UNSPECIFIED (deposit has 36,601 genes, consistent with 10x GRCh38 2020-A; inference only)
  - intronic reads counted (needed for nuclei) = UNSPECIFIED
  - expected cells / forced cells = UNSPECIFIED
  - cell-calling: Cell Ranger's own filtered matrix or another rule = UNSPECIFIED
- Model / reference: hg38 (paper §Methods)
- Seed: UNSPECIFIED

### Step 2: Doublet removal `[upstream]`
- Tool: Scrublet, version UNSPECIFIED (paper §Methods: "Doublets were removed using Scrublet")
- Figure: none (feeds step 3)
- Path: trunk
- Input: count matrices from step 1 (GSE287652)
- Output: matrices with predicted doublets removed
- Parameters:
  - expected doublet rate = UNSPECIFIED
  - score threshold (automatic or manual) = UNSPECIFIED
  - run per sample or on pooled data = UNSPECIFIED
  - position relative to the QC filter of step 3 = UNSPECIFIED (the Methods name Scrublet first and the other filters "in addition")
- Seed: UNSPECIFIED

### Step 3: Nucleus QC filtering `[upstream]`
- Tool: Seurat v4.0.3 in R (version source: paper §Methods)
- Figure: Fig. 1b (27,706 nuclei kept)
- Path: trunk
- Input: doublet-filtered matrices (GSE287652)
- Output: 27,706 nuclei (paper Results; Fig. 1b)
- Parameters:
  - mitochondrial RNA: nuclei with more than 2.5 % excluded (paper §Methods)
  - genes detected: nuclei with fewer than 200 or more than 7,500 excluded (paper §Methods)
  - UMI counts: nuclei "in the top 1% of all neurons" excluded (paper §Methods; "neurons" is probably "nuclei"; whether the 1 % is taken per sample or over the pooled data is UNSPECIFIED)
  - gene-level filter (minimum cells per gene) = UNSPECIFIED
  - ambient RNA correction = none described
- Seed: not applicable

### Step 4: Comparison groups
- Tool: none (decision from immunofluorescence for amyloid, 6E10, and thioflavin S staining of the EC; paper Results, Extended Data Fig. 1)
- Figure: Extended Data Fig. 1 (histology); applies to every comparison panel
- Path: trunk
- Input: sample list of GSE287652 (and of GSE287651 for steps 19 to 22)
- Output: control group C1, C2, C3, C4; ADN group ADN2, ADN3, ADN4, ADN5
- Parameters:
  - C5 excluded from the comparative analysis: extensive amyloid pathology despite Braak 0 (paper Results)
  - ADN1 excluded from the comparative analysis: no amyloid pathology (paper Results)
  - whether C5 and ADN1 nuclei still enter integration, clustering and the 27,706 total = UNSPECIFIED (Fig. 1e, 1f and all abundance panels show eight samples only)
  - handling of the repeat runs of ADN2 and ADN3 (new nucleus preparation with the 10x-recommended protocol after the first runs clogged): the repeat runs are the snRNA-seq data (paper §Methods); whether any nuclei from the clogged runs are used = UNSPECIFIED
- Seed: not applicable

### Step 5: Integration across samples
- Tool: Seurat v4.0.3, "Single Cell Transformation (SCT)" integration (paper §Methods)
- Figure: Fig. 1b, 1c ("nuclei from all samples integrated well")
- Path: trunk
- Input: QC-filtered nuclei from step 3 (GSE287652)
- Output: integrated Seurat object
- Parameters:
  - normalisation = SCT (paper §Methods); variables regressed = UNSPECIFIED
  - integration unit (sample, batch or preparation protocol) = UNSPECIFIED (text speaks of samples)
  - number of integration features = UNSPECIFIED
  - anchor-finding method and dimensions = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 6: Global clustering and marker genes
- Tool: Seurat v4.0.3 (paper §Methods: "Unsupervised clustering and identification of marker genes were performed on the integrated Seurat object")
- Figure: Fig. 1b, 1d
- Path: trunk
- Input: integrated object from step 5 (GSE287652)
- Output: 34 clusters, numbered 0 to 33 (Fig. 1b and the identity axis of Fig. 1d); UMAP; cluster markers
- Parameters:
  - number of principal components = UNSPECIFIED
  - neighbours (k) = UNSPECIFIED
  - clustering algorithm and resolution = UNSPECIFIED
  - UMAP parameters = UNSPECIFIED
  - marker test, thresholds = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 7: Annotation of major cell types
- Tool: manual, from marker gene expression (paper §Methods; Results cite Mathys et al. 2019 for the markers)
- Figure: Fig. 1b, 1d
- Path: trunk
- Input: clusters from step 6 (GSE287652)
- Output: eight major cell types
- Parameters:
  - markers used (paper Results, Fig. 1d): excitatory neurons SLC17A7; oligodendrocytes MOBP, MAG; inhibitory neurons GAD1, GAD2; astrocytes AQP4, GJA1; microglia CSF1R, P2RY12; OPCs VCAN, PDGFRA; pericytes STEAP4, JAG1; endothelial cells FLT1, CLDN5
  - cluster-to-type assignment table = UNSPECIFIED (only readable approximately from Fig. 1b)
  - any clusters removed as low quality or mixed at this stage = UNSPECIFIED
- Model / reference: none (no automated annotation or reference atlas described)
- Seed: not applicable

### Step 8: Major cell-type composition test
- Tool: scCODA, version UNSPECIFIED (paper Results and §Methods "Cell abundance statistical analysis"; Büttner et al. 2021)
- Figure: Fig. 1e, 1f
- Path: trunk
- Input: nuclei counts per sample and cell type, C1 to C4 v ADN2 to ADN5 (GSE287652)
- Output: credible compositional effects per cell type (none found)
- Parameters:
  - reference cell type = "all cell types as reference", i.e. the model is run with each cell type as reference in turn (paper §Methods)
  - decision rule = a cell type is called if credible in more than half of the runs (paper §Methods)
  - FDR = 0.05 (paper §Methods)
  - covariate formula = group only is implied; UNSPECIFIED
  - MCMC settings (iterations, burn-in) = UNSPECIFIED
  - descriptive proportions shown with the test: share of each cell type's nuclei contributed by each sample (Fig. 1e legend) and share of each sample's nuclei in each cell type (Fig. 1f legend); the eight samples shown are C1 to C4 and ADN2 to ADN5 (panel keys)
- Seed: UNSPECIFIED

### Step 9: Pseudobulk differential expression per major cell type
- Tool: DESeq2, version UNSPECIFIED (paper §Methods; Love et al. 2014)
- Figure: Fig. 3a, Fig. 4a, Extended Data Fig. 2a-d; Supplementary Data 1 sheets `Astro_DGE`, `Micro_DGE`, `Oligo_DGE`, `OPC_DGE`, `InhN_DGE`, `ExcN_DGE`
- Path: trunk
- Input: counts per cell type from the objects of step 11, samples C1 to C4 and ADN2 to ADN5 (GSE287652)
- Output: per-gene log2 fold change (ADN over control), P value, adjusted P value
- Parameters:
  - aggregation = "Gene expression matrices were aggregated by sample and cluster" (paper §Methods); aggregation function (sum of raw counts or other) = UNSPECIFIED
  - what "cluster" means for the whole-cell-type contrast (all nuclei of the type summed per sample, or subclusters kept apart) = UNSPECIFIED (paper §Methods says only "on each cell type object ... aggregated by sample and cluster")
  - contrast direction = ADN over control: positive log2FC is higher in ADN (paper Results: negative values are called "downregulation" in ADN, e.g. RELN -2.88; volcano keys "Down" / "Up" in Fig. 3a, 4a)
  - samples = C1 to C4 v ADN2 to ADN5 (paper Results, "Pseudobulk DGE analysis between C1-C4 and ADN2-ADN5", stated for the excitatory subclusters; taken to hold for every snRNA-seq contrast)
  - design formula and covariates = UNSPECIFIED (a two-group comparison is stated only for the FANS-seq analysis, step 21)
  - gene pre-filter = UNSPECIFIED
  - significance = adjusted P < 0.05, no fold-change cut-off (observed in Supplementary Data 1: every DGE sheet contains only rows with padj < 0.05, the smallest |log2FC| is about 0.2; the text quotes "Padj"); not stated in Methods
  - log2 fold-change shrinkage = not stated. Observed in Supplementary Data 1: the reported `lfcSE` and `pvalue` do not match a Wald test on the reported `log2FoldChange` (for example RELN in `InhN_DGE`: log2FC -0.66, lfcSE 0.46, P 1.7e-3), which is what DESeq2 output looks like after fold-change shrinkage. Shrinkage estimator = UNSPECIFIED
  - cell types tested = astrocytes, microglia, oligodendrocytes, OPCs, inhibitory neurons, excitatory neurons have sheets; pericytes and endothelial cells have none (not tested or nothing significant = UNSPECIFIED)
- Seed: not applicable
- Discrepancy (text v Supplementary Data 1; no code exists): RELN in inhibitory neurons is given in the text as "P = 3.5 x 10-2"; in `InhN_DGE` 0.035 is the adjusted P and the unadjusted P is 1.7e-3. BIN1 in oligodendrocytes is "log2FC = 0.5" in the text and 0.55 in `Oligo_DGE`. FBN2 is 1.3 in the text and 1.36 in `InhN_DGE`. The table values are taken as what the figures follow.

### Step 10: Pathway analysis
- Tool: Ingenuity Pathway Analysis (IPA), canonical pathways, version UNSPECIFIED. The Methods do not name a pathway tool; the column header "Ingenuity Canonical Pathways" in Supplementary Data 2 is the only source.
- Figure: Fig. 3a, Fig. 4a, Extended Data Fig. 2a-d; Supplementary Data 2 (sheets `Astrocytes`, `Microglia`, `Oligodendrocytes`, `OPCs`, `Inh_neurons`, `Exc_neurons`)
- Path: trunk
- Input: differentially expressed genes of each major cell type from step 9 (GSE287652)
- Output: canonical pathways with P value, ratio, activation z-score and member molecules
- Parameters:
  - input gene list cut-off = UNSPECIFIED
  - background / reference set = UNSPECIFIED
  - reported P value = unadjusted (observed in Supplementary Data 2: columns `-log(p-value)`, `pvalue`; all listed pathways have P < 0.05, -log P >= 1.31)
  - multiple-testing correction across pathways = none visible; UNSPECIFIED
  - pathway names: the text and panels use short names; the table rows they correspond to are "Phagosome Formation" (microglia), "Protein Ubiquitination Pathway", "Aggrephagy", "Cellular response to heat stress" (astrocytes; the last also OPCs and oligodendrocytes), "eNOS Signaling", "Integrin cell surface interactions", "Tight Junction Signaling", "Gap Junction Signaling" (inhibitory neurons), "CREB Signaling in Neurons", "nNOS Signaling in Neurons", "HIF1α Signaling" (excitatory neurons) (Supplementary Data 2)
  - the table also carries an activation z-score per pathway (column `z-score`); the text does not use it
- Seed: not applicable
- Discrepancy (text v Supplementary Data 2; no code exists): oligodendrocyte heat-stress response is P = 7.1e-4 in the text and 7.9e-4 in the table; excitatory nNOS signalling is 0.03 in the text and 0.028 in the table. Rounding-level; the panels plot the table's -log P.

### Step 11: Per-cell-type objects, subclustering and subcluster markers
- Tool: Seurat v4.0.3 (paper §Methods: "Cells belonging to individual cell types were extracted, generating separate Seurat objects for each type. Subclustering and marker gene identification were then performed on each individual cell type object within Seurat.")
- Figure: Fig. 2a, 2f, Fig. 3b, Extended Data Fig. 3a, 3c; Supplementary Data 1 sheets `*_markers`
- Path: trunk
- Input: nuclei of each major cell type from step 7 (GSE287652)
- Output: subclusters named `<Type>_s<n>`: astrocytes Astro_s0 to s4 (5), microglia Micro_s0 to s6 (7), oligodendrocytes Oligo_s0 to s7 (8), OPCs OPC_s0 to s3 (4), inhibitory neurons Inh_s0 to s8 (9). Excitatory neurons are handled in step 16. No subclustering is reported for pericytes or endothelial cells.
- Parameters:
  - re-normalisation or re-integration after subsetting = UNSPECIFIED
  - principal components, neighbours, resolution per cell type = UNSPECIFIED
  - marker test = UNSPECIFIED. Observed in Supplementary Data 1 (not stated in the paper): marker sheets have the columns `p_val, avg_log2FC, pct.1, pct.2, p_val_adj, cluster`; both positive and negative markers are listed; the largest `p_val` is about 0.01; the smallest |avg_log2FC| is 0.25 for astrocytes, microglia, OPCs and excitatory neurons, 0.20 for inhibitory neurons and 0.10 for oligodendrocytes
  - subcluster identities given in the text: Micro_s1 disease-associated-microglia-like (TYROBP, APOE, CLEC7A, CTSZ, CD63); Astro_s3 reactive (GFAP, CD44, TNC); Astro_s2 homeostatic (SLC1A2, NRXN1, GPC5); Inh_s0 VIP; Inh_s1 PV; Inh_s3 SST; Inh_s8 PV-CA8; Inh_s5 LAMP5-NRG1; Inh_s6 LAMP5-CA13. Supplementary Data 1 adds NDNF and RELN as markers of Inh_s2 and Inh_s7. Names for the other subclusters = UNSPECIFIED
  - marker function and its arguments = UNSPECIFIED. The observed table shape (columns above, largest `p_val` 0.01, smallest |avg_log2FC| 0.25 in four of six sheets) is what Seurat's FindAllMarkers returns when left at its v4 defaults (return.thresh 0.01, logfc.threshold 0.25, Wilcoxon test); the paper names no function, and the 0.20 and 0.10 floors of the inhibitory and oligodendrocyte sheets show the threshold was changed for those two
  - dot-plot marker panel for microglia (Fig. 2a, read from the panel): TYROBP, APOE, C1QC, C1QA, CD81, IFIT3, IFIT2, FYN, CD44, CD96
  - expression across inhibitory subclusters of the genes that differ between the sorted fractions is shown as violin plots (Extended Data Fig. 5b legend); the Results cite this panel for RBFOX1. This is a display of the step's output, no test is described
- Seed: UNSPECIFIED
- Discrepancy (text v Supplementary Data 1; no code exists): the text describes Astro_s2 by higher SLC1A2, NRXN1 and GPC5. In `Astro_markers` NRXN1 and GPC5 are positive markers of cluster 0 only (avg_log2FC 0.31 and 0.35) and SLC1A2 is a positive marker of clusters 0 and 2 (0.30 and 0.33). Which the dot plot of Fig. 2f follows could not be read.

### Step 12: Subcluster abundance test
- Tool: scCODA, version UNSPECIFIED (paper §Methods "Cell abundance statistical analysis"; Fig. 2 legend)
- Figure: Fig. 2b, 2g, Fig. 3c, Extended Data Fig. 3b, 3d
- Path: trunk
- Input: nuclei counts per sample and subcluster within each cell type, C1 to C4 v ADN2 to ADN5 (GSE287652)
- Output: credible effects; Micro_s1 is the only one
- Parameters:
  - reference = each subcluster in turn; called if credible in more than half of the runs; FDR < 0.05 (paper §Methods)
  - whether run per cell type (subclusters as the composition) or over all subclusters together = UNSPECIFIED (panels show percentages within a cell type)
  - MCMC settings = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 13: Pseudobulk differential expression per subcluster
- Tool: DESeq2, version UNSPECIFIED (paper §Methods)
- Figure: Fig. 2h, Fig. 3d, 3e; Supplementary Data 1 sheets `<Type>_s<n>_DGE`
- Path: trunk
- Input: counts aggregated by sample within each subcluster, C1 to C4 v ADN2 to ADN5 (GSE287652; excitatory subclusters come from step 16 and so also depend on the Leng et al. data)
- Output: per-gene statistics per subcluster
- Parameters:
  - same as step 9 (aggregation by sample and cluster; design, pre-filter and shrinkage UNSPECIFIED; adjusted P < 0.05 observed in the tables)
  - minimum nuclei or samples per subcluster to be tested = UNSPECIFIED
  - subclusters with a DGE sheet: Astro_s0, s2, s3; Micro_s0, s1, s2, s6; Oligo_s0 to s6; OPC_s0, s1; Inh_s0, s1, s2, s3, s5, s6, s7; Exc_s0. Subclusters without a sheet were either not tested or had no significant gene = UNSPECIFIED
  - Fig. 3e overlap: genes significant in both Inh_s0 (VIP) and Inh_s1 (PV)
- Seed: not applicable

### Step 14: Micro_s1 against published microglial signatures
- Tool: Wilcoxon rank-sum test (software UNSPECIFIED, R implied); orthogene (version UNSPECIFIED) for mouse-to-human 1-to-1 orthologues (paper §Methods, last sentences of "Differential gene expression analysis from sorted nuclei")
- Figure: Fig. 2c, 2d, 2e
- Path: trunk
- Input: Micro_s1 marker statistics from step 11 (GSE287652) and external gene lists (not in any deposit)
- Output: enrichment P values and Venn overlaps
- Parameters:
  - test = Wilcoxon rank-sum "on the rank-ordered log2FC or p-values" (paper §Methods); which of the two is used for which panel = UNSPECIFIED
  - gene sets = mouse DAM (Keren-Shaul et al. 2017), mouse activated-response microglia (Sala Frigerio et al. 2019), human MG3 / "M3-DAM" (Sun et al. 2023), mouse plaque-induced genes (Chen et al. 2020); which supplementary table and cut-off of each source paper = UNSPECIFIED
  - orthologue mapping = 1-to-1 human orthologues via orthogene, stated for the Chen et al. and Telese et al. sets (paper §Methods); for the DAM and ARM sets = UNSPECIFIED
  - definition of "genes enriched in Micro_s1" for the Venn diagrams = UNSPECIFIED. Observed: the Venn total for Micro_s1 is 260 genes in all three panels, which equals the number of positive Micro_s1 markers with `p_val_adj` < 0.05 in Supplementary Data 1
  - "significantly enriched exclusively in Micro_s1" implies the PIG test was run for every microglial subcluster; results for the others are not given
  - gene-set sizes read from the Venn panels: MG3 148 genes, 72 shared with Micro_s1 (Fig. 2d); PIGs 36 genes, 14 shared (Fig. 2e); mouse DAM 567 genes and mouse ARM 248 genes, 174 of them common to both lists; of the 260 Micro_s1 genes, 3 are shared with DAM only, 10 with ARM only and 7 with both, so 10 with DAM and 17 with ARM in all (Fig. 2c, re-read from the page image in the final check)
  - gene universe / ranked list tested against (all Micro_s1 marker rows, or all genes) = UNSPECIFIED
- Seed: not applicable
- Discrepancy (inside the paper; no code exists): the human MG3 state is attributed to reference 14 in Results, labelled "M3 in Sun et al." in the Fig. 2d legend, and attributed to reference 20 in the Discussion. This file follows the figure legend.

### Step 15: Plaque-induced gene sets among cell-type DEGs
- Tool: Wilcoxon rank-sum test; orthogene for 1-to-1 orthologues (paper §Methods)
- Figure: Extended Data Fig. 2e
- Path: branch(ED Fig. 2e)
- Input: microglia and oligodendrocyte results of step 9 (GSE287652) and the PIG and OLIG gene lists of Chen et al. 2020 (external)
- Output: enrichment P values
- Parameters:
  - test on rank-ordered log2FC or P values (paper §Methods); which = UNSPECIFIED
  - direction = genes upregulated in ADN (paper Results)
  - gene universe = UNSPECIFIED
  - panel content: the Extended Data Fig. 2e legend describes only the oligodendrocyte v OLIG Venn diagram; the microglia v PIG test (P = 0.0041) is in the Results text only
- Seed: not applicable

### Step 16: Excitatory neuron integration with Leng et al. and subclustering
- Tool: Seurat implied; method UNSPECIFIED (the Methods describe SCT integration only for step 5; not shown to apply here)
- Figure: Fig. 4b, Extended Data Fig. 4a
- Path: trunk
- Input: excitatory neurons of this study (GSE287652) and excitatory neurons of Leng et al. 2021 from EC of Braak 0 (3 donors) and Braak II (4 donors). The paper gives no accession for the Leng et al. data; the collection's index files that paper under GSE147528. Not in the benchmark deposit.
- Output: 12,924 nuclei (8,814 from this study, 4,110 from Leng et al.; Fig. 4b); 15 subclusters Exc_s0 to Exc_s14; markers in Supplementary Data 1 sheet `ExcN_markers`
- Parameters:
  - how the Leng et al. excitatory neurons were selected (their published labels or re-annotation) and how their data were processed = UNSPECIFIED
  - integration unit (dataset or sample) = UNSPECIFIED
  - clustering parameters = UNSPECIFIED
  - why 8,814 nuclei rather than 39 % of 27,706 (about 10,800) = UNSPECIFIED (consistent with only the eight compared samples being used, or with removal of some nuclei; not stated)
  - identities given in the text: Exc_s4 RELN, CALB1, BMPR1B; Exc_s12 RELN, GPC5; Exc_s5 and Exc_s6 RORB-enriched; Exc_s0 and Exc_s9 NPTX2 and LAMP5; Exc_s9 CBLN4. Fig. 4b dot-plot marker panel: RELN, CALB1, BMPR1B, GPC5, CUX2, PDGFD, RORB, DCC, BCL11B, ADRA1A, SEMA3C
  - stated reason for integrating (paper Results): low nuclei numbers per excitatory subtype in this study alone
  - expression of RBFOX1 and LAMP5 across excitatory subclusters is shown as violin plots (Extended Data Fig. 5d legend); display only, no test described
- Seed: UNSPECIFIED
- Discrepancy (text v Supplementary Data 1; no code exists): the text says NPTX2 is enriched in Exc_s0 and Exc_s9. In `ExcN_markers` the Exc_s9 row (avg_log2FC 0.52) has adjusted P = 1; the Exc_s0 row (1.74) is significant.

### Step 17: Excitatory subcluster abundance and RORB comparison
- Tool: scCODA for the ADN v control test (paper §Methods); method for the between-dataset RORB comparison UNSPECIFIED
- Figure: Extended Data Fig. 4b, 4c
- Path: branch(ED Fig. 4b-c)
- Input: subclusters from step 16 (GSE287652 plus the Leng et al. data)
- Output: no credible change for any excitatory subcluster in this study; in the Leng et al. samples a decrease of Exc_s5 and Exc_s6 at Braak II v 0
- Parameters:
  - scCODA settings as step 8 (reference rotation, majority rule, FDR < 0.05: paper §Methods; the rest UNSPECIFIED)
  - which samples enter the scCODA test = this study's C1 to C4 v ADN2 to ADN5 implied (paper Results: "our Braak 0 and II samples"); whether Leng et al. samples were modelled jointly = UNSPECIFIED
  - statistical test for the Leng et al. decrease = UNSPECIFIED (described as "a decrease", no P value)
- Seed: UNSPECIFIED

### Step 18: FANS-seq read processing
- Tool: fastp, version UNSPECIFIED; STAR 2.7.1a; edgeR, version UNSPECIFIED (paper §Methods "Differential gene expression analysis from sorted nuclei")
- Figure: none (feeds steps 19 and 21)
- Path: trunk
- Input: paired-end 50 bp bulk RNA-seq reads of the NeuN+/RBFOX1+ and NeuN+/RBFOX1- fractions, C1 to C4 and ADN2 to ADN5 (GSE287651, not in the benchmark deposit)
- Output: aligned reads, gene-level counts, RPKM
- Parameters:
  - fastp: adapter and low-quality base trimming; settings = UNSPECIFIED
  - STAR: reference hg38; annotation and options = UNSPECIFIED
  - gene-level counting tool and feature type (exon or whole gene, relevant for nuclear RNA) = UNSPECIFIED
  - RPKM for all genes per sample with edgeR (paper §Methods); gene length definition used for RPKM = UNSPECIFIED
  - library type (bears on trimming and counting): Trio RNA-seq kit (Tecan), sequenced on an Illumina NovaSeq SP flow cell, 50 bp paired-end (paper §Methods "RNA-sequencing")
- Model / reference: hg38
- Seed: not applicable

### Step 19: FANS-seq differential expression between sorted fractions
- Tool: DESeq2, version UNSPECIFIED (paper §Methods)
- Figure: Extended Data Fig. 5b; Supplementary Data 3 (not supplied)
- Path: branch(ED Fig. 5b)
- Input: counts from step 18 (GSE287651)
- Output: genes enriched in each fraction
- Parameters:
  - "standard comparison mode between two experimental groups" (paper §Methods)
  - pairing by donor = UNSPECIFIED
  - which samples (all, or controls only) = UNSPECIFIED
  - sign convention = inconsistent in the text (see Discrepancy)
- Seed: not applicable
- Discrepancy: the text reports RBFOX1-negative-enriched genes with positive log2FC (SP8 2.08, NR2F2 1.79) and with negative log2FC (CHRNA7 -2.0, CALB2 -2.10). Supplementary Data 3 was not supplied, so the direction of the contrast cannot be checked.

### Step 20: Excitatory subcluster markers in the sorted fractions
- Tool: Wilcoxon rank-sum test (paper §Methods; Extended Data Fig. 5e legend)
- Figure: Extended Data Fig. 5e
- Path: branch(ED Fig. 5e)
- Input: fraction contrast from step 19 (GSE287651) and excitatory subcluster markers from step 16
- Output: per-subcluster enrichment in P-value-significant genes and by log2FC
- Parameters:
  - two tests per subcluster: enrichment of its markers among P-value-significant genes, and on log2FC (legend); marker cut-off = UNSPECIFIED
  - cut-off defining "pvalue significant" genes of the fraction contrast (raw or adjusted P, threshold) = UNSPECIFIED
  - correction across the 15 subclusters = UNSPECIFIED
- Seed: not applicable

### Step 21: FANS-seq differential expression, ADN v control
- Tool: DESeq2, version UNSPECIFIED (paper §Methods)
- Figure: Fig. 5a (NeuN+/RBFOX1-), Fig. 5c (NeuN+/RBFOX1+); Supplementary Data 3 (not supplied)
- Path: trunk
- Input: counts from step 18, each fraction separately, C1 to C4 v ADN2 to ADN5 (GSE287651)
- Output: per-gene log2FC, P and adjusted P per fraction
- Parameters:
  - "standard comparison mode between two experimental groups" (paper §Methods)
  - covariates = UNSPECIFIED
  - significance = adjusted P values are quoted for the DEG counts; cut-off = UNSPECIFIED (0.05 is consistent with CBLN4 at Padj 0.037 counting as a DEG)
  - fold-change shrinkage = UNSPECIFIED
  - contrast direction = ADN over control (paper Results: NPTX2 -1.79 and CBLN4 -2.34 are "downregulated"; SNX31 2.33 is "upregulated")
  - gene pre-filter = UNSPECIFIED
- Seed: not applicable

### Step 22: Reelin-induced genes in the FANS-seq results
- Tool: Wilcoxon rank-sum test; orthogene for 1-to-1 orthologues (paper §Methods)
- Figure: Fig. 5h
- Path: trunk
- Input: ADN v control results of each fraction from step 21 (GSE287651) and the Reelin/ApoER2-regulated gene set of Telese et al. 2015 (external; the in-text citation number is broken, the figure labels the source)
- Output: enrichment P values; Venn overlap with the NeuN+/RBFOX1+ DEGs
- Parameters:
  - test on rank-ordered log2FC or P values (paper §Methods); which = UNSPECIFIED
  - gene set = genes transcriptionally induced by Reelin; size 1,325 in Fig. 5h (1,318 + 7); selection from the source paper = UNSPECIFIED
  - direction tested = Reelin-induced genes shifted down in ADN (paper Results)
  - Venn overlap uses the 32 NeuN+/RBFOX1+ DEGs of step 21 (Fig. 5h legend)
- Seed: not applicable

### Step 23: Snx31 in mouse Reelin-pathway knock-outs
- Tool: UNSPECIFIED (paper Results: "we explored a publicly available dataset of microarray gene expression analysis"; Fig. 5e legend: "Re-analysis of GEO dataset GSE94896")
- Figure: Fig. 5e
- Path: trunk
- Input: GSE94896 (Dillon et al. 2017), wild type and knock-outs of Vldlr, ApoER2, Vldlr/ApoER2, Dab1 and Reln (not in the benchmark deposit)
- Output: Snx31 expression by group
- Parameters:
  - grouping = functional Reelin signalling (WT, Vldlr KO, ApoER2 KO) v deficient (Vldlr/ApoER2 double KO, Dab1 KO, Reln KO) (Fig. 5e legend)
  - normalisation, probe choice = UNSPECIFIED
  - test = UNSPECIFIED (one asterisk in the panel)
- Seed: not applicable

## C. Results and conclusions

| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | Nuclei kept after quality control | 27,706 (Fig. 1b) | 1-3 |
| R2 | Global clustering | 34 clusters, numbered 0 to 33 (Fig. 1b, 1d) | 6 |
| R3 | Eight major cell types and their share of all nuclei | excitatory neurons 39 %; oligodendrocytes 28 %; inhibitory neurons 10 %; astrocytes 9.4 %; microglia 5.3 %; OPCs 4.6 %; pericytes 1.8 %; endothelial cells 1.2 %. Described as similar to Mathys et al. 2019 | 7 |
| R4 | No change in the abundance of any major cell type between control and ADN | scCODA, no credible effect (Fig. 1e, 1f) | 8 |
| R5 | Differentially expressed genes per major cell type (adjusted P < 0.05), up / down in ADN | astrocytes 499 (77 / 422); microglia 100 (9 / 91); oligodendrocytes 1,149 (250 / 899); OPCs 225 (60 / 165); inhibitory neurons 918 (166 / 752; Fig. 3a); excitatory neurons 1,324 (240 / 1,084; Fig. 4a). Counts from Supplementary Data 1. Downregulated genes outnumber upregulated ones in every cell type | 9 |
| R6 | Glial pathways (IPA, unadjusted P) | microglia: phagosome formation P = 6.2e-3. Astrocytes: protein ubiquitination 7.8e-5, aggrephagy 7.9e-4, cellular response to heat stress 5.1e-5. OPCs: heat stress 1.7e-3. Oligodendrocytes: heat stress 7.1e-4 (the Supplementary Data 2 value is 7.9e-4) | 10 |
| R7 | BIN1 up in ADN oligodendrocytes | log2FC 0.55, Padj 2.3e-3 (Supplementary Data 1; the text rounds to 0.5) | 9 |
| R8 | Subcluster numbers | OPCs 4; oligodendrocytes 8; microglia 7; astrocytes 5; inhibitory neurons 9; excitatory neurons 15 (integrated with Leng et al.) | 11, 16 |
| R9 | No abundance change in any OPC, oligodendrocyte, astrocyte or inhibitory neuron subcluster | scCODA, none credible (Fig. 2g, 3c; ED Fig. 3) | 12 |
| R10 | Micro_s1 is more abundant in ADN; it is the only glial subcluster with a credible abundance change | scCODA credible (asterisk, Fig. 2b) | 12 |
| R11 | Micro_s1 has a disease-associated-microglia profile | markers include TYROBP, APOE, CLEC7A, CTSZ, CD63 (Supplementary Data 1: avg_log2FC 0.26 to 0.59, all adjusted P < 1e-7) | 11 |
| R12 | Micro_s1 genes are enriched for published signatures | mouse DAM and mouse ARM: Wilcoxon P < 2.2e-16 each (Fig. 2c; 260 Micro_s1 genes; 10 shared with DAM and 17 with ARM, counting the 7 shared with both in each). Human MG3 (Sun et al. 2023): P < 2.2e-16 (Fig. 2d; 72 shared of 148). Mouse PIGs (Chen et al. 2020): P = 1.2e-9, significant only for Micro_s1 (Fig. 2e; 14 shared of 36) | 14 |
| R13 | Genes up in ADN microglia are enriched for PIGs, and genes up in ADN oligodendrocytes for the OLIG module | Wilcoxon P = 0.0041 and P < 2.2e-16 (ED Fig. 2e) | 15 |
| R14 | Astro_s3, with reactive markers GFAP, CD44, TNC, trends towards higher abundance in ADN | not significant by scCODA (Fig. 2g) | 11, 12 |
| R15 | Astro_s2 has the most DEGs of the astrocyte subclusters; AQP4 is its top upregulated gene | 320 DEGs (98 up, 222 down); AQP4 log2FC 1.23, Padj 3.67e-7 (Fig. 2h). Other astrocyte subclusters: Astro_s0 54, Astro_s3 15 | 13 |
| R16 | Inhibitory neuron pathways | integrin cell surface interactions P = 6.5e-4; tight junction and gap junction signalling P = 0.013 each; eNOS signalling P = 7.9e-7 (Fig. 3a) | 10 |
| R17 | Inhibitory neuron genes | FBN2 up (log2FC 1.3, Padj 1.5e-5); SNX31 up (1.89, Padj 9.3e-4); RELN down (-0.66, value 3.5e-2, which is the adjusted P in Supplementary Data 1); SPRY4-AS1 down (-1.5, Padj 2.7e-3); FGF1 down (-0.9, Padj 1.1e-2) | 9 |
| R18 | Inhibitory subclusters cover the main interneuron classes, with no abundance change | nine subclusters; VIP (Inh_s0), PV (Inh_s1), SST (Inh_s3), PV-CA8 (Inh_s8), LAMP5-NRG1 (Inh_s5), LAMP5-CA13 (Inh_s6) | 11, 12 |
| R19 | VIP and PV interneurons carry most of the subcluster-level changes | Inh_s0 154 DEGs (20 up, 134 down); Inh_s1 251 DEGs (16 up, 235 down); 68 shared (2 up, 66 down; Fig. 3e), among them SPDYE2, SPDYE3, SPDYE21P, SPRY4-AS1, BCL2L14, UBE3A, ENO4, TMEM232. ENC1 up in VIP (1.31, Padj 2.6e-3). FGF1 down in PV (-1.97, Padj 3.3e-4). Other inhibitory subclusters: Inh_s2 65, s3 14, s7 10, s6 3, s5 2 | 13 |
| R20 | Excitatory neuron pathways | CREB signalling P = 0.003; nNOS signalling P = 0.03 (0.028 in Supplementary Data 2); HIF1-alpha signalling P = 0.028 (Fig. 4a) | 10 |
| R21 | RELN strongly down and SNX31 up in ADN excitatory neurons | RELN log2FC -2.88, Padj 4.2e-4; SNX31 log2FC 2.25, Padj 2.6e-5 | 9 |
| R22 | Integrated excitatory neurons | 12,924 nuclei (8,814 + 4,110); 15 subclusters; samples of both datasets mix (ED Fig. 4a) | 16 |
| R23 | Two RELN-enriched excitatory subclusters, proposed as the vulnerable layer II neurons | Exc_s4 (RELN avg_log2FC 2.72; also CALB1 2.62 and BMPR1B 2.30) and Exc_s12 (RELN 3.09; GPC5 4.69, detected in 100 % of its nuclei). In situ hybridisation (wet lab) places RELN+ GPC5+ neurons in layer II islands and RELN+ BMPR1B+ neurons mostly in layer III | 16 |
| R24 | No abundance change in any excitatory subcluster, including the layer II candidates. RORB-enriched Exc_s5 and Exc_s6 decrease at Braak II in the Leng et al. samples but not in this study's samples | ED Fig. 4b, 4c; no P values given | 17 |
| R25 | Few DEGs in excitatory subclusters | only Exc_s0 has a DGE table, with 8 genes (1 up, 7 down) | 13 |
| R26 | NPTX2 and CBLN4 are enriched in LAMP5-expressing excitatory subclusters | NPTX2 in Exc_s0 (avg_log2FC 1.74) and Exc_s9 (0.52, not significant after adjustment in Supplementary Data 1); CBLN4 in Exc_s9 (log2FC 1.44, Padj 0.0089) | 16 |
| R27 | The sorted fractions differ as designed | NeuN+/RBFOX1+: LHX6 (log2FC 3.24, Padj 2.3e-12), SP9 (1.70, 0.031), SST (3.07, 3.2e-3), PVALB (2.94, 1.6e-4). NeuN+/RBFOX1-: SP8 (2.08, 0.015), NR2F2 (1.79, 1.1e-4), CHRNA7 (-2.0, 4.8e-15), CALB2 (-2.10, 2.0e-4); VIP and NDNF not enriched | 19 |
| R28 | Layer V excitatory neuron markers are enriched in the RBFOX1+ fraction, layer II/III markers in the RBFOX1- fraction, and layer II RELN+ neurons are split between both | ED Fig. 5d, 5e; no numbers in the text | 20 |
| R29 | NeuN+/RBFOX1- fraction, ADN v control | 10 DEGs (so 8 up, 2 down); the only two downregulated are NPTX2 (log2FC -1.79, Padj 0.0011) and CBLN4 (-2.34, Padj 0.037) (Fig. 5a) | 21 |
| R30 | NeuN+/RBFOX1+ fraction, ADN v control | 32 DEGs, 7 up and 25 down. Top downregulated FGF1. LRP8 down (-1.19, Padj 8.5e-3). Nominal only: RELN (-2.42, P 9.5e-3), DAB1 (-0.54, P 1.5e-2). Top upregulated SNX31 (2.33, Padj 4.72e-4) (Fig. 5c). GPC5 nominally down "in our sorted neurons" (-2.48, P 0.013; fraction not stated) | 21 |
| R31 | Reelin-induced genes are downregulated in ADN in both fractions | Wilcoxon P = 1.04e-4 (RBFOX1+) and 1.31e-5 (RBFOX1-). Seven of the 32 RBFOX1+ DEGs are Reelin-regulated: ADTRP, SPRY4, TRIB2, LBH, PNOC, RPH3A, DUSP6 (Fig. 5h) | 22 |
| R32 | Snx31 is higher in mouse models with deficient Reelin signalling | Dab1 KO, Reln KO and Vldlr/ApoER2 double KO above WT, Vldlr KO and ApoER2 KO; roughly 85 v 45 expression units read from Fig. 5e; one asterisk | 23 |
| R33 | RBFOX1 expression by subcluster, the basis for the sorting design | higher in Inh_s1 (PV), Inh_s3 (SST), Inh_s8 (PV-CA8), Inh_s5 (LAMP5-NRG1) and Inh_s6 (LAMP5-CA13) (ED Fig. 5b). Supplementary Data 1 `InhN_markers` agrees: RBFOX1 is a positive marker of exactly these five (avg_log2FC 0.22 to 0.41) and a negative one of Inh_s0, s2, s4, s7 | 11 |
| R34 | Exc_s0 and Exc_s9 are LAMP5-enriched and fall in the NeuN+/RBFOX1- fraction | LAMP5 avg_log2FC 1.45 (Exc_s0) and 1.65 (Exc_s9) in `ExcN_markers`; fraction assignment from ED Fig. 5d, 5e, no numbers in the text | 16, 20 |
| R35 | Astro_s3 carries reactive-astrocyte markers | GFAP avg_log2FC 0.53, CD44 1.08, TNC 0.99, all adjusted P < 1e-60 (`Astro_markers`; Fig. 2f) | 11 |
| R36 | FGF1 is the top downregulated gene of the NeuN+/RBFOX1+ fraction, matching its decrease in PV interneurons by snRNA-seq | no FANS-seq value in the text; snRNA-seq Inh_s1 log2FC -1.97, Padj 3.3e-4 | 21, 13 |
| C1 | At the onset of AD neuropathology in the EC there is no detectable loss or gain of any major cell type or neuronal subpopulation | R4, R9, R18, R24 | 8, 12, 17 |
| C2 | Microglia and oligodendrocytes already respond to amyloid: a disease-associated-microglia-like state expands, and both cell types switch on plaque-induced genes | R10 to R13, R7 | 11, 12, 14, 15 |
| C3 | Astrocytic AQP4 upregulation suggests an early change in glymphatic function | R15 | 13 |
| C4 | PV and VIP interneurons show early transcriptional abnormality without cell loss | R18, R19 | 12, 13 |
| C5 | Reelin signalling is dysregulated in EC neurons at the time and place tau pathology starts: RELN is down in excitatory and inhibitory neurons, and its receptor gene LRP8, its transducer DAB1 and its transcriptional targets are down in sorted neurons | R17, R21, R30, R31. Also rests on wet-lab work: Dab1 immunofluorescence in ECII Reelin-positive neurons (more Dab1-positive and nuclear in controls, less and cytoplasmic in ADN) | 9, 21, 22 |
| C6 | SNX31 upregulation marks failing Reelin/ApoER2 signalling and may compensate for it | SNX31 up in both neuronal classes by snRNA-seq and in the RBFOX1+ fraction (R17, R21, R30); up in Reelin-deficient mice (R32). Also rests on wet-lab work: SNX31 binds the ApoER2 intracellular domain in a yeast assay, and SNX31 is detected in RELN+ GPC5+ ECII neurons at Braak II by in situ hybridisation | 9, 21, 23 |
| C7 | NPTX2 and CBLN4, both early AD biomarkers, are transcriptionally downregulated in neurons surrounding ECII, probably a LAMP5-positive layer II/III pyramidal population | R29, R26. Also rests on in situ hybridisation: 60.8 % of LAMP5+ layer II/III neurons express NPTX2, 62 % express CBLN4, 42 % express both | 21, 16 |

## D. Provenance

- PDF pages for methods: Methods are on PDF pages 11 to 13. The computational methods ("Differential gene expression analysis from sorted nuclei", "Single-nucleus RNA sequencing data analysis", "Cell abundance statistical analysis") are on page 12. Data availability is on page 14. Figure panels were read from pages 3, 4, 6, 7 and 9.
- Traceability:
  - No Supplementary Note or Supplementary Methods is cited, so there are no "(methods)" pointers to resolve beyond the Methods section itself.
  - The gene-set test (Wilcoxon rank-sum on rank-ordered log2FC or P values; orthogene) is described under the FANS-seq heading, but the same sentences name the Chen et al. gene sets, which the paper applies to snRNA-seq results. It is therefore attributed to steps 14, 15, 20 and 22.
  - Step 16, integration method: the SCT integration of step 5 is not attributed to step 16. Step 16 integration method = UNSPECIFIED (trunk step 5 uses SCT integration; not shown to apply here).
  - Step 15 is classed as a branch because its only panel is Extended Data Fig. 2e. Note that the abstract's statement about oligodendrocytes responding to amyloid rests on this panel alone.
  - Steps 9, 11, 13: the adjusted-P cut-off of 0.05, the evidence for fold-change shrinkage and the marker-table thresholds are observations from Supplementary Data 1, reached from the trunk panels through the "(Supplementary Data 1)" pointers in Results. They are recorded as observed, not as stated parameters.
  - Step 10: the tool name comes only from a column header in Supplementary Data 2, reached through the "(Supplementary Data 2)" pointers in Results.
  - Checked in review, no move needed: every supplement-sourced value on a trunk step (steps 9, 10, 11, 13, 14, 16) is reached by a "(Supplementary Data 1)" or "(Supplementary Data 2)" call-out in the Results sentence for that step's own trunk panel. Supplementary Data 3, the source for steps 19 and 21, was not supplied, so nothing from it is recorded on any step.
  - Step 17 takes its scCODA rule from the Methods paragraph "Cell abundance statistical analysis", which covers "the different cell subpopulations identified with snRNA-seq" without naming a panel; it is kept on the branch.
  - Figure-panel numbers re-read in review from the PDF page images: Fig. 4a (1,084 down, 240 up), Fig. 4b (8,814 + 4,110 = 12,924 nuclei), Fig. 2b (samples C1 to C4, ADN2 to ADN5; asterisk on Micro_s1), Fig. 2a (dot-plot genes), Fig. 2c to 2e (Venn counts: 240 / 3 / 10 / 7 / 390 / 167 / 64; 188 / 72 / 76; 246 / 14 / 22).
- Least certain trunk parameters:
  - Whether C5 and ADN1 nuclei are part of the 27,706 nuclei, the integration and the clustering (step 4). Text and figures point in different directions.
  - The DESeq2 design and whether fold changes were shrunk (steps 9, 13). Only the supplementary table's numbers hint at shrinkage.
  - The UMI filter "top 1% of all neurons" (step 3): the wording is unclear and the pooling is not stated.
- Supplementary files read: `media-1.xlsx` (Supplementary Data 1: DGE and marker tables per cell type and subcluster, 36 sheets: 6 marker sheets, 6 cell-type DGE sheets, 24 subcluster DGE sheets); `media-2.xlsx` (Supplementary Data 2: IPA canonical pathways per cell type, 6 sheets).
- Code files read: none; the paper links no code.
- Could not open or resolve:
  - Supplementary Table 1 (donor information): cited, not supplied.
  - Supplementary Data 3 (FANS-seq differential expression): cited, not supplied.
  - Extended Data Figs. 1 to 6: only the legends are in the PDF; the images were not supplied.
  - References 23 and 65 are printed as "INVALID CITATION" in the preprint. From the figure labels they are Chen et al., Cell 2020 (plaque-induced genes) and Telese et al., Neuron 2015 (Reelin-regulated genes).
  - The GEO deposit itself was not opened for this file; its description comes from `/home/claude/cdc/data_readme.md`. The deposit files are not in this workspace (only the papers and supplements were staged), so the sample membership of the 27,706 nuclei and the content of the excitatory subset object remain unchecked.
  - Intra-paper inconsistencies are recorded on Discrepancy lines of steps 9, 10, 11, 14, 16 and 19. They are text-versus-table or text-versus-figure differences; with no code there is no paper-versus-code discrepancy.
