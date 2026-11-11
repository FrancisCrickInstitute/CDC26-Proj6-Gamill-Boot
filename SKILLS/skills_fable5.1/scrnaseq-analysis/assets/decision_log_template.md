# scRNA-seq analysis decision log

Fill this in as you go. Every threshold, parameter and judgement call is recorded here
with its justification, so the analysis can be reproduced and defended. Keep it next to
the code and the processed objects. Dates are absolute (YYYY-MM-DD).

## 0. Project

| Field | Value |
|---|---|
| Project / dataset | |
| Analyst | |
| Date started | |
| Biological question(s) | |
| Design: conditions, number of biological replicates per condition | |
| Known confounders (batch vs condition, sex, age, chemistry, lab) | |
| Species / genome build / annotation version | |
| Upstream quantification (tool + version, reference, include-introns?) | |
| Environment (conda/renv lockfile path, container digest) | |
| Random seed(s) | |

## 1. Loading

| Item | Value / decision | Why |
|---|---|---|
| Input format(s) and paths | | |
| Raw or filtered matrix used as starting point | | |
| Gene identifier scheme (Ensembl ID / symbol), duplicates handled how | | |
| Sample metadata joined on which key | | |
| Cells per sample at load | | |

## 2. Empty droplets and ambient RNA

| Item | Value / decision | Why |
|---|---|---|
| Cell calling: Cell Ranger default / EmptyDrops (FDR) / other | | |
| Ambient RNA assessed? Evidence (e.g. haemoglobin / lineage markers in wrong cells) | | |
| Ambient correction applied? Tool, version, key params | | |
| Corrected counts used for: clustering / annotation / DE (circle) | | |

## 3. Cell and gene QC

| Metric | Per-sample thresholds (method: MAD k=?, fixed, mixture model) | Cells removed |
|---|---|---|
| Total counts (low / high) | | |
| Genes detected (low / high) | | |
| Mito % | | |
| Other (ribo %, hb %, top-20 gene %) | | |
| Genes kept: expressed in >= N cells | | |
| Doublet tool, per-sample expected rate, threshold, cells flagged / removed | | |

Cell counts per sample before and after each step:

| Sample | Loaded | After empty-drop | After QC | After doublets |
|---|---|---|---|---|

## 4. Normalisation, feature selection, scaling

| Item | Value / decision | Why |
|---|---|---|
| Normalisation (shifted log target_sum=?, scran, Pearson residuals, SCTransform v2) | | |
| Layers kept: counts / lognorm / scaled / residuals | | |
| HVG method, n genes, batch_key, genes excluded (mito, ribo, cell cycle, sex, Ig/TCR) | | |
| Regressed covariates (if any) | | |
| Cell cycle scored? Gene list source | | |

## 5. Dimensionality reduction and clustering

| Item | Value / decision | Why |
|---|---|---|
| PCA: n PCs computed / used; how chosen | | |
| Embedding used for graph (X_pca / X_pca_harmony / X_scVI; Seurat pca / harmony / integrated.rpca) | | |
| kNN: k, metric | | |
| UMAP params (n_neighbors, min_dist) and reminder that it is for display only | | |
| Clustering: algorithm, resolution(s) tried, resolution chosen, how chosen | | |
| Clusters flagged as doublet / low-quality / cycling and action taken | | |

## 6. Integration

| Item | Value / decision | Why |
|---|---|---|
| Was integration needed? Evidence (pre-integration embedding by batch, by condition) | | |
| Batch variable(s) | | |
| Method, version, key params | | |
| Evaluation (scib-metrics scores / visual / marker checks) | | |
| Over-correction check: are condition-specific states preserved? | | |

## 7. Annotation

| Item | Value / decision | Why |
|---|---|---|
| Automated tool(s), reference/model, version | | |
| Marker list source(s) | | |
| Final labels at each hierarchy level (coarse / fine) and the cluster -> label map | | |
| Clusters left as "unknown" or removed, with reason | | |
| Ontology terms used | | |

## 8. Differential expression

| Item | Value / decision | Why |
|---|---|---|
| Question (contrast), unit of replication (sample / donor / animal) | | |
| n replicates per group; minimum cells per pseudobulk | | |
| Method (edgeR QL / DESeq2 / limma-voom / pydeseq2), version | | |
| Design formula; covariates; paired / blocking structure | | |
| Gene filter (filterByExpr params) | | |
| FDR threshold, LFC threshold, shrinkage method | | |
| Sanity checks: ambient genes, sex genes, cell-count imbalance, PCA of pseudobulks | | |

## 9. Deviations from the standard workflow

List anything done differently from the skill's defaults and why.
