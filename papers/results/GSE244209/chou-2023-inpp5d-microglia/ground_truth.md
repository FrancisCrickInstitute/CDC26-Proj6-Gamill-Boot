# Ground truth: INPP5D regulates inflammasome activation in human microglia

Source: Chou V. et al. (2023) INPP5D regulates inflammasome activation in human microglia. Nature Communications 14:7552. DOI 10.1038/s41467-023-42819-w. Code: none linked by the paper (no repository, no "Code availability" section; see `code/SOURCES.md`). Every parameter below is from the paper text, a figure legend, a figure panel or the supplementary PDF.

Datasets and accessions used in this file:

| Key | Dataset | Accession | In GSE244209 as inspected? |
|---|---|---|---|
| D1 | Bulk RNA-seq of iMG monocultures: 3AC vs vehicle (BR01, BR33); INPP5D HET vs WT (BR33); INPP5D KO vs WT (BR24); INPP5D OE vs control (BR24) | GEO GSE244209 | Yes, as a processed TPM table ("Bulk TPM of iPSC microglia", `data_readme.md`). Which of the four experiments the table covers was not established |
| D2 | snRNA-seq of iMGs, two runs, 10x 3′ v3.1 | Paper says GSE244209 ("All RNAseq data generated in this study") | No: not found in the downloaded files |
| D3 | Co-culture scRNA-seq, iMG (WT or HET) + iN (BR65 or BR99), four libraries, 10x 3′ v3.1 | Paper says GSE244209 | No: not found in the downloaded files |
| D4 | Post-mortem DLPFC snRNA-seq, 12 ROS/MAP donors without AD diagnosis (Cain et al. 2023, ref. 29) | AMP-AD Knowledge Portal (no identifier given in the paper) | No |
| D5 | ROS/MAP DLPFC snRNA-seq, microglia pseudobulk (Green et al. 2023, ref. 36; Fujita et al. 2022, ref. 37) | AMP-AD Knowledge Portal (no identifier given) | No |
| D6 | ROS/MAP bulk RNA-seq of PFC (De Jager et al. 2018, ref. 33) | AMP-AD Knowledge Portal | No |
| D7 | TMT-MS proteomics of iMGs (3AC vs vehicle; HET vs WT) | PRIDE PXD046040; Synapse doi:10.7303/syn52052842; Supplementary Data | No |

## A. Workflow (decision level)

Bulk RNA-seq of iMGs (D1, GSE244209)

0. Input — the gene-level normalised TPM table of bulk iMG RNA-seq deposited in GSE244209 — quantified and normalised, not filtered; produced by the authors (steps 1–3). The paper's own analysis starts from FASTQ files returned by the sequencing provider {trunk}
1. Read quality check and quality trimming — FastQC; trimming tool UNSPECIFIED — no parameters given [upstream] {trunk}
2. Transcript quantification by pseudoalignment — kallisto 0.43.1 — 50 bootstraps against an index built from GRCh38 [upstream] {trunk}
3. Import, normalisation and export of expression values — sleuth 0.30.0 in R 3.6.1 — exported as normalised TPM; master matrix of 16 samples × 43,122 genes [upstream] {trunk}
4. Low-expression filter — rule on the TPM matrix — keep genes above 5 TPM in at least 2 samples (13,532 genes per Methods; 12,669 per Results for the 3AC experiment) {trunk}
5. Differential expression, 3AC vs vehicle — limma linear model with empirical Bayes moderation — BH-adjusted p < 0.05, no fold-change cut-off stated; n = 6 per condition {trunk}
6. Inspection of microglial-state genes in the 3AC contrast — published gene sets (refs 49–53) overlaid on the step-5 statistics — significance line at q = 0.05; asks whether a coherent shift between states occurs {trunk}
7. Gene Ontology over-representation of 3AC DEGs — geneontology.org (PANTHER) — Fisher's exact test with Bonferroni correction, run separately on genes lower and higher with 3AC {trunk}
8. Pathway-member heat maps and single-gene comparisons (NF-κB, JAK-STAT, inflammasome components, CD33, PTK2B) — z-scored expression; two-sided Welch's t-test for single genes {trunk}
9. Differential expression, INPP5D KO vs isogenic WT and INPP5D OE vs control — Methods say limma; the volcano axes ("B-value" against q-value) point to sleuth output — q < 0.05 {trunk}
10. Differential expression of microglia pseudobulk profiles, AD vs LP-NCI, human DLPFC (D5, not in GSE244209) — tool UNSPECIFIED — q < 0.05 {trunk}
11. Gene-set enrichment analysis of the three comparisons (steps 9 and 10) with Reactome gene sets, and cross-comparison — GSEA, implementation UNSPECIFIED — keep pathways with p < 0.05 in at least two of the three comparisons; gene-concept network of leading-edge genes for KO vs WT {trunk}
12. Integration of RNA and protein changes with 3AC — per-gene score −log10(p) × difference in each data type, RNA score plotted against protein score; genes concordant in both listed (needs D7) {trunk}
13. Differential expression, INPP5D HET vs WT bulk RNA-seq, and RNA-versus-protein rank comparison — same score as step 12 — only reported as a rank plot {branch: Supplementary Fig. 9b}

Proteomics of iMGs (D7, PRIDE PXD046040; not in GSE244209)

14. Peptide identification and protein quantification — Proteome Discoverer 2.4.1.15 with Sequest HT — human UniProt (August 2020), PSM FDR by Percolator, razor and unique peptides {trunk}
15. Protein filtering, removal of differentiation-round variance and differential abundance (3AC vs vehicle; HET vs WT) — ComBat (sva 3.34.0), then DEP package (limma-based) — BH FDR < 0.05; n = 4 per group {trunk}
16. Follow-up of differential proteins — heat maps of AD GWAS proteins, scavenger receptors and lysosomal proteins; GO over-representation (Fisher's exact, Bonferroni); overlap of acute and chronic DEPs tested by chi-square {trunk}

snRNA-seq of iMGs with human cortex (D2 + D4; not in GSE244209)

17. Alignment and cell calling of iMG nuclei — 10x Genomics Cell Ranger, version UNSPECIFIED — "filtered_feature_bc_matrix" output used [upstream] {trunk}
18. Merge of the two iMG runs and QC — Seurat 4.0.3 — genes in ≥ 10 nuclei; nuclei with ≥ 100 genes; mitochondrial genes and XIST, UTY removed; nuclei kept with < 5 % mitochondrial reads and 1,000–25,000 UMIs {trunk}
19. Reference nuclei — glutamatergic neurons, astrocytes and microglia of 12 non-AD donors from Cain et al., using that paper's cell-type labels — mitochondrial and sex genes removed, merged with the iMG object {trunk}
20. Normalisation, integration, embedding, clustering, markers — SCTransform (3,000 variable genes), PCA (25 PCs), Harmony 0.1.1, UMAP (25 Harmony dimensions, 30 neighbours), Louvain clustering, FindAllMarkers (Wilcoxon, FDR) — resolution UNSPECIFIED {trunk}
21. Sub-analysis of the microglia cluster (brain microglia and iMGs) — re-clustering, parameters UNSPECIFIED — INPP5D compared across subclusters by Wilcoxon rank-sum with FDR correction {trunk}

Co-culture scRNA-seq (D3; not in GSE244209)

22. Alignment and counting — Cell Ranger 7.0.0, GRCh38 index [upstream] {trunk}
23. Cell QC — Seurat 4.0.4 in R 4.0.3 — remove cells with < 3,000 or > 10,000 detected genes, > 20 % mitochondrial reads, and suspected doublets (method UNSPECIFIED); 46,046 → 24,717 cells {trunk}
24. Normalisation, scaling, variable features, PCA, UMAP, clustering, cell-type assignment — 3,000 most variable features, first 20 PCs — 17 clusters; iMG and iN clusters named from marker expression {trunk}
25. Differential expression by iMG genotype, within iMGs and within iNs — Seurat FindMarkers, two-sided Wilcoxon rank-sum on cells — adjusted p < 0.05, log fold change threshold 0.25 {trunk}
26. GSEA on the full iN gene list — MSigDB GO collection c5.go.v2022.1.Hs.symbols; implementation UNSPECIFIED — gene-concept networks of leading-edge genes {trunk}

Human brain INPP5D RNA levels (D5, D6; not in GSE244209)

27. INPP5D RNA by diagnosis in ROS/MAP bulk PFC RNA-seq (584 samples) — one-way ANOVA with Tukey's multiple-comparisons test {branch: Supplementary Fig. 2a}
28. INPP5D pseudobulk expression per cell type, by diagnosis and by rs10933431 genotype — one-way ANOVA with Dunnett's test; linear model of allele count adjusted for sex and age {branch: Supplementary Fig. 2b–i}

Human brain INPP5D peptide-level proteomics (ROS/MAP TMT-MS; not in GSE244209)

29. Peptide-level quantification of INPP5D (UniProt Q92835) along the protein sequence, by diagnosis, in urea-extracted (published, ref. 34) and TBS-extracted ROS/MAP brain TMT-MS — Kruskal–Wallis with Dunn's multiple-comparisons test — phosphatase-domain versus C-terminal peptides compared across LP-NCI, HP-NCI, AD [added in review] {trunk}

Tags: `[upstream]` for a step done before the code's input existed, by whoever produced that input; `[code-only]` for a step in the code but not the paper; `[paper-only]` for the reverse; `[supplement-only]` for a step described only in the supplement; `[branch-only]` for a branch split out from a trunk step because its parameters differ. Every line ends with `{trunk}` or `{branch: <terminal figure>}`. No code exists for this paper, so no step is `[code-only]` and every step is in effect paper-only; the `[paper-only]` tag is therefore not repeated on each line. For steps 1–3, `[upstream]` is relative to the GEO deposit an agent starts from; for steps 17 and 22 it is relative to the Seurat analysis the Methods describe.

Wet-lab work (immunostaining, western blots, ELISA, qPCR, ASC-speck imaging, autophagic-flux assays, brain-extract measurements) has no steps here. Its outcomes are noted in section C only where a conclusion from the transcriptomic analysis also rests on them.

## B. Full parameter record

### Step 0: Input
- Loaded by: no code. The paper's bulk analysis begins from FASTQ files (paper §Methods "Bulk RNA sequencing"). The agent under test begins from the processed table in GEO GSE244209.
- Object: one gene-level table of normalised TPM values for bulk iMG samples (`data_readme.md`: "Bulk TPM of iPSC microglia"). The paper describes a "master expression matrix" of 16 samples × 43,122 genes (paper §Methods "Bulk RNA sequencing").
- Already done to it: read QC and trimming (authors; step 1); kallisto pseudoalignment against GRCh38 with 50 bootstraps (authors; step 2); sleuth normalisation and export as TPM (authors; step 3). All documented in paper §Methods "Bulk RNA sequencing".
- Not yet done to it: low-expression filtering, any transformation, differential expression, enrichment.
- Evidence: `data_readme.md` row for GSE244209 (from inspection of the downloaded files) and the paper sentence "Expression values were exported from the Sleuth object as normalized TPM values". UNSPECIFIED: the deposit's file names; the number of samples in it; whether it covers all four bulk experiments; whether the gene-level values were aggregated inside sleuth or afterwards. The GEO sample records were not consulted for this file.

### Step 1: Read QC and trimming [upstream]
- Tool: FastQC, version UNSPECIFIED (paper §Methods "Bulk RNA sequencing": "quality tested using fastqc, quality trimmed"). Trimming tool UNSPECIFIED.
- Figure: none (feeds step 2)
- Path: trunk
- Input: paired-end 2 × 150 bp reads, poly-A selected, HiSeq, single index, 500 ng total RNA per sample (D1; raw reads not in the deposit's processed files)
- Output: trimmed reads
- Parameters:
  - quality threshold for trimming = UNSPECIFIED
  - adapter removal = UNSPECIFIED
- Seed: not applicable

### Step 2: Pseudoalignment quantification [upstream]
- Tool: kallisto 0.43.1 (version source: paper §Methods "Bulk RNA sequencing")
- Figure: none (feeds step 3)
- Path: trunk
- Input: trimmed reads (D1)
- Output: transcript abundance estimates with bootstraps
- Parameters:
  - bootstraps = 50 (paper §Methods)
  - strandedness, fragment settings = UNSPECIFIED
- Model / reference: "a Kallisto index generated from GRCh38" (paper §Methods). Annotation source and release UNSPECIFIED.
- Seed: UNSPECIFIED

### Step 3: Import, normalisation, TPM export [upstream]
- Tool: sleuth 0.30.0, R 3.6.1, RStudio 1.2.5019 (version source: paper §Methods "Bulk RNA sequencing")
- Figure: none (feeds steps 4–13)
- Path: trunk
- Input: kallisto output for each sample (D1)
- Output: "master expression matrix" of normalised TPM, 16 samples × 43,122 genes (paper §Methods). This is the state of the GEO deposit.
- Parameters:
  - transcript-to-gene aggregation method = UNSPECIFIED (the matrix is described as quantifying genes)
  - sleuth filter and normalisation settings = UNSPECIFIED
- Seed: not applicable (no stochastic step described)
- Discrepancy: the matrix is said to hold 16 samples, but the 3AC experiment alone has 12 (n = 6 per condition, Fig. 3 legend) and three further experiments were sequenced. Whether there was one matrix per experiment, and which experiment the 16-sample matrix belongs to, is not stated.

### Step 4: Low-expression filter
- Tool: none named (rule applied to the TPM matrix)
- Figure: none (feeds steps 5–13)
- Path: trunk
- Input: normalised TPM matrix (D1, GSE244209)
- Output: filtered matrix
- Parameters:
  - keep genes with "greater than 5 TPM in at least 2 samples" (paper §Methods "Bulk RNA sequencing")
  - whether the filter was applied per experiment or on a combined matrix = UNSPECIFIED
- Seed: not applicable
- Discrepancy: Methods give 13,532 genes after filtering (of 43,122, 16 samples). Results give 12,669 genes quantified "after filtering to remove weakly detected gene-level transcripts" for the 3AC experiment. The 3AC figures (2,004 DEGs of 12,669) follow the Results number; the two counts probably describe different sample sets.

### Step 5: Differential expression, 3AC vs vehicle
- Tool: limma 3.54.2 (version source: paper §Methods "Bulk RNA sequencing"). R version for this step UNSPECIFIED: limma 3.54.2 belongs to a later Bioconductor release than the R 3.6.1 quoted for sleuth.
- Figure: Fig. 3a (volcano: log2 fold change 3AC vs vehicle against −log10 adjusted p); feeds Fig. 3c, e, f, i, j, k and Supplementary Figs 5, 6
- Path: trunk
- Input: filtered TPM matrix, 6 vehicle (ethanol) and 6 3AC (1.25 µM, 6 h) iMG samples from the BR01 and BR33 backgrounds (D1, GSE244209)
- Output: per-gene log2 fold change, p-value, BH-adjusted p-value; DEG list (Supplementary Data 4/14, not supplied)
- Parameters:
  - model = "linear modeling with empirical Bayesian statistical analysis using the limma package" (Fig. 3 legend; paper §Methods)
  - multiple testing = Benjamini–Hochberg (Fig. 3 legend)
  - DEG call = adjusted p (q) < 0.05 (Fig. 3f legend "BH FDR < 0.05"; q = 0.05 line in Fig. 3f)
  - fold-change cut-off = none stated
  - transformation of TPM before modelling (log, offset) = UNSPECIFIED
  - design formula; whether iPSC line (BR01/BR33) or differentiation round was a covariate or blocking factor = UNSPECIFIED
  - mean–variance handling (trend, voom, robust) = UNSPECIFIED
- Seed: not applicable

### Step 6: Microglial-state genes in the 3AC contrast
- Tool: none named
- Figure: Fig. 3f (RNA); Supplementary Fig. 6 (heat maps by source study)
- Path: trunk
- Input: step-5 statistics; gene sets defining homeostatic, DAM and MGnD microglia from Butovsky 2013/2018, Hammond 2019, Keren-Shaul 2017, Mathys 2017 and Olah 2020 (refs 49–53; panel headings of Supplementary Fig. 6) (D1, GSE244209)
- Output: volcano restricted to those genes; heat maps of TPM and of z-scores
- Parameters:
  - x axis = "Difference (Log10) 3AC − vehicle"; y axis = −log10(q); significance line q = 0.05 (Fig. 3f panel and legend)
  - exact gene lists taken from each study = UNSPECIFIED
- Seed: not applicable

### Step 7: GO over-representation of 3AC DEGs
- Tool: geneontology.org enrichment (PANTHER; ref. 54), version and date UNSPECIFIED (paper §Results; Fig. 3i legend)
- Figure: Fig. 3i
- Path: trunk
- Input: DEGs from step 5, split into lower with 3AC ("RNA-DOWN") and higher with 3AC ("RNA-UP") (Fig. 3i panel) (D1, GSE244209)
- Output: enriched GO terms per direction
- Parameters:
  - test = Fisher's exact test (Fig. 3i legend)
  - correction = Bonferroni (Fig. 3i legend)
  - ontology = legend says "biological processes"; the panel also shows cellular-component and molecular-function terms (e.g. "mitochondrial matrix", "sialic acid binding")
  - background gene set = UNSPECIFIED
  - adjusted-p cut-off for a term to be shown = UNSPECIFIED
- Seed: not applicable
- Discrepancy: the legend describes the panel as terms for "genes that are elevated with 3AC treatment", but the panel has both an RNA-DOWN and an RNA-UP column. The panel's legend ("p.adjust (−log10)", "gene count") is in the style of a different plotting package from the PANTHER web tool; the tool actually used for the plot is not stated.

### Step 8: Pathway-member heat maps and single-gene comparisons
- Tool: none named for heat maps; Welch's t-test (software UNSPECIFIED)
- Figure: Fig. 3j (JAK-STAT and NF-κB DEGs), Fig. 3e (CD33, PTK2B RNA), Fig. 3k (NLRP3, PYCARD RNA)
- Path: trunk
- Input: TPM values and step-5 DEG calls (D1, GSE244209)
- Output: z-score heat maps; per-gene p-values
- Parameters:
  - heat maps = z-score of expression per gene across the 12 samples, DEGs annotated to NF-κB signalling and JAK-STAT signalling (Fig. 3j legend)
  - source of the pathway membership lists = UNSPECIFIED
  - single-gene test = two-sided Welch's t-test on RNA level, mean ± SEM (Fig. 3e, k legends)
- Seed: not applicable

### Step 9: Differential expression, KO vs WT and OE vs control
- Tool: limma 3.54.2 per paper §Methods "Bulk RNA sequencing" ("Conditions were compared by linear modeling with empirical Bayesian analysis using the 'limma' package"); see Discrepancy
- Figure: Fig. 7h (OE), Fig. 7i (KO); feeds step 11 (Fig. 7k, l)
- Path: trunk
- Input: BR24 iMGs with biallelic INPP5D loss of function and isogenic WT; BR24 iMGs 72 h after transduction with INPP5D OE lentivirus or empty lentivirus, both with Vpx virus-like particles (D1, GSE244209 if these samples are in the deposit)
- Output: per-gene effect size and q-value for each comparison (Supplementary Data 6, 7, 17, 18; not supplied)
- Parameters:
  - DEG call = q-value < 0.05 (paper §Results)
  - samples per group = UNSPECIFIED for sequencing (the parallel OE assays have n = 4 per group, Fig. 7 legend)
  - design, covariates, transformation = UNSPECIFIED
  - effect direction as plotted = negative "B-value" is higher in OE or KO, positive is lower (Fig. 7h, i axis annotations; INPP5D lies on the "Up in OE" side)
- Seed: not applicable (no stochastic step described)
- Discrepancy: Methods name limma for all condition comparisons. Fig. 7h and 7i plot "B-value" against "q-value", which are the names of sleuth's effect estimate and adjusted p-value, not limma's output columns. The figures appear to follow a sleuth test for these two comparisons; the test type (Wald or likelihood ratio) is then UNSPECIFIED. Without code or the Supplementary Data tables this cannot be settled.

### Step 10: Microglia pseudobulk, AD vs LP-NCI (human brain)
- Tool: UNSPECIFIED
- Figure: Fig. 7j; feeds step 11
- Path: trunk
- Input: snRNA-seq of DLPFC (BA9) from ROS/MAP participants, microglia, from the AMP-AD Knowledge Portal (refs 36, 37) (D5; not in GSE244209). Fig. 7 legend: 131 AD and 162 NCI participants; Results: AD against LP-NCI.
- Output: per-gene difference (AD − LP-NCI) and q-value (Supplementary Data 19, not supplied)
- Parameters:
  - pseudobulk construction (sum or mean, normalisation) = UNSPECIFIED (branch step 28 uses pseudobulk levels "calculated for each cell type across individuals" in the study cited as ref. 38 of the supplement's numbering; not shown to apply here: the Fig. 7j legend and Results cite refs 36, 37 and do not point at Supplementary Fig. 2)
  - test, covariates = UNSPECIFIED
  - DEG call = q < 0.05 (paper §Results)
- Seed: not applicable (no stochastic step described)
- Discrepancy: the Results compare AD with LP-NCI; the legend says "AD and NCI" (162 NCI). Whether HP-NCI donors are among the 162 is not stated.

### Step 11: GSEA with Reactome and cross-comparison
- Tool: GSEA; implementation and version UNSPECIFIED (paper §Results; Fig. 7 legend)
- Figure: Fig. 7k (table of pathways), Fig. 7l (gene-concept network)
- Path: trunk
- Input: gene-level statistics from step 9 (KO vs WT, OE vs control; D1, GSE244209) and step 10 (AD vs LP-NCI microglia; D5, not in GSE244209)
- Output: enriched Reactome pathways per comparison with direction (Supplementary Data 20, not supplied); pathways shared by comparisons
- Parameters:
  - gene sets = REACTOME database, release UNSPECIFIED
  - ranking metric = UNSPECIFIED
  - selection for Fig. 7k = pathways "enriched in at least two of the three comparisons (p < 0.05)" (paper §Results); whether p is nominal or adjusted = UNSPECIFIED
  - permutations, gene-set size limits = UNSPECIFIED
  - Fig. 7l = gene-concept network of leading-edge genes in the KO vs WT comparison, for "Diseases of immune system", "Toll-like receptor cascades" and "Antigen processing-cross presentation"
- Seed: UNSPECIFIED
- Discrepancy: the Fig. 7 legend says panel l shows the one pathway enriched in all three datasets, "relat[ing] to NFκB signaling"; the panel itself shows three other pathway nodes.

### Step 12: RNA–protein integration, 3AC
- Tool: none named
- Figure: Fig. 3c (heat maps of genes concordant at RNA and protein level); Supplementary Fig. 5 (rank–rank plot)
- Path: trunk
- Input: step-5 RNA statistics (D1, GSE244209) and step-15 protein statistics for 3AC vs vehicle (D7, PXD046040; not in GSE244209)
- Output: genes changed in the same direction in both; rank–rank scatter
- Parameters:
  - per-gene score = −log10(p-value) × difference in expression between 3AC and vehicle, computed separately for RNA and protein (Supplementary Fig. 5 legend)
  - "concordant" = differentially expressed in both data types in the same direction (Fig. 3c legend); cut-offs as in steps 5 and 15
- Seed: not applicable

### Step 13: HET vs WT bulk RNA-seq and RNA–protein rank comparison
- Tool: UNSPECIFIED beyond the general Methods statement (limma)
- Figure: Supplementary Fig. 9b
- Path: branch(Supplementary Fig. 9b)
- Input: bulk RNA-seq of BR33 INPP5D HET and WT iMGs (D1, GSE244209 if these samples are in the deposit); HET vs WT protein statistics from step 15 (D7)
- Output: rank–rank plot of RNA against protein
- Parameters:
  - score = −log10(p-value) × difference in expression between HET and WT (Supplementary Fig. 9 legend)
  - number of samples, DEG count = UNSPECIFIED (no HET vs WT RNA result is reported in the main text)
- Seed: not applicable

### Step 14: Proteomic database search and quantification
- Tool: Proteome Discoverer 2.4.1.15 with Sequest HT; Percolator (paper §Methods "Data processing protocol")
- Figure: none (feeds step 15)
- Path: trunk
- Input: TMTpro 16-plex raw files, 96 high-pH fractions, FAIMS Orbitrap Eclipse (D7, PXD046040; not in GSE244209)
- Output: protein-level reporter-ion abundances
- Parameters:
  - database = human UniProt downloaded August 2020, 86,395 target sequences (paper §Methods "Data processing protocol")
  - precursor mass window 10 ppm; product mass window 0.05 Da (paper §Methods "Data processing protocol")
  - dynamic modifications: Met oxidation (+15.995), Asn/Gln deamidation (+0.984), Ser/Thr/Tyr phosphorylation (+79.966); static: Cys carbamidomethyl (+57.021), N-terminal and Lys TMT (+304.207) (paper §Methods "Data processing protocol")
  - PSM filter = Percolator, "0.1 %" as printed (paper §Methods "Data processing protocol")
  - strict parsimony; razor and unique peptides only; reporter ions from MS2, integration tolerance 20 ppm, most confident centroid (paper §Methods "Data processing protocol")
  - peptide- and protein-level FDR = UNSPECIFIED
- Seed: not applicable

### Step 15: Proteomic filtering, batch removal and differential abundance
- Tool: ComBat in sva 3.34.0; DEP package (ref. 92), version UNSPECIFIED (paper §Methods "Data processing protocol")
- Figure: Fig. 3b (3AC vs vehicle), Fig. 6a (HET vs WT), Supplementary Fig. 9a
- Path: trunk
- Input: protein abundances from step 14; n = 4 per condition (3AC, vehicle; Fig. 3 legend) and n = 4 WT, 4 HET (Fig. 5 legend) (D7; not in GSE244209)
- Output: per-protein fold change and BH-adjusted p (Supplementary Data 5, not supplied)
- Parameters:
  - remove proteins with any missing value (paper §Methods; the sentence is truncated: "remove any proteins with missing.")
  - ComBat batch variable = differentiation round (paper §Methods "Data processing protocol")
  - differential test = "linear modeling with empirical Bayesian analysis using the 'DEP' package" (paper §Methods "Data processing protocol"; the Fig. 3a, b legend names limma for panel b)
  - DEP call = BH FDR < 0.05 (Fig. 3f, g legend; Fig. 6a legend)
  - normalisation before ComBat (e.g. variance stabilisation, imputation settings) = UNSPECIFIED
- Seed: not applicable (no stochastic step described; proteins with any missing value were removed)
- Discrepancy: the Fig. 6a legend calls the HET vs WT test a "two-way t-test with Benjamini–Hochberg multiple comparisons test"; Methods say limma-type modelling through DEP. Which the figure follows cannot be told from the text.

### Step 16: Follow-up of differential proteins
- Tool: geneontology.org (PANTHER) for GO; chi-square test (software UNSPECIFIED); "GSEA" named once for lysosomal enrichment in HET, implementation UNSPECIFIED
- Figure: Fig. 3d, g, h; Fig. 5e; Fig. 6b, c, f; Supplementary Fig. 9c, d, e, f
- Path: trunk
- Input: step-15 results (D7; not in GSE244209); AD GWAS candidate genes from Wightman et al. (ref. 19); scavenger-receptor and lysosomal protein lists (source UNSPECIFIED)
- Output: heat maps; GO terms; overlap table
- Parameters:
  - GO test = Fisher's exact test with Bonferroni correction (Fig. 6c legend)
  - overlap of acute (3AC) and chronic (HET) DEPs tested by chi-square (paper §Results "Chronic, genetically induced reduction ..."); the contingency table is UNSPECIFIED
  - Fig. 6b asterisks = proteins also differential with 3AC at q < 0.05 (Fig. 6 legend)
  - acute-versus-chronic protein rank comparison (Supplementary Fig. 9d) = rank of each gene in the 3AC vs vehicle DEP analysis plotted against its rank in the HET vs WT DEP analysis (Supplementary Fig. 9 legend); the rank score is not restated for 9d (9b uses −log10(p) × difference) = UNSPECIFIED
  - microglial marker proteins AIF1, P2RY12, CX3CR1, C1QA, WT vs HET (Fig. 5e) = unpaired two-sided t-test on TMT-MS relative levels, n = 4 per genotype (Fig. 5e legend)
  - phosphoinositide-phosphatase family members (e.g. INPPL1) checked for differential expression (Supplementary Fig. 9e, f; paper §Results); test as in step 15
- Seed: not applicable

### Step 17: Cell Ranger, iMG snRNA-seq [upstream]
- Tool: 10x Genomics Cell Ranger, version UNSPECIFIED (paper §Methods "Dissociation for single nucleus RNA sequencing and library generation")
- Figure: none (feeds step 18)
- Path: trunk
- Input: FASTQ from two iMG nucleus libraries, Chromium Next GEM 3′ v3.1, targeted recovery 10,000, NovaSeq, about 4 × 10^8 reads per sample (D2; not found in GSE244209)
- Output: "filtered_feature_bc_matrix" per run
- Parameters:
  - reference genome and annotation = UNSPECIFIED
  - intron inclusion for nuclei = UNSPECIFIED
- Seed: not applicable

### Step 18: iMG snRNA-seq merge and QC
- Tool: Seurat 4.0.3 (version source: paper §Methods "Single nucleus RNAseq analysis of human brain and iMGs")
- Figure: none (feeds step 20)
- Path: trunk
- Input: Cell Ranger filtered matrices from two iMG runs ("batches"), merged (D2)
- Output: filtered iMG object; 7,121 iMG nuclei in the final analysis (Fig. 1 legend)
- Parameters:
  - genes kept if detected in at least 10 nuclei (paper §Methods "Single nucleus RNAseq analysis of human brain and iMGs")
  - nuclei kept if at least 100 genes detected (same §)
  - percentage mitochondrial and percentage ribosomal-protein genes calculated, then mitochondrial genes and XIST, UTY removed from the matrix (same §); the ribosomal percentage is not stated to be used as a filter
  - nuclei kept with less than 5 % mitochondrial reads and more than 1,000 and fewer than 25,000 UMIs (same §)
  - doublet removal = UNSPECIFIED (not mentioned)
- Seed: not applicable

### Step 19: Brain reference nuclei and merge
- Tool: Seurat 4.0.3
- Figure: none (feeds step 20)
- Path: trunk
- Input: snRNA-seq of DLPFC from 12 ROS/MAP donors without an AD diagnosis (6 male, 6 female, age at death 78–98), Cain et al. 2023 (D4; AMP-AD Knowledge Portal; not in GSE244209)
- Output: merged object: 55,671 brain nuclei (39,239 glutamatergic neurons, 14,958 astrocytes, 1,474 microglia) plus 7,121 iMG nuclei (Fig. 1 legend)
- Parameters:
  - cell types taken = glutamatergic neurons, astrocytes, microglia, as labelled by Cain et al. (paper §Methods "Single nucleus RNAseq analysis of human brain and iMGs")
  - mitochondrial genes and XIST, UTY removed (same §)
  - how the 12 donors were chosen; any re-QC of brain nuclei = UNSPECIFIED
- Seed: not applicable

### Step 20: Normalisation, integration, embedding, clustering, markers
- Tool: Seurat 4.0.3 (`SCTransform`, `FindAllMarkers`); Harmony 0.1.1 (`RunHarmony`) (paper §Results and §Methods)
- Figure: Fig. 1c–e; Supplementary Fig. 1d, e
- Path: trunk
- Input: merged object from step 19 (D2 + D4)
- Output: UMAP, clusters, marker genes
- Parameters:
  - SCTransform: 3,000 variable genes, "regress out UMI counts" (paper §Methods "Single nucleus RNAseq analysis of human brain and iMGs")
  - PCA: 25 principal components (same §)
  - Harmony: "integrate nuclei anchored by cell types" (the grouping variable is not named; Results and Fig. 1 legend say integration was "across datasets") (same §; Fig. 1c–e legend)
  - UMAP: 25 Harmony dimensions, 30 nearest neighbours (same §)
  - clustering: "standard Louvain community detection algorithm implemented in Seurat" on the Harmony dimensions (same §); resolution = UNSPECIFIED
  - markers: `FindAllMarkers`, each cluster against all others, Wilcoxon rank-sum, raw and FDR-adjusted p (same §); logfc / min.pct thresholds and the marker cut-off = UNSPECIFIED
  - INPP5D shown as SCTransform-normalised expression (Fig. 1e legend)
- Seed: UNSPECIFIED

### Step 21: Microglia sub-analysis
- Tool: Seurat 4.0.3 (implied)
- Figure: Fig. 1f–i; Supplementary Fig. 1f
- Path: trunk
- Input: nuclei of the microglia cluster from step 20 (brain microglia and iMGs) (D2 + D4)
- Output: microglial subclusters; per-cluster marker genes (Supplementary Data 1, not supplied); INPP5D per cluster
- Parameters:
  - re-clustering parameters (variable genes, PCs, resolution, whether Harmony was re-run) = UNSPECIFIED
  - INPP5D shown as z-score of log-transformed, normalised data (Fig. 1h legend)
  - test for INPP5D in cluster 13 = Wilcoxon rank-sum with FDR correction (Fig. 1 legend)
  - number of subclusters = UNSPECIFIED in the text (cluster ids run to at least 13)
- Seed: UNSPECIFIED

### Step 22: Cell Ranger, co-culture scRNA-seq [upstream]
- Tool: 10x Genomics Cell Ranger 7.0.0 (paper §Methods "Dissociation for single cell RNA sequencing ... (co-culture)")
- Figure: none (feeds step 23)
- Path: trunk
- Input: four libraries (WT iMG + BR65 iN, HET iMG + BR65 iN, WT iMG + BR99 iN, HET iMG + BR99 iN), 16,000 cells loaded per well, Chromium Next GEM 3′ v3.1, three NovaSeq lanes, 8.3 billion reads (D3; not found in GSE244209)
- Output: counts for 46,046 cells, more than 80,000 mapped reads per cell (paper §Methods "Dissociation for single cell RNA sequencing and library generation and analysis (co-culture)")
- Parameters:
  - expected or forced cell number, intron inclusion = UNSPECIFIED
- Model / reference: "a GRCh38 index" (same §), build details UNSPECIFIED
- Seed: not applicable

### Step 23: Co-culture cell QC
- Tool: Seurat 4.0.4, R 4.0.3, RStudio 1.4.1103 (paper §Methods)
- Figure: none (feeds step 24)
- Path: trunk
- Input: Cell Ranger output, 46,046 cells (D3)
- Output: 24,717 cells (11,201 iMGs and 13,517 iNs as printed; these sum to 24,718)
- Parameters:
  - remove cells with fewer than 3,000 or more than 10,000 detected genes (paper §Methods "Dissociation for single cell RNA sequencing and library generation and analysis (co-culture)")
  - remove cells with more than 20 % of counts from mitochondrial genes (same §)
  - remove suspected doublets; method = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 24: Co-culture normalisation, clustering, annotation
- Tool: Seurat 4.0.4
- Figure: Fig. 8b–e; Supplementary Figs 10, 11
- Path: trunk
- Input: filtered cells from step 23 (D3)
- Output: UMAP; 17 clusters (ids 0–16) "with a minimum of 10 cells per cluster" (paper §Results "Loss of one copy of INPP5D in microglia ..."; Fig. 8b); iMG and iN identity per cluster
- Parameters:
  - normalisation and scaling method = UNSPECIFIED ("normalized and scaled data")
  - variable features = 3,000 most highly variable (paper §Methods "Dissociation for single cell RNA sequencing and library generation and analysis (co-culture)")
  - UMAP on the first 20 principal components (same §); PCs used for clustering = UNSPECIFIED
  - clustering algorithm, neighbours, resolution = UNSPECIFIED
  - integration across the four libraries or two iN backgrounds = not mentioned
  - annotation by marker expression: microglial INPP5D, CXCR3, PYCARD, AIF1, ITGAM and one gene whose label did not convert (Supplementary Fig. 10); neuronal DLG4, SYP, SLC17A6, MAPT, POU3F2, NES (Supplementary Fig. 11)
- Seed: UNSPECIFIED

### Step 25: Co-culture differential expression by iMG genotype
- Tool: Seurat 4.0.4 `FindMarkers` (paper §Methods; Fig. 8 legend)
- Figure: Fig. 8f (iMGs), Fig. 8h, i (iNs)
- Path: trunk
- Input: iMG cells, HET vs WT; iN cells, cultured with HET vs WT iMGs (D3)
- Output: DEG tables (Supplementary Data 21–23, not supplied)
- Parameters:
  - test = Wilcoxon rank-sum, two-sided, on cells
  - adjusted p (FDR) cut-off = 0.05; log fold change threshold = 0.25 (Fig. 8f, h legends)
  - sign as tabulated: positive average log FC = lower in HET (or lower with HET iMGs) (Fig. 8f, h panels)
  - whether the two iN backgrounds or four libraries were modelled = UNSPECIFIED (cells appear pooled)
- Seed: not applicable

### Step 26: GSEA of co-cultured neurons
- Tool: GSEA; implementation UNSPECIFIED
- Figure: Fig. 8j, k; Supplementary Fig. 12
- Path: trunk
- Input: "the full dataset of iN gene expression" from step 25, i.e. all genes, not only DEGs (Fig. 8 legend) (D3)
- Output: enriched GO gene sets with adjusted p, NES and size; gene-concept networks of leading-edge genes
- Parameters:
  - gene sets = full GO collection (CC, MF, BP), c5.go.v2022.1.Hs.symbols.gmt (Supplementary Fig. 12)
  - ranking metric = UNSPECIFIED
  - sign: negative NES = higher in neurons exposed to HET iMGs (follows the step-25 sign convention)
- Seed: UNSPECIFIED
- Discrepancy: the two table headings in Supplementary Fig. 12 both read "higher in wt v. het exposed iNs" although one table is negative NES and the other positive. Main text and Fig. 8j, k put synaptic terms higher with HET iMGs and RNA-processing terms lower, which matches the sign convention above.

### Step 27: INPP5D in ROS/MAP bulk RNA-seq by diagnosis
- Tool: UNSPECIFIED
- Figure: Supplementary Fig. 2a
- Path: branch(Supplementary Fig. 2a)
- Input: bulk RNA-seq of 584 ROS/MAP PFC samples: 198 LP-NCI, 178 HP-NCI, 208 AD (De Jager et al. 2018) (D6; not in GSE244209)
- Output: INPP5D level per diagnostic group
- Parameters:
  - test = one-way ANOVA with Tukey's multiple-comparisons test (Supplementary Fig. 2 legend)
  - expression unit, covariates = UNSPECIFIED
- Seed: not applicable

### Step 28: INPP5D pseudobulk by cell type, diagnosis and genotype
- Tool: UNSPECIFIED
- Figure: Supplementary Fig. 2b–i
- Path: branch(Supplementary Fig. 2b–i)
- Input: pseudobulk expression per cell type per individual from ROS/MAP snRNA-seq of 424 participants (Green et al.; Fujita et al.) (D5; not in GSE244209); rs10933431 genotypes G/G n = 28, G/C n = 158, C/C n = 238
- Output: INPP5D by diagnosis within cell type; INPP5D by genotype within cell type
- Parameters:
  - by diagnosis: one-way ANOVA with Dunnett's multiple-comparisons test, within a cell type
  - by genotype: linear model of allele count on INPP5D expression adjusted for sex and age
  - pseudobulk construction = done in the cited study, not here
- Seed: not applicable

### Step 29: INPP5D peptide-level TMT-MS in human brain [added in review]
- Tool: UNSPECIFIED (version source: none; the paper does not say how peptide-level values were extracted or plotted)
- Figure: Fig. 2l–o
- Path: trunk
- Input: TMT-MS peptide-level data mapping to INPP5D (Q92835) in ROS/MAP brain: urea-extracted DLPFC, data generated and reported in ref. 34 (n = 99 AD, 121 HP-NCI, 101 LP-NCI; Fig. 2 legend); TBS-extracted brain (n = 10 AD, 8 HP-NCI, 12 LP-NCI; Fig. 2 legend) (not in GSE244209; Supplementary Data 12 not supplied)
- Output: per-peptide abundance by amino-acid position and diagnosis; summary of phosphatase-domain and C-terminal peptides
- Parameters:
  - test = Kruskal–Wallis with Dunn's multiple-comparisons test, across LP-NCI, HP-NCI and AD (Fig. 2l–o legend)
  - peptide normalisation, aggregation of peptides into domains, domain boundaries = UNSPECIFIED
  - how the TBS TMT-MS samples were processed (search, normalisation) = UNSPECIFIED (not described in §Methods)
- Model / reference: INPP5D UniProt Q92835 (Fig. 2 panel axes "Amino acid position (Q92835)")
- Seed: not applicable

## C. Results and conclusions

| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | Genes retained after the low-expression filter | 12,669 genes quantified in the 3AC experiment (Results); Methods give 13,532 of 43,122 for a 16-sample matrix | 4 |
| R2 | Acute INPP5D inhibition changes a large share of the iMG transcriptome | 2,004 of 12,669 genes differentially expressed between vehicle and 3AC (1.25 µM, 6 h), BH-adjusted p < 0.05; n = 6 per condition | 5 |
| R3 | GO terms among genes higher with 3AC | MHC protein complex; positive regulation of cell–cell adhesion; regulation of adaptive immune response; regulation of immune effector process; antigen processing and presentation of peptide antigen; negative regulation of immune response; COPII-coated ER-to-Golgi transport vesicle; phagophore assembly site membrane; lysosomal membrane; regulation of lipid kinase activity; regulation of phosphatidylinositol 3-kinase activity; growth hormone receptor signalling via JAK-STAT; I-kappaB kinase/NF-kappaB signalling; Fc receptor mediated stimulatory signalling. Summarised in the text as regulation of autophagy, regulation of cytokine production and NF-κB signalling | 7 |
| R4 | GO terms among genes lower with 3AC | mitochondrial matrix; ribonucleoprotein complex biogenesis; focal adhesion; regulation of protein dephosphorylation; sialic acid binding; positive regulation of response to external stimulus; peptidase activator activity involved in apoptotic process; regulation of inflammatory response; regulation of mononuclear cell proliferation | 7 |
| R5 | NF-κB and JAK-STAT pathway genes respond to 3AC | NF-κB set, higher with 3AC: ADORA2A, BCL2L11, BCL3, CCL22, CCL4, CD40, CD83, CD86, CFLAR, DUSP1, GADD45B, IL23A, LIPG, MTHFR, NFKB1, NFKB2, NFKBIA, NFKBIE, NFKBIZ, NR4A2, RELB, SDC4, SLC11A2, SNAI1, STAT5A, TNFAIP2, TNFAIP3, TNIP1, TRAF1, WNT10B; lower: ADORA1, BCL2L1, CASP4, IL1B, MYC, PRKCD, PYCARD, S100A4, ST6GAL1, VIM. JAK-STAT set, lower: CISH, SPRY2, SPRY4; higher: CSF2RA, CSF2RB, IFNLR1, IL10RA, IL13RA1, IL3RA, IL6ST, IL7R, IRF9, JAK3, PIK3R5, PTPN6, SPRED2, STAT2, STAT5B, STAT6 | 8 |
| R6 | Inflammasome components are differentially expressed at RNA level with 3AC, in the downward direction | PYCARD (ASC), CASP1, IL1B and NLRP3 named as DEGs. NLRP3 RNA lower with 3AC, p = 0.00007; PYCARD RNA lower, p = 0.0013 (Welch). At protein level NLRP3 and PYCARD rose (TMT-MS p = 0.009 and 0.01; western blot) | 5, 8 (protein: 15, wet lab) |
| R7 | AD GWAS genes CD33 and PTK2B change at RNA level | CD33 RNA lower with 3AC, p = 0.0003; PTK2B RNA higher, p = 0.00010 (Welch); both also change in the same direction at protein level (p = 0.0006, 0.0009). TREM2 RNA not affected | 8 (protein: 15) |
| R8 | Microglial-state genes: several change, but there is no clear shift from one defined subtype to another | Labelled in Fig. 3f above q = 0.05: higher with 3AC include AXL, BHLHE40, CD83, CCL4, VEGFA, TNFSF18, CST7, MAFB, EGR2, IFI27, CLEC7A, TFRC, ITGAX; lower include JUN, GMNN, CCR2, CD33, ADGRG1, IL1B, CSF1R, SELPLG, TGFB1, CX3CR1, P2RY12, GPR34 (positions read from the panel; gene-level values are in Supplementary Data, not supplied) | 6 |
| R9 | Genes concordant at RNA and protein level with 3AC | Lower in both: ACOT13, ADA, ANXA6, BDH2, CASP4, CCDC127, CD33, CMPK2, DAB2, DMXL2, FAM120B, FCER1G, RETN, SCCPDH, TSPAN15, TTC9. Higher in both: CD207, HLA-DPB1, LPIN2 | 12 |
| R10 | Biallelic loss of INPP5D has a large transcriptional effect | 3,710 DEGs, KO vs isogenic WT, q < 0.05. Labelled lower in KO: MIR3142HG, CLDN1, SLAMF8, CD1A, ADAM19, TIFAB, CD207, NFKB1, NFKB2, NFKBIA, NFKBIZ, TLR4, CTSL, TICAM1, TRAF3, CD36, MRC1, IRAK4, HLA-E | 9 |
| R11 | INPP5D overexpression has a small transcriptional effect | 27 DEGs, OE vs control-transduced, q < 0.05; INPP5D itself among them (higher in OE). qPCR showed about a 50 % increase in INPP5D | 9 |
| R12 | AD brain microglia differ from LP-NCI microglia | 260 DEGs, q < 0.05, pseudobulk; 131 AD and 162 NCI participants. Labelled higher in AD: PTPRG, GPNMB, MYO1E, DIRC3, GAS7, APOE; lower: KIAA2022, PLEKHG5, TLN2, CECR2 | 10 |
| R13 | Reactome pathways enriched in at least two of the three comparisons, with direction (Fig. 7k) | TNFR2 non-canonical NF-κB pathway: OE up, KO down, AD down. Activation of IRF3/IRF7 mediated by TBK1/IKKε: OE up, KO down. TCR signalling: OE up, KO down. Regulation of cholesterol biosynthesis by SREBP/SREBF: OE down, KO up. Aggrephagy: OE down, KO up. Nephrin family interactions: KO up, AD up. Antigen processing-cross presentation: KO down, AD down. Regulation of expression of SLITs and ROBOs: OE up, AD down. Translation: OE up, AD down. Chondroitin sulfate/dermatan sulfate metabolism: OE down, AD up. Synthesis of DNA: KO up, AD down | 11 |
| R14 | Only one pathway is enriched in all three comparisons | TNFR2 non-canonical NF-κB pathway: down in AD microglia and in INPP5D KO iMGs, up with INPP5D overexpression | 11 |
| R15 | Leading-edge genes driving enrichment in KO vs WT | NFKB1, NFKB2, NFKBIA, TRAF3, TICAM1, IRAK4, TLR1, TLR4, CD36, CTSS, CTSL, MRC1, CD207, ITGB5, B2M, NCF4, HLA-E, across "Diseases of immune system", "Toll-like receptor cascades" and "Antigen processing-cross presentation" | 11 |
| R16 | iMGs sit with brain microglia, not with neurons or astrocytes | 7,121 iMG nuclei; 55,671 brain nuclei (39,239 glutamatergic neurons, 14,958 astrocytes, 1,474 microglia); iMG cluster overlaps brain microglia in the UMAP; INPP5D expression largely confined to brain microglia and iMGs | 18–20 |
| R17 | INPP5D is expressed in all microglial subclusters but is lower in cluster 13 | adjusted p = 8.0 × 10^−226 (Wilcoxon rank-sum, FDR). Cluster 13 markers include F13A1, MRC1, COLEC12, CD163, genes of border-associated macrophages | 21 |
| R18 | Co-culture dataset size and structure | 24,717 cells (11,201 iMGs, 13,517 iNs); mean genes per cell 5,836 (iMGs), 6,596 (iNs); mean UMIs per cell 37,027 and 37,112; 17 clusters; no obvious shift in cluster membership by iMG genotype for iMGs or iNs | 23, 24 |
| R19 | DEGs between HET and WT iMGs in co-culture (top 12 by adjusted p) | Lower in HET: PUS7L (adj p 0, avg log FC 0.25), FCGBP (2.1e−200, 0.97), ASGR2 (9.3e−174, 0.50), CHCHD2 (2.2e−137, 0.49), PSMC4 (5.4e−110, 0.35), CD207 (3.6e−76, 0.50), GLO1 (4.3e−68, 0.44), FCER1A (4.7e−29, 0.27). Higher in HET: APOE (4.2e−46, −0.41), CTSD (1.5e−18, −0.27), ACY3 (1.3e−06, −0.26), CCL22 (1.4e−06, −0.50). APOE rise confirmed by ELISA of conditioned medium | 25 (wet lab for APOE protein) |
| R20 | Neurons co-cultured with HET iMGs differ from those with WT iMGs | 109 DEGs. Lower with HET iMGs: SFRP2 (7.03e−112, 0.59), MGST1 (8.14e−97, 0.45), TTYH1 (1.93e−84, 0.43), GSTP1 (3.22e−87, 0.39), LIX1 (1.46e−84, 0.30), COL2A1 (6.09e−82, 0.27), EIF5A (6.71e−82, 0.26), RAN (1.74e−79, 0.25). Higher: SYT4 (8.53e−89, −0.42), PCDH9 (5.51e−78, −0.38), EDIL3 (5.48e−76, −0.29), RUNX1T1 (2.10e−76, −0.27) | 25 |
| R21 | Pathways in neurons by GSEA | Higher with HET iMGs: synaptic and projection terms (axon development, axonogenesis, modulation of chemical synaptic transmission, regulation of neuron projection development, synapse organisation; e.g. GOCC_NEURON_PROJECTION padj 1.2e−15, NES −1.8; GOCC_AXON 4.7e−14, −2.0). Lower: cytoplasmic translation, mRNA splicing via spliceosome, ribonucleoprotein complex biogenesis, ribosome biogenesis (e.g. GOCC_RIBONUCLEOPROTEIN_COMPLEX padj 1.2e−19, NES 1.9; GOCC_RIBOSOME 1.2e−14, 2.0) | 26 |
| R22 | Proteome response to 3AC | 7,866 proteins quantified, 159 differentially expressed. AD GWAS proteins changed: CD33, EIF4G3, TMEM106B, CTSH, SORL1, GRN, FDFT1, IL34, PTK2B, CD2AP. Lower with 3AC: lysosomal CTSD, CTSS; complement C1QA, C1QB; scavenger receptors MRC1, MSR1 and others | 15, 16 |
| R23 | Proteome response to heterozygous loss | 71 DEPs of 7,868 quantified: 38 higher and 33 lower in HET. MRC1 the most strongly affected after INPP5D itself. Higher in HET include "myeloid cell activation in immune response" proteins (PYGL, TCIRG1, GLA, FCGR3B, TNFRSF1B, HK3, S100A9, S100A8, GLB1, IDH1, FUCA1, LAMP1, NR4A3), lysosomal proteins, IL1RN, PLA2G7, COLEC12. Lower in HET include TTC9, PDIA5, USO1 ("USOA1B" as printed), IRF2BPL, SEPTIN3, P2RX7. Lysosomal DEPs (Fig. 6f): CYBRD1, CTSA, SIDT2, TMEM106B, FUCA1, TCIRG1, GLB1, NCF2, GLA, LAMP1, LIPA; GSEA lysosome enrichment (Fig. 6b, c). Microglial proteins AIF1, P2RY12, CX3CR1, C1QA unchanged (Fig. 5e, unpaired t-test); INPPL1 unchanged | 15, 16 |
| R24 | Acute and chronic reductions share few proteins, often in opposite directions | 14 DEPs shared; 10 lower with 3AC but higher in HET (BDH2, DMXL2, FCGR3B, FUCA1, H2AFY2, HK3, LAMP1, MRC1, PYGL, TMEM106B); chi-square p < 1 × 10^−15 | 16 |
| R25 | INPP5D RNA is elevated in AD brain | Bulk RNA-seq of 584 ROS/MAP PFC samples (198 LP-NCI, 178 HP-NCI, 208 AD); pseudobulk by cell type; rs10933431 allele count associated with INPP5D expression in microglia (linear model adjusted for sex and age) | 27, 28 |
| R26 | In AD brain, INPP5D peptides from the phosphatase domain are reduced while C-terminal peptides are elevated | Urea TMT-MS: 99 AD, 121 HP-NCI, 101 LP-NCI; TBS TMT-MS: 10 AD, 8 HP-NCI, 12 LP-NCI; Kruskal–Wallis with Dunn's (Fig. 2l–o; paper §Results "Full-length aqueous-soluble INPP5D protein levels are reduced in the AD brain"). Exact p-values are shown only as asterisks | 29 |
| C1 | Acute reduction of INPP5D activity alters RNA profiles of innate immune processes: autophagy regulation, cytokine production and NF-κB signalling | R2, R3, R5 | 5, 7, 8 |
| C2 | Reduced INPP5D activity leads to inflammasome activation, with a negative feedback that represses transcription of inflammasome components | RNA: NLRP3, PYCARD, IL1B, CASP1 lower with 3AC (R6). The activation itself rests on wet-lab data: higher ASC and NLRP3 protein, cleaved caspase-1, ASC specks, IL-1β and IL-18 secretion blocked by caspase-1 and NLRP3 inhibitors, IL1B mRNA falling by qPCR while IL-1β secretion rises | 5, 8 (and wet lab) |
| C3 | Acute inhibition changes individual microglial-state genes without moving the cells from one defined subtype to another | R8 | 6 |
| C4 | Loss and gain of INPP5D move immune pathways in opposite directions, and loss has by far the larger effect | 3,710 vs 27 DEGs (R10, R11); five pathways shared by KO and OE, all in opposite directions (R13) | 9, 11 |
| C5 | INPP5D loss-of-function iMGs resemble microglia in the AD brain more closely than iMGs with raised INPP5D do, supporting reduced INPP5D function in AD microglia | KO and AD agree in direction for TNFR2 non-canonical NF-κB (down), antigen processing-cross presentation (down) and nephrin family interactions (up), and disagree for synthesis of DNA; OE and AD disagree for all four pathways they share (R13, R14). Also rests on wet-lab data: lower full-length soluble INPP5D protein in AD brain; IL-18 and ASC specks inversely related to INPP5D in AD tissue | 9, 10, 11 (and wet lab) |
| C6 | INPP5D expression in human brain is enriched in microglia, iMGs are transcriptionally similar to brain microglia, and INPP5D is lower in a border-associated-macrophage-like subcluster | R16, R17; also immunostaining and western blot | 18–21 (and wet lab) |
| C7 | Loss of one copy of INPP5D in microglia changes gene expression in co-cultured neurons (synaptic genes up, RNA-splicing and ribonucleoprotein genes down) and raises APOE in the microglia | R19, R20, R21 | 25, 26 |
| C8 | Chronic partial loss changes immune-response and lysosomal proteins and differs from acute inhibition, consistent with a feedback response | R23, R24; autophagic-flux and cytokine assays (wet lab) | 15, 16 (and wet lab) |

## D. Provenance

- PDF pages for methods: main PDF pp. 16–20 (Methods; "Bulk RNA sequencing" p. 19, "Single nucleus RNAseq analysis" p. 18, co-culture scRNA-seq p. 20, proteomic data processing p. 20, "Statistics and reproducibility" p. 20); Data availability pp. 20–21. Figure legends used: Fig. 1 (p. 4), Fig. 3 (p. 8), Fig. 6 (p. 12), Fig. 7 (p. 14), Fig. 8 (p. 16). Panels read directly from the PDF as images: Fig. 3 (p. 7), Fig. 7 (p. 13), Fig. 8 (p. 15). Fig. 2 legend (paper.md) used for step 29 (added in review). Supplementary PDF: Supplementary Figs 1, 2, 5, 6, 9–12 legends.
- Traceability: the paper has no "(Methods)" pointers to a supplement; all computational methods are in the main Methods. Attribution decisions:
  - Step 5, limma + BH + FDR < 0.05: attached to the trunk because the Fig. 3a legend itself names limma and BH for that panel.
  - Step 9, test for KO and OE: the only general statement (Methods, limma) is not repeated in the Fig. 7 legend, and the panel axes read "B-value"/"q-value". Recorded as limma per Methods with the sleuth reading as a discrepancy; the trunk parameter is uncertain.
  - Step 4, filter: Methods value attached to the trunk; the retained-gene count is taken from Results for the 3AC experiment because the Methods count is tied to a 16-sample matrix that cannot be the 12-sample 3AC set.
  - Step 13 (HET bulk RNA-seq) is a branch: its only output is Supplementary Fig. 9b. Its parameters are not carried to the trunk.
  - Steps 27–28 are branches whose tests (ANOVA with Tukey or Dunnett; linear model with sex and age) come from the Supplementary Fig. 2 legend and are not carried to step 10, whose test stays UNSPECIFIED.
  - Step 25 thresholds (FDR 0.05, log FC 0.25) come from the Fig. 8f and 8h legends, which are the trunk panels.
  - Review move (step 10, pseudobulk construction): the earlier note quoting the Supplementary Fig. 2 description of pseudobulk levels sat on trunk step 10. Supplementary Fig. 2 is reached only from the Results sentence on INPP5D transcripts in AD brain (branch steps 27–28), not from the Fig. 7j legend or the Results sentence for Fig. 7j. The value now belongs to branch step 28 and step 10 records UNSPECIFIED with a pointer.
  - Supplement-sourced trunk parameters checked and kept: step 12 score (Supplementary Fig. 5; Results sentence for Fig. 3c cites Supplementary Fig. 5); step 6 gene-set sources (Supplementary Fig. 6; Results cite it); step 24 marker genes (Supplementary Figs 10, 11; Results for Fig. 8b, c cite them); step 26 gene-set collection (Supplementary Fig. 12; Results and Fig. 8 legend cite it); step 16 Supplementary Fig. 9c, d (Results cite Supplementary Fig. 9 for the acute–chronic overlap).
- Least certain trunk parameters: (1) the differential-expression method for KO vs WT and OE vs control (limma per Methods, sleuth per figure axes); (2) the limma model for 3AC vs vehicle, in particular the transformation of TPM and whether donor line was modelled; (3) the GSEA implementation, ranking metric and whether "p < 0.05" is nominal or adjusted.
- Supplementary files read: `41467_2023_42819_MOESM1_ESM.pdf` (Supplementary Figs 1–12 and source blots), as `supplement.md`. No Supplementary Data tables, Reporting Summary or Source Data file were supplied (`supp_files_index.md` lists none).
- Code files read: none; the paper links no code (`code/SOURCES.md`).
- Could not open or resolve: Supplementary Data 1–24 (DEG, DEP, marker and GSEA tables; cell-line tables), the Nature Portfolio Reporting Summary, the Source Data file; the GEO series and sample records for GSE244209 (not consulted, so the sample list of the deposit is not established here); the interactive viewer at youngpearselab.shinyapps.io (not opened); the gene label "SPH" in Supplementary Fig. 10 (picture text did not convert); gene-level values behind Fig. 3f (positions read by eye from the panel).
