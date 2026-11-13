# B5 step 02: the authors' own cell labels for GSE287652 (Rodriguez-Rodriguez 2025), read from their deposited
# per-cell-type Seurat objects. The prepared object's sidecar holds only the general seurat_clusters; the authors'
# major classes are the subset objects themselves (membership) and their subclusters are each subset's
# seurat_clusters (Astro_s0..s4, Inh_s0..s8, ...; the paper names them <Type>_s<cluster>).
# Only meta.data and cell names are kept. Nothing is inferred from gene expression.
.libPaths(c(Sys.getenv("R_LIBS_USER"), .libPaths()))
suppressPackageStartupMessages(library(SeuratObject))
proj <- "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot"
out <- file.path(proj, "results/sort_audit/analyses/metadata_sensitivity_claims/work/labels")
dir.create(out, recursive = TRUE, showWarnings = FALSE)
rd <- function(f) { con <- gzcon(gzfile(f, "rb")); on.exit(close(con)); readRDS(con) }
files <- c(Astro = "GSE287652_Astro.rds.gz", Inh = "GSE287652_Inh_neu.rds.gz",
           Exc = "GSE287652_Exc_neu_integrated_with_Leng.rds.gz", Oligo = "GSE287652_Oligo.rds.gz",
           Micro = "GSE287652_Micro.rds.gz", OPC = "GSE287652_OPC.rds.gz")
res <- list()
for (k in names(files)) {
  o <- rd(file.path(proj, "data/GSE287652", files[[k]]))
  m <- o@meta.data
  cat("==", k, "cells", nrow(m), "columns:", paste(colnames(m), collapse = ","), "\n")
  if ("set" %in% colnames(m)) print(table(m$set, useNA = "ifany"))
  keep <- if ("set" %in% colnames(m)) !(m$set %in% c("Leng", "leng")) else rep(TRUE, nrow(m))
  m <- m[keep, , drop = FALSE]
  sub <- as.character(m$seurat_clusters)
  print(table(m$sample, sub))
  res[[k]] <- data.frame(cell = rownames(m), sample = as.character(m$sample), major = k,
                         subcluster = paste0(k, "_s", sub), stringsAsFactors = FALSE)
  rm(o); gc()
}
lab <- do.call(rbind, res)
cat("total rows", nrow(lab), "unique cells", length(unique(lab$cell)), "\n")
dup <- lab$cell[duplicated(lab$cell)]
cat("cells in more than one subset object:", length(unique(dup)), "\n")
write.csv(lab, gzfile(file.path(out, "GSE287652_author_subsets.csv.gz")), row.names = FALSE)
cat("written", file.path(out, "GSE287652_author_subsets.csv.gz"), "\n")
