---
type: scib_gates
embedding: X_scVI
bio_retention_min: 0.9
data:
  embedding_file: objects/05_integration/05_embeddings_only.h5ad
  obs_file: objects/06_annotation/06_final_annotated_metadata.csv
  cell_id: cell_id
batch: sample
unintegrated: X_pca
unintegrated_dims: 30
n_cells: 50000
seed: 0
k: 90
labels: {column: author_cell_type, map: author_label_map.csv, by: study}
---
The embedding against the unintegrated PCA and a random embedding of the same cells.
