# Ground truth: Molecular signatures of resilience in neocortical layer 4 neurons in Alzheimer's disease

Source: Dharshini SAP, Sanz-Ros J, Pan J, Tang W, Vallejo K, Liu YC, Otero-Garcia M, Cobos I. Molecular signatures of resilience to Alzheimer's disease in neocortical layer 4 neurons. Nature Communications 17:2223 (2026). DOI 10.1038/s41467-026-68920-4. Code: Zenodo DOI 10.5281/zenodo.18113528 (a snapshot of an unnamed GitHub repository) — not obtained: zenodo.org was refused by the session's egress policy and the paper gives no GitHub URL. Every entry below comes from the paper text, the Supplementary Information and the Supplementary Data workbooks; nothing comes from code.

## A. Workflow (decision level)

0. Input — paper: paired-end FASTQ reads from 243 snRNA-seq libraries (184 Drop-seq, 14 10x v2, 45 10x v3) from 46 donors, BA9/BA7/BA17, two FANS fractions per sample (GSE263468; 8 libraries first published under GSE129308 and GSE181715) — raw, produced by the authors. Benchmark agent: the GSE263468 processed `.h5ad`, 424,528 nuclei × 61,541 genes, which is the authors' post-QC object (steps 1–4 and the removals of step 7 already applied) and carries the authors' labels {trunk}
1. Quantify reads — kb-python (kallisto|bustools) 0.26.0, "lamanno" workflow, GRCh38 Ensembl 105 pre-mRNA index — spliced and unspliced matrices; downstream analysis uses the unspliced counts `[upstream]` {trunk}
2. Remove empty droplets — DropletUtils — per-sample knee/inflection inspection, FDR < 0.05; then drop nuclei with < 200 genes `[upstream]` {trunk}
3. Flag doublets — DoubletFinder ("version 4.2") — doublets labelled but kept through integration, removed later as whole clusters `[upstream]` {trunk}
4. Normalise, select HVGs, reduce, cluster — Scanpy — HVG dispersion threshold 0.5, 50 PCs, 15 neighbours, Leiden with correlation distance {trunk}
5. Integrate — Harmony — batch keys profiling assay (Drop-seq / 10x v2 / 10x v3) and brain region; accepted on silhouette ≥ 0.8 and visual UMAP inspection; neighbours and Leiden recomputed {trunk}
6. Annotate major cell types — Wilcoxon cluster markers (padj < 0.05) and canonical markers (SLC17A7, GAD1, AQP4/GFAP/FGFR3, CSF1R/CX3CR1/CD163, PLP1/MOG, PDGFRA/CSPG4, CLDN5/FLT1, NOTCH3, CYP1B1/COL15A1) {trunk}
7. Final QC on the integrated object — minimum-gene cutoff tuned over 200–500 and set at 300; remove 3 doublet-rich clusters (17,442 nuclei) and nuclei with > 5 % mitochondrial reads (1,778) → 424,528 nuclei (362,224 neuronal) `[upstream]` {trunk}
8. Subcluster excitatory and inhibitory neurons — Scanpy Leiden in the integrated PC space — 30 PCs, resolution 1.0, cluster reliability by silhouette ≥ 0.8 and WCSS; merge two indistinguishable Ex clusters, drop two mixed In clusters (207 nuclei) → 18 Ex, 19 In {trunk}
9. Rank markers, name clusters, build gene sets — Wilcoxon rank-sum — pts > 0.2, pts_rest < 0.1, pts/pts_rest > 3, logFC > 1.5, padj < 0.05 (relaxed for Ex1, Ex2, Ex5); names = subclass marker + 1–3 top markers; 7–10-gene sets per subtype {trunk}
10. Assign layers to excitatory subtypes — BICCN subclass correspondence (L2/3 IT … L6b), supported by Xenium/Visium mapping — Ex1–4 L2/3, Ex5–7 L4, Ex8–11/14/15 L5, Ex12/13/16–18 L6 {trunk}
11. Glial states — Scanpy subclustering — 10 PCs; resolution 0.3 astrocytes, 0.2 microglia and oligodendrocytes, 0.1 others; markers pts > 0.2, pts_rest < 0.1, ratio > 2.5, logFC > 1.0 → 4 astrocyte, 4 microglia, 2 oligodendrocyte states {branch: Fig. 1k}
12. Regional composition description — per-region fractions of major types and subtypes {trunk}
13. Cosine-distance comparison with SEA-AD DLPFC — 3,000 HVGs, top 10 markers per cluster, cosine distance of cluster mean expression {branch: Fig. 1j; Supp. Fig. 6g}
14. Label prediction in external data sets — scANVI (scvi-tools "1.0") trained on the 18 Ex / 19 In labels; batch key assay × region; 0.99 probability threshold `[branch-only]` {branch: Fig. 3k,l; Supp. Figs 2, 3, 6}
15. Neuronal composition by pathology group — scCODA 0.1.9 — per donor, per region (BA9, BA17), counts of each subtype; formula ~ disease group + sex + APOE + assay + age; automatic reference selection; credible effect at PIP > 0.95 and |log2FC| > 0.1 {trunk}
16. Same, by GLMM — glmmTMB 1.1.11 — per-subtype beta regression (logit link) of donor-level fraction on disease group (reference low) + assay + age + sex + APOE, donor random intercept; subtypes in < 3 donors excluded; FDR {trunk}
17. Loss-only scCODA stress test — HalfNormal prior with β ≤ 0, neurons only, n_genes > 500, smaller HMC step size `[supplement-only]` {branch: Supp. Data 5 *_neuron sheets}
18. Robustness with BICCN subclass labels on nuclei with ≥ 500 genes — scCODA and GLMM as steps 15–16 `[branch-only]` {branch: Supp. Fig. 7}
19. Rescue of filtered low-gene neuronal nuclei (200–300 genes, 62,498) — scANVI prediction with the authors' data as reference, 0.99 probability → 48,849 added; composition re-examined `[branch-only]` {branch: Supp. Fig. 8}
20. Per-subtype DE, mixed model — MAST 1.24.1 zlm with lme4 1.1-34 (method = "glmer") — per Ex subtype × region × stage; early = intermediate vs low, late = high vs intermediate; ~ condition + (1|donor) + cngeneson + Assay + Age + Sex + RIN + total_counts; keep pct > 20 % in one group, |logFC| > 0.1, FDR < 0.05 {trunk}
21. Bootstrap DE — MAST/lme4 as step 20 on 50 % random subsamples of nuclei, 100 iterations; keep genes significant in the same direction in ≥ 20/100 {trunk}
22. Pseudobulk DE — pyDESeq2 0.3.5 — donor-level aggregated raw counts per subtype × region; genes in ≥ 20 nuclei; BH padj < 0.05 {trunk}
23. Co-expression networks — hdWGCNA 0.2.23 — per Ex subtype and region; metacells k = 25, min 50 cells, group.by Author_Annotation; Harmony on metacells; module robustness by 5,000 bootstraps; top 50 genes per module by kME {trunk}
24. High-confidence DE set — significant in the mixed model AND in at least one of bootstrap, pseudobulk or hdWGCNA top-50 → 986 genes; UpSet of the four region × stage conditions per subtype; 54 genes common to all four {trunk}
25. Functional enrichment of high-confidence genes — Enrichr (GSEApy 1.0.6) with GTEx-brain/SynGO backgrounds (padj < 0.05, ≥ 3 genes) and Metascape (min overlap 5, p < 0.01, min enrichment 2.5); top 50 terms, direction z-score heatmaps {trunk}
26. Vulnerable (Ex2, L2/3 IT) vs resilient (Ex5, L4 IT) comparison — high-confidence genes DE in ≥ 2 of the 4 conditions; biological-function network (nodes ≥ 5 connections) {trunk}
27. Module enrichment for Ex2 and Ex5 — g:Profiler on top-50 kME genes per module, GO MF and BP, term size 10–1000, padj < 0.05; Cytoscape network; candidate resilient modules = modules upregulated early {trunk}
28. KCNIP4 expression across groups — MAST mixed model with assay, sex, RIN, total counts (fixed) and donor (random) — per cell type and pathology group {trunk}
29. DE on BICCN subclasses, nuclei ≥ 500 genes — steps 20–24 repeated → 962 high-confidence genes, 460 shared with step 24, 35 common to all four conditions `[branch-only]` {branch: Supp. Fig. 10}
30. Xenium processing and label transfer — Xenium Ranger 3.1, squidpy 1.2.3; ensemble of four major-type annotators; ingest from snRNA-seq (15 PCs, k = 20) — data at Zenodo 16703438, not in GSE263468 {branch: Figs 2, 3d–f}
31. Visium mapping — Space Ranger; Stereoscope (scvi-tools) trained on snRNA-seq unspliced layer, labels_key Author_Annotation, 200 / 2,000 epochs — data not deposited {branch: Supp. Fig. 4}
32. Cross-region similarity of L4 clusters — Pearson correlation of gene expression between Ex5, Ex6 and Ex7 in BA9, BA7 and BA17 `[supplement-only]` {branch: Supp. Fig. 6a}
33. Conservation of Ex5 markers in mouse neocortex — expression of the six top Ex5 markers plotted on UMAPs of a public mouse neocortex snRNA-seq data set (ref. 28; external, not in GSE263468) `[paper-only]` {branch: Fig. 3c}

Tags: `[upstream]` here means done by the authors before the deposited GSE263468 object existed; the agent under test starts downstream of these steps. `[branch-only]` marks branches whose parameters differ from the trunk. `[supplement-only]` marks a step described only in the Supplementary Information; `[paper-only]` here marks a step shown in a main-text figure with no Methods description (no code exists to compare). No `[code-only]` steps exist because no code was obtained.

## B. Full parameter record

### Step 0: Input
- Loaded by: no code available. Paper §"Preprocessing, quality control, and integration of snRNAseq data": the pipeline starts from paired-end raw reads.
- Object (paper): FASTQ per library, 243 libraries, 37 sequencing batches. Object (benchmark agent): one `.h5ad`, 424,528 × 61,541, integer counts plus normalised matrix, per-nucleus donor/region/Braak/amyloid/APOE/age/sex/race/PMI/RIN/sort/assay metadata and authors' labels (7 major types, ~51 subtypes and states) (`/home/claude/cdc/data_readme.md`, row GSE263468).
- Already done to the deposited object: quantification (step 1), empty-droplet removal (step 2), doublet flagging and removal of doublet clusters (steps 3, 7), 300-gene minimum and > 5 % mitochondrial removal (step 7), annotation (steps 6, 8–11). Evidence: the nucleus count, 424,528, equals the paper's post-QC total (paper Results §1 and Methods).
- Not yet done (for the agent): anything downstream of the annotation; the agent must re-derive annotation because the deposited labels are excluded.
- 61,541 gene features is consistent with an Ensembl 105 gene-level annotation including non-coding genes, matching the paper's GRCh38/Ensembl 105 index; whether the deposited counts are the unspliced matrix the paper analysed, or total counts, is UNSPECIFIED.
- Discrepancy: Methods says 665,407 nuclei after empty-droplet removal; Results and Fig. 1a say 655,407 nuclei profiled.
- Seed: not applicable (input description)

### Step 1: Read quantification `[upstream]`
- Tool: kb-python (kallisto | bustools) 0.26.0 (version source: paper §Preprocessing)
- Figure: none (feeds step 2)
- Path: trunk
- Input: paired-end FASTQ (Drop-seq and 10x)
- Output: per-sample spliced, unspliced and total (merged) count matrices
- Parameters:
  - workflow = "lamanno" (separate spliced/unspliced) (paper §Preprocessing)
  - matrix used downstream = unspliced counts, "for QC, integration, cell type annotations, and differential gene expression" (paper §Preprocessing)
  - barcode whitelist / technology strings for Drop-seq and 10x v2/v3 = UNSPECIFIED
- Model / reference: GRCh38, Ensembl 105, pre-mRNA index (paper §Preprocessing)
- Seed: not applicable

### Step 2: Empty-droplet removal and minimum-gene filter `[upstream]`
- Tool: DropletUtils, version UNSPECIFIED
- Figure: Supp. Data 2 (per-sample knee and inflection points)
- Path: trunk
- Input: per-sample count matrices
- Output: 665,407 (Methods) / 655,407 (Results) nuclei; after < 200-gene filter 549,074
- Parameters:
  - method = comparison with ambient RNA profile (emptyDrops-type test) (paper)
  - FDR threshold = 0.05 ("nuclei with an FDR < 0.05 were removed", as written; presumably barcodes not significantly different from ambient were removed) (paper)
  - lower/ambient bound = per-sample knee and inflection points, values in Supp. Data 2 (paper; Supp. Data 2)
  - minimum genes per nucleus = 200 (paper)
  - niters, retain = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 3: Doublet flagging `[upstream]`
- Tool: DoubletFinder, "version 4.2" as stated (DoubletFinder releases are numbered 2.x; the number may refer to something else) (paper §Preprocessing)
- Figure: Supp. Data 2
- Path: trunk
- Input: per-sample matrices after step 2
- Output: doublet labels; mean doublet rate 2.85 % (10x v2), 1.74 % (10x v3), 0.003 % (Drop-seq)
- Parameters:
  - handling = labelled and retained through integration; doublet-dominated clusters removed after clustering (step 7) (paper)
  - expected doublet rate, pN, pK, PCs = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 4: Normalisation, HVGs, PCA, neighbours, clustering
- Tool: Scanpy, version UNSPECIFIED (the paper's "version 3.9.1" is a Python version) (paper §Preprocessing)
- Figure: none (feeds steps 5–6)
- Path: trunk
- Input: 549,074 nuclei, unspliced counts
- Output: PCA, kNN graph, Leiden clusters
- Parameters:
  - normalisation = "normalization and scaling"; target sum and log transform UNSPECIFIED
  - HVG = "default parameters and a dispersion threshold of 0.5" (paper); flavour, min_mean, max_mean, n_top_genes UNSPECIFIED
  - n PCs = 50 (paper)
  - n_neighbors = 15 (paper)
  - clustering = Leiden; distance metric = correlation (paper)
  - Leiden resolution (whole data) = UNSPECIFIED
  - regression of covariates before scaling = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 5: Integration
- Tool: Harmony, "v1.2.2769" as stated (paper §Preprocessing)
- Figure: Fig. 1b–d; Supp. Fig. 1c,d
- Path: trunk
- Input: 50-PC embedding from step 4
- Output: corrected PC space; neighbours and Leiden recomputed
- Parameters:
  - batch variables = profiling assay (Drop-seq, 10x v2, 10x v3) and brain region (BA9, BA7, BA17) (paper)
  - selection criterion = silhouette score ≥ 0.8 plus visual inspection of UMAPs coloured by assay, sequencing batch, donor, region, stage, sex and UMI abundance (paper)
  - theta, lambda, max iterations = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 6: Major cell-type annotation
- Tool: Scanpy rank_genes_groups (Wilcoxon rank-sum), version UNSPECIFIED
- Figure: Fig. 1c,e; Supp. Fig. 1a,b
- Path: trunk
- Input: integrated clusters
- Output: excitatory, inhibitory, astrocyte, microglia, oligodendrocyte, OPC, vascular labels
- Parameters:
  - marker test = Wilcoxon rank-sum, padj < 0.05 (paper)
  - marker genes: SLC17A7 (Ex); GAD1 (In); FGFR3, AQP4, GFAP (astrocyte); CSF1R, CX3CR1, CD163 (microglia); PLP1, MOG (oligodendrocyte); PDGFRA, CSPG4 (OPC); CLDN5, FLT1 (endothelial); NOTCH3 (pericyte); CYP1B1, COL15A1 (VLMC) (paper §Major cell type)
- Seed: UNSPECIFIED

### Step 7: Final QC on the integrated object `[upstream]`
- Tool: Scanpy, version UNSPECIFIED
- Figure: Supp. Fig. 1; Supp. Data 2
- Path: trunk
- Input: 549,074 integrated nuclei
- Output: 424,528 nuclei (362,224 neuronal: 282,930 Ex, 79,294 In; 62,304 non-neuronal: astrocytes 14,691, microglia 5,071, OPCs 5,770, oligodendrocytes 36,589, vascular 183)
- Parameters:
  - minimum genes = 300, chosen after testing 200–500; criteria: every cluster contains nuclei from every donor and no cluster consists only of low-UMI nuclei (paper)
  - doublet clusters removed = 3 clusters, 17,442 nuclei (paper)
  - mitochondrial fraction maximum = 5 % (1,778 nuclei removed) (paper)
  - maximum genes / UMIs = UNSPECIFIED (none stated)
- Discrepancy: 549,074 − 17,442 − 1,778 = 529,854, so the 300-gene cutoff removed about 105,000 nuclei; the paper gives no separate count. Results §"Relative preservation" says 62,498 neuronal nuclei had 200–300 genes.
- Seed: not applicable (deterministic)

### Step 8: Neuronal subclustering
- Tool: Scanpy (Leiden), version UNSPECIFIED
- Figure: Fig. 1f,g; Supp. Figs 2a, 3a,b
- Path: trunk
- Input: excitatory subset (282,930) and inhibitory subset (79,294) in the integrated PC space
- Output: 18 Ex and 19 In clusters
- Parameters:
  - PCs = first 30 (paper)
  - resolution = 1.0 for both subsets (paper)
  - reliability = silhouette ≥ 0.8 and WCSS (paper); how WCSS was thresholded UNSPECIFIED
  - n_neighbors for subclustering = UNSPECIFIED (15 stated only for the whole-data graph)
  - post-processing = merged two Ex clusters lacking distinguishing markers; discarded two small In clusters (207 nuclei) with mixed markers (paper)
  - UMAP min_dist = 0.6, spread = 1.4 (paper)
  - marker ranking during subclustering = Wilcoxon, min expression fraction 0.2 (in cluster or rest), logFC > 0.5, padj < 0.05 (paper)
- Seed: UNSPECIFIED

### Step 9: Top markers, naming and gene sets
- Tool: Scanpy rank_genes_groups (Wilcoxon), version UNSPECIFIED
- Figure: Fig. 1f–j; Fig. 3a,b; Supp. Figs 2a, 3a; Supp. Data 3
- Path: trunk
- Input: 18 Ex / 19 In clusters
- Output: named clusters and 7–10-gene sets per subtype (Supp. Data 3)
- Parameters:
  - top-marker filter: pts > 0.2; pts_rest < 0.1; pts/pts_rest > 3; logFC > 1.5; padj < 0.05 (paper)
  - for Ex1, Ex2 and Ex5: pts_rest < 0.2 and ratio > 2 (paper; Supp. Data 3 Content sheet)
  - naming = canonical subclass marker (CUX2, RORB, THEMIS, FEZF2; LHX6, ADARB2, and PVALB/SST/VIP/LAMP5) followed by 1–3 top markers (paper)
  - gene-set size = 7–10 genes per subtype, chosen from the top markers (paper); selection rule beyond that UNSPECIFIED
- Final names (Fig. 1j): Ex1 CUX2-SERPINE2-LAMP5; Ex2 CUX2-RORB-GLIS3-LRRC2; Ex3 CUX2-RORB-GLIS3-SV2C; Ex4 CUX2-RORB-COL5A2-CLMN; Ex5 RORB-CUX2-EYA4-LAMA3; Ex6 RORB-MME; Ex7 RORB-GABRG1; Ex8 RORB-TLL1-TMTC4; Ex9 RORB-TLL1-PCP4-MID1; Ex10 RORB-TLL1-PCP4-TYR; Ex11 RORB-ADGRL4; Ex12 THEMIS-PRRX1; Ex13 THEMIS-POSTN; Ex14 FEZF2-HTR2C; Ex15 FEZF2-ADRA1A; Ex16 FEZF2-SYT6; Ex17 FEZF2-ZFHX3-SEMA3D; Ex18 FEZF2-ZFHX3-SCUBE1; In1 LHX6-PVALB-CLMN; In2 LHX6-PVALB-MEPE; In3 LHX6-PVALB-COL15A1; In4 LHX6-SST-MSR1; In5 LHX6-SST-SPON1; In6 LHX6-SST-SLC9A2; In7 LHX6-SST-B3GAT2; In8 LHX6-SST-SEL1L3; In9 LHX6-SST-NPY; In10 ADARB2-LAMP5-KIT; In11 LHX6-ADARB2-LAMP5-HCRTR2; In12 ADARB2-LAMP5-NDNF; In13 ADARB2-SYT6; In14 ADARB2-SEMA3C; In15 ADARB2-VIP-DACH2; In16 ADARB2-VIP-TAC3-NRP1; In17 ADARB2-VIP-ABI3BP; In18 ADARB2-VIP-EXPH5; In19 ADARB2-CALB2-SCML4.
- Seed: not applicable (deterministic)

### Step 10: Layer assignment of excitatory subtypes
- Tool: correspondence to BICCN excitatory subclasses; method of assigning the "reference annotations at cell subclass level" to nuclei UNSPECIFIED (the paper does not say whether by label transfer, marker scoring or cluster mapping)
- Figure: Fig. 2c–f; Supp. Fig. 4d
- Path: trunk (the L4 grouping Ex5–Ex7 frames every later step)
- Input: Excitatory subtypes Ex1–Ex18 from step 9
- Output: Ex1–4 L2/3 IT; Ex5–7 L4 IT; Ex8–11 L5 IT; Ex12 L6 IT; Ex13 L6 IT Car3; Ex14 L5/6 NP; Ex15 L5 ET; Ex16 L6 CT; Ex17–18 L6b (Fig. 2c legend; Fig. 2f)
- Parameters: UNSPECIFIED. The layer assignment is supported by Xenium (step 30) and Visium (step 31) data that are not in GSE263468.
- Seed: not applicable (deterministic)

### Step 11: Glial states
- Tool: Scanpy, version UNSPECIFIED
- Figure: Fig. 1k; Supp. Data 3 (Glial_state_markers)
- Path: branch(Fig. 1k)
- Input: astrocytes 14,691; microglia 5,071; oligodendrocytes 36,589; OPCs 5,770; vascular 183
- Output: 4 astrocyte states (SLC1A2-WIF1 homeostatic; SLC1A2-SMTN; GFAP-CHI3L1-OSMR reactive; GFAP-AQP1-VCAN reactive), 4 microglia states (CX3CR1 homeostatic; AIF1; CACNA1B; CD163), 2 oligodendrocyte states (OPALIN myelinating; COL18A1); OPC and vascular not subdivided
- Parameters:
  - PCs = 10 (paper)
  - resolution = 0.3 astrocytes, 0.2 microglia and oligodendrocytes, 0.1 others (paper)
  - markers: pts > 0.2; pts_rest < 0.1; ratio > 2.5; logFC > 1.0; padj < 0.05 (paper)
- Seed: UNSPECIFIED

### Step 12: Regional composition
- Tool: descriptive fractions; tool UNSPECIFIED
- Figure: Fig. 1d,e,h,i; Supp. Fig. 1e
- Path: trunk
- Input: Annotated nuclei (steps 6, 8, 9) with donor, region and pathology-group metadata
- Output: Fractions of major types by region and pathology group; subtype fractions by region
- Parameters: fractions of major types by region and pathology group (Fig. 1e); subtype fractions by region (Fig. 1h,i). Which sorted fraction was used for major-type fractions = UNSPECIFIED.
- Seed: not applicable (deterministic)

### Step 13: Cosine-distance comparison with SEA-AD
- Tool: custom; tool UNSPECIFIED
- Figure: Fig. 1j; Supp. Fig. 6g
- Path: branch(Fig. 1j)
- Input: authors' BA9 data and SEA-AD DLPFC (external, not in GSE263468); for Supp. Fig. 6g, authors' BA17 and Jorstad et al. BA17
- Output: Cosine-distance matrix between the authors' clusters and the external clusters
- Parameters: subset both to 3,000 HVGs; top 10 markers per cluster; cosine distance between cluster mean expression vectors (paper §Major cell type)
- Seed: not applicable (deterministic)

### Step 14: scANVI prediction in external data sets `[branch-only]`
- Tool: scANVI, "version 1.0" (likely scvi-tools 1.0) (paper §scANVI)
- Figure: Fig. 3k,l; Supp. Figs 2b, 3d–f, 6b–f
- Path: branch(Supp. Fig. 6)
- Input: training set = authors' 18 Ex / 19 In labels; query = SEA-AD DLPFC and MTG, Mathys 2023, Green 2024, Jorstad 2023 (all external)
- Output: Predicted labels and soft probabilities per external cell; counts of predicted Ex5/Ex6/Ex7 (R21)
- Parameters:
  - genes = 2,000 HVGs + top 200 markers per cluster (Wilcoxon, logFC > 0.8, padj < 0.05) + the cell-type gene sets (paper)
  - max_epochs = 200; n_layers = 3; n_latent = 50 (paper)
  - batch_key = assay × region combined (paper)
  - linear_classifier = True; var_activation = softplus; n_samples_per_label = 1000 (paper)
  - prediction = soft probabilities; assignment threshold 0.99 (paper)
  - number of epochs actually used = chosen by an elbow plot of the per-epoch loss, up to the 200 maximum (paper §scANVI); final value UNSPECIFIED
  - validation = sensitivity and specificity of predicted vs true labels; Wilcoxon rank-sum marker test on the predicted annotations (paper §scANVI); thresholds UNSPECIFIED
  - n_hidden, learning rate = UNSPECIFIED
- Seed: UNSPECIFIED
- Discrepancy: Methods says five public data sets were labelled (SEA-AD DLPFC and MTG, Mathys, Green, Jorstad); Results report four.

### Step 15: Composition by scCODA
- Tool: scCODA 0.1.9 (paper §Neuronal subtype proportion quantification)
- Figure: Fig. 4a; Supp. Data 4, 5 (BA9_cluster, BA17_cluster)
- Path: trunk
- Input: donor × subtype count matrix per region (BA9, BA17); neurons only (fractions relative to total neurons)
- Output: credible effects and log2FC per subtype for low→intermediate and low→high
- Parameters:
  - formula = cell type counts ~ Disease group + Sex + APOE genotype + Assay + Age (paper)
  - age standardised, numeric (paper)
  - reference cell type = automatic (paper)
  - credible effect = posterior inclusion probability > 0.95; displayed if |log2FC| > 0.1 (Fig. 4 legend)
  - reference level of disease group = low (Supp. Data 5)
  - minimum genes per nucleus = 500 per Methods ("restricted to cells expressing a minimum of 500 genes per nucleus"); see discrepancy
  - donor exclusion = donor-region combinations with < 500 nuclei excluded (5 of 82) (Supp. Data 4 Content sheet)
  - MCMC sampler, number of samples, burn-in, prior settings = UNSPECIFIED
  - assay coding: separate levels for 10x v2 and 10x v3 vs Drop-seq (Supp. Data 5)
- Seed: UNSPECIFIED
- Discrepancy: (a) Methods restricts the composition analysis to nuclei with ≥ 500 genes, but Results presents the ≥ 500-gene analysis as an additional robustness check done with BICCN subclass labels (step 18), implying Fig. 4 used the 300-gene data; Supp. Data 5 labels these sheets "scCODA modeling using all nuclei". The figure appears to follow the Results (300-gene, all-nuclei data). (b) Fig. 4 legend donor counts (BA9 low 17, int 10, high 15; BA17 low 7, int 5, high 12) are the full donor counts, whereas Supp. Data 4 lists BA9 15/10/15 and BA17 4/5/12 after excluding donor-regions with < 500 nuclei.

### Step 16: Composition by GLMM
- Tool: glmmTMB 1.1.11 in R; dplyr, tidyr (paper)
- Figure: Fig. 4b; Supp. Data 6 (BA9_cluster, BA17_cluster)
- Path: trunk
- Input: donor-level fraction of each neuronal subtype (relative to total neurons), per region
- Output: estimate, SE, z, p and FDR per subtype for Int vs Low, High vs Low, High vs Int
- Parameters:
  - family = beta, link = logit (paper)
  - fixed effects = disease group (reference low) + assay platform + age + sex + APOE genotype (paper)
  - random effect = donor random intercept (paper)
  - subtypes in < 3 donors excluded (paper)
  - multiple-testing correction = FDR; method (BH assumed from "FDR") and the family over which it was applied = UNSPECIFIED
  - handling of zero fractions (beta needs 0 < y < 1) = UNSPECIFIED
- Discrepancy: with one fraction per donor per region and regions modelled separately, a donor random intercept is not identifiable from fixed effects; the paper does not say how this was handled.
- Seed: not applicable (deterministic)

### Step 17: Loss-only scCODA stress test `[supplement-only]`
- Tool: modified scCODA (version as step 15)
- Figure: Supp. Data 5 (*_neuron sheets)
- Path: branch(Supp. Data 5 *_neuron)
- Input: Donor × subtype neuron counts per region, nuclei with > 500 genes
- Output: Credible loss-only effects per subtype (Supp. Data 5 *_neuron sheets)
- Parameters: neurons only; n_genes > 500; coefficients reparameterised with HalfNormal prior and β ≤ 0; same covariates as step 15; smaller HMC step size (value UNSPECIFIED) (paper §Neuronal subtype proportion quantification)
- Seed: UNSPECIFIED

### Step 18: Composition with BICCN subclass labels `[branch-only]`
- Tool: scCODA 0.1.9 and glmmTMB 1.1.11
- Figure: Supp. Fig. 7; Supp. Data 5 and 6 (*_reference sheets)
- Path: branch(Supp. Fig. 7)
- Input: Donor × BICCN-subclass neuron counts per region, nuclei with ≥ 500 genes
- Output: scCODA effects and GLMM estimates per subclass (Supp. Fig. 7; Supp. Data 5, 6 *_reference sheets)
- Parameters: nuclei with ≥ 500 genes; labels = BICCN subclasses (L2/3 IT, L4 IT, L5 IT, L6 IT, L6 IT Car3, L5/6 NP, L5 ET, L6 CT, L6b, Pvalb, Sst, Sst Chodl, Chandelier, Lamp5, Lamp5 Lhx6, Pax6, Sncg, Vip); model as steps 15–16. Method of label assignment UNSPECIFIED.
- Seed: UNSPECIFIED

### Step 19: Rescue of low-gene neuronal nuclei `[branch-only]`
- Tool: scANVI as step 14
- Figure: Supp. Fig. 8c
- Path: branch(Supp. Fig. 8)
- Input: 62,498 neuronal nuclei with 200–300 genes (not in GSE263468)
- Output: 48,849 rescued nuclei with predicted subtype labels; recomputed composition
- Parameters: reference = authors' annotated data; probability threshold 0.99 → 48,849 (78 %) assigned (paper Results)
- Seed: UNSPECIFIED

### Step 20: Per-subtype differential expression, mixed model
- Tool: MAST 1.24.1 with lme4 1.1-34 (paper §Differential gene expression)
- Figure: Fig. 5b; Supp. Fig. 9a,b; Supp. Data 7
- Path: trunk
- Input: nuclei of one Ex (and In, Supp. Fig. 9a) subtype in one region (BA9 or BA17) from the two pathology groups being compared; counts layer and normalisation (log2 CPM or other) UNSPECIFIED
- Output: per gene logFC, Pr(>Chisq), FDR
- Parameters:
  - comparisons = intermediate vs low ("early"), high vs intermediate ("late") (paper)
  - model = zlm(~ condition + (1 | donor) + cngeneson + Assay + Age + Sex + RIN + total_counts, sca, method = "glmer") (paper)
  - cngeneson = cellular detection rate (paper)
  - significance test = likelihood ratio (Pr(>Chisq) column in Supp. Data 7)
  - filters: expressed in > 20 % of nuclei in at least one group; |logFC| > 0.1; FDR < 0.05 (paper)
  - scaling of continuous covariates, total_counts transformation (Supp. Fig. 9b refers to "logUMI") = UNSPECIFIED
- Seed: not applicable
- Discrepancy: the Discussion says APOE was modelled in the DE analyses, but the stated formula has no APOE term. Fig. 7b text lists assay, sex, RIN and total counts (no age). The Methods sentence after the formula lists the fixed covariates as cngeneson, age, sex, RIN and total counts, omitting Assay, which the formula includes (paper §Differential gene expression analysis); the formula is taken as authoritative.
- Diagnostic: per-gene distributions of the mixed-model coefficient for sequencing depth (β_logUMI) were compared between Ex5 and other Ex subtypes per region × stage (Supp. Fig. 9b legend); no threshold or test is given.

### Step 21: Bootstrap DE
- Tool: MAST/lme4 as step 20
- Figure: Fig. 5a; Supp. Fig. 9a; Supp. Data 7 (confidence, positive_count, negative_count columns)
- Path: trunk
- Input: Nuclei of one Ex subtype in one region from the two pathology groups compared (as step 20)
- Output: Per gene, counts of significant up and down iterations out of 100 (Supp. Data 7 positive_count, negative_count, confidence)
- Parameters: 100 iterations; each draws 50 % of nuclei of the subtype within each comparison (with or without replacement UNSPECIFIED); same model and thresholds as step 20; keep genes significant in the same direction in ≥ 20 of 100 iterations (paper)
- Seed: UNSPECIFIED

### Step 22: Pseudobulk DE
- Tool: pyDESeq2 0.3.5 (paper)
- Figure: Fig. 5a; Supp. Fig. 9a; Supp. Data 7 (bulk_log2FC)
- Path: trunk
- Input: Raw counts of one subtype in one region, summed per donor
- Output: Per gene log2FC and BH padj (Supp. Data 7 bulk_log2FC)
- Parameters:
  - aggregation = sum of raw counts per donor within subtype × region (× disease group) (paper)
  - gene filter = expressed in ≥ 20 nuclei (paper)
  - "log normalization on the raw count data" before building the DESeq2 object (paper; see discrepancy)
  - design = disease group (paper); covariates in the design = UNSPECIFIED
  - significance = BH padj < 0.05 (paper); log2FC threshold UNSPECIFIED
- Discrepancy: DESeq2 models raw counts; the paper's mention of log normalisation before the DESeq2 object is ambiguous (may refer only to the exploratory PCA).
- Seed: not applicable (deterministic)

### Step 23: hdWGCNA co-expression networks
- Tool: hdWGCNA 0.2.23 (paper §Co-expression network analysis)
- Figure: Fig. 6c,d; Supp. Data 10
- Path: trunk (top-50 module genes are one of the three corroborating sources in step 24)
- Input: each excitatory subtype in each region
- Output: Co-expression modules per subtype × region with kME-ranked genes (Supp. Data 10)
- Parameters:
  - metacells: group.by = "Author_Annotation", k = 25, minimum 50 cells (paper)
  - normalisation of metacells = defaults; dimensionality reduction and batch correction with Harmony on the metacells (paper); Harmony variables UNSPECIFIED
  - soft-threshold power, network type, minimum module size, deepSplit, merge height = UNSPECIFIED
  - module robustness = bootstrap, 5,000 iterations (paper)
  - hub genes = top 50 per module by kME (paper)
  - covariates = none (Discussion)
- Seed: UNSPECIFIED

### Step 24: High-confidence DE set
- Tool: set operations; tool UNSPECIFIED; UpSet plots
- Figure: Fig. 5a,c,d,e; Supp. Data 7 (cross-method sheet)
- Path: trunk
- Input: Gene lists from steps 20–23 per subtype × region × stage
- Output: High-confidence DE genes per subtype × region × stage (986 in total; Supp. Data 7 cross-method sheet)
- Parameters: gene is high-confidence in a subtype × region × stage if significant in the mixed model (step 20) and in at least one of bootstrap (step 21), pseudobulk (step 22) or the top 50 kME genes of an hdWGCNA module (step 23) (paper §DE; Fig. 5a legend; Supp. Data 7). Whether direction agreement across methods was required = UNSPECIFIED. Fig. 5e shows genes shared in ≥ 5 clusters (legend). How the hdWGCNA criterion is matched to region and stage when modules are built per subtype and region but not per stage = UNSPECIFIED.
- Seed: not applicable (deterministic)

### Step 25: Functional enrichment
- Tool: Enrichr via GSEApy 1.0.6; Metascape (web, version UNSPECIFIED); g:Profiler (step 27) (paper)
- Figure: Fig. 5f,g; Supp. Data 8
- Path: trunk
- Input: High-confidence DE genes from step 24
- Output: Enriched terms per subtype × region × stage with direction z-scores (Supp. Data 8)
- Parameters:
  - input = high-confidence DE genes per subtype × region × stage (paper)
  - Enrichr background = brain gene sets from GTEx and SynGO; padj < 0.05; ≥ 3 genes (paper); libraries queried UNSPECIFIED
  - Metascape: min overlap 5, p < 0.01, min enrichment 2.5 (paper; Supp. Data 8); multi-list mode across BA9/BA17 × early/late (Supp. Data 8 _MEMBER_ columns)
  - Metascape ontology sources = GO Biological Processes, KEGG pathways, Reactome Gene Sets (Supp. Data 8 Content sheet, "Category" column description; reached from the Results sentence for Fig. 5f,g, which cites Supp. Data 8)
  - display = top 50 enriched modules; pathway z-score = net direction of term genes (Fig. 5g legend); exact z-score formula UNSPECIFIED
- Seed: not applicable (deterministic)

### Step 26: Ex2 versus Ex5 comparison
- Tool: custom; network tool Cytoscape (version UNSPECIFIED)
- Figure: Fig. 6a,b; Supp. Data 9
- Path: trunk
- Input: High-confidence DE genes of Ex2 and Ex5 from step 24
- Output: logFC heatmap and biological-function network (Supp. Data 9)
- Parameters: genes high-confidence in ≥ 2 of the 4 region × stage comparisons for Ex2 or Ex5; heatmap of logFC (|logFC| > 0.1); biological-function network with node minimum 5 connections (Fig. 6 legend)
- Seed: not applicable (deterministic)

### Step 27: Module enrichment and resilient modules
- Tool: g:Profiler (version UNSPECIFIED); Cytoscape
- Figure: Fig. 6c,d
- Path: trunk
- Input: Top 50 kME genes per hdWGCNA module of Ex2 and Ex5 (step 23)
- Output: Enriched GO terms per module; candidate resilient modules
- Parameters: input = top 50 kME genes per module for Ex2 and Ex5; GO Molecular Function and Biological Process; term size 10–1000; padj < 0.05; key driver terms selected (paper). Candidate resilient modules = modules whose genes are mainly upregulated at early stage in the mixed-model DE (Results; Fig. 6c dot plots); quantitative rule UNSPECIFIED.
- Seed: not applicable (deterministic)

### Step 28: KCNIP4 across cell types and stages
- Tool: MAST mixed model (as step 20)
- Figure: Fig. 7a,b
- Path: trunk
- Input: Nuclei of every cell type, per region and pathology group
- Output: KCNIP4 expression estimate per cell type and pathology group
- Parameters: fixed covariates assay, sex, RIN, total counts; random effect donor (Results); estimate per subtype and pathology group
- Seed: not applicable (deterministic)

### Step 29: DE on BICCN subclasses `[branch-only]`
- Tool: as steps 20–24
- Figure: Supp. Fig. 10; Supp. Data 7 (*_subclass sheets)
- Path: branch(Supp. Fig. 10)
- Input: Nuclei with ≥ 500 genes labelled by BICCN excitatory subclass
- Output: 962 high-confidence DE genes (Supp. Data 7 *_subclass sheets)
- Parameters: BICCN excitatory subclasses; nuclei with < 500 genes removed; otherwise as steps 20–24 (paper Results)
- Discrepancy: in Supp. Data 7 the BA17_Late_subclass sheet repeats BA9_Late_subclass with the sign of every logFC and z reversed and identical p-values, and its column headers say "BA9"; it looks like a copying error.
- Seed: UNSPECIFIED

### Step 30: Xenium `[branch-only]`
- Tool: Xenium Ranger 3.1; squidpy 1.2.3; spatialID 1.0.0; Scanpy ingest (paper)
- Figure: Fig. 2; Fig. 3d–f
- Path: branch(Fig. 2)
- Input: 16 sections (Zenodo 16703438; not in GSE263468)
- Parameters: segmentation = multimodal, interior RNA first, then 5 µm nuclear expansion; major types by ensemble vote of 4 methods (manual Leiden + markers; highest-transcript heuristic; spatialID trained on SEA-AD DLPFC; ingest from SEA-AD DLPFC), consensus confidence > 0.5; neuronal subtype ingest from snRNA-seq on shared genes, neurons with > 50 transcripts, 15 PCs, k = 20, per tissue (paper)
- Output: 765,992 cells
- Seed: UNSPECIFIED

### Step 31: Visium `[branch-only]`
- Tool: Space Ranger (version UNSPECIFIED); Stereoscope (scvi-tools; version UNSPECIFIED)
- Figure: Supp. Fig. 4
- Path: branch(Supp. Fig. 4)
- Input: 16 Visium sections (not deposited); 1,383-gene panel
- Output: Per-spot proportions of each excitatory subtype
- Parameters: snRNA-seq subset to 1,383 panel genes; layer = "unspliced"; labels_key = "Author_Annotation"; single-cell model max_epochs = 200; spatial model max_epochs = 2,000 (paper)
- Seed: UNSPECIFIED

### Step 32: Cross-region similarity of L4 clusters `[supplement-only]`
- Tool: UNSPECIFIED (version UNSPECIFIED)
- Figure: Supp. Fig. 6a
- Path: branch(Supp. Fig. 6a)
- Input: Ex5, Ex6 and Ex7 nuclei split by region (BA9, BA7, BA17)
- Output: Pearson correlation matrix of region × L4 cluster expression profiles
- Parameters:
  - similarity = Pearson correlation coefficient of gene expression (Supp. Fig. 6a legend)
  - gene set, expression summary (mean of log-normalised values or other) = UNSPECIFIED
- Seed: not applicable (deterministic)

### Step 33: Ex5 marker conservation in mouse neocortex `[paper-only]`
- Tool: UNSPECIFIED (version UNSPECIFIED)
- Figure: Fig. 3c
- Path: branch(Fig. 3c)
- Input: public mouse neocortex snRNA-seq data set (paper ref. 28; external, not in GSE263468)
- Output: UMAPs of Eya4, Kcnh8, Lama3, Vav3, Kcnip1, Trpc3 expression; conserved expression in a cluster annotated L4/5 IT (Fig. 3c legend)
- Parameters: genes = the six top Ex5 markers (Fig. 3 legend); excitatory subset reclustered (Fig. 3c panel text "excitatory clusters subset reclustering"); all other settings UNSPECIFIED
- Seed: UNSPECIFIED

## C. Results and conclusions

| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | Nuclei retained after QC and their major types | 424,528 nuclei of 655,407 profiled; 362,224 neurons (282,930 Ex, 79,294 In); astrocytes 14,691; microglia 5,071; OPCs 5,770; oligodendrocytes 36,589; vascular 183 | 7 |
| R2 | Neuronal taxonomy consistent across regions | 18 excitatory and 19 inhibitory clusters; markers and gene sets conserved across BA9, BA7, BA17 | 8, 9 |
| R3 | Glial states | 4 astrocyte (SLC1A2/WIF1, SLC1A2/SMTN, GFAP/CHI3L1/OSMR, GFAP/AQP1/VCAN), 4 microglia (CX3CR1, AIF1, CACNA1B, CD163), 2 oligodendrocyte (OPALIN, COL18A1) | 11 |
| R4 | Regional differences in Ex abundance; inhibitory clusters similar across regions | Ex5 (CUX2/RORB/EYA4) overrepresented in BA17; all In clusters represented in all three regions | 12 |
| R5 | Three L4 IT subtypes and their markers | Ex5: CUX2+RORB+, EYA4, KCNH8, LAMA3, VAV3, KCNIP1, TRPC3 (high CUX1); Ex6: RORB high, CUX2 low, MME; Ex7: RORB, GABRG1. Ex5 markers mostly restricted to BA17, LAMA3 expressed in Ex5 in all regions; Ex6/Ex7 overrepresented in BA9 | 9, 10 |
| R6 | Ex5 share of excitatory neurons in BA9 | 7,943 of 182,140 (4.36 %) | 12 |
| R7 | Ex5 relatively increased with pathology (scCODA, high vs low) | BA9 log2FC 1.75 (PIP 1.0); BA17 log2FC 0.46 (PIP 1.0); BA9 intermediate vs low log2FC 0.81 credible | 15 |
| R8 | GLMM confirms Ex5 increase in BA9; trend in BA17; deep-layer losses in BA17 not significant after FDR | BA9 Ex5 high vs low estimate 1.28, p = 0.0014, FDR = 0.008; BA17 Ex5 p = 0.06 (estimate 0.70); BA17 Ex8 p = 0.02, Ex11 p = 0.01, Ex12 p = 0.01, Ex13 p = 0.05 (all FDR n.s.) | 16 |
| R9 | Less robust vulnerable populations | Ex3 (deep L3, SV2C) decreased in BA9 (scCODA high vs low log2FC −0.48, PIP 0.99); SST interneurons In4 (BA9) and In6 (BA17); L5 IT in BA9 (subclass analysis) | 15, 16, 18 |
| R10 | Subclass-level robustness | L4 IT increased in high pathology: BA9 log2FC 0.21, BA17 log2FC 0.33 (scCODA); GLMM BA9 L4 IT p = 0.03, FDR = 0.09; BA17 p = 0.08; BA17 decreases (all FDR n.s.): Pax6 p = 0.009, L6 IT p = 0.018, L5 IT p = 0.040, L6 IT Car3 p = 0.054 (Supp. Fig. 7b legend) | 18 |
| R11 | Rescued low-gene nuclei leave the result unchanged | 48,849 of 62,498 (78 %) assigned at 0.99; Ex5 preservation still significant | 19 |
| R12 | More DE genes in BA9 than BA17 and in late than early; L2/3 IT (Ex1, Ex2) have more DE genes | Fig. 5b; Supp. Fig. 9 | 20 |
| R13 | Direction of DE | BA9: mostly downregulated, except Ex5 with > 50 % upregulated at early stage; BA17: mostly upregulated, especially early, in Ex2 and Ex5; Ex2 and Ex5 in BA9 have more DE genes early than late | 20 |
| R14 | High-confidence DE genes | 986 genes in total; 15–27 % shared across ≥ 2 conditions in large clusters (Ex1, Ex2, Ex5, Ex12); overlap greater within region than across regions; Ex5: 19 shared BA9–BA17 at early stage, 9 at late | 24 |
| R15 | Genes common to all four conditions | 54 genes, e.g. KCNH7, KCNQ5, DLG2, SNTG1, NALF1, CNTNAP2, FGF14, AUTS2, MAGI2 (down with progression in BA9; up then down in BA17); COPG2 and SLC24A2 up early in both regions; AD risk genes among high-confidence genes: CSMD1, NRG3, SYN3, NRXN1, SLC24A2, DLG2, KCNIP4 | 24 |
| R16 | Subclass-level DE | 962 high-confidence genes, 460 shared with cluster-level; 35 common to all four conditions incl. CSMD1, NRG3, SLC24A2, DLG2, KCNIP4 | 29 |
| R17 | Shared pathways | synaptic organisation, membrane potential, neurotransmitter levels, Ca2+/Na+/K+ transport, intracellular calcium homeostasis, glutamate receptor signalling, synaptic vesicle clustering, cell–cell adhesion; stronger in BA9; mostly down except BA17-early and Ex5 | 25 |
| R18 | Genes up in Ex5 at early stage in both BA9 and BA17 | CSMD1, GRIN2A, GRM7, PTPRT, KCNIP4, SLC24A2, UBE2E2, LINGO2, TAFA1, TAFA2, AUTS2; also up early in BA17: CSMD2, NRXN1, NRG1, NRG3, TENM2, CACNA1B, GRID2, SLC8A1, SYN3, DLG2, DLGAP1, STXBP5L, NCAM2, RIMS2, ADGRB3; neurotrophic NRG3, FGF14, NCAM2 | 20, 24, 26 |
| R19 | Candidate resilient co-expression modules | Ex5 BA17 M2 hubs KCNIP4, CADM2, NRG3, ADGRB3, NRXN1, NALF1, NEGR1, FGF14, TENM2, CUX1; M3 hubs PTPRD, LRRC4C, CNTN5, RORA, ANKS1B, NLGN1, RALYL, IQCJ-SCHIP1, SNTG1, RIMS2; Ex5 BA9 M2, M3, M4; themes trans-synaptic signalling, calcium homeostasis, excitability (GRIN2A, GRM5, GRM7, CACNA1B, CACNA1C, CACNG5, KCNIP4, NALF1, NRXN1, NLGN1, NRG3, PTPRD, FGF14) | 23, 27 |
| R20 | KCNIP4 expression | Mostly in excitatory neurons (not Ex14) and OPCs, and in the CACNA1B microglia state; increases in Ex5 with progression (mixed model); Supp. Data 7: Ex5 BA9 early logFC 1.28, BA17 early 0.28, both late negative (BA9 −0.31, BA17 −0.13); downregulated in Ex2 at late stages | 28, 20 |
| R21 | Ex5 prediction in external data sets (scANVI) | Jorstad 2023 BA17: 63,870 of 185,565 excitatory cells (34.42 %); SEA-AD DLPFC: 2,152 of 660,751 (0.33 %); Green 2024: 19,360 of 637,968 (3.03 %); Mathys 2023: 3,361 of 112,143 (3 %); Ex5 closest to Jorstad supertypes L4 IT_2, L4 IT_3, L4 IT_5, L4 IT_6; Ex6 ~ SEA-AD L4 IT_4, Ex7 ~ SEA-AD L4 IT_2 (Results §"Identification of layer 4") | 14 |
| R22 | Composition of the post-QC data set | Donors per pathology group low/int/high = 18/10/18 (Results §1); nuclei by region BA9 288,030, BA7 72,088, BA17 64,410 and by disease group 136,344 / 125,814 / 162,370 (Fig. 1d panel text; order of the group labels read from the panel, low/int/high assumed); by sex female 239,615, male 184,913 (Supp. Fig. 1c); by assay 10x v3 230,350, 10x v2 61,873, Drop-seq 132,305 (Supp. Fig. 1d). Each set sums to 424,528 | 7, 12 |
| R23 | Subclass-level high-confidence DE counts per condition (BA9 early / BA9 late / BA17 early / BA17 late) | L2/3 IT 616 / 69 / 60 / 73; L4 IT 211 / 55 / 51 / 56; L5 IT 294 / 66 / 33 / 66 (Supp. Fig. 10b UpSet panel text; read from extracted figure text, so treat as approximate) | 29 |
| R24 | Xenium data set and laminar mapping | 765,992 cells after QC from 16 sections; L4 > one-third of cortical thickness in BA17, < 10 % in BA9; Ex5 overrepresented in BA17 L4, Ex6/Ex7 in BA9; Ex6 at L3/L4 boundary in BA9 and rare in BA17; Ex5 more abundant and Ex6 less abundant in BA18 than BA9 | 30 |
| R25 | Visium QC | On average 1,336 of 1,383 targeted genes detected; median 221 targeted genes and 392 UMIs per spot (paper §Spatial transcriptomics using Visium); laminar patterns as in Xenium (Supp. Fig. 4) | 31 |
| R26 | L4 cluster similarity across regions | Pearson correlations between Ex5/Ex6/Ex7 profiles across BA9, BA7, BA17 shown; no values given in text | 32 |
| R27 | Ex5 markers conserved in mouse | Top Ex5 markers co-expressed in a mouse L4/5 IT cluster (Fig. 3c) | 33 |
| C1 | L4 IT excitatory neurons are relatively preserved during AD progression in BA9 and BA17, and Ex5 (RORB/CUX2/EYA4), a BA17-enriched L4 IT population, is particularly resilient | R7, R8, R10, R11 | 15, 16, 18, 19 |
| C2 | Resilient Ex5 neurons upregulate genes for synapse maintenance, synaptic plasticity, calcium homeostasis and neuroprotection at early stages (GRIN2A, RORA, NRXN1, NLGN1, NCAM2, FGF14, NRG3, NEGR1, CSMD1) | R13, R18, R19 | 20–27 |
| C3 | Region-specific identity and microenvironment shape vulnerability and resilience; changes are greater in BA9; early compensatory upregulation in BA17 attenuates with progression | R12–R15, R17 | 20–25 |
| C4 | KCNIP4 is a candidate resilience factor upregulated early in Ex5 neurons. Supported outside the sequencing analysis by immunofluorescence (higher KCNIP4 in L4 EYA4+ neurons at intermediate stage in BA17, lower in L2/3) and by AAV Kcnip4 overexpression in mouse neurons and App-SAA mice reducing Ca2+ transient frequency, c-Fos and Arc | R18–R20 | 20–28 |

## D. Provenance

- PDF pages for methods: pp. 14–19 of the article (Methods), with parameters also from Results pp. 2–10 and legends of Figs 1–7; Supplementary Information figure legends (Supp. Figs 1–11).
- Traceability:
  - The ≥ 500-gene restriction stated in Methods §"Neuronal subtype proportion quantification" is recorded on the trunk composition steps 15–16 but flagged, because Results attaches the 500-gene filter to the subclass robustness branch (step 18) and Supp. Data 5 calls the trunk sheets "all nuclei". Marker should accept either 300- or 500-gene data for step 15–16 rows.
  - The scANVI parameters (step 14) are not applied to the trunk; scANVI is used only in branches 14 and 19.
  - Xenium ingest parameters (15 PCs, k = 20) belong to branch 30 only and are not attributed to snRNA-seq clustering (step 8 neighbours UNSPECIFIED).
  - The hdWGCNA "Harmony" in step 23 is a separate correction on metacells; its variables are not assumed to be those of step 5.
  - Review check of every supplement-sourced parameter on a trunk step (no code exists, so only supplement → trunk pointers apply): step 2 knee/inflection values (Supp. Data 2; Results for Fig. 1b cites Supp. Data 2); step 9 relaxed pts_rest for Ex1/Ex2/Ex5 (also stated in Methods; Supp. Data 3 cited for Fig. 1f,g); step 15 reference level = low, assay coding, and donor-region exclusion < 500 nuclei (Supp. Data 4 and 5; Results for Fig. 4 cites "Supplementary Data 4–6"); step 20 likelihood-ratio test and steps 21–22 column evidence (Supp. Data 7; Results for Fig. 5b,c cites Supp. Data 7); step 25 Metascape multi-list mode and ontology sources (Supp. Data 8; Results for Fig. 5f,g cites Supp. Data 8). Each is reached by a pointer from the trunk panel's Results sentence, so none was moved. No parameter was moved off the trunk in this review.
  - Supp. Fig. 7b legend quotes BA9 L4 IT p = 0.03, FDR = 0.09; in Supp. Data 6 these values belong to the High vs Int coefficient (High vs Low is p = 0.015, FDR = 0.25). Recorded in R10 as the legend states.
- Least certain trunk parameters: (1) the minimum-gene filter for the trunk composition analysis (300 vs 500); (2) the counts and normalisation entering MAST (unspliced counts; normalisation unstated); (3) how the hdWGCNA top-50 criterion is matched to stage in the high-confidence definition.
- Supplementary files read: Supplementary Information (Supp. Figs 1–11 legends); Supplementary Data 1 (MOESM3: snRNAseq and Xenium sheets), 2 (MOESM4, header), 3 (MOESM5, Content and headers), 4 (MOESM6, Content and counts), 5 (MOESM7, Ex5/Ex3/In4/In6 rows), 6 (MOESM8, Ex5/L4 IT rows), 7 (MOESM9, cross-method and KCNIP4 rows), 8 (MOESM10, Content), 9 (MOESM11, header), 10 (MOESM12, header).
- Code files read: none.
- Could not open or resolve: the code archive (Zenodo 10.5281/zenodo.18113528; connection refused by egress policy, GitHub repository not named in the paper); the Source Data file; the Reporting Summary and peer-review file (MOESM13–14); the GSE263468 `.h5ad` itself (not opened; description taken from `/home/claude/cdc/data_readme.md`).
