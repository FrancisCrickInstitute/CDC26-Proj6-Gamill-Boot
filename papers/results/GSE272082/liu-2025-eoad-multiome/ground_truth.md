# Ground truth: Single-nucleus multiomics of sporadic early-onset Alzheimer's disease in three brain regions

Source: Liu A, Citu C, Enduru N, et al. Single-nucleus multiomics reveals the disrupted regulatory programs in three brain regions of sporadic early-onset Alzheimer's disease. Sci. Adv. 11, eadw4917 (2025). DOI 10.1126/sciadv.adw4917. Code: https://github.com/bsml320/snMultiome_seOAD at 04f30cabd0c91ff085f876dda46b6688023fa261 (default branch HEAD on 2026-11-11; the paper does not pin a commit, but this commit carries the repository tags `v1.0` and `on_publish`; the paper also cites Zenodo 10.5281/zenodo.16749335, which could not be fetched).

All sequencing data are from GSE272082 unless a step says otherwise. Code paths are relative to `code/snMultiome_seOAD/`. Notebook references are `notebook:cell` (0-based cell index).

## A. Workflow (decision level)

0. Input — the first code (`Notebook/01_snMultiome_new_preprocessing.ipynb`) loads, per library, the CellBender output h5 (RNA + ATAC features) plus the Cell Ranger ARC per-library `atac_peaks.bed` and `atac_fragments.tsv.gz` — state: ambient-removed RNA counts (CellBender), cell-called, not QC'd, not doublet-filtered; produced by the authors (22 libraries; the GEO deposit holds 21, as the vendor-filtered h5 + fragments, without the CellBender output) {trunk}
1. Align and count both modalities per library — Cell Ranger ARC 2.0.2 `cellranger-arc count`, GRCh38 [upstream] {trunk}
2. Remove ambient RNA background from the raw RNA matrix — CellBender [upstream] {trunk}
3. Build one common peak set from the 22 per-library Cell Ranger ARC peak files — `GenomicRanges::reduce`, keep peaks 20 bp < width < 10 kb [code-only] [paper≠code] {trunk}
4. Per-library object creation and QC filter — Seurat/Signac; genes in ≥1 % of cells; 200 < nFeature_RNA < 10,000 (paper: 7,500); nucleosome signal < 2.5; TSS enrichment > 2 [paper≠code] {trunk}
5. Remove high-mitochondrial nuclei — k-means (k = 2) on percent.mt, keep the lower-mean cluster [code-only] [paper≠code] {trunk}
6. Per-library doublet removal — DoubletFinder, PCs 1:10, pN 0.25, pK by max BCmetric, expected doublets 5 % [paper≠code] {trunk}
7. Merge libraries; add donor, region, diagnosis, batch; make a protein-coding-gene-only RNA assay used for all downstream RNA analysis [code-only for the protein-coding restriction] [paper≠code] {trunk}
8. Normalise and reduce — SCTransform (regress percent.mt), PCA 30 PCs; ATAC TF-IDF + SVD (LSI 2:50) {trunk}
9. Remove an outlier library found by pseudobulk PCA on RNA (UT2106, sEOAD PFC) — the GEO deposit already excludes it [upstream relative to the deposit] {trunk}
10. Integrate and build a joint embedding — Harmony on RNA PCA and on ATAC LSI, grouped by library; WNN graph (RNA 1:30, ATAC 2:50); SLM clustering {trunk}
11. Annotate major cell types by reference mapping — Seurat SCT anchor transfer from two references (Mathys 2019 PFC/ROSMAP, SEA-AD MTG); keep nuclei where both labels agree and both scores ≥ 0.95 {trunk}
12. Remove nuclei whose label disagrees with the majority label of their cluster, twice (RNA clusters res 2.8; WNN clusters res 1) [code-only] [paper≠code] {trunk}
13. Subclass annotation — scANVI (scvi-tools 1.0.3) on the SEA-AD reference {branch: fig. S2A}
14. Call peaks per major cell type and quantify — MACS2 via Signac `CallPeaks` grouped by cell type; blacklist removal; peaks × cells assay used for WNN and all chromatin analyses [paper≠code] {trunk}
15. Exclude endothelial cells and VLMC/pericytes (< 200 nuclei each) from downstream analysis {trunk}
16. Cell-type composition — scCODA (pertpy), between regions (PFC reference) and between diagnosis groups per region, OPC as reference type, FDR 0.05 {trunk}
17. Split into one object per region; log-normalise protein-coding RNA [paper≠code] {trunk}
18. Single-nucleus DE per cell type per region (sEOAD vs control) — MAST via Seurat `FindMarkers`, latent vars sex, age, batch; min.pct 0.25; Bonferroni-adjusted [paper≠code] {trunk}
19. Mixed-effect DE per cell type per region — glmmTMB negative binomial (nbinom1) with donor random intercept and log total-count offset, LRT against model without diagnosis; covariates sex, age, batch [paper≠code] {trunk}
20. Consensus sEOAD DEGs — significant (adj. P ≤ 0.05, |log2FC| ≥ 0.25) and same direction in both models {trunk}
21. Cross-region overlap of DEGs and comparison with published LOAD DEG lists {trunk (Fig. 2C); comparison with LOAD studies is branch: fig. S4B}
22. GO BP enrichment of up- and down-regulated DEGs per cell type per region — clusterProfiler `enrichGO`, BH, `simplify` [paper≠code] {trunk}
23. Pseudobulk DE robustness check — Seurat `AggregateExpression` by library, DESeq2 via `FindMarkers` {branch: fig. S4A}
24. Diagnosis × region interaction analysis and GO of interaction genes [paper-only; method not described] {branch: fig. S5B–D}
25. Power analysis — hierarchicell simulation per cell type and region {branch: data S4}
26. Annotate cell-type peaks — ChIPseeker (TSS ± 3 kb) and overlap with Li 2023 brain cCREs, ENCODE, SCREEN, psychSCREEN [paper≠code] {trunk}
27. Peak-to-gene links for each DEG set — Signac `LinkPeaks` (Spearman, ±500 kb, GC/accessibility/size-matched background), on the whole region object, BH on surviving links; keep score > 0.05 and BH P < 0.05 [paper≠code] {trunk}
28. Assign links to a cell type by requiring the peak to be called in that cell type's MACS2 peak set [code-only] [paper≠code] {trunk}
29. Annotate DEG-linked cCREs — ENCODE and psychSCREEN class (priority PLS > pELS > DNase-H3K4me3 > dELS > CTCF-only), sc-eQTL overlap {trunk}
30. Differential accessibility sEOAD vs control per cell type — Seurat `FindMarkers` LR test, latent vars batch and peak count {branch: fig. S6B}
31. Motif enrichment in DEG-linked cCREs — JASPAR 2024 CORE human (755 PFMs), Signac `AddMotifs` + `FindMotifs` (hypergeometric) against GC-matched background from cell-type-accessible peaks; links spanning > 3 kb only [code-only]; BH < 0.05; keep TFs expressed in > 25 % of the cell type [paper≠code] {trunk}
32. chromVAR motif activity and differential activity sEOAD vs control per cell type — Bonferroni < 0.05 {trunk}
33. TF footprinting for selected TFs, Tn5 bias-corrected — Signac `Footprint`/`PlotFootprint` by cell type × diagnosis {trunk}
34. Enhancer-driven GRN inference per region — SCENIC+ (pycisTopic topics, cisTarget + DEM on cell type × condition DARs, GBM region-to-gene and TF-to-gene) {trunk}
35. Prioritise eRegulons — keep positive region-to-gene links, drop extended eRegulons when a direct one exists, keep top 5 % / bottom 5 % TF–cistrome correlation (Rho) [paper≠code] {trunk}
36. Prioritise regulators whose motifs are enriched in DEG-linked cCREs; cross-region overlap; GO of DEG targets of RFX4 (astrocyte) and IKZF1 (microglia) in EC {trunk}
37. Differential cell-cell communication per region — MultiNicheNet 1.0.1, sample = library, groups sEOAD vs control, unadjusted P < 0.05, |logFC| ≥ 0.75, fraction ≥ 0.25, min 10 cells; top 25 LR pairs sent/received by astrocytes and microglia {trunk}
38. Ligand activity and regulatory potential to receiver DEGs — MultiNicheNet/NicheNet `make_ligand_activity_target_plot`; GO of targeted DEGs {trunk}
39. Chromatin erosion score — ChromHMM 18-state Roadmap reference per tissue {branch: fig. S2E}
40. LD expansion of 148 LOAD index SNPs — LDlinkR `LDproxy`, R² > 0.8 (code: ≥ 0.8; pop CEU, GRCh38) [paper≠code] {trunk}
41. Overlap of LOAD SNPs with DEG-linked cCREs; one-sided Fisher's test vs other cell-type peaks; Holm adjustment {trunk}
42. Overlap of DEG-linked cCREs with brain sc-eQTL (Fujita 2024) {branch: fig. S9B, S9C}
43. LD expansion of 5 EOAD index SNPs (P < 5 × 10⁻⁸) to 172 SNPs — LDlinkR `LDproxy_batch`, CEU, R² > 0.8 {branch: text only}
44. sLDSC heritability enrichment of DEG-linked cCREs per cell type and region, 25 GWAS, BH (FDR) per GWAS {trunk}
45. Cell type-specific cCREs (Seurat `FindAllMarkers` LR, Bonferroni < 0.01, |log2FC| ≥ 1) and sLDSC on them {branch: fig. S9D}
46. Confirmation of IKZF1 and SOX6 in an independent bulk RNA-seq dataset [paper-only; dataset not named] {branch: fig. S7J, S7K}
47. Robustness re-runs of the single-nucleus DE with alternative gene-detection filters (≥ 25 % in both groups; ≥ 50 % of all nuclei) [paper-only] {branch: text only}

Immunofluorescence of HLA-DRB1/IBA1 (Fig. 6D–F) is wet-lab and has no step here.

## B. Full parameter record

### Step 0: Input
- Tool: not applicable (data loading)
- Figure: none (feeds step 3)
- Path: trunk
- Input: per-library CellBender h5, Cell Ranger ARC `atac_peaks.bed` and `atac_fragments.tsv.gz`, listed in `Metadata.csv`
- Output: per-library count matrices (genes rows 1–36,601; ATAC rows after) and fragment objects
- Parameters: none beyond the file manifest (`01:1`)
- Seed: not applicable
- Loaded by: `Notebook/01_snMultiome_new_preprocessing.ipynb:1` (`Metadata.csv` manifest), `:4` (`Read_CellBender_h5_Mat(count.path)`; rows 1–36,601 = genes, remainder = ATAC), `:3` (`atac_peaks.bed`), `:5` (`atac_fragments.tsv.gz`).
- Object: one CellBender-corrected h5 per library plus the Cell Ranger ARC peaks and fragments; 22 libraries (the code merges 22 objects, `:7`).
- Already done to it: Cell Ranger ARC 2.0.2 alignment and counting to GRCh38 (paper §Joint single-nucleus multiome data processing); CellBender ambient removal on the raw droplet matrix (same section; ref. 24).
- Not yet done to it: QC filtering, doublet removal, normalisation, integration, annotation, outlier-library removal.
- Evidence: notebook cells cited above; paper Methods. GEO deposit (data_readme row 12, GSE272082): 21 libraries, 10x Multiome filtered h5 + fragments, 96,498 × 36,601, raw counts, no per-cell metadata. The 22nd library (UT2106) is removed in step 9 and is absent from GEO; the deposit carries vendor-filtered (not CellBender-corrected) counts.
- Accession: GSE272082.

### Step 1: Cell Ranger ARC [upstream]
- Tool: Cell Ranger ARC 2.0.2 (version source: paper §Joint single-nucleus multiome data processing)
- Figure: none (feeds step 0)
- Path: trunk
- Input: FASTQs (not deposited)
- Output: per-library raw and filtered matrices, peaks, fragments
- Parameters: command `cellranger-arc count` (paper); reference package build = UNSPECIFIED beyond "GRCh38" (36,601 genes in the deposit is consistent with GRCh38-2020-A)
- Model / reference: GRCh38 (paper)
- Seed: not applicable

### Step 2: CellBender [upstream]
- Tool: CellBender, version UNSPECIFIED (version source: UNSPECIFIED — not in paper or code)
- Figure: none (feeds step 0)
- Path: trunk
- Input: raw (all-droplet) RNA matrix per library
- Output: background-corrected count h5 (`cellbender_output` column of `Metadata.csv`)
- Parameters: expected cells, total droplets, FPR, epochs = UNSPECIFIED (no CellBender call in the repository)
- Seed: UNSPECIFIED
- Note: the deposit has no unfiltered droplet matrices, so an agent cannot repeat this step from GSE272082.

### Step 3: Common peak set [code-only]
- Tool: GenomicRanges `reduce` (R 4.3.2) (version source: R version from paper §Joint single-nucleus multiome data processing; GenomicRanges version UNSPECIFIED)
- Figure: none (feeds step 4)
- Path: trunk
- Input: 22 Cell Ranger ARC `atac_peaks.bed`
- Output: union peak set
- Parameters: keep peaks with width < 10,000 and > 20 bp (`01:3`)
- Source: `Notebook/01_snMultiome_new_preprocessing.ipynb:3`
- Seed: not applicable (deterministic)
- Paper vs code: paper does not describe a common peak set (Methods §Joint single-nucleus multiome data processing quantifies ATAC only after cell-type peak calling); code merges the 22 vendor peak files with `reduce` and keeps 20 bp < width < 10 kb (`01:3`); published figures/tables follow undeterminable (paper silent; this peak set only feeds per-library QC and no intermediate output is published). Marking: no rubric row scores this step.

### Step 4: Per-library QC filter
- Tool: Seurat 5.0.0, Signac 1.12.0 (paper)
- Figure: fig. S1A–D
- Path: trunk
- Input: step 0 objects
- Output: filtered per-library objects
- Parameters:
  - gene inclusion: `min.cells = round(ncol/100)` (genes detected in ≥ ~1 % of barcodes) (`01:4`, code-only)
  - ATAC assay quantified over the common peak set (step 3), `CreateChromatinAssay(min.cells = 10)`; annotation EnsDb.Hsapiens.v86, UCSC style, hg38 (`01:2`, `01:4`)
  - nFeature_RNA > 200 (paper; `01:4`)
  - nFeature_RNA < 10,000 (`01:4`); paper says < 7,500
  - nucleosome_signal < 2.5 (paper; `01:4`)
  - TSS.enrichment > 2 (paper; `01:4`)
- Seed: not applicable (deterministic)
- Paper vs code: paper 200 < nFeature_RNA < 7,500 (Methods §Joint single-nucleus multiome data processing); code nFeature_RNA < 10,000 (`01:4`); published figures/tables follow undeterminable (no per-library nuclei counts after this filter are published, and the final 76,173 also depends on later steps). Marking: P2 accepts either value (or 5,000–12,000, or justified) pending the user's decision.

### Step 5: Mitochondrial filter [code-only]
- Tool: base R `kmeans` (R 4.3.2, version source: paper)
- Figure: none (feeds step 6)
- Path: trunk
- Input: per-library objects after the step 4 filter
- Output: per-library objects without the high-mitochondrial k-means cluster
- Parameters: percent.mt from `^MT-` genes; `kmeans(percent.mt, centers = 2)`; keep the cluster with the lower centre (`01:4`)
- Seed: UNSPECIFIED (no `set.seed`)
- Paper vs code: paper only regresses percent.mt in SCTransform and describes no mitochondrial filter (Methods §Joint single-nucleus multiome data processing); code removes the high-mitochondrial `kmeans(centers = 2)` cluster per library (`01:4`); published figures/tables follow undeterminable (paper silent; no per-library counts at this stage are published). Marking: P5 accepts any mitochondrial filter or regression, so either side scores full pending the user's decision.

### Step 6: Doublet removal
- Tool: DoubletFinder, version UNSPECIFIED (version source: UNSPECIFIED — not in paper or code)
- Figure: none (feeds step 7)
- Path: trunk
- Input: each filtered library
- Output: per-library objects with doublets removed
- Parameters (code `01:4`, `01:6`; paper says "default parameters"):
  - pre-processing: LogNormalize, 2,000 vst HVGs, ScaleData, PCA, UMAP on PCs 1:10
  - `paramSweep(PCs = 1:10, sct = FALSE)`; pK = argmax BCmetric of `find.pK`
  - pN = 0.25; nExp = round(0.05 × nuclei) (no homotypic adjustment)
  - remove nuclei classified "Doublet"
- Seed: UNSPECIFIED
- Paper vs code: paper performs reference-based annotation and then DoubletFinder with "default parameters" (Methods §Joint single-nucleus multiome data processing); code removes doublets per library (`01:4`, `01:6`) before merging (`01:7`) and annotation (`01:23`–`01:25`); published figures/tables follow code (the merged object that feeds annotation is built from the doublet-filtered libraries; order only). Marking: no rubric row scores the order; T3 and P6 are unaffected.

### Step 7: Merge and protein-coding assay
- Tool: Seurat 5.0.0 `merge`, `JoinLayers` (version source: paper)
- Figure: none (feeds step 8)
- Path: trunk
- Input: 22 per-library objects after doublet removal
- Output: one merged Seurat object with library metadata and a protein-coding "PC" assay
- Parameters: cell ids prefixed with library id; metadata `individual_ID` (library), `batch` (2: UT04, UT09, UT2105, UT2106; 3: NIH04, NIH10, NIH13, NIH16; 4: NIH01–03, NIH17, NIH18, NIH28–30; 5: NIH05, NIH06, NIH11, NIH12, NIH14, NIH15), `diagnosis` (EOAD vs NCI), `regions` (`01:7`). A "PC" assay restricted to protein-coding genes from `Data/protein-coding_gene.txt` is created (`01:10`) and used for SCTransform, DE, motif-expression filters and CCC [code-only].
- Seed: not applicable
- Paper vs code: paper does not restrict RNA analyses to protein-coding genes (Methods §Joint single-nucleus multiome data processing is silent); code builds a protein-coding "PC" assay from `Data/protein-coding_gene.txt` (`01:10`) and every later RNA script reads it; published figures/tables follow code (DE, motif-expression and CCC scripts all use the PC assay). Marking: no rubric row scores this restriction.

### Step 8: Normalisation and dimension reduction
- Tool: Seurat 5.0.0 SCTransform (method glmGamPoi in the first pass), Signac RunTFIDF/RunSVD (version source: paper, Seurat 5.0.0 / Signac 1.12.0)
- Figure: fig. S2B–D (via step 10 UMAPs)
- Path: trunk
- Input: merged object (PC or RNA assay; ATAC assay on the common peak set)
- Output: SCT assay, PCA (30 PCs), ATAC LSI, UMAPs
- Parameters: SCTransform on PC assay, `vars.to.regress = "percent.mt"` (paper; `01:11`, `01:32`); PCA 30 PCs; UMAP on PCs 1:30 (paper); ATAC `FindTopFeatures(min.cutoff = 'q0')`, LSI dims 2:50 for UMAP (paper; `01:11`)
  - which assay at which pass (code): pass 1 before outlier removal, PC assay, `method = "glmGamPoi"` (`01:11`); pass 2 after removing UT2106, **RNA assay (all genes)**, `vars.to.regress = "percent.mt"`, no method argument (`01:18`) — this SCT assay is the query used for reference mapping in step 11; passes 3–5 after each clean-up, PC assay (`01:32`, `01:41`, `01:46`)
  - a separate log-normalised PC layer with 3,000 vst HVGs, ScaleData and 30 PCs is computed for marker plotting (`01:15`, `01:20`) (code-only)
- Seed: UNSPECIFIED (Seurat defaults not overridden)

### Step 9: Outlier library removal
- Tool: pseudobulk PCA on RNA (paper); code shows only the result
- Figure: none (feeds step 10)
- Path: trunk
- Input: merged, normalised object with 22 libraries
- Output: object with 21 libraries (UT2106 removed)
- Parameters: library UT2106 (sEOAD, PFC) removed (`01:17`); PCA settings UNSPECIFIED
- Note: GSE272082 has 21 libraries and lacks UT2106, so for an agent using the deposit this step is already done.
- Seed: UNSPECIFIED (PCA settings not given)

### Step 10: Integration and joint embedding
- Tool: Harmony 1.0.0 (paper); Seurat `FindMultiModalNeighbors`, `FindClusters`
- Figure: Fig. 1B; fig. S2B–D
- Path: trunk
- Input: normalised object (PCA, LSI)
- Output: Harmony reductions (harmony.rna, harmony.atac / harmony.CTpeaks), WNN graph, WNN and RNA clusters
- Parameters (`01:13`, `01:18`, `01:41`, `01:42`):
  - RNA: `RunHarmony(group.by.vars = "individual_ID", reduction = "pca", theta = 1)`, dims 1:30
  - ATAC: `RunHarmony(group.by.vars = "individual_ID", reduction = "lsi", project.dim = FALSE)`; UMAP dims 1:30 of harmony.atac
  - WNN: `reduction.list = (harmony.rna, harmony.atac/harmony.CTpeaks)`, `dims.list = (1:30, 2:50)`
  - Clustering: `FindClusters(graph = "wsnn", algorithm = 3)`, resolution 0.8 (first pass) and 1 (final); RNA clusters on SCT_nn at 0.8, 2.8, 1
- Discrepancy: the paper does not name the Harmony grouping variable; code integrates by library (`individual_ID`), not by donor or batch.
- Seed: UNSPECIFIED

### Step 11: Reference-based annotation
- Tool: Seurat `FindTransferAnchors` + `TransferData` (Seurat 5.0.0, version source: paper)
- Figure: Fig. 1B, 1C
- Path: trunk
- Input: integrated object after UT2106 removal; query assay = SCT computed on the full RNA assay (`01:18`), not on the protein-coding assay
- Output: per-nucleus labels from both references, kept where they agree with scores ≥ 0.95
- Parameters (`01:22`–`01:25`, `01:28`): `normalization.method = "SCT"`, `recompute.residuals = FALSE`, dims 1:30; two references: `Reference/02_reference_SEA_AD_1234_subclass.RData` (SEA-AD MTG, donors "1234" subset; Microglia-PVM → Microglia, VLMC → VLMC/Per) and `Reference/01_Reference_ROSMAP_Control.RData` (Mathys 2019 PFC controls; broad types Ex, In, Ast, End, Mic, Oli, Opc, Per); keep nuclei with identical predicted labels and both prediction scores ≥ 0.95 (paper "> 0.95")
- Model / reference: Mathys et al. 2019 (ref. 25) and SEA-AD, Gabitto et al. 2024 (ref. 26) (paper)
- Seed: UNSPECIFIED (no `set.seed`; anchor finding is deterministic given the inputs)
- Discrepancy: none of substance (≥ vs >).

### Step 12: Cluster-consistency clean-up [code-only]
- Tool: Seurat `FindClusters`, `RenameIdents`, `subset` (Seurat 5.0.0, version source: paper)
- Figure: Fig. 1B (final labels)
- Path: trunk
- Input: integrated object with reference-mapped labels (step 11) and clusters (step 10)
- Output: clean object with final labels in `cluster_celltype`
- Parameters: RNA Harmony clusters at resolution 2.8; each cluster renamed to the majority Mathys label; drop nuclei whose own Mathys label differs (`01:29`–`01:31`); re-run steps 8 and 10 (WNN with CTpeaks), WNN clusters at resolution 1, repeat the majority-vote filter (`01:41`–`01:45`); final label column `cluster_celltype`.
- Note (code as written): `01:29` computes RNA clusters at resolution 2.8 but then sets `clean$RNA_harmony_cluster <- integrated$seurat_clusters`, i.e. the cluster ids of the pre-filter object (last set by `FindClusters(graph.name = "wsnn", resolution = 0.8)` in `01:18`), and `01:30` takes the majority vote over that column. Which clustering the first vote actually used therefore depends on how Seurat matched the longer named vector; the second vote (`01:44`) uses `wsnn_res.1` unambiguously.
- The cell-type peak calling (step 14) is run between the two votes (`01:36`), on the labels from the first vote.
- Paper vs code: paper describes no cluster-majority clean-up after reference mapping (Methods §Joint single-nucleus multiome data processing); code removes label-discordant nuclei twice (`01:29`–`01:31`, `01:41`–`01:45`); published figures/tables follow code (Fig. 1B uses `cluster_celltype` set here), though which clustering the first vote used is undeterminable (see the note above). Marking: no rubric row scores this step; R1 and R2 depend on it indirectly.
- Seed: UNSPECIFIED (Seurat clustering default seed not overridden)

### Step 13: Subclass annotation
- Tool: scANVI, scvi-tools 1.0.3 (paper)
- Figure: fig. S2A
- Path: branch(fig. S2A)
- Input: `integrated_object_for_scvi_raw.h5ad` exported in `01:27`
- Output: subclass labels (fig. S2A)
- Parameters: all UNSPECIFIED (no scANVI code in the repository); reference SEA-AD subclasses (paper)
- Seed: UNSPECIFIED

### Step 14: Cell-type peak calling
- Tool: MACS2 via Signac `CallPeaks` (versions UNSPECIFIED) (Signac 1.12.0 per paper; MACS2 version source: UNSPECIFIED)
- Figure: Fig. 3A, 3B; feeds steps 26–45
- Path: trunk
- Input: clean object with `cluster_celltype` labels from the first majority vote and per-library fragments
- Output: cell-type peak set (`peak_called_in`) and CTpeaks peaks × nuclei assay
- Parameters: `group.by = "cluster_celltype"`, `combine.peaks = TRUE` (`01:36`), counted with `FeatureMatrix` into assay "CTpeaks" (`01:38`); peak-of-origin cell types kept in `peak_called_in` (`Results/CTpeaks_annotated.csv`). Blacklist removal (paper; code applies `keepStandardChromosomes` + `blacklist_hg38_unified` to a second, ungrouped peak set "peaks" in `01:39`; whether the CTpeaks assay was blacklist-filtered is not shown in code). Paper normalises with TF-IDF/LSI and reports UMAP on LSI 2:50.
- Seed: not applicable (deterministic)
- Paper vs code: paper removes peaks overlapping GRCh38 blacklist regions (Methods §Joint single-nucleus multiome data processing); code applies `blacklist_hg38_unified` only to the ungrouped "peaks" assay (`01:39`), while the "CTpeaks" assay used downstream (`01:36`, `01:38`) shows no blacklist step; published figures/tables follow undeterminable (`Results/CTpeaks_annotated.csv` was not checked against the blacklist). Marking: no rubric row scores blacklist removal; T6 is unaffected.

### Step 15: Exclusion of rare vascular types
- Tool: subset by label (no tool)
- Figure: Fig. 1B (counts); affects all downstream figures
- Path: trunk
- Input: final clean object, 8 cell types
- Output: object restricted to 6 cell types for DE and later analyses
- Parameters: endothelial (105 nuclei) and VLMC/pericytes (183 nuclei) excluded from DE and downstream analysis (paper Results, Fig. 1B; `cell.type_used` in `Script/02_DEG_analysis_*.R:71`)
- Seed: not applicable

### Step 16: Cell-type composition
- Tool: scCODA 0.1.9 (paper) via pertpy `pt.tl.Sccoda` (code; pertpy version UNSPECIFIED)
- Figure: Fig. 1E; fig. S3A–D; data S2
- Path: trunk
- Input: `clean_object_for_proportional_analysis.h5ad`
- Output: credible composition effects per region and diagnosis (data S2)
- Parameters (`Notebook/02_CellType_Proportion_analaysis_by_scCODA.ipynb:2,8,10,16,18`):
  - sample = `individual_ID` (library); cell type = `cluster_celltype` (all 8 types)
  - across regions: formula `C(regions, Treatment('PFC')) + C(diagnosis, Treatment('NCI'))`
  - within each region: formula `C(diagnosis, Treatment('NCI'))`
  - `reference_cell_type = "OPC"`; NUTS sampler; `set_fdr(est_fdr = 0.05)`
  - credible effect threshold reported as inclusion probability > 0.95 (paper Results)
- Seed: UNSPECIFIED

### Step 17: Region objects
- Tool: Seurat `subset`, `NormalizeData`, `ScaleData`, `FindVariableFeatures` (Seurat 5.0.0, version source: paper)
- Figure: none (feeds steps 18–45)
- Path: trunk
- Input: final clean object (all regions)
- Output: one object per region (PFC, EC, HIP) with log-normalised PC assay
- Parameters: subset by region; PC assay `NormalizeData(LogNormalize, scale.factor = 10000)`, `ScaleData`, 2,000 vst HVGs (`01:55`–`01:57`)
- Seed: not applicable
- Paper vs code: paper log-normalises with scale factor 1 × 10⁵ (Methods §Joint single-nucleus multiome data processing, MAST paragraph); code `NormalizeData(LogNormalize, scale.factor = 10000)` (`01:55`–`01:57`); published figures/tables follow code (this normalisation feeds MAST, step 18, and the log2FC values in data S3 follow it). Marking: P16 accepts either value pending the user's decision.

### Step 18: MAST DE
- Tool: MAST via Seurat `FindMarkers(test.use = "MAST")` (versions UNSPECIFIED) (Seurat 5.0.0 per paper; MAST version source: UNSPECIFIED)
- Figure: Fig. 2A–F; data S3
- Path: trunk
- Input: region object, PC assay (log-normalised data)
- Output: MAST DE tables per cell type and region
- Parameters (`Script/02_DEG_analysis_PFC.R:66–85`; EC/HIP identical):
  - genes pre-filtered to those detected in > 1 % of all nuclei of the region object (code-only)
  - `ident.1 = "EOAD"`, `ident.2 = "NCI"`, `group.by = "diagnosis"`, `subset.ident = <cell type>`
  - `min.pct = 0.25` (gene detected in ≥ 25 % of nuclei in at least one group)
  - `latent.vars = c("sex", "age", "batch")` (batch from step 7 metadata)
  - p_val_adj = Seurat Bonferroni over tested genes (paper: Bonferroni)
  - cell types: Astrocyte, Excitatory, Inhibitory, Microglia, Oligodendrocyte, OPC
- Seed: not applicable (deterministic)
- Paper vs code: paper tests genes present in at least 25 % of nuclei "in each of the two condition groups" (Methods §Joint single-nucleus multiome data processing); code `min.pct = 0.25` keeps genes at ≥ 25 % in either group, after a > 1 % pre-filter on all nuclei (`Script/02_DEG_analysis_PFC.R:66–85`); published figures/tables follow undeterminable (data S3 lists only significant genes, so the tested set cannot be checked). Marking: P13 accepts 10–30 % or justified and does not say which grouping rule applies; either side scores full pending the user's decision.

### Step 19: Mixed-effect DE
- Tool: glmmTMB (`family = nbinom1`), approach adapted from Libra (versions UNSPECIFIED) (version source: UNSPECIFIED — not in paper or code)
- Figure: Fig. 2A–F; data S3
- Path: trunk
- Input: raw counts of the PC assay for one cell type in one region
- Output: mixed-model DE tables per cell type and region
- Parameters (`Script/Mixed_model/mixed_model_ct_PFC.R:31,60–126,154`):
  - genes detected in > 25 % of nuclei of that cell type (all diagnoses together)
  - model `GENE ~ diagnosis + sex + age + batch + offset(log(total_counts)) + (1 | replicate)`, replicate = library id, total_counts = column sum + 1; null model drops diagnosis; LRT `anova(mod1, mod2)`; `REML = FALSE`; diagnosis reference = NCI
  - total_counts is the column sum of the count matrix after the > 25 % gene filter (the filter at `:93` precedes the offset at `:118`), not of all genes (code-only detail)
  - log2FC = log2 of mean expm1(log-normalised) in sEOAD minus control (Seurat `NormalizeData` defaults), computed on the same filtered gene set (`:134–145`, `:153`)
  - input object `./Data/cellbender_<region>_object_1.9.rds` (`:23`), a different saved version from the `cellbender_<region>_object_10.31.rds` used by MAST and all later scripts; contents of the two versions not shown
  - p_val_adj = BH (`p.adjust(method = "BH")`)
  - batch taken from `EOAD_biospecimen_metadata.csv$Batch` (MAST takes it from the step 7 labels)
- Seed: not applicable (deterministic fit)
- Paper vs code: paper Bonferroni-adjusted P < 0.05 in both models (Methods §Joint single-nucleus multiome data processing); code `p.adjust(method = "BH")` in the mixed model (`Script/Mixed_model/mixed_model_ct_PFC.R:154`); published figures/tables follow code (the consensus filter in `Figures/Figure_2_DEGs.ipynb:2–4` reads the stored BH-adjusted P). Marking: P14 accepts any FDR/FWER ≤ 0.05, so either side scores full pending the user's decision.
- Discrepancy (other): the paper's formula (typeset as an image, recovered from picture text) uses "Age at death" and "(1 | donor)"; code's random effect is per library, which within a region equals per donor.

### Step 20: Consensus DEGs
- Tool: R data-frame filtering and intersection (`Figure_2_DEGs.ipynb`)
- Path: trunk
- Figure: Fig. 2A, 2B; data S3
- Input: MAST tables (step 18) and mixed-model tables (step 19) per region
- Output: consensus DEG table per region (`Overlap_mast_mixed_<region>.csv`)
- Parameters (`Figures/Figure_2_DEGs.ipynb:2–4`): MAST p_val_adj ≤ 0.05 and |avg_log2FC| ≥ 0.25; mixed model p_val_adj ≤ 0.05 and |avg_log2FC| ≥ 0.25; keep gene × direction × cell type present in both. Paper: |log2FC| > 0.25.
- Note (code as written): cell 2 (PFC) writes its consensus table to `Overlap_mast_mixed_EC.csv`, which cell 3 (EC) then overwrites; the `Overlap_mast_mixed_PFC.csv` read by every downstream script is therefore not produced by the notebook as committed. The notebook also reads `MAST_major.cell.type_<region>.csv`, while `Script/02_DEG_analysis_*.R:106` writes `..._7.19.csv`. The PFC consensus rule is assumed to be the same as for EC/HIP.
- Seed: not applicable

### Step 21: Cross-region and cross-study overlap
- Tool: R `intersect`; VennDiagram (versions UNSPECIFIED)
- Figure: Fig. 2C; fig. S4B, S4C
- Path: trunk for the cross-region intersection (Fig. 2C, fig. S4C); branch(fig. S4B) for the comparison with LOAD DEG lists
- Input: consensus DEG tables of the three regions; published LOAD DEG lists
- Output: cross-region DEG intersections (Fig. 2C); overlap with LOAD lists (fig. S4B)
- Parameters: intersection of gene_direction_celltype across PFC, EC, HIP (`Figure_2_DEGs.ipynb:8,11`), further intersected with `sEOAD_deg.csv` (content UNSPECIFIED). LOAD lists from refs 7, 9, 25, 31; matching rules UNSPECIFIED.
- Seed: not applicable

### Step 22: GO enrichment of DEGs
- Tool: clusterProfiler 4.10.0 (paper), org.Hs.eg.db (org.Hs.eg.db version source: UNSPECIFIED)
- Figure: Fig. 2G
- Path: trunk
- Input: consensus DEGs per cell type, region and direction
- Output: GO BP term tables and the Fig. 2G heatmap
- Parameters (`Figure_2_DEGs.ipynb:12` symbol → ENTREZ mapping with `mapIds(org.Hs.eg.db, multiVals = "first")`; `:15` enrichment): `enrichGO(ont = "BP", pAdjustMethod = "BH", pvalueCutoff = 0.05, readable = TRUE)`, `qvalueCutoff` not set (UNSPECIFIED, tool default is 0.2), universe not set (paper: all GO genes); `simplify(ego)` with no cutoff argument (UNSPECIFIED in code, tool default is 0.7); run separately for up and down DEGs per cell type per region; terms with BH P < 0.05 reported (paper)
  - heatmap term selection (Fig. 2G): per cell type × region column, top 5 terms by q value (ties by P), kept if q value < 0.05; cells shaded by q value (`Figure_2_DEGs.ipynb:16–19`) (code-only)
- Seed: not applicable
- Paper vs code: paper "gene set enrichment analysis (GSEA)" with a `simplify` similarity cutoff of 0.8 (Methods §GO enrichment analysis); code over-representation with `enrichGO` and `simplify(ego)` with no cutoff argument, so clusterProfiler's default 0.7 applies (`Figures/Figure_2_DEGs.ipynb:15`); published figures/tables follow code (Fig. 2G is drawn from the `enrichGO` output in `:16–19`). Marking: T11 accepts any GO over-representation or GSEA tool; P17 does not address the cutoff, so either side scores full pending the user's decision.

### Step 23: Pseudobulk DE
- Tool: DESeq2 via Seurat `FindMarkers(test.use = "DESeq2")` (versions UNSPECIFIED) (Seurat 5.0.0 per paper; DESeq2 version source: UNSPECIFIED)
- Figure: fig. S4A
- Path: branch(fig. S4A)
- Input: region object, PC-assay counts per cell type
- Output: pseudobulk DE tables per cell type and region
- Parameters (`Notebook/02.6_pseudo_bulk_DEG_revision.ipynb:3,5,23`): genes detected in > 25 % of nuclei of the cell type; `AggregateExpression(group.by = c("individual_ID","diagnosis"))`; no covariates; significance p_val_adj ≤ 0.05 and |avg_log2FC| ≥ 0.25
- Seed: not applicable

### Step 24: Diagnosis × region interaction [paper-only]
- Tool: UNSPECIFIED (no Methods text, no code)
- Figure: fig. S5B–D
- Path: branch(fig. S5B–D)
- Input: UNSPECIFIED (no Methods text, no code)
- Output: interaction genes and their GO terms (fig. S5B–D)
- Parameters: model, test, thresholds, GO settings all UNSPECIFIED (no Methods text, no code)
- Seed: UNSPECIFIED

### Step 25: Power analysis
- Tool: hierarchicell (version UNSPECIFIED; Matrix ≤ 1.6-4 required) (Matrix requirement source: `02.7:0–1`)
- Figure: data S4
- Path: branch(data S4)
- Input: raw PC-assay counts per cell type and region
- Output: simulated power per cell type, region and fold change (data S4)
- Parameters (paper; `Notebook/02.7_Power_analysis.ipynb:7,8,10,11`): reference matrix = raw PC-assay counts of all genes for the cell type in the region (the > 25 % detection filter at `:7` is computed but only used to count genes, not to subset the matrix); `filter_counts()` with default arguments (`:8`); `compute_data_summaries(type = "Raw")` (`:8`); `power_hierarchicell(n_genes = 3000, n_per_group = 5 (PFC) or 3 (EC, HIP), foldchange = 1.5 or 2, pval = 0.05, cells_per_case/control = ceiling(mean nuclei per sample of that diagnosis))` (`:7`, `:10`, `:11`); values per cell type × region in data S4
- Seed: UNSPECIFIED (simulation; no `set.seed` in `02.7`)

### Step 26: Peak annotation and catalogue overlap
- Tool: ChIPseeker with TxDb.Hsapiens.UCSC.hg38.knownGene (versions UNSPECIFIED); GenomicRanges `findOverlaps`
- Figure: Fig. 3A, 3B
- Path: trunk
- Input: CTpeaks peak set with `peak_called_in`; external cCRE catalogues
- Output: overlap fractions and genomic-feature annotation (Fig. 3A, 3B)
- Note: ChIPseeker version and remaining arguments UNSPECIFIED.
- Paper vs code: paper annotates peaks with ChIPseeker and TxDb.Hsapiens.UCSC.hg38.knownGene, default TSS ± 3 kb (Methods §Open chromatin peaks annotations); code loads ChIPseeker but never calls `annotatePeak` (`Script/03*.R`, `Notebook/03_CTPeaks_annotation_revision.ipynb`), so the genomic-feature annotation is [paper-only]; published figures/tables follow undeterminable (no code produces Fig. 3B). Marking: no rubric row scores the annotation method; R17 scores only the reported percentages.
- Parameters: TSS region −3 kb to +3 kb (paper "default"); overlap fraction = number of peaks with ≥ 1 `findOverlaps` hit / number of peaks, computed for all peaks and per cell type (peaks whose `peak_called_in` contains that cell type) (`03_CTPeaks_annotation_revision.ipynb:4–5`); overlap = any overlap with Li et al. 2023 `cCREs.bed`, ENCODE `encodeCcreCombined.bb`, SCREEN `GRCh38-cCREs.bed`, psychSCREEN `all_bCREs.bed`, `neuron_bCREs.bed`, `glia_bCREs.bed` (`Notebook/03_CTPeaks_annotation_revision.ipynb`)
- Seed: not applicable

### Step 27: Peak-to-gene linkage
- Tool: Signac 1.12.0 `LinkPeaks` (paper; code)
- Figure: Fig. 3C; fig. S6A; data S5
- Path: trunk
- Input: whole region object (all cell types; the per-cell-type subset is commented out), SCT on PC assay (re-run inside the function), CTpeaks TF-IDF/SVD, `RegionStats` with BSgenome.Hsapiens.UCSC.hg38
- Output: peak-gene links per cell type and direction
- Parameters (`Script/03_Peak_gene_links_PFC.R` `get_link`): `genes.use` = consensus DEGs of one cell type and one direction; `method = "spearman"`; `score_cutoff = 0.05`; `pvalue_cutoff = 0.05`; distance = Signac default 5 × 10⁵ bp (paper states 5 × 10⁵); GC content, accessibility and peak width used for background matching (paper); then BH over the links that passed the nominal cut-offs, keep score > 0.05 and BH P < 0.05
- Seed: UNSPECIFIED (background peaks are sampled inside `LinkPeaks`; no `set.seed` in the script)
- Paper vs code: paper computes links per cell type with BH-adjusted P values "calculated in each region" (Methods §Peak-gene linkage analysis); code computes correlations across all nuclei of the region (cell-type subset commented out, `Script/03_Peak_gene_links_PFC.R:48`) and applies BH only over links that already passed nominal P < 0.05 within each cell type × direction run (`:90`); published figures/tables follow code (Fig. 3C and data S5 are built from this script's output). Marking: P19 says "thresholds within reason" and does not address the BH scope or the nuclei used; either side scores full pending the user's decision.

### Step 28: Cell-type assignment of links [code-only]
- Tool: GenomicRanges `%in%` on peak ranges (version UNSPECIFIED)
- Figure: none (feeds steps 29–44)
- Path: trunk
- Input: peak-gene links from step 27; cell-type peak sets from step 14
- Output: links assigned to cell types
- Parameters: keep a link for cell type X only if the peak is in the MACS2 peak set called in X (`get_clean_link`, `Script/03_Peak_gene_links_PFC.R`)
- Seed: not applicable
- Paper vs code: paper describes no attribution of links by peak-calling origin (Methods §Peak-gene linkage analysis); code keeps a link for a cell type only if its peak was called in that cell type (`get_clean_link`, `Script/03_Peak_gene_links_PFC.R:129`, applied at `:166`); published figures/tables follow code (the cell-type columns of data S5 come from this filter). Marking: P20 accepts any cell-type restriction and the notes leave it to the marker; either side scores full pending the user's decision.

### Step 29: Linked-cCRE annotation
- Tool: GenomicRanges `findOverlaps`, rtracklayer `import.bb` (versions UNSPECIFIED)
- Figure: Fig. 3D; fig. S6C–E; data S5
- Path: trunk
- Input: cell-type-assigned links (step 28); ENCODE, psychSCREEN and sc-eQTL tables
- Output: annotated link table per region (data S5)
- Parameters: ENCODE class per link chosen by priority PLS > pELS > DNase-H3K4me3 > dELS > CTCF-only > Other; brain sc-eQTL (`brain_sc_eqtl_sig.csv`) overlap requiring same gene and same cell type (`get_peak_annotation`)
- Seed: not applicable

### Step 30: Differential accessibility
- Tool: Seurat `FindMarkers(test.use = "LR")` (Seurat 5.0.0, version source: paper)
- Figure: fig. S6B
- Path: branch(fig. S6B)
- Input: region object, CTpeaks assay
- Output: DAR tables per cell type and region; proportion of linked peaks that are DARs (fig. S6B)
- Parameters (`Script/03_revision_DA_analysis_PFC.R:21–23,45–49`): CTpeaks assay re-normalised (TF-IDF, `FindTopFeatures(min.cutoff = 'q0')`, SVD); `min.pct = 0.01`; `latent.vars = c("batch", "nCount_CTpeaks")`; six cell types
  - DAR call for fig. S6B: `p_val_adj < 0.05` (Seurat Bonferroni), no fold-change threshold (`Notebook/03_CTPeaks_annotation_revision.ipynb:72`)
  - overlap with DEG-linked cCREs counted per link cell type as the number of linked peaks whose peak id is a significant DAR in any cell type of that region, divided by all linked peaks of that cell type (`03_CTPeaks_annotation_revision.ipynb:73–75`)
- Seed: not applicable

### Step 31: Motif enrichment
- Tool: Signac `AddMotifs`, `MatchRegionStats`, `FindMotifs`; TFBSTools `readJASPARMatrix` (Signac 1.12.0 per paper; TFBSTools version source: UNSPECIFIED)
- Figure: Fig. 3E; fig. S7A; data S6
- Path: trunk
- Input: cell-type-assigned links (step 28); region object with CTpeaks assay
- Output: enriched motif tables per cell type, region and direction (data S6)
- Parameters (`Script/03.2_Motif_analysis_PFC.R`):
  - PFMs `Data/JASPAR2024_hs_core_755.txt` (755 human CORE)
  - foreground: peaks of cell-type-assigned links for one cell type × direction with score > 0.05 and link `width > 3000` (code-only)
  - background: `AccessiblePeaks(idents = celltype)` matched on GC content by `MatchRegionStats(n = 50000)`
  - hypergeometric test (`FindMotifs`), keep `p.adjust < 0.05`
  - keep TFs whose gene is detected in > 25 % of nuclei of that cell type (PC counts) (`:176–194`)
  - TF name used for the expression filter = JASPAR motif name after removing the matrix ID; `str_split_fixed(..., "::", n = 1)` does not split heterodimer names, so a dimer motif (e.g. "FOS::JUN") passes only if the full string is a gene symbol, i.e. dimer motifs are in effect dropped (`:167–168`, code-only)
  - motifs added to the CTpeaks assay with `AddMotifs(genome = BSgenome.Hsapiens.UCSC.hg38, pfm = pfm)` (`:87`)
- Seed: UNSPECIFIED (`MatchRegionStats` samples background peaks; no `set.seed` in the script)
- Paper vs code: paper JASPAR 2020 CORE human, 755 TFs (accessed 9 March 2024), with no link-width restriction (Methods §Single-nucleus TF binding motif analysis); code reads `Data/JASPAR2024_hs_core_755.txt` (`Script/03.2_Motif_analysis_PFC.R:43`) and restricts the foreground to links wider than 3 kb (`:127`, code-only); published figures/tables follow code for the database (data S6 contains JASPAR 2024-only IDs, e.g. MA2326.1.IKZF2) and undeterminable for the width restriction. Marking: P21 accepts any JASPAR CORE vertebrate/human release pending the user's decision; no rubric row scores the width restriction.

### Step 32: chromVAR differential motif activity
- Tool: chromVAR via Signac `RunChromVAR`; Seurat `FindMarkers` on chromVAR z-scores (versions UNSPECIFIED)
- Figure: Fig. 4D, 4H
- Path: trunk
- Input: region object, CTpeaks assay and JASPAR motifs
- Output: chromVAR deviation z-scores and differential activity per cell type
- Parameters: sEOAD vs control within each cell type; Bonferroni < 0.05 (paper); test choice and covariates UNSPECIFIED (no chromVAR code in repository); background peaks UNSPECIFIED
- Seed: UNSPECIFIED (chromVAR background-peak sampling)

### Step 33: Footprinting
- Tool: Signac `Footprint` / `PlotFootprint` (Signac 1.12.0, version source: paper)
- Figure: Fig. 3F, 3G; Fig. 4D, 4H
- Path: trunk
- Input: region object, CTpeaks assay, fragments; selected TF motifs
- Output: footprint profiles by cell type × diagnosis
- Parameters: `PlotFootprint` with identities cell type × diagnosis (`cell_diag = paste(cluster_celltype, diagnosis)`), all 12 groups and each cell type's two groups, per region object (`Figures/Figure_3&4.ipynb:23–25`); Tn5 insertion bias correction (paper); TF list from `Results/LINK/TF_oi.csv` (not in repository)
  - the `Footprint()` computation itself is not in the repository: its arguments (motif set, assay, `in.peaks`, flank size, `compute.expected`) are UNSPECIFIED (tool defaults: upstream = downstream = 250 bp, `in.peaks = FALSE`, `compute.expected = TRUE`)
- Seed: not applicable

### Step 34: SCENIC+
- Tool: SCENIC+ with pycisTopic, pycistarget (cisTarget and DEM) (versions UNSPECIFIED; Python 3.8.18 per paper)
- Figure: Fig. 4B; fig. S7B–F; data S7
- Path: trunk
- Input: per-region RNA counts and ATAC fragments with cell-type and diagnosis labels
- Output: eRegulons with region-to-gene and TF-to-gene links (data S7)
- Parameters: number of topics, binarisation, DAR thresholds, motif collection, search space, GBM settings = UNSPECIFIED (no SCENIC+ code in the repository); run per region; motif enrichment on cell type- and condition-specific DARs (paper)
- Seed: UNSPECIFIED

### Step 35: eRegulon prioritisation
- Tool: R data-frame filtering of the SCENIC+ TF–cistrome correlation table (`Figure_3&4.ipynb:26`)
- Figure: Fig. 4B; fig. S7B, S7C, S7G; data S7
- Path: trunk
- Input: SCENIC+ eRegulon and TF–cistrome correlation tables (step 34)
- Output: prioritised eRegulons per region
- Parameters: keep positive region-to-gene correlations; drop extended eRegulons when a direct one exists (paper); keep TF–cistrome Rho in top 5 % and bottom 5 % (paper). Code implements this as fixed cut-offs: PFC Rho ≤ −0.66 or ≥ 0.89; EC ≤ −0.71 or ≥ 0.86; HIP ≤ −0.78 or ≥ 0.93 (`Figures/Figure_3&4.ipynb`, `Results/SCENIC/*_regulon.csv`).
- Seed: not applicable
- Paper vs code: paper keeps regulons in the top 5 % positive and bottom 5 % negative TF–cistrome Rho (Methods §Gene regulatory network inference; Results); code applies fixed per-region Rho cut-offs (PFC −0.66/0.89, EC −0.71/0.86, HIP −0.78/0.93) (`Figures/Figure_3&4.ipynb:26`); published figures/tables follow code (Fig. 4B is drawn after these cut-offs; whether they equal the 5 % quantiles was not checked). Same intent. Marking: P25 accepts any correlation-based activator/repressor selection, so either side scores full pending the user's decision.

### Step 36: Regulator prioritisation and target GO
- Tool: R `intersect`, Jaccard computed in R; GO tool UNSPECIFIED
- Path: trunk
- Figure: Fig. 4C, 4E–I; fig. S7G–I
- Input: prioritised eRegulons (step 35); enriched motifs (step 31); consensus DEGs (step 20)
- Output: key regulators per region, cross-region overlap, Jaccard matrices, target GO
- Parameters: regulators kept if motif enriched in DEG-linked cCREs (step 31); overlap across regions = intersection of TF names of the Rho-filtered tables (`Figures/Figure_3&4.ipynb:26–27`); Jaccard = |genes_i ∩ genes_j| / |genes_i ∪ genes_j| over `Gene` of each `Region_signature_name` in the SCENIC+ eRegulon table, for the Rho-filtered cistromes (`Figure_3&4.ipynb:28`); GO of DEG targets of RFX4 and IKZF1: BH < 0.05 (paper Results); no code for this GO in the repository, so tool and settings UNSPECIFIED (presumably as step 22)
- Seed: not applicable

### Step 37: MultiNicheNet
- Tool: MultiNicheNet 1.0.1 (paper), nichenetr (nichenetr version source: UNSPECIFIED)
- Figure: Fig. 5A, 5B; fig. S8A–D
- Path: trunk
- Input: region object, 6 cell types, PC assay counts as SingleCellExperiment
- Output: prioritised ligand-receptor tables per region
- Parameters (`Notebook/02.8_connect_to_nichenetR_revision.ipynb:5–9`): `sample_id = "individual_ID"`, `group_id = "diagnosis"`, `celltype_id = "cluster_celltype"`; covariates and batches NA; contrasts EOAD−NCI and NCI−EOAD; `min_cells = 10`; `min_sample_prop = 0.50`; `fraction_cutoff = 0.25`; `logFC_threshold = 0.75`; `p_val_threshold = 0.05`; `p_val_adj = FALSE`; `empirical_pval = FALSE`; `top_n_target = 250`; `scenario = "regular"`; `ligand_activity_down = FALSE`; top 25 LR pairs via `get_top_n_lr_pairs(…, 25, rank_per_group = FALSE)` with astrocytes or microglia as sender/receiver against Excitatory, Inhibitory, Microglia/Astrocyte (`02.8:17`)
- Model / reference: revision notebook uses `lr_network_human_allInfo_30112033.rds` (Zenodo 10229222) and `ligand_target_matrix_nsga2r_final.rds` (Zenodo 7074291); `Figures/Figure_5.ipynb` uses `lr_network_human_21122021.rds`
- `Figures/Figure_5.ipynb` (step-wise MultiNicheNet run, same thresholds: `min_cells = 10`, `logFC_threshold = 0.75`, `p_val_threshold = 0.05`, `fraction_cutoff = 0.25`, `p_val_adj = FALSE`, `top_n_target = 250`) additionally sets prioritisation weights `de_ligand = 1`, `de_receptor = 1`, `activity_scaled = 2`, `exprs_ligand = 2`, `exprs_receptor = 2`, `frac_exprs_ligand_receptor = 1`, `abund_sender = 0`, `abund_receiver = 0` (`Figure_5.ipynb:6–8`, code-only)
- Seed: not applicable (no stochastic step set in the notebook)
- Discrepancy: two prior LR networks in the repository; which version the published panels used is not determinable.

### Step 38: Ligand activity and targets
- Tool: MultiNicheNet 1.0.1 / nichenetr (version source: paper for MultiNicheNet); clusterProfiler `enrichGO`
- Figure: Fig. 5C–G; fig. S8E, S8F
- Path: trunk
- Input: MultiNicheNet output (step 37); consensus DEGs (step 20)
- Output: ligand activity and ligand-target plots; GO of targeted DEGs
- Parameters: modified `make_ligand_activity_target_plot` (`02.8:14`); ligand-target cutoff 0.2 (0 if ≤ 2 targets); targets restricted to receiver sEOAD DEGs — in `Figure_5.ipynb:6` the receiver DE table is subset to gene × direction × cell type in `Overlap_mast_mixed_EC.csv` before ligand activities are computed (`Figure_5.ipynb:7`) (code-only); ligand sets per panel via `get_top_n_lr_pairs(..., 5 or 4, sender, receiver)` (`02.8:20`, `02.8:46`)
  - GO of targeted DEGs (Fig. 5D, F, G): symbols → ENTREZ (`mapIds`, first match), `enrichGO(ont = "BP", pAdjustMethod = "BH", pvalueCutoff = 0.05, readable = TRUE)`, `simplify()` with no cutoff (UNSPECIFIED in code, tool default 0.7), run separately on up- and down-regulated targets; top 5 terms with p.adjust < 0.05 shown (`02.8:55–56`)
- Seed: not applicable

### Step 39: Chromatin erosion
- Tool: ChromHMM 18-state Roadmap model (`*_18_core_K27ac_hg38lift_mnemonics.bed`), per-region tissue code; scoring code in R with GenomicRanges and compositions (versions UNSPECIFIED)
- Figure: fig. S2E
- Path: branch(fig. S2E)
- Input: fragments of the final clean nuclei per library; Roadmap 18-state maps
- Output: per-nucleus erosion scores
- Parameters: score definition follows ref. 8 (Xiong 2023) (paper). Code (`Notebook/02.5_ChromHMM_enrichment_revision.ipynb`):
  - reference per region: Roadmap 18-state core-K27ac hg38-lifted mnemonics BED, chrM removed; E073 for PFC, E072 for EC, E071 for HIP (`:5–8`)
  - per nucleus (per library, barcodes of the final clean object): read the library's `atac_fragments.tsv.gz`, take both fragment ends as cut sites, count for each state `length(GenomicRanges::intersect(cutsites, state))` (`:5`); as written this counts reduced overlapping intervals rather than raw cut sites
  - per nucleus, divide the 18 counts by their sum (`:12`); CLR transform (`compositions::clr`) (`:13`); subtract each state's mean across nuclei (`:14`; written as `final3 - colMeans(final3)` on a nuclei × states data frame, which R recycles down the columns rather than by state)
  - erosion score = Σ repressive states (13_Het, 18_Quies, 12_ZNF/Rpts, 17_ReprPCWk, 16_ReprPC) − Σ active states (14_TssBiv, 11_EnhWk, 15_EnhBiv, 4_TssFlnkD, 7_EnhG1, 10_EnhA2, 2_TssFlnk, 3_TssFlnkU, 1_TssA, 9_EnhA1, 8_EnhG2) (`:15`)
  - plotted on the ATAC UMAP with TSS enrichment capped at 10 for the companion panel (`:16`)
  - no statistical test for "significantly elevated" erosion scores appears in the code; test UNSPECIFIED
- Seed: not applicable (deterministic)

### Step 40: LD expansion of LOAD SNPs
- Tool: LDlinkR `LDproxy`/`LDproxy_batch` (version UNSPECIFIED)
- Figure: Fig. 6A
- Path: trunk
- Input: 148 index SNPs from Kunkle 2019, Jansen 2019, Wightman 2021, Bellenguez 2022 (external)
- Output: expanded SNP table (3,180 SNPs) and its non-coding subset
- Parameters (`Notebook/03.3_linked_peaks_to_GWAS_SNPs.ipynb:1,6`): index SNPs = union of the lead-SNP columns of the four GWAS tables (`:1`); `LDproxy(pop = "CEU", r2d = "r2", genome_build = "grch38")` one SNP at a time, keep R² ≥ 0.8 (`:6`) (batch path in `:3–4` uses > 0.8)
  - coding filter: expanded SNPs overlapping any CDS of TxDb.Hsapiens.UCSC.hg38.knownGene (`cdsBy(txdb, by = "gene")`) are removed; the remaining SNPs are the "non-coding" set (`:9–10`)
  - the expanded SNP table loaded for the overlaps is `Results/AD_GWAS_SNP/EOAD_GWAS_SNP.csv` (`:7`); from the file name alone it cannot be confirmed that this is the LOAD-derived set
- Seed: not applicable
- Paper vs code: paper R² > 0.8 in phase 3 of the 1000 Genomes "European ancestry" panel (Methods §Genetic variant selection and LD expansion); code `LDproxy(pop = "CEU")` with R² ≥ 0.8 (`Notebook/03.3_linked_peaks_to_GWAS_SNPs.ipynb:6`; batch path `:3–4` uses > 0.8); published figures/tables follow undeterminable (the 3,180 expanded SNPs were not re-derived). Marking: T19 accepts any European panel; P28 does not address the panel, so either side scores full pending the user's decision.

### Step 41: GWAS SNP overlap and Fisher test
- Tool: GenomicRanges `findOverlaps`, base R `fisher.test`, `p.adjust` (R 4.3.2 per paper)
- Figure: Fig. 6B, 6C; fig. S9A
- Path: trunk
- Input: non-coding expanded LOAD SNPs (step 40); annotated link table (step 29); cell-type peak sets (step 14)
- Output: SNP-cCRE overlaps and Fisher test table per cell type and region
- Parameters: non-coding LOAD SNPs overlapped with cell-type DEG-linked cCREs (score ≥ 0.05, BH < 0.05); background = that cell type's peaks not linked to DEGs; `fisher.test(alternative = "greater")`; `p.adjust` default (Holm) (paper: Holm-Bonferroni < 0.05)
  - steps as coded (`03.3:22–25`): (i) recompute BH over all links in the region's annotated link table (all cell types and directions together) and keep score ≥ 0.05, BH < 0.05, for one cell type; (ii) background = MACS2 peaks whose `peak_called_in` contains that cell type, minus those linked peaks; (iii) a = linked peaks containing ≥ 1 non-coding SNP, b = linked peaks without, c = background peaks containing ≥ 1 SNP, d = background peaks without; (iv) one-sided Fisher on [[a, c], [b, d]]; (v) Holm over the accumulated table of all cell type × region tests (18 when the three regions are run in turn)
  - Fig. 6A/B overlaps use all rows of the annotated link table without a further score filter (`03.3:13–16`)
- Seed: not applicable

### Step 42: sc-eQTL overlap
- Tool: GenomicRanges `findOverlaps` (version UNSPECIFIED)
- Figure: fig. S9B, S9C
- Path: branch(fig. S9B, S9C)
- Input: annotated link table (step 29); Fujita et al. 2024 eSNPs
- Output: DEGs with cell type-matched eSNPs in linked cCREs
- Parameters: all significant eSNPs across seven cell types from Fujita et al. 2024 (ref. 61); matched on gene and cell type (step 29)
- Seed: not applicable

### Step 43: EOAD SNP expansion
- Tool: LDlinkR `LDproxy_batch` (version UNSPECIFIED)
- Figure: none (text only)
- Path: branch(text only)
- Input: 5 EOAD index SNPs (ref. 60)
- Output: 172 SNPs in LD
- Parameters: 5 index SNPs at P < 5 × 10⁻⁸ from Neupane et al. (ref. 60) (paper); code lists them as rs9268852, rs73199790, rs2075895, rs7108663, rs6656401 (`03.3:2`); `LDproxy_batch(pop = "CEU", r2d = "r2", genome_build = "grch38")`, keep R² > 0.8 (`03.3:3–4`; paper R² > 0.8)
- Seed: not applicable

### Step 44: sLDSC on DEG-linked cCREs
- Tool: sLDSC 1.0.1 (paper)
- Figure: Fig. 6G; data S10A
- Path: trunk
- Input: DEG-linked cCREs per cell type and region; GWAS summary statistics (data S9)
- Output: sLDSC enrichment tables (data S10A) and Fig. 6G heatmap
- Parameters: annotations = DEG-linked cCREs per cell type per region (score > 0.05, BH < 0.05), lifted to hg19 (`03.4` output paths `*_hg19`); 25 GWAS (4 LOAD, 12 immune-mediated, 9 psychiatric; data S9); BH (`method = "fdr"`) per GWAS; baseline model, LD reference, HapMap3 SNP set, window = UNSPECIFIED (no LDSC command in repository)
  - annotation BED per region × cell type keeps only linked peaks whose peak was called by MACS2 in that cell type (`peak_called_in` contains the cell type) (`03.4:9–10`)
  - result parsing: first row of each `.results` file (the annotation), columns Enrichment, Enrichment_p, Coefficient, Coefficient_z-score; FDR over the 18 cell type × region annotations within each GWAS (`03.4:22–23`); heatmap colour = coefficient z-score, star when coefficient z > 0 and FDR < 0.05 (one) or < 0.01 (two) (`03.4:24–25`)
  - liftover tool and chain file UNSPECIFIED
- Seed: not applicable (block jackknife is deterministic)

### Step 45: Cell type-specific cCREs and sLDSC
- Tool: Seurat `FindAllMarkers(test.use = "LR")` (Seurat 5.0.0, version source: paper; no code in repository); sLDSC 1.0.1 (paper)
- Figure: fig. S9D; data S10B
- Path: branch(fig. S9D)
- Input: CTpeaks assay; GWAS summary statistics
- Output: cell type-specific cCREs and their sLDSC results (data S10B)
- Parameters: `FindAllMarkers` (logistic regression, library-size adjusted), Bonferroni P < 0.01, |log2FC| ≥ 1 (paper); optional restriction to peaks called only in that cell type (`03.4:6`); sLDSC as step 44
- Seed: not applicable

### Step 46: Bulk RNA-seq confirmation [paper-only]
- Tool: UNSPECIFIED (dataset and DE method not named)
- Figure: fig. S7J, S7K
- Path: branch(fig. S7J, S7K)
- Input: independent bulk RNA-seq dataset (not named)
- Output: IKZF1 and SOX6 differential expression
- Parameters: dataset, DE method and covariates UNSPECIFIED; adjusted P < 0.05 (paper)
- Seed: UNSPECIFIED

### Step 47: Robustness of the DE gene filter [paper-only]
- Tool: MAST via Seurat `FindMarkers` as step 18 (assumed; no code in repository)
- Figure: none (text only, paper §Differential expression analysis)
- Path: branch(text only)
- Input: region objects, PC assay (as step 18)
- Output: DE tables under the alternative gene filters (not deposited)
- Parameters: alternative filters (i) gene detected in ≥ 25 % of nuclei in both groups, (ii) gene detected in ≥ 50 % of all nuclei regardless of condition (paper); other settings, and how "largely consistent" was assessed, UNSPECIFIED
- Seed: UNSPECIFIED

## C. Results and conclusions

| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | High-quality nuclei after QC and annotation | 76,173 nuclei from 21 libraries (9 donors) | 4–12 |
| R2 | Eight major cell types identified | Oligodendrocytes 36.3k, excitatory neurons 12.9k, astrocytes 9.3k, inhibitory neurons 7.3k, microglia 5.6k, OPCs 4.8k, VLMC/pericytes 183, endothelial 105 | 11–12 |
| R3 | Marker expression and accessibility confirm types | AQP4 (Ast), SLC17A7 (Exc), GAD2 (Inh), CSF1R and CD74 (Mic), MOBP (Oli), PDGFRA (OPC), FLT1 (Endo), PDE5A (VLMC/Per) | 11, 14 |
| R4 | Neurons have lower ATAC TSS enrichment and are excluded at higher rates | qualitative (fig. S1B) | 4 |
| R5 | Neurons less abundant in EC and HIP than PFC | inclusion probability: EC Exc 0.999, Inh 0.993; HIP Exc 1.0, Inh 1.0; others not credible (HIP Oli 0.876) | 16 |
| R6 | Excitatory neurons reduced in sEOAD PFC; no other credible diagnosis effect in any region | PFC Exc inclusion probability 0.982, log2FC −0.75; oligodendrocytes higher in sEOAD (EC 0.92) but not credible | 16 |
| R7 | Number of consensus sEOAD DEGs per region | PFC 1,269; EC 3,348; HIP 2,735 (gene × cell type) | 20 |
| R8 | DEGs per cell type (up/down) | PFC: Ast 112/97, Exc 125/104, Inh 104/322, Mic 93/49, Oli 113/67, OPC 44/39. EC: Ast 370/242, Exc 340/330, Inh 282/564, Mic 169/65, Oli 424/174, OPC 200/188. HIP: Ast 250/146, Exc 329/332, Inh 197/392, Mic 247/167, Oli 281/168, OPC 135/91 | 20 |
| R9 | Larger effect sizes in EC and HIP than PFC | more DEGs with \|log2FC\| > 1 in EC and HIP | 20 |
| R10 | Consistent DEGs across all three regions | 274 cell type-specific DEGs, 205 previously reported in LOAD PFC studies, 69 not | 21 |
| R11 | Named consistent DEGs | ZBTB16 up in microglia (all regions); CIRBP down and ITGB8 up in astrocytes; MAML2 down in oligodendrocytes; CXXC4 in excitatory neurons | 21 |
| R12 | Region-dependent DEG | GRM3 down in astrocytes in PFC and EC; up (legend) / not changed (text) in HIP | 20 |
| R13 | Overlap with LOAD PFC studies | 833 PFC DEGs consistent with previous LOAD snRNA-seq; 188 matching Anderson 2023 in same cell type and direction; MRAS up (Ast), CHORDC1 up and TP53TG5 down (Oli) in all studies | 21 (branch) |
| R14 | GO of DEGs | Inh up-DEGs enriched in synaptic terms ("modulation of chemical synaptic transmission", "regulation of trans-synaptic signalling") in all regions; Exc up-DEGs synaptic only in HIP; Mic up-DEGs "peptidyl-serine phosphorylation/modification" in EC and HIP not PFC; Inh down-DEGs "vesicle-mediated transport in synapse", "axonogenesis", "ATP metabolic process" | 22 |
| R15 | Pseudobulk DE finds fewer DEGs but top DEGs overlap same cell type and direction | qualitative (fig. S4A) | 23 |
| R16 | Interaction genes | VIPR1, NEUROD2 (Exc); SLC26A4, MPPED1 (Inh); FREM2, INPP5D, AKR1C3, HAPLN1 (Ast/OPC); Exc/Inh interaction genes enriched in trans-synaptic signalling and synapse organisation | 24 |
| R17 | Power limited in rare cell types | e.g. EC inhibitory neurons power 0.175 at fold change 1.5; HIP Exc 0.151; higher for abundant types and FC 2 | 25 |
| R18 | Peaks and catalogue overlap | 317,963 peaks; 74.62 % in Li 2023 brain cCREs, 61.29 % ENCODE, 91.66 % SCREEN, 48.06 % psychSCREEN; 11.26 % / 10.92 % in psychSCREEN neuron / glia cCREs; Exc peaks overlap neuron cCREs more, glial peaks glia cCREs | 14, 26 |
| R19 | Genomic distribution of peaks | 22.55 % within 3 kb of TSS, 46.00 % intronic, 24.18 % distal intergenic | 26 |
| R20 | DEG-linked cCREs | PFC 3,802 links (727 DEGs); EC 21,467 (2,475); HIP 15,268 (1,821); median cCREs per DEG 3 / 6 / 5; median Spearman 0.07 / 0.09 / 0.08 | 27–28 |
| R21 | Linked cCREs mostly distal enhancer-like; few are DARs | ENCODE dELS 52.33 % (PFC), 51.92 % (EC), 55.04 % (HIP) | 29–30 |
| R22 | Enriched TF motifs in DEG-linked cCREs | 207 motifs (BH < 0.05), 140 in multiple cell types; ZNF148 in all cell types; EGR1/3 in Exc; SPI1 and IKZF1 in Mic; ETV6 in Ast up-DEG cCREs in EC; KLF3 in Inh up-DEG cCREs in PFC; 189/207 (91.3 %) enriched in both up- and down-linked cCRE sets | 31 |
| R23 | Key regulators by region | 19 (PFC), 31 (EC), 16 (HIP); mean 877 regions and 279 genes per regulon; IKZF1 and FLI1 targets Jaccard > 0.5 in all regions | 34–35 |
| R24 | SCENIC+ network sizes | region-to-gene links 161,751 / 443,615 / 144,891 (PFC/EC/HIP), positive 73.51 / 68.46 / 72.00 %; regulon entries 57,719 / 147,712 / 51,896 | 34–35 |
| R25 | Eight regulators conserved across regions | RFX4 (Ast); FLI1, IKZF1, MEF2C, RUNX1, FOXN3, POU2F2 (Mic); SOX6 (OPC); RFX4 331 shared targets; IKZF1 377 shared EC–HIP vs 51 PFC–HIP | 35–36 |
| R26 | EC astrocyte and microglia activators | Ast: RFX4, PAX6, RFX2, EMX2, TCF7L2 regulate 101 up, 112 down DEGs; RFX4 chromVAR higher in sEOAD (BH P = 8.59 × 10⁻³²), regulon 661 genes incl. 82 up and 96 down DEGs, targets enriched in L-aspartate transmembrane transport, regulation of membrane potential, Wnt signalling; GFAP up. Mic: IKZF1 and FLI1 target 71 up, 19 down DEGs; IKZF1 46 up / 19 down, enriched in negative regulation of immune response, leukocyte-mediated immunity, immune response-activating signalling | 32–36 |
| R27 | IKZF1 up and SOX6 down in independent bulk RNA-seq | adjusted P < 0.05 | 46 (branch) |
| R28 | EC astrocyte signalling | all top 25 signals sent by astrocytes down in sEOAD; EFNA5→EPHA3/EPHA6 (Ast→Exc) down; PTN–PTPRS/PTPRB (Ast→Exc) down; A2M–LRP1 (Mic→Ast) down | 37 |
| R29 | Cross-region signals | PSAP–LRP1 (Mic→Ast) down in all three regions; TGFB1–ITGB8 (Mic→Ast) up in EC and PFC; more up-regulated signals in PFC | 37 |
| R30 | Ligand activity and targets | Ast ligands SLITRK2, EFNB2, OLFM2, EFNA5 with high activity on Exc DEGs; EGR1, EGR3, JUN predicted targets; Exc down targets enriched in neurotrophin signalling, peptidyl-serine phosphorylation, cell–matrix adhesion; Mic ligands PSAP, A2M (and HLA-DRB1) act on Ast DEGs; astrocyte targets overlapping astrocyte regulon targets: ADGRG1, AGT, AHNAK, ALDOC, BCL6, EGFR, ENO1, F3, FGFR3, HES1, SERPINE2, SLC1A3, SLC1A4, TIMP3, TUBB2B | 38 |
| R31 | Neuronal nuclei and overlapping ATAC clusters show higher erosion scores | qualitative | 39 (branch) |
| R32 | LOAD SNPs in DEG-linked cCREs | 148 index SNPs → 3,180 SNPs (98.2 % non-coding); 124 SNPs in cCREs linked to 23 DEGs; most for HLA-DRB1 and HLA-DRA (down) in microglia; rs9271058 in chr6:32607514–32607728 linked to HLA-DRB1 (Mic, EC); 43 SNPs in chr6:32603880–32604798 (HLA-DRB1-linked, contains IKZF1/FLI1 motifs); rs74685827 in microglia and astrocyte cCREs linked to SORL1 (HIP) | 40–41 |
| R33 | sc-eQTL overlap | cCREs linked to 703 DEGs contain ≥ 1 cell-type-matched eSNP; 94 DEGs with > 10 eSNPs; CLU (Ast, EC, down) with 4 astrocyte eSNPs | 42 (branch) |
| R34 | EOAD SNPs | 172 SNPs from 5 index SNPs | 43 (branch) |
| R35 | sLDSC on DEG-linked cCREs | no significant LOAD enrichment (BH P > 0.05); significant enrichment of schizophrenia and bipolar disorder (and other psychiatric) heritability in Exc and Inh DEG-linked cCREs | 44 |
| R36 | sLDSC on cell type-specific cCREs | microglia: LOAD, Crohn's disease, multiple sclerosis, rheumatoid arthritis, ulcerative colitis, vitiligo; Exc: psychiatric traits | 45 (branch) |
| R37 | GO of astrocyte sEOAD DEGs targeted by microglial ligands (EC) | down-regulated targets: peptidyl-tyrosine phosphorylation, astrocyte differentiation, axon guidance; up-regulated targets: estradiol response, immune modulation (top 5 terms, BH < 0.05; Fig. 5F, 5G) | 38 |
| R38 | DEG calls robust to stricter gene-detection filters | qualitative: fewer genes tested, number and identity of significant DEGs "largely consistent" (paper §Differential expression analysis) | 47 (branch) |
| C1 | sEOAD transcriptomic changes are cell type-specific and stronger (more DEGs, larger effects) in EC and HIP than PFC | R7–R9 | 18–20 |
| C2 | Synaptic signalling pathways are dysregulated in neurons and astrocytes, with region-specific patterns | R12, R14, R16 | 20–24 |
| C3 | Excitatory neuron loss in sEOAD PFC | R6 | 16 |
| C4 | sEOAD expression changes are linked to mostly distal enhancer-like cCREs with modest correlations | R20, R21 | 27–29 |
| C5 | Cooperative, cell type- and region-specific TF networks drive sEOAD changes; RFX4 in astrocytes and IKZF1 in microglia are key conserved regulators | R22–R26 | 31–36 |
| C6 | Glia-to-neuron signalling is altered (astrocyte signals down in EC; PSAP–LRP1 down in all regions; TGFB1–ITGB8 up) with downstream effects on synaptic and immune genes | R28–R30 | 37–38 |
| C7 | DEG-linked cCREs overlap LOAD risk loci (notably HLA-DRB1 in microglia) but are not enriched for LOAD heritability; they are enriched for psychiatric risk in neurons, suggesting a partly distinct genetic architecture for sEOAD | R32, R35 | 40–44 |
| C8 | Reduced HLA-DRB1 in sEOAD microglia (also supported by immunofluorescence, wet-lab, Fig. 6D–F: median 0.14 vs 0.18, P = 2.5 × 10⁻¹⁰⁰) | R32 and DE result | 20 |

## D. Provenance

- PDF pages for methods: main PDF pp. 13–16 (Materials and Methods); Results pp. 2–10; figure legends pp. 3–11; supplementary PDF (figure legends S1–S9, data S1–S10 legends). The mixed-model formula was typeset as an image; its text was recovered from the picture-text block in paper.md.
- Traceability:
  - Step 18 gene filter: Methods "≥ 25 % of nuclei in each of the two condition groups" (trunk Fig. 2A pointer "Materials and Methods") vs code `min.pct = 0.25`; both recorded, code value used for numbers.
  - Step 22 simplify cutoff 0.8: Methods §GO enrichment (pointer from Fig. 2G Results); code passes no cutoff; recorded as discrepancy.
  - Step 31 JASPAR version: Methods says 2020, code and data S6 use 2024; trunk follows code.
  - Step 13 scANVI subclass annotation is branch(fig. S2A) only; its parameters were not attributed to the trunk annotation (step 11).
  - Step 23 pseudobulk filter (> 25 % of cell type) and DESeq2 settings stay on the branch (fig. S4A); trunk DE (steps 18–20) uses MAST + mixed model only.
  - Step 45 FindAllMarkers thresholds (Bonferroni < 0.01, |log2FC| ≥ 1) are branch(fig. S9D) only and are not applied to trunk step 44.
  - Step 30 DA (LR, min.pct 0.01) is branch(fig. S6B); not used by trunk steps.
  - The 25 % expression filter for TFs (step 31) comes from Results and Methods §motif analysis and is a trunk parameter.
  - Reviewer check of supplement- and data-file-sourced trunk parameters: the supplementary PDF holds only figure and data legends (no methods), so no trunk parameter is sourced from it. Data-file-sourced trunk values are each reached by a Results pointer from the trunk panel: JASPAR 2024 motif IDs (step 31) from "Fig. 3E and data S6"; the 25 GWAS (step 44) from "Fig. 6G … (data S9)"; scCODA inclusion probabilities (step 16) from "Fig. 1E, fig. S3, and data S2". Code-sourced trunk parameters come from the scripts that produce the trunk panels (`01`, `02_DEG_analysis_*`, `Mixed_model`, `Figure_2_DEGs`, `03_Peak_gene_links_*`, `03.2_Motif_analysis_*`, `Figure_3&4`, `02.8`/`Figure_5`, `03.3`, `03.4`). The revision notebooks `02.6` (pseudobulk), `02.7` (power), `02.5` (erosion) and `03_revision_DA_analysis_*` feed branch panels only, and none of their values sits on a trunk step. No parameter was moved.
- Least certain trunk parameters: upper nFeature_RNA limit (7,500 vs 10,000); multiple-testing method for the mixed model (Bonferroni vs BH); log-normalisation scale factor (1e5 vs 1e4); whether blacklist removal was applied to the cell-type peak set; which clustering the first majority-vote clean-up used (step 12); the PFC consensus DEG file, which the committed notebook does not write (step 20).
- Supplementary files read: supplement.md (figure legends); data S1 (sample information), S2 (scCODA), S3 (DEG counts recomputed from the sheets), S4 (power), S9 (GWAS list); headers of S5, S6, S7, S8, S10.
- Code files read: `Notebook/01_snMultiome_new_preprocessing.ipynb` (QC, integration, annotation, peak calling), `Notebook/02_CellType_Proportion_analaysis_by_scCODA.ipynb` (composition), `Script/02_DEG_analysis_{PFC,EC,HIP}.R` (MAST), `Script/Mixed_model/mixed_model_ct_{PFC,EC,HIP}.R` (mixed model), `Figures/Figure_2_DEGs.ipynb` (consensus DEGs, GO), `Notebook/02.6_pseudo_bulk_DEG_revision.ipynb` (pseudobulk), `Notebook/02.7_Power_analysis.ipynb` (power), `Script/03_Peak_gene_links_{PFC,EC,HIP}.R` (links, annotation), `Script/03.2_Motif_analysis_{PFC,EC,HIP}.R` (motifs), `Script/03_revision_DA_analysis_{PFC,EC,HIP}.R` (DA), `Notebook/03_CTPeaks_annotation_revision.ipynb` (catalogue overlap), `Notebook/02.8_connect_to_nichenetR_revision.ipynb` and `Figures/Figure_5.ipynb` (MultiNicheNet), `Figures/Figure_3&4.ipynb` (footprinting, SCENIC+ post-processing), `Notebook/02.5_ChromHMM_enrichment_revision.ipynb` (erosion score, read in full by the reviewer), `Notebook/03.3_linked_peaks_to_GWAS_SNPs.ipynb` (LD expansion, Fisher), `Notebook/03.4_preparation&interpretation_LDSC_analysis.ipynb` (sLDSC inputs and result collation), `Figures/Figure_6.ipynb`, `Figures/Figure_1_celltype_marker_genes.ipynb` (skimmed).
- Could not open or resolve: Zenodo 10.5281/zenodo.16749335 (proxy policy denial); no code for CellBender, scANVI, SCENIC+, chromVAR (neither `RunChromVAR` nor the differential test), Signac `Footprint()`, ChIPseeker `annotatePeak`, the interaction analysis, the robustness DE re-runs (step 47), sLDSC commands and liftover, FindAllMarkers for cell type-specific peaks, the GO of RFX4/IKZF1 targets, or the bulk RNA-seq confirmation; input files referenced by the code (`Metadata.csv`, `EOAD_biospecimen_metadata.csv`, `sEOAD_deg.csv`, reference `.RData` objects) are not in the repository. No sessionInfo or environment file, so package versions not stated in the paper are UNSPECIFIED.
