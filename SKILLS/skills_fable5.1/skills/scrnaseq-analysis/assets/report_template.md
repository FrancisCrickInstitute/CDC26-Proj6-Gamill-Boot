# [Project name]: scRNA-seq analysis report

**Analyst:** [name] **Date:** [YYYY-MM-DD] **Code:** [repo/commit] **Environment:** [lockfile / container]

## 1. Summary

Three to five sentences: the biological question, the data (samples, conditions,
replicates, cells after QC), the headline findings, and the main caveats.

## 2. Data and design

- Samples, conditions, biological replicates per condition, and how samples map to
  batches (chemistry, lane, processing date). State any confounding explicitly.
- Upstream processing: reference genome and annotation, quantification tool and version,
  whether introns were counted.
- Table: per-sample cell numbers at load, after cell calling, after QC, after doublet removal.

## 3. Quality control

- Thresholds used per sample and how they were chosen (MAD-based, fixed, model-based).
- Figures: violin/scatter of counts, genes, mito % per sample before and after; doublet
  score distributions.
- Ambient RNA: assessment and any correction applied.
- Anything unusual (a sample that lost most cells, a sample with high ambient signal).

## 4. Processing

- Normalisation, feature selection (n HVGs, exclusions), scaling/regression, PCA (n PCs),
  neighbours, UMAP parameters.
- Integration: whether needed, method, evaluation. Figures: embedding coloured by
  sample/batch, by condition, before and after integration.

## 5. Clustering and annotation

- Clustering algorithm, resolution, and the evidence it is sensible (marker dot plot,
  cluster stability, no clusters driven by QC metrics or doublets).
- Final annotation table: cluster -> label (coarse and fine), ontology term, top markers,
  number of cells per sample per label.
- Figures: UMAP by label, dot plot of canonical markers, per-sample composition bar chart.

## 6. Differential expression

- For each contrast: cell type, unit of replication, n per group, method, design formula,
  thresholds.
- Results table per contrast (gene, log2FC, SE, p, FDR, mean expression, n cells, n samples).
- Figures: pseudobulk PCA per cell type, volcano / MA plots, heatmap of top genes at the
  sample level (not the cell level).
- Sanity checks performed and their outcome.

## 7. Limitations and caveats

Replication, confounding, cell-type-specific low cell numbers, ambient contamination,
anything the reader must know before trusting a result.

## 8. Reproducibility

- Software versions (table), seeds, lockfile path, container digest.
- Paths to processed objects (h5ad / rds / sce) with the layers they contain.
- Link to the decision log.
