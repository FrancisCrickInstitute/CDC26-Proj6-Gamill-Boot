# Stage 2b: per-sample (per-capture) doublet scoring (scDblFinder) and ambient RNA estimation (DecontX).
# Runs on RAW counts, per sample, BEFORE MAD filtering (skill 02: doublets before heavy QC filtering).
# v3: samples processed in parallel with PSOCK workers (separate R processes). v2 used forked workers (mclapply), which
#     deadlocked after fork in the BLAS dimensional-reduction step. Per-sample computation and seeds identical to v1/v2.
# Usage: Rscript 02b_doublets_ambient.R <GSE> <n_workers>
# In : objects/02a_harmonised/<GSE>.h5ad (layers/counts), objects/02a_harmonised/<GSE>_cells.csv (cell, sample)
# Out: tables/02_qc/<GSE>_doublet_decontx.csv.gz  per-cell scDblFinder score/class, DecontX contamination
#      objects/02_qc/<GSE>_decontx_counts.h5        DecontX-corrected counts (CSC genes x cells, float) - sensitivity layer only
OUT <- "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/TIER1_TIER2_nobig"
.libPaths(c(file.path(OUT, "env", "Rlib"), .libPaths()))
suppressPackageStartupMessages({ library(Matrix); library(rhdf5); library(data.table); library(parallel) })
args <- commandArgs(trailingOnly = TRUE); gse <- args[1]
ncores <- if (length(args) >= 2) as.integer(args[2]) else 4L   # passed explicitly (container runs with cleanenv)
DBR_PER1K <- 0.008          # 10x standard 3-prime chemistry (v2/v3), 0.8% per 1000 nuclei recovered
MIN_CELLS_SAMPLE <- 100     # below this scDblFinder/DecontX are not run (scores NA)
f <- file.path(OUT, "objects/02a_harmonised", paste0(gse, ".h5ad"))
cnt <- h5read(f, "layers/counts"); shp <- h5readAttributes(f, "layers/counts")$shape   # CSR cells x genes
genes <- h5read(f, paste0("var/", h5readAttributes(f, "var")[["_index"]])); cells <- h5read(f, paste0("obs/", h5readAttributes(f, "obs")[["_index"]]))
m <- sparseMatrix(i = as.integer(cnt$indices), p = as.integer(cnt$indptr), x = as.numeric(cnt$data), index1 = FALSE, repr = "C",
         dims = c(as.integer(shp[2]), as.integer(shp[1])), dimnames = list(as.character(genes), as.character(cells)))
rm(cnt); invisible(gc()); H5close()
meta <- fread(file.path(OUT, "objects/02a_harmonised", paste0(gse, "_cells.csv")))
stopifnot(identical(meta$cell, colnames(m)))
ord <- names(sort(table(meta$sample), decreasing = TRUE))     # largest samples first for load balance
cat(gse, "matrix", dim(m), "samples", length(ord), "workers", ncores, "\n")
items <- lapply(ord, function(s) list(s = s, sub = m[, meta$sample == s, drop = FALSE]))
run_one <- function(it) {
  s <- it$s; sub0 <- it$sub; n <- ncol(sub0); t0 <- Sys.time()
  out <- data.table::data.table(cell = colnames(sub0), sample = s, scDblFinder_score = NA_real_,
                    scDblFinder_class = NA_character_, decontX_contamination = NA_real_, decontX_cluster = NA_character_)
  dc <- NULL
  if (n >= MIN_CELLS_SAMPLE) {
    sub <- sub0[Matrix::rowSums(sub0) > 0, ]
    sce <- SingleCellExperiment::SingleCellExperiment(list(counts = sub))
    set.seed(0)
    sce <- scDblFinder::scDblFinder(sce, dbr.per1k = DBR_PER1K, BPPARAM = BiocParallel::SerialParam(RNGseed = 0))
    out$scDblFinder_score <- sce$scDblFinder.score; out$scDblFinder_class <- as.character(sce$scDblFinder.class)
    sce <- celda::decontX(sce, seed = 0, verbose = FALSE)
    out$decontX_contamination <- sce$decontX_contamination; out$decontX_cluster <- as.character(sce$decontX_clusters)
    dc <- as(celda::decontXcounts(sce), "CsparseMatrix")
  }
  msg <- sprintf("%s n=%d doublets=%d (%.1f%%) median contamination=%.3f  %s", s, n, sum(out$scDblFinder_class == "doublet", na.rm = TRUE),
                 100 * mean(out$scDblFinder_class == "doublet", na.rm = TRUE), median(out$decontX_contamination, na.rm = TRUE), format(Sys.time() - t0))
  list(s = s, out = out, dc = dc, msg = msg)
}
cl <- makePSOCKcluster(ncores)
clusterExport(cl, c("OUT", "DBR_PER1K", "MIN_CELLS_SAMPLE", "run_one"))
invisible(clusterEvalQ(cl, { .libPaths(c(file.path(OUT, "env", "Rlib"), .libPaths()))
  suppressPackageStartupMessages({ library(Matrix); library(SingleCellExperiment); library(scDblFinder); library(celda) }); NULL }))
resl <- parLapplyLB(cl, items, function(it) tryCatch(run_one(it), error = function(e) list(err = conditionMessage(e), s = it$s)))
stopCluster(cl); rm(items); invisible(gc())
errs <- Filter(function(r) !is.null(r$err), resl)
if (length(errs)) { for (e in errs) cat("ERROR in", e$s, ":", e$err, "\n"); stop("sample failures") }
for (r in resl) cat(r$msg, "\n")
res <- rbindlist(lapply(resl, function(r) r$out)); res <- res[match(colnames(m), res$cell)]
stopifnot(!anyNA(res$cell))
fwrite(res, file.path(OUT, "tables/02_qc", paste0(gse, "_doublet_decontx.csv.gz")))
# DecontX counts back onto the full gene space (samples with < 100 cells keep raw counts)
fulls <- lapply(resl, function(r) {
  idx <- which(meta$sample == r$s)
  if (is.null(r$dc)) return(m[, idx, drop = FALSE])
  tr <- as(r$dc, "TsparseMatrix"); ri <- match(rownames(tr), rownames(m))[tr@i + 1L]
  sparseMatrix(i = ri, j = tr@j + 1L, x = tr@x, dims = c(nrow(m), ncol(tr)), dimnames = list(rownames(m), colnames(tr))) })
D <- do.call(cbind, fulls); D <- D[, colnames(m)]
of <- file.path(OUT, "objects/02_qc", paste0(gse, "_decontx_counts.h5"))
if (file.exists(of)) stop("exists: ", of)
h5createFile(of)
h5createDataset(of, "data", dims = length(D@x), storage.mode = "double", chunk = min(1e6, length(D@x)), level = 4)
h5write(D@x, of, "data")
h5createDataset(of, "indices", dims = length(D@i), storage.mode = "integer", chunk = min(1e6, length(D@i)), level = 4)
h5write(D@i, of, "indices"); h5write(as.numeric(D@p), of, "indptr"); h5write(as.integer(dim(D)), of, "shape")
h5write(rownames(D), of, "genes"); h5write(colnames(D), of, "barcodes"); H5close()
writeLines(capture.output(sessionInfo()), file.path(OUT, "logs", paste0("02b_sessionInfo_", gse, ".txt")))
cat("DONE", gse, "\n")
