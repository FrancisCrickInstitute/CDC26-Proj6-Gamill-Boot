# Ground truth: Spatial transcriptomics of the middle temporal gyrus in early Alzheimer's disease

Source: Chen S, Chang Y, Li L, et al. (2022) Spatially resolved transcriptomics reveals genes associated with the vulnerability of middle temporal gyrus in Alzheimer's disease. Acta Neuropathol Commun 10:188. DOI 10.1186/s40478-022-01494-6. Code: none linked by the paper (no repository; see code/SOURCES.md). Everything below comes from paper.md, supplement.md (Fig. S1–S11 legends) and the supplied Additional files 3, 4, 6, 7, 8 and 9 (Tables S2, S3, S5, S6, S7, S8). Additional files 2, 5 and 10 (Tables S1, S4, S9) were not supplied.

Data accession for every sequencing step: GEO GSE220442 (six Visium sections, CT-1–3 and AD-1–3). External inputs are named per step.

## A. Workflow (decision level)
0. Input: per-sample Space Ranger outputs (filtered HDF5 matrix and spatial folder), loaded into Seurat with Load10X_Spatial. State: spots called under tissue and aligned to the H&E image; not yet QC'd. Produced by the authors (paper §FASTQ generation; §Data processing). GEO GSE220442 holds the raw reads and the unfiltered UMI matrices. {trunk}
1. Demultiplexing, alignment and spot quantification: Space Ranger 1.2.2 mkfastq and count, GRCh38 2020-A, default parameters; manual image–spot alignment in Loupe Browser 5.0.1. [upstream of the count-matrix layer] {trunk}
2. Manual spot annotation of noise (tissue loss or folds), cortical layers I–VI and WM. Done by hand from H&E, IF of adjacent sections (GFAP for layer I, WFS1 for layer II, Olig2 for WM), PCP4 expression for layer V, and the integrated UMAP and clusters of step 4. The authors chose manual annotation over clusters, because the clusters did not separate the layers. 245 noise spots. [needs non-deposited images] {trunk}
3. Manual annotation of pathology spots in AD sections: Aβ+, AT8+, Aβ+/AT8+, plus level 1/2/3 rings of pathology-free spots around them. Size and count cut-offs were applied in Loupe Browser. [needs non-deposited IF images; wet-lab derived input] {trunk}
4. Per-sample normalisation with SCTransform (defaults); manual annotations added as metadata; noise spots removed. Seurat 4.0.5. {trunk}
5. Integration of the six sections with the Seurat SCT anchor workflow (3,000 integration features), then PCA, UMAP on the top 10 PCs, and graph clustering into 8 clusters. Fig. 1C, 1D. {trunk}
6. Layer marker genes conserved across samples: the six objects were merged and FindConservedMarkers was run for each annotated layer against all other layers, grouped by sample. Seurat 4.0.5 defaults. Markers kept at combined P < 1e-10 if conserved in every sample containing that layer. Fig. 2A, Table S3. {trunk}
7. Sample-size check for the conserved markers: exhaustive subsets of 1–6 samples, conserved markers recomputed for each, and the Jaccard index against the six-sample set. {branch: Fig. S4}
8. Layer-marker gene-module scores (AddModuleScore, defaults) drawn on spatial maps of public Visium cortex (10x Human Brain 1/2; Maynard 151673/151674), with Allen ISH comparison. Also a heatmap of layer markers within CT and within AD separately. {branch: Fig. 2B, 2C, S5}
9. Cell-type deconvolution of the spots with cell2location. Reference: Allen MTG snRNA-seq (Hodge 2019), 75 subtypes collapsed to 7 broad classes. Regression model trained 250 epochs; mean proportion per layer per sample reported. Fig. 3, S6A, Table S5. {trunk}
10. AD against CT comparison of deconvolved proportions per layer: two-way ANOVA in Prism 9.2.0. {branch: Fig. S6B}
11. Pearson correlation of predicted layer proportions with pciSeq proportions (Langseth 2021), per cell type. Prism 9.2.0. {branch: Table S5 "Correlation"}
12. Proportion of pathology spots per layer, normalised to the layer's spot count. Descriptive only. {branch: Table S4}
13. Global AD against CT differential expression on all non-noise spots: Seurat FindMarkers, defaults (logfc.threshold 0.25, Bonferroni-adjusted p < 0.05), spots as observations. Result: 1,008 up and 14 down. Table S6. {trunk}
14. GO Biological Process enrichment of the 1,008 upregulated genes: clusterProfiler enrichGO per Methods, but Enrichr per the Fig. 4B legend. Adjusted p ≤ 0.05; top 20 terms shown. Downregulated genes not tested. Fig. 4B. {trunk}
15. Overlap of the AD DEG lists with 14 published AD gene lists (20 up/down lists): Fisher's exact test, BH adjustment, significance at adj p < 0.05. Fig. 4A, Table S6. {trunk}
16. Per-layer AD against CT differential expression: FindMarkers within each annotated layer and the WM. Upregulated genes kept at avg_log2FC > 0.25 and p_val_adj < 0.05. Layer-specific genes are those found in only one layer. Fig. 4C, Table S7. {trunk}
17. WGCNA: per sample, the top 10,000 variable genes (FindVariableFeatures, vst); union across samples; expression from the merged object. Soft power 3 (pickSoftThreshold); unsigned TOM; distance 1 − TOM; flashClust; cutreeDynamic deepSplit 3. Result: 8 modules. Fig. S7A, Table S8. {trunk}
18. GO BP enrichment of each module's genes (enrichGO or Enrichr; see step 14). Fig. 5A, Table S8. {trunk}
19. Overlap of the 8 modules with the 14 published gene lists: GeneOverlap Fisher test, BH, adj p ≤ 0.05. {branch: Fig. S7B}
20. MA plot of module mean expression, AD spots against CT spots. Used together with step 19 to select four modules: Yellow, Turquoise, Pink and Brown. Fig. S7A. {trunk}
21. Hub genes: TOM within each module, closeness centrality (igraph), top 30 genes per selected module, 120 genes in all. {trunk}
22. Co-expression of the 120 hub genes compared across spot sets: all CT spots, AD Aβ+, AD AT8+ and AD Aβ+/AT8+. Drawn as circos plots with circlize. Fig. 5B. {trunk}
23. The same co-expression comparison for level 1, 2 and 3 spots around each pathology. {branch: Fig. S8C}
24. Pathology-associated DEGs: each pathology class against level 3 spots in the three AD sections, "at the pseudo-bulk level". Genes unique to each pathology shown; GO BP top 10 for the up and down lists of Aβ+ and AT8+. Fig. 6A, 6B, Table S9 (not supplied). {trunk}
25. Agreement of Visium fold changes with RNAscope: for the RNAscope probe genes that are in the 1,008 AD-up list (step 13), the Visium AD/CT fold change is correlated (Pearson, Prism 9.2.0) with the RNAscope AD/CT fold change of average counts per cell. [needs non-deposited RNAscope counts] {branch: Fig. S11}

Tags: `[upstream]` marks a step done before the code's input existed, by whoever produced that input. `[code-only]` is not used: there is no code. Steps 2 and 3 are manual annotations from imaging that is not in the deposit. They are trunk inputs, but an agent holding only GSE220442 cannot reproduce them and must make its own layer assignment.

## B. Full parameter record

### Step 0: Input
- Loaded by: Seurat Load10X_Spatial (paper §Data processing). No code available.
- Object: one Space Ranger output per sample, an HDF5 count matrix plus the spatial folder (tissue image, scale factors, spot positions).
- Already done to it:
  - Demultiplexing, alignment to GRCh38 2020-A and UMI counting with Space Ranger 1.2.2 (authors; paper §FASTQ generation).
  - Manual fiducial and tissue alignment in Loupe Browser 5.0.1 (paper §H&E and IF staining image alignment).
- Not yet done to it: removal of noise spots, normalisation, integration, annotation.
- GEO layer: the paper states that GSE220442 holds "raw sequencing data and unfiltered UMI count matrices". If the deposited matrices are Space Ranger's raw_feature_bc_matrix, they include off-tissue spots. Under-tissue status then comes from tissue_positions in the spatial folder, if deposited. data_readme.md does not itemise the files.
- Evidence: paper §Data processing and §Availability. The 25,293 total spots under tissue match Table S2 (3,742 + 4,225 + 4,701 + 4,348 + 3,445 + 4,832), which Table S2 groups under "Web Summary", i.e. Space Ranger's under-tissue spot count. These counts include the 245 noise spots (Table S2 "Number of noise spot"), so 25,048 spots remain after step 4. The file list of the GEO deposit could not be confirmed: data_readme.md lists GSE220442 only as "Visium spatial, not single-cell" with no file inventory, and no data/GSE220442/background.md exists in the workspace. UNSPECIFIED whether the deposited matrices are filtered or raw and whether the spatial folders are deposited.

### Step 1: Space Ranger [upstream]
- Tool: Space Ranger 1.2.2 (version source: paper §FASTQ generation); Loupe Browser 5.0.1 (paper §H&E and IF image alignment)
- Figure: none (feeds step 4)
- Path: trunk
- Input: BCL files, NovaSeq 6000 (GSE220442 raw reads)
- Output: per-sample feature-barcode matrices and spatial outputs
- Parameters:
  - mkfastq: defaults (paper)
  - count: defaults (paper); reference GRCh38 Reference-2020-A (paper)
  - manual alignment: H&E plus transformed IF channels stacked into a tiff and imported to Loupe Browser and Space Ranger (paper)
- Model / reference: 10x GRCh38-2020-A (paper)
- Seed: not applicable

### Step 2: Manual layer and noise annotation
- Tool: manual, in Loupe Browser 5.0.1. Reference images aligned with ImageJ Landmark Correspondences (paper §Annotation of cortical layers; §Image alignment).
- Figure: Fig. 1D, S2
- Path: trunk
- Input: H&E of the sequenced section; IF of adjacent sections (GFAP, WFS1, Olig2); PCP4 expression; the integrated UMAP and clusters (step 5); Maynard 2021 layer markers (Table S3, "Known Layer markers")
- Output: per-spot label L1–L6, WM or Noise
- Parameters (paper §Annotation):
  - Layer I: GFAP-rich
  - Layer II: WFS1
  - WM: Olig2
  - Layer IV: denser nuclei on H&E between layer II and the WM
  - Layer V: PCP4 expression on the spatial map
  - Layer III: between II and IV
  - Layer VI: between V and WM
  - Noise: tissue loss or folds; 245 spots in all (99, 72, 6, 59, 0 and 9 for CT1, CT2, CT3, AD1, AD2, AD3; Table S2)
- Seed: not applicable
- Note: AD-2 has no layer I. The authors' layer labels are not in GEO.

### Step 3: Pathology and distance-level spot annotation
- Tool: manual, in Loupe Browser, with image contrast set to 50% (paper §Selection of AD pathology-associated spots)
- Figure: Fig. 1B, S8A
- Path: trunk (feeds steps 12, 22, 23 and 24)
- Input: Aβ IF (section 4) and AT8 IF (sections 1 and 2), aligned to the sequenced section
- Output: per-spot label Aβ+, AT8+, Aβ+/AT8+, or level 1/2/3 (AD sections only)
- Parameters (paper):
  - Aβ+ spot: one plaque of diameter ≥ 10 µm, or ≥ 20 small plaques (< 10 µm)
  - AT8+ spot: one tangle of diameter or length ≥ 15 µm, or more than 5 neuropil threads of length ≥ 5 µm
  - Aβ+/AT8+: spots in both sets
  - Level 1: the immediately surrounding pathology-free spots (about 45 µm)
  - Level 2: the ring around level 1 (about 145 µm)
  - Level 3: the ring around level 2 (about 245 µm)
  - Noise spots dropped
- Spot counts per class: in Table S9, not supplied.
- Seed: not applicable (manual)

### Step 4: Per-sample normalisation and QC
- Tool: Seurat 4.0.5, SCTransform (version source: paper §Data processing)
- Figure: none (feeds steps 5, 6, 13 and 16)
- Path: trunk
- Input: step 0 objects, GSE220442
- Output: six SCT-normalised Seurat objects without noise spots
- Parameters:
  - SCTransform: "default settings" (paper). Arguments not listed; individual values UNSPECIFIED beyond "default".
  - Spot QC beyond noise removal: none described. Any UMI, gene or mitochondrial cut-off is UNSPECIFIED (the paper describes none).
  - The order of SCTransform and noise removal: the paper says SCTransform, then AddMetaData, then noise removal.
- Seed: UNSPECIFIED

### Step 5: Integration, dimension reduction, clustering
- Tool: Seurat 4.0.5 (paper §Data Integration)
- Figure: Fig. 1C (clusters), Fig. 1D (UMAP coloured by manual labels)
- Path: trunk (the UMAP was used as a reference for step 2)
- Input: step 4 objects (GSE220442)
- Output: integrated object, UMAP, 8 clusters (0–7)
- Parameters:
  - SelectIntegrationFeatures nfeatures = 3000 (paper). The feature list is in Table S2, sheet 2.
  - PrepSCTIntegration, FindIntegrationAnchors: arguments UNSPECIFIED. normalization.method = "SCT" is implied by the SCT workflow but not stated. Anchor dims UNSPECIFIED.
  - IntegrateData: not named in the paper; implied
  - RunPCA: npcs UNSPECIFIED
  - RunUMAP: top 10 PCs, otherwise defaults (paper)
  - FindNeighbors: dims UNSPECIFIED
  - FindClusters: resolution UNSPECIFIED; algorithm UNSPECIFIED
- Seed: UNSPECIFIED
- Result: 8 clusters. One WM cluster; grey-matter layers not resolved by cluster.
- Discrepancy: the Methods attribute the 3,000 features to SelectIntegrationFeatures(nfeatures = 3000). The Table S2 sheet holding them is titled "3,000 features for SCTransform", and its note says they "were selected as highly variable genes according to the function 'SCTransform'" (SCTransform's own variable.features.n default is 3000). Which list the figures used cannot be told; both give 3,000 genes.

### Step 6: Conserved layer markers
- Tool: Seurat 4.0.5 FindConservedMarkers (paper §DEG and GO enrichment analysis)
- Figure: Fig. 2A, Table S3
- Path: trunk
- Input: the six objects merged with `merge` (not the integrated object), with layer labels from step 2
- Output: 52 conserved markers (Table S3, "All Layer specific markers"): L1 4, L2 3, L3 1, L4 2, L5 32, L6 3, WM 7
- Parameters:
  - ident.1 = each layer; compared against all other layers, noise excluded (paper Results)
  - grouping.var = sample (implied: "conserved across the six samples")
  - other arguments: defaults (paper); test UNSPECIFIED by name
  - assay or slot: UNSPECIFIED
  - cut-off: combined P < 1e-10 (Table S3 note)
  - must be conserved in all samples containing the layer. L1 markers come from five samples, as AD-2 lacks L1. The L3 marker HOPX was conserved in only five samples (not CT-2) and was excluded from the heatmap.
  - heatmap subset (Fig. 2A; Table S3 "heatmap" sheet): L1 SPARC, CXCL14; L2 HPCAL1, CALB2; L4 RORB, NUAK1; L5 PCP4, SMYD2, SNCA, RAB3C, SLC25A22; L6 MAP2K1, DIRAS2, KRT17; WM MBP, CLDND1, BCAS1, MTURN, PAQR6, HIPK2, DYNC1LI2. The rule for picking these from the 52 is UNSPECIFIED. The heatmap uses Z-scores per layer.
  - meta-p combination: "default" per the paper; the method is not named, and is UNSPECIFIED beyond the citation of Tippett 1931 (ref 36), whose test is a minimum-p combination
- Seed: not applicable

### Step 7: Jaccard sample-size test
- Tool: custom; Jaccard/Tanimoto similarity (Chung 2019, ref 47)
- Figure: Fig. S4
- Path: branch(Fig. S4)
- Input: merged object and layer labels (GSE220442)
- Output: Jaccard index per subset level
- Parameters:
  - all C(6,k) subsets for k = 1 to 6 (6, 15, 20, 15, 6 and 1 subsets)
  - conserved markers per subset, computed as in step 6
  - J(i,j) = |B ∩ S(i,j)| / |B ∪ S(i,j)|, where B is the six-sample marker set (paper; the equation was an image, recovered from extracted text)
  - Jaccard/Tanimoto significance test settings: UNSPECIFIED
  - marker sets compared: all layers pooled, and separately layer II, layer IV, layer V, layer VI and WM (Fig. S4 legend). L1 and L3 are not shown (paper §Jaccard: no L1 marker from AD-2; no L3 marker conserved in six samples).
  - display: one boxplot per subset level 1–6 of the Jaccard indices of its subsets (Fig. S4 legend)
  - whether the "conserved in every sample" requirement and the combined P < 1e-10 cut-off of step 6 were applied within each subset: UNSPECIFIED
- Seed: not applicable (exhaustive enumeration, although the paper says "randomly selected ... using exhaustion method")
- Procedure: (1) for k = 1..6, list every k-sample subset of the six samples; (2) for each subset, rerun step 6 on the merged spots of those samples only; (3) compute J against the six-sample set B, for all layers and per layer; (4) plot J by k.
- Result: the markers are stable when more than five samples are used.

### Step 8: Layer-module scores and external validation
- Tool: Seurat AddModuleScore (defaults); ggplot2 for plotting (paper §Visualize; §Validation)
- Figure: Fig. 2B, 2C, S5A, S5B
- Path: branch(Fig. 2C / S5)
- Input: the step 6 heatmap gene sets as modules. External data: 10x Adult Human Brain 1 and 2; Maynard 151673 and 151674 (Globus jhpce#HumanPilot10x); Allen Human Brain Atlas ISH 79205802 and 80225788.
- Output: per-spot module scores for each layer gene set, on the study sections and the external sections; heatmap of layer markers within CT and within AD
- Parameters: AddModuleScore defaults (paper); preprocessing of the external datasets UNSPECIFIED
- Seed: UNSPECIFIED

### Step 9: Cell-type deconvolution
- Tool: cell2location (version UNSPECIFIED) (paper §Spatial integration of snRNA-Seq and SRT data)
- Figure: Fig. 3A, 3B, S6A, Table S5
- Path: trunk
- Input: Visium counts (GSE220442). Reference: Hodge et al. 2019 MTG snRNA-seq from celltypes.brain-map.org (15,928 nuclei passing QC; 15,603 annotated nuclei in 75 subpopulations, merged to 7 classes: Astro, Endo, Exc, Inh, Micro, Oligo, OPC).
- Output: per-spot cell-type abundance or proportion. Table S5 reports the mean per layer per sample ("average probability of the spots from a certain layer belonging to a corresponding subpopulation").
- Parameters:
  - filter_genes: defaults (paper)
  - RegressionModel.setup_anndata: defaults (paper); batch or covariate keys UNSPECIFIED
  - RegressionModel train: max_epochs = 250, batch_size = 2500, use_gpu = True (paper)
  - export posterior: num_samples = 1000 (paper lists it with the train call)
  - shared genes: intersect of Visium and reference genes (paper)
  - Cell2location.setup_anndata: batch_key UNSPECIFIED
  - Cell2location model: N_cells_per_location UNSPECIFIED; detection_alpha UNSPECIFIED; max_epochs UNSPECIFIED
  - proportion definition (abundance normalised per spot): UNSPECIFIED. The "brown high/low" split in Fig. 3A is UNSPECIFIED.
- Seed: UNSPECIFIED

### Step 10: Cell-type proportions, AD against CT
- Tool: two-way ANOVA, Prism 9.2.0 (Fig. S6B legend)
- Figure: Fig. S6B
- Path: branch(Fig. S6B)
- Input: Table S5 per-sample layer means from step 9 (3 CT, 3 AD; AD-2 has no L1)
- Output: per cell type and layer, AD against CT log2FC and p
- Parameters:
  - factors: condition (AD, CT) × layer, per cell type ("The cell type proportions in each layer of CT and AD samples were compared using two-way ANOVA", Fig. S6B legend)
  - unit: per-sample layer mean proportion, n = 3 per group. Evidence: log2(mean of the three AD WM microglia values / mean of the three CT WM values) from Table S5 = log2(0.06156 / 0.02435) = 1.336, exactly the reported log2FC (recomputed in this review)
  - log2FC definition: log2 of the ratio of group means (as above; the mean of per-sample log2 values gives 1.441 and does not match)
  - post-hoc or multiple-comparison test: UNSPECIFIED
- Seed: not applicable
- Result: no significant change except microglia in WM, which increase in AD (log2FC = 1.336, p = 0.007).

### Step 11: Correlation with pciSeq
- Tool: Pearson correlation, Prism 9.2.0 (version source: paper §Statistical analysis, "All Pearson correlation coefficients were computed by Prism 9.2.0")
- Figure: Table S5 "Correlation" sheet
- Path: branch(Table S5 "Correlation")
- Input: predicted proportions for L1–L6 (WM excluded, as pciSeq has no WM) against Langseth 2021 pciSeq proportions per layer (Table S5 columns B–G)
- Output: Pearson r and p per cell type (Table S5 "Correlation", columns P–Q)
- Parameters:
  - predicted value per layer: unweighted mean over samples of the per-sample layer means of step 9 (six samples; five for L1, as AD-2 is NA). Evidence: Table S5 "Correlation" Astro L1 0.2682 = mean(0.2206, 0.2084, 0.3170, 0.2983, 0.2965); Astro L2 0.1777 = mean of the six L2 values (recomputed in this review)
  - correlation: one per cell type, across the six layers (n = 6 points). Recomputing Pearson r from the table's own columns reproduces every r in column P (Astro 0.9668, Endo 0.8928, Exc 0.8835, Inh 0.5182, Micro −0.3054, Oligo 0.7999, OPC 0.5788)
  - two-sided p (paper §Statistical analysis)
- Seed: not applicable
- Discrepancy: the Results say the coefficients were calculated "across all cell types for each layer"; Table S5 computes them per cell type across layers, and the reported r and p follow the table. The Results give astrocyte r = 0.997; the table and its recomputation give 0.9668 (the text is a transcription error).
- Result:
  - Astro r = 0.967 (text says 0.997), p = 0.0008
  - Endo r = 0.893, p = 0.0083
  - Exc r = 0.883, p = 0.0098
  - Oligo r = 0.800, p = 0.028
  - Inh r = 0.518, p = 0.146
  - Micro r = −0.305, p = 0.278
  - OPC r = 0.579, p = 0.114

### Step 12: Pathology spots per layer
- Tool: counting (tool UNSPECIFIED)
- Figure: Table S4 (not supplied)
- Path: branch(Table S4; not supplied)
- Input: step 2 layer labels and step 3 pathology labels, AD sections only
- Output: proportion of pathology spots per layer and WM per AD sample (Table S4, not supplied)
- Procedure (paper Results; SI list for Additional file 5): (1) for each AD sample and each layer and the WM, count spots labelled Aβ+, AT8+ and Aβ+/AT8+; (2) divide by the total number of non-noise spots in that layer of that sample; (3) compare layers descriptively.
- Parameters: whether the three pathology classes were summed or reported separately: UNSPECIFIED (the SI list names all three)
- Seed: not applicable
- Result (text): normalised pathology-spot proportion is higher in layers II–V than in other layers and the WM. No statistical test (n = 3).

### Step 13: Global AD against CT differential expression
- Tool: Seurat 4.0.5 FindMarkers (paper §DEG and GO enrichment analysis; Fig. 4B legend)
- Figure: Table S6; feeds Fig. 4A, 4B and S11
- Path: trunk
- Input: all non-noise spots from the six sections (GSE220442), with identity set to AD or CT
- Output: 1,008 upregulated and 14 downregulated genes
- Parameters:
  - test: defaults (paper); test.use not named
  - logfc.threshold = 0.25 (Fig. 4B legend; Table S6 note: |log FC| > 0.25)
  - p-value adjustment: Bonferroni (Fig. 4B legend); p_val_adj < 0.05 (Methods)
  - min.pct: default (paper)
  - assay or slot (SCT, RNA or integrated): UNSPECIFIED
  - unit: individual spots, with no donor-level aggregation (spots of 3 AD against 3 CT combined; paper Results "by combining the Visium spots in three AD vs three CT samples"; §Statistical analysis "The n values represent the number of spots or cells in each group")
  - latent variables: none described
  - Table S6 check (this review): the 1,008 up genes have minimum avg_log2FC 0.2500 and maximum p_val_adj 7.1e-42; the 14 down genes have maximum avg_log2FC −0.2519. Columns are Seurat 4 FindMarkers output (p_val, avg_log2FC, pct.1, pct.2, p_val_adj).
- Seed: not applicable
- Discrepancy: Methods say "default parameters"; the legend says "log-fold-change threshold of 0.25". These agree with each other, since 0.25 is the Seurat 4 default.

### Step 14: GO enrichment of global DEGs
- Tool: clusterProfiler 3.18.0 enrichGO, ontology BP (paper §DEG and GO). The Fig. 4B legend says instead: "Gene set enrichment analysis was performed using the Enrichr web server".
- Figure: Fig. 4B, Table S6 ("AD upregulated DEGs GO pathway", 1,731 terms)
- Path: trunk
- Input: the 1,008 upregulated genes; the 14 downregulated genes were not tested (paper Results)
- Output: enriched GO BP terms (Table S6, 1,731 terms, no statistics given); top 20 in Fig. 4B
- Parameters:
  - p-value adjustment: BH (legend colour scale); filter adj p > 0.05 removed (Methods)
  - gene universe or background: UNSPECIFIED
  - OrgDb and keyType: UNSPECIFIED
  - top 20 terms displayed; the ordering criterion is UNSPECIFIED
- Seed: not applicable
- Discrepancy: clusterProfiler (Methods) against Enrichr (Fig. 4B, 5A legends). The Table S6 term list carries no statistics. The plot encodings also differ: the Methods say "The sidebar legend was colored by the gene ratio defined as hit genes over the query genes via enrichGO", while the Fig. 4B legend says dots are coloured by BH-adjusted p and the x-axis is "the ratio between the overlapping count and the total number of genes of the term". That x-axis is overlap over term size (Enrichr's "Overlap" field), not enrichGO's GeneRatio (hits over query). This suggests Fig. 4B (and 5A, 6B, which use the same definition) follow Enrichr, but that is an inference, not a statement.

### Step 15: Overlap with published AD gene lists
- Tool: Fisher's exact test (Fig. 4A legend; Results). Implementation and version: UNSPECIFIED (branch step 19 uses GeneOverlap 1.26.0; not shown to apply here).
- Figure: Fig. 4A, Table S6 ("14 datasets", "overlapped genes", "Fisher exact test")
- Path: trunk (main-figure panel behind conclusion C2)
- Input: AD-up and AD-down (labelled "Control UP") DEG lists. External gene lists:
  - Brokaw 2020 up and down
  - Piras 2019 up and down
  - Zhang 2013 up and down
  - Mathys 2019 up and down (genes TRUE in both the Ind.Model and Ind.Mix.models)
  - Leng 2021 up and down
  - Grubman 2019 up and down
  - Otero-Garcia (AT8+ single soma, p adj < 0.05)
  - Seyfried (AD-related proteomic modules)
  - PIG
  - OLIG
  - DAM (top 120)
  - ARM (top 120)
  - A1 astrocyte
  - WAM
- Output: per list and direction, number of overlapping genes / p / BH-adjusted p (Table S6 "Fisher exact test"); overlapping genes (Table S6 "overlapped genes"); heatmap of log odds ratio (Fig. 4A)
- Parameters:
  - genome or universe size: UNSPECIFIED. Back-calculation in this review with a one-sided hypergeometric test on the Table S6 list sizes and overlaps does not fit any single universe (best fits range from about 110,000 to 127,000 genes across lists), so the universe, the sidedness or the effective list sizes differ from what the tables show.
  - BH adjustment (Table S6 "Fisher exact test" note, reached from the Fig. 4A legend pointer to Table S6)
  - BH family: per published list, over its two tests (AD-up and AD-down). Evidence: every adjusted p in Table S6 equals BH over the pair, e.g. Brokaw DOWN 0.0321 → 0.0642; Mathys DOWN 0.2847 and 0.3576 → 0.3576 and 0.3576 (checked in this review)
  - significance: adjusted p < 0.05 (paper §Statistical analysis, "P < 0.05 was considered statistically significant for all measures"); non-significant blocks drawn white (Fig. 4A legend). Step 19 uses ≤ 0.05; not shown to apply here.
  - colour = log odds ratio (legend)
  - mouse-to-human symbol mapping: UNSPECIFIED
- Seed: not applicable

### Step 16: Per-layer AD against CT differential expression
- Tool: Seurat 4.0.5 FindMarkers (Table S7 notes; the paper Methods do not describe the per-layer run)
- Figure: Fig. 4C, Table S7
- Path: trunk
- Input: non-noise spots of each annotated layer (step 2), AD against CT (GSE220442)
- Output: upregulated genes per layer: L1 1,018; L2 796; L3 477; L4 1,130; L5 1,170; L6 1,326; WM 1,782 (7,699 rows). Layer-specific genes (found in only one layer): L1 177, L2 21, L3 2, L4 71, L5 33, L6 80, WM 503.
- Parameters:
  - avg_log2FC > 0.25; p_val_adj < 0.05 (Table S7 note)
  - test: as step 13 (defaults), not stated for this run
  - assay: UNSPECIFIED
  - downregulated per-layer genes: not reported
  - specificity rule: remove "duplicated genes between any two layers" (Table S7 sheet 2)
  - Fig. 4C heatmap: Z-scores of the layer-specific genes by layer and case. Which genes are shown is UNSPECIFIED.
  - Table S7 check (this review): 7,699 rows; minimum avg_log2FC 0.2500; maximum p_val_adj 0.0450
- Procedure: (1) subset to the non-noise spots of one layer; (2) FindMarkers AD against CT; (3) keep avg_log2FC > 0.25 and p_val_adj < 0.05; (4) repeat for L1–L6 and WM; (5) drop any gene found in two or more layers to get the layer-specific lists.
- Seed: not applicable
- Discrepancy: [supplement-only] parameters. The Methods text describes only the global DEG run.

### Step 17: WGCNA module detection
- Tool: WGCNA 1.70.3; flashClust 1.01; Seurat 4.0.5 (paper §WGCNA)
- Figure: Fig. S7A, Table S8
- Path: trunk
- Input: the six samples (GSE220442)
- Output: 8 modules with 840 genes in all: black 54, blue 97, brown 84, green 66, pink 28, red 63, turquoise 373, yellow 75 (Table S8). The remaining genes are unassigned.
- Parameters:
  - per sample, FindVariableFeatures selection.method = "vst", nfeatures = 10,000 (paper; "top 10,000 highly variable genes in each sample", citing ref 16)
  - union of the six HVG sets with `unique`; expression of the six objects combined with `merge` (paper)
  - expression matrix used (counts, log-normalised data or SCT): UNSPECIFIED. The vst selection implies the RNA assay.
  - spots used: all non-noise spots from all six samples (implied)
  - pickSoftThreshold: chosen power = 3 (paper); R² criterion UNSPECIFIED
  - TOMsimilarityFromExpr: power = 3, networkType = "unsigned", TOMType = "unsigned" (paper)
  - dissimilarity = 1 − TOM (paper)
  - flashClust: method UNSPECIFIED
  - cutreeDynamic: deepSplit = 3 (paper); minClusterSize UNSPECIFIED; method (tree or hybrid) UNSPECIFIED
  - module merging by eigengene: not described
- Seed: UNSPECIFIED

### Step 18: Module GO enrichment
- Tool: as step 14 (enrichGO per Methods; Enrichr per the Fig. 5A legend)
- Figure: Fig. 5A (Yellow, Turquoise, Pink, Brown; top 10 terms each), Table S8
- Path: trunk
- Input: the gene list of each of the 8 modules (step 17; Table S8)
- Output: GO BP terms per module (Table S8 "GO pathway for each module"); top 10 for the four selected modules in Fig. 5A
- Parameters: BH-adjusted p ≤ 0.05; background UNSPECIFIED
- Seed: not applicable

### Step 19: Module overlap with published lists
- Tool: GeneOverlap 1.26.0 Fisher test; BH; adj p ≤ 0.05 (paper §Significance test)
- Figure: Fig. S7B, Table S8
- Path: branch(Fig. S7B), though step 20 cites it in the choice of modules
- Input: the 8 module gene lists (step 17) and the 14 published gene lists used in step 15 (Table S6 "14 datasets")
- Output: overlaps / p / BH-adjusted p per module and list (Table S8 "Gene enrichment analysis-Fisher"); overlapping genes (Table S8 "14 datasets vs 8 modules")
- Parameters:
  - genome size: UNSPECIFIED
  - BH family: per published list, over the eight modules. Evidence: Table S8 "Gene enrichment analysis-Fisher", e.g. Brokaw DOWN Green 0.1146 → 0.4585 (= 0.1146 × 8 / 2) (checked in this review)
  - output reported: number of overlaps / p / BH-adjusted p (Table S8 note)
- Seed: not applicable

### Step 20: Module AD against CT MA plot and module selection
- Tool: UNSPECIFIED. Ref 56 (edgeR) is cited for the MA plot.
- Figure: Fig. S7A
- Path: trunk
- Input: module gene lists (step 17), AD and CT spot expression, step 19 overlap results
- Output: MA plot of the 8 modules; the four modules taken forward
- Parameters:
  - M = log fold change of module mean expression, AD spots against CT spots; A = mean expression (legend)
  - normalisation: UNSPECIFIED
  - selection rule for the four modules: UNSPECIFIED beyond "based on the MA plot and enrichment with 14 datasets"
- Seed: not applicable
- Result: Yellow, Turquoise, Pink and Brown were selected.

### Step 21: Hub genes
- Tool: WGCNA TOMsimilarityFromExpr; igraph 1.2.6 graph_from_adjacency_matrix and closeness (paper §WGCNA)
- Figure: none directly (feeds Fig. 5B via step 22)
- Path: trunk
- Input: the gene lists of the four selected modules (step 20; Table S8) and the merged expression of step 17
- Output: top 30 hub genes per module, 120 in all (lists not supplied)
- Procedure: (1) for one module, compute TOM over its genes; (2) build a weighted graph from the TOM; (3) compute closeness per gene; (4) sort and keep the top 30; (5) repeat for Yellow, Turquoise, Pink and Brown.
- Parameters:
  - TOM over all genes of each module (paper §WGCNA)
  - power, networkType, TOMType for this TOM call: UNSPECIFIED (step 17 uses power 3, unsigned; the paper does not restate them here)
  - graph weighting and mode: UNSPECIFIED. The text calls closeness an "edges' closeness centrality score".
  - top 30 genes by closeness per module; 120 genes over the four modules
- Seed: not applicable
- Hub gene lists: not supplied (expected in Table S8 or S9; not present in the Table S8 sheets supplied)

### Step 22: Pathology-stratified co-expression
- Tool: WGCNA; circlize 0.4.13 (paper)
- Figure: Fig. 5B; Fig. S8B (CT spots)
- Path: trunk
- Input:
  - CT spots: all spots from the three CT sections
  - AD spots: Aβ+, AT8+ and Aβ+/AT8+ spots from the AD sections (step 3)
- Output: one hub-gene connectivity matrix and circos plot per spot set (Fig. 5B, S8B)
- Parameters:
  - connectivity measure among the 120 hub genes per spot set: UNSPECIFIED (described as "WGCNA of top 30 hub genes ... connectivity matrixes")
  - edge display threshold: UNSPECIFIED
- Procedure: (1) subset spots to one set (all CT spots; or AD Aβ+, AT8+ or Aβ+/AT8+ spots); (2) compute connectivity among the 120 hub genes in that subset; (3) draw a circos plot with modules as sectors and edges shaded by connectivity (Fig. 5B legend); (4) compare the plots across sets.
- Seed: not applicable
- Result: see R18.

### Step 23: Co-expression by distance level
- Tool: as step 22
- Figure: Fig. S8C
- Path: branch(Fig. S8C)
- Input: AD sections only: each pathology class (Aβ+, AT8+, Aβ+/AT8+) and its level 1, 2 and 3 rings of pathology-free spots (Fig. S8C legend; Discussion, "only in AD cases")
- Output: one circos plot per pathology class and distance level (Fig. S8C)
- Parameters: as step 22 (connectivity measure and edge threshold UNSPECIFIED). Spot counts are in Table S9 (not supplied).
- Seed: UNSPECIFIED

### Step 24: Pathology-associated DEGs and GO
- Tool: UNSPECIFIED. The Fig. 6A legend says "at the pseudo-bulk level"; the Methods do not describe this analysis.
- Figure: Fig. 6A, 6B, S9; Table S9 (not supplied)
- Path: trunk
- Input: AD sections only. Aβ+ against level 3, AT8+ against level 3, Aβ+/AT8+ against level 3 (paper Results).
- Output: up and down DEG lists per pathology class; unique-gene sets (Fig. 6A); GO terms (Fig. 6B); all in Table S9 (not supplied)
- Parameters:
  - pseudo-bulk aggregation unit: UNSPECIFIED
  - test: UNSPECIFIED
  - thresholds: UNSPECIFIED
  - "unique" genes: those found for only one pathology (Fig. 6A)
  - GO: top 10 BP terms for the up and down lists of Aβ+ and AT8+; BH-adjusted p (Fig. 6B legend); tool as step 14
  - Fig. S9 heatmap: Z-scores of 14 representative DEGs across Aβ+, AT8+, Aβ+/AT8+ and CT spots; the selection rule for the 14 is UNSPECIFIED (they were the RNAscope probes)
- Procedure: (1) in each AD section, take the spots of one pathology class and the level 3 spots; (2) aggregate ("pseudo-bulk"; unit UNSPECIFIED); (3) test class against level 3; (4) threshold; (5) repeat for the three classes; (6) keep genes found for only one class for Fig. 6A; (7) run GO on the up and down lists of Aβ+ and AT8+.
- Seed: not applicable
- Discrepancy: the only description is the legend's "pseudo-bulk". The Methods' generic DEG description (FindMarkers on spots) may or may not apply.

### Step 25: Visium against RNAscope fold changes [needs non-deposited RNAscope counts]
- Tool: Pearson correlation, Prism 9.2.0 (version source: paper §Statistical analysis)
- Figure: Fig. S11
- Path: branch(Fig. S11)
- Input: Visium AD/CT fold changes of the RNAscope probe genes that are among the 1,008 AD-up DEGs (step 13; Results "We compared the probe genes which were also found in 1008 AD upregulated DEGs"); RNAscope fold change of average counts per cell, AD against CT (not deposited)
- Output: Pearson r and p over the probe genes (Fig. S11)
- Parameters:
  - Visium fold-change definition (avg_log2FC from Table S6 or a linear ratio): UNSPECIFIED
  - which probes and which cell types or layers contribute a point: UNSPECIFIED ("Each spot represents a selected gene", Fig. S11 legend)
- Seed: not applicable

## C. Results and conclusions
| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | Spots under tissue and depth | 25,293 spots across six samples; 8,377 ± 1,482 UMIs and 3,395 ± 419 genes per spot (Results); 245 noise spots removed. Table S2 per-sample means of UMIs per spot (7,286; 7,995; 9,192; 11,027; 8,819; 8,522) average 8,807, and total UMIs / total spots = 8,847, so the Results' 8,377 is not reproduced from Table S2; its basis (for example after noise removal) is UNSPECIFIED. Genes per spot are not in Table S2. | 0, 2 |
| R2 | Integrated clustering resolves WM but not the six grey-matter layers | 8 clusters (0–7); one WM cluster | 5 |
| R3 | Conserved layer markers | 52 genes (Table S3). Known markers recovered: RORB (L4), PCP4 (L5), MBP (WM). Novel: SPARC (L1), CALB2 (L2), DIRAS2 and KRT17 (L6), among others. No marker conserved in all six for L3 (HOPX in 5/6). | 6 |
| R4 | Six samples suffice for conserved markers | Jaccard similarity stable for subsets of more than 5 samples | 7 |
| R5 | Layer modules mark layers in public frontal-cortex Visium | Qualitative (Fig. 2C, S5B) | 8 |
| R6 | Deconvolution: Exc neurons mainly in L2–L6; astrocytes highest in L1; oligodendrocytes highest in WM | Table S5. E.g. CT1 Oligo WM 0.394 against ≤ 0.07 in L1–L6; Astro L1 0.21–0.32 in all five samples with an L1 (0.221, 0.208, 0.317, 0.298, 0.297) | 9 |
| R7 | Proportions unchanged in AD except WM microglia | Micro WM up in AD: log2FC 1.336, p = 0.007 (two-way ANOVA) | 10 |
| R8 | Predicted proportions correlate with pciSeq for Astro, Endo, Exc and Oligo, but not Inh, Micro or OPC | r = 0.967 (text 0.997), 0.893, 0.883 and 0.800 (p < 0.03); Inh 0.518, Micro −0.305, OPC 0.579 (NS) | 11 |
| R9 | Pathology spots enriched in layers II–V | Descriptive; Table S4 | 12 |
| R10 | Global AD against CT DEGs: strongly skewed to upregulation | 1,008 up, 14 down (adj p < 0.05, \|log2FC\| > 0.25). Up includes C1QA, C1QB (log2FC 1.06), C1QC, LAPTM5, ENO1, KIF1B. Down: SNORC, CARTPT, MTRNR2L8, S100B, GAD1, ENHO, DEPP1, GADD45B, COX7A1, LINC00632, VWF, ETNPPL, HBB, HBA2. RBFOX3 "mean expression ... significantly higher in AD" (Discussion), although RBFOX3 is not in the Table S6 list of 1,008; the test behind that claim is UNSPECIFIED. | 13 |
| R11 | GO of upregulated DEGs | Top terms include regulation of trans-synaptic signalling, translational initiation, protein localisation to membrane, synapse organisation, axonogenesis, neutrophil activation, gliogenesis, protein targeting to ER, supramolecular fibre organisation, neuron death, response to metal ion, viral transcription, protein folding, ensheathment of neurons | 14 |
| R12 | AD-up DEGs overlap significantly with most published AD lists | Significant (BH adj p ≤ 0.05) for Piras up and down, Zhang up and down, Mathys up, Leng up and down, Grubman up, Seyfried (54 genes), PIG (8), OLIG (14), Otero-Garcia (43), DAM (8), ARM (10), WAM (25). Not significant: Brokaw up and down, Mathys down, Grubman down, A1 astrocyte. AD-down list: no significant overlaps. | 15 |
| R13 | Per-layer AD-up DEGs and layer-specific subsets | Per layer: L1 1,018; L2 796; L3 477; L4 1,130; L5 1,170; L6 1,326; WM 1,782. Layer-specific: L1 177, L2 21, L3 2, L4 71, L5 33, L6 80, WM 503. L1 includes SERPINA3 and CHI3L1. | 16 |
| R14 | WGCNA identifies eight modules | 8 modules, 840 genes. Turquoise 373 (SNAP25, TMSB10, ENC1, NRGN); Yellow 75 (MBP, BCAS1, MOBP, PLP1); Brown 84 (GFAP, S100A8, TIMP1, CHI3L2); Pink 28 (AQP1, CRYAB, SPP1, APOD, CD74); Blue 97 (AQP4, GLUL, SLC1A2); Black 54 (mitochondrial and ribosomal); Green 66; Red 63 | 17 |
| R15 | Module GO themes | Yellow: ensheathment of neurons, oligodendrocyte differentiation, fatty acid biosynthesis. Turquoise: synaptic transmission, synapse organisation, axonogenesis. Pink: protein targeting to ER, translation elongation, cell killing, amyloid fibril formation. Brown: neutrophil degranulation, endopeptidase regulation, response to unfolded protein, immune effector regulation. | 18 |
| R16 | Modules overlap with published AD lists | E.g. Turquoise with Brokaw-down: 21 genes, adj p ≈ 0 | 19 |
| R17 | Four modules selected as AD-relevant | Yellow, Turquoise, Pink, Brown | 20 |
| R18 | Hub-gene co-expression changes with pathology | In Aβ+, AT8+ and Aβ+/AT8+ spots against CT: within-Yellow and Yellow–Pink co-expression falls; within-Turquoise, within-Brown and Turquoise–Brown–Pink co-expression rises | 21, 22 |
| R19 | Co-expression varies with distance from pathology | With increasing distance (45–245 µm), Turquoise and Brown hub co-expression falls and Yellow and Pink rises. No clear change around Aβ+/AT8+ spots. | 23 |
| R20 | Pathology-specific DEGs | Each pathology has unique up and down genes (Fig. 6A). Aβ+ and AT8+ both show up: metal-ion stress response, detoxification, neurotransmitter uptake; down: ensheathment of neurons, protein folding, glial differentiation, synapse organisation. AT8+ also shows up: synaptic transmission; down: negative regulation of apoptosis. | 24 |
| R21 | Visium fold changes agree with RNAscope | Pearson r = 0.80, p = 0.0002 for probe genes in the 1,008 AD-up list (Fig. S11) | 25 |
| R22 | Pathology spots per pathology class and distance level | Counts in Table S9 (not supplied) | 3 |
| C1 | Cortical layers and WM of human MTG have conserved marker genes, including novel ones, that hold in AD and CT and transfer to frontal cortex | R3, R4, R5 | 6–8 |
| C2 | Early AD (Braak III–IV) MTG shows widespread upregulation, consistent with published AD datasets. This is attributed partly to the lack of neuronal loss at early stages. | R10–R12 | 13–15 |
| C3 | AD-upregulated genes differ by cortical layer and WM, which may underlie regional vulnerability | R13 | 16 |
| C4 | Pathology-dependent co-expression changes among oligodendrocyte (Yellow), synaptic (Turquoise), glial and immune (Brown) and Pink hub genes implicate neuron–glia communication. The loss of co-expression of oligodendrocyte hub genes is consistent with early oligodendrocyte dysfunction. | R14–R19 | 17–23 |
| C5 | Aβ plaques and AT8+ tau carry distinct as well as shared transcriptional signatures | R20 | 24 |
| C6 | Excitatory-neuron-rich layers II–V carry most pathology, consistent with excitatory neuronal vulnerability | R6, R9 | 9, 12 |
| C7 | Visium DEGs are reliable, as their fold changes agree with single-cell RNAscope | R10, R21 | 13, 25 |

Wet-lab outcomes that bear on the conclusions (no workflow steps). RNAscope HiPlex smFISH of 14 DEGs in layers II/III and V confirmed cell-type-specific changes in AD against CT and near pathology:

- KIF5A up in microglia, astrocytes and neurons.
- SLC1A3 up in astrocytes and microglia.
- PAQR6 and PLP1 down in oligodendrocytes.
- C1QB and SPP1 up in microglia near Aβ.

Fold changes in RNAscope correlated with Visium fold changes (Pearson r = 0.80, p = 0.0002; Fig. S11). KIF5A, PAQR6 and SLC1A3 are claimed as novel AD-pathology-associated genes. The probes were chosen from the step 24 DEGs (Fig. S9).

## D. Provenance
- PDF pages for methods: pp. 2–8 (Methods); the Results on pp. 8–16 and the figure legends of Fig. 1–6 and S1–S11 supply further parameters.
- Traceability:
  - Step 13: the logfc.threshold 0.25 and Bonferroni correction come from the Fig. 4B legend. That panel shows the trunk global DEG, so the parameters are attributed to the trunk.
  - Step 16: the per-layer thresholds come only from the Table S7 note, which is reached from the Fig. 4C (trunk) pointer "Additional file 8: Table S7". They are attributed to the trunk and tagged supplement-only.
  - Step 6: the cut-off P < 1e-10 comes from the Table S3 note, reached by the Fig. 2A pointer. Trunk.
  - Step 15 (first draft, superseded by the review move below): GeneOverlap 1.26.0 and the BH ≤ 0.05 rule had been attributed to step 15 from the module "Significance test" section.
  - Step 24: the "pseudo-bulk" wording is from the Fig. 6A legend. The Methods' FindMarkers description is not shown to apply, so the test is left UNSPECIFIED.
  - Step 9: num_samples = 1000 is listed by the paper inside the mod.train call. In cell2location it belongs to export_posterior. Recorded as stated.
  - Step 9: the proportion definition comes from the Table S5 note. The Results sentence for Fig. 3 points at "Additional file 5: Table S4", which by the SI list is the pathology table; the deconvolution is in Additional file 6 (MOESM6). The pointer is taken as meant for the deconvolution table (numbering error), so the definition stays on the trunk.
  - Step 15 (review move): GeneOverlap 1.26.0 and the "adjusted p ≤ 0.05" retention rule come from §Significance test for gene modules, which describes the module test (branch step 19, Fig. S7B). Nothing in the Fig. 4A legend or its Results sentence points at that section. Both were moved to step 19 only; step 15 now records implementation UNSPECIFIED and significance from §Statistical analysis (P < 0.05) and the Fig. 4A legend. Its BH adjustment stays, sourced to the Table S6 note that the Fig. 4A legend points at.
  - Step 21 (review change): power = 3 for the hub-gene TOM was an inference from step 17, not stated; now UNSPECIFIED.
  - Steps 10 and 11 (review additions): the unit of analysis, pooling and log2FC definition were established by recomputing from Table S5, a branch-only source; they sit on branch blocks only.
  - Steps 6, 13, 16, 17: supplement-sourced trunk parameters (Table S3 cut-off, Table S6 and S7 thresholds, Table S8 module sizes) are each reached from the Results sentence or legend for their trunk panel (Fig. 2A, 4A/4B, 4C, 5A); checked in this review and kept.
- Least certain trunk parameters:
  - Step 14 and 18 enrichment tool: clusterProfiler (Methods) against Enrichr (legends).
  - Step 13 and 16 assay: SCT, RNA or integrated.
  - Step 24 pseudo-bulk method.
  - Step 5 clustering resolution.
- Supplementary files read: MOESM1 (docx, Fig. S1–S11 legends); MOESM3 (Table S2); MOESM4 (Table S3); MOESM6 (Table S5); MOESM7 (Table S6); MOESM8 (Table S7); MOESM9 (Table S8).
- Code files read: none (no repository).
- Could not open or resolve:
  - Table S1 (Additional file 2: case demographics, per-case age, APOE).
  - Table S4 (Additional file 5: pathology spot proportions per layer).
  - Table S9 (Additional file 10: pathology spot counts, pathology DEGs and GO).
  - The scREAD portal (not fetched).
  - Supplement numbering conflict: the paper's Supplementary Information list gives Additional file 5 as Table S4 (pathology proportions) and Additional file 6 as Table S5 (deconvolution). The Results text cites "Additional file 5: Table S4" for deconvolution and "Additional file 6: Table S5" for pathology proportions. The supplied MOESM6 contains the deconvolution.
  - The Fig. 5A legend cites "Fig. S5" for WGCNA where Fig. S7 is meant.
  - The GEO GSE220442 file inventory (data_readme.md does not itemise it); whether the authors' layer and pathology labels are anywhere public other than the scREAD portal.
