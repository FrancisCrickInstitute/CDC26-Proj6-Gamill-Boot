# Ground truth: An IL1RL1 variant, soluble ST2 and microglia in Alzheimer's disease prefrontal cortex

Source: Jiang Y., Zhou X., Wong H.Y. et al. An IL1RL1 genetic variant lowers soluble ST2 levels and the risk effects of APOE-ε4 in female patients with Alzheimer's disease. Nature Aging 2, 616–634 (2022). DOI 10.1038/s43587-022-00241-9.

Code: https://github.com/yjiangah/sST2-in-AD at 08b712bf23ceb7ddcc5171aa35d80d4e1b65515d (default branch HEAD on 2026-11-11; the paper does not pin a commit).

**Scope.** The trunk is the paper's analysis of the GSE157827 single-nucleus RNA-seq data, which Lau et al. 2020 (PNAS) generated from 21 UKBBN prefrontal cortices. That analysis gives Fig. 3b–d, Fig. 6e–g and Extended Data Fig. 8. Steps 15–22 record the paper's other computational analyses as context. Each uses data under another accession, or data that are not public, and none feeds the snRNA-seq trunk.

**Code status.** The one snRNA-seq script (`code/sST2-in-AD/4_Brain_snRNAseq_analysis.R`) is a template and does not reproduce the figures as written:
- It loads three example samples (`ID1`–`ID3`), not 21.
- It refers to an undefined object `my_data` at line 145.
- Its genotype tests read per-donor summary tables (`*_per_ID.txt`) that are built outside the repository.

The scales in the figures (169,496 nuclei from 21 individuals in Fig. 3b) match the data generators' published processing (Lau et al. 2020), not the script's QC. The paper's Methods also say quantification and cell-type identification followed ref. 44 (Lau et al. 2020). Paper-versus-code discrepancies are flagged step by step.

## A. Workflow (decision level)

0. Input: FASTQ files of the 21 UKBBN prefrontal-cortex snRNA-seq libraries (10x 3′ v3), realigned by the authors. In the deposit layer an agent receives, this corresponds to the GEO GSE157827 per-donor filtered count matrices, which are cell-called and aligned to the standard GRCh38 pre-mRNA reference by Lau et al. 2020. — state: raw reads, then cell-called matrices. Produced by the authors (realignment) and the data generators (deposit). Per-donor rs1921622 genotypes are not public, so the genotype-stratified steps cannot be repeated from the deposit. {trunk}
1. [upstream] Build a modified GRCh38 pre-mRNA reference. The *IL1RL1* gene in the GTF is split into three features: sST2-specific, ST2L-specific and an overlap region. Done with Cell Ranger mkref 3.0.1. The choice that mattered: isoform-resolved counting of *IL1RL1*. {trunk}
2. [upstream] Realign each library's FASTQs to the modified reference with Cell Ranger count 3.0.1. {trunk}
3. [code-only] Remove ambient RNA per sample with SoupX (`autoEstCont`, `adjustCounts`). [paper≠code] {trunk}
4. Build per-sample objects and apply nucleus/gene QC in Seurat 3.0. Paper: QC as in Lau 2020 (ref. 44). Code: genes in ≥ 5 cells, nuclei with > 200 genes and < 10 % mitochondrial reads. The 21 samples are then merged. [paper≠code] {trunk}
5. Normalise, select 2,000 variable genes (vst), scale all genes and run PCA, in Seurat 3.0. The code merges samples without integration; Lau 2020 used anchor-based integration. [paper≠code] {trunk}
6. Build a nearest-neighbour graph and cluster on PCs 1–20 (resolution 0.1), then UMAP on PCs 1–20, in Seurat 3.0. {trunk}
7. Annotate clusters to 7 major types (Excit, Inhib, Astro, Micro, Endo, Oligo, OPC) from marker-gene feature plots; manual. Gives Fig. 3b. {trunk}
8. Localise sST2 expression across cell types: sST2 feature and *CLDN5*, by cell type. Seurat FeaturePlot. Gives Fig. 3b,c. [paper≠code] {trunk}
9. Subset endothelial cells. Summarise per donor: mean sST2 (and *CLDN5*) expression in expressing cells, and the proportion of endothelial cells expressing sST2 (and *CLDN5*). Seurat plus an external aggregation. {trunk}
10. Test genotype against the per-donor endothelial sST2 summaries with a linear regression (R `lm`) adjusted for AD diagnosis, age, sex and PMD. The unit is the donor. Gives Fig. 3c,d. [paper≠code] {trunk}
10b. Draw the endothelial dot plot: per genotype group, colour = mean sST2/*CLDN5* expression, size = proportion of expressing endothelial cells. R/ggplot2 3.2.1. Gives Fig. 3d. {trunk}
11. Subset microglia and keep genes detected (count > 0) in more than 1 % of microglia. Seurat/R. {trunk}
12. Summarise each retained microglial gene per donor, then run a per-gene linear regression (R `lm`) of the per-donor summary on rs1921622 genotype. The covariates are AD diagnosis, age, sex and PMD in the code; the Fig. 6 legend says age and PMD. The sample is *APOE*-ε4 carriers with AD: 8 individuals and 2,636 microglia. The paper calls them "female", but GSE157827 has only 2 female ε4 carriers with AD (see discrepancy). Multiple-testing correction across genes, with FDR < 0.05. Gives 1,639 genes (Fig. 6e). [paper≠code] {trunk}
13. GO enrichment of the up- and down-regulated gene sets separately, with DAVID. Gives Fig. 6f. {trunk}
14. Candidate gene readout by genotype: dot plot of expression level and proportion of expressing microglia for the activation genes (*CD74*, *APOE*, *TREM2*, *TMEM163*) and homeostatic genes (*SRGAP2*, *TMEM119*, *P2RY12*). R/ggplot2 3.2.1. Gives Fig. 6g. {trunk}
15. [branch-only] Per-gene effect of CSF sST2 level on microglial expression in the same individuals, correlated with the per-gene rs1921622 effects (R² = 0.860). Needs per-donor CSF sST2, which is not public. {branch: ED Fig. 8}
16. Context, not GSE157827. GTEx eQTL of rs1921622 on sST2 and ST2L transcripts across tissues: rank-based inverse normal transform (GenABEL `rntransform`), then `lm` adjusted for age, sex, RIN and 4 PCs. Data: dbGaP phs000424.v6.p1. {branch: Fig. 3a}
17. Context, not GSE157827. Plasma and CSF sST2 associations with AD and endophenotypes in Chinese_cohort_1 and UKBBN CSF: `lm` with covariates, FDR with `p.adjust(method="fdr")`. Data: not public. {branch: Fig. 1, ED Figs 2–4}
18. Context, not GSE157827. GWAS of plasma sST2 with PLINK 1.9 `--linear`; fine-mapping with CAVIAR 2.2; clumping; relaimpo variance partition. Data: not public. {branch: Fig. 2}
19. Context, not GSE157827. Meta-analysis of rs1921622 on AD risk: logistic regression per dataset, then METASOFT 2.0.0 RE2, then FDR. Data: dbGaP phs000168.v2.p2 and phs000372.v2.p1, ADNI, and Chinese cohorts (not public). {branch: Fig. 4c}
20. Context, not GSE157827. Two-sample Mendelian randomisation using the TwoSampleMR 0.5.6 IVW method, with 7 instruments per ancestry. {branch: Fig. 4a,b}
21. Context, not GSE157827. rs1921622 and endophenotypes: Cox regression (survival), `lm`, Wilcoxon (AIBL), and linear mixed model (AIBL longitudinal). {branch: Fig. 5, ED Figs 5–6}
22. Context, not GSE157827. rs1921622 and *APOE*-ε4 against IHC-quantified Aβ load and microglial Aβ coverage in UKBBN sections (`lm` adjusted for age and PMD). The quantification is wet-lab. {branch: Fig. 6a–d, ED Fig. 7}

Tags: `[upstream]` marks a step done before the code's input existed, by whoever produced that input. `[code-only]` marks a step in the code but not the paper, and `[paper-only]` the reverse. `[supplement-only]` marks a step described only in the supplement. `[branch-only]` marks a branch split out from a trunk step because its parameters differ. Every line ends with `{trunk}` or `{branch: <terminal figure>}`.

## B. Full parameter record

### Step 0: Input
- Loaded by: `code/sST2-in-AD/4_Brain_snRNAseq_analysis.R:13,18,23`, which calls `load10X("./IDn_snRNAseq/outs/")`. This loads a Cell Ranger `outs/` directory per sample, raw plus filtered, as SoupX requires.
- Object: one Cell Ranger output per donor, from the authors' realignment to the modified reference (steps 1–2).
- Already done to it:
  - nuclei isolation, 10x 3′ v3 libraries and NovaSeq sequencing, by Lau et al. 2020 (PNAS §Methods);
  - alignment and cell calling with Cell Ranger 3.0.1 default cell calling, done by the authors on their realignment (paper §Methods "We obtained the transcript levels of sST2 and ST2L …").
- GEO deposit layer: Lau et al. ran a separate original alignment to an unmodified GRCh38 pre-mRNA reference with Cell Ranger 3.0.1 default settings (Lau 2020 §Methods). It gave filtered matrices of 179,392 barcodes × 33,538 genes in total (data_readme.md). These matrices count *IL1RL1* as one gene.
- Not yet done to it: ambient correction, nucleus QC, normalisation, clustering, annotation, per-donor aggregation.
- Evidence: paper §Methods (the snRNA-seq paragraph after "Whole-genome sequencing …"); script lines 13–26; data_readme.md row for GSE157827; Lau 2020 §Methods (sibling `lau-2020-ad-pfc-snrnaseq/paper.md`).
- Donor genotypes: per-donor rs1921622 genotypes for the 21 GSE157827 donors are not public. They are not in GEO, not in the main paper, Extended Data, Supplementary Information, the five sheets of Supplementary Data (MOESM3 xlsx) or the Lau 2020 Datasets, and cannot be derived from the filtered count matrices. The code carries them only as placeholders (`ID1`–`ID3` labelled "SNP_carrier"/"SNP_noncarrier", code:16, 21, 26) and in per-donor tables (`*_per_ID.txt`) that are not in the repository. Supplementary Data 1 (Tab1_UKBBN_Demographic) lists 11 healthy controls and 102 AD donors under different IDs; only three of the nine snRNA-seq controls match any of its rows, so it cannot be the full source of the snRNA-seq genotypes. The published genotype analyses (steps 8 split, 10, 10b, 12–15) therefore cannot be repeated from GSE157827; section C keeps the paper's reported results as the record.

### Step 1: Modified reference [upstream]
- Tool: Cell Ranger 3.0.1, `mkref` (version source: paper §Methods and Reporting Summary)
- Figure: none (feeds step 2)
- Path: trunk
- Input: the original GRCh38/hg38 pre-mRNA GTF and FASTA
- Output: a reference in which *IL1RL1* (chr2:102,311,563–102,352,037) is replaced by three features:
  - sST2-specific: chr2:102,343,416–102,346,100
  - ST2L-specific: chr2:102,311,563–102,337,147 and 102,346,101–102,352,037
  - overlap: chr2:102,337,148–102,343,415
- Parameters:
  - region coordinates as above (paper §Methods)
  - feature name of the sST2 feature = `SOLUBLEST2` (code:107,115)
  - names of the other two features = UNSPECIFIED
  - Ensembl/GENCODE annotation release of the base GTF = UNSPECIFIED
- Model / reference: GRCh38/hg38 pre-mRNA (paper §Methods; Data availability points to the UCSC hg38 download)
- Seed: not applicable
- Tag: [upstream]. The paper describes this step and the code never performs it, but the code's input (step 0, `load10X` of per-sample `outs/`) is already past it: the code reads a `SOLUBLEST2` feature (code:107,115), which exists only in the modified reference. Done by the authors before the script's input existed; not a paper/code disagreement.
- Note: not reproducible from the GEO matrices, which hold no reads. An agent holding only the deposit can analyse *IL1RL1* only at gene level.

### Step 2: Realignment [upstream]
- Tool: Cell Ranger 3.0.1, `count` (paper §Methods)
- Figure: none (feeds steps 3–4)
- Path: trunk
- Input: FASTQs of 21 libraries (Lau 2020)
- Output: per-sample `outs/` directories
- Parameters: expected or forced cells = UNSPECIFIED; chemistry = UNSPECIFIED; all other options = UNSPECIFIED. Lau 2020 used "default settings" for the original alignment, but the paper does not say which settings the realignment used.
- Seed: UNSPECIFIED
- Tag: [upstream]. As for step 1, the script starts from the `outs/` directories this step produced (code:13,18,23).

### Step 3: Ambient RNA removal [code-only]
- Tool: SoupX, version UNSPECIFIED (code:8, 14–15)
- Figure: none (feeds step 4)
- Path: trunk
- Input: Cell Ranger `outs/` (raw and filtered matrices plus clusters)
- Output: corrected count matrix per sample
- Parameters: `autoEstCont(sc)` with no arguments and `adjustCounts(sc)` with no arguments (code:14–15). Contamination fraction is estimated automatically; values = UNSPECIFIED.
- Seed: UNSPECIFIED
- Paper vs code: paper no ambient-RNA correction (Methods snRNA-seq paragraph, paper.md line 283, and Lau 2020 Methods, to which it defers, mention none); code SoupX `autoEstCont` and `adjustCounts` per sample (4_Brain_snRNAseq_analysis.R:8, 14–15, 19–20, 24–25); published figures/tables follow undeterminable (the Fig. 3b total of 169,496 equals the Lau 2020 post-QC total, which involved no SoupX, but no Source Data exist to confirm). Marking: rubric T2 passes any ambient-correction approach or a justified decision not to correct, and scores SoupX full; either side scores full pending the user's decision.
- Note: SoupX needs raw droplet matrices, which the GEO deposit does not include (filtered only), so the code side cannot be repeated exactly from GSE157827.

### Step 4: Object creation and nucleus QC
- Tool: Seurat 3.0 (version source: paper §Methods, Reporting Summary); R 3.6.2 (Reporting Summary)
- Figure: none (feeds step 5)
- Path: trunk
- Input: per-sample corrected counts
- Output: merged Seurat object
- Parameters, as in the code:
  - `CreateSeuratObject(min.cells = 5, min.features = 200)` (code:16)
  - `percent.mt` from pattern `^MT-` (code:37)
  - `subset(nFeature_RNA > 200 & percent.mt < 10)` (code:38)
  - `merge(..., add.cell.ids = ...)` (code:31)
  - donors labelled by carrier status in `project` ("SNP_carrier"/"SNP_noncarrier") (code:16, 21, 26)
- Parameters, as in the paper: "quality-control step … using Seurat (v3.0)⁴⁴", which defers to Lau 2020. Lau 2020 removed nuclei with ≤ 200 genes, ≥ 20,000 UMIs or ≥ 20 % mitochondrial reads, giving 169,496 nuclei × 29,171 genes.
- Paper vs code: paper QC "as ref. 44" (Methods, paper.md line 283), i.e. Lau 2020: remove nuclei with ≤ 200 genes, ≥ 20,000 UMIs or ≥ 20 % mitochondrial reads; code genes in ≥ 5 cells, nuclei with > 200 genes and < 10 % mitochondrial reads, no UMI cap (4_Brain_snRNAseq_analysis.R:16, 37–38); published figures/tables follow paper (Fig. 3b legend n = 169,496 nuclei, exactly the Lau 2020 post-QC total). Marking: rubric P1 accepts either set or justified thresholds of similar stringency; R1 expects about 169,500 nuclei (the paper side) within ±20 %; either side scores full pending the user's decision.
- Doublet removal: none in the code or the paper. UNSPECIFIED.
- Seed: not applicable

### Step 5: Normalisation, variable genes, scaling and PCA
- Tool: Seurat 3.0 (version source: paper §Methods, Reporting Summary)
- Figure: none (feeds step 6)
- Path: trunk
- Input: merged, QC-filtered Seurat object (step 4)
- Output: object with normalised and scaled data, 2,000 variable genes and PCA embedding (saved as `RDS_brain_snRNAseq_beforecluster.rds`, code:49)
- Parameters:
  - `NormalizeData(data)` with no arguments (code:44), so normalisation method and scale factor = UNSPECIFIED (tool default is LogNormalize, scale.factor = 10,000)
  - `FindVariableFeatures(selection.method = "vst", nfeatures = 2000)` (code:45)
  - `ScaleData(features = all genes)` with no regression of covariates (code:47)
  - `RunPCA(features = VariableFeatures)` (code:48), number of PCs computed = UNSPECIFIED (tool default is npcs = 50)
  - batch correction or integration: none in the code
- Paper vs code: paper processing "as ref. 44" (Methods, paper.md line 283), i.e. Lau 2020: per-sample vst with 1,000 features, `FindIntegrationAnchors` and `IntegrateData` with dims 1:20, then PCA with npcs = 50; code plain `merge` with no integration and 2,000 vst features (4_Brain_snRNAseq_analysis.R:31–33, 45); published figures/tables follow undeterminable (no Source Data; the 7-type labelling with OPCs in Fig. 3b differs from the 6-type Lau 2020 annotation, which suggests the authors re-clustered rather than reusing the Lau labels). Marking: rubric P2 accepts 1,000–3,000 variable genes and P3 accepts either integration choice or a justified alternative; either side scores full pending the user's decision.
- Seed: UNSPECIFIED (not set in code; RunPCA tool default is seed.use = 42)

### Step 6: Neighbours, clustering and UMAP
- Tool: Seurat 3.0 (version source: paper §Methods, Reporting Summary)
- Figure: Fig. 3b
- Path: trunk
- Input: PCA embedding (step 5)
- Parameters: `FindNeighbors(dims = 1:20)`, `FindClusters(resolution = 0.1)` and `RunUMAP(dims = 1:20)` (code:54–56). k, algorithm and UMAP settings = UNSPECIFIED (tool defaults are k.param = 20, algorithm = 1 (Louvain), n.neighbors = 30, min.dist = 0.3).
- Output: clusters 0–13, which is 14 clusters (code:91–96)
- Seed: UNSPECIFIED (not set in code; tool defaults are FindClusters random.seed = 0 and RunUMAP seed.use = 42)

### Step 7: Cell-type annotation
- Tool: manual, from Seurat `FeaturePlot` and `RenameIdents` (code:60–96)
- Figure: Fig. 3b
- Path: trunk
- Markers inspected (code:65–85):
  - endothelial: *PRKCH*, *CLDN5*, *PDGFRB*, *SLC2A1*
  - oligodendrocyte: *CLDN11*, *OLIG2*, *PHLPP1*, *TF*
  - OPC: *VCAN*, *CSPG4*, *XYLT1*, *PTPRZ1*
  - astrocyte: *ATP1A2*, *PREX2*, *CTNNA2*, *AQP4*
  - microglia: *NAV3*, *MEF2A*, *ST6GAL1*, *PTPRC*
  - neurons: *SLC17A7*, *SATB2*, *GAD1*, *GAD2*, *GABRA1*, *SLC6A1*
- Cluster map (code:91–96):
  - Excit: 1, 6, 7, 9, 11, 13
  - Inhib: 3, 5, 10
  - Astro: 2
  - Micro: 8
  - Endo: 12
  - Oligo: 0
  - OPC: 4
- Input: clusters and UMAP (step 6)
- Output: 7 cell types (saved as `RDS_brain_snRNAseq_aftercluster_celltypes.rds`, code:98)
- Parameters: the marker sets and cluster map above (code:65–96); annotation rule (which marker pattern decides a label) = UNSPECIFIED (manual)
- Seed: not applicable
- Paper: "cell-type identification using Seurat (v3.0)⁴⁴"; Fig. 3b legend lists Excit, Inhibit, Astro, Mic, Endo, Oligo and OPCs for 169,496 cells from 21 individuals.

### Step 8: sST2 expression by cell type
- Tool: Seurat `FeaturePlot(features = "SOLUBLEST2", split.by = "orig.ident")` (code:107). `orig.ident` holds the `project` label set at object creation, "SNP_carrier" or "SNP_noncarrier" (code:16,21,26), so the split is by rs1921622 carrier status, not by donor.
- Figure: Fig. 3b,c
- Path: trunk
- Input: annotated object (step 7)
- Output: feature plots of the `SOLUBLEST2` feature (`UMAP_brain_snRNAseq_sST2.png`, code:106)
- Parameters: plotting only; `order = T`, `cols = c("grey","red")` (code:107). How the *CLDN5* panel and the three-group stratification were drawn = UNSPECIFIED.
- Genotype availability: the genotype split cannot be repeated from GSE157827, because per-donor rs1921622 genotypes are not public (step 0). The localisation by cell type can.
- Paper vs code: paper sST2 and *CLDN5* in endothelial cells "stratified by rs1921622 genotype", three groups G/G, G/A, A/A (Fig. 3c legend, paper.md line 124; figure text line 141); code `SOLUBLEST2` only, across all cells, split by two carrier groups held in `orig.ident` (4_Brain_snRNAseq_analysis.R:16, 21, 26, 107); published figures/tables follow paper (the panel shows three genotype groups and *CLDN5*, which code:107 cannot produce). Marking: no rubric row scores this plot; R2 scores only which cell type expresses the gene.
- Seed: not applicable

### Step 9: Endothelial per-donor summaries
- Tool: Seurat `subset(idents = "Endo")` (code:113). Per-cell `CLDN5` and `SOLUBLEST2` values are written out (code:115–117).
- Figure: Fig. 3c,d
- Path: trunk
- Input: annotated object (step 7)
- Output: a per-donor table with `Average_sST2_expression_in_POS_cells`, `sST2EC_proportion`, `Average_CLDN5_expression_in_POS_cells` and `CLDN5EC_proportion`, plus SNP, AD_diagnosis, AGE, SEX and PMD (column names from code:120–125)
- Parameters:
  - assay slot used for "expression" = UNSPECIFIED; the code writes `assays$RNA[...]`, which is the log-normalised data slot in Seurat 3
  - "positive" threshold = UNSPECIFIED (presumably > 0)
  - the aggregation itself is done outside the repository = UNSPECIFIED
- Seed: not applicable
- Note: the per-ID input file is not in the repository and not among the supplementary files supplied.

### Step 10: Endothelial genotype association
- Tool: R 3.6.2 `lm` (code:122–125)
- Figure: Fig. 3d
- Path: trunk
- Input: per-donor endothelial table (step 9; `Brain_snRNAseq_ECs_sST2_CLDN5_expression_proportion_per_ID.txt`, code:120)
- Model: `summary ~ SNP + AD_diagnosis + AGE + SEX + PMD`, one row per donor (code:122–125; paper §Methods "adjusting for age, sex, AD diagnosis and PMD")
- Parameters:
  - SNP coding (additive 0/1/2 or carrier 0/1) = UNSPECIFIED. The text compares "A allele carriers" with "noncarriers"; Fig. 3c,d plot G/G, G/A and A/A.
  - number of donors in the model = UNSPECIFIED (21 if genotypes exist for all)
  - multiple-testing correction = UNSPECIFIED; results report nominal P values (paper §Results, Fig. 3d)
  - significance level: "FDR < 0.05" for the per-cluster genotype association analysis (paper §Methods, snRNA-seq paragraph)
- Output: P < 0.01 (expression) and P < 0.05 (proportion) for sST2 in A carriers. Lower in both.
- Genotype availability: per-donor rs1921622 genotypes are not public (step 0), so this test cannot be repeated from GSE157827. The `SNP` column of the input table exists only in the authors' unpublished per-donor file.
- Seed: not applicable
- Paper vs code: paper significance at FDR < 0.05 for the per-cluster genotype association (Methods, paper.md line 283); code four `lm` fits with no multiple-testing correction (4_Brain_snRNAseq_analysis.R:122–125); published figures/tables follow code, probably (Results, paper.md line 70, and Fig. 3d give P < 0.01 and P < 0.05, not FDR; with four models it cannot be told whether these were corrected). Marking: rubric P12 accepts either nominal or corrected P, stated; either side scores full pending the user's decision.

### Step 10b: Endothelial dot plot by genotype
- Tool: R ggplot2 3.2.1 (version source: Reporting Summary; code:128–140)
- Figure: Fig. 3d
- Path: trunk
- Input: `Brain_snRNAseq_ECs_sST2_CLDN5_for_bubble_plot.txt` (code:130), built outside the repository; columns Genes, Genotype_order, Expression, Proportion
- Parameters:
  - x = genotype group (`factor(Genotype_order)`), y = gene; colour = Expression, size = Proportion (code:133–134)
  - colour scale yellow to red (code:135); point size range 1–25 (code:136)
  - definition of Expression (mean in expressing cells, from step 9) and Proportion = UNSPECIFIED beyond the step 9 column names
- Output: `Brain_snRNAseq_ECs_sST2_CLDN5_SNP_bubble_plot.png` (code:132)
- Genotype availability: cannot be repeated from GSE157827; the genotype groups need per-donor rs1921622 genotypes, which are not public (step 0).
- Seed: not applicable

### Step 11: Microglial gene filter
- Tool: R 3.6.2 with Seurat 3.0 (code:145–156)
- Figure: none (feeds step 12)
- Path: trunk
- Input: annotated object (step 7), microglia (`Micro`)
- Output: per-cell matrix of genes detected in more than 1 % of microglia (`Brain_snRNAseq_Microglia_filtered_gene_expression_singlecells.txt`, code:156)
- Parameters:
  - `subset(idents = "Micro")`
  - keep genes with raw count > 0 in more than 1 % of microglia (code:146–154, "expressed by > 1% microglia")
  - which donors' microglia enter the 1 % denominator = UNSPECIFIED
- Seed: not applicable
- Discrepancy: the code subsets `my_data`, which is never defined (code:145), so the script cannot run as written.

### Step 12: Microglial genotype association
- Tool: R 3.6.2 `lm`, looped over genes (code:159–169)
- Figure: Fig. 6e (volcano drawn with base `plot`, code:175–183); ED Fig. 8 uses the same per-gene effects
- Path: trunk
- Input: `Brain_snRNAseq_Microglial_transcriptome_expression_proportion_per_ID.txt`, one row per donor and one column per gene, plus 6 trailing covariate columns. Built outside the repository.
- Model:
  - code: `gene ~ SNP + AD_diagnosis + AGE + SEX + PMD`; the coefficient on SNP is kept (code:167–168)
  - Fig. 6 legend: "linear regression analysis, adjusted for age and PMD"
  - Methods: "adjusting for age, sex, AD diagnosis and PMD"
- Sample: Fig. 6e legend gives "n = 2,636 microglia of eight individuals" and calls them "female *APOE*-ε4 carriers with AD".
- Parameters:
  - per-donor summary statistic for each gene (mean of all microglia, mean in expressing cells, or proportion) = UNSPECIFIED. The filename says "expression_proportion".
  - SNP coding = UNSPECIFIED. The text says "carrying the rs1921622 A allele compared to noncarriers".
  - multiple-testing method = UNSPECIFIED. Elsewhere the authors use `p.adjust(method = "fdr")`, which is Benjamini–Hochberg (code/1_…R:43), but no correction appears in script 4. Not shown to apply here.
  - significance threshold = FDR < 0.05 (paper §Results and §Methods)
  - volcano labels: genes with −log10 FDR > 10 (code:182); point size `cex = log_FDR/10 + 0.5` (code:180–181); axes ylim 0–40, xlim −1.5 to 1.5 (code:179)
- Seed: not applicable
- Output: 1,639 genes at FDR < 0.05, 428 up and 1,211 down in A-allele carriers
- Discrepancy: GSE157827 contains only two female *APOE*-ε4 carriers with AD (AD4 and AD13; Lau 2020 Dataset S1). It contains exactly eight *APOE*-ε4 carriers with AD of both sexes (AD2, AD4, AD5, AD6, AD8, AD10, AD13, AD20). The "eight individuals" therefore appear to be all ε4 carriers with AD, not females only. This fits the code's inclusion of SEX as a covariate; AD_diagnosis would be constant in that subset. (This is a paper-versus-deposit inconsistency, not a paper-versus-code one: the code does not define the subset.)
- Genotype availability: the rs1921622 genotypes of these eight donors are not public (step 0), so neither the per-gene genotype test nor the 1,639-gene result can be repeated from GSE157827. An earlier version of this benchmark gave genotypes for them from an age/sex/PMD/*APOE* match to Supplementary Data 1; that link could not be verified and was removed on 2026-11-11.
- Paper vs code (covariates): paper "linear regression analysis, adjusted for age and PMD" (Fig. 6 legend, paper.md line 202; the Methods, line 283, say age, sex, AD diagnosis and PMD); code `Data[,i] ~ SNP + AD_diagnosis + AGE + SEX + PMD` (4_Brain_snRNAseq_analysis.R:167); published figures/tables follow undeterminable (the legend sentence closes a legend that also covers the IHC panels a–d, tested with age and PMD in step 22, so it may not be meant for panel e; no Source Data). Marking: rubric P7 requires age and PMD at minimum and sex if both sexes are included; either side scores full pending the user's decision.
- Paper vs code (volcano labels): paper "the top five negatively and positively associated genes are labeled" (Fig. 6e legend, paper.md line 202); code labels every gene with −log10 FDR > 10 (4_Brain_snRNAseq_analysis.R:182); published figures/tables follow undeterminable (no Source Data). Marking: no rubric row scores the volcano labels.

### Step 13: GO enrichment
- Tool: DAVID Bioinformatics Resources, version UNSPECIFIED (paper §Methods, refs 98–99)
- Figure: Fig. 6f
- Path: trunk
- Input: the up- and down-regulated gene lists from step 12
- Output: enriched GO terms with FDR (Fig. 6f)
- Parameters:
  - input = up- and down-regulated gene lists separately (Fig. 6f legend)
  - background gene set = UNSPECIFIED
  - ontology = GO, presumably Biological Process (term names suggest it); category = UNSPECIFIED
  - FDR method = DAVID's reported FDR, UNSPECIFIED
  - term-selection rule ("representative") = UNSPECIFIED
- Seed: not applicable
- Genotype availability: the input gene sets are defined by the step 12 genotype test, which cannot be repeated from GSE157827 (step 0).

### Step 14: Candidate microglial gene dot plot
- Tool: R ggplot2 3.2.1 (paper §Methods; code:188–198)
- Figure: Fig. 6g
- Path: trunk
- Input: per-genotype summaries of the candidate genes (`Brain_snRNAseq_Microglial_activation_genes_for_bubble_plot.txt`, code:188)
- Output: `Brain_snRNAseq_Microglial_activation_genes_SNP_bubble_plot.png` (code:190)
- Parameters:
  - genes: *CD74*, *APOE*, *TREM2*, *TMEM163* (activation) and *SRGAP2*, *TMEM119*, *P2RY12* (homeostatic) (paper §Results)
  - colour = expression; size = proportion of expressing cells; x = genotype order (code:191–196)
  - statistics shown: per-gene `lm` from step 12; two marker sets, * P < 0.05, 0.01, 0.001 and # P < 0.05, 0.01, 0.001 (Fig. 6 legend). Which quantity each set refers to (presumably expression level and proportion) = UNSPECIFIED.
  - colour scale yellow to red; point size range 1–25 (code:193–194)
  - input `Brain_snRNAseq_Microglial_activation_genes_for_bubble_plot.txt` (code:188)
- Seed: not applicable
- Input file built outside the repository.
- Genotype availability: the per-genotype readout cannot be repeated from GSE157827, because per-donor rs1921622 genotypes are not public (step 0).

### Step 15: CSF sST2 effects and correlation [branch-only]
- Tool: UNSPECIFIED; presumably `lm` per gene with CSF sST2 in place of SNP. No code for it in the repository.
- Figure: ED Fig. 8
- Path: branch(ED Fig. 8)
- Input: microglial per-donor gene summaries (step 12) and per-donor CSF sST2
- Output: per-gene CSF sST2 effects and their correlation with the rs1921622 effects
- Parameters:
  - effect normalisation ("normalized effect size") = UNSPECIFIED
  - correlation statistic: R² = 0.860, P < 0.0001
- Input data: per-donor CSF sST2 (UKBBN). Not public. The rs1921622 effects it is correlated with also need per-donor genotypes, which are not public (step 0).
- Seed: not applicable

### Step 16: GTEx eQTL (context)
- Tool: R GenABEL 1.8 `rntransform`; `lm` (paper §Methods; `code/3_GTEx_SNP_association_analysis.R`)
- Figure: Fig. 3a, Supplementary Table 4
- Path: branch(Fig. 3a)
- Input: GTEx genotypes and tissue expression of the sST2 and ST2L transcripts
- Output: per-tissue rs1921622 effects (Supplementary Table 4)
- Parameters: age, sex, RIN and top 4 PCs as covariates (paper §Methods); other parameters not recorded (context only)
- Covariates: age, sex, RIN, top 4 PCs (paper §Methods)
- Data: GTEx, dbGaP phs000424.v6.p1
- Seed: not applicable

### Step 17: Plasma and CSF sST2 associations (context)
- Tool: R `lm`; `p.adjust(method = "fdr")` (`code/1_…R`); OptimalCutpoints 1.1-4 for Youden's index
- Figure: Fig. 1; ED Figs 2–4
- Path: branch(Fig. 1)
- Input: plasma and CSF sST2 levels with covariates
- Output: associations with AD and endophenotypes
- Parameters: covariates as below; other parameters not recorded (context only)
- Covariates:
  - plasma: age, sex, CVD components, BMI, education
  - CSF: age, sex, PMD
- Data: Chinese_cohort_1 (not public); UKBBN CSF (not public); Stanford ADRC; Japanese cohort; INTERVAL/LonGenity web database
- Seed: not applicable

### Step 18: GWAS and fine-mapping (context)
- Tool: PLINK 1.9; CAVIAR 2.2; R qqman 0.1.4; relaimpo 2.2-3; Haploview 4.2; LocusZoom (paper §Methods)
- Figure: Fig. 2
- Path: branch(Fig. 2)
- Input: Chinese_cohort_1 WGS genotypes and plasma sST2
- Output: genome-wide associations, credible set and 29 independent variants
- Parameters:
  - association: `--linear --ci 0.95 --hwe 0.00001 --maf 0.05 --keep-allele-order`
  - covariates: age, sex, AD diagnosis and 5 PCs, with PCs from `--pca --maf 0.05 --hwe 0.00001 --not-chr x y`
  - clumping: `--clump-p1 1e-5 --clump-r2 0.2 --clump-kb 2000`, giving 29 independent variants
- Data: Chinese_cohort_1 WGS (not public)
- Seed: not applicable

### Step 19: rs1921622 meta-analysis (context)
- Tool: logistic regression; METASOFT 2.0.0 (RE2); ForestPMPlot 1.0.2 (paper §Methods; `code/6_…R`)
- Figure: Fig. 4c; Supplementary Tables 7–8
- Path: branch(Fig. 4c)
- Input: per-dataset genotypes and AD status
- Output: RE2 joint log OR and FDR
- Parameters: covariates as below; other parameters not recorded (context only)
- Covariates: age, sex, 5 PCs
- Data: 8 datasets, including dbGaP phs000168.v2.p2 and phs000372.v2.p1, and ADNI
- Seed: not applicable

### Step 20: Two-sample MR (context)
- Tool: TwoSampleMR 0.5.6 `mr()` with IVW (paper §Methods; `code/5_…R`)
- Figure: Fig. 4a,b; Supplementary Table 6
- Path: branch(Fig. 4a,b)
- Input: sST2 pQTL instruments and AD GWAS summary statistics
- Output: IVW causal estimates
- Parameters: instruments as below
- Instruments:
  - European: 7 SNPs, clumped with `--clump-p1 5e-8 --clump-r2 0.2 --clump-kb 2000` after pQTL and GTEx filters
  - Chinese: 7 SNPs, clumped with `--clump-p1 1e-5 --clump-r2 0.5 --clump-kb 2000`
- Seed: not applicable

### Step 21: rs1921622 and endophenotypes (context)
- Tool: survival 1.3-24 `coxph` and `cox.zph`; `lm`; Wilcoxon rank-sum; linear mixed model (paper §Methods, Fig. 5 legend; `code/7_…R`)
- Figure: Fig. 5; ED Figs 5–6
- Path: branch(Fig. 5)
- Input: cohort genotypes, onset age, cognition, imaging and biomarker data
- Output: associations of rs1921622 with endophenotypes
- Parameters: covariates per Fig. 5 legend and ED Figs 5–6; not recorded further (context only)
- Seed: not applicable

### Step 22: Aβ load and microglial coverage in UKBBN IHC (context)
- Tool: `lm` adjusted for age and PMD (Fig. 6 legend; `code/7_…R:309–416`). The image quantification in Fiji is wet-lab.
- Figure: Fig. 6a–d; ED Fig. 7
- Path: branch(Fig. 6a–d)
- Input: Fiji-quantified Aβ area and microglia–Aβ colocalisation per donor
- Output: β and P per genotype contrast (Fig. 6b,d)
- Parameters: covariates age and PMD (Fig. 6 legend)
- Seed: not applicable

## C. Results and conclusions

| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | Seven major cell types identified in the human frontal cortex | Excit, Inhib, Astro, Mic, Endo, Oligo, OPC; n = 169,496 nuclei from 21 individuals (Fig. 3b). Code: 14 clusters at resolution 0.1. Lau 2020 per-type fractions for reference: astro 11.9 %, endo 2.3 %, excit 45.2 %, inhib 14.1 %, mic 4.7 % | 4–7 |
| R2 | sST2 transcript is expressed essentially only in endothelial (*CLDN5*+) cells | "exclusively expressed by endothelial cells" (Fig. 3b,c) | 1, 2, 8 |
| R3 | rs1921622 A-allele carriers have lower endothelial sST2 transcript levels and fewer sST2-expressing endothelial cells | expression P < 0.01; proportion P < 0.05 (Fig. 3d); covariates AD diagnosis, age, sex, PMD | 9, 10, 10b |
| R4 | Microglial genes associated with rs1921622 in (female) *APOE*-ε4 carriers with AD | 1,639 genes at FDR < 0.05: 428 up, 1,211 down in A carriers; 2,636 microglia from 8 individuals (Fig. 6e) | 11, 12 |
| R5 | GO terms of up-regulated genes | leukocyte migration FDR = 1.2 × 10⁻⁴; innate immune response FDR = 5.4 × 10⁻³ (Fig. 6f) | 13 |
| R6 | GO terms of down-regulated genes | protein refolding FDR = 8.1 × 10⁻³; mRNA splicing FDR = 7.7 × 10⁻² (Fig. 6f) | 13 |
| R7 | Activation genes higher, homeostatic genes lower in A carriers | Higher *CD74*, *APOE* and *TREM2* expression and a higher proportion of *TMEM163*+ microglia; lower *SRGAP2*, *TMEM119* and *P2RY12* (Fig. 6g); per-gene P < 0.05 or less | 12, 14 |
| R8 | rs1921622 and CSF sST2 effects on microglial genes are negatively correlated | R² = 0.860, P < 0.0001 (ED Fig. 8) | 15 (branch) |
| R9 (context) | rs1921622 A carriers have lower sST2, not ST2L, transcript in GTEx hippocampus and frontal cortex | P < 0.05 (Fig. 3a; Supplementary Table 4) | 16 (branch) |
| C1 | rs1921622 is associated with decreased sST2 expression in human brain endothelial cells, the cells that make sST2 in the brain | R2, R3; also supported by ChIP and CRISPR deletion in hCMEC/D3 cells (wet lab, Fig. 3e–h) | 8–10b |
| C2 | In (female) *APOE*-ε4 carriers with AD, the rs1921622 A allele shifts microglia from a homeostatic towards an activated, Aβ-responsive state | R4–R7; also supported by IHC showing more microglia–Aβ colocalisation and less Aβ load in A carriers (Fig. 6a–d, wet lab) and by sST2 infusion in 5XFAD mice (Fig. 7, wet lab) | 11–14 |
| C3 | The variant acts on microglia through sST2 level | R8 | 15 (branch) |

R3–R8 and C1–C3 are the paper's reported results and stay here as the record. They cannot be repeated from GSE157827, because per-donor rs1921622 genotypes for its 21 donors are not public (step 0).

## D. Provenance

- PDF pages for methods: the main-text Methods, pp. 626–629 (paper.md lines ~239–356). The snRNA-seq paragraph is at paper.md line 283 (the paragraph starting "We obtained the transcript levels of sST2 and ST2L"). Figure legends: Fig. 3 (p. 620) and Fig. 6 (p. 624); Extended Data Fig. 8. The Reporting Summary "Software and code" gives the versions.
- Traceability:
  - The snRNA-seq trunk's QC and cell-type identification point to ref. 44 (Lau et al. 2020), so the Lau 2020 thresholds are recorded as the paper's account (step 4) and kept alongside the code values.
  - The FDR method used in script 1 (`p.adjust "fdr"`) belongs to the plasma/CSF branch (step 17). It is not attributed to step 12, which stays UNSPECIFIED.
  - Supplementary Notes 1–5 describe the LOAD, ADC, ADNI, AIBL and GTEx cohorts only (branches 16–21). None applies to the snRNA-seq trunk.
  - No supplementary section describes the snRNA-seq analysis.
  - Review check (2026-11-11): no trunk parameter is sourced from the supplement or an Extended Data legend. The only Extended Data source on the snRNA-seq work (ED Fig. 8) is already confined to branch step 15. No parameters moved.
- Least certain trunk parameters:
  1. Nucleus QC, normalisation and integration (code and Lau 2020 disagree; the figure total matches Lau).
  2. The microglial subset and model: "eight female" individuals against the eight ε4 carriers of both sexes in the deposit; covariates "age and PMD" against the code's 5 terms.
  3. The per-donor summary statistic and SNP coding used in steps 10 and 12.
- Supplementary files read:
  - supplement.md: Supplementary Notes, Figs 1–8, Tables 1–9
  - 43587_2022_241_MOESM3_ESM.xlsx: Supplementary Data 1–4. Data 1 holds the UKBBN demographics with rs1921622 and *APOE* for 113 donors (102 AD, 11 HC) under IDs that do not correspond to the snRNA-seq donor IDs; it cannot be linked verifiably to the 21 GSE157827 donors.
  - From the sibling Lau 2020 deposit: pnas.2008762117.sd01.xlsx (Patient_info, snRNAseq_QC), used to link the GEO donor IDs to ages, sexes, PMDs and *APOE*
  - The sibling's lau-2020-ad-pfc-snrnaseq/paper.md Methods
- Code files read:
  - `4_Brain_snRNAseq_analysis.R` (the trunk, in full)
  - `1_…R`, `3_…R`, `5_…R`, `6_…R`, `7_…R` (grep for model calls; branches)
  - README.md (no run order or environment file; no sessionInfo)
- Could not open or resolve:
  - the per-donor input tables the script reads (`Brain_snRNAseq_ECs_sST2_CLDN5_expression_proportion_per_ID.txt`, `Brain_snRNAseq_Microglial_transcriptome_expression_proportion_per_ID.txt` and the bubble or volcano plot tables). They are not in the repository.
  - the Source Data files for Fig. 3 and Fig. 6, which were not supplied
  - the full list of 1,639 microglial genes, which was not supplied
  - the SoupX version
  - DAVID version and background
  - how the GEO sample titles map to the donor IDs (assumed to be the Lau IDs; not verified against the deposit)
  - the rs1921622 genotype of any individual GSE157827 donor (checked 2026-11-11 in the main paper, Extended Data, Supplementary Information, all five sheets of Supplementary Data, all Lau 2020 Datasets and the authors' code; not found)
