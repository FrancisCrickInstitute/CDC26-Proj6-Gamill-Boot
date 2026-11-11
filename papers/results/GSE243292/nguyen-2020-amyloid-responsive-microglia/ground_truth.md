# Ground truth: Nguyen et al. 2020, APOE and TREM2 regulate amyloid-responsive microglia in Alzheimer's disease

Source: Nguyen AT, Wang K, Hu G, et al. (2020) Acta Neuropathologica 140:477–493, DOI 10.1007/s00401-020-02200-3, with the published correction (2023) Acta Neuropathologica 146:661, DOI 10.1007/s00401-023-02620-x, and the corrected supplementary file issued with it. Code: none. The paper links no repository and has no code-availability statement (see `code/SOURCES.md`); everything below comes from the paper text, figure legends and the corrected supplement. Where the 2020 text and the corrected supplement differ, the corrected supplement is followed and the difference is noted.

Accessions: the study's own single-nucleus RNA-seq (15 donors) is GEO GSE243292. One branch step uses an outside dataset, GEO GSE118257 (Jäkel et al. 2019). The immunohistochemistry cohort is not public.

## A. Workflow (decision level)

0. Input — the authors start from raw FASTQ files of 15 single-nucleus libraries (one per donor; GSE243292). The GSE243292 deposit handed to an agent is later than that: an all-nuclei `.h5ad` of 122,606 nuclei × 26,423 genes with raw UMI counts, plus microglia and astrocyte subset objects — state: cell-called, QC-filtered (step 3), restricted to nuclei that received a consensus cell-type label (step 8), not normalised; produced by the authors {trunk}
1. Align reads and count genes, counting intronic as well as exonic reads — Cell Ranger 3.0.2 against GRCh38 with a custom "pre-mRNA" reference — nuclei carry unspliced RNA, so introns are counted `[upstream]` {trunk}
2. Merge the 15 per-sample matrices into one dataset — tool UNSPECIFIED — 146,437 nuclei `[upstream]` {trunk}
3. Quality filter — SCANPY 1.4.2 (tool inferred) — keep nuclei with 200–4,000 detected genes and < 5 % mitochondrial UMIs; drop genes detected in fewer than ten nuclei; the upper gene bound is the only doublet control `[upstream]` {trunk}
4. Normalise to 10,000 counts per nucleus, log-transform, select 2,000 highly variable genes, scale to zero mean and unit variance within each sample — SCANPY 1.4.2 — scaling per sample, not globally {trunk}
5. Cluster all nuclei with simultaneous batch-effect removal, at 15 resolutions — DESC (deep-embedding autoencoder with Louvain initialisation) — batch = sample; resolutions 0.1 to 0.8 in steps of 0.05; no separate integration step {trunk}
6. Check batch mixing by regional Kullback–Leibler divergence in the DESC embedding versus the unintegrated expression space — custom calculation {branch: Fig. S2b,c}
7. Annotate clusters at each resolution into seven cell types from known marker genes — manual {trunk}
8. Consensus annotation across the 15 resolutions; discard nuclei without a consistent label — custom rule — a nucleus keeps a label only if all 15 runs agree (14 of 15 for endothelial cells and oligodendrocyte progenitors) `[upstream]` {trunk}
9. Compare cell-type composition across AT score, *APOE* genotype, *TREM2* genotype and individual samples — descriptive, no test stated {trunk}
10. Re-cluster the 3,982 microglia alone — DESC with 5,000 highly variable genes and a single 128-node encoder layer — resolution 0.8 chosen, giving seven subclusters {trunk}
11. Identify and remove three subclusters that co-express markers of other lineages (oligodendrocyte, astrocyte, excitatory neuron) as contaminants — marker inspection plus higher gene and UMI counts — 2,773 nuclei in four subpopulations remain {trunk}
12. Jointly cluster the microglia with published microglia/macrophage and immune-oligodendroglia nuclei (GSE118257) to test whether the oligodendrocyte-like subcluster is a real hybrid cell type — DESC {branch: Fig. S5e}
13. Differential expression of each reactive subpopulation against the homeostatic subpopulation — SCANPY `rank_genes_groups`, Wilcoxon rank-sum on nuclei — BH-adjusted P < 0.05 and log2 fold change > 0.1 {trunk}
14. Differential expression of each subpopulation against the other three combined — same test and thresholds `[branch-only]` {branch: Fig. S6b}
15. Gene-ontology over-representation of the differentially expressed genes — PANTHER web server, binomial test, FDR < 0.05, Biological Process {branch: Fig. S6a,c}
16. Name the four subpopulations (homeostatic, motile, amyloid-responsive [ARM], dystrophic) from their differentially expressed genes and their association with pathology, and nominate one immunohistochemical marker gene for each — manual {trunk}
17. Compare subpopulation proportions between pathology groups and genotypes — Fisher's exact test on nuclei counts pooled across donors — ARM versus all other microglia; contaminant subclusters excluded from the denominator {trunk}
18. Build metacells per donor — MetaCell — genes expressed in > 5 % of cells; library-size cutoff lowered to 200; metacells of mixed type split into pure-type metacells {branch: Fig. 2c}
19. Build a gene–gene co-expression network for each metacell — cell-specific network (CSN) method of Dai et al., modified — non-expressed genes get no edges; window size set by local standard deviation {branch: Fig. 2c}
20. Select 477 genes by an ANOVA of metacell FPKM expression across the four subpopulations, restrict each metacell network to those genes, vectorise it, and test whether the networks differ between each pair of subpopulations — multivariate change-point test with permutation P value {branch: Table S5}
21. Cluster and order genes on the average network of each subpopulation and draw the flow of gene modules between subpopulations — PisCES, Sankey plots {branch: Fig. 2c}
22. Reconstruct a trajectory and pseudotime over the four subpopulations — Monocle 3 — rooted in the homeostatic subpopulation {trunk}
23. Repeat the trajectory analysis with a second method — PAGA and diffusion pseudotime in SCANPY, ForceAtlas2 layout — root is a random homeostatic nucleus {branch: Fig. S7}
24. Heat map of AD GWAS risk genes across microglial subpopulations and across AT scores — GWAS Catalog gene list, expression filter, Z-scored group means {trunk}
25. Overlap of ARM up-regulated genes with published mouse reactive-microglia signatures — Venn diagram, method UNSPECIFIED `[paper-only]` {branch: Fig. S10}

Tags: `[upstream]` for a step done before the code's input existed, by whoever produced that input; `[code-only]` for a step in the code but not the paper; `[paper-only]` for the reverse; `[supplement-only]` for a step described only in the supplement; `[branch-only]` for a branch split out from a trunk step because its parameters differ. Every line ends with `{trunk}` or `{branch: <terminal figure>}`.

Use of `[paper-only]` here: there is no code, so every step is paper-only in the literal sense and the tag is not repeated on each line. It is kept on step 25 alone to mark that this step has no Methods text at all (Discussion and Fig. S10 legend only).

Use of `[upstream]` here: there is no code, so "input" means the GSE243292 deposit an agent is handed. Steps 1, 2, 3 and the discarding part of step 8 were done by the authors before the deposited objects were written and cannot be redone from the deposit.

Wet-lab work (neuropathological AT scoring, immunohistochemistry of the 48-case cohort, digital image quantification and the linear model on the CD163:amyloid ratio) is not given workflow steps. Its outcome is in section C where a conclusion rests on it.

## B. Full parameter record

### Step 0: Input
- Loaded by: no code available. Paper §Materials and methods, "Quality control": "The raw fastq files were aligned ...".
- Object: paper — raw FASTQ, one 10x Chromium library per donor, 15 donors (GSE243292; whether the reads are in SRA under this series was not established). Deposit handed to an agent — three gzip-compressed `.h5ad` files in GSE243292: all nuclei (122,606 × 26,423, raw integer counts, no normalised layer), a microglia subset and an astrocyte subset (source: `/home/claude/cdc/data_readme.md`, from inspection of the files).
- Already done to it (deposit): alignment and gene counting with introns (authors; paper §Quality control); merge of 15 samples (authors; same section); nucleus and gene QC filter (authors; same section — the deposit's 26,423 genes equal the post-filter gene count); removal of 8,633 nuclei without a consensus cell-type label (authors; paper §Cell type annotation — the deposit's 122,606 nuclei equal the annotated count); per-nucleus fields donor, A/T score, *APOE*, *TREM2*; authors' labels for seven major cell types, seven microglial subclusters (four retained, three contaminant) and astrocyte subtypes.
- Not yet done to it: normalisation, feature selection, scaling, batch handling, clustering, annotation (the authors' labels are present but are their output), all microglial analyses.
- Evidence: dimensions in `data_readme.md` (122,606 × 26,423) match the paper's post-annotation nucleus count and post-QC gene count exactly. The obs column names, and whether donor identifiers follow the corrected sample numbering, were not available: the per-series notes file that `data_readme.md` links to was not supplied. UNSPECIFIED beyond that.
- Note: the astrocyte subset and its subtype labels are not described anywhere in this paper.

### Step 1: Alignment and gene counting `[upstream]`
- Tool: Cell Ranger 3.0.2 (version source: paper §Quality control)
- Figure: none (feeds step 2)
- Path: trunk
- Input: raw FASTQ, 15 libraries (GSE243292 study data; not in the processed deposit)
- Output: per-sample gene × barcode UMI count matrices
- Parameters:
  - reference genome = hg38, GRCh38.p12 (NCBI GCA_000001405.27) (paper §Quality control)
  - reference type = custom "pre-mRNA" reference so that exonic and intronic reads are both counted, built following the 10x Genomics advanced-references instructions (paper §Quality control)
  - gene annotation release = UNSPECIFIED
  - 10x chemistry version = UNSPECIFIED
  - cell-calling settings (expected or forced cell number) = UNSPECIFIED
  - library and sequencer = 10x Genomics Chromium libraries, sequenced on an Illumina HiSeq 2500 "as per manufacturer's instructions" (paper §Single-nucleus RNA sequencing)
  - sequencing depth, read lengths = UNSPECIFIED
- Model / reference: GRCh38.p12 pre-mRNA reference (paper §Quality control)
- Seed: not applicable

### Step 2: Merge samples `[upstream]`
- Tool: UNSPECIFIED (version source: UNSPECIFIED)
- Figure: Fig. S1 (QC violin and scatter plots); Table S2 "before QC"
- Path: trunk
- Input: 15 per-sample count matrices (GSE243292)
- Output: one dataset of 146,437 nuclei; "33,538 (29,435) genes" (the meaning of the bracketed number is not explained) (paper §Quality control)
- Parameters:
  - merge method = UNSPECIFIED
  - batch label = sample ID (paper §Batch effect analysis: "batches (i.e., samples)")
- Seed: not applicable

### Step 3: Quality filter `[upstream]`
- Tool: SCANPY 1.4.2 inferred from the next section; the paper does not name the tool for filtering (version source: paper §Preprocessing)
- Figure: Fig. S1; Table S2 "after QC"
- Path: trunk
- Input: merged 146,437-nucleus matrix (GSE243292)
- Output: 131,239 nuclei × 26,423 genes
- Parameters:
  - detected genes per nucleus = between 200 and 4,000 (paper §Quality control)
  - mitochondrial UMI proportion < 5 % (paper §Quality control)
  - genes expressed in fewer than ten cells removed (paper §Quality control)
  - rationale stated for the upper bound: "nuclei with high RNA content, which are likely to be doublets" (paper §Quality control)
  - dedicated doublet detection = none described
  - ambient RNA correction = none described
  - definition of the mitochondrial gene set = UNSPECIFIED
  - order of the nucleus filter and the gene filter = UNSPECIFIED
  - UMI-count bound = none stated
- Seed: not applicable
- Discrepancy: the 2020 text gives the smallest sample as Sample 11 (5,526 before, 2,838 after QC) and the post-QC median as Sample 4 (10,492). In the corrected Table S2 those values belong to Sample 14 and Sample 3. The correction states that labels 3↔4, 9↔13 and 11↔14 were transposed in Fig. S1, Fig. S2, Table S2 and Table S4; the corrected labels are followed here.

### Step 4: Normalisation, feature selection, scaling
- Tool: SCANPY 1.4.2 (version source: paper §Preprocessing)
- Figure: none (feeds step 5)
- Path: trunk
- Input: 131,239 × 26,423 count matrix (GSE243292; the deposit holds the 122,606-nucleus subset of it)
- Output: scaled expression of 2,000 highly variable genes
- Parameters:
  - `normalize_per_cell(counts_per_cell_after=10000)` (paper §Preprocessing)
  - `log1p` (paper §Preprocessing)
  - `highly_variable_genes(n_top_genes=2000)` (paper §Preprocessing)
  - scaling = zero mean, unit variance, computed "for each sample" separately (paper §Preprocessing)
  - highly-variable-gene flavour, and whether selection used a batch key = UNSPECIFIED
  - clipping value in scaling = UNSPECIFIED
  - regression of covariates = none described
- Seed: not applicable

### Step 5: Clustering of all nuclei with batch-effect removal
- Tool: DESC, version UNSPECIFIED (cited as Li et al. 2020, Nat Commun 11:2338)
- Figure: Fig. 1b (t-SNE by cell type and by sample); Fig. S2a; Fig. S3b,c
- Path: trunk
- Input: output of step 4 (131,239 nuclei, 2,000 genes; GSE243292)
- Output: for each of 15 resolutions, a low-dimensional embedding, cluster assignments, a per-nucleus maximum assignment probability, and a t-SNE
- Parameters:
  - encoder = two hidden layers, 256 nodes then 128 nodes (paper §Clustering)
  - cluster-centre initialisation = Louvain (paper §Clustering)
  - Louvain resolution = 15 values, 0.1 to 0.8 in steps of 0.05 (paper §Clustering)
  - batch = sample; removed "simultaneously during the iterative clustering procedure" on per-sample-scaled input, with no separate correction step (paper §Clustering, §Preprocessing)
  - per-nucleus output used downstream = DESC's maximum cluster-assignment probability; Fig. S2a and Fig. S3c colour the t-SNE by it (multiplied by 1,000 for display in Fig. S2a) (paper §Clustering; Fig. S2 legend)
  - resolutions displayed in Fig. S2a = 0.2, 0.4, 0.6, 0.8, each coloured by cluster, total UMI count, maximum assignment probability and sample (paper §Clustering; Fig. S2 legend)
  - number of neighbours for Louvain, convergence tolerance, batch size, pre-training epochs, activation = UNSPECIFIED
  - t-SNE settings = UNSPECIFIED
  - which resolution's embedding is drawn in Fig. 1b = UNSPECIFIED (the Results speak of "the optimum DESC resolution" without naming it; the Methods describe a consensus over all 15)
- Model / reference: none
- Seed: UNSPECIFIED

### Step 6: Batch-mixing evaluation
- Tool: custom calculation, software UNSPECIFIED
- Figure: Fig. S2b, Fig. S2c
- Path: branch(Fig. S2b,c)
- Input: DESC embeddings from step 5; for comparison, the normalised and scaled 2,000-gene matrix from step 4 (GSE243292)
- Output: distributions of regional KL divergence
- Parameters:
  - KL = Σ_b p_b log(p_b / q_b) over B batches, q_b the overall proportion of cells from batch b, p_b the proportion among the K nearest neighbours of a randomly chosen cell (paper §Batch effect analysis; formula patched by hand in `paper.md`)
  - N (random cells) = 100 (paper §Batch effect analysis)
  - K = 100 for the comparison across the 15 resolutions; K ∈ {100, 200, 300, 400, 500, 1000, 2000, 3000, 4000, 5000} at resolution 0.15 (paper §Batch effect analysis)
  - distance = in the DESC embedding (metric UNSPECIFIED); Euclidean on the 2,000 genes for the unintegrated comparison (paper §Batch effect analysis)
  - logarithm base = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 7: Marker-based annotation at each resolution
- Tool: manual inspection of marker expression (version source: not applicable)
- Figure: Fig. 1c; Fig. S3a,b
- Path: trunk
- Input: clusters from each of the 15 DESC runs (GSE243292)
- Output: one of seven cell-type labels per cluster per resolution
- Parameters:
  - cell types = microglia, endothelial cells, excitatory neurons, inhibitory neurons, astrocytes, oligodendrocytes, oligodendrocyte progenitor cells (paper §Cell type annotation)
  - markers shown (Fig. S3a): microglia *TYROBP*, *CD68*, *CX3CR1*, *APOE*; endothelial *FLT1*; excitatory *SLC17A7*, *GRIN1*, *GRIN2B*; inhibitory *GAD1*, *GAD2*; astrocytes *GFAP*, *ALDH1L1*, *AQP4*, *SLC1A3*, *SLC1A2*; oligodendrocytes *SOX10*, *MBP*, *MOG*, *OLIG1*, *OLIG2*; progenitors *PDGFRA*, *VCAN* (the bracket boundary between the oligodendrocyte and progenitor groups in Fig. S3a puts *PDGFRA* with oligodendrocytes; Fig. S3b does the same)
  - rule for assigning a cluster to a type = UNSPECIFIED (described only as "annotated using known marker genes")
- Model / reference: none (no reference atlas or automated classifier)
- Seed: not applicable

### Step 8: Consensus annotation `[upstream]`
- Tool: custom rule, software UNSPECIFIED
- Figure: Fig. 1b; Fig. S3c; Table S3
- Path: trunk
- Input: 15 labels per nucleus from step 7 (GSE243292)
- Output: 122,606 annotated nuclei; 8,633 nuclei without a label removed. The deposit's all-nuclei object is this output.
- Parameters:
  - a nucleus is labelled if its 15 labels are identical (paper §Cell type annotation)
  - exception: endothelial cells and oligodendrocyte progenitors are labelled if 14 of the 15 labels agree, because both merge with oligodendrocytes at resolution 0.1 (paper §Cell type annotation)
  - unlabelled nuclei are discarded (paper §Cell type annotation)
- Seed: not applicable
- Discrepancy: Results say "seven cell type clusters emerged at the optimum DESC resolution"; Methods say the number of clusters ranged from 8 to 16 and that labels come from the consensus over all resolutions. The counts in Table S3 follow the Methods.

### Step 9: Cell-type composition
- Tool: UNSPECIFIED (descriptive bar plots)
- Figure: Fig. 1d; Fig. S4a–d; Table S3
- Path: trunk
- Input: labels from step 8 with donor AT score and genotype (GSE243292)
- Output: proportions of cell types by AT score, by *APOE*, by *TREM2* and per sample
- Parameters:
  - Fig. 1d grouping = "nonAD" (A−T− and A+T−) versus "AD" (A+T+), showing neurons (excitatory + inhibitory), astrocytes and microglia only (Fig. 1 legend, Results)
  - whether proportions pool nuclei or average per-sample proportions = UNSPECIFIED
  - statistical test = none stated
- Seed: not applicable

### Step 10: Microglia re-clustering
- Tool: DESC, version UNSPECIFIED
- Figure: Fig. 2a; Table S4
- Path: trunk
- Input: the 3,982 nuclei labelled microglia in step 8 (GSE243292)
- Output: seven subclusters at the chosen resolution; t-SNE
- Parameters:
  - highly variable genes = 5,000, "to detect subtle cellular differences" (paper §Identification of microglia subpopulations)
  - encoder = a single 128-node layer (same section)
  - resolutions = 0.1 to 0.8 in steps of 0.05; number of clusters ranged from 2 to 7 (same section)
  - chosen resolution = 0.8, because results "did not change much" above 0.6 (same section)
  - normalisation and scaling of the microglia subset (re-normalised? scaled per sample?) = UNSPECIFIED (step 4 states per-sample scaling for the all-nuclei run; not shown to apply here)
  - batch handling = DESC as in step 5, details UNSPECIFIED
  - t-SNE settings = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 11: Contaminant subclusters identified and removed
- Tool: inspection of marker expression and of gene and UMI counts per subcluster; software UNSPECIFIED
- Figure: Fig. 2a (three side clusters); Fig. S5a–d; Table S4
- Path: trunk
- Input: seven subclusters from step 10 (GSE243292)
- Output: four retained subpopulations (2,773 nuclei); three removed (Oli_microglia 690, Ast_microglia 127, Ex_microglia 392; 1,209 nuclei)
- Parameters:
  - Oli_microglia: enriched for *MBP*, *MOG*, *OLIG1* (paper §Microglia contamination)
  - Ast_microglia: enriched for *GFAP*, *ALDH1L1*, *AQP4*, *SLC1A2* (same section)
  - Ex_microglia: enriched for *SLC17A7*, *GRIN1*, *GRIN2B* (same section)
  - supporting observation: these three subclusters have more expressed genes and more UMIs than the other four (same section; Fig. S5a,b)
  - quantitative criterion for "enriched" = UNSPECIFIED
  - interpretation: two nuclei sequenced together after fusion during homogenisation or library generation, not hybrid cell types (Results); the authors add that they cannot completely rule out that Oli_microglia is genuine (Methods)
- Seed: not applicable

### Step 12: Joint clustering with external immune-oligodendroglia data
- Tool: DESC, version UNSPECIFIED
- Figure: Fig. S5e
- Path: branch(Fig. S5e)
- Input: the study's microglia (GSE243292) plus 428 Microglia_Macrophage and 207 ImOLG cells from Jäkel et al. 2019 (GEO GSE118257: UMI table and cell-type annotation table)
- Output: joint t-SNE and clusters
- Parameters:
  - datasets merged by gene name (paper §Microglia contamination)
  - expression scaled to zero mean and unit variance separately within each dataset (same section)
  - highly variable genes = 5,000; encoder = single 128-node layer (same section)
  - resolutions = 0.6 to 2.0, step UNSPECIFIED; Fig. S5e shows resolution 1.4 (same section)
  - normalisation before scaling = UNSPECIFIED
- Model / reference: GSE118257 annotation labels Microglia_Macrophage and ImOLG
- Seed: UNSPECIFIED

### Step 13: Differential expression against homeostatic microglia
- Tool: SCANPY 1.4.2, `rank_genes_groups` (version source: paper §Differential expression analysis)
- Figure: Fig. 2b (three volcano plots); Data S1 (not supplied)
- Path: trunk
- Input: 2,773 microglial nuclei with the four subpopulation labels (GSE243292)
- Output: gene lists for ARM, motile and dystrophic each versus homeostatic
- Parameters:
  - method = 'wilcoxon' (Wilcoxon rank-sum; unit of observation is the nucleus) (paper §Differential expression analysis)
  - comparisons = ARM vs homeostatic, motile vs homeostatic, dystrophic vs homeostatic (same section)
  - multiple-testing correction = Benjamini–Hochberg (same section)
  - significance = corrected P < 0.05 and log2 fold change > 0.1 (same section); for down-regulated genes the mirrored bound is implied but not written
  - direction of reporting = each reactive subpopulation over homeostatic. The one value quoted the other way round, *CX3CR1* "1.8 log2-fold change over ARM" (Results §Reduced ARM response), is what the ARM-versus-homeostatic comparison gives when read in reverse (a gene down in ARM by 1.8); this reading is an inference, since Data S1 was not supplied
  - expression layer tested (raw counts, log-normalised, scaled) = UNSPECIFIED
  - how log2 fold change is computed = UNSPECIFIED
  - covariates, donor as a blocking factor = none described
  - minimum expression filters = UNSPECIFIED
- Seed: not applicable

### Step 14: Differential expression, one subpopulation against the rest `[branch-only]`
- Tool: SCANPY 1.4.2, `rank_genes_groups` (version source: paper §Differential expression analysis)
- Figure: Fig. S6b (four volcano plots); Data S2 (not supplied). The Results also cite "Data S1–S2" for the homeostatic and dystrophic names and "Fig. S6" for the gene lists from which the immunohistochemical markers were picked, so these lists were consulted in step 16; no parameter differs from step 13 and no published marker value is in the one-versus-rest direction
- Path: branch(Fig. S6b)
- Input: as step 13 (GSE243292)
- Output: gene lists for homeostatic, ARM, motile and dystrophic each versus the other three combined
- Parameters:
  - method, correction and thresholds as step 13 (paper §Differential expression analysis)
  - comparisons = homeostatic, ARM, motile and dystrophic, each against the nuclei of the other three subpopulations combined (same section); the homeostatic subpopulation has a gene list of its own only in this design
  - remaining settings = UNSPECIFIED as in step 13
- Seed: not applicable

### Step 15: Gene-ontology enrichment
- Tool: PANTHER web server (pantherdb.org), statistical over-representation test; version and access date UNSPECIFIED (the cited protocol paper describes PANTHER v.14.0)
- Figure: Fig. S6a (one vs homeostatic), Fig. S6c (one vs rest); Data S3, Data S4 (not supplied)
- Path: branch(Fig. S6a,c)
- Input: significant gene lists from steps 13 and 14, up- and down-regulated genes tested separately (Fig. S6 legend) (GSE243292). Fig. S6a draws ARM versus homeostatic and dystrophic versus homeostatic only (motile versus homeostatic gave no significant term); Fig. S6c draws up and down panels for all four subpopulations, ten terms each
- Output: enriched terms
- Parameters:
  - background = all *Homo sapiens* genes (paper §GO enrichment analysis)
  - test = binomial with FDR correction (same section)
  - ontology = Biological Process (same section); whether the complete or the slim annotation set = UNSPECIFIED
  - significance = FDR-adjusted P < 0.05 (same section)
- Model / reference: Gene Ontology release UNSPECIFIED
- Seed: not applicable
- Discrepancy: the Methods say only the Biological Process ontology was tested. The supplement's two lists of data-file captions disagree with each other and with the Methods: one calls Data S3 "Biological Processes ontology" (one vs homeostatic) and Data S4 "reactome pathways" (one vs rest); the other calls Data S3 "Reactome pathways between ARM and dystrophic vs homeostatic" and Data S4 "Biological Processes ontology" (one vs rest). The terms drawn in Fig. S6 are Biological Process terms. The data files were not supplied, so this cannot be settled.

### Step 16: Naming of subpopulations and marker nomination
- Tool: manual interpretation
- Figure: Fig. 2a,b; markers carried into Fig. 4a–e (immunohistochemistry)
- Path: trunk
- Input: gene lists from steps 13 and 14; per-nucleus AT score and genotype (GSE243292)
- Output: four names and one marker gene each
- Parameters:
  - homeostatic = high *CX3CR1* and association with A−T− tissue (Results)
  - motile = modest number of uniquely up-regulated genes related to cell motility, actin remodelling and extracellular-matrix remodelling (Results)
  - dystrophic = marked *FTL* and *FTH1*, cited as known markers of dystrophic microglia (Streit et al. 2004; Lopes et al. 2008) (Results)
  - ARM = association with A+T− tissue; *CD163* the highest up-regulated gene versus homeostatic and unique to this subpopulation (Results)
  - marker nomination = chosen from significant genes (adjusted P < 0.05) for each subpopulation; markers: *CX3CR1* (homeostatic), *FGD4* (motile), *CD163* (ARM), *FTL* (dystrophic) (Results §Reduced ARM response)
  - gene lists consulted = "a list of statistically significant (adjusted P value < 0.05) DEGs generated for each subcluster (Fig. S6)" (Results §Reduced ARM response); Fig. S6b is the one-versus-rest design (step 14), while the fold changes quoted for *FGD4*, *CD163* and *FTL* are versus homeostatic (step 13). Which design's list drove the choice = UNSPECIFIED
  - criteria for choosing among significant genes = UNSPECIFIED
- Seed: not applicable

### Step 17: Subpopulation proportions by pathology and genotype
- Tool: Fisher's exact test; software UNSPECIFIED
- Figure: Fig. 2d, 2e, 2f; Table S4
- Path: trunk
- Input: counts of nuclei in the four retained subpopulations per sample (corrected Table S4; GSE243292)
- Output: percentages per group; odds ratios, 95 % confidence intervals and P values for ARM
- Parameters:
  - unit = nuclei pooled across the donors of a group; 2 × 2 table of ARM versus the other three subpopulations (reconstructed: pooling the corrected Table S4 reproduces every published percentage and odds ratio)
  - denominator = the four retained subpopulations only (2,773 nuclei); contaminant subclusters excluded (reconstructed from Table S4)
  - Fig. 2d = *TREM2* wild-type cases by AT score: A−T− (n = 2; samples 1, 2), A+T− (n = 4; samples 3–6), A+T+ (n = 5; samples 8, 10, 12, 13, 14); "Fisher's exact test performed for each pair-wise comparison" (Fig. 2 legend)
  - Fig. 2e = *TREM2* wild-type cases by *APOE*, "matched for pathology": E3/E3 n = 2, E3/E4 n = 6 (Fig. 2 legend). Which two E3/E3 cases is not stated; the published 61.2 % is reproduced only by samples 3 and 8 (the two amyloid-positive E3/E3 wild-type cases), with samples 4, 5, 6, 10, 12, 13 as E3/E4 (reconstructed)
  - Fig. 2f = *TREM2* R47H cases (samples 7, 9, 11, 15), plotted by AT score; tested as one group "irrespective of pathologic classification" against *TREM2* wild-type A+T+ cases (Results, Fig. 2 legend)
  - sidedness of the test = UNSPECIFIED
  - odds ratio = sample cross-product ratio (reconstructed; the published values equal ad/bc); confidence-interval method = UNSPECIFIED
  - multiple-testing correction = none described
  - donor-level variation = not modelled
- Seed: not applicable

### Step 18: Metacells
- Tool: MetaCell (Baran et al. 2019), version UNSPECIFIED
- Figure: none directly (feeds steps 19–21; Fig. 2c)
- Path: branch(Fig. 2c)
- Input: expression data with cell-type and microglial-subpopulation labels, processed for each donor separately (GSE243292)
- Output: metacells; for microglia 17 homeostatic, 46 motile, 43 ARM, 20 dystrophic
- Parameters:
  - genes = those with expression rate > 5 % across all cells; 7,066 genes (paper §CSN and MetaCell analysis)
  - library-size cutoff for dropping small cells = 200 (same section)
  - "All other parameters for Metacells were set at default values" (same section; values not given)
  - run per subject "to avoid batch effects" (same section)
  - metacells containing more than one cell type or subtype were divided into pure-type metacells; rule UNSPECIFIED (same section)
  - metacell expression = mean of its cells; expression measured as FPKM "suggested by Dai et al."; how FPKM is derived from UMI counts = UNSPECIFIED
- Seed: UNSPECIFIED
- Discrepancy: the text says there were "approximately 50 cells in each metacell" on average, but 126 microglial metacells from 2,773 microglial nuclei is about 22 per metacell. The figure of 50 may describe metacells of all cell types; the paper does not say.

### Step 19: Cell-specific networks
- Tool: CSN method of Dai et al. 2019 with the authors' modifications; software and version UNSPECIFIED
- Figure: Fig. 2c (heat maps of average networks)
- Path: branch(Fig. 2c)
- Input: metacell expression from step 18 (GSE243292)
- Output: one binary gene–gene network per metacell
- Parameters:
  - non-expressed genes are assigned no edges (paper §CSN and MetaCell analysis)
  - window size set by the local standard deviation instead of a quantile (same section); the multiplier = UNSPECIFIED
  - significance level for calling an edge = UNSPECIFIED
- Seed: not applicable

### Step 20: Test of network differences between subpopulations
- Tool: simplified multivariate change-point test (after Matteson and James 2014); software UNSPECIFIED
- Figure: Table S5
- Path: branch(Table S5)
- Input: vectorised networks from step 19 restricted to 477 genes (GSE243292)
- Output: unadjusted P value for each pair of subpopulations
- Parameters:
  - gene set = 477 genes selected by P value from an ANOVA of FPKM expression across the four subpopulations (paper §CSN heatmaps and Sankey plots; list in Data S5, not supplied); P-value threshold and correction = UNSPECIFIED
  - unit for the ANOVA = metacells (implied: FPKM is defined on metacell expression in step 18, and the Data S5 caption reads "DE gene lists of ARM, Motile, and Dystrophic microglia using MetaCell data and significant ANOVA genes used in CSNs") (supplement, Data S5 caption); the method behind the per-subpopulation "DE gene lists ... using MetaCell data" in Data S5 = UNSPECIFIED (not described in the Methods)
  - each network restricted to the 477 genes and vectorised before testing (paper §CSN and MetaCell analysis: "vectorized CSNs"; §CSN heatmaps and Sankey plots)
  - statistic Q(X, Y; α) = (2/n) Σ_i Σ_j |X_i − Y_j|^α − [k(n−k)/n]·C(k,2)^−1 Σ_{i<i'} |X_i − X_i'|^α − [k(n−k)/n]·C(n−k,2)^−1 Σ_{j<j'} |Y_j − Y_j'|^α, with X_1..X_k the networks of one subpopulation and Y_(k+1)..Y_n those of the other, Euclidean distance (paper Eq. 1; patched by hand in `paper.md` from the PDF page)
  - α = UNSPECIFIED (constrained to (0, 2))
  - P value by permutation; number of permutations = UNSPECIFIED (the smallest reported value, 0.0010, is what 999 permutations would give; inference only)
  - P values are unadjusted; tested "for all subjects" (same section)
- Seed: UNSPECIFIED

### Step 21: Gene modules and their flow between subpopulations
- Tool: PisCES (Liu et al. 2018), version UNSPECIFIED
- Figure: Fig. 2c (Sankey plots between heat maps)
- Path: branch(Fig. 2c)
- Input: average network of each subpopulation over the 477 genes (GSE243292)
- Output: gene clusters per subpopulation, gene order, flows between consecutive subpopulations
- Parameters:
  - clustering = Laplacian smoothing and K-means (paper §CSN heatmaps and Sankey plots); number of clusters and smoothing parameter = UNSPECIFIED
  - order of subpopulations = homeostatic → motile → ARM → dystrophic (Results; Fig. 2c)
  - only flows of more than 12 genes are drawn (Fig. 2 legend)
- Seed: UNSPECIFIED

### Step 22: Trajectory and pseudotime
- Tool: Monocle 3, version UNSPECIFIED (cited with Trapnell et al. 2014, Cao et al. 2019, Qiu et al. 2017)
- Figure: Fig. 3a (UMAP coloured by subpopulation, pseudotime, AT score, *TREM2*, *APOE*)
- Path: trunk
- Input: the 2,773 nuclei of the four subpopulations (GSE243292)
- Output: principal graph, pseudotime per nucleus
- Parameters:
  - `preprocess_cds(num_dim=100, method='PCA')` (paper §Trajectory analysis)
  - `reduce_dimension` with "default parameters (UMAP method was applied)" (same section; values not given)
  - `cluster_cells` with "default parameters" (same section; values not given)
  - `learn_graph`; arguments UNSPECIFIED
  - `order_cells`; root = the homeostatic subpopulation (same section); how the root node was picked = UNSPECIFIED
  - genes used, normalisation, batch alignment between donors = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 23: Second trajectory method
- Tool: SCANPY (`tl.paga`, `tl.dpt`), version presumably 1.4.2 but not restated; ForceAtlas2 layout (Jacomy et al. 2014)
- Figure: Fig. S7a–f
- Path: branch(Fig. S7)
- Input: as step 22 (GSE243292)
- Output: PAGA graph over the four subpopulations; diffusion pseudotime; force-directed layout
- Parameters:
  - k-nearest-neighbour graph, k = 20, on a PCA representation with Euclidean distance (paper §Trajectory analysis)
  - number of principal components = UNSPECIFIED
  - PAGA partitions = the four subpopulations (same section)
  - pseudotime root = a cell picked at random from the homeostatic subpopulation (same section)
  - layout settings = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 24: AD risk-gene heat map
- Tool: UNSPECIFIED
- Figure: Fig. 3b (left: by subpopulation; right: by AT score)
- Path: trunk
- Input: microglial expression (four subpopulations; GSE243292); external gene list
- Output: Z-scored mean expression of 32 genes per group
- Parameters:
  - gene list = 404 genes mapped to AD-associated loci in the NHGRI-EBI GWAS Catalog plus six newly reported genes from Kunkle et al. 2019 (paper §GWAS analysis); trait query, download date and the identity of the six genes = UNSPECIFIED
  - filter = non-zero UMI count in at least 20 % of microglia in at least one subpopulation; 32 genes pass (same section)
  - value = mean expression per group, converted to Z-scores across groups (same section); expression layer = UNSPECIFIED
  - groups = four subpopulations, or three AT scores (same section)
  - statistical test = none
- Model / reference: GWAS Catalog (Buniello et al. 2019); Kunkle et al. 2019
- Seed: not applicable

### Step 25: Overlap with mouse reactive-microglia signatures `[paper-only]`
- Tool: UNSPECIFIED
- Figure: Fig. S10
- Path: branch(Fig. S10)
- Input: ARM up-regulated genes (GSE243292 analysis); published up-regulated gene lists for activated response microglia, disease-associated microglia (stages 1 and 2) and the microglial neurodegenerative phenotype (external publications, not sequencing data handled by the authors)
- Output: Venn diagram of shared genes
- Parameters:
  - source lists, thresholds and mouse-to-human gene mapping = UNSPECIFIED (described only in the Discussion and the Fig. S10 legend; no Methods section)
  - sets compared = up-regulated genes only, four sets: ARM, "Activated Response", DAM (stage 1 and stage 2 together), MGnD (Fig. S10 legend); shared genes are printed with mouse symbols (*Spp1*, *Apoe*, *Tlr2*) (Fig. S10, read from the page image)
  - layout = one four-set diagram plus two pairwise diagrams (Activated Response with DAM; ARM with MGnD) (Fig. S10, read from the page image)
  - note: the Fig. S10 legend pairs "activated response microglia" with Krasemann et al. 2017 and "MGnD" with Sala Frigerio et al. 2019; in those publications the terms are the other way round (extractor's note from general knowledge, not from the paper), so which published list sits behind each circle is uncertain
- Seed: not applicable

## C. Results and conclusions

| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | Nuclei and genes detected before filtering | 146,437 nuclei; "33,538 (29,435) genes"; median 845 genes and 1,211 UMIs per nucleus; per sample 5,526 (Sample 14, corrected) to 13,717 (Sample 8), median 11,084 (Sample 1) | 1, 2 |
| R2 | Nuclei and genes after filtering | 131,239 nuclei × 26,423 genes; per sample 2,838 (Sample 14, corrected) to 13,649 (Sample 8), median 10,492 (Sample 3, corrected). Results give a median of 850 genes and 1,445 transcripts per nucleus | 3 |
| R3 | Number of clusters over the resolution scan (all nuclei) | 8 to 16 clusters across resolutions 0.1–0.8 | 5 |
| R4 | Batch mixing | Median KL divergence 0.23–0.32 across the 15 resolutions (N = 100, K = 100); falls from 0.30 to 0.13 as K rises from 100 to 5,000 at resolution 0.15; in unintegrated expression space 0.85 (K = 100) and 0.29 (K = 5,000). Nuclei from all samples intermix within cell types | 6 |
| R5 | Seven cell types among 122,606 annotated nuclei | Oligodendrocytes 44,182 (36.0 %); excitatory neurons 39,176 (32.0 %); astrocytes 15,683 (12.8 %); inhibitory neurons 12,286 (10.0 %); oligodendrocyte progenitors 6,853 (5.6 %); microglia 3,982 (3.2 %); endothelial 444 (0.4 %). 8,633 nuclei unlabelled and removed. Percentages computed here from Table S3 | 7, 8 |
| R6 | Microglia per sample | 26 (Sample 2) to 688 (Sample 10); Table S3 | 8 |
| R7 | Tissue with tangles has fewer neurons and more reactive glia | Qualitative in the paper (Fig. 1d, Fig. S4). Pooling Table S3 (computed here, not stated by the authors): neurons 48.8 % of nuclei in A−T−/A+T− samples and 35.2 % in A+T+; astrocytes 11.3 % and 14.3 %; microglia 2.9 % and 3.6 % | 9 |
| R8 | Microglia split into seven subclusters at resolution 0.8; 2 to 7 clusters over the scan | Homeostatic 229; motile 1,147; ARM 1,119; dystrophic 278; Oli_microglia 690; Ast_microglia 127; Ex_microglia 392; total 3,982 (corrected Table S4) | 10 |
| R9 | Three subclusters are contaminated by another lineage and are removed | 1,209 of 3,982 nuclei (30.4 %) removed; 2,773 kept. Removed subclusters express oligodendrocyte (*MBP*, *MOG*, *OLIG1*), astrocyte (*GFAP*, *ALDH1L1*, *AQP4*, *SLC1A2*) or excitatory-neuron (*SLC17A7*, *GRIN1*, *GRIN2B*) markers and have more genes and UMIs | 11 |
| R10 | Oligodendrocyte-like subcluster groups with published immune oligodendroglia; the four retained subpopulations group with published microglia/macrophages | Joint clustering at resolution 1.4 with 428 Microglia_Macrophage and 207 ImOLG cells | 12 |
| R11 | Numbers of differentially expressed genes versus homeostatic | Up: ARM 72, motile 34, dystrophic 151. Down: ARM 37, motile 20, dystrophic 22 | 13 |
| R12 | Numbers of differentially expressed genes, one versus rest | Up: homeostatic 28, ARM 87, motile 109, dystrophic 127. Down: 41, 86, 150, 10. Genes labelled on the volcano plots (Fig. S6b, read from the page image at reduced size; spellings not checked against Data S2): homeostatic down *NEAT1*, *SLC26A3*, *FKBP5*, *DPYD*, *SLC1A3*, *APOE*, up *FRMD4A*, *SFMBT2*, *CD83*; ARM up *TMEM163*, *SPP1*, *CD163*, *ACSL1*, down *FRMD4A*, *DOCK4*, *SORL1*, *SYNDIG1*, *HS3ST4*, *SFMBT2*; motile up *FRMD4A*, *HS3ST4*, *DOCK4*, *OXR1*, *LRMDA*, *ARHGAP24*, down *TMEM163*, *TMSB4X*, *SPP1*, *CD14*, *HAMP*; dystrophic up *FTL*, *FTH1*, *TMSB4X*, *RPS6*, *PLEKHA7* | 14 |
| R13 | Homeostatic subpopulation | High *CX3CR1* (1.8 log2 fold change "over ARM", adjusted P 0.001; consistent with the ARM-versus-homeostatic comparison of step 13 read in reverse); associated with A−T− tissue. *TMEM119* and *P2RY12* not significant | 13, 14, 16 |
| R14 | Motile subpopulation | Modest number of unique up-regulated genes, including *ARHGAP15*, *ARHGAP24*, *BMP2K*, *CSGALNACT1*, *FGD4*, *FOXP1*, *N4BP2L2*, *USP39*; *FGD4* 1.1 log2 fold change over homeostatic, adjusted P 0.04 | 13, 16 |
| R15 | ARM and dystrophic subpopulations both over-express pro-inflammatory genes | *C1QA*, *C1QB*, *FCGBP*, *FCGR1A*, *PAG* (as printed), *SKAP2*, *SLC11A1*, *SPP1* | 13 |
| R16 | Dystrophic subpopulation | Marked *FTL* and *FTH1*; *FTL* 3.9 log2 fold change over homeostatic, adjusted P 2.82 × 10^−50 | 13, 16 |
| R17 | ARM subpopulation | *CD163* is the highest up-regulated gene versus homeostatic and unique to ARM: 5.1 log2 fold change, adjusted P 2.48 × 10^−7. *APOE* expression increased and *TREM2* relatively decreased in ARM (Discussion) | 13, 16 |
| R18 | Gene-ontology terms | Dystrophic: mRNA and RNA catabolism, SRP-dependent co-translational protein targeting to membrane, nuclear transcription, translation, transport. ARM, over-represented: responses to stress, oxidation and extracellular stimuli, regulation of immune system processes (oxidative phosphorylation heads Fig. S6a); under-represented: locomotion, cell migration, secretion, localisation. Motile versus homeostatic: no significant terms. One versus rest (Fig. S6c, read from the page image; ten terms per panel): homeostatic up-regulated genes no significant term, down-regulated genes oxidative phosphorylation and ATP-synthesis-coupled electron transport; ARM up oxidative phosphorylation and electron transport, down intracellular signal transduction, regulation of cell motility, locomotion and cell migration; motile up regulation of cell motility, cell migration, locomotion and GTPase activity, down protein targeting to the ER and SRP-dependent co-translational targeting; dystrophic up SRP-dependent co-translational protein targeting to membrane and translational initiation, down-regulated genes no significant term | 15 |
| R19 | Composition in *TREM2* wild-type cases by pathology | ARM: A−T− 7.8 % (16/204); A+T− 77.5 % (745/961); A+T+ 25.7 % (280/1,088). A+T− vs A−T−: OR 40.53, 95 % CI 23.58–73.71, P < 0.0001. A+T+ vs A+T−: OR 0.101, 95 % CI 0.082–0.124, P < 0.0001. Homeostatic predominates in A−T− (85.8 %, computed here); motile is the major population in A+T+ (62.4 %, computed here); dystrophic appears only in A+T− and A+T+ (15.6 % and 8.7 %, computed here). Counts from corrected Table S4 | 17 |
| R20 | Composition in *TREM2* wild-type cases by *APOE* | ARM 61.2 % in E3/E3 (408/666 = 61.26 %; the paper's figure is truncated, not rounded) versus 45.5 % in E3/E4 (607/1,334); OR 0.528, 95 % CI 0.435–0.641, P < 0.0001 | 17 |
| R21 | Composition in *TREM2* R47H cases | ARM 15.0 % (78/520) versus 25.7 % in wild-type A+T+ cases; OR 0.509, 95 % CI 0.381–0.676, P < 0.0001. Motile is 77.5 % of R47H microglia (computed here) | 17 |
| R22 | Co-expression networks differ between every pair of subpopulations | 7,066 genes pass the 5 % expression-rate filter; 477 genes selected by ANOVA. Metacells: homeostatic 17, motile 46, ARM 43, dystrophic 20; "approximately 50" cells per metacell as stated (see step 18 Discrepancy). Unadjusted P: homeostatic–motile 0.0010; homeostatic–ARM 0.0010; homeostatic–dystrophic 0.0090; motile–ARM 0.0050; motile–dystrophic 0.0010; ARM–dystrophic 0.0010 (Table S5). The authors read homeostatic–dystrophic and motile–ARM as the least different pairs | 18–21 |
| R23 | Trajectory is branched | Main branch leaves the homeostatic subpopulation and diverges to motile or to ARM; dystrophic lies at the end of the ARM branch. Motile branch associates with A+T+, *TREM2* R47H and *APOE* E4; ARM/dystrophic branch with A+T−, wild-type *TREM2* and *APOE* E3 | 22 |
| R24 | Second method agrees | PAGA and diffusion pseudotime show similar branches and associations | 23 |
| R25 | AD risk genes are expressed in subpopulation-specific patterns | 32 genes pass the filter. ARM shows the largest fold changes for *BIN1*, *CELF1* and *MS4A6A*. Genes on the heat map (read from Fig. 3b): *CELF1*, *MS4A6A*, *BIN1*, *ZNF292*, *WWOX*, *SORL1*, *RIN3*, *PICALM*, *MTHFD1L*, *MAN2A1*, *MEF2C-AS1*, *GAB2*, *ITSN2*, *ADAM10*, *SUCLG2*, *HLA-DRA*, *AMBRA1*, *TREM2*, *APOC1*, *APOE*, *PTPRJ*, *KANSL1*, *AP003086.2*, *RBFOX1*, *CLU*, *PHF14*, *FRMD4A*, *MEF2C*, *INPP5D*, *CNTNAP2*, *BCAS3*, *HLA-DRB1* | 24 |
| R26 | Little overlap with mouse signatures | Only *SPP1* is shared by ARM and all three mouse signatures; ARM shares *APOE*, *SPP1* and *TLR2* with MGnD. Also on Fig. S10 (read from the page image): ARM and DAM share *Apoe* and *Spp1*; ARM and Activated Response share *Spp1* only; Activated Response and DAM share *Clec7a*, *Cst7*, *Ctsb*, *Ctsd*, *Itgax* and *Spp1*; *Clec7a* and *Itgax* are common to the three mouse sets but absent from ARM | 25 |
| C1 | Human cortical microglia form four transcriptionally distinct subpopulations (homeostatic, motile, ARM, dystrophic) whose abundance tracks local pathology | R8, R11–R17, R19, R22 | 10–17, 18–21 |
| C2 | ARM, marked by *CD163*, are the microglial response to amyloid: abundant where amyloid is present without tangles, scarce in tissue without pathology | R17, R19. Supported by immunohistochemistry: CD163-positive microglia cluster on beta-amyloid plaques; in A−T− tissue CD163 stains only perivascular macrophages | 13, 16, 17 |
| C3 | *APOE* E4 and *TREM2* R47H are each associated with fewer ARM | R20, R21. Supported by immunohistochemistry in 48 cases: CD163:amyloid area ratio is lower with R47H (estimate −0.0977, P 3.70 × 10^−9), with E3/E4 (−0.0615, P 0.0001) and with E4/E4 (−0.1025, P 1.49 × 10^−7) in a linear model with sex and age (neither significant) | 17 |
| C4 | Neurofibrillary tangle pathology is associated with a shift from ARM to motile microglia | R19, R21, R23 | 17, 22 |
| C5 | Reactive microglial states in human brain branch from the homeostatic state instead of following one sequence; the authors contrast this with the sequential two-stage model in mouse | R23, R24 | 22, 23 |
| C6 | Microglial subclusters that carry another lineage's markers are technical artefacts of two nuclei captured together, not hybrid cell types (with the stated reservation for the oligodendrocyte-like subcluster) | R9, R10 | 11, 12 |
| C7 | By gene and ontology content, ARM look like stationary sensors of the environment primed for an immune response | R17, R18 | 13, 15 |
| C8 | AD risk genes are up-regulated in discrete, often non-overlapping microglial subpopulations and pathology groups | R25 | 24 |
| C9 | Tissue with tangles shows neuronal loss with expansion of reactive glia | R7 | 9 |
| C10 | Human ARM are conceptually similar to mouse plaque-associated microglia but share few genes with them | R26 | 25 |

## D. Provenance

- PDF pages for methods: `s00401-020-02200-3.pdf` pp. 2–7 (journal pp. 478–483) for Materials and methods; pp. 7–13 for Results and figure legends; `s00401-023-02620-x.pdf` p. 1 for the correction; `401_2023_2620_MOESM1_ESM.pdf` pp. 3–23 for Figs. S1–S10 and Tables S1–S6 (corrected versions).
- Traceability: the computational methods are all in the main text; there are no "(Methods)" or Supplementary Note pointers to resolve. Classification decisions:
  - Steps 18–21 (metacells, networks, change-point test, gene-module flows): end in a main-figure panel (Fig. 2c) but are introduced as "To further validate these microglial subclusters" and feed no later step, so they are classed as branches and their parameters are attributed to no trunk step.
  - Step 14 (one versus rest): split from step 13 as `[branch-only]`. The thresholds are stated once for both designs; the published marker fold changes for *FGD4*, *CD163* and *FTL* are "over homeostatic" and so come from step 13. The *CX3CR1* value is given "over ARM"; neither design is written in that direction, but ARM versus homeostatic (step 13) read in reverse gives exactly this contrast, so it is attributed to step 13 by inference (reviewer's reading; Data S1 not available to confirm). The Results cite "Data S1–S2" and "Fig. S6" when naming subpopulations and picking markers, so step 14's lists were looked at in step 16; because steps 13 and 14 share every stated parameter, nothing is moved between them.
  - Step 10, normalisation and scaling of the microglia subset: UNSPECIFIED. Step 4's per-sample scaling and 2,000 genes are stated for the all-nuclei run only and are not carried over.
  - Step 12, joint run with GSE118257: its 5,000 genes and single 128-node layer equal step 10's by statement, but its resolution range (0.6–2.0) and per-dataset scaling are the branch's own and are not attributed to step 10.
  - Step 17, grouping for Fig. 2e and the test design: not stated in words; reconstructed by arithmetic from the corrected Table S4 and marked "reconstructed" in the block.
  - Supplement-sourced values on trunk steps, each checked for a pointer from the trunk panel's own sentence or legend (reviewer pass): step 5, Fig. S2 (Results: "After serial clustering at various resolution parameters (Fig. S2)"); step 7, the Fig. S3a marker list (Results: "Fig. 1c, Fig. S3, and Table S3"); step 8, Table S3 (Fig. 1 legend: "Table S2 and S3"); step 9, Fig. S4 (Results: "Fig. 1d and Fig. S4"); step 11, Fig. S5 (Results: "(Fig. S5)" in the sentence on Fig. 2a's side clusters); step 17, Table S4 and Table S1 (Results: "Fig. 2a and Table S4"; "Table S1"). All are pointed at; no parameter was moved off the trunk.
  - Steps 18–21, alternative reading: the skill's definition makes a step trunk if it ends in a main-figure panel that a section-C conclusion rests on, and C1 lists R22. The branch classification above rests on the paper's "To further validate" and on the fact that no later step uses the output. Left as a branch; a marker who prefers the literal definition should treat steps 18, 19 and 21 as trunk. No parameter attribution changes either way, because these steps share no parameter with a trunk step.
  - Step 3, tool: SCANPY is named for normalisation and for differential expression, not for filtering; recorded as inferred.
- Least certain trunk parameters: (1) step 17, the two E3/E3 cases behind Fig. 2e and the software and confidence-interval method of the Fisher tests; (2) step 13, the expression layer the Wilcoxon test ran on and how log2 fold change was computed (values as large as 5.1 depend on it); (3) step 10, how the microglia subset was normalised and scaled before re-clustering, and the seed; (4) steps 5 and 8, which embedding Fig. 1b shows, given the Results' "optimum resolution" against the Methods' consensus rule.
- Supplementary files read: `supplement.md` (conversion of `401_2023_2620_MOESM1_ESM.pdf`, the corrected supplement) and the PDF pages themselves for Figs. S1–S7 and S10 (the reviewer pass re-read Fig. S6 and Fig. S10 from page images for the entries added to R12, R18 and R26). No supplementary data tables were supplied (`supp_files_index.md` is empty).
- Code files read: none; the paper links no code (`code/SOURCES.md`).
- Could not open or resolve: Data S1–S5 (gene lists, ontology terms, the 477 ANOVA genes) were not supplied; the original 2020 supplementary file was not supplied, so the pre-correction tables could not be compared line by line; the GEO record text for GSE243292 and the per-series notes file linked from `data_readme.md` were not available, so obs column names, the file names of the three objects and the donor numbering inside the deposit are unverified; GSE118257 was not downloaded (by instruction).
