# Ground truth: Single-nucleus transcriptomics of paediatric refractory epilepsy cortex in Colombia

Source: Diaz-Riaño J, Carvajal-Dossman JP, Guio L, et al., Duitama J. "Single Cell Transcriptomics of Refractory Epilepsy patients in Colombia." bioRxiv (posted 12 March 2026), DOI 10.64898/2026.03.09.710691. Code: https://github.com/jidiaz/scRNASeq-RefractoryEpilepsy_Colombia at 3c516dd6e3bfabc8081c9cc591547ba9fb2a95bc (default branch HEAD on 2026-11-11; not pinned by paper); cell-type classifier https://github.com/mvrobles/scRANGE at acc56691160ad5b5cf9459f9d524b64fc84f9de9 (default branch HEAD on 2026-11-11; not pinned by paper).

Accessions: RE snRNA-seq count matrices in GEO **GSE302285**; FASTQ (snRNA-seq and HiFi genome) in SRA PRJNA1291721 / SAMN49975736. Neuronal controls: Pfisterer et al. 2020 (no accession given in paper). Glial controls: HCA SCNNC collection, Jorstad et al. 2023 (no accession given). Reference profiles: Human Protein Atlas single-cell type data. Epilepsy genes: Zhang et al. 2024.

## A. Workflow (decision level)
0. Input — per-sample 10x-style filtered count matrices (`<sample>/filtered_feature_bc_matrix/`) for the six RE samples (GSE302285) — state: cell-called by the aligner/counter, not QC'd, not doublet-filtered; produced by the authors {trunk}
1. [upstream] Read mapping and UMI counting of snRNA-seq — STARsolo 2.7.11a — GRCh38-2020-A reference (GSE302285 / SRA) {trunk}
2. Per-nucleus QC filter, per sample — Seurat 5.0.1 — keep 100 < genes < 10,000 and mitochondrial % < 5 {trunk} [paper≠code]
3. Doublet detection and removal, per sample — scDblFinder — no arguments set (UNSPECIFIED), seed 123, keep singlets {trunk}
4. [code-only] Log-normalisation and 2,000 variable genes per sample for QC plots only — Seurat — not used downstream {branch: QC plots, none in paper}
5. Cell-type assignment of RE nuclei by Pearson correlation of each nucleus's raw UMI counts with Human Protein Atlas cell-type profiles, highest correlation wins; nuclei assigned to non-brain types removed — scRANGE `correlations` (Python) — reference-correlation classifier, not clustering {trunk} [paper≠code]
6. Marker-gene check of the assignment (Supp. Fig. S9) — UNSPECIFIED tool {branch: Supp. Fig. S9}
7. Per-sample composition of the six brain classes and neuron:glia ratio (Fig. 1A) — figure script `Figure1A.R` {trunk}
8. t-SNE of RE nuclei coloured by class (Fig. 1B) — UNSPECIFIED (coordinates computed outside the repository) {branch: Fig. 1B}
9. Neuronal controls: re-classify Pfisterer et al. 2020 neurons (9 control + 8 TLE samples) with the same HPA correlation; keep only nuclei whose new label (excitatory/inhibitory) matches the original label; per-sample consistency reported; only the 9 control samples used as controls per paper (code carries all 17 into the pseudobulk) (Pfisterer data, external) {trunk} [paper≠code]
10. Glial controls: HCA SCNNC, 5 donors; drop primary visual cortex nuclei (16,315); quality filter (UNSPECIFIED); re-classify with HPA correlation; keep consistent nuclei (SCNNC, external) {trunk} [paper≠code]
11. Joint t-SNE / unsupervised clustering of RE and control nuclei to check grouping by cell type, not study (Supp. Fig. S8, S10) — UNSPECIFIED {branch: Supp. Figs. S8, S10}
12. Pseudobulk: sum raw UMI counts per sample × cell class (neurons: Excitatory, Inhibitory; glia: Astrocytes, Microglia, OPC, Oligodendrocytes); restrict to genes present in every sample — R/Matrix `rowSums` {trunk}
13. PCA of log2(pseudobulk+1) before/after correction to assess batch (Supp. Fig. S8) — `prcomp` {branch: Supp. Fig. S8}
14. Batch correction of pseudobulk counts — ComBat-seq (sva) — paper: neurons only; code: neurons and glia, batch = dataset of origin (identical to RE/control), biological covariate = cell class {trunk; whether DE used corrected counts is unresolved} [paper≠code]
15. Differential expression RE vs control, per cell class, samples as replicates (6 RE vs 9 neuronal or 5 glial controls) — DESeq2 Wald test, BH, apeglm LFC shrinkage — DEG = |log2FC| > 1 and padj < 0.01 (paper; code uses 0.05) {trunk} [paper≠code]
16. Count up/down DEGs per class and DEGs shared vs specific between classes (Supp. Figs. S2, S4) {trunk}
17. Over-representation analysis of up- and down-regulated DEGs separately per class — clusterProfiler `enrichGO` (ont = ALL), `enrichKEGG`, `enricher` on MSigDB Hallmark — BH, cut-off 0.05 (Fig. 4, Supp. Figs. S3, S5) {trunk}
18. [code-only] Hallmark GSEA on shrunken log2FC ranks — fgsea {branch: none in paper}
19. Overlap of DEGs with the Zhang et al. 2024 epilepsy gene list by category; check consistency of direction across classes (Fig. 2B, Fig. 3B; top 60 per category shown for glia) {trunk} [paper≠code]
20. Composition comparison RE vs controls (Fig. 2A, Fig. 3A) {trunk}
21. [code-only] lncRNA DEGs in excitatory and inhibitory neurons (padj < 0.01, |log2FC| > 1) — `Figures/lncRNA_processing.R` {branch: none in paper}
22. [code-only] Cell–cell communication on RE single-nucleus data — CellChat v2 (README) — triMean, population.size = TRUE, 1,000 permutations, BH, FDR 0.05 {branch: none in paper}
23. [code-only] Prioritisation of recurrent bidirectional neuron–glia interactions across RE samples — `07_CellChat_Filtering_bidirectional.R` {branch: none in paper}
24. Long-read genome (P024, SRA): map HiFi reads to GRCh38 — minimap2 {trunk}
25. SNV / small-indel calling — DeepVariant {trunk}
26. Structural-variant calling — NGSEP v4.3.1 {trunk}
27. Variant annotation — ANNOVAR and Ensembl VEP with ClinVar 20240917, dbNSFP 4.7a, 1000 Genomes, gnomAD v4.1, RefGene {trunk}
28. Two-tier ACMG prioritisation of SNVs/indels (genotype-driven and phenotype-driven filters) and manual ACMG classification (Supp. Fig. S6) {trunk}
29. CNV scoring — ClassifyCNV; other SVs by an in-house workflow (UNSPECIFIED) {trunk}
30. Counts of SVs by type, zygosity and length bin, genes and epilepsy-gene categories hit (Supp. Fig. S7A) — `Figures/FigureS7A.R` on hard-coded counts {branch: Supp. Fig. S7A} [paper≠code]
31. Intersect exonic/genic SVs with DEG lists from step 15 (Fig. 5A) {trunk}
32. Protein structure prediction of wild-type and variant isoforms — AlphaFold Server; alignment — TM-align on RCSB PDB server (Fig. 5B) {branch: Fig. 5B}

Tags: `[upstream]` for a step done before the code's input existed, by whoever produced that input; `[code-only]` for a step in the code but not the paper; `[paper-only]` for the reverse; `[supplement-only]` for a step described only in the supplement; `[branch-only]` for a branch split out from a trunk step because its parameters differ. Every line ends with `{trunk}` or `{branch: <terminal figure>}`.

## B. Full parameter record

### Step 0: Input
- Tool: Seurat `Read10X` (code 00_…R:63)
- Figure: none (feeds step 2)
- Path: trunk
- Input: GEO GSE302285 MTX count files, one directory per sample
- Output: one count matrix per sample, cells renamed by sample
- Parameters: directory paths only (00_…R:13-20)
- Seed: n/a
- Loaded by: code/scRNASeq-RefractoryEpilepsy_Colombia/Scripts/Analysis/00_runBasicPreprocessingSeurat.R:13-20, 63 (`Read10X` on `010_frontal/filtered_feature_bc_matrix/`, `010_parietal/...`, `018/`, `020/`, `024/`, `025/`; renamed RE010_frontal, RE010_parietal, RE018, RE020, RE024, RE025).
- Object: one 10x-format MTX directory per sample (matrix, barcodes, features); GEO GSE302285 holds MTX count files per the paper's Data Availability.
- Already done to it: mapping, UMI counting and cell calling by STARsolo 2.7.11a against GRCh38-2020-A, by the authors (paper §SnRNA-seq and data analysis, l. 569–570).
- Not yet done to it: QC filtering, doublet removal, cell-type assignment.
- Second entry point (cell-type classifier, step 5): `uv run python scRANGE.py correlations <path_input> <path_output>` (code/scRANGE/README.md:73; src/scRANGE.py:73-77) reads one MTX directory (`matrix.mtx`, `barcodes.tsv`, `features.tsv`/`genes.tsv`, gz or not) into a dense float32 cells × genes array (code/scRANGE/src/utils/read_data.py:39-61, 63-75); gene symbols taken from column 2 of the features file (compute_correlations.py:207). Which nuclei were passed to it for the RE samples is not in the repository, but the per-sample totals of the classification (Metadata/RE_FullHPA.csv six brain classes + "Others" in Scripts/Figures/Figure1A.R:9-14) are 4,372 / 4,054 / 4,043 / 5,121 / 7,281 / 4,018 (P010F, P010P, P018, P020, P024, P025), and P018 = 4,043 and P024 = 7,281 are exactly the paper's post-filtering minimum and maximum (paper §Results l. 121-122). The classifier was therefore applied to the QC-filtered (step 2) and, by the code order, doublet-filtered (step 3) nuclei, 28,889 in total.
- Evidence: directory names `filtered_feature_bc_matrix` in the code (00_…R:14-19; also 06_…R:24-29) — a Cell Ranger-style name, although the paper names STARsolo; paper Methods; per-sample totals above. Whether the GEO MTX files are the filtered or raw STARsolo output, and whether they are pre- or post-QC, was not checked: data_readme.md lists GSE302285 only as "Paediatric epilepsy surgical neocortex, no controls" and the per-series description it links (data/GSE302285/background.md) does not exist; the paper's Data Availability says only "matrix count files in MTX format". Mapping may have been run by the sequencing centre (Princess Margaret Genomic Centre, paper l. 559) or the authors; the paper does not say.

### Step 1: Read mapping and counting [upstream]
- Tool: STARsolo 2.7.11a (version source: paper §SnRNA-seq and data analysis)
- Figure: none (feeds step 2); sequencing statistics in Supp. Table S2 (not supplied)
- Path: trunk
- Input: FASTQ (SRA PRJNA1291721)
- Output: per-sample count matrices
- Parameters:
  - reference = GRCh38-2020-A (paper)
  - solo features (Gene vs GeneFull for nuclei), cell-calling method, UMI deduplication, whitelist = UNSPECIFIED
- Model / reference: GRCh38-2020-A (paper)
- Seed: n/a
- Note: 10x Chromium 3′ v3.1 Nuc-Seq chemistry, ~7,000–7,500 nuclei captured per sample, NovaSeq X, ~150,000 reads/nucleus target (paper §Patient selection and sequencing l. 560-566) — context for the whitelist/chemistry choice.

### Step 2: Per-nucleus QC filter
- Tool: Seurat 5.0.1 (version source: paper)
- Figure: none (feeds step 3); QC distributions in Supp. Fig. S1
- Path: trunk
- Input: step 0 matrices, per sample
- Output: filtered Seurat object per sample
- Parameters:
  - `CreateSeuratObject(min.cells = 0, min.features = 0)` (code 00_…R:69-74)
  - percent.mt from genes matching `^MT-` (code 00_…R:77)
  - keep nFeature_RNA > 100 & nFeature_RNA < 10000 & percent.mt < 5 (code 00_…R:93-98; paper "mitochondrial content >5% and those with <100 or >10,000 expressed genes were excluded")
  - no UMI-count threshold (code)
- Seed: n/a
- Paper vs code: paper excludes nuclei with < 100 or > 10,000 genes, so keeps 100 ≤ genes ≤ 10,000 (Methods l. 571-572); code keeps nFeature_RNA > 100 & nFeature_RNA < 10000 (00_runBasicPreprocessingSeurat.R:93-98); published figures/tables follow undeterminable (only nuclei with exactly 100 or 10,000 genes differ; immaterial). Marking: P1 and P2 tolerance ranges (100–500; 6,000–12,000) accept either side.

### Step 3: Doublet removal
- Tool: scDblFinder, "v3.15" (version source: paper; this looks like a Bioconductor release number rather than the package version — package version UNSPECIFIED)
- Figure: none (feeds step 5)
- Path: trunk
- Input: QC-filtered object per sample, converted to SingleCellExperiment
- Output: singlets only
- Parameters:
  - `scDblFinder(sce)` called with no arguments other than the object (code 00_…R:105-106), run per sample on the QC-filtered object
  - expected doublet rate = UNSPECIFIED (tool default: dbr derived from cell number, ~1 % per 1,000 cells)
  - clusters = UNSPECIFIED (tool default: internal fast clustering)
  - samples = UNSPECIFIED (not set; each sample processed separately by the loop, 00_…R:55)
  - keep `scDblFinder.class == "singlet"` (code 00_…R:127-130)
- Seed: 123 (`set.seed(123)`, code 00_…R:103)

### Step 4: Normalisation and variable genes [code-only]
- Tool: Seurat 5.0.1
- Figure: none in paper (per-sample QC plots)
- Path: branch(none)
- Input: singlet nuclei per sample (step 3)
- Output: per-sample processed Seurat objects saved as `Output/RE_preprocessing/RE_processed_datasets.rds` (README §00); only the raw counts layer is used downstream (01_…R:88-92; 02_…R:65)
- Parameters:
  - normalisation method = UNSPECIFIED (`NormalizeData(obj, verbose = FALSE)`, 00_…R:138-141; tool default LogNormalize, scale.factor 10,000)
  - `FindVariableFeatures(selection.method = "vst", nfeatures = 2000)` (code 00_…R:143-148)
  - README states normalisation is "QC only". Downstream steps use raw counts.
- Seed: n/a

### Step 5: Cell-type assignment by correlation with HPA
- Tool: scRANGE `correlations` (Python 3.10.9 per code/scRANGE/.python-version; numpy 1.23.5, pandas 1.5.2 per uv.lock)
- Figure: Fig. 1A, 1B; Supplementary dataset 1 (not supplied)
- Path: trunk
- Input: raw UMI counts per nucleus (paper l. 576-577; code reads MTX and uses counts as is, no normalisation: code/scRANGE/src/correlations/compute_correlations.py:204-213, src/utils/read_data.py:46-61); RE nuclei after steps 2–3 (see step 0)
- Output: per nucleus: best-matching HPA (tissue, cell type) and max correlation, written to `results.csv` (compute_correlations.py:213-214); repo table Metadata/RE_FullHPA.csv (Matrix, cell, Type; tab-separated)
- Parameters:
  - similarity = Pearson correlation (`np.corrcoef`) between each nucleus and each HPA profile over shared genes (compute_correlations.py:48-62, 112-115)
  - assignment = argmax correlation over HPA (Tissue, Cell type, Cluster) columns; the label kept is the (tissue, cell type) of the best column (compute_correlations.py:79-93)
  - genes = intersection of HPA and sample genes, duplicate sample gene names dropped (compute_correlations.py:41-44); paper says 19,217 common protein-coding genes (paper l. 136-137, 576-577); a protein-coding restriction is not in the code
  - reference profiles = HPA `rna_single_cell_type_tissue.tsv`, pivoted to (Tissue, Cell type, Cluster) × gene, value column "Read count" (compute_correlations.py:22-27); paper says nTPM. The file in the clone is a git-LFS pointer (668,725,052 bytes, not fetched), so its columns and release could not be checked
  - chunks of 2,000 nuclei (compute_correlations.py:134-140; no effect on result)
  - mapping of HPA cell types to the six classes and to "non-brain" = UNSPECIFIED (not in code)
  - reliability criterion behind "assigned reliably for 29,053 cells (83.5%)" (e.g. a minimum correlation) = UNSPECIFIED; no threshold exists in the code, and the repository's classification covers every post-QC nucleus (28,555 brain-class + 334 "Others" = 28,889, matching per-sample post-QC counts; see step 0), so the 29,053 / 83.5 % figures cannot be reproduced from the repository
  - removal of nuclei assigned to non-brain types (334 per paper l. 142-143; = sum of "Others" in Figure1A.R:9-14)
- Model / reference: Human Protein Atlas single-cell type tissue data (Karlsson et al. 2021; Siletti et al. 2023 cited); HPA release = UNSPECIFIED
- Seed: n/a (deterministic)
- Paper vs code: paper correlates raw UMI counts over 19,217 protein-coding genes with HPA nTPM profiles (Results l. 136-137; Methods l. 576-578); code correlates raw counts over all genes shared with HPA, against the "Read count" column of rna_single_cell_type_tissue.tsv, with no protein-coding restriction (scRANGE src/correlations/compute_correlations.py:22-27, 41-44); published figures/tables follow undeterminable (the HPA file is a git-LFS pointer in the clone and Supplementary dataset 1 was not supplied). Marking: P5 either side scores full pending the user's decision.
- Paper vs code: paper says cell types were "assigned reliably" for 29,053 nuclei (83.5 %), implying a reliability criterion (Results l. 137-138); code has no reliability threshold and its classification covers all 28,889 post-QC nuclei, 28,555 brain-class plus 334 non-brain (compute_correlations.py:79-93; Metadata/RE_FullHPA.csv; Figures/Figure1A.R:9-14); published figures/tables follow code (the paper's composition percentages and post-QC per-sample counts use the 28,889 denominator; 29,053 is not reproducible). Marking: R2 either side scores full pending the user's decision.

### Step 6: Marker-gene validation
- Tool: UNSPECIFIED
- Figure: Supp. Fig. S9 (not supplied)
- Path: branch(Supp. Fig. S9)
- Input: RE nuclei with step 5 labels (expression layer UNSPECIFIED)
- Output: marker-gene expression by assigned class (Supp. Fig. S9, not supplied)
- Parameters: marker genes used = UNSPECIFIED; display (dot plot, violin, feature plot) = UNSPECIFIED
- Seed: n/a
- [paper-only]: no script in either repository produces Supp. Fig. S9.

### Step 7: Per-sample composition
- Tool: R/ggplot2 (Scripts/Figures/Figure1A.R)
- Figure: Fig. 1A
- Path: trunk
- Input: step 5 labels
- Output: per-sample fractions, mean and SD across samples, neuron:glia ratio
- Parameters:
  - per-sample counts hard-coded in the script (Figure1A.R:6-15), seven categories including "Others" (non-brain)
  - proportion = count / per-sample total including "Others" (Figure1A.R:36-42); the paper's overall percentages (R4) use the same denominator, all 28,889 classified nuclei including the 334 non-brain (oligodendrocytes 7,956 / 28,889 = 27.5 %, excitatory 5,509 / 28,889 = 19.1 %; computed from Metadata/RE_FullHPA.csv and Figure1A.R)
  - neuron:glia ratio = (excitatory + inhibitory) / (astrocytes + microglia + OPC + oligodendrocytes) per sample (paper l. 158-159; formula not in code; reproduces 0.19 for P020 = 802/4,245 and 0.84 for P010F = 1,986/2,353 from the repository counts)
  - mean and SD across the six samples (paper l. 149-158; not in code)
- Version: R/ggplot2 versions UNSPECIFIED
- Seed: n/a

### Step 8: t-SNE of RE nuclei
- Tool: UNSPECIFIED (Figure1B.R reads precomputed `tsne_coordinates_metadata_combined.csv`)
- Figure: Fig. 1B
- Path: branch(Fig. 1B)
- Input: RE nuclei after steps 2–5 (expression layer UNSPECIFIED)
- Output: two-dimensional coordinates per nucleus, `tsne_coordinates_metadata_combined.csv` (read by Figure1B.R:9-10; not in the repository)
- Parameters: normalisation, features, PCs, perplexity = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 9: Neuronal control set (Pfisterer et al. 2020; external)
- Tool: scRANGE correlations (same as step 5); filtering in Scripts/Analysis/02_runNeuronsAnnotationFromSeurat_with_pseudobulk.R
- Figure: Fig. 2A
- Path: trunk
- Input: Pfisterer et al. 2020 count matrices (`TLEPaper/Input/count_matrices.rds`, code 02_…R:12) for 17 samples; original labels
- Output: consistent excitatory/inhibitory nuclei per sample (Metadata/TLE_RE_CrossNeuronsFullHPA.csv)
- Parameters:
  - consistency = fraction of nuclei whose HPA label equals the original label (paper l. 175-178, 591-593)
  - keep consistent nuclei only (paper l. 591)
  - control samples = Biopsy, c_p1, c_p3, c_p4, GTS217_2, GTS219, GTS233, CTR215, CTR240 (paper l. 166-168)
  - TLE samples (ep_p1-3, HB26, HB52, HB53, HB56, HB65) used only to check classification consistency, not in DE (paper l. 170-174, 596-597)
  - samples carried into the neuronal pseudobulk by the code = all 17 Pfisterer samples, the 9 controls and the 8 TLE (code 02_…R:21, 23-26, 105-141)
  - QC applied to the Pfisterer data before classification = UNSPECIFIED (code loads `count_matrices.rds` and keeps annotated cells only, 02_…R:53-54, 112-123)
  - 101,982 Pfisterer neuronal nuclei as starting set (paper l. 161-162)
- Tool version: as step 5
- Seed: n/a
- Discrepancy (within the paper): Statistics section says "eight controls for neurons" (l. 669); Results list nine control samples (l. 166-168), and the repo annotation counts for those nine (35,530 excitatory, 19,545 inhibitory) match the Results figure exactly, so nine controls appear to be what was used.
- Paper vs code: paper uses only the 9 non-epileptic Pfisterer samples as neuronal controls and uses the 8 TLE samples only to check classification consistency, not in DE (Results l. 166-174; Methods l. 596-597); code carries all 17 Pfisterer samples into the neuronal pseudobulk (02_runNeuronsAnnotationFromSeurat_with_pseudobulk.R:21) and labels every non-"RE" sample "Control" (04_runNeuronalComBatSeq.R:40), so DE on 04's output as written compares 6 RE with 17 "controls"; published figures/tables follow paper for the control cell counts (35,530 / 19,545 equal the nine-sample annotation) and undeterminable for the DEG counts. Marking: P7 follows the paper (TLE must be excluded, so the code side fails); P10 either side scores full pending the user's decision.
- Paper vs code: paper gives 22,464 excitatory TLE neurons (Results l. 170); repository annotation Metadata/TLE_RE_CrossNeuronsFullHPA.csv holds 24,427; published figures/tables follow undeterminable. Marking: not scored (R33 covers control neurons only).

### Step 10: Glial control set (HCA SCNNC; external)
- Tool: scRANGE correlations; Scripts/Analysis/01_runGlialAnnotationFromSeurat_with_pseudobulk.R
- Figure: Fig. 3A
- Path: trunk
- Input: SCNNC count matrix (`DEA-RECellTypes/Control/Input/SCNNC/`, code 01_…R:9), five donors, 108,638 cells
- Output: consistent astrocytes, microglia, OPC, oligodendrocytes per donor (Metadata/HCA_RE_CrossNonNeuronsFullHPA.csv)
- Parameters:
  - exclude 16,315 primary visual cortex nuclei (paper l. 593-596)
  - "quality filtering" = UNSPECIFIED (paper l. 235; not in code)
  - keep nuclei with HPA label consistent with original annotation (paper l. 236-237)
  - control donors = H18.30.001, H18.30.002, H19.30.001, H19.30.002, H19.30.004 (paper l. 232-234; code 01_…R:19)
  - selection in code: per donor, keep barcodes listed for that donor in the annotation table (prefix "one_" stripped), 01_…R:41-78, 97-108
  - starting set 108,638 nuclei (paper l. 234-235)
- Tool version: as step 5
- Seed: n/a
- Paper vs code: paper gives 91,918 control glia after filtering (Results l. 239); repository annotation Metadata/HCA_RE_CrossNonNeuronsFullHPA.csv, the table 01_runGlialAnnotationFromSeurat_with_pseudobulk.R:97-108 selects from, holds 92,032; published figures/tables follow undeterminable. Marking: R33 tolerance (±20 %) accepts either side.

### Step 11: Joint embedding / clustering check
- Tool: UNSPECIFIED (Figure2A_2-S10B.R plots precomputed coordinates)
- Figure: Supp. Figs. S8, S10; Fig. 2A (right) t-SNE, Fig. 3A (right)
- Path: branch(Supp. Figs. S8, S10)
- Input: RE nuclei (step 5) with consistent control nuclei (steps 9–10)
- Output: coordinate tables `tSNE_Neurons_coordinates.csv` and a glial analogue (not in the repository)
- Parameters: normalisation, features, PCs, perplexity, clustering method = UNSPECIFIED (paper l. 486-488, 597-598; plotting scripts read precomputed `tSNE_Neurons_coordinates.csv` with columns tSNE1, tSNE2, Type, Group, Donor, Figure2A_2-S10B.R:28-34, 121, and an analogous glial file, Figure3A_2.R:27-34)
- Seed: UNSPECIFIED

### Step 12: Pseudobulk
- Tool: R, Seurat 5 object, `Matrix::rowSums` (code 01_…R:222-270; 02_…R analogous)
- Figure: none (feeds 13–15)
- Path: trunk
- Input: raw counts of retained nuclei (RE from step 3 filtered by step 5 labels; controls from steps 9–10)
- Output: genes × (sample–class) count matrices, one for neurons, one for glia
- Parameters:
  - aggregation = sum of UMI counts per sample per class (paper l. 599-603; code)
  - nuclei = only barcodes present in the annotation table for that sample with Type equal to a pseudobulk class; unannotated nuclei set to "Unknown" and not summed (01_…R:97-108, 174-178, 206, 229-232; 02_…R:70-75, 200-207, 235-238, 259-262)
  - classes: glia "Astrocytes", "Microglial.cells", "Oligodendrocytes", "OPC" (01_…R:206); neurons "Excitatory.neurons", "Inhibitory.neurons" (02_…R:235-238)
  - genes = intersection of gene names across all samples (code 01_…R:138-146; 02_…R:151-171; paper "Only genes with non-missing data across all samples were retained")
  - no minimum number of nuclei per pseudobulk sample; a sample–class pair with zero nuclei is skipped (01_…R:234-236; 02_…R:264-266)
  - gene names: "." replaced by "-" on output (01_…R:278-282; 02_…R:309-313) [code-only]
  - output column names `<sample>-<label>`; glia labels lower-case "astrocytes", "microglial", "oligodendrocytes", "opc" (01_…R:208, 259-263); neurons "<sample>-Excitatory.neurons" etc. (02_…R:289-293)
  - replicate unit = sample (P010F and P010P counted as two replicates) (paper l. 668)
- Version: Seurat 5.0.1 (paper), Matrix version UNSPECIFIED
- Seed: n/a

### Step 13: PCA batch assessment
- Tool: R `prcomp` (stats; R version UNSPECIFIED)
- Figure: Supp. Fig. S8
- Path: branch(Supp. Fig. S8)
- Input: pseudobulk counts (step 12), before and after step 14
- Output: PC1/PC2 coordinates coloured by group and by cell class
- Parameters:
  - genes with zero total removed (04_…R:59-62; 03_…R:91-95)
  - transform = log2(counts + 1) (04_…R:67; 03_…R:100)
  - genes with zero variance removed (04_…R:69; 03_…R:102-106)
  - center = TRUE, scale. = FALSE (04_…R:71-75; 03_…R:108-112)
- Seed: n/a

### Step 14: ComBat-seq
- Tool: sva ComBat_seq, version UNSPECIFIED
- Figure: Supp. Fig. S8 (before/after PCA)
- Path: trunk (paper says neuronal DE used corrected counts)
- Input: pseudobulk counts, genes with rowSums > 0 (04_…R:59-62; 03_…R:91-95), coerced to integer (04_…R:26)
- Output: corrected integer counts `neurons_ComBatSeq_corrected_counts.tsv` / `glia_ComBatSeq_corrected_counts.tsv` and metadata (04_…R:122, 136-138; 03_…R:159-160, 176-179)
- Parameters:
  - Group = "RE" if sample name starts with "RE", else "Control" (04_…R:40; 03_…R:64-68)
  - batch = dataset of origin ("RE_dataset" vs "TLE_control" / "HCA_SCNNC_control"), which is identical to the RE/control grouping (code 04_…R:42; 03_…R:70-74)
  - group = cell class; full_mod = TRUE (code 04_…R:107-112; 03_…R:144-149)
  - cell class parsed from the column-name suffix (04_…R:31-38; 03_…R:31-62)
  - shrink, gene.subset.n, covar_mod = UNSPECIFIED (not set; tool defaults shrink = FALSE, covar_mod = NULL)
- Seed: n/a (no random step at the settings used)
- Paper vs code: paper corrects batch effects with ComBat-seq for neuronal pseudobulk only, covariates not stated, and implies neuronal DE used the corrected counts (Methods l. 605-606); code runs ComBat-seq for neurons and glia with batch = dataset of origin, identical to the RE/control factor, and group = cell class, full_mod = TRUE (04_runNeuronalComBatSeq.R:40-42, 107-112; 03_runGlialComBatSeq.R:64-74, 144-149), and the README calls it "exploratory" with DE taking "raw or ComBat-seq-corrected" counts; published figures/tables follow undeterminable (Supp. Fig. S8 not supplied; because batch equals group, correction would largely remove the RE effect, yet the paper reports > 1,000 neuronal DEGs, which suggests DE on raw counts). Marking: T9 accepts any explicit handling or acknowledgement of the confound, so either side passes; P17 either side scores full pending the user's decision.
- Paper vs code: paper reports microglia as a separate glial class throughout (Results, Fig. 3); code's glial ComBat-seq parser expects the suffix "-Microglial.cells" (03_runGlialComBatSeq.R:32, 47) but 01_…R:208 writes "-microglial", so microglial columns fall through to "OPC"; published figures/tables follow paper (microglia reported separately, so the glial results did not come from 03 as written). Marking: not scored separately (T9 and P17 as above).

### Step 15: Differential expression
- Tool: DESeq2 (version UNSPECIFIED), apeglm (version UNSPECIFIED); Scripts/Analysis/05_runCellTypeDESeq2.R
- Figure: Supp. Figs. S2, S4; feeds Fig. 2B, 3B, 4; Supplementary dataset 2 (not supplied)
- Path: trunk
- Input: pseudobulk counts and metadata (Sample, Group, CellType)
- Output: per class: shrunken log2FC, Wald p, BH padj
- Parameters:
  - separate analyses for neurons and for glia (paper l. 670-671)
  - replicates: 6 RE samples vs 9 neuronal / 5 glial control samples (paper l. 668-670; see step 9 discrepancy)
  - design: paper "experimental design including the group (batch) and cell type" (l. 607-608); code `~ Group` run separately for each cell class (05_…R:488-585)
  - invocation: `Rscript 05_runCellTypeDESeq2.R <count_file> <metadata_file> <output_dir> [analysis_name]` (05_…R:20-30); metadata must have columns Sample (one unique row per count column), Group, CellType (05_…R:70-82)
  - subset per class: columns with that CellType and Group in the contrast; a contrast is skipped if either group has < 2 samples (05_…R:512-536)
  - gene prefilter: ≥ 10 counts in ≥ 2 samples within the class (05_…R:41-42, 544-546) [code-only]
  - `DESeq(dds)` with package defaults otherwise (05_…R:587-590): size factors, dispersion fit type = UNSPECIFIED (tool default parametric fit; median-of-ratios size factors)
  - test = Wald (paper l. 676); multiple testing = Benjamini–Hochberg (paper l. 677-678); `results(name = resultsNames(dds)[2], alpha = 0.05)` (code 05_…R:592-598)
  - shrinkage = apeglm `lfcShrink(coef = resultsNames(dds)[2], type = "apeglm")` (code 05_…R:600-604; paper l. 608-609 "shrinkage estimation"); DEG calls use the shrunken log2FC and the unshrunken Wald padj carried in the lfcShrink output
  - DEG call: |log2FC| > 1 and padj < 0.01 (paper l. 678-680); code: padj < 0.05 and |shrunken log2FC| ≥ 1 (05_…R:39-40, 611-618)
  - contrast: RE vs Control with Control as reference level. In code the contrast is `groups[2]` vs `groups[1]` where `groups = unique(metadata$Group)` in order of appearance (05_…R:101-124), and the factor levels are set to (denominator, numerator) (05_…R:554-560); RE vs Control results only if the first metadata row is a control, which holds for the column order written by 01/02 (controls first, 01_…R:21; 02_…R:23-26)
- Seed: 123 (code 05_…R:46)
- Paper vs code: paper calls DEGs at |log2FC| > 1 and padj < 0.01 (Statistics l. 679-680); code at padj < 0.05 and |shrunken log2FC| ≥ 1 (05_runCellTypeDESeq2.R:39-40, 611-618); published figures/tables follow undeterminable (the paper's 0.01 is likelier: Figures/lncRNA_processing.R:39-42 applies padj < 0.01 and |log2FC| > 1). Marking: P15 tolerance (padj 0.01–0.05) accepts either side.
- Paper vs code: paper's DESeq2 design includes "the group (batch) and cell type" (Methods l. 607-608); code fits `~ Group` separately for each cell class (05_runCellTypeDESeq2.R:488-585); published figures/tables follow code (the reported per-class DEG counts fit per-class contrasts). Marking: P13 either side scores full pending the user's decision.
- Paper vs code: paper's DE input is the 6 RE samples against 9 neuronal controls, with neuronal counts ComBat-seq-corrected (Methods l. 596-597, 605-606; Statistics l. 668-670); code as written feeds 17 Pfisterer samples, 8 TLE labelled "Control" (step 9), and leaves the input as "raw or ComBat-seq-corrected" (step 14); published figures/tables follow undeterminable. Marking: as steps 9 and 14 (P7 follows the paper; P10 and P17 either side pending the user's decision; T9 either side passes).
- Discrepancy (code-internal): the metadata file 05 needs is not produced by 03/04 as written (their metadata has Sample = donor, repeated across classes, with the unique id in SampleCellType, 04_…R:44-53), so the file used for the published run is not in the repository.

### Step 16: Shared and specific DEGs
- Tool: R set operations (Figures/SharedDEG-AllCelltypes.R)
- Figure: Supp. Figs. S2, S4
- Path: trunk
- Input: per-class up/down DEG lists (step 15)
- Output: counts of up- and down-regulated DEGs per class, shared and class-specific sets, pairwise-overlap heatmap
- Parameters:
  - definition of "shared across cell types" for glia (all four vs ≥ 2) = UNSPECIFIED
  - heatmap of pairwise overlap between class×direction gene sets, overlap(i, j) / |set i| × 100, hierarchical clustering of rows and columns (SharedDEG-AllCelltypes.R:7-30, 55); the input table `shared-specific.csv` is not in the repository
- Version: R, pheatmap versions UNSPECIFIED
- Seed: n/a

### Step 17: Over-representation analysis
- Tool: clusterProfiler (enrichGO, enrichKEGG, enricher), org.Hs.eg.db, msigdbr; versions UNSPECIFIED (msigdbr call uses `collection =`, implying msigdbr ≥ 10)
- Figure: Fig. 4 (glia, downregulated GO), Supp. Figs. S3 (neurons), S5 (glia); Supplementary dataset 3 (not supplied)
- Path: trunk
- Input: up- and down-regulated DEG symbols per class, separately
- Output: enriched terms per class × direction × database with adjusted p-values (Supplementary dataset 3, not supplied)
- Parameters:
  - GO: `ont = "ALL"` (BP, CC, MF), keyType SYMBOL, pAdjustMethod BH, pvalueCutoff 0.05, qvalueCutoff 0.05 (05_…R:309-318)
  - KEGG: organism hsa, SYMBOL→ENTREZ via bitr, BH, 0.05/0.05 (05_…R:327-352)
  - Hallmark: MSigDB collection H, `enricher`, BH, 0.05/0.05 (05_…R:129-139, 367-373)
  - test: paper "Fisher exact test", adjusted p ≤ 0.05 (l. 201-202; Fig. 4 legend "p.adjust ≤ 0.05"); clusterProfiler uses the one-sided hypergeometric test
  - background universe = UNSPECIFIED (not set in code or paper; tool default is all genes annotated in the database, not the genes tested)
  - minGSSize / maxGSSize = UNSPECIFIED (not set; tool defaults 10 / 500)
  - figure: terms with p.adjust ≤ 0.05, top `n_terms` = 10 per cell type × ontology by p.adjust (FigureS3-S5.R:6, 18-23), bubble plot sized by Count, coloured by −log10 p.adjust (FigureS3-S5.R:41-48; output names say top 10, l. 82-83); input `EnrichmentDownGO.csv` is a precomputed table not in the repository (l. 8)
- Seed: n/a

### Step 18: Hallmark GSEA [code-only]
- Tool: fgsea, version UNSPECIFIED
- Figure: none in paper (the Results Hallmark statements, R17, come from step 17 ORA)
- Path: branch(none in paper)
- Input: shrunken log2FC per class from step 15
- Output: Hallmark GSEA table per class
- Parameters: ranks = shrunken log2FC (mean per symbol); minSize 15, maxSize 500, eps 0 (05_…R:396-428)
- Seed: 123 set once at script start (05_…R:46)

### Step 19: Overlap with epilepsy-associated genes
- Tool: R (Figures/Figure2B.R, Figure3B.R, shared_epilepsy_DEGS.R); tables Metadata/DEG_EpilepsyPerCategory_{neurons,glial}.csv
- Figure: Fig. 2B, Fig. 3B; Supplementary dataset 4 (not supplied)
- Path: trunk
- Input: DEG lists (step 15); Zhang et al. 2024 list, 2,944 genes in categories 1–4
- Output: per-category tables of matched DEGs with log2FC in each class and direction (Metadata/DEG_EpilepsyPerCategory_{neurons,glial}.csv; Supplementary dataset 4, not supplied)
- Parameters:
  - match by gene symbol
  - direction consistency across classes (consistent up / consistent down / opposite)
  - display: glia panel 4 shows top 60 genes per category by mean absolute log2FC (Fig. 3 legend; Figure3B.R:27-32)
  - display: missing log2FC (not DE in a class) set to 0; genes ordered by mean log2FC (Figure2B.R:15, 26-30; Figure3B.R:16, 40-41)
  - [code-only] neuron–glia shared epilepsy DEGs: genes in both the neuronal and glial tables merged, category agreement checked, log2FC matrix across six classes drawn as a heatmap (shared_epilepsy_DEGS.R:32-80); no corresponding panel in the paper
  - Zhang et al. 2024 category sizes 167 / 363 / 974 / 1,440 (paper l. 219-223)
- Version: R, ggplot2, ComplexHeatmap versions UNSPECIFIED
- Seed: n/a
- Note: the input tables (Metadata/DEG_EpilepsyPerCategory_*.csv) are precomputed; the code that matched DEGs to the Zhang list is not in the repository.
- Paper vs code: paper gives 29 class-specific neuronal epilepsy DEGs, 5 unique to excitatory and 24 to inhibitory neurons (Results l. 228-229); repository table Metadata/DEG_EpilepsyPerCategory_neurons.csv (read by Figures/Figure2B.R:5) has 24 with log2FC 0 in inhibitory only (excitatory-only) and 5 with log2FC 0 in excitatory only (inhibitory-only), the reverse; published figures/tables follow undeterminable (Fig. 2B image not checked against the table). Marking: not scored (ground truth C row R14's class split is excluded from the rubric; R20 and R22 are unaffected).

### Step 20: Composition RE vs controls
- Tool: R (Figure2A_1.R, Figure3A_1.R)
- Figure: Fig. 2A (left), Fig. 3A (left)
- Path: trunk
- Input: step 5 labels for RE nuclei; consistent control nuclei from steps 9–10
- Output: per-sample class proportions within neurons and within glia; E/I ratio per sample
- Parameters: proportions per sample within neurons (exc/inh) and within glia; no statistical test stated; E/I ratio per sample = excitatory / inhibitory (paper l. 181-183)
- Seed: n/a

### Step 21: lncRNA DEGs [code-only]
- Tool: R (Figures/lncRNA_processing.R)
- Figure: none in paper
- Path: branch(none in paper)
- Input: `Total_lncRNA_{exc,inh}_DEA.csv`, DE tables for excitatory and inhibitory neurons (not in repository; lncRNA_processing.R:7-14)
- Output: lncRNA DEG lists, flagged for detection in Pfisterer controls
- Parameters: padj < 0.01, |log2FC| > 1, Type == "lncRNA" (lncRNA_processing.R:39-42)
- Seed: n/a

### Step 22: CellChat [code-only]
- Tool: CellChat v2.0 (README); Scripts/Analysis/06_runCellChat.R
- Figure: none in paper
- Path: branch(none in paper)
- Input: raw `filtered_feature_bc_matrix` per RE sample with labels from RE_FullHPA.csv (06_…R:19-40)
- Output: CellChat objects, global, per replicate and merged
- Seed: seed.use = 1 (06_…R:13, 197)
- Parameters: `NormalizeData(normalization.method = "LogNormalize", scale.factor = 10000)` (06_…R:137); CellChatDB.human (06_…R:185); identifyOverExpressedGenes/Interactions thresholds = UNSPECIFIED (called without arguments, 06_…R:189-191; tool defaults); smoothData with PPI_human_dense; computeCommunProb(type = "triMean", raw.use = FALSE, population.size = TRUE, nboot = 1000, seed.use = 1, Kh = 0.5, n = 1); BH adjustment of p-values; filterCommunication(min.cells = 10); FDR threshold 0.05 (06_…R:12-17, 185-205); objects global, per replicate, merged.

### Step 23: Recurrent neuron–glia interactions [code-only]
- Tool: Scripts/Analysis/07_CellChat_Filtering_bidirectional.R
- Figure: none in paper
- Path: branch(none in paper)
- Input: CellChat objects from step 22
- Output: neuron–glia interactions recurrent in both directions across RE samples
- Parameters: thresh = 0.05 (07_…R:139, 161)
- Seed: n/a

### Step 24: HiFi read mapping
- Tool: minimap2, version UNSPECIFIED (paper §Genomic variation analysis)
- Figure: none (feeds 25–26); Fig. 5A IGV coverage
- Path: trunk (data in SRA, not in GSE302285 GEO files)
- Input: PacBio Revio HiFi reads, P024 blood DNA, QV ≥ 20, ~30× target (paper l. 618-622)
- Output: aligned reads
- Parameters: reference GRCh38 (paper l. 623; patch/analysis set = UNSPECIFIED); preset = UNSPECIFIED
- Seed: n/a
- Note: no genomic-pipeline code in either repository (this and steps 25–29, 31–32 are [paper-only])

### Step 25: SNV calling
- Tool: DeepVariant, version UNSPECIFIED; model type = UNSPECIFIED (PACBIO model implied by data, not stated)
- Figure: none (feeds 27–28); R21
- Path: trunk
- Input: aligned HiFi reads (step 24)
- Output: SNV and small-indel calls
- Parameters: QUAL > 40 for SNVs assessed (paper l. 654)
- Seed: n/a

### Step 26: SV calling
- Tool: NGSEP v4.3.1 (paper l. 624-625)
- Figure: none (feeds 29–31); R23
- Path: trunk
- Input: aligned HiFi reads (step 24)
- Output: structural-variant calls (deletions, insertions, inversions)
- Parameters: all UNSPECIFIED; paper says indels up to ~20 kbp detected (l. 497)
- Seed: n/a

### Step 27: Annotation
- Tool: ANNOVAR and Ensembl VEP, versions UNSPECIFIED
- Figure: none (feeds 28–31)
- Path: trunk
- Input: variant calls from steps 25–26
- Output: annotated variants
- Parameters: CADD and AlphaMissense scores used in step 28 (source annotation, presumably dbNSFP 4.7a = UNSPECIFIED)
- Seed: n/a
- Model / reference: ClinVar v20240917, dbNSFP v4.7a, 1000 Genomes, gnomAD v4.1, RefGene (paper l. 625-626)

### Step 28: ACMG prioritisation
- Tool: manual / scripted filters, UNSPECIFIED
- Figure: Supp. Fig. S6
- Path: trunk
- Input: annotated SNVs and small indels (step 27)
- Output: prioritised variants with ACMG classification (R22, R24)
- Parameters (paper l. 627-655):
  - tier 1 (genotype-driven): ClinVar P/LP, or CADD phred > 20, or AlphaMissense P/LP
  - tier 2 (phenotype-driven): genes annotated with "epilepsy" or "seizure"; exclude gnomAD AF > 3 % or ClinVar B/LB; non-coding (intronic, UTR, upstream, synonymous): CADD phred > 15 or missing, and gnomAD AF < 1 %; screen against a 1,057-gene comprehensive epilepsy panel (panel source UNSPECIFIED)
  - then ACMG/AMP classification (Richards 2015)
- Seed: n/a

### Step 29: CNV / SV interpretation
- Tool: ClassifyCNV (version UNSPECIFIED) for deletions/duplications (Riggs 2020 standard); in-house workflow for other SVs (UNSPECIFIED, not in repository)
- Figure: Supp. Fig. S7B (*GPRIN1*); R24–R25
- Path: trunk
- Input: annotated SVs (steps 26–27)
- Output: classified CNVs/SVs and affected genes by epilepsy category (Supplementary dataset 5, not supplied)
- Parameters: minimum CNV size for ClassifyCNV, gene-overlap rule for "affected genes" = UNSPECIFIED; epilepsy categories from Zhang et al. 2024 (paper l. 349-355)
- Seed: n/a

### Step 30: SV summary
- Tool: R (Figures/FigureS7A.R), ggplot2 version UNSPECIFIED
- Figure: Supp. Fig. S7A
- Path: branch(Supp. Fig. S7A)
- Input: hard-coded counts of deletions, insertions and inversions by length bin and zygosity (FigureS7A.R:6-15)
- Output: bar chart of SV counts by type, length bin and zygosity (Supp. Fig. S7A)
- Parameters: length bins 1-10, 10-50, 50-100, 100-1000, 1000-10000, 10000-100000 bp (FigureS7A.R:7-8); dodged bars by zygosity, faceted by type (FigureS7A.R:48-50)
- Seed: n/a
- Paper vs code: paper gives 23.63 % heterozygous deletions and 22.67 % heterozygous insertions and "less than one thousand" events > 1 kbp, with no inversions mentioned (Results l. 330-334); code's hard-coded counts give 47.7 % and 44.9 % heterozygous, 2,477 deletions + insertions in the ≥ 1 kbp bins and 36 inversions, while matching the totals (233,302 deletions, 237,411 insertions) and 89.6 % at 1–10 bp (paper 89 %) (Figures/FigureS7A.R:6-15); published figures/tables follow code for Supp. Fig. S7A (plotted from the script) and paper for the text; which is correct cannot be told without the variant calls. Marking: R27 scores the totals only (both sides agree); the heterozygous share and the > 1 kbp count are not scored.

### Step 31: SV × DEG intersection
- Tool: UNSPECIFIED
- Figure: Fig. 5A (IGV with cDNA coverage of excitatory and inhibitory neurons)
- Path: trunk
- Input: SV calls (step 26) annotated (step 27); DEG lists from step 15 for all six classes
- Output: SVs falling in DEGs, with the DEG's class and direction (R26–R28)
- Parameters: overlap definition (exonic only vs gene body, any cell class) = UNSPECIFIED; paper says "exonic variants … compared against DEG lists" (l. 660-663) and also reports a 3′UTR insertion (*HCN1*); per-gene counts of exonic variants by zygosity and synonymous/non-synonymous (paper l. 660-661); "in at least one cell type (neuronal or glial)" (l. 366-367)
- Seed: n/a

### Step 32: Protein structure prediction
- Tool: AlphaFold Server; TM-align on the RCSB PDB server (paper l. 664-666); versions UNSPECIFIED
- Figure: Fig. 5B
- Path: branch(Fig. 5B)
- Input: full-length wild-type *RASA4* protein and the isoform lacking exon 17 (paper l. 369-372, 664-665); isoform/transcript IDs = UNSPECIFIED
- Output: predicted structures of wild-type and exon-17-deleted *RASA4* and their TM-align superposition (Fig. 5B)
- Parameters: AlphaFold model seed, model selected = UNSPECIFIED
- Seed: UNSPECIFIED

## C. Results and conclusions
| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | Sequencing yield and depth | 267 M (P010F) – 1.43 B (P020) reads; mean reads/cell 50,093 (P010F) – 257,152 (P025); saturation 58.6, 61.4 % (batch 1), 86.5, 91.3, 72.1, 89.9 % (batch 2) | 1 |
| R2 | Nuclei per sample after QC | 4,043 (P018) – 7,281 (P024); median UMI/cell 6,534 (P025) – 9,434 (P024); median genes/cell 2,508 (P025) – 3,295 (P024) | 2–3 |
| R3 | Nuclei assigned to a cell class | 29,053 (83.5 %); 334 non-brain removed; repo table holds 28,555 brain-class nuclei, which with the 334 non-brain (Figure1A.R "Others") gives 28,889 = the per-sample post-QC totals; 29,053 / 83.5 % not reproducible from the repository | 5 |
| R4 | Overall composition of RE nuclei | Oligodendrocytes 27.5 %, excitatory neurons 19.1 %, microglia 15.1 %, astrocytes 14.8 %, inhibitory neurons 12.5 %, OPC 9.8 % (denominator 28,889 including non-brain, see step 7) | 5, 7 |
| R5 | Per-sample variability | Oligodendrocytes mean ~27.1 % per sample, range 4.5 % (P018) – 63.51 % (P025), SD 22.3 %; astrocytes ~15.5 %, low in P024 and P025; microglia ~15.3 %; OPC ~9.9 % (SD 2.5 %); excitatory ~19.1 % (SD 7.9 %); inhibitory ~11.96 % (SD 5.5 %); neuron:glia 0.19 (P020) – 0.84 (P010F) | 7 |
| R6 | Repo per-sample counts (Exc/Inh/Astro/Micro/OPC/Oligo) | P010F 1342/644/1167/454/482/250; P010P 983/435/755/579/458/817; P018 692/682/906/941/500/182; P020 506/296/762/950/539/1994; P024 1519/1320/604/1000/647/2161; P025 467/222/82/452/213/2552 (Metadata/RE_FullHPA.csv) | 5 |
| R7 | Classification consistency, neuronal reference | 89.4 % (c_p4) – 97 % (GTS233) in controls; 92.8 % (HB53) – 97 % (ep_p3) in TLE | 9 |
| R8 | Neuronal sets compared | Pfisterer starting set 101,982 neuronal nuclei; RE 9,108 neurons (5,509 exc, 3,599 inh) vs 35,530 exc and 19,545 inh control neurons; TLE 22,464 exc (repo table: 24,427) and 16,976 inh | 9, 12 |
| R9 | Neuronal composition | ~60 % exc / 40 % inh in control, TLE and RE; control E/I ratio most variable (Biopsy 2.4, c_p3 0.6, CTR240 2.1, GTS233 4.8); P018 and P024 most distinct in RE | 20 |
| R10 | Glial reference | 108,638 SCNNC nuclei from 5 donors before filtering; consistency 80 % (H18.30.002) – 99 % (H19.30.004); 91,918 control glia: oligodendrocytes ~49 % (SD 14.2), astrocytes ~27 % (SD 8.1), OPC ~13.8 % (SD 4.8), microglia ~9.9 % (SD 4.9) | 10 |
| R11 | Microglia more abundant in RE | ~10 % more microglia (as share of glia) in every RE patient than in controls | 20 |
| R12 | Neuronal DEGs | 1,304 total (1,015 up, 289 down); excitatory 970 up / 271 down; inhibitory 776 up / 163 down; shared 731 up / 145 down; exc-specific 239 up / 126 down; inh-specific 45 up / 18 down | 15, 16 |
| R13 | Neuronal enrichment | 23 GO categories (padj ≤ 0.05): 17 for up (12 BP, 5 MF), 6 for down (4 BP, 2 MF); excitatory 13 up / 4 down, inhibitory 4 up / 2 down. Up in excitatory: homophilic cell adhesion via plasma-membrane adhesion molecules (protocadherins), sensory perception / taste receptors (*TAS2R* genes; KEGG agrees). Down in excitatory: cellular glucuronidation, uronic acid metabolism (KEGG agrees). Down in inhibitory: oxidoreductase activity | 17 |
| R14 | Neuronal epilepsy-gene overlap | 123 DEGs in Zhang list: 11 (~9 %) cat 1, 15 (~12 %) cat 2, 40 (~33 %) cat 3, 57 (~46 %) cat 4; shared genes consistent in direction; 29 class-specific (paper: 5 exc-only, 24 inh-only; repo table implies 24 exc-only, 5 inh-only); no opposite directions | 19 |
| R15 | Glial DEGs | 1,160 total (602 up, 558 down); 488 shared across classes (177 up, 311 down); class-specific: astrocytes 64 up / 169 down, oligodendrocytes 53 / 77, microglia 28 / 40, OPC 32 / 25 | 15, 16 |
| R16 | Glial enrichment, down | 217 GO categories across glia (206 down, 11 up). Down: astrocytes 65 BP, 46 CC, 39 MF; oligodendrocytes 14 BP, 19 CC, 2 MF; microglia 3 BP, 12 CC; OPC 6 CC. Themes: transporters, K+/Ca2+/Na+ transmembrane transport, neurotransmitter transport and secretion, modulation of synaptic signalling at glutamatergic and GABAergic synapses, mainly astrocytes and oligodendrocytes (Fig. 4 genes include *GABRA1*, *GABRG2*, *GABRB2*, *GRIN1*, *CPLX1*, *SYT7*, *RAB3A*, *BAIAP3*, *KCN* genes) | 17 |
| R17 | Glial enrichment, up | Astrocytes 2 CC, 4 MF; oligodendrocytes 2 MF; OPC 3 MF; microglia none. Taste receptor activity (*TAS* genes) and channel regulator activity (*SLC*, *KCN*) in OPC; haptoglobin–haemoglobin complex in astrocytes. KEGG: taste transduction in oligodendrocytes (fold enrichment 4.94); malaria and neuroactive ligand–receptor interaction for down genes in astrocytes and oligodendrocytes. Hallmark: TNF-α signalling via NF-κB and hedgehog signalling in astrocytes | 17 |
| R18 | Glial epilepsy-gene overlap | 154 DEGs: 18 (12 %) cat 1, 14 (9 %) cat 2, 42 (27 %) cat 3, 80 (52 %) cat 4; astrocytes 108, oligodendrocytes 91, OPC 75, microglia 66; class-specific: astrocytes 32, oligodendrocytes 20, OPC 13, microglia 8; no opposite directions | 19 |
| R19 | Named genes | Down in glia: *BAIAP3*, *GAD2*, *GABRA1*, *GABRG2*, *CPLX1*, *CRH*, *GABRR1*, *GRIN1*, *RAB3A*, *SYT7*, *VGF*; *HCN1*, *KCNG2*, *KSR2* down in astrocytes. Up in excitatory neurons: *TAS2R10, TAS2R13, TAS2R14, TAS2R30, TAS2R31, TAS2R4, TAS2R43, TAS2R46, TAS2R50, TAS2R9*, *NLRP7*, *TNFSF12*, *SOX11*, *TENM1*, *MYO16*; *RASA4* up in neurons; *TNFRSF25*, *PIK3R3* DE in specific classes | 15 |
| R20 | Joint embedding | Cells group by cell type, not by study | 11 |
| R21 | P024 genome, SNVs | 3,537,724 SNVs, 57.14 % heterozygous; > 80 % intergenic/intronic; 24,800 in coding exons | 25, 27 |
| R22 | Prioritised SNVs | *SPEN* NM_015001.3:c.3740G>T p.Ser1247Ile het, VUS (PM2); *ACADS* NM_000017.4:c.137G>A p.Arg46Gln het carrier, likely pathogenic (PM2, PP3, PM5, PP5) | 28 |
| R23 | Indels / SVs | 233,302 deletions, 237,411 insertions; het 23.63 % (del), 22.67 % (ins); 97.10 % intergenic/intronic; 89 % 1–10 bp; < 1,000 > 1 kbp (FigureS7A.R counts disagree on zygosity and > 1 kbp, see step 30); longest: 50,776 bp homozygous deletion chr16 centromere, 21,744 bp het deletion chr11 centromere | 26, 30 |
| R24 | *GPRIN1* in-frame deletion | NM_052899.3:c.693_716del p.Glu233_Lys240del, 24 bp, het, VUS (PM2, PM4) | 28 |
| R25 | Genes hit by SVs | 6,457 deletions in 5,027 protein-coding genes, 567 epilepsy-associated (42/66/166/293); 7,439 exonic insertions in 5,419 genes, 625 epilepsy-associated (32/88/195/310) | 30 |
| R26 | SV × DEG | 501 deletions and 508 insertions overlap 616 DEGs; 90 of these DEGs epilepsy-associated; 217 deletions and 464 insertions of 1–100 bp in epilepsy genes | 31 |
| R27 | *RASA4* deletion | 3,169 bp het deletion chr7:102,588,788–102,591,957, loss of exon 17 (PH domain); *RASA4* up in neurons; conformational change predicted | 31, 32 |
| R28 | *HCN1* insertion | 293 bp het insertion in 3′UTR chr5:45,257,947–45,258,240; *HCN1* down in astrocytes; also *KCNG2* deletion (chr18:79,826,424–79,826,490) and *KSR2* deletion (chr12:117,465,752–117,465,808), both down in astrocytes | 31 |
| C1 | Glia show clearer alteration of synaptic transmission than neurons, contrary to the initial expectation; glial downregulation of genes for synaptic modulation, inhibitory signalling, neurotransmitter transport and calcium signalling suggests glia help sustain cortical hyperexcitability in RE | R15–R19 | 15–19 |
| C2 | Upregulated bitter-taste receptor (*TAS2R*) genes in excitatory neurons, with *NLRP7* and *TNFSF12*, suggest a link to neuroinflammation (*TAS2R14*, *RASA4*, *HCN1* expression checked by RT-qPCR in an independent patient's resection; wet lab) | R13, R19 | 15, 17 |
| C3 | Increased microglial share in RE is consistent with a neuroinflammatory environment, though microglial DEGs did not include cytokines or interleukins | R11, R15 | 15, 20 |
| C4 | Part of the neuronal DE (e.g. *SOX11*, *TENM1*, *MYO16*) may reflect paediatric vs adult age rather than disease; glial DEGs lack known age signatures | R19 | 15 |
| C5 | Long reads reveal many indels and SVs; structural variants in DE genes (*RASA4*, *HCN1*, *KCNG2*, *KSR2*) and candidate variants (*GPRIN1*, *SPEN*, *ACADS*) are hypotheses; long reads are a viable route to genetic diagnosis | R21–R28 | 24–32 |
| C6 | The study is exploratory and hypothesis-generating; controls from public adult data limit inference | — | design |

## D. Provenance
- PDF pages for methods: pp. 16–20 (Methods, Statistics, Data and Code Availability); results pp. 3–13; Fig. 1 regions read from the PDF page 4 image (bar labels).
- Traceability: no supplement was supplied. Parameters were attributed to trunk steps only from the main-text Methods/Statistics and from scripts that build the trunk panels (05_runCellTypeDESeq2.R for DE and enrichment; Figure2B/3B/FigureS3-S5.R for the figure panels). CellChat (06/07), GSEA, lncRNA and normalisation/HVG parameters came from scripts with no corresponding paper panel and are kept on code-only branches; none was moved onto the trunk. Review pass (2026-11-11): every trunk parameter was re-checked; none is sourced from a supplement or Extended Data legend (none supplied), so no parameter was moved between trunk and branch.
- Least certain trunk parameters: (1) DEG padj cut-off (paper 0.01, code 0.05); (2) whether DE ran on ComBat-seq-corrected or raw pseudobulk, and with what design (paper "group (batch) and cell type", code per-class `~Group`); (3) the HPA reference values (nTPM per paper vs "Read count" in code) and the mapping of HPA types to six classes; (4) the neuronal control set entering DE (paper 9 controls; code 02/04 as written carries all 17 Pfisterer samples, 8 TLE labelled "Control").
- Supplementary files read: none supplied. Repository Metadata tables read (RE_FullHPA.csv, HCA_RE_CrossNonNeuronsFullHPA.csv, TLE_RE_CrossNeuronsFullHPA.csv, DEG_EpilepsyPerCategory_glial.csv, DEG_EpilepsyPerCategory_neurons.csv) and tabulated to check counts.
- Code files read: Scripts/Analysis/00 (QC, doublets), 01 (glial pseudobulk), 02 (neuronal pseudobulk), 03/04 (ComBat-seq, PCA), 05 (DESeq2, enrichment, GSEA), 06/07 (CellChat; parameters only), Scripts/Figures/Figure1A/1B, 2A_2-S10B, 3A_2, 2B, 3B, S3-S5, S7A, SharedDEG-AllCelltypes, shared_epilepsy_DEGS, lncRNA_processing (grep), README; scRANGE src/scRANGE.py (CLI entry), src/correlations/compute_correlations.py, src/utils/read_data.py, README, .python-version, uv.lock.
- Could not open or resolve: Supplementary Tables S1–S2, Supplementary Figures S1–S10, Supplementary datasets 1–6, Supplementary file 1 (RT-qPCR); data/GSE302285/background.md (per-series deposit description referenced by data_readme.md is absent); accessions for the Pfisterer and SCNNC datasets (paper gives none); t-SNE code; in-house SV workflow; genomic pipeline scripts (not in repository); HPA reference file (git-LFS pointer only in the scRANGE clone); the metadata file passed to 05_runCellTypeDESeq2.R and the precomputed figure inputs (shared-specific.csv, EnrichmentDownGO.csv, Total_lncRNA_*_DEA.csv, t-SNE coordinate files); code that matched DEGs to the Zhang list.
