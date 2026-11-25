---
type: numeric_output
method: cluster_count
observed: {output: objects/05_integration/05b_pass1.obs.h5ad, obs: [leiden_int_r1.0, author_cell_type]}
reference: {file: clusters.csv}
params: {column: leiden_int_r1.0, min_cells: 20, author_column: author_cell_type}
---
Stage 03-05 (clustering and integration): integrated Leiden clusters (resolution 1.0) holding at least 20 of the dataset's cells against the paper's cluster (else major cell-type) count, and the adjusted Rand index of those clusters against the authors' deposited labels.
