# QC helpers for scRNA-seq (Seurat v5 / SingleCellExperiment / plain data frames).
#
# flag_outliers_mad(df, sample_col, metrics, mt_col, mt_nmads, mt_min_pct)
#   Per-sample MAD outlier flags, following sc-best-practices (Heumos et al. 2023):
#   5 MADs on log1p total counts, log1p genes detected and top-20-gene fraction; mito %
#   flagged when > 3 MADs above the median AND above a floor (8% default).
#   MAD is the raw median absolute deviation (constant = 1), matching scanpy usage;
#   scuttle::isOutlier uses the scaled MAD (constant 1.4826), so its nmads = 3 is
#   roughly nmads = 4.4 here. Use whichever convention you record in the decision log.
#
# qc_summary(df, sample_col, flag_col)   cells before/after per sample
# expected_doublet_rate(n_cells, per_1k) platform doublet rate (0.008 standard 10x,
#                                        0.004 HT / GEM-X)
#
# Usage (Seurat):
#   source("<skill>/scripts/R/qc_utils.R")
#   md <- obj@meta.data
#   md$log1p_nCount <- log1p(md$nCount_RNA); md$log1p_nFeature <- log1p(md$nFeature_RNA)
#   obj$qc_outlier <- flag_outliers_mad(md, "sample",
#       metrics = c(log1p_nCount = 5, log1p_nFeature = 5), mt_col = "percent.mt")
#   qc_summary(obj@meta.data, "sample", "qc_outlier")
#
# No package dependencies.

mad_outlier <- function(x, nmads = 5, side = c("both", "lower", "higher")) {
  side <- match.arg(side)
  x <- as.numeric(x)
  med <- stats::median(x, na.rm = TRUE)
  mad <- stats::median(abs(x - med), na.rm = TRUE)
  if (!is.finite(mad) || mad == 0) return(rep(FALSE, length(x)))
  lo <- !is.na(x) & x < med - nmads * mad
  hi <- !is.na(x) & x > med + nmads * mad
  switch(side, lower = lo, higher = hi, both = lo | hi)
}

flag_outliers_mad <- function(df, sample_col = "sample",
                              metrics = c(log1p_total_counts = 5,
                                          log1p_n_genes = 5,
                                          pct_counts_top20 = 5),
                              mt_col = "percent.mt", mt_nmads = 3, mt_min_pct = 8,
                              min_cells_per_sample = 50) {
  df <- as.data.frame(df)
  needed <- c(sample_col, names(metrics), mt_col)
  missing <- setdiff(needed, colnames(df))
  if (length(missing)) stop("Missing columns: ", paste(missing, collapse = ", "))
  flag <- rep(FALSE, nrow(df))
  for (s in unique(df[[sample_col]])) {
    idx <- which(df[[sample_col]] == s)
    if (length(idx) < min_cells_per_sample) {
      message("[qc_utils] sample ", s, " has ", length(idx), " cells; no MAD thresholds applied")
      next
    }
    f <- rep(FALSE, length(idx))
    for (m in names(metrics)) f <- f | mad_outlier(df[idx, m], nmads = metrics[[m]], side = "both")
    if (!is.null(mt_col)) {
      mt <- df[idx, mt_col]
      f <- f | (mad_outlier(mt, nmads = mt_nmads, side = "higher") & !is.na(mt) & mt > mt_min_pct)
    }
    flag[idx] <- f
  }
  flag
}

qc_summary <- function(df, sample_col = "sample", flag_col = "qc_outlier") {
  df <- as.data.frame(df)
  n <- tapply(df[[flag_col]], df[[sample_col]], length)
  k <- tapply(df[[flag_col]], df[[sample_col]], sum)
  data.frame(sample = names(n), n_cells = as.integer(n), n_flagged = as.integer(k),
             n_kept = as.integer(n - k), pct_flagged = round(100 * k / n, 1),
             row.names = NULL)
}

expected_doublet_rate <- function(n_cells, per_1k = 0.008) per_1k * n_cells / 1000

if (sys.nframe() == 0 && identical(Sys.getenv("QC_UTILS_SELFTEST"), "1")) {
  set.seed(0); n <- 2000
  df <- data.frame(sample = sample(c("s1", "s2"), n, TRUE),
                   log1p_total_counts = rnorm(n, 8, 0.3),
                   log1p_n_genes = rnorm(n, 7, 0.3),
                   pct_counts_top20 = rnorm(n, 30, 3),
                   percent.mt = abs(rnorm(n, 3, 1.5)))
  df$percent.mt[1:10] <- 40; df$log1p_total_counts[11:15] <- 4
  f <- flag_outliers_mad(df, "sample")
  stopifnot(all(f[1:15]), sum(f) < 60)
  df$qc_outlier <- f
  print(qc_summary(df))
  cat("qc_utils self-test passed\n")
}
