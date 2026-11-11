# Ground truth: Astrocytes along the spatiotemporal progression of Alzheimer's disease

Source: Serrano-Pozo A, Li H, Li Z, et al. Astrocyte transcriptomic changes along the spatiotemporal progression of Alzheimer's disease. Nat Neurosci 27:2384–2400 (2024). DOI 10.1038/s41593-024-01791-4. Code: https://github.com/mindds/ad-progression-study at c21eecdc4a6d871955c42d7d8fe51304bf46a116 (tag `ADProgression`, 13 Aug 2024). The paper cites the repo plus Zenodo 10.5281/zenodo.13315411 but pins no commit. The tag was chosen as the release nearest the Zenodo date. Default-branch HEAD on 2026-11-11 (bd7edaa) differs only in README.md.

Data accessions: GSE268599 holds the 146 NeuN−/OLIG2− per-library filtered 10x count matrices, the input for the agent under test. Raw reads are in SRA PRJNA916657, which is not given to the agent. External datasets for the Fig. 7 branch: syn18485175 (Mathys), GSE138852 (Grubman), syn21125841 (Zhou), GSE147528 (Leng), GSE157827 (Lau), GSE160936 (Smith), GSE167494 (Sadick), GSE243292 (Dai), SEA-AD portal. Per-sample Aβ and pTau/tau measures are not public in any supplied file. They are in the authors' metadata `AD_progression_meta.csv` and `sample_metadata.csv`, which are referenced in the code but not shipped.

## A. Workflow (decision level)

0. Input — the repository starts from per-region Seurat objects (`EC_rPCA.Rdata`, `BA20-rPCA-clear-preprocessed.RData`, `BA46_rPCA.Rdata`, `V2_rPCA.Rdata`, `V1_rPCA.Rdata`) that are already Cell Ranger-processed, QC-filtered, rPCA-integrated and cell-type annotated, all by the authors with code that is not in the repository. The agent under test starts from GSE268599: per-library Cell Ranger filtered matrices of NeuN−/OLIG2− nuclei, cell-called, no QC. {trunk}
1. Read alignment and counting — Cell Ranger 3.0.0, pre-mRNA reference, GRCh38, default settings [upstream relative to GSE268599] [paper-only] {trunk}
2. Per-region nucleus QC — Seurat 4.3.0 — remove nuclei with < 200 genes, > 20,000 UMIs or > 15 % mitochondrial reads [paper-only] {trunk}
3. Per-region integration across donors and clustering — Seurat 4.3.0 rPCA integration on the top 2,000 HVGs to remove donor effects; log-normalise, scale, PCA, UMAP, clustering [paper-only] {trunk: Fig. 1b}
4. Cell-type annotation per region — marker expression: astrocytes ADGRV1/ALDH1L1/AQP4/GFAP; microglia CD74/P2RY12; endothelial CLDN5/VWF; neurons GRIA1/GRIK2; oligodendrocytes MOBP/PLP1 {trunk: Fig. 1b,c}
5. Astrocyte gene and nucleus filters — keep 18,283 protein-coding genes with summed count > 100 in ≥ 30 % of samples; keep nuclei with < 25,000 UMIs (multiplets) and > 2,000 detected genes [paper-only] [paper≠code] {trunk}
6. Per-region astrocyte re-integration and subclustering — Seurat CCA anchors across donors (2,000 vst HVGs), 50 PCs, clustering at resolutions 0.1–1.0; LR markers with donor as latent variable. Downstream use: removal of a "cluster group" before merging the regions (inferred from file name) [paper≠code] {trunk}
7. Regional DE in the 8 stage 1 donors — rPCA-integrated control astrocytes; FindAllMarkers by region (LR test, Donor.ID latent); up: padj < 0.05, log2FC > 0.26 (FC > 1.2), pct.1 > 0.5; down: log2FC < −0.16 in code, FC < 0.8 in paper [paper≠code] {trunk: Fig. 2a,b}
8. Clustering and enrichment of control astrocytes — Seurat FindClusters resolution 0.4; FindAllMarkers; hypergeometric test against MSigDB [paper-only] {branch: none shown}
9. pTau/tau association in stage 1 astrocytes — MAST mixed zero-inflated model `~ pTau/tau + (1|donor/region) + cngeneson + pc_mito` (glmer, no empirical Bayes) on genes detected in > 20 % of nuclei with standardised variance > 0.2; FDR < 0.05 {trunk: Fig. 2d}
10. EC signature versus pTau genes — Venn overlap of EC-specific up/down genes with pTau-positive/negative genes {trunk: Fig. 2e}
11. Merge astrocytes of all regions and donors — object `ast_all.brain.regions_cluster.group_removed` [code-only detail: a cluster group removed] {trunk}
12. Spatial DE between adjacent regions — Seurat FindMarkers, LR test, latent variables pathology stage + Donor.ID; padj < 0.05, |logFC| > 0.25, pct > 10 %; union = 504 genes [paper≠code] {trunk: Fig. 3a}
13. Spatial trajectory gene sets — per donor × region mean expression; z-score across regions within each donor; mean over donors per region; spectral clustering (SNFtool, K = 6) of a Euclidean-distance similarity {trunk: Fig. 3a; Supp. Data 4}
14. Gene-set association with local Aβ and pTau/tau — linear mixed model `mean trend ~ (1|donorID) + Aβ` (or pTau/tau) [not attemptable from GSE268599] {trunk: Fig. 3b; Supp. Fig. 4c}
15. Overlap of spatial gene sets with EC/V1 control signatures — hypergeometric test {trunk: Fig. 3b; Supp. Fig. 4d}
16. Pathway annotation of spatial and temporal gene sets — GSEA-MSigDB web "investigate gene sets" overlap tool [code-only tool name] {trunk: Fig. 3c, Fig. 4b}
17. Temporal DE between adjacent pathology stages — FindMarkers LR, region latent; padj < 0.05; union = 798 genes [paper≠code] {trunk: Fig. 4a}
18. Temporal trajectory gene sets — z-score per gene across all donor × region samples; mean per stage; spectral clustering K = 6 {trunk: Fig. 4a; Supp. Data 5}
19. Overlap of spatial and temporal gene sets {trunk: Supp. Fig. 4e}
20. Subsample astrocytes for subclustering — 500 nuclei per sample (donor × region); input 70,824 nuclei; genes in ≥ 50 cells; percent.mt ≤ 10 and samples with > 100 nuclei kept [last two code-only] [paper≠code] {trunk: Fig. 5a}
21. Normalise and batch-correct the subsample — LogNormalize, vst 2,000 HVGs, scale, 20 PCs; Harmony 0.1.1 on SampleName (lambda = 1) [paper≠code] {trunk: Fig. 5a}
22. Cluster and annotate subclusters — SNN on Harmony 1:20, Louvain resolution 0.3; drop clusters ≤ 100 nuclei and UMAP outliers → 70,551 nuclei, 9 subclusters (astH0, astIM, astR0, astR1, astR2, astMet, astTinf, astNeu, astMic); the last two treated as hybrids/doublets [paper≠code] {trunk: Fig. 5a}
23. Subcluster markers — FindAllMarkers, LR test, SampleName latent, min.pct 0.1 {trunk: Fig. 5b; Supp. Data 6}
24. Subcluster pathway enrichment — ReactomePA enrichPathway (and GO BP enrichGO) on the top 200 markers with padj < 0.05 and log2FC > 0.25 [code-only tool] [paper≠code] {trunk: Fig. 5c}
25. Subcluster frequency per sample across regions and stages — Kruskal–Wallis tests (code); multiple linear regression with pTau/tau, region, sex, age and interactions (paper) [paper≠code] {trunk: Fig. 6a,b}
26. Subcluster density maps — ggplot2 stat_density_2d per region × stage {branch: Supp. Fig. 9a}
27. Enrichment of trajectory gene sets in subcluster markers — presto wilcoxauc ranking by logFC; fgsea (nPermSimple = 100,000) [code-only tools] {trunk: Supp. Fig. 9b,c}
28. Pseudotime — monocle3 1.3.1 on the Seurat UMAP with one partition; learn_graph; root = principal node closest to astH0; order_cells {trunk: Fig. 6c}
29. Genes along the trajectory — graph_test (knn) on astH0/astTinf/astR1 (3,000 nuclei each), q < 1e-5; smoothed heatmap [paper≠code] {branch: Fig. 6e}
30. RNA velocity — velocyto 0.17.17 on BAMs; scVelo 0.3.1 dynamical mode; differential kinetics test on the top 100 likelihood genes; recompute with diff_kinetics [needs reads; not attemptable from GSE268599] {trunk: Fig. 6d}
31. Cell-transition analysis — CellRank 2.0.2: kernel 0.8 velocity + 0.1 connectivity + 0.1 monocle3 pseudotime; GPCCA; stream plot {trunk: Fig. 6d}
32. Label transfer to nine public datasets — 500 astrocytes per sample, SCTransform, FindTransferAnchors / TransferData / MapQuery, present study as reference {branch: Fig. 7a}
33. Subcluster frequency by stage, all datasets — Welch t-tests, BH [paper≠code] {branch: Fig. 7b}
34. Marker overlap with published astrocyte gene sets — GeneOverlap 1.30.0 newGOM, BH {branch: Fig. 7c}
35. Read/gene depth comparison with earlier studies {branch: Supp. Fig. 1b}
36. Donor pathology staging and local pathology summary — donors grouped into four pathology stages from CERAD NP score and Braak NFT stage; per-sample Aβ (3D6 area fraction) and pTau/tau (ELISA) plotted by region × stage [plotting code-only; staging rule paper-only] {trunk: Fig. 1d; Supp. Fig. 1c; Table 1}

Tags: `[upstream]` marks a step done before the code's input existed, by whoever produced that input; `[code-only]` marks a step in the code but not the paper; `[paper-only]` the reverse; `[supplement-only]` a step described only in the supplement; `[branch-only]` a branch split out from a trunk step because its parameters differ. Every line ends with `{trunk}` or `{branch: <terminal figure>}`.

## B. Full parameter record

### Step 0: Input
- Loaded by: `code/ad-progression-study/Fig1.AB_plaque_ptau.Rmd` (per-region `*_rPCA.Rdata`); `astrocyte_integration_subclustering_and_DE.Rmd:15-16`; `Fig2...Rmd:26` (`ast_ctrl_rPCA`); `Fig3.spatial_trajectory.Rmd:21` and `Fig4.temporal_trajectory.Rmd:24` (`ast_all.brain.regions_cluster.group_removed.Rdata`, object `merged`); `Fig5_6_and_figS9...ipynb` cell 3 (`merged_counts_70824x39123.20240227.RDS`); `Fig6.Velocity_and_CellRank.ipynb` cell 7 (per-region velocyto h5ad).
- Object: Seurat v4 objects. Per-nucleus metadata includes `Donor.ID`, `Unified_region`, `Path..Group.`, `SampleName`, `Annie_Cell_Type`, Ptau.Total.Tau..A.U.., abeta_3D6, A/B/C, Braak, Sex, Age, APOE, PMI.
- Already done to it: alignment/counting (step 1, authors, paper §Bioinformatics); per-region QC, rPCA integration and annotation (steps 2–4, authors, paper §Bioinformatics, no code); astrocyte filters (step 5, authors, no code).
- Not yet done to it: everything from step 6 on.
- For the agent under test: GSE268599 per-library filtered matrices (1,230,371 barcodes × 36,601 features, raw counts, no nucleus QC, no labels; `/home/claude/cdc/data_readme.md`). Step 1 is `[upstream]` for that layer. Steps 2–5 are not yet done. Discrepancy: 36,601 features correspond to a newer GRCh38 annotation than the one shipped with Cell Ranger 3.0.0 (33,538 genes), and the subclustering input has 39,123 features. The deposited matrices may therefore have been produced with a different reference or Cell Ranger version from the one the Methods state. Not resolvable from the files here.
- Evidence: README.md ("Input data: Seurat objects of each brain region. Data will be available upon request"); data_readme.md row for GSE268599.

### Step 1: Read alignment and counting [upstream for GSE268599] [paper-only]
- Tool: Cell Ranger 3.0.0 (version source: paper §Bioinformatics)
- Figure: none (feeds step 2)
- Path: trunk
- Input: FASTQ (PRJNA916657). Output: per-library filtered feature-barcode matrices.
- Parameters: default settings; "pre-mRNA package" (intron-inclusive reference) (paper §Bioinformatics)
- Model / reference: human GRCh38, pre-mRNA (paper). Annotation release UNSPECIFIED.
- Seed: n/a

### Step 2: Per-region nucleus QC [paper-only]
- Tool: Seurat 4.3.0 (version source: paper §Bioinformatics; Reporting Summary)
- Figure: none (feeds step 3)
- Path: trunk
- Input: per-library matrices, grouped by region. Output: QC-passed nuclei per region.
- Parameters:
  - min genes per nucleus = 200 (remove < 200) (paper)
  - max UMIs per nucleus = 20,000 (remove > 20,000) (paper)
  - max mitochondrial fraction = 15 % (remove > 15 %) (paper)
  - min cells per gene = UNSPECIFIED
  - doublet detection: UNSPECIFIED. The paper mentions an "estimated doublet score" for astNeu/astMic (Results) but names no tool, and none is in the code.
- Seed: n/a

### Step 3: Per-region integration and clustering [paper-only]
- Tool: Seurat 4.3.0 reciprocal PCA (rPCA) integration (paper)
- Figure: Fig. 1b (UMAP per region)
- Path: trunk
- Input: QC'd nuclei per region, split by donor. Output: integrated object per region (`*_rPCA.Rdata`).
- Parameters:
  - integration features = top 2,000 HVGs (paper)
  - integration batch = donor ("remove donor-specific effects") (paper)
  - normalisation = log-normalisation (paper)
  - number of PCs = UNSPECIFIED ("chosen" from PCA)
  - clustering algorithm and resolution = UNSPECIFIED
  - UMAP parameters = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 4: Cell-type annotation
- Tool: manual, by marker expression (paper; `Fig1.cell_type_annotation.Rmd:68-83`)
- Figure: Fig. 1b,c
- Path: trunk
- Input: clustered per-region objects. Output: `Annie_Cell_Type` labels (astrocytes, microglia, endothelial, neurons, oligodendrocytes).
- Parameters:
  - astrocyte markers = ADGRV1, ALDH1L1, AQP4, GFAP (paper §Bioinformatics; Results)
  - other markers shown = CD74, P2RY12 (microglia); CLDN5, VWF (endothelial); GRIA1, GRIK2 (neurons); MOBP, PLP1 (oligodendrocytes) (`Fig1.cell_type_annotation.Rmd:68-83`; marker table `Example_Data/celltype_markers_ASP.csv` not shipped)
  - cluster-to-type rule = UNSPECIFIED
- Seed: n/a

### Step 5: Astrocyte gene and nucleus filters [paper-only]
- Tool: UNSPECIFIED (Seurat/R implied)
- Figure: none (feeds steps 6, 7, 11)
- Path: trunk
- Input: astrocyte nuclei per region. Output: filtered astrocyte matrices.
- Parameters (paper §Bioinformatics):
  - genes = protein-coding only (18,283 genes)
  - gene expression filter = summed count > 100 in at least 30 % of samples (example: 11,148 genes kept for BA20)
  - nucleus filter = < 25,000 UMIs after gene filtering ("to exclude multiplets") and > 2,000 genes detected (example: 70,984 nuclei for BA20)
- Note: the 70,984 BA20 nuclei after filtering are far fewer than the 122,591 BA20 astrocytes in Supp. Data 1. The 629,755 / 628,943 totals therefore count astrocytes before this filter.
- Paper vs code: paper restricts all downstream analyses to 18,283 protein-coding genes (Methods §snRNA-seq processing and cell type identification); code ships no filter step, and its step 20 input carries 39,123 features filtered only by `min.cells = 50` (`Fig5_6_and_figS9...ipynb` [3], [4]), with no biotype filter anywhere in the repository; published figures/tables follow code for steps 7 and 20–23 and paper for steps 11–18 (Supp. Data 2, the step 7 output in MOESM4, has 57 of 694 rows that are lncRNA/antisense/clone-ID genes, e.g. NR2F2-AS1, LINC00609, AC068587.4; Supp. Data 6, the step 23 output in MOESM8, has 627 of 6,136, e.g. LINC01727, F11-AS1; Supp. Data 4 and 5, steps 13 and 18, have none; checked by gene-name pattern, not by biotype lookup). Marking: P5 accepts any gene-expression floor and does not penalise keeping non-coding genes, so either side scores full pending the user's decision.
- Seed: n/a

### Step 6: Per-region astrocyte re-integration and subclustering
- Tool: Seurat (4.3.0) CCA anchor integration (paper; `astrocyte_integration_subclustering_and_DE.Rmd:26-53`)
- Figure: none in the final paper (old per-region subclustering; `backup/correlation_analysis_ast_subclusters.Rmd` is the superseded spectral mapping of subclusters across regions)
- Path: trunk. Inferred: the merged object used in steps 11–18 is named `..._cluster.group_removed`, so per-region clusters were used to remove a cluster group. Which group was removed is UNSPECIFIED.
- Output: per-region CCA-integrated astrocyte object (`EC_ast_cca`) with clusters at each resolution and `../results/marker.csv` markers (code :37-53)
- Input: `EC_rPCA` subset to `Annie_Cell_Type == "astrocyte"`, split by Donor.ID.
- Parameters:
  - per-donor NormalizeData: method UNSPECIFIED (tool default is LogNormalize, scale.factor 1e4; no arguments set, code :31); FindVariableFeatures vst, nfeatures = 2,000 (code :29, :32)
  - SelectIntegrationFeatures nfeatures = 2,000; FindIntegrationAnchors with canonical correlation analysis (paper §Bioinformatics; no reduction argument set in code); IntegrateData (code :34-37)
  - ScaleData; RunPCA npcs = 50; dims 1:npc, with npc chosen from the elbow plot (value UNSPECIFIED) (code :42-46)
  - FindClusters resolution = 0.1 to 1.0 in steps of 0.1 (code :47); resolution chosen = UNSPECIFIED
  - markers: FindAllMarkers test = LR, latent = Donor.ID, min.pct 0, logfc.threshold 0 (code :52-53)
- Paper vs code: paper says the second-round CCA integration regressed out donor effects and the percentage of mitochondrial genes (Methods §snRNA-seq processing and cell type identification); code integrates across donors but regresses nothing (`astrocyte_integration_subclustering_and_DE.Rmd:42`, ScaleData with no `vars.to.regress`); published figures/tables follow undeterminable (no final figure is drawn from this step's object; it feeds only the undocumented "cluster group" removal before step 11). Marking: no rubric row scores this step, so neither side is scored.
- Seed: UNSPECIFIED

### Step 7: Regional DE in stage 1 (control) donors
- Tool: Seurat 4.3.0 FindAllMarkers (paper; `Fig2.regional_astrocyte_heterogeneity.Rmd:26-31`)
- Figure: Fig. 2a (Venn), Fig. 2b (heatmap); Supp. Data 2
- Path: trunk
- Input: `ast_ctrl_rPCA`: astrocytes of the 8 stage 1 donors from all regions (246,464 nuclei), integrated by rPCA (paper §Analysis of normal ageing brains). Output: `ast_ctrl_de.csv`.
- Parameters:
  - test.use = "LR", latent.vars = "Donor.ID", min.pct = 0, logfc.threshold = 0, min.cells.feature = 0, return.thresh = 1 (code)
  - identities = region (each region vs all others) (paper; code)
  - up-regulated: p_val_adj < 0.05, avg_log2FC > 0.26, pct.1 > 0.5 (code :47, comment "FC > 1.2" :46); paper: FC > 1.2, adjusted P < 0.05, expressed in > 50 % of cells of the region
  - down-regulated: p_val_adj < 0.05, avg_log2FC < −0.16, pct.1 > 0.5 (code :75); paper: FC < 0.8
  - region-specific sets for Fig. 2b and 2e: genes significant in exactly one region (code :184-186, :254-256, `n_sig_region == 1`; EC-specific = EC set minus the union of the other regions)
  - p-value correction = UNSPECIFIED (tool default is Bonferroni, Seurat p_val_adj; not set in code, not stated in the paper)
- Paper vs code: paper down-regulation cut-off FC < 0.8, i.e. log2FC < −0.32 (Methods §Analysis of normal aging brains); code log2FC < −0.16, i.e. FC < 0.895, with the comment "-0.16: log2(1/1.12)", a symmetric cut-off of 1.12 (`Fig2.regional_astrocyte_heterogeneity.Rmd:74-75`, again at :254 and :519); published figures/tables follow code (Supp. Data 2 "EC down genes" contains genes with log2FC −0.17 to −0.23). Marking: P7 accepts any FDR ≤ 0.05 with a modest FC cut, so either side scores full pending the user's decision; R2 counts follow the code.
- Seed: n/a

### Step 8: Clustering and enrichment of control astrocytes [paper-only]
- Tool: Seurat FindClusters / FindAllMarkers; hypergeometric test against MSigDB (paper)
- Figure: none shown
- Path: branch (no panel)
- Input: astrocytes (and other nuclei) of the 8 stage 1 donors, rPCA-integrated (paper)
- Output: control clusters with markers and MSigDB enrichments (not shown in any panel)
- Parameters: resolution = 0.4 (paper); marker test = UNSPECIFIED; MSigDB collections and version = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 9: pTau/tau association in stage 1 astrocytes
- Tool: MAST (version UNSPECIFIED; listed without version in the Reporting Summary), via the `mast_zlm` and `sum_zlm` helpers from `cell_level_model_MAST.R`, which is not in the repository (`Fig2...Rmd`, MAST chunks)
- Figure: Fig. 2d; Supp. Data 3
- Path: trunk (feeds step 10 and the EC-versus-pTau conclusion)
- Input: `seuratobj_ast_sampled_allpath_ptau_04222022.Rdata` (a subsample of astrocytes; sampling scheme UNSPECIFIED), subset to `Path..Group. == 1`, all five regions
- Output: per-gene pTau/tau coefficients and adjusted P values; 148 positive and 433 negative genes (Supp. Data 3)
- Parameters:
  - gene filter: detected (count > 0) in > 20 % of nuclei (pct_cut = 0.2, code :300) AND variance.standardized > 0.2 (var_cut, code :301) from FindVariableFeatures(nfeatures = 10,000) (code :342, :370). 5,291 genes were tested (Supp. Data 3).
  - model: paper `zlm(~ pTau/Tau + (1|donor/sample) + cngeneson + pcmito, method = "glmer", ebayes = F)`; code `~ (1|Donor.ID/Region) + ptau + cngeneson + ratio.mito` (code :410). Same structure, since sample = donor × region.
  - significance: adj.pvalue < 0.05 by sign of coef (code). Correction method inside `sum_zlm` = UNSPECIFIED (FDR per the paper).
  - The equation is typeset as an image; the extracted text was readable (see review_log).
- Note: a stale code comment says "BA20 & BA46 and path group 1,2,3"; the executed subset is stage 1, all regions.
- Not attemptable from GSE268599 (per-sample pTau/tau not provided).
- Seed: UNSPECIFIED (for the upstream astrocyte subsample; the model fit itself is deterministic)

### Step 10: EC signature versus pTau genes
- Tool: ggvenn (code `do_fig2e`)
- Figure: Fig. 2e
- Path: trunk
- Input: EC-specific up/down lists (step 7) and pTau-positive/negative lists (step 9)
- Output: Venn overlaps (Fig. 2e)
- Parameters: EC-high = EC up genes (step 7 thresholds) not up in any other region; EC-low likewise; intersected with pTau positive/negative genes from step 9 (code)
- Not attemptable from GSE268599.
- Seed: n/a

### Step 11: Merge astrocytes across regions
- Tool: Seurat (merge; code not shipped)
- Figure: none (feeds steps 12–18)
- Path: trunk
- Input: filtered astrocyte matrices of all five regions (step 5), after the per-region step 6 objects were used to remove a cluster group
- Output: `merged` with `Unified_region`, `Donor.ID`, `Path..Group.`
- Parameters: which nuclei were removed ("cluster.group_removed") = UNSPECIFIED; normalisation of the `data` slot = UNSPECIFIED (presumably LogNormalize)
- Seed: n/a

### Step 12: Spatial DE between adjacent regions
- Tool: Seurat 4.3.0 FindMarkers (`Fig3.spatial_trajectory.Rmd:46-60`)
- Figure: Fig. 3a (gene universe)
- Path: trunk
- Output: four adjacent-region DE tables (`ECvsITG_DonorID.csv` etc.) and their 504-gene union
- Input: `merged` (all 32 donors, all regions)
- Parameters:
  - contrasts = EC vs BA20, BA20 vs BA46, BA46 vs V2, V2 vs V1 (code)
  - test.use = "LR", latent.vars = c("Path..Group.", "Donor.ID") (code; the paper says "DonorID and Pathology Stage as latent variables")
  - selection: p_val_adj < 0.05 (code :66-68 for the DE-step union; :104 for the clustering input); paper adds log(FC) > 0.25 and pct > 10 % "in both regions". In code these come from the FindMarkers defaults (logfc.threshold = 0.25, min.pct = 0.1 in either group).
  - union of the four lists = 504 genes (paper; Supp. Data 4 has 504 rows). Supp. Fig. 4a says n = 512; the gap matches MT- genes dropped before plotting (code :157).
- Seed: n/a
- Paper vs code: paper keeps DEGs expressed in > 10 % of nuclei "in both regions" (Methods §Identification of gene sets following distinct spatial and temporal trajectories); code relies on the FindMarkers default `min.pct = 0.1`, which requires 10 % in either group (`Fig3.spatial_trajectory.Rmd:48-60`, selection at :66-68); published figures/tables follow code (the 504-gene union in Supp. Data 4 is the code's selection). Marking: P8 accepts any FDR ≤ 0.05 with an FC floor and R4 allows ±40 %, so either side scores full pending the user's decision.

### Step 13: Spatial trajectory gene sets
- Tool: Seurat AverageExpression; SNFtool 2.3.1 spectralClustering (paper; `Fig3...Rmd:19-122`)
- Figure: Fig. 3a; Supp. Data 4; Supp. Fig. 4a,b
- Path: trunk
- Input: `merged` (step 11) and the 504-gene union (step 12)
- Output: six spatial gene sets (Supp. Data 4; `Spatial_trajectory_gene_sets.gmt`)
- Parameters:
  - averaging: AverageExpression on the RNA assay `data` slot per Donor.ID × region (code :24-25), i.e. the mean of exp(log-normalised) − 1
  - standardisation: z-score of (ave.exp × 100) across regions within each donor and gene (code :95); then the mean of the donor z-scores per region over all stages 1–4 (code :115, :147, sel_path_group = 1:4)
  - similarity: Euclidean distance d between gene profiles; S = 1 − d / max(d) (code :125-127)
  - clustering: SNFtool::spectralClustering, K = 6 (paper; code :130 with k = 6 passed at :148; the function default at :113 is k = 5)
  - seed = 9 (code :113 default argument, set.seed(seed) at :123)
  - cluster renaming to gene sets 1–6 by visual trend (code :165-173: clusters 1–6 renamed to sets 4,3,2,1,6,5)
  - MT- genes removed from display (code :157)
- Seed: 9 (code :113, :123)

### Step 14: Gene-set association with Aβ and pTau/tau
- Tool: linear mixed-effects model; package UNSPECIFIED (not in the code)
- Figure: Fig. 3b (first two bars); Supp. Fig. 4c
- Path: trunk
- Input: per donor × region mean standardised expression of each spatial gene set (step 13); per-sample Aβ 3D6 area fraction and pTau/tau ratio (authors' metadata, not public)
- Output: association direction and P value per gene set and measure (Fig. 3b; Supp. Fig. 4c)
- Parameters: paper `meantrend ~ (1|donorID) + Aβ` OR `pTau/tau`, fitted separately per gene set and measure; unit = donor × region mean standardised expression of the set; significance threshold UNSPECIFIED (P presumably < 0.05). Gene set 4 lost significance "after controlling for brain region", so an extra model with a region term was fitted; its formula is UNSPECIFIED.
- The equation is typeset as an image (extracted text readable).
- Not attemptable from GSE268599.
- Seed: n/a

### Step 15: Overlap with EC/V1 control signatures
- Tool: hypergeometric test (paper); code not in repository
- Figure: Fig. 3b (last two bars); Supp. Fig. 4d
- Path: trunk
- Input: spatial gene sets (step 13); EC-high/low and V1-high/low lists (step 7)
- Output: enrichment P values per gene set and signature (Fig. 3b; Supp. Fig. 4d)
- Parameters: EC-high/EC-low/V1-high/V1-low from step 7; background universe = UNSPECIFIED; multiple-testing correction = UNSPECIFIED
- Seed: n/a

### Step 16: Pathway annotation of trajectory gene sets [code-only tool]
- Tool: GSEA-MSigDB web overlap tool, https://www.gsea-msigdb.org/gsea/msigdb/annotate.jsp (`README.md:29`; `Fig3...Rmd:249`; `Fig4...Rmd:200`)
- Figure: Fig. 3c; Fig. 4b
- Path: trunk
- Input: gene lists of the six spatial (step 13) and six temporal (step 18) gene sets
- Output: overlapping MSigDB gene sets per gene set; hand-picked pathways for display (`allclusters_SP_asp.csv`, not shipped)
- Parameters: MSigDB collections, version and FDR cutoff = UNSPECIFIED. Pathways were hand-picked for display (`allclusters_SP_asp.csv`, not shipped).
- Seed: n/a

### Step 17: Temporal DE between adjacent pathology stages
- Tool: Seurat 4.3.0 FindMarkers (`Fig4.temporal_trajectory.Rmd:54-58`)
- Figure: Fig. 4a (gene universe)
- Path: trunk
- Input: `merged` (step 11), identities = `Path..Group.`
- Output: three adjacent-stage DE tables and their 798-gene union
- Parameters: contrasts 4 vs 3, 3 vs 2, 2 vs 1 (Idents = Path..Group.); test.use = "LR"; latent.vars = "Unified_region" (code; the paper says Region as latent; Donor.ID is not included); selection p_val_adj < 0.05 (code) plus paper's log(FC) > 0.25 and pct > 10 % (FindMarkers defaults); union = 798 genes (paper; Supp. Data 5 has 798 rows; Supp. Fig. 4a says 806)
- Seed: n/a
- Paper vs code: paper keeps DEGs expressed in > 10 % of nuclei "in both regions" (sic, for stages; Methods §Identification of gene sets following distinct spatial and temporal trajectories); code relies on the FindMarkers default `min.pct = 0.1`, which requires 10 % in either group (`Fig4.temporal_trajectory.Rmd:54-58`); published figures/tables follow code (the 798-gene union in Supp. Data 5 is the code's selection). Region as the only latent variable agrees between paper and code. Marking: R8 allows ±40 %, so either side scores full pending the user's decision; T7 does not score the thresholds.

### Step 18: Temporal trajectory gene sets
- Tool: SNFtool 2.3.1 spectralClustering (`Fig4...Rmd:57-117`)
- Figure: Fig. 4a; Supp. Data 5
- Path: trunk
- Input: per donor × region average expression of the 798-gene union (steps 13, 17)
- Output: six temporal gene sets (Supp. Data 5; `Temporal_trajectory_gene_sets.gmt`)
- Parameters: average expression per donor × region as in step 13; z-score per gene across ALL donor × region samples (code :79, `scale(ave.exp)` by gene; no ×100 and not within donor); mean z per pathology stage (code :80); Euclidean similarity 1 − d/max(d); K = 6 (code :83, passed again at :143) and seed = 9 (code :83, set.seed at :91; spectralClustering at :98); renaming of clusters 1–6 to sets 1,6,4,5,3,2 (code :163-170)
- Seed: 9 (code :83, :91)

### Step 19: Spatial vs temporal overlap
- Tool: UNSPECIFIED (not in code)
- Figure: Supp. Fig. 4e
- Path: trunk
- Input: spatial (step 13) and temporal (step 18) gene sets
- Output: overlap matrix (Supp. Fig. 4e)
- Parameters: UNSPECIFIED
- Seed: n/a

### Step 20: Subsample astrocytes for subclustering
- Tool: Seurat 4.3.0.1 (`Fig5_6_and_figS9...ipynb` cells 1–7)
- Figure: none (feeds 21)
- Path: trunk
- Input: astrocyte nuclei of all 146 samples (pool UNSPECIFIED; the shipped file `merged_counts_70824x39123.20240227.RDS` is already the 500-per-sample subsample)
- Output: Seurat object of 70,674 nuclei × 25,802 genes
- Parameters:
  - 500 astrocyte nuclei randomly sampled per sample (donor × region) (paper); sampling seed = UNSPECIFIED; which astrocyte pool (after step 5 filters, from per-region objects) = UNSPECIFIED
  - input file `merged_counts_70824x39123` = 70,824 nuclei × 39,123 features (cell 3)
  - CreateSeuratObject min.cells = 50 → 25,802 genes (cell 4) [code-only]
  - percent.mt from "^MT-"; keep percent.mt ≤ 10 (cell 7) [code-only]
  - keep samples with > 100 sampled nuclei (cell 7) [code-only]; the per-sample count `samp_n` is computed before the percent.mt filter, so it counts nuclei pre-filter → 70,674 nuclei. This drops two samples (Fig. 6a/b show n = 144 samples).
- Seed: UNSPECIFIED (the subsampling code is not in the repository)
- Paper vs code: paper describes only a random sample of 500 astrocyte nuclei per sample, "total n = 70,551", with no further filters (Methods §Identification of astrocyte subclusters); code starts from 70,824 sampled nuclei and adds `min.cells = 50`, `percent.mt <= 10` and `samp_n > 100` (`Fig5_6_and_figS9...ipynb` [4], [7]), then the step 22 cluster-size and UMAP-outlier filters; published figures/tables follow code (70,551 nuclei and the 144 samples in Fig. 6a,b are reached only through these filters). Marking: P12 does not penalise their absence and R11 accepts 6–12 subclusters, so either side scores full pending the user's decision.

### Step 21: Normalise and batch-correct the subsample
- Tool: Seurat 4.3.0.1; Harmony 0.1.1 (paper; notebook execution counts [8], [10])
- Figure: none (feeds 22)
- Path: trunk
- Input: step 20 object
- Output: Harmony embedding (20 dimensions) keyed on SampleName
- Parameters: NormalizeData with no arguments ([8]): LogNormalize per the paper ("normalized and log transformed"); scale.factor UNSPECIFIED (tool default is 1e4); FindVariableFeatures vst nfeatures = 2,000; ScaleData default (no regression); RunPCA npcs = 20; RunHarmony group.by = "SampleName" (sample = donor × region library), lambda = 1 ([10]); theta UNSPECIFIED (tool default is 2); converged after 5 iterations (code). Paper: "top 20 principal components as input". set.seed(1) ([2]).
- Seed: set.seed(1) at notebook start ([2]); no seed passed to RunHarmony
- Paper vs code: paper corrects "batch effects due to technical variation" with Harmony on the top 20 PCs without naming the batch variable (Methods §Identification of astrocyte subclusters); code runs `RunHarmony("SampleName", lambda = 1)`, i.e. per library (donor × region), not per donor (`Fig5_6_and_figS9...ipynb` [10]); published figures/tables follow code. Marking: T9 accepts integration keyed on library or donor, so either side scores full pending the user's decision.

### Step 22: Cluster and annotate subclusters
- Tool: Seurat FindNeighbors/FindClusters, RunUMAP (notebook execution counts [13]–[21])
- Figure: Fig. 5a
- Path: trunk
- Input: Harmony embedding (step 21)
- Output: 70,551 nuclei labelled with nine subclusters; rotated UMAP
- Parameters:
  - FindNeighbors reduction = harmony, dims 1:20; FindClusters resolution = 0.3 ([13]); algorithm and n.start UNSPECIFIED (tool defaults are Louvain, 10 random starts; output log reports modularity 0.888) → 11 clusters plus 1 singleton
  - k.param for FindNeighbors = UNSPECIFIED (tool default is 20)
  - RunUMAP harmony dims 1:20, n_neighbors = 50, seed.use = 42 ([14])
  - drop clusters with ≤ 100 nuclei ([18]); remove UMAP outliers with UMAP1 ≥ 6.5 or ≤ −5 after shifting cluster 8 by −5 ([20]) → 70,551 nuclei; UMAP rotated and flipped for display
  - labels: c0 astH0, c6 astNeu, c3 astIM, c5 astMet, c2 astTinf, c8 astMic, c7 astR0, c1 astR1, c4 astR2 ([21]); naming by marker inspection (paper)
  - astNeu and astMic regarded as hybrids/doublets "although their estimated doublet score was very low" (paper); doublet tool UNSPECIFIED
- Seed: UMAP seed.use = 42 ([14]); clustering random seed not set in code (UNSPECIFIED; tool default is 0)
- Discrepancy: the Fig. 5a legend says "ten astrocyte subclusters"; the text, Fig. 5b legend and code give nine.
- Paper vs code: paper reports nine subclusters on 70,551 nuclei and describes no cluster-size or outlier filter (Methods §Identification of astrocyte subclusters; Results); code clusters at resolution 0.3 into 11 clusters plus a singleton, drops clusters of ≤ 100 nuclei (`Fig5_6_and_figS9...ipynb` [18]) and removes UMAP outliers with UMAP1 ≥ 6.5 or ≤ −5 ([20]), leaving nine labelled subclusters; published figures/tables follow code (Fig. 5a shows the nine and n = 70,551). Marking: R11 accepts 6–12 subclusters, so either side scores full pending the user's decision.

### Step 23: Subcluster markers
- Tool: Seurat FindAllMarkers (cell 109, commented out; results read from `ast_cluster_markers_by_FindAllMarkers-LR.csv`)
- Figure: Fig. 5b (dot plot of curated genes, `..._asp_top5.csv` not shipped); Supp. Data 6
- Path: trunk
- Input: step 22 object with subcluster identities
- Output: `ast_cluster_markers_by_FindAllMarkers-LR.csv` (Supp. Data 6)
- Parameters: min.pct = 0.1, test.use = "LR", latent.vars = "SampleName"; logfc.threshold = UNSPECIFIED (not set in the commented-out call; tool default is 0.25)
- Seed: n/a

### Step 24: Subcluster pathway enrichment [code-only tool]
- Tool: clusterProfiler enrichGO (BP, BH, pvalueCutoff 0.01, qvalueCutoff 0.05) and ReactomePA enrichPathway (pvalueCutoff 2, qvalueCutoff 2, i.e. unfiltered) (notebook cells with execution counts 36 and 43). Versions UNSPECIFIED.
- Figure: Fig. 5c (the Reactome results are plotted)
- Path: trunk
- Input: subcluster markers (step 23)
- Output: Reactome and GO BP enrichment per subcluster (Fig. 5c shows Reactome)
- Parameters: markers with p_val_adj < 0.05 and avg_log2FC > 0.25, ordered by log2FC; top 200 per subcluster; SYMBOL→ENTREZ via org.Hs.eg.db. Displayed pathways: R-HSA-112315 neurotransmission, R-HSA-70326 glucose metabolism, R-HSA-5661231 metallothioneins, R-HSA-190375 FGFR signalling, R-HSA-6783589 IL-6 signalling, R-HSA-5683057 MAPK, R-HSA-1474244 stress (HSF1) response, R-HSA-3371571 extracellular matrix (cell 124); reference line at −log10 FDR = 1.3.
- Seed: n/a
- Paper vs code: paper says only "pathway enrichment analysis" with no tool (Fig. 5c legend; the only enrichment method in the Methods is the MSigDB hypergeometric test of step 8, a different analysis); code uses ReactomePA `enrichPathway` and clusterProfiler `enrichGO` on the top 200 markers (`Fig5_6_and_figS9...ipynb` [36], [43]); published figures/tables follow code (Fig. 5c shows Reactome pathways). Marking: T10 accepts any over-representation test or GSEA, so either side scores full pending the user's decision.

### Step 25: Subcluster frequency across regions and stages
- Tool: R kruskal.test (code, cells 57–66); multiple linear regression (paper, not in code)
- Figure: Fig. 6a,b
- Path: trunk
- Input: per-sample subcluster counts in the 500-per-sample subsample (step 22); donor and sample metadata
- Output: per-subcluster P values for region and stage (Fig. 6a,b annotations)
- Parameters:
  - frequency = n(subcluster in sample) / n(sample) in the 500-per-sample subsample (cell 57)
  - code: Kruskal–Wallis of frequency ~ Path..Group. and frequency ~ Unified_region per subcluster
  - paper: `frequency ~ 1 + pTau/tau + region + sex + age + pTau/tau × sex + pTau/tau × region` for age and sex effects (paper §Identification of astrocyte subclusters)
  - Pairwise post hoc tests behind statements such as "astH0 reduced in EC versus all other regions" and "astMet increased in stage 3 relative to stages 1 and 2" = UNSPECIFIED for Fig. 6. The Fig. 7b present-study panel uses Welch t-tests (step 33).
- Seed: n/a
- Paper vs code: paper models frequency by multiple linear regression `frequency ~ 1 + pTau/tau + region + sex + age + pTau/tau × sex + pTau/tau × region` (Methods §Identification of astrocyte subclusters); code runs only Kruskal–Wallis of per-sample frequency by stage and by region (`Fig5_6_and_figS9...ipynb` [57], [61]) and contains no regression; published figures/tables follow code for the Fig. 6a,b annotations (the panels print Kruskal–Wallis P values) and paper for the age and sex statements (β −0.008 to 0.004; astMet β = 0.046), which have no code. The pTau term makes the regression not attemptable from GSE268599; region, stage, age and sex effects are attemptable. Marking: T11 accepts any per-sample test and R15 is scored on direction only, so either side scores full pending the user's decision.

### Step 26: Density maps (branch)
- Tool: ggplot2 3.4.2 stat_density_2d (paper; cell 35)
- Figure: Supp. Fig. 9a
- Path: branch(Supp. Fig. 9a)
- Input: UMAP coordinates and region/stage labels (step 22)
- Output: density panels (Supp. Fig. 9a)
- Parameters: geom = raster, fill = ndensity, contour = F, bins = 100; faceted by region × stage
- Seed: n/a

### Step 27: Trajectory gene-set enrichment in subclusters [code-only tools]
- Tool: presto wilcoxauc; fgsea (versions UNSPECIFIED) (cells 41–50)
- Figure: Supp. Fig. 9b,c
- Path: trunk (supports the astMet "exhausted" and astTinf interpretation)
- Input: step 22 object; spatial and temporal gene sets (steps 13, 18)
- Output: NES and adjusted P per subcluster and gene set (Supp. Fig. 9b,c)
- Parameters: per subcluster, genes ranked by wilcoxauc logFC (descending; ties by padj); gene sets from `Spatial_trajectory_gene_sets.gmt` / `Temporal_trajectory_gene_sets.gmt` (steps 13, 18); fgsea nPermSimple = 100,000; padj floored at 1e-4 for display
- Paper: "NES ... determined by gene set enrichment analysis" (Supp. Fig. 9 legend); senescence-gene test for astMet (ref. 34) P ≥ 0.4, method UNSPECIFIED
- Seed: no seed set before fgsea; only set.seed(1) at notebook start ([2])

### Step 28: Pseudotime
- Tool: monocle3 1.3.1 (paper; cells 68–83)
- Figure: Fig. 6c
- Path: trunk
- Input: step 22 object (raw counts of the 2,000 HVGs, UMAP coordinates, subcluster labels)
- Output: pseudotime per nucleus (Fig. 6c); also used as the step 31 pseudotime kernel input
- Parameters: cell_data_set from raw counts of the 2,000 HVGs (genes in pca feature loadings); Seurat UMAP coordinates imported; one artificial partition; clusters = Seurat subclusters; learn_graph(use_partition = TRUE), no other arguments set (remaining graph options UNSPECIFIED); root = get_earliest_principal_node with time_bin = "astH0"; order_cells
- Seed: UNSPECIFIED (only set.seed(1) at notebook start)

### Step 29: Trajectory genes and heatmap (branch)
- Tool: monocle3 graph_test (cells 87–106)
- Figure: Fig. 6e
- Path: branch(Fig. 6e)
- Input: step 28 cell_data_set, subset to astH0, astTinf and astR1
- Output: 1,183 trajectory genes (1,205 with curated markers); smoothed heatmap
- Parameters: subset to astH0, astTinf, astR1, downsampled to 3,000 nuclei each; graph_test(neighbor_graph = "knn"); q_value < 1e-5 → 1,183 genes, plus curated marker genes → 1,205; log-normalised expression smoothed with smooth.spline(df = 5) and z-scored; MT genes dropped
- Seed: UNSPECIFIED for the 3,000-per-subcluster downsample (`subset(..., downsample = 3000)`; tool default seed)
- Paper vs code: paper describes heatmaps of "the transitions of homeostatic astH0 astrocytes" generally (Results; Fig. 6e legend); code subsets the cell_data_set to astH0, astTinf and astR1 only (`Fig5_6_and_figS9...ipynb` [120]); published figures/tables follow undeterminable (Fig. 6e shows three triplets, astH0/astIM/astR1, astH0/astMet/astR1 and astH0/astTinf/astR1, whereas the shipped cell builds only the astTinf one, so the cell was presumably re-run with edited subsets). Marking: no rubric row scores this branch step.

### Step 30: RNA velocity
- Tool: velocyto 0.17.17 (paper); scVelo 0.3.1 (paper; notebook prints 0.3.1)
- Figure: Fig. 6d
- Path: trunk
- Output: velocity graph on the step 22 UMAP (Fig. 6d)
- Input: velocyto loom per sample from Cell Ranger BAMs, merged per region (`merged_velocyto_loom_*.h5ad`), concatenated outer → 68,924 nuclei × 62,710 features; UMAP and labels from step 22
- Parameters (`Fig6.Velocity_and_CellRank.ipynb` cells 16–22): scv.pp.filter_and_normalize(min_shared_counts = 20, n_top_genes = 2000, subset_highly_variable = False); sc.tl.pca with no arguments (n_comps UNSPECIFIED; tool default is 50); sc.pp.neighbors(n_pcs = 30, n_neighbors = 30, random_state = 0); scv.pp.moments(n_pcs = None, n_neighbors = None); recover_dynamics; velocity(mode = "dynamical"); velocity_graph; differential_kinetic_test(var_names = top 100 by fit_likelihood, groupby = clusters); velocity(mode = "dynamical", diff_kinetics = True); velocity_graph
- Not attemptable from GSE268599 (needs reads from PRJNA916657).
- Seed: random_state = 0 for neighbours; otherwise UNSPECIFIED

### Step 31: Cell-transition analysis
- Tool: CellRank 2.0.2 (paper Methods; notebook prints 2.0.2). The Reporting Summary says v2.0.22, which looks like a typo.
- Figure: Fig. 6d
- Path: trunk
- Input: step 30 AnnData with velocities; step 28 pseudotime
- Output: combined transition matrix and stream plot (Fig. 6d)
- Parameters (cells 29–40): VelocityKernel(model = "stochastic", softmax_scale = None); ConnectivityKernel; PseudotimeKernel(time_key = monocle3 pseudotime from step 28); combined = 0.8 VK + 0.1 CK + 0.1 PK (paper and code); GPCCA estimator built but macrostates/terminal states not computed in the notebook; stream plot from the combined transition matrix (T_fwd)
- Seed: n/a
- Discrepancy: the notebook renames clusters by sorted label order using obsolete names (astHR, astTFP). The paper's claims about terminal states (astMet, astTinf) rest on visual reading of the stream plot; no terminal-state computation is in the code.

### Step 32: Label transfer to public datasets (branch)
- Tool: Seurat 4.3.0 SCTransform, FindTransferAnchors, TransferData, MapQuery (paper; `Fig7...ipynb`)
- Figure: Fig. 7a
- Path: branch(Fig. 7a–b)
- Input: step 20–22 subsample as reference; nine external datasets as queries
- Output: predicted subcluster labels for external astrocytes (Fig. 7a)
- Parameters: reference = 70,674-nucleus subsample, SCTransform(vars.to.regress = percent.mt, SampleName), Harmony UMAP 1:20 with return.model; queries downsampled to 500 astrocytes per sample, mito > 5 % removed (paper; per-dataset filters vary in code, e.g. Leng nFeature 200–3000 and mt < 5, Sadick nFeature 200–7500 and mt ≤ 5), SCTransform regressing percent.mt and sample; FindTransferAnchors(dims = 1:30, reference.reduction = "pca", normalization.method = "SCT"); TransferData dims 1:30; MapQuery reduction.model = "umap"
- Data: external accessions (not GSE268599)
- Seed: UNSPECIFIED (query downsampling with `subset(..., downsample = 500)`)

### Step 33: Subcluster frequency tests across datasets (branch)
- Tool: rstatix t_test / pairwise_t_test (Welch, var.equal = FALSE); Shapiro–Wilk normality check (paper)
- Figure: Fig. 7b
- Path: branch(Fig. 7b)
- Input: per-sample predicted-label frequencies (step 32) and the present study's subcluster frequencies (step 22)
- Output: Welch test P values (Fig. 7b)
- Parameters: per sample, frequency of predicted label (missing = 0); for ≥ 3 groups pairwise Welch with Bonferroni in code, then, for the present study, comparisons involving the stage of interest re-adjusted by BH from raw p (code cells 83–110); paper: Welch, BH
- Present-study part is attemptable from GSE268599 (uses the agent's own subclusters).
- Paper vs code: paper uses two-sided Welch t-tests adjusted by Benjamini–Hochberg within each study (Methods §Comparison with other public datasets; Fig. 7b legend); code runs `pairwise_t_test(..., p.adjust.method = "bonferroni")` (`Fig7.Integration_with_public_datasets.ipynb` [11]) and then, for the present study, Mathys and SEA-AD, re-adjusts the raw P values by BH over only the comparisons against one reference stage ([33], [39], [41]); published figures/tables follow code (the present-study P values in the Fig. 7b legend are the BH re-adjusted ones). Marking: R21 is scored on direction only, so either side scores full pending the user's decision; no row scores the P values themselves.
- Seed: n/a

### Step 34: Marker-set overlap with published astrocyte signatures (branch)
- Tool: GeneOverlap 1.30.0 newGOM (paper; code cells 119–128)
- Figure: Fig. 7c
- Path: branch(Fig. 7c)
- Input: subcluster markers (step 23); published astrocyte gene sets (Supp. Data 7)
- Output: overlap odds ratios and BH-adjusted P values (Fig. 7c)
- Parameters: present-study markers avg_log2FC > 0.25, p_val_adj < 0.05, MT- removed; published gene sets per Supp. Data 7 (Grubman sets filtered LFC > 0.25, FDR < 0.05); genome.size = gs.RNASeq (21,196); BH correction (paper)
- Seed: n/a

### Step 35: Depth comparison with earlier studies (branch)
- Tool: custom R (`FigS1.comparison_with_previous_studies.Rmd`)
- Figure: Supp. Fig. 1b
- Path: branch(Supp. Fig. 1b)
- Input: per-nucleus counts of the present study and earlier datasets
- Output: depth comparison (Supp. Fig. 1b)
- Parameters: per-dataset mean total counts and detected genes per nucleus by cell type
- Seed: n/a

### Step 36: Donor pathology staging and local pathology summary
- Tool: manual staging (paper §Results "Astrocyte nuclei..."; Table 1); ggplot2 plots (`Fig1.AB_plaque_ptau.Rmd:148-175` by region, Fig. 1d; `:207-226` by stage with boxplots, Supp. Fig. 1c)
- Figure: Fig. 1d; Supp. Fig. 1c; Table 1
- Path: trunk (the stage label `Path..Group.` is the grouping variable of steps 7, 9, 13, 17, 18, 25, 33)
- Input: donor neuropathology (CERAD NP score, Braak NFT stage) and per-sample Aβ 3D6 area fraction and pTau/tau ELISA ratio (Supp. Data 1, MOESM3 sheet `Supplementary Table 1`, column `Pathology Stage`). Output: `Path..Group.` 1–4 per donor.
- Parameters:
  - stage 1 = no NPs, Braak 0/I/II; stage 2 = sparse or moderate NPs, Braak II/III; stage 3 = moderate or frequent NPs, Braak V; stage 4 = moderate or frequent NPs, Braak VI (paper §Results; Table 1)
  - "complemented with" local Aβ and pTau measures: how these entered the assignment = UNSPECIFIED
  - donors per stage = 8/8/8/8 (Table 1 sex counts; consistent with Methods 11 Braak 0–II, 5 Braak III/IV, 16 Braak V/VI)
  - Supp. Fig. 1c boxes: median, 25th–75th percentile, whiskers 5th–95th percentile (supplement legend; Results points to Supp. Fig. 1c)
  - statistical test = none (descriptive)
- Seed: n/a
- For the agent under test: GEO carries no diagnosis or Braak stage (`/home/claude/cdc/data_readme.md`); the stage labels must come from Supp. Data 1.

## C. Results and conclusions

| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | The astrocyte-enriched fraction is dominated by astrocytes, with few neurons and oligodendrocytes; microglia and endothelial cells are also present | 628,943 astrocyte nuclei (abstract); Supp. Data 1 per-sample counts sum to 629,755: EC 102,301; ITG 122,591; PFC 151,688; V2 119,300; V1 133,875 (> 100,000 per region); about 6,000 mean reads (UMIs) and about 2,500 genes per astrocyte nucleus | 2–4 |
| R2 | Regional DEGs in stage 1 astrocytes; EC and V1 have the most | 246,464 nuclei from 8 donors. EC 137 up / 152 down; V1 93 up (92 rows in Supp. Data 2) / 122 down; ITG 36 / 13; PFC 36 / 61; V2 13 / 32 (Supp. Data 2) | 7 |
| R3 | EC versus other regions: up APOE, APP, AQP4, GJA1; down ALDH1L1, LRP1B, MAPT, SLC1A2, RORB. V1 versus others: up CLU, GFAP, MAOB; down AQP4, GJA1 | gene lists in Supp. Data 2 | 7 |
| R4 | pTau/tau-associated genes in stage 1 astrocytes | 148 positive, 433 negative at FDR < 0.05 of 5,291 tested (Supp. Data 3) | 9 |
| R5 | Little overlap between the EC signature and pTau genes | 18 of 137 EC-up genes pTau-positive (incl. MAP2, SREBF1); 37 of 152 EC-down genes pTau-negative (incl. LARGE1, PTN) | 10 |
| R6 | Spatial DEGs between adjacent regions form six trajectory gene sets | 504 DEGs. GS1 n = 96, decreasing EC → V1; GS2 n = 85, increasing EC → V1; GS3 n = 52, peak at PFC; GS4 n = 120, trough at PFC; GS5 n = 81, flat EC–PFC then lower in V2/V1; GS6 n = 70, flat EC–PFC then higher in V2/V1 (Supp. Data 4) | 12, 13 |
| R7 | Spatial gene-set content | GS1: synapse (GRIA1, GRIP1, KCND2, KCNN3), cell communication (APP, AQP4, IL33), cytoskeleton (GSN, MAP2), ECM (VCAN, LAMA4), trophic (ANGPT1, EGF, NTRK2), lipid (ABCA1). GS2: glutamate (GLUL, GRIA2, NRXN1, SLC1A2), ECM (PTN). GS3: synapse (DISC1, GRIA4, GRID2), SPP1, EFNA5. GS4: cytoskeleton (GFAP, VIM, ACTB), lipid (APOE, CLU), heat shock (HSPA1A/B, HSPB1, CRYAB), metallothioneins, antioxidants (SOD2, PRDX1). GS5: GPCR signalling (GNAQ, PDE4D, PRKG1), transport (SLC1A3). GS6: motility (CXCL14, MYH9), glucose metabolism (GAPDH, LDHB, GYS1, ALDH1A1), lipid | 13, 16 |
| R8 | Association of spatial gene sets with local pathology | GS1 positive with pTau/tau; GS2 negative with pTau/tau; GS3 positive with Aβ only; GS4 negative with both but not significant after controlling for region; GS5 positive with both; GS6 negative with both (Fig. 3b; code annotation `pTau = pos,neg,ns,ns,pos,neg`, `abeta = ns,ns,pos,ns,pos,neg`) | 14 |
| R9 | Overlap of spatial gene sets with control regional signatures | GS1 enriched in EC-high and V1-low; GS2 in EC-low and V1-high; GS3 in neither; GS4 in EC-high and V1-high; GS5 in EC-low and V1-low; GS6 in V1-high (Fig. 3b; Supp. Fig. 4d) | 15 |
| R10 | Temporal DEGs between adjacent stages form six trajectory gene sets | 798 DEGs. GS1 n = 135, highest at stage 1 then low (trophic factors FGF2, HGF, IGF1R, VEGFA; MAOB; SOCS3, OSMR); GS2 n = 130, peak at stage 2 (HIF1A, CHI3L1, IL1R1, IL6R, LDLR, ELOVL5/6); GS3 n = 192, peak at stage 3 then back towards baseline at 4 (translation, heat shock/proteostasis, mitochondrial electron transport, metallothioneins, interferon/STAT3, SOD1/2); GS4 n = 120, drop at stage 3 then back towards baseline (ion transport); GS5 n = 96, rise only at stage 4 (GLUL, SLC1A2, SREBF1, NTRK2); GS6 n = 125, peak at 3 and lower at 4 but not baseline (CTSD, HSPB8, CKB, PFKP, GJA1, APOE, RORA, RXRA) (Supp. Data 5) | 17, 18, 16 |
| R11 | Minimal overlap between spatial and temporal gene sets; temporal sets show more donor-to-donor variability | Supp. Fig. 4a,e | 19 |
| R12 | Nine astrocyte subclusters from the 500-per-sample subsample | 70,551 nuclei. astH0 31,392; astR1 11,401; astTinf 10,175; astIM 8,752; astR2 2,985; astMet 1,720; astNeu 1,664; astR0 1,237; astMic 1,225 (notebook cell 40). astNeu and astMic are neuron/microglia hybrids or doublets | 20–22 |
| R13 | Subcluster programmes | astH0: glutamatergic (GLUL, GRIA2, GRM3, SLC1A2), GABAergic (SLC6A1, SLC6A11), K+ buffering (KCNJ10, KCNJ16), GJA1, ERBB4, NRXN1 (protoplasmic homeostatic). astR1/astR2: GFAP, S100B, HSF1 stress response (CRYAB, HSPA1B, HSPB8, UBC), ECM (CD44, TNC, VCAN, SERPINA3), MAOB; astR1 also ADAMTSL3, AQP1, C3, MAP1B, MAPT, SOD2; astR2 GRIA1, SPARC. astR0: reactive plus ECM (COL21A1, COL24A1, LAMA2). astIM: homeostatic genes at lower level plus DNAH7, ETNPPL, GABRB1, GLUD1, NTRK2. astMet: glucose metabolism (ENO1/2, GAPDH, HK1/2, LDHA, PDK1, PGK1, PFKP, PKM), metallothioneins, stress (BAG3, HSP90AA1, HSPA1A, HSPB1, HSPH1). astTinf: growth factors (FGF1, FGF2, FGFR2, HGF, OSMR), interleukin signalling (CHI3L1, IL1R1, IL6R, SOCS3) (Supp. Data 6) | 23, 24 |
| R14 | Subcluster frequencies | astH0 lower in EC than in all other regions, unchanged with stage. astR1 and astR2 more frequent in EC and ITG; astR1 tends to rise with stage. astR0 rises with stage and falls from EC to V1. astIM falls along the spatial axis and is reduced only at stage 3. astMet and astTinf stable across regions; astMet up specifically at stage 3; astTinf falls with stage. Age effects small (β −0.008 to 0.004); only astMet associated with sex (higher in females, P < 0.005, β = 0.046). Reactive subclusters < 25 % of astrocytes. n per region 22/31/28/31/32; per stage 30/39/36/39 samples | 25 |
| R15 | Gene-set enrichment in subcluster markers | Reactive subclusters: positive NES for spatial GS1 and GS4, negative for GS2; astH0 the opposite; astIM enriched in GS1. astTinf positive for temporal GS1–3; astMet positive for temporal GS3 and negative for GS4; astMet not enriched for senescence genes (P ≥ 0.4) | 27 |
| R16 | Pseudotime from astH0 progresses through astIM to astR0, astR1 and astR2 | Fig. 6c; 1,183 trajectory genes at q < 1e-5 in the branch heatmap | 28, 29 |
| R17 | Cell transitions: astH0 → astIM → astR1; astH0 also → astMet and → astTinf, which look like terminal states | Fig. 6d | 30, 31 |
| R18 | (branch) Label transfer: most public astrocytes map to astH0 or astR0/R1/R2; all but Grubman have astTinf; only SEA-AD has sizeable astMet; astTinf falls with stage in SEA-AD; no astMet stage effect elsewhere. Present study (Welch, BH): astMet Braak 0–II vs V P = 0.0015, III–IV vs V P = 0.0015, V vs VI P = 0.018; astTinf 0–II vs VI P = 5 × 10⁻⁴, III–IV vs VI P = 0.003, V vs VI P = 8 × 10⁻⁴ | Fig. 7a,b | 32, 33 |
| R19 | (branch) astTinf and astMet markers do not overlap published astrocyte gene sets; homeostatic and reactive markers do | Fig. 7c | 34 |
| R20 | Local pathology by region and stage | Aβ plaque load roughly constant across regions within a stage except higher in PFC at late stages (stage 3 PFC 6.869 ± 1.539, stage 4 PFC 7.556 ± 2.544 vs whole-stage means 4.072 and 4.909); pTau/tau highest in EC with EC > ITG > PFC > V2 > V1 at all stages; stage means of Aβ 0.070, 1.855, 4.072, 4.909 (Table 1) | 36 |
| C1 | In the normal ageing brain the astrocyte transcriptome differs by region: an allocortical EC signature distinct from a pTau signature, and a distinct V1 signature | R2, R3, R5 | 7, 9, 10 |
| C2 | Astrocyte gene expression parallels the hierarchical spatial progression of AD. It is partly associated with local Aβ and/or pTau (GS1/GS2 pTau, GS3 Aβ, GS5/GS6 pan-reactive) and partly explained by regional microenvironment already present in controls | R6–R9 | 12–15 |
| C3 | Along pathology stages astrocytes show successive programmes: early homeostatic/trophic, a transient intermediate response, a late-stage (Braak V) broad response (proteostasis, energy metabolism, inflammation, antioxidants) that collapses towards baseline at end stage (Braak VI). The authors read this as exhaustion with chronic exposure | R10 | 17, 18 |
| C4 | astIM is a transitional state between homeostatic and reactive astrocytes, so homeostatic and reactive are dynamic states, not fixed subpopulations | R13, R14, R16, R17 | 22–31 |
| C5 | astMet (exhausted: glucose metabolism, metallothioneins, stress; frequency peaks at stage 3 and falls at stage 4) and astTinf (trophic/inflammatory; declines with stage) are terminal states off the canonical homeostatic-to-reactive path. Wet-lab support: RNAScope for HSPB1 in V2 rises at stage 3 and falls at stage 4 (Supp. Fig. 10); plaque-centred immunostaining shows reactive markers concentrated around plaques (Fig. 5d,e) | R14, R15, R17, R18 | 22–33 |

Wet-lab context for section C only: AQP4 and GJA1 protein are higher in EC than in V1 in 11 control donors (paired t-test, P = 0.05 and 0.0036; Fig. 2c), supporting C1.

## D. Provenance

- PDF pages for methods: online Methods section (paper.md lines 503–597; journal pages after 2399). Results paper.md lines 40–300; figure legends inline. Reporting Summary paper.md lines 658–770 (software versions).
- Traceability:
  - Step 7 down-regulation cutoff: paper FC < 0.8 vs code log2FC < −0.16. The published Supp. Data 2 follows the code, so the trunk uses the code value, with the paper value recorded.
  - Step 25 test: the Fig. 6a,b legends carry no test name. The code annotates the panels with Kruskal–Wallis; the paper's regression formula is reached from Methods §Identification of astrocyte subclusters, which the Results sentence on age and sex effects points to. Both are recorded on the trunk; the regression applies to the age and sex statements.
  - Step 33 Welch/BH: this comes from the Fig. 7b legend and the Methods §Comparison with other public datasets. It was not moved to step 25, so the Fig. 6 pairwise statements keep an UNSPECIFIED post hoc test.
  - Step 32 mito > 5 %: a branch parameter (Fig. 7 external datasets). It is not applied to the trunk subsample, which uses ≤ 10 % in code.
  - Step 29 graph_test q < 1e-5 and the three-subcluster subset: this is the Fig. 6e branch and does not apply to the step 28 trunk pseudotime.
  - Supplement-sourced trunk parameters checked against Results pointers (this review): step 12/18 gene counts 512/806 (Supp. Fig. 4a, pointed by Results "Supplementary Fig. 4a"); step 14 mixed model P values (Supp. Fig. 4c, pointed with Fig. 3b); step 15 (Supp. Fig. 4d, pointed); step 19 (Supp. Fig. 4e, pointed); step 27 NES/GSEA (Supp. Fig. 9b,c, pointed by Results "Supplementary Fig. 9b,c"); step 36 box-plot definition (Supp. Fig. 1c, pointed). All have pointers; no parameter was moved.
  - Default-only values replaced by UNSPECIFIED (this review): step 6 NormalizeData method; step 7 Bonferroni correction; step 21 scale.factor and Harmony theta; step 22 clustering algorithm, n.start and k.param.
  - Notebook cell references: in `Fig5_6_and_figS9...ipynb` the execution counts are not monotonic and the draft mixed positional and execution numbering. References written `[n]` are execution counts (checked in the final review); plain "cell n" references are approximate positions, and each value they support was confirmed by content.
  - Default-only values replaced by UNSPECIFIED (final review): step 23 logfc.threshold; step 28 learn_graph options; step 30 sc.tl.pca n_comps.
- Paper vs code (software versions, no single step, not tagged in section A): paper R 4.0.2, Python 3.8.5 and Seurat 4.3.0 (Reporting Summary; Methods); code notebooks run Seurat 4.3.0.1 under R ≥ 4.1 (a warning names R 4.1.3) and a Python 3.9 kernel (`Fig5_6_and_figS9...ipynb`, `Fig6.Velocity_and_CellRank.ipynb`); published figures/tables follow code (the notebooks hold the figure outputs). Marking: no rubric row scores versions.
- Least certain trunk parameters: (1) how nuclei were chosen for the merged astrocyte object of steps 11–18 (which "cluster group" was removed); (2) the per-region rPCA PCs and clustering resolution (step 3), with no code; (3) the MAST input subsample (step 9) and the correction inside `sum_zlm`.
- Supplementary files read: supplement.md (Supp. Figs 1–10 legends); MOESM3 (Supp. Data 1: donor table, QC/library sheet); MOESM4 (Supp. Data 2: control region DEGs); MOESM5 (Supp. Data 3: MAST pTau results); MOESM6 (Supp. Data 4: spatial gene sets); MOESM7 (Supp. Data 5: temporal gene sets); MOESM8 (Supp. Data 6: subcluster markers); MOESM9 (Supp. Data 7: public gene signatures).
- Code files read: README.md (workflow order); Fig1.cell_type_annotation.Rmd (Fig. 1b,c, markers); Fig1.AB_plaque_ptau.Rmd (metadata assembly, Fig. 1d); astrocyte_integration_subclustering_and_DE.Rmd (step 6); gene_marker_data.Rmd and backup/correlation_analysis_ast_subclusters.Rmd (superseded per-region subcluster mapping); Fig2.regional_astrocyte_heterogeneity.Rmd (steps 7, 9, 10); Fig3.spatial_trajectory.Rmd (steps 12, 13, 16); Fig4.temporal_trajectory.Rmd (steps 17, 18, 16); Fig5_6_and_figS9.Identification_of_Ast_subclusters.ipynb (steps 20–29); Fig6.Velocity_and_CellRank.ipynb (steps 30, 31); Fig7.Integration_with_public_datasets.ipynb (steps 32–34); FigS1.comparison_with_previous_studies.Rmd (step 35); Fig1.AB_plaque_ptau.Rmd also feeds step 36 (Fig. 1d, Supp. Fig. 1c); backup/marker_genes_proportion.Rmd (superseded, no figure); Helper_scripts/figure_themes.R (plot themes only).
- Could not open or resolve: `cell_level_model_MAST.R` and `sample_validation.R` (sourced by the Fig. 2 MAST chunk, not in the repo); all `Example_Data/` inputs (not shipped); code for steps 1–5, 8, 11, 14, 15 and 19 and for the subcluster regression in step 25; Supplementary Data 8 (antibodies, wet-lab, not supplied); the Zenodo record (not fetched).
