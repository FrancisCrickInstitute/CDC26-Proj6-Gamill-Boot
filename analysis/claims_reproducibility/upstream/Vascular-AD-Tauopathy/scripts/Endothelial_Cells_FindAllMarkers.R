# FindAllMarkers on endothelial cell object 

# The following code chunk was run on a GPU cluster.

library(Seurat)
library(SeuratObject)
library(MAST)
library(dplyr)

# Direct the output
sink("../finding_all_markers_log.txt")
# Define output directory
results_dir <- "/autofs/space/mindds_001/projects/AbbvieSnRNASeq/Tauopathy/BBB/Results/QC/Marker_Genes"
data_dir <- "/autofs/space/mindds2_001/projects/AbbvieSnRNASeq/Tauopathy/BBB/Paper/Data"

# Load integrated object with clustering
seurat_obj <- readRDS(file = file.path(data_dir, "Endothelial_Cells.rds"))

# Find all markers at various resolutions
# Ensure the integrated assay is set
DefaultAssay(seurat_obj) <- "RNA"

#Join layers
seurat_obj <- JoinLayers(seurat_obj)

# Define resolutions to analyze
resolutions <- c("RNA_snn_res.0.1", "RNA_snn_res.0.2", "RNA_snn_res.0.3")

# Loop over each resolution
for (res in resolutions) {
  # Set Idents using the column as a factor
  Idents(seurat_obj) <- factor(seurat_obj[[res]][[1]])
  
  # Find markers using MAST
  markers <- FindAllMarkers(seurat_obj, 
                            test.use = "MAST",
                            latent.vars = "Donor",
                            only.pos = TRUE,
                            min.pct = 0.25,
                            logfc.threshold = 0.25)
  
  # Skip if no markers found
  if(nrow(markers) == 0) {
    cat(sprintf("No markers found for resolution %s\n", res))
    next
  }
  
  # Reorder columns and keep only the ones from FindAllMarkers output
  markers <- markers %>%
    select(gene, cluster, avg_log2FC, pct.1, pct.2, p_val, p_val_adj) %>%
    arrange(cluster, p_val_adj)
  
  # Save the markers to a CSV file
  output_path <- file.path(results_dir, paste0('Endothelial_Markers_', res, '.csv'))
  write.csv(markers, output_path, row.names = FALSE)
  
  # Print progress message
  cat(sprintf("Markers for resolution %s saved to %s\n", res, output_path))
}