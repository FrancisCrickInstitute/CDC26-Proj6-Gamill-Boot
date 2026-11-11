# Ground truth: Single-nucleus transcriptomes of prefrontal cortex in Alzheimer's disease

Source: Lau S-F, Cao H, Fu AKY, Ip NY (2020). Single-nucleus transcriptome analysis reveals dysregulation of angiogenic endothelial cells and neuroprotective glia in Alzheimer's disease. PNAS 117(41):25800–25809. DOI 10.1073/pnas.2008762117. Code: none linked (no repository named in the paper; see code/SOURCES.md). Everything below comes from the paper text, the SI Appendix figures and Datasets S1 to S5.

Note on names: the main text cites "SI Appendix, Table S1–S5". The supplied files are Datasets S1–S5 (`pnas.2008762117.sd01.xlsx` to `sd05.xlsx`), and Table Sn = Dataset Sn throughout.

## A. Workflow (decision level)
0. Input: per-donor count matrices from Cell Ranger (filtered, cell-associated barcodes), 21 donors, GSE157827. State: cell-called, raw UMI counts, not otherwise QC'd. Produced by the authors (paper §Methods "Preprocessing and quality control"). {trunk}
1. [upstream] Build the pre-mRNA reference. Tool: Cell Ranger mkref, following the 10x instructions. Choice: GRCh38 with introns counted, because nuclear RNA is largely unspliced. {trunk}
2. [upstream] Align and call cells. Tool: Cell Ranger 3.0.1 `count`. Choice: default settings, including the default barcode cell-calling step as the first round of QC. {trunk}
3. Second-round nucleus QC, per sample. Tool: Seurat 3.0. Choice: remove nuclei with ≤200 genes, ≥20,000 UMIs or ≥20 % mitochondrial reads, giving 169,496 nuclei × 29,171 genes. The removal of 4,367 genes is not described. No doublet-removal or ambient-RNA step is described. {trunk}
4. Normalise per sample. Tool: Seurat LogNormalize. {trunk}
5. Select variable genes per sample. Tool: Seurat FindVariableFeatures. Choice: vst, 1,000 features. {trunk}
6. Integrate the 21 samples. Tool: Seurat anchors (FindIntegrationAnchors and IntegrateData). Choice: dims 1:20, sample as the integration unit. {trunk}
7. Scale and run PCA on the integrated matrix. Tool: Seurat ScaleData and RunPCA. Choice: 50 PCs computed. JackStraw was used to choose the first 20 PCs. {trunk}
8. Cluster the graph and embed. Tool: Seurat FindClusters and RunUMAP. Choice: 20 PCs, resolution 1, giving 43 clusters. {trunk}
9. Annotate cell types. Tool: Seurat FindAllMarkers (Wilcoxon). Choice: cluster markers at logfc.threshold 0.25, then 43 clusters merged into six major types by known markers (AQP4, CLDN5, CAMK2A, GAD1, C3, MBP). Cell-type markers were then re-derived at logfc.threshold 0.25 and adjusted P < 0.1, and checked against Jäkel et al. 2019. {trunk}
10. Cell-type proportions per donor, summarised as mean ± SEM per group, AD against NC. Tool: UNSPECIFIED. Choice: per-sample proportions. No significance test is reported. {trunk}
11. Differential expression, AD against NC, within each of the six cell types. Tool: Seurat FindMarkers (Wilcoxon rank-sum). Choice: cell as the unit, logfc.threshold 0, and calls at adjusted P < 0.1 and \|log2FC\| ≥ 0.1. This gives 2,190 DEGs (summed over cell types). {trunk}
12. Overlap of DEGs across the cell types (Venn diagram). Choice: 11 genes shared by all six types are reported. {trunk}
13. Functional annotation of each cell type's DEGs. Tool: GO enrichment via geneontology.org. Choice: up- and down-regulated genes per cell type. Heatmap in Morpheus. {trunk}
14. Subcluster four cell types. Tool: Seurat Subset, then FindClusters and RunUMAP. Choice: astrocytes, endothelial cells, microglia and oligodendrocytes only (neurons excluded because their changes were "subtle"). Resolutions 0.2, 0.2, 0.3 and 0.2 with dims 1:20, giving 9, 7, 13 and 9 subpopulations. {trunk}
15. Score subpopulations for the AD signature. Tool: custom (no code). Choice: for each subpopulation, the mean z-score over the cell type's AD-up DEGs and, separately, over its AD-down DEGs. A score > 0.5 marks the subpopulation as AD-up-regulated or AD-down-regulated. {trunk}
16. Subpopulation proportions, AD against NC, per donor. Tool: UNSPECIFIED. Choice: relative proportions within each cell type, and a pooled proportion of the AD-associated subpopulations. The test is unnamed; P values are shown in SI Fig. S5C/H and S7C. {trunk}
17. Signatures of the AD-associated subpopulations. Tool: Seurat FindMarkers (Wilcoxon). Choice: up-subpopulations against down-subpopulations (endothelium: up against no-change), logfc.threshold 0 (endothelium apparently 0.25 per Dataset S5; see B), with calls at adjusted P < 0.1 and \|log2FC\| ≥ 0.1. {trunk}
18. GO enrichment of subpopulation signatures. Tool: geneontology.org. {trunk}
19. Protein–protein interaction network of the endothelial up-subpopulation signature. Tools: STRING (string-db.org) with Cytoscape 3.7.0. Choice: six functional modules. {trunk}
20. Upstream-regulator prediction for the endothelial up-subpopulation signature. Tool: QIAGEN Ingenuity Pathway Analysis. {branch: SI Fig. S7D}
21. [branch-only] Bulk validation in prefrontal cortex microarrays (GSE33000). Tool: limma. Choice: AD and non-demented samples only; median over multiple probes; log2 and quantile normalisation; linear model adjusted for age and sex; empirical Bayes; BH; adjusted P < 0.05. {branch: Fig. 3; SI Fig. S3; Table S4}
22. [branch-only] The same pipeline on temporal cortex microarrays (GSE15222). {branch: Table S4}
23. Cross-study comparison with the Mathys et al. 2019 snRNA-seq DEG lists. Choice: their DEGs at adjusted P < 0.01 and \|log2FC\| ≥ 0.25; overlap, concordance and GO of the overlap. {branch: SI Fig. S4}
24. Mouse-model comparison of endothelial DEGs using MOUSEAC (TASTPM, Tau P301L). {branch: SI Fig. S7E}
25. Check of sample quality against post-mortem delay: correlation of mean transcripts and genes per nucleus with PMD. {branch: SI Fig. S1A}

Tags: `[upstream]` for a step done before the code's input existed, by whoever produced that input; `[code-only]` for a step in the code but not the paper; `[paper-only]` for the reverse; `[supplement-only]` for a step described only in the supplement; `[branch-only]` for a branch split out from a trunk step because its parameters differ. Every line ends with `{trunk}` or `{branch: <terminal figure>}`. No code exists, so every step is effectively paper-only. The tag is not repeated on each line.

## B. Full parameter record

### Step 0: Input
- Loaded by: no code. The paper says the Cell Ranger "cell-associated matrixes" were the "input for the second round of quality control and downstream analysis in Seurat (version 3.0)" (paper §Methods, Preprocessing and quality control).
- Object: one 10x-format matrix per donor (matrix, barcodes, features), 21 donors. The GEO deposit GSE157827 holds 179,392 barcodes × 33,538 genes in total, as raw integer counts (data_readme.md row 8).
- Already done to it: nuclei isolation, 10x 3′ v3 libraries and NovaSeq sequencing (authors, §Methods); alignment to the GRCh38 pre-mRNA reference and Cell Ranger default cell calling (authors, §Methods; steps 1–2).
- Not yet done to it: nucleus-level QC (gene, UMI and mitochondrial thresholds), gene filtering, normalisation, integration, clustering, annotation. No doublet removal or ambient-RNA correction is described anywhere in the paper.
- Evidence: paper §Methods; data_readme.md. Total barcodes in the deposit (179,392) exceed the post-QC count (169,496), which fits the deposit being the pre-Seurat-QC filtered matrices.

### Step 1: Pre-mRNA reference [upstream]
- Tool: Cell Ranger mkref, following the 10x Genomics instructions for a pre-mRNA reference. Version: UNSPECIFIED (presumably 3.0.1 as in step 2; not stated).
- Figure: none (feeds step 2).
- Path: trunk.
- Input: GRCh38 genome and annotation.
- Output: pre-mRNA reference (transcript features extended to whole genes so intronic reads count).
- Parameters: annotation release = UNSPECIFIED; reference build package (for example 10x GRCh38-3.0.0) = UNSPECIFIED.
- Model / reference: GRCh38 (paper §Methods).
- Seed: n/a.

### Step 2: Alignment and cell calling [upstream]
- Tool: Cell Ranger 3.0.1 (version source: paper §Methods).
- Figure: none (feeds step 3).
- Path: trunk.
- Input: demultiplexed FASTQs from Novogene.
- Output: filtered per-sample feature-barcode matrices (the GSE157827 deposit).
- Parameters:
  - all settings = Cell Ranger defaults ("with the default settings"; paper §Methods)
  - cell calling = Cell Ranger default. The paper's own wording: "retained only barcodes with unique molecular identifier counts within the top 10% of the 99th percentile … among all barcodes".
  - expected cells / force cells = UNSPECIFIED (defaults implied; tool default is --expect-cells 3000, while the paper targeted ~16,000 nuclei per sample, §Methods "Preprocessing and quality control")
- Model / reference: GRCh38 pre-mRNA (step 1).
- Seed: n/a.
- Discrepancy: the paper's description of the cell-calling rule is a garbled paraphrase of the Cell Ranger default. The default keeps barcodes with at least 10 % of the UMI count at the 99th percentile of the expected cells, and Cell Ranger 3 adds an EmptyDrops-like rescue step. Not a paper-versus-code conflict; record only.

### Step 3: Second-round nucleus QC
- Tool: Seurat 3.0 (version source: paper §Methods).
- Figure: none directly. Per-donor QC summaries are in Dataset S1 (`snRNAseq_QC` sheet).
- Path: trunk.
- Input: step 0 matrices, per sample.
- Output: 169,496 nuclei × 29,171 genes (paper §Methods). Of these, 90,713 are AD and 78,783 NC (paper Results).
- Parameters:
  - minimum genes per nucleus: nuclei with ≤200 genes removed (paper §Methods)
  - maximum UMIs per nucleus: nuclei with ≥20,000 UMIs removed (paper §Methods)
  - maximum mitochondrial fraction: nuclei with ≥20 % mitochondrial genes removed (paper §Methods)
  - mitochondrial gene pattern = UNSPECIFIED ("MT-" implied by the gene names in Dataset S3)
  - gene filter: 33,538 genes in the deposit fall to 29,171 after QC, so a gene filter (for example a minimum number of cells per gene at object creation) was applied = UNSPECIFIED
  - doublet removal = none described
  - ambient RNA correction = none described
- Seed: n/a.
- Note: per-donor nuclei passing QC range from 590 (AD6) to 15,975 (AD10) and sum to 169,496 (Dataset S1). The authors state that the variation was independent of age, sex, PMD and pathology and that "there was no batch effect". The test is unnamed (UNSPECIFIED).

### Step 4: Normalisation
- Tool: Seurat 3.0 NormalizeData, log-normalisation ("lognormalized the filtered matrixes"; paper §Methods).
- Figure: none (feeds step 5).
- Path: trunk.
- Input: per-sample filtered matrices.
- Output: log-normalised per-sample data.
- Parameters: normalization.method = LogNormalize (paper); scale.factor = UNSPECIFIED (tool default is 10000).
- Seed: n/a.

### Step 5: Variable features
- Tool: Seurat 3.0 FindVariableFeatures.
- Figure: none (feeds step 6).
- Path: trunk.
- Input: step 4, per sample.
- Output: 1,000 variable features per sample.
- Parameters: selection.method = vst; nfeatures = 1000 (paper §Methods).
- Seed: n/a.

### Step 6: Integration
- Tool: Seurat 3.0 FindIntegrationAnchors and IntegrateData ("followed the workflow described in the Seurat guided analysis"; paper §Methods).
- Figure: none (feeds step 7).
- Path: trunk.
- Input: 21 per-sample objects.
- Output: integrated assay.
- Parameters:
  - FindIntegrationAnchors dims = 1:20 (paper)
  - IntegrateData dims = 1:20 (paper)
  - anchor.features = UNSPECIFIED (number of integration features not stated; tool default is 2000)
  - reduction = UNSPECIFIED (tool default is cca, the Seurat 3.0 guided-workflow method; not stated)
  - k.anchor, k.filter, k.score, k.weight = UNSPECIFIED (tool defaults are 5, 200, 30, 100)
  - reference samples = UNSPECIFIED (none named)
  - features to integrate = UNSPECIFIED
- Seed: UNSPECIFIED.

### Step 7: Scaling, PCA and choice of PCs
- Tool: Seurat 3.0 ScaleData, RunPCA, JackStraw and JackStrawPlot.
- Figure: none (feeds step 8).
- Path: trunk.
- Input: integrated assay.
- Output: 50 PCs; 20 retained.
- Parameters:
  - npcs = 50 (paper)
  - PCs used downstream = 1:20, chosen from the JackStraw P-value distribution (paper)
  - ScaleData vars.to.regress = UNSPECIFIED (none stated; tool default is none)
  - JackStraw num.replicate = UNSPECIFIED (tool default is 100)
- Seed: UNSPECIFIED (tool default is RunPCA seed.use = 42).

### Step 8: Clustering and UMAP
- Tool: Seurat 3.0 FindNeighbors (implied), FindClusters and RunUMAP. The paper calls it "K-nearest neighbor clustering" and "UMAP clustering".
- Figure: SI Fig. S1B (43 clusters); Fig. 1B (UMAP by cell type).
- Path: trunk.
- Input: PCs 1:20.
- Output: 43 clusters.
- Parameters:
  - neighbour-graph dims = 1:20 ("first 20 principal components for graph-based clustering"; paper)
  - k.param = UNSPECIFIED (tool default is 20)
  - FindClusters resolution = 1 (paper)
  - clustering algorithm = UNSPECIFIED (tool default is 1, original Louvain; not stated)
  - RunUMAP dims = 1:20 (paper)
  - UMAP n.neighbors, min.dist = UNSPECIFIED (tool defaults are 30, 0.3)
- Seed: UNSPECIFIED (tool defaults are FindClusters random.seed = 0, RunUMAP seed.use = 42).

### Step 9: Cell-type annotation and markers
- Tool: Seurat 3.0 FindAllMarkers (Wilcoxon rank-sum).
- Figure: Fig. 1B, 1D; SI Fig. S1C; Dataset S2.
- Path: trunk.
- Input: 43 clusters.
- Output: six major cell types and their markers.
  - Astro: AQP4⁺
  - Endo: CLDN5⁺
  - Excit: CAMK2A⁺
  - Inhibit: GAD1⁺
  - Mic: C3⁺
  - Oligo: MBP⁺
- Parameters:
  - cluster markers: test.use = wilcox; logfc.threshold = 0.25 (paper)
  - cell-type markers: test.use = wilcox; logfc.threshold = 0.25; significance at adjusted P < 0.1 (paper)
  - min.pct, only.pos = UNSPECIFIED (tool defaults are 0.1, FALSE)
  - P-value adjustment method = UNSPECIFIED ("adjusted P"; tool default is Bonferroni over all genes)
  - assay used for markers (RNA or integrated) = UNSPECIFIED (tool default is the active assay, which IntegrateData sets to "integrated")
  - cluster-to-type mapping = by known markers (AQP4, CLDN5, CAMK2A, GAD1, C3, MBP). The per-cluster assignment table is not given.
  - Fig. 1D heatmap = top five most enriched genes per cell type (Fig. 1 legend); ranking criterion UNSPECIFIED; drawn with Seurat DoHeatmap or Morpheus (paper §Data Visualization; which one UNSPECIFIED)
  - SI Fig. S1C = expression of known markers in each of the 43 clusters (SI Fig. S1 legend); Seurat DotPlot implied by §Data Visualization (UNSPECIFIED)
- Model / reference: canonical markers; cross-checked against Jäkel et al. 2019 (Nature 566:543) data (paper).
- Seed: n/a.
- Notes:
  - Dataset S2 lists 3,420 marker rows (Mic 898, Endo 768, Oligo 583, Astro 510, Excit 439, Inhit 224). All have a log2FC column ≥ 0.50, although logfc.threshold was 0.25. Some padj values equal 1, so the 0.1 cut was not applied to the table as shipped. An unstated extra filter applies (UNSPECIFIED).
  - No OPC or pericyte type was called. The "inhibitory neuron" signature genes LHFPL3 and PCDH15 are OPC markers in the field, so OPCs were probably merged into the inhibitory-neuron class (inference, not stated).

### Step 10: Cell-type proportions
- Tool: UNSPECIFIED.
- Figure: Fig. 1C, Fig. 2A–B; SI Fig. S1D; Dataset S1 `snRNAseq_QC`.
- Path: trunk.
- Input: step 9 labels per nucleus.
- Output: per-donor proportions; mean ± SEM across donors.
- Parameters: unit = donor (the Dataset S1 Mean row equals the mean of per-donor proportions); statistical test for AD against NC = UNSPECIFIED (none reported).
- Seed: n/a.

### Step 11: AD against NC differential expression per cell type
- Tool: Seurat 3.0 FindMarkers (paper).
- Figure: Fig. 2C, 2E; SI Fig. S2; Dataset S3.
- Path: trunk.
- Input: nuclei of each major type, grouped by diagnosis (Braak-based AD/NC).
- Output: DEG tables per cell type (Dataset S3; all tested genes, 3,585–8,005 rows per type).
- Parameters:
  - test.use = wilcox (paper)
  - logfc.threshold = 0 (paper)
  - unit of test = individual nuclei (no pseudobulk or donor term; inferred from FindMarkers use)
  - significance: adjusted P < 0.1 and log2FC ≥ 0.1 or ≤ −0.1 (paper; Fig. 2C legend)
  - covariates = none stated
  - min.pct = UNSPECIFIED (tool default is 0.1)
  - P-value adjustment method = UNSPECIFIED (tool default is Bonferroni over all genes)
  - assay (RNA or integrated) = UNSPECIFIED. Dataset S3 lists 3,585–8,005 tested genes per cell type, more than the integration default of 2,000 anchor features, so the test was probably on the RNA assay (inference; would not hold if features.to.integrate was set to all genes)
- Seed: n/a.
- Discrepancy: the paper and Dataset S3 call the fold change "log2". Seurat 3.0 FindMarkers reports avg_logFC as a natural-log fold change. Which base the 0.1 cut applies to is uncertain. The figure counts reproduce exactly from Dataset S3 values as given (see C).

### Step 12: Overlap across cell types
- Tool: UNSPECIFIED (Venn diagram).
- Figure: Fig. 2D.
- Path: trunk.
- Input: step 11 DEG sets.
- Output: 11 genes DE in all six types, plus counts of DEGs specific to each type.
- Parameters: none.
- Seed: n/a.
- Discrepancy: recomputing from Dataset S3 at the stated thresholds gives 10 genes shared by all six types, not 11 (MT-ATP6, MT-CO2, MT-CO3, MT-CYB, MT-ND1, MT-ND2, MT-ND3, MT-ND4, SNAP25, VSNL1). Recomputing also gives 1,685 unique DEGs, against the 2,190 summed over types.

### Step 13: GO enrichment per cell type
- Tool: Gene Ontology analysis via geneontology.org (PANTHER-backed service implied; not stated). Version: UNSPECIFIED.
- Figure: Fig. 2E (GO terms with FDR); heatmap made in Morpheus.
- Path: trunk.
- Input: step 11 DEGs per cell type, presumably split by direction.
- Output: GO biological-process terms per cell type.
- Parameters:
  - GO aspect = biological process (inferred from terms)
  - background gene list = UNSPECIFIED
  - test and correction = UNSPECIFIED (FDR shown)
  - FDR cutoff = UNSPECIFIED
  - whether up and down genes were analysed separately = UNSPECIFIED
- Seed: n/a.

### Step 14: Subclustering
- Tool: Seurat 3.0 Subset, then FindClusters and RunUMAP ("approach similar to that used for our initial cell type clustering"; paper).
- Figure: Fig. 4A, 4E, 5A; SI Fig. S6A.
- Path: trunk.
- Input: nuclei of astrocytes, endothelial cells, microglia and oligodendrocytes from the integrated object.
- Output: astrocytes a1–a9, endothelial e1–e7, microglia m1–m13, oligodendrocytes o1–o9.
- Parameters:
  - resolution: astrocytes 0.2, endothelial 0.2, microglia 0.3, oligodendrocytes 0.2 (paper)
  - RunUMAP dims = 1:20 (paper)
  - neighbour dims = UNSPECIFIED (1:20 implied by "similar approach")
  - whether variable features, scaling, PCA or integration were recomputed on the subset = UNSPECIFIED
  - neurons not subclustered (paper; "only subtle changes")
- Seed: UNSPECIFIED.

### Step 15: AD-signature enrichment score per subpopulation
- Tool: custom; no code.
- Figure: SI Fig. S5B, S5G, S7B; SI Fig. S6B (implicitly); Fig. 4B, 4F, 5B.
- Path: trunk.
- Input: subpopulations (step 14) and the parent cell type's AD-up and AD-down DEGs (step 11).
- Output: a classification of each subpopulation as AD-up-regulated, AD-down-regulated or no change.
- Parameters:
  - score = mean of the z-scores of the AD-associated DEGs, computed separately for the up signature and the down signature (paper; SI Fig. S5 legend)
  - z-score definition (per gene across subpopulation means, or per cell then averaged; data slot) = UNSPECIFIED
  - cutoff: enrichment score > 0.5 designates an AD-associated subpopulation (paper; dotted line in SI Fig. S5B/G, S7B)
  - display: only positive scores plotted (SI Fig. S5 and S7 legends)
  - DEG set = step 11 calls at adjusted P < 0.1 and \|log2FC\| ≥ 0.1 (implied)
- Seed: n/a.

### Step 16: Subpopulation proportions
- Tool: UNSPECIFIED.
- Figure: SI Fig. S5A, S5C, S5F, S5H, S7A, S7C; Fig. 4A, 4E.
- Path: trunk.
- Input: step 14 labels × donor × diagnosis.
- Output: change in relative proportion (AD minus NC) per subpopulation; pooled share of the AD-associated subpopulations per group.
- Parameters:
  - statistical test = UNSPECIFIED (P values are shown: astrocyte down-subpopulation P = 0.0366, oligodendrocyte P = 0.335, endothelial up P = 0.0703; read from the OCR of SI Fig. S5C/H and S7C, so check against the PDF)
  - unit = donor (mean ± SEM)
- Seed: n/a.

### Step 17: Signatures of AD-associated subpopulations
- Tool: Seurat 3.0 FindMarkers (paper).
- Figure: Fig. 4C, 4G, 5C; SI Fig. S5D, S5I, S6C; Dataset S5.
- Path: trunk.
- Input: up- against down-subpopulations, for astrocytes (a1+a6 against a3), oligodendrocytes (o1+o2 against o3+o5) and microglia (m1+m7 against m6). Endothelial cells: up (e1+e3+e4) against no change (Dataset S5 column `Up_vs_No_change_log2fc`), because no endothelial down-subpopulation exists.
- Output: Dataset S5. At the stated thresholds the significant genes number: Astro 2,034 (782 up, 1,252 down); Endo 958 (869 up, 89 down); Mic 505 (79 up, 426 down); Oligo 701 (163 up, 538 down). Recomputed from Dataset S5.
- Parameters:
  - test.use = wilcox; logfc.threshold = 0 (paper)
  - significance: adjusted P < 0.1, \|log2FC\| ≥ 0.1 (paper)
  - min.pct, adjustment method, assay = UNSPECIFIED (tool defaults are 0.1, Bonferroni, active assay)
  - heatmaps/dot plots (Fig. 4C, 4G, 5C; SI Fig. S6C) show top genes enriched in one direction only, at adjusted P < 0.1 and log2FC ≥ 0.1 (figure legends); number of genes shown UNSPECIFIED
- Seed: n/a.
- Discrepancy: Methods say "comparing up- and down-regulated subpopulations". For endothelial cells the comparison was up against no change (Dataset S5 header). The figures follow Dataset S5.
- Discrepancy: Methods give logfc.threshold = 0 for all four comparisons. Dataset S5 Astro, Mic and Oligo sheets contain genes down to \|log2FC\| ≈ 0.00002–0.00009, consistent with 0, but the Endo sheet (1,434 rows) has no gene below \|log2FC\| = 0.2502, consistent with logfc.threshold = 0.25 (the FindMarkers default) for the endothelial comparison. The 958 endothelial calls in Dataset S5 therefore all have \|log2FC\| ≥ 0.25. Recomputed from Dataset S5; the figures follow Dataset S5.

### Step 18: GO enrichment of subpopulation signatures
- Tool: geneontology.org (as step 13). Version UNSPECIFIED.
- Figure: Fig. 4D, 4H, 5D; SI Fig. S5E, S5J, S6D.
- Path: trunk.
- Input: step 17 signature genes (down-subpopulation genes for astrocytes, oligodendrocytes and microglia; up-subpopulation genes for endothelial cells and for SI Fig. S5E/J).
- Output: GO terms with FDR.
- Parameters: background, test and cutoff = UNSPECIFIED.
- Seed: n/a.

### Step 19: STRING network of the endothelial signature
- Tool: STRING (string-db.org; version UNSPECIFIED), visualised in Cytoscape 3.7.0 (paper §Data Visualization).
- Figure: Fig. 5E.
- Path: trunk (terminal; the main-figure panel supports C8).
- Input: signature genes of the AD-up endothelial subpopulations.
- Output: an interaction network grouped into six functions: angiogenesis/adhesion, transmembrane transport, antigen presentation, metal ion homeostasis, cellular respiration, rRNA processing.
- Parameters: interaction-score cutoff, evidence channels, gene-list size and module-calling method = UNSPECIFIED.
- Seed: n/a.

### Step 20: Ingenuity upstream regulators
- Tool: QIAGEN IPA (version UNSPECIFIED).
- Figure: SI Fig. S7D.
- Path: branch(SI Fig. S7D).
- Input: AD-up endothelial subpopulation signature genes.
- Output: top 10 predicted upstream regulators, including IFNG, IRF7 and TCR (paper Results; SI Fig. S7D, partly garbled by OCR, also lists MLXIPL, VEGF, IFNA2, MYC, PRL and TNF).
- Parameters: UNSPECIFIED.
- Seed: n/a.

### Step 21: Prefrontal microarray validation (GSE33000)
- Tool: R limma (version UNSPECIFIED).
- Figure: Fig. 3; SI Fig. S3; Dataset S4.
- Path: branch(Fig. 3 / Table S4).
- Input: GSE33000, Narayanan et al. 2014 (AD n = 310; NC n = 157). Not in GSE157827.
- Output: 1,113 snRNA-seq DEGs significant in the microarray at adjusted P < 0.05. 86.7 % of those replicable DEGs were concordant.
- Parameters:
  - samples kept: "Alzheimer's disease" and "non-demented" (paper)
  - genes without an Entrez ID removed; median over multiple probes (paper)
  - log2 transform and quantile normalisation (limma) (paper)
  - linear model adjusted for age and sex; empirical Bayes; BH (paper)
  - significance adjusted P < 0.05 (paper Results)
  - sex-stratified plots, SI Fig. S3 (method UNSPECIFIED)
- Seed: n/a.

### Step 22: Temporal cortex microarray (GSE15222)
- Tool: R limma, as step 21 ("the same pipeline"; paper §Methods). Version UNSPECIFIED.
- Figure: Dataset S4 (Table S4).
- Path: branch(Table S4).
- Input: GSE15222, Webster et al. 2009, temporal cortex (AD n = 106; NC n = 135). Not in GSE157827.
- Output: 764 snRNA-seq DEGs significant at adjusted P < 0.05.
- Parameters: as step 21 (sample filtering, Entrez mapping, median over probes, log2 and quantile normalisation, age- and sex-adjusted linear model, empirical Bayes, BH; paper §Methods).
- Seed: n/a.

### Step 23: Comparison with Mathys et al. 2019
- Tool: UNSPECIFIED.
- Figure: SI Fig. S4.
- Path: branch(SI Fig. S4).
- Input: Mathys et al. 2019 published cell type-specific DEG lists (not in GSE157827). Selected at adjusted P < 0.01 (two-sided Wilcoxon) and \|log2FC\| ≥ 0.25 (paper). Endothelial cells were excluded because of low numbers in that dataset.
- Output: 273 shared DEGs (Astro 53, Excit 97, Inhibit 24, Mic 13, Oligo 86); more than 90 % concordant; GO of the overlaps.
- Parameters: Mathys DEG selection at adjusted P < 0.01 and log2FC ≥ 0.25 or ≤ −0.25 (paper §Methods); this study's DEG set = step 11 calls (implied); concordance definition and GO settings = UNSPECIFIED.
- Seed: n/a.

### Step 24: Mouse-model comparison (MOUSEAC)
- Tool: MOUSEAC database (Matarin et al. 2015).
- Figure: SI Fig. S7E.
- Path: branch(SI Fig. S7E).
- Input: TASTPM and Tau P301L bulk microarrays at 2, 4, 8 and 18 months. Not in GSE157827.
- Output: heatmap of expression changes of endothelial DEGs across disease progression in both models; reprogramming similar to human AD endothelium (SI Fig. S7E legend; paper Results).
- Parameters: UNSPECIFIED.
- Seed: n/a.

### Step 25: Quality against PMD
- Tool: UNSPECIFIED (correlation; type UNSPECIFIED).
- Figure: SI Fig. S1A.
- Path: branch(SI Fig. S1A).
- Input: per-donor mean transcripts and genes per nucleus (Dataset S1) against PMD.
- Parameters: unit = donor (21 samples; SI Fig. S1 legend); correlation type = UNSPECIFIED.
- Seed: n/a.
- Output: no significant correlation. The OCR reads R = −0.143, P = 0.536 (transcripts) and R = −0.339 (?), P = 0.646 (?) (genes); the second pair is garbled and inconsistent, so check against the PDF.

## C. Results and conclusions
| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | Nuclei after QC | 169,496 nuclei × 29,171 genes; AD 90,713, NC 78,783; per donor 590–15,975 (mean 8,071); mean 3,726 transcripts and 1,772 genes per nucleus; mean mitochondrial 3.3 % (Dataset S1) | 3 |
| R2 | Initial clustering | 43 clusters | 8 |
| R3 | Six major cell types with canonical markers | Astro AQP4⁺, Endo CLDN5⁺, Excit CAMK2A⁺, Inhibit GAD1⁺, Mic C3⁺, Oligo MBP⁺ | 9 |
| R4 | Cell-type proportions (mean ± SEM across donors) | Astro 11.9 ± 1.4 %, Endo 2.3 ± 0.5 %, Excit 45.2 ± 1.7 %, Inhibit 14.1 ± 0.9 %, Mic 4.7 ± 0.6 %, Oligo 21.8 ± 2.5 % | 10 |
| R5 | New cell-type signature genes | Astro ADGRV1, GPC5, RYR3; Endo ABCB1, EBF1; Excit CBLN2, LDB2; Inhibit LHFPL3, PCDH15; Mic LRMDA, DOCK8; Oligo PLP1, ST18. Top Dataset S2 genes: Astro SLC1A2; Endo CLDN5, FLT1; Inhibit NXPH1; Excit RALYL | 9 |
| R6 | Endothelial proportion higher in AD; others similar | Endo 3.0 ± 0.9 % AD against 1.2 ± 0.3 % NC (no test reported); one AD donor (AD4) has 10.6 % | 10 |
| R7 | DEG counts, AD against NC | 2,190 in total: Astro 551 (152 up / 399 down), Endo 299 (267/32), Excit 347 (201/146), Inhibit 125 (32/93), Mic 340 (111/229), Oligo 528 (151/377). Up/down split recomputed from Dataset S3 | 11 |
| R8 | Few DEGs shared across all six types | 11 reported (10 on recomputation: eight MT- genes, SNAP25, VSNL1) | 12 |
| R9 | Astrocyte DEGs | Down: HES5, NTRK2, SLC1A2 (log2FC −0.51), SPARCL1, WIF1, NRXN1, NRXN3; GO synaptic signaling, glutamate secretion, neurogenesis, postsynapse organisation | 11, 13 |
| R10 | Endothelial DEGs | Mostly up: CLDN5 (+0.35), FLT1 (+0.46), VWF (+0.31), EGFL7 (+0.30), HLA-E (+0.26), PECAM1, EPHA4; GO angiogenesis, tube development, cell motility, immune response | 11, 13 |
| R11 | Microglial DEGs | AIF1 (−0.48), CD14 (−0.24), GPR183, PLEKHA7; top up PTPRG (+1.22); GO immune response, myeloid leukocyte activation, response to cytokine | 11, 13 |
| R12 | Oligodendrocyte DEGs | CTNNA2 (−0.71), OPALIN (−0.41) down; GO myelination, axon ensheathment | 11, 13 |
| R13 | Neuronal DEGs | SNAP25; GO synapse organisation, synaptic membrane adhesion, oxidative phosphorylation, learning or memory | 11, 13 |
| R14 | Astrocyte subpopulations | 9 (a1–a9). a1 and a6 are AD-up (relative proportion +9.9 % and +10.2 %); a3 is AD-down (−23.5 %; P = 0.0366 for the down-subpopulation share) | 14–16 |
| R15 | a3 signature | SLC1A2, GLUL enriched in a3; GO neurogenesis, neuron differentiation, synapse organisation | 17, 18 |
| R16 | a1/a6 signature | CRYAB, GFAP, LINGO1, HMGB1 up in AD-up astrocytes; GO cellular response to stress, regulation of autophagy | 17, 18 |
| R17 | Oligodendrocyte subpopulations | 9 (o1–o9). o1 and o2 are AD-up; o3 and o5 are AD-down. o3/o5 enriched for MAG, MOBP, OPALIN (GO myelination, axon ensheathment). o1/o2 enriched for HSPA1A, NEAT1, PDE1A (GO oxidative phosphorylation, chaperone-mediated folding). Down-subpopulation share P = 0.335 | 14–18 |
| R18 | Microglial subpopulations | 13 (m1–m13). m1 and m7 are AD-up; m6 is AD-down and smaller in AD. m6 enriched for C1QA, C1QB, C1QC, IL4R, IL1RAP; GO response to cytokine, synapse pruning | 14–18 |
| R19 | Endothelial subpopulations | 7 (e1–e7). e1, e3 and e4 are AD-up; none is AD-down. Share of activated endothelial cells higher in AD (P = 0.0703) | 14–16 |
| R20 | Endothelial up-signature | Up against no change: FLT1 (+1.49), CLDN5 (+1.48), VWF (+1.29), EGFL7 (+1.08), ERG (+1.00), HLA-E (+0.98), B2M (+0.49); GO blood vessel morphogenesis, angiogenesis, cell adhesion, antigen processing and presentation | 17, 18 |
| R21 | STRING network | Six modules: angiogenesis/adhesion, transmembrane transport, antigen presentation, metal ion homeostasis, cellular respiration, rRNA processing | 19 |
| R22 | IPA upstream regulators (branch) | IFNG, IRF7, TCR among the top 10 | 20 |
| R23 | Microarray replication (branch) | 1,113 (PFC) and 764 (temporal) snRNA DEGs significant; 86.7 % concordant in PFC | 21, 22 |
| R24 | Mathys overlap (branch) | 273 shared DEGs (Astro 53, Excit 97, Inhibit 24, Mic 13, Oligo 86); more than 90 % concordant, especially astrocyte and neuron DEGs; GO of overlaps: transsynaptic signaling (Astro), synaptic signaling (Excit), mitochondrial functions (Inhibit), secretion (Mic), axonogenesis (Oligo) (paper Results; SI Fig. S4) | 23 |
| R25 | Mouse models show similar endothelial reprogramming (branch) | qualitative | 24 |
| R26 | Sex-stratified microarray expression of top cell type-specific DEGs (branch) | concordant in both sexes but to different degrees; qualitative (paper Results; SI Fig. S3) | 21 |
| C1 | AD transcriptomic changes are largely cell type-specific | R7, R8 | 11, 12 |
| C2 | Four pathways are dysregulated: synaptic signaling (astrocytes, neurons), myelination (oligodendrocytes), immune response (microglia, endothelium), angiogenesis (endothelium) | R9–R13 | 11, 13 |
| C3 | AD brains lose homeostatic, neurotransmitter-recycling astrocytes (a3) and gain stress- or alarmin-expressing astrocytes (a1, a6) | R14–R16 | 14–18 |
| C4 | AD brains lose mature myelinating oligodendrocytes (o3, o5) and gain a remyelinating-like state (o1, o2) | R17 | 14–18 |
| C5 | A complement- and cytokine-responsive microglial subpopulation (m6) is reduced in AD | R18 | 14–18 |
| C6 | Endothelial cells are more abundant in AD, and an angiogenic endothelial state (e1, e3, e4) with raised FLT1, VWF, EGFL7, ERG, CLDN5 is induced | R6, R19, R20 | 10, 14–18 |
| C7 | Angiogenic endothelial cells raise MHC-I antigen-presentation genes (HLA-E, B2M), linking them to immune dysregulation; the induction is predicted to be inflammation-driven (IPA, branch) | R20–R22 | 17–20 |
| C8 | Signature genes of activated endothelium form a connected interaction network across six functions | R21 | 19 |
| C9 | The snRNA-seq cell type-specific changes are validated by bulk microarray cohorts and by an independent snRNA-seq study (branch) | R23, R24, R26 | 21–23 |
| C10 | Endothelial activation in neurodegeneration is conserved between humans and mice (branch) | R25 | 24 |

## D. Provenance
- PDF pages for methods: PNAS pp. 25807–25808 (Methods, including "snRNA-seq Analysis", "Data Validation by Comparison with Previous Studies", "Data Visualization"); figure legends pp. 25801–25806; SI Appendix Figs. S1–S7 legends (supplement.md).
- Traceability:
  - Every trunk parameter comes from the main Methods text or a main or SI figure legend; no Supplementary Note exists.
  - The adjusted P < 0.05 cutoff (step 21) and the P < 0.01 / \|log2FC\| ≥ 0.25 Mathys selection (step 23) belong to branch steps only. They were not applied to step 11, whose thresholds are in the Fig. 2C legend.
  - The limma age and sex adjustment (step 21) is branch-only; the trunk DE (step 11) has no stated covariates.
  - The z-score cutoff of 0.5 (step 15) is stated in both the main Methods and the SI legends; trunk.
  - Review check (ground-truth reviewer): every trunk parameter or note sourced from a supplement or Dataset was traced to a pointer in the Results sentence or legend of its trunk panel: step 3 and step 10 (Dataset S1; Fig. 1 legend and Results "SI Appendix, Table S1"); step 9 (Dataset S2; Fig. 1 legend, Results "Fig. 1D and SI Appendix, Table S2"); steps 11–12 (Dataset S3; Fig. 2 legend, Results "Fig. 2C and SI Appendix, Table S3"); step 15 (SI Fig. S5B/G, S7B; Results "SI Appendix, Fig. S5B", "Fig. S7 A and B"); step 16 P values (SI Fig. S5C/H, S7C; Results "SI Appendix, Fig. S5C", "Fig. S5H", "Fig. S7C"); step 17 (Dataset S5; Fig. 4 and 5 legends and Results "Table S5"). No parameter needed moving off the trunk.
  - Tool defaults added as "UNSPECIFIED (tool default is …)" in steps 2, 4, 6–9, 11 and 17 are Cell Ranger 3.0.1 / Seurat 3.0 argument defaults from the tools' documentation, not author choices.
- Least certain trunk parameters:
  - logfc.threshold of the endothelial subpopulation comparison (Methods 0; Dataset S5 Endo floor 0.25).
  - Fold-change base for the \|log2FC\| ≥ 0.1 cut (Seurat 3.0 reports natural log).
  - The z-score definition for the subpopulation enrichment score.
  - Whether subclustering recomputed PCA or integration on each subset.
- Supplementary files read: SI Appendix (supplement.md); Dataset S1 (Patient_info, Clinical diagnosis, snRNAseq_QC); Dataset S2 (cell_type_markers); Dataset S3 (per-type AD against NC DE); Dataset S4 (microarray results); Dataset S5 (subpopulation signatures). Opened with pandas; DEG counts recomputed and checked against Fig. 2C (exact match).
- Code files read: none (no repository).
- Could not open or resolve:
  - Figure-panel numbers inside images (OCR garbled: SI Fig. S1A statistics, Fig. 3 P values, SI Fig. S7D table).
  - Assignment of the 43 clusters to cell types.
  - Software versions beyond Cell Ranger 3.0.1, Seurat 3.0 and Cytoscape 3.7.0.
