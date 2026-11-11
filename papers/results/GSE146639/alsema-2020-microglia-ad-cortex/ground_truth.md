# Ground truth: Microglia from Alzheimer's disease donors and non-demented elderly in acute human post-mortem cortex

Source: Alsema AM, Jiang Q, Kracht L, et al. (2020) Profiling Microglia From Alzheimer's Disease Donors and Non-demented Elderly in Acute Human Postmortem Cortical Tissue. Front. Mol. Neurosci. 13:134. DOI 10.3389/fnmol.2020.00134. Code: none linked by the paper (see `code/SOURCES.md`); everything below comes from the paper text, its figure legends and Supplementary Tables S1 to S11.

All data in every step come from GEO series GSE146639 (bulk RNA-seq, bc-Smart-seq2 and 10x Genomics data of sorted microglia). The only external inputs are published gene lists (steps 11, 18, 28 and 33), which are not in GSE146639.

## A. Workflow (decision level)

0. Input — no code was released; the paper's analysis starts from raw reads, and the GSE146639 deposit handed to an agent holds count-level files: a bulk gene-level table, bc-Smart-seq2 UMI counts for about 11,800 cells, and unfiltered 10x droplet matrices for two donors — state: aligned and counted (steps 1 to 8), not cell-called (10x), not QC'd, no labels, produced by the authors {trunk}
1. Bulk: strip the 9-base NEXTflex molecular labels from reads and align — HISAT2 2.1.0 — GRCh38.92 with Ensembl annotation `[upstream]` {trunk}
2. Bulk: sort, assign read groups, verify mate-pair information, mark duplicates — samtools 1.9, Picard Tools 1.140 `[upstream]` {trunk}
3. Bulk: quantify reads per gene and remove PCR duplicates on the molecular labels — featureCounts (Subread 1.6.2) and a BIOO Scientific bash script (version 2) — label-based deduplication `[upstream]` {trunk}
4. bc-Smart-seq2: demultiplex, keep whitelisted cell barcodes, move cell barcode and UMI into the read name — UMI-tools 0.5.3 (`extract`) — a cell-barcode whitelist `[upstream]` {trunk}
5. bc-Smart-seq2: align single-end — HISAT2 2.1.0 — GRCh38.91 with Ensembl annotation, default parameters; sort and index BAMs `[upstream]` {trunk}
6. bc-Smart-seq2: assign reads to genes and count unique molecules per gene and cell — featureCounts 1.6.0 with `-primary`, then UMI-tools `count` — UMI deduplication `[upstream]` {trunk}
7. bc-Smart-seq2: drop failed pools — nine pools with less than 10 % of sequenced reads assigned to features were excluded `[upstream]` (whether the deposit already excludes them is not established) {trunk}
8. 10x: demultiplex, align and count — Cell Ranger (version UNSPECIFIED) — GRCh38 with Ensembl transcriptome annotation, default parameters `[upstream]` {trunk}
9. Bulk: remove lowly expressed genes — data-adaptive flag method (George and Chang, 2014), then keep genes above 3 CPM in at least two samples {trunk}
10. Bulk: compute CPM and log2(CPM + 1) for display {trunk}
11. Bulk: check purity with a heat map of cell-type marker genes — markers pooled from three published datasets, top 25 most abundant genes plotted {trunk}
12. Bulk: principal component analysis — `prcomp` on rlog-transformed counts of the 500 most variable genes — samples coloured by donor, group, sex, region and age {trunk}
13. Bulk: library-size normalisation for testing — edgeR 3.28.1 `calcNormFactors` — upper-quartile method {trunk}
14. Bulk: male against female, each region separately — edgeR likelihood ratio test — design Sex + Age {branch: Supplementary Table S3}
15. Bulk: LPS against GFS within donor (eight donors with both regions) — edgeR likelihood ratio test — design Brain Region + Donor {branch: Supplementary Figure S3}
16. Bulk: AD against CTR and AD against CTR+, each region separately — edgeR likelihood ratio test — design Donor Group + Age + Sex {trunk}
17. Bulk: effect size and calling — report the "regular" logFC (difference of group mean log2 CPM) in place of edgeR's logFC; call genes at FDR < 0.05 and |logFC| > 1 {trunk}
18. Bulk: inspect mouse DAM genes in the human bulk data — box plots and a row z-score heat map of log2 CPM; judged on the step 16 and 17 results {trunk}
19. bc-Smart-seq2: cell and gene QC — per-donor library-size window of median ± 3 MAD on log total counts, more than 3,000 genes treated as doublets, more than 10 % mitochondrial transcripts removed, genes kept if detected in at least three cells {trunk}
20. bc-Smart-seq2: normalise — Seurat 3.1.5 — counts divided by the cell total, multiplied by 10,000, log-transformed {trunk}
21. bc-Smart-seq2: select highly variable genes — Seurat "mean variability" method — lowly expressed genes deliberately allowed in (about 600 extra genes) {trunk}
22. bc-Smart-seq2: regress out unwanted variation — number of detected genes, ribosomal content, mitochondrial content, and sequencing superpool or i7 sample index — no integration across donors {trunk}
23. bc-Smart-seq2: PCA and graph-based clustering — Seurat 3.1.4, Louvain — first 15 principal components, resolution 0.5, chosen after scanning 0.1 to 2.0 for the most stable cluster number {trunk}
24. bc-Smart-seq2: UMAP embedding and marker overlays — Seurat — cell-type markers RBFOX3, MOG, GFAP, CCR2, HBA1, ITGAX {trunk}
25. bc-Smart-seq2: composition — share of each cluster within each donor, shown by donor group; judged by eye, no test {trunk}
26. bc-Smart-seq2: cluster-enriched genes — Seurat `FindAllMarkers` — logistic regression, each cluster against all others, default thresholds, `only.pos = TRUE` {trunk}
27. bc-Smart-seq2: GO enrichment of cluster-enriched genes — clusterProfiler 3.14.3 with org.Hs.eg.db 3.10.0 — p-value cutoff 0.01, q-value cutoff 0.05, human genome as background {branch: Supplementary Figure S5}
28. bc-Smart-seq2: gene-set scores — mean normalised expression per cell of three published gene sets; each cluster against all other clusters by linear regression with covariates; Bonferroni correction {trunk}
29. 10x: barcode filtering — DropletUtils — keep barcodes with more than 100 UMIs {trunk}
30. 10x: per-donor cell and gene QC — mitochondrial ceiling 10 % (donor 2018-135) or 5 % (donor 2019-010); an upper UMI ceiling set from the expected multiplet rate; genes kept if detected in at least three cells {trunk}
31. 10x: each donor analysed on its own — regress out total UMI count, ribosomal and mitochondrial content; first 20 principal components; Louvain clustering at resolution 0.6; UMAP {trunk}
32. 10x: cluster-enriched genes per donor — Seurat `FindAllMarkers` — logistic regression, default thresholds, `only.pos = TRUE` {branch: Supplementary Tables S10 and S11}
33. 10x: gene-set scores per donor — same three gene sets and one-against-rest linear regression as step 28, with fewer covariates; Bonferroni correction {trunk}

Tags: `[upstream]` for a step done before the code's input existed, by whoever produced that input; `[code-only]` for a step in the code but not the paper; `[paper-only]` for the reverse; `[supplement-only]` for a step described only in the supplement; `[branch-only]` for a branch split out from a trunk step because its parameters differ. Every line ends with `{trunk}` or `{branch: <terminal figure>}`.

Because no code was released, `[upstream]` is used here for a step done before the deposited count-level files existed. No step is `[code-only]`; every step is in effect paper-only, so the `[paper-only]` tag is not repeated on each line.

## B. Full parameter record

### Step 0: Input
- Loaded by: no code released. The paper's analysis starts from raw sequencing reads (§Preprocessing of RNA-Sequencing Data). An agent under test starts from the supplementary files of GSE146639.
- Object: (a) bulk RNA-seq, gene-level expression for 25 sorted-microglia samples (GSE146639); (b) bc-Smart-seq2, UMI counts for about 11,800 cells from 14 donors (GSE146639); (c) 10x Genomics, unfiltered droplet matrices, one per donor, for donors 2018-135 and 2019-010 (GSE146639). No processed objects, no per-cell metadata table, no cell-type or cluster labels.
- Design (paper §Results; Supplementary Tables S1 and S2, checked row by row): 27 donors in all, CTR 6, CTR+ 9, AD 11, MCI 1. Bulk: 25 samples (13 LPS, 12 GFS) from 17 donors, CTR 3, CTR+ 7, AD 7; eight donors gave both regions. Single cell: 14 LPS samples from 14 donors, CTR 4, CTR+ 5, MCI 1, AD 4 (Figure 3 legend); the two 10x donors (2018-135 AD, 2019-010 MCI) are among these 14. Four donors (2018-018 CTR; 2018-021, 2018-064, 2018-090 CTR+) are in both the bulk and the single-cell cohort. Donor group, sex, age and region per sample are in Tables S1 and S2, not in the deposit.
- Already done to it: steps 1 to 6 and 8 (authors; paper §Preprocessing of RNA-Sequencing Data). Step 7 (exclusion of nine failed pools): the paper describes it as preprocessing; whether the deposited matrix already excludes those pools is UNSPECIFIED.
- Not yet done to it: bulk gene filtering and normalisation (steps 9 to 13); bc-Smart-seq2 cell and gene QC (step 19; the deposit holds about 11,800 cells against 9,764 analysed); 10x barcode filtering (step 29; the deposit is unfiltered) and cell QC (step 30); every later step.
- Evidence: `/home/claude/cdc/data_readme.md` (row for GSE146639: "Sorted microglia from AD/ctrl cortex: bulk + Smart-seq2 + 10x", about 11.8k + about 4k cells, no per-cell metadata, no cell-type labels; caveat that the 10x files are unfiltered droplet matrices) and the paper's Data Availability Statement. The per-file description of the deposit was not available when this file was written, so the state of the bulk table (raw deduplicated counts or a normalised table) and how a bc-Smart-seq2 cell is tied to its donor are UNSPECIFIED.

### Step 1: Bulk read trimming and alignment [upstream]
- Tool: HISAT2 2.1.0 (version source: paper §Preprocessing of RNA-Sequencing Data)
- Figure: none (feeds step 2)
- Path: trunk
- Input: bulk paired-end 75 bp reads, 25 samples (GSE146639, raw reads in SRA)
- Output: alignments
- Parameters:
  - NEXTflex molecular labels of nine base pairs stripped from the sequence before alignment (paper §Preprocessing); tool used for stripping = UNSPECIFIED
  - HISAT2 alignment options = UNSPECIFIED (the paper states "default parameters" only for the single-cell alignment, step 5)
  - strandedness setting = UNSPECIFIED
- Model / reference: GRCh38.92 reference genome with Ensembl annotation (paper §Preprocessing)
- Seed: UNSPECIFIED

### Step 2: Bulk BAM processing [upstream]
- Tool: samtools 1.9; Picard Tools 1.140 (version source: paper §Preprocessing)
- Figure: none (feeds step 3)
- Path: trunk
- Input: alignments from step 1
- Output: sorted BAMs with read groups, checked mate information and duplicates marked
- Parameters:
  - operations: sorting, read group assignment, verification of mate-pair information, marking of duplicates (paper §Preprocessing)
  - which tool performed which operation, and all options = UNSPECIFIED
- Model / reference: none
- Seed: not applicable

### Step 3: Bulk quantification and molecular-label deduplication [upstream]
- Tool: featureCounts, Subread 1.6.2 (version source: paper §Preprocessing); bash script by BIOO Scientific, version 2, release date 11/1/14 (paper §Preprocessing; no URL given)
- Figure: Supplementary Figure S2A–C (total, uniquely mapped and exonic reads per sample)
- Path: trunk
- Input: BAMs from step 2
- Output: deduplicated gene-level counts per bulk sample
- Parameters:
  - featureCounts options (feature type, attribute, strandedness, multi-mapping, paired-end counting) = UNSPECIFIED
  - deduplication: PCR duplicates removed on the NEXTflex molecular labels (paper §Preprocessing); order relative to counting as written in the paper is "quantified using featureCounts ... and based on NEXTflex barcodes deduplicated"
- Model / reference: Ensembl annotation for GRCh38.92 (paper §Preprocessing)
- Seed: not applicable

### Step 4: bc-Smart-seq2 demultiplexing and barcode extraction [upstream]
- Tool: UMI-tools 0.5.3 (version source: paper §Preprocessing)
- Figure: none (feeds step 5)
- Path: trunk
- Input: bc-Smart-seq2 reads per pool (GSE146639, raw reads in SRA)
- Output: reads with cell barcode and UMI in the read name
- Parameters:
  - a cell barcode whitelist was used to filter barcodes (paper §Preprocessing); how the whitelist was built (known plate barcodes or `umi_tools whitelist`) = UNSPECIFIED
  - `umi_tools extract` used to move cell barcode and UMI to the read name (paper §Preprocessing); barcode pattern, barcode and UMI lengths = UNSPECIFIED
- Model / reference: none
- Seed: not applicable

### Step 5: bc-Smart-seq2 alignment [upstream]
- Tool: HISAT2 2.1.0 (version source: paper §Preprocessing)
- Figure: none (feeds step 6)
- Path: trunk
- Input: extracted reads from step 4
- Output: sorted, indexed BAMs
- Parameters:
  - single-end alignment, "default parameters" (paper §Preprocessing)
  - sorting and indexing tool = UNSPECIFIED
- Model / reference: GRCh38.91 reference genome with Ensembl annotation (paper §Preprocessing). Note the bulk data used release 92.
- Seed: UNSPECIFIED

### Step 6: bc-Smart-seq2 gene assignment and UMI counting [upstream]
- Tool: featureCounts 1.6.0 (version source: paper §Preprocessing); UMI-tools 0.5.3 `count`
- Figure: none (feeds step 19)
- Path: trunk
- Input: BAMs from step 5
- Output: UMI counts per gene and per cell
- Parameters:
  - featureCounts flag `-primary` (paper §Preprocessing); other featureCounts options = UNSPECIFIED
  - PCR duplicates removed and unique molecules counted per gene and per cell with `umi_tools count` (paper §Preprocessing); deduplication method and options = UNSPECIFIED
- Model / reference: Ensembl annotation for GRCh38.91
- Seed: not applicable
- Reported outcome: about 350,000 raw reads per cell gave an average of 19,050 UMIs per cell (paper §Single-Cell RNA Sequencing Library Preparation)

### Step 7: bc-Smart-seq2 exclusion of failed pools [upstream]
- Tool: UNSPECIFIED
- Figure: none (feeds step 19)
- Path: trunk
- Input: per-pool assignment statistics from step 6
- Output: pools retained for analysis
- Parameters:
  - exclude pools in which less than 10 % of total sequenced reads were assigned to features; nine pools excluded (paper §Preprocessing). A pool is 84 cells (paper §Single-Cell RNA Sequencing Library Preparation).
  - which pools, and from which donors = UNSPECIFIED
- Model / reference: none
- Seed: not applicable
- Note: marked `[upstream]` because the paper lists it under preprocessing, but whether the deposited count matrix already excludes these pools is not established (step 0).

### Step 8: 10x demultiplexing, alignment and counting [upstream]
- Tool: Cell Ranger, version UNSPECIFIED
- Figure: none (feeds step 29)
- Path: trunk
- Input: 10x Chromium 3' v2 reads for donors 2018-135 and 2019-010 (GSE146639, raw reads in SRA)
- Output: unfiltered barcode-by-gene matrices
- Parameters:
  - "default parameters" (paper §Preprocessing)
  - expected-cells or force-cells setting = UNSPECIFIED
- Model / reference: GRCh38 genome with Ensembl transcriptome annotation (paper §Preprocessing); Ensembl release = UNSPECIFIED
- Seed: not applicable
- Reported outcome: about 42,500 raw reads per cell gave an average of 629 UMIs per cell (paper §10x Genomics Chromium Single-Cell 3' Library Construction)

### Step 9: Bulk gene filtering
- Tool: data-adaptive flag method (George and Chang, 2014); implementation and version UNSPECIFIED. R version UNSPECIFIED.
- Figure: none (feeds steps 10 to 18)
- Path: trunk
- Input: bulk gene counts from step 3, 25 samples (GSE146639)
- Output: filtered bulk count table
- Parameters:
  - first filter: data-adaptive flag method to remove lowly expressed genes (paper §Downstream Analysis); its settings = UNSPECIFIED
  - second filter: keep genes with expression higher than 3 CPM in at least two samples (paper §Downstream Analysis)
  - whether filtering was done once on all 25 samples or per comparison = UNSPECIFIED. Supplementary Table S3 lists 15,365 genes per region and Tables S4 and S5 list 15,375 genes per block, so the gene set differs slightly between comparisons.
- Model / reference: none
- Seed: not applicable
- Reported outcome: after both gene filters the average library size was 3.8 million counts (standard deviation 2.2 million) (paper §Downstream Analysis)

### Step 10: Bulk CPM
- Tool: UNSPECIFIED (formula given)
- Figure: Figure 1B, Figure 2B–D, Supplementary Figure S3 (all show log2 CPM)
- Path: trunk
- Input: filtered counts from step 9 (GSE146639 bulk)
- Output: CPM and log2(CPM + 1) per gene and sample
- Parameters:
  - CPM = (counts of gene i / sample library size) × 10^6 (paper §Downstream Analysis)
  - log2(CPM + 1) for box plots and heat maps (paper §Downstream Analysis)
  - whether the library size here is the raw or the normalised (step 13) library size = UNSPECIFIED
- Model / reference: none
- Seed: not applicable

### Step 11: Bulk purity heat map
- Tool: UNSPECIFIED (heat map package not named)
- Figure: Figure 1B
- Path: trunk
- Input: log2(CPM + 1) from step 10 (GSE146639 bulk); cell-type marker lists from Lake et al. (2016), Galatro et al. (2017a) and Zhong et al. (2018) (external, not in GSE146639)
- Output: heat map of marker expression across the 25 bulk samples, grouped CTR, CTR+, AD
- Parameters:
  - markers from the three datasets were combined and "the top 25 most abundant genes were plotted" (paper §Downstream Analysis); whether 25 in total or 25 per cell type, and how abundance was ranked = UNSPECIFIED
  - cell types shown: microglia (two blocks, one per source), astrocytes, excitatory neurons, inhibitory neurons, granulocytes, endothelial cells, pericytes, oligodendrocytes, oligodendrocyte precursor cells, neural progenitor cells (Figure 1B)
  - the marker genes themselves = UNSPECIFIED (not listed in the paper or its supplement)
- Model / reference: Lake et al. (2016); Galatro et al. (2017a); Zhong et al. (2018)
- Seed: not applicable

### Step 12: Bulk PCA
- Tool: `prcomp` (R stats; version UNSPECIFIED); rlog transformation (package not named in the paper; UNSPECIFIED)
- Figure: Figure 2A
- Path: trunk
- Input: bulk counts, all 25 samples (GSE146639 bulk); the paper says "rlog transformed counts" and does not say whether the step 9 gene filter had been applied first
- Output: sample scores on PC1 and PC2
- Parameters:
  - transformation: rlog of counts (paper §Downstream Analysis); blind or design-aware = UNSPECIFIED
  - count table passed to rlog (before or after the step 9 gene filter) = UNSPECIFIED
  - genes: the 500 most variable genes (paper §Downstream Analysis); variance measure = UNSPECIFIED
  - centring and scaling in `prcomp` = UNSPECIFIED
  - samples coloured by donor label, donor group, sex, region and age (Figure 2A)
- Model / reference: none
- Seed: not applicable

### Step 13: Bulk normalisation for testing
- Tool: edgeR 3.28.1, `calcNormFactors` (version source: paper §Downstream Analysis)
- Figure: none (feeds steps 14 to 16)
- Path: trunk
- Input: filtered bulk counts from step 9 (GSE146639 bulk)
- Output: normalisation factors
- Parameters:
  - method: upper-quartile normalisation (paper §Downstream Analysis)
  - quantile value passed = UNSPECIFIED
- Model / reference: none
- Seed: not applicable

### Step 14: Bulk differential expression, male against female
- Tool: edgeR 3.28.1 (paper §Downstream Analysis)
- Figure: Supplementary Table S3
- Path: branch(Supplementary Table S3)
- Input: bulk counts, GFS samples (female n = 5, male n = 7) and LPS samples (female n = 6, male n = 7) analysed separately (GSE146639 bulk)
- Output: per-gene logFC and FDR, male against female, per region
- Parameters:
  - design: Sex, controlling for Age (paper §Downstream Analysis); age as a continuous covariate is implied, coding = UNSPECIFIED
  - donor group not in the model (paper §Downstream Analysis lists only Sex and Age)
  - test: likelihood ratio test "as implemented in edgeR", giving FDR values (paper §Downstream Analysis); dispersion estimation method, robust option and multiple-testing method behind "FDR" = UNSPECIFIED
  - calling: FDR < 0.05 and |logFC| > 1 (step 17)
  - genes classed as sex-chromosomal or autosomal from a chromosome column (Supplementary Table S3)
- Model / reference: none
- Seed: not applicable
- Discrepancy: the Methods say the reported logFC is the difference of group mean log2 CPM. In Supplementary Table S3 that holds for the LPS block, but the GFS logFC column equals exactly 5/12 of the male-minus-female difference of mean log2 CPM (which is the male mean minus the mean of all 12 GFS samples). The count of "two autosomal genes in GFS" in the Results follows the table's column as printed. With the logFC defined as in the Methods, 11 autosomal genes in GFS would pass FDR < 0.05 and |logFC| > 1 (PIM1, MYC, RASGEF1B, ANKRD22, RUNX1, IRF2BPL, COL1A2, ANGPTL4, NR4A2, CYP26A1, AC233723.2).

### Step 15: Bulk differential expression, LPS against GFS
- Tool: edgeR 3.28.1 (paper §Downstream Analysis)
- Figure: Supplementary Figure S3, Supplementary Table S4
- Path: branch(Supplementary Figure S3)
- Input: bulk counts for the eight donors with both regions, 16 samples: 2016-080, 2016-105, 2017-005, 2017-024, 2017-039, 2017-078, 2018-018, 2018-021 (GSE146639 bulk; donor list from Supplementary Table S4 column headers)
- Output: per-gene logFC and FDR, LPS against GFS
- Parameters:
  - design: within-subject, factors Brain Region and Donor (paper §Downstream Analysis)
  - test: edgeR likelihood ratio test, FDR (paper §Downstream Analysis); dispersion estimation = UNSPECIFIED
  - calling: FDR < 0.05 and |logFC| > 1 (step 17); reported logFC = mean log2 CPM in LPS minus mean log2 CPM in GFS (verified against Supplementary Table S4)
  - display: selected genes as log2 CPM, marked JAML, CST7 and TREM1 *** FDR < 0.001 and AC011451.1 * FDR = 0.04 (Supplementary Figure S3 legend); HBEGF is named in the Results but not in that legend
- Model / reference: none
- Seed: not applicable

### Step 16: Bulk differential expression between donor groups
- Tool: edgeR 3.28.1 (paper §Downstream Analysis)
- Figure: Figure 2B, Supplementary Table S5
- Path: trunk
- Input: bulk counts, each region separately (GSE146639 bulk). GFS: CTR 2, CTR+ 4, AD 6. LPS: CTR 3, CTR+ 6, AD 4.
- Output: per-gene logFC and FDR for AD against CTR+ and AD against CTR, in GFS and in LPS (four result tables)
- Parameters:
  - design: Donor Group (CTR, CTR+, AD), controlling for Age and Sex (paper §Downstream Analysis)
  - comparisons: AD against CTR, and AD against CTR+ (paper §Results, Supplementary Table S5). CTR against CTR+ is not reported.
  - whether one three-group model was fitted per region with two contrasts, or each pair of groups was fitted on its own subset of samples = UNSPECIFIED (each block of Supplementary Table S5 shows only the samples of the two groups compared; all four blocks list the same 15,375 genes)
  - the LPS and GFS regions were analysed separately for between-subject comparisons (paper §Downstream Analysis)
  - test: likelihood ratio test as implemented in edgeR, giving FDR values (paper §Downstream Analysis); dispersion estimation method = UNSPECIFIED; multiple-testing method = UNSPECIFIED
  - RIN, post-mortem delay, pH and sequencing pool are not in the model (paper §Downstream Analysis lists only Group, Age and Sex)
  - reason given for the covariates: age and sex were accounted for "because subtle effects were visible in the PCA" (paper §Results)
  - display: Figure 2B shows SIGLEC1, CXCL10 and CXCR2 as log2 CPM by group, marked *** FDR = 0.002 (SIGLEC1) and * FDR = 0.02 (CXCL10, CXCR2), AD against CTR+ (Figure 2B legend)
- Model / reference: none
- Seed: not applicable

### Step 17: Bulk effect size and calling of differentially expressed genes
- Tool: UNSPECIFIED (arithmetic on log2 CPM)
- Figure: Figure 2B; Supplementary Tables S3 to S5 (logFC and FDR columns)
- Path: trunk
- Input: edgeR results from steps 14 to 16; log2 CPM from step 10
- Output: lists of differentially expressed genes
- Parameters:
  - reported logFC: the "regular" log fold change, the average log2 CPM of one group minus that of the other, chosen in place of edgeR's own logFC because for a subset of significant genes edgeR's logFC was much larger in absolute value and the authors "opted to report the most conservative of the two" (paper §Downstream Analysis). Verified: in Supplementary Tables S4 and S5 and the LPS block of S3 the logFC column equals the difference of group mean log2 CPM to rounding error.
  - thresholds: FDR < 0.05 and abs(logFC) > 1 (paper §Downstream Analysis); the FDR comes from edgeR, the logFC threshold is applied to the regular logFC
- Model / reference: none
- Seed: not applicable
- Discrepancy: see step 14 for the GFS block of Supplementary Table S3.

### Step 18: Bulk inspection of mouse DAM genes
- Tool: UNSPECIFIED (box plots and heat map; packages not named apart from ggplot2 for visualisation in general)
- Figure: Figure 2C (APOE, TREM2, ITGAX box plots by group and region), Figure 2D (heat map)
- Path: trunk
- Input: log2 CPM from step 10 and the group comparison of steps 16 and 17 (GSE146639 bulk); mouse DAM genes from Keren-Shaul et al. (2017) (external)
- Output: expression of DAM genes across bulk samples
- Parameters:
  - genes: "the most significantly increased genes in the mouse DAM cluster, including APOE, TREM2, ITGAX" (paper §Results); Figure 2D shows the "most abundant" DAM genes: ACTR3B, APOE, AXL, B2M, BAIAP2L2, CAPG, CCL3, CCL4, CD63, CD9, CH25H, CLEC7A, CSF1, CST7, CTSB, CTSD, CTSL, CTSZ, CXCL14, FABP3, FAM20C, FLT1, FTH1, GNAS, GUSB, HPSE, IGF1, ITGAX, LGALS3BP, LILRB4, LOX, LPL, MAMDC2, PSAT1, SPP1, TYROBP (read from Figure 2D); the selection rule that gave these 36 = UNSPECIFIED
  - heat map values: row z-scores of log2 CPM; donors ordered by age, young to old, within donor group; region shown as an annotation (Figure 2D legend)
  - test: none of its own; the statement that these genes "did not differ" rests on the step 16 and 17 results (Supplementary Table S5). No gene-set-level test was run on the bulk data.
- Model / reference: Keren-Shaul et al. (2017)
- Seed: not applicable

### Step 19: bc-Smart-seq2 cell and gene QC
- Tool: UNSPECIFIED for the filters (Seurat is named from normalisation onwards)
- Figure: Supplementary Figure S4 (UMIs, genes and mitochondrial percentage per donor and per cluster, after filtering)
- Path: trunk
- Input: bc-Smart-seq2 UMI count matrix after steps 4 to 7 (GSE146639)
- Output: 9,764 cells from 14 donors
- Parameters:
  - library size: a threshold set for each donor separately, removing cells whose library size lies outside the median of log(total counts) ± 3 median absolute deviations (paper §Downstream Analysis); log base and MAD scaling constant = UNSPECIFIED
  - doublets: cells with more than 3,000 unique genes excluded (paper §Downstream Analysis; the paper gives genes per cell median 520, MAD ± 276)
  - mitochondrial: cells with more than 10 % mitochondrial transcripts excluded (paper §Downstream Analysis)
  - genes: genes not detected in at least three cells removed (paper §Downstream Analysis)
  - no minimum number of genes per cell is stated = UNSPECIFIED
  - order of the filters = UNSPECIFIED
- Model / reference: none
- Seed: not applicable
- Reported outcome: "approximately 25 % of the cells were filtered out during preprocessing"; 14 donors and 9,764 cells entered clustering; median 13,441 UMIs and median 513 genes per cell after filtering; median 714 cells per donor (paper §Downstream Analysis). Bonferroni factors in Supplementary Table S6 imply 17,819 genes in the object (inferred from adjusted p-value divided by p-value).

### Step 20: bc-Smart-seq2 normalisation
- Tool: Seurat 3.1.5 (version source: paper §Downstream Analysis)
- Figure: none (feeds steps 21 to 28)
- Path: trunk
- Input: filtered counts from step 19 (GSE146639 bc-Smart-seq2)
- Output: log-normalised expression
- Parameters:
  - raw counts normalised by total expression per cell, scaled by 10,000, log-transformed (paper §Downstream Analysis)
- Model / reference: none
- Seed: not applicable

### Step 21: bc-Smart-seq2 highly variable genes
- Tool: Seurat (3.1.5 or 3.1.4, see step 23), "mean variability method" (paper §Downstream Analysis; the name corresponds to Seurat's mean-variability-plot selection)
- Figure: none (feeds step 22)
- Path: trunk
- Input: log-normalised expression from step 20
- Output: list of highly variable genes
- Parameters:
  - method: mean variability, which "identifies variable genes while controlling for the strong relation between gene variability and gene average expression" (paper §Downstream Analysis)
  - lowly expressed genes were allowed into the list because some disease-associated genes (TREM2, TYROBP, CTSD) are relevant but lowly expressed; this added about 600 genes, which "did not change clustering results and were included in the final clustering analysis" (paper §Downstream Analysis)
  - mean and dispersion cutoffs = UNSPECIFIED
  - number of highly variable genes = UNSPECIFIED
- Model / reference: none
- Seed: not applicable

### Step 22: bc-Smart-seq2 regression of unwanted variation
- Tool: Seurat (version as step 23); function not named
- Figure: none (feeds step 23)
- Path: trunk
- Input: log-normalised expression of highly variable genes (step 21)
- Output: scaled residuals
- Parameters:
  - regressed out: number of detected genes, ribosomal content and mitochondrial content per cell (paper §Downstream Analysis)
  - also regressed out: "smaller technical variations due to sequencing superpool or i7 sample index" (paper §Downstream Analysis); whether both or one of the two entered the model = UNSPECIFIED
  - definition of ribosomal content (gene pattern) = UNSPECIFIED
  - total UMI count is not listed among the regressed variables for bc-Smart-seq2
  - donor is not regressed out and no integration or batch correction across donors is described
  - regression model type and scaling options = UNSPECIFIED
- Model / reference: none
- Seed: not applicable

### Step 23: bc-Smart-seq2 PCA and clustering
- Tool: Seurat 3.1.4 "PCA-Louvain clustering as implemented by Seurat" (version source: paper §Downstream Analysis)
- Figure: Figure 3A (cluster colours), Figure 3B, 3D, 3E
- Path: trunk
- Input: scaled residuals from step 22
- Output: seven clusters (0 to 6) over 9,764 cells
- Parameters:
  - principal components used: first 15 (paper §Downstream Analysis)
  - clustering: Louvain (paper §Downstream Analysis)
  - resolution: 0.5, "since seven clusters was the most stable cluster number when considering resolutions from 0.1 to 2.0"; resolutions above 0.5 were examined and gave no AD-associated subclusters (paper §Downstream Analysis)
  - how stability over resolutions was assessed = UNSPECIFIED
  - number of neighbours, pruning and graph type = UNSPECIFIED
  - number of principal components computed = UNSPECIFIED
- Model / reference: none
- Seed: UNSPECIFIED
- Discrepancy (within the paper): Seurat is given as version 3.1.5 for normalisation and 3.1.4 for clustering.

### Step 24: bc-Smart-seq2 UMAP and marker overlays
- Tool: UNSPECIFIED (UMAP is named only in the Figure 3 legend; the Methods do not say what computed it; Seurat is implied by step 23; implementation and version UNSPECIFIED)
- Figure: Figure 3A, Figure 3C
- Path: trunk
- Input: principal components from step 23; log-normalised expression (step 20)
- Output: two-dimensional embedding coloured by cluster and by marker expression
- Parameters:
  - UMAP dimensions used, neighbours, minimum distance = UNSPECIFIED
  - markers overlaid: RBFOX3 (neurons), MOG (oligodendrocytes), GFAP (astrocytes), CCR2 (circulating monocytes), HBA1 (erythrocytes), ITGAX (microglia), as normalised counts (Figure 3C legend)
- Model / reference: none
- Seed: UNSPECIFIED

### Step 25: bc-Smart-seq2 cluster composition by donor
- Tool: UNSPECIFIED (ggplot2 named for visualisation)
- Figure: Figure 3B
- Path: trunk
- Input: cluster labels from step 23 with donor and donor group (Supplementary Table S2)
- Output: percentage of each donor's cells in each cluster, donors grouped CTR, CTR+, MCI, AD
- Parameters:
  - "cluster contribution normalized to donor" (Figure 3B legend): per-donor percentages
  - statistical test of composition between groups: none reported; the conclusion that no cluster is enriched in AD donors is drawn from the plot
- Model / reference: none
- Seed: not applicable

### Step 26: bc-Smart-seq2 cluster-enriched genes
- Tool: Seurat `FindAllMarkers` (version as step 23)
- Figure: Figure 3D (dot plot), Supplementary Tables S6 and S7
- Path: trunk
- Input: log-normalised expression (step 20) and clusters (step 23)
- Output: cluster-enriched genes per cluster (Supplementary Table S6: p-value, avg_logFC, pct.1, pct.2, adjusted p-value, cluster)
- Parameters:
  - test: logistic regression, each cluster against all other clusters (paper §Downstream Analysis and §Results)
  - "default thresholds" and `only.pos = TRUE` (paper §Downstream Analysis). The values of the defaults are not stated in the paper. As observed in Supplementary Table S6: smallest avg_logFC 0.250, smallest pct.1 0.102, largest unadjusted p-value 0.00998; rows are not filtered on adjusted p-value (252 of 609 rows have adjusted p < 0.05).
  - threshold values = UNSPECIFIED in the paper (tool defaults in Seurat 3.1 are `logfc.threshold = 0.25`, `min.pct = 0.1`, `return.thresh = 0.01`; the observed minima and maximum in Supplementary Table S6 agree with them, so the paper's "default thresholds" is consistent with the table)
  - adjusted p-value: equals the p-value times 17,819 in every row of Supplementary Table S6, that is, Bonferroni over all genes in the object
  - latent variables in the logistic regression = UNSPECIFIED
  - dot plot (Figure 3D): scaled average expression and percentage of cells expressing, for cluster genes AXL, FGD2 (cluster 0), ZNF302, NEAT1 (1), TREM2, GLUL, CD63, HLA-DPB1 (2), SMIM11A (3), MEF2C (4), SERF1A (5), FRG1 (6); homeostatic genes TMEM119, P2RY12, ADGRG1, VSIR, TMEM163, ITGAM, CX3CR1, CSF1R; DAM genes APOE, B2M, SPP1, C1QA, C1QB, CTSB, CTSD, LPL, CTSZ, LYZ (Figure 3D, Supplementary Table S7)
- Model / reference: none
- Seed: not applicable

### Step 27: bc-Smart-seq2 GO enrichment
- Tool: clusterProfiler 3.14.3; org.Hs.eg.db 3.10.0 (version source: paper §Downstream Analysis)
- Figure: Supplementary Figure S5, Supplementary Table S8
- Path: branch(Supplementary Figure S5)
- Input: cluster-enriched genes per cluster from step 26
- Output: enriched GO terms per cluster
- Parameters:
  - background: the human genome (org.Hs.eg.db) (paper §Downstream Analysis); Supplementary Table S8 shows a background of 18,670 genes
  - p-value cutoff 0.01, q-value cutoff 0.05 (paper §Downstream Analysis)
  - ontology = UNSPECIFIED (the terms in Supplementary Table S8 read as biological-process terms)
  - function called, p-value adjustment method, gene identifier type, gene-set size limits, simplification of redundant terms = UNSPECIFIED
  - which rows of Supplementary Table S6 were passed (all listed genes or only those with adjusted p < 0.05) = UNSPECIFIED; Table S8 gene ratios have denominators 62, 63, 131, 78 and 44 for clusters 0 to 4, against 74, 80, 170, 95 and 48 genes listed in Table S6
  - display: top 10 GO terms per cluster, ordered on gene count, coloured by adjusted p-value (Supplementary Figure S5 legend)
- Model / reference: org.Hs.eg.db 3.10.0
- Seed: not applicable

### Step 28: bc-Smart-seq2 gene-set scores
- Tool: UNSPECIFIED for scoring and regression (linear regression; "lm formula" in Supplementary Table S9); ggplot2 for plots (version UNSPECIFIED)
- Figure: Figure 3E, Supplementary Table S9
- Path: trunk
- Input: counts normalised by total expression per cell, scaled by 10,000 and log-transformed (paper §Gene Set Analysis), clusters from step 23 (GSE146639 bc-Smart-seq2); three published gene sets (external, not in GSE146639)
- Output: per cluster, the difference in mean gene-set score from all other clusters, its standard error and a Bonferroni-adjusted p-value
- Parameters:
  - DAM gene set: the top 500 most significantly increased mouse genes between "microglia3" and "microglia1" of Keren-Shaul et al. (2017), restricted to genes expressed and detectable in human single microglia (paper §Gene Set Analysis); mouse-to-human orthologue mapping and the final number of genes = UNSPECIFIED
  - neurodegeneration-related gene set: the 126 human genes of Friedman et al. (2018), Data S4, myeloid activation "neurodegeneration-related" (paper §Gene Set Analysis)
  - single-nucleus gene set: 77 cluster marker genes of the "microglia1" cluster of Mathys et al. (2019) (paper §Gene Set Analysis)
  - score: average expression of the genes in a set, per cell (paper §Gene Set Analysis)
  - comparison: mean score of a cluster against the mean of all other clusters (paper §Gene Set Analysis)
  - model: linear regression with gene-set score as dependent variable; independent variables cell library size (z-transformed), number of detected genes per cell (z-transformed), donor, and cluster as a categorical variable (paper §Gene Set Analysis). Supplementary Table S9 gives the formula `Gene.set.score ~ Genesetscore_cluster_k + cell_detected_genes + cell_UMI_count + Donor`, that is, one model per cluster k with an indicator for membership of cluster k.
  - correction: Bonferroni (paper §Gene Set Analysis); the number of tests corrected over = UNSPECIFIED
  - significance mark in the figure: p < 0.001 (Figure 3E legend)
  - display: box plots of the score per cell by cluster; the horizontal line is the mean, the hinges the 25th and 75th percentiles (Figure 3E legend)
- Model / reference: Keren-Shaul et al. (2017); Friedman et al. (2018) Data S4; Mathys et al. (2019)
- Seed: not applicable

### Step 29: 10x barcode filtering
- Tool: DropletUtils (R; version UNSPECIFIED) (paper §Preprocessing, citing Griffiths et al., 2018)
- Figure: none (feeds step 30)
- Path: trunk
- Input: unfiltered Cell Ranger matrices for donors 2018-135 and 2019-010 (GSE146639 10x)
- Output: barcodes retained as cells
- Parameters:
  - threshold: more than 100 UMIs per barcode (paper §Preprocessing)
  - whether this was a plain UMI cutoff or the `lower` bound of an empty-droplet test, and any FDR used = UNSPECIFIED
- Model / reference: none
- Seed: UNSPECIFIED

### Step 30: 10x per-donor cell and gene QC
- Tool: UNSPECIFIED (Seurat implied)
- Figure: none (feeds step 31)
- Path: trunk
- Input: barcodes from step 29, each donor separately (GSE146639 10x)
- Output: 2,881 cells for AD donor 2018-135 and 3,079 cells for MCI donor 2019-010
- Parameters:
  - mitochondrial content: cells above 10 % removed in donor 2018-135; cells above 5 % removed in donor 2019-010, because that donor "had very high cell quality" (paper §Downstream Analysis)
  - duplicate cells: an upper UMI threshold "based on the multiplet rate as mentioned in the 10x Genomics user guide" (paper §Downstream Analysis); the threshold values and the assumed multiplet rate = UNSPECIFIED
  - genes not detected in at least three cells removed (paper §Downstream Analysis)
  - minimum genes per cell = UNSPECIFIED
- Model / reference: 10x Genomics user guide multiplet-rate table (version UNSPECIFIED)
- Seed: not applicable
- Reported outcome: Bonferroni factors in Supplementary Tables S10 and S11 imply 12,259 genes (donor 2018-135) and 13,970 genes (donor 2019-010) in the objects (inferred from adjusted p-value divided by p-value).

### Step 31: 10x per-donor normalisation, regression, PCA, clustering and UMAP
- Tool: Seurat (version UNSPECIFIED for the 10x analysis; steps 20 and 23 give 3.1.5 and 3.1.4 for bc-Smart-seq2, not shown to apply here)
- Figure: Figure 4A (donor 2018-135), Figure 4E (donor 2019-010)
- Path: trunk
- Input: QC'd counts from step 30, each donor on its own (GSE146639 10x)
- Output: three clusters (0 to 2) per donor; UMAP embedding per donor
- Parameters:
  - each donor analysed individually, "to prevent donor-associated variables (sex, age, postmortem delay, tissue quality, etc.) affecting microglia clustering" (paper §Results); the two donors are never combined
  - normalisation for clustering = UNSPECIFIED (step 20 uses total-count normalisation to 10,000 with log transform for bc-Smart-seq2, and §Gene Set Analysis states the same for scoring; not stated for 10x clustering)
  - highly variable gene selection = UNSPECIFIED (step 21 describes bc-Smart-seq2 only)
  - regressed out: total UMI count, ribosomal content and mitochondrial content per cell (paper §Downstream Analysis)
  - principal components used: first 20 (paper §Downstream Analysis)
  - clustering: Louvain, resolution 0.6 for each donor, "to gain sufficient detail to detect small subpopulations within one donor" (paper §Downstream Analysis)
  - neighbours, UMAP settings = UNSPECIFIED
- Model / reference: none
- Seed: UNSPECIFIED

### Step 32: 10x per-donor cluster-enriched genes
- Tool: Seurat `FindAllMarkers` (version UNSPECIFIED)
- Figure: Supplementary Tables S10 (donor 2018-135) and S11 (donor 2019-010)
- Path: branch(Supplementary Tables S10 and S11)
- Input: clusters from step 31 and normalised expression, per donor
- Output: cluster-enriched genes per cluster and donor
- Parameters:
  - test: logistic regression; "default thresholds"; `only.pos = TRUE` (paper §Downstream Analysis). As observed in Tables S10 and S11: smallest avg_logFC 0.250 and 0.250, smallest pct.1 0.101 and 0.101, largest unadjusted p-value 0.0097 and 0.0069.
  - threshold values = UNSPECIFIED in the paper (tool defaults as listed in step 26; the observed values in Tables S10 and S11 agree with them); 49 of 117 rows (S10) and 68 of 125 rows (S11) have adjusted p < 0.05
  - latent variables = UNSPECIFIED
- Model / reference: none
- Seed: not applicable

### Step 33: 10x per-donor gene-set scores
- Tool: UNSPECIFIED (linear regression, as step 28)
- Figure: Figure 4B–D (donor 2018-135), Figure 4F–H (donor 2019-010), Supplementary Table S9
- Path: trunk
- Input: normalised counts (total-count normalisation, scaled by 10,000, log-transformed; paper §Gene Set Analysis) and clusters from step 31, per donor (GSE146639 10x); the three gene sets of step 28 (external)
- Output: per cluster and donor, the difference in mean gene-set score from the other clusters, standard error and Bonferroni-adjusted p-value
- Parameters:
  - gene sets, score and one-against-rest comparison as step 28 (paper §Gene Set Analysis, §Results)
  - model: Supplementary Table S9 gives `Gene.set.score ~ Genesetscore_cluster_k + cell_UMI_count` under the MCI donor block; no formula is printed under the AD donor block (taken to be the same; not stated)
  - correction: Bonferroni; significance mark at p < 0.001 (Figure 4 legend); the number of tests corrected over = UNSPECIFIED
  - display: box plots as step 28, line at the mean, hinges at the 25th and 75th percentiles (Figure 4 legend)
- Model / reference: as step 28
- Seed: not applicable
- Discrepancy: the Methods list library size (z-transformed), number of detected genes (z-transformed), donor and cluster as independent variables for the gene-set regression without distinguishing platforms. Supplementary Table S9 shows the 10x models contain only the cluster indicator and the UMI count (donor cannot enter a single-donor model; the number of detected genes is absent). The 10x panels of Figure 4 are reported from Table S9, so they follow the table's formula.

## C. Results and conclusions

Donor group (CTR, CTR+, AD, MCI) is assigned from the brain bank's clinical report together with the authors' immunohistochemistry for amyloid-beta and hyperphosphorylated tau (Supplementary Figure S1). Every comparison between groups below therefore rests on that wet-lab classification as well as on the sequencing analysis.

| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | Bulk-sorted cells are a pure microglia population: microglia marker genes are expressed and genes of other CNS cell types are not | Qualitative (Figure 1B): high log2(CPM + 1) in the two microglia marker blocks, near zero for astrocyte, neuron, granulocyte, endothelial, pericyte, oligodendrocyte, OPC and NPC markers, in all 25 samples | 11 |
| R2 | Bulk sequencing depth and RNA quality are comparable between groups | Median 32 million total reads, 25 million uniquely mapped, 20 million exonic per sample; median RIN about 8 to 9; after gene filtering average library size 3.8 million counts (SD 2.2 million); 15,365 to 15,375 genes tested (Supplementary Tables S3 to S5). The depth is stated to meet the ENCODE Consortium guideline for polyA+ RNA-seq (no number given) | 3, 9 |
| R3 | PCA of bulk samples shows no clear segregation by donor group; PC2 separates samples by sex and age but not by region; PC1 is attributed to differences between individual donors | PC1 48 % of variance, PC2 14 % (Figure 2A) | 12 |
| R4 | Male against female: apart from sex-chromosome genes, few autosomal genes differ, and none in both regions | GFS (F 5, M 7): 2 autosomal genes (PIM1, ANKRD22, both lower in males, per Supplementary Table S3); LPS (F 6, M 7): 7 autosomal genes (FCER1A higher in males; MAP3K6, AC022558.3, SEMA6B, PDK4, AP006621.5, NLRC5 lower in males); no overlap. Sex-chromosome genes: 11 in GFS, 12 in LPS (XIST, KDM5D, DDX3Y, RPS4Y1, UTY and others). See step 14 discrepancy for the GFS count. | 14, 17 |
| R5 | LPS against GFS within donor (8 donors): five genes differ | Higher in LPS: CST7 (logFC 1.23), JAML (1.73), TREM1 (1.43), all FDR < 0.001, and HBEGF (1.06, FDR 0.011); lower in LPS: lncRNA AC011451.1 (logFC -1.64, FDR 0.04) | 15, 17 |
| R6 | AD against CTR: essentially no differential expression | GFS (CTR 2, AD 6): one gene increased (HTR2B in Supplementary Table S5, logFC 1.71, FDR 0.038), discounted by the authors because of the reference group of two; LPS (CTR 3, AD 4): no gene | 16, 17 |
| R7 | AD against CTR+: a small number of genes differ, none in both regions | GFS (CTR+ 4, AD 6): 4 increased (ANXA6, GLIS3, COL1A2, HSP90B2P) and 13 decreased in AD (IFI44L, SIGLEC1, RSAD2, IFIT3, IFI6, LY6E, IFIT1, IFIT2, EGR3, MX2, KIF17, AL137127.1, AL365357.1); SIGLEC1 FDR 0.002. LPS (CTR+ 6, AD 4): 20 increased in AD, including CXCR1 and CXCR2 (CXCR2 FDR 0.02), and 5 decreased (CXCL10 FDR 0.02, UNC5B, EPHB3, S100A9, AC118344.2) | 16, 17 |
| R8 | Mouse DAM genes, including APOE, TREM2 and ITGAX, do not differ between control and AD bulk microglia in either region | No DAM gene among the differentially expressed genes of Supplementary Table S5; Figure 2C, 2D. In Table S5, APOE, TREM2 and ITGAX have FDR between 0.65 and 1 in all four comparisons (largest logFC: ITGAX 1.11 in GFS AD against CTR, FDR 1) | 18 |
| R9 | bc-Smart-seq2 cells after QC | 15,792 cells sorted; about 25 % filtered out in preprocessing; 9,764 cells from 14 donors; median 13,441 UMIs and 513 genes per cell; median 714 cells per donor | 19 |
| R10 | Seven microglial clusters | Cluster sizes 0 to 6: 4,196; 3,811; 1,356; 157; 127; 88; 29 (Supplementary Table S9). Clusters 3 to 6 each hold 0.3 % to 1.6 % of cells | 23 |
| R11 | All analysed single cells are microglia; clusters are not donor-specific | ITGAX expressed throughout; RBFOX3, MOG, GFAP, CCR2 and HBA1 absent (Figure 3C). Each donor contributes to most clusters, including clusters 0 to 2 (Figure 3B). Sequencing depth and genes detected vary between donors but are comparable across clusters; mitochondrial percentage comparable except in cluster 6 (Supplementary Figure S4) | 24, 25 |
| R12 | Cluster-enriched genes | Cluster 0: AXL, CLEC7A, CYBB and cytoskeleton genes FGD2, ACTB, SRGAP2. Cluster 1: ZNF302, NEAT1, ANKRD11. Cluster 2: TREM2, GLUL, S100A genes, CD63, HLA genes, CD14, TSPO and ribosomal RPL genes. Cluster 3: SMIM11A, SMIM11B. Cluster 4: MEF2C, GPR89A, GPR89B. Cluster 5: SERF1A, SERF1B. Cluster 6: FRG1, FRG1CP. Rows in Supplementary Table S6 per cluster 0 to 6: 74, 80, 170, 95, 48, 82, 60. Enriched genes of the small clusters are detected in more than 75 % of their cells, against about 30 % in clusters 0 to 2, and at higher levels | 26 |
| R13 | Homeostatic and DAM genes across clusters | Cells of all clusters show higher expression of the DAM genes than of the homeostatic microglia markers shown in Figure 3D (Supplementary Table S7) | 26 |
| R14 | GO terms of cluster-enriched genes | Cluster 0: negative regulation of locomotion, positive regulation of endocytosis, filopodium assembly (3 terms). Cluster 1: RNA splicing (11 terms). Cluster 2: protein targeting, translational initiation, immune response (159 terms). Supplementary Table S8 also lists 33 terms for cluster 3 and 12 for cluster 4 (neutrophil degranulation, antigen processing and presentation); no terms for clusters 5 and 6 | 27 |
| R15 | Gene-set scores by cluster, bc-Smart-seq2 (difference from all other clusters, standard error, Bonferroni-adjusted p) | DAM set: cluster 0 -0.0074 (0.0016), p 1.2e-4; cluster 1 -0.0149 (0.0016), p 3.1e-18; cluster 2 +0.0421 (0.0022), p 1.2e-75; clusters 3 to 6 p = 1. Neurodegeneration-related set: cluster 1 -0.0097 (0.0015), p 8.4e-9; cluster 0 +0.0053, p 0.013; cluster 2 +0.0065, p 0.0496; others p = 1. Single-nucleus set: cluster 1 -0.032 (0.0043), p 2.3e-12; cluster 2 +0.0781 (0.0060), p 1.1e-37; cluster 0 p 0.75; others p = 1. Marked significant at p < 0.001: DAM clusters 0, 1, 2; neurodegeneration cluster 1; single-nucleus clusters 1, 2 | 28 |
| R16 | Cluster 2 is not enriched in cells from AD donors; no cluster is AD-specific | Qualitative, from per-donor percentages (Figure 3B); no test | 25 |
| R17 | 10x cells and clusters per donor | AD donor 2018-135: 2,881 cells, three clusters of 1,408, 886 and 587 cells. MCI donor 2019-010: 3,079 cells, three clusters of 1,187, 1,172 and 720 cells | 29, 30, 31 |
| R18 | 10x cluster-enriched genes (not discussed in the text; from Supplementary Tables S10 and S11) | Donor 2018-135: cluster 0 C1orf56, ZNF292, INPP5D, TCF4, SORL1, CSF1R; cluster 1 HSPA5, PDIA3, PDIA6, CD14, SPP1, VSIG4; cluster 2 DUSP1, PPP1R15A, HSPA1B, DNAJB1, HSPA6, FOS, JUN. Donor 2019-010: cluster 0 SORL1, HSPA1B, NEAT1; cluster 1 SPP1, TMED10, CPVL, MS4A4A, APOE, C1QC, CD74; cluster 2 C1orf56, CDC42SE1, HNRNPH1, MDM4, FGD2, CYBB. Rows per cluster: 40, 45, 32 and 40, 38, 47 | 32 |
| R19 | 10x gene-set scores by cluster | Donor 2018-135: single-nucleus set raised in cluster 1, +0.0480 (0.0105), adjusted p 1.1e-4, the only comparison marked significant; DAM set cluster 2 -0.0182, p 0.014; all others p > 0.05. Donor 2019-010: nothing at p < 0.001; neurodegeneration set cluster 0 -0.0094, p 0.018; single-nucleus set cluster 0 -0.0355, p 0.013 | 33 |
| C1 | Sorting on CD11B and CD45 from mechanically dissociated fresh post-mortem cortex yields pure microglia | R1, R11 | 11, 24 |
| C2 | Bulk microglia transcriptomes of AD and CTR donors do not differ significantly; some genes differ between AD and CTR+, and those differences are confined to one region each | R3, R6, R7 | 12, 16, 17 |
| C3 | Apart from sex-chromosome genes, microglia of men and women have similar expression profiles | R4 | 14, 17 |
| C4 | Microglia from frontal (GFS) and parietal (LPS) cortex are very similar | R5; PCA shows no separation by region (R3) | 12, 15, 17 |
| C5 | Disease-associated genes identified in AD mouse models are not enriched in bulk human AD microglia | R8 | 18 |
| C6 | Human cortical microglia show subtle heterogeneity (seven subsets) but there is no AD-associated or AD-specific subpopulation; cluster composition does not differ between AD and control donors | R10, R11, R16 | 23, 25 |
| C7 | Cluster 2 may have an immune-activated phenotype (cluster-enriched genes, GO terms, raised DAM and single-nucleus gene-set scores), but it is not unique to AD; the gene-set differences, although statistically significant, are too small to be biologically relevant | R12, R14, R15, R16 | 26, 27, 28 |
| C8 | The small clusters 3 to 6 are each driven by a few strongly and frequently expressed genes, have no clear biological annotation, were not seen with 10x and may be an artefact of the plate-based protocol. (The Discussion calls these small clusters "4–8"; the Results, figures and tables number them 3 to 6. The Results say GO gave no annotation for the small clusters, while Supplementary Table S8 lists terms for clusters 3 and 4 and the Figure S5 legend excludes only clusters 5 and 6.) | R10, R12, R14, R17 | 23, 26, 27, 31 |
| C9 | With about 3,000 cells from a single AD donor and a single MCI donor, three clusters are found per donor and none can be consistently related to known AD-associated microglial signatures: there is no DAM-like cluster | R17, R19 | 31, 33 |
| C10 | Overall: gene expression profiles and subcluster composition of microglia do not differ between AD donors and non-demented elderly in bulk or single-cell sequencing. The authors give small sample sizes (especially CTR), variation between individuals, and possible loss of plaque-associated microglia during isolation and sorting as possible explanations | C2, C5, C6, C9 | all |
| C11 | Clusters 0 to 2 of the bc-Smart-seq2 data, which hold the vast majority of cells, are "most similar" to the three clusters found per donor with 10x (Discussion). No analysis behind this comparison is described (no marker overlap, correlation or label transfer between platforms is reported) | R10, R12, R17, R18 | 23, 26, 31, 32 |

## D. Provenance

- PDF pages for methods: `fnmol-13-00134.pdf` pages 2 to 5 (Materials and Methods; the computational sections "Preprocessing of RNA-Sequencing Data", "Downstream Analysis" and "Gene Set Analysis" are on pages 4 and 5). Results pages 5 to 10; figure legends on pages 6, 7, 9 and 11 (Figures 2, 3 and 4 were read from the PDF pages as images for axis labels and gene names); supplementary legends on pages 12 and 13.
- Traceability: the paper has no Supplementary Note or Supplementary Methods and no "(Methods)" pointers; all parameters come from the main-text Methods, which is organised by data type, so each parameter was attached to the data type its sentence names. Decisions:
  - Steps 14 (sex) and 15 (region) are classed as branches although they are stated aims of the paper: their output ends in Supplementary Table S3 and Supplementary Figure S3 and Table S4, feeds no later step and no main-figure panel. Their models (Sex + Age; Region + Donor) are branch parameters and are not attributed to the trunk group comparison (step 16), whose model is stated separately.
  - Step 27 (GO) is classed as a branch (Supplementary Figure S5). Its cutoffs (p 0.01, q 0.05) are stated for bc-Smart-seq2 only; no GO analysis is described for 10x.
  - Step 32 (10x markers) is classed as a branch (Supplementary Tables S10 and S11); it feeds no figure.
  - Step 31, normalisation and highly variable genes for 10x clustering: UNSPECIFIED (step 20 and step 21 state them for bc-Smart-seq2; §Gene Set Analysis states the normalisation for scoring; not shown to apply to 10x clustering).
  - Step 31, Seurat version for 10x: UNSPECIFIED (steps 20 and 23 give versions in the bc-Smart-seq2 paragraph only).
  - Step 33, regression covariates: taken from the formula printed in Supplementary Table S9 under the 10x block, not from the general Methods sentence, because the table is what Figure 4 cites.
  - No parameter was moved off the trunk onto a branch.
  - Reviewer check of supplement-sourced trunk parameters: step 26 (observed thresholds, Tables S6 and S7) is pointed at by the Results sentences for Figure 3D; step 28 (regression formula, Table S9) by the Results sentences for Figure 3E; step 33 (10x formula, Table S9) by the Results sentence for Figures 4B–D and F–H; step 16 (group sizes and gene lists, Table S5) by the Results sentences for Figure 2B. All four pointers are in the text, so none was moved.
- Least certain trunk parameters:
  - Step 16: whether the group comparison was one three-level model per region with contrasts or separate two-group fits; the text supports either and Supplementary Table S5 does not settle it.
  - Step 19: the base of "approximately 25 % of cells filtered out". 15,792 cells were sorted, nine pools of 84 were excluded, the deposit holds about 11,800 cells and 9,764 were analysed; none of the ratios between these is 25 %. For reference: 15,792 cells is 188 pools of 84; removing nine pools leaves 15,036; a 25 % loss ending at 9,764 implies a starting number near 13,000.
  - Step 22: "sequencing superpool or i7 sample index" does not say which of the two was regressed, or whether both were.
  - Step 21: the highly variable gene cutoffs and count, on which the clustering depends.
  - Step 28: the gene sets as used (after orthologue mapping and restriction to detectable genes) are not listed anywhere.
- Supplementary files read: `Table 1.xlsx` (Supplementary Tables S1 to S11; all sheets opened with openpyxl). Table S1 and S2 for donor metadata; S3 to S5 for bulk gene counts per comparison, logFC definition and FDR; S6, S10, S11 for marker thresholds as observed and gene counts; S7 for the dot-plot genes; S8 for GO terms and background size; S9 for cluster sizes, gene-set statistics and the regression formulae.
- Code files read: none; the paper links no code (`code/SOURCES.md`).
- Reviewer verification (2026-11-11): every tool, version and threshold in steps 1 to 33 was re-read against paper §Preprocessing of RNA-Sequencing Data, §Downstream Analysis and §Gene Set Analysis and agreed. Recomputed from `Table 1.xlsx`: group sizes (S1, S2), the male-female counts and the GFS logFC discrepancy of step 14 (S3), the five region genes (S4), the up and down counts and gene names for all four group comparisons (S5), marker rows per cluster, observed thresholds and Bonferroni factors (S6, S10, S11), the 30 dot-plot genes (S7), GO term counts and background (S8), and every cluster size, effect, standard error, p-value and formula quoted from S9. All agreed with this file.
- Could not open or resolve:
  - Supplementary Figures S1 to S5 (images) were not supplied; only their legends are in the PDF.
  - The per-file description of the GSE146639 deposit (file names, formats, whether the bulk table is raw counts, how cells map to donors); only the summary row and caveat in `data_readme.md` were available.
  - The three external gene sets (Keren-Shaul et al., 2017; Friedman et al., 2018 Data S4; Mathys et al., 2019) and the cell-type marker lists behind Figure 1B (Lake et al., 2016; Galatro et al., 2017a; Zhong et al., 2018) are not in the paper's supplement and were not fetched.
  - The BIOO Scientific deduplication script (no URL in the paper).
