# Ground truth: Single-nucleus atlas of Alzheimer's disease middle temporal gyrus

Source: Zhang L., He C.H., Coffey S., ... Zhao H., Strittmatter S.M. (2023). Single-cell transcriptomic atlas of Alzheimer's disease middle temporal gyrus reveals region, cell type and sex specificity of gene expression with novel genetic risk for MERTK in female. medRxiv 10.1101/2023.02.18.23286037 (v1, posted 23 Feb 2023). Code: none linked (the Data availability statement says only "available at github.com"; see code/SOURCES.md). Everything below comes from the paper text, figure legends and the supplementary tables; parameters the text does not give are UNSPECIFIED.

Dataset key: **[GSE188545]** = the middle temporal gyrus snRNA-seq data (12 of the paper's 18 donors are deposited); **[Mathys2019]** = ROSMAP prefrontal cortex snRNA-seq (Synapse, not in GSE188545); **[ADGC]** = Alzheimer's Disease Genetics Consortium individual-level genotypes (controlled access); **[GTEx v8]**; **[Allen MTG]** = Allen Institute human MTG SMART-seq atlas.

## A. Workflow (decision level)
0. Input — per-donor 10x count matrices from a GRCh38 pre-mRNA reference — cell-called by Cell Ranger, no further processing; produced by the authors [upstream]; the paper analysed 18 donors, GSE188545 holds 12 libraries (GSM5685287–GSM5685298) titled AD02MTG ... HC37MTG with diagnosis in the title only, no sex, age or donor link (GEO GSE188545 sample records, read 2026-11-11) [GSE188545] {trunk}
1. [upstream] Alignment and counting — Cell Ranger 3.1.0 — custom GRCh38 pre-mRNA reference so that intronic (unspliced) reads count {trunk}
2. Nucleus QC filtering — Seurat — thresholds not reported; 104,082 nuclei retained from 18 donors (median 2,153 genes, 4,460 UMIs per nucleus) {trunk}
3. Normalisation and integration across individuals — Seurat FindIntegrationAnchors / IntegrateData — one batch per individual {trunk}
4. PCA, UMAP and joint clustering of all nuclei — Seurat — parameters not reported {trunk}
5. Major cell-type annotation — manual, by canonical markers (GRIN1, SLC17A7, GAD1, AQP4, CSF1R, MBP, PDGFRA, CLDN5) — 8 types plus an undefined (Undef) group {trunk}
6. Top marker genes per major cell type — Seurat marker detection — top three per type shown {branch: Fig. 1d}
7. Differential expression AD vs control within each major cell type — Seurat (cell as unit) — |log2FC| > 0.25 and adjusted p < 0.01 {trunk}
8. Pathway analysis of each cell type's DEGs — Ingenuity Pathway Analysis (QIAGEN) — canonical pathways, top 10 per type for ExN, InN, Astro, MG {trunk}
9. Cell-type proportions per donor, AD vs control — Wilcoxon test across donors (stated for microglia) {trunk}
10. Neuron subset and re-clustering — Seurat — 7 excitatory (ExN1–7) and 6 inhibitory (InN1–6) subclusters {trunk}
11. Neuronal subcluster composition AD vs control, overall and by sex — proportions per group — test not reported {trunk}
12. Neuronal subcluster marker genes — Seurat marker detection, positive markers {trunk}
13. Excitatory-neuron subset and re-clustering; trajectory on ExN1, ExN2, ExN3 — Slingshot — single "disease lineage" from control to AD {trunk}
14. Genes changing along pseudotime — tradeSeq — association test (Wald statistic, meanLogFC reported) {trunk}
15. RORB and CDH9 expression across ExN subclusters — violin plots {trunk}
16. Laminar assignment of ExN1 by its top markers against the Allen MTG atlas [Allen MTG] — marker-gene alignment — layers 2/3 {trunk}
17. Astrocyte subset and re-clustering — Seurat — 10 subclusters (AS0–AS9); proportion per donor AD vs control {trunk}
18. Reactive-astrocyte scoring — expression of C3 (A1), S100A10 (A2) and 12 pan-reactive markers (Liddelow 2017) AD vs control, per subcluster and by sex {trunk}
19. Microglia subset and re-clustering at finer resolution — Seurat — 10 subclusters (MG0–MG9); composition across AD/control × female/male; subcluster markers; MG0, MG4, MG7 called AD-associated and female-specific {trunk}
20. Expression of selected microglial genes across the four sex × diagnosis groups — dot plot {trunk}
21. Reanalysis of Mathys 2019 PFC microglia [Mathys2019] — Seurat (assumed) — 4 subclusters Mic0–Mic3 [paper-only detail] {branch: Fig. 4h}
22. Comparison of MTG and PFC microglial subcluster marker gene sets — GSEA {branch: Fig. 4h}
23. Microglia proportion in PFC data and in deconvolved bulk RNA-seq — CIBERSORTx — "data not shown" [paper-only] {branch: data not shown}
24. Overall and sex-stratified GWAS on ADGC [ADGC] — BOLT-LMM — covariates age + 10 genetic PCs {trunk}
25. Gene and gene-set association of MG0/MG4/MG7 marker genes — MAGMA — Bonferroni per gene set (0.05 / number of genes in the cluster) {trunk}
26. Regional association plots for MERTK by sex — LocusZoom {branch: Supp. Fig. 3b [sic; probably 5b]}
27. Tissue-specific and cross-tissue TWAS for MERTK by sex — UTMOST (GTEx v8 models), GBJ test, Bonferroni [GTEx v8] {branch: Supp. Fig. 3c [sic; probably 5c]}
28. eQTL–GWAS effect concordance for MERTK by sex and tissue — GTEx v8 significant eQTL NES vs GWAS log OR {trunk}
29. AXL and MERTK expression in microglia by sex × diagnosis — expression plot {branch: Supp. Fig. 6}

Tags: `[upstream]` for a step done before the code's input existed, by whoever produced that input; `[code-only]` for a step in the code but not the paper; `[paper-only]` for the reverse; `[supplement-only]` for a step described only in the supplement; `[branch-only]` for a branch split out from a trunk step because its parameters differ. Every line ends with `{trunk}` or `{branch: <terminal figure>}`. No code exists for this paper, so no step is `[code-only]`.

## B. Full parameter record

### Step 0: Input
- Tool: none (input layer; no code available)
- Loaded by: no code available. The paper's Seurat analysis starts from per-donor Cell Ranger output (paper §Methods "Data processing").
- Figure: none (feeds step 2)
- Path: trunk
- Input: Cell Ranger output per donor (see step 1)
- Output: per-donor count matrices passed to step 2
- Parameters: none (no processing at this step)
- Seed: not applicable
- Object: one 10x feature-barcode matrix per donor (GSE188545: 12 matrices, 81,975 barcodes × 33,538 genes in total, per /home/claude/cdc/data_readme.md).
- GEO sample records (GEO GSE188545 sample records, read 2026-11-11): GSM5685287 AD02MTG; GSM5685288 AD12MTG; GSM5685289 AD30MTG; GSM5685290 AD04MTG; GSM5685291 AD16MTG; GSM5685292 AD17MTG; GSM5685293 HC14MTG; GSM5685294 HC19MTG; GSM5685295 HC35MTG; GSM5685296 HC03MTG; GSM5685297 HC07MTG; GSM5685298 HC37MTG. Every sample has characteristics "sample type: total brain nuclei", "tissue: middle temporal gyrus", "state: postmortem", description "single nucleus RNA sequencing", and files `<GSM>_<title>_{barcodes,genes,matrix}`. No sex, age, Braak or donor field. Diagnosis is available only from the AD/HC title prefix.
- Already done to it: alignment, UMI counting and cell calling by Cell Ranger 3.1.0 against a custom GRCh38 pre-mRNA reference (authors; paper §Methods "Data processing").
- Not yet done to it: nucleus QC filtering, doublet handling (never mentioned), ambient RNA removal (never mentioned), normalisation, integration, clustering, annotation.
- Evidence: paper §Methods and Data availability ("processed data of gene expression matrix"); file inspection in data_readme.md. Three inconsistencies: (a) GEO holds 12 donors (6 AD, 6 control) whereas the paper analysed 18 (text; Supplementary Table 1 has 18 rows: HCF1–4, ADF1–4, HCM1–5, ADM1–5, i.e. 9 AD / 9 control, 8 F / 10 M, matching the text); which donors were deposited is not stated. data_readme.md flags one low-quality AD sample among the 12 deposited (consistent with ADF1, whose Supplementary Table 1 medians are 458 genes / 637 UMIs, but the mapping is not stated). The 81,975 deposited barcodes are before the authors' QC (data_readme.md "Practical caveats"). (b) The deposited matrices have 33,538 features, the gene count of the standard 10x GRCh38 3.0.0 reference, whereas the Bonferroni denominator implied by Supplementary Table 2 (p_val_adj / p_val ≈ 38,224 for every cell type) indicates the authors' analysed RNA assay had about 38,200 features. The deposited matrices may therefore not be exactly the matrices the paper analysed. (c) Results says AD donors are Braak V/VI and controls 0–I/II, but Supplementary Table 1 lists ADF1 and ADF2 at IV+, ADM2 at IV, HCF1 at II/III and HCM2 at III.
- Discrepancy: paper versus deposit (no code exists, so there is no paper-versus-code comparison). The paper analysed 18 donors named HCF1–4, ADF1–4, HCM1–5, ADM1–5 (Supplementary Table 1); GEO holds 12 libraries numbered AD02, AD04, AD12, AD16, AD17, AD30, HC03, HC07, HC14, HC19, HC35, HC37 (GEO GSE188545 sample records, read 2026-11-11). The two numbering schemes differ, neither the paper (text and supplement searched) nor GEO links them, and GEO gives no sex, so the deposited libraries cannot be matched to Supplementary Table 1 rows and their sex is unknown from any record. Which six donors (3 AD, 3 control) were not deposited is unknown. The low-quality AD library seen on inspection of the deposit (data_readme.md) cannot be confirmed as ADF1. All figures follow the 18 donors.

### Step 1: Alignment and counting [upstream]
- Tool: Cell Ranger 3.1.0 (version source: paper §Methods "Data processing")
- Figure: none (feeds step 2)
- Path: trunk
- Input: FASTQ, ≥300 M reads per sample, 10x 3′ v3 [GSE188545 raw reads]
- Output: per-donor filtered feature-barcode matrices
- Parameters:
  - reference = custom GRCh38 pre-mRNA (introns counted) (paper §Methods)
  - annotation release used to build the pre-mRNA reference = UNSPECIFIED
  - expected/forced cells = UNSPECIFIED
- Model / reference: GRCh38 pre-mRNA, custom (paper §Methods)
- Seed: not applicable

### Step 2: Nucleus QC filtering
- Tool: Seurat, version UNSPECIFIED (paper §Methods "Single cell data analysis")
- Figure: none (feeds step 3); totals in Results ¶1 and Supplementary Table 1
- Path: trunk
- Input: per-donor matrices [GSE188545 for 12 of 18 donors]
- Output: 104,082 nuclei; median 2,153 genes and 4,460 UMIs per nucleus (paper Results); per-donor medians in Supplementary Table 1 (ADF1 lowest, 458 genes / 637 UMIs)
- Parameters:
  - minimum genes per nucleus = UNSPECIFIED
  - maximum genes / UMIs per nucleus = UNSPECIFIED
  - maximum mitochondrial fraction = UNSPECIFIED
  - minimum cells per gene = UNSPECIFIED
  - doublet detection = not mentioned (UNSPECIFIED whether done)
  - donor exclusion = none stated; ADF1 retained in Supplementary Table 1
- Seed: not applicable

### Step 3: Normalisation and integration
- Tool: Seurat FindIntegrationAnchors + IntegrateData, version UNSPECIFIED (paper §Methods)
- Figure: none (feeds step 4)
- Path: trunk
- Input: QC'd nuclei, split by individual (paper §Methods: "Data from different individuals was integrated")
- Output: integrated assay
- Parameters:
  - integration unit = individual donor (paper §Methods)
  - normalisation method (log-normalise vs SCTransform) = UNSPECIFIED
  - number of variable features for integration = UNSPECIFIED (step 19 uses a 2,000-feature assay for microglial markers, per Supplementary Table 6 p_val_adj / p_val = 2,000; not shown to apply here, since that table is cited only from the microglia Results paragraph and the microglia may have been re-integrated)
  - dims for anchors / integration = UNSPECIFIED
  - k.anchor, k.filter, reference donors = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 4: Dimensionality reduction and joint clustering
- Tool: Seurat (PCA, UMAP, graph clustering), version UNSPECIFIED (paper §Methods)
- Figure: Fig. 1b–c
- Path: trunk
- Input: integrated assay
- Output: clusters of all 104,082 nuclei; UMAP
- Parameters:
  - number of PCs = UNSPECIFIED
  - neighbours k = UNSPECIFIED
  - clustering algorithm and resolution = UNSPECIFIED
  - UMAP parameters = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 5: Major cell-type annotation
- Tool: manual annotation by known markers (paper Results ¶2; Supplementary Fig. 1, not supplied)
- Figure: Fig. 1b, Supp. Fig. 1
- Path: trunk
- Input: clusters from step 4
- Output: ExN, InN, Astro, MG, Oligo, OPC, Endo, Undef
- Parameters:
  - markers = neurons GRIN1; ExN SLC17A7; InN GAD1; Astro AQP4; MG CSF1R; Oligo MBP; OPC PDGFRA; Endo CLDN5 (paper Results)
  - criterion for "Undef" = UNSPECIFIED
- Seed: not applicable

### Step 6: Top markers per major cell type
- Tool: Seurat marker detection (function and test UNSPECIFIED), version UNSPECIFIED (paper §Methods "Single cell data analysis" names Seurat without version)
- Figure: Fig. 1d (heatmap, top three per type)
- Path: branch(Fig. 1d)
- Input: annotated nuclei from step 5, grouped by major cell type
- Output (paper Results): Oligo ST18, PLP1, MBP; ExN SLC17A7, LDB2, CLSTN2; InN GAD1, GRIP1, SYNPR; Astro GFAP, RYR3, AQP4; MG SPP1, RUNX1, DOCK8; OPC PDGFRA, VCAN, XYLT1
- Parameters: test, logFC threshold, min.pct = UNSPECIFIED; ranking used to choose the top three = UNSPECIFIED
- Seed: not applicable

### Step 7: Cell-type differential expression, AD vs control
- Tool: Seurat (FindMarkers-style output: p_val, avg_log2FC, pct.1, pct.2, p_val_adj in Supplementary Table 2), version UNSPECIFIED (paper §Methods)
- Figure: Fig. 1e; Supplementary Table 2
- Path: trunk
- Input: nuclei of each major cell type, grouped by diagnosis; RNA assay (inferred from the ~38,224-feature Bonferroni denominator)
- Output: 3,015 DEGs across cell types (paper Results; the parsed Supplementary Table 2 rows sum to 3,013, a difference within the Oligo parsing noise). Per type, from Supplementary Table 2 (parsed; Oligo approximate because of conversion noise): Astro 694 (194 up, 500 down), MG 743 (341 up, 402 down), Oligo ≈714 (≈342 up, ≈372 down), OPC 289 (162 up, 127 down), ExN 385 (185 up, 200 down), InN 188 (87 up, 101 down). No endothelial table.
- Parameters:
  - |log2FC| > 0.25 (paper Results, Fig. 1e legend; min |avg_log2FC| in table = 0.250)
  - adjusted p < 0.01 (paper Results, Fig. 1e legend)
  - multiple-testing correction = Bonferroni over all ~38,224 features (inferred from Supplementary Table 2 ratios); legend says "FDR corrected"
  - statistical test = UNSPECIFIED
  - unit = nucleus (inferred from table format; no pseudobulk mentioned)
  - covariates (sex, donor) = none stated (UNSPECIFIED)
  - min.pct = UNSPECIFIED
- Seed: not applicable
- Discrepancy: Fig. 1e legend says "FDR corrected"; adjusted values in Supplementary Table 2 are exactly p × ~38,224 (Bonferroni). The tables follow Bonferroni.

### Step 8: Pathway analysis
- Tool: Ingenuity Pathway Analysis (QIAGEN), version UNSPECIFIED (paper §Methods)
- Figure: Fig. 1f; Supplementary Table 3
- Path: trunk
- Input: DEGs from step 7 for ExN, InN, Astro, MG
- Output: canonical pathways with −log(p), ratio, z-score
- Parameters: input gene list cut-offs = as step 7 (assumed; not restated); background gene set = UNSPECIFIED; top 10 pathways shown per type (Fig. 1f legend); ranking of pathways = −log(p) (Supplementary Table 3 is ordered by −log(p-value) within each cell type; inferred from table order)
- Seed: not applicable

### Step 9: Cell-type proportions per donor
- Tool: test stated for microglia only: Wilcoxon (Fig. 4c legend)
- Figure: Fig. 4c (MG), Fig. 3c (Astro)
- Path: trunk
- Input: per-donor counts of each major type
- Output: microglia fraction higher in AD (p = 0.0391); astrocyte fraction not different ("ns"); "no change in the percentage of neuronal and other glial cell populations" (Results)
- Parameters: unit = per-donor percentage of all nuclei (Fig. 3c and 4c legends: "percentage of ... in all brain cells in each individual"); test for other types = UNSPECIFIED; one- vs two-sided = UNSPECIFIED; multiple-testing correction = UNSPECIFIED
- Seed: not applicable

### Step 10: Neuronal re-clustering
- Tool: Seurat, version UNSPECIFIED
- Figure: Fig. 2a–b
- Path: trunk
- Input: 43,197 neuronal nuclei (ExN + InN) from 18 donors (Fig. 2 legend)
- Output: ExN1–ExN7, InN1–InN6
- Parameters: re-integration or not = UNSPECIFIED; PCs, k, resolution = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 11: Neuronal subcluster composition
- Tool: UNSPECIFIED (proportion bar plot; version UNSPECIFIED, no source)
- Input: ExN/InN subcluster labels from step 10, grouped by diagnosis (and sex for Supp. Fig. 3)
- Figure: Fig. 2c; Supp. Fig. 3 (by sex; not supplied)
- Path: trunk
- Output: loss of neurons confined to excitatory subclusters; ExN1 and ExN6 most reduced in AD; InN proportions similar; same pattern in males and females
- Parameters: normalisation of proportions (of all neurons vs of all nuclei) = UNSPECIFIED; statistical test = UNSPECIFIED (Fig. 2c shows no p-values in the legend)
- Seed: not applicable

### Step 12: Neuronal subcluster markers
- Tool: Seurat marker detection (all-cluster, positive only; inferred from Supplementary Table 4: all avg_log2FC > 0)
- Figure: Fig. 2d; Supplementary Table 4
- Path: trunk (feeds step 16)
- Input: ExN and InN subcluster labels from step 10
- Output: ExN1 top markers CBLN2, LINC02306, PDZD2, AC011287.1, LINC01378, MEIS2, HS6ST3; ExN6 HS3ST4, HTR2C, DLC1, SEMA3E, TLE4; ExN4 includes RORB
- Parameters: test = UNSPECIFIED; logFC threshold = UNSPECIFIED (smallest avg_log2FC seen in sampled clean rows of Supplementary Table 4 ≈ 0.257; the table is too garbled by conversion to confirm a 0.25 cut-off); min.pct = UNSPECIFIED; multiple-testing correction = Bonferroni over ~38,200 features, so markers were computed on the RNA assay, not a 2,000-feature integrated assay (Supplementary Table 4, p_val_adj / p_val ≈ 38,150–38,330 in sampled rows, e.g. PNCK ExN1, PRB2 ExN2, DSCAM ExN5, DOK6 InN3; inferred, not stated)
- Seed: not applicable

### Step 13: Excitatory-neuron trajectory
- Tool: Slingshot, version UNSPECIFIED (paper §Methods; ref. 40)
- Figure: Fig. 2e–f
- Path: trunk
- Input: excitatory neurons subset and re-clustered (Fig. 2e); trajectory fitted on ExN1, ExN2, ExN3 only (Results)
- Output: one lineage ("disease lineage") from control to AD; pseudotime
- Parameters:
  - reduced dimensions used = UMAP (assumed from Fig. 2f; UNSPECIFIED)
  - start cluster = UNSPECIFIED (lineage oriented control → AD)
  - end cluster = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 14: Trajectory-based differential expression
- Tool: tradeSeq, version UNSPECIFIED (paper §Methods; ref. 41)
- Figure: Fig. 2g; Supplementary Table 5
- Path: trunk
- Input: counts and Slingshot pseudotime from step 13
- Output: genes ranked by Wald statistic; top DGKB, TSHZ2, PDZD2, HS6ST3, GRIA4, DCC, PTPRT, RORB; TSHZ2, DCC, TOX up from control to AD; DGKB down (paper Results)
- Parameters:
  - test = associationTest (inferred: Supplementary Table 5 columns waldStat, df, pvalue, meanLogFC)
  - df = 4 in every row (Supplementary Table 5); number of knots = UNSPECIFIED (not stated; for associationTest on one lineage df = nknots − 1, so df = 4 implies nknots = 5 rather than the tradeSeq default of 6; inferred)
  - genes tested = UNSPECIFIED; Supplementary Table 5 lists 2,535 genes (parsed) with p-values up to 0.58, so the table is not filtered by significance
  - significance threshold / correction = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 15: RORB and CDH9 by excitatory subcluster
- Tool: violin plot (Fig. 2h legend); package and version UNSPECIFIED
- Figure: Fig. 2h
- Path: trunk
- Input: ExN subclusters from step 10/13; expression of RORB and CDH9
- Output: ExN1 and ExN6 RORB-negative, CDH9-expressing; ExN2–ExN5 RORB-expressing and "abundant" in AD
- Parameters: expression slot / normalisation plotted = UNSPECIFIED; threshold for calling a subcluster "RORB-negative" = UNSPECIFIED (visual)
- Seed: not applicable

### Step 16: Laminar alignment to the Allen MTG atlas
- Tool: alignment of ExN1 top markers to the Allen Brain Institute MTG SMART-seq2 atlas; method UNSPECIFIED [Allen MTG]
- Figure: Fig. 2i (expression in log10(CPM+1) grouped by layer and cluster)
- Path: trunk
- Input: ExN1 top marker genes from step 12; Allen MTG atlas expression by layer and cluster [Allen MTG]
- Output: ExN1 corresponds mostly to layers 2 and 3
- Parameters: number of top markers = UNSPECIFIED; atlas release = UNSPECIFIED; tool (e.g. Allen Cell Types Database web viewer vs local) = UNSPECIFIED
- Seed: not applicable

### Step 17: Astrocyte re-clustering and proportion
- Tool: Seurat, version UNSPECIFIED
- Figure: Fig. 3a–c
- Path: trunk
- Input: 9,000 astrocyte nuclei from 18 donors (Fig. 3 legend)
- Output: AS0–AS9; astrocyte fraction not different between AD and control ("ns")
- Parameters: PCs, resolution = UNSPECIFIED; re-integration or not = UNSPECIFIED; proportion test = UNSPECIFIED (only "ns" given, Fig. 3c legend)
- Seed: UNSPECIFIED

### Step 18: Reactive-astrocyte markers
- Tool: Seurat-style UMAP feature plots and dot plots (Fig. 3d–f legends); version UNSPECIFIED
- Input: astrocyte nuclei and subclusters from step 17, grouped by diagnosis
- Figure: Fig. 3d–f; Supp. Fig. 4 (by sex; not supplied)
- Path: trunk
- Output: C3 (A1) and S100A10 (A2) induced in AD across most subclusters, most in AS2, AS3, AS4; all 12 pan-reactive markers significantly up in AD; no obvious sex difference
- Parameters:
  - marker list = 12 pan-reactive markers from Liddelow et al. 2017 (paper Results); Fig. 3f OCR shows GFAP, VIM, OSMR, CD44, CXCL10, HSPB1, TIMP1, S1PR3, STEAP4, LCN2, ASPG, CP
  - test for "significantly upregulated" = UNSPECIFIED (several of these genes appear in the step 7 astrocyte DEG table, e.g. GFAP, CD44, HSPB1)
- Model / reference: reactive-astrocyte marker sets of Liddelow et al. 2017 (paper ref. 44)
- Seed: not applicable

### Step 19: Microglial re-clustering and sex-specific subpopulations
- Tool: Seurat, version UNSPECIFIED
- Figure: Fig. 4a–e; Supplementary Table 6
- Path: trunk
- Input: 7,874 microglial nuclei from 18 donors (Fig. 4 legend)
- Output: MG0–MG9; MG0, MG4, MG7 identified as AD-associated and female-specific (over-represented in AD females in Fig. 4e)
- Top markers (Supplementary Table 6): MG0 HSPA1A, HLA-DRA, GPR183, SRGN, CD74, RGS1, APOE; MG4 NPL, NHSL1, CPM, MYO1E, MSR1, IQGAP2 (CD163 and TPRG1 named in text); MG7 F13A1, CD163, SELENOP, ATP10A, MRC1, VAV3. MG6 and MG9 carry oligodendrocyte genes (ST18, PLP1, MOBP) and MG8 neuronal genes (OPCML, RBFOX1, SYT1), consistent with contaminating or multiplet nuclei; the paper does not comment.
- Parameters:
  - clustering resolution = "finer resolution", value UNSPECIFIED
  - criterion for "AD-associated and female-specific" = visual composition across four groups (Fig. 4e); no statistical test stated (UNSPECIFIED)
  - marker detection: positive only, log2FC ≥ 0.25 (min avg_log2FC in Supplementary Table 6 = 0.250; all positive), adjusted p = Bonferroni over 2,000 features (ratio exactly 2,000), so markers were computed on the integrated assay; test UNSPECIFIED (inferred from Supplementary Table 6, not stated; the 0.25 floor equals Seurat's FindAllMarkers default logfc.threshold, so it may be a default rather than a choice)
  - markers per cluster in Supplementary Table 6: MG0 76, MG1 52, MG2 6, MG3 213, MG4 52, MG5 30, MG6 190, MG7 101, MG8 378, MG9 45 (parsed)
- Seed: UNSPECIFIED

### Step 20: Selected microglial genes by sex × diagnosis
- Tool: dot plot (Fig. 4f legend); package and version UNSPECIFIED
- Figure: Fig. 4f
- Path: trunk
- Input: microglial nuclei from step 19, grouped into HC male, AD male, HC female, AD female (Fig. 4f legend)
- Output: MG4 markers CD163, TPRG1, MYO1E up in AD females; C1QA and C1QC higher in control males than control females but increased substantially only in AD females
- Parameters: gene selection = MG4 top markers plus C1QA, C1QC (paper Results); statistical test = none stated (UNSPECIFIED)
- Seed: not applicable

### Step 21: Reanalysis of PFC microglia [Mathys2019]
- Tool: UNSPECIFIED
- Figure: Fig. 4g
- Path: branch(Fig. 4h)
- Input: microglia from the Mathys et al. 2019 PFC snRNA-seq data (paper ref. 45) [Mathys2019]; whether the authors' own microglia annotation or a re-annotation was used = UNSPECIFIED
- Output: Mic0–Mic3; text says Mic1 is the AD- and female-specific cluster "as reported previously", while the Fig. 4h legend names Mic3
- Parameters: all UNSPECIFIED (QC, normalisation, PCs, resolution)
- Seed: UNSPECIFIED
- Discrepancy: Fig. 4g legend gives "n = 7,874 microglia from 18 individuals", copied from the MTG legend; the PFC count is not given.

### Step 22: GSEA of MTG vs PFC microglial marker sets
- Tool: GSEA, implementation and version UNSPECIFIED
- Figure: Fig. 4h
- Path: branch(Fig. 4h)
- Output: MG4 marker set enriched in (correlated with) PFC Mic3
- Input: MTG subcluster marker sets (step 19; MG4 shown) and PFC subcluster expression or markers (step 21); Fig. 4h panel title (OCR) reads "MTG Top Marker Gene Expression in PFC"
- Parameters: ranking metric, gene-set size, permutations = UNSPECIFIED
- Seed: UNSPECIFIED
- Discrepancy: Results text says MTG female-specific subcluster overlaps "a prefrontal cortex microglia subcluster" and earlier names Mic1 as the female-specific PFC cluster; legend says Mic3.

### Step 23: Deconvolution [paper-only]
- Tool: CIBERSORTx (ref. 46)
- Figure: none ("data not shown")
- Path: branch(data not shown)
- Input: PFC microglia proportions from step 21 [Mathys2019]; an unnamed bulk RNA-seq dataset for deconvolution (UNSPECIFIED)
- Output: microglia proportions by sample group; result not shown
- Tool version: UNSPECIFIED (no source)
- Parameters: bulk dataset, signature matrix, test = UNSPECIFIED; observed PFC microglia proportions compared across "different sample groups" with an unnamed test (paper Results)
- Seed: UNSPECIFIED

### Step 24: Sex-stratified GWAS [ADGC]
- Tool: BOLT-LMM, version UNSPECIFIED
- Figure: none directly (feeds steps 25–28)
- Path: trunk
- Input: ADGC, 25,772 participants (13,271 cases); 10,468 male (5,441 cases), 15,304 female (7,830 cases)
- Output: overall, female and male GWAS summary statistics
- Parameters: covariates = age + first 10 genetic PCs (paper Results, "Identification of novel female-specific AD risk gene MERTK"); sex as a covariate in the overall GWAS = UNSPECIFIED; imputation panel, genotype QC = UNSPECIFIED
- Model / reference: ADGC genotypes (controlled access) [ADGC]
- Seed: UNSPECIFIED

### Step 25: MAGMA gene and gene-set analysis
- Tool: MAGMA (ref. 47), version UNSPECIFIED
- Figure: Fig. 5a–b; Supp. Fig. 5a
- Path: trunk
- Input: overall, female and male summary statistics; marker genes of MG0, MG4, MG7
- Output: APOE, APOC1, MS4A4A family significant in all populations; MERTK significant in females only after correction
- Parameters:
  - significance = Bonferroni, 0.05 / number of genes in the cluster's set (Fig. 5 legend)
  - which marker genes form each set ("top marker genes"; how many) = UNSPECIFIED
  - SNP-to-gene window, LD reference = UNSPECIFIED
  - MG0 results shown in Supp. Fig. 5a (paper Results; not supplied)
- Seed: not applicable

### Step 26: LocusZoom for MERTK
- Tool: LocusZoom (paper Results), version UNSPECIFIED
- Input: female and male GWAS summary statistics from step 24
- Figure: "Supplementary Fig. 3b" in the text (probably 5b; not supplied)
- Path: branch(Supp. Fig. 3b/5b)
- Output: several SNPs with r² > 0.8 at MERTK in females only, including rs4264571
- Parameters: LD reference population, window = UNSPECIFIED
- Seed: not applicable

### Step 27: UTMOST TWAS
- Tool: UTMOST (ref. 48) with GTEx v8 imputation models; Generalized Berk–Jones cross-tissue test; Bonferroni (paper §Methods)
- Figure: "Supplementary Fig. 3c" in the text (probably 5c; not supplied)
- Path: branch(Supp. Fig. 3c/5c)
- Output: MERTK associations significant in females, not males, in most tissues including brain sub-tissues
- Tool version: UTMOST version UNSPECIFIED; imputation models GTEx v8 (paper §Methods "GWAS analysis"; Results says "UTMOST v8")
- Input: female and male GWAS summary statistics from step 24
- Parameters: single-tissue results used to prioritise tissues (paper §Methods); Bonferroni denominator (number of genes × tissues) = UNSPECIFIED
- Seed: not applicable

### Step 28: eQTL–GWAS concordance for MERTK
- Tool: UNSPECIFIED (scatter of GWAS logOR vs GTEx NES; package and version not stated)
- Figure: Fig. 5c–f
- Path: trunk
- Input: GTEx v8 significant MERTK eQTLs (NES), GWAS log OR by sex
- Output: positive correlation in most tissues; in brain, positive only in females
- Parameters: eQTL set = MERTK significant eQTLs across all GTEx v8 tissues (paper Results); significance threshold defining "significant" eQTLs = GTEx's own (not restated); correlation statistic and test = UNSPECIFIED; brain tissues grouped as one class vs others (Fig. 5e–f legend)
- Model / reference: GTEx v8 eQTL NES [GTEx v8]
- Seed: not applicable

### Step 29: AXL and MERTK expression in microglia
- Figure: Supp. Fig. 6 (not supplied)
- Path: branch(Supp. Fig. 6)
- Tool: UNSPECIFIED (expression plot; Supp. Fig. 6 not supplied)
- Input: microglial nuclei from step 19 by sex × diagnosis
- Output: AXL up in AD male microglia; MERTK up in AD female microglia (Discussion)
- Parameters: test = UNSPECIFIED
- Seed: not applicable

## C. Results and conclusions
| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | Nuclei retained after QC | 104,082 nuclei from 18 donors; median 2,153 genes, 4,460 UMIs | 2 |
| R2 | Major cell types identified | ExN, InN, Astro, MG, Oligo, OPC, Endo, plus Undef | 5 |
| R3 | Top markers per type | Oligo ST18/PLP1/MBP; ExN SLC17A7/LDB2/CLSTN2; InN GAD1/GRIP1/SYNPR; Astro GFAP/RYR3/AQP4; MG SPP1/RUNX1/DOCK8; OPC PDGFRA/VCAN/XYLT1 | 6 |
| R4 | DEGs AD vs control across cell types | 3,015 total; Astro 694, MG 743, Oligo ≈714, OPC 289, ExN 385, InN 188 (Supplementary Table 2) | 7 |
| R5 | Shared pathways across neuronal and glial DEGs | synaptogenesis signalling, synaptic long-term depression, neuroinflammation signalling; ExN top pathway oxidative phosphorylation; MG-unique Fcγ receptor-mediated phagocytosis | 8 |
| R6 | Microglia fraction increased in AD | p = 0.0391 (Wilcoxon); other types unchanged; astrocytes ns | 9, 17 |
| R7 | Neuronal subclusters | 7 ExN, 6 InN from 43,197 neurons | 10 |
| R8 | Excitatory neurons selectively lost in AD | ExN1 and ExN6 most reduced; InN proportions similar; same pattern in males and females | 11 |
| R9 | Genes along the control-to-AD excitatory trajectory | TSHZ2, DCC, TOX up; DGKB down; top Wald statistics DGKB, TSHZ2, PDZD2, HS6ST3, GRIA4, DCC, PTPRT, RORB | 13, 14 |
| R10 | Vulnerable ExN identity | ExN1 and ExN6 RORB-negative, CDH9-expressing; RORB+ ExN2–ExN5 preserved | 12, 15 |
| R11 | Laminar position of ExN1 | Layers 2/3 of the Allen MTG atlas | 16 |
| R12 | Astrocyte subclusters and proportion | 10 subclusters (AS0–AS9) from 9,000 astrocytes; proportion unchanged | 17 |
| R13 | Reactive astrocytes | C3 and S100A10 induced in AD, strongest in AS2–AS4; all 12 pan-reactive markers up in AD; no obvious sex difference | 18 |
| R14 | Microglial subclusters | 10 (MG0–MG9) from 7,874 microglia; MG0, MG4, MG7 AD-associated and female-specific | 19 |
| R15 | Female-specific microglial genes | MG4 markers CD163, TPRG1, MYO1E up in AD females; C1QA/C1QC higher in control males than control females, increased substantially only in AD females | 19, 20 |
| R16 | Cross-region microglia | MG4 marker set enriched in a PFC subcluster (Mic3 in legend; Mic1 named in text) | 21, 22 |
| R17 | MAGMA | APOE, APOC1, MS4A4A family in all groups; MERTK significant in females only | 24, 25 |
| R18 | MERTK locus and TWAS | SNPs r² > 0.8 incl. rs4264571 in females only; UTMOST significant in females in most tissues incl. brain | 26, 27 |
| R19 | MERTK eQTL concordance | Positive correlation of eQTL NES and AD log OR in most tissues; in brain only in females | 28 |
| R20 | AXL vs MERTK | AXL up in AD male microglia; MERTK up in AD female microglia | 29 |
| R22 | Donor cohort | 18 donors: 9 AD, 9 control; 8 female, 10 male (Results; Supplementary Table 1) | 0 |
| R23 | Microglial subcluster marker counts | MG0 76, MG1 52, MG2 6, MG3 213, MG4 52, MG5 30, MG6 190, MG7 101, MG8 378, MG9 45 markers (Supplementary Table 6, parsed) | 19 |
| R24 | Trajectory-associated genes | 2,535 genes in Supplementary Table 5, top Wald statistics DGKB 21,402, TSHZ2 19,795, PDZD2 18,261, HS6ST3 18,229 (df = 4) | 14 |
| R25 | GWAS cohort | 25,772 participants (13,271 cases); 10,468 male (5,441 cases); 15,304 female (7,830 cases) | 24 |
| R21 | Validation by in situ hybridisation (wet lab) | AQP4, TREM2, CHRM3, HS3ST4 differential in an additional cohort (~10,000 nuclei per section, Student's t-test) | not an analysis step; supports R4 |
| C1 | Excitatory, not inhibitory, neurons are selectively vulnerable in AD MTG, and the most vulnerable are RORB-negative, CDH9-expressing layer 2/3 neurons, unlike the RORB+ vulnerability reported in entorhinal cortex; not sex-specific | R8, R10, R11 | 11–16 |
| C2 | Astrocytes show pan-reactivation in AD, with both A1 and A2 states, independent of sex | R13 | 17, 18 |
| C3 | Microglial responses to AD differ by sex, with AD-associated female-specific subpopulations (MG0, MG4, MG7) and complement genes rising only in AD females | R6, R14, R15 | 9, 19, 20 |
| C4 | MERTK is a female-specific AD genetic risk gene; higher MERTK expression associates with higher AD risk in female brain | R17–R19 | 24–28 |

## D. Provenance
- PDF pages for methods: main PDF pp. 14–18 (Methods, Data availability); figure legends pp. 24–33; Supplementary PDF (media-2.pdf) is Supplementary Tables 1–6 only.
- Traceability: no code; no Supplementary Note or Supplementary Methods exist. Parameters inferred from supplementary tables (Bonferroni denominators ~38,224 and 2,000; minimum |log2FC| 0.25; positive-only markers; tradeSeq df = 4) are attributed to the trunk steps whose panels the tables accompany (Fig. 1e ↔ Supplementary Table 2; Fig. 2d ↔ Table 4; Fig. 2g ↔ Table 5; Fig. 4 ↔ Table 6), each cited by the Results sentence for that panel. Review pass (2026-11-11): one supplement-sourced inference was taken off a trunk step it was not pointed at: step 3, number of integration features, 2,000, Supplementary Table 6 (Bonferroni ratio), now recorded only at step 19, because Table 6 is cited only from the microglia Results paragraph and says nothing about the whole-dataset integration; step 3 restored to UNSPECIFIED. Added at step 12: Bonferroni over ~38,200 features (RNA assay) from Supplementary Table 4, which the Fig. 2d Results sentence cites. No parameter was moved between branch and trunk; no supplement section title was used as a pointer (the supplement has no methods sections).
- Least certain trunk parameters: the DE test and correction in step 7 (legend says FDR, table implies Bonferroni over ~38k features); the criterion by which MG0/MG4/MG7 were called female-specific (step 19); which donors (and which feature set) the deposited GEO matrices correspond to (step 0).
- Supplementary files read: supplement.md (Supplementary Tables 1–6, grepped and parsed); supp_files_index.md (no other supplementary files).
- Code files read: none (no repository).
- Could not open or resolve: Supplementary Figures 1–6 (cited, not supplied); any code ("available at github.com" with no URL); Fig. 1e numbers in the figure image (OCR garbled, so per-type counts taken from Supplementary Table 2).
