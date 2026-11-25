#!/usr/bin/env Rscript
# Pseudobulk differential expression with edgeR quasi-likelihood (edgeR >= 4.2).
#
# Sum raw counts per sample x cell type, drop small pseudobulks, filter genes per cell
# type, TMM normalise, fit ~ covariates + condition, QL F-test. One result table per cell
# type. See references/07-differential-expression.md.
#
# Input: a SingleCellExperiment (.rds) or Seurat v5 object (.rds) with raw counts, plus
# colData / meta.data columns for sample, cell type and condition.
#
# Command line:
#   Rscript pseudobulk_edger.R object.rds --sample-col sample --group-col cell_type \
#       --condition-col condition --contrast disease control --covariates sex batch \
#       --cell-type all --out de_results
#
# Or source() and call run_pseudobulk_de(sce, ...).
#
# Requirements: edgeR >= 4.2 (Bioconductor >= 3.19; glmQLFit legacy = FALSE), scuttle,
# SingleCellExperiment; Seurat only for .rds Seurat input.

suppressPackageStartupMessages({
  library(SingleCellExperiment); library(scuttle); library(edgeR)
})

to_sce <- function(obj) {
  if (inherits(obj, "SingleCellExperiment")) return(obj)
  if (inherits(obj, "Seurat")) {
    if (!requireNamespace("Seurat", quietly = TRUE)) stop("Seurat needed to read a Seurat object")
    obj <- Seurat::JoinLayers(obj)
    counts <- Seurat::LayerData(obj, assay = "RNA", layer = "counts")
    return(SingleCellExperiment(list(counts = counts), colData = obj@meta.data))
  }
  stop("Unsupported object class: ", class(obj)[1])
}

make_pseudobulk <- function(sce, sample_col, group_col, min_cells = 10, min_counts = 1000) {
  stopifnot(all(c(sample_col, group_col) %in% colnames(colData(sce))))
  if (!all(assay(sce, "counts")[, 1] == round(assay(sce, "counts")[, 1])))
    warning("counts assay does not look like raw integers")
  summed <- aggregateAcrossCells(sce, id = colData(sce)[, c(group_col, sample_col)])
  keep <- summed$ncells >= min_cells & colSums(counts(summed)) >= min_counts
  message("pseudobulks: ", ncol(summed), " total, ", sum(keep), " kept (>= ", min_cells,
          " cells and >= ", min_counts, " counts)")
  summed[, keep]
}

run_pseudobulk_de <- function(summed, cell_type, group_col, condition_col, contrast,
                              covariates = character(0), robust = TRUE, lfc_threshold = 0) {
  cur <- summed[, summed[[group_col]] == cell_type]
  cd <- as.data.frame(colData(cur))
  n_per <- table(factor(cd[[condition_col]], levels = contrast))   # 0 for a missing level
  message("[", cell_type, "] pseudobulks per condition: ",
          paste(names(n_per), n_per, sep = "=", collapse = ", "))
  if (any(n_per < 2))
    stop("[", cell_type, "] fewer than 2 pseudobulks in a group; inference not possible")
  if (any(n_per < 3))
    message("[", cell_type, "] WARNING: < 3 replicates in a group; only large effects detectable")
  cur <- cur[, cd[[condition_col]] %in% contrast]
  cd <- cd[cd[[condition_col]] %in% contrast, , drop = FALSE]
  cd[[condition_col]] <- stats::relevel(factor(cd[[condition_col]]), ref = contrast[2])
  n_cells <- tapply(cd$ncells, cd[[condition_col]], function(v) paste(min(v), median(v), sep = "/"))

  y <- DGEList(counts(cur), samples = cd)
  keep <- filterByExpr(y, group = cd[[condition_col]])   # min.count 10, min.total.count 15
  y <- y[keep, , keep.lib.sizes = FALSE]
  y <- normLibSizes(y)                                     # TMM
  message("[", cell_type, "] genes retained: ", nrow(y))

  for (cv in covariates) {
    if (length(unique(cd[[cv]])) < 2) {
      message("[", cell_type, "] covariate ", cv, " is constant; dropped")
      covariates <- setdiff(covariates, cv)
    }
  }
  f <- stats::as.formula(paste("~", paste(c(covariates, condition_col), collapse = " + ")))
  design <- stats::model.matrix(f, data = cd)
  if (qr(design)$rank < ncol(design))
    stop("[", cell_type, "] design ", deparse(f), " is not of full rank: a covariate is ",
         "confounded with the condition (or with another covariate) and cannot be separated")
  if (ncol(y) - ncol(design) < 1)
    stop("[", cell_type, "] no residual degrees of freedom for design ", deparse(f))
  coef <- paste0(condition_col, contrast[1])
  fit <- glmQLFit(y, design, robust = robust, legacy = FALSE)   # explicit: needs edgeR >= 4.2
  res <- if (lfc_threshold > 0) glmTreat(fit, coef = coef, lfc = lfc_threshold)
         else glmQLFTest(fit, coef = coef)
  tt <- topTags(res, n = Inf)$table                        # glmTreat has no F column
  tt$gene <- rownames(tt)
  tt$cell_type <- cell_type
  tt$design <- deparse(f)
  tt$n_samples_test <- as.integer(n_per[contrast[1]])
  tt$n_samples_ref <- as.integer(n_per[contrast[2]])
  tt$n_cells_min_median_test <- n_cells[[contrast[1]]]
  tt$n_cells_min_median_ref <- n_cells[[contrast[2]]]
  # log-CPM per group for sanity checks
  cpm_mat <- edgeR::cpm(y, log = TRUE)
  for (lvl in contrast)
    tt[[paste0("mean_logCPM_", lvl)]] <- rowMeans(cpm_mat[tt$gene, cd[[condition_col]] == lvl, drop = FALSE])
  cols <- intersect(c("gene", "cell_type", "logFC", "unshrunk.logFC", "logCPM", "F", "PValue", "FDR"),
                    colnames(tt))
  tt[, c(cols, grep("^mean_logCPM_|^n_samples_|^n_cells_|^design$", colnames(tt), value = TRUE))]
}

ambient_flag_genes <- c("^HB[AB]", "^PPBP$", "^PF4$", "^IG[HKL][VCJ]", "^LYZ$", "^MALAT1$",
                        "^MT-", "^RP[SL]\\d", "^XIST$", "^RPS4Y1$", "^DDX3Y$", "^FOS$", "^JUN$", "^HSPA1")

main <- function(args) {
  get <- function(flag, default = NULL, n = 1) {
    i <- match(flag, args); if (is.na(i)) return(default)
    vals <- character(0); j <- i + 1
    while (j <= length(args) && !startsWith(args[j], "--")) { vals <- c(vals, args[j]); j <- j + 1 }
    if (!length(vals)) default else vals
  }
  obj_path <- args[1]
  sample_col <- get("--sample-col", "sample"); group_col <- get("--group-col", "cell_type")
  condition_col <- get("--condition-col", "condition")
  contrast <- get("--contrast"); if (length(contrast) != 2) stop("--contrast TEST REFERENCE required")
  covariates <- get("--covariates", character(0)); cell_types <- get("--cell-type", "all")
  out <- get("--out", "de_results"); min_cells <- as.integer(get("--min-cells", "10"))
  lfc <- as.numeric(get("--lfc", "0"))
  dir.create(out, showWarnings = FALSE, recursive = TRUE)

  sce <- to_sce(readRDS(obj_path))
  summed <- make_pseudobulk(sce, sample_col, group_col, min_cells = min_cells)
  saveRDS(summed, file.path(out, "pseudobulk.rds"))
  if (identical(cell_types, "all")) cell_types <- unique(summed[[group_col]])
  for (ct in cell_types) {
    tt <- tryCatch(run_pseudobulk_de(summed, ct, group_col, condition_col, contrast, covariates,
                                     lfc_threshold = lfc),
                   error = function(e) { message(conditionMessage(e)); NULL })
    if (is.null(tt)) next
    tt$ambient_or_design_flag <- grepl(paste(ambient_flag_genes, collapse = "|"), tt$gene)
    safe <- gsub("[^A-Za-z0-9]+", "_", ct)
    write.csv(tt, file.path(out, sprintf("de_%s_%s_vs_%s.csv", safe, contrast[1], contrast[2])),
              row.names = FALSE)
    message("[", ct, "] DE genes at FDR < 0.05: ", sum(tt$FDR < 0.05),
            " (", sum(tt$FDR < 0.05 & tt$ambient_or_design_flag), " flagged as ambient/sex/stress genes)")
  }
  writeLines(capture.output(sessionInfo()), file.path(out, "sessionInfo.txt"))
}

if (sys.nframe() == 0) main(commandArgs(trailingOnly = TRUE))
