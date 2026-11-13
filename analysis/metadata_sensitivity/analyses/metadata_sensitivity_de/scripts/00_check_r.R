# Which R packages the container offers for the DE step (limma, edgeR, DESeq2, variancePartition, ...).
pk <- c("limma", "edgeR", "DESeq2", "variancePartition", "qvalue", "data.table", "Matrix", "jsonlite",
        "BiocParallel", "metafor", "ggplot2", "lme4", "glmmTMB", "muscat", "dreamlet")
ip <- rownames(installed.packages())
for (p in pk) cat(sprintf("%-18s %s\n", p, if (p %in% ip) as.character(packageVersion(p)) else "NOT INSTALLED"))
cat(R.version.string, "\n")
cat("cores:", parallel::detectCores(), " OMP:", Sys.getenv("OMP_NUM_THREADS"), "\n")
