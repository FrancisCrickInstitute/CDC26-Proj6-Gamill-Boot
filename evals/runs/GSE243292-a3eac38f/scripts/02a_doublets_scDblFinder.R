## Stage 2a: per-capture doublet scoring with scDblFinder (skill ref 02-qc-filtering.md sec 6).
## Reads raw counts (layers/counts, CSR cells x genes) from objects/01_loaded.h5ad with rhdf5.
## Args: [1] grouping column in obs for per-capture runs (default "sample")
OUT <- "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/GSE243292"
.libPaths(c(file.path(OUT, "env/Rlib"), .libPaths()))
suppressPackageStartupMessages({library(rhdf5); library(Matrix); library(SingleCellExperiment); library(scDblFinder); library(BiocParallel)})
args <- commandArgs(trailingOnly = TRUE)
GROUP <- if (length(args) >= 1) args[1] else "sample"
DBR_PER1K <- 0.008   # 10x standard (non-HT) 3prime chemistry
set.seed(0)
f <- file.path(OUT, "objects/01_loaded.h5ad")
rd_cat <- function(path) {               # anndata >=0.8 categorical or plain string array

  g <- tryCatch(h5read(f, paste0(path, "/categories")), error = function(e) NULL)
  if (is.null(g)) return(as.character(h5read(f, path)))
  codes <- h5read(f, paste0(path, "/codes")); as.character(g[codes + 1])
}
obs_idx <- as.character(h5read(f, paste0("obs/", h5readAttributes(f, "obs")[["_index"]])))
var_idx <- as.character(h5read(f, paste0("var/", h5readAttributes(f, "var")[["_index"]])))
grp <- rd_cat(paste0("obs/", GROUP))
cnt <- h5read(f, "layers/counts")
M <- sparseMatrix(i = as.integer(cnt$indices) + 1L, p = as.integer(cnt$indptr), x = as.numeric(cnt$data),
                  dims = c(length(var_idx), length(obs_idx)), dimnames = list(var_idx, obs_idx))
rm(cnt); gc()
cat("matrix", dim(M), " groups:", length(unique(grp)), "\n")
sce <- SingleCellExperiment(assays = list(counts = M)); sce$capture <- grp
ncpu <- as.integer(Sys.getenv("SLURM_CPUS_PER_TASK", "4"))
sce <- scDblFinder(sce, samples = "capture", dbr.per1k = DBR_PER1K, clusters = TRUE,
                   BPPARAM = MulticoreParam(ncpu, RNGseed = 0))
res <- data.frame(barcode = colnames(sce), capture = sce$capture, scDblFinder_score = sce$scDblFinder.score,
                  scDblFinder_class = as.character(sce$scDblFinder.class), scDblFinder_cluster = as.character(sce$scDblFinder.cluster))
write.csv(res, file.path(OUT, "tables/02a_scDblFinder_per_nucleus.csv"), row.names = FALSE)
summ <- aggregate(cbind(n = 1, doublet = res$scDblFinder_class == "doublet") ~ capture, data = res, FUN = sum)
summ$pct_doublet <- round(100 * summ$doublet / summ$n, 2); summ$expected_pct <- round(100 * DBR_PER1K * summ$n / 1000, 2)
write.csv(summ, file.path(OUT, "tables/02a_scDblFinder_summary_per_capture.csv"), row.names = FALSE)
print(summ)
writeLines(capture.output(sessionInfo()), file.path(OUT, "logs/02a_scDblFinder_sessionInfo.txt"))
cat("DONE\n")
