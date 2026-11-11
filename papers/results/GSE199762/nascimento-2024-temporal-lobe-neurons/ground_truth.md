# Ground truth: Postnatal neuronal recruitment to the human entorhinal cortex

Source: Nascimento, M. A. et al. Protracted neuronal recruitment in the temporal lobes of young children. Nature 626, 1056–1065 (2024). doi 10.1038/s41586-023-06981-x. Code: https://github.com/massisnascimento/ECstream at 5d4326f90d9152f6387a72ad329fec19a7e8f94c (default branch HEAD on 2026-11-11; not pinned by the paper).

## A. Workflow (decision level)

0. Input — per-sample count matrices (barcodes/genes/counts.mtx) plus per-nucleus metadata CSV for 18 GSE199762 samples and 3 re-processed GSE186538 adult EC samples (in the GSE199762 tarball), all downloaded from GEO GSE199762 — state: aligned, ambient-corrected (non-integer), QC-filtered, doublet-filtered and (multiplexed run) genetically demultiplexed, produced by the authors; metadata already carry the authors' major cell-type labels (`all.exp_type`) {trunk}
1. [upstream] Alignment — Cell Ranger count v7 to an optimised GRCh38 2020-A-based reference (Pool et al. 2023); also aligned to the standard 10x reference for nuclear-fraction calculation {trunk}
2. [upstream] Ambient RNA correction per sample — SoupX {trunk}
3. [upstream] Low-quality nucleus removal — bottom 2 % of UMI counts (or clustering with them) and > 5 % mitochondrial reads removed {trunk}
4. [upstream] Doublet removal — DoubletFinder in non-multiplexed libraries plus removal of clusters > 60 % doublets; in the multiplexed run, freemuxlet (popscle v0.1) genetic demultiplexing with a 1000 Genomes exonic VCF, keeping singlets; donor-to-sample matching by CMO counts {trunk}
5. [upstream] Damaged-nucleus removal — DropletQC nuclear fraction < 0.5 removed {trunk}
6. EC stream sample analysed alone — Seurat, SCTransform normalisation, 80 PCs for UMAP, unsupervised clustering, annotation into 14 cell types including young excitatory and young inhibitory neurons; inhibitory neurons split into CGE (NR2F2) and MGE (LHX6) clusters {trunk}
7. Lineage trajectories from radial glia in the stream sample — Monocle — RG bifurcating into a neurogenic (EOMES → TBR1/SLC17A6) and an oligodendrocyte (OLIG2/SOX10 → MBP/MOG) branch {trunk}
8. Merge all 21 samples, log-normalise (scale factor 10,000), variable genes with sex-chromosome genes removed, scale, PCA (50), UMAP and SNN graph on 22 PCs, clustering at several resolutions — Seurat 4 — no batch integration {trunk} [paper≠code]
9. Major cell-type annotation of the merged dataset (11 types including "Cortical Interneurons") — method not described in paper or code; labels shipped in the GEO metadata {trunk}
10. Subset cortical interneurons (20,470 nuclei); re-normalise, variable genes minus sex genes, scale all genes, PCA (20), UMAP and SNN on 8 PCs, cluster (resolution 0.5 used for display: 14 clusters) — Seurat {trunk} [paper≠code]
11. Mature-type label transfer — Seurat anchors (15 dims) from the Allen/SEA-AD MTG GABAergic reference (integrated across donors) onto mature postnatal-EC interneurons only; subclass labels give 9 mature identities {trunk}
12. Immature identities — manual grouping of resolution-2 clusters into 5 immature identities (Mix, CGE-1, CGE-2, MGE-1, MGE-2); the five identities are in the Results (Fig. 6d), the cluster-to-identity mapping is [code-only] {trunk}
13. Identity marker genes — Seurat FindAllMarkers Wilcoxon (only positive), heat-map genes expressed in > 50 % of cells of the identity, protein-coding, top 20 per identity {trunk}
14. Pseudotime and lineages — Monocle 3 on the interneuron UMAP; learn_graph nn.k = 10, minimal_branch_len = 30, euclidean_distance_ratio = 3, geodesic_distance_ratio = 0.1; root at MGE–CGE branch point; six lineages chosen manually with choose_graph_segments {trunk} [paper≠code]
15. Lineage composition of EC stream cells — count stream nuclei per lineage (single-lineage vs overlapping) {trunk} [paper≠code]
16. Spatial (layer) label transfer — Seurat anchors (15 dims) from the integrated Fang et al. 2022 MERFISH interneuron reference (L2/L3 labels) onto mature postnatal-EC interneurons {trunk}
17. CGE LAMP5 subset (Im. CGE-2 + Lamp5); Lamp5 cells labelled superficial (iLAMP5.1) or deep (iLAMP5.3) by the MERFISH transfer {trunk}
18. Superficial vs deep LAMP5 DE — edgeR quasi-likelihood F-test on pseudobulk counts aggregated by donor, design ~ cluster + donor {trunk}
19. Layer module scores — Seurat AddModuleScore with the top 10 superficial and top 10 deep DE genes, rescaled to 0–1; stream cells plotted on the two scores {trunk} [paper≠code]
20. Co-expression modules — hdWGCNA: genes in ≥ 5 % of nuclei, metacells k = 20 / max_shared = 10 per sample, signed network, soft power 3, 5 modules, module–trait correlations {branch: ED Fig. 12} [paper≠code]
21. Cell-type marker tables and heat maps for the merged dataset (ED Fig. 10f, Suppl. Table 5), interneuron clusters (ED Fig. 11f), per-identity pseudobulk QLF (Suppl. Table 6) and the superficial/deep LAMP5 top-25 heat map (ED Fig. 13i) {branch: ED Fig. 10f / ED Fig. 11f / ED Fig. 13i / Suppl. Tables 5–6}

## B. Full parameter record

### Step 0: Input
- Loaded by: code/ECstream/1.merging/1.merging.rmd:52-92 (download from GEO by GSM, plus `GSE199762_samples_from_GSE186538.tar.gz`), read at :96-105 with `ReadMtx(..., feature.column = 1)` and `CreateSeuratObject(counts, meta.data)` (no min.cells/min.features filter).
- Object: one sparse matrix + metadata CSV per sample; 21 samples: CGE, MGE, LGE, EC_Stream, dEC, H71, H31, H37, H48-g1, H48-g2, H39-g1, H39-g2, H46-g1, H46-g2, H29-g1, H29-g2, H33-g1, H33-g2, hsb231, hsb237, hsb628 (sample order from 1.merging.nb.html output). Merged: 124,917 nuclei (SNN graph node count, 1.merging.nb.html).
- Already done to it: alignment, SoupX ambient correction, UMI/mitochondrial filtering, DoubletFinder / freemuxlet doublet removal, DropletQC nuclear-fraction filtering — all by the authors (paper §Read alignment, quality control and integration with adult EC dataset; §Sample demultiplexing and doublet removal); the three adult samples re-aligned and re-processed by the authors with the same workflow (paper same §). Major cell-type annotation `all.exp_type` and highlight flags (`stream_highlight`, `dec_highlight`) present in the deposited metadata (code uses them without creating them: 1.merging.rmd:152, 205, 327).
- Not yet done to it: normalisation, dimensionality reduction, clustering, any interneuron-level annotation, trajectory, DE.
- Evidence: paper §Data availability ("Count matrices for each sample and metadata were deposited in GEO"); data_readme.md row for GSE199762 ("ambient-corrected non-integer counts"); code begins from these files with no QC calls; `nuclear_fraction` and `percent.mt` already in metadata (5.wgcna.rmd:342).

### Step 1: Alignment [upstream]
- Tool: Cell Ranger count v7 (version source: paper §Read alignment)
- Figure: none (feeds step 2)
- Path: trunk
- Input: FASTQ (dbGaP phs003509; GSE186538 for adult samples)
- Output: per-sample count matrices and BAMs
- Parameters:
  - reference = optimised reference based on GRCh38 2020-A (Pool et al., Nat Methods 2023) (paper §Read alignment)
  - second alignment to the standard 10x reference, for intronic-read fraction (paper §Read alignment)
  - include-introns / other Cell Ranger options = UNSPECIFIED
- Model / reference: GRCh38 2020-A-based optimised reference (paper)
- Seed: not applicable

### Step 2: Ambient RNA correction [upstream]
- Tool: SoupX, version UNSPECIFIED
- Figure: none (feeds step 3)
- Path: trunk
- Input: per-sample Cell Ranger output
- Output: corrected (non-integer) counts
- Parameters:
  - contamination fraction / estimation mode = UNSPECIFIED
  - clusters supplied to SoupX = UNSPECIFIED
- Seed: UNSPECIFIED

### Step 3: Low-quality nucleus filtering [upstream]
- Tool: UNSPECIFIED (custom)
- Figure: none
- Path: trunk
- Input: per-sample SoupX-corrected matrices
- Output: barcodes passing UMI and mitochondrial filters
- Parameters:
  - UMI filter = remove bottom 2 % of UMI counts per sample, or barcodes clustering with them (paper §Read alignment)
  - mitochondrial fraction = remove > 5 % (paper §Read alignment)
  - minimum genes per nucleus = UNSPECIFIED (a minimum gene count filter is listed among the QC criteria in the Reporting Summary §Data exclusions; its value is not given)
  - DropletUtils v1.18.1 is listed in the Reporting Summary §Software and code and loaded at 1.merging.rmd:16 (sessionInfo DropletUtils_1.18.1) but never called in the repository; its role upstream (e.g. barcode-rank/UMI filtering) = UNSPECIFIED
- Seed: not applicable

### Step 4: Doublet removal and demultiplexing [upstream]
- Tool: DoubletFinder v2.0.3 (version source: Reporting Summary §Software and code) for non-multiplexed libraries; freemuxlet in popscle v0.1 for the multiplexed run (paper §Sample demultiplexing and doublet removal)
- Figure: none
- Path: trunk
- Input: QC-filtered barcodes; Cell Ranger BAMs (multiplexed run)
- Output: singlet barcodes with donor assignment
- Parameters:
  - DoubletFinder pN, pK, expected doublet rate = UNSPECIFIED
  - remove clusters composed of > 60 % assigned doublets (paper)
  - freemuxlet input = Cell Ranger BAMs; SNP reference = custom 1000 Genomes VCF filtered for high variant confidence, MAF 0.01 and exonic variants (paper)
  - freemuxlet number of samples = UNSPECIFIED (five suspensions pooled per paper)
  - keep only freemuxlet "singlets"; drop "doublets" and "ambiguous" (paper)
  - donor-to-sample matching by amount of each CMO in each freemuxlet donor (paper)
- Seed: UNSPECIFIED

### Step 5: Nuclear-fraction filtering [upstream]
- Tool: DropletQC, version UNSPECIFIED
- Figure: ED Fig. 10e shows nuclear fraction of retained nuclei
- Path: trunk
- Input: singlet barcodes; alignment to the standard 10x reference for intronic reads
- Output: nuclei with nuclear fraction ≥ 0.5 (the GEO deposit, step 0)
- Parameters:
  - nuclear fraction threshold = discard < 0.5 (paper §Read alignment, citing Caglayan et al. 2022)
- Seed: not applicable

### Step 6: EC stream sample analysed alone
- Tool: Seurat (v4.2 per paper; version actually used for this object UNSPECIFIED); SCTransform (paper §Merging, normalization…)
- Figure: Fig. 4b, 4c, 4d; Suppl. Table 4
- Path: trunk
- Input: EC_Stream sample (GSE199762)
- Output: `stream.exp` object with `cell_type` and `SCT_snn_res.0.5` (referenced at code/ECstream/6.figures/6.figures.rmd:37, 47-102; the object's construction code is not in the repository)
- Parameters:
  - normalisation = SCTransform (paper §Merging, normalization, dimensionality reduction and clustering)
  - PCs for UMAP = 80 (paper same §)
  - neighbours / clustering resolution for cell types = UNSPECIFIED; inhibitory CGE vs MGE split read from `SCT_snn_res.0.5` within "Young inhibitory neurons" (6.figures.rmd:90-92) — resolution 0.5 for this split [code-only]
  - Fig. 4c feature plots drawn from the SCT assay (6.figures.rmd:65-74); Fig. 4d = fraction of `cell_type` among young excitatory + young inhibitory nuclei, and of `SCT_snn_res.0.5` within young inhibitory nuclei (6.figures.rmd:79-99) [code-only]
  - annotation method = UNSPECIFIED (cluster labels named by marker genes: DCX, TBR1, SLC17A6, GAD2, DLX2, NR2F2, PROX1, LHX6 shown, 6.figures.rmd:66)
  - markers = Seurat FindAllMarkers Wilcoxon, P adjusted in p_val_adj (Suppl. Table 4 header)
- Seed: UNSPECIFIED
- Discrepancy: none recorded; code for building this object is absent.

### Step 7: Radial-glia lineage trajectories in the stream sample
- Tool: Monocle (version UNSPECIFIED for this object)
- Figure: Fig. 5d
- Path: trunk
- Input: EC stream object from step 6
- Output: `stream.neuro_oligo_lineages.monocle.object.rds` with `pseudotime`, `neuro_lineage`, `oligo_lineage` (6.figures.rmd:109-176; construction code absent)
- Parameters:
  - learn_graph settings, root choice, lineage selection = UNSPECIFIED (the Methods' Monocle parameters are stated for the interneuron dataset, step 14; not shown to apply here)
  - genes plotted along pseudotime: neurogenic TNC, EOMES, DCX, TBR1, SLC17A6; oligodendrocyte TNC, EGFR, OLIG2, SOX10, MBP (6.figures.rmd:145, 165), RNA-assay log-normalised values (6.figures.rmd:141), smoothed with geom_smooth (smoother UNSPECIFIED; ggplot2 default)
- Seed: UNSPECIFIED

### Step 8: Merge, normalise, reduce and cluster all nuclei
- Tool: Seurat 4.3.0.1 per sessionInfo (1.merging.nb.html); paper says v4.2; R 4.2.3
- Figure: ED Fig. 10a–e
- Path: trunk
- Input: 21 per-sample objects (step 0)
- Output: `all.exp` (124,917 nuclei)
- Parameters:
  - merge without integration: `merge()` (1.merging.rmd:110); no batch correction in code (see "Paper vs code" below for the Methods heading)
  - NormalizeData: LogNormalize, scale factor 10,000 (paper §Merging…; code default call 1.merging.rmd:121)
  - FindVariableFeatures: method and number = UNSPECIFIED (not set in code, 1.merging.rmd:123; tool default is vst, 2,000 features)
  - sex genes removed from variable features: TTTY14, NLGN4Y, USP9Y, UTY, XIST, RPS4X, TMSB4X, TSIX (1.merging.rmd:41, 126) [code-only]
  - ScaleData on variable features, run before the sex genes are removed from the variable-feature list (1.merging.rmd:124, 126)
  - RunPCA npcs = 50 (1.merging.rmd:129)
  - UMAP and FindNeighbors dims = 1:22 (paper; 1.merging.rmd:132-133)
  - FindClusters resolutions = 0.5, 0.8, 1, 1.5, 2 (1.merging.rmd:134) → 34, 44, 50, 59, 69 clusters (1.merging.nb.html); the figure code plots resolution 0.8 (6.figures.rmd:570) and carries it as an ED Fig. 10f heat-map annotation (6.figures.rmd:645); the ED Fig. 10 legend names no clustering panel; 1.merging.rmd:160 plots resolution 1 for inspection only
  - clustering algorithm = UNSPECIFIED (not set; tool default is Louvain, which the 1.merging.nb.html log shows ran)
  - FindNeighbors k.param = UNSPECIFIED (tool default is 20)
- Seed: 42 (Seurat default, stated in code comment 1.merging.rmd:236)
- Paper vs code: paper Seurat v4.2 and R v4.1 (Methods §Merging, normalization…; Reporting Summary §Software and code); code environment Seurat 4.3.0.1, SeuratObject 4.1.3, R 4.2.3 (1.merging.nb.html sessionInfo, :3036, :3057-3058); published figures/tables follow code (the cluster counts and nuclei numbers in the rendered notebook come from this environment). Marking: T3 accepts any Seurat 4 release or an equivalent framework, so either side scores full.
- Paper vs code: paper Methods heading "Read alignment, quality control and integration with adult EC dataset" (the body text says the samples were "merged and normalized", §Merging…); code merges the 21 samples with `merge()` and runs no batch correction (1.merging.rmd:110-134); published figures/tables follow code (ED Fig. 10b–d UMAPs drawn from the merged, uncorrected object; Reporting Summary §Replication reports minimal batch effects). Marking: P2 expects a plain merge and accepts integration as a justified alternative if R6–R10 still hold.

### Step 9: Major cell-type annotation
- Tool: UNSPECIFIED
- Figure: ED Fig. 10a, 10f; Suppl. Table 5
- Path: trunk
- Input: `all.exp`
- Output: `all.exp_type` with 11 types: Vascular Cells, Excitatory Neurons, Astrocytes, Oligodendrocytes, Microglia, Cortical Interneurons, Non-cortical Interneurons, Ependymal Cells, OPCs, Progenitor Cells, Dividing Cells (Suppl. Table 5)
- Parameters:
  - annotation procedure = UNSPECIFIED (paper silent; code reads the label from GEO metadata)
  - overview marker genes plotted: GFAP, HOPX, TOP2A, EOMES, DCX, TBR1, SLC17A7, GAD2, LHX6, NR2F2, PROX1, CALB2, LAMP5, RELN, VIP, NPY, SST, OLIG2, SOX10, MBP, FOXJ1, PECAM1, PDGFRB, ADAM28 (1.merging.rmd:141)
- Seed: UNSPECIFIED

### Step 10: Interneuron maturation dataset
- Tool: Seurat 4.3.0.1 (sessionInfo)
- Figure: Fig. 6b–e; ED Fig. 11a–e, g–j
- Path: trunk
- Input: `all.exp` nuclei with `all.exp_type == "Cortical Interneurons"` (1.merging.rmd:231-234)
- Output: `inter.exp` (20,470 nuclei; 1.merging.nb.html and 5.wgcna.rmd:61)
- Parameters:
  - cell order restored with supplied `reorder_index.Rdata` before normalisation, for exact PCA/UMAP reproduction (1.merging.rmd:236-239) [code-only]
  - NormalizeData LogNormalize, scale factor 10,000 (paper §Merging…); FindVariableFeatures method and number = UNSPECIFIED (not set; tool default is vst, 2,000 features); sex genes removed; ScaleData on all genes (1.merging.rmd:246-252)
  - RunPCA npcs = 20; UMAP and FindNeighbors dims = 1:8 (paper "8 PCs"; 1.merging.rmd:255-258)
  - clustering algorithm = UNSPECIFIED (tool default Louvain, as logged in 1.merging.nb.html); k.param = UNSPECIFIED (tool default is 20)
  - FindClusters resolutions 0.5, 0.8, 1, 1.5, 2 → 14, 21, 24, 28, 37 clusters (1.merging.nb.html); resolution 0.5 used for ED Fig. 11a; resolution 2 used for immature identities (step 12)
  - UMAP_1 multiplied by −1 for display (1.merging.rmd:269)
  - BuildClusterTree on res 0.5, dims 1:8 to order clusters (1.merging.rmd:260-267)
- Seed: 42 (Seurat default; code comment)
- Paper vs code: paper Seurat v4.2 and R v4.1 (Methods §Merging…; Reporting Summary §Software and code); code Seurat 4.3.0.1, R 4.2.3 (same notebook as step 8, 1.merging.nb.html sessionInfo :3036, :3058); published figures/tables follow code (the 20,470 nuclei and 14 clusters come from the rendered notebook). Marking: T3 accepts any Seurat 4 release or an equivalent framework, so either side scores full.

### Step 11: Mature interneuron label transfer (MTG reference)
- Tool: Seurat 4 FindTransferAnchors / TransferData (paper §Label transfer; code/ECstream/2.label_transfer/2.label_transfer.rmd:300-369)
- Figure: Fig. 6e; ED Fig. 11
- Path: trunk
- Input: query = subset of `inter.exp` restricted to clusters of mature interneurons of the postnatal cortex (`mature_interneurons.RData`, not in repository; selection criterion UNSPECIFIED beyond paper's "clusters composed of mature interneurons found in the postnatal cortex"); reference = Allen/SEA-AD MTG snRNA-seq ("Reference_MTG_RNAseq_final-nuclei.2022-06-07", 2.label_transfer.rmd:301), ref. 22 (Gabitto et al. 2023)
- Output: `mtgref.predicted.id_L2` (subclass) and `_L3` (cluster) per query nucleus
- Parameters:
  - reference subset: class_label == "Neuronal: GABAergic" (2.label_transfer.rmd:302-303)
  - reference integration: split by `external_donor_name_label`; per donor NormalizeData + FindVariableFeatures vst 2000; SelectIntegrationFeatures; FindIntegrationAnchors + IntegrateData (reduction UNSPECIFIED; tool default is CCA); ScaleData; RunPCA; 15 PCs for UMAP/neighbours; FindClusters 0.5 (2.label_transfer.rmd:305-331) [code-only]
  - FindTransferAnchors reference.assay = "integrated", dims = 1:15 (2.label_transfer.rmd:343-349)
  - TransferData refdata = subclass_label (L2) and cluster_label (L3)
  - query normalisation = LogNormalize RNA assay (as in step 10)
  - prediction-score filter = none in code
- Seed: UNSPECIFIED
- Discrepancy: code comment (2.label_transfer.rmd:198) says the reference was normalised with SCT "the same normalization method (SCT) of my query dataset", but the code uses NormalizeData for reference and query.

### Step 12: Immature identities (cluster mapping [code-only])
- Tool: manual assignment (2.label_transfer.rmd:425-470)
- Figure: Fig. 6d
- Path: trunk
- Input: `inter.exp` resolution-2 clusters
- Output: `inter_type` (5 immature + 9 mature), `subpallium_type`, `mature_type`
- Parameters:
  - Immature Interneurons – MGE 1 = res-2 clusters 5, 0, 13, 11, 15, 34, 21, 6, 32, 4, 17, 9, 23, 10, 35
  - Immature Interneurons – Mix = clusters 0, 2, 18 (cluster 0 listed twice; Mix overwrites MGE 1)
  - Immature Interneurons – MGE 2 = 27, 28, 33
  - Immature Interneurons – CGE 1 = 1, 8, 24, 25, 19, 16, 36, 3
  - Immature Interneurons – CGE 2 = 26, 12, 29, 30
  - mature label from MTG subclass overrides immature label where present (`coalesce`, :453)
  - lineage grouping: Vip, Pax6, Sncg, Lamp5 → Mature CGE-derived; Sst, Sst Chodl, Pvalb, Chandelier, Lamp5 Lhx6 → Mature MGE-derived (:474-476)
  - criteria for assigning clusters to immature identities = UNSPECIFIED (markers SOX4/SOX11, DCX, NR2F2/PROX1, LHX6 by paper text)
- Seed: not applicable (deterministic assignment)

### Step 13: Identity marker genes
- Tool: Seurat FindAllMarkers, Wilcoxon rank-sum (paper §Differential gene expression; 2.label_transfer.rmd:503-504)
- Figure: Fig. 6f; Suppl. Table 6 (Wilcoxon sheet)
- Path: trunk
- Input: `inter.exp_step2`, Idents = `inter_type` (2.label_transfer.rmd:503)
- Output: `inter.exp_markers_by_intertype.rds` (2.label_transfer.rmd:506); Fig. 6f heat map
- Parameters:
  - only.pos = TRUE (2.label_transfer.rmd:504); logfc.threshold = UNSPECIFIED (tool default is 0.25); min.pct = UNSPECIFIED (tool default is 0.1); Suppl. Table 6 header: "default FindAllMarkers()"
  - heat-map selection: genes with pct.1 > 0.5, protein-coding only, top 20 per identity, no gene repeated (6.figures.rmd:233-250; paper "expressed in at least 50 % of cells in each identity")
  - heat map: 1,300 sampled nuclei split evenly across identities, scaled data clipped at ±2 (6.figures.rmd:251-266)
- Seed: UNSPECIFIED (cell sampling)

### Step 14: Pseudotime and maturation lineages
- Tool: Monocle 3 via SeuratWrappers::as.cell_data_set (minor version UNSPECIFIED; "Monocle (v3)" in Reporting Summary) (paper §Pseudotime estimation; code/ECstream/3.monocle/3.monocle.rmd:68-136)
- Figure: Fig. 6g; ED Fig. 11e
- Path: trunk
- Input: `inter.exp` with its Seurat UMAP
- Output: `pseudotime` and six lineage membership columns
- Parameters:
  - cluster_cells reduction_method = "UMAP", cluster_method = "louvain", k = 50 (3.monocle.rmd:71) [code-only]
  - learn_graph close_loop = TRUE; nn.k = 10, minimal_branch_len = 30, euclidean_distance_ratio = 3, geodesic_distance_ratio = 0.1 (paper; 3.monocle.rmd:75-79)
  - root = node closest to the MGE–CGE branching point, chosen interactively (paper; `order_cells()` with no root argument, 3.monocle.rmd:91); Results describe the start as the Im. Mix (SOX4+ SOX11+) cluster
  - six lineages selected interactively with choose_graph_segments from the root to end points for VIP/SNCG/PAX6, CGE-LAMP5, MGE-LAMP5 (LAMP5 LHX6), chandelier, SST and PVALB (3.monocle.rmd:113-127); cell lists supplied as `cells_in_each_lineage.Rdata` (not in repository)
  - pseudotime of cells unreachable from the root (Inf) set to NA (3.monocle.rmd:134) [code-only]; as written the line reads `pseudotime` from `inter.exp_step2` (which has no such column) rather than `inter.exp_step3`, so its effect on the saved object is UNSPECIFIED
  - histogram of sample origin along pseudotime: 12 bins, position = "fill" (3.monocle.rmd:212-215; 6.figures.rmd g (bottom) section)
  - Fig. 6g top-row lineage plots use coordinates `umap14_1`/`umap14_2` (6.figures.rmd:329-374), an embedding created nowhere in the repository; 3.monocle.rmd:149-205 draws the same panels on the Seurat `umap` (dims 1:8, step 10)
- Seed: UNSPECIFIED
- Paper vs code: paper places the Monocle analysis on the interneuron maturation dataset whose UMAP is built from 8 PCs (Methods §Merging… and §Pseudotime estimation; Fig. 6g legend "main maturation trajectories inferred from Monocle"); code learns the graph on that 8-PC Seurat UMAP (3.monocle.rmd:68-79) but draws the Fig. 6g top row on `umap14_1`/`umap14_2` coordinates that nothing in the repository creates (6.figures.rmd:329-374); published figures/tables follow undeterminable (the `umap14` embedding cannot be inspected). Marking: no rubric row scores the display embedding; T4, P9, P10 and R9 are unaffected.

### Step 15: Lineage composition of EC stream cells
- Tool: custom R (3.monocle.rmd:268-298; 6.figures.rmd:478-497)
- Figure: Fig. 6h
- Path: trunk
- Input: `inter.exp_step3` metadata (six `*_lin` columns)
- Output: per-lineage counts of EC stream nuclei (Fig. 6h bar)
- Parameters:
  - stream cells = `sample == "EC Stream"`; a cell in exactly one lineage is counted in that lineage; any other cell — in more than one lineage or in none — gets NA from `extract_single_non_na` and is then relabelled "Overlapping Trajectories" (3.monocle.rmd:268-283; same code 6.figures.rmd:469-482)
- Seed: not applicable
- Paper vs code: paper Fig. 6h legend "Number of cells from the EC stream in each of the trajectories shown in g", with the grey bar labelled "Overlapping trajectories" (Fig. 6h); code puts stream cells in more than one lineage and stream cells in no lineage together in that bar (`extract_single_non_na`, 3.monocle.rmd:270-283; 6.figures.rmd:469-482); published figures/tables follow code (the panel is drawn by 6.figures.rmd). Marking: R10 scores whether the CGE-LAMP5 trajectory holds the most stream cells and does not say how the grey bar is treated; either side scores full pending the user's decision.

### Step 16: Spatial (layer) label transfer (MERFISH reference)
- Tool: Seurat FindTransferAnchors / TransferData (2.label_transfer.rmd:141-278)
- Figure: Fig. 6i; ED Fig. 13e
- Path: trunk
- Input: query = the same mature postnatal-EC subset as step 11; reference = Fang et al. 2022 MERFISH, human samples with 4,000-gene panels (Dryad doi 10.5061/dryad.x3ffbg7mw)
- Output: `spatialref.predicted.id_L2`, `spatialref.predicted.id_L3`
- Parameters:
  - reference subset: cluster_L1 == "INC" (interneurons) per run (:204-205)
  - per run NormalizeData, FindVariableFeatures vst 2000; SelectIntegrationFeatures; FindIntegrationAnchors + IntegrateData; ScaleData; RunPCA; 15 PCs; FindClusters 0.5 (:203-228) [code-only]
  - FindTransferAnchors reference.assay = "integrated", dims = 1:15 (:258-264)
  - TransferData refdata = cluster_L2 and cluster_L3
- Seed: UNSPECIFIED

### Step 17: CGE LAMP5 subset and layer identity
- Tool: Seurat subset (code/ECstream/4.lamp5/4.lamp5.Rmd:52-67)
- Figure: Fig. 6i; ED Fig. 13a–f
- Path: trunk
- Input: `inter.exp_step3` with `inter_type` and `spatialref.predicted.id_L3`
- Output: `lamp5.exp` with `inter_type2` (Im. CGE-2 / superficial / deep)
- Parameters:
  - subset inter_type in {Immature Interneurons – CGE 2, Lamp5}
  - superficial = spatialref.predicted.id_L3 == "iLAMP5.1"; deep = "iLAMP5.3"; Im. CGE-2 keeps its own label (:63-67)
  - Lamp5 cells with any other MERFISH L3 label keep "Lamp5", which is not a level of the `inter_type2` factor, so they become NA and drop out of the layer comparison (:65-67) [code-only]
- Seed: not applicable

### Step 18: Superficial vs deep LAMP5 pseudobulk DE
- Tool: edgeR v3.42 (paper; Suppl. Table 8 header; 3.42.2 in 1.merging sessionInfo) via Seurat2PB (4.lamp5.Rmd:94-157)
- Figure: Fig. 6j; ED Fig. 13i; Suppl. Table 8
- Path: trunk
- Input: superficial and deep LAMP5 nuclei (postnatal EC; mature subset only, because spatial labels exist only there)
- Output: QLF table; contrast 2 = superficial vs others (positive logFC = superficial)
- Parameters:
  - pseudobulk = Seurat2PB(sample = "donor", cluster = "inter_type2") (:96)
  - pseudobulk sample filter: library size > 4 × 10^4 (:102) [code-only]
  - filterByExpr(group = cluster, min.count = 10, min.total.count = 20) (:107) [code-only]
  - TMM normalisation (normLibSizes) (:112)
  - design = ~ cluster + donor (paper "aggregated by donor"; :120; Suppl. Table 8)
  - estimateDisp robust = TRUE; glmQLFit robust = TRUE (:127, :133)
  - contrast: each cluster vs mean of others (:141-146); with two clusters, superficial vs deep
  - volcano significance colouring: |logFC| > 1 and −log10 P > 2 (:169-170)
  - multiple-testing correction = none applied in code; Suppl. Table 8 lists 809 genes with P < 0.01 (390 superficial-enriched, 419 deep-enriched)
- Seed: not applicable

### Step 19: Layer module scores
- Tool: Seurat AddModuleScore (paper; 4.lamp5.Rmd:189-207)
- Figure: Fig. 6k; ED Fig. 13g, h
- Path: trunk
- Input: `lamp5.exp` (step 17) and the step-18 QLF table
- Output: `lamp5.1_score` (superficial), `lamp5.3_score` (deep), `lamp5_score` per nucleus (4.lamp5.Rmd:201-207)
- Parameters:
  - gene sets = 10 genes with the largest positive logFC (superficial) and 10 with the largest negative logFC (deep) (code :190-196)
  - P-value filter: see "Paper vs code" below
  - gene sets under the paper's rule, read from Suppl. Table 8 (all rows have P < 0.01; pointed to from the Fig. 6j Results sentence): superficial COL5A2, SGO1-AS1, HS6ST3, NDNF, SST, NR2F2-AS1, NR2F2, AC005064.1, COL21A1, PLD5; deep CDH13, IL1RAP, LIN7A, TOX, PKP2, PLCXD3, SLIT2, NTNG1, UNC13C, RASGRF2 (MOESM10, sheet QLF). The code's unfiltered top-10 lists are not recorded in the repository
  - cells scored = the whole step-17 subset (Im. CGE-2 + Lamp5, all ages and regions) on the RNA assay (4.lamp5.Rmd:198-199)
  - nbin = UNSPECIFIED (tool default is 24); ctrl = UNSPECIFIED (tool default is 100)
  - scores rescaled to 0–1 with scales::rescale_mid(mid = 0.5) (:205-206); difference score superficial − deep (:207)
  - plot: stream cells overlaid on 2-D density of non-stream cells (density bins = 10) (:220-231)
- Seed: UNSPECIFIED (not set; AddModuleScore tool default seed is 1)
- Paper vs code: paper "the 10 DE genes with the highest fold change and P < 0.01" per side (Methods §Differential gene expression and module scores; ED Fig. 13g legend "top 10 DE genes"); code takes the top 10 by logFC from the full QLF table with no P filter (4.lamp5.Rmd:190-199); published figures/tables follow code (Fig. 6k and ED Fig. 13g–h are drawn from the object scored by 4.lamp5.Rmd:199). Whether the two gene lists actually differ is undeterminable, because Suppl. Table 8 holds only P < 0.01 rows. Marking: P13 passes 5–50 genes per side with no P-value condition, and R13 scores direction only, so either side scores full pending the user's decision.

### Step 20: hdWGCNA co-expression modules
- Tool: hdWGCNA (version UNSPECIFIED) with WGCNA (code/ECstream/5.wgcna/5.wgcna.rmd)
- Figure: ED Fig. 12; Suppl. Table 7
- Path: branch(ED Fig. 12)
- Input: `inter.exp` with pseudotime
- Output: modules INH-M1..M5, eigengenes, kME, hub genes (Suppl. Table 7), module–trait correlations (ED Fig. 12)
- Parameters:
  - set.seed(12345) (:32)
  - re-run NormalizeData and FindVariableFeatures (:53)
  - SetupForWGCNA gene_select = "fraction", fraction = 0.05 (:55-59)
  - MetacellsByGroups group.by = c("all.exp_type", "sample"), k = 20, max_shared = 10 (paper; :73-78); NormalizeMetacells
  - SetDatExpr group "Cortical Interneurons", assay RNA, slot data (:103-108)
  - TestSoftPowers networkType = "signed"; ConstructNetwork soft_power = 3 (:114-134)
  - ModuleEigengenes exclude_grey = TRUE; ModuleConnectivity; modules renamed INH-M1..M5 (:147-165)
  - hub genes n_hubs = 200 → Suppl. Table 7 (:184)
  - ModuleTraitCorrelation traits: numeric age (23GW = 0.4, 14d = 0.78 … 79y = 79.74 years), pseudotime, nCount_RNA, percent.mt, nuclear_fraction (:325-347)
- Seed: 12345
- Paper vs code: paper metacells aggregate nuclei "that belonged to the same sample" (Methods §Gene co-expression analysis); code groups by `all.exp_type` × `sample` (5.wgcna.rmd:73-78); published figures/tables follow code, though the two are equivalent here because every nucleus in `inter.exp` has `all.exp_type` "Cortical Interneurons" (step 10 subset). Marking: P14 accepts a justified alternative and does not say how the grouping is treated; either side scores full pending the user's decision.

### Step 21: Additional marker tables
- Tool: Seurat FindAllMarkers (Wilcoxon) and edgeR QLF pseudobulk (~ cluster + sample) (Suppl. Tables 5, 6 headers)
- Figure: ED Fig. 10f, ED Fig. 11f, ED Fig. 13i; Suppl. Tables 5–6
- Path: branch(ED Fig. 10f / ED Fig. 11f / ED Fig. 13i / Suppl. Tables 5–6)
- Input: `all.exp` (ED Fig. 10f), `inter.exp` res-0.5 clusters (ED Fig. 11f), `lamp5.exp` + step-18 QLF (ED Fig. 13i)
- Output: marker heat maps; Suppl. Tables 5–6
- Parameters:
  - ED Fig. 10f: top 8 protein-coding markers per cell type, no gene repeated, 2,000 sampled nuclei split evenly across cell types, scaled data clipped at ±2 (6.figures.rmd:616-651); input marker table `all.exp.markers_bycelltype` is created nowhere in the repository (Suppl. Table 5 Wilcoxon sheet header: default FindAllMarkers()); cell-type order from BuildClusterTree on `all.exp_type` with the variable features (1.merging.rmd:223-224; legend "ordered by the results of hierarchical clustering")
  - ED Fig. 13i: top 25 superficial (largest positive logFC) and top 25 deep (largest negative logFC) genes from the step-18 QLF table with no P filter; 2,000 nuclei sampled from Im. CGE-2 + superficial + deep cells in "Migratory Stream" and "Postnatal EC"; RNA scaled data, colour range ±4; columns split by region × layer identity and ordered by pseudotime (6.figures.rmd:859-917; same code 4.lamp5.Rmd:256-313)
  - ED Fig. 11f: FindAllMarkers only.pos on res-0.5 clusters; genes with pct.1 > 0.7, excluding MT- genes, top 5 per cluster (6.figures.rmd:771-781)
  - QLF tests for Suppl. Tables 5–6: code not in repository; pseudobulk sample filter, filterByExpr settings = UNSPECIFIED
- Seed: UNSPECIFIED (heat-map cell sampling for ED Figs. 10f and 13i; no seed set in 6.figures.rmd)

## C. Results and conclusions

| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | Stream sample (14 d) contains 14 cell types: radial glia, astrocytes, ependymal cells, dividing cells, intermediary progenitors, early OPCs, OPCs, differentiating OPCs, oligodendrocytes, young excitatory neurons, young inhibitory neurons, microglia, immune mix, vascular/perivascular cells | 14 types (Suppl. Table 4; Fig. 4b) | 6 |
| R2 | Most DCX-expressing neurons in the stream are inhibitory (DLX2+ GAD2+); a smaller fraction excitatory (TBR1+) | 72.2 % inhibitory (Fig. 4d) | 6 |
| R3 | Immature inhibitory neurons fall into two clusters, the larger NR2F2+ (CGE-like), the smaller LHX6+ (MGE-like) | 86.5 % in the NR2F2+ cluster | 6 |
| R4 | A radial-glia cluster (TNC, SOX2, VIM, HOPX) distinct from astrocytes; trajectories from RG split into a neurogenic branch (EOMES → DCX, TBR1, SLC17A6) and an oligodendrocyte branch (OLIG2, SOX10 → MBP, MOG); no intermediate progenitors or trajectory linking RG to immature inhibitory neurons | 2 branches | 7 |
| R5 | Merged dataset: 124,917 nuclei from 21 samples, 11 major cell types | 124,917 (1.merging.nb.html; not stated in paper); 11 types (Suppl. Table 5) | 8, 9 |
| R6 | Interneuron maturation dataset shows a continuum from proliferating (TOP2A+) through immature (DCX+) to mature (GABRB2+) cells ordered by donor age | 20,470 nuclei; 14 clusters at resolution 0.5 (both from 1.merging.nb.html; not stated in paper) | 10 |
| R7 | Five immature identities (Im. Mix, CGE-1, CGE-2, MGE-1, MGE-2) and nine mature identities (VIP, PAX6, SNCG, LAMP5, LAMP5 LHX6, chandelier, PVALB, SST, SST CHODL); CGE and MGE, but not LGE, lineages present in EC from 23 GW to adulthood | 5 + 9 | 11, 12 |
| R8 | EC stream nuclei lie mainly in Im. CGE-2 (one of the two immature CGE clusters) | — | 12 |
| R9 | Six maturation trajectories from Im. Mix, with an early CGE/MGE split | 6 | 14 |
| R10 | Most EC stream cells are on CGE-derived trajectories, mainly the early CGE-LAMP5 trajectory; fewer on the VIP/SNCG/PAX6 trajectory and very few on MGE trajectories | Fig. 6h counts | 15 |
| R11 | Very few 23-GW EC cells on the LAMP5 trajectory | — | 14, 15 |
| R12 | Superficial-layer LAMP5 cells express more RELN, NDNF, NCAM2 (also COL5A2, ROBO1, CDH9, NR2F2); deep-layer LAMP5 cells more RASGRF2, FBXL7, CDH13 (also PRELID2, PKP2, CCK) | 809 genes at P < 0.01 (390 up superficial, 419 up deep); e.g. NDNF logFC 4.70, NCAM2 3.43, RELN 3.19, RASGRF2 −2.22, CDH13 −3.92 | 18 |
| R13 | Most EC stream cells have ambiguous layer identity on the two module scores; a small subset scores as upper-layer LAMP5 | — | 19 |
| R14 | Five co-expression modules; modules 1, 2 and 4 strongly correlated with pseudotime and age; M2 (SOX4, SOX11, migration/axon guidance) high in immature cells and EC stream cells; M4 (ribosomal genes, EEF1A1) falls with age; M1 (synaptic, adhesion) high in mature neurons and low in stream cells | 5 modules; hub-gene lists of 200/142/124/56/57 | 20 |
| R15 | Batch effects between the two wells of the duplicated multiplexed run were minimal (basis for merging without batch correction) | — (Reporting Summary §Replication) | 8 |
| C1 | Most migratory neurons in the postnatal EC stream are CGE-derived inhibitory interneurons, not locally generated | R2, R3, R4, R8, R10; supported by immunostaining (82.4 % of DCX+ stream cells DLX2+, 88.3 % COUPTFII+ at birth) | 6, 7, 12, 14, 15 |
| C2 | Low-level excitatory neurogenesis from local radial glia continues postnatally in the stream region | R4; Ki-67+ RG by immunostaining | 7 |
| C3 | The postnatal EC stream mainly supplies LAMP5+ CGE-derived interneurons, primed to become upper-layer LAMP5+ RELN+ cells | R10, R12, R13; LAMP5+, RELN+ COUPTFII+ cells in stream and EC by immunostaining | 14–19 |
| C4 | LAMP5+ CGE interneurons arrive in the EC largely after mid-gestation | R11 | 14 |

## D. Provenance

- PDF pages for methods: pp. 1065–1066 of the article (paper.md lines 294–386); Results pp. 1059–1062; ED Figs. 10–13 legends (paper.md lines 533–566).
- Traceability: the Monocle parameters in §Pseudotime estimation are tied by the Results text ("We next used Monocle to investigate the maturation process of EC interneurons", Fig. 6g) and the code (3.monocle.rmd) to the interneuron dataset (step 14). The Fig. 5d stream trajectory (step 7) is reached by no pointer to those parameters: step 7 learn_graph settings = UNSPECIFIED (step 14 values not shown to apply). §Merging states SCTransform/80 PCs explicitly for "the dataset containing only the EC stream sample (Figs. 4 and 5)", so they are assigned to step 6. The 22-PC and 8-PC values are assigned to steps 8 and 10 by the same sentence and the code. The hdWGCNA seed 12345 applies only to branch step 20.
- Traceability (this review): ED Fig. 13i heat-map settings (top 25 genes per layer, 2,000 sampled nuclei) are reached only from the ED Fig. 13i legend and its figure code, so they are recorded in branch step 21, not on trunk step 18 or 19. ED Fig. 10f ordering (BuildClusterTree on `all.exp_type`) is likewise recorded in branch step 21. The Suppl. Table 8 top-10 gene lists in step 19 stay on the trunk because the Fig. 6j/6k Results sentence points to Suppl. Table 8 and §Differential gene expression and module scores states the selection rule. No trunk parameter was moved.
- Least certain trunk parameters: (1) module-score gene selection (paper adds P < 0.01; code does not); (2) the selection of "mature" clusters used as label-transfer query (`mature_interneurons.RData` absent); (3) all stream-only (steps 6–7) clustering and trajectory settings beyond SCTransform/80 PCs.
- Supplementary files read: MOESM5 (antibodies, Suppl. Table 3), MOESM6 (Suppl. Table 4: stream markers), MOESM7 (Suppl. Table 5: merged-dataset markers, QLF and Wilcoxon), MOESM8 (Suppl. Table 6: interneuron identity markers), MOESM9 (Suppl. Table 7: WGCNA hub genes), MOESM10 (Suppl. Table 8: LAMP5 layer QLF).
- Code files read: README.md (order of notebooks); 1.merging/1.merging.rmd and .nb.html (input, merge, interneuron subset; sessionInfo); 2.label_transfer/2.label_transfer.rmd (references, label transfer, identity assignment, markers); 3.monocle/3.monocle.rmd (pseudotime, lineages, stream lineage counts); 4.lamp5/4.lamp5.Rmd (LAMP5 subset, pseudobulk DE, module scores); 5.wgcna/5.wgcna.rmd (hdWGCNA); 6.figures/6.figures.rmd (figure panels, incl. stream-only plots).
- Could not open or resolve: Supplementary Table 1 (case list with donor ages, sex, PMI) and Supplementary Table 2 (not supplied); code for the stream-only object (`../ec_stream/stream.exp.v5.rds`) and its Monocle object; code creating `all.exp_type`; `mature_interneurons.RData`, `cells_in_each_lineage.Rdata` and `protein_coding_genes` files (not in repository); code for the QLF tests in Suppl. Tables 5–6; the hdWGCNA, Monocle 3 and SeuratWrappers versions (notebook sessionInfo outputs not rendered); the `umap14` embedding used for the Fig. 6g top-row panels (6.figures.rmd:329-374); the marker table `all.exp.markers_bycelltype` behind ED Fig. 10f; the role and settings of DropletUtils v1.18.1 (Reporting Summary) upstream.
