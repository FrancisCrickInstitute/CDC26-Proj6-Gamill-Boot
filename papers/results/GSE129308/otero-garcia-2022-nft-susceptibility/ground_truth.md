# Ground truth: Molecular signatures underlying neurofibrillary tangle susceptibility in Alzheimer's disease

Source: Otero-Garcia M. et al. (2022), Neuron 110, 2929-2948, DOI 10.1016/j.neuron.2022.06.021. Code: none. The paper states "This paper does not report original code" and links no repository (see `code/SOURCES.md`). Everything below comes from the paper text (`paper.md`), the supplementary PDF (`supplement.md`) and Supplementary Tables S2 to S7 (xlsx). No parameter was filled from a tool default.

Naming used below. The paper's final subtype names (Figures 2 and 7, Table S2 "Gene Markers" sheet, Table S6) are: Ex1 CUX2/LAMP5 (L2-3); Ex2 CUX2/COL5A2 (L2-4); Ex3 RORB/MME, also written RORB/PLCH1/MME/GAL (L4-5); Ex4/5 RORB/GABRG1 (L4-5; splits into Ex4 RORB/GABRG1 and Ex5 RORB/ADGRL4 in the three-group dataset); Ex6 RORB/PCP4/RPRM (L5); Ex7 RORB/PCP4 (L5); Ex8 FEZF2/PCP4/ROBO3 (L5b); Ex9 FEZF2/"ADAR1A" as printed in Table S6 (probably ADRA1A), putative L5b subcortical projection neurons (three-group dataset only); Ex10 NFIA/THEMIS (L5-6); Ex11 THEMIS/NR4A2/NTNG2 (L6); Ex12 FEZF2/SYT6 (L6); Ex13 FEZF2/SEMA3D/CTGF (L6b); In1 LHX6/PVALB; In2 LHX6/PVALB chandelier (SCUBE3, high GAD1, low GAD2); In3 LHX6/SST (In3/4 in the AD-only dataset); In4 LHX6/SST/NPY (three-group dataset only); In5 LHX6/ADARB2 (LAMP5/KIT, CXCL14-negative in the Table S2 count sheet); In6 ADARB2/LAMP5 (CXCL14-positive); In7 ADARB2/CALB2 (VIP/CALB2). The "Cell Counts" sheet of Table S2 uses an older numbering: its columns Ex1 to Ex11 are the paper's Ex1, Ex2, Ex3, Ex4/5, Ex6, Ex7, Ex10, Ex8, Ex11, Ex12 and Ex13, and its columns In1 to In6 are the paper's In1, In2, In3/4, In5, In6 and In7 (matched by the marker names in the sheet's second row and by the totals in the "SUMMARY" sheet). Datasets: "AT8-" = MAP2+/AT8- somas of AD donors; "AT8+" = AT8+ somas of AD donors; "non-AD" = MAP2+ somas of control donors.

## A. Workflow (decision level)

0. Input — per-library digital expression matrices produced by the 10x pipeline and loaded into Seurat; the GEO deposit GSE129308 holds 27 such matrices (10x HDF5, 140,085 barcodes x 33,694 genes in total) — state: aligned, UMI-counted and cell-called; not quality-filtered, not doublet-filtered, not ambient-corrected, no labels; produced by the authors {trunk}
1. Read alignment, cell calling and UMI counting against an exonic reference — Cell Ranger 3.1 `count`, prebuilt GRCh38 — default parameters; these exon-aligned counts are the ones used for all differential expression `[upstream]` {trunk}
2. Second quantification against a custom pre-mRNA reference (introns plus exons) — Cell Ranger, GRCh38 modified by the authors — these counts are used for clustering of the three-group dataset and for the robustness re-analysis `[upstream]` {trunk}
3. AT8- dataset (8 AD libraries): cell and gene filtering — Seurat v2 — remove cells with < 250 genes or > 12,000 UMIs; remove mitochondrial, ribosomal and RP-clone genes from the matrix {trunk}
4. AT8- dataset: merge, normalise, regress, select variable genes — Seurat v2 — log-normalisation (scale factor 10,000); UMI count and sample of origin regressed out; about 4,200 variable genes by mean and dispersion cut-offs {trunk}
5. AT8- dataset: PCA, graph-based clustering, t-SNE — Seurat v2 `FindClusters` — 22 PCs, resolution 1.0, k = 30 {trunk}
6. Cluster marker detection (same criteria for every dataset) — Seurat, Wilcoxon rank-sum and MAST — each cluster against all other cells; detected in >= 25% of cells, log fold change > 0.25, adjusted p < 0.05 {trunk}
7. AT8- dataset: annotation and removal of mixed clusters — manual, against Hodge et al. 2019 and Mathys et al. 2019 — 17 neuronal subtypes (11 excitatory, 6 inhibitory) plus glia; mixed-identity clusters (1.57% of cells) discarded {trunk}
8. AT8+ dataset on its own: same PCA pipeline, then multiCCA — Seurat v2 — PCA clusters followed samples and technical covariates, so multiCCA was used; 8 excitatory and 2 inhibitory clusters {branch: Fig. 2C}
9. Combined AT8-/AT8+ dataset (16 libraries, 8 donors): filtering, variable genes and integration — Seurat v2.4 multiCCA with subspace alignment — top 4,200 variable genes present in at least two datasets; first 26 canonical correlation vectors aligned with sample as the grouping variable; mitochondrial genes kept and regressed rather than removed {trunk}
10. Combined dataset: clustering, t-SNE, markers, annotation — Seurat v2.4 — aligned CCs, resolution 1; the same 17 neuronal subtypes as in the AT8- dataset {trunk}
11. Census of tangle-bearing somas — counts per cluster, donor and sorted fraction — proportions normalised to sample size and then scaled by the histological tangle density (6.3% of neurons) to predict the percentage of tangle-bearing neurons per subtype in tissue {trunk}
12. Robustness of the combined clustering — (a) multiCCA repeated with 15, 26 and 30 CCs; (b) pre-mRNA counts, Seurat v3.1, SCTransform, UMAP, two-level clustering starting from 6 PCs — same subtypes and tangle frequencies under both workflows {branch: Fig. S3}
13. Differential expression, tangle-bearing against tangle-free, within each subtype of the combined dataset — MAST through Seurat `FindMarkers` — cells as units; covariates UMI count, age, sex, RIN; Bonferroni-adjusted p < 0.05, absolute log fold change > 0.1, detected in >= 20% of cells in one group {trunk}
14. Shared against subtype-specific changes — hierarchical clustering of DE genes across the five subtypes with the most cells and the highest tangle proportions (Ex1, Ex2, Ex3, Ex7, Ex10), `heatmap.2`, Ward's method — "shared" means DE in the same direction in all five {trunk}
15. Robustness of the DE signatures to donor subsampling — MAST re-run after leaving out two of eight donors; rank-rank hypergeometric overlap (RRHO 1.22.0) against the full-data lists {branch: Fig. S4}
16. Transcription-factor binding-site enrichment in promoters of DE genes — pipeline of Parikshak et al. 2016 (TRANSFAC motifs, Clover, MEME background), ROSMAP co-expression to pick the top 200 connected genes {branch: Fig. 4E, Fig. S5}
17. Transcription-factor regulatory networks — ENCODE ChIP-seq targets intersected with the enriched factors, AMP-AD consensus co-expression modules, DE genes; MDS layout {branch: Fig. 4E, Fig. S5}
18. GO enrichment per subtype — g:Profiler web server (Ensembl 97) — DE genes of the subtype against a custom background of genes detected in >= 10% of that subtype's cells; g:SCS correction; GO terms of 50 to 500 genes {trunk}
19. Enrichment map across the five subtypes — Cytoscape 3.8.2 with EnrichmentMap 3.2, AutoAnnotate, WordCloud — nodes p < 0.02 and q < 0.1, edge overlap coefficient 0.7; one colour per subtype to show shared and subtype-specific gene sets {trunk}
20. Synaptic annotation — SynGO enrichment tool — 510 genes from the synaptic constellations of the enrichment map against 6,843 expressed genes; high-stringency evidence filter; 1% FDR {trunk}
21. Three-group dataset (non-AD, AT8-, AT8+; 16 donors): assembly — Seurat v3/v4 — exon-aligned and pre-mRNA-aligned matrices of every sample placed in one object; pre-mRNA counts drive clustering, exon counts drive differential expression {trunk}
22. Three-group dataset: integration — SCTransform-based multi-dataset integration (Seurat v3/v4) — object split by sort (AT8+ or AT8-) x chemistry (v2 or v3); top 3,000 genes; total UMIs and percentage of mitochondrial genes regressed {trunk}
23. Three-group dataset: two-level clustering and annotation — UMAP, `FindNeighbors`, `FindClusters` — first pass with 10 PCs to split excitatory from inhibitory neurons; each class re-clustered separately at higher resolution, inspected with clustree 0.4.4 over resolutions 0.1 to 1.0; 13 excitatory and 7 inhibitory subtypes {trunk}
24. Susceptibility to tangles in the three-group dataset — per-donor relative abundance of each subtype, AT8+ against AT8- — beta mixed model with donor as random effect (glmmTMB, `beta_family`), Holm correction {trunk}
25. Susceptibility to death — per-donor relative abundance, AD against non-AD — beta regression with bias-corrected estimator (betareg 3.1-4, `type="BC"`), Holm correction; done relative to all neurons and within excitatory and inhibitory neurons separately {trunk}
26. Ratio view of the same comparisons — ratios AT8+ : AT8- and non-AD : AD per subtype, relative to all neuronal somas — Mann-Whitney U test {branch: Fig. S7}
27. Soma against nucleus comparison and construction of the control reference — MAP2+ somas, NeuN+ nuclei and unsorted nuclei from BA9 of 4 healthy donors (74,283 cells; 64,792 neurons after QC) — 13 excitatory and 6 inhibitory clusters; composition compared by beta regression {branch: Fig. S1}
28. Reference mapping and composition by Braak stage in three query datasets — Seurat v4 `FindTransferAnchors` and `MapQuery` with the step-27 reference; queries: the three-group dataset, Mathys et al. 2019, Leng et al. 2021 — beta regression with Holm correction across Braak groups {branch: Fig. S8}
29. Three-way differential expression within each subtype of the three-group dataset — MAST through `FindMarkers` (Seurat v4) on exon-aligned counts — AT8- vs non-AD ("A-beta-associated"), AT8+ vs non-AD ("AD-associated"), AT8+ vs AT8- ("NFT-associated"); Bonferroni-adjusted p < 0.05, absolute log2 fold change > 0.2, detected in >= 20% of cells; covariates UMI count, age, sex, RIN {trunk}
30. Overlap classification of the three DE lists — Venn counts per subtype (Ex1, Ex2, Ex3, Ex7, Ex10) — "NFT-specific" = DE only in AT8+ vs AT8-; "NFT-independent" = DE only in AT8- vs non-AD; "overlap" = DE in at least two comparisons; direction and size of fold change compared for genes DE against non-AD in both AD fractions {trunk}
31. Three-way functional enrichment maps, one per subtype — g:Profiler then Cytoscape EnrichmentMap with the three comparisons as datasets — nodes p < 0.05, overlap coefficient 0.5 (Table S7 legend); heatmaps of DE genes in RNA splicing, death and autophagy gene sets {trunk}
32. Per-library sequencing-depth comparison between sorted fractions (numbered last so that existing step numbers do not change; it uses the step 3 and step 9 filtered cells) — median genes and median UMIs per soma in each library, AT8+ against AT8- — paired t test across the 8 AD donors {trunk}

Tags: `[upstream]` for a step done before the code's input existed, by whoever produced that input; `[code-only]` for a step in the code but not the paper; `[paper-only]` for the reverse; `[supplement-only]` for a step described only in the supplement; `[branch-only]` for a branch split out from a trunk step because its parameters differ. Every line ends with `{trunk}` or `{branch: <terminal figure>}`. Because there is no code, every step here is in effect paper-only; the `[paper-only]` tag is therefore not repeated on each line.

Wet-lab work is not given steps: FACS antibody comparison (Fig. S2), histological quantification of tangle density (Fig. 2A; its 6.3% figure is an input to step 11), RNAscope and immunostaining validation of subtype susceptibility (Fig. 3), RNAscope quantification of synaptic markers (Fig. 6D-F) and of ATF4 (Fig. S9A-C), and the p62 western blot (Fig. S9D). Their outcomes are noted in section C where a conclusion also rests on them.

## B. Full parameter record

### Step 0: Input
- Loaded by: UNSPECIFIED (no code). Paper, STAR Methods, "Single-soma RNA-sequencing": "The resulting digital expression matrices were analyzed using the R-based Seurat package, versions v2, v3, or v4."
- Object: one 10x digital expression matrix per library. Deposit GSE129308 (per `data_readme.md`, from inspection of the downloaded files): 27 x 10x HDF5 matrices, 140,085 barcodes x 33,694 genes in total, raw integer counts, no per-cell metadata, no cell-type labels; sample-level metadata on GEO are age, sex, PMI, RIN, Braak stage and ABC score.
- Already done to it: read alignment, barcode and UMI counting, and cell calling ("filtering, barcode counting, and UMI counting"), by the authors with Cell Ranger (paper, STAR Methods, "Single-soma RNA-sequencing").
- Not yet done to it: quality filtering of cells, gene filtering, doublet handling (the paper describes none beyond discarding mixed-identity clusters), ambient-RNA handling (none described), normalisation, integration, clustering, annotation.
- Evidence: paper data-availability statement ("raw single-cell RNA sequencing data ..., associated metadata, and processed digital expression matrices have been deposited" under GSE129308); `data_readme.md` row for GSE129308 ("140,085 x 33,694 (pre-QC)", "27 x 10x h5", raw counts yes, cell metadata no). That the matrices are cell-called is inferred from the barcode total (about 5,200 per library, far below an unfiltered droplet matrix) and from the readme's contrast with series it marks as unfiltered. Not established: (a) which 27 libraries these are, since the design accounts for 24 (8 AT8+, 8 AT8-, 8 non-AD); (b) whether the deposited matrices are the exon-aligned or the pre-mRNA-aligned counts; (c) the chemistry of each library. The gene count of 33,694 equals that of 10x's older prebuilt GRCh38 reference (release 1.2.0) rather than the release 3.0.0 reference (33,538 genes) that shipped with Cell Ranger 3.1; this is an observation about the deposit, not something the paper states.
- Accession: GSE129308 for the AT8+, AT8- and non-AD libraries. The soma/nucleus pilot (step 27) is not known to be in GSE129308. Mathys et al. 2019 is Synapse syn18485175; Leng et al. 2021 is a CELLxGENE collection (GEO GSE147528).

### Step 1: Alignment and UMI counting, exonic reference `[upstream]`
- Tool: Cell Ranger 3.1 (version source: paper, STAR Methods, "Single-soma RNA-sequencing")
- Figure: none (feeds steps 3, 8, 9, 13, 21, 29)
- Path: trunk
- Input: paired-end reads, 10x Chromium Single Cell 3' v2 or v3 libraries, NovaSeq 6000, about 72,000 reads per cell (GSE129308 / SRA; reads are not part of the files handed to the agent)
- Output: per-library digital expression matrices (exonic counts)
- Parameters:
  - pipeline = `cellranger count` with default parameters (paper §Methods "Single-soma RNA-sequencing")
  - expected cells / force-cells = UNSPECIFIED
  - chemistry per library (v2 or v3) = UNSPECIFIED
- Model / reference: prebuilt GRCh38 from 10x (paper §Methods "Single-soma RNA-sequencing"); release of the prebuilt reference = UNSPECIFIED (see step 0 for the gene-count observation)
- Seed: not applicable
- Discrepancy: the paper names Cell Ranger 3.1 for all data, yet the earliest analyses were run in Seurat v2.4 and the deposited matrices carry 33,694 genes; the Cell Ranger version behind the deposited matrices is therefore uncertain.

### Step 2: Custom pre-mRNA reference and second quantification `[upstream]`
- Tool: Cell Ranger (version 3.1 stated for the three-group analysis; paper, STAR Methods, "Analysis of the non-AD, AD-AT8- and AD-AT8+ datasets")
- Figure: none (feeds steps 12b, 21-23)
- Path: trunk (for the three-group clustering); the same reference also serves branch step 12b
- Input: the same reads as step 1
- Output: per-library matrices counting intronic plus exonic reads
- Parameters:
  - reference = prebuilt GRCh38 "modified ... to include both intronic and exonic reads" (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets", robustness paragraph; restated in paper §Methods "Analysis of the non-AD, AD-AT8- and AD-AT8+ datasets")
  - how the annotation was modified = UNSPECIFIED
  - other `count` parameters = UNSPECIFIED
- Model / reference: custom pre-mRNA GRCh38 (authors); rationale cited: Bakken et al. 2018
- Seed: not applicable

### Step 3: AT8- dataset, cell and gene filtering
- Tool: Seurat v2 (paper says "versions v2, v3, or v4"; v2.4 is named for the multiCCA workflow in the Fig. S3 legend and in the key resources table; exact version for this step = UNSPECIFIED)
- Figure: none (feeds steps 4-7; Fig. 2B)
- Path: trunk
- Input: exon-aligned matrices of the 8 MAP2+/AT8- libraries of AD donors (GSE129308)
- Output: filtered matrices
- Parameters:
  - remove cells with < 250 genes (paper, STAR Methods, "Analysis of the AT8-, AT8+, and combined ... datasets")
  - remove cells with > 12,000 UMIs (same)
  - remove mitochondrial DNA-encoded genes, ribosomal genes, and uncharacterised RP11-, RP13-, RP1-, RP3-, RP4-, RP5- and RP6- genes from the matrix (same)
  - pattern used to define "ribosomal genes" = UNSPECIFIED
  - minimum cells per gene = UNSPECIFIED
  - mitochondrial-fraction cell filter = none stated
  - doublet detection = none described
  - ambient-RNA correction = none described
- Seed: not applicable

### Step 4: AT8- dataset, merge, normalisation, regression, variable genes
- Tool: Seurat v2 (exact version UNSPECIFIED)
- Figure: none (feeds step 5)
- Path: trunk
- Input: step 3
- Output: normalised, scaled matrix restricted to variable genes
- Parameters:
  - all datasets combined into one object (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets")
  - normalisation = `LogNormalize`, scale factor 10,000 (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets")
  - regressed out = number of UMIs and sample of origin (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets")
  - variable genes = average expression between 0.0075 and 3, dispersion > 0.3, giving about 4,200 genes (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets")
  - function and binning options for variable-gene selection = UNSPECIFIED
  - regression model = UNSPECIFIED
- Seed: not applicable

### Step 5: AT8- dataset, PCA, clustering, t-SNE
- Tool: Seurat v2 (exact version UNSPECIFIED)
- Figure: Fig. 2B (t-SNE and per-sample UMI violins)
- Path: trunk
- Input: step 4
- Output: clusters; t-SNE coordinates
- Parameters:
  - dimensionality reduction = PCA; first 22 "statistically significant" PCs (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets")
  - method used to judge PC significance = UNSPECIFIED
  - `FindClusters`: dims 1:22; resolution 1.0; 100 random starts; 10 iterations per start; k = 30 for the nearest-neighbour graph (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets")
  - modularity algorithm = UNSPECIFIED ("graph-based clustering approach")
  - t-SNE on the same PCs (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets"); perplexity = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 6: Cluster marker detection
- Tool: Seurat (version as for the dataset concerned); tests: Wilcoxon rank-sum and MAST (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets")
- Figure: Fig. 2F, Fig. 3B, Fig. 7B (dot and feature plots of markers); Table S2 "Gene Markers" sheet
- Path: trunk
- Input: clustered object (steps 5, 10, 23; also branches 8, 12, 27)
- Output: marker gene list per cluster
- Parameters:
  - comparison = each cluster against all other cells (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets")
  - genes detected in >= 25% of cells in either group (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets"; Table S2 legend)
  - positive log fold change > 0.25 (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets"; Table S2 legend)
  - adjusted p < 0.05 (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets"; Table S2 legend)
  - how the Wilcoxon and MAST results were combined = UNSPECIFIED
  - p-value adjustment method = UNSPECIFIED for this step
- Seed: not applicable

### Step 7: AT8- dataset, annotation and removal of mixed clusters
- Tool: manual annotation (no software named; paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets")
- Figure: Fig. 2B
- Path: trunk
- Input: steps 5 and 6
- Output: annotated AT8- dataset
- Parameters:
  - robustness check = cluster stability after subsetting and re-running clustering (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets")
  - external comparison = human brain single-nucleus data of Hodge et al. 2019 and Mathys et al. 2019, and gene-expression data (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets")
  - clusters "containing cells with mixed identities and/or cell states (1.57%; gray colored) were removed from further analysis" (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets")
  - criteria for calling a cluster "mixed" = UNSPECIFIED
  - which clusters were merged to reach the annotated set ("using conservative parameters") = UNSPECIFIED
- Model / reference: Hodge et al. 2019 (middle temporal gyrus taxonomy); Mathys et al. 2019 (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets"; paper §Results "Census of neuronal subtypes exhibiting NFTs in the prefrontal cortex of human AD brain")
- Seed: not applicable (the subset-and-recluster stability check has no stated seed: UNSPECIFIED)
- Discrepancy: the Methods say "We annotated 23 clusters corresponding to 13 excitatory neuron subtypes, 7 inhibitory neuron subtypes, and 3 glial cell types"; the Results and Fig. 2B say 17 neuronal clusters (11 excitatory, 6 inhibitory) for the AT8- dataset, and Table S2 lists 17 neuronal groups plus astrocytes, oligodendrocytes, OPCs and two mixed groups. 13 + 7 is the count reached in the three-group dataset (step 23). The figures follow 11 + 6 for this step.

### Step 8: AT8+ dataset on its own
- Tool: Seurat v2 (exact version UNSPECIFIED); multiCCA (Butler et al. 2018)
- Figure: Fig. 2C
- Path: branch(Fig. 2C)
- Input: exon-aligned matrices of the 8 AT8+ libraries (GSE129308)
- Output: clusters of AT8+ somas
- Parameters:
  - first attempt = "the same pipeline" as steps 3-5 (paper §Results "Census of neuronal subtypes exhibiting NFTs in the prefrontal cortex of human AD brain"); outcome: clusters corresponding to cell types and technical covariates
  - then multiCCA with the parameters of step 9 (paper, Methods: "To analyze the AT8+ datasets and the combined ... datasets, we used multiCCA"); number of CCs for the AT8+-only run = UNSPECIFIED (26 is stated with reference to Fig. S3G-J, which is the combined dataset)
  - resolution = 1 (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets")
- Seed: UNSPECIFIED

### Step 9: Combined AT8-/AT8+ dataset, filtering, variable genes, multiCCA
- Tool: Seurat v2.4 (Fig. S3 legend: "exonic sequences for alignment and multiCCA for data integration and clustering ... Seurat v2.4 package")
- Figure: Fig. 2D (t-SNE by sample), Fig. S3G-J (choice of CC number)
- Path: trunk
- Input: exon-aligned matrices of the 16 AD libraries (8 AT8-, 8 AT8+; GSE129308)
- Output: aligned canonical-correlation subspace
- Parameters:
  - cell filters as in step 3: < 250 genes or > 12,000 UMIs removed (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets": "the same parameters as described above to filter low-quality cells")
  - mitochondrial genes kept in the matrix and "regressed out" rather than removed (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets"); whether this means the per-cell mitochondrial fraction was a regression covariate = UNSPECIFIED
  - ribosomal and RP-clone gene removal = UNSPECIFIED for this dataset (step 3 removes them; the exception stated covers mitochondrial genes only)
  - normalisation, and regression of UMI count and sample = UNSPECIFIED for this dataset (step 4 uses LogNormalize 10,000 with UMI and sample regressed; not restated here)
  - variable genes = top 4,200 highly variable genes present in at least two datasets (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets")
  - integration = multiCCA; first 26 canonical correlation vectors aligned, with datasets/samples as the grouping variable (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets"; Fig. S3G-J)
  - number of CCs computed = UNSPECIFIED
  - choice of 26 = from the plot of correlation strength against number of CCs (Fig. S3G legend: "MultiCCA analysis with 26 CCs was chosen for downstream analysis")
  - pointer: the Methods sentence giving 26 CCs cites "Figures S4G-S4J"; Fig. S4 is the RRHO figure and has no panels G-J, and the CC-selection panels are Fig. S3G-J. Read as a misprint for Fig. S3G-J.
- Seed: UNSPECIFIED

### Step 10: Combined dataset, clustering, t-SNE, markers, annotation
- Tool: Seurat v2.4 (version source: Fig. S3 legend and key resources table, as step 9)
- Figure: Fig. 2D-F, Fig. 2H, Fig. 3B; Table S2 ("Gene Markers", "Cell Counts")
- Path: trunk
- Input: step 9
- Output: annotated combined dataset, 63,110 somas after QC
- Parameters:
  - clustering and t-SNE on "the same canonical correlation" (aligned CCs 1-26) (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets")
  - resolution = 1 (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets")
  - k, number of random starts and iterations = UNSPECIFIED (step 5 uses k = 30, 100 starts, 10 iterations; not shown to apply here)
  - markers and robustness assessment as in steps 6 and 7 (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets")
  - annotation = the same 17 neuronal subtypes as the AT8- dataset; astrocytes, oligodendrocytes, OPCs; two mixed groups (Table S2)
- Seed: UNSPECIFIED

### Step 11: Census of tangle-bearing somas and prediction of tissue percentages
- Tool: UNSPECIFIED (counting and arithmetic)
- Figure: Fig. 2G, Fig. 2I; Table S2 "Cell Counts"
- Path: trunk
- Input: step 10 cluster assignments; histological tangle density of the same donors (Fig. 2A; wet-lab, not in GSE129308)
- Output: per-subtype percentage of AT8+ somas (mean +/- SEM over 8 donors) and predicted percentage of tangle-bearing neurons in tissue
- Parameters:
  - Fig. 2G: fraction of somas from each donor per cluster, "normalized to sample size" (paper, legend of the panel named on this line)
  - Fig. 2I bars: percentages of AT8- and AT8+ somas per cluster, mean +/- SEM (paper, legend of the panel named on this line)
  - Fig. 2I column: "percentage of AT8+ somas per cluster normalized to total somas obtained in clustering analysis divided by percentage of NFT-bearing neurons obtained in histological sections from the same donor" (paper, legend of the panel named on this line); Results: "normalized the cell counts to NFT density by tissue section"
  - histological density used = 6.3% +/- 1.15% of all neurons (paper §Results "Census of neuronal subtypes exhibiting NFTs in the prefrontal cortex of human AD brain"; Fig. 2A)
  - exact arithmetic = UNSPECIFIED. Reconstruction made for this file from the Table S2 "Cell Counts" totals, offered to the marker as a check and not as the authors' stated formula: let a = (AT8+ somas in the cluster) / (all AT8+ somas) and m = (AT8- somas in the cluster) / (all AT8- somas); the size-normalised AT8+ share is a / (a + m); multiplying that share by about 0.163 reproduces every value in Fig. 2I to within 0.2 percentage points (0.163 is close to 6.3 divided by the abundance-weighted mean of the shares over neuronal clusters, 38.9). Whether the authors computed per donor and then averaged = UNSPECIFIED.
- Seed: not applicable

### Step 12: Robustness of the combined clustering
- Tool: (a) Seurat v2.4 multiCCA; (b) Seurat v3.1 with SCTransform (Hafemeister and Satija 2019) and UMAP (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets"; Fig. S3 legend)
- Figure: Fig. S3A-J
- Path: branch(Fig. S3)
- Input: (a) step 9 input; (b) pre-mRNA-aligned matrices of the 16 AD libraries (step 2)
- Output: alternative clusterings and per-cluster AT8+/AT8- counts
- Parameters:
  - (a) t-SNE and clustering repeated with 15, 26 and 30 CCs (Fig. S3H-J)
  - (b) SCT for normalisation and variance stabilisation; regression of number of UMIs and mitochondrial gene fraction (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets")
  - (b) first pass with the first 6 "statistically significant" PCs, giving three clusters: excitatory neurons, inhibitory neurons, non-neuronal cells (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets")
  - (b) excitatory and inhibitory subsets clustered independently (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets"); PCs and resolution for the subsets = UNSPECIFIED
  - (b) integration variable = UNSPECIFIED
  - (b) markers and annotation as in steps 6 and 7 (paper §Methods "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets")
  - (b) UMAP, neighbour-graph and clustering parameters = UNSPECIFIED
  - comparison shown = absolute numbers of AT8- and AT8+ somas per subtype under each workflow (Fig. S3E-F legend); no statistical test stated
- Seed: UNSPECIFIED
- Discrepancy: the Fig. S3 legend says clusters under both workflows were annotated "as in Figure 2E (11 excitatory neuron subtypes and 7 inhibitory neuron subtypes)"; the Results, Fig. 2 and Table S2 give 6 inhibitory subtypes for the combined dataset (step 10). Which count Fig. S3B-F shows could not be read from the converted figure.

### Step 13: Differential expression, tangle-bearing against tangle-free, within subtype
- Tool: MAST generalised linear model (Finak et al. 2015) through Seurat `FindMarkers`; MAST version UNSPECIFIED. The Methods say Seurat v4; Table S2 reports the fold change in a column named `avg_logFC`, the name used by Seurat before v4 (natural-log scale), so the Seurat version for this step is uncertain.
- Figure: Fig. 4A, 4B, 4D; Table S2 (sheets "SUMMARY" and "DGE - <cluster>")
- Path: trunk
- Input: annotated combined AT8-/AT8+ dataset (step 10), exon-aligned counts (GSE129308)
- Output: DE gene list per subtype, with a background list per subtype
- Parameters:
  - comparison = AT8+ against AT8- cells, each cluster separately (paper, "DGE analysis")
  - unit of analysis = single cells; no donor term in the model (paper §Methods "DGE analysis")
  - latent variables = nUMI ("i.e., cellular detection rate"), age, sex, RIN (paper §Methods "DGE analysis")
  - adjusted p < 0.05, Bonferroni correction "using the total number of genes in the dataset" (paper §Methods "DGE analysis"); the ratio of adjusted to raw p in Table S2 is 18,833, so the denominator was 18,833 genes
  - absolute log fold change > 0.1 (paper §Results "Signatures of NFT susceptibility within and across excitatory neuronal subtypes"; Fig. 4B and 6C legends; Table S2 and S5 legends; smallest absolute `avg_logFC` among listed DE genes is 0.100)
  - detected in >= 20% of cells in at least one condition (paper §Methods "DGE analysis"; Table S2)
  - background list = genes detected in >= 10% of cells in at least one condition (Table S2 legend)
  - clusters tested and reported = Ex1, Ex2, Ex3, Ex4/5, Ex6, Ex7, Ex8, Ex10, Ex13, In2 (Table S2); why the other clusters are absent = UNSPECIFIED
  - expression values and assay passed to MAST = UNSPECIFIED
  - minimum cells per group = UNSPECIFIED
- Seed: UNSPECIFIED
- Discrepancy: the Methods give one set of cut-offs for all DE analyses, "log2 fold change (positive or negative) > 0.2", with `FindMarkers` in Seurat v4. The Results, the legends of Fig. 4B and 6C, and Tables S2 and S5 give "log-fold change > 0.1" for this comparison, and Table S2 contains genes with absolute `avg_logFC` down to 0.100. The figures and tables follow 0.1 for this step; 0.2 on the log2 scale belongs to step 29 (Table S6). The Fig. 4B legend prints the cut-off as "< 0.1 or > 0.1" (sign lost).

### Step 14: Shared against subtype-specific DE genes
- Tool: R `heatmap.2` (gplots; version UNSPECIFIED)
- Figure: Fig. 4C
- Path: trunk
- Input: step 13 DE lists for Ex1, Ex2, Ex3, Ex7 and Ex10
- Output: gene dendrogram and heatmap; lists of shared and subtype-specific DE genes
- Parameters:
  - subtypes = the five excitatory clusters with the highest cell numbers and tangle proportions, "to avoid underestimating the extent of shared changes" (paper §Results "Signatures of NFT susceptibility within and across excitatory neuronal subtypes")
  - rows (genes) = hierarchical clustering with Ward's minimum variance method (paper §Methods "DGE analysis")
  - columns (cell types) = clustered by Euclidean distance and reordered by mean values (paper §Methods "DGE analysis")
  - input lists truncated to match the cell type with the smallest number of DE genes (Fig. 4C legend); ranking used for truncation = UNSPECIFIED
  - values clustered (log fold change, presumably) = UNSPECIFIED
  - definition of "shared" = not stated in words; Table S2 reproduces the published counts when "shared" is taken as DE in all five clusters in the same direction (102 up, 22 down)
  - "163 genes upregulated in all clusters except Ex3" = not defined in words; recomputed from Table S2 for this review: genes up in Ex1, Ex2, Ex7 and Ex10 and not up in Ex3 number 162 (one Ex7 gene name did not parse from the sheet), so this reading reproduces the published 163; the alternative reading (not DE at all in Ex3) gives 155
- Seed: not applicable

### Step 15: Robustness of DE signatures to donor subsampling
- Tool: MAST as in step 13; RRHO 1.22.0 R package (Plaisier et al. 2010) (paper §Methods "DGE analysis")
- Figure: Fig. S4
- Path: branch(Fig. S4)
- Input: combined dataset minus two of the eight donors
- Output: RRHO heatmaps per cluster (Ex1, Ex2, Ex3, Ex7, Ex10) per excluded pair
- Parameters:
  - "different combinations of two of the eight samples" removed (paper §Methods "DGE analysis"); which pairs = UNSPECIFIED (shown on the Fig. S4 axis, not legible in the conversion)
  - gene lists = full lists without cut-offs, ranked by adjusted p-value (paper §Methods "DGE analysis"); whether the ranking was signed by direction = UNSPECIFIED
  - RRHO step size = 50 (paper §Methods "DGE analysis")
- Seed: UNSPECIFIED

### Step 16: Transcription-factor binding-site enrichment
- Tool: TFBS pipeline of Parikshak et al. 2016; Clover (Frith et al. 2004); MEME (Bailey and Elkan 1994); TRANSFAC (Matys et al. 2003); versions UNSPECIFIED
- Figure: Fig. S5A (feeds step 17 and Fig. 4E)
- Path: branch(Fig. 4E, Fig. S5)
- Input: step 13 DE genes for Ex1, Ex2, Ex3, Ex7, Ex10; ROSMAP prefrontal cortex AD dataset (Mostafavi et al. 2018; not in GSE129308)
- Output: enriched transcription factors per cluster
- Parameters:
  - promoter = 1 kb upstream of the transcription start site (paper §Methods "TFBS analysis")
  - genes assessed = top 200 connected genes per cluster, ranked by intramodular connectivity (kME) in the ROSMAP dataset (paper §Methods "TFBS analysis")
  - motifs = TRANSFAC (paper §Methods "TFBS analysis")
  - enrichment = Clover (paper §Methods "TFBS analysis")
  - background = MEME, using 1,000-bp sequences upstream of all human genes, human CpG islands and human chromosome 20 (paper §Methods "TFBS analysis")
  - p-values = 1,000 random sequences of the same length, observed motif enrichment rank against the randomised sets (paper §Methods "TFBS analysis")
  - significance cut-off = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 17: Transcription-factor regulatory networks
- Tool: UNSPECIFIED (network construction); ENCODE ChIP-seq (ENCODE Project Consortium 2012; Davis et al. 2018); AMP-AD consensus co-expression modules (Morabito et al. 2020)
- Figure: Fig. 4E, Fig. S5B; Table S3
- Path: branch(Fig. 4E, Fig. S5)
- Input: step 16 factors; step 13 DE genes; ENCODE and AMP-AD resources (not in GSE129308)
- Output: per-factor networks; gene lists with kME per module (Table S3)
- Parameters:
  - targets = human neuronal TF targets from ENCODE ChIP-seq, intersected with the factors from step 16 (paper §Methods "TF regulatory networks")
  - co-expressed genes = top 100 connected genes (by kME) of each AMP-AD co-expression module (paper §Methods "TF regulatory networks")
  - background genes = expressed in >= 10% of cells in the cluster (paper §Methods "TF regulatory networks")
  - edges = bicorrelation of expression in the AMP-AD datasets; node layout = multidimensional scaling of AMP-AD expression (paper §Methods "TF regulatory networks")
  - display limits = at most 25 DE genes and 20 background genes, ranked by p-value; DE genes also co-expressed in AMP-AD not limited (paper §Methods "TF regulatory networks")
- Seed: UNSPECIFIED

### Step 18: GO enrichment per subtype
- Tool: g:Profiler web server, version Ensembl 97 / Ensembl Genomes 44 (paper §Methods "GO enrichment analysis"; key resources table)
- Figure: Fig. 5A, 5B
- Path: trunk
- Input: step 13 DE gene list and background list for each cluster
- Output: ranked list of significant GO terms per cluster, exported in generic enrichment map (GEM) format
- Parameters:
  - query = "the list of DE genes between cells with and without NFTs" for the cluster (paper §Methods "GO enrichment analysis"); up- and down-regulated genes are not said to be queried separately
  - background = genes expressed in >= 10% of cells in the cluster (paper §Methods "GO enrichment analysis")
  - test and correction = Fisher's exact test with the g:SCS method (paper §Methods "GO enrichment analysis")
  - GO term size = terms with < 50 or > 500 genes excluded (paper §Methods "GO enrichment analysis")
  - Fig. 5B display: g:SCS significance < 0.001; capped at -log10(adjusted p) of 16; GO biological process; top five non-redundant terms highlighted (paper, legend of the panel named on this line)
  - ordered or unordered query = UNSPECIFIED
  - GO domains passed on to step 19 = biological process (paper §Methods "GO enrichment analysis": "ranked lists of statistically significant GO biological process terms")
  - other g:Profiler data sources queried alongside GO = UNSPECIFIED
- Model / reference: GO annotations as served by g:Profiler version Ensembl 97 / Ensembl Genomes 44 (paper §Methods "GO enrichment analysis"; key resources table)
- Seed: not applicable

### Step 19: Enrichment map across five subtypes
- Tool: Cytoscape 3.8.2; EnrichmentMap app 3.2 (Merico et al. 2010); AutoAnnotate app; WordCloud app (versions of the last two UNSPECIFIED) (paper §Methods "GO enrichment analysis")
- Figure: Fig. 5C; Table S4
- Path: trunk
- Input: step 18 GEM files for Ex1, Ex2, Ex3, Ex7, Ex10
- Output: one network of GO gene sets, coloured by cluster, with annotated constellations
- Parameters:
  - nodes = gene sets with p < 0.02 and FDR q < 0.1 (paper §Methods "GO enrichment analysis"; Table S4 legend gives p < 0.02)
  - edges = overlap coefficient threshold 0.7 (paper §Methods "GO enrichment analysis"; Table S4 legend)
  - annotation = AutoAnnotate, labels of three words from WordCloud (paper §Methods "GO enrichment analysis")
  - clustering algorithm inside AutoAnnotate = UNSPECIFIED
  - constellation names in the figure were assigned by the authors (Table S4 "Description" column)
- Seed: UNSPECIFIED

### Step 20: Synaptic annotation with SynGO
- Tool: SynGO enrichment tool (Koopmans et al. 2019); release UNSPECIFIED
- Figure: Fig. 6A-C, Fig. S6; Table S5
- Path: trunk
- Input: genes in enrichment-map constellations 1, 2 and 6 of Table S4 (synaptic signalling, calcium homeostasis, dendritic spine remodelling): 510 genes; background: 6,843 genes expressed in >= 10% of cells of any of the five subtypes
- Output: SynGO-annotated genes and enriched terms; ranked list of synaptic DE genes
- Parameters:
  - evidence filter = high-stringency settings (paper §Methods "GO enrichment analysis")
  - minimum matching input genes per term = 3 (paper §Methods "GO enrichment analysis")
  - significance = 1% FDR (paper §Methods "GO enrichment analysis")
  - ranking of the 227 genes = by the number of the five clusters in which the gene is DE, then by the average adjusted p-value over the five clusters (Table S5, Sheet1 legend)
  - Fig. 6C heatmap = the 63 genes DE in four or five clusters; hierarchical clustering (method UNSPECIFIED)
  - Fig. 6A sunburst = over- and under-represented biological process terms coloured by enrichment at 1% FDR; Fig. 6B bar plot = top 12 enriched terms with the commonly DE genes in each (Fig. 6A-B legend)
  - Fig. S6 = SynGO-annotated DE genes mapped to top-level cellular component and biological process terms, restricted to genes DE in at least three of the five clusters (Fig. S6 legend)
  - SynGO test and multiple-testing method behind "1% FDR" = UNSPECIFIED (the tool's own; not named in the paper)
- Model / reference: SynGO annotations (Koopmans et al. 2019), release UNSPECIFIED; background = 6,843 genes (paper §Methods "GO enrichment analysis")
- Seed: not applicable
- Discrepancy: Results say 24 cellular component and 37 biological process terms; Methods say 24 and 39; Table S5 (Sheet5) has 24 and 39 terms with FDR-corrected p < 0.01. The table follows 39.

### Step 21: Three-group dataset, assembly and QC
- Tool: Seurat v3 and v4 (paper §Methods "Analysis of the non-AD, AD-AT8- and AD-AT8+ datasets"); exact versions UNSPECIFIED
- Figure: Fig. 7A
- Path: trunk
- Input: exon-aligned (step 1) and pre-mRNA-aligned (step 2) matrices of every non-AD, AD-AT8- and AD-AT8+ sample (GSE129308)
- Output: one object holding both count sets; 119,326 somas after QC
- Parameters:
  - both matrices per sample "integrated ... into a single Seurat object" (paper §Methods "Analysis of the non-AD, AD-AT8- and AD-AT8+ datasets")
  - pre-mRNA counts used for clustering; exon counts used for DGE (paper §Methods "Analysis of the non-AD, AD-AT8- and AD-AT8+ datasets")
  - cell QC filters for this dataset = UNSPECIFIED (the < 250 genes / > 12,000 UMI filters are stated for the Seurat v2 analyses of steps 3 and 9 and are not shown to apply here)
  - gene filters = UNSPECIFIED
  - doublet and ambient handling = none described
- Seed: not applicable

### Step 22: Three-group dataset, SCT integration
- Tool: Seurat v3 and v4, `sctransform` and SCT-based integration (paper §Methods "Analysis of the non-AD, AD-AT8- and AD-AT8+ datasets"); exact versions UNSPECIFIED
- Figure: Fig. 7A-C
- Path: trunk
- Input: step 21 (pre-mRNA counts)
- Output: integrated assay
- Parameters:
  - split = by the combination of sorting (AT8+ or AT8-) and sequencing chemistry (10x v2 or v3) (paper §Methods "Analysis of the non-AD, AD-AT8- and AD-AT8+ datasets"); how non-AD MAP2+ samples are classed on the sorting variable = UNSPECIFIED
  - highly variable genes = top 3,000 (paper §Methods "Analysis of the non-AD, AD-AT8- and AD-AT8+ datasets")
  - regressed = total number of UMIs and percentage of mitochondrial genes "per sample" (paper §Methods "Analysis of the non-AD, AD-AT8- and AD-AT8+ datasets")
  - anchor-finding parameters and number of dimensions for integration = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 23: Three-group dataset, two-level clustering and annotation
- Tool: Seurat v3 and v4 (`RunUMAP`, `FindNeighbors`, `FindClusters`); clustree 0.4.4 (paper §Methods "Analysis of the non-AD, AD-AT8- and AD-AT8+ datasets")
- Figure: Fig. 7A-C; Table S6 (cell numbers per cluster)
- Path: trunk
- Input: step 22
- Output: 13 excitatory and 7 inhibitory annotated subtypes
- Parameters:
  - first pass = UMAP, `FindNeighbors` and `FindClusters` "with default parameters" and the first 10 "statistically significant" PCs; clusters of excitatory or inhibitory neurons subset (paper §Methods "Analysis of the non-AD, AD-AT8- and AD-AT8+ datasets"). The defaults are not listed by the paper and are not filled in here.
  - second pass = independent clustering of the excitatory subset and of the inhibitory subset "with higher resolution parameters" (paper §Methods "Analysis of the non-AD, AD-AT8- and AD-AT8+ datasets"); resolution chosen for each subset = UNSPECIFIED
  - clustree used to visualise resolutions 0.1 to 1.0 (paper §Methods "Analysis of the non-AD, AD-AT8- and AD-AT8+ datasets")
  - PCs for the subsets = UNSPECIFIED
  - whether integration or normalisation was re-run on the subsets = UNSPECIFIED
  - fate of non-neuronal and mixed clusters = UNSPECIFIED (the 119,326 somas in Table S6 are all assigned to neuronal subtypes)
  - markers and annotation as in steps 6 and 7 (paper §Methods "Analysis of the non-AD, AD-AT8- and AD-AT8+ datasets")
- Model / reference: as step 7 (Hodge et al. 2019; Mathys et al. 2019), by the "as described above" sentence (paper §Methods "Analysis of the non-AD, AD-AT8- and AD-AT8+ datasets")
- Seed: UNSPECIFIED

### Step 24: Susceptibility to tangles, paired composition test
- Tool: R, glmmTMB (version UNSPECIFIED), maximum likelihood via TMB (paper §Methods "Statistical analysis of NFT and cell death susceptibility"); R version 4.0.2 (paper §Methods "Quantification and statistical analysis": "R version 4.0.2 or GraphPad Prism version 9")
- Figure: Fig. 7D (upper row)
- Path: trunk
- Input: step 23 cell counts per donor, subtype and sorted fraction (8 AD donors)
- Output: per-subtype test of AT8+ against AT8- relative abundance
- Parameters:
  - response = relative abundance of the subtype per donor on a 0-1 scale, relative to all neurons, or within excitatory or inhibitory neurons separately (paper §Methods "Statistical analysis of NFT and cell death susceptibility")
  - model = `Relative.Abundance ~ AT8.condition + (1|Donor)`, family `beta_family` (paper §Methods "Statistical analysis of NFT and cell death susceptibility")
  - multiple testing = Holm's method with `p.adjust`, n set to the number of neuronal subtypes tested (paper §Methods "Statistical analysis of NFT and cell death susceptibility")
  - handling of zero proportions = UNSPECIFIED
  - link function = UNSPECIFIED
  - test statistic for the fixed effect = UNSPECIFIED
- Seed: not applicable

### Step 25: Susceptibility to death, AD against non-AD composition test
- Tool: R, betareg 3.1-4 (paper §Methods "Statistical analysis of NFT and cell death susceptibility"); R version 4.0.2 (paper §Methods "Quantification and statistical analysis": "R version 4.0.2 or GraphPad Prism version 9")
- Figure: Fig. 7D (lower row)
- Path: trunk
- Input: step 23 cell counts per donor and subtype (8 AD, 8 non-AD donors)
- Output: per-subtype test of AD against non-AD relative abundance
- Parameters:
  - response = relative abundance per donor, 0-1, relative to all neurons or within excitatory or inhibitory neurons (paper §Methods "Statistical analysis of NFT and cell death susceptibility")
  - call = `betareg(Relative.Abundance ~ Condition, data = data, type = "BC")` (bias-corrected maximum likelihood) (paper §Methods "Statistical analysis of NFT and cell death susceptibility")
  - multiple testing = Holm's method with `p.adjust`, n = number of neuronal subtypes tested (paper §Methods "Statistical analysis of NFT and cell death susceptibility")
  - how an AD donor's AT8+ and AT8- libraries were combined into one "AD" composition = UNSPECIFIED. The published AD values (for example an excitatory share of 75.06%) lie between the AT8- value alone and the pooled AT8+ plus AT8- value computed from Table S6, so neither simple reading is confirmed.
  - handling of zero proportions = UNSPECIFIED
- Seed: not applicable

### Step 26: Ratio view with Mann-Whitney test
- Tool: UNSPECIFIED (R 4.0.2 or GraphPad Prism 9; paper §Methods "Quantification and statistical analysis")
- Figure: Fig. S7
- Path: branch(Fig. S7)
- Input: step 23 counts
- Output: ratio of AT8+ to AT8- somas and ratio of non-AD to AD somas per cluster, relative to all neuronal somas
- Parameters:
  - test = Mann-Whitney U (Fig. S7 legend)
  - multiple-testing correction = none stated
- Seed: not applicable

### Step 27: Soma against nucleus comparison; control reference
- Tool: Seurat (version UNSPECIFIED); UMAP (Fig. S1 legend); betareg for composition (Fig. S1 legend; paper §Methods "Statistical analysis of NFT and cell death susceptibility")
- Figure: Fig. S1
- Path: branch(Fig. S1); its neuronal subset is the reference for branch step 28
- Input: MAP2+ somas, NeuN+ nuclei and unsorted nuclei from BA9 of 4 healthy donors, 10x v2, about 58,000 reads per cell; 74,283 cells. Accession: not established as part of GSE129308.
- Output: 13 excitatory clusters (49,424 cells), 6 inhibitory clusters (15,368 cells), glia (9,491 cells); neuronal reference of 64,792 cells
- Parameters:
  - QC, normalisation, integration, PCs, resolution = UNSPECIFIED
  - composition test = beta regression, bias-corrected estimator, Holm correction, for MAP2 vs NeuN, MAP2 vs all nuclei, NeuN vs all nuclei (Fig. S1F legend); betareg 3.1-4, `type = "BC"` (paper §Methods "Statistical analysis of NFT and cell death susceptibility")
  - soma-against-nucleus gene enrichment (Fig. S1G): log fold change beyond 0.1 in either direction, adjusted p < 0.05 (Fig. S1G legend); test = UNSPECIFIED
  - Fig. S1B = genes per cell and mitochondrial transcript fraction per cell, by population (MAP2 somas, NeuN nuclei, all nuclei); no test stated (Fig. S1B legend)
  - response for the composition test = per-donor relative abundance of each subtype, as in step 25 (paper §Methods "Statistical analysis of NFT and cell death susceptibility", which names Fig. S1)
- Seed: UNSPECIFIED
- Discrepancy: the Results say the soma and nucleus preparations were compared over "20 subtypes"; the Fig. S1D legend gives 13 excitatory and 6 inhibitory clusters (19), while the Fig. S8B legend describes the same reference as Ex1-Ex13 and In1-In7 (20). The number of inhibitory clusters in the reference (6 or 7) is therefore not settled by the text.

### Step 28: Reference mapping and composition by Braak stage
- Tool: Seurat v4: `FindTransferAnchors`, `RunUMAP`, `MapQuery` (wrapping `TransferData`, `IntegrateEmbeddings`, `ProjectUMAP`); betareg (paper §Methods "Single-cell reference mapping and annotation of published datasets")
- Figure: Fig. S8
- Path: branch(Fig. S8)
- Input: reference = step 27 neurons (64,792 cells, 4 donors, Braak 0-II); queries = the three-group dataset (119,326 neurons, 16 donors; GSE129308), Mathys et al. 2019 (44,123 neuronal nuclei, 48 donors, Braak 0-VI; Synapse syn18485175), Leng et al. 2021 (23,339 neuronal nuclei, 7 donors, Braak 0, II and VI; CELLxGENE)
- Output: transferred subtype labels; projected UMAP; subtype fractions by Braak group
- Parameters:
  - published queries: excitatory and inhibitory neurons as annotated by their authors; only nuclei passing those authors' QC (paper §Methods "Single-cell reference mapping and annotation of published datasets")
  - `FindTransferAnchors`: "default parameters with SCT as normalization method and PCA for dimensional reduction with 50 dimensions" (paper §Methods "Single-cell reference mapping and annotation of published datasets")
  - reference UMAP model: `RunUMAP` "with default parameters and the first 25 dimensions" (paper §Methods "Single-cell reference mapping and annotation of published datasets")
  - `MapQuery` to transfer labels, integrate embeddings and project onto the reference UMAP (paper §Methods "Single-cell reference mapping and annotation of published datasets")
  - composition test = beta regression (`type = "BC"`) with Holm correction across Braak groups (control/low, intermediate, high) (Fig. S8 legend; paper §Methods "Statistical analysis of NFT and cell death susceptibility")
  - prediction-score filter = UNSPECIFIED
  - how donors were assigned to the three Braak groups (control/low, intermediate, high) = UNSPECIFIED
  - fractions tested = total excitatory neurons relative to all neurons, and each excitatory or inhibitory subtype relative to all neurons (Fig. S8C legend)
- Model / reference: step 27 neuronal reference (64,792 somas and nuclei, 4 donors), SCT-normalised, PCA reduction (paper §Methods "Single-cell reference mapping and annotation of published datasets")
- Seed: UNSPECIFIED

### Step 29: Three-way differential expression
- Tool: MAST through Seurat v4 `FindMarkers` (paper §Methods "DGE analysis"); MAST version UNSPECIFIED
- Figure: Fig. 8A, 8B; Fig. S9A; Table S6
- Path: trunk
- Input: annotated three-group dataset (step 23), exon-aligned counts (GSE129308)
- Output: three DE lists per subtype
- Parameters:
  - comparisons, each cluster separately = AD-AT8- vs non-AD ("A-beta-associated"); AD-AT8+ vs non-AD ("AD-associated"); AD-AT8+ vs AD-AT8- ("NFT-associated") (paper §Results "NFT-specific versus common AD-associated transcriptome changes"; Table S6)
  - adjusted p < 0.05, Bonferroni using the total number of genes in the dataset (paper §Methods "DGE analysis")
  - absolute log2 fold change > 0.2 (paper §Methods "DGE analysis"; Results; Table S6 legend; smallest absolute `avg_log2FC` in Table S6 is 0.2000)
  - detected in >= 20% of cells in at least one condition (paper §Methods "DGE analysis"; Table S6)
  - latent variables = nUMI, age, sex, RIN (paper §Methods "DGE analysis")
  - unit of analysis = single cells; no donor term (paper §Methods "DGE analysis")
  - normalisation of the exon counts before testing = UNSPECIFIED
- Seed: UNSPECIFIED
- Discrepancy: the Fig. 8G legend gives "log2-fold change > 0.1"; the text, the Methods and Table S6 give 0.2, and the table contains no gene below 0.2. The Table S6 legend defines pct.2 as AD-AT8- and pct.3 as non-AD, while the sheet headers label pct.2 as non-AD and pct.3 as AD-AT8-.

### Step 30: Overlap classification of the three DE lists
- Tool: UNSPECIFIED
- Figure: Fig. 8C, 8D, 8E
- Path: trunk
- Input: step 29 lists for Ex1, Ex2, Ex3, Ex7, Ex10
- Output: counts of unique and overlapping DE genes; comparison of fold changes
- Parameters:
  - "NFT-specific" = DE only in AD-AT8+ vs AD-AT8- (definition confirmed by recomputing 54-146 genes from Table S6)
  - "NFT-independent" = DE only in AD-AT8- vs non-AD (paper §Results "NFT-specific versus common AD-associated transcriptome changes" gives the label and the range; definition confirmed by recomputing 145-280 genes from Table S6)
  - "overlap" = DE in at least two of the three comparisons (same Results sentence; definition confirmed by recomputing 55.7%-69.5% of all DE genes from Table S6)
  - Fig. 8E = genes DE in both AD-AT8- vs non-AD and AD-AT8+ vs non-AD, with their two log2 fold changes overlaid (Ex2, n = 793) (Fig. 8E legend)
  - Fig. 8C = Venn diagram of the three DE lists per subtype; Fig. 8D = scatter plots of the up- and down-regulated genes (Fig. 8C-D legends); axes of Fig. 8D = UNSPECIFIED (not legible in the conversion)
  - whether up- and down-regulated genes were intersected separately or as one list per comparison = UNSPECIFIED
  - how "greater in association with NFTs" was quantified (the 8%-23% and 9%-58% figures: paper §Results "NFT-specific versus common AD-associated transcriptome changes") = UNSPECIFIED; the sentence compares log2 fold changes of AD-AT8+ vs non-AD with those of AD-AT8- vs non-AD, separately for down- and up-regulated genes, per subtype
- Seed: not applicable

### Step 31: Three-way functional enrichment maps
- Tool: g:Profiler (as step 18); Cytoscape with EnrichmentMap and AutoAnnotate (as step 19)
- Figure: Fig. 8F, 8G; Table S7
- Path: trunk
- Input: step 29 lists for Ex1, Ex2, Ex3, Ex7, Ex10
- Output: one enrichment map per subtype with the three comparisons as datasets; heatmaps of DE genes in selected gene sets
- Parameters:
  - "we followed the same workflow" as steps 18-19, generating GO term lists per comparison and integrating them into one network per cluster (paper §Methods "GO enrichment analysis")
  - nodes = gene sets with p < 0.05; edges = overlap coefficient 0.5 (Table S7 legend)
  - FDR q cut-off for nodes = UNSPECIFIED for these maps
  - Fig. 8G heatmaps = DE genes within the RNA splicing, death and neurodegeneration, and autophagy gene sets (paper, legend of the panel named on this line)
  - g:Profiler settings (background of genes detected in >= 10% of the cluster's cells, g:SCS, GO terms of 50 to 500 genes) = carried over only by the phrase "we followed the same workflow" (paper §Methods "GO enrichment analysis"); which background list was used for comparisons against non-AD = UNSPECIFIED
- Seed: UNSPECIFIED
- Discrepancy: the Methods give one set of EnrichmentMap cut-offs (p < 0.02, q < 0.1, overlap 0.7) and say the three-way maps followed the same workflow; the Table S7 legend gives p < 0.05 and overlap 0.5 for the three-way maps. Table S4 (five-subtype map) matches the Methods values; Table S7 is taken as the record for this step. Second, the Methods describe two input comparisons ("AD-associated: DE genes between AD-AT8- and non-AD; NFT-associated: DE genes between AD-AT8+ and AD-AT8-") and say "integrate the two comparisons into a single network"; the Results, the Fig. 8F legend and Table S7 use three (Table S7 has a p-value column for each of AD-AT8- vs non-AD, AD-AT8+ vs non-AD and AD-AT8+ vs AD-AT8-, and a three-element dataset-enrichment flag per gene set). The figure and table follow three. The labels also differ by source: AD-AT8- vs non-AD is "A-beta-associated" in the Results and "AD-associated" in the Methods and the Table S7 legend; AD-AT8+ vs non-AD is "AD-associated" in the Results and "AD- and NFT-associated" in the Table S7 legend; AD-AT8+ vs AD-AT8- is "NFT-associated" in the Results and "NFT-specific" in the Table S7 legend.

### Step 32: Per-library sequencing-depth comparison between sorted fractions
- Tool: UNSPECIFIED (R 4.0.2 or GraphPad Prism 9; paper §Methods "Quantification and statistical analysis")
- Figure: Fig. 2B, 2C (violin plots of UMI counts per cell in each sample, with the median UMIs printed)
- Path: trunk
- Input: QC-passed somas of the 8 AT8- and 8 AT8+ libraries (steps 3 and 9)
- Output: median genes and median UMIs per soma for each sorted fraction; two p-values
- Parameters:
  - statistic = median number of genes and median number of UMIs per soma (paper §Results "Census of neuronal subtypes exhibiting NFTs in the prefrontal cortex of human AD brain")
  - test = paired t test, AT8+ against AT8-, one p-value for genes and one for UMIs (same)
  - pairing unit = UNSPECIFIED (presumably the per-donor medians of the two fractions, n = 8 pairs; the text gives only "paired t test")
  - whether medians were taken before or after cell filtering, and on which gene set (step 3 removes mitochondrial, ribosomal and RP-clone genes) = UNSPECIFIED
  - sidedness = UNSPECIFIED
- Seed: not applicable

## C. Results and conclusions

| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | Cells retained after QC | AD combined dataset 63,110 somas (Table S2: 38,457 AT8- and 24,653 AT8+; Results text: 38,465 and 24,660); non-AD 57,534; three-group dataset 119,326 (Table S6: 57,534 non-AD, 37,951 AD-AT8-, 23,841 AD-AT8+) | 3, 9, 21 |
| R2 | Tangle-bearing somas contain more transcripts | Median genes and UMIs per soma 1,481 and 2,440 (AT8+) against 1,248 and 2,062 (AT8-), about 18% higher; paired t test p = 0.01 and p = 0.02 | 32 (on 3, 9) |
| R3 | Neuronal taxonomy of the AT8- dataset | 17 neuronal clusters: 11 excitatory (SLC17A7) and 6 inhibitory (GAD1), named in the header of this file (Ex1, Ex2, Ex3, Ex4/5, Ex6, Ex7, Ex8, Ex10, Ex11, Ex12, Ex13; In1, In2, In3/4, In5, In6, In7); plus astrocytes, oligodendrocytes, OPCs; mixed clusters 1.57% of cells; inhibitory neurons 26.6% | 5-7 |
| R4 | AT8+ dataset alone | 8 excitatory and 2 inhibitory clusters, 94% and 3.2% of cells; excitatory clusters less distinct; some subtypes not resolved | 8 |
| R5 | Combined dataset | The same 17 neuronal subtypes; all eight donors contribute to every cluster; per-cluster counts in Table S2, e.g. Ex1 12,600 (4,653 AT8-, 7,947 AT8+), Ex2 11,215 (5,185; 6,030), Ex7 7,006 (3,196; 3,810), Ex10 4,696 (3,401; 1,295), Ex3 2,709 (1,653; 1,056), Ex4/5 4,647 (3,961; 686), In2 529 (366; 163) | 9-10 |
| R6 | Predicted percentage of tangle-bearing neurons in tissue, by subtype (Fig. 2I) | Excitatory overall 9.2%, inhibitory overall 1.9%. Ex1 11.7, Ex2 10.5, Ex3 8.2, Ex4/5 3.6, Ex6 5.2, Ex7 10.6, Ex8 9.6, Ex10 6.2, Ex11 1.0, Ex12 3.8, Ex13 5.6; In1 0.9, In2 6.8, In3/4 2.7, In5 0.6, In6 0.5, In7 2.8. Range 1.0-11.7% (excitatory), 0.5-6.8% (inhibitory) | 11 |
| R7 | Pattern of susceptibility | Highest: L2-4 CUX2 neurons (Ex1, Ex2) and L5 RORB/PCP4 (Ex7). Layer 5 is heterogeneous: Ex7 high, Ex4/5 (3.6%) and Ex6 (5.2%) low. Layer 6 largely spared (Ex11 1.0%), with intermediate values in L6b Ex13 (5.6%; the Results text prints this as "Ex11"). Most interneurons spared except chandelier cells (In2, 6.8%) | 11 |
| R8 | Clustering robust to workflow | Same subtypes and similar AT8+ frequencies with 15, 26 or 30 CCs and with the pre-mRNA / SCT / UMAP workflow | 12 |
| R9 | DE genes, tangle-bearing against tangle-free, per subtype (Table S2: total; up; down) | Ex1 817; 643; 174. Ex2 966; 705; 261. Ex3 692; 270; 422. Ex4/5 186; 88; 98. Ex6 151; 78; 73. Ex7 978; 644; 334. Ex8 55; 36; 19. Ex10 871; 730; 141. Ex13 150; 114; 36. In2 36; 34; 2. Text: 692-978 in the five large clusters, 55-186 in the smaller ones | 13 |
| R10 | Direction of change | Most DE genes are up in tangle-bearing neurons: about 66%-84% in Ex1, Ex2, Ex7 and Ex10; Ex3 is the exception with about 39% up | 13 |
| R11 | Shared DE genes across Ex1, Ex2, Ex3, Ex7, Ex10 | 124 genes altered in all five (102 up, 22 down); 163 genes up in all but Ex3. Shared up genes with the highest fold changes: synaptic (CALM1, ATP1B1, GRIN2B, CDK5R1, SYT4, CANX, RTN4) and cytoskeletal or microtubule-related (ACTG1, TUBB2A, PLPPR4, MAP1A, ENC1, STMN2); also JUN, ATF4, HSP90AA1, PSAP, FTL, FTH1 | 14 |
| R12 | APP and PRNP | Up in tangle-bearing neurons in most clusters but not in Ex3 (Table S2 `avg_logFC` for APP: 0.23 Ex1, 0.30 Ex2, 0.29 Ex7, 0.29 Ex10, not DE in Ex3); HSP90AA1 up in all five (0.32-0.57); MPHOSPH8 down | 13 |
| R13 | DE signatures robust to leaving out any two donors | RRHO heatmaps show strong overlap for all five clusters | 15 |
| R14 | Transcription-factor networks | Shared across subtypes: REST (also CTCF, GATA2, NRF1, PBX3, TAF1, TEAD4, USF1, YY1 in Table S3); unique to Ex3: GABPA (also ELF1, NFIC, RXRA, ZBTB33) | 16-17 |
| R15 | Enrichment map of tangle-associated GO terms (Table S4: constellation; nodes; genes) | Synaptic signalling 50; 358. Calcium homeostasis 36; 186. Microtubule polymerisation dynamics 34; 205. Glucose metabolism 30; 76. Axonal remodelling 26; 255. Dendritic spine remodelling 17; 182. Oxidative phosphorylation 13; 85. Microtubule-based transport 11; 95. Intracellular protein transport 10; 151. Response to ammonium ion 8; 55. Mitochondrial apoptotic pathway 7; 93. Apoptosis 6; 76. Synaptic transmission has the highest enrichment and is shared; glucose metabolism and oxidative phosphorylation are subtype-dependent and concentrated in Ex3; death and apoptosis terms are shared but modest, with pro- and anti-apoptotic genes (FAIM2 and MIF down; ATF4, BAD, BNIP3, HIF1A up; 14-3-3 genes YWHAE/H/G/Z/B up) | 18-19 |
| R16 | SynGO | Of 510 input genes, 227 map to SynGO (171 with a cellular component, 176 with a biological process annotation); 24 cellular component and 39 biological process terms at 1% FDR (Results text: 37); postsynaptic density membrane, presynaptic membrane and presynaptic active zone over-represented; highest enrichment for the synaptic vesicle cycle; metabolism and transport under-represented | 20 |
| R17 | Core synaptic genes | 17 genes DE in all five clusters and 46 in four of five (63 core genes); about 89%-95% of synaptic DE genes are up in Ex1, Ex2, Ex7, Ex10 (the text prints "Ex6"); about 60% down in Ex3; no gene down in all five; RIMS2 and PNKD down in four of five. NEFL, SNAP25 and SYT1 are within the top 25; 15 of the 227 are AD risk genes (GRIN2B, NRXN3, CTNND2, NRN1, NCS1, CDH13, PTK2B, BCL11A, SHANK2, NRGN, FARP1, VCP, CAMK4, SYNGAP1, SYNJ1). Up genes include SYT4, SYT11, SV2B, BSN, GRIN2A, GRIN2B, GABRA1, GABRG2, ATP1A3, ATP2B2, SCN8A, NTRK2, NRXN3 | 13, 20 |
| R18 | Three-group taxonomy | 20 neuronal subtypes (13 excitatory, 7 inhibitory); the same clusters as the AD dataset plus Ex9 (534 somas) and In4 SST/NPY (194 somas); Ex4/5 splits into Ex4 and Ex5. Somas per subtype in Table S6 (e.g. Ex1 17,995; Ex2 20,571; Ex10 11,035; In1 9,208) | 21-23 |
| R19 | Susceptibility to tangles in the three-group dataset (Fig. 7D upper row; AT8+ against AT8-, Holm-adjusted) | Excitatory share of all neurons about 0.71 (AT8-) against about 0.96 (AT8+), ***; inhibitory share about 0.29 against about 0.04, ***. Within excitatory neurons: enriched in AT8+: Ex1 ****, Ex2 *, Ex7 **; depleted: Ex4 ****, Ex5 ****, Ex6 ****, Ex11 ****, Ex12 ****, Ex13 **; not significant: Ex3, Ex8, Ex9, Ex10. Within inhibitory neurons: enriched: In2 ****, In7 ****; depleted: In1 ****, In5 ****, In6 ****; not significant: In3, In4 (stars read from the figure) | 24 |
| R20 | Susceptibility to death (Fig. 7D lower row; AD against non-AD) | Excitatory share of all neurons 75.06% +/- 3.2% (AD) against 80.13% +/- 2.9% (non-AD), not significant; no excitatory subtype differs; among inhibitory subtypes only the SST types In3 and In4 are lower in AD (* each) | 25 |
| R21 | Ratio view | Same picture with Mann-Whitney tests: marked differences in tangle susceptibility, only minor differences in death susceptibility | 26 |
| R22 | Soma against nucleus | Median genes per cell 2,210 (MAP2 somas) against 2,086 (NeuN nuclei); mitochondrial content 1.49% against 0.18%; composition highly similar except higher recovery in somas of Ex3 (3.02% +/- 0.30% vs 1.36% +/- 0.13%) and Ex5 (2.83% +/- 0.16% vs 2.05% +/- 0.11%). Cells: 74,283 in total; 13 excitatory clusters 49,424; 6 inhibitory clusters 15,368; glia 9,491, almost all from the unsorted nuclei (5,220 oligodendrocytes, 757 OPCs, 2,333 astrocytes, 367 microglia, 814 endothelial cells) (Fig. S1D legend) | 27 |
| R23 | Published datasets | No significant change of neuronal composition with Braak stage in any query dataset, except decreases of In3/4 (SST/NPY) and In6 (LAMP5) at high Braak stage in Mathys et al. (adjusted p < 0.05 or < 0.01, stars in Fig. S8C); superficial-layer neurons (Ex1/2) are over-represented in both published datasets relative to the authors' own (Fig. S8C legend) | 28 |
| R24 | Three-way DE counts (Table S6; AD-AT8+ vs non-AD / AD-AT8- vs non-AD / AD-AT8+ vs AD-AT8-) | Ex1 1,257 / 1,203 / 390. Ex2 1,481 / 1,031 / 743. Ex3 1,113 / 833 / 296. Ex7 1,430 / 1,120 / 525. Ex10 1,711 / 1,101 / 863. A-beta-associated (AD-AT8- vs non-AD): 276-1,203 DE genes in excitatory clusters other than Ex9, mostly down (about 53%-79%), in contrast to the up-regulation associated with tangles. Interneurons: hundreds of genes for AD-AT8- vs non-AD, almost none for AT8+ vs AT8- | 29 |
| R25 | Overlap of the three comparisons (Ex1, Ex2, Ex3, Ex7, Ex10) | Genes DE in at least two comparisons: 55.7%-69.5%; NFT-specific about 4%-7% (54-146 genes); NFT-independent about 8%-16% (145-280 genes); about 99% of overlapping changes in the same direction (Ex2: 793 genes, 11 in opposite directions); log2 fold changes larger with tangles (by about 8%-23% for down genes and 9%-58% for up genes, AD-AT8+ vs non-AD compared with AD-AT8- vs non-AD) | 30 |
| R26 | Three-way pathways | Most enriched pathways are shared by all three comparisons: synapse (synaptic transmission, synapse assembly, calcium homeostasis, action potential), cytoskeleton (microtubule dynamics, axonal remodelling, microtubule-based transport), transport, metabolism (oxidative phosphorylation, ATP synthesis). Exclusive categories are few; RNA splicing is under-represented in the NFT-associated category (PDCD7, HNRNPU, FUS, SRSF10, SRRM2, RBM5, SNU13). Autophagy is enriched with AD and with tangles (BNIP3, IRS2, UBB, UBC, TSC1, TSC2, RHEB, CAMKK2, PIK3C3, MAPK1). Death and neurodegeneration: UBB up in AD; BAD up in AD and with tangles; JUN and ATF4 up with tangles. ATF4 is strongly up in association with tangles (Table S6 log2 fold change AT8+ vs AT8- 0.44-0.61 in the five clusters; not DE for AT8- vs non-AD) | 29, 31 |
| R27 | Synaptic DE genes mapped onto the SynGO model synapse (Fig. S6) | Genes DE in at least three of the five clusters; most up-regulated, except RIMS2, PNKD and CALY (down); SNAP25, SLC6A17, YWHAG, SNCA, SPARCL1, SYN1, NAPB, NSF and PRKCG are down in Ex3 and up in the other clusters | 13, 20 |
| R28 | Choice of the number of canonical correlation vectors (Fig. S3G-J) | t-SNE clusterings with 15, 26 and 30 CCs are similar; 26 chosen for downstream analysis; 16 samples, 63,110 somas | 9, 12 |
| C1 | Tangle formation is highly selective among cortical neuronal subtypes | Excitatory far above inhibitory (9.2% against 1.9% predicted in tissue); L2-3 CUX2 (Ex1, Ex2) and L5 RORB/PCP4 (Ex7) the most susceptible; chandelier cells the susceptible interneuron type. Also supported by histology (wet-lab): tangles in 11.59% of SLC17A7 and 0.95% of GAD1 neurons; CUX2 10.64%, PCP4 12.24%, PCP4/ROBO3 5.70%, NR4A2/NTNG2 0.5% | 9-11, 24 |
| C2 | Tangle-bearing neurons share a marked up-regulation of synaptic transmission genes, centred on the synaptic vesicle cycle | 227 synaptic genes, 63 core genes; includes NEFL, SNAP25, SYT1. Also supported by RNAscope (wet-lab): SNAP25, GABRA1, GRIN2B and SYT1 signal higher in AT8+ than AT8- L2-3 excitatory neurons (mixed model p < 0.001 for all) | 13-14, 18-20 |
| C3 | Metabolic and mitochondrial changes are subtype-dependent; Ex3 (RORB/MME/GAL) responds differently | Ex3: about 39% of DE genes up; glucose metabolism, ATP metabolic process, oxidative phosphorylation and electron transport enriched; APP and PRNP not up; distinct TF networks (GABPA) | 13-14, 18-19 (TF part: 16-17) |
| C4 | Tangles look like a cell-type-specific response to stress and synaptic dysfunction, not a simple death programme | Apoptosis only modestly enriched, with pro- and anti-apoptotic genes; stress-response genes ATF4, JUN, HSP90AA1 and APP up. ATF4 up-regulation also supported by RNAscope and p62 increase by western blot (wet-lab) | 13, 18-19, 29, 31 |
| C5 | Susceptibility to tangles and susceptibility to death are uncoupled in BA9 | Subtypes most and least prone to tangles are neither depleted nor spared in AD; SST interneurons, which rarely carry tangles, are the only subtypes reduced; replicated by re-analysis of two published datasets | 24-25 (26, 28) |
| C6 | Most AD-associated expression changes are common to tangle-bearing and tangle-free AD neurons; few are tangle-specific | 55.7%-69.5% overlap; NFT-specific 4%-7%; same direction in about 99%, larger in tangle-bearing neurons; changes in tangle-free AD neurons against controls are mostly down-regulation, whereas tangle-associated changes are mostly up-regulation; shared pathways converge on the synapse | 29-31 |

## D. Provenance

- PDF pages for methods: main PDF pages 22-29 (STAR Methods, journal pages e1-e8); computational methods on pages 25-28 (e4-e7). Figure legends: main PDF pages 4-16. Supplementary PDF (17 pages): legends of Fig. S1-S9 and Table S1.
- Traceability:
  - There is no Supplementary Note; "(Methods)" pointers resolve to the STAR Methods subsections "Single-soma RNA-sequencing", "Analysis of the AT8-, AT8+, and combined AT8- and AT8+ datasets", "Analysis of the non-AD, AD-AT8- and AD-AT8+ datasets", "Single-cell reference mapping and annotation of published datasets", "Statistical analysis of NFT and cell death susceptibility", "DGE analysis", "TFBS analysis", "TF regulatory networks" and "GO enrichment analysis".
  - Step 10, `FindClusters` k = 30, 100 starts, 10 iterations: stated for the AT8- dataset (step 5) only. Left UNSPECIFIED for the combined dataset, where the Methods restate only "the same canonical correlation and a resolution of 1".
  - Step 9, LogNormalize 10,000 and regression of UMI count and sample: stated for the AT8- dataset (step 4). Left UNSPECIFIED for the combined dataset, where "the same parameters" is said of the cell filters.
  - Step 21, cell filters < 250 genes and > 12,000 UMIs: stated for the Seurat v2 analyses (steps 3 and 9). Left UNSPECIFIED for the three-group dataset.
  - Step 23, SCT with 6 PCs and Seurat v3.1: this belongs to the robustness re-analysis of the AD-only dataset (branch step 12, Fig. S3). The trunk three-group clustering has its own paragraph (10 PCs, top 3,000 genes, split by sort and chemistry); the branch values were not moved onto it.
  - Step 13, fold-change cut-off: the Methods value (absolute log2 fold change > 0.2, Seurat v4) is attributed to step 29, whose table (S6) it matches. Step 13 takes 0.1 from the Results sentence, the legends of Fig. 4B and 6C and Table S2, which are the sources that point at Fig. 4.
  - Steps 13 and 29, latent variables (nUMI, age, sex, RIN): the Methods sentence covers "DGE between NFT and NFT-free and between non-AD and AD datasets", so it is attributed to both.
  - Step 31, EnrichmentMap cut-offs: the Methods values (p < 0.02, q < 0.1, overlap 0.7) match Table S4 and are attributed to step 19. Step 31 takes p < 0.05 and overlap 0.5 from the Table S7 legend.
  - Step 6, marker criteria: stated once for the AT8- dataset and applied "as described above" to the other datasets; attributed to all clustering steps.
  - Review pass (ground-truth reviewer): every trunk parameter whose source is a supplementary legend or table was checked for a pointer from the trunk panel's Results sentence or legend. Kept on the trunk: step 9 Seurat v2.4 and the 26-CC choice (Fig. S3 legend; pointed at by the Methods sentence for the trunk integration, misprinted "Figures S4G-S4J", by the Fig. 2 legend "See also Figures S3 and S4", and v2.4 is also in the key resources table); step 13 cut-offs, background definition and Bonferroni denominator (Table S2; cited by the Results sentence for Fig. 4A-B and the Fig. 4 legend); step 6 marker criteria (Table S2 legend, same pointers, and the Methods); step 11 counts (Table S2; cited with Fig. 2H-I); step 19 cut-offs (Table S4; cited with Fig. 5C); step 20 ranking rule and term counts (Table S5; cited with Fig. 6); step 29 cut-offs (Table S6; cited with Fig. 8A); step 31 cut-offs (Table S7; cited with Fig. 8F-G). No parameter had to be moved off the trunk in this pass.
  - Step 27/28, betareg 3.1-4 with `type = "BC"`: the Methods sentence names Fig. 7, Fig. S8 and Fig. S1 together, so the value is attributed to trunk step 25 and to branch steps 27 and 28.
  - Step 32 (new in the review pass): the paired t test of per-library medians is stated only in the Results; it was previously carried as a result (R2) with no step.
  - Bare "(paper)" citations in section B were expanded to the STAR Methods subsection, or Results subsection, that holds the sentence.
  - Steps 16-17 (TF analyses) are classed as a branch although Fig. 4E is a main-figure panel: their output feeds no later step, they rely entirely on resources outside GSE129308, and no summary-level conclusion of the paper rests on them. Their finding is recorded as R14, not as a conclusion.
- Least certain trunk parameters:
  - Step 13: the Seurat version and the fold-change cut-off for the tangle-bearing against tangle-free comparison (Methods: Seurat v4, log2 > 0.2; tables and figures: `avg_logFC` > 0.1).
  - Step 21: the cell QC filters of the three-group dataset (none stated).
  - Step 25: how the AD composition of a donor was formed from its two sorted fractions (not stated; the fractions are sort-enriched, so the choice changes the answer).
  - Table S6 "SUMMARY" sheet, rows labelled Ex5, Ex6 and Ex7: the cell numbers on those rows match, respectively, the bars labelled Ex6, Ex7 and Ex5 in Fig. 7D (for example the row "Ex6 (RORB/PCP4/RPRM)" has 14,194 somas, 4,077 of them AT8+, which is the large tangle-enriched population the figure and text call Ex7). The DE-gene counts on the same rows agree with the per-cluster sheets and with the text's use of Ex7 as one of the five highlighted clusters. Cell numbers for these three subtypes should therefore be matched by marker genes, not by label.
- Supplementary files read: `1-s2.0-S0896627322006006-mmc1.pdf` (as `supplement.md`: legends of Fig. S1-S9, Table S1); `mmc2.xlsx` (Table S2: SUMMARY, Gene Markers, Cell Counts, DGE sheets; thresholds, Bonferroni denominator and overlap counts recomputed); `mmc3.xlsx` (Table S3: sheet names only); `mmc4.xlsx` (Table S4: SUMMARY, sheet layout); `mmc5.xlsx` (Table S5: all sheets; counts recomputed); `mmc6.xlsx` (Table S6: SUMMARY and all cluster sheets; overlap categories recomputed); `mmc7.xlsx` (Table S7: Summary and sheet headers). Main PDF pages 5 and 13 were read as images for Fig. 2I and Fig. 7D.
- Code files read: none; the paper links no code (`code/SOURCES.md`).
- Could not open or resolve:
  - The GEO series record itself was not consulted, so the identity of the 27 deposited libraries (24 expected from the design), their chemistry and whether they are exon- or pre-mRNA-aligned are unresolved.
  - Fig. 8B, 8C and 8D values and the Fig. S4 excluded-donor pairs are not legible in the converted text; the Fig. 8C and 8D quantities were recomputed from Table S6 instead.
  - Significance stars in Fig. 7D were read from a rendered image of the page.
  - Whether the control reference of step 27 has 6 or 7 inhibitory clusters (Fig. S1D legend against Fig. S8B legend and the Results "20 subtypes"), and whether Fig. S3 shows 6 or 7 inhibitory subtypes.
  - No per-series description of the GEO deposit (`data/GSE129308/background.md`, named in `data_readme.md`) exists in the workspace; step 0 rests on the one-line row of `data_readme.md`.
  - The protocols.io soma-isolation protocol (wet-lab) was not fetched.
