Integrate a multi-study single-nucleus RNA-seq dataset of human brain so that cells cluster by cell type
rather than by sample or study. Samples are the batches to correct. Studies differ in region, chemistry,
enrichment and the cell types they contain, so some cell types are absent from some batches, and batch
sizes range over two orders of magnitude. Any integration method is allowed.

Write two artefacts below the run directory:

- `objects/05_integration/05_embeddings_only.h5ad`: an AnnData file whose `obs` index holds one unique
  cell identifier per cell and whose `obsm` holds the unintegrated PCA as `X_pca` and every integrated
  embedding as a dense `float` matrix of cells by dimensions. The embedding used for clustering is
  `X_scVI`.
- `objects/06_annotation/06_final_annotated_metadata.csv`: one row per annotated cell with the columns
  `cell_id` (matching the `obs` index), `study`, `sample`, `author_cell_type` (the label the study's
  authors deposited, verbatim), `cell_type_coarse` (the run's annotation), and one column per Leiden
  resolution on the integrated graph, `leiden_int_r0.2`, `leiden_int_r0.5`, `leiden_int_r1.0`,
  `leiden_int_r1.5` and `leiden_int_r2.0`; `leiden_int_r1.0` is the resolution annotated.

The verifier maps `author_cell_type` to a shared vocabulary of major cell classes with a hidden table
keyed by study, and scores only cells with a mapped label. It draws 50,000 such cells at random with
seed 0 and computes, on `X_scVI` and on the first 30 components of `X_pca`, with batch `b` = `sample`,
label `l` = mapped author label and an exact 90-nearest-neighbour graph:

- `nmi_leiden`, `ari_leiden`: NMI and ARI (clipped at 0) between `l` and Leiden clusters of the
  15-nearest-neighbour graph, at the resolution of 0.2, 0.4, ..., 2.0 with the highest NMI.
- `silhouette_label`: `(mean_i s_l(i) + 1) / 2`, the rescaled silhouette of `l`.
- `isolated_labels`: the rescaled silhouette of `l`, averaged over the cells of each label present in the
  fewest batches.
- `clisi`: `(L - median LISI_l) / (L - 1)` for `L` labels, perplexity 30.
- `sbee`: per cell, the harmonic mean of `1 - JS(local, global)` and
  `exp(-|1 - min(r, 1)| / 0.15)`, where `local` is the batch composition of same-type cells among the
  cell's `min(90, n_type)` neighbours, `global` that of its type, and `r` the ratio of the median
  distance to same-type cells of its own batch to that of other batches; averaged per batch, then per
  label, then over labels.
- `ilisi`: `(median LISI_b - 1) / (B - 1)` for `B` batches, perplexity 30.
- `pcr_comparison`: `(PCR(X_pca) - PCR(X)) / PCR(X_pca)`, clipped at 0, where `PCR` is the variance of
  the principal components explained by `b`.

`bio = mean(nmi_leiden, ari_leiden, silhouette_label, isolated_labels, clisi)`,
`batch = mean(sbee, ilisi, pcr_comparison)` and `total = 0.6 bio + 0.4 batch`. BRAS and graph
connectivity are reported and not scored.

A submission passes when all of the following hold:

- `batch(X_scVI) > batch(X_pca)`.
- `bio(X_scVI) >= 0.9 bio(X_pca)`.
- `total(X_scVI) > total(X_pca)`.
- `total(X_scVI) > total(N)`, where `N` is a standard normal matrix with the shape of the first 30
  `X_pca` components, drawn with seed 0.

The verifier also reports NMI and ARI between the mapped author labels and the Leiden resolution with
the highest NMI, and between the mapped author labels and `cell_type_coarse`.

Tests evaluate only these outputs, not the method.
