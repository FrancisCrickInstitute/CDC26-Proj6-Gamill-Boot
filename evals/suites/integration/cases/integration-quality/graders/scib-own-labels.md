---
type: scib
embedding: X_scVI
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
labels: {column: cell_type_coarse}
---
scIB metrics against the run's own coarse cell types. These were assigned from clusters on this embedding, so bio conservation is biased upwards.
