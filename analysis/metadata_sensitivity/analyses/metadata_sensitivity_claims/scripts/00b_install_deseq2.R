# B5 v2: DESeq2 for the Rodriguez-Rodriguez paper-method sensitivity check, into B5's own library.
lib <- Sys.getenv("R_LIBS_USER")
.libPaths(c(lib, .libPaths()))
options(Ncpus = as.integer(Sys.getenv("OMP_NUM_THREADS", "4")), repos = c(CRAN = "https://cloud.r-project.org"))
BiocManager::install("DESeq2", lib = lib, update = FALSE, ask = FALSE)
cat("DESeq2", as.character(packageVersion("DESeq2")), "\n")
