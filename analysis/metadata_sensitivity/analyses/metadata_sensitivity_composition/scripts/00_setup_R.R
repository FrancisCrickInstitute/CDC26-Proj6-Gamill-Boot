# B3 step 0: make limma (and statmod, which duplicateCorrelation needs) available to Rscript in the container.
# Installs only what is missing, into R_LIBS_USER ($OUT/env/Rlib), never into the container or a shared library.
# speckle itself is not installed: it imports Seurat, which here compiles from source for an hour or more.
# propeller's two functions are re-implemented from speckle's source in 04_limma_models.R instead.
lib <- Sys.getenv("R_LIBS_USER")
dir.create(lib, recursive = TRUE, showWarnings = FALSE)
.libPaths(c(lib, .libPaths()))
cat("R:", R.version.string, "\n")
cat("libPaths:", paste(.libPaths(), collapse = " | "), "\n")
options(repos = c(CRAN = "https://cloud.r-project.org"), Ncpus = 4)
if (!requireNamespace("BiocManager", quietly = TRUE)) install.packages("BiocManager", lib = lib)
need <- c("limma", "statmod")
missing <- need[!vapply(need, requireNamespace, logical(1), quietly = TRUE)]
cat("missing:", paste(missing, collapse = ", "), "\n")
if (length(missing)) BiocManager::install(missing, lib = lib, update = FALSE, ask = FALSE)
for (p in need) {
  ok <- requireNamespace(p, quietly = TRUE)
  cat(sprintf("%s: %s %s\n", p, ok, if (ok) as.character(packageVersion(p)) else ""))
}
print(BiocManager::version())
