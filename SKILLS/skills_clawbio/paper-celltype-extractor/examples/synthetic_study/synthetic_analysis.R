# Synthetic analysis script (demo data)
obj$cell_type[obj$seurat_clusters == 7] <- "Interferon-responsive microglia"
obj$cell_type[obj$seurat_clusters == 2] <- "Astrocytes"
