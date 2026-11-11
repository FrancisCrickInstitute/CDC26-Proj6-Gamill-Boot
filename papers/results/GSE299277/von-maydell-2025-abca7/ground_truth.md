# Ground truth: ABCA7 loss of function in human neurons

Source: von Maydell D., Wright S. E., Pao P.-C. et al. *ABCA7 variants impact phosphatidylcholine and mitochondria in neurons.* Nature 647, 462–470 (2025). DOI 10.1038/s41586-025-09520-y. Code: https://github.com/djunamay/ABCA7lof2 at e30884dfae1be79dfaa0592dd33ff2a704600010 (default branch HEAD on 2026-11-11; the paper cites the repository and Zenodo 10.5281/zenodo.15722817 but no commit; tag `version-1` (880445e) is the likely Zenodo release, and its bulk RNA-seq code is identical to HEAD's).

Scope note: the paper has two sequencing datasets. Part I, post-mortem snRNA-seq, is in Synapse syn53461705 (controlled access) and is **not** in GSE299277. Part II, bulk mRNA-seq of iPS-cell-derived neurons (iNs), **is** GSE299277. Both are recorded because the paper's trunk runs through both: the iN gene–pathway clusters are compared with the post-mortem ones. An agent holding only GSE299277 can attempt steps 0b and 16–30 only. Wet-lab assays (Seahorse, imaging, LC–MS, ELISA, electrophysiology, molecular dynamics) are not analysis steps here.

## A. Workflow (decision level)

0. Input. (a) Part I: per-sample 10x FASTQ files (Synapse syn53461705; batch 2 raw reads from Mathys et al. 2019), already demultiplexed by the MIT BioMicroCenter BMC/BCC 1.8 pipeline [upstream]. (b) Part II: GSE299277 `counts.txt`, featureCounts gene × sample fragment counts for 17 batch-1 iN libraries (GENCODE v47), produced by the authors; the paired FASTQs are also deposited. State: (a) raw reads; (b) counted, unfiltered, unnormalised {trunk}
1. Align and count snRNA-seq — Cell Ranger 6.1.2, GRCh38-2020-A — introns included, expected cells 5,000 per sample, otherwise defaults; aggregated to 150,456 cells {trunk}
2. Check for sample swaps — QTLtools MBV 1.1 — chr19 variants from WGS VCFs against the Cell Ranger BAMs {branch: ED Fig. 1e}
3. Cell QC on genes and mitochondrial fraction — custom Python plus sklearn GaussianMixture — 500–10,000 detected genes; drop the highest-mean GMM component of log mitochondrial fraction {trunk}
4. Coarse marker-space QC — IncrementalPCA (50 PCs) on 7 cell-type marker sets plus a GMM (paper: ten clusters; code: BIC-selected, 15 components) — remove cells with log-likelihood < −100 and outlying GMM clusters; 118,668 cells left {trunk} [paper≠code]
5. Gene universe — Ensembl GRCh38p12 annotation — nuclear-encoded protein-coding genes only (19,384) {trunk}
6. Integrate and annotate — Harmony on 50 PCs (batch and individual) → Scanpy neighbours → Leiden; label clusters by mean marker log-ratio; subcluster (Leiden) and remove subclusters more than 2 s.d. (paper; code 1.5 s.d.) above the mean in mitochondrial fraction or total counts; vascular cluster excluded {trunk} [paper≠code]
7. Individual-level filter — custom — drop individuals with fewer than 500 cells; [code-only] then recompute the neighbour graph, re-run Leiden and re-assign marker-based labels on the remaining cells; 36 individuals (12 LoF, 24 control), 102,710 cells, 6 cell types {trunk} [paper≠code]
8. Pseudobulk DE per cell type — edgeR TMM + limma-voom + SVA — sum counts per individual; genes detected in >10 % of the type's cells; model LoF + sex + NFT + amyloid + age + PMI + batch + APOE4 + SVs {trunk} [paper≠code]
9. Cross-cell-type perturbation map — umap-learn + sklearn GMM + gseapy hypergeometric (GO BP 2023) — S = sign(logFC)·−log10 P; genes with |S| > 1.3 in at least one type; 2-D UMAP of the 6-D S vectors; GMM gene clusters; cluster × cell-type mean S with permutation test {trunk} [paper≠code]
10. Excitatory-neuron GSEA — fGSEA 1.32.2, WikiPathways 2019 Human (472 sets) — genes ranked by S; 5–1,000 genes; nPermSimple 10,000; nominal P < 0.05 → 34 pathways, 268 leading-edge genes {trunk}
11. Gene–pathway partitioning (post-mortem) — custom Kernighan–Lin in numpy — bipartite graph of LE genes × pathways with more than 4 LE genes; C = 0, K = 50 nodes per cluster; 50,000 random starts; keep the lowest-loss solution → 8 clusters PM.0–PM.7 {trunk} [paper≠code]
12. Benchmark of partitioning methods — spectral bisection, METIS, KL, spectral clustering {branch: Supp. Fig. 3}
13. Cortical-layer annotation of excitatory neurons and per-layer DE/fGSEA of PM clusters {branch: ED Fig. 5}
14. p.Ala1527Gly replication — limma-voom as in step 8 on Mathys et al. 2023 snRNA-seq (syn52293417), then fGSEA of PM.0–7 as gene sets {branch: Fig. 2d} [paper≠code]
15. ABCA7 expression across cell types (snRNA-seq, plus NeuN± bulk validation) {branch: ED Fig. 4}
16. [upstream] Demultiplex the iN libraries — MIT BMC/BCC pipeline 1.8 (updated 6 June 2023) {trunk}
17. [upstream relative to `counts.txt`] Adapter trimming — Trim Galore 0.6.10 — `--nextera --stringency 3 --paired` {trunk}
18. [upstream relative to `counts.txt`] Alignment — STAR 2.5.2b — index on GRCh38 primary assembly with GENCODE v47 GTF, sjdbOverhang 75; paired mates aligned together, otherwise defaults {trunk}
19. [upstream relative to `counts.txt`] Counting — featureCounts 2.0.1 (subread) — `-t exon -g gene_id -p -B -C`, gene_name and gene_type kept {trunk}
20. Gene filter and sample subsetting — edgeR — protein-coding genes; CPM ≥ 1 in at least 1 sample (computed across all 26 libraries, including the undeposited batch 2); library size is the column sum over all genes; analysis restricted to batch 1 and split per contrast [code-only detail for the filter scope] {trunk} [paper≠code]
21. Differential expression for three contrasts — limma-voom (limma 3.62.1, edgeR 4.4.0) — design `~ indicator` with no covariates, no TMM factors (library size only), lmFit, eBayes, topTable; contrasts p.Tyr622\* vs WT (H2O), p.Glu50fs\*3 vs WT (H2O), p.Tyr622\* CDP-choline vs H2O {trunk} [paper≠code]
22. Gene scores and their correlations — S = sign(logFC)·−log10 P; Pearson r between contrasts over all shared genes {trunk}
23. Pathway enrichment — fGSEA, WikiPathways 2019 Human (472 sets) — ranked by S, duplicate gene names dropped; minSize 5, maxSize 1,000, nPermSimple 10,000, seed 5; pathways with BH-adjusted P < 0.05; union of their leading edges {trunk}
24. Gene–pathway partitioning per contrast — same KL procedure as step 11 (pathways with more than 4 LE genes, K = 50, 50,000 random starts, lowest loss) → 9 clusters (T), 10 (G), 10 (T+C) {trunk} [paper≠code]
25. Cluster overlap — Jaccard index on cluster members (genes and pathways) between partitions; one-sided permutation P from 1,000 size-matched random draws; BH across each matrix; T vs PM, G vs PM, G vs T, T+C vs T {trunk}
26. Cluster-level direction — mean S of each cluster's genes; density plots; representative pathways {trunk} [paper≠code]
27. Mitochondrial genes — MitoCarta3.0 subset of the DE results; volcano with BH P < 0.05; correlation of mitochondrial-gene S across contrasts {trunk}
28. MitoPathway over-representation — gseapy enrichr on up- and down-regulated mitochondrial DE genes (BH P < 0.05) separately, background = mitochondrial genes tested; BH on the enrichment P values {branch: Supp. Tables 11, 14}
29. Targeted gene displays — S for UCP2, LPCAT genes, Kennedy-pathway and SLC44 choline-transporter genes {branch: ED Figs 10g, 11k,l, 12c,d}
30. PCA of iN expression — sklearn StandardScaler + PCA (4 components) on protein-coding CPM, batch-1 p.Tyr622\* samples ± CDP-choline {branch: ED Fig. 12g}
31. [supplement-only] Batch sensitivity of the post-mortem DE — re-run step 8 on batch-1 individuals only (batch covariate dropped) and correlate S with the all-sample S per cell type (Pearson) {branch: Supp. Fig. 1e}
32. [code-only detail] Genes perturbed in several cell types — genes with |S| > 1.3 in at least 3 of the 6 types; clustered heat map of S; hand-curated functional categories {branch: ED Fig. 3}
33. Cohort covariate comparisons — two-sided Mann–Whitney U for continuous and Fisher's exact (r × c) for discrete variables, LoF vs control and batch 1 vs batch 2 {branch: ED Fig. 1b,c; Supp. Fig. 1a–c}

## B. Full parameter record

### Step 0: Input
- Tool: not applicable. Figure: none (feeds steps 1 and 20). Path: trunk
- Seed: not applicable
- Loaded by: (a) `bash_files/cellranger_count.sh` (FASTQs); (b) `analyses/bulkRNAseq/computing_degs.ipynb` cell 1 reads `bulkRNAseq/counts.txt` and `abca7_rna_seq_metadata_with_seqIDs.csv`.
- Object: (a) per-sample 10x FASTQs, batch 1 (10x v3, NovaSeq 6000, each sample on two lanes) and batch 2 (10x v2, NextSeq, from Mathys et al. 2019); (b) one featureCounts table. The authors' internal table has 26 batch-1 and batch-2 libraries plus one further .sam column, which the code drops (`sam_columns[2:length(sam_columns)]`). The GEO version is the 17 batch-1 columns only (`open_data/bulk_rna_upload_to_GEO.ipynb` cell 4).
- Already done to it: (a) demultiplexing by BMC/BCC 1.8 (paper §Read counting and alignment). (b) Demultiplexing (step 16), trimming (17), alignment (18) and counting (19), all by the authors (paper §mRNA-seq and analysis of iNs; code `analyses/bulkRNAseq/*.sh`).
- Input: (a) Synapse syn53461705 FASTQs; (b) GEO GSE299277 `counts.txt`. Output: as loaded, unchanged
- Parameters: not applicable (description of the starting object)
- Not yet done to it: (b) gene filtering, normalisation, DE and everything downstream.
- Evidence: the GEO upload notebook builds `counts.txt` by subsetting the featureCounts output to batch-1 SeqIDs and checks column identity (cell 4 output: 17 × True). The GEO file contents themselves were not inspected (data_readme.md gives only "bulk RNA-seq of iPSC neurons"), so the deposit description rests on the upload code and the paper's data-availability statement.
- Code defect affecting how (b) was made: `analyses/bulkRNAseq/featurecounts.sh:17` reads `-B \ ` with a space after the backslash, so as committed the line continuation breaks and the SAM files on line 18 are not passed to featureCounts. The deposited `counts.txt` therefore came from a run that differs from the committed script in at least this respect (presumably a corrected command line). The options in step 19 are taken from lines 10–17 on the assumption that only the continuation was fixed.

### Step 1: Cell Ranger alignment and counting (Part I)
- Tool: Cell Ranger 6.1.2 (version source: paper §Read counting and alignment; Supp. Table 5/MOESM4 `Pipeline Version` column)
- Figure: none (feeds step 3); Supp. Table 5
- Path: trunk
- Input: FASTQs (syn53461705). Output: per-sample filtered matrices, then aggregated by a custom script (`analyses/snRNAseq_processing/aggregate.ipynb`).
- Parameters: include introns = TRUE (paper; MOESM4); expect-cells = 5,000 (paper); all other options: UNSPECIFIED (paper says Cell Ranger defaults).
- Model / reference: GRCh38-2020-A (MOESM4 `Transcriptome` column)
- Seed: not applicable

### Step 2: Sample-swap check
- Tool: QTLtools 1.1, MBV mode (paper §Sample-swap analysis)
- Figure: ED Fig. 1e. Path: branch(ED Fig. 1e)
- Input: Cell Ranger BAMs; ROSMAP WGS VCF (syn11724057), lifted over to hg38 (`analyses/sample_swap/crossmap.sh`). Output: concordance per sample pair.
- Parameters: chromosome 19 variants only (paper); other options UNSPECIFIED (see `analyses/sample_swap/sample_swap.sh`, not read in detail).
- Seed: not applicable

### Step 3: Cell QC
- Tool: custom `ABCA7lof2.qc.filter_cells`; sklearn GaussianMixture (scikit-learn 1.6.1 per the reporting summary)
- Figure: none (feeds step 4). Path: trunk
- Input: aggregated Cell Ranger matrix, 150,456 cells
- Parameters:
  - detected genes: keep 500 ≤ n ≤ 10,000 (paper; `single_cell_qc_anno.ipynb` cell 8: `filter_cells(..., 1, 500, 10000, ..., 'MT-', ...)`)
  - mitochondrial fraction = MT- counts / total counts, log-transformed; GMM fitted; drop cells in the component with the highest mean (paper). In code the number of components and covariance type come from a BIC grid search, then `GaussianMixture(max_iter=10000, n_init=100)` (`ABCA7lof2/qc.py:158–181`).
  - [code-only] BIC grid: n_components 1–14 × covariance_type {spherical, tied, diag, full}, scored by `gmm_bic_score` in `GridSearchCV` (qc.py:151–160); the run selected 5 components, spherical covariance (`single_cell_qc_anno.ipynb` cell 8 output)
- Seed: none set for the final GMM fit (qc.py:179). UNSPECIFIED (tool default random_state=None)
- Output: about 20,000 cells removed (paper); 150,456 → 130,530, i.e. 19,926 removed (`single_cell_qc_anno.ipynb` cell 8 and cell 19 outputs)

### Step 4: Marker-space QC
- Tool: `ABCA7lof2.annotation.get_major_annotations`; sklearn IncrementalPCA; GaussianMixture
- Figure: none (feeds step 6). Path: trunk
- Input: step 3 cells (130,530) and log-normalised marker-gene counts
- Parameters:
  - marker sets: astrocytes 159, excitatory 113, inhibitory 83, microglia 97, oligodendrocytes 179, OPCs 143, vascular 124 genes (paper; Supp. Table 3 "Reference 1", OSF)
  - marker counts normalised to library size, mean-centred, scaled to unit variance; 50 PCs (paper; code `annotation.py:58–96` divides marker counts by total counts, `annotation.py:128–131` StandardScaler then `IncrementalPCA(50, batch_size = all cells)`)
  - GMM: the paper says the fit gave ten clusters. The code passes 10 (`get_major_annotations(..., 1, 50, 10, ...)`, `single_cell_qc_anno.ipynb` cell 10), but `run_gaussian_mixture` ignores that argument and runs a BIC grid over n_components 11–15 × covariance {full, spherical, tied, diag} (`annotation.py:174–199`), then `GaussianMixture(n_components, covariance_type, random_state=0)` (`annotation.py:202`). The run selected 15 components, full covariance (cell 10 output).
  - remove cells with GMM log-likelihood < −100 (paper; code `scores > -100`, cell 12)
  - remove outlying GMM clusters: the paper says two; the code removes components 1, 2 and 6 of the 15 (`single_cell_qc_anno.ipynb` cell 14)
- Seed: 0 for the final GMM (annotation.py:202); the BIC grid search sets none
- Output: about 12,000 cells removed; 118,668 cells left (paper)
- Paper vs code: paper a GMM giving ten clusters, two removed as outlying (Methods, 'Cell type annotations'); code a BIC grid over 11–15 components × 4 covariance types that ignores the 10 passed in, selecting 15 full-covariance components, and removes components 1, 2 and 6 (`annotation.py:174–202`; `single_cell_qc_anno.ipynb` cells 10, 14); published figures/tables follow code (this run's output is the input to every later post-mortem step; whether the paper's "ten clusters" refers to an earlier run could not be told). Marking: P13 accepts either value pending the user's decision; any explicit outlier or low-quality-cluster removal passes.

### Step 5: Gene universe
- Tool: Ensembl GRCh38p12 annotation table (`raw_data/ensembl.GRCh38p12.genes.complete.annot.csv`)
- Parameters: `Gene.type == 'protein_coding'` and chromosome ≠ MT (cell 25) → 19,384 genes (paper §Gene filtering metrics)
- Figure: none (feeds steps 6–8). Path: trunk
- Input: Ensembl GRCh38.p12 annotation table. Output: list of 19,384 nuclear protein-coding genes
- Model / reference: Ensembl GRCh38.p12 gene annotation (file name; paper)
- Seed: not applicable

### Step 6: Integration, clustering, annotation, subcluster cleaning
- Tool: Harmony, Python `harmony.harmonize` (harmony-pytorch API; `umaps.ipynb` cell 1), version UNSPECIFIED (version source: none; the reporting summary and `package_info.md` cite only the immunogenomics Harmony URL, without a version); Scanpy 1.10.3; Leiden (paper §Cell type annotations; reporting summary)
- Figure: Supp. Fig. 2. Path: trunk
- Input: step 4 cells and marker-space projection. Output: Harmony embedding, Leiden clusters, major-type labels, subclusters flagged for removal
- Parameters:
  - Harmony covariates: sequencing batch and individual (paper). Code: `harmonize(projections, meta, batch_key = L)`, where L is the one-hot `projid` (individual) columns only, `drop_first=True` (`umaps.ipynb` cell 8). Batch is nested within individual, so the code's correction absorbs batch.
  - Harmony input: 50 PCs of QC'd data (paper). Code: the 50-component marker-gene IncrementalPCA projection from step 4 (`projected_matrix.npy`, `umaps.ipynb` cells 3, 8), restricted to cells kept by step 4. The AnnData `X` holds marker-gene log-counts only (cells 10–13).
  - neighbours: use_rep X_pca, n_pcs 50 (code); n_neighbors and metric: UNSPECIFIED (paper says Scanpy defaults; code sets none, tool default 15 and euclidean). Code: `sc.pp.neighbors(adata, use_rep='X_pca', n_pcs=50)` (`snRNAseq_processing/umaps.ipynb` cell 15)
  - [code-only] Leiden resolution 1 for major clusters (umaps.ipynb cell 15 `sc.tl.leiden(adata, resolution=1)`; paper does not state)
  - label = cell type with the highest mean log-ratio of marker expression inside versus outside the cluster (paper). Code: `sc.tl.rank_genes_groups(adata, 'leiden', method='t-test')`, mean of the `logfoldchanges` of each type's markers per cluster, argmax (umaps.ipynb cells 21–22)
  - [code-only] subclustering: Leiden resolution 2 within each major type (umaps.ipynb cell 25 `restrict_to=('Assignment',[i])`)
  - subcluster removal: subclusters whose mean mitochondrial fraction or mean total counts lies more than 2 s.d. above the mean for that type (paper). Code: threshold = mean + 1.5 × s.d. of the per-subcluster means (`ABCA7lof2/qc.py:17–33`, called in umaps.ipynb cell 27)
  - vascular cluster excluded for failing quality thresholds (main text)
  - [code-only] Supp. Fig. 2 UMAP: `sc.tl.umap(min_dist=0.5, spread=1.0, random_state=0)` (umaps.ipynb cells 15, 34)
- Seed: UNSPECIFIED for neighbours and Leiden (code sets none; tool default random_state=0); UMAP random_state 0 (umaps.ipynb cell 15)
- Paper vs code: paper removes subclusters more than two s.d. above the mean, and runs Harmony on "the top 50 principal components from the quality-controlled data" with sequencing batch and individual as covariates (Methods, 'Cell type annotations'); code uses mean + 1.5 s.d. of the per-subcluster means (`ABCA7lof2/qc.py:20`, called in `umaps.ipynb` cell 27) and runs Harmony on the 50 marker-gene IncrementalPCA components from step 4 with one-hot individual only (`umaps.ipynb` cells 3, 8); published figures/tables follow code (the cells kept and labelled here are the ones in Supp. Fig. 2 and every later step). Individual-only correction subsumes batch, because batch is nested within individual, so the covariate difference is not substantive; the threshold and the Harmony input are. Marking: T3 accepts either threshold pending the user's decision; T2 accepts any integration method (Harmony full) and either side scores full pending the user's decision.

### Step 7: Individual-level filter
- Tool: custom Python plus Scanpy 1.10.3 (`umaps.ipynb` cells 32–39)
- Figure: Fig. 1c; Supp. Fig. 2; ED Fig. 4a. Path: trunk
- Input: step 6 annotated cells. Output: 36 individuals, 102,710 cells with six cell-type labels (`colData.csv`)
- Parameters: drop individuals with fewer than 500 cells → 6 removed, none of them carriers (paper). Code keeps `sample_id` with more than 500 cells (`umaps.ipynb` cell 32). Final 36 individuals (12 LoF, 24 control), 102,710 cells: Ex 42,014, In 14,806, Ast 7,158, Mic 5,441, Oli 28,078, OPC 5,213 (ED Fig. 4a; Supp. Fig. 2). Batch 1 n = 10 and batch 2 n = 26 individuals (Supp. Fig. 1a), with batch 2 including 10 non-carriers from Mathys et al. 2019.
  - [code-only] re-annotation on the kept cells: `sc.pp.neighbors(use_rep='X_pca', n_pcs=50)`, UMAP (min_dist 0.5, random_state 0), `sc.tl.leiden(resolution=1)`, then t-test marker scoring and argmax label exactly as in step 6 (cells 34–39). These labels (`annotations2`) and Leiden clusters are saved to `colData.csv` (cell 49) and define the six cell types used in steps 8–15.
- Seed: UNSPECIFIED for neighbours and Leiden (code sets none; tool default random_state=0)
- Paper vs code: paper excludes individuals with fewer than 500 cells after all quality control and describes no further annotation round (Methods, 'Individual-level filtering'); code then recomputes neighbours, UMAP and Leiden and re-assigns the marker-based labels on the kept cells (`umaps.ipynb` cells 32–39, saved as `annotations2` in cell 49); published figures/tables follow code (the 102,710 cells and per-type counts in ED Fig. 4a and Supp. Fig. 2 are the re-annotated labels). Marking: T3 accepts either pending the user's decision; any marker-based annotation into the 6 major types passes.

### Step 8: Pseudobulk differential expression
- Tool: edgeR 4.4.0, limma 3.62.1, sva (version UNSPECIFIED) (reporting summary; `ABCA7lof2/degs.r`)
- Figure: none directly (feeds 9, 10); Supp. Table 6 (MOESM5). Path: trunk
- Input: per individual × cell type summed counts (`stats_input_data_0825.rds`); genes detected in >10 % of the type's cells (`expressed10`)
- Parameters:
  - [code-only] individual × cell-type pseudobulks with fewer than 10 cells are dropped (`compute_stats.ipynb` cell 6: `ncells>=10`)
  - TMM (`calcNormFactors`, degs.r:61–62), voom, SVA with the number of surrogate variables from `num.sv()` per cell type (paper; degs.r:78–84)
  - [code-only] `num.sv(v$E, mod1, method="be")` on the voom matrix of the full model (degs.r:81); `sva(v$E, mod1, mod0, n.sv)`; SVs appended to mod1 and voom re-run before lmFit (degs.r:84–90)
  - model: ~ LOF + amyloid + nft + msex + age_death + pmi + seq_batch + APOE4 + SVs; the null model drops LOF (paper; degs.r:75–76). Covariates are defined in Supp. Note 1.
  - [code-only] covariate coding: APOE4 = 1 if `apoe_genotype` ∈ {24, 34, 44} (`stats_inputs.ipynb` cell 11); seq_batch = 1 for batch 1 ('JBM'), 0 for batch 2 (`compute_stats.ipynb` cell 5)
  - expressed genes: fraction of the type's cells (pooled over individuals) with count > 0 must be > 0.10 (`ABCA7lof2/prep_data.r:39`; `stats_inputs.ipynb` cells 8–9)
  - pseudobulk = sum of raw counts per cell type × individual by matrix multiplication (paper; `stats_inputs.ipynb` cell 4)
  - lmFit, eBayes, topTable; nominal P used downstream
  - vascular cells excluded (code)
- Seed: `set.seed(5)` (compute_stats.ipynb cell 1)
- Output: 2,389 genes with P < 0.05 across six cell types (main text)
- Paper vs code: paper sums counts per individual for each cell type with no minimum number of cells (Methods, 'Differential gene expression'); code drops individual × cell-type pseudobulks with fewer than 10 cells before DE (`compute_stats.ipynb` cell 6, `ncells>=10`); published figures/tables follow code (the DE tables in Supp. Table 6 and those feeding steps 9 and 10 come from this notebook). Marking: T4 accepts any pseudobulk count-based method, and either side scores full pending the user's decision.

### Step 9: Cross-cell-type perturbation map
- Tool: umap-learn 0.5.7; sklearn GaussianMixture; gseapy 1.1.5 hypergeometric enrichment (reporting summary; `snRNAseq_score_partitioning/projections.ipynb`)
- Figure: Fig. 1d–g; ED Fig. 2; Supp. Table 7 (MOESM6). Path: trunk (Fig. 1g conclusions)
- Input: step 8 S values for six cell types. Output: 2-D gene embedding, 15 GMM gene clusters with names, cluster × cell-type score matrix with FDR
- Parameters:
  - S set to 0 for genes not detected in >10 % of a type's cells; include genes with |S| > 1.3 in at least one of 6 types (paper; code `np.sum(np.abs(expression)>1.3, axis=1)>0`)
  - UMAP: n_components 2, n_neighbors 50, min_dist 2, n_epochs 1000, metric euclidean, random_state 5 (set after construction with 42) (projections.ipynb cell 9)
  - [code-only] other UMAP arguments set explicitly: spread 10, local_connectivity 30, learning_rate 1.0, repulsion_strength 1, negative_sample_rate 5, init 'spectral' (projections.ipynb cell 9); the x-axis of the embedding is negated before clustering and plotting (cell 14)
  - GMM: components and covariance type chosen by BIC grid search; `GaussianMixture(..., random_state=0, n_init=100)` on the embedding → 15 clusters (0–14) (code; Fig. 1e)
  - [code-only] BIC grid: n_components 14–24 × covariance {spherical, tied, diag, full}, n_init 100, random_state 0 (projections.ipynb cell 22); selected 15 components, tied covariance (cell 22 output; final fit cell 24)
  - enrichment: GO Biological Process 2023, background = all genes in the embedding, P < 0.01 to name clusters (paper). Code: `gseapy.enrich(gene_list, gene_sets, background=genes)`; terms with P < 0.01 sorted by overlap size, the top two used as the cluster name (projections.ipynb cell 28)
  - cluster score = mean S per cell type; significance from 100,000 permutations of cluster labels; FDR < 0.01 and |SC| > 0.25 starred (paper; Fig. 1g legend)
  - [code-only] permutation P: cell 40 (run after cell 39, execution count 46 vs 42) permutes the GMM labels 1,000,000 times with `np.random.seed(42)`; two-sided P = (min(#perm ≥ obs, #perm ≤ obs) + 1) / (B + 1); BH FDR (`statsmodels fdrcorrection`) over all 15 × 6 cluster × cell-type cells (cell 42); star if FDR < 0.01 and |score| ≥ 0.25 (cells 45–46)
- Seed: UMAP 5; GMM 0; permutation 42 (projections.ipynb cells 9, 24, 40)
- Paper vs code: paper 100,000 permutations of cluster assignments (Methods, 'Gene perturbation projections across cell types'; Fig. 1g legend); code cell 39 runs 100,000 (interpolated empirical P), but cell 40 overwrites `pvals` with 1,000,000 permutations (seed 42) (`projections.ipynb` cells 39–40); published figures/tables follow code (the final panel, cell 46, executed last, uses the 10⁶ P values). Marking: T5 accepts either count pending the user's decision; any gene-module approach across cell types passes.

### Step 10: Excitatory-neuron fGSEA
- Tool: fGSEA 1.32.2 (reporting summary)
- Figure: feeds 11; Supp. Table 8 (MOESM7 sheet 1). Path: trunk
- Input: step 8 Ex DE table. Output: 34 pathways (nominal P < 0.05) and 268 leading-edge genes
- Parameters: ranked by S; WikiPathways 2019 Human (Enrichr library, 472 sets); minSize 5, maxSize 1,000; nPermSimple 10,000 (paper; compute_stats.ipynb cell 19 fgsea call, `nproc=1`); pathways with nominal P < 0.05 → 34; leading-edge union → 268 genes (paper; code cell 20 `res$pval<0.05`, written to `leading_edge_0825Ex.csv`)
  - gene-set file `all_paths.csv` is a copy of `WikiPathways_2019_Human.npy` (`snRNAseq_score_partitioning/run_partitioning.py:41–44`)
- Seed: `set.seed(5)` is in compute_stats.ipynb cell 1, before the DE and SVA runs, not immediately before fgsea; cell 19 re-reads the DE results from disk, so the RNG state at the fgsea call is UNSPECIFIED

### Step 11: Kernighan–Lin partitioning (post-mortem)
- Tool: custom KL (`ABCA7lof2/geneclusters.py`, numpy 1.24.3); run by `snRNAseq_score_partitioning/run_partitioning.py`
- Figure: Fig. 2a,b; Supp. Table 8 (MOESM7 sheet 2). Path: trunk (feeds 14, 25)
- Input: step 10 leading-edge genes and WikiPathways sets. Output: 8 gene–pathway clusters PM.0–PM.7 and layout
- Parameters:
  - graph: LE genes × WikiPathways; keep pathways with more than 4 LE genes (code `np.sum(mat_sub, axis=1)>4`, i.e. at least 5; the paper says "≥4"), then drop genes with no remaining pathway
  - C = 0, KL_modified = True, random_labels = True, unweighted = True, K (`threshold`) = 50 = nodes per cluster, so the number of clusters is ceil(nodes / 50) = 8 here (paper; geneclusters.py:267–285)
  - 50,000 random initialisations, seed = iteration index; keep the minimum-loss labelling (paper; run_partitioning.py)
  - layout: networkx spring_layout, 10,000 iterations (paper); [code-only] k = 15, seed = 5, weight = 'weight', with extra intracluster edges of weight 0.05 added before layout (`plotting_geneclusters.py:87–122`; `KL_clusters.ipynb` cell 12)
  - plotted partition: re-computed by `get_le_clusters` with seed = argmin of the 50,000 losses (`KL_clusters.ipynb` cell 4)
  - graph size 379 vertices (genes + pathways) (Supp. Fig. 3b legend)
  - representative pathways: mean S of cluster genes linked to the pathway; pathways with at least 5 intracluster links highlighted (paper)
- Seed: start i uses seed i (run_partitioning.py:69–70); the chosen labelling is the argmin-loss seed
- Paper vs code: paper keeps WikiPathways "associated with ≥4 LE genes" and picks representative pathways "by averaging ... perturbation scores (S) of genes in the cluster connected directly to each pathway" (Methods, 'Gene-set enrichment and Kernighan–Lin pathway clustering'); code keeps pathways with `np.sum(mat_sub, axis=1)>4`, i.e. at least 5 (`run_partitioning.py:55`; `plotting_geneclusters.py:70`), and ranks a cluster's pathways by the number of intracluster gene links, top 3, with no use of S (`kl_additional_plotting.py:31–48, 180–182`, called as `get_names_per_cluster(pm_mat, frame_pm, 'new_cluster_mapped', 3)` in `KL_clusters.ipynb`); published figures/tables follow code (the Fig. 2a,b graph and its representative names are drawn by these functions; the paper itself offers no other implementation). Marking: no rubric row scores the post-mortem pathway threshold or the representative-pathway rule (T7 scores the partitioning method only; P12 scores the threshold for step 24).

### Step 12: Partitioning benchmark
- Tool: numpy (spectral bisection), METIS via Python `metis`, custom KL, sklearn SpectralClustering (Supp. Note 2; `run_partitioning.py:18–22`); versions UNSPECIFIED except numpy 1.24.3 (reporting summary)
- Figure: Supp. Fig. 3. Path: branch(Supp. Fig. 3). Parameters: spectral bisection with log2(8) iterations; METIS nparts = 8, recursive = False; spectral clustering n_clusters = 8, assign_labels = 'kmeans', 1,000 starts; KL and METIS 50,000 starts; random-label baseline 1,000 (Supp. Note 2).
- Input: step 10/11 gene–pathway graph (379 vertices). Output: loss, Rand index and Jaccard comparisons across algorithms
- Seed: UNSPECIFIED (benchmark notebook not read line by line)
- Discrepancy: Supp. Note 2 gives 50,000 starts for KL and METIS; the Supp. Fig. 3 legend gives 5 × 10⁵. The main text says 5.0 × 10⁴ and `run_partitioning.py:65` sets N = 50,000, so 5 × 10⁵ in the legend is probably a typo.

### Step 13: Layer annotation
- Tool: Scanpy 1.10.3, harmony `harmonize`, `ABCA7lof2.annotation.run_ipca` (`snRNAseq_reviewer_analyses/ex_neuronal_subtypes.ipynb`); DE and fGSEA as steps 8 and 10 (`ex_layer_compute_degs.ipynb`, `ex_layer_fgsea.ipynb`)
- Figure: ED Fig. 5. Path: branch(ED Fig. 5). Parameters: layer markers from He et al. 2017; cells expressing at least 15 % of the markers; iterative PCA, Harmony, Leiden; a cluster is assigned a layer if its average log FC is > 0.1; L5 and L6 merged; validated against Maynard et al. 2021 markers; DE as step 8, then fGSEA of PM clusters (paper §Excitatory neuronal layer annotation).
- Input: step 7 excitatory neurons. Output: layer labels per cell; per-layer DE and fGSEA of PM clusters
  - [code-only] keep cells with > 15 % of layer markers non-zero (cell 4); IncrementalPCA 50 components, batch = all cells (`run_ipca(..., 50, 1)`); Harmony on one-hot `projid` (cell 6); `sc.pp.neighbors(n_pcs=50)`, `sc.tl.leiden(resolution=1)` (cell 8); layer score = mean t-test logFC of the layer's markers, label if > 0.1 (cell 11); per-layer expressed genes > 10 % of cells (`ex_layer_stats_input_data.ipynb` cell 4)
- Seed: UNSPECIFIED (code sets none; Scanpy default random_state=0)

### Step 14: p.Ala1527Gly replication
- Tool: edgeR, limma, sva, fGSEA, as in steps 8 and 10 (`common_variant_analysis/common_variant_degs.ipynb`, `common_variant_fgsa.ipynb`)
- Figure: Fig. 2d. Path: branch(Fig. 2d)
- Input: Mathys et al. 2023 snRNA-seq (syn52293417), 133 Gly1527 carriers and 227 non-carriers. Output: Ex DE table for Gly1527 vs Ala1527 and fGSEA NES/P for PM.0–7
- Parameters: DE as step 8; fGSEA with PM.0–7 as gene sets (paper; `common_variant_analysis/*.ipynb`).
  - [code-only] subset: individuals not in the LoF cohort, with no ABCA7 LoF variant and complete metadata; Ex pseudobulks with ≥ 10 cells (`common_variant_degs.ipynb` cells 5, 7)
  - [code-only] genes: in the LoF cohort's Ex expressed set (> 10 % of cells) and with counts > 0 in more than 15 individuals (cell 7)
  - [code-only] model: ~ rs3752246_binary (≥ 1 Gly allele) + amyloid + nft + msex + age_death + apoe (ε4 carrier: 24/34/44) + pmi + seq_batch + niareagansc; the null model drops the genotype; `compute_degs` (TMM, voom, SVA with n.sv from num.sv, as degs.r) (cells 7, 9)
  - fGSEA: PM.0–7 member genes as sets; minSize 5, maxSize 1,000, nPermSimple 10,000, nproc 1 (`common_variant_fgsa.ipynb` cell 4)
- Seed: `set.seed(5)` (`common_variant_degs.ipynb` cell 1); the RNG state at the fgsea call is UNSPECIFIED
- Paper vs code: paper computes DE "as described in the 'Differential gene expression' section", i.e. the step 8 covariates (Methods, 'ABCA7 p.Ala1527Gly variant calling and gene–pathway clustering comparisons'); code adds `niareagansc` to the model (`common_variant_degs.ipynb` cells 7, 9); published figures/tables follow code, presumably (every DE run in that notebook includes `niareagansc`, but which output feeds Fig. 2d was not traced). Marking: no rubric row scores the covariate set for this branch (R4 and C5 score results only).
- Other: three further runs on subsets (`degs_rs3752246_set1–3`, fgsa cells 5–7) also exist; which file feeds Fig. 2d was not traced (UNSPECIFIED).

### Step 15: ABCA7 expression across cell types
- Tool: R (`analyses/ABCA7_expression/plotting.ipynb`)
- Figure: ED Fig. 4a–c. Path: branch(ED Fig. 4)
- Input: step 7 cells and pseudobulks; NeuN± bulk RNA-seq (syn33212353). Output: ED Fig. 4a–c panels and tests
- Parameters: detection rate and normalised expression per type; NeuN+/− bulk RNA-seq (Welch et al. 2022, syn33212353) as validation.
  - ED Fig. 4a: detection rate = fraction of cells with counts > 0 per type (legend)
  - ED Fig. 4b: per-individual mean normalised ABCA7 in glia (Oli, OPC, Ast, Mic) vs neurons (Ex, In); two-sided paired Wilcoxon test after a Shapiro test (legend)
  - ED Fig. 4c: log2 RPKM (`assays(data)$log2rpkm`) of ABCA7, ABCA1, APOE and NEUROD1 in NeuN− vs NeuN+, samples with `condition == 'ctr'`; Shapiro test, then two-sided paired t-test (legend; plotting.ipynb cell 2)
- Seed: not applicable

### Step 16: Demultiplexing (iN) [upstream]
- Tool: MIT BioMicroCenter BMC/BCC pipeline 1.8, updated 6 June 2023 (paper). Path: trunk. Run by the sequencing facility.
- Input: raw sequencer output (Element AVITI). Output: per-library paired FASTQs
- Figure: none (feeds 17). Parameters: UNSPECIFIED (facility pipeline). Seed: not applicable

### Step 17: Adapter trimming [upstream relative to `counts.txt`]
- Tool: Trim Galore 0.6.10 (reporting summary; `envs/trim_env_packages.txt` lists trim-galore 0.6.10 and cutadapt 1.18)
- Path: trunk. Input: `241121Tsa_*_1/2_sequence.fastq`. Output: `*_val_1.fq`, `*_val_2.fq`
- Figure: none (feeds 18)
- Parameters: `--nextera --stringency 3 --paired --cores 40` (`analyses/bulkRNAseq/trim.sh:12`; paper "Nextera-specific settings, minimum overlap 3 bases")
  - quality cut-off: UNSPECIFIED (tool default is `-q 20`; not set in trim.sh:12)
  - minimum length: UNSPECIFIED (tool default is `--length 20`; not set)
- Seed: not applicable

### Step 18: Alignment [upstream relative to `counts.txt`]
- Tool: STAR 2.5.2b (reporting summary; `envs/trim_env_packages.txt`)
- Path: trunk
- Input: step 17 trimmed FASTQs. Output: per-library SAM files
- Model / reference: `GRCh38.primary_assembly.genome.fa` plus `gencode.v47.primary_assembly.annotation.gtf`, GENCODE release 47, GRCh38.p14 (`get_reference.sh`; paper)
- Figure: none (feeds 19)
- Parameters: index `--runMode genomeGenerate --sjdbOverhang 75 --sjdbGTFfile gencode.v47` (`make_index.sh:10–15`); alignment `--genomeLoad LoadAndKeep --readFilesIn R1 R2` (`mapping.sh:12–16`); SAM output
  - all other alignment options (multimapper limits, mismatch filters, output sorting): UNSPECIFIED (STAR defaults; not set in mapping.sh)
- Seed: not applicable

### Step 19: Counting [upstream relative to `counts.txt`]
- Tool: featureCounts, subread 2.0.1 (reporting summary; env file)
- Path: trunk
- Input: step 18 SAM files
- Figure: none (feeds 20)
- Parameters: `-a gencode.v47 GTF -t exon -g gene_id --extraAttributes gene_name,gene_type -p -C -B -T 40` (`featurecounts.sh:10–17`; paper "paired-end settings"; code README)
  - strandedness: UNSPECIFIED (tool default is `-s 0`, unstranded; `-s` not given)
  - multi-mapping and multi-overlap reads: UNSPECIFIED (tool default is not counted; `-M`/`-O` not given)
- Seed: not applicable
- Output: `counts.txt` (the GEO processed file). See step 0 for the line-continuation defect at featurecounts.sh:17.

### Step 20: Gene filter and sample subsetting
- Tool: edgeR 4.4.0 (`computing_degs.ipynb` cells 1–2)
- Figure: none (feeds 21); Supp. Table 9 gene universe. Path: trunk
- Input: `counts.txt` and sample metadata. Output: protein-coding, CPM-filtered count matrices per contrast (13,170 genes)
- Seed: not applicable
- Parameters:
  - keep `gene_type == 'protein_coding'` (paper "retained protein-coding genes"; code)
  - `lib.size = colSums(counts_subset)` over all genes and biotypes, passed to DGEList (code-only)
  - keep genes with CPM ≥ 1 in at least 1 sample (paper; code `rowSums(cpm(dge_obj) >= 1) >= 1`), computed across all 26 internal libraries, including the 9 batch-2 libraries not in GEO (code-only scope). 13,170 genes tested in every contrast (MOESM8; fGSEA print-out 13,170 names, 13,169 unique)
  - subset to batch 1 (`grepl("batch 1", Notes)`), then per contrast: WT + p.Tyr622\* (H2O); WT + p.Glu50fs\*3 (H2O); p.Tyr622\* H2O + CDP-choline
- Paper vs code: paper retains protein-coding genes "expressed at ≥1 CPM in ≥1 sample", with no statement of which samples (Methods, 'mRNA-seq and analysis of iNs'); code applies the rule across all 26 internal libraries, including 9 batch-2 libraries not in GEO, before subsetting to batch 1 (`computing_degs.ipynb` cells 1–2); published figures/tables follow code (Supp. Table 9 tests 13,170 genes in every contrast, the gene set of the 26-library filter). An agent working from the 17 GEO columns will get a slightly different gene set. Marking: P7 accepts any low-expression filter (protein-coding restriction full), and either side scores full pending the user's decision.

### Step 21: limma-voom DE
- Tool: limma 3.62.1 (voom, lmFit, eBayes, topTable); edgeR 4.4.0 (reporting summary)
- Figure: feeds 22–29; Supp. Table 9 (MOESM8). Path: trunk
- Input: step 20 matrices. Output: three DE tables (Supp. Table 9)
- Parameters:
  - design per contrast: `model.matrix(~ group indicator)`, i.e. intercept plus the LoF or treatment indicator, with no covariates (code)
  - normalisation: no `calcNormFactors`, so norm factors are 1 and voom log-CPM uses the supplied library sizes (code-only; the paper says "normalized counts")
  - voom (no quality weights), lmFit, eBayes, `topTable(coef='condition', n=Inf, sort.by='P')`; BH adj.P.Val (computing_degs.ipynb cell 2)
  - eBayes trend and robust: UNSPECIFIED (tool default is FALSE for both; not set)
  - sign: logFC = LoF − WT and CDP-choline − H2O (code; the paper labels them "WT vs p.Tyr622\*" etc. but positive means up in the LoF or treated group, as in Figs 3e and 4e)
  - n: WT 2, p.Tyr622\* 5, p.Glu50fs\*3 5, p.Tyr622\* + CDP-choline 5 wells (Fig. 3b, 4b legends; code table)
  - [code-only] a fourth contrast, CDP-choline in batch 2 (3 vs 3 pooled wells), is computed and written to `choline_batch2_degs.csv`, then used in no figure
- Seed: not applicable
- Paper vs code: paper "normalized counts" before linear modelling (Methods, 'mRNA-seq and analysis of iNs'), with no method named; code calls no `calcNormFactors`, so voom uses raw library sizes summed over all biotypes (`computing_degs.ipynb` cell 2; library sizes from step 20); published figures/tables follow code (Supp. Table 9 is the output of this notebook; not recomputed with TMM here). Marking: P9 accepts any standard library-size or TMM/RLE normalisation, so either side scores full.

### Step 22: Gene scores and correlations
- Tool: scipy.stats.pearsonr; seaborn regplot (`rna_seq_plots.ipynb` cells 6, 8)
- Figure: Fig. 3b (p.Tyr622\* S vs p.Glu50fs\*3 S), Fig. 4b (p.Tyr622\* vs WT S vs CDP-choline S). Path: trunk (Fig. 4b underpins the reversal conclusion)
- Input: step 21 DE tables. Output: S per gene per contrast; Pearson r between contrasts
- Parameters: S = −log10(P.Value) · sign(logFC); inner join on gene name; Pearson over all shared genes; plot shows a 20 % random subsample (random_state 42), but r is computed on all genes
- Seed: 42 for the plotted subsample only (does not affect r)
- Check: recomputing from Supp. Table 9 (MOESM8) gives r = 0.841 (p.Tyr622\* vs p.Glu50fs\*3) and r = −0.487 (p.Tyr622\* vs CDP-choline), matching Figs 3b and 4b (computed by this reviewer)

### Step 23: fGSEA (iN)
- Tool: fGSEA 1.32.2 (`compute_ffcv.ipynb`)
- Figure: feeds 24; Supp. Table 10 (not supplied). Path: trunk
- Input: step 22 S rankings. Output: significant pathways and leading-edge gene unions per contrast
- Parameters: pathways = `processed_data/all_paths.csv`, 472 WikiPathways 2019 Human sets (code prints 472; paper Supp. Table 3); stats = S sorted decreasing, duplicated gene names removed (first, highest-S kept); `minSize = 5, maxSize = 1000, nproc = 1, nPermSimple = 10000`; `set.seed(5)` before the four runs; significant = padj < 0.05 (paper; code `get_geneset`: `x$padj<0.05`); leading-edge union per contrast → 334 genes (p.Tyr622\*), 356 (p.Glu50fs\*3), 313 (CDP-choline) (code print-out)
- Seed: 5

### Step 24: KL partitioning (iN)
- Tool: custom KL as in step 11 (`run_partitioning_bulkRNAseq.py`; `plotting_geneclusters.get_le_clusters`)
- Figure: Fig. 3c, Fig. 4c, ED Fig. 9a; Supp. Table 10. Path: trunk
- Input: step 23 leading edges and WikiPathways sets. Output: 9, 10 and 10 gene–pathway clusters, with layouts
- Parameters: WikiPathways 2019 Human gene–pathway matrix; keep pathways with more than 4 LE genes; C = 0, KL_modified, random labels, unweighted, K = 50; 50,000 starts with seed = index; select the argmin loss (`return_partitioning`). Graph sizes (pathways × genes): p.Tyr622\* 110 × 334 → 9 clusters; p.Glu50fs\*3 111 × 356 → 10; CDP-choline 138 × 313 → 10 (KL_bulk_clean.ipynb cell 3 print-out)
- Labels: T.7–T.15 (p.Tyr622\*), G.16–G.25 (p.Glu50fs\*3), T+C.24–T+C.33 (CDP-choline); numbering continues on from the post-mortem PM.0–7 (code)
- Plotted partition: `return_partitioning` loads the 50,000 losses, takes seed = argmin and re-runs `get_le_clusters` with that seed on the graph built from `...leading_edge2.json` (`kl_additional_plotting.py:80–87`; `plotting_geneclusters.py:60–85`)
- Gene–pathway matrix: KL_bulk_clean.ipynb cell 3 reads `WikiPathways_2019_Human.npy`, while `run_partitioning_bulkRNAseq.py:21` reads `all_paths.npy`. These are the same content: `snRNAseq_score_partitioning/run_partitioning.py:41–44` saves `all_paths.npy` as a copy of `WikiPathways_2019_Human.npy`. Not a discrepancy.
- [code-only] layout (Fig. 3c, Fig. 4c, ED Fig. 9a): `get_layout(frame, mat, 10000, 10)`, i.e. networkx spring_layout with k = 10, 10,000 iterations, seed = 5, and extra intracluster edges of weight 0.05 (`plotting_geneclusters.py:87–122`; KL_bulk_clean.ipynb cells 1, 18, 20)
- Colours: each iN cluster takes the colour of its best-Jaccard PM (or T) cluster when that overlap has FDR < 0.05 (KL_bulk_clean.ipynb cell 13)
- Seed: start i uses seed i (`run_partitioning_bulkRNAseq.py:42–43`); the chosen labelling uses the argmin-loss seed
- Discrepancy: `run_partitioning_bulkRNAseq.py` reads `bulkRNAseq_fgsea_leading_edge.json`, but `compute_ffcv.ipynb` writes and `KL_bulk_clean.ipynb` reads `bulkRNAseq_fgsea_leading_edge2.json`. If the two files differ, the "lowest-loss seed" applied to the plotted graph comes from a different graph. UNRESOLVED; the figures follow the `...2.json` graph. (This is a code-internal inconsistency, not a paper-versus-code one.)
- Paper vs code: paper keeps pathways "associated with ≥4 LE genes" (Methods, 'Gene-set enrichment and Kernighan–Lin pathway clustering', referenced from 'mRNA-seq and analysis of iNs'); code keeps pathways with more than 4, i.e. at least 5 (`run_partitioning_bulkRNAseq.py:28`; `plotting_geneclusters.py:70`); published figures/tables follow code (the graph sizes 110, 111 and 138 pathways and the plotted Fig. 3c, Fig. 4c and ED Fig. 9a graphs come from this filter). Marking: P12 accepts either value pending the user's decision; any comparable size rule passes.

### Step 25: Jaccard overlap of KL clusters
- Tool: custom `kl_additional_plotting.get_jaccard_matrix`, statsmodels `multipletests(method='fdr_bh')`
- Figure: Fig. 3d (PM vs T), ED Fig. 9b (G vs T), ED Fig. 9c (PM vs G), Fig. 4d (T+C vs T). Path: trunk
- Input: step 11 and step 24 partitions. Output: Jaccard matrices with BH-adjusted permutation P
- Parameters: members = genes and pathway names; Jaccard = |A∩B| / |A∪B|; null = for each cluster pair, draw random member sets of the same sizes from each whole partition (`DataFrame.sample`, random_state = iteration, 1,000 iterations); P = fraction of null ≥ observed (one-sided, no +1 correction, so P can be 0); BH over all cells of the matrix; significant at FDR < 0.05. Clusters are mapped to their best-matching significant PM (or T) cluster for colouring (cell 13). (`kl_additional_plotting.py:89–134`; `plot_jaccard_overlap(..., n_iter=1000)` in KL_bulk_clean.ipynb cells 1, 7–12)
- Heat-map row order: Hungarian assignment (`scipy linear_sum_assignment`) maximising the Jaccard values (`kl_additional_plotting.py:105–115`)
- Seed: random_state = iteration index 0–999
- Path: Fig. 3d and Fig. 4d are trunk; ED Fig. 9b,c are branch panels of the same step with identical parameters

### Step 26: Cluster scores and densities
- Tool: custom Python (`kl_additional_plotting.get_scores_per_cluster`, `get_names_per_cluster`, `plot_densities`)
- Figure: Fig. 3e, Fig. 4e, ED Fig. 9d. Path: trunk
- Input: step 24 partitions and step 22 S values. Output: per-cluster mean S, density plots and representative pathway names
- Parameters: mean S per cluster's genes; kernel densities; up to 3 representative pathways per cluster (`get_names_per_cluster(..., 3)`).
  - [code-only] representative pathways are the cluster's pathways ranked by the number of links to genes in the same cluster, top 3 (`kl_additional_plotting.py:31–48, 180–182`; KL_bulk_clean.ipynb cell 22). This differs from the paper's description for the post-mortem clusters (mean S of linked genes; step 11), which the iN Methods do not restate.
  - G.17 has no assigned pathway (cell 24)
- Seed: not applicable
- Paper vs code: paper picks representative pathways by the mean S of cluster genes linked to each pathway (Methods, 'Gene-set enrichment and Kernighan–Lin pathway clustering', which the iN Methods reference as "described above"); code ranks a cluster's pathways by the number of intracluster gene links, top 3, with no use of S (`kl_additional_plotting.py:31–48, 180–182`; KL_bulk_clean.ipynb cell 22); published figures/tables follow code (the pathway names printed beside Fig. 3e, Fig. 4e and ED Fig. 9d come from `get_names_per_cluster`). Marking: no rubric row scores the representative-pathway rule.

### Step 27: MitoCarta genes
- Tool: pandas; MitoCarta3.0 `Human.MitoCarta3.0.xls` sheet "A Human MitoCarta3.0" (`rna_seq_plots.ipynb` cells 19–24)
- Figure: Fig. 3f, Fig. 4f, ED Fig. 9e, ED Fig. 12h. Path: trunk (the Fig. 4f/ED Fig. 12h reversal supports C4)
- Input: step 21 DE tables and MitoCarta3.0. Output: volcano plots and mitochondrial-gene S correlations
- Parameters: DE rows whose gene symbol is in MitoCarta (the paper says 1,136 genes analysed); coloured if BH adj.P < 0.05; top 10 up and down by S labelled; Pearson r of mitochondrial-gene S between contrasts
  - [code-only] volcano y-axis = −log10(adj.P.Val), not raw P; of the 10 lowest-S and 10 highest-S genes, only those with adj.P < 0.05 are labelled (rna_seq_plots.ipynb cells 21–22)
  - "1,136" is MitoCarta3.0's total gene count, typed into the plot title (cells 21–22); the number of MitoCarta genes actually present among the 13,170 tested genes is not printed (UNSPECIFIED)
  - Fig. 4f uses the CDP-choline contrast (cell 21); Fig. 3f uses p.Tyr622\* vs WT (cell 22); ED Fig. 9e correlates p.Tyr622\* and p.Glu50fs\*3 mitochondrial S (cell 23); ED Fig. 12h correlates p.Tyr622\* and CDP-choline mitochondrial S (cell 24); the r values are printed on the panels but not in the text
- Seed: not applicable

### Step 28: MitoPathway over-representation
- Tool: gseapy 1.1.5 `enrichr` with a custom gene-set dict from MitoCarta sheet "C MitoPathways"; statsmodels BH
- Figure: Supp. Tables 11, 14. Path: branch(Supp. Tables 11/14)
- Input: mitochondrial DE genes from step 27. Output: MitoPathway enrichment tables (Supp. Tables 11, 14)
- Parameters: query = mitochondrial genes with adj.P < 0.05, up and down separately; background = all mitochondrial genes tested; `cutoff = 1`; BH recomputed over each result; terms reported at P < 0.05; signed score ±log10 P (rna_seq_plots.ipynb cells 26, 28; MitoPathways sheet rows with missing values dropped)
- Seed: not applicable

### Step 29: Targeted genes
- Tool: pandas/seaborn (`rna_seq_plots.ipynb` cells 10, 13, 15–17). Seed: not applicable
- Figure: ED Fig. 10g, 11k,l, 12c,d. Path: branch(ED Figs 10g, 11k,l, 12c,d)
- Input: step 21 DE tables. Output: bar plots of S for selected genes
- Parameters: S shown for UCP2 (LoF vs WT); LPCAT1–4 (each LoF contrast and CDP-choline); for CDP-choline, PCYT1B and SLC44A1/2/3/5 shown only if adj.P < 0.05 (code cell 13 filter). A dashed line marks |S| = 1.3.

### Step 30: PCA
- Tool: scikit-learn 1.6.1 StandardScaler + PCA (reporting summary; `rna_seq_plots.ipynb` cell 12). Seed: not applicable (full SVD)
- Figure: ED Fig. 12g. Path: branch(ED Fig. 12g)
- Input: `counts.txt` (protein-coding rows), batch-1 p.Tyr622\* samples. Output: PC1–PC2 scatter
- Parameters: CPM is not log-transformed before scaling (code). Protein-coding CPM (library size = all genes), batch-1 samples of line Y622, StandardScaler then PCA with 4 components; PC1 vs PC2 with 2-s.d. ellipses (`rna_seq_plots.ipynb` cell 12). Note that the selection `np.intersect1d(batch_1, Line=='Y622')` excludes WT, so the plot holds only p.Tyr622\* ± CDP-choline, matching the ED Fig. 12g legend.

### Step 31: Batch sensitivity of post-mortem DE [supplement-only]
- Tool: limma-voom + SVA as step 8 (`compute_stats.ipynb` cell 14, `degs_JBM`); Pearson r in pandas (`snRNAseq_reviewer_analyses/additional_analyses.ipynb` cells 22–23)
- Figure: Supp. Fig. 1e. Path: branch(Supp. Fig. 1e)
- Input: step 8 inputs, batch-1 individuals only. Output: batch-1-only DE and per-type Pearson r against step 8 S
- Parameters: individuals with seq_batch = 1 (batch 1) only; model as step 8 without seq_batch (`exclude_batch=TRUE`, degs.r:68–70); S per gene; inner join with the all-sample S per cell type; Pearson r. [code-only] analogous runs excluding APOE4 carriers (cell 13) and both (cell 15) are computed and saved, and appear in no panel traced here.
- Seed: `set.seed(5)` (compute_stats.ipynb cell 1)

### Step 32: Genes perturbed in several cell types
- Tool: pandas, seaborn clustermap (`snRNAseq_reviewer_analyses/additional_analyses.ipynb` cells 2, 6, 8)
- Figure: ED Fig. 3a,b. Path: branch(ED Fig. 3)
- Input: step 8 S values. Output: heat map of genes with |S| > 1.3 in at least 3 types
- Parameters: genes with |S| > 1.3 in more than 2 of the 6 cell types (code `np.sum(np.abs(expression)>1.3, axis=1)>2`, cell 2; the legend says "unadjusted P < 0.05 in ≥ 3 cell types", which is the same rule, since |S| > 1.3 means P < 0.05); heat map of S, centred at 0; clustering linkage and metric: UNSPECIFIED (seaborn clustermap not given them; tool default average linkage, euclidean); functional categories are a hand-written gene → category dictionary (cell 6), with mygene summaries as an aid (cell 8)
- Seed: not applicable

### Step 33: Cohort covariate comparisons
- Tool: R `wilcox.test`, `fisher.test` (`analyses/cohort_metadata/human_cohort_metadata_lof_split.ipynb`, `human_cohort_metadata_batch_split.ipynb`)
- Figure: ED Fig. 1b,c; Supp. Fig. 1a–c. Path: branch(ED Fig. 1b,c; Supp. Fig. 1a–c)
- Input: cohort metadata (MOESM3). Output: test P values per clinical variable
- Parameters: continuous variables, two-sided Mann–Whitney U (ED Fig. 1 legend); discrete variables, Fisher's exact test extended to r × c tables (legends); groups LoF (12) vs control (24) and batch 1 (10) vs batch 2 (26)
- Seed: not applicable

## C. Results and conclusions

| id | Finding | Numbers | From step |
|---|---|---|---|
| R1 | snRNA-seq atlas after QC | 150,456 → about 130,500 after step 3 (code output 130,530) → 118,668 (after step 4) → 102,710 cells; 36 individuals (12 LoF, 24 control); 6 major types (Ex 42,014; In 14,806; Ast 7,158; Mic 5,441; Oli 28,078; OPC 5,213); vascular excluded | 1, 3–7 |
| R2 | Nominal ABCA7-LoF DE genes across types | 2,389 genes with P < 0.05 (Supp. Table 6) | 8 |
| R3 | Perturbation-map gene clusters | 15 GMM clusters (0–14; BIC-selected, tied covariance). Microglia: stress-response cluster 11 (HSPH1) down. Microglia and astrocytes: transcriptional-regulation clusters 9 and 10 up. OPC/Oli: inflammatory clusters 0 (IL10RB) and 8 (STAT2). Neurons: DNA repair cluster 12 (FANCC) up, synaptic cluster 1 (NLGN1, SHISA6) down. Ex: cellular respiration cluster 7 (NDUFV2) up, triglyceride-synthesis cluster 5 (PPARD) down | 9 |
| R4 | Excitatory-neuron pathways | 34 WikiPathways with P < 0.05 (of 472); 268 LE genes; 8 KL clusters with three themes: PM.0 lipid homeostasis down (NR1H3, ACLY, PPARD); PM.1 OXPHOS/mitochondrial complex up (COX7A2, NDUFV2); PM.2, PM.3, PM.6 DNA damage and replication up (RECQL, TLK2, BARD1); PM.4, PM.5 proteasome, cilia, apoptosis, inflammation mixed; PM.7 synaptic mixed | 10, 11 |
| R5 | p.Ala1527Gly carriers show concordant shifts | Ex fGSEA NES of PM clusters (Gly1527 vs Ala1527): PM.0 down P ≈ 0.01; PM.1 up P ≈ 0.05; PM.3 up P ≈ 0.01; PM.4 up P ≈ 0.04 (n = 133 vs 227) | 14 |
| R6 | ABCA7 highest in excitatory neurons | Highest detection rate in Ex among the 6 types; neuronal > glial in an independent dataset | 15 |
| R7 | The two LoF variants have correlated iN transcriptomes | Pearson r = 0.841 (S, p.Tyr622\* vs p.Glu50fs\*3, all ~13,170 genes); reproduces exactly from MOESM8 | 21, 22 |
| R8 | DE gene counts in iNs (BH < 0.05; 13,170 genes tested) | p.Tyr622\* vs WT: 1,718 (501 up, 1,217 down). p.Glu50fs\*3 vs WT: 127 (33 up, 94 down). CDP-choline vs H2O in p.Tyr622\*: 4,952 (3,288 up, 1,664 down). Source: MOESM8 (Supp. Table 9), counted by the benchmark author, not stated in the text | 21 |
| R9 | Perturbed pathways in iNs | 15 WikiPathways with FDR < 0.05 for each variant (main text); LE union 334 (p.Tyr622\*), 356 (p.Glu50fs\*3), 313 (CDP-choline) genes | 23 |
| R10 | KL clusters in iNs | 9 clusters for p.Tyr622\* (T.7–T.15), 10 for p.Glu50fs\*3, 10 for CDP-choline (T+C.24–33) | 24 |
| R11 | Variant clusters overlap | 8 of 9 p.Tyr622\* clusters overlap 8 of 10 p.Glu50fs\*3 clusters significantly (FDR < 0.05) | 25 |
| R12 | iN clusters overlap post-mortem Ex clusters | 5 of 9 p.Tyr622\* and 7 of 10 p.Glu50fs\*3 clusters overlap PM clusters significantly, mostly with concordant direction. T.10 (mitochondrial/OXPHOS) has the strongest overlap, with PM.1, and is up in both lines. Lipid clusters T.9 and T.13 are down (SREBP/cholesterol biosynthesis; PPAR signalling/adipogenesis). Cell-cycle/proteasome clusters T.8 and T.14 are up | 25, 26 |
| R13 | Mitochondrial genes in p.Tyr622\* | Up: apoptosis (CASP3, BID) and OXPHOS subunits. Down: β-oxidation (ACAD, CPT), SLC25 transporters, detoxification (CAT). Similar in p.Glu50fs\*3 (ED Fig. 9e). MitoPathway ORA: up-regulated genes give Apoptosis P = 0.013 and OXPHOS P = 0.013 (FDR 0.42); down-regulated genes give Metabolism P = 3.0 × 10⁻⁵ (FDR 0.0024) (Supp. Table 11) | 27, 28 |
| R14 | Lipid-metabolism genes in LoF | UCP2 reduced (logFC −0.49 p.Tyr622\*, −0.52 p.Glu50fs\*3; ED Fig. 10g). LPCAT3 reduced (logFC −0.54, −0.50; ED Fig. 11k,l) | 29 |
| R15 | CDP-choline signature opposes LoF | Pearson r = −0.487 (S, p.Tyr622\* vs WT against CDP-choline vs H2O). Treated and untreated samples separate on PCA (ED Fig. 12g) | 22, 30 |
| R16 | CDP-choline at cluster level | 10 T+C clusters. 7 of 9 T clusters overlap significantly, 5 with reversed direction. Proteasome/ribosome clusters T+C.25 and T+C.31 down. Mitochondrial T+C.26 (overlapping T.10/PM.1) reversed | 24–26 |
| R17 | CDP-choline and mitochondrial and choline genes | Significant reversal of MitoCarta gene S (ED Fig. 12h). BID and CASP3 down; MFN2 and OPA1 up. MitoPathway ORA: up-regulated EF-hand, small-molecule transport, calcium homeostasis, metabolism, TCA, fusion (FDR < 0.05); down-regulated mitochondrial ribosome, translation, OXPHOS, central dogma (FDR < 0.05) (Supp. Table 14). PCYT1B, choline transporters and LPCATs (including LPCAT3) up (ED Fig. 12c,d) | 27–29 |
| R18 | Choice of partitioning algorithm | KL and METIS lowest loss and comparable (within 1.8 % loss; Rand index 0.98, main text). Supp. Note 2: best KL vs best METIS mean diagonal Jaccard 0.91; Rand index within KL 0.87, within METIS 0.91, KL vs METIS 0.88; spectral clustering lowest loss but one large cluster | 12 |
| R19 | Layer-resolved excitatory-neuron perturbation | PM-cluster perturbation patterns consistent across cortical layers, with L5 and L6 merged (main text; ED Fig. 5); no numbers in the text | 13 |
| R20 | Batch sensitivity | S computed with all samples correlates with S computed on batch 1 only, per cell type (Supp. Fig. 1e); the r values appear only on the panel | 31 |
| R21 | Genes perturbed in ≥ 3 cell types | Heat map with functional categories (ED Fig. 3); no counts in the text | 32 |
| R22 | Cohort balance | Clinical variables do not differ substantially between LoF and controls, or between batches (ED Fig. 1b,c; Supp. Fig. 1a–c; Methods §Individual-level filtering) | 33 |
| C1 | Rare ABCA7 LoF variants are associated with widespread, cell-type-specific transcriptional changes in human PFC. Excitatory neurons, which express most ABCA7, show disrupted lipid metabolism, mitochondrial respiration, DNA repair and synaptic pathways | R1–R4, R6 | 8–11 |
| C2 | The common p.Ala1527Gly variant produces excitatory-neuron perturbations convergent with LoF (also supported by molecular dynamics, not scored here) | R5 | 14 |
| C3 | Isogenic ABCA7 LoF iNs recapitulate the post-mortem neuronal signatures (proteostasis, cell cycle, lipid metabolism, mitochondria), supporting a causal role. The transcriptional mitochondrial signal is supported by wet-lab reduced uncoupling, raised membrane potential and raised ROS (not scored here) | R7–R14 | 21–27 |
| C4 | CDP-choline partially reverses the ABCA7 LoF transcriptional signature in p.Tyr622\* iNs, including mitochondrial clusters and genes. Lipidomic and functional rescue are wet-lab results, not scored here | R15–R17 | 22–27 |

## D. Provenance
- PDF pages for methods: the online Methods section (paper.md lines 311–540); figure legends Fig. 1–4 (paper.md lines 35–37, 86–88, 108–110, Fig. 4 legend re-read from `pdftotext -layout`); ED Fig. 9–12 legends re-extracted with `pdftotext -layout` because paper.md lost their right-hand columns; reporting summary (paper.md lines 845–871).
- Traceability: the iN mRNA-seq Methods point to the post-mortem section "Gene-set enrichment and Kernighan–Lin pathway clustering" for fGSEA and KL parameters, and Supp. Note 2 footnote 1 states that the same procedure was applied to the three iN contrasts. So K = 50, C = 0, 50,000 starts and the pathway-size limits are trunk parameters for steps 23–24 by explicit pointer, and the code agrees. Two parameters were not moved: the post-mortem "P < 0.05 nominal" pathway threshold (step 10) does not carry over, because the iN Methods state adjusted P < 0.05 and the code uses padj. The Supp. Note 2 benchmark settings (METIS, spectral) belong to branch step 12 only.
  - Ground-truth review (2026-11-11): every supplement- or legend-sourced parameter on a trunk step was checked for a pointer. Step 4 marker sets (Supp. Table 3, "Reference 1"): pointed to by the Methods text §Cell filtering metrics. Step 8 covariate definitions (Supp. Note 1): pointed to by the Methods §Differential gene expression. Step 9 GO BP 2023 and step 27 MitoCarta (Supp. Table 3): pointed to by the Methods and Results sentences. Step 11 KL settings (Supp. Note 2): pointed to by the Methods ("Supplementary Note 2") and repeated in the Methods text. Steps 23–24: Methods §mRNA-seq "as described above", plus Supp. Note 2 footnote 1 ("This same procedure was applied to WT vs p.Tyr622\*, WT vs p.Glu50fs\*3, and p.Tyr622\*+/- CDP-choline comparisons"). No trunk parameter was reached only from a branch panel or from nowhere, so no parameter was moved. The 379-vertex graph size (step 11) comes from the Supp. Fig. 3b legend (branch) and is recorded as a descriptive count, not as a setting.
- Least certain trunk parameters: (1) the leading-edge file used to choose the KL seed for iN partitions (step 24 discrepancy); (2) the gene filter scope (CPM rule over 26 libraries, step 20); (3) the step 4 GMM (paper ten clusters, two removed; code 15 BIC-selected, three removed); (4) the step 6 subcluster threshold (paper 2 s.d., code 1.5 s.d.); (5) the featureCounts command actually run (step 19; committed script has a broken line continuation).
- Supplementary files read (MOESM-to-Supplementary-Table numbering inferred from content, because the files carry no table numbers): supplement.md (Supp. Notes 1–2, Supp. Tables 3, 11, 14, Supp. Fig. legends 1–3); MOESM3 (cohort metadata), MOESM4 (Cell Ranger summaries), MOESM5 (header only), MOESM6 (header), MOESM7 (sheet names), MOESM8 (summarised: comparisons, gene counts, selected genes).
- Code files read: `analyses/bulkRNAseq/{README.md, get_reference.sh, make_index.sh, trim.sh, mapping.sh, featurecounts.sh, computing_degs.ipynb, compute_ffcv.ipynb, run_partitioning_bulkRNAseq.py, KL_bulk_clean.ipynb, rna_seq_plots.ipynb}` (complete iN pipeline); `ABCA7lof2/{geneclusters.py (create_random_labeling, get_kernighan_lin_clusters, get_gene_pathway_matrix), plotting_geneclusters.py (get_le_clusters), kl_additional_plotting.py (return_partitioning, get_jaccard_matrix, adjust_pvalues, get_scores_per_cluster), degs.r (get_limma_inputs, RunDiffExprAnalysisLimma), qc.py (GMM functions)}`; `open_data/{README.md, bulk_rna_upload_to_GEO.ipynb, geo_upload.sh}`; `analyses/snRNAseq_processing/single_cell_qc_anno.ipynb` (code cells); `analyses/snRNAseq_stats/compute_stats.ipynb` (code cells); grep-level reads of `umaps.ipynb`, `projections.ipynb` and `run_partitioning.py`; `envs/trim_env_packages.txt`; `package_info.md`.
  - Added by the ground-truth review: `ABCA7lof2/annotation.py` (run_ipca, run_gaussian_mixture: marker-space PCA and GMM, step 4); `ABCA7lof2/qc.py:17–33` (subcluster filter, step 6); `ABCA7lof2/prep_data.r` (get_expressed_genes, step 8); `ABCA7lof2/kl_additional_plotting.py` in full (Jaccard, representative names, steps 25–26); `plotting_geneclusters.py:60–124` (get_le_clusters, get_layout); `analyses/snRNAseq_processing/umaps.ipynb` code cells (Harmony, Leiden, labels, re-annotation, steps 6–7); `snRNAseq_processing/make_sce.ipynb`; `snRNAseq_stats/stats_inputs.ipynb` (pseudobulk, expressed genes, APOE4 coding); `snRNAseq_score_partitioning/projections.ipynb` code cells (UMAP, GMM, enrichment, permutations, step 9); `snRNAseq_score_partitioning/run_partitioning.py:1–80` and `KL_clusters.ipynb` (post-mortem KL and layout); `common_variant_analysis/common_variant_degs.ipynb`, `common_variant_fgsa.ipynb` (step 14); `snRNAseq_reviewer_analyses/ex_neuronal_subtypes.ipynb`, `ex_layer_stats_input_data.ipynb` (step 13), `additional_analyses.ipynb` (steps 31–32); `ABCA7_expression/plotting.ipynb` (step 15); `cohort_metadata/*.ipynb` (grep only, step 33).
- Could not open or resolve: the Zenodo archive (egress blocked); the GEO record itself (not fetched; deposit contents inferred from the authors' upload notebook and the paper); Supp. Tables 10, 12 and 13 (not supplied); `analyses/sample_swap/*`, `common_variant_analysis/*`, `metadata.ipynb`, `aggregate.ipynb`, `stats_inputs.ipynb`, `celltype_annotation_plots.ipynb` and `snRNAseq_reviewer_analyses/*` (not read in detail, except the notebooks listed above); Harmony version (implementation now identified as Python `harmony.harmonize`); sva version; which of the four common-variant DE runs feeds Fig. 2d; `benchmarking_graph_partitioning.ipynb` seeds; the panel r values for Supp. Fig. 1e, ED Fig. 9e and ED Fig. 12h (rendered only in images).
