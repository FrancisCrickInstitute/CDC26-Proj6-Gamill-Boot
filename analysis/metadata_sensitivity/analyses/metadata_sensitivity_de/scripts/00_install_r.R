# Install the R packages the DE step needs into B2's own library ($R_LIBS_USER = $OUT/env/Rlib).
# The container's R 4.6.0 / Bioconductor 3.23 image ships without limma and edgeR.
lib <- Sys.getenv("R_LIBS_USER")
dir.create(lib, recursive = TRUE, showWarnings = FALSE)
.libPaths(c(lib, .libPaths()))
options(repos = c(CRAN = "https://cloud.r-project.org"), Ncpus = as.integer(Sys.getenv("OMP_NUM_THREADS", "4")))
if (!requireNamespace("BiocManager", quietly = TRUE)) install.packages("BiocManager", lib = lib)
cat("Bioconductor", as.character(BiocManager::version()), "\n")
BiocManager::install(c("limma", "edgeR", "statmod", "qvalue", "data.table"), lib = lib, update = FALSE, ask = FALSE)
for (p in c("limma", "edgeR", "statmod", "qvalue", "data.table"))
  cat(sprintf("%-12s %s\n", p, as.character(packageVersion(p, lib.loc = lib))))
writeLines(capture.output(sessionInfo()), file.path(lib, "..", "sessionInfo_install.txt"))
