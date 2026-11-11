# Ground truth: Seeding-competent early tau multimers and cell type-specific transcription in human temporal cortex

Source: Feleke R, Jogaudaite S, Velentza-Almpani E, et al. (2025) Seeding-competent early tau multimers are associated with cell type-specific transcriptional signatures. Acta Neuropathologica 149:31. DOI 10.1007/s00401-025-02869-4. Code: https://github.com/rahfel/tauPLA at cf412c9ab2be7a90177ce5feb6714bbc9a5516fd (default branch HEAD on 2026-11-11; the paper pins no release, tag or commit). The repository README points to one further script, https://github.com/rahfel/VPA at 1ab5f6a70458a1c9c4dad33ca1d4b17e84460d1a (`Codes/LDSC_ANALYSIS.R`, pinned by the README permalink), which belongs to a different study.

Scope. Only the single-nucleus RNA-seq analysis is recorded as workflow. All sequencing data come from one accession, GSE293791 (16 temporal cortex libraries, one per donor). The histology of the 67-case cohort, the seeding assays, immunodepletion, western blots and GFAP immunohistochemistry are wet-lab work; their outcomes appear in section C only where a conclusion also rests on them.

How much code exists. The repository contains one script with two commands (steps 1 and 2). Steps 3 to 17 have no code and are recorded from the paper text, the figure legends and the supplementary tables. Parameters the text does not state are UNSPECIFIED; none has been filled from a tool default.

## A. Workflow (decision level)

0. Input — per-sample FASTQ files from one NovaSeq flow cell, two lane directories per sample, read by the alignment command in `Mapping_Count_Generation.R`; data from GSE293791 — state: raw reads, produced by the authors. The GEO deposit handed to an agent under test is one layer later: the unfiltered (all-barcode) count matrices, i.e. the output of step 1 before any cell calling {trunk}
1. Alignment and UMI counting `[upstream]` — Cell Ranger 3.1.0 `count` — GRCh38 pre-mRNA reference so that intronic reads are counted; the raw (unfiltered) matrix is carried forward, not Cell Ranger's filtered matrix [paper≠code] {trunk}
2. Removal of ambient RNA and empty droplets — CellBender `remove-background` — FPR 0.01, expected cells 10,000, total droplets included 15,000, run per sample on the raw matrix {trunk}
3. Per-sample object creation and nucleus/gene filtering `[paper-only]` — Seurat — keep genes detected in at least 5 nuclei; keep nuclei with at least 200 detected genes and less than 10 % mitochondrial reads {trunk}
4. Doublet identification and removal `[paper-only]` — DoubletFinder — 10 PCs, pN 0.25, pK 0.09 fixed for all samples, expected doublet number set per sample from loading density {trunk}
5. Per-sample normalisation `[paper-only]` — Seurat `SCTransform`, default parameters — depth normalisation by regularised negative binomial regression rather than log-normalisation {trunk}
6. Integration across the 16 samples `[paper-only]` — Seurat SCT anchor integration (`SelectIntegrationFeatures`, `PrepSCTIntegration`, `FindIntegrationAnchors`, `IntegrateData`) — 3000 integration features; each donor treated as a batch {trunk}
7. Dimension reduction, neighbour graph, clustering and UMAP on the integrated assay `[paper-only]` — Seurat `FindNeighbors`, `FindClusters` (Louvain) — number of PCs and resolution not stated {trunk}
8. Marker genes per cluster `[paper-only]` — Seurat `FindAllMarkers` — each cluster against all other clusters {trunk}
9. Cell-type assignment of clusters `[paper-only]` — Fisher's exact test of overlap between each cluster's markers and the brain cell-type marker lists of Wang et al. (2018, PsychENCODE) — seven major classes: excitatory neurons, inhibitory neurons, astrocytes, oligodendrocytes, OPC, microglia, vascular {trunk}
10. Dataset summary and composition `[paper-only]` — tabulation — nuclei per cell type per donor and per group, expressed genes overall and per cell type; no statistical test of composition {trunk}
11. Differential expression per cell type `[paper-only]` — MAST — six cell types (vascular not tested) by three pairwise group comparisons, nuclei as observations, adjusted for sex, age and individual ID; DEG if FDR < 0.05 and absolute log2 fold change > log2(1.5) [paper≠code] {trunk}
12. Comparison of DEG sets across comparisons and cell types `[paper-only]` — set overlap — presence/absence of each DEG per comparison and per cell type, and percentage overlap between all cell type by comparison sets, up and down separately {trunk}
13. Look-up of AD GWAS risk-locus genes among the DEGs `[paper-only]` — gene list from Kunkle et al. (2019), 25 loci — plotted by cell type, comparison and direction {trunk}
14. Over-representation analysis of DEG sets `[paper-only]` — WebGestaltR 0.4.4, GO Biological Process — up and down DEGs per cell type per comparison tested separately; gene-set size 10 to 500, BH, FDR < 0.05 {trunk}
15. Reduction of redundant GO terms and display `[paper-only]` — rrvgo (Wang semantic similarity, org.Hs.eg.db, threshold 0.7) — child terms collapsed to parent terms; tile shows −log10 FDR of the most significant child {trunk}
16. Enrichment of AD heritability in DEG sets — LDSC partitioned heritability with the AD GWAS of Jansen et al. (2019) — one annotation per DEG set (cell type × direction × comparison), LD scores in a 1 cM window on HapMap3 SNPs, full baseline model, one-sided test for positive enrichment; sequence: convert the GWAS summary statistics to LDSC format, build one SNP annotation per DEG set from gene coordinates, compute LD scores per annotation and chromosome, run partitioned heritability for each annotation with the baseline model, adjust the enrichment p-values across gene sets [paper≠code] {trunk}
17. Ordering of astrocyte nuclei along the pathology categories `[paper-only]` — Monocle 3 — semi-supervised trajectory with Double-Negative nuclei as the baseline; expression of reactive-astrocyte marker genes followed along pseudotime {trunk}

Tags: `[upstream]` for a step done before the code's input existed, by whoever produced that input; `[code-only]` for a step in the code but not the paper; `[paper-only]` for the reverse; `[supplement-only]` for a step described only in the supplement; `[branch-only]` for a branch split out from a trunk step because its parameters differ. Every line ends with `{trunk}` or `{branch: <terminal figure>}`.

Use of tags here. Step 1 is in the authors' code, so it is not upstream of the code's input; it is tagged `[upstream]` because it is upstream of the layer deposited in GEO and given to the agent (see step 0). `[paper-only]` marks every step for which the repository holds no code. Step 16 has paper text plus a linked script from another study's repository; values found only in that script are recorded in section B as UNSPECIFIED with the script's value in brackets, because neither the Results nor the Fig. 10 legend points at the script and it ran a different analysis (see section D, Traceability). No step is classified as a branch: the paper reports no sensitivity analysis, replication or validation run on the sequencing data. Step 17 ends in a supplementary figure but is treated as trunk (see section D, Traceability).

## B. Full parameter record

### Step 0: Input
- Loaded by: `code/tauPLA/Codes/Mapping_Count_Generation.R:24` (`cellranger count --fastqs=$FQ1,$FQ2`), with FASTQ directories defined at lines 21–22 and the sample name read from a list file at line 18.
- Object: FASTQ files, one sample per array job, from two directories per sample named `HLFT3DRXX_SP` and `HLFT3DRXX_S2` (one flow cell, HLFT3DRXX). All from GSE293791's underlying run; 16 samples, one per donor.
- Already done to it: base calling and conversion to FASTQ (Phred+33), by the sequencing provider or the authors (paper §Nuclei isolation and snRNA-seq). Adapter check: none detected, no trimming (same section).
- Not yet done to it: alignment, UMI counting, cell calling, ambient RNA removal, QC filtering, doublet removal, normalisation, annotation.
- Deposit layer for the benchmark: according to `/home/claude/cdc/data_readme.md` (inspection of the downloaded files), GSE293791 holds only unfiltered droplet matrices in 10x format, one per donor, raw counts, with a reduced gene set of about 20.6k genes, an estimated 50–100k barcodes with ≥ 500 UMI, and no per-cell metadata or cell-type labels. That is the state after step 1 and before step 2. The paper itself says the data "have not yet been deposited"; the repository README gives GSE293791.
- Evidence: the script for what the code loads; the data readme for the deposit. Not established: which reference produced a 20.6k-gene feature list (the paper states Ensembl 93, the script names a custom `premrna_ens99` reference; a standard 10x GRCh38 reference of either release has more than 33,000 genes). The per-library "Total genes detected" in Supplementary Table 3 (15,948 to 17,982) is compatible with a reduced reference of about 20.6k genes. The per-series description file the readme links to (`data/GSE293791/background.md`) was not available, so file format (HDF5 or MEX) and GEO sample metadata fields are UNSPECIFIED here.

### Step 1: Alignment and UMI counting `[upstream]`
- Tool: Cell Ranger 3.1.0 (version source: paper §Quality control of single-nucleus data; `code/tauPLA/Codes/Mapping_Count_Generation.R:12` path `cellranger-3.1.0`)
- Figure: none (feeds step 2); per-library metrics in Supplementary Table 3
- Path: trunk
- Input: FASTQ per sample (GSE293791 run)
- Output: raw and filtered feature-barcode matrices per sample; the raw matrix feeds step 2
- Parameters:
  - command = `cellranger count` (`Mapping_Count_Generation.R:24`)
  - `--expect-cells` = 10000 (`Mapping_Count_Generation.R:24`; not in the paper for this step)
  - `--localcores` = 10 (`Mapping_Count_Generation.R:24`)
  - `--fastqs` = two directories per sample (`Mapping_Count_Generation.R:21–24`)
  - `--id`, `--sample` = the sample name, read from a list file by array index (`Mapping_Count_Generation.R:18–19,24`)
  - intronic reads = counted, via a pre-mRNA reference (paper: "encompassing intronic and exonic regions"; code: reference directory name `…_premrna_…`; Supplementary Table 3 reports 0 reads mapped confidently to intronic regions and all confident reads as exonic, which is what a pre-mRNA reference produces)
  - chemistry = UNSPECIFIED (no `--chemistry` argument in the command); library kit is 10x 3′ v3 (paper)
  - `--include-introns` = not applicable to Cell Ranger 3.1.0
- Model / reference: human GRCh38; paper says Ensembl release 93 annotation (§Quality control); code uses a custom directory `GRCh38-3.1.0_premrna_ens99` (`Mapping_Count_Generation.R:24`). How the reference was built (biotype filter, GTF edits) UNSPECIFIED.
- Seed: not applicable
- Paper vs code: paper GRCh38 with Ensembl release 93 annotation (Methods §Quality control of single-nucleus data); code a custom reference directory `GRCh38-3.1.0_premrna_ens99`, i.e. Ensembl 99 by its name (`code/tauPLA/Codes/Mapping_Count_Generation.R:24`); published figures/tables follow undeterminable (the deposit's ~20.6k genes match neither a standard Ensembl 93 nor 99 10x reference; Supplementary Table 3 gene totals of 15,948 to 17,982 fit a reduced list but do not name a release). Marking: rubric P1 lists both releases and scores neither; only GRCh38 with intronic reads counted is required.
- Paper vs code: paper names no expected-cell value for Cell Ranger (10,000 expected cells is stated only for CellBender, Methods §Quality control); code passes `--expect-cells=10000` to `cellranger count` (`Mapping_Count_Generation.R:24`), a code-only setting; published figures/tables follow undeterminable but immaterial (the raw matrix, not Cell Ranger's filtered matrix, is carried forward, so the setting affects only Cell Ranger's own cell estimate in Supplementary Table 3). Marking: rubric P1 records it as `[code-only]` and does not score it.
- Discrepancy (other): the array directive `#PBS -J 1-2` and walltime of 10 minutes in the script show it is a template, not the exact job that was run.

### Step 2: Ambient RNA and empty-droplet removal
- Tool: CellBender `remove-background`, version UNSPECIFIED (cited as Fleming et al. 2023)
- Figure: none (feeds step 3)
- Path: trunk
- Input: Cell Ranger raw feature-barcode matrix of each sample (`…/C41_raw_feature_bc_matrix` in the script), GSE293791
- Output: a per-sample `.h5` count matrix with ambient counts removed and cell-containing droplets called
- Parameters:
  - `--fpr` = 0.01 (paper §Quality control; `Mapping_Count_Generation.R:32`)
  - `--expected-cells` = 10000 (paper; `Mapping_Count_Generation.R:32`)
  - `--total-droplets-included` = 15000 (paper; `Mapping_Count_Generation.R:32`)
  - `--cuda` = set (`Mapping_Count_Generation.R:32`) `[code-only]`
  - `--epochs`, `--learning-rate`, `--low-count-threshold`, model type = UNSPECIFIED
  - which output was used downstream (all droplets with a posterior, or the cell-probability-filtered matrix) = UNSPECIFIED; the script writes `cellbender.h5`
  - same values for all 16 samples = stated in the paper as a single setting; the script shows one sample (C41) only
- Model / reference: none
- Seed: UNSPECIFIED
- Note: with total droplets included fixed at 15,000, at most 15,000 barcodes per sample are modelled; the final dataset has 993 to 6,377 nuclei per donor (Supplementary Table 4a).

### Step 3: Per-sample object creation and QC filtering `[paper-only]`
- Tool: Seurat (R), version UNSPECIFIED (cited as Butler et al. 2018); R version UNSPECIFIED
- Figure: none (feeds step 4)
- Path: trunk
- Input: CellBender `.h5` matrix per sample (GSE293791)
- Output: one filtered Seurat object per sample
- Parameters:
  - `CreateSeuratObject()` per sample (paper §Quality control)
  - genes kept if detected in ≥ 5 nuclei (paper; corresponds to `min.cells = 5`)
  - nuclei kept if ≥ 200 detected genes (paper; corresponds to `min.features = 200`)
  - nuclei kept if < 10 % mitochondrial reads (paper)
  - upper limit on genes or UMIs per nucleus = none stated; UNSPECIFIED
  - whether the gene filter was applied per sample or across samples = per sample as written ("for each sample"); the Results give 17,483 genes "detected in at least 5 nuclei" across all samples
  - pattern used to define mitochondrial genes = UNSPECIFIED
- Model / reference: none
- Seed: not applicable

### Step 4: Doublet identification and removal `[paper-only]`
- Tool: DoubletFinder, version UNSPECIFIED (McGinnis et al. 2019)
- Figure: none (feeds step 5)
- Path: trunk
- Input: filtered per-sample Seurat objects (GSE293791)
- Output: per-sample objects with predicted doublets removed
- Parameters:
  - PCs = 10 (paper §Quality control)
  - pN = 0.25 (paper)
  - pK = 0.09 (paper; fixed, described as a default, no per-sample sweep reported)
  - nExp = per sample, "estimated from cell density loads used in the 10× device"; the assumed doublet rate = UNSPECIFIED
  - homotypic-doublet adjustment of nExp = UNSPECIFIED
  - pre-processing before DoubletFinder (normalisation method, variable features, `sct` flag) = UNSPECIFIED
  - nuclei removed per sample = not reported
- Model / reference: none
- Seed: UNSPECIFIED
- Note: the paper calls pK = 0.09 a default parameter; DoubletFinder has no default pK. Recorded as stated.

### Step 5: Per-sample normalisation `[paper-only]`
- Tool: Seurat `SCTransform()`, version UNSPECIFIED (Hafemeister and Satija 2019)
- Figure: none (feeds step 6)
- Path: trunk
- Input: doublet-filtered per-sample objects (GSE293791)
- Output: SCT assay per sample
- Parameters:
  - "default parameters" (paper §Integration of samples and cell-type identification); the values are not written out and depend on the unstated Seurat version
  - covariates regressed (`vars.to.regress`) = none stated; UNSPECIFIED
  - `variable.features.n`, `method`, `vst.flavor` = UNSPECIFIED
- Model / reference: regularised negative binomial regression
- Seed: UNSPECIFIED

### Step 6: Integration across samples `[paper-only]`
- Tool: Seurat integration pipeline, version UNSPECIFIED
- Figure: Supplementary Fig. 8 (via step 7)
- Path: trunk
- Input: 16 SCT-normalised objects (GSE293791)
- Output: integrated assay holding corrected Pearson residuals for the integration features; UMI counts retained in the RNA assay
- Parameters:
  - `SelectIntegrationFeatures()` nfeatures = 3000 (paper)
  - `PrepSCTIntegration()` then `FindIntegrationAnchors()` then `IntegrateData()` (paper)
  - normalisation method for anchors = SCT (implied by `PrepSCTIntegration`; not written)
  - anchor reduction (CCA or reciprocal PCA) = UNSPECIFIED
  - `dims`, `k.anchor`, `k.filter`, `k.weight`, reference samples = UNSPECIFIED
  - batch unit = individual sample/donor (paper: "Integration of individual samples")
- Model / reference: none
- Seed: UNSPECIFIED

### Step 7: Dimension reduction, clustering and UMAP `[paper-only]`
- Tool: Seurat `RunPCA` (implied), `RunUMAP` (implied), `FindNeighbors()`, `FindClusters()`; version UNSPECIFIED
- Figure: Supplementary Fig. 8 (UMAP of about 52,000 nuclei coloured by cell type)
- Path: trunk
- Input: integrated assay (GSE293791)
- Output: cluster assignment per nucleus; UMAP coordinates
- Parameters:
  - clustering = shared nearest neighbour modularity optimisation with the Louvain algorithm (paper)
  - number of PCs = UNSPECIFIED
  - k for neighbours = UNSPECIFIED
  - resolution = UNSPECIFIED
  - UMAP parameters = UNSPECIFIED
  - number of clusters obtained = not reported
- Model / reference: none
- Seed: UNSPECIFIED

### Step 8: Cluster marker genes `[paper-only]`
- Tool: Seurat `FindAllMarkers()`, version UNSPECIFIED
- Figure: none (feeds step 9)
- Path: trunk
- Input: clustered integrated object (GSE293791)
- Output: marker gene list per cluster (each cluster against all others)
- Parameters:
  - test = UNSPECIFIED
  - assay and slot used = UNSPECIFIED
  - `only.pos`, `min.pct`, `logfc.threshold`, significance cut-off = UNSPECIFIED
- Model / reference: none
- Seed: not applicable

### Step 9: Cell-type assignment `[paper-only]`
- Tool: Fisher's exact test (implementation UNSPECIFIED)
- Figure: Supplementary Fig. 8; Supplementary Table 4a, 4b
- Path: trunk
- Input: cluster marker lists from step 8; cell-type marker lists from Wang et al. (2018)
- Output: each cluster labelled as one of seven classes: excitatory, inhibitory, astrocytes, oligodendrocytes, OPC, microglia, vascular
- Parameters:
  - test = Fisher's exact test of the overlap between a cluster's markers and each reference marker list (paper §Integration of samples and cell-type identification)
  - which marker table of Wang et al. was used, and how many genes per type = UNSPECIFIED
  - gene universe for the test = UNSPECIFIED
  - decision rule (smallest p-value, a cut-off, handling of ties or unassigned clusters) = UNSPECIFIED
  - merging of clusters within a class, and any neuronal subtype resolution = classes only; no subtypes are reported
- Model / reference: Wang D et al. (2018) Science 362(6420), PsychENCODE. The Methods cite it as reference [66]; the Results cite "[67]", which in the reference list is an unrelated paper (citation numbering slip).
- Seed: not applicable

### Step 10: Dataset summary and composition `[paper-only]`
- Tool: tabulation (implementation UNSPECIFIED)
- Figure: Supplementary Table 4a (nuclei per cell type per donor and group), Supplementary Table 4b (expressed genes per cell type); text of Results
- Path: trunk
- Input: annotated object (GSE293791)
- Output: counts and percentages
- Parameters:
  - "expressed" gene = detected in at least 5 nuclei (the Results sentence gives both "> 1 reads" and "> 0 reads" as the detection rule)
  - percentage of each cell type computed over pooled nuclei of a group, not averaged over donors (Supplementary Table 4a "ratio" row equals the "total" row divided by its last entry)
  - group membership behind the "total" and "ratio" rows = for Double-Negative, the six donors listed. For the other two groups the printed totals are not the sums of the donor rows printed above them: they equal the sums with PDC7 and PDC59 exchanged, i.e. Intermediate = C087, PDC107, PDC84, PDC85, PDC59 (12,452 nuclei) and Double-Positive = C083, PDC110, PDC68, PDC88, PDC7 (19,630). Supplementary Table 1b and the row layout of Table 4a put PDC7 in Intermediate and PDC59 in Double-Positive, which gives 16,035 and 16,047 (worked out here from the table; not stated by the authors). Which assignment the downstream steps (11 to 17) used = UNSPECIFIED
  - statistical comparison of composition between groups = none performed
- Model / reference: none
- Seed: not applicable

### Step 11: Differential expression `[paper-only]`
- Tool: MAST, version UNSPECIFIED (Finak et al. 2015)
- Figure: Fig. 7A (number of DEGs); Supplementary Table 5 (the journal file MOESM3) with columns comparison, cell_type, Genes, p.values, coef, fdr, Direction.of.Effect
- Path: trunk
- Input: nuclei of one cell type from two groups (GSE293791)
- Output: per gene p-value, coefficient, FDR, for 6 cell types × 3 comparisons = 18 result sets
- Parameters:
  - cell types tested = excitatory, inhibitory, astrocytes, microglia, oligodendrocytes, OPC (paper Results: "six major cell types"; vascular nuclei, n = 550, not tested)
  - comparisons = Double-Negative vs Double-Positive; Double-Negative vs Intermediate; Intermediate vs Double-Positive (paper)
  - unit of observation = single nucleus (MAST on nuclei; no pseudobulk aggregation is described)
  - covariates = sex, age, individual ID (paper §Differential gene expression: "after adjusting for sex, age, and individual ID")
  - how individual ID entered the model (fixed or random effect) = UNSPECIFIED
  - cellular detection rate covariate = UNSPECIFIED
  - expression values used (assay, normalisation) = UNSPECIFIED
  - gene pre-filter (minimum fraction of nuclei expressing) = UNSPECIFIED; Supplementary Table 4b gives 14,856 to 17,422 expressed genes per cell type. The FDR column of Supplementary Table 5 implies 17,483 genes tested in every one of the 16 checkable result sets (see FDR method), i.e. the all-sample gene list of step 3 with no further per-cell-type filter (inferred from the table, not stated)
  - called through Seurat `FindMarkers(test.use = "MAST")` or MAST `zlm` directly = UNSPECIFIED
  - significance = FDR < 0.05 and log2 fold change beyond log2(1.5) in either direction (paper §Differential gene expression; Fig. 7 legend; Fig. 8 title "FDR < 0.05 & FC > 1.5")
  - FDR method = UNSPECIFIED in the paper. In Supplementary Table 5 (pointed to by the Fig. 7 legend) the smallest p-value of a result set has fdr = p × 17,483 in 12 sets, and p × 17,483 / k with k = 2, 3, 5 or 8 in four sets (astrocytes, OPC, microglia and oligodendrocytes, all DN vs Int) where the top-ranked genes failed the fold-change cut-off; the two remaining sets (excitatory, DN vs Int and Int vs DP) have p = 0 at the top and cannot be checked. This is a Benjamini-Hochberg adjustment over 17,483 tests per cell type and comparison, applied before the fold-change filter (inferred from the table, not stated)
  - direction convention = in "A vs B", "up" means higher in B, the group named second (Results: "6128 genes were up-regulated and 641 down-regulated in Double-Positive samples compared to Double-Negative samples", matching the 6,128 "up" rows of Double_Negative_vs_Double_Positive / Excitatory in Supplementary Table 5)
- Model / reference: MAST hurdle model
- Seed: not applicable
- Paper vs code: paper absolute log2 fold change > log2(1.5) ≈ 0.585 with FDR < 0.05 (Methods §Differential gene expression; Fig. 7 legend; Fig. 8 title "FC > 1.5"); code "log fold change > 0.25" with FDR < 0.05, log base not stated (`code/tauPLA/README.md:31`; there is no differential-expression script, so the README is the only code-side statement); published figures/tables follow paper (Supplementary Table 5 has a minimum absolute `coef` of 0.58497 and its row counts equal Fig. 7A). Marking: rubric P13 accepts an effect-size cut-off from log2(1.2) to 1, which the paper's value meets and the README's 0.25 meets only if read as a natural log; either side scores full pending the user's decision.
- Note for markers: the `coef` column in Supplementary Table 5 ranges from −162 to +106 (median 1.9). These are not plausible log2 fold changes and suggest a poorly identified model (individual ID is nested within group, and age and sex are nearly collinear with group). Compare gene membership and direction, not magnitudes.

### Step 12: Comparison of DEG sets `[paper-only]`
- Tool: set operations and plotting (implementation UNSPECIFIED; ggplot2 is cited for plots)
- Figure: Fig. 7B, 7C; Supplementary Fig. 9
- Path: trunk
- Input: the 18 DEG sets from step 11, split into up and down
- Output: presence/absence matrix of each unique DEG per cell type within a comparison (Fig. 7B) and per comparison within a cell type (Fig. 7C); matrix of percentage overlap between all cell type × comparison sets, up and down separately (Supplementary Fig. 9)
- Parameters:
  - denominator for the overlap percentage in Supplementary Fig. 9 = UNSPECIFIED (the matrix is asymmetric, so it is the share of one set found in the other)
  - no statistical test of overlap is reported
- Model / reference: none
- Seed: not applicable
- Note: described only in the Results and legends; there is no Methods text.

### Step 13: AD GWAS risk-locus genes among DEGs `[paper-only]`
- Tool: look-up and plot (implementation UNSPECIFIED)
- Figure: Fig. 8
- Path: trunk
- Input: DEG sets from step 11; the 25 risk loci of Kunkle et al. (2019), a meta-analysis of clinically diagnosed late-onset AD in 94,437 individuals
- Output: tile plot of which locus genes are DEGs, by cell type, comparison and direction
- Parameters:
  - gene assigned to each locus = UNSPECIFIED (the figure shows ADAM10, BIN1, CD2AP, CLU, IQCK, NYAP1, PICALM, PTK2B, SLC24A4, SORL1, ABCA7, ADAMTS1, FERMT2, WWOX, INPP5D and "SP1"; the Kunkle locus gene is SPI1, and SPI1 is not in Supplementary Table 5 whereas SP1 is, so the look-up appears to have used SP1)
  - DEG definition = as step 11
  - the paper calls this "correlating" the data with the loci; no correlation or enrichment statistic is reported
- Model / reference: Kunkle BW et al. (2019) Nat Genet 51:414–430, 25 risk loci from a meta-analysis of clinically diagnosed late-onset AD
- Seed: not applicable
- Note: described only in the Results, Discussion and legend.

### Step 14: Over-representation analysis `[paper-only]`
- Tool: WebGestaltR 0.4.4 (version source: paper §Functional enrichment of DEGs)
- Figure: Fig. 9 (via step 15); Supplementary Table 6 (journal file MOESM4)
- Path: trunk
- Input: up- and down-regulated DEG sets per cell type per comparison (step 11)
- Output: enriched GO Biological Process terms per gene set with FDR
- Parameters:
  - method = over-representation analysis (paper Results)
  - database = Gene Ontology Biological Process (paper); redundant or non-redundant version = UNSPECIFIED
  - minimum gene-set size = 10; maximum = 500 (paper: "a minimum gene overlap of 10, a maximum of 500 genes"; Supplementary Table 6 has overlaps as low as 2, so the 10 is the set-size bound, not a minimum overlap)
  - multiple testing = Benjamini-Hochberg; significance FDR < 0.05 (paper)
  - reference (background) gene list = UNSPECIFIED
  - gene identifier type = UNSPECIFIED
  - number of gene sets = "14 gene sets per pairwise comparison" (paper), whereas six cell types × two directions gives 12 and Supplementary Table 6 contains 6, 9 and 7 cell type × direction sets with at least one significant term
- Model / reference: Gene Ontology Biological Process as distributed with WebGestaltR 0.4.4; release date UNSPECIFIED. The Methods cite WebGestaltR as reference [47] (Liao et al. 2019); the Results cite "[69]", which is ggplot2 (citation numbering slip).
- Seed: not applicable
- Discrepancy: the "14 gene sets" statement implies seven cell types, but differential expression was run for six. Supplementary Table 6 contains no vascular rows.

### Step 15: GO term reduction and display `[paper-only]`
- Tool: rrvgo, version UNSPECIFIED (Sayols 2020); org.Hs.eg.db, version UNSPECIFIED; ggplot2
- Figure: Fig. 9; Supplementary Table 6 (parentGo, parentTerm, score, termUniqueness, termDispensability columns)
- Path: trunk
- Input: significant GO BP terms and their FDR values from step 14
- Output: each child term assigned to a parent term; heat map of parent terms by cell type, comparison and direction
- Parameters:
  - `calculateSimMatrix()` method = "Wang", ontology = BP, orgdb = org.Hs.eg.db (paper)
  - `reduceSimMatrix()` threshold = 0.7 (paper)
  - scores = FDR values taken from WebGestaltR (paper). In Supplementary Table 6 each GO id carries one score and one parent across all gene sets, and the score is an untransformed FDR, so the reduction appears to have been run once on the pooled terms (inferred from the table, not stated)
  - tile fill = −log10 FDR of the most significant child term under the parent (Fig. 9 legend)
  - which parent terms are shown in Fig. 9 (about 40 of 149 in the table) = UNSPECIFIED
- Model / reference: org.Hs.eg.db (Carlson 2019), version UNSPECIFIED
- Seed: not applicable

### Step 16: Enrichment of AD heritability
- Tool: LDSC (stratified LD score regression), version UNSPECIFIED (https://github.com/bulik/ldsc)
- Figure: Fig. 10; Supplementary Table 7 (journal file MOESM5)
- Path: trunk
- Input: 36 DEG sets (6 cell types × 2 directions × 3 comparisons) from step 11; AD GWAS summary statistics of Jansen et al. (2019)
- Output: per gene set: proportion of SNPs, proportion of heritability, enrichment, enrichment p-value, coefficient and z-score, adjusted p-value
- Parameters:
  - summary statistics converted with `munge_sumstats.py` (paper §Enrichment of heritability analysis); options UNSPECIFIED
  - annotation = one binary annotation per gene set, "default parameters"; SNPs mapped to genes with a dbSNP file in NCBI Build 37 coordinates (build 147, hg19) (paper)
  - window around genes = UNSPECIFIED (`code/VPA/Codes/LDSC_ANALYSIS.R:10`, written for another study, uses `make_annot.py --windowsize 100000`, i.e. 100 kb; not shown to apply here)
  - gene coordinate file and SNP (bim) files for the annotation = UNSPECIFIED (`LDSC_ANALYSIS.R:9,11`, another study, uses `ENSG_coord.txt` and the 1000 Genomes Phase 3 European plink files `1000G.EUR.QC.<chr>`; not shown to apply here)
  - LD scores = 1 cM window, restricted to HapMap3 SNPs (paper; the same in `LDSC_ANALYSIS.R:26–27,30` `--ld-wind-cm 1 --thin-annot --print-snps hm.<chr>.snp`); reference panel for LD = UNSPECIFIED in the paper (`LDSC_ANALYSIS.R:25`, another study, uses 1000 Genomes Phase 3 European; not shown to apply here)
  - model = each gene-set annotation together with the "full baseline model" from the LDSC site (paper); baseline version (number of annotations) = UNSPECIFIED (`LDSC_ANALYSIS.R:42`, another study, uses `--ref-ld-chr <annot>,…/1000G_EUR_Phase3_baselineNEW/baseline.`; not shown to apply here)
  - regression weights = UNSPECIFIED (`LDSC_ANALYSIS.R:41`, another study, uses `weights_hm3_no_hla`; not shown to apply here)
  - overlapping-annotation handling, allele-frequency files, coefficient output = UNSPECIFIED (`LDSC_ANALYSIS.R:43–46`, another study, uses `--overlap-annot`, `--frqfile-chr …/1000G_Phase3_frq/1000G.EUR.QC.`, `--print-coefficients`; not shown to apply here). Supplementary Table 7 has Coefficient and Prop._h2 columns, which LDSC writes when `--overlap-annot` and `--print-coefficients` are set
  - statistic reported = enrichment p-value (Fig. 10 x-axis "Enrichment_p"); the paper says annotations with significant positive enrichment were "tested using a one-tailed test"
  - multiple-testing adjustment = the legend says "Bonferroni significance threshold (p-values adjusted for the number of cell types tested; FDR < 0.05)". The "FDR" column of Supplementary Table 7 equals the enrichment p-value multiplied by 18, 17, 16 … in rank order within each direction, i.e. a Holm step-down adjustment over the 18 gene sets of one direction (inferred from the table, not stated)
  - significance = adjusted value < 0.05
- Model / reference: Jansen IE et al. (2019) Nat Genet 51:404–413 (AD and AD-by-proxy GWAS); 1000 Genomes Phase 3 European reference; HapMap3 SNP list
- Seed: not applicable
- Paper vs code: paper AD GWAS of Jansen et al. (2019) [37], SNPs mapped to genes with a dbSNP file in NCBI Build 37 coordinates (build 147, hg19), no gene window stated (Methods §Enrichment of heritability analysis); code `--h2` on `SavageJansen_2018.sumstats.gz` (`code/VPA/Codes/LDSC_ANALYSIS.R:40`) with annotations built by `make_annot.py` from `ENSG_coord.txt` with a 100 kb window and 1000 Genomes Phase 3 European plink files (`LDSC_ANALYSIS.R:7–12`), weights `weights_hm3_no_hla` (`:41`) and baseline `1000G_EUR_Phase3_baselineNEW` (`:42`); published figures/tables follow paper for the GWAS (the Methods and Fig. 10 cite Jansen 2019, and the script's gene-set file `TB2022.All.E.vs.All.N…` belongs to another project), undeterminable for the SNP-to-gene mapping and reference files. Marking: rubric P16 gives Jansen 2019 full marks and passes other large European AD GWAS, so the script's GWAS (judging by the file name, probably the 2018 preprint of the same meta-analysis) passes; rubric P17 expects no value and scores only that the agent states its window and panel; either side scores full pending the user's decision.
- Discrepancy (other): the linked script was written for another study, so it documents the set-up, not this run; for the window and reference files only the script gives values, and they are not carried onto this step (section D, Traceability).

### Step 17: Pseudotime ordering of astrocyte nuclei `[paper-only]`
- Tool: Monocle 3 (paper Results: "Using Monocle 3"; Methods cite Cao et al. 2019), version UNSPECIFIED
- Figure: Supplementary Fig. 10A (dot plot of mean expression and fraction expressing, by group), Supplementary Fig. 10B (expression against pseudotime, nuclei coloured by group)
- Path: trunk (see section D, Traceability)
- Input: astrocyte nuclei from all three groups (GSE293791); 4,823 astrocyte nuclei in total
- Output: a pseudotime value per astrocyte nucleus; expression trends of marker genes along pseudotime
- Parameters:
  - cell subset = astrocytes only (paper Results)
  - ordering = "semi-supervised", aligned with tau load; Double-Negative nuclei are the baseline reference (root) and pseudotime is assigned to the remaining nuclei (paper §Single-nucleus trajectory)
  - how the root was chosen within the Double-Negative nuclei = UNSPECIFIED
  - pre-processing, number of dimensions, reduction method, batch alignment, partitioning, `learn_graph` settings = UNSPECIFIED
  - genes displayed = Supplementary Fig. 10A: STAT3, S100B, SOX9, THBS1, LCN2, CHI3L1, C3, HSPB1, CRYAB, TSPO, MAOB, FABP7, VIM, SYNM, NES, GFAP; Supplementary Fig. 10B: C3, CHI3L1, FABP7, GFAP, MAOB, NES, SOX9, STAT3, SYNM, TSPO, VIM
  - source of the reactive-astrocyte marker list = UNSPECIFIED (the text cites Li et al. 2019 and Oksanen et al. 2019 for reactive astrocytes)
  - test for change along pseudotime = UNSPECIFIED (the text says the markers "displayed significant alterations"; no statistic, test or p-value is given)
- Model / reference: none stated
- Seed: UNSPECIFIED

## C. Results and conclusions

| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | Nuclei retained after processing | 52,008 nuclei from 16 donors; 993 to 6,377 per donor. Double-Negative 19,926. Intermediate and Double-Positive: 12,452 and 19,630 as printed in the "total" rows of Supplementary Table 4a, but 16,035 and 16,047 by summing the donor rows under the Table 1b grouping (the printed totals correspond to PDC7 and PDC59 exchanged; see step 10). The main text gives only the overall total | 2–4, 10 |
| R2 | Genes detected | 17,483 genes expressed across all samples (detected in at least 5 nuclei); mean 1,923 genes per nucleus | 3, 10 |
| R3 | Seven major cell classes identified | Excitatory neurons 18,492; oligodendrocytes 18,267; astrocytes 4,823; microglia 3,671; inhibitory neurons 3,670; OPC 2,535; vascular 550 (sum 52,008) | 7–10 |
| R4 | Composition by group (pooled nuclei, %; Supplementary Table 4a) | Double-Negative: Exc 37.55, Oligo 31.29, Micro 8.85, Inh 8.23, Astro 7.84, OPC 4.92, Vasc 1.32. As printed ("ratio" rows, PDC7 and PDC59 exchanged): Intermediate: Oligo 35.97, Exc 32.33, Astro 12.15, OPC 7.17, Inh 6.63, Micro 5.16, Vasc 0.59; Double-Positive: Oligo 38.48, Exc 35.58, Astro 8.90, Micro 6.45, Inh 6.14, OPC 3.37, Vasc 1.09. Recomputed from the donor rows under the Table 1b grouping: Intermediate: Oligo 38.60, Exc 32.98, Astro 11.14, Inh 6.04, Micro 5.28, OPC 4.98, Vasc 0.97; Double-Positive: Oligo 36.41, Exc 35.66, Astro 9.19, Inh 6.62, Micro 6.61, OPC 4.70, Vasc 0.81. No test of difference reported | 10 |
| R5 | Expressed genes per cell type (Supplementary Table 4b) | Excitatory 17,422; inhibitory 17,049; oligodendrocytes 16,973; astrocytes 16,915; microglia 16,334; OPC 16,318; vascular 14,856 | 10 |
| R6 | Number of DEGs per cell type, in the order DN vs DP / DN vs Int / Int vs DP (Fig. 7A) | Excitatory 6,769 / 4,674 / 963; inhibitory 71 / 761 / 318; astrocytes 716 / 1,339 / 347; microglia 58 / 368 / 41; oligodendrocytes 969 / 1,679 / 807; OPC 14 / 350 / 235 | 11 |
| R7 | Direction of DEGs: most are higher in the group with more tau pathology | Excitatory, DN vs DP: 6,128 up, 641 down. Excitatory, DN vs Int: 4,122 up, 552 down. Astrocytes, DN vs DP: 570 up, 146 down. Astrocytes, DN vs Int: 1,008 up, 331 down. Oligodendrocytes, DN vs Int: 1,542 up, 137 down ("up" = higher in the second-named group) | 11 |
| R8 | Fewest DEGs between the two tau-PLA-positive groups | Int vs DP has fewer DEGs than DN vs Int in all six cell types, and fewer than DN vs DP in excitatory neurons, astrocytes, microglia and oligodendrocytes (not in inhibitory neurons or OPC: 318 vs 71 and 235 vs 14). Unique DEGs per comparison: 7,365 (DN vs DP), 6,348 (DN vs Int), 2,110 (Int vs DP) | 11, 12 |
| R9 | Unique up- and down-regulated genes (Fig. 7B, 7C labels; equal to unique gene counts in Supplementary Table 5) | By comparison, up: 6,716 / 5,478 / 1,313; down: 870 / 1,345 / 909. By cell type, up: excitatory 9,040, oligodendrocytes 2,630, astrocytes 1,487, inhibitory 628, OPC 351, microglia 238; down: 1,481, 421, 637, 495, 236, 219 | 12 |
| R10 | Shared DEGs between DN vs Int and DN vs DP within a cell type (computed here from Supplementary Table 5; the paper shows this only as Fig. 7C and Supplementary Fig. 9) | Excitatory 2,243 shared, 1,523 in the same direction; oligodendrocytes 349 (305); astrocytes 284 (221); inhibitory 23 (10); microglia 10 (8); OPC 2 (0) | 12 |
| R11 | Neurodegeneration genes differentially expressed in Intermediate vs Double-Negative | Discussion names APP, LRRK2, PINK1, SNCA, MAPT, PSEN1, PSEN2, PARK7, "most" not DE between Intermediate and Double-Positive. In Supplementary Table 5, DN vs Int: APP down (excitatory, inhibitory, oligodendrocytes); MAPT down (excitatory), up (oligodendrocytes); PSEN1 up (excitatory, oligodendrocytes); LRRK2 up (excitatory); PINK1 up (astrocytes, oligodendrocytes); SNCA down (excitatory); PARK7 mixed. PSEN2 appears only in DN vs DP (excitatory, up) | 11 |
| R12 | AD GWAS locus genes among DEGs (Fig. 8) | DN vs DP: ADAM10, BIN1, CD2AP, CLU, IQCK, NYAP1, PICALM, PTK2B, SORL1 up in excitatory neurons; SLC24A4 up in astrocytes; BIN1 up and PICALM down in oligodendrocytes; SORL1 down in microglia. DN vs Int: ABCA7, ADAM10, CD2AP, IQCK, SLC24A4, SP1, WWOX up and SORL1 down in excitatory neurons; ABCA7, ADAMTS1, PTK2B up and CLU, PICALM, SLC24A4 down in astrocytes; PICALM down and WWOX up in inhibitory neurons; ADAM10 and WWOX up in oligodendrocytes; FERMT2 up and SORL1 down in microglia. Int vs DP: only ADAM10, ADAMTS1, BIN1, INPP5D, PTK2B. Most locus-gene DEGs are in excitatory neurons and astrocytes in the two comparisons against Double-Negative | 13 |
| R13 | Enriched GO BP child terms per comparison | 472 (DN vs DP), 594 (DN vs Int), 162 (Int vs DP); these equal the numbers of distinct GO ids per comparison in Supplementary Table 6 (934 distinct ids overall). The table has 1,487 rows (501 / 790 / 196 term × cell type × direction rows) under 149 parent terms | 14, 15 |
| R14 | Processes shared between DN vs DP and DN vs Int | Regulation of mRNA stability; regulation of mRNA 3′-end processing; protein N-linked glycosylation; protein import into mitochondrial matrix; establishment of protein localisation to telomere; establishment of protein localisation to plasma membrane; clathrin-dependent endocytosis. In DN vs DP driven mainly by up-regulated genes in excitatory neurons and oligodendrocytes; in DN vs Int by up-regulated genes in astrocytes and OPC (and down-regulated in OPC). Few parent terms for Int vs DP | 14, 15 |
| R15 | AD heritability enrichment in DEG sets (Supplementary Table 7; adjusted p) | DN vs DP: down-regulated genes in excitatory neurons, 6.08E−05 (enrichment 1.82, p 3.4E−06). DN vs Int: up-regulated genes in oligodendrocytes, 1.76E−03 (enrichment 1.39) and in astrocytes, 2.25E−03 (enrichment 1.46). Int vs DP: up-regulated genes in oligodendrocytes, 1.15E−02 (enrichment 1.61). No other of the 36 sets below 0.05; no microglial, inhibitory or OPC set significant | 16 |
| R16 | Reactive-astrocyte genes along astrocyte pseudotime | C3, CHI3L1, FABP7 and GFAP reported as changing along the Double-Negative → Intermediate → Double-Positive trajectory; higher expression of reactive (A1) astrocyte markers in the two tau-PLA-positive groups (Supplementary Fig. 10). No statistics given. In Supplementary Table 5, GFAP is up in astrocytes in DN vs Int and DN vs DP; CHI3L1 is up in astrocytes in both | 17, 11 |
| R17 | Read mapping and sequencing quality "high" (Results; Supplementary Table 3, Cell Ranger metrics for 15 of the 16 libraries, PDC5 absent) | Per library: 227 to 269 million reads; valid barcodes 94.4 to 98.1 %; Q30 in RNA read 93.2 to 94.3 %; reads mapped to genome 78.0 to 93.3 %; mapped confidently to transcriptome 38.4 to 62.4 %; sequencing saturation 53.3 to 95.7 %; fraction of reads in cells 57.2 to 90.6 %; Cell Ranger estimated cells 696 to 5,497 (sum 41,741); median genes per cell 395 to 2,614; median UMI per cell 1,331 to 6,178; total genes detected 15,948 to 17,982. No threshold for "high" is given | 1 |
| C1 | Tissue with tau multimers but without significant tangles already shows substantial, cell type-specific expression change relative to tissue with neither | DN vs Int DEG counts (R6): thousands in excitatory neurons, over a thousand in astrocytes and oligodendrocytes | 11 |
| C2 | The two tau-PLA-positive groups are transcriptionally similar to each other; the multimer-only state overlaps with the tangle-bearing state | Fewest DEGs and fewest enriched terms in Int vs DP (R8, R13); shared pathways between the two comparisons against Double-Negative (R14) | 11, 12, 14, 15 |
| C3 | DEGs associated with early tau pathology are enriched for AD heritability in excitatory neurons, astrocytes and oligodendrocytes, not in microglia | R15. The abstract says the enrichment is in up-regulated genes in all three cell types; the Results and Supplementary Table 7 give down-regulated genes for excitatory neurons | 16 |
| C4 | Astrocytes are involved early: overlapping pathways in DN vs Int are mostly up-regulated in astrocytes, and reactive-astrocyte marker expression rises with tau pathology progression | R14, R16. GFAP immunohistochemistry (wet-lab) found no significant difference in GFAP % area between groups in grey or white matter, which the authors read as transcriptional change preceding morphological change | 14, 15, 17 |
| C5 | Overall: seeding-competent tau multimerisation is an early event that may initiate AD-type tau pathology before tangles; group stratification by large aggregates alone is insufficient for transcriptomic studies | Rests on C1–C4 together with the wet-lab seeding assays: Intermediate and Double-Positive homogenates both showed high seeding activity in RT-QuIC and in biosensor cells, Double-Negative did not | 11–17 |

## D. Provenance

- PDF pages for methods: main PDF p. 6 (nuclei isolation and snRNA-seq; quality control), p. 7 (doublets; integration and cell-type identification; differential expression; functional enrichment; start of heritability), p. 8 (heritability; trajectory; code and data availability). Results for the sequencing analysis: pp. 13, 15–17. Figures: Fig. 7 p. 18, Fig. 8 and Fig. 9 p. 20, Fig. 10 p. 21. Supplement PDF: Supplementary Fig. 2 (p. 3), Fig. 8 (p. 9), Figs 9 and 10 (p. 10).
- Traceability:
  - There are no "(Methods)" or "Supplementary Note" pointers to resolve; the supplement PDF holds figures and legends only, with no methods text. Supplementary Fig. 2 is a three-box overview and adds no parameter.
  - Step 17 (pseudotime), classification: its only display is Supplementary Fig. 10, which by the letter of the rule would make it a branch. It is recorded as trunk because it is a primary analysis with its own Methods subsection, its own Results subsection and a sentence in the abstract, and conclusion C4 rests on it; it is not a validation, sensitivity run or replication. A marker who prefers the strict rule should treat rubric rows T12, P19, R11 and C4 as branch rows.
  - Step 16 (LDSC), parameters taken from `code/VPA/Codes/LDSC_ANALYSIS.R`: gene window 100 kb, reference files, regression weights, `--overlap-annot`, `--print-coefficients`. Pointer chain: paper "All scripts used in this study can be found in GitHub" → `tauPLA/README.md` "Genetic Enrichment and Association … The steps can be found here" → VPA script lines 1–50. The script was written for another study (different summary statistics, `SavageJansen_2018.sumstats.gz`, and a different gene-set file), and neither the Results subsection "Enrichment of heritability analysis" nor the Fig. 10 legend points at it. Its values were therefore taken off the trunk record at review; there is no branch step for them to move to, so each is kept in brackets beside an UNSPECIFIED trunk value. Moves (step, parameter, value, source, now belongs to, reason): step 16, gene window, 100 kb, `LDSC_ANALYSIS.R:10`, no branch, other study's run; step 16, gene coordinate and bim files, `ENSG_coord.txt` and 1000G Phase 3 EUR plink, `LDSC_ANALYSIS.R:9,11`, no branch, same reason; step 16, LD reference panel, 1000G Phase 3 EUR, `LDSC_ANALYSIS.R:25`, no branch, same reason; step 16, baseline directory, `1000G_EUR_Phase3_baselineNEW`, `LDSC_ANALYSIS.R:42`, no branch, same reason; step 16, regression weights, `weights_hm3_no_hla`, `LDSC_ANALYSIS.R:41`, no branch, same reason; step 16, `--overlap-annot`, `--frqfile-chr`, `--print-coefficients`, `LDSC_ANALYSIS.R:43–46`, no branch, same reason. The 1 cM window and the HapMap3 restriction stay on the trunk because the Methods text states them.
  - Supplement-sourced trunk values checked for a pointer: step 10 grouping and totals (Results → Supplementary Table 4a), step 11 direction convention, FDR method and tested-gene count (Fig. 7 legend → Supplementary Table 5), step 15 pooled reduction (Fig. 9 legend → Supplementary Table 6), step 16 Holm-type adjustment (Fig. 10 legend → Supplementary Table 7), step 1 intronic-read evidence (Results → Supplementary Table 3). Each is reached from the trunk panel or Results sentence of its own step and stays.
  - Steps 12 and 13 have no Methods text; their content comes from the Results, the Fig. 7 and Fig. 8 legends and the supplementary tables.
  - Values described as "inferred from the table" (the Holm-type adjustment in step 16, the pooled rrvgo run in step 15, the SP1 look-up in step 13, the direction convention, Benjamini-Hochberg adjustment and 17,483-gene test universe in step 11) were derived here from the journal's supplementary tables and are not statements by the authors.
- Least certain trunk parameters: (1) the reference annotation in step 1 (paper: Ensembl 93; code: a custom pre-mRNA reference labelled ens99; deposit: about 20.6k genes); (2) the form of the MAST model in step 11, in particular how individual ID was included alongside group, age and sex; (3) the LDSC gene window and reference files in step 16, for which the only values come from another study's script and are recorded as UNSPECIFIED. Also uncertain, though not a parameter: the group membership of PDC7 and PDC59 in steps 11 to 17 (see step 10).
- Supplementary files read: `401_2025_2869_MOESM1_ESM.pdf` (Supplementary Figs 1–11, as `supplement.md` and page images of pp. 3 and 10); `401_2025_2869_MOESM2_ESM.xlsx` (Supplementary Tables 1a, 1b, 2, 3, 4a, 4b); `401_2025_2869_MOESM3_ESM.xls` (Supplementary Table 5, DEGs, 20,479 rows); `401_2025_2869_MOESM4_ESM.csv` (Supplementary Table 6, GO terms, 1,487 rows); `401_2025_2869_MOESM5_ESM.xls` (Supplementary Table 7, LDSC, 36 rows). The journal files are not labelled with table numbers; the mapping to Tables 5–7 is by content.
- Code files read: `code/tauPLA/README.md` (section list; DE threshold statement; link to the VPA LDSC script); `code/tauPLA/Codes/Mapping_Count_Generation.R` (Cell Ranger and CellBender commands); `code/VPA/Codes/LDSC_ANALYSIS.R` (LDSC annotation, LD score and heritability commands, another study); `code/VPA/README.md` (to establish what study the repository belongs to).
- Could not open or resolve:
  - No code exists for steps 3 to 15 and 17.
  - `data/GSE293791/background.md`, the per-series description the data readme links to, was not available; the deposit description rests on the one-line readme entry.
  - Supplementary Table 4a: the Intermediate and Double-Positive "total" and "ratio" rows do not equal the sums of the donor rows above them; they match an exchange of PDC7 and PDC59 between the two groups (step 10). Whether the differential expression, enrichment, heritability and pseudotime steps used the Table 1b grouping or the exchanged one cannot be decided from the files available. Supplementary Table 5 holds no per-donor information.
  - Supplementary Table 3 lists 15 libraries; PDC5 is missing, although PDC5 contributes 6,377 nuclei in Supplementary Table 4a.
  - Supplementary Table 3's Cell Ranger "estimated number of cells" (696 to 5,497 per library, about 41,700 over 15 libraries) is lower than the final nuclei count for several donors (for example C041: 1,777 estimated, 2,463 final), because nuclei were called by CellBender from the raw matrix, not by Cell Ranger.
  - The Results sentence that no down-regulated genes appear among enriched pathways for DN vs DP and Int vs DP does not match Supplementary Table 6, which has 68 and 123 down-regulated rows for those comparisons. The direction labels in Supplementary Table 6 for excitatory neurons in DN vs Int (480 down-regulated rows, 5 up-regulated) also sit oddly with the DEG counts (4,122 up, 552 down). Left unresolved.
  - The typeset confidence-interval formula for the group thresholds (wet-lab, main PDF p. 11) did not convert and was patched by hand in `paper.md`.
