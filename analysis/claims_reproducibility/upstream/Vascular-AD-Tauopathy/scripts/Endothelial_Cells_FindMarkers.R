######## Endothelial Cell Type DEGs: Diagnosis vs Control FindMarkers #####

# Load libraries
library(Seurat)
library(SeuratObject)
library(clustree)
library(MAST)
library(dplyr)
library(tibble)

# Set directories
cat("\nSetting directories\n")
data_dir <- "/autofs/space/mindds2_001/projects/AbbvieSnRNASeq/Tauopathy/BBB/Paper/Data"
base_results_dir <- "/autofs/space/mindds_001/projects/AbbvieSnRNASeq/Tauopathy/BBB/Results/Disease_vs_Control_DEGs"

# Read Endothelial cells object
cat("Reading Seurat object\n")
endothelial <- readRDS(file.path(data_dir, "Endothelial_Cells.rds"))
DefaultAssay(endothelial) <- "RNA"

# Convert metadata columns to appropriate formats
endothelial$Donor <- as.factor(endothelial$Donor)
endothelial$Age_scaled <- scale(as.numeric(endothelial$Age))
endothelial$Sex <- as.factor(endothelial$Sex)
endothelial$CellTypeFinalAll <- as.factor(endothelial$CellTypeFinalAll)
endothelial$Diagnosis <- as.factor(endothelial$Diagnosis)

# Cell type map 
celltype_map_ec <- list(
  "Capillary_EC" = "Capillary EC",
  "Arterial_EC"  = "Arterial EC",
  "Venous_EC"    = "Venous EC"
)

# Define diagnosis comparisons
diagnosis_levels <- c("AD", "PiD", "PSP", "CBD")

# Loop through each EC subtype
for (celltype in names(celltype_map_ec)) {
  label <- celltype_map_ec[[celltype]]
  cat("\n Processing:", celltype, "\n")
  
  # Set results dir per cell type
  results_dir <- file.path(base_results_dir, celltype)
  dir.create(results_dir, showWarnings = FALSE, recursive = TRUE)
  
  # Subset cell type and drop unused levels
  ct_obj <- subset(endothelial, subset = CellTypeFinalAll == label)
  factor_cols <- sapply(ct_obj@meta.data, is.factor)
  ct_obj@meta.data[factor_cols] <- lapply(ct_obj@meta.data[factor_cols], droplevels)
  
  # Loop through each diagnosis vs Control
  for (diagnosis in diagnosis_levels) {
    cat("\nProcessing:", diagnosis, "vs Control\n")
    
    # Subset diagnosis + control samples
    subset_obj <- subset(ct_obj, subset = Diagnosis %in% c(diagnosis, "CTRL"))
    
    # Drop unused factor levels
    factor_cols <- sapply(subset_obj@meta.data, is.factor)
    subset_obj@meta.data[factor_cols] <- lapply(subset_obj@meta.data[factor_cols], droplevels)
    
    # Set identity
    Idents(subset_obj) <- "Diagnosis"
    
    # Run FindMarkers
    cat("Running FindMarkers...\n")
    markers <- FindMarkers(
      subset_obj,
      ident.1 = diagnosis,
      ident.2 = "CTRL",
      logfc.threshold = 0,
      min.pct = 0.05,
      min.diff.pct = 0,
      min.cells.group = 1,
      min.cells.feature = 1,
      test.use = "MAST",
      latent.vars = c("Donor"),
      only.pos = FALSE
    )
    
    # Prepare results
    markers$gene <- rownames(markers)
    markers <- markers %>%
      dplyr::select(gene, avg_log2FC, pct.1, pct.2, p_val, p_val_adj) %>%
      arrange(p_val_adj)
    
    # Save full DEG results
    filename_full <- file.path(results_dir, paste0(celltype, "_", diagnosis, "_vs_Control_DEGs.csv"))
    write.csv(markers, filename_full, row.names = FALSE)
    cat("Full DEGs saved to:", filename_full, "\n")
  }
}

cat("\nAll comparisons complete.\n")
