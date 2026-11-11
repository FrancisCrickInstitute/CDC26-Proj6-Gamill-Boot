# Ground truth: hnRNP network and glia in FTLD-TDP pathological subtypes (frontal cortex snRNA-seq)

Source: Gatt A, Buhidma Y, Fodder K, et al. (2026). Transcriptomic and pathological analysis of the hnRNP network reveals glial involvement in frontotemporal lobar degeneration pathological subtypes. Brain Communications 8(3): fcag197. DOI 10.1093/braincomms/fcag197. Code: none (the paper links no repository and has no code-availability statement; see `code/SOURCES.md`). Everything below comes from the paper text, the figure legends, the figures themselves and Supplementary Tables 1 to 6. No parameter has been filled from a tool default.

Accessions: all sequencing data analysed in the trunk are the study's own frontal cortex snRNA-seq, GEO GSE288106. Step 25 (a branch) uses two external datasets, Synapse syn45351388 and GEO GSE219281. Steps 16 and 18 use the public POSTAR3 database. Step 22 uses per-case immunohistochemistry scores that are not sequencing data.

## A. Workflow (decision level)

0. Input — per-library gene-by-barcode UMI count tables for 17 frontal cortex snRNA-seq libraries (GSE288106), loaded into Seurat — cell-called, not yet QC'd, produced by the authors with Cell Ranger. The GEO deposit handed to an agent is a later state: one annotated Seurat object, i.e. the authors' output after steps 1 to 10 {trunk}
1. Alignment and UMI counting — Cell Ranger, hg38 — intronic reads were not counted although the material is nuclei `[upstream]` {trunk}
2. Nucleus-level quality filter — Seurat v5 — keep nuclei with 200 to 2500 detected genes and at most 5 % mitochondrial reads `[upstream]` {trunk}
3. Doublet removal — scDblFinder — nuclei called as doublets removed; settings not given `[upstream]` {trunk}
4. Library-level exclusion — two of six TDP C libraries (cases 30 and 34) dropped for "not passing checks", leaving 15 libraries and 93 833 nuclei; criteria not given `[upstream]` {trunk}
5. Normalisation and variance stabilisation — SCTransform — mitochondrial content regressed out {trunk}
6. Dimensionality reduction — PCA — top 20 principal components chosen from an elbow plot {trunk}
7. Batch correction — Harmony — across "sequencing batches"; the batch variable is not named {trunk}
8. Clustering — graph-based Louvain in Seurat on the principal components — 34 clusters (0 to 33); resolution not given {trunk}
9. Two-dimensional visualisation — UMAP {trunk}
10. Cell-type annotation — canonical marker genes per cluster, plus comparison with annotated reference datasets (CZ CELLxGENE Discover; Gittings et al. 2023) to assign cortical layer to excitatory neurons — 19 cell-type labels {trunk}
11. Differential expression per cell type, each FTLD-TDP subtype against controls — Seurat `FindMarkers`, Wilcoxon rank-sum on nuclei — adjusted P < 0.05, at least three nuclei per group; no donor-level aggregation and no covariates {trunk}
12. Overlap of significant genes between the three subtypes in L2–3 and in L3–5 excitatory neurons — three-way Venn diagram {trunk}
13. Heatmaps of the 75 most significant genes in L2–3 and L3–5 excitatory neurons — legend states Bonferroni-adjusted P-values `[branch-only]` {branch: Supp. Fig. 5}
14. Canonical pathway analysis of the significant genes per cell type and subtype — Qiagen Ingenuity Pathway Analysis (IPA) Core Analysis — right-tailed Fisher's exact test, activation z-score beyond ±2 {trunk}
15. Upstream regulator analysis — IPA Upstream Regulator module — reported for hnRNP-family and related RNA-binding proteins only {trunk}
16. Overlay of TDP-43 RNA targets on the significant genes of L2–3 and L3–5 excitatory neurons — POSTAR3 human CLIP database — counts by direction and volcano plots {trunk}
17. hnRNP gene-family expression changes across all cell types — heatmap of average log2 fold change for 27 genes, asterisk at adjusted P < 0.05 {trunk}
18. Similarity between each RNA-binding protein's target set and each cell type's significant genes — Jaccard index, targets from POSTAR3 {trunk}
19. Co-expression network — hdWGCNA on metacells, log-normalised and scaled — soft-thresholding power 6; eight modules reported {trunk}
20. Cell-type enrichment of modules — hypergeometric test of module genes against the top 400 positive markers per cell type (`FindAllMarkers`), Benjamini–Hochberg {trunk}
21. Differential module eigengenes, each subtype against controls — hdWGCNA `FindAllDMEs`, Wilcoxon {trunk}
22. Module–trait correlation — Pearson correlation of module eigengenes with diagnosis, TDP-43 pathology score and hnRNP E1/E2, G, R and Q inclusion scores, Bonferroni-adjusted {trunk}
23. Gene ontology enrichment of the blue, brown and green modules — clusterProfiler, FDR < 0.05 {trunk}
24. Hub genes of the blue, brown and green modules — kME, top 1 % (top 10 % in insets); RNA-binding-related hubs highlighted by GO-term overlap {trunk}
25. Confirmation of hnRNP gene changes in *C9orf72* cases in two published datasets — Wilcoxon, Bonferroni `[branch-only]` {branch: Supp. Fig. 6}

Tags: `[upstream]` for a step done before the code's input existed, by whoever produced that input; `[code-only]` for a step in the code but not the paper; `[paper-only]` for the reverse; `[supplement-only]` for a step described only in the supplement; `[branch-only]` for a branch split out from a trunk step because its parameters differ. Every line ends with `{trunk}` or `{branch: <terminal figure>}`.

Note on `[upstream]` here: there is no code, so "the code's input" is taken to be the object in the GEO deposit that the agent under test receives (the annotated Seurat object). Steps 1 to 4 were done by the authors before that object existed and are documented in the paper's Methods; they are still part of the paper's own analysis and are recorded in full in section B. Steps 5 to 10 have also already been applied to that object (it carries the authors' cell-type labels), but they are not tagged `[upstream]`: whether the object retains raw counts, so that they can be redone, is unverified (see step 0). All steps are `[paper-only]` in the trivial sense that no code exists; the tag is not repeated on each line.

Wet-lab work (phospho-TDP-43 quantification, hnRNP immunohistochemistry and their Kruskal–Wallis statistics in Prism 10.0 and SPSS v.29) is not an analysis step here. Its outcome is mentioned in section C only where a transcriptomic conclusion also rests on it.

## B. Full parameter record

### Step 0: Input
- Loaded by: no code available. Paper §Methods "Single-nucleus RNA-seq data and analysis": "The resulting gene count table was analysed using the Seurat package (v.5)".
- Object: gene count tables from Cell Ranger, one per library, 17 libraries (3 TDP A, 3 TDP A-C9, 6 TDP C, 5 controls); accession GSE288106. Whether the filtered or the raw barcode matrices were loaded is UNSPECIFIED.
- Already done to it: alignment to hg38, exonic-only UMI counting and barcode (cell) calling by Cell Ranger, run by the authors (paper §Methods).
- Not yet done to it: nucleus-level QC, doublet removal, library exclusion, normalisation, batch correction, clustering, annotation.
- State of the GEO deposit given to the agent under test (GSE288106): per `/home/claude/cdc/data_readme.md`, an "annotated Seurat" object stored as a double-gzipped `.rds.gz`, including the five control donors. That object is downstream of steps 1 to 10 and carries the authors' cell-type labels. Its dimensions, its assays and layers, its metadata column names and whether it holds 15 or 17 libraries were not recorded in `data_readme.md`.
- Evidence: paper §Methods and §Data availability ("The raw and pre-processed snRNA-seq data … GSE288106"); `data_readme.md` Tier 5 row and "Practical caveats". The state of the deposited object (already filtered to 93 833 nuclei or not; raw counts retained or not) is UNSPECIFIED: it was not verified by inspection in the material available here.

### Step 1: Alignment and UMI counting
- Tool: Cell Ranger, version UNSPECIFIED (paper §Methods names the tool only)
- Figure: none (feeds step 2)
- Path: trunk
- Input: raw sequencing reads, 17 libraries, GSE288106 (10x Chromium single-cell 3' v3; NovaSeq 6000)
- Output: gene-by-barcode UMI count table per library
- Parameters:
  - intronic reads = not included (paper §Methods: "processed through CellRanger (10X Genomics) without the inclusion of intronic reads")
  - expected cells / force cells = UNSPECIFIED
  - chemistry setting = UNSPECIFIED
- Model / reference: human reference genome hg38 (paper §Methods); reference package release and gene annotation version UNSPECIFIED
- Seed: UNSPECIFIED

### Step 2: Nucleus-level quality filter
- Tool: Seurat v5 (version source: paper §Methods, "Seurat package (v.5)"; minor version UNSPECIFIED); R version UNSPECIFIED
- Figure: none (feeds step 3)
- Path: trunk
- Input: per-library count tables from step 1 (GSE288106)
- Output: filtered nuclei
- Parameters:
  - minimum detected genes = 200 (paper §Methods: "nuclei with fewer than 200 … detected genes … were excluded")
  - maximum detected genes = 2500 (paper §Methods)
  - maximum mitochondrial read fraction = 5 % (paper §Methods: "more than 5 % of reads mapping to mitochondrial genes")
  - UMI-count bounds = UNSPECIFIED (the text says QC was "based on the number of detected genes and UMIs" but gives no UMI threshold)
  - minimum cells per gene = UNSPECIFIED
  - applied per library or after merging = UNSPECIFIED
- Model / reference: none
- Seed: not applicable

### Step 3: Doublet removal
- Tool: scDblFinder, version UNSPECIFIED (paper §Methods). The citation attached to it (ref. 29) is Lun et al. 2016, the Bioconductor low-level workflow paper, not the scDblFinder paper.
- Figure: none (feeds step 4)
- Path: trunk
- Input: nuclei after step 2 (the text lists doublet removal after the gene and mitochondrial filter; the actual order is UNSPECIFIED) (GSE288106)
- Output: singlet nuclei
- Parameters:
  - run per library or on the merged object = UNSPECIFIED
  - expected doublet rate = UNSPECIFIED
  - score threshold / use of the tool's own call = UNSPECIFIED
  - number of nuclei removed = UNSPECIFIED
- Model / reference: none
- Seed: UNSPECIFIED

### Step 4: Library-level exclusion
- Tool: none named
- Figure: Fig. 3A legend (group sizes), Supplementary Table 1 (asterisks)
- Path: trunk
- Input: 17 libraries after steps 2 and 3 (GSE288106)
- Output: 15 libraries (3 TDP A, 3 TDP A-C9, 4 TDP C, 5 controls); 93 833 nuclei in total
- Parameters:
  - libraries excluded = cases 30 and 34, both TDP C (Supplementary Table 1 and its legend: "the two cases which were later eliminated from scRNAseq analysis after not passing quality checks")
  - libraries sequenced (17, Supplementary Table 1 column "Included in ScRNASeq analysis"; paper §Methods points there: "The cases used in this analysis are highlighted in Supplementary Table 1") = TDP A cases 2, 3, 7; TDP A-C9 cases 20, 21, 25; TDP C cases 28, 29, 30*, 33, 34*, 35; controls 39, 44, 47, 49, 51 (* = excluded)
  - libraries retained (15) = cases 2, 3, 7 (TDP A); 20, 21, 25 (TDP A-C9); 28, 29, 33, 35 (TDP C); 39, 44, 47, 49, 51 (controls) (Supplementary Table 1)
  - exclusion criteria = UNSPECIFIED (paper §Results: "excluding two samples for not passing checks")
  - point in the workflow at which they were dropped = UNSPECIFIED
- Model / reference: none
- Seed: not applicable

### Step 5: Normalisation and variance stabilisation
- Tool: SCTransform (Hafemeister and Satija 2019) within Seurat v5; sctransform package version UNSPECIFIED
- Figure: none (feeds step 6)
- Path: trunk
- Input: retained nuclei, UMI counts (GSE288106)
- Output: normalised and scaled expression (SCT)
- Parameters:
  - variable regressed out = mitochondrial gene content (paper §Methods: "Mitochondrial gene content was regressed out")
  - other covariates regressed = none stated
  - model flavour (original or v2) = UNSPECIFIED
  - number of variable features = UNSPECIFIED
  - run per library or on the merged object = UNSPECIFIED
- Model / reference: none
- Seed: UNSPECIFIED

### Step 6: Dimensionality reduction (PCA)
- Tool: Seurat v5 PCA
- Figure: none (feeds steps 7 and 8)
- Path: trunk
- Input: scaled data from step 5 (GSE288106)
- Output: principal components
- Parameters:
  - components kept = top 20, chosen from an elbow plot (paper §Methods)
  - components computed = UNSPECIFIED
  - features used = UNSPECIFIED
- Model / reference: none
- Seed: UNSPECIFIED

### Step 7: Batch correction
- Tool: Harmony, version UNSPECIFIED (paper §Methods; no citation given)
- Figure: none (feeds step 8); Fig. 3B(ii) shows nuclei coloured by group
- Path: trunk
- Input: principal components from step 6 (GSE288106)
- Output: batch-corrected embedding
- Parameters:
  - batch variable = "sequencing batches" (paper §Methods); the column, and whether it is the library, the case or a run identifier, is UNSPECIFIED. The paper gives no table of batch membership.
  - theta, lambda, number of iterations = UNSPECIFIED
  - components passed in = UNSPECIFIED (20 by implication of step 6, not stated)
- Model / reference: none
- Seed: UNSPECIFIED
- Discrepancy: none between sources, but the text is internally ambiguous. It states Harmony before PCA, and then says "The PCA-generated principal components were used for clustering". Whether neighbours, clusters and UMAP were computed on the Harmony-corrected embedding or on the uncorrected principal components is UNSPECIFIED.

### Step 8: Clustering
- Tool: Seurat v5 graph-based clustering, Louvain algorithm (paper §Methods)
- Figure: Fig. 3C (clusters 0 to 33)
- Path: trunk
- Input: 20 principal components (see the ambiguity in step 7) (GSE288106)
- Output: 34 clusters, numbered 0 to 33
- Parameters:
  - algorithm = Louvain (paper §Methods)
  - dimensions = 20 (paper §Methods)
  - resolution = UNSPECIFIED
  - number of neighbours (k) = UNSPECIFIED
- Model / reference: none
- Seed: UNSPECIFIED

### Step 9: UMAP visualisation
- Tool: UMAP (within Seurat by implication; not stated)
- Figure: Fig. 3B(i), 3B(ii)
- Path: trunk
- Input: reduced dimensions from steps 6 and 7 (GSE288106)
- Output: two-dimensional coordinates for 93 833 nuclei
- Parameters:
  - dimensions, neighbours, minimum distance = UNSPECIFIED
- Model / reference: none
- Seed: UNSPECIFIED

### Step 10: Cell-type annotation
- Tool: manual, from marker-gene expression per cluster (Seurat dot plot); method used for "comparative mapping" to references UNSPECIFIED
- Figure: Fig. 3B(i), Fig. 3C; Supplementary Table 4 sheet "Nuclei collected per cell type"
- Path: trunk
- Input: 34 clusters (GSE288106)
- Output: 19 cell-type labels (Supplementary Table 4): Astrocytes, Endothelial_cells, Fibroblasts, L2_3_intra_neurons, L3_5_intra_neurons, L5_6_near_projecting_neurons, L6_intra_neurons, L6_L6B_neurons, LAMP5_Interneurons, Mature_Ols, Microglia, OPCs, Pericytes, PVALB_Interneurons, RELN_Interneurons, Smooth_muscles, SST_Interneurons, Vascular_cells, VIP_Interneurons
- Parameters:
  - marker genes shown in Fig. 3C = GPR17, PDGFRA, VCAN (OPC); MOBP, MBP, MOG (oligodendrocyte); AQP4, ALDH1L1, GFAP (astrocyte); CX3CR1, P2RY12, ITGAM (microglia); RBFOX3, CUX2, NRGN, SLC17A7 (neuronal and excitatory); GAD1, GAD2, PVALB, VIP, SST, LAMP5, RELN (inhibitory); PDGFRB, MYH11, CD34, DCN (vascular and mesenchymal). The grouping in brackets is the standard reading of these markers; the figure does not label it.
  - marker source = "brain-focused transcriptomic databases and relevant literature" (refs 31 Gittings et al. 2023, 32 CZ CELLxGENE Discover) (paper §Methods)
  - excitatory layer assignment = "comparative mapping to annotated reference datasets from the CZ CellxGene Discover database and relevant published snRNA-seq datasets" (paper §Results); which reference datasets, and whether by label transfer or by marker comparison, UNSPECIFIED
  - cluster-number to cell-type mapping = UNSPECIFIED. The Fig. 3C legend says it is in Supplementary Table 4, but the supplied table gives only nuclei per cell type per group.
- Model / reference: CZ CELLxGENE Discover (dataset ids UNSPECIFIED); Gittings et al. 2023 (Synapse syn45351388)
- Seed: not applicable
- Discrepancy: the labels differ between places in the paper. Supplementary Table 4 has 19 labels with a single "Astrocytes"; Fig. 3D splits "GFAP+ Astrocytes" and "GFAP- Astrocytes" and has one "L6-6B neurons" entry without a separate L6 entry; Fig. 6A and Fig. 8A use 18 and 19 labels with one "Astrocytes". The text counts clusters by class (seven excitatory, five inhibitory, six oligodendrocyte, two microglial, four astrocytic, two OPC) and also mentions peripheral immune cells and leptomeningeal cells, which have no label in Supplementary Table 4 (presumably inside "Vascular_cells").

### Step 11: Differential expression per cell type
- Tool: Seurat v5 `FindMarkers` (paper §Methods)
- Figure: Fig. 3D(i–iii); Supplementary Table 4 sheets "DEGs TDPA vs CTRL", "DEGs TDPA-C9 vs CTRL", "DEGs TDPC vs CTRL"; feeds steps 12 to 18
- Path: trunk
- Input: annotated nuclei (GSE288106); for each cell type, nuclei of one subtype against nuclei of controls
- Output: per cell type and subtype, genes with average log2 fold change and adjusted P-value
- Parameters:
  - test = Wilcoxon rank-sum (paper §Methods)
  - unit of observation = single nuclei, pooled over donors within a group (no donor-level aggregation is described)
  - covariates = none stated
  - comparisons = TDP A vs control, TDP A-C9 vs control, TDP C vs control, within each cell type
  - significance = "false discovery rate (FDR) of < 0.05" (paper §Methods); Fig. 3D and Fig. 6A legends: "Wilcoxon test followed by the Benjamini–Hochberg method"
  - minimum nuclei per group = 3 (paper §Methods: "minimum cut-off of three nuclei per group"). Consistent with Supplementary Table 4: L5_6_near_projecting_neurons (2 control nuclei, 0 TDP A-C9 nuclei) has no entry in any DEG sheet.
  - log fold-change threshold = UNSPECIFIED. The DEG sheets contain |average log2FC| down to 0.0002 (TDP C), 0.012 (TDP A) and 0.054 (TDP A-C9), so no effective fold-change filter was applied to the reported lists.
  - minimum fraction of nuclei expressing = UNSPECIFIED
  - assay and layer tested (SCT or RNA; counts or normalised data) = UNSPECIFIED
  - correction of SCT models across libraries before testing = UNSPECIFIED
- Model / reference: none
- Seed: not applicable
- Discrepancy: the multiple-testing correction is described in two ways. Methods and the legends of Figs 3D and 6A say FDR / Benjamini–Hochberg. The legends of Supplementary Figs 5 and 6 say the Wilcoxon test "applies a Bonferroni correction across all tested genes to calculate adjusted p-values", which is how Seurat's `FindMarkers` output column is defined. Supplementary Table 4 gives one "Adjusted p-value" column without naming the method. The adjusted values in that table are almost all distinct (10, 1 and 21 repeated values among the 5243, 4444 and 8394 rows of the three sheets; Benjamini–Hochberg values would be expected to show many ties) and thin out towards 0.05 (2.4 to 2.9 % of listed genes lie between 0.04 and 0.05), which fits a Bonferroni multiplication better than Benjamini–Hochberg, but this cannot be confirmed without the unadjusted P-values. Which correction the main figures follow is therefore uncertain; the recorded trunk value is "adjusted P < 0.05, method stated as FDR/BH".

### Step 12: Overlap of significant genes between subtypes
- Tool: UNSPECIFIED (three-way Venn diagram)
- Figure: Fig. 4A(ii) (L2–3), Fig. 5A(ii) (L3–5)
- Path: trunk
- Input: significant genes from step 11 for L2_3_intra_neurons and L3_5_intra_neurons, three subtypes (GSE288106)
- Output: counts and percentages of the union per Venn region
- Parameters:
  - gene sets = all genes with adjusted P < 0.05, both directions combined (the Venn counts are reproduced exactly from Supplementary Table 4 when direction is ignored)
- Model / reference: none
- Seed: not applicable

### Step 13: Top-75 heatmaps
- Tool: UNSPECIFIED
- Figure: Supplementary Fig. 5
- Path: branch(Supp. Fig. 5)
- Input: step 11 output for L2–3 and L3–5 excitatory neurons (GSE288106)
- Output: heatmaps of average log2FC for the 75 most significant genes per cell type across the three subtypes
- Parameters:
  - number of genes = 75 (Supp. Fig. 5 legend)
  - ranking = "most significantly differentially expressed" (legend); how the 75 were chosen across three comparisons is UNSPECIFIED
  - adjustment = Bonferroni across all tested genes (Supp. Fig. 5 legend)
- Model / reference: none
- Seed: not applicable

### Step 14: Canonical pathway analysis
- Tool: Qiagen Ingenuity Pathway Analysis (IPA), Core Analysis; version and content release UNSPECIFIED (paper §Methods "IPA pathway analysis")
- Figure: Fig. 4A(iii), Fig. 5A(iii), Fig. 7A(i), Fig. 7B(i); Supplementary Table 5 (12 sheets: L2–3 neurons, L3–5 neurons, Astrocytes, Mature Ols, each for TDPA, TDPA-C9, TDPC)
- Path: trunk
- Input: significant genes from step 11 with their fold changes, per cell type and subtype (GSE288106)
- Output: canonical pathways with −log10 P, ratio, activation z-score and member molecules
- Parameters:
  - identifier mapping = to human gene symbols (GenBank, HUGO/HGNC, Entrez Gene) (paper §Methods)
  - reference set = human IPA Knowledge Base, Genes only (paper §Methods)
  - molecule types = all supported (paper §Methods)
  - test = right-tailed Fisher's exact test (paper §Methods and legends)
  - significance = FDR < 0.05 (paper §Methods); the figure legends instead draw the line at −log10 P = 1.3, i.e. unadjusted P < 0.05
  - activation call = |z-score| > 2 (paper §Methods: "z-score > ± 2 considered sufficiently dysregulated")
  - pathways displayed = top 10 by −log10 P per cell type and subtype (legends). Comparing the panels with Supplementary Table 5 shows that pathways without an activation z-score (for example "Coronavirus Replication Pathway" in L2–3 neurons, "Circadian Rhythm Signaling" in TDP C astrocytes) are skipped in the figures; this rule is not stated.
  - expression cut-offs applied inside IPA = UNSPECIFIED
  - cell types analysed = Methods say "across all nuclei clusters"; Supplementary Table 5 and the figures report four (L2–3, L3–5, astrocytes, mature oligodendrocytes)
- Model / reference: IPA Knowledge Base (release UNSPECIFIED)
- Seed: not applicable
- Discrepancy: significance is "FDR < 0.05" in Methods and unadjusted P < 0.05 (−log10 P > 1.3) in the legends of Figs 4, 5 and 7. The panels are titled "Gene ontology analysis" / "GO analysis" although they show IPA canonical pathways. Figures follow the legends (−log10 P axis).

### Step 15: Upstream regulator analysis
- Tool: IPA Upstream Regulator Analysis (same Core Analyses as step 14)
- Figure: Fig. 4B(i), Fig. 5B(i), Fig. 7A(ii), Fig. 7B(ii)
- Path: trunk
- Input: as step 14 (GSE288106)
- Output: predicted regulators with P-value and predicted direction
- Parameters:
  - test = right-tailed Fisher's exact test (paper §Methods; legends)
  - significance = FDR < 0.05 (paper §Methods); legends rank by "−log10 adjusted P-value", but the axis printed on the panels reads "−log10 p-value" (Fig. 5B(i)), so whether the plotted value is adjusted is UNSPECIFIED; plots carry a dotted line near 1.3 to 2 on that axis
  - direction = from the activation z-score, shown as up or down (legends)
  - regulators shown = restricted to hnRNP-family and related RNA-binding proteins ("focused on hnRNPs", "constrained to hnRNP family members"); the list used for the restriction is UNSPECIFIED (those appearing: HNRNPA1, HNRNPA2B1, HNRNPDL, HNRNPD, HNRNPH1, HNRNPK, HNRNPR, HNRNPU, FUS, TARDBP, PTBP1)
  - meaning of the number printed beside each bar = UNSPECIFIED (not explained in the legends; by analogy with the pathway panels it is probably the number of target genes in the dataset)
- Model / reference: IPA Knowledge Base (release UNSPECIFIED)
- Seed: not applicable

### Step 16: TDP-43 target overlay in excitatory neurons
- Tool: POSTAR3 database (Zhao et al. 2022), human CLIP-seq data; software for the overlap UNSPECIFIED
- Figure: Fig. 4B(ii), 4B(iii) (L2–3); Fig. 5B(ii), 5B(iii) (L3–5)
- Path: trunk
- Input: significant genes of L2–3 and L3–5 excitatory neurons from step 11 (GSE288106); TDP-43 target list from POSTAR3 (external)
- Output: number of significant genes that are TDP-43 targets, split into up and down, per subtype; volcano plots of TDP-43 target genes
- Parameters:
  - target definition = genes bound by TDP-43 in POSTAR3 human data (paper §Methods "hnRNP target Jaccard similarity analysis")
  - POSTAR3 filters (CLIP technology, cell line or tissue, peak caller, score threshold, binding-site-to-gene rule) = UNSPECIFIED
  - volcano axes = log2 fold change against −log10 adjusted P-value from the step 11 Wilcoxon test (Fig. 4B(iii) and Fig. 5B(iii) legends)
  - volcano thresholds for colouring (fold change and adjusted P) = UNSPECIFIED (from the plots, coloured points lie at roughly |log2FC| > 1; not stated)
- Model / reference: POSTAR3 (download date UNSPECIFIED)
- Seed: not applicable

### Step 17: hnRNP gene-family heatmap
- Tool: UNSPECIFIED (heatmap of step 11 statistics)
- Figure: Fig. 6A(i–iii)
- Path: trunk
- Input: step 11 statistics for the gene panel in every cell type (GSE288106)
- Output: average log2FC per gene, cell type and subtype, with asterisks at adjusted P < 0.05
- Parameters:
  - gene panel (27) = FUS, HNRNPA0, HNRNPA1, HNRNPA2B1, HNRNPA3, HNRNPAB, HNRNPC, HNRNPD, HNRNPDL, HNRNPF, HNRNPH1, HNRNPH2, HNRNPH3, HNRNPK, HNRNPL, HNRNPLL, HNRNPM, HNRNPR, HNRNPU, HNRNPUL1, HNRNPUL2, PCBP1, PCBP2, PTBP1, RBMX, SYNCRIP, TARDBP (Fig. 6A row labels)
  - cell types (18) = all labels of step 10 except L5_6_near_projecting_neurons
  - significance = FDR < 0.05, "Wilcoxon test followed by the Benjamini–Hochberg method" (Fig. 6A legend)
  - how fold changes were obtained for genes not passing significance = UNSPECIFIED (the heatmap shows a value in nearly every cell, so the test must have been run without a fold-change or expression pre-filter for this panel)
- Model / reference: none
- Seed: not applicable

### Step 18: Jaccard similarity of RBP targets and significant genes
- Tool: UNSPECIFIED (Jaccard index); targets from POSTAR3 (Zhao et al. 2022)
- Figure: Fig. 6B(i–iii)
- Path: trunk
- Input: significant genes per cell type and subtype from step 11 (GSE288106); target gene lists per RNA-binding protein from POSTAR3 (external)
- Output: Jaccard index for each RNA-binding protein by cell type, per subtype (colour scale 0 to 0.5)
- Parameters:
  - RNA-binding proteins (17, Fig. 6B column labels) = FUS, HNRNPA1, HNRNPA2B1, HNRNPC, HNRNPD, HNRNPF, HNRNPH, HNRNPH1, HNRNPK, HNRNPL, HNRNPM, HNRNPU, HNRNPUL1, PCBP1, PCBP2, PTBP1, TDP-43
  - index = Jaccard similarity between the target set and the significant-gene set (paper §Methods); the formula is not written out and no universe restriction is described
  - POSTAR3 filters = UNSPECIFIED (as step 16)
  - cell types = 18 (as step 17)
- Model / reference: POSTAR3 (download date UNSPECIFIED)
- Seed: not applicable

### Step 19: Co-expression network (hdWGCNA)
- Tool: hdWGCNA (Morabito et al. 2023), version UNSPECIFIED (paper §Methods "hdWGCNA analysis")
- Figure: Fig. 8A–D; Supplementary Table 6; feeds steps 20 to 24
- Path: trunk
- Input: the annotated dataset (GSE288106). Fig. 8A and the title of Fig. 8B(i) ("across all cells") indicate that all cell types were used together; which nuclei entered the network is not stated in Methods.
- Output: gene modules, module eigengenes, kME per gene
- Parameters:
  - metacell aggregation = yes (paper §Methods); grouping variables, k, maximum shared cells, minimum cells per group = UNSPECIFIED
  - metacell normalisation = log-normalised and scaled (paper §Methods)
  - gene selection for the network = UNSPECIFIED (Supplementary Table 6 lists 3730 genes with a module assignment)
  - soft-thresholding power = 6, "the lowest value at which the scale-free topology model fit (R²) exceeded 0.8" (paper §Methods)
  - network type (signed or unsigned) = UNSPECIFIED
  - minimum module size, merge cut height, deep split = UNSPECIFIED
  - eigengene harmonisation by batch = UNSPECIFIED
- Model / reference: none
- Seed: UNSPECIFIED
- Discrepancy: the Results and Fig. 8A/B report eight modules named red, yellow, green, cyan, blue, brown, black and pink. Supplementary Table 6 ("Module eigengene based connectivity across modules") lists five modules: turquoise (1688 genes), brown (892), yellow (553), blue (515) and green (82), 3730 genes in all, with no red, cyan, black or pink. The top-kME genes of blue, brown and green in the table match the hub genes drawn in Fig. 8D, so the table and Fig. 8D agree with each other, while the module set in Fig. 8A/B differs. Which run the figures follow cannot be resolved from the supplied material.

### Step 20: Cell-type enrichment of modules
- Tool: Seurat `FindAllMarkers`; base R `phyper`; Benjamini–Hochberg (paper §Methods)
- Figure: Fig. 8A (asterisks)
- Path: trunk
- Input: annotated nuclei and module gene lists (GSE288106)
- Output: for each module and cell type, overlap, fold enrichment and adjusted P
- Parameters:
  - marker detection = `FindAllMarkers`, positive markers only, log2 fold-change threshold 0.25 (paper §Methods)
  - marker test, minimum fraction expressing, P-value filter on markers = UNSPECIFIED
  - gene universe = genes in the hdWGCNA network (paper §Methods; Fig. 8A legend)
  - markers kept = top 400 per cell type by average log2 fold change (paper §Methods)
  - test = hypergeometric, upper tail ("overlap greater than expected by chance") (paper §Methods)
  - correction = Benjamini–Hochberg (paper §Methods)
  - call = FDR < 0.05 and at least 5 overlapping genes (paper §Methods)
  - effect size = fold enrichment (paper §Methods)
  - dot plot values in Fig. 8A = average and percentage "expression" of module eigengenes per cell type (legend); how computed UNSPECIFIED
- Model / reference: none
- Seed: not applicable

### Step 21: Differential module eigengenes
- Tool: hdWGCNA `FindAllDMEs` (paper §Methods, written "hdWGNCA, 'FindAllDMEs' function")
- Figure: Fig. 8B(ii)
- Path: trunk
- Input: module eigengenes per nucleus, grouped by diagnostic group (GSE288106)
- Output: average log2 fold change of each module eigengene, each subtype against controls, with adjusted P
- Parameters:
  - test = Wilcoxon (paper §Methods; Fig. 8B(ii) legend)
  - comparison = each subtype against controls (paper §Methods: "modules were compared to control"). How a one-against-rest function was made to compare against controls only is UNSPECIFIED.
  - correction = Benjamini–Hochberg; non-significant (FDR ≥ 0.05) marked with a cross (Fig. 8B(ii) legend)
  - nuclei included (all cell types together or a subset) = UNSPECIFIED
  - harmonised or raw eigengenes = UNSPECIFIED
- Model / reference: none
- Seed: not applicable

### Step 22: Module–trait correlation
- Tool: hdWGCNA module–trait correlation (function not named)
- Figure: Fig. 8B(i)
- Path: trunk
- Input: module eigengenes per nucleus (GSE288106); per-case traits from the study's immunohistochemistry (not sequencing data; TDP-43 counts in Supplementary Table 1, per-case hnRNP inclusion scores not supplied anywhere)
- Output: Pearson r and adjusted P for each module–trait pair
- Parameters:
  - correlation = Pearson (paper §Methods)
  - test = two-tailed t-test (paper §Methods)
  - correction = Bonferroni (paper §Methods; legend). The legend also says "FDR is shown in parentheses with values < 0.05 indicated with an asterisk".
  - traits = clinical diagnosis (control versus FTLD), TDP-43 pathology score, hnRNP E1/E2, G, R and Q inclusion scores (Fig. 8B(i); paper §Results)
  - unit = nuclei ("Module-trait correlation across all cells", Fig. 8B(i) title); every nucleus carries its case's trait value
  - which TDP-43 score (frontal combined, inclusions, neurites or another region) = UNSPECIFIED
  - coding of diagnosis = UNSPECIFIED
  - handling of cases without hnRNP immunohistochemistry = UNSPECIFIED. By Supplementary Table 1, only cases 7, 20, 21, 28, 33, 35 and 39 of the 15 retained snRNA-seq cases were in the hnRNP immunohistochemistry cohort.
- Model / reference: none
- Seed: not applicable

### Step 23: GO enrichment of modules
- Tool: clusterProfiler (Wu et al. 2021), version UNSPECIFIED (paper §Methods)
- Figure: Fig. 8C(i–iii)
- Path: trunk
- Input: gene lists of the blue, brown and green modules (GSE288106)
- Output: enriched GO terms per module
- Parameters:
  - ontologies = biological process, molecular function, cellular component (paper §Methods)
  - ranking and significance = adjusted P, FDR < 0.05 (paper §Methods)
  - modules analysed = those "showing significant associations with disease status and pathological burden": blue, brown, green
  - background gene universe = UNSPECIFIED
  - redundancy reduction of terms = UNSPECIFIED
  - number of terms shown = 3 (blue), 10 (brown), 15 (green) in Fig. 8C; selection rule UNSPECIFIED
  - the "Z-score" size key in Fig. 8C = UNSPECIFIED (the legend says dot size is the number of genes)
- Model / reference: GO annotation release UNSPECIFIED
- Seed: not applicable

### Step 24: Hub genes
- Tool: hdWGCNA (kME; hub-gene network plots)
- Figure: Fig. 8D(i–iii); Supplementary Table 6
- Path: trunk
- Input: network from step 19 (GSE288106)
- Output: genes ranked by kME within each module
- Parameters:
  - kME = Pearson correlation between a gene's expression and the module eigengene (paper §Methods)
  - hub definition = top 1 % of genes by kME within the module (paper §Methods; Fig. 8D title); top 10 % shown in inset network plots
  - RNA-binding-related highlighting = hubs overlapping GO terms for RNA processes, splicing and binding, outlined in red (paper §Methods; legend); the GO terms used are UNSPECIFIED
- Model / reference: none
- Seed: not applicable
- Discrepancy: by Supplementary Table 6 the top 1 % would be about 6 genes for blue (515), 9 for brown (892) and 1 for green (82). Fig. 8D labels 5 blue genes plus QKI, 9 brown genes plus five RNA-related genes, and 3 green genes. The RNA-related genes outlined in red lie in the top 10 %, not the top 1 % (QKI rank 41 of 515; NEAT1 23, ZCCHC24 42, DDX17 64, MSI2 71, CSRP1 81 of 892). Gene names in the text differ from the figure and table: "PIP4K2" is PIP4K2A, "SLC39A1" is SLC39A11, "ZCCHC2" is ZCCHC24.

### Step 25: External-dataset confirmation
- Tool: Wilcoxon rank-sum test with Bonferroni correction (Supp. Fig. 6 legend); software UNSPECIFIED
- Figure: Supplementary Fig. 6
- Path: branch(Supp. Fig. 6)
- Input: Gittings et al. 2023, Synapse syn45351388 (12 controls, 9 FTLD-TDP A *C9orf72*); Li et al. 2023, GEO GSE219281 (6 controls, 5 FTD-C9). Neither is in GSE288106.
- Output: average log2FC of hnRNP-network genes per cell type, *C9orf72* cases against controls, asterisk at adjusted P < 0.05
- Parameters:
  - starting point (authors' processed objects and labels, or re-processing) = UNSPECIFIED
  - cell-type labels used = UNSPECIFIED
  - adjustment = Bonferroni across all tested genes (legend), described in the same legend as "false discovery rate of < 0.05"
- Model / reference: none
- Seed: not applicable

## C. Results and conclusions

| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | Libraries and nuclei retained | 17 libraries sequenced; 2 TDP C libraries (cases 30, 34) excluded; 15 retained (3 TDP A, 3 TDP A-C9, 4 TDP C, 5 controls); 93 833 nuclei. Per group (Supp. Table 4): controls 17 458; TDP A 17 237; TDP A-C9 17 608; TDP C 41 530 | 2, 3, 4 |
| R2 | Number of clusters | 34 (numbered 0 to 33): seven excitatory neuronal, five inhibitory neuronal (VIP, SST, PVALB, LAMP5, RELN), six oligodendrocyte, two microglial, four astrocytic, two OPC, plus endothelial cells, fibroblasts, pericytes and other vascular-associated cells (peripheral immune, leptomeningeal) | 8, 10 |
| R3 | Cell types and nuclei per type | 19 labels; totals over the four groups: Mature_Ols 24 911; Astrocytes 12 686; Microglia 8802; L2_3_intra_neurons 8184; OPCs 6030; L6_intra_neurons 5219; L3_5_intra_neurons 4770; VIP_Interneurons 3696; Endothelial_cells 3278; PVALB_Interneurons 3145; LAMP5_Interneurons 2179; Vascular_cells 2090; SST_Interneurons 1826; L6_L6B_neurons 1593; RELN_Interneurons 1548; Smooth_muscles 1427; Pericytes 1099; L5_6_near_projecting_neurons 733 (727 of them TDP A); Fibroblasts 617. Per-group counts are in the detail table below | 10 |
| R4 | Number of significant genes per comparison (all cell types summed, gene-by-cell-type rows) | TDP A vs control 5243; TDP A-C9 vs control 4444; TDP C vs control 8394 (Supp. Table 4) | 11 |
| R5 | Cell types with the most significant genes | Mature oligodendrocytes 1268 / 965 / 3125 (TDP A / TDP A-C9 / TDP C); astrocytes 712 / 1920 / 890; L2–3 excitatory neurons 767 / 477 / 1363; OPCs 537 / 179 / 676; L3–5 excitatory neurons 698 / 198 / 513. The text names L2–3 excitatory neurons, mature oligodendrocytes, OPCs and astrocytes as changed in all subtypes, with more change in L3–5 in sporadic TDP A and TDP C | 11 |
| R6 | Direction of change in glia | Mature oligodendrocytes mostly up: 1218 up / 50 down (TDP A), 772 / 193 (TDP A-C9), 2977 / 148 (TDP C). Astrocytes mostly up in TDP A (518 / 194) and TDP C (622 / 268) but mostly down in TDP A-C9 (129 up / 1791 down) | 11 |
| R7 | Overlap in L2–3 excitatory neurons | Union 1853 genes. Shared by all three 155 (8.4 %); TDP A only 296 (16.0 %); TDP C only 817 (44.1 %); TDP A-C9 only 141 (7.6 %); TDP A and TDP C 263 (14.2 %); TDP A and TDP A-C9 53 (2.9 %); TDP A-C9 and TDP C 128 (6.9 %). TDP C has the most unique genes. The text says TDP A and TDP A-C9 show "greater transcriptional similarity" (citing Supp. Fig. 5); by these counts the largest pairwise-only overlap is TDP A with TDP C (263), not TDP A with TDP A-C9 (53) | 12 |
| R8 | Overlap in L3–5 excitatory neurons | Union 1197 genes. Shared by all three 12 (1.0 %); TDP A only 551 (46.0 %); TDP C only 335 (28.0 %); TDP A-C9 only 111 (9.3 %); TDP A and TDP C 113 (9.4 %); TDP A and TDP A-C9 22 (1.8 %); TDP A-C9 and TDP C 53 (4.4 %). Fewer shared genes than in L2–3. The text says TDP A-C9 and TDP C "showed greater overlap" (citing Supp. Fig. 5); by these counts TDP A with TDP C (113) exceeds TDP A-C9 with TDP C (53) | 12 |
| R9 | Pathways in L2–3 excitatory neurons | Translation-related pathways predicted inhibited in all three subtypes: "Response of EIF2AK4 (GCN2) to amino acid deficiency" −log10 P 46.3, z −6.78 (TDP A); 8.63, z −3.61 (TDP A-C9); 31.2, z −6.25 (TDP C); likewise translation elongation, termination, initiation, nonsense-mediated decay, SRP-dependent targeting, selenoamino acid metabolism, rRNA processing. "Signaling by ROBO receptors" positive z in TDP A (0.30) and TDP C (0.24). TDP A-C9 top pathway "Synaptogenesis Signaling Pathway" (13.8, z 0.78) | 14 |
| R10 | Pathways in L3–5 excitatory neurons | TDP A: synaptogenesis (11.7, z 5.11), endocannabinoid neuronal synapse (z 3.58), glutamatergic receptor signalling (z 4.49), neurexins and neuroligins (z 3.61), netrin (z 3.27), neurovascular coupling (z 1.80) predicted activated; GABAergic receptor signalling z −1.15. TDP A-C9: mitochondrial RNA degradation (13.7, z −3.0), rRNA processing, tRNA processing in the mitochondrion, oxidative phosphorylation (z −3.0), respiratory electron transport (z −2.83), mitochondrial protein degradation (z −2.45) predicted inhibited. TDP C: synaptogenesis (21.6, z 4.80), glutamatergic receptor signalling (z 3.53), synaptic long-term potentiation (z 2.5), SNARE signalling (z 3.64), opioid signalling (z 3.77) predicted activated. Two statements in the text differ from Supplementary Table 5: GABAergic receptor signalling is listed among the pathways "upregulated" in TDP A although its z-score is negative (−1.15); and "complex I biogenesis" in TDP A-C9 (−log10 P 3.09, z −2.0) ranks 14th by −log10 P, outside the top 10 shown | 14 |
| R11 | Upstream RNA-binding-protein regulators in excitatory neurons | L2–3: significant only in TDP C (HNRNPU, HNRNPA2B1, FUS, all predicted down); not significant in TDP A or TDP A-C9. L3–5: more regulators significant: TDP A HNRNPA2B1 (down) and HNRNPU (up); TDP A-C9 TARDBP (up) and FUS (down); TDP C HNRNPR, FUS, HNRNPA2B1, HNRNPU (all up) | 15 |
| R12 | TDP-43 targets among significant genes | L2–3: most in TDP C (about 345 down, 250 up), intermediate in TDP A (about 190 down, 125 up), fewest in TDP A-C9 (about 100 down, 80 up) (read from Fig. 4B(ii)). L3–5: greatest in TDP A (about 335 up, 10 down), then TDP C (about 215 up, 30 down), least in TDP A-C9 (about 65 down, 10 up) (read from Fig. 5B(ii)). Named genes: L2–3 MT-ND2 and MT-ND4 up in TDP A, MT-CO2 and PNISR down in TDP C; L3–5 EFNA5 and FRAS1 up in TDP A, MT-CO2 and TARBP1 down in TDP A-C9, CALM1, NRGN and ENC1 up in TDP C | 16 |
| R13 | *TARDBP* expression | Not significant in any cell type in any subtype (absent from all three DEG sheets) | 11, 17 |
| R14 | hnRNP genes significant in TDP A vs control | Mature oligodendrocytes up: HNRNPA2B1, HNRNPA3, HNRNPC, HNRNPH1, HNRNPU, RBMX. Astrocytes up: HNRNPC, HNRNPH1, RBMX; down: HNRNPL (log2FC −0.74). Endothelial cells up: HNRNPA2B1, HNRNPH3, HNRNPU. OPCs up: HNRNPU. L2–3 excitatory neurons down: HNRNPDL (−0.74) | 11, 17 |
| R15 | hnRNP genes significant in TDP A-C9 vs control | Mature oligodendrocytes up: HNRNPA2B1, HNRNPC, HNRNPD, HNRNPH1, HNRNPH3, PCBP1, RBMX; down: HNRNPL (−0.83). Astrocytes down: HNRNPL (−1.32). No neuronal hnRNP gene significant | 11, 17 |
| R16 | hnRNP genes significant in TDP C vs control | Mature oligodendrocytes up: HNRNPA0, HNRNPA1, HNRNPA2B1, HNRNPA3, HNRNPC, HNRNPD, HNRNPDL, HNRNPH1, HNRNPH3, HNRNPK, HNRNPLL, HNRNPM, HNRNPR, HNRNPU, PCBP1, PCBP2, RBMX; down: HNRNPL (−0.69). Astrocytes up: HNRNPA2B1, HNRNPC, HNRNPDL, PCBP2, RBMX. OPCs up: HNRNPA2B1, HNRNPU; down: HNRNPL (−0.91). L2–3 excitatory neurons down: HNRNPL (−0.87), HNRNPDL (−0.66); up: HNRNPLL. PCBP1 up in L3–5 and L6 excitatory neurons | 11, 17 |
| R17 | *HNRNPL* | Lower than controls in at least one cell type in every subtype (astrocytes in TDP A; astrocytes and mature oligodendrocytes in TDP A-C9; L2–3 neurons, mature oligodendrocytes and OPCs in TDP C). The Discussion calls it "the only hnRNP significantly altered across at least one cellular cluster in all subtypes"; by Supplementary Table 4, HNRNPA2B1, HNRNPC, HNRNPH1 and RBMX are also significant (up, in mature oligodendrocytes) in all three subtypes, so HNRNPL is the only one consistently *reduced* | 11, 17 |
| R18 | Jaccard similarity of RBP targets with significant genes | Highest indices in mature oligodendrocytes, strongest in TDP C (visibly for HNRNPD, HNRNPL, HNRNPM, HNRNPU and TDP-43 targets); also raised in astrocytes (most clearly in TDP A-C9), L2–3 and L3–5 excitatory neurons and OPCs; near zero in vascular cells and interneurons. Scale maximum 0.5. The text says overlap was strongest in TDP C, "particularly involving astrocytes and OPCs" | 18 |
| R19 | Pathways in astrocytes | TDP A: RHO GTPase cycle (−log10 P 10.4, z 3.89), netrin signalling, protein kinase A signalling, synaptogenesis (z 4.15), ephrin receptor signalling: synaptic and axon-guidance pathways. TDP A-C9: RHO GTPase cycle (10.2, z −7.25), mitochondrial RNA degradation (z −3.32), processing of capped intron-containing pre-mRNA (z −5.84), generic transcription pathway (z −5.60): mitochondrial and transcriptional processes, predicted inhibited. TDP C: estrogen receptor signalling (15.1), opioid signalling, serotonin receptor signalling: neuromodulatory signalling | 14 |
| R20 | Pathways in mature oligodendrocytes | RHO GTPase cycle is the top pathway in all three (12.9, z 7.09; 14.0, z 6.30; 28.9, z 11.19). TDP A: chromatin organisation (z 5.30), class I MHC antigen processing and presentation (z 6.33). TDP A-C9: mitochondrial RNA degradation (z −3.32), rRNA processing, tRNA processing in the mitochondrion. TDP C: protein ubiquitination pathway (27.0, z 9.44), class I MHC antigen processing and presentation (18.8, z 10.25), clathrin-mediated endocytosis, trans-Golgi network vesicle budding, protein sorting | 14 |
| R21 | Upstream RNA-binding-protein regulators in glia | HNRNPA2B1 significant (predicted up) in astrocytes and in mature oligodendrocytes in all three subtypes. Broadest set in TDP C: astrocytes PTBP1, HNRNPA1, HNRNPK, HNRNPR, HNRNPU, FUS, TARDBP, HNRNPA2B1; mature oligodendrocytes HNRNPR, HNRNPDL, HNRNPH1, TARDBP, HNRNPA2B1 (up) and FUS (down). TDP A mature oligodendrocytes: HNRNPA2B1 only | 15 |
| R22 | Co-expression modules | Eight modules (red, yellow, green, cyan, blue, brown, black, pink) at soft power 6. Cell-type enrichment (Fig. 8A): blue in mature oligodendrocytes; green in astrocytes; brown expressed in astrocytes and mature oligodendrocytes, significant only in astrocytes; red in OPCs; yellow in microglia; cyan and pink in neuronal types. See the discrepancy in step 19 about Supplementary Table 6 | 19, 20 |
| R23 | Module–trait correlations (Pearson r across nuclei, Fig. 8B(i); order red, yellow, green, cyan, blue, brown, black, pink; ns = not significant) | Clinical diagnosis: 0.01 ns, 0.04, 0.03, −0.05, 0.10, 0.12, −0.03, −0.02. TDP pathology score: 0.04, 0.10, 0.05, 0.00 ns, −0.01 ns, 0.07, −0.08 (printed "0.08" on a blue tile), 0.03. hnRNP E1/E2 inclusions: 0.01 ns, 0.02, −0.01 ns, −0.01, 0.05, 0.04, −0.04, −0.02. hnRNP G inclusions: 0.05, 0.03, 0.01 ns, −0.1, 0.03, 0.08, −0.03, −0.06. hnRNP R inclusions: 0.03, −0.05, −0.03, −0.06, 0.04, 0.01 ns, 0.02, −0.05. hnRNP Q inclusions: 0.01 ns, −0.03, 0.05, −0.06, 0.04, 0.01 ns, 0.00 ns, −0.06. All correlations are weak (absolute value at most 0.12). The text singles out green, brown and blue as associated with disease status, brown and green with TDP-43 pathology, brown and blue with hnRNP E1/E2 and G inclusions, blue also with hnRNP R and Q | 22 |
| R24 | Differential module eigengenes vs control (average log2FC read from Fig. 8B(ii)) | Brown up in all three (about +0.8 TDP A, +2.3 TDP A-C9, +2.3 TDP C). Blue down in TDP A (about −1.5), up in TDP A-C9 and TDP C (about +4.8 each). Green slightly down in TDP A (about −0.3) and TDP C (about −1.5), up in TDP A-C9 (about +4.8, but drawn with the non-significant cross). Other modules, not discussed in the text (same reading): yellow up in all three (about +4.8, +3.4, +2.3); red down in TDP A and TDP C (about −2.8, −2.7; the TDP C point is drawn with the non-significant cross) and about 0 in TDP A-C9; cyan about 0, −0.5, −1; black about −0.6 in TDP A, and the most increased module in TDP A-C9 (about +8) and about +4.7 in TDP C | 21 |
| R25 | GO terms of the three modules | Blue: myelination, ensheathment of neurons, axon ensheathment. Brown: RNA splicing, RNA splicing via transesterification, mRNA splicing via spliceosome, positive and negative regulation of transcription, protein–DNA complex organisation, chromatin remodelling and organisation. Green: small-molecule metabolism and catabolism, signalling receptor activity, response to lipids, molecular transducer activity, extracellular matrix terms | 23 |
| R26 | Hub genes | Blue: ST18, CTNNA3, RNF220, PIP4K2A, SLC44A1 (kME 0.80 to 0.73); QKI in the top 10 % (kME 0.58). Brown: CDH20, ZBTB20, FBXL7, NPAS3, DOCK1, KANK1, MEGF10, SLC39A11, ZSWIM6 (kME 0.55 to 0.43); RNA-related genes in the top 10 %: NEAT1, ZCCHC24, DDX17, MSI2, CSRP1. Green: GABRB1, NTM, ITPKB (kME 0.40 to 0.36) | 24 |
| R27 | External *C9orf72* datasets (branch) | In Gittings et al. and Li et al., oligodendrocytes show widespread up-regulation of HNRNP genes, except HNRNPL and HNRNPDL, which are down across astrocytes, OPCs, SST interneurons and excitatory neurons (L2–3, L3–5, L6) | 25 |
| C1 | The largest transcriptomic changes in FTLD-TDP frontal cortex are in oligodendrocytes and astrocytes, and they involve multiple hnRNP genes in every subtype | R5, R6, R14–R16 | 11, 17 |
| C2 | The three pathological subtypes have distinct transcriptomic profiles: in L2–3 neurons TDP A and TDP A-C9 are more alike and TDP C has the most unique genes; in L3–5 neurons TDP A is the distinct one | R7, R8 | 12, 13 |
| C3 | *TARDBP* transcript levels are unchanged in every cell type despite TDP-43 protein pathology, and *HNRNPL* is reduced without any abnormal hnRNP L localisation on immunohistochemistry: transcript changes do not mirror protein changes. (The protein side rests on the study's immunohistochemistry, which found hnRNP G accumulating in astrocytes in all subtypes and hnRNP Q in astrocytes and, in TDP C, microglia.) | R13, R17 | 11, 17 |
| C4 | L2–3 excitatory neurons show reduced translation and stress-response (EIF2AK4/GCN2) pathway activity in all subtypes, most strongly in sporadic TDP A and TDP C; L3–5 neurons show more variable, subtype-specific changes (synaptic signalling up in TDP A and TDP C, mitochondrial pathways down in TDP A-C9) | R9, R10 | 14 |
| C5 | Dysregulation of TDP-43 and hnRNP RNA targets is widespread; predicted RNA-binding-protein regulator involvement is broadest in TDP C, and HNRNPA2B1 is a predicted regulator in astrocytes and oligodendrocytes in all subtypes | R11, R12, R18, R21 | 15, 16, 18 |
| C6 | Glial co-expression modules (oligodendrocyte blue; astrocyte brown and green) are associated with diagnosis and pathology burden; the astrocyte brown module carries RNA-splicing functions and the oligodendrocyte blue module links the RNA-binding protein QKI to myelination | R22–R26 | 19–24 |
| C7 | The glial hnRNP changes in *C9orf72* cases, in particular reduced *HNRNPL*, recur in two independent published datasets (branch) | R27 | 25 |

Detail for R3: nuclei per cell type per group (Supplementary Table 4).

| Cell type | CTRL | TDP A | TDP A-C9 | TDP C |
|---|---|---|---|---|
| Astrocytes | 1955 | 2648 | 2554 | 5529 |
| Endothelial_cells | 964 | 808 | 761 | 745 |
| Fibroblasts | 119 | 155 | 157 | 186 |
| L2_3_intra_neurons | 2361 | 806 | 1358 | 3659 |
| L3_5_intra_neurons | 809 | 879 | 1095 | 1987 |
| L5_6_near_projecting_neurons | 2 | 727 | 0 | 4 |
| L6_intra_neurons | 931 | 1025 | 403 | 2860 |
| L6_L6B_neurons | 169 | 423 | 236 | 765 |
| LAMP5_Interneurons | 347 | 452 | 360 | 1020 |
| Mature_Ols | 3599 | 3250 | 5651 | 12411 |
| Microglia | 1270 | 1922 | 1614 | 3996 |
| OPCs | 1038 | 1857 | 768 | 2367 |
| Pericytes | 242 | 252 | 244 | 361 |
| PVALB_Interneurons | 584 | 405 | 489 | 1667 |
| RELN_Interneurons | 1181 | 99 | 207 | 61 |
| Smooth_muscles | 410 | 223 | 303 | 491 |
| SST_Interneurons | 305 | 291 | 355 | 875 |
| Vascular_cells | 389 | 420 | 497 | 784 |
| VIP_Interneurons | 783 | 595 | 556 | 1762 |
| Total | 17458 | 17237 | 17608 | 41530 |

Detail for R4 to R6: significant genes per cell type (down / up), from Supplementary Table 4.

| Cell type | TDP A vs CTRL | TDP A-C9 vs CTRL | TDP C vs CTRL |
|---|---|---|---|
| Astrocytes | 194 / 518 | 1791 / 129 | 268 / 622 |
| Endothelial_cells | 16 / 299 | 24 / 76 | 5 / 43 |
| Fibroblasts | 0 / 2 | 0 / 2 | 0 / 1 |
| L2_3_intra_neurons | 411 / 356 | 276 / 201 | 903 / 460 |
| L3_5_intra_neurons | 19 / 679 | 179 / 19 | 96 / 417 |
| L6_intra_neurons | 180 / 93 | 79 / 16 | 236 / 236 |
| L6_L6B_neurons | 7 / 9 | 15 / 7 | 54 / 24 |
| LAMP5_Interneurons | 7 / 9 | 12 / 23 | 29 / 52 |
| Mature_Ols | 50 / 1218 | 193 / 772 | 148 / 2977 |
| Microglia | 50 / 303 | 54 / 90 | 121 / 197 |
| OPCs | 36 / 501 | 158 / 21 | 72 / 604 |
| Pericytes | 2 / 9 | 2 / 2 | 3 / 9 |
| PVALB_Interneurons | 24 / 28 | 15 / 16 | 65 / 118 |
| RELN_Interneurons | 6 / 33 | 9 / 32 | 8 / 50 |
| Smooth_muscles | 52 / 22 | 46 / 48 | 56 / 161 |
| SST_Interneurons | 5 / 4 | 5 / 1 | 16 / 48 |
| Vascular_cells | 4 / 2 | 36 / 38 | 11 / 68 |
| VIP_Interneurons | 7 / 88 | 8 / 49 | 38 / 178 |
| Total | 5243 | 4444 | 8394 |

## D. Provenance

- PDF pages for methods: `fcag197.pdf` pp. 3–5 (Materials and methods: "Single-nucleus RNA-seq data and analysis", "IPA pathway analysis", "hnRNP target Jaccard similarity analysis", "hdWGCNA analysis"); p. 6 (Results, snRNA-seq overview); figure legends on pp. 9–17 (Figs 3 to 8); Data availability p. 18. Supplementary legends from `Supplementary_table_and_figure_legends.docx`.
- Traceability: the paper has no "(Methods)" pointers and no Supplementary Note; all computational methods are in the main Methods, and every trunk panel's parameters were taken from the Methods subsection or the panel's own legend. One parameter was kept off the trunk:

  | Step | Parameter | Value | Source | Belongs to | Reason |
  |---|---|---|---|---|---|
  | 11 | multiple-testing correction of the Wilcoxon test | Bonferroni across all tested genes | legends of Supp. Fig. 5 and Supp. Fig. 6 only | branch steps 13 and 25 | Neither a trunk panel's legend nor the Methods points at this statement; Methods and the Fig. 3D and 6A legends say FDR / Benjamini–Hochberg. Trunk value recorded as "adjusted P < 0.05, stated as FDR/BH", with the Bonferroni statement cross-referenced as a discrepancy because Supp. Fig. 5 plots the same step-11 comparisons. |

- Least certain trunk parameters: (1) the multiple-testing correction behind "adjusted P < 0.05" in step 11 (Benjamini–Hochberg by Methods and main legends; Bonferroni by two supplementary legends and by the shape of the values in Supplementary Table 4); (2) the co-expression module set in step 19 (eight modules in Fig. 8A/B; five in Supplementary Table 6) together with which nuclei and genes entered the network; (3) what was clustered in step 8 (uncorrected principal components or the Harmony embedding) and at what resolution; (4) the Harmony batch variable in step 7.
- Supplementary files read: `Supplementary_table_and_figure_legends.docx` (via `supplement.md`); `Supplementary_Tables_1-3.pdf` (via `supplement.md`, Supplementary Table 1 checked against a rendering of the PDF page); `Supplementary_Figures_1-6.pdf` (legends via `supplement.md`; figure content not legible as text); `Supplementary_Table_4.xlsx` (all four sheets; nuclei counts, DEG counts, overlaps and hnRNP rows computed with pandas); `Supplementary_Table_5.xls` (all 12 sheets; top 10 pathways per sheet); `Supplementary_Table_6.xlsx` (module sizes and kME ranks).
- Figures read from rendered PDF pages: Fig. 3 (p. 9), Fig. 4 (p. 10), Fig. 5 (p. 12), Fig. 6 (p. 14), Fig. 7 (p. 15), Fig. 8 (p. 16). Values marked "about" or "read from" in section C were read off these renderings and are approximate.
- Review check (2026-11-11): recomputed from the supplementary files with pandas and found to match: nuclei per group and per cell type (Supp. Table 4), DEG rows per sheet and down/up counts for five cell types, all 14 Venn-region counts of R7 and R8, hnRNP-gene rows of R13 to R17, module sizes and kME ranks (Supp. Table 6), and the top pathways of eight Supp. Table 5 sheets. Fig. 5B and Fig. 8A/B were re-read from rendered pages and agree with R11, R12, R23 and R24. The snRNA-seq case list in step 4 was added from Supplementary Table 1.
- Final check (2026-11-11): each of the reviewer's additions was re-checked against its source (Supplementary Table 1 in `supplement.md`; Supplementary Tables 4 and 5 recomputed with pandas; Fig. 5B and Fig. 8B(ii) re-read from rendered pages 12 and 16; Fig. 4B and 5B legends and Results text in `paper.md`). All stood. One detail was added to R24: the red-module point for TDP C carries the non-significant cross.
- Code files read: none; the paper links no code (see `code/SOURCES.md`).
- Could not open or resolve:
  - The GEO deposit itself was not inspected here. `data_readme.md` records it only as an "annotated Seurat" object in a double-gzipped `.rds.gz`; the per-dataset note it links to (`data/GSE288106/background.md`) was not available. Dimensions, layers, metadata columns and the number of libraries in the object are therefore unverified.
  - The cluster-number to cell-type mapping that the Fig. 3C legend places in Supplementary Table 4 is not in the supplied file.
  - Per-case nuclei counts (the Supplementary Table 4 legend says "across each case") are not in the supplied file; only per-group counts are.
  - Per-case hnRNP inclusion scores used in step 22 are not in any supplied supplement (Supplementary Table 3 gives group medians and ranges).
  - Sequencing-batch membership of the libraries is not given anywhere.
  - Individual Jaccard indices (Fig. 6B) are not tabulated; only the heatmap is available.
