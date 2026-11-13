# Ground truth: Apolipoprotein E in Down syndrome–Alzheimer's disease frontal cortex (single-nucleus transcriptome)

Source: Farrell C, Buhidma Y, Mumford P, et al. (2025) Apolipoprotein E abundance is elevated in the brains of individuals with Down syndrome–Alzheimer's disease. Acta Neuropathologica 149:49. DOI 10.1007/s00401-025-02889-0. Code: none linked by the paper (no repository, no archive; see `code/SOURCES.md`). Everything below comes from the paper text, the supplementary PDF (`supplement.md`) and the supplementary workbook `401_2025_2889_MOESM3_ESM.xlsx` (the paper's "Supplementary Information 2").

Abbreviations: DSAD, Down syndrome–Alzheimer's disease; EOAD, early-onset AD; HA, healthy ageing; Hsa21, human chromosome 21; DEG, differentially expressed gene. "SI2" is the supplementary workbook.

## A. Workflow (decision level)

0. Input — the authors' analysis starts from the per-sample gene count tables produced by Cell Ranger for 16 single-nucleus libraries (one per donor; GSE284141). The GEO deposit handed to the agent is later than that: one Seurat object (plus an mtx export) of 89,649 nuclei × 33,738 genes with raw counts, an SCT-normalised layer, donor metadata and the authors' 38 unnamed cluster assignments — state: cell-called, QC-filtered, doublet-filtered, normalised and clustered, produced by the authors {trunk}
1. Alignment to the transcriptome, barcode assignment and UMI counting — Cell Ranger (10x Genomics) — version, reference and intron handling not stated `[upstream]` {trunk}
2. Removal of low-quality nuclei — Seurat — filtered on number of detected genes and number of UMIs; thresholds not stated `[upstream]` {trunk}
3. Doublet removal — scDblFinder — described as excluding "cells with an unusually high number of UMIs"; settings not stated `[upstream]` {trunk}
4. Normalisation and removal of unwanted variation — SCTransform (Seurat) — depth-normalised and scaled; mitochondrial percentage, post-mortem delay, age at death and batch number removed as confounders {trunk}
5. Dimensionality reduction — PCA on the scaled data — "top" components kept; number not stated {trunk}
6. Clustering — graph-based Louvain algorithm in Seurat on the principal components — 38 clusters; all 16 donors analysed together, with no cross-donor integration step described {trunk}
7. Two-dimensional embedding for display — UMAP — settings not stated {trunk}
8. Cluster annotation — manual, by expression of known marker genes from the literature and the Human Protein Atlas single-cell-type map — clusters kept at sub-type resolution (e.g. Astro_1–4, Excit_1–8, Olig_1–13) rather than merged to broad classes {trunk}
9. Table of nuclei per cluster per donor — counts only — used to show uneven sampling and to decide which clusters can be tested {trunk}
10. Differential expression within each cluster between case types — Seurat `FindMarkers`, Wilcoxon rank-sum, nuclei as observations — three pairwise comparisons (DSAD v EOAD, DSAD v HA, EOAD v HA); clusters with fewer than four nuclei omitted; significant at adjusted p ("FDR") < 0.05, no fold-change cut-off {trunk}
11. Number of significant DEGs per cluster and comparison, split by direction — count of step-10 output {trunk}
12. Targeted read-out of an Hsa21 gene panel across clusters — dot plots of step-10 results for 35 genes (proteomic Hsa21 hits plus commonly studied Hsa21 genes) {trunk}
13. Targeted read-out of the non-Hsa21 proteomic hits across clusters — dot plots of step-10 results for APOE, ATOX1, EIF4E, LRP1, STX1B, UQCRB — identifies the clusters with altered APOE {trunk}
14. Canonical pathway analysis of DEGs in the clusters with raised APOE (astrocyte cluster 2, endothelial, pericyte) — Ingenuity Pathway Analysis (Qiagen) — three comparisons side by side, top 30 pathways, activation z-score {branch: Supplementary Figs. 4–6}
15. Correlation of RNA integrity number with nuclei recovered per donor — Pearson correlation over the 14 donors with a RIN {branch: text and Supplementary Table 2}
16. Re-analysis of a published DSAD single-nucleus dataset (Miyoshi et al. 2024; not GSE284141) — Scanpy log-normalisation; Mann–Whitney U test of target genes, DSAD v control {branch: text only, no figure}
17. Companion label-free proteomic differential-abundance analysis (PRIDE PXD058779; not GSE284141, not sequencing) — Progenesis QI, ANOVA with Bonferroni pairwise tests, ±1.25-fold; then Pearson correlation of APOE with the raised Hsa21 proteins, in all cases and in euploid cases only — supplies the gene panels read out in steps 12 and 13 {branch: Fig. 1, Tables 4–7, Supplementary Fig. 1}

Tags: `[upstream]` for a step done before the code's input existed, by whoever produced that input; `[code-only]` for a step in the code but not the paper; `[paper-only]` for the reverse; `[supplement-only]` for a step described only in the supplement; `[branch-only]` for a branch split out from a trunk step because its parameters differ. Every line ends with `{trunk}` or `{branch: <terminal figure>}`.

Use of `[upstream]` here: no code is linked, so there is no "first script". The tag is applied relative to the GEO deposit the agent is handed: steps 1–3 were done by the authors before the deposited object existed and cannot be redone from it. Steps 4–8 were also done before the deposit was written (their outputs are stored in the object) but can be redone from its raw counts, so they are not tagged. `[paper-only]` and `[code-only]` are not used on any step: with no code, every step is known from the paper alone, and tagging one of them would mean nothing.

## B. Full parameter record

### Step 0: Input
- Loaded by: no code available. Paper §Single-nuclei RNA-sequencing: "The resulting gene count table was analysed using the Seurat package (version 5)".
- Object: as analysed by the authors, Cell Ranger gene count tables, presumably one per donor (16 libraries; one per donor is implied, not stated). As deposited in GSE284141 (from `data_readme.md`, by inspection of the downloaded files): a Seurat v4-format object, `.rds.gz` and double-gzipped, plus an mtx export; 89,649 nuclei × 33,738 genes; raw counts present; SCT-normalised layer present; per-nucleus metadata for donor, diagnosis, sex, age, post-mortem delay and batch; 38 cluster assignments without cell-type names.
- Already done to it (deposit): alignment and counting (authors, paper §Methods; step 1); QC filtering on genes and UMIs (authors; step 2); doublet removal (authors; step 3); SCT normalisation (authors; step 4; SCT layer in the object); clustering (authors; step 6; cluster column with 38 levels, matching the paper's 38 clusters).
- Not yet done to it (deposit): cell-type names for the clusters (step 8; names are only in SI2 sheet "Cell cluster ID + nuclei number"); differential expression (step 10).
- Evidence: the deposit holds 89,649 nuclei, the number the paper reports "after quality control preprocessing" (paper §Results, p. 10), and SI2's per-donor totals sum to 89,649. So the deposit is the post-QC, post-doublet set. Whether the mtx export holds the same nuclei, and the exact metadata column names, could not be checked from here (the per-series inspection notes were not supplied, only the summary row). The deposit's reference genome and annotation are UNSPECIFIED.
- Accession: GSE284141. Raw reads: not described as part of the deposit.
- Note: the paper says Seurat version 5; the deposited object is in Seurat v4 format according to `data_readme.md`.

### Step 1: Alignment, barcode assignment and UMI counting `[upstream]`
- Tool: Cell Ranger (10x Genomics), version UNSPECIFIED (paper §Single-nuclei RNA-sequencing names the software only)
- Figure: none (feeds step 2)
- Path: trunk
- Input: raw reads from 16 libraries (10x Single Cell 3' v3, NovaSeq 6000, ≥100,000 reads per nucleus on average); the reads belong to the GSE284141 study but are not described as part of the deposit handed to the agent
- Output: gene count table per sample
- Parameters:
  - reference transcriptome / genome build = UNSPECIFIED
  - annotation release = UNSPECIFIED
  - intronic reads counted (pre-mRNA mode) = UNSPECIFIED
  - cell-calling settings, expected cells = UNSPECIFIED
  - ambient RNA removal = none described
- Model / reference: UNSPECIFIED. The deposited matrix has 33,738 genes (`data_readme.md`); the reference is not stated.
- Seed: not applicable
- Note: the citation given for this step (paper ref. 73) is a 10x Chromium V(D)J reagent-kit user guide, not a Cell Ranger release or reference, so it does not fix a version.

### Step 2: Removal of low-quality nuclei `[upstream]`
- Tool: Seurat "version 5" (version source: paper §Single-nuclei RNA-sequencing); R 4.2.1 (paper §Single-nuclei RNA-sequencing)
- Figure: none (feeds step 3)
- Path: trunk
- Input: Cell Ranger count tables (GSE284141 study; not in the deposit)
- Output: filtered nuclei
- Parameters:
  - criteria = number of detected genes and number of UMIs (paper §Methods)
  - minimum genes per nucleus = UNSPECIFIED
  - maximum genes per nucleus = UNSPECIFIED
  - minimum / maximum UMIs per nucleus = UNSPECIFIED
  - mitochondrial-fraction filter = none described (mitochondrial percentage is used only as a covariate in step 4)
  - gene-level filter = UNSPECIFIED
  - sample-level exclusion = none; four donors with fewer than 5,000 nuclei were deliberately kept "to maintain a balanced sample size" (paper §Results)
- Seed: not applicable

### Step 3: Doublet removal `[upstream]`
- Tool: scDblFinder, version UNSPECIFIED (paper §Single-nuclei RNA-sequencing, ref. 18)
- Figure: none (feeds step 4)
- Path: trunk
- Input: QC-filtered nuclei (GSE284141 study)
- Output: 89,649 nuclei across 16 donors (paper §Results; SI2)
- Parameters:
  - run per sample or on the merged object = UNSPECIFIED
  - expected doublet rate, score threshold, cluster-aware mode = UNSPECIFIED
  - number of nuclei removed at steps 2 and 3 = UNSPECIFIED
- Seed: UNSPECIFIED
- Note: the paper's sentence reads "Cells with an unusually high number of UMIs, suggesting potential doublet events, were also excluded using scDblFinder". Whether an upper UMI cut-off was applied in addition to scDblFinder is not clear from it.

### Step 4: Normalisation and removal of unwanted variation
- Tool: SCTransform in Seurat "version 5" (version source: paper §Single-nuclei RNA-sequencing, ref. 22)
- Figure: none (feeds steps 5 and 10)
- Path: trunk
- Input: raw counts of the 89,649 retained nuclei (GSE284141; available in the deposit)
- Output: normalised, scaled expression (the SCT layer in the deposited object)
- Parameters:
  - purpose = adjust for sequencing depth between nuclei and scale for cell-to-cell variation in total UMI count (paper §Methods)
  - variables removed = mitochondrial mapping percentage, post-mortem delay, age at death, batch number (paper §Methods: "Data were also normalised to remove confounding sources of variation such as …")
  - mechanism for removing those variables = UNSPECIFIED (not stated to be the function's regression argument, though that is the obvious reading)
  - "such as" leaves open whether other variables (e.g. sex) were also removed = UNSPECIFIED
  - run on the merged object or per sample = UNSPECIFIED
  - number of variable features = UNSPECIFIED
  - regularisation flavour / version = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 5: Principal component analysis
- Tool: Seurat "version 5" (paper §Methods)
- Figure: none (feeds steps 6 and 7)
- Path: trunk
- Input: scaled data from step 4 (GSE284141)
- Output: principal components
- Parameters:
  - number of components computed = UNSPECIFIED
  - number retained = UNSPECIFIED ("The top principal components explaining the most significant variance in the data were retained")
  - how the number was chosen = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 6: Clustering
- Tool: Seurat "version 5", graph-based Louvain algorithm (paper §Methods)
- Figure: Fig. 2a (annotated UMAP), Fig. 2b (by case type)
- Path: trunk
- Input: principal components from step 5 (GSE284141)
- Output: 38 clusters, numbered 0–37 (paper §Results; SI2 sheet "Cell cluster ID + nuclei number"; Fig. 2k y-axis)
- Parameters:
  - neighbours (k) = UNSPECIFIED
  - resolution = UNSPECIFIED
  - cross-donor integration or batch correction of the embedding = none described; batch enters only as a variable removed in step 4. SI2 shows several oligodendrocyte clusters made almost entirely of one donor (section C, R5), which is what an un-integrated analysis would give
  - sub-clustering of major classes = none described; the 38 clusters come from one pass
- Seed: UNSPECIFIED

### Step 7: UMAP
- Tool: Seurat "version 5" (paper §Methods)
- Figure: Fig. 2a–j
- Path: trunk
- Input: principal components (GSE284141)
- Output: two-dimensional embedding
- Parameters:
  - dimensions used, neighbours, minimum distance = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 8: Cluster annotation
- Tool: manual annotation from marker-gene expression per cluster; Seurat dot plots and feature plots (paper §Methods)
- Figure: Fig. 2a, 2c–k
- Path: trunk
- Input: clusters from step 6 (GSE284141)
- Output: 38 named clusters (SI2): Excit_1–8; VIP_Inhib, SST_Inhib, PVALB_Inhib, LAMP5_Inhib; Olig_1–13; Micro_1–2; Astro_1–4; OPC_1–2; Endothelial; Pericytes; Smooth.musc; Fibroblasts; T.cells
- Parameters:
  - marker source = "the literature and publicly available databases", citing the Human Protein Atlas single-cell-type map (paper ref. 35, Karlsson et al. 2021)
  - feature-plot markers (Fig. 2c–j legend) = RBFOX3 (neurons), SATB2 (excitatory), GAD2 (inhibitory), PDGFRB (pericytes), MOBP (oligodendrocytes), ALDH1L1 (astrocytes), TYROBP (microglia), CD34 (endothelial)
  - dot-plot markers (Fig. 2k x-axis, read from the figure) = GPR17, PDGFRA, VCAN, MOBP, MBP, MOG, AQP4, ALDH1L1, GFAP, CX3CR1, P2RY12, ITGAM, RBFOX3, CUX2, NRGN, SLC17A7, GAD1, GAD2, PVALB, VIP, SST, LAMP5, RELN, PDGFRB, MYH11, CD34, DCN
  - further markers named in the text = AIF1 (microglia)
  - T-cell marker = UNSPECIFIED
  - automated label transfer or reference mapping = none described
  - resolution kept for testing = each of the 38 clusters separately; no merging to broad classes
  - cluster numbers to names (SI2) = 0 Excit_1; 1 Olig_1; 2 Micro_1; 3 Excit_2; 4 Astro_1; 5 OPC_1; 6 Olig_2; 7 Endothelial; 8 Olig_3; 9 Excit_3; 10 Micro_2; 11 Astro_2; 12 VIP_Inhib; 13 Excit_4; 14 Olig_4; 15 SST_Inhib; 16 Excit_5; 17 Olig_5; 18 OPC_2; 19 PVALB_Inhib; 20 Olig_6; 21 Olig_7; 22 Astro_3; 23 Olig_8; 24 Pericytes; 25 Olig_9; 26 Excit_6; 27 LAMP5_Inhib; 28 Astro_4; 29 Olig_10; 30 Smooth.musc; 31 Olig_11; 32 Fibroblasts; 33 Excit_7; 34 T.cells; 35 Olig_12; 36 Excit_8; 37 Olig_13
  - naming in the DEG sheets differs: `inhib_1`–`inhib_4`, `endo`, `peri`, `fibro`, `T_cell`. Which of `inhib_1`–`4` is VIP, SST, PVALB or LAMP5 = UNSPECIFIED (cluster-number order would give inhib_1 = VIP, inhib_2 = SST, inhib_3 = PVALB, inhib_4 = LAMP5; not confirmed)
- Model / reference: Human Protein Atlas single-cell-type map (paper ref. 35), as a source of markers only
- Seed: not applicable
- Discrepancy: the Results text lists 37 clusters by type (8 excitatory, 4 inhibitory, 13 oligodendrocyte, 2 microglial, 4 astrocytic, 2 OPC, plus endothelial, T cell, fibroblast and pericyte) against a stated total of 38. The 38th is the smooth-muscle cluster (cluster 30, MYH11), present in SI2 and Fig. 2k but not named in the text.

### Step 9: Nuclei per cluster per donor
- Tool: UNSPECIFIED (a count table)
- Figure: SI2 sheet "Cell cluster ID + nuclei number"; supports Fig. 2a, b
- Path: trunk
- Input: cluster assignments and donor identity (GSE284141)
- Output: 38 × 16 table of nuclei, with per-donor totals
- Parameters:
  - none; no statistical test of composition between case types is reported
- Seed: not applicable

### Step 10: Differential expression within clusters between case types
- Tool: Seurat "version 5" `FindMarkers` (paper §Methods); R 4.2.1
- Figure: feeds Fig. 2l–q, Supplementary Fig. 3; full output in SI2 sheets "DEGs DSAD vs EOAD", "DEGs DSAD vs HA", "DEGs EOAD vs HA"
- Path: trunk
- Input: nuclei of one cluster at a time, split by case type (GSE284141)
- Output: per cluster and comparison: gene, average log2 fold change, adjusted p ("FDR"), fraction of nuclei expressing in each group
- Parameters:
  - test = Wilcoxon rank-sum (paper §Methods)
  - unit of observation = nucleus (follows from `FindMarkers` with a Wilcoxon test and the pct columns in SI2; no donor-level aggregation is described). The paper's general statement that "individual post-mortem brain donor was used as the unit of replication" (§Experimental design and statistical analysis) does not hold for this step
  - comparisons = DSAD v EOAD, DSAD v HA, EOAD v HA, each within each cluster (paper §Results; SI2). First-named group is group 1 (SI2 column headers "pct.1 (DSAD)", "pct.2 (EOAD)" and so on), so positive log2FC means higher in the first-named group
  - cluster omission rule = "Any clusters with less than four nuclei were omitted" (paper §Methods). SI2 shows it was applied per compared group: Olig_4 (3 EOAD nuclei) is absent from both EOAD comparisons, Olig_8 (3 HA nuclei) from both HA comparisons, and Olig_6, Olig_12 and Olig_13 (0–2 nuclei in at least two groups) from all three. Clusters tested: 33 (DSAD v EOAD), 33 (DSAD v HA), 32 (EOAD v HA)
  - smooth-muscle cluster (cluster 30; 180 HA, 272 EOAD, 378 DSAD nuclei) = absent from all three DEG sheets; reason UNSPECIFIED
  - genes tested = 31,743 per cluster; every tested cluster has a row for every gene, including genes detected in no nucleus of either group (log2FC 0, FDR 1) (SI2). So the reported tables carry no fold-change or detection-rate pre-filter. The exact `logfc.threshold`, `min.pct` and `min.cells.group` arguments = UNSPECIFIED
  - assay and layer tested = UNSPECIFIED (31,743 genes against 33,738 in the deposited object suggests the SCT assay; not stated)
  - covariates in the test = none described
  - multiple-testing correction = paper says "false-discovery rate of < 0.05"; method UNSPECIFIED. In SI2 about 98 % of "FDR" values are exactly 1 and only about 4,400–5,800 lie between 0.05 and 1 per comparison (against 7,600–11,600 below 0.05), which is the pattern of a Bonferroni-type adjustment over all genes (what `FindMarkers` reports as `p_val_adj`) rather than a Benjamini–Hochberg FDR. This is an inference from the file
  - significance threshold = adjusted p < 0.05 (paper §Methods)
  - fold-change threshold for calling a DEG = none stated; significant genes in SI2 have |log2FC| as low as 0.013
- Seed: UNSPECIFIED
- Discrepancy: the Methods sentence says the analysis identified genes "differentially expressed between identified cell clusters" (paper §Single-nuclei RNA-sequencing), which read literally is a cluster-against-cluster marker test. The Results, Fig. 2l–q, Supplementary Fig. 3 and SI2 (sheet names and `pct.1`/`pct.2` headers) all report case type against case type within a cluster. The figures follow the within-cluster, between-case-type design recorded above.
- Discrepancy: SI2's `T_cell` block is identical, gene for gene (log2FC, FDR, pct.1, pct.2 for all 31,743 genes; the row order differs in the DSAD v EOAD sheet), in all three sheets. At least two of the three T-cell comparisons in the file are therefore copies of the third; which comparison the block belongs to is unknown. Its single significant gene is MALAT1 (log2FC −0.52, adjusted p 0.024).
- Discrepancy: Fig. 2 legend and printed panel letters disagree. The legend calls panel l the DEG totals and panels m, n the Hsa21 dot plots (DSAD v EOAD and DSAD v HA "respectively"). As printed, l is the Hsa21 dot plot for DSAD v HA, m is the DEG totals, n is the Hsa21 dot plot for DSAD v EOAD, and o, p, q are the non-Hsa21 dot plots for DSAD v HA, DSAD v EOAD, EOAD v HA. The legend's "o, q APOE is significantly upregulated … in DSAD compared to HA, and … in DSAD compared to EOAD" refers to printed o and p. The Results text cites panels by the legend's lettering ("Fig. 2l" for the DEG totals, "Fig. 2m, n" for the Hsa21 genes) and cites "Fig. 2n" for APOE in a second astrocyte subtype in DSAD v HA, which is printed panel o. One Results sentence cites "Fig. 3m, n" for APP and APOE in the snRNA-seq data; Fig. 2 is meant. This file uses the printed letters.

### Step 11: DEG totals per cluster
- Tool: UNSPECIFIED (a count of step-10 output); bar chart
- Figure: Fig. 2m as printed (legend: l)
- Path: trunk
- Input: step-10 tables (GSE284141)
- Output: number of significant up- and down-regulated genes per cluster for each comparison
- Parameters:
  - significance = adjusted p < 0.05 (paper §Methods); recounting SI2 at this threshold reproduces the bar heights that can be read from the figure (e.g. about 1,900 up in astro_1 for DSAD v HA)
  - fold-change threshold = none stated
- Seed: not applicable

### Step 12: Hsa21 gene panel across clusters
- Tool: dot plots of step-10 output (plotting tool UNSPECIFIED)
- Figure: Fig. 2l (DSAD v HA) and 2n (DSAD v EOAD) as printed; Supplementary Fig. 3 (EOAD v HA)
- Path: trunk
- Input: step-10 tables (GSE284141); gene panel from step 17 (PXD058779) and the authors' choice
- Output: per gene and cluster: direction, log2 fold change (dot size), significant or not
- Parameters:
  - panel (35 genes, read from the figure x-axis) = ADAMTS1, ADARB1, APP, BACE2, CBR1, CBR3, CBSL, CCT8, COL6A1, COL6A2, CSTB, DIP2A, DSCAM, DYRK1A, GART, HSPA13, IFNAR1, IFNAR2, ITSN1, MX1, MX2, NCAM2, PCBP3, PCNT, PDXK, PFKL, RCAN1, S100B, SOD1, SON, SUMO3, SYNJ1, USP16, USP25, WDR44
  - panel definition = "Hsa21-encoded genes identified in the proteomics dataset, and other commonly investigated Hsa21 genes" (Fig. 2 legend). Which of the 35 are from the proteomics (23 Hsa21 proteins were detected; the list is in Supplementary Information 1, not supplied) = UNSPECIFIED
  - significance shown = adjusted p < 0.05 from step 10
  - encoding (printed key under Fig. 2n; applies to Fig. 2l, n–q) = colour for direction (magenta up, green down), solid for significant and faint for not significant, dot size for log2 fold change on a key of 0.0, 0.3, 0.6, 0.9
  - clusters on the y-axis = the clusters tested in step 10 for that comparison (read from the figure: no smooth-muscle row; olig_4 missing from DSAD v EOAD, olig_8 from DSAD v HA)
- Seed: not applicable
- Discrepancy: the last gene on the axis reads WDR44, and the one significant dot in that column (excit_1, DSAD v HA) matches WDR44 in SI2, not WDR4. WDR44 is not an Hsa21 gene; WDR4 is. This looks like a slip in the authors' panel.

### Step 13: Non-Hsa21 proteomic hits across clusters
- Tool: dot plots of step-10 output (plotting tool UNSPECIFIED)
- Figure: Fig. 2o (DSAD v HA), 2p (DSAD v EOAD), 2q (EOAD v HA) as printed
- Path: trunk
- Input: step-10 tables (GSE284141); gene panel from step 17 (PXD058779)
- Output: per gene and cluster: direction, log2 fold change, significant or not
- Parameters:
  - panel = APOE, ATOX1, EIF4E, LRP1, STX1B, UQCRB: the proteins not encoded on Hsa21 that were commonly raised (APOE, LRP1, ATOX1, EIF4E) or lowered (UQCRB, STX1B) in DSAD against both EOAD and HA in the proteomics (paper §Results; Tables 5, 6)
  - significance shown = adjusted p < 0.05 from step 10
- Seed: not applicable

### Step 14: Canonical pathway analysis of selected clusters
- Tool: Ingenuity Pathway Analysis (Qiagen), version and content release UNSPECIFIED (paper §Methods)
- Figure: Supplementary Fig. 4 (astrocyte cluster 2), Supplementary Fig. 5 (endothelial), Supplementary Fig. 6 (pericytes)
- Path: branch(Supplementary Figs. 4–6)
- Input: step-10 DEGs for astro_2, endo and peri, in each of the three comparisons (GSE284141)
- Output: comparison heat maps of canonical pathways with activation z-scores
- Parameters:
  - clusters analysed = those with raised APOE in step 13 (paper §Results)
  - gene input to IPA (which genes, with what adjusted-p or fold-change cut-off, and whether fold changes were supplied) = UNSPECIFIED. The proteomic IPA used Bonferroni-adjusted p < 0.05 (paper §Quantitative label-free mass spectrometry); not shown to apply here
  - pathways shown = top 30 enriched (Supplementary Fig. 4–6 legends); ranking criterion UNSPECIFIED
  - direction call = IPA activation z-score, positive for predicted increase, negative for decrease, neutral when no uniform direction (legends)
  - background / reference set = UNSPECIFIED
- Seed: not applicable

### Step 15: RNA integrity against nuclei recovered
- Tool: UNSPECIFIED (Prism 10 is named for correlation analysis in §Experimental design and statistical analysis; not stated for this test)
- Figure: none (text; Supplementary Table 2 holds the RIN values)
- Path: branch(text, Supplementary Table 2)
- Input: nuclei per donor from step 9 (GSE284141); RIN per donor (wet-lab, Supplementary Table 2; not available for HA1 and DSAD7)
- Output: Pearson correlation
- Parameters:
  - test = Pearson correlation (paper §Results)
  - donors included = 14, the discovery-cohort donors with a RIN in Supplementary Table 2 (HA1 and DSAD7 have none). Not stated in the paper; established by recomputation: Pearson correlation of those 14 RIN values against the SI2 per-donor nuclei totals gives R = 0.2255, p = 0.4382, the reported figures
  - variables = RIN (Supplementary Table 2) against total nuclei per donor after QC (SI2 column totals)
  - sidedness = UNSPECIFIED (the reported p equals the two-sided value)
- Seed: not applicable

### Step 16: Re-analysis of a published DSAD dataset
- Tool: Scanpy (Python), version UNSPECIFIED (paper §Single-nuclei RNA-sequencing, last paragraph)
- Figure: none (results given in text only)
- Path: branch(text only)
- Input: published single-nucleus dataset of Miyoshi et al. 2024 (paper ref. 49); accession UNSPECIFIED in this paper; not GSE284141
- Output: per-gene comparison of DSAD against healthy control within cell types, shown as violin plots (not included in the paper or supplement)
- Parameters:
  - processing = "log transformation and normalising the raw data" (paper §Methods); target sum, scaling = UNSPECIFIED
  - cell-type labels = UNSPECIFIED (presumably those of the original study)
  - test = Mann–Whitney U, DSAD v healthy control (paper §Methods)
  - genes examined = "Hsa21 and non-Hsa21-associated genes"; APP and APOE are the ones reported
  - brain region, samples and cells used = UNSPECIFIED
  - multiple-testing correction = UNSPECIFIED
- Seed: UNSPECIFIED
- Discrepancy: the Results sentence on APP cites ref. 41 for this re-analysis; the Methods and the APOE sentence cite ref. 49 (Miyoshi et al.). Ref. 41 is a clinical follow-up study, so 49 is meant.

### Step 17: Companion proteomic differential-abundance analysis
- Tool: Progenesis QI for proteomics (version UNSPECIFIED); SPSS Statistics 29 for ANOVA; Ingenuity Pathway Analysis (paper §Quantitative label-free mass spectrometry and analysis; §Experimental design and statistical analysis)
- Figure: Fig. 1, Tables 4–7, Supplementary Fig. 1
- Path: branch(Fig. 1, Tables 4–7). Kept off the trunk by this collection's scope rule (not sequencing data, not in GSE284141). Its hit list is the source of the gene panels in steps 12 and 13 and is given to the agent in `background.md`
- Input: label-free mass spectrometry of frontal cortex, 4 HA, 8 DSAD, 3 EOAD (EOAD4 excluded for poor chromatographic separation); PRIDE PXD058779
- Output: differentially abundant proteins per pairwise comparison
- Parameters:
  - low-energy threshold = 200 counts; elevated-energy threshold = 20 counts; elution window 10–50 min; manual alignment (paper §Methods)
  - database = UniProt Human Reference Proteome 2022; trypsin; up to 3 missed cleavages; maximum protein mass 800 kDa; modifications carbamidomethyl C, oxidation M; false-discovery rate below 4 % (paper §Methods)
  - ion matching = ≥2 fragments per peptide, ≥3 fragments per protein, ≥1 peptide per protein; proteins with fewer than 2 unique peptides excluded (paper §Methods)
  - testing = Progenesis ANOVA, unadjusted p < 0.05; then independent univariate ANOVA; then post hoc pairwise comparisons with Bonferroni correction for three comparisons (paper §Methods). Sex and case type as factors, age at death and post-mortem interval as covariates (paper §Experimental design)
  - fold-change cut-off = 1.25-fold, up or down (paper §Methods)
  - pathway analysis = IPA canonical pathways, Bonferroni-adjusted p < 0.05 (paper §Methods); top 30 enriched pathways shown per comparison (Supplementary Fig. 1 legend)
  - correlation of APOE with Hsa21 proteins = Pearson R and p between APOE abundance and each of the seven raised Hsa21 proteins, once in all cases and once in euploid (HA and EOAD) cases only (paper §Results; Table 7 legend); Prism 10 (paper §Experimental design and statistical analysis); multiple-testing correction UNSPECIFIED
  - repeat with APOE genotype = the APOE mass-spectrometry (and western blot) analysis was repeated with APOE genotype as an added variable; described as exploratory (paper §Experimental design and statistical analysis)
- Seed: not applicable

## C. Results and conclusions

Numbers marked "SI2" are taken or recounted from the supplementary workbook at adjusted p < 0.05; the paper text gives the finding without the number.

| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | Nuclei retained after QC | 89,649 nuclei from 16 donors (paper). Per donor (SI2): HA1 5,143; HA2 5,726; HA3 5,938; HA4 7,860; EOAD1 6,683; EOAD2 3,134; EOAD3 1,494; EOAD4 5,347; DSAD1 5,414; DSAD2 7,888; DSAD3 7,253; DSAD4 5,730; DSAD5 7,857; DSAD6 4,410; DSAD7 5,362; DSAD8 4,410. Per group: HA 24,667; EOAD 16,658; DSAD 48,324. Fewer than 5,000 nuclei from DSAD6, DSAD8, EOAD2, EOAD3; all kept | 2, 3, 9 |
| R2 | Number and identity of clusters | 38 clusters: 8 excitatory neuron, 4 inhibitory neuron, 13 oligodendrocyte, 2 microglia, 4 astrocyte, 2 OPC, and one each of endothelial, pericyte, smooth muscle, fibroblast and T cell (paper; SI2; smooth muscle from SI2 and Fig. 2k only) | 6, 8 |
| R3 | Inhibitory neuron clusters correspond to known subclasses | VIP, SST, PVALB and LAMP5 clusters (3,131; 2,656; 2,343; 1,321 nuclei; SI2) | 8 |
| R4 | Composition by broad class (SI2; not stated in the text) | Oligodendrocytes 27,089 (30.2 %); excitatory neurons 21,171 (23.6 %); astrocytes 10,573 (11.8 %); inhibitory neurons 9,451 (10.5 %); microglia 7,730 (8.6 %); OPCs 6,398 (7.1 %); endothelial 3,831 (4.3 %); pericytes 1,500 (1.7 %); smooth muscle 830 (0.9 %); fibroblasts 692 (0.8 %); T cells 384 (0.4 %). No test of composition between case types is reported | 9 |
| R5 | Uneven donor contribution to clusters | "For multiple cell types, less than 10 nuclei were recovered from some cases" (paper). SI2: only 10 of 38 clusters have ≥10 nuclei from all 16 donors. Several oligodendrocyte clusters are almost one donor: Olig_2 3,473 of 3,901 from DSAD3; Olig_4 2,515 of 2,706 from HA2; Olig_6 1,962 of 1,989 from DSAD4; Olig_9 1,357 of 1,422 from HA3; Olig_10 894 of 990 from HA1; Olig_12 338 of 343 from EOAD3; Olig_13 244 of 244 from EOAD2. The text refers to "isolated oligodendrocytes" | 9 |
| R6 | Transcriptional change is greatest in astrocyte and excitatory neuron clusters in DSAD against EOAD and HA; fewer but significant changes in microglia, oligodendrocytes and OPCs (paper, Fig. 2m as printed) | SI2, significant cluster–gene pairs: DSAD v HA 11,632 (6,274 distinct genes); DSAD v EOAD 10,972 (5,504); EOAD v HA 7,568 (4,398). By class, DSAD v HA: astrocytes 3,685, excitatory 3,641, oligodendrocytes 1,591, inhibitory 907, microglia 894, OPC 821, endothelial 74, fibroblast 12, pericyte 6. DSAD v EOAD: astrocytes 2,984, excitatory 2,516, oligodendrocytes 1,946, inhibitory 965, microglia 875, OPC 807, endothelial 552, pericyte 299, fibroblast 27. Largest single clusters: DSAD v HA astro_1 1,983 (1,922 up), excit_1 1,634 (1,424 up); DSAD v EOAD astro_1 1,408 (1,191 up), astro_2 1,137 (997 up), olig_8 928, micro_2 794 (646 down); EOAD v HA astro_1 891, astro_4 774, excit_2 602 | 10, 11 |
| R7 | APP expression is raised in many cell types in DSAD | SI2: DSAD v EOAD, up in 18 of 33 tested clusters (excitatory 1–6, inhib_1–4, astro_1–2, micro_1–2, OPC_1, olig_8, peri, endo; log2FC 0.18–0.59), none down. DSAD v HA, up in 13 (excit_2, 3, 5; inhib_1–4; OPC_1–2; olig_1–2; micro_1; endo; log2FC 0.20–0.65), down in excit_1 (−0.15). EOAD v HA: down in astro_2 and excit_1 only | 12 |
| R8 | Hsa21 genes are raised across a broad range of cell types in DSAD, and few differ between EOAD and HA | SI2, 35-gene panel as plotted: DSAD v EOAD 161 significant cluster–gene pairs, all increases, in 31 genes; DSAD v HA 186 pairs, 185 increases and 1 decrease (APP in excit_1), in 30 genes; EOAD v HA 14 pairs (8 up, 6 down) in 6 genes (APP, BACE2, DSCAM, NCAM2, S100B, USP25). Text: CSTB raised in astrocyte subtypes; PDXK in a broad range of cell types (8–9 clusters); SYNJ1 in several excitatory and inhibitory populations and OPCs (6–7 clusters); CBR1 in a subtype of astrocytes and excitatory neurons (SI2: endo v EOAD, excit_1 v HA); S100B in astrocytes and OPCs (astro_1, OPC_1 v EOAD); PFKL in an astrocyte subtype, OPCs and excitatory neurons (astro_1, OPC_1, excit_5) | 12 |
| R9 | APOE, DSAD v EOAD | Up in endothelial cells (log2FC 0.24, adjusted p 2.5 × 10⁻¹⁶; 15.4 % v 4.6 % of nuclei expressing), astro_2 (0.26, 7.3 × 10⁻¹²; 21.1 % v 7.3 %) and pericytes (0.19, 0.024; 13.5 % v 5.1 %); down in micro_2 (−0.18, 0.0073; 24.7 % v 35.0 %). Not significant in the other 29 tested clusters, including astro_1, 3, 4 (SI2; Fig. 2p as printed) | 13 |
| R10 | APOE, DSAD v HA, and EOAD v HA | DSAD v HA: up only in astro_1 (log2FC 0.12, adjusted p 5 × 10⁻⁶; 27.4 % v 15.7 %), "a second subtype of astrocytes". EOAD v HA (shown in Fig. 2q, not discussed in the text): up in astro_1 (0.13) and micro_2 (0.43); down in astro_2 (−0.26) and astro_4 (−0.25) (SI2) | 13 |
| R11 | Other non-Hsa21 proteomic hits at transcript level | LRP1 up in astro_1 (DSAD v HA, 0.10); STX1B up in excit_4 (DSAD v EOAD, 0.14) and down in excit_1 (DSAD v HA, −0.10); ATOX1, EIF4E and UQCRB significant in no cluster in either DSAD comparison (SI2; Fig. 2o, p). The text discusses APOE only | 13 |
| R12 | Transcript and protein do not always agree | CCT8 and USP16, unchanged as proteins, are raised as transcripts in DSAD "in several cell types" (SI2: CCT8 in astro_2 v EOAD only; USP16 in astro_1, astro_2 v EOAD and inhib_4, astro_1, excit_1 v HA). NCAM2 and SON are raised broadly (NCAM2 13 clusters v EOAD, 22 v HA; SON 17 and 17) but were not detected by mass spectrometry | 12 |
| R13 | Pathways in the clusters with raised APOE | Astrocyte cluster 2: many pathways shared between DSAD v HA and DSAD v EOAD, little overlap with EOAD v HA; up-regulated pathways include phagosome formation, serotonin receptor signalling and protein ubiquitination. Endothelial: synaptogenesis signalling and mitochondrial dysfunction up in both DSAD comparisons; some overlap between DSAD v HA and EOAD v HA. Pericytes: too few pathways with a predicted direction in DSAD v HA and EOAD v HA to interpret | 14 |
| R14 | RNA integrity does not explain nuclei yield | Pearson R = 0.2255, p = 0.4382 | 15 |
| R15 | Published dataset agrees | In Miyoshi et al.'s data, APP is significantly raised in astrocytes and microglia, and APOE in astrocytes, in DSAD against healthy controls (no numbers given) | 16 |
| R16 | Proteomic arm (input to steps 12, 13) | 2,855 proteins with ≥2 unique peptides; 241 differ between case types; 23 Hsa21 proteins, 7 raised in DSAD (PDXK, CSTB, SYNJ1, APP, S100B, CBR1, PFKL); 71 non-Hsa21 proteins up and 67 down in DSAD v EOAD or HA; APOE, LRP1, ATOX1, EIF4E up and UQCRB, STX1B down against both. APOE (Table 5): fold change 2.13 v HA (Bonferroni p 0.0017) and 1.83 v EOAD (p 0.0109); 1.16 for EOAD v HA (p > 0.9999); 64 unique peptides, 16 significantly raised in DSAD | 17 |
| R17 | Proteomic arm: APOE abundance correlates with Hsa21 proteins (Table 7) | All cases: APP R = 0.7556 (p 0.0011), PDXK 0.8261 (0.0001), S100B 0.6922 (0.0042), CSTB 0.6743 (0.0058), SYNJ1 0.6432 (0.0097); PFKL 0.451 (0.0916) and CBR1 0.4725 (0.0753) not significant. Euploid cases only: APP R = 0.8442 (p 0.0169; slope 2.984, F(1,5) = 12.41) and S100B R = 0.7859 (p 0.0362; slope 8.939, F(1,5) = 8.077) replicate; PFKL −0.8166 (0.025); PDXK, CSTB, SYNJ1, CBR1 not significant | 17 |
| R18 | APP is raised in the same cell types as APOE | Stated in the Results on the APOE–APP correlation ("Fig. 3m, n", meaning Fig. 2). SI2, DSAD v EOAD: APP is up in astro_2 (log2FC 0.40), endo (0.20) and peri (0.35), the three clusters with raised APOE (R9) | 12, 13 |
| C1 | The raised APOE protein in DSAD frontal cortex may come from cells of the neurovascular unit: astrocytes, endothelial cells and pericytes | R9, R10. Also rests on the proteomics (R16), on western blots showing higher APOE in DSAD than EOAD (discovery plus validation cohort A) and than late-onset AD (validation cohort B), and on R15. Bulk-tissue RT-qPCR gave a different picture (APOE transcript higher in DSAD and HA than in EOAD), which the authors relate to lower RNA integrity in EOAD | 13, 16, 17 |
| C2 | Trisomy 21 raises Hsa21 transcripts in a broad range of cell types in the context of AD, including APP in non-neuronal cells; the effect is specific to DSAD, since few Hsa21 genes differ between EOAD and HA | R7, R8. APP protein in GFAP-positive cells is supported by immunofluorescence (Supplementary Fig. 2) | 12 |
| C3 | A raised transcript does not always give a raised protein, and the reverse: transcriptome and proteome are discordant for some genes | R12 | 12, 17 |
| C4 | The differential expression is preliminary and needs independent validation, because some donors gave few nuclei and many cell types have fewer than 10 nuclei from some donors | R1, R5 | 9, 10 |
| C5 | Changes in the astrocyte subtype with raised APOE are probably driven by trisomy 21 rather than by AD pathology in general; changes in endothelial cells may be partly due to AD pathology | R13 | 14 |

## D. Provenance

- PDF pages for methods: main PDF pp. 6–7 (§Single-nuclei RNA-sequencing), p. 6 (§Quantitative label-free mass spectrometry and analysis), p. 9 (§Experimental design and statistical analysis). Results used: pp. 10, 14, 18–21 (Fig. 2 on p. 20, its legend on p. 21). Supplementary PDF pp. 3–4 (Supplementary Table 2), p. 9 (Supplementary Fig. 3), pp. 10–12 (Supplementary Figs. 4–6).
- Traceability: the paper has no "(Methods)" or Supplementary Note pointers for the transcriptomic analysis; all trunk parameters come from the single Methods subsection or are UNSPECIFIED. Decisions on attribution:
  - Step 10, multiple-testing method: paper says "false-discovery rate"; SI2 pattern indicates a Bonferroni-type adjusted p. Recorded as UNSPECIFIED with the inference stated; not moved.
  - Step 10, pre-filters (fold change, detection rate): inferred as absent from the reported SI2 tables, which the trunk panels (Fig. 2l–q as printed) are drawn from; the function arguments themselves stay UNSPECIFIED.
  - Step 14 (IPA on snRNA DEGs), significance cut-off for IPA input: the only stated IPA cut-off (Bonferroni-adjusted p < 0.05) is in the proteomic Methods subsection and is attributed to step 17 only. Step 14 stays UNSPECIFIED (branch step 17 uses Bonferroni-adjusted p < 0.05; not shown to apply here).
  - Step 10, covariates: the statement "sex and case type … as variables, and age at death and post-mortem interval (PMI) as covariates" is in §Experimental design and statistical analysis and is tied there to ANOVA (proteomics, western blots). It is attributed to step 17, not to step 10.
  - Step 10, unit of replication: "individual post-mortem brain donor was used as the unit of replication" is in the same general section; step 10 as described and as tabulated tests nuclei. Not applied to step 10.
  - Supplement-sourced values on trunk steps (6, 8, 9, 10, 11, 12, 13) all come from SI2. The Results point at SI2 from trunk panels ("Fig. 2b, Supplementary Information 2"; "Fig. 2a, b, Supplementary Information 2"). Its three DEG sheets are not cited separately, but they are the data behind the trunk panels: recounts at adjusted p < 0.05 match Fig. 2m, and the significant APOE, LRP1 and STX1B dots in Fig. 2o–q as printed match the SI2 rows. They stay on the trunk; nothing was moved.
  - Supplementary Table 2 and the Supplementary Fig. 1 and 4–6 legends are used only on the branch steps that their own Results sentences cite (15, 17, 14). No parameter was moved off the trunk.
  - Step 15, donors included: not stated; set to 14 by recomputing the correlation from Supplementary Table 2 and SI2, which reproduces the reported R and p exactly.
  - Step 17 is a branch by the collection's scope rule even though its hit list defines the panels in steps 12 and 13; the panels themselves are recorded in those trunk steps.
- Least certain trunk parameters: (1) the multiple-testing method behind "FDR" in step 10 (text says FDR; file looks Bonferroni); (2) how the four confounders were removed in step 4 and whether the removal affects the values tested in step 10 (assay and layer unstated); (3) why the smooth-muscle cluster has no differential-expression results.
- Supplementary files read: `401_2025_2889_MOESM1_ESM.pdf` (as `supplement.md`; Supplementary Tables 1–4, Supplementary Figs. 1–9 legends); `401_2025_2889_MOESM3_ESM.xlsx` (all five sheets, read in full: "Article Information", "Cell cluster ID + nuclei number", "DEGs DSAD vs EOAD", "DEGs DSAD vs HA", "DEGs EOAD vs HA"). Fig. 2 (main PDF p. 20) was rendered and read for axis labels and panel letters.
- Code files read: none; the paper links no code.
- Could not open or resolve:
  - Supplementary Information 1 (the proteomics workbook, presumably `401_2025_2889_MOESM2_ESM`) was not supplied. It holds the full protein list, including the 23 Hsa21 proteins that part-define the step-12 panel.
  - The per-series inspection notes for GSE284141 (`data/GSE284141/background.md`, referred to by `data_readme.md`) were not supplied; only the summary row was available, so the exact metadata column names, the content of the mtx export and the deposit's stated reference are not recorded.
  - The accession of the Miyoshi et al. dataset used in step 16 is not given in the paper and was not looked up.
  - Supplementary Fig. 3 converted without its picture text; its content was not read beyond the legend. The EOAD v HA numbers in R8 come from SI2.
