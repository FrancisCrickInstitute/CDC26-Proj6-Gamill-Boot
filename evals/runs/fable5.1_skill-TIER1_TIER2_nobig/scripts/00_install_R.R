# Install R packages into a project-local library (container R 4.6.0 / Bioconductor 3.23).
OUT <- "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/TIER1_TIER2_nobig"
lib <- file.path(OUT, "env", "Rlib")
dir.create(lib, recursive = TRUE, showWarnings = FALSE)
.libPaths(c(lib, .libPaths()))
options(Ncpus = 16)
print(getOption("repos"))
if (!requireNamespace("BiocManager", quietly = TRUE)) install.packages("BiocManager", lib = lib)
print(BiocManager::repositories())
pk <- c("SeuratObject", "Seurat", "SingleCellExperiment", "scuttle", "scDblFinder", "celda",
        "BiocParallel", "rhdf5", "data.table", "R.utils")
BiocManager::install(pk, lib = lib, update = FALSE, ask = FALSE)
ip <- installed.packages(lib.loc = c(lib, .libPaths()))
for (p in pk) cat(sprintf("%-22s %s\n", p, if (p %in% rownames(ip)) ip[p, "Version"] else "MISSING"))
writeLines(capture.output(sessionInfo()), file.path(OUT, "env", "R_sessionInfo_install.txt"))
