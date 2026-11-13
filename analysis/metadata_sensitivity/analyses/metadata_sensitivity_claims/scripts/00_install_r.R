# Install the R packages B5 needs into its own library ($R_LIBS_USER = $OUT/env/Rlib).
# The container's R 4.6.0 / Bioconductor 3.23 image ships without limma, edgeR and SeuratObject (checked by B2, job 63971603).
lib <- Sys.getenv("R_LIBS_USER")
dir.create(lib, recursive = TRUE, showWarnings = FALSE)
.libPaths(c(lib, .libPaths()))
options(Ncpus = as.integer(Sys.getenv("OMP_NUM_THREADS", "4")))
options(repos = c(CRAN = "https://cloud.r-project.org"))
if (!requireNamespace("BiocManager", quietly = TRUE)) install.packages("BiocManager", lib = lib)
cat("Bioconductor", as.character(BiocManager::version()), "\n")
BiocManager::install(c("limma", "edgeR", "statmod", "SeuratObject"), lib = lib, update = FALSE, ask = FALSE)
for (p in c("limma", "edgeR", "statmod", "SeuratObject", "Matrix"))
  cat(sprintf("%-14s %s\n", p, as.character(packageVersion(p))))
writeLines(capture.output(sessionInfo()), file.path(lib, "..", "sessionInfo_install.txt"))
