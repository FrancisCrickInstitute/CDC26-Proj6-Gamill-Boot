# Ground truth: Cell types and adult neurogenesis in the human hippocampal-entorhinal system

Source: Franjic D, Skarica M, Ma S, et al. Transcriptomic taxonomy and neurogenic trajectories of adult human, macaque, and pig hippocampal and entorhinal cells. Neuron 110:452–469 (2022). DOI 10.1016/j.neuron.2021.10.036. Code: https://github.com/sestanlab/Hippocampus at d17dcd235e87b7baf0876d90c6e91259d096b3cc (default branch HEAD on 2026-11-11; not pinned by the paper).

The repository holds figure-level scripts only. Every script starts from an already-annotated object (`HIPEC.final.seu.01172021.rds` for human, `<Species>_DG_seu.rds` for each species' DG, `FourReg.<class>.final.01172021.rds` for the four-region comparisons). The preprocessing, integration, clustering, cleaning and annotation that produced those objects (steps 1–7) are described in the paper only; their parameters come from STAR Methods and, where the same helper functions are reused for later steps, are not attributed to steps 1–7. Two scripts the README names (`subset.all.R`, down-sampling; `calc.marker.cellregion.R`, per-region marker tables) are absent.

## A. Workflow (decision level)

0. Input — for the agent: GSE186538 human UMI counts for 219,058 nuclei plus per-nucleus metadata (and macaque/pig data, format unconfirmed); state: cell-called, QC'd, doublet-filtered, annotated, produced by the authors. For the code: the authors' final annotated Seurat objects (`HIPEC.final.seu.01172021.rds` etc.), same state. {trunk}
1. Quantify reads per nucleus and call cells — Cell Ranger 3.0.2 — GRCh38 Ensembl 98 with exon+intron (pre-mRNA) annotation; Mmul10 / susScr11 with RefSeq for macaque/pig [upstream] [paper-only] {trunk}
2. Remove low-quality nuclei — custom — mitochondrial fraction > 10 % removed (loose, to keep endothelial cells) [upstream] [paper-only] {trunk}
3. Normalise, select variable genes, integrate samples within species, embed — Seurat v3 — LogNormalize ×10,000; 2,000 vst HVGs; anchor integration (IntegrateData) across samples; PCA; UMAP [paper-only] {trunk}
4. Cluster — Seurat v3 — SNN graph on PCs with k = 25, modularity optimisation (FindClusters); resolution not stated [paper-only] {trunk}
5. Iterative cleaning — manual — remove clusters with high mitochondrial/ribosomal content and no clear markers, re-cluster; remove nuclei/clusters co-expressing markers of two major classes as doublets [upstream relative to deposit] [paper-only] {trunk}
6. Split into ExN / InN / NNC and re-embed and re-cluster each class separately — Seurat v3 — same procedure as 3–4 [paper-only] {trunk}
7. Annotate subtypes by marker genes and comparison to published datasets; merge a single-donor EGR1 granule-cell cluster into the SGCZ granule-cell cluster as a batch effect — manual — 69 subtypes (25 ExN, 23 InN, 1 Cajal–Retzius-like, 20 NNC) [paper-only] {trunk}
8. Build the taxonomy tree — R hclust — subtype mean log expression on the union of class-level HVGs, standardised, Euclidean distance, Ward.D2 [paper≠code] {trunk}
9. Relative contribution of subregions and donors to each subtype — custom — per-donor/region fraction normalised across donors/regions {trunk}
10. Major-class proportions per subregion — custom — mean ± SEM across donors {branch: Fig. S1C}
11. Match subtypes to Habib 2017 and Ayhan 2021 — custom — Pearson correlation of mean log expression over HVGs {branch: Fig. S1G–H}
12. Assemble DG datasets of four species and label the neurogenic lineage in pig and macaque — Seurat v3 — mouse Hochgerner 2018 datasets A and C; pig 30-min PMI animals only; nIPC/NB by canonical markers plus co-clustering with mouse; RGL by co-clustering with mouse RGL {trunk}
13. Four-species integration of all DG cells — Seurat v3 anchors (CCA) — per-batch HVGs, union of per-species integration features as anchors, 25 dims, reference batches mouse and HSB237 [paper≠code] {trunk}
14. Re-integration of astrocytes plus granule-cell lineage only — Seurat v3 anchors — 22 dims, reference batches juvenile mouse and HSB231 {trunk}
15. RNA velocity — velocyto + scVelo (dynamical); mouse realigned with STARsolo {branch: Fig. 2B arrows}
16. Pairwise human-vs-other-species integration of astrocytes + GC lineage — Seurat anchors and Harmony — human cells falling in the nIPC/NB domain selected by manual UMAP windows, union over all integrations = 20 cells {trunk}
17. Species-specific and conserved nIPC/NB markers — Seurat FindMarkers (Wilcoxon) — markers from mouse, pig, macaque; expression-ratio fold ≥ 1.2, Bonferroni filter, exclusivity filter; top 20 per type (cross-species similarity split out as step 39) [paper≠code] {trunk}
18. Inspect the 20 human candidate cells for marker co-expression — manual — 1 putative nIPC and 1 putative neuroblast {trunk}
19. Unbiased co-expression search for PROX1 with conserved NB markers across all cells of all species — custom — cell counted if all 4 of PROX1, DCX, CALB2, DPYSL3 (or ≥ 4 of 7 cell-cycle genes) have counts > 0 {branch: Fig. S2G–H}
20. Re-integrate human DG including previously removed doublets with mouse — Seurat v3 anchors — 1,750 features per species, dims 25, references MMBold and HSB237 {branch: Fig. S2I–J}
21. Integrate adult with fetal human DG (Zhong 2020) — Seurat v3 anchors — 2,000 features per age group, dims 30, no reference {branch: Fig. S2K–L}
22. Down-sample all species to a common depth — custom — scale factor from median total UMIs of granule cells relative to the shallowest dataset; per-cell UMI subsampling [code missing] {trunk}
23. DCX detection per cell type and species — custom — fraction with ≥ 1 and ≥ 2 DCX UMIs; composition of DCX+ cells by cell type; mean library-size-normalised expression {trunk}
24. Neuroblast-marker enrichment in DCX+ versus DCX− cells — AUCell + one-tailed Wilcoxon — DCX removed from each set; DCX+ NB (and NB + GC) vs DCX− GC; on down-sampled data {trunk}
25. Repeat 24 on non-down-sampled data — AUCell + one-tailed Wilcoxon — code runs all four species; legend shows human {branch: Fig. S3B}
26. DCX and lineage abundance across pig PMI groups — custom — per-sample detection ratio and normalised expression, mean ± SEM per PMI {branch: Fig. S3C}
27. Reanalyse Ayhan 2021 Gra.Neu.5 cluster — Seurat integration, oligodendrocyte-marker AUCell, Scrublet [paper≠code] {branch: Fig. S3S}
28. Cross-region subtype similarity network (HIP, EC, MTG, dlPFC) — Seurat FindAllMarkers + Jaccard of top markers + igraph — per class [paper≠code] {trunk}
29. Between-region ExN layer transition (HIP–EC, EC–MTG, MTG–dlPFC) — Jaccard of top markers, top 15 % links {trunk}
30. Neocortical upper/deep-layer and IT/non-IT marker expression across subtypes — custom — MTG-derived exclusive marker sets; 40 % quantile expression floor {branch: Fig. S4A–C}
31. HIP-ExN-specific genes — custom — detection-ratio criteria across subtypes of four regions [paper≠code] {trunk}
32. Temporal specificity of HIP-ExN genes in bulk developmental data — limma — region + region:time-group model; rank by HIP coefficient minus maximum of other regions [paper≠code] {trunk}
33. Integrate InNs of four regions — Harmony — per-dataset batches; check enrichment of InN SST ADAMTS12 in HIP {trunk}
34. Exclusive markers of InN SST ADAMTS12 — Seurat FindMarkers — HIP markers with ratio_fc ≥ 2.5, pct.2 ≤ 0.1 and ≥ 1.1 × the next HIP subtype, minus markers of MTG/dlPFC SST subtypes {trunk}
35. METTL7B expression by cell type in human, macaque, pig and mouse — hexbin mean expression on UMAP {trunk}
36. Co-expression of METTL7B with its protein interactors per subtype — custom — fractions of cells expressing METTL7B only, both, interactor only, neither {branch: Fig. S7A}
37. METTL7B-expressing cell enrichment in AD vs control (Mathys 2019 PFC; GSE188545 MTG) — two-sided Fisher's exact test {branch: Fig. S7C}
38. Bulk-tissue METTL7B expression across regions, primates and mammals {branch: Fig. 6B, S5E–F, S7B}
39. Cross-species similarity of cluster markers (Astro, nIPC, NB, GC) — Seurat FindMarkers output + custom overlap — top-N markers of species A found among markers of species B, averaged both directions [branch-only, split from 17] [paper≠code] {branch: Fig. S2F}
40. Cycling-OPC check in the four-species integration — manual UMAP window, OPCs inside the nIPC neighbourhood relabelled cycOPC [code-only] {branch: Fig. S2B–C}
41. DCX across development in bulk human and macaque tissue (Zhu 2018 / Li 2018) — log2(RPKM + 1) against log2 predicted post-conception days {branch: Fig. S3A}
42. Laminar astrocyte markers across HIP subregions, EC, MTG and dlPFC — dot plots of AQP4, GFAP, ID3, WDR49, CHRDL1, GRM3 per astrocyte subtype {branch: Fig. S4D}

## B. Full parameter record

### Step 0: Input
- Loaded by: `code/Hippocampus/MF1 related/plot.mf1.umap.R:6` and `plot.mf1.dendro.combo.R:6` (`HIPEC.final.seu.01172021.rds`); `MF2 related/inte.HRPM.all.share.seurat.R:19` (`<Species>_DG_seu.rds`); `MF5 related/plot.ExN.hip.marker.R:4`, `inte.InN.all.R:12` (`FourReg.ExN/InN.final.01172021.rds`).
- Object: for the agent, the GSE186538 deposit (human: 219,058 nuclei, raw UMI counts, per-nucleus metadata with 69 subtype labels; macaque and pig per the collection notes, format unconfirmed). For the code, one combined Seurat object per species/region set with metadata columns `samplename`, `region`/`region_new` (DG, CA24, CA1, SUB, EC; `eDG` for the DG-only donors), `group` (ExN/InN/NNC), `fig1cluster` (69 subtypes), `fig2cluster` (coarse DG classes), `inte.batch`, UMAP and PCA embeddings.
- Already done to it: Cell Ranger 3.0.2 counting and cell calling (paper §Single nuclei expression quantification); mito > 10 % removal (same §); iterative removal of low-quality clusters and manual doublet removal (paper §Normalization…); annotation (paper §Classification…). All by the authors.
- Not yet done to it (for an agent starting from the deposit counts): normalisation, feature selection, integration, clustering, annotation (labels must be ignored), all downstream analyses.
- Figure: none (feeds all steps)
- Path: trunk
- Seed: n/a (input)
- Evidence: data_readme row for GSE186538 (219,058 human nuclei, raw counts, per-cell metadata, 69 fine types) matches the paper's post-QC count (Results, p.453) and 69 clusters; scripts never call QC or clustering on raw data.

### Step 1: Read quantification and cell calling [upstream]
- Tool: Cell Ranger 3.0.2 (version source: paper §Single nuclei expression quantification; Key Resources Table)
- Figure: none (feeds step 2)
- Path: trunk
- Input: FASTQ (10x 3′ v3, HiSeq 4000)
- Output: per-library UMI count matrices
- Parameters:
  - reference = GRCh38, Ensembl release 98, combined exon–intron annotation (paper)
  - macaque = Mmul10, pig = susScr11, NCBI RefSeq annotation from UCSC (paper)
  - cell calling = Cell Ranger 3 enhanced cell calling (EmptyDrops-like comparison with ambient profile) (paper)
  - expected cells = 10,000 targeted (paper §Single nucleus microfluidic capture)
- Model / reference: as above
- Seed: n/a

### Step 2: Mitochondrial filter [upstream]
- Tool: custom (version: UNSPECIFIED)
- Figure: Fig. S1A–B (QC distributions)
- Path: trunk
- Input: step 1 matrices
- Output: nuclei with mito ≤ 10 %
- Parameters:
  - max mitochondrial fraction = 10 % (paper §Single nuclei expression quantification)
  - min genes / min UMIs per nucleus = UNSPECIFIED (not stated)
  - genes kept = UNSPECIFIED for the human pipeline (helper `seu_prepare` uses min.cells = 5, `Functions/hip.fun.R:137`, but it is not shown to be used for the human object)
  - mitochondrial gene set: `^MT-` plus macaque RefSeq names (`Functions/hip.fun.R:100–107`; [code-only], attribution to this step not shown)
- Seed: n/a

### Step 3: Normalisation, HVGs, within-species integration, embedding
- Tool: Seurat v3 (R 3.6.1) (version source: Key Resources Table; exact Seurat minor version UNSPECIFIED)
- Figure: Fig. 1B–D
- Path: trunk
- Input: filtered counts, split by sample/library
- Output: integrated PCA and UMAP
- Parameters:
  - normalisation = LogNormalize, scale.factor = 10,000 (paper §Normalization)
  - HVG = 2,000, vst (paper)
  - integration = FindIntegrationAnchors + IntegrateData across samples within species (paper); anchor dims = UNSPECIFIED; batch unit (donor, library or region-sample) = UNSPECIFIED
  - number of PCs = UNSPECIFIED
  - UMAP parameters = UNSPECIFIED for Fig. 1 (later integrations use umap-learn, correlation metric; not shown to apply here)
- Seed: UNSPECIFIED (`plot.mf1.umap.R:10` has `set.seed <- 42`, an assignment, only for plotting order)

### Step 4: Clustering
- Tool: Seurat v3 FindNeighbors / FindClusters (version source: Key Resources Table; minor version UNSPECIFIED)
- Figure: none directly (feeds 5–7)
- Path: trunk
- Input: step-3 integrated PCA of each species' object
- Output: cluster assignments feeding steps 5–7
- Parameters:
  - k.param = 25 (paper §Normalization)
  - algorithm = UNSPECIFIED (paper says only "optimized the graph modularity"; tool default is original Louvain, algorithm = 1)
  - resolution = UNSPECIFIED (helpers use 1.2 for cross-species integrations, `MF2 related/inte.new.fun.R:24`; not shown to apply here)
  - PCs = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 5: Iterative cleaning and doublet removal [upstream relative to the deposit]
- Tool: manual / Seurat v3 (version: UNSPECIFIED beyond v3)
- Figure: none (removed doublets reappear only in Fig. S2I–J)
- Path: trunk
- Input: step-4 clusters with QC metrics
- Parameters:
  - criterion 1 = clusters collectively high in mitochondrial and ribosomal genes without clear cell-type markers removed, then re-cluster (paper); quantitative cut-offs UNSPECIFIED
  - criterion 2 = nuclei/clusters co-expressing signatures of ≥ 2 major classes (ExN, InN, Astro, OPC, Oligo, immune, Vas) marked as doublets (paper); no doublet-detection software used for the authors' own data
  - number of iterations = UNSPECIFIED
- Output: 219,058 nuclei
- Seed: n/a (manual)

### Step 6: Per-class re-embedding and re-clustering
- Tool: Seurat v3 (version source: Key Resources Table)
- Figure: Fig. 4A, C, E (class UMAPs)
- Path: trunk
- Input: step-5 cleaned nuclei split into ExN, InN and NNC
- Output: per-class embeddings and clusters
- Parameters: "same procedure as above" (paper); class-level HVG sets are those stored in the PCA loadings of `HIPEC.<class>.final.rename.seu.rds` (`plot.mf1.dendro.combo.R:25–33`); counts, PCs, resolution = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 7: Subtype annotation
- Tool: manual (no software version applies)
- Figure: Fig. 1E, S1F
- Path: trunk
- Input: step-6 per-class clusters
- Parameters (paper §Classification of cell subtypes in human):
  - ExN = clusters with strong SLC17A7; GC = DG-dominated and PROX1; mossy cells = DG origin and ADCYAP1; CA3 = CFAP299 + SYN3; CA2 = CFAP299 + HGF; dorsal CA1 = GRIK1 + GRM3; ventral CA1 = ACVR1C + SYT13; Sub distal FN1, proximal ROBO1; EC L2 RELN+ (×2) and CALB1+, upper-layer LAMA3, PDGFD, IL1RAPL2, PCP4; middle–deep RORB, THEMIS, ADRA1A, TLE4; EC ExN also aligned to MTG ExN
  - three GC clusters initially (SGCZ, PDLIM5, EGR1); EGR1 cluster from one donor merged into SGCZ as batch effect
  - InN = high GAD1; major group by PVALB, SST, VIP, LAMP5; double-marker clusters assigned to the neighbour in the tree; remaining by LHX6 / NR2F2; name = group marker + top subtype marker; MEIS2 white-matter InN; CR = RELN + NDNF
  - NNC by SOX10, AQP4, PTPRC, RGS5; OPC PDGFRA (EGR1, GRIA4 subtypes), COP GPR17, Oligo MOBP (CPXM2, SLC5A11, LINC01098, LAMA2); Astro GFAP (deep/interlaminar) vs CHRDL1; Micro C1QB (P2RY12, CD83), Macro F13A1, Myeloid LYZ, T SKAP1; aEndo DKK2, Endo CLDN5+VWF, PC CLDN5+ABCC9, vSMC ABCC9+P2RY14, aSMC ACTA2+TAGLN, VLMC COL1A2+COL1A1
- Output: 69 subtypes listed in `plot.mf1.dendro.combo.R:11`
- Seed: n/a (manual)

### Step 8: Taxonomy tree
- Tool: R stats hclust (R 3.6.1; version source: Key Resources Table)
- Figure: Fig. 1E
- Path: trunk
- Output: hierarchical tree of the 69 subtypes
- Input: final human object, subtype labels
- Parameters:
  - expression = log(AverageExpression + 1) per subtype (`plot.mf1.dendro.combo.R:18`)
  - genes = union of HVGs of the ExN, InN and NNC objects (`plot.mf1.dendro.combo.R:25–33`)
  - standardisation = `scale(t(avg))` (each gene z-scored across subtypes), clipped to [−4, 4] (`plot.mf1.dendro.combo.R:53`)
  - distance = Euclidean; linkage = ward.D2 (paper §Tree construction; code `plot.mf1.dendro.combo.R:53–54`)
  - leaf order = dendrogram reordered to the fixed subtype order `cls_order` (`plot.mf1.dendro.combo.R:11, 58`) [code-only; display only]
- Seed: n/a (deterministic)
- Paper vs code: paper standardises subtype means "to mean of zero and variance of one within each subtype across the anchor genes selected in the previous integration step" (STAR Methods §Tree construction); code z-scores each gene across subtypes (`scale(t(avg))`), clips at ±4 and uses the union of ExN/InN/NNC HVGs (`MF1 related/plot.mf1.dendro.combo.R:25–33, 53`); published figures/tables follow code (the same script writes `cluster.dendrogram.pdf`, the Fig. 1E tree, `plot.mf1.dendro.combo.R:59`). Marking: T6 passes any hierarchical clustering of subtype profiles; either side scores full pending the user's decision.

### Step 9: Relative subregion/donor contribution
- Tool: custom (R dplyr; version UNSPECIFIED)
- Figure: Fig. 1E bars
- Path: trunk
- Input: final human object with `region_new` and `samplename`
- Output: per-subtype percentage contribution of each region and donor (bars beside the tree)
- Parameters: fraction of each subtype within each region (or donor), divided by the sum of those fractions across regions (donors), ×100 (`plot.mf1.dendro.combo.R:78–96`; paper §Relative cell cluster contribution); region column = `region_new` (DG, CA24, CA1, SUB, EC), donor column = `samplename` (`plot.mf1.dendro.combo.R:79, 89`)
- Seed: n/a (deterministic)

### Step 10: Class proportions per region
- Tool: custom (R dplyr; version UNSPECIFIED)
- Figure: Fig. S1C
- Path: branch(Fig. S1C)
- Input: final human object (`plot.sf1.proportion.R`)
- Output: mean ± SEM class fractions per region
- Parameters: `eDG` merged into DG; CR RELN NDNF counted as its own group "CR" rather than InN (`MF1 related/plot.sf1.proportion.R:7–8`) [code-only]; per region and donor, fraction of ExN/InN/NNC/CR; mean and SEM (sd/√n) across donors (`plot.sf1.proportion.R:36–44`)
- Seed: n/a

### Step 11: Match to published hippocampal datasets
- Tool: custom (R `cor`, Seurat v3 AverageExpression; versions as step 3)
- Figure: Fig. S1G–H
- Path: branch(Fig. S1G–H)
- Input: step-8 subtype mean expression; Habib 2017 and Ayhan 2021 count data
- Output: subtype-by-cluster Pearson correlation heatmaps
- Parameters:
  - our side: log(AverageExpression + 1) of the 69 subtypes (step 8 matrix, `plot.match.habib.R:7`); genes = HVGs stored in the PCA loadings of the full human object ∩ genes detected in the published data (`plot.match.habib.R:26–27`)
  - Habib 2017: counts LogNormalize'd with `seu_prepare` (`MF1 related/org.habib.R:18`); HIP samples only, where samples PFC2-A1/A2/A3/A5 are counted as HIP (`org.habib.R:32`) [code-only]; clusters "remove", ExN_PFC1/2 dropped; genes detected in ≥ 15 cells (`plot.match.habib.R:12–20`); NSC relabelled ependymal (`plot.match.habib.R:30`; paper §Global across-dataset comparison)
  - Ayhan 2021 (GSE160189): counts LogNormalize'd (`MF1 related/org.ayhan.R:41`); uses the step-27 integrated Ayhan object `Konopka.Inte.all.Seurat.2500` (`plot.match.ayhan.R:13`); genes detected in ≥ 20 cells (`plot.match.ayhan.R:16`)
  - similarity = Pearson correlation of log(mean + 1) (`plot.match.habib.R:33`; `plot.match.ayhan.R:32`; paper)
- Seed: n/a

### Step 12: Cross-species DG datasets and lineage labels
- Tool: Seurat v3 (version source: Key Resources Table)
- Figure: Fig. 2A, S2A
- Path: trunk
- Input: annotated DG objects of each species and Hochgerner 2018 mouse data
- Output: `<Species>_DG_seu.rds` with `fig2cluster` lineage labels
- Parameters:
  - mouse young adult = Hochgerner dataset C, P120–P132 (`MMBold`); juvenile = dataset A, P12–P35 (`MMByouth`) (paper §Integrate dentate gyrus)
  - pig = 30-min PMI animals only for four-species analyses (paper; Table S1)
  - pig/macaque nIPC = MKI67, CENPF, TOP2A; NB = DCX, CALB2, PROX1, plus co-clustering with mouse nIPC/NB on integration (paper §Classification of cell types in pig and rhesus macaque)
  - RGL = pig/macaque cells co-clustering with mouse RGL (8 pig, 7 macaque) (paper)
  - preprocessing of macaque/pig = "same procedures" as human (paper); parameters UNSPECIFIED
- Seed: UNSPECIFIED
- Discrepancy: Table S1 gives pig RGL counts summing to 12 across all PMIs (8 at 30 min) and macaque 7; consistent with the text for 30 min.

### Step 13: Four-species integration (all DG cells)
- Tool: Seurat v3 FindIntegrationAnchors / IntegrateData (version source: Key Resources Table); umap-learn (version UNSPECIFIED)
- Figure: Fig. 2A, S2B–C
- Path: trunk
- Output: four-species integrated embedding and clusters (`HRPM.all.seurat.expHVG.1500.slim.rds`)
- Input: `Mouse/Pig/Rhesus/Human_DG_seu.rds`
- Parameters:
  - per-batch HVGs = 2,500 vst for pig, macaque and human, each split by `inte.batch` (`MF2 related/get_hvg_exphvg.R:7–10`)
  - per-species integration features = 1,500 via SelectIntegrationFeatures; mouse (not split): FindVariableFeatures 1,500 on the whole object (`get_hvg_exphvg.R:27–36`)
  - human HVGs from the three five-region donors only (HSB231, HSB237, HSB628) (`get_hvg_exphvg.R:22`) [code-only]
  - anchor features = union of species HVG sets; genes kept = genes shared by all four species ∪ HVGs (`get_hvg_exphvg.R:17–19, 37–38`)
  - batches = `inte.batch` (per library/sample) (`inte.HRPM.all.share.seurat.R:32`)
  - anchor/integration dims = 1:25; reference batches = MMBold, HSB237 (`inte.HRPM.all.share.seurat.R:37`)
  - PCA = 50 PCs after ScaleData on integrated assay (`inte.new.fun.R:14–15`)
  - UMAP = dims 1:25, umap-learn, metric correlation (`inte.new.fun.R:19`)
  - clustering = k.param 25, resolution 1.2, n.iter 20 (`inte.new.fun.R:21–22`)
- Paper vs code: paper selects variable features with FindVariableFeatures "for each sample" and uses "the union of highly variable genes" as anchor features (STAR Methods §Integrate dentate gyrus data across species and developmental stages); code takes 2,500 vst HVGs per batch, reduces them to 1,500 SelectIntegrationFeatures per species (mouse 1,500 on the whole object), restricts human to donors HSB231/237/628, then takes the union across species (`MF2 related/get_hvg_exphvg.R:7–10, 22, 27–38`); published figures/tables follow code (the resulting `HRPM.all.seurat.expHVG.1500` object is what the Fig. 2A plotting script `plot.4sp.UMAP.R` loads). Marking: P8 requires restriction to shared genes and treats feature counts as a justified alternative; either side scores full pending the user's decision.
- Seed: UNSPECIFIED (no seed set in the script; Seurat functions' own defaults apply)

### Step 14: Re-integration of astrocytes + GC lineage
- Tool: Seurat v3 (version source: Key Resources Table)
- Figure: Fig. 2B
- Path: trunk
- Input: `<Species>_DG_seu.rds` subset to Astro/RGL/nIPC/NB/GC; full mouse object
- Output: integrated embedding of the astrocyte and GC lineage (`HRPM.GC.seurat.expHVG.1500.slim.rds`)
- Parameters: cells with `fig2cluster` in Astro, RGL, nIPC, NB, GC; mouse = full Hochgerner object (`Mouse_DG_full_seu.rds`); same HVG/gene sets as step 13; dims 1:22 (anchors and UMAP/clustering); reference batches MMByouth, HSB231; PCA/UMAP/clustering settings as step 13 (`MF2 related/inte.HRPM.GC.share.seurat.R:16–40`; `inte.new.fun.R:14–22`)
- Cell numbers in panel: mouse 3,700, pig 6,735, macaque 24,429, human 49,275 (Fig. 2B)
- Seed: UNSPECIFIED

### Step 15: RNA velocity
- Tool: velocyto (version UNSPECIFIED); scVelo (version UNSPECIFIED); STARsolo (version UNSPECIFIED) for mouse realignment; SeuratDisk for h5Seurat → h5ad conversion (`pre_scvelo_data.R:5, 32–33`, run under an "R4" conda env, line 1) [code-only]
- Figure: Fig. 2B arrows
- Path: branch(Fig. 2B arrows)
- Output: velocity streams on the step-14 UMAP
- Input: velocyto loom spliced/unspliced matrices restricted to the step-14 cells of each species, with the step-14 PCA and UMAP embeddings attached (`MF2 related/pre_scvelo_data.R:13–27`)
- Parameters: `scv.pp.filter_and_normalize(min_shared_counts=5, n_top_genes=1000)` for human, pig, macaque (`velo.human.py:19`, `velo.pig.py:20`, `velo.rhesus.py:18`) and `n_top_genes=2000` for mouse (`velo.mouse_middle.py:19`); `scv.pp.moments(n_pcs=30, n_neighbors=20)`; `recover_dynamics(max_iter=200)`; `velocity(mode='dynamical')`; `velocity_graph`; embedding = step-14 UMAP (`velo.human.py:20–27`)
- Seed: UNSPECIFIED
- Not attemptable from the deposit (needs BAM files).

### Step 16: Pairwise integrations and candidate human cells
- Tool: Seurat v3 anchors; Harmony (version UNSPECIFIED); umap-learn
- Figure: Fig. 2C, S2D
- Path: trunk
- Input: step-14 inputs, one human–other-species pair at a time
- Parameters:
  - pairs: human vs juvenile mouse, adult mouse, pig, macaque (`plot.pairwise.inte.R:10–13`)
  - cells: Astro, RGL, nIPC, NB, GC (`inte.HRPM.GC.pair.share.R:25, 68`)
  - per-batch HVG 2,500 (mouse unsplit); per-species features 1,500, human features excluding HSB179/181/282; union as anchors; genes = shared ∪ HVGs (`inte.HRPM.GC.pair.share.R:31–63`)
  - Seurat: dims 1:25; references (MMBold|p41_h0|RMB2_1, HSB237) (`inte.HRPM.GC.pair.share.R:74–77`); juvenile mouse pair references MMByouth, HSB237 (`inte.HM.GC.pair.share.R:75`)
  - Harmony: ScaleData split by batch, do.center = FALSE, PCA on HVGs, RunHarmony theta = 2, lambda = 0.9, sigma = 0.1, dims 1:25; UMAP and neighbours on 30 Harmony dims, umap-learn correlation; k 25; resolution 1.2, n.iter 20 (`inte.HRPM.GC.pair.share.R:79`; `inte.HM.GC.pair.share.R:77`; `inte.new.fun.R:49–54`)
  - candidate selection = human cells inside hand-set UMAP rectangles (x-min, x-max, y-min, y-max) around the nIPC/NB domain: Seurat — juvenile mouse (2.5, 15, 5, 11), adult mouse (0, 10, 6, 15), pig (−1, 9, 6, 15), macaque (1.75, 7, 8.5, 11.5); Harmony — (−1.5, 11, 3.8, 15), (0, 10, 6, 15), (−0.8, 9, 4.3, 15), (1, 5, −1, 1.5) (`plot.pairwise.inte.R:110–129`); four-species step-14 integration (0, 10, 6, 13) (`plot.pairwise.inte.R:141–152`); union of all (`plot.pairwise.inte.R:159–165`) [code-only detail; coordinates are specific to the authors' embeddings]
- Output: 20 human cells (paper Results)
- Seed: UNSPECIFIED

### Step 17: nIPC/NB marker sets
- Tool: Seurat v3 FindMarkers (Wilcoxon) (version source: Key Resources Table)
- Figure: Fig. 2C, S2E, S2G
- Path: trunk
- Input: `<Species>_DG_seu.rds` for mouse, pig, macaque (Astro/RGL/nIPC/NB/GC)
- Output: exclusive nIPC/NB marker sets (`Markers.RPM.exclu.rds`) and conserved sets
- Parameters:
  - per species (mouse, pig, macaque), Astro/RGL/nIPC/NB/GC cells, genes shared by all four species; clusters with < 10 cells skipped; `logfc.threshold = 0.1, min.pct = 0.05, only.pos = TRUE, max.cells.per.ident = 1000`, each cluster vs the rest (`MF2 related/get_markers.R:13–36`)
  - ratio_fc = (pct.1 + 0.01)/(pct.2 + 0.01) ≥ 1.2; Bonferroni-adjusted p ≤ 0.05; ranked by avg_logFC (`get_markers.R:35, 110–114`)
  - exclusivity: detection ratio in the type ≥ 1.2 × maximum ratio of the other types and maximum other ratio ≤ 0.125, using per-type detection ratios from clusters with ≥ 20 cells (`get_markers.R:67–79, 116–118`)
  - NB: top 20; nIPC: top 10 cell-cycle (Seurat `cc.genes`) + top 10 non-cell-cycle genes (`get_markers.R:120–127`)
  - Fig. 2C panel also shows two hand-curated sets: "proliferative" GFAP, HOPX, NES, TFAP2C, ASCL1, EOMES, NEUROG2 and "neuroblast" DCX, NEUROD1, SOX11, CALB2, IGFBPL1, FXYD7 (`plot.mar.cbn.R:11`; paper legend: categories annotated manually from Hochgerner 2018, Berg 2019)
  - conserved markers (Fig. S2G): same ratio_fc/p filters; ratio in the type ≥ 1.25 × maximum ratio of Astro/RGL/GC; markers shared by ≥ 2 species, ranked by summed within-species rank, top 20 per combination; NB_RMP removed from the pairwise NB sets (`get_markers.R:150–192`)
  - RGL in pig/macaque and nIPC in pig excluded (too few cells) (paper)
- Seed: UNSPECIFIED (not set in code; `max.cells.per.ident` subsampling uses the tool default random.seed = 1)
- Paper vs code: paper keeps markers with expression-ratio fold change ≥ 1.2 and Bonferroni-adjusted p ≤ 0.01, top 20 (STAR Methods §Comparison of subtype markers across species and developmental stages); code uses adjusted p ≤ 0.05 and adds two exclusivity filters (ratio ≥ 1.2 × maximum of the other types, maximum other ratio ≤ 0.125) that the paper does not mention (`MF2 related/get_markers.R:110–118`); published figures/tables appear to follow code (`get_markers.R:133` saves `Markers.RPM.exclu.rds`, which the Fig. 2C script `plot.mar.cbn.R:9` and the step 24–25 enrichment scripts load; the plotted gene lists were not re-derived here, hence "appear"). Marking: P11 accepts either cut-off (rubric notes); P19 (exclusivity filter) either side scores full pending the user's decision.

### Step 18: Inspection of candidate human cells
- Tool: manual (dot plots / heatmaps; Seurat v3, ggplot2)
- Figure: Fig. 2C (bottom)
- Path: trunk
- Input: the 20 step-16 candidate cells, step-17 markers, human DG counts
- Output: two named putative cells
- Parameters: marker panels from step 17 plus traditional markers (Hochgerner 2018; Berg 2019); raw counts capped at 3 for display (`plot.mar.cbn.R:114–121`); background = as many randomly sampled human GCs as candidates, excluding the candidates, seed 42 (`plot.mar.cbn.R:105–106`); putative NB = HSB179_6_eDG_AATTTCCGTCCTACAA (PROX1, DCX, CALB2, NEUROD6, DPYSL3); putative nIPC = HSB628_1_DG_CCGATGGGTGTTAAAG (PROX1, TOP2A, CENPF, MKI67) (`plot.pairwise.inte.R:8`; paper Results)
- Thresholds for calling = UNSPECIFIED (judgement)
- Seed: 42 for background sampling (`plot.mar.cbn.R:105`)

### Step 19: Co-expression search
- Tool: custom (R; Seurat v3 objects)
- Figure: Fig. S2G (bottom) – S2H
- Path: branch(Fig. S2G–H)
- Input: step-13 integration split by species; human EC subset
- Output: co-expression percentages per cluster and species; marker classification table
- Parameters:
  - classification of conserved markers (S2G bottom): gene "in background" if detected in ≥ 10 % of human GCs; crossed with detection (count > 0) in the putative nIPC or NB cell → four categories (`plot.com.mar.R:134–156`)
  - co-expression (S2H): a cell is co-expressing if ≥ 4 of TOP2A, CENPF, SMC4, MKI67, EZH2, NUSAP1, CENPE have counts > 0, or all 4 of PROX1, DCX, CALB2, DPYSL3 have counts > 0; percentage per coarse cluster per species, plus human EC (`MF2 related/plot.com.coexp.final.R:26–38, 49–58`)
  - data = step-13 integration split by species; human EC from `Subset.data.Human_EC.rds` (`plot.com.coexp.final.R:6–8`)
- Seed: n/a

### Step 20: Doublet-inclusive integration
- Tool: Seurat v3 anchors (version source: Key Resources Table)
- Figure: Fig. S2I–J
- Path: branch(Fig. S2I–J)
- Input: human DG raw counts including removed barcodes; mouse full DG object
- Output: doublet-inclusive human–mouse integration and candidate heatmap
- Parameters: removed human DG barcodes (raw-count barcodes not in the final object and not new-annotated cells of HSB179/181/282) plus final Astro/GC cells, `seu_prepare` min.cells 0, LogNormalize, 2,500 vst HVGs (`MF2 related/db.org.data.R:11–26`); intermediate human integration `HDG.inte.GCdoublets.seurat.slim.F1.rds` (script absent); HVGs: per-batch 2,500 (mouse full object; human HSB231/237/628), SelectIntegrationFeatures 1,750 per species, union (`db.get_expHVG.R:6–35`; `inte.HMdb.v2.R:32`); Seurat anchors dims 1:25, references MMBold, HSB237 (`inte.HMdb.v2.R:44`); S2J candidates = human cells in UMAP window x ∈ [−0.8, 1], y ∈ [4.6, 8] plus the putative NB, against 4 background types (GC, InN, OPC, Astro) sampled to the same number, seed 42 (`plot.doublet.putative.exp.v2.R:11–28`)
- Seed: 42 for background sampling; integration UNSPECIFIED
- Not attemptable from the deposit (doublets not deposited).

### Step 21: Fetal–adult integration
- Tool: Seurat v3 anchors (version source: Key Resources Table)
- Figure: Fig. S2K–L
- Path: branch(Fig. S2K–L)
- Input: adult human Astro/RGL/nIPC/NB/GC cells; Zhong 2020 fetal hippocampus
- Output: adult–fetal integrated embedding
- Parameters: fetal data Zhong 2020 subclustered; nIPC SOX2+EOMES+NEUROG1+, RG SOX2+PAX6+VIM-high OLIG2-low EOMES−, NB DCX+NHLH1+, DG lineage PROX1 vs non-DG MEIS2 (paper §Classification of cell types in fetal human hippocampus); adult Astro/RGL/nIPC/NB/GC cells, shared genes; HVGs: adult per-sample 3,000 → SelectIntegrationFeatures 2,000 from HSB231/237/628, fetal FindVariableFeatures 2,000, union (`MF2 related/get.AF.hvg.R:21–27`); batches = adult samples + fetal as one batch; Seurat anchors dims 1:30, no reference; UMAP/clustering dims 1:30, k 25, resolution 1.2 (`inte.HFetalAdult.GC.seurat.R:25–32`; `inte.new.fun.R:1–22`); fetal subclustering parameters UNSPECIFIED
- Seed: UNSPECIFIED

### Step 22: Down-sampling to common depth
- Tool: custom (script `subset.all.R` named in README but absent)
- Figure: Fig. 3A–C, Table S3
- Path: trunk
- Input: step-12 DG objects of each species and human EC
- Output: down-sampled count objects (`Subset.data.*.rds`)
- Parameters:
  - anchor population = granule cells; statistic = median total UMIs per GC per species; scale factor = shallowest dataset's median / each dataset's median (paper §Expression profiling of DCX)
  - per-cell target = original library size × scale factor; UMIs subsampled (paper)
  - sampling procedure (with/without replacement), seed = UNSPECIFIED
- Datasets: mouse juvenile and young adult, pig 30 min/1 h/7 h, macaque, human DG and human EC (`MF3 related/plot.DCX.UMAP.v2.R:10–14`; Table S3)
- Seed: UNSPECIFIED

### Step 23: DCX detection
- Tool: custom (R; Seurat v3 AverageExpression)
- Figure: Fig. 3A–B, Table S3
- Path: trunk
- Input: step-22 down-sampled objects
- Output: DCX detection percentages, DCX+ composition and mean expression per class and species (Fig. 3A–B, Table S3)
- Parameters: DCX+ = ≥ 1 UMI (and separately ≥ 2 UMIs) in down-sampled counts (`plot.DCX.UMAP.v2.R:30, 82–93`; `plot.DCX.pie.R:43–48`; Table S3); percentages per coarse class per species (`plot.DCX.UMAP.v2.R:120–125`); Fig. 3B = composition of DCX+ cells (≥ 1 and ≥ 2 UMIs) by coarse class, mouse/pig/macaque/human DG (`plot.DCX.pie.R:43–48, 78–90`); mean expression = log(AverageExpression + 1) on library-size-normalised data (`plot.DCX.UMAP.v2.R:134`); coarse classes per species (`plot.DCX.UMAP.v2.R:10–14`); InN CGE/MGE merged as InN for human EC (`plot.DCX.UMAP.v2.R:7–8`)
- Seed: n/a

### Step 24: NB-marker enrichment in DCX+ cells
- Tool: AUCell (version UNSPECIFIED); R wilcox.test via ggpubr stat_compare_means (versions UNSPECIFIED)
- Figure: Fig. 3C
- Path: trunk
- Input: step-22 down-sampled objects (`Subset.data.Cbn.GC.rds`); step-17 marker sets
- Output: AUCell scores and one-tailed test results per species
- Parameters:
  - gene sets = exclusive NB markers of mouse, pig, macaque (step 17) and a custom set NEUROD1, SOX11, CALB2, IGFBPL1, FXYD7, each with DCX removed (`MF3 related/plot.DCX.posneg.v2.R:11–14`)
  - AUCell on log-normalised data of the down-sampled objects (`Subset.data.Cbn.GC.rds`), rankings built in cell bins of 8,000, aucMaxRank = UNSPECIFIED (tool default is 5 % of genes), seed 42 (`plot.DCX.posneg.v2.R:10, 18`; `Functions/hip.fun.R:287, 334–357`)
  - DCX+ = normalised DCX > 0 (`plot.DCX.posneg.v2.R:21`)
  - scores divided by their 0.99 quantile and clipped to [0, 1] (`plot.DCX.posneg.v2.R:33–39`) [code-only]
  - comparisons: group1 = DCX+ NB vs DCX− GC; group2 = DCX+ (NB or GC) vs DCX− GC; human group2 only (`plot.DCX.posneg.v2.R:46–63`)
  - test = one-tailed Wilcoxon rank-sum (alternative "less", DCX− < DCX+); significance symbols ** p < 0.01, * p < 0.05 (`plot.DCX.posneg.v2.R:113`)
- Seed: 42 (AUCell threshold exploration only; AUC values are deterministic)

### Step 25: Enrichment on full-depth data
- Tool: as step 24
- Figure: Fig. S3B
- Path: branch(Fig. S3B)
- Input: non-down-sampled `<Species>_DG_seu.rds` objects; step-17 marker sets
- Output: AUCell scores and test results at full depth
- Parameters: as step 24 but on the non-down-sampled `<Species>_DG_seu.rds` objects (Astro/RGL/nIPC/NB/GC) for all four species; symbols ** p < 0.01 else ns (`MF3 related/plot.DCX.posneg.full.v1.R:10–25, 120`)
- Seed: 42

### Step 26: Pig PMI comparison
- Tool: custom (R; schex for hexbins, version UNSPECIFIED)
- Figure: Fig. S3C
- Path: branch(Fig. S3C)
- Input: `Pig.017.DG.seu.rds` (0 h, 1 h, 7 h PMI)
- Output: DCX detection and expression per PMI group; hexbin plots
- Parameters: object `Pig.017.DG.seu.rds` (0 h, 1 h, 7 h PMI; construction script absent; `plot.pig.h017.R` shows the 0-h cells restricted to those in the four-species object, lines 6–15); DCX detection = count > 0, percentage per sample and cluster, then mean ± SEM across samples per PMI (`plot.DCX.pig.bar.R:16–37`); log(AverageExpression + 1) per sample × cluster, mean ± SEM per PMI (`plot.DCX.pig.bar.R:57–75`); hexbin 100 bins, mean, ceiling 2.5 (`plot.DCX.pig.bar.R:114–120`)
- Seed: n/a

### Step 27: Ayhan 2021 reanalysis
- Tool: Seurat v3; AUCell; Scrublet (versions UNSPECIFIED); schex
- Figure: Fig. S3S
- Path: branch(Fig. S3S)
- Input: GSE160189 counts and the original authors' metadata and UMAP
- Output: integrated Ayhan object, oligodendrocyte AUC and doublet scores per cell
- Parameters: GSE160189 counts, LogNormalize, authors' metadata and UMAP attached (`MF1 related/org.ayhan.R:40–57`); microglia and endothelial clusters removed, all other cells kept (`MF3 related/inte.Konopka.R:16`); HVGs from a subsample of 5,000 oligodendrocytes plus all other cells (seed 42), per batch 3,000 → SelectIntegrationFeatures 2,500 (`inte.Konopka.R:20–27`); Seurat anchor integration across batches dims 1:30, no reference (`inte.Konopka.R:33`); oligodendrocyte markers FindMarkers Olig1–5 vs rest, logfc 0.25, min.pct 0.2, max.cells 1000, then pct.1 ≥ 0.4, ratio_fc ≥ 1.25, Bonferroni p ≤ 0.01, ranked by avg_logFC, top 50 (`get_oligo.mars.R:8–19`; legend: top 50); AUCell seed 42, bins 8,000 (`get_oligo.auc.R:10`); Scrublet per batch (Batch2, 3, 5, 6) expected_doublet_rate 0.06, sim_doublet_ratio 2, min_counts 2, min_cells 3, min_gene_variability_pctl 85, n_prin_comps 30 (`get_db_score.R:30–33`; `calc_doublet.py:58–63`); hexbin 150 bins (`plot.ayhan.all.R:27`)
- Seed: 42 (oligodendrocyte subsample; AUCell)
- Paper vs code: paper extracts "all the neurons, astrocytes and oligodendrocytes" from Ayhan 2021 (STAR Methods §Reanalysis of previous adult human hippocampus snRNA-seq data); code removes only Micro1–3 and Endo and keeps every other cluster, OPCs included (`MF3 related/inte.Konopka.R:16`; the narrower `sel_cls` list at `inte.Konopka.R:12` is defined but not used); published figures/tables follow code (the integrated object from this script is the one plotted in Fig. S3S). Marking: R17 requires the same conclusion; either side scores full pending the user's decision.

### Step 28: Cross-region similarity network
- Tool: Seurat FindAllMarkers (script absent); igraph (version UNSPECIFIED)
- Figure: Fig. 4B, D, F
- Path: trunk
- Output: similarity networks per class
- Input: HIP and EC subtypes (this study), MTG (Hodge 2019), dlPFC (Li 2018)
- Parameters:
  - FindAllMarkers settings = UNSPECIFIED (`calc.marker.cellregion.R` not in repo)
  - marker filter: pct.1 ≥ 0.2, avg_logFC ≥ log(2), ratio_fc ≥ 1.25, Bonferroni p ≤ 0.01 (`MF4 related/pre.mf3.network_v2.R:50–53`)
  - similarity = Jaccard index of top 100 markers ranked by ratio_fc (`network.fun.R:3–6`; `pre.mf3.network_v2.R:55, 68`); the number taken from the second subtype is capped by the first subtype's marker count (`network.fun.R:5`) [code-only quirk]
  - edge threshold = quantile of PFC–MTG similarities: 0.935 ExN, 0.95 InN, 0.935 NNC (`pre.mf3.network_v2.R:67`; `network.fun.R:34, 56`)
  - layout = Fruchterman–Reingold, seed 42 (`network.fun.R:57–58`)
- Seed: 42 (layout)
- Paper vs code: paper draws the network with igraph "through the force-directed graphopt algorithm" (STAR Methods §Cell subtype comparisons among HIP, EC, MTG and dlPFC); code uses `layout_with_fr` (Fruchterman–Reingold) with seed 42 (`MF4 related/network.fun.R:57–58`); published figures/tables follow code (`network.fun.R` is the plotting function for Fig. 4B/D/F; layout only, edges and weights are unaffected). Marking: no rubric row scores the layout (T11 and P17 score markers, similarity and edge threshold, which agree), so nothing to mark.

### Step 29: ExN layer transition
- Tool: custom (R; igraph for drawing)
- Figure: Fig. 5A
- Path: trunk
- Input: four-region ExN marker table (step 28 markers)
- Output: between-region link diagram
- Parameters: pct.1 ≥ 0.2, avg_logFC ≥ log(2), ratio_fc ≥ 1.1, Bonferroni p ≤ 0.05; top 100 markers by avg_logFC; Jaccard between adjacent regions (HIP–EC, EC–MTG, MTG–PFC); keep links ≥ 0.85 quantile within each region pair; edge weights capped at 0.5 for drawing (`MF5 related/layer.trasition.v2.R:18–22, 30–35, 40–60, 84–87`)
- Seed: 42 (`layer.trasition.v2.R:69`; fixed layout, no effect)

### Step 30: Layer and projection markers
- Tool: custom (R; Seurat v3)
- Figure: Fig. S4A–C
- Path: branch(Fig. S4A–C)
- Input: four-region ExN objects and marker table
- Output: heatmap and per-subtype percentages for layer and IT/non-IT gene sets
- Parameters:
  - shared input: log(AverageExpression + 1) per ExN subtype on genes shared by the four regions (`MF5 related/plot.exn.mar.heatmap.R:12–26`)
  - S4A: per-region markers pct.1 ≥ 0.3, avg_logFC ≥ log(2), ratio_fc ≥ 1.1, Bonferroni p ≤ 0.01, top 50 by avg_logFC; per-gene z-score across subtypes within region, clipped ±1.8 (`plot.exn.mar.heatmap.R:32–58`)
  - S4B: MTG markers pct.1 ≥ 0.25, avg_logFC ≥ log(3), ratio_fc ≥ 1.25, Bonferroni p ≤ 0.01, top 750; layer-exclusive genes = markers of ≥ 2 subtypes of one group and none of the other; values below the 40 % quantile of each region's average matrix set to 0; percentage of genes > 0 per subtype (`plot.up.deep.R:13–55`; paper "40% quantile")
  - S4C: MTG markers pct.1 ≥ 0.25, avg_logFC ≥ log(2.5), ratio_fc ≥ 1.2, Bonferroni p ≤ 0.01, top 750; IT = MTG subtypes matching L2/L2-/RORB, non-IT = FEZF2/SLC17A7; exclusive genes as in S4B; per-gene z-score within region (NA → −2.5, clipped ±2.5); mean over IT and non-IT genes per subtype (`plot.IT.nonIT.exp.R:8–49`)
- Seed: n/a
- Could not resolve: `plot.up.deep.R` defines only the deep-layer set (`raw_it`, line 27) and uses an undefined `raw_nit` (line 30), so the upper-layer group definition for S4B is not recoverable from the code.

### Step 31: HIP-ExN-specific genes
- Tool: custom (R)
- Figure: Fig. 5B
- Path: trunk
- Input: four-region ExN objects (`FourReg.ExN.final.01172021.rds`)
- Output: HIP-, EC- and neocortex-specific gene lists
- Parameters (`MF5 related/plot.ExN.hip.marker.R:14–47`):
  - per-subtype detection ratio (fraction of cells with non-zero expression), genes shared by all four regions
  - keep genes with maximum ratio ≥ 0.1 in some region
  - HIP genes: max HIP ratio ≥ 0.3, HIP / max(other regions) ≥ 2.2, max(other regions) ≤ 0.22
  - EC genes analogous; MTG and PFC genes compared against HIP and EC only, neocortical = MTG ∩ PFC (`plot.ExN.hip.marker.R:48–57`)
- Seed: n/a
- Paper vs code: paper requires "a maximum expression ratio of 0.3 across all the ExN subtypes in that region", "a minimum of fold change of 2.2" over other regions and removal of genes "prominently expressed in other regions", without a number for the last (STAR Methods §Identifying genes specific to ExN of different regions); code makes 0.3 a lower bound on HIP's maximum ratio, keeps the 2.2 fold and sets the "prominent elsewhere" cap at maximum other-region ratio ≤ 0.22 (`MF5 related/plot.ExN.hip.marker.R:14–47`); published figures/tables follow code (the same script draws the Fig. 5B gene lists). Marking: P16 passes any detection- or expression-ratio specificity rule; either side scores full pending the user's decision.

### Step 32: Temporal specificity in bulk data
- Tool: limma (version UNSPECIFIED)
- Figure: Fig. 5C (cited as "Figure 4C" in the Statistics section)
- Path: trunk
- Input: step-31 HIP gene list; PsychENCODE/BrainSpan bulk RNA-seq
- Output: per-gene temporal-specificity scores and ranking
- Parameters:
  - data = PsychENCODE/BrainSpan bulk RNA-seq (paper), loaded by a private helper `plot_brainspan.R` outside the repo (`bs.trend.R:3`); log2(x + 1) (`bs.trend.R:26`)
  - time groups: prenatal periods ≤ 7, postnatal 8–12, adult ≥ 13 (`bs.trend.R:14–17`)
  - regions merged: HIP, AMY, STR (incl. VF, MGE, CGE, LGE), MD (incl. DIE, DTH), CBC (incl. URL), NCX (`bs.trend.R:9`)
  - design = ~ region + region:time; lmFit + eBayes (`bs.trend.R:25–27`)
  - score = mean of postnatal and adult interaction coefficients per region; rank by HIP minus maximum of other regions (`bs.trend.R:37–46`)
- Seed: n/a
- Paper vs code: paper collapses periods 3–15 into prenatal 3–7, early postnatal 8–12 and adult 13–14 (STAR Methods §Temporal specificity of the HIP ExN-specific genes); code uses prenatal ≤ 7, postnatal 8–12, adult ≥ 13 (`MF5 related/bs.trend.R:14–17`); published figures/tables follow code (`bs.trend.R` is the Fig. 5C script; the two differ only if the bulk data hold period-15 samples, which the private loader `plot_brainspan.R` hides, so the practical effect is likely minor). Marking: P22 accepts either grouping (rubric notes).

### Step 33: InN four-region integration
- Tool: Harmony (version UNSPECIFIED); umap-learn
- Figure: Fig. 5D
- Path: trunk
- Input: `FourReg.InN.final.01172021.rds` (HIP, EC, MTG, dlPFC InNs)
- Output: Harmony-integrated InN embedding (`Inte.InN.4reg.harmony.slim.rds`)
- Parameters: shared genes; HVG per region 1,500 (HIP-EC: per-dataset 2,000 → SelectIntegrationFeatures from HSB231/237/628; MTG single sample FindVariableFeatures; dlPFC per-dataset 2,000 → SelectIntegrationFeatures) unioned (`inte.InN.all.R:23–47`); batch = sample × region dataset (`inte.InN.all.R:15`); ScaleData split, no centring; RunHarmony theta 2, lambda 0.75, sigma 0.1, dims 1:30; UMAP and neighbours on 35 Harmony dims, k 25, resolution 1.2, n.iter 20 (`inte.InN.all.R:66–71, 87`); CR RELN NDNF excluded from the plot (`plot.InN.inte.R:15`)
- README note: Seurat, MNN and Harmony tried; Harmony chosen.
- Seed: UNSPECIFIED

### Step 34: Exclusive markers of InN SST ADAMTS12
- Tool: Seurat v3 FindMarkers / FindAllMarkers
- Figure: Fig. 5E
- Path: trunk
- Input: step-33 integrated InN object split by region
- Output: exclusive marker list of InN SST ADAMTS12 (EVC, EVC2 among them)
- Parameters (`MF5 related/plot.InN.hip.marker.R`):
  - input = step-33 Harmony object split by region; subtypes with ≥ 30 cells; MTG/dlPFC restricted to SST subtypes (lines 7–21)
  - SST markers in EC, MTG, dlPFC: FindAllMarkers among SST subtypes, max.cells.per.ident 2500, min.pct 0.15, logfc 0.15, only.pos (lines 24–43); MTG/dlPFC SST marker = ratio_fc ≥ 1.1, p_val_adj ≤ 0.05, avg_logFC ≥ 0.1 (lines 65–72)
  - HIP markers of InN SST ADAMTS12 vs other HIP InNs: FindMarkers max.cells.per.ident 2500, min.pct 0.1, logfc 0.1, only.pos (line 45); keep ratio_fc ≥ 2.5 and pct.2 ≤ 0.1 (lines 80–83)
  - detection ratio in InN SST ADAMTS12 ≥ 1.1 × the second-highest HIP subtype (lines 75–78)
  - exclusive markers = HIP markers passing both filters minus MTG/dlPFC SST markers (line 85) (paper §Exclusive markers: markers in HIP-EC minus markers of SST subtypes in MTG and dlPFC)
- Seed: n/a

### Step 35: METTL7B across species
- Tool: schex hexbin (version UNSPECIFIED)
- Figure: Fig. 6A
- Path: trunk
- Input: full human object; macaque, pig and mouse DG objects
- Output: hexbin maps of METTL7B expression per species
- Parameters: human = full 69-subtype object; macaque, pig, mouse = DG objects; mean log-normalised expression per hexbin, 100 bins, ceiling 1.5 (`MF6-7 related/plot.M7B.species.R:6–17`)
- Seed: n/a

### Step 36: METTL7B–interactor co-expression
- Tool: custom (R)
- Figure: Fig. S7A
- Path: branch(Fig. S7A)
- Input: four-region ExN objects; dlPFC recount object
- Output: per-subtype fractions in four co-expression categories
- Parameters: genes METTL7B, APP, RTN3, RTN4, NAE1, LRP1, APBB1, PPP3CA, UQCRFS1, CDK5, CALM1, EIF2AK3, ADAM17, CASP3, COX6B1, CYCS, ATP5F1B (ATP5B in MTG), ITPR1, ITPR2, ATF6, PDIA3 (`pre.coexp.R:12, 19`); ExN subtypes of HIP, EC, MTG, dlPFC (dlPFC from a separate recount object, `pre.coexp.R:16–34`); per subtype, fractions of cells with METTL7B only, both, interactor only, neither (non-zero = expressed) (`coexp.R:27–71`); interactor selection from the wet-lab proteomics (110 high-confidence proteins, paper Results)
- Seed: n/a

### Step 37: AD enrichment of METTL7B+ cells
- Tool: R fisher.test (two-sided) (paper §Quantification); code not in repository
- Figure: Fig. S7C
- Path: branch(Fig. S7C)
- Input: Mathys 2019 PFC and GSE188545 MTG snRNA-seq with AD/control labels
- Output: per-cell-type odds and p-values
- Parameters: two-sided Fisher's exact test per cell type, p < 0.05 coloured (legend); MTG AD data = GSE188545 (12 donors, 64,845 nuclei after QC; preprocessing reported elsewhere); PFC = Mathys 2019; contingency definition UNSPECIFIED
- Seed: n/a

### Step 38: Bulk METTL7B
- Tool: none recorded (external bulk datasets plotted)
- Figure: Fig. 6B, S5E–F, S7B
- Path: branch(Fig. 6B, S5E–F, S7B)
- Input: external bulk RNA-seq datasets
- Output: bulk expression plots
- Parameters: external bulk datasets (PsychENCODE/BrainSpan; Sousa 2017; Cardoso-Moreira 2019; Swarup lab bulk AD browser); no parameters given
- Seed: n/a

### Step 39: Cross-species marker similarity [branch-only, split from step 17]
- Tool: custom (R) on step-17 FindMarkers output
- Figure: Fig. S2F (paper methods call it "Figure S2C")
- Path: branch(Fig. S2F)
- Input: step-17 per-species FindMarkers output
- Output: per-cluster shared-marker fractions for each species pair
- Parameters:
  - paper: top 75 markers (by average fold change) of species A, percentage present in species B markers, averaged over both directions (paper §Comparison of subtype markers)
  - code: species-A set = ratio_fc ≥ 1.2, avg_logFC ≥ 0.5, Bonferroni p ≤ 0.05, top 100 by avg_logFC; species-B set = ratio_fc ≥ 1.2, avg_logFC ≥ 0.5, Bonferroni p ≤ 0.01; similarity = fraction of A's top set in B's set, averaged over both directions, for Astro, nIPC, NB, GC and pairs mouse–macaque, mouse–pig, macaque–pig (`MF2 related/plot.mar.simi.R:71–103`)
  - S2E heatmap: per-species top 75 markers after a ratio ≥ 2 × third-highest filter, scaled average expression clipped [−2, 3] (`plot.mar.simi.R:12–59`)
- Seed: n/a
- Paper vs code: paper uses the top 75 markers (by average fold change) of species A and the percentage present among species B markers, averaged both ways (STAR Methods §Comparison of subtype markers across species and developmental stages); code uses the top 100 for the similarity (75 only for the S2E heatmap), adds avg_logFC ≥ 0.5 and applies Bonferroni p ≤ 0.05 to species A but ≤ 0.01 to species B (`MF2 related/plot.mar.simi.R:71–103`); published figures/tables follow code (the same script writes `SF2.marker.shared.similarity.pdf`, Fig. S2F, `plot.mar.simi.R:124`). Marking: no rubric row (this branch carries no rows), so nothing to mark.

### Step 40: Cycling OPC check [code-only]
- Tool: custom (R; Seurat v3 DotPlot)
- Figure: Fig. S2B–C
- Path: branch(Fig. S2B–C)
- Input: step-13 four-species integration
- Output: OPC/cycOPC/nIPC/NB/GC dot plots per species
- Parameters: on the step-13 integration, OPCs inside UMAP window x ∈ [7, 9], y ∈ [2.8, 4.5] relabelled cycOPC; dot plots of PDGFRA, OLIG2, SLC1A3, MKI67, TOP2A, CENPF, PCNA, PROX1, DCX across OPC, cycOPC, nIPC, NB, GC per species; pig nIPC removed (`MF2 related/plot.cycopc.R:7–34`)
- Seed: n/a

### Step 41: DCX in bulk developmental tissue
- Tool: custom (R)
- Figure: Fig. S3A
- Path: branch(Fig. S3A)
- Input: Zhu 2018 / Li 2018 human and macaque developmental bulk RPKM
- Output: DCX expression against age
- Parameters: human and macaque developmental bulk RNA-seq (Zhu 2018; `nhp_development_RPKM_rmTechRep.txt`), log2(RPKM + 1) (`MF3 related/bulk.org.data.R:5–9`); x = log2 predicted post-conception days, stage boundaries at 69, 111, 132, 167, 447, 1,299, 4,648, 7,570 days (`plot.DCX.dev.R:9–25`)
- Seed: n/a

### Step 42: Laminar astrocyte markers across regions
- Tool: Seurat v3 DotPlot
- Figure: Fig. S4D
- Path: branch(Fig. S4D)
- Input: four-region NNC objects (`FourReg.NNC.final.01172021.rds`)
- Output: dot plots per region and subregion
- Parameters: astrocyte subtypes HIP/EC Astro AQP4 GFAP and Astro AQP4 CHRDL1, dlPFC iAstro GFAP FABP7 and pAstro AQP4 SLC1A2, MTG equivalents; HIP split by subregion; genes AQP4, GFAP, ID3, WDR49, CHRDL1, GRM3; dot.min 0.05 (`MF5 related/plot.astro.layer.R:5–28`); cell counts per subregion in the S4D table (`plot.astro.layer.R:47–52`, comment)
- Seed: n/a

## C. Results and conclusions

| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | High-quality nuclei profiled in human HIP-EC | 219,058 nuclei; 69,461 neurons (35.7 % ± 4.1 %), 149,597 NNC (64.3 % ± 4.1 %) | 2, 5, 6 |
| R2 | Neuron classes | 55,888 ExN (77.8 % ± 2.8 % of neurons), 13,542 InN (22.1 % ± 2.8 %); proportions vary by region | 6, 10 |
| R3 | Number of subtypes | 69 clusters: 25 ExN, 23 InN, 1 Cajal–Retzius-like, 20 NNC | 7 |
| R4 | Granule-cell heterogeneity | two PROX1+ GC subtypes, PDLIM5 and SGCZ; mossy cells separate | 7 |
| R5 | EC ExN diversity | upper-layer CUX2/RELN subtypes and deep-layer TLE4/ADRA1A/THEMIS subtypes; 15 EC ExN subtypes in total in the subtype list | 7 |
| R6 | InN and NNC more uniform across regions than ExN | InN by SST, PVALB, VIP, LAMP5 (+ LHX6, NR2F2, MEIS2 groups); NNC: Astro (2), OPC (2), COP, Oligo (4), Micro (2), Macro, Myeloid, T, aEndo, Endo, PC, vSMC, aSMC, VLMC | 7, 8, 9 |
| R7 | Subtypes map to previous human HIP datasets | broad correspondence with Habib 2017 and Ayhan 2021 | 11 |
| R8 | Cross-species DG integration | nuclei: human 139,187, macaque 36,107, pig 36,851 (30 min), mouse 5,192 cells; nIPC and NB homologues in mouse, pig, macaque but not human; RGL cluster with astrocytes | 12, 13 |
| R9 | GC-lineage trajectory | clear nIPC → NB → GC trajectory in mouse, pig, macaque, not human; velocity concordant | 14, 15 |
| R10 | Candidate human neurogenic cells | 20 human cells in nIPC/NB domain across all integrations; 1 putative nIPC (HSB628) and 1 putative NB (HSB179); 0.0007 % of DG nuclei each; 0.003 % of 32,067 GCs | 16, 18 |
| R11 | Conserved markers | nIPC: TOP2A, CENPF, MKI67; NB: DCX, CALB2, ST8SIA2; some markers species-specific (NEUROD4, DUSP14) | 17 |
| R12 | Neurogenic-cell proportions in other species (relative to GCs, down-sampled; Discussion and Table S3) | NB: mouse young adult 6.62 %, juvenile 28.7 %; pig 55.6 %; macaque 2.02 %; human 0.003 % (1/32,067). RGL: mouse 6.07 % / 5.42 %, pig 0.28 %, macaque 0.04 %, human 0. nIPC: mouse 2.65 % / 2.89 %, pig 0.14 %, macaque 0.12 %, human 0.003 % | 12, 22, 23 |
| R13 | DCX ≥ 1 UMI in GCs | mouse 3.21 %, pig 14.88 %, macaque 3.08 %, human 0.34 % (110/32,067) | 22, 23 |
| R14 | DCX ≥ 2 UMI in GCs | mouse 0.51 %, pig 1.97 %, macaque 0.2 %, human 0.01 % (4/32,067) | 22, 23 |
| R15 | DCX in human InNs | 24.52 % (1,569/6,397) ≥ 1 UMI; 7.28 % (466/6,397) ≥ 2 UMI (Table S3); DCX expressed outside the NB/GC lineage in all species, more in pig and primates | 23 |
| R16 | NB-marker enrichment | DCX+ GCs/NBs enriched for NB markers in mouse, pig, macaque (p < 0.01); not in human (ns), also at full depth | 24, 25 |
| R17 | Expected vs observed neuroblasts | prior estimates imply 28–1,218 neuroblasts for this sample (0.09 %–3.8 %); observed 1 | 18, 23 |
| R18 | Regionally specific ExN subtypes | 15 ExN subtypes with regional specificity: 3 DG, 2 CA2–CA4, 2 CA1, 2 Sub, 5 EC, 1 dlPFC | 28 |
| R19 | Deep-layer correspondence | deep-layer neocortical ExN represented in EC and, less, HIP; upper-layer not; two EC L2 RELN subtypes lack neocortical counterparts; one DG GC subtype resembles an EC upper-layer subtype | 29, 30 |
| R20 | IT markers | HIP ExN show lower IT-projection marker expression than neocortical ExN | 30 |
| R21 | HIP-ExN-specific genes | include CHRNA1, METTL7B, P2RX2; mixed developmental trends; CHRNA1 and METTL7B with adult HIP temporal specificity | 31, 32 |
| R22 | HIP-specific InN | InN MEIS2 SHISAL2B and InN SST ADAMTS12 lack clear EC/MTG/dlPFC counterparts; SST ADAMTS12 marked by EVC, EVC2 | 28, 33, 34 |
| R23 | Astrocyte types in all regions | interlaminar-like (AQP4 GFAP) and protoplasmic (AQP4 CHRDL1) astrocytes present in HIP, EC, MTG, dlPFC | 28, 7 |
| R24 | METTL7B cell types and species | expressed in human and macaque, not pig or mouse; human highest in DG ExN, then CA2–CA4, then Sub, moderate in astrocytes; macaque similar with higher astrocyte expression | 35 |
| R25 | Ayhan Gra.Neu.5 | LPAR1+ putative progenitor cluster is GC–oligodendrocyte doublets (high oligodendrocyte AUC, high Scrublet score) | 27 |
| R26 | AD | METTL7B-expressing astrocytes enriched in AD vs control (PFC, MTG) | 37 |
| R27 | Unbiased co-expression | one additional human PROX1+ GC co-expressing DCX, CALB2, DPYSL3; high co-expression of these with PROX1 in InNs, especially in human | 19 |
| R28 | Doublet-inclusive integration | only a few human cells align with mouse NBs; their profiles suggest glia, mature neurons or neuron/glia doublets, not neurogenic cells | 20 |
| R29 | Fetal–adult integration | no GC trajectory and no adult cells expressing nIPC or NB markers | 21 |
| R30 | Pig PMI control | comparable DCX and neurogenic-cell abundance at 30 min, 1 h and 7 h PMI: NB 55.59 % / 60.39 % / 35.66 % of GCs; DCX ≥ 1 UMI in GCs 14.88 % / 13.02 % / 12.26 % (Table S3) | 26, 22 |
| R31 | Marker similarity | cluster markers confirm the alignment of homologous nIPC and NB across mouse, pig, macaque (proportion of shared markers per cluster) | 39 |
| R32 | Cycling OPCs | the integration resolves cycling OPCs (PDGFRA+) adjacent to the nIPC domain | 40 |
| R33 | Sampling depth | 139,187 human DG nuclei from 6 donors (1–8 technical replicates each), about 25 times more cells than the other species; DCX transcripts detected in all human DG samples | 12, 13 |
| R34 | Bulk METTL7B | enriched in human, chimpanzee and macaque cerebrum, not mouse, rat, rabbit or opossum; broader cerebral upregulation in macaque | 38 |
| R35 | Rare subtypes | CR RELN NDNF and InN SST NPY each 0.01 %–0.02 % of nuclei; InN PVALB PLCL1 depleted in HIP vs EC; EC ExN subtypes only from EC; T SKAP1 CD247 absent in one donor | 7, 9 |
| R36 | Astrocyte counts by subregion (Fig. S4D table) | Astro AQP4 CHRDL1 / Astro AQP4 GFAP: CA1 1,733 / 1,712; CA2–CA4 573 / 2,044; DG 5,421 / 11,787; Sub 1,960 / 690; EC 2,851 / 1,023 (code comment `plot.astro.layer.R:47–52`; matches legend panel D) | 42 |
| C1 | No detectable adult neurogenic trajectory in human DG | absent RGL/nIPC/NB populations; 1 + 1 candidate cells among 139,187 DG nuclei, against robust trajectories in mouse, pig, macaque | 13–18, 22–24; R8–R10, R12, R16, R17, R27–R29 |
| C2 | DCX RNA is not a specific marker of neuroblasts or immature GCs in human | low in GCs, prominent in InNs, DCX+ GCs lack NB programme | 22–24; R13–R16 |
| C3 | ExNs drive the differences between subregions and across the allo-/meso-/neocortex transition; allocortex homologous to deep layers | network and layer-transition results | 28–31; R18–R20, R22, R23 |
| C4 | METTL7B defines subregion-specific ExNs and astrocytes in primates | species and cell-type pattern; (interaction with ER/LD and AD proteins rests on wet-lab proteomics and assays, not analysed here) | 31, 32, 35; R21, R24 |
| C5 | PMI is unlikely to explain the absence of human neurogenic cells | pig 30 min–7 h comparable; DCX detected in all human samples and InNs | R15, R30, R33 |
| C6 | Neurogenic transcriptomic signatures are not fully conserved across species | species-specific markers NEUROD4, DUSP14; shared markers high in human mature GCs | R11, R31 |
| C7 | Astrocyte lamination may predate the six-layered neocortex | interlaminar-like and protoplasmic astrocytes in all four regions | R23, R36 |
| C8 | METTL7B may take part in the glial response in AD | METTL7B+ astrocytes enriched in AD (PFC, MTG) | R26 |

## D. Provenance

- PDF pages for methods: STAR Methods e4–e9 (paper.md lines 1004–1200) and Quantification e14 (lines 1338–1346); Results pp. 453–464; supplementary figure legends from supplement.md.
- Traceability:
  - Fig. 1 trunk parameters (steps 3–7) come from STAR Methods §Normalization, §Classification; no script builds them. Helper parameters in `inte.new.fun.R` (dims 25, resolution 1.2, umap-learn correlation) belong to steps 13, 14, 16, 20 and are not attributed to steps 3–4.
  - Seurat `seu_prepare` min.cells = 5 and mito/ribo gene definitions (`Functions/hip.fun.R`) are reachable from no Fig. 1 script; left UNSPECIFIED for step 2.
  - Marker filter Bonferroni ≤ 0.01 / fold ≥ 1.2 (paper §Comparison of subtype markers, pointing at Fig. 2C) applied to step 17 with the code's 0.05 recorded as a discrepancy.
  - Network thresholds (step 28) differ from layer-transition thresholds (step 29); each kept with its own script.
  - Harmony theta/lambda/sigma: 0.9 lambda belongs to step 16; 0.75 to step 33.
  - Review pass (2026-11-11): the "top 75 markers" similarity parameter (paper §Comparison of subtype markers, pointing at Fig. S2C/S2F, a branch panel) and the code's similarity filters moved off trunk step 17 into new branch step 39 (Fig. S2F); step 17 keeps only the Fig. 2C exclusive-marker filters.
  - Review pass: no supplement-, Extended-Data- or script-sourced parameter on a trunk step was found without a pointer from its trunk panel's Results sentence or legend; Table S1 (step 12) and Table S3 (steps 22–23) are cited by the Fig. 2 and Fig. 3 Results text.
- Least certain trunk parameters: clustering resolution and PC count for the human taxonomy (steps 3–4, 6); the down-sampling procedure (step 22, script absent); FindAllMarkers settings for step 28 (script absent). Step 17's adjusted-p cut-off (paper 0.01, code 0.05).
- Supplementary files read: supplement.md (Figure S1–S7 legends); mmc2.xlsx (Table S1, specimens); mmc3.xlsx header (Table S2); mmc4.xlsx sheet Transcriptome (Table S3). Not read: mmc5–mmc8 (proteomics, primers, AD IHC; wet lab).
- Code files read: `README.md`, `*/README.md`; `Functions/hip.fun.R` (helpers: seu_prepare, get_genes, find_hvg, GetModuleScore, FastInte); `MF1 related/plot.mf1.umap.R`, `plot.mf1.dendro.combo.R`, `plot.sf1.proportion.R`, `plot.match.habib.R`, `plot.sf1.sample.quality.R` (Fig. 1, S1); `MF2 related/get_hvg_exphvg.R`, `inte.HRPM.all.share.seurat.R`, `inte.HRPM.GC.share.seurat.R`, `inte.new.fun.R`, `inte.HM.GC.pair.share.R`, `inte.HRPM.GC.pair.share.R`, `plot.pairwise.inte.R`, `get_markers.R`, `plot.mar.simi.R`, `velo.human.py`, `inte.HMdb.v2.R`, `inte.HFetalAdult.GC.seurat.R`, `plot.com.mar.R` (Fig. 2, S2); `MF3 related/plot.DCX.UMAP.v2.R`, `plot.DCX.posneg.v2.R`, `calc_doublet.py`, `get_oligo.mars.R`, `get_oligo.auc.R`, `inte.Konopka.R` (Fig. 3, S3); `MF4 related/pre.mf3.network_v2.R`, `network.fun.R` (Fig. 4); `MF5 related/plot.ExN.hip.marker.R`, `bs.trend.R`, `layer.trasition.v2.R`, `inte.InN.all.R` (Fig. 5); `MF6-7 related/plot.M7B.species.R`, `coexp.R` (Fig. 6, S7). Added in review: `MF1 related/org.habib.R`, `org.ayhan.R`, `plot.match.ayhan.R`, `plot.sf1.cluster.quality.R`, `plot.sf1.hex.exp.R`, `plot.sf1.dotexp.R` (Fig. S1D–H); `MF2 related/plot.cycopc.R`, `plot.mar.cbn.R`, `plot.com.coexp.final.R`, `db.get_expHVG.R`, `db.org.data.R`, `plot.doublet.putative.exp.v2.R`, `get.AF.hvg.R`, `plot.fetal.inte.anno.R`, `pre_scvelo_data.R`, `velo.mouse_middle.py`, `velo.pig.py`, `velo.rhesus.py`, `plot.sample.size.R` (Fig. 2, S2); `MF3 related/plot.DCX.pie.R`, `plot.DCX.pig.bar.R`, `plot.pig.h017.R`, `plot.DCX.posneg.full.v1.R`, `bulk.org.data.R`, `plot.DCX.dev.R`, `get_db_score.R`, `plot.ayhan.all.R` (Fig. 3, S3); `MF4 related/plot.mf3.umap.R`; `MF5 related/plot.InN.inte.R`, `plot.InN.hip.marker.R`, `plot.exn.mar.heatmap.R`, `plot.up.deep.R`, `plot.IT.nonIT.exp.R`, `plot.astro.layer.R` (Fig. 5, S4); `MF6-7 related/pre.coexp.R`, `pie.fun.R` (Fig. S7A). Plot-only scripts (S1D–F, S2A UMAP/dot plots) add no analysis step.
- Could not open or resolve: human/macaque/pig preprocessing and clustering pipeline (not in repo); `subset.all.R`; `calc.marker.cellregion.R`; `SF2_fetal/` path named in README; `~/project/common_scripts/private_R_pack/plot_brainspan.R` (loads bulk data for step 32); macaque/pig layout in GSE186538 not verified here. Also: construction of `Pig.017.DG.seu.rds` (step 26) and `Subset.data.Human_EC.rds`; the human doublet integration `HDG.inte.GCdoublets.seurat.slim.F1.rds` (step 20); the upper-layer gene set of Fig. S4B (`plot.up.deep.R` references an undefined `raw_nit`); the Fisher's-test code and contingency layout for Fig. S7C (step 37); fetal subclustering parameters (step 21). The per-series inspection file `data/GSE186538/background.md` named by data_readme is absent, so step 0 rests on the data_readme row only.
