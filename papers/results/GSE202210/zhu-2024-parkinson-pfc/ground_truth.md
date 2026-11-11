# Ground truth: Single-nucleus transcriptomics of the Parkinson's disease prefrontal cortex

Source: Zhu B. et al. (2024), Single-cell transcriptomic and proteomic analysis of Parkinson's disease brains. Sci. Transl. Med. 16, eabo1997. DOI 10.1126/scitranslmed.abo1997. Code: none. The paper links no analysis code of its own; everything below comes from the paper text, the supplementary PDF and data file S1 (tables S1 to S5). One third-party tool repository named in the Methods was cloned to read its defaults: https://github.com/Teichlab/cellphonedb at 08a187a6f29fa749a18ee9018ce55a3fbcd170ac (tag v2.0.0, pinned by paper).

Accessions used below: **GSE202210** (single-nucleus RNA-seq of the 12 donors; the only data the agent under test holds), **PXD030142** (proteomics, PRIDE), **phs000089.v3.p2** (GWAS summary statistics, dbGaP), and published tables of other papers (no accession given in this paper).

## A. Workflow (decision level)

0. Input — per-sample gene-by-nucleus UMI count matrices for 12 donors (GSE202210) — state: aligned, UMI-counted and (not confirmed) cell-called; no filtering, labels or normalisation applied, produced by authors {trunk}
1. Alignment and counting `[upstream]` — Cell Ranger 3.1.0 — custom pre-mRNA GRCh38-3.0.0 reference so that intronic reads are counted {trunk}
2. Nucleus filtering — Seurat — keep nuclei with 200 to 7000 detected genes; no other filter stated {trunk}
3. Per-sample normalisation and variable-gene selection — Seurat 4.0.2 — each sample handled independently, top 2000 variable genes {trunk}
4. Integration of the 12 samples — Seurat FindIntegrationAnchors + IntegrateData — anchor-based integration with sample as the batch unit {trunk}
5. PCA, clustering and UMAP — Seurat — all nuclei from both groups clustered jointly into 12 clusters {trunk}
6. Cell-type annotation — manual, known markers — 12 clusters assigned to 8 major types (ExN1-3, InN1-3, Oligo, OPC, Astro, MG, Endo, T cells) {trunk}
7. Cell-type marker genes — tool UNSPECIFIED — top markers per cluster for the heatmap and for the later protein-module comparison {trunk}
8. Composition comparison PD versus HC — Wilcoxon rank-sum test (R) — tested on per-donor counts and proportions, 6 versus 6 {trunk}
9. Covariate check by multidimensional scaling of pseudobulk profiles — tool UNSPECIFIED — per donor and cell type, coloured by sex, age band, PMI band and diagnosis {branch: fig. S3A-D}
10. Variance partition `[branch-only]` — variancePartition — sex, age, PMI, cell type and individual as variables on normalised cell-type pseudobulk {branch: fig. S3E}
11. Differential expression PD versus HC within each major cell type — Seurat FindMarkers, Wilcoxon rank-sum across nuclei — default thresholds; T cells by fold change alone {trunk}
12. GO enrichment of up- and down-regulated DEGs per cell type — clusterProfiler enrichGO — BP, CC and MF; background all protein-coding genes in the data {trunk}
13. Correlation of Lewy pathology score with neuronal expression `[supplement-only for the normalisation]` — Pearson correlation on donor-level pseudobulk of excitatory and inhibitory neurons — library-size-normalised summed counts; top 10 % positively correlated genes to GO; per-gene fits for protein-folding genes {trunk}
14. PARK genes and *GBA* — Seurat plots; Pearson correlation as in step 13 — expression by diagnosis and cell type; correlation with Lewy score in neurons {trunk}
15. GWAS-derived gene set and its cell-type expression — UTMOST (Python) on external GWAS summary statistics; t-test z-scores in the snRNA data — joint-tissue and frontal-cortex (BA9) gene sets, Bonferroni P < 0.05 {trunk}
16. RNA velocity — scVelo — PD and HC processed separately, default settings; also three individual donors {branch: fig. S7-S8}
17. Cell-cell communication — CellPhoneDB v2.0.0 statistical analysis — run separately on HC and PD with expression threshold 0.02; compare numbers of significant ligand-receptor pairs {trunk}
18. Proteome quantification and differential abundance — Progenesis QI 4.2 + Mascot 2.7; two-sided t-test — uncorrected P < 0.05 {branch: Fig. 5A-C}
19. Protein co-expression modules and cell-type marker enrichment — WGCNA blockwiseModules; one-tailed Fisher/hypergeometric test — PD and HC together, soft-threshold power 12 {branch: Fig. 5D-F}
20. RNA co-expression modules per cell type and overlap with protein modules — WGCNA — module overlap test {branch: fig. S9}
21. Comparison with Alzheimer's disease snRNA-seq DEGs (Mathys et al. 2019) — over-representation test of overlapping DEGs and GO terms per cell type {trunk}
22. Comparison with other published snRNA-seq sets (Sun et al. 2023 microglia; Kamath et al. 2022 dopamine neurons) — overlap of DEGs and GO terms {branch: fig. S10}
23. Comparison with the Alzheimer's disease proteome (Ping et al. 2018) — two-sided t-test, overlap of proteins and pathways {branch: Fig. 6D-E}

Tags: `[upstream]` for a step done before the code's input existed, by whoever produced that input; `[code-only]` for a step in the code but not the paper; `[paper-only]` for the reverse; `[supplement-only]` for a step described only in the supplement; `[branch-only]` for a branch split out from a trunk step because its parameters differ. Every line ends with `{trunk}` or `{branch: <terminal figure>}`.

Not given steps (wet-lab, by the collection's scope rule): phospho-S129 α-synuclein immunohistochemistry and scoring (Fig. 2A-B; its per-donor score is an input to steps 13 and 14), RNAscope in situ hybridisation with QuPath quantification (figs S2, S4), and mass-spectrometry sample preparation and acquisition.

## B. Full parameter record

### Step 0: Input
- Loaded by: no code available. The Methods start from Cell Ranger output and then filter nuclei in Seurat (paper §Methods, "Single-cell data alignment"; "Single-cell quality control, clustering, and cell type annotation").
- Object: gene-by-nucleus UMI count matrices, 12 samples (6 PD, 6 HC), accession GSE202210. The collection's deposit inspection (data_readme.md) records "6 PD vs 6 ctrl, raw counts only". File format and per-file dimensions: UNSPECIFIED (not recorded in data_readme.md for this series; the paper says only "processed data of the gene expression matrix").
- Already done to it: alignment and UMI counting with intronic reads included (authors; paper §Methods "Single-cell data alignment"). Cell calling: presumed done by Cell Ranger, UNSPECIFIED whether the deposited matrices are the filtered or the raw droplet matrices.
- Not yet done to it: nucleus filtering (step 2), normalisation, integration, clustering, annotation. No per-nucleus metadata and no cell-type labels ship with the deposit.
- Evidence: paper §Data and materials availability ("raw sequencing data of fastq files and processed data of the gene expression matrix"); data_readme.md row for GSE202210 ("raw counts only"). The 33,538 features implied by table S3 (see step 11) match the 10x GRCh38-3.0.0 gene annotation.

### Step 1: Alignment and counting [upstream]
- Tool: Cell Ranger 3.1.0 (version source: paper §Methods "Single-cell data alignment")
- Figure: none (feeds step 2); mapping statistics in table S1
- Path: trunk
- Input: FASTQ, 12 libraries (SRA under GSE202210)
- Output: per-sample count matrices
- Parameters:
  - reference = custom "pre-mRNA" reference built from 10x GRCh38_3.0.0 so that unspliced pre-mRNA and mature mRNA both map (paper §Methods)
  - how the pre-mRNA reference was built (GTF edit, mkref options) = UNSPECIFIED
  - expected cells / force-cells / chemistry flags = UNSPECIFIED
  - library chemistry = 10x Chromium Single Cell 3′ Reagent Kit v3; sequencer Illumina NovaSeq 6000 S4 (paper §Methods "Droplet-based single-nucleus RNA sequencing")
- Model / reference: GRCh38_3.0.0 (10x Genomics), pre-mRNA version (paper §Methods)
- Seed: not applicable
- Discrepancy: Results give "an average sequencing depth of 100,000 reads per nucleus"; Methods give "50,000 to 100,000 reads per nucleus".
- Reported outcome: about 300 million reads per sample; on average 90.0 % of reads mapped to the genome and 79.1 % to intronic plus exonic regions (paper §Methods; per-sample mapping ratio in table S1, 0.735 to 0.953)

### Step 2: Nucleus filtering
- Tool: Seurat 4.0.2 (version source: paper §Methods "Single-cell quality control, clustering, and cell type annotation")
- Figure: fig. S1D-F; table S1
- Path: trunk
- Input: per-sample count matrices (GSE202210)
- Output: 77,384 nuclei
- Parameters:
  - minimum genes per nucleus = 200 (paper §Methods; "poor-quality nuclei")
  - maximum genes per nucleus = 7000 (paper §Methods; "potential doublets")
  - mitochondrial-fraction filter = none stated; table S1 reports "Mitochondrial rate < 2 %" for every sample. Whether a threshold was applied: UNSPECIFIED
  - UMI-count filter = UNSPECIFIED (none stated)
  - gene-level filter (minimum cells per gene) = UNSPECIFIED
  - doublet detection beyond the gene-count ceiling = none stated
  - ambient RNA correction = none stated
- Seed: not applicable
- Discrepancy: the per-donor "Cell number" column of table S1 sums to 35,267 for HC and 42,294 for PD (77,561 in all); table S2 and the text give 35,090 for HC and 77,384 in all. The PD totals agree; the HC totals differ by 177 nuclei, unexplained. The figures follow table S2.

### Step 3: Per-sample normalisation and variable-gene selection
- Tool: Seurat 4.0.2 (paper §Methods)
- Figure: none (feeds step 4)
- Path: trunk
- Input: filtered nuclei, one object per sample (GSE202210)
- Output: normalised per-sample objects with variable genes
- Parameters:
  - handled per sample, independently = yes ("We normalized and identified variable features for each dataset independently", paper §Methods)
  - number of variable genes = 2000 per sample (paper §Methods)
  - normalisation method (log-normalisation or SCTransform), scale factor = UNSPECIFIED
  - variable-gene selection method = UNSPECIFIED
- Seed: not applicable

### Step 4: Integration of the 12 samples
- Tool: Seurat 4.0.2, FindIntegrationAnchors then IntegrateData (paper §Methods)
- Figure: Fig. 1A-C (integrated embedding coloured by type, diagnosis, individual)
- Path: trunk
- Input: 12 per-sample objects (GSE202210)
- Output: one integrated object
- Parameters:
  - batch unit = sample (individual); all 12 integrated together, PD and HC jointly (paper §Results, §Methods)
  - anchor features = the per-sample variable genes (2000); exact feature-selection call = UNSPECIFIED
  - dimensions used for anchors, reduction (CCA or reciprocal PCA), k.anchor, reference samples = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 5: PCA, clustering and UMAP
- Tool: Seurat 4.0.2 (paper §Methods); UMAP (McInnes et al. 2018, cited in §Results)
- Figure: Fig. 1A-C; fig. S1G
- Path: trunk
- Input: integrated object (GSE202210)
- Output: 12 clusters; two-dimensional UMAP
- Parameters:
  - scaling, variables regressed = UNSPECIFIED
  - PCA = run on the integrated data, after IntegrateData (paper §Methods "Single-cell quality control, clustering, and cell type annotation": "...integrating all of the datasets together and dimensionality reduction using principal components analysis")
  - number of principal components = UNSPECIFIED
  - neighbour graph k = UNSPECIFIED
  - clustering function, algorithm and resolution = UNSPECIFIED (the Methods name no clustering call at all; the paper says only "we clustered all nuclei jointly across the 12 individuals ... to produce 12 transcriptionally distinct clusters")
  - UMAP parameters = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 6: Cell-type annotation
- Tool: manual annotation from known marker genes "and the entire single-nucleus gene expression matrix" (paper §Methods; fig. S1G)
- Figure: Fig. 1A, 1D; fig. S1G
- Path: trunk
- Input: 12 clusters (GSE202210)
- Output: 8 major cell types in 12 clusters: ExN1, ExN2, ExN3, InN1, InN2, InN3, Oligo, OPC, Astro, MG, Endo, T cells
- Parameters:
  - markers = *SLC17A7* (excitatory neurons), *GAD1* (inhibitory neurons), *AQP4* (astrocytes), *ITGAM* (microglia), *MBP* (oligodendrocytes), *PDGFRA* (OPC), *CLDN5* (endothelial), *CD3E* (T cells); *GRIN1* (all neurons) in fig. S1G (paper §Results; fig. S1G legend)
  - whether neuronal subclusters came from the first clustering or from a second round = UNSPECIFIED (12 clusters = 3 + 3 + 6 suggests the first clustering)
  - reference-based label transfer = none stated
- Seed: not applicable

### Step 7: Cell-type marker genes
- Tool: UNSPECIFIED (version: Seurat 4.0.2 is the stated package for "downstream analysis"; the marker call itself is not described)
- Figure: Fig. 1D; feeds step 19 (Fig. 5F)
- Path: trunk
- Input: annotated nuclei (GSE202210)
- Output: top marker genes per cluster
- Parameters:
  - test, thresholds, number of genes shown = UNSPECIFIED (three per cluster are named in the text)
- Seed: not applicable

### Step 8: Composition comparison PD versus HC
- Tool: Wilcoxon rank-sum test, R function wilcox.test (paper §Methods; fig. S1H legend). R version UNSPECIFIED
- Figure: Fig. 1E; fig. S1H; table S2
- Path: trunk
- Input: nuclei per cell type per donor (GSE202210)
- Output: per-type counts and proportions by group; P values
- Parameters:
  - unit = donor (6 PD versus 6 HC); both the count and the proportion of a cell type per donor were tested (fig. S1H: T-cell counts P = 0.04, T-cell proportion P = 0.02)
  - sidedness, exact or approximate P, multiple-testing correction = UNSPECIFIED (no correction mentioned)
  - denominator for proportions = all nuclei of the donor (implied by table S2; not stated)
  - which cell types were tested = T cells and microglia are reported; others UNSPECIFIED
  - microglia P = 0.09 (paper §Results) = whether from the per-donor count or the per-donor proportion UNSPECIFIED (the sentence names both "more microglia and higher percentages")
- Seed: not applicable

### Step 9: Covariate check by multidimensional scaling of pseudobulk profiles
- Tool: UNSPECIFIED (the legend keys "cluster_id" and "group_id" in fig. S3 are the names used by the muscat R package's pseudobulk MDS plot; the paper does not name the tool)
- Figure: fig. S3A-D
- Path: branch(fig. S3A-D)
- Input: counts aggregated per donor and cell type (GSE202210)
- Output: MDS plots coloured by sex, age band (70s, 80s, 90s), PMI band (5, 10, 15 h) and diagnosis
- Parameters:
  - aggregation, normalisation, distance, genes used = UNSPECIFIED
- Seed: not applicable

### Step 10: Variance partition [branch-only]
- Tool: variancePartition (Hoffman and Schadt 2016, ref. 11); version UNSPECIFIED
- Figure: fig. S3E
- Path: branch(fig. S3E)
- Input: "normalized cell type-specific pseudobulk data" (GSE202210)
- Output: per-gene fraction of variance explained by each variable
- Parameters:
  - variables = sex, age, PMI, cell type, individual (patient ID) (paper §Results)
  - diagnosis as a variable = not included (the paper attributes the individual term to having both groups)
  - fixed versus random effects, normalisation, gene filter = UNSPECIFIED
- Seed: not applicable

### Step 11: Differential expression PD versus HC within each major cell type
- Tool: Seurat FindMarkers, Wilcoxon rank-sum test (paper §Methods "Differential expression analysis"; Seurat 4.0.2 stated)
- Figure: Fig. 1F; table S3; feeds steps 12, 13, 21, 22
- Path: trunk
- Input: annotated nuclei (GSE202210), grouped into 8 major types (the three ExN and the three InN subclusters pooled; table S3 has one sheet each for ExN, InN, Oligo, Astro, MG, OPC, Endo, T cells)
- Output: per-type DEG tables (p_val, avg_logFC, pct.1, pct.2, p_val_adj)
- Parameters:
  - unit of test = nucleus (cell-level test, PD nuclei versus HC nuclei of the type); no donor term, no covariates (paper §Methods)
  - direction = PD over HC (paper §Methods)
  - thresholds, all types except T cells = "default parameters" (paper §Methods); Fig. 1F legend: log fold change > 0.25 and adjusted P < 0.05. Table S3 is consistent with a minimum |avg_logFC| of 0.25 and a minimum detection fraction of about 0.10 in at least one group
  - thresholds, T cells = |log fold change| > 0.75 "with no other constraints" (paper §Methods; Fig. 1F legend)
  - P-value adjustment = Fig. 1F legend says "FDR-corrected"; table S3 shows p_val_adj = p_val × 33,538, that is Bonferroni over all features (see Discrepancy)
  - assay and slot tested (uncorrected RNA or integrated values), log base of the fold change = UNSPECIFIED (see Discrepancy)
  - restriction of the reported counts to protein-coding genes = not stated (see Discrepancy)
  - what table S3 holds (data file S1, opened) = ExN, InN, Oligo, Astro, MG and OPC sheets hold 54, 22, 104, 248, 376 and 33 rows, nearly all with p_val_adj < 0.05; the Endo sheet (723 rows) and the T-cell sheet (1647 rows) are not filtered on P (largest p_val 0.87 and 1) and hold every gene with |avg_logFC| ≥ 0.25 and detection ≥ 0.10 in one group. In every sheet the smallest |avg_logFC| is 0.25 and the smallest larger-of-pct.1/pct.2 is 0.10 to 0.17
  - T cells in table S3 = |avg_logFC| > 0.75 with no P filter gives 17 up and 24 down (Fig. 1F: 16 and 27); only 2 T-cell genes have p_val_adj < 0.05
- Seed: not applicable
- Discrepancy: (a) the Methods give Seurat 4.0.2, whose FindMarkers output column is avg_log2FC; table S3 has avg_logFC, the Seurat 3 column name (natural log). The version or log base actually used for this step is therefore uncertain. (b) Legend says FDR, table shows Bonferroni; the figure counts follow the table's p_val_adj. (c) Counting table S3 rows with p_val_adj < 0.05 gives more genes than Fig. 1F for every type except T cells (ExN 13 up and 40 down against 10 and 37; InN 7 and 12 against 4 and 8; Oligo 62 and 42 against 48 and 39; Astro 144 and 89 against 133 and 83; MG 202 and 162 against 178 and 135; OPC 24 and 8 against 23 and 7; Endo 37 and 23 against 36 and 22). For T cells the stated rule (|avg_logFC| > 0.75, no P filter) gives 17 up and 24 down in table S3 against 16 and 27 in Fig. 1F, so the T-cell down count in the figure is larger than the table supports and a coding-gene filter cannot explain it. Removing gene symbols that look non-coding brings the counts close to the figure, so the figure probably counts protein-coding genes only; this is an inference, not stated. (d) The Methods say both that T cells used a 0.75 fold-change threshold and that "the parameters were set to the default values for all of the cell types". Fig. 1F follows the first statement. (e) The Discussion says microglia had "135 up-regulated and 178 down-regulated" DEGs; Fig. 1F gives 178 up and 135 down, and table S3 also has more up than down (202 and 162 at p_val_adj < 0.05), so the Discussion has the two numbers reversed.

### Step 12: GO enrichment of DEGs
- Tool: clusterProfiler, function enrichGO (paper §Methods "GO pathway analysis"); version UNSPECIFIED
- Figure: Fig. 1G (up-regulated), Fig. 1H (down-regulated); table S3
- Path: trunk
- Input: up- and down-regulated DEGs per cell type from step 11 (GSE202210)
- Output: enriched GO terms per cell type and direction
- Parameters:
  - ontologies = biological process, cellular component, molecular function (paper §Methods)
  - background = all protein-coding genes in the single-nucleus data (paper §Methods)
  - other parameters = "default values" (paper §Methods); the values are not given
  - test = hypergeometric with FDR correction (Fig. 6B legend, which describes the GO terms of this step's output: "differentially expressed (DE) GO terms (hypergeometric test, FDR correction)"; the same wording in the Fig. 5C legend for the proteome); significance P < 0.05, FDR (paper §Results, "Cross-neurodegenerative disease comparisons")
  - plotting priority = biological process, then cellular component, then molecular function (paper §Methods)
  - "normalized z-score for each pathway" shown in Fig. 1G-H = definition UNSPECIFIED
  - number of terms shown per cell type = about five; rule UNSPECIFIED
  - organism database and its version = UNSPECIFIED
- Seed: not applicable

### Step 13: Correlation of Lewy pathology score with neuronal expression
- Tool: Pearson correlation (paper §Results; supplement §"Phospho-α-synuclein staining"); software UNSPECIFIED. GO analysis of correlated genes as in step 12
- Figure: Fig. 2C, 2D, 2E
- Path: trunk
- Input: counts of excitatory and inhibitory neurons (GSE202210); per-donor Lewy pathology score (table S1; wet-lab measurement on the same tissue)
- Output: per-gene correlation with the score; GO terms of the most correlated genes; per-gene fits for protein-folding genes
- Parameters:
  - normalisation (supplement): 1. subset all neurons (excitatory and inhibitory); 2. for each gene, sum counts over excitatory and, separately, over inhibitory neurons in each individual, giving a genes × (2 × 12) matrix; 3. the individual's library size is the total count over all genes summed over both neuron classes; 4. divide each entry by the individual's library size
  - genes tested = all genes expressed in ExN (supplement); expression cut-off UNSPECIFIED
  - positively correlated set = top 10 % of genes by correlation (r > 0.795) (supplement)
  - negatively correlated set = selection rule UNSPECIFIED (the paper reports protein folding, q = 0.021, as the most negatively correlated pathway)
  - donors in the correlation = UNSPECIFIED; Fig. 2E plots HC and PD points, so all 12 appear to be used, but the six controls all have a score of zero
  - per-gene fits (Fig. 2E) = R² and slope m of pathology score against normalised expression, for 12 genes of the protein-folding pathway in ExN ("calculated on the basis of the normalized gene expression versus Lewy pathology scores", Fig. 2E legend); scaling of the expression axis that gives slopes of order 1 = UNSPECIFIED
  - GO analysis of the correlated gene sets = "unbiased GO analysis" (supplement), q values reported; function and settings presumed those of step 12, UNSPECIFIED
  - Fig. 2C, 2D = dot plots of protein-folding genes in ExN and InN by diagnosis, and of ExN-versus-InN log fold change in PD; method of the ExN-versus-InN contrast UNSPECIFIED
- Model / reference: Lewy pathology score = Lewy neurite score + 10 × Lewy body score, each the mean count in 10 consecutive 400× fields (supplement). Per-donor scores (table S1, column "Lewy body pathology score"): HC01 to HC06 all 0; PD01 0.1, PD02 2.5, PD03 0.9, PD04 4.7, PD05 11.9, PD06 6.8
- Seed: not applicable
- Discrepancy: the Results and the supplement say Pearson correlation; the Fig. 2E legend says "Spearman's correlation coefficient (R²)". The reported slopes imply a linear fit, which fits Pearson.

### Step 14: PARK genes and GBA
- Tool: Seurat plotting functions presumed (dot and violin plots); correlation as in step 13. Not named in the paper: UNSPECIFIED
- Figure: Fig. 3A, 3B; figs S5, S6
- Path: trunk
- Input: annotated nuclei (GSE202210); Lewy pathology score (table S1)
- Output: expression of PARK genes and *GBA* by diagnosis and by cell type; correlation with Lewy score in ExN and InN
- Parameters:
  - gene list = *SNCA*, *PRKN*, *UCHL1*, *PINK1*, *PARK7*, *LRRK2*, *ATP13A2*, *GIGYF2*, *HTRA2*, *PLA2G6*, *FBXO7*, *VPS35*, *EIF4G1*, *DNAJC6*, *SYNJ1*, *DNAJC13*, *CHCHD2*, *VPS13C*, plus *GBA* (Fig. 3A). The text says "all 23 known PARK genes"; 18 loci are plotted
  - statistical test for the up- and down-regulation statements = UNSPECIFIED (none of *SNCA* up, *LRRK2* up, *PRKN*, *PINK1*, *GBA*, *PARK7* down is supported by a stated test; of these only *SNCA* appears in table S3, in microglia, with negative fold change)
  - correlation = Pearson on the step 13 normalisation (fig. S6 title); fig. S6 columns are labelled ExN_PD and InN_PD, so PD donors only may have been used: UNSPECIFIED
- Seed: not applicable

### Step 15: GWAS-derived gene set and its cell-type expression
- Tool: UTMOST Python package (Hu et al. 2019, ref. 24), single-tissue and joint tests, function conditional_test_geneset; version UNSPECIFIED. Then two-sided t-test in the snRNA data; software UNSPECIFIED
- Figure: Fig. 3C, 3D, 3E
- Path: trunk
- Input: SNP summary statistics of the NINDS Genome-Wide Genotyping in Parkinson's Disease project, dbGaP **phs000089.v3.p2** (not in GSE202210); annotated nuclei (GSE202210)
- Output: PD-associated gene sets; heatmaps of per-cell-type z-scores
- Parameters:
  - gene-trait association = cross-tissue imputation and joint test, plus the frontal cortex (BA9) single-tissue test (paper §Methods)
  - significance = P < 0.05 after Bonferroni correction (paper §Methods); number of tests corrected for UNSPECIFIED
  - conditional analysis = conditional_test_geneset, to reduce co-regulation and linkage-disequilibrium effects (paper §Methods); settings UNSPECIFIED
  - expression-imputation weights and covariance files (GTEx release) = UNSPECIFIED
  - z-scores = from the two-sided t-test of PD versus HC for each cell type, for each gene of the two sets (paper §Methods); unit (nuclei or donors) and expression values used UNSPECIFIED
  - effect-size split of the BA9 set = genes with effect size > 0 (Fig. 3D) and < 0 (Fig. 3E) (Fig. 3 legend)
- Seed: not applicable
- Discrepancy: the Methods and Results say the heatmaps show z-scores from a t-test of PD versus HC per cell type; the Fig. 3C-E legend says they show "a normalized average gene expression value for each gene across cells for a specific cell type". Which quantity is plotted cannot be told from the text.

### Step 16: RNA velocity
- Tool: scVelo (Python); version UNSPECIFIED
- Figure: figs S7A-G, S8A-C
- Path: branch(fig. S7-S8)
- Input: spliced and unspliced counts for the 12 libraries (must be derived from the reads in SRA under GSE202210; not in the count matrices); UMAP coordinates and labels from steps 5 and 6
- Output: velocity streams on the UMAP for HC and for PD; ranked velocity genes per cell type; GO terms of those genes
- Parameters:
  - spliced/unspliced quantification tool = UNSPECIFIED
  - PD and HC processed separately (paper §Methods); also PD05, PD01 and HC01 individually (fig. S8)
  - functions, in order = filter_and_normalize; pp.moments; velocity; velocity_graph; velocity_embedding_stream, "with default parameters" (paper §Methods); values not given
  - velocity model (mode) = UNSPECIFIED
  - cell-type-specific velocity genes = rank_velocity_genes, each cell type against all others (paper §Methods)
  - GO analysis of velocity genes = as step 12 presumed; UNSPECIFIED
- Seed: UNSPECIFIED

### Step 17: Cell-cell communication
- Tool: CellPhoneDB v2.0.0, statistical analysis method (version source: paper §Methods "Cell-cell communication analysis by CellphoneDB")
- Figure: Fig. 4A, 4B, 4C; table S4
- Path: trunk
- Input: library-size-normalised count matrix and a metadata file of cluster names, for HC nuclei and for PD nuclei separately (GSE202210)
- Output: per-condition tables of significant ligand-receptor means for every ordered pair of cell types; per-condition counts of significant pairs; PD minus HC difference matrix
- Parameters:
  - run separately on the HC and on the PD nuclei (paper §Methods; table S4 has HC and PD sheets)
  - cell groups = 8 major types (Astro, Endo, ExN, InN, MG, OPC, Oligo, T), neuronal subclusters pooled (table S4 column headers)
  - threshold (fraction of cells in a cluster expressing a gene) = 0.02 (paper §Methods; deliberately lenient for nuclei and lowly expressed genes)
  - P-value cut-off = 0.01 (paper §Methods)
  - iterations = 1000 (paper §Methods)
  - other parameters = "left as default" (paper §Methods). In v2.0.0 the command-line defaults are: no subsampling (code/cellphonedb/cellphonedb/src/api_endpoints/terminal_api/method_terminal_api_endpoints/method_terminal_commands.py:47), counts identifiers "ensembl" (same file:70), result precision 3 (same file:74), database "latest" (same file:84). The same file shows that the two stated values differ from or equal the defaults: --threshold default 0.1 (:73; paper sets 0.02), --pvalue default 0.05 (:97; paper sets 0.01), --iterations default 1000 (:99; paper states 1000). Table S4 uses gene symbols, so the identifier option actually used is UNSPECIFIED
  - definition of the per-pair count (table S4, opened) = the count_network value for cell types A and B is the number of significant rows in column A|B plus the number in column B|A of the significant_means sheet (ExN and Astro in HC: 77 + 84 = 161; in PD: 54 + 69 = 123); a same-type pair is counted once (ExN|ExN 61). The 8 × 8 matrix is therefore symmetric and its total counts every between-type pair twice
  - normalisation details (scale factor, log or not) = UNSPECIFIED beyond "library size-normalized"
  - database version of the ligand-receptor repository = UNSPECIFIED (tool default is "latest", resolved at run time; code, same file:84)
  - comparison = number of significant pairs per cell-type pair, PD minus HC (Fig. 4A); pairs present in only one condition called unique (Fig. 4C)
- Seed: UNSPECIFIED (tool default is --debug-seed -1, that is no fixed seed; code, same file:96)
- Discrepancy: the Methods sentence "PD or healthy control brain samples were integrated for cell type clustering and applying CellPhoneDB on the integrated single cell datasets of either PD or control brains" is ambiguous about whether the labels came from the joint clustering of step 5 or from per-condition integration. The cell-type names in table S4 are those of step 6, so the joint labels appear to have been used.

### Step 18: Proteome quantification and differential abundance
- Tool: Progenesis QI 4.2 (Nonlinear Dynamics); Mascot 2.7 (Matrix Science); "a custom R script" (supplement §"Label Free Quantitative (LFQ) mass spectrometry analysis")
- Figure: Fig. 5A, 5B, 5C
- Path: branch(Fig. 5A-C)
- Input: label-free DDA LC-MS/MS of the same 12 tissues, triplicate injections, accession **PXD030142** (not in GSE202210)
- Output: protein abundances; differentially abundant proteins; GO terms
- Parameters:
  - feature extraction, alignment to one reference run, normalisation to the spiked Pierce retention-time calibration mixture (supplement)
  - Mascot export: significance P < 0.05, FDR 1 % (supplement); search database and modifications UNSPECIFIED
  - protein fold change = sum of unique, non-conflicting normalised peptide ion abundances (supplement)
  - test = two-sided t-test, PD versus HC, individual-level data, P < 0.05 without correction (paper §Methods; supplement; Fig. 5 legend: nothing significant after Bonferroni or FDR)
  - GO = enrichGO on 13 up- and 9 down-regulated proteins, hypergeometric test, FDR correction (Fig. 5C legend)
  - log transformation, missing-value handling, how triplicates were combined = UNSPECIFIED
- Seed: not applicable
- Discrepancy: Results say peptides mapped to 2534 unique gene symbols; the Fig. 5A legend says n = 2523 proteins.

### Step 19: Protein co-expression modules and cell-type marker enrichment
- Tool: WGCNA R package, function blockwiseModules (paper §Methods); version UNSPECIFIED. Over-representation by one-tailed Fisher's exact test "with the R function phyper" (paper §Methods)
- Figure: Fig. 5D, 5E, 5F
- Path: branch(Fig. 5D-F)
- Input: protein abundances (PXD030142); cell-type marker lists from step 7 (GSE202210)
- Output: protein modules M1 to M14, eigenproteins, GO label per module, module-by-cell-type enrichment P values
- Parameters:
  - samples = PD and HC together (paper §Discussion, limitations)
  - soft-threshold power = 12, scale-free fit R² about 0.9 (paper §Discussion, limitations)
  - network type, minimum module size, merge height, deep split = UNSPECIFIED
  - eigenprotein = first principal component of each module (paper §Methods)
  - module label = top significant GO term from enrichGO (paper §Methods)
  - enrichment correction = Bonferroni; lines at P < 0.05 and adjusted P < 0.05 (Fig. 5F legend)
  - background = "the number of genes in each RNA marker list" (paper §Methods, as written)
  - size and definition of the marker lists = UNSPECIFIED
- Seed: UNSPECIFIED
- Discrepancy: Results and Fig. 5D give 14 modules (M1 to M14); the Methods say "the resulting 13 protein modules".

### Step 20: RNA co-expression modules per cell type and overlap with protein modules
- Tool: WGCNA (paper §Results, refs 35, 36, 57); version UNSPECIFIED
- Figure: fig. S9A-G
- Path: branch(fig. S9)
- Input: annotated nuclei per major cell type (GSE202210); protein modules from step 19 (PXD030142)
- Output: RNA modules per cell type; overlap P values with protein modules
- Parameters:
  - expression unit (nuclei, metacells or pseudobulk), gene selection, soft-threshold power, module settings, overlap test = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 21: Comparison with Alzheimer's disease snRNA-seq DEGs
- Tool: over-representation test (Fig. 6A-B legends); enrichGO for pathways. Software UNSPECIFIED
- Figure: Fig. 6A, 6B, 6C
- Path: trunk
- Input: DEGs and GO terms per cell type from steps 11 and 12 (GSE202210); published DEGs of Mathys et al. 2019, prefrontal cortex BA10, 24 AD and 24 controls (that paper's tables; no accession given here; not in GSE202210)
- Output: overlapping DEGs and overlapping GO terms per cell type, with over-representation P values
- Parameters:
  - cell types compared = six (ExN, InN, Oligo, Astro, MG, OPC)
  - which AD contrast and thresholds of the published DEGs were used = UNSPECIFIED
  - whether GO terms for the AD data were recomputed with step 12 settings = presumed (legend: hypergeometric test, FDR correction, P < 0.05); UNSPECIFIED
  - over-representation test and its background = UNSPECIFIED
- Seed: not applicable
- Discrepancy: the Discussion says *APOE* "was downregulated in both PD and AD in microglia"; Fig. 6A lists *APOE* among the shared up-regulated microglial genes and table S3 gives a positive fold change in PD microglia (avg_logFC 0.41). The figure and table agree with each other. Separately, the text gives "138 common DEGs across all six major brain cell types", while Fig. 6A names 20 shared genes; how 138 was counted is UNSPECIFIED.

### Step 22: Comparison with other published snRNA-seq sets
- Tool: as step 21; UNSPECIFIED
- Figure: fig. S10A-F; table S5
- Path: branch(fig. S10)
- Input: MG, ExN and InN DEGs and GO terms from steps 11 and 12 (GSE202210); published results of Sun et al. 2023 (AD microglia, early and late) and Kamath et al. 2022 (PD substantia nigra, CALB1-expressing dopamine neurons); table S5 also has sheets headed "Langston et al." that the text does not mention
- Output: overlapping DEGs and GO terms
- Parameters:
  - all settings (published contrasts and thresholds, overlap test, background) = UNSPECIFIED
  - what table S5 holds (data file S1, opened) = lists of overlapping genes and GO terms with their counts. Sun et al. early: 32 up and 94 down genes, 106 up and 1 down GO terms; Sun et al. late: 24 up and 95 down genes, 13 up and 2 down GO terms; Kamath et al. CALB1_CALCR against ExN: 4 up and 14 down genes, 0 up and 20 down GO terms; against InN: 9 up and 20 down genes, 0 up and 5 down GO terms. The two "Langston et al." sheets both hold GO terms (51 up, 2 down) under a "# pathways" header, including the sheet named "DEGs"
- Seed: not applicable

### Step 23: Comparison with the Alzheimer's disease proteome
- Tool: two-sided t-test; enrichGO; over-representation test (paper §Methods; Fig. 6D-E legends)
- Figure: Fig. 6D, 6E
- Path: branch(Fig. 6D-E)
- Input: PD proteome (PXD030142); AD proteome of Ping et al. 2018, BA9, 10 AD and 10 controls (published data; not in GSE202210)
- Output: overlapping proteins and pathways
- Parameters:
  - differential proteins = P < 0.05; pathways from genes with P < 0.1 (Fig. 6D legend)
  - proteins considered = 5143 expressed in all samples (paper §Results)
  - size of the published AD sets = 632 up-regulated and 1222 down-regulated genes for Ping et al. (Fig. 6D legend); which threshold (P < 0.05 or P < 0.1) these counts belong to UNSPECIFIED
  - other settings = UNSPECIFIED
- Seed: not applicable

## C. Results and conclusions

| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | Nuclei retained after filtering | 77,384 in total (HC 35,090; PD 42,294; table S2). Median 2598 genes and 5639 UMIs per nucleus; mean 3027 genes and 8629 UMIs. Per-donor nuclei 1886 (PD01) to 10,428 (PD02) (table S1) | 2 |
| R2 | Clusters and cell types | 12 clusters; 8 major types: excitatory neurons (3 subclusters), inhibitory neurons (3 subclusters), oligodendrocytes, OPC, astrocytes, microglia, endothelial cells, T cells | 5, 6 |
| R3 | Subcluster markers | ExN1 *CUX2*, *CBLN2*, *HS6ST3*; ExN2 *TSHZ2*, *POU6F2*, *FOXP2*; ExN3 *NRG1*, *NEFL*, *CADPS2*; InN1 *ADARB2*, *GALNTL6*, *RGS12*; InN2 *NXPH1*, *KIAA1217*, *SOX6*; InN3 *FGF13*, *TMEM132D*, *UNC13C*; Oligo *ST18*, *PLP1*, *MBP*; Astro *AQP4*, *GFAP*, *RYR3*; MG *SPP1*, *RUNX1*, *DOCK8*; OPC *LHFPL3*, *TNR*, *MEGF11*; Endo *EBF1*, *ADGRF5*, *TFPI*; T cells *SKAP1*, *GNLY*, *CD96* | 7 |
| R4 | Composition by group (pooled nuclei; table S2) | HC / PD: ExN1 15.0 / 19.2 %; ExN2 4.4 / 4.6 %; ExN3 6.1 / 6.0 %; InN1 7.5 / 6.9 %; InN2 6.2 / 6.2 %; InN3 2.7 / 2.7 %; Oligo 33.3 / 27.8 %; OPC 6.9 / 6.5 %; Astro 12.3 / 9.7 %; MG 4.8 / 8.7 %; Endo 0.8 / 1.1 %; T cells 0.09 / 0.57 % | 8 |
| R5 | T cells more abundant in PD | 33 nuclei in HC, 243 in PD; Wilcoxon on per-donor proportion P = 0.02, on per-donor count P = 0.04 | 8 |
| R6 | Microglia more abundant in PD, not significant; oligodendrocyte fraction lower | Microglia 1699 (HC) versus 3684 (PD) nuclei, P = 0.09; oligodendrocytes 33.3 % versus 27.8 %; the other five major types "roughly similar" | 8 |
| R7 | Donor covariates do not separate samples; cell type dominates variance | No grouping by sex, age band or PMI band in MDS; variance explained (median across genes): cell type 56.78 %, individual 5.75 %, PMI, age and sex each < 0.5 %. In the MDS by diagnosis (fig. S3D) T cells are described as the cell type that differs most between PD and HC ("most vulnerable"); no number given | 9, 10 |
| R8 | DEG counts per cell type, up / down in PD (Fig. 1F) | ExN 10 / 37; InN 4 / 8; Oligo 48 / 39; Astro 133 / 83; MG 178 / 135; OPC 23 / 7; Endo 36 / 22; T cells 16 / 27. Total 806, which the text calls "unique" DEGs but which equals the sum of these 16 counts | 11 |
| R9 | Neurons mostly down-regulated, glia mostly up-regulated | 79 % of ExN and 67 % of InN DEGs are down-regulated; every glial type has more up- than down-regulated DEGs; astrocytes and microglia have the most DEGs | 11 |
| R10 | Up-regulated GO terms | Neurons: axonogenesis (*EPHA6*, *ROBO1*, *GAB1*, *PARD3*), presynaptic assembly (*NLGN4Y*, *CBLN2*). Oligo: protein complex assembly (*HSPA1A*, *HSPA1B*, *FMN1*), cytoskeleton organisation. Astro: detoxification of and response to metal ions (*MT1G*, *MT1F*, *MT3*). MG: myeloid cell differentiation (*FOS*, *STAT3*, *RUNX1*), regulation of hemopoiesis (*BCL6*, *IL4R*, *JAK3*), glycolytic process. OPC: regulation of cell growth, positive regulation of neurogenesis. T cells: homeostasis of number of cells (*IL7R*, *IL15*, *MALT1*), regulation of T cell differentiation (*CAMK4*, *CD28*, *ZAP70*) | 12 |
| R11 | Down-regulated GO terms | ExN: protein folding and response to unfolded protein (*HSPB1*, *HSP90AB1*, *DNAJB6*, *HSPA1A*, *HSPH1*), the most prominent down-regulated signature in the data. InN: response to unfolded protein (*HSPD1*, *HSP90AA1*, *HSPH1*), receptor-mediated endocytosis. MG: phospholipid binding, virus receptor activity only. Astro: coagulation (*VAV3*, *LYN*, *UBASH3B*). T cells: GATOR2 complex, receptor antagonist activity, enhancer binding | 12 |
| R12 | Processes correlated with Lewy pathology in ExN | Positive: neuron to neuron synapse (q = 0.0005), ion-channel complex (q = 0.0005), postsynapse organisation (q = 0.0009). Negative: protein folding (q = 0.021) | 13 |
| R13 | Chaperone genes fall with Lewy pathology | R² and slope m, pathology against expression in ExN: *HSP90AB1* 0.74, −0.42; *HSPA1A* 0.61, −0.34; *DNAJA4* 0.58, −2.7. Other R²: *HSPB1* 0.47, *HSPD1* 0.47, *DNAJB1* 0.41, *HSP90AA1* 0.38, *DNAJA1* 0.29, *DNAJB6* 0.29, *HSPH1* 0.28, *CHORDC1* 0.14. *HSPA4L* shows almost none (R² = 0.014, m = 0.41) | 13 |
| R14 | Chaperone down-regulation stronger in ExN than InN | Most heat-shock protein genes have lower average expression in PD ExN than HC ExN; the same trend in InN is weaker. In the PD ExN-versus-InN contrast all but *HSPH1*, *HSPB1* and *CHORDC1* are lower in ExN | 11, 13 |
| R15 | PARK genes | *SNCA* and *LRRK2* higher in PD; *LRRK2* highest in microglia and OPC; *PRKN*, *PINK1*, *GBA*, *PARK7* lower in PD, mainly in ExN. Positive correlation with Lewy score in ExN: *LRRK2* R² = 0.58, m = 1.9; *GIGYF2* R² = 0.48, m = 1.6; *DNAJC13* R² = 0.39, m = 2.7 | 14 |
| R16 | GWAS-derived genes | 48 genes from the joint-tissue test; in BA9, 7 genes with positive and 12 with negative effect size. Up-regulated set (*MAPT*, *TMEM163*, *KAT8*) enriched in oligodendrocytes; down-regulated set (*LRRC37A2*, *BCL7C*) mainly in ExN; *STX4* and *NUPL2* high in microglia; *LRRC37A2*, *BCL7C*, *RNF40*, *DCTPP1*, *LRRC37A* down in ExN | 15 |
| R17 | RNA velocity | Velocity streams of all three ExN subclusters differ between PD and HC, ExN2 and ExN3 most; InN show no major change; T cells show a distinct pattern in PD (*FYN*, *THEMIS*). Velocity genes in ExN relate to neurotransmission (*SYN2*, *MCTP1*, *PCLO*), synaptic signalling (*HTR2A*, *SYN2*, *CLSTN2*, *SLC4A10*) and structure. PD05 (score 11.9) differs from PD01 (0.1) and HC01 (0) | 16 |
| R18 | Fewer ligand-receptor interactions in PD | Significant pairs summed over the 64 ordered cell-type pairs: 5821 in HC, 5209 in PD; 50 of 64 entries decrease, 13 increase, 1 unchanged (table S4). Largest loss ExN-Astro: 161 to 123 (−38, about 25 %). ExN-OPC −30 (125 to 95), ExN-T −29 (65 to 36), InN-T −22 (59 to 37). These totals count each between-type pair in both orders; counted once per ordered column of the significant_means sheets, the totals are 3126 (HC) and 2809 (PD) | 17 |
| R19 | ExN-astrocyte pairs lost in PD | EGFR with TGFB1 and with BTC; SIRPA-CD47; activin receptor (ACVR) pairs with INHBB, INHBA and GDF11; TYRO3-GAS6. In table S4, 39 pairs significant between ExN and Astro in HC (either order) are absent in PD and 4 are present only in PD (BMPR1B_BMPR2_BMP7, EPOR_KITLG, FGF2_FGFR2, PLXNB1_SEMA4D). SIRPA_CD47 is lost in the ExN|Astro column only; it stays significant in the Astro|ExN column in PD | 17 |
| R20 | T cell-ExN pairs | Retained: TIGIT-NECTIN3, CD96-NECTIN1, CCL3-IDE, CCL4-SLC7A1. Gained in PD: NOTCH1-JAG1, NOTCH1-JAG2, NOTCH2-JAG2. Lost in PD: CD74-APP, CD74-COPA, CX3CR1-CX3CL1 | 17 |
| R21 | Proteome | 35,964 peptides, 2534 gene symbols; 22 proteins at uncorrected P < 0.05: 13 up (CDH2, GSTT1, N4BP1 among them), 9 down (SEC13, BRCC3, NDRG2 among them); none after correction. Up GO: glutathione metabolic process, cytoskeleton polarity. Down GO: branched-chain amino acid metabolism, COPII vesicle coating, ER-to-Golgi transport | 18 |
| R22 | Protein modules | 14 modules; M1 (synaptic vesicle cycle) and M2 (synapse organisation) higher in PD; ExN markers enriched in M1 (HPCAL1, NPTX1, SYN2), M2 (ERC2, CDH13, CCK), M11 (HPCA, DCLK1); MG (PADI2, CD14, CD163) and Endo (ANXA1, CFH) markers in M4; Astro (SLC14A1, AQP4, AGT) and Endo (COL1A2, CAVIN2, FN1) markers in M7; Oligo markers (ANLN, ERMN, CNP) in M5. Other module labels: M3 cellular respiration, M4 protein activation cascade, M8 antigen processing and presentation | 19 |
| R23 | RNA-protein module overlap | ExN green and InN blue RNA modules overlap the protein blue module (P = 1.50 × 10⁻¹⁰ and 4.54 × 10⁻¹⁸); *UCHL1* in all three. The microglia turquoise RNA module and the protein turquoise module share PD-linked genes (KLK6, DLG1) | 20 |
| R24 | Overlap with AD snRNA-seq DEGs | No shared DEGs in ExN or InN. Shared: Oligo up *SLC38A2*, *CA2*, down *UTY*, *RASGRAF2* (as printed); Astro up *MT2A*, *MT1E*, *MRAS*, *COL27A1*, *PLEC*, *M1M* (as printed; probably *MT1M*), *MT1G*, down *ALDH1A1*, *BAALC*; MG up *SPP1*, *APOE*, *APOC1*, *CACNA1A*, *IRF8*, down *SYTL3*, *IFI44L*. The text gives 138 common DEGs across six cell types. Shared GO terms only in Astro (20, up) and MG (24, up): metal-ion detoxification in Astro; immune response and activation in MG | 21 |
| R25 | Overlap with other published sets | PD and AD microglia share down-regulated focal adhesion and cell-substrate junction, and up-regulated immune activation terms (early AD). PFC neurons and nigral CALB1 dopamine neurons share down-regulated protein folding terms (the Discussion names "neuron to neuronal synapse" for this overlap instead). Counts in table S5: Sun early 32 up / 94 down genes and 106 up / 1 down GO terms; Sun late 24 / 95 genes and 13 / 2 GO terms; Kamath against ExN 4 / 14 genes and 0 / 20 GO terms; against InN 9 / 20 genes and 0 / 5 GO terms | 22 |
| R26 | Overlap with AD proteome | 5143 proteins expressed in all samples; Ping et al. set 632 up and 1222 down (Fig. 6D legend); 1 shared up-regulated protein (CDH2), none down; 12 shared up-regulated and 17 shared down-regulated pathways (cytoskeleton-dependent transport up; ER-to-Golgi transport and filament depolymerisation down) | 23 |
| R27 | Lewy pathology score is unrelated to sequencing quality | Per-donor scores: HC all 0; PD01 0.1, PD02 2.5, PD03 0.9, PD04 4.7, PD05 11.9, PD06 6.8 (table S1). Compared with mapping ratio, nuclei number and transcripts per nucleus of each PD donor: "no difference in the quality of RNA"; no statistic given | 2, 13 |
| C1 | The PD prefrontal cortex shows neuroinflammation: more brain-resident T cells and more microglia | R5, R6, R10. The microglial increase was not significant in the sequencing data (P = 0.09) and rests also on RNAscope: IBA1-positive cells P = 0.0147, C1QA-positive cells P < 0.0001 (fig. S2) | 8, 12 |
| C2 | Neurons respond with broad repression of gene expression, glia with activation | R8, R9, R10, R11 | 11, 12 |
| C3 | Chaperone (protein-folding) capacity is reduced in PD excitatory neurons and is inversely related to Lewy pathology | R11, R13, R14. The pathology score comes from immunohistochemistry (PD higher than HC, unpaired t-test P = 0.03); down-regulation of *HSP90AA1* and *PLCG2* was checked by RNAscope (fig. S4D-F) | 11, 12, 13 |
| C4 | Synaptic programmes are altered in PD neurons | R10 (axonogenesis and presynaptic assembly up), R12 (postsynaptic terms track pathology); supported off-trunk by R17 and R22; *EPHA6* and *CBLN2* checked by RNAscope (fig. S4A-C) | 12, 13 |
| C5 | Familial PD genes and GWAS genes change in sporadic PD in a cell-type-specific way | R15, R16 | 14, 15 |
| C6 | Cell-cell communication is reduced in PD, most of all between excitatory neurons and astrocytes, with altered neuro-immune signalling | R18, R19, R20 | 17 |
| C7 | PD and AD share glial (astrocyte and microglia) but not neuronal expression changes, so their neuronal pathogenesis is likely distinct | R24; off-trunk R25, R26 | 21 |

## D. Provenance

- PDF pages for methods: main PDF pages 13 to 15 (Materials and Methods); results and figure legends pages 1 to 11; limitations page 13; supplementary PDF pages 2 to 4 (Supplementary Materials and Methods) and the legends of figs S1 to S10.
- Traceability:
  - The paper has no "(Methods)" pointers into a Supplementary Note. The only analysis method that lives in the supplement alone is the normalisation for the pathology correlation (step 13). Neither the Results sentence nor the Fig. 2 legend names the supplement, so there is no explicit pointer. It is kept on the trunk because the supplement paragraph can be tied to the trunk analysis by identical content, not by topic: it reports the same statistic as the Results sentence for this analysis (postsynaptic term, q = 0.0009), and the Fig. 2E legend says the coefficient was computed on "normalized gene expression", which only this paragraph defines ("Library size normalized counts were used to calculate the correlation with the pathology score"). No branch panel uses it, so there is no branch block to move it to. A reader applying the pointer rule strictly would set the step 13 normalisation, the gene universe and the top-10 % rule (r > 0.795) to UNSPECIFIED on the trunk.
  - Step 14, correlation of PARK genes: the normalisation is attributed from step 13 because fig. S6 is titled as the same Pearson correlation with the same score; no separate description exists.
  - Step 12 test and correction (hypergeometric, FDR): taken from the Fig. 6B legend, a trunk panel whose "DE GO terms" for the PD data are step 12's output; the Fig. 5C legend (branch) uses the same wording. The Fig. 1G-H legend does not state them.
  - Steps 18, 19 and 23 (proteomics) produce main-figure panels (Fig. 5, Fig. 6D-E) but are classed as branches under this collection's scope rule: the trunk is the analysis of the sequencing data, and their input (PXD030142) is not sequencing data and is not in GSE202210. Their parameters (soft-threshold power 12, uncorrected P < 0.05) are not attributed to any trunk step. Step 20's WGCNA settings are UNSPECIFIED (branch step 19 uses power 12; not shown to apply to the RNA modules).
  - Steps 15 and 21 are trunk by figure (Fig. 3C-E, Fig. 6A-C) but need inputs outside GSE202210 (phs000089.v3.p2; published AD DEG tables).
  - CellPhoneDB defaults in step 17 were read from the cloned v2.0.0 source only because the paper states that defaults were used; no value was taken from a tool default where the paper is silent.
  - Numbers in R4, R18, R19 and R20 were read from data file S1 (tables S2 and S4), which the Results cite for those panels.
  - Review pass: no parameter was moved off the trunk. The supplement-sourced trunk parameters are those of step 13 only (see first row); the proteomics supplement section feeds branch step 18 only. Values re-derived from data file S1 in review: table S1 nuclei sums (35,267 HC; 42,294 PD), table S2, p_val_adj = p_val × 33,538 in all eight table S3 sheets, the table S3 counts quoted in step 11, the table S4 totals and pair lists in R18 to R20, and the table S5 counts in step 22.
- Least certain trunk parameters: (1) the Seurat version and fold-change log base used for step 11 (Methods say 4.0.2; table S3 has the Seurat 3 column name); (2) the P-value adjustment and gene restriction behind the Fig. 1F counts (legend says FDR, table shows Bonferroni, counts do not match the table without a further filter); (3) which donors entered the pathology correlations in steps 13 and 14 (all 12, or the six PD donors); (4) the step 13 normalisation and gene-selection rule, whose only source is a supplement paragraph that no Results sentence or legend points to by name.
- Supplementary files read: scitranslmed.abo1997_sm.pdf (as supplement.md); abo1997_data_file_s1.xlsx, sheets table S1 (cases), table S2 (cell-type counts), table S3 (eight DEG sheets), table S4 (four CellPhoneDB sheets), table S5 (headers and count columns of all ten sheets).
- Code files read: code/cellphonedb/cellphonedb/src/api_endpoints/terminal_api/method_terminal_api_endpoints/method_terminal_commands.py and code/cellphonedb/README.md (third-party tool at v2.0.0; command-line options and defaults only; lines 47 to 100 hold the options cited in step 17). No authors' code exists to read.
- Could not open or resolve: the authors' analysis code (not public); the "custom R script" for proteomics; the MDAR reproducibility checklist (not supplied); the GEO record itself (file format, per-sample layout, sample titles and whether matrices are filtered were not checked, because data_readme.md gives one summary line for this series and its per-series note is not in the workspace).
