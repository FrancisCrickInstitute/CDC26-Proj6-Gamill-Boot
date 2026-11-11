# Ground truth: Cerebrovascular single-nucleus transcriptomes in Alzheimer's disease and primary tauopathies

Source: Estrella LD, Dasgupta S, Gundavelli A, … Das S, Bennett RE (2026). Cerebrovascular Single-Nucleus RNA-Seq Reveals Heat Shock Activation and Vascular Remodeling in Alzheimer's Disease and Primary Tauopathies. Research Square preprint, DOI 10.21203/rs.3.rs-10197270/v1. Code: https://github.com/mindds/Vascular-AD-Tauopathy at 377a1c17b13cd7cc22c639a0a1a3772c0c403ab4 (default branch HEAD on 2026-11-11; not pinned by the paper).

All sequencing data used by the trunk come from GSE327289. Steps whose inputs are not in GSE327289 say so on their Input line.

## A. Workflow (decision level)

0. Input — GSE327289 Seurat v5 object of 37,265 vascular-associated and immune nuclei × 17,191 genes (the repository loads the equivalent `Vascular_Cells.rds` and `Endothelial_Cells.rds`) — state: cell-called, QC-filtered, mitochondrial genes removed, doublet-filtered, restricted to vascular and immune nuclei; produced by the authors {trunk}
1. Count reads — Cell Ranger, pre-mRNA reference, GRCh38, default settings [upstream] {trunk}
2. Filter nuclei — 800 ≤ genes ≤ 6,000, UMIs < 25,000, mitochondrial < 10 % [upstream] {trunk}
3. Remove all mitochondrial genes [upstream] {trunk}
4. Remove doublets — Scrublet 0.2.3 — threshold at the 98th percentile of doublet score [upstream] {trunk}
5. Normalise — Seurat NormalizeData — log1p normalisation {trunk}
6. Highly variable genes — Seurat FindVariableFeatures — vst, top 2,000, per donor {trunk}
7. Scale and PCA — Seurat ScaleData, RunPCA {trunk}
8. Integrate — Harmony (RunHarmony) — on sample identity, top 30 PCs {trunk}
9. Embed — Seurat RunUMAP — first 15 dimensions {trunk}
10. Cluster — Seurat FindNeighbors on Harmony dims 1:15, FindClusters at resolutions 0.1–0.5; resolution 0.1 chosen by canonical-marker separation [paper≠code] {trunk}
11. Cluster markers — Seurat FindAllMarkers with MAST, donor as latent variable, at resolutions 0.1–0.3 [code-only] {trunk}
12. Annotate major types — canonical markers (Yang 2022; Serrano-Pozo 2021) — endothelial, pericytes, SMC, PVM, fibroblasts, immune, unknown {trunk}
13. Annotate immune subtypes — Azimuth reference mapping — CD4 T, CD8 T, other T, NK [code-only] {trunk}
14. Endothelial zonation — subset endothelial nuclei, re-run steps 5–11, resolution 0.1 — capillary, venous, arterial EC {trunk}
15. Cell-type proportions — per diagnosis (pooled) and per donor; Kruskal–Wallis then Dunn's test with BH correction (FSA) on donor-level proportions [paper≠code] {trunk}
16. Differential expression — Seurat FindMarkers with MAST, each disease vs CTRL within each cell type, donor as latent variable, min.pct 0.05, logfc.threshold 0 (immune cells also tested, as one "Immune" group and per subtype; no script for them) [paper≠code] {trunk}
17. DEG calling — adjusted P < 0.05 and |avg_log2FC| > 0.25 (and ≥ 5 % detection); overlaps across diseases as UpSet plots by cell type (Fig. 3A–D) and across cell types by disease (Supplemental Fig. 4) [paper≠code] {trunk}
18. Functional enrichment — clusterProfiler enrichGO on up- and down-regulated DEGs separately, simplify(cutoff 0.7); Reactome terms also present in the supplement [supplement-only for Reactome] [paper≠code] {trunk}
19. Pathway grouping — keyword filter into heat shock, ribosomal, metallothionein and immune-signalling groups; per disease the term with smallest adjusted P chosen, then manual overrides of terms and gene lists [paper≠code] {trunk}
20. Donor-level expression of CLDN5 and PLCG2 in capillary EC — AverageExpression on log-normalised data per donor, then log1p; significance from step 16 {trunk}
21. AD GWAS gene enrichment by cell type — 651 genes (Yang 2022), AverageExpression by cell type, log1p, z-score across cell types, top 40 by capillary-EC z-score; cell types include microglia and astrocytes from an object not in GSE327289 [paper≠code] {trunk}
22. AD GWAS genes among capillary-EC DEGs — intersect step-17 DEGs with the 651 genes, count up/down per disease, heatmap of transformed fold changes for the 25-gene union [paper≠code] {trunk}
23. PSP split by amyloid β (low vs high), each vs CTRL [paper-only] {branch: Supplemental Fig. 5}
24. eQTL in capillary EC — pseudobulk counts per donor, CP10K, log1p; lm(expression ~ dosage + age + sex + diagnosis); genotypes not public [paper≠code] {branch: Fig. 5D–F}
25. Gene–protein correlation — donor-averaged log1p expression in endothelial cells vs IHC protein intensity, Spearman; protein data not public {branch: Fig. 4C, 4F, 4I}

Tags: `[upstream]` for a step done before the code's input existed, by whoever produced that input; `[code-only]` for a step in the code but not the paper; `[paper-only]` for the reverse; `[supplement-only]` for a step described only in the supplement; `[branch-only]` for a branch split out from a trunk step because its parameters differ; `[paper≠code]` for a step where the paper (text, legend or supplement) and the authors' code disagree, with both sides on the step's "Paper vs code" line in section B. Every line ends with `{trunk}` or `{branch: <terminal figure>}`.

## B. Full parameter record

### Step 0: Input
- Loaded by: `code/Vascular-AD-Tauopathy/scripts/Vascular_Cells_FindMarkers.R:18` (`readRDS(file.path(data_dir, "Vascular_Cells.rds"))`); `Vascular_Cells_FindAllMarkers.R:17`; `Endothelial_Cells_FindMarkers.R:18` and `Endothelial_Cells_FindAllMarkers.R:17` (`Endothelial_Cells.rds`); every Figure script loads `Vascular_Cells.rds`; `Figure5_AD_GWAS_Top40_Genes_Enrichment_Analysis.Rmd` loads `Vascular_Astrocytes_Microglia.rds`.
- Object: one combined Seurat v5 object of all donors (RNA assay with counts and log-normalised data; metadata columns used by the code: `Donor`, `Sample`, `Diagnosis`, `Age`, `Sex`, `MajorCellType`, `CellTypeFinal`, `CellTypeFinalAll`, `RNA_snn_res.0.1`–`0.3`, `HT7_SIMOA_Aggregated_Tau`, `IR_3D6_Averaged`; a `umap` reduction). In GEO: Seurat v5 `.rds`, 37,265 × 17,191, plus `RAW.tar` per-sample `.mtx` (paired GSMs duplicated).
- Already done to it: Cell Ranger counting (authors; paper §Data processing); QC filtering, mitochondrial-gene removal and doublet removal (authors; paper §Data processing); restriction to vascular-associated and immune nuclei (authors; data_readme "Vascular and immune nuclei only"). The repository's objects in addition carry normalisation, integration, UMAP, clusters and labels. The GEO object, by inspection (data_readme row 5), carries integer counts, a normalised layer, per-cell donor metadata (diagnosis, age, sex, APOE, Braak, Thal, CERAD, ADNC, tau SIMOA) and cell-type labels at two levels (7 major = `MajorCellType`, 12 fine = `CellTypeFinalAll`); whether it also carries the harmony/UMAP embeddings and `RNA_snn_res.*` cluster columns is UNSPECIFIED.
- Not yet done to it (for an agent starting from GSE327289 counts): steps 6–11 must be redone if the agent re-derives clusters; the labels produced by steps 12–14 are already in the deposited object; steps 15–22 (and branches 23–25) are not done.
- Evidence: the deposit's 37,265 nuclei equal the paper's total of identified nuclei (Results; Fig. 1E counts sum to 37,265); 17,191 genes is consistent with filtering; data_readme row for GSE327289. No QC, doublet or integration script is in the repository, so steps 1–10 are from the paper text only.

### Step 1: Count reads [upstream]
- Tool: Cell Ranger, version UNSPECIFIED (version source: UNSPECIFIED)
- Figure: none (feeds step 2)
- Path: trunk
- Input: FASTQ (subset in SRA PRJNA916657; rest not public)
- Output: per-sample count matrices
- Parameters: default settings; pre-mRNA reference (paper §Data processing)
- Model / reference: human GRCh38, annotation release UNSPECIFIED (paper §Data processing)
- Seed: not applicable

### Step 2: Filter nuclei [upstream]
- Tool: Seurat 5.0.0 (version source: paper §Data processing)
- Figure: none (feeds step 5)
- Path: trunk
- Input: step 1 matrices
- Output: filtered nuclei
- Parameters:
  - nFeature_RNA ≥ 800 (paper §Data processing)
  - nFeature_RNA ≤ 6,000 (paper)
  - nCount_RNA < 25,000 (paper)
  - percent.mt < 10 (paper)
  - mitochondrial gene pattern = UNSPECIFIED
- Seed: not applicable

### Step 3: Remove mitochondrial genes [upstream]
- Tool: UNSPECIFIED (paper §Data processing: "all mitochondrial genes were removed")
- Figure: none
- Path: trunk
- Input: step 2 object
- Output: object without mitochondrial genes
- Parameters: gene selection rule UNSPECIFIED
- Model / reference: not applicable
- Seed: not applicable

### Step 4: Remove doublets [upstream]
- Tool: Scrublet 0.2.3 (version source: paper §Data processing)
- Figure: none
- Path: trunk
- Input: step 3 object (per sample or combined: UNSPECIFIED)
- Output: singlets
- Parameters:
  - doublet-score threshold = 98th percentile (paper)
  - expected_doublet_rate = UNSPECIFIED; n_prin_comps = UNSPECIFIED
- Seed: UNSPECIFIED
- Note: order relative to step 2 stated as after QC ("Subsequently … Doublets were identified").

### Step 5: Normalise
- Tool: Seurat 5.0.0 NormalizeData (paper §Data processing)
- Figure: none (feeds 6 onwards; the `data` layer is used in steps 20, 21, 25)
- Path: trunk
- Input: GSE327289 counts
- Output: log-normalised `data` layer
- Parameters: method = log1p normalisation (paper: "log1p-normalized"); scale.factor = UNSPECIFIED
- Seed: not applicable

### Step 6: Highly variable genes
- Tool: Seurat 5.0.0 FindVariableFeatures (paper)
- Figure: none
- Path: trunk
- Input: step 5 object, layers split by donor
- Output: 2,000 HVGs per donor
- Parameters: selection.method = "vst"; nfeatures = 2,000; computed per donor (paper §Data processing); how per-donor lists were combined = UNSPECIFIED
- Seed: not applicable

### Step 7: Scale and PCA
- Tool: Seurat 5.0.0 ScaleData, RunPCA (paper)
- Figure: none
- Path: trunk
- Input: step 6 object (HVGs)
- Output: scaled data; PCA embedding
- Parameters: scaled and centred per gene across cells (paper); vars.to.regress = UNSPECIFIED (none stated); npcs = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 8: Integrate
- Tool: Harmony (RunHarmony), version UNSPECIFIED (paper §Data processing)
- Figure: none (feeds 9, 10)
- Path: trunk
- Input: PCA embedding
- Output: `harmony` reduction
- Parameters:
  - dims = top 30 PCs (paper)
  - group.by.vars = sample identity (paper: "correcting for sample identity"; stated aim: batch effects from the two cohorts)
  - theta, lambda, max iterations = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 9: Embed
- Tool: Seurat 5.0.0 RunUMAP (paper)
- Figure: Fig. 1E
- Path: trunk
- Input: step 8 embedding
- Output: `umap` reduction
- Parameters: dims = 1:15 (paper); reduction = UNSPECIFIED (presumably harmony); n.neighbors, min.dist = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 10: Cluster
- Tool: Seurat 5.0.0 FindNeighbors, FindClusters (paper)
- Figure: Fig. 1E (via step 12)
- Path: trunk
- Input: `harmony` reduction
- Output: cluster columns `RNA_snn_res.0.1`–`0.5`
- Parameters:
  - FindNeighbors reduction = "harmony", dims = 1:15 (paper)
  - FindClusters resolution = 0.1, 0.2, 0.3, 0.4, 0.5 tried; 0.1 chosen (paper); cluster column `RNA_snn_res.0.1` (code `Vascular_Cells_FindAllMarkers.R:27`)
  - k.param, algorithm = UNSPECIFIED
- Seed: UNSPECIFIED
- Paper vs code: paper FindClusters at resolutions 0.1 through 0.5, 0.1 chosen (Methods §Data processing); code computes cluster markers only at resolutions 0.1–0.3 (`Vascular_Cells_FindAllMarkers.R:27`, `Endothelial_Cells_FindAllMarkers.R:27`) and has no clustering script; published figures/tables follow undeterminable (both sides use resolution 0.1 for the labels in Fig. 1E, and the explored range leaves no trace in any panel). Marking: P6 accepts any resolution that yields the major classes, so either side scores full.

### Step 11: Cluster markers [code-only]
- Tool: Seurat 5.0.0 (version source: paper §Data processing) FindAllMarkers with MAST (MAST version UNSPECIFIED; version source: UNSPECIFIED) (code `Vascular_Cells_FindAllMarkers.R:35-40`; `Endothelial_Cells_FindAllMarkers.R:35-40`)
- Figure: none (supports step 12, 14)
- Path: trunk
- Input: `Vascular_Cells.rds` (step 12) and `Endothelial_Cells.rds` (step 14), RNA assay
- Output: positive marker tables per cluster per resolution (`Vascular_Markers_<res>.csv`, `Endothelial_Markers_<res>.csv`; not supplied)
- Parameters: test.use = "MAST"; latent.vars = "Donor"; only.pos = TRUE; min.pct = 0.25; logfc.threshold = 0.25 (code `Vascular_Cells_FindAllMarkers.R:35-40`); DefaultAssay = "RNA", JoinLayers (code :21, :24); resolutions `RNA_snn_res.0.1`, `0.2`, `0.3` (code :27; same in `Endothelial_Cells_FindAllMarkers.R:27`)
- Model / reference: not applicable
- Seed: not set in code; no random step

### Step 12: Annotate major cell types
- Tool: manual, by canonical markers (paper; code `Figure1_Canonical_Markers_Violin.Rmd:37-42`); plots with Seurat 5.0.0 DimPlot (version source: paper §Data processing) and ggplot2 (version UNSPECIFIED for this script; paper gives ggplot2 4.0.1 only for §Cell type proportions)
- Figure: Fig. 1E, 1F
- Path: trunk
- Input: resolution-0.1 clusters
- Output: `MajorCellType` = Endothelial, Pericytes, SMC, Fibroblasts, PVM, Immune, Unknown (code `Figure1_Vascular_Cells_UMAP.Rmd:35-47`)
- Parameters: markers CLDN5, VWF (endothelial); ABCC9, SLC6A12 (pericytes); MYH11, SLIT3 (SMC); CD163, F13A1 (PVM); PDGFRA, FBLN1 (fibroblasts) (code `Figure1_Canonical_Markers_Violin.Rmd:37-42`; paper cites Yang 2022 and Serrano-Pozo 2021); markers used for immune cells = UNSPECIFIED; rule for "Unknown" = UNSPECIFIED
  - Fig. 1E: DimPlot(group.by = "MajorCellType", reduction = "umap") with per-type nucleus counts (code `Figure1_Vascular_Cells_UMAP.Rmd:55`, `:69-76`)
  - Fig. 1F: violins of log-normalised expression from FetchData, Immune and Unknown excluded (code `Figure1_Canonical_Markers_Violin.Rmd:45`, `:50-53`)
- Model / reference: marker lists from Yang et al. 2022 and Serrano-Pozo et al. 2021 (paper Results, refs 18, 32)
- Seed: not applicable

### Step 13: Annotate immune subtypes [code-only]
- Tool: Azimuth (code comment `Figure1_Canonical_Markers_Violin.Rmd:50`, "Immune cells annotated using Azimuth"); version UNSPECIFIED (version source: UNSPECIFIED)
- Figure: Fig. 2A
- Path: trunk
- Input: nuclei with `MajorCellType == "Immune"` (inferred from the comment; subset rule UNSPECIFIED)
- Output: `CellTypeFinalAll` immune labels CD4 T, CD8 T, other T, NK (code `Figure2_Cell_Type_Proportion_Stacked_Barplot.Rmd:53-74`, colour map and stack order)
- Parameters: UNSPECIFIED
- Model / reference: Azimuth reference = UNSPECIFIED (labels match an Azimuth PBMC level-1/2 vocabulary, but the reference is not named)
- Seed: UNSPECIFIED

### Step 14: Endothelial zonation
- Tool: Seurat 5.0.0, same workflow as steps 5–11 (paper)
- Figure: Supplemental Fig. 3 (not supplied); feeds Fig. 2–5 via `CellTypeFinalAll`
- Path: trunk
- Input: endothelial nuclei subset
- Output: `Endothelial_Cells.rds`; labels Capillary EC, Venous EC, Arterial EC (code `Endothelial_Cells_FindMarkers.R:29-33`)
- Parameters: resolution = 0.1 (paper); markers used for zonation = UNSPECIFIED (Supplemental Fig. 3 not supplied); HVG/PC/Harmony settings "same workflow" (paper); cluster markers for the endothelial object computed at resolutions 0.1–0.3 by step 11 (code `Endothelial_Cells_FindAllMarkers.R:27`, `:35-40`)
- Model / reference: not applicable
- Seed: UNSPECIFIED

### Step 15: Cell-type proportions
- Tool: R (version UNSPECIFIED; version source: UNSPECIFIED) stats::kruskal.test; FSA::dunnTest (version UNSPECIFIED; version source: UNSPECIFIED); ggplot2 4.0.1 (version source: paper §Cell type proportions) (code `Figure2_Cell_Type_Proportion_Barplots.Rmd`, `Figure2_Cell_Type_Proportion_Stacked_Barplot.Rmd`)
- Figure: Fig. 2A–D
- Path: trunk
- Input: `CellTypeFinalAll`, `Donor`, `Diagnosis`
- Output: per-diagnosis pooled proportions (Fig. 2A); per-donor proportions with tests (Fig. 2B–D)
- Parameters:
  - pooled proportion = cells of type in diagnosis / all cells in diagnosis × 100 (paper §Cell type proportions; code `Figure2_Cell_Type_Proportion_Stacked_Barplot.Rmd:82-94`)
  - donor proportion = cells of type in donor / all nuclei in donor (denominator includes Unknown and immune) × 100; donors with zero cells of a type kept as 0 (code `Figure2_Cell_Type_Proportion_Barplots.Rmd:73-88`, `calculate_avg_celltype_proportion`)
  - bar = mean of donor proportions, error bar = SEM (sd/√n) (code Barplots.Rmd:97-98; paper Fig. 2 legend)
  - test = kruskal.test(proportion ~ Diagnosis) across five groups (paper; code Barplots.Rmd:155)
  - post hoc = FSA::dunnTest(proportion ~ Diagnosis, method = "bh") (paper; code Barplots.Rmd:162)
  - star thresholds P.adj < 0.001 ***, < 0.01 **, < 0.05 * (code Barplots.Rmd:168-169; paper Fig. 2 legend)
  - cell types tested = Capillary EC, Pericytes, PVM (code Barplots.Rmd:175-177)
- Model / reference: not applicable
- Seed: 1234 (code Barplots.Rmd:23; no random step)
- Paper vs code: paper runs pairwise Dunn's tests with BH only "When significant" by Kruskal–Wallis (Fig. 2 legend; Methods §Cell type proportions says only "followed by"); code runs Kruskal–Wallis (`Figure2_Cell_Type_Proportion_Barplots.Rmd:180-182`) and then Dunn's test for all three cell types regardless of its result (`:185-187`; the function comment at `:160` says "when Kruskal-Wallis returns significant" but no condition is coded); published figures/tables follow undeterminable (the Kruskal–Wallis P values are printed, not saved or shown, so whether any panel would differ cannot be told). Marking: T6 accepts any donor-level test with multiple-testing correction; either side scores full pending the user's decision.

### Step 16: Differential expression
- Tool: Seurat 5.0.0 (version source: paper §Data processing) FindMarkers with MAST (MAST version UNSPECIFIED; version source: UNSPECIFIED) (paper §Differential expression; code `Vascular_Cells_FindMarkers.R:69-81`, `Endothelial_Cells_FindMarkers.R:68-80`)
- Figure: Fig. 3, Fig. 5B–C, Supplemental Fig. 4, Supplementary Table sheets
- Path: trunk
- Input: per cell type, nuclei of one disease plus CTRL (RNA assay, log-normalised data)
- Output: per cell type × disease table of gene, avg_log2FC, pct.1, pct.2, p_val, p_val_adj
- Parameters:
  - subset: one cell type (`Vascular_Cells_FindMarkers.R:49`; `Endothelial_Cells_FindMarkers.R:48`), then that disease plus CTRL (`:58`; `:57`), unused factor levels dropped, Idents = Diagnosis (`:65`; `:64`)
  - ident.1 = disease, ident.2 = "CTRL" (code `Vascular_Cells_FindMarkers.R:71-72`)
  - test.use = "MAST" (paper; code :78)
  - latent.vars = "Donor" (paper; code :79)
  - logfc.threshold = 0; min.pct = 0.05; min.diff.pct = 0; min.cells.group = 1; min.cells.feature = 1; only.pos = FALSE (code :73-77, :80)
  - cell types = Capillary EC, Arterial EC, Venous EC (from `CellTypeFinalAll` in the endothelial object; `Endothelial_Cells_FindMarkers.R:29-33`), Pericytes, PVM, SMC, Fibroblasts (from `CellTypeFinal`; `Vascular_Cells_FindMarkers.R:29-34`) (code); an "Immune" group is read by `Figure3_UpSet_Plots_by_Disease.Rmd:46`, and Immune, CD4_T, CD8_T, NK, other_T appear in the Supplementary Table "Master Sheet", but no script for them is in the repository; their parameters = UNSPECIFIED (presumably as above)
  - p_val_adj = Seurat default Bonferroni over all 17,191 genes (evidence: Supplementary Table, p_val_adj / p_val = 17,191 for every row checked)
- Model / reference: not applicable
- Seed: not set in code; no random step
- Paper vs code: paper "BH adjusted P value" (Methods §Differential expression, and again §AD GWAS enrichment); code keeps Seurat FindMarkers' default `p_val_adj` with no adjustment method set (`Vascular_Cells_FindMarkers.R:69-81`, `Endothelial_Cells_FindMarkers.R:68-80`), which is Bonferroni over all 17,191 genes (Supplementary Table p_val_adj / p_val = 17,191 in every row checked), and filters on it (`Figure5_AD_GWAS_eQTL_DEGs_Barplot.Rmd:45`); published figures/tables follow code (the Fig. 3A–D counts, capillary EC 242/105/90/123, pericytes 25/191/331/11, fibroblasts 85/76/4/0, PVM 66/110/71/10 for AD/CBD/PiD/PSP, reproduce exactly on the Bonferroni column of the Supplementary Table). Marking: P9 accepts either BH or Bonferroni; P8 and P13 require an adjusted P and so accept either.
- Paper vs code: paper reports DE in immune cells (Results: "immune cells in CBD also showed significant gene expression differences", Supplemental Fig. 4A–D; Supplementary Table "Master Sheet" has Immune, CD4_T, CD8_T, NK and other_T columns); code has no DE script for immune cells (`Vascular_Cells_FindMarkers.R:29-34` and `Endothelial_Cells_FindMarkers.R:29-33` list only the vascular types), although `Figure3_UpSet_Plots_by_Disease.Rmd:46` reads an Immune result; published figures/tables follow undeterminable (Supplemental Fig. 4 not supplied; the supplement values exist but the script that made them does not). Marking: R22 scores the supplement counts; either side scores full pending the user's decision.
- Note: `Age_scaled` and `Sex` are computed in the scripts but not used as latent variables.

### Step 17: DEG calling and overlaps
- Tool: R; ComplexHeatmap `make_comb_mat`/`UpSet` (code `Figure3_UpSet_Plots_by_Cell_Type.Rmd:71`, `:81`; `Figure3_UpSet_Plots_by_Disease.Rmd:63`); ComplexHeatmap version UNSPECIFIED for this use (paper gives 2.24.1 only for §AD GWAS enrichment); paper names ComplexUpset 1.3.3 (§Differential expression), which the scripts load (`UpSet_Plots_by_Cell_Type.Rmd:15`) but do not call
- Figure: Fig. 3A–D; Supplemental Fig. 4
- Path: trunk
- Input: full step-16 tables per cell type × disease
- Output: per cell type × disease significant-gene lists (`<celltype>/Significant/<celltype>_<disease>_vs_Control_DEGs_Significant.csv`, gene in first column; not supplied); UpSet plots
- Parameters:
  - p_val_adj < 0.05 (paper; code `Figure5_AD_GWAS_eQTL_DEGs_Barplot.Rmd:45`, `Figure5_AD_GWAS_eQTL_DEGs_Heatmap.Rmd:45`)
  - |avg_log2FC| > 0.25 (paper; same code lines)
  - detected in ≥ 5 % of nuclei (paper; enforced by min.pct = 0.05 in step 16)
  - the script that writes the `Significant/` DEG files read by the UpSet scripts is not in the repository; the filter above is inferred from the Figure 5 scripts and reproduces the Fig. 3A–D counts
  - Fig. 3A–D sets = the four diseases per cell type, cell types Capillary EC, Pericytes, Fibroblasts, PVM (code `UpSet_Plots_by_Cell_Type.Rmd:41-47`, files read :57-64)
  - Supplemental Fig. 4 sets = cell types Capillary EC, Venous EC, Pericytes, PVM, Fibroblasts, Immune per disease (code `UpSet_Plots_by_Disease.Rmd:46-48`, files read :53-58); Arterial EC and SMC not plotted
  - combination mode = UNSPECIFIED (tool default is "distinct": each bar counts genes in exactly that combination of sets) (code `UpSet_Plots_by_Cell_Type.Rmd:71` calls make_comb_mat without `mode`)
  - bars ordered by combination size, decreasing (code :84)
- Model / reference: not applicable
- Seed: not applicable
- Paper vs code: paper ComplexUpset v1.3.3 for the DEG overlaps (Methods §Differential expression; reference 21 cites v1.3.5); code loads ComplexUpset (`Figure3_UpSet_Plots_by_Cell_Type.Rmd:15`) but draws with ComplexHeatmap `make_comb_mat`/`UpSet` (`:71`, `:81`; `Figure3_UpSet_Plots_by_Disease.Rmd:63`); published figures/tables follow code (the repository's only scripts for Fig. 3A–D and Supplemental Fig. 4 draw with ComplexHeatmap). Marking: no rubric row scores the plotting tool.
- Paper vs code: supplement README defines significant DEGs as "p_val < 0.05" (Supplementary_Table.xlsx, sheet README), while the paper says adjusted P < 0.05 (Methods §Differential expression); code filters on `p_val_adj < 0.05` and `abs(avg_log2FC) > 0.25` (`Figure5_AD_GWAS_eQTL_DEGs_Barplot.Rmd:45`, `Figure5_AD_GWAS_eQTL_DEGs_Heatmap.Rmd:45`); published figures/tables follow code (Fig. 3A–D counts reproduce on p_val_adj; nominal P would give 1,560/2,199/2,494/2,093 capillary-EC DEGs). Marking: P8 requires adjusted P ≤ 0.05, so the README's nominal rule fails and either adjustment method passes; P13 follows P8.
- Discrepancy (within the paper, not paper versus code): paper text says 7 DEGs are shared by the three tauopathies and lists CLDN5, HSP90AA1, RPL3 among them; in the default "distinct" mode the CBD∩PiD∩PSP-only bar is 7 genes (AC119673.2, CLIC1, FP236383.3, FP671120.4, H3F3B, MALAT1, PLCG2; recomputed from the Supplementary Table), and the full three-tauopathy intersection is 10. The text appears to read the distinct-mode bar as the full intersection and to name only the annotated genes.

### Step 18: Functional enrichment
- Tool: clusterProfiler 4.16.0 (version source: paper §Functional enrichment) enrichGO; simplify() (GOSemSim, version UNSPECIFIED) (paper §Functional enrichment). No script in the repository.
- Figure: Fig. 3E–H (via step 19); Supplementary Table "Capillary EC Pathways"
- Path: trunk
- Input: up- and down-regulated capillary-EC DEGs per disease, separately (paper; code reads "Upregulated"/"Downregulated" files)
- Output: enrichment tables per disease × direction
- Parameters:
  - database = GO (paper); ontology = BP and CC, run separately (Supplementary Table "Capillary EC Pathways": BgRatio denominator 18,888 on biological-process terms such as GO:0009408 "response to heat", 19,894 on cellular-component terms such as GO:0022626 "cytosolic ribosome" and "MHC protein complex"; no molecular-function terms); the paper does not state the ontology
  - simplify cutoff = 0.7 (paper); simplify by and measure = UNSPECIFIED
  - universe = UNSPECIFIED (supplement BgRatio denominators 18,888 / 19,894 are consistent with all annotated genes rather than expressed genes)
  - OrgDb, keyType = UNSPECIFIED
  - pvalueCutoff, qvalueCutoff, pAdjustMethod = UNSPECIFIED (supplement p.adjust/qvalue columns are consistent with BH and q-values, but the cutoffs are not recoverable; terms with p.adjust up to ~0.82 are listed, so the saved tables were not cut at 0.05)
  - Reactome enrichment: present in the supplement (R-HSA identifiers, BgRatio 11,091), tool, version and settings UNSPECIFIED [supplement-only]
- Model / reference: GO and Reactome annotation releases UNSPECIFIED
- Seed: not applicable
- Paper vs code: paper GO only, via enrichGO (Methods §Functional enrichment); code has no enrichment script, but the step-19 pathway script reads Reactome results alongside GO and hard-codes a Reactome term as the AD immune selection ("Antigen Presentation: Folding, assembly and peptide loading of class I MHC", R-HSA-983170; `Figure3_Pathway_Groups_for_Disease_vs_Control_Comparisons.Rmd:100-103`); published figures/tables follow code (Fig. 3E, 3G, 3H and the "Capillary EC Pathways" sheet carry Reactome terms R-HSA-3371556 "Cellular response to heat stress", R-HSA-5661231 "Metallothioneins bind metals" and R-HSA-983170). Marking: T8 accepts GO or Reactome enrichment, so either side scores full; P14 scores the GO ontologies only and is unaffected.

### Step 19: Pathway grouping
- Tool: R, tidyverse, ggplot2, cowplot (versions UNSPECIFIED; version source: UNSPECIFIED) (code `Figure3_Pathway_Groups_for_Disease_vs_Control_Comparisons.Rmd`)
- Figure: Fig. 3E–H
- Path: trunk
- Input: step-18 enrichment CSVs for capillary EC, one folder per disease (`Capillary_EC/Pathways/<disease>/`; not supplied)
- Output: per-group CSVs with a `Selected` column (published as the Supplementary Table sheet "Capillary EC Pathways"); summary and union-gene CSVs; Fig. 3E–H bar plots
- Parameters (in run order):
  - files used = up- and down-regulated tables whose names do not contain "simplified" (code :72-73)
  - keyword regexes, matched case-insensitively on Description (code :33-36, :54-56): Heat Shock `\bheat\b` (excluding "chemiosmotic"); Ribosomal `ribosom`; Metallothioneins `metallothion|metal ion|heavy metal|zinc|copper|cadmium|response to metal|detoxification`; Immune Signaling `immune|MHC|antigen`
  - up and down rows pooled per disease, Direction recorded (code :75-79)
  - default selection = the one term with minimum p.adjust per disease across both directions (code :86-89); paper says ranked by P value and selected by significance and biological relevance
  - manual overrides: AD immune term → "Antigen Presentation: Folding, assembly and peptide loading of class I MHC"; PiD immune term → "myeloid cell activation involved in immune response" (genes IFI35/PTGDS) (code :100-111)
  - gene labels = union of geneID of the selected terms per group (code :133), then overridden: Heat Shock = DNAJB1, HSP90AA1, HSP90AB1, HSPA1A, HSPA1B, HSPA5, HSPH1; Ribosomal = RPL29, RPL30, RPL34, RPL35A, RPL37A, RPS23, RPS4X, RPS4Y1 (code :147-150)
  - plotted value = −log10(p.adjust), dashed significance line at −log10(0.05), bar colour by Direction (code :171, :181, :189-196; paper Fig. 3 legend)
- Model / reference: not applicable
- Seed: not applicable
- Paper vs code: paper six pathway categories, keyword-filtered from the collapsed (simplify-ed) GO outputs, terms ranked by P and the representative chosen by significance and biological relevance (Methods §Functional enrichment); code four keyword groups (`Figure3_Pathway_Groups_for_Disease_vs_Control_Comparisons.Rmd:33-36`), reads only tables without "simplified" in the name (`:72-73`), takes the minimum-p.adjust term per disease across both directions (`:86-89`), then overrides the AD and PiD immune terms (`:100-111`) and the Heat Shock and Ribosomal gene labels (`:147-150`); published figures/tables follow code (Fig. 3E–H has four panels, and the "Capillary EC Pathways" sheet holds redundant parent/child GO pairs for the same disease, e.g. GO:0009408 "response to heat" and GO:0034605 "cellular response to heat"). Marking: P15 accepts any reproducible representative-term rule, so either side scores full; P11 scores simplify(cutoff = 0.7) as in the paper and gives 0.5 for no redundancy reduction, which is the code's figure path.

### Step 20: Donor-level CLDN5 and PLCG2
- Tool: Seurat 5.0.0 (version source: paper §Data processing) AverageExpression (code `Figure3_CLDN5_PLCG2_CapillaryEC_Expression_Boxplots.Rmd:60-84`)
- Figure: Fig. 3I–J
- Path: trunk
- Input: `Vascular_Cells.rds` subset to `CellTypeFinalAll == "Capillary EC"` (code :40); step-16 capillary-EC tables
- Output: donor × gene log1p mean expression; box plots
- Parameters: features = CLDN5, PLCG2 (code :47); group.by = "Donor"; assays = "RNA"; slot = "data" (mean of expm1 of log-normalised values) (code :60-67); then log1p (code :84); significance stars from step-16 p_val_adj, < 0.0001 ****, < 0.001 ***, < 0.01 **, < 0.05 * (code :106-112; paper Fig. 3 legend)
- Model / reference: not applicable
- Seed: 1234 (code :23; only the point jitter is random)

### Step 21: AD GWAS gene enrichment across cell types
- Tool: Seurat 5.0.0 (version source: paper §Data processing) AverageExpression; ComplexHeatmap 2.24.1 (version source: paper §AD GWAS enrichment) (code `Figure5_AD_GWAS_Top40_Genes_Enrichment_Analysis.Rmd`)
- Figure: Fig. 5A
- Path: trunk
- Input: `Vascular_Astrocytes_Microglia.rds` (code :38; vascular cell types from GSE327289 plus microglia and astrocytes whose source is UNSPECIFIED and not in GSE327289; cell-type column `cell_type`); gene list `GWAS_Complete_GeneList.xlsx`, 651 genes from Yang et al. 2022 (code :61; not supplied)
- Output: gene × cell-type z-score matrix; heatmap of the top 40
- Parameters:
  - genes retained = those present in the object's rownames (588) (code :64)
  - cell types = Capillary EC, Arterial EC, Venous EC, Pericytes, SMC, Fibroblasts, PVM, Microglia, Astrocytes (immune and Unknown excluded) (code :48-52)
  - AverageExpression(group.by = "cell_type", assays = "RNA", slot = "data") (code :67-71), log1p (code :73), z-score per gene across cell types with scale() on the transposed matrix (code :76; paper)
  - top 40 genes by capillary-EC z-score (paper; code :88-89); rows shown alphabetically (code :99); colour scale −2 to 2 (code :102-105)
- Model / reference: AD GWAS gene list of Yang et al. 2022 (paper §AD GWAS enrichment)
- Seed: 1234 (code :26; no random step)
- Paper vs code: paper 588 of 651 genes "were expressed in capillary endothelial cells" (Results, Fig. 5A paragraph; Methods §AD GWAS enrichment says only "present in our single-nucleus RNA-seq dataset"); code keeps genes present in the object's rownames, with no expression threshold (`Figure5_AD_GWAS_Top40_Genes_Enrichment_Analysis.Rmd:64`); published figures/tables follow code (the code comment at `:63` gives 588 for the rownames filter, the number the paper reports). Marking: P12 and R19 do not say how this filter is judged; either side scores full pending the user's decision.

### Step 22: AD GWAS genes among capillary-EC DEGs
- Tool: R, ggplot2, ComplexHeatmap 2.24.1 (version source: paper §AD GWAS enrichment; R and ggplot2 versions UNSPECIFIED) (code `Figure5_AD_GWAS_eQTL_DEGs_Barplot.Rmd`, `Figure5_AD_GWAS_eQTL_DEGs_Heatmap.Rmd`)
- Figure: Fig. 5B, 5C
- Path: trunk
- Input: step-16 capillary-EC tables for the four diseases (code Barplot.Rmd:36-39); 651-gene GWAS list (code Barplot.Rmd:30)
- Output: up/down counts per disease (Fig. 5B); 25 × 4 heatmap (Fig. 5C)
- Parameters:
  - GWAS genes ∩ capillary-EC step-16 results with p_val_adj < 0.05 and |avg_log2FC| > 0.25 (code Barplot.Rmd:42-50; Heatmap.Rmd:42-46)
  - direction = sign of avg_log2FC; counts per disease × direction (code Barplot.Rmd:48, :62-64)
  - union across diseases (25 genes) shown for all four diseases, using each disease's full step-16 values whether significant or not (code Heatmap.Rmd:55-56, :63-77; paper)
  - transform: FC = 2^avg_log2FC; plotted value FC if FC ≥ 1, −1/FC if FC < 1 (code Heatmap.Rmd:74, :111-113; paper)
  - row order = descending mean of transformed FC across four diseases, NA (gene not tested in a disease) ignored (code Heatmap.Rmd:120-129; paper)
  - asterisk = significant by the same filter in that disease (code Heatmap.Rmd:72, :143)
  - colour range −4 to 4 (code Heatmap.Rmd:163-164)
- Model / reference: AD GWAS gene list of Yang et al. 2022 (paper)
- Seed: not applicable
- Paper vs code: paper "BH adjusted P value" for the GWAS–DEG overlap (Methods §AD GWAS enrichment); code `p_val_adj < 0.05`, Seurat's Bonferroni (`Figure5_AD_GWAS_eQTL_DEGs_Barplot.Rmd:45`, `Figure5_AD_GWAS_eQTL_DEGs_Heatmap.Rmd:45`); published figures/tables follow code (evidence as in step 16). Marking: P13 follows P8, which accepts either adjustment method.
- Paper vs code: paper orders genes by "mean scaled log2 fold change" (Methods §AD GWAS enrichment); code orders by the mean of the transformed fold change (FC if ≥ 1, −1/FC if < 1), NA ignored, not of log2FC (`Figure5_AD_GWAS_eQTL_DEGs_Heatmap.Rmd:120-129`); published figures/tables follow code (Fig. 5C legend: "ordered by mean scaled fold change"). Marking: no rubric row scores the heatmap order.

### Step 23: PSP split by amyloid β [paper-only]
- Tool: UNSPECIFIED (presumably as step 16); version UNSPECIFIED (version source: UNSPECIFIED)
- Figure: Supplemental Fig. 5 (not supplied)
- Path: branch(Supplemental Fig. 5)
- Input: GSE327289 PSP and CTRL nuclei
- Output: DEG lists for low-amyloid PSP vs CTRL and high-amyloid PSP vs CTRL (paper Results)
- Parameters: definition of "low" and "high" amyloid β = UNSPECIFIED (the amyloid measure available per donor is 3D6 IHC, `IR_3D6_Averaged`, and Thal/CERAD; which was used is not stated); group sizes = UNSPECIFIED; cell types tested = UNSPECIFIED
- Model / reference: not applicable
- Seed: UNSPECIFIED

### Step 24: eQTL in capillary EC
- Tool: Seurat 5.0.0 (version source: paper §Data processing) AggregateExpression; base R lm; broom (R and broom versions UNSPECIFIED; version source: UNSPECIFIED) (code `Figure5_AD_GWAS_eQTL_3genes_Boxplot.Rmd`)
- Figure: Fig. 5D–F
- Path: branch(Fig. 5D–F)
- Input: capillary-EC counts from GSE327289 (`CellTypeFinalAll == "Capillary EC"`, code :33); genotype dosages for 71 donors, one file per gene/SNP named `<gene>_<chr>_<pos>_71donors.csv` (code :40-42; Illumina Global Diversity Array v1, call rate ≥ 0.99, GenomeStudio 2.0, paper §Donor Genotyping) — not public; SNP list `all_559_snp_positions_GRCh37_hg19.csv` (code :212) — not supplied
- Output: per-gene Dosage β, SE, t, P (`eQTL_lm_results.csv`); box plots for 3 genes
- Parameters:
  - pseudobulk = AggregateExpression(group.by = "Donor", assays = "RNA", slot = "counts") (code :96-102); CP10K = counts / donor library size × 10,000 (code :105-110); log1p (code :113) (paper says "normalization and log1p")
  - genes tested = every genotype file, one SNP per gene (code :126-135); selection of SNPs per gene UNSPECIFIED; the GWAS-DEG list read at :119-120 is not used to filter
  - Sex_numeric = 1 if "M" else 0 (code :147); Diagnosis releveled to CTRL (code :156)
  - genotype classes with fewer than 3 donors dropped (code :158-160) [code-only]
  - model = expression ~ Dosage + Age + Sex_numeric + Diagnosis (paper §eQTL analysis; code :162-163)
  - reported significance = nominal P of Dosage (paper; code :176); BH computed but not used (code :187)
  - 7 of 25 genes chosen as "biologically interesting" by hand, of which 3 nominally significant: BSG, EFNA1, HMCN1 (code comment :194; :201)
- Model / reference: SNP positions on GRCh37/hg19 (code :212 file name)
- Seed: not applicable to the model; plot jitter seed = 42 (code :269)
- Paper vs code: paper "Genes with nominally significant associations were visualized", model Expression ~ Dosage + Age + Sex + Diagnosis (Methods §eQTL analysis); code also drops genotype classes with fewer than 3 donors (`Figure5_AD_GWAS_eQTL_3genes_Boxplot.Rmd:158-160`), computes BH but reports nominal P (`:176`, `:187`), and plots 3 genes chosen from 7 hand-picked of 25 (`:194`, `:201`), so other nominally significant genes, if any, are not shown; published figures/tables follow code (Fig. 5D–F show only BSG, EFNA1 and HMCN1). Marking: branch step with no rubric row (genotypes not public).

### Step 25: Gene–protein correlation
- Tool: Seurat 5.0.0 (version source: paper §Data processing) AverageExpression; stats cor.test(method = "spearman") (R version UNSPECIFIED) (paper §Protein-to-gene expression correlations; code `Figure4_Gene_Protein_Levels_Correlation.rmd`)
- Figure: Fig. 4C, 4F, 4I
- Path: branch(Fig. 4C/F/I)
- Input: endothelial nuclei (`MajorCellType == "Endothelial"`, all three zones; code :35) of donors with IHC (15 donors, 3 per diagnosis; code :63-64 keeps donors shared with the protein table); per-donor protein intensities `Average_ID_Expression_Protein_EC.csv` (code :37) — not public
- Output: Spearman rho and P per gene
- Parameters: features = HSP90AA1, PLCG2, HLA-A (code :56); AverageExpression(group.by = "Donor", assays = "RNA", slot = "data") (code :82-88) then log1p (code :103); Shapiro–Wilk normality check before choosing Spearman (code :131-143) [code-only]; cor.test(method = "spearman", exact = FALSE) (code :152-154)
- Model / reference: not applicable
- Seed: not applicable

## C. Results and conclusions
| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | Vascular-associated nuclei identified | 37,265 nuclei: endothelial 10,653; PVM 7,240; immune 6,999; pericytes 5,161; fibroblasts 3,751; unknown 2,515; SMC 946 (Fig. 1E) | 0, 10, 12 |
| R2 | Endothelial cells split into arterial, capillary and venous; capillary EC the majority | proportions in Supplemental Fig. 3 (not supplied) | 14 |
| R3 | Twelve fine categories | Capillary EC, Venous EC, Arterial EC, SMC, Pericytes, PVM, Fibroblasts, CD4 T, CD8 T, other T, NK, Unknown (Fig. 2A) | 13, 14 |
| R4 | Capillary EC proportion lower in each tauopathy than in AD; slight non-significant trend AD > CTRL | Dunn BH: AD vs CBD, AD vs PiD, AD vs PSP each *** (Fig. 2B); donor means about 38 % AD, 27 % CTRL, 8–17 % tauopathies (read from figure) | 15 |
| R5 | Pericytes over-represented in CBD and PSP vs AD | CBD vs AD *, PSP vs AD ** (Fig. 2C) | 15 |
| R6 | PVMs over-represented in PiD and PSP vs AD | PiD vs AD *, PSP vs AD *** (Fig. 2D) | 15 |
| R7 | DEG numbers per cell type and disease | Capillary EC AD 242, CBD 105, PiD 90, PSP 123; pericytes AD 25, CBD 191, PiD 331, PSP 11; fibroblasts AD 85, CBD 76, PiD 4, PSP 0; PVM AD 66, CBD 110, PiD 71, PSP 10 (Fig. 3A–D) | 16, 17 |
| R8 | Capillary EC most affected in AD and PSP; pericytes most affected in PiD and CBD; no DEGs in SMC; PSP has few DEGs outside capillary EC; immune cells show DEGs in CBD | as R7; Supplemental Fig. 4 | 16, 17 |
| R9 | Capillary-EC DEGs shared by all four diseases | 3: CLDN5, HSP90AA1, RPL3; shared by the three tauopathies: 7 (adds CLIC1, H3F3B, MALAT1, PLCG2). Recomputed from the Supplementary Table: the distinct-mode CBD∩PiD∩PSP-only bar is 7 (AC119673.2, CLIC1, FP236383.3, FP671120.4, H3F3B, MALAT1, PLCG2); the full three-tauopathy intersection is 10 (see step 17 Discrepancy) | 17 |
| R10 | No gene shared by all four diseases in pericytes, fibroblasts or PVM | Fig. 3B–D | 17 |
| R11 | Heat shock genes up in AD capillary EC; heat shock pathway enriched up across diseases | HSPA1A 2.28, HSPA1B 2.19, HSPH1 2.03, HSP90AA1 1.66 log2FC in AD; HSP90AA1 up in all four; "Cellular response to heat stress" padj AD 1.5e-3, CBD 1.8e-2, PiD 0.14, PSP 1.2e-8 (Fig. 3E, supplement); pericytes HSP90AA1 up in PiD and PSP, log2FC 0.87–0.91 | 16, 18, 19 |
| R12 | Ribosomal genes up in AD, down in tauopathies | AD "cytosolic ribosome" up, padj 4.2e-34; CBD down, padj 3.3e-15; RPL3 down in CBD (−0.83), PiD (−0.41), PSP (−0.67), up in AD (0.35); AD-up genes named in Results include RPS11, RPS13, RPS27, RPS27A (40S) and RPL3, RPL9, RPL23A, RPL41 (60S) | 16, 18, 19 |
| R13 | Metallothioneins up only in AD | MT1E, MT2A, MT1X, MT1M, MT1F; "Metallothioneins bind metals" padj 4.3e-7 in AD (Fig. 3G) | 16, 18, 19 |
| R14 | MHC class I genes down in CBD and PSP; HLA-B up in AD | HLA-A/B/C/E log2FC −0.49 to −1.30 in CBD, −0.45 to −0.84 in PSP; HLA-B +0.48 in AD; not changed in PiD (Fig. 3H) | 16, 18, 19 |
| R15 | CLDN5 up in AD, down in all tauopathies (capillary EC) | log2FC AD +0.26, CBD −0.83, PiD −0.67, PSP −0.92 (supplement; Fig. 3I) | 16, 20 |
| R16 | PLCG2 up in tauopathies, unchanged in AD (capillary EC) | log2FC CBD +1.85, PiD +1.42, PSP +1.23; AD −0.63 not significant (Fig. 3J) | 16, 20 |
| R17 | PSP low- and high-amyloid groups give nearly identical DEGs | Supplemental Fig. 5 | 23 |
| R18 | AD GWAS genes expressed and enriched in capillary EC | 651 genes, 588 present; top 40 capillary-EC-enriched (Fig. 5A, read from page image): ADAR, AP2B1, ARAP3, BSG, CCDC50, CCDC60, CDC42EP3, CDCA4, CDR2L, CLIC5, COX7A1, DDX18, EFNA1, EMP2, ENPP4, HBEGF, HMCN1, ITGA1, ITGA6, KCTD2, LRP8, MRPS15, NAA60, NDUFV2, NR3C2, PCDH1, PLEKHG1, POLR2E, PRKCE, PSMC5, RFC3, RHOC, SAP30L, SAV1, SPC25, TMEM106B, TSPAN13, TXNL1, UBB, UBE2Q1 | 21 |
| R19 | AD GWAS genes among capillary-EC DEGs | AD 14 (9 down, 5 up); CBD 6 (4 down, 2 up); PiD 4 (1 down, 3 up); PSP 5 (3 down, 2 up); union 25; most unique to one disease (Fig. 5B–C) | 22 |
| R20 | eQTLs in capillary EC | BSG β −0.30, P 9.8e-4; EFNA1 β −0.12, P 7.8e-3; HMCN1 β −0.11, P 0.048; each allele associated with lower expression (Fig. 5D–F) | 24 |
| R21 | Gene–protein correlation in endothelial cells | HSP90AA1 significant positive Spearman correlation; PLCG2 none; HLA-A not significant (Fig. 4C/F/I) | 25 |
| R22 | DEG numbers in the other cell types (Supplemental Fig. 4; Supplementary Table "Master Sheet", recomputed with p_val_adj < 0.05 and abs(avg_log2FC) > 0.25) | AD/CBD/PiD/PSP: Venous EC 16/6/1/2; Immune 15/34/4/11; CD8 T 4/0/2/1; NK 0/4/1/2; CD4 T 0/1/0/0; other T 0/1/0/0; Arterial EC 0/0/0/0; SMC 0/0/0/0. The Results sentence "significantly up- and down-regulated genes were observed in all vascular cell types in each disease" is contradicted by these zeros (SMC, Arterial EC, Fibroblasts in PSP) | 16, 17 |
| R23 | Representative pathway per group and disease in capillary EC (Fig. 3E–H; Supplementary Table "Capillary EC Pathways", `Selected == "Yes"`) | Heat shock: "Cellular response to heat stress" (R-HSA-3371556) up in all four, padj AD 1.5e-3, CBD 0.018, PiD 0.14, PSP 1.2e-8. Ribosomal: AD "cytosolic ribosome" up 4.2e-34; CBD "cytosolic ribosome" down 3.3e-15; PiD "GTP hydrolysis and joining of the 60S ribosomal subunit" down 8.2e-3; PSP "cytosolic large ribosomal subunit" down 0.054. Metallothioneins: AD "Metallothioneins bind metals" up 4.3e-7; CBD "transition metal ion transport" down 0.034; PiD "sequestering of metal ion" down 0.082; PSP same term down 0.18. Immune: AD "Antigen Presentation: Folding, assembly and peptide loading of class I MHC" up 9.8e-3; CBD "MHC protein complex" down 1.9e-7; PiD "myeloid cell activation involved in immune response" down 0.26; PSP "antigen processing and presentation of endogenous peptide antigen via MHC class I via ER pathway, TAP-independent" down 1.4e-5 | 18, 19 |
| C1 | Heat shock upregulation is a conserved cerebrovascular stress response across AD and primary tauopathies | R11; HSP90AA1 protein raised in AD, PiD and PSP endothelial cells by immunofluorescence (wet lab) | 16–19 |
| C2 | Cerebrovascular remodelling differs between AD and primary tauopathies: capillary EC relatively more abundant in AD; pericytes and PVM more abundant in tauopathies | R4–R6; supported by light-sheet vessel segments and length higher in AD than tauopathies (wet lab) | 15 |
| C3 | Disease-specific transcriptional programmes: AD-specific CLDN5 increase, ribosomal, metallothionein and immune-signalling changes; PLCG2 increase specific to tauopathies | R12–R16 | 16–20 |
| C4 | Capillary EC express many AD risk genes, and these are dysregulated most in AD but also in tauopathies, mostly disease-specifically | R18, R19 | 21, 22 |
| C5 | Variation at the BSG, EFNA1 and HMCN1 loci may contribute to cell-type-specific expression differences that affect disease risk | R20 (nominal P, no multiple-testing correction; 3 of 7 hand-picked genes) | 24 |
| C6 | Capillary-EC gene expression changes in PSP are likely independent of incidental amyloid β pathology | R17 | 23 |
| C7 | Capillary EC are the vascular cell type most affected across diseases; pericytes most affected in PiD and CBD; SMC unaffected | R7, R8, R22 | 16, 17 |

## D. Provenance
- PDF pages for methods: 5–10 (Methods), 11–14 (Results), 22–23 (Table 1, transcribed by hand into paper.md), 24–31 (figure legends; Fig. 1E, 2, 3, 5 panels read from page images).
- Traceability: no supplementary methods exist; all trunk parameters come from the main Methods or from scripts that build the trunk panels. Step 23 (PSP amyloid split) is a branch with no stated method. Steps 24 and 25 are branches; their normalisation (CP10K pseudobulk, step 24) is not attributed to the trunk. The DEG adjusted-P method is attributed from the Supplementary Table values (Bonferroni), not from the paper's text (BH).
  - Supplement-sourced trunk parameters checked (review pass): (a) step 16 p_val_adj = Bonferroni and the step-17 recount of Fig. 3A–D, from the Supplementary Table DEG sheets: the Results sentences for Fig. 3A and Fig. 3E/3I cite "Supplemental Table 1", which is this workbook, so the pointer exists — kept on trunk; (b) step 18 ontology = BP and CC and the BgRatio-based universe note, from the "Capillary EC Pathways" sheet: same Results pointer (Fig. 3E paragraph cites Supplemental Table 1), and the sheet is the output of trunk step 19 itself — kept on trunk; (c) step 19 non-simplified input, from the same sheet — kept on trunk; (d) the README's "p_val < 0.05" DEG definition is not applied to any step (it contradicts the figures). No parameter was moved between trunk and branch blocks.
  - Branch-only sources: CP10K normalisation and the < 3-donor genotype filter (step 24 script) and the Shapiro–Wilk/Spearman settings (step 25 script) are reached only from Fig. 4C/F/I and Fig. 5D–F and stay on those branch blocks.
- Least certain trunk parameters: the multiple-testing correction for DE (paper BH vs data Bonferroni); the enrichment database and universe (paper GO only vs supplement GO + Reactome, universe unstated); the immune annotation method (code comment only).
- Supplementary files read: Supplementary_Table.xlsx (README, four DEG sheets, Capillary EC Pathways, Master Sheet). Review pass recomputed from it: DEG counts per cell type and disease (all Fig. 3A–D counts reproduced with p_val_adj < 0.05 and abs(avg_log2FC) > 0.25; nominal P gives 1,560/2,199/2,494/2,093 for capillary EC, so the README definition does not match), the four-disease and three-tauopathy capillary-EC intersections, the log2FC values in R11, R14–R16, and the `Selected` pathway rows in R23.
- Wet-lab statistics (IHC linear mixed model for Fig. 4B/E/H, Welch t-tests on light-sheet vessel features for Fig. 2F, Kruskal–Wallis/Wilcoxon for Fig. 1B/C) are deliberately not steps in this file.
- Code files read: all 18 scripts in `code/Vascular-AD-Tauopathy/scripts/` — `Vascular_Cells_FindAllMarkers.R`, `Endothelial_Cells_FindAllMarkers.R` (cluster markers); `Vascular_Cells_FindMarkers.R`, `Endothelial_Cells_FindMarkers.R` (DE); `Figure1_*` (UMAP, marker violins, wet-lab tau/3D6 plots); `Figure2_*` (proportions and tests); `Figure3_*` (UpSet, pathway grouping, CLDN5/PLCG2); `Figure4_Gene_Protein_Levels_Correlation.rmd`; `Figure5_*` (GWAS heatmap, GWAS DEG bar plot and heatmap, eQTL).
- Could not open or resolve: SupplementalFigures.docx (not supplied; Supplemental Figs. 1–5); no QC, doublet, normalisation, integration, clustering, annotation, DEG-filtering or GO-enrichment script in the repository; `GWAS_Complete_GeneList.xlsx`, `Vascular_Astrocytes_Microglia.rds`, genotype files and protein table are referenced by the code but not public.
