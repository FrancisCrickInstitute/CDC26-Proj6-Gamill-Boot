# Calibration of the study-against-rest interaction (flag "study" of 04_de_sensitivity.R), which has no
# permutation null of its own (study labels cannot be permuted within study).
# For each class and each study s: drop s, then draw 100 random "pseudo-studies" from the remaining donors with s's
# numbers of AD and control donors, and test pseudo x AD in ~ study + pseudo + AD + pseudo:AD. The number of genes at
# FDR < 0.05 over the draws is the null for "a random donor group of this size has a different AD effect".
# Usage: Rscript 06_study_null.R --pool exc --out results/exc_studynull --ndraw 100
suppressPackageStartupMessages({
  .libPaths(c(Sys.getenv("R_LIBS_USER"), .libPaths()))
  library(limma); library(edgeR); library(data.table); library(parallel)
})
args <- commandArgs(trailingOnly = TRUE)
opt <- list(pool = "exc", out = NULL, exclude = "", classes = "", ndraw = 100L, seed = 20261113L, ncores = as.integer(Sys.getenv("NCORES", "4")),
            min_cells = 10L, fdr = 0.05)
for (i in seq(1, length(args), by = 2)) {
  k <- sub("^--", "", args[i]); v <- args[i + 1]
  opt[[k]] <- if (is.integer(opt[[k]])) as.integer(v) else v
}
dir.create(opt$out, recursive = TRUE, showWarnings = FALSE)
pb_dir <- file.path("pseudobulk", opt$pool)
grp <- fread(file.path(pb_dir, "pb_groups_class13.tsv"), colClasses = list(character = c("group_id", "sample_id")))
safe <- function(x) gsub("^_|_$", "", gsub("[^A-Za-z0-9]+", "_", x))
# optional: libraries to leave out (B1/orchestrator 14:10: in GSE327289 every AD donor is in the AD-progression
# sequencing batch; 5 of its 7 control donors also have a library in the tauopathy batch -> those 5 libraries are
# dropped so that AD and control are compared within the shared batch; no donor is lost)
if (!is.null(opt$exclude) && nzchar(opt$exclude)) {
  ex <- readLines(opt$exclude)
  cat("excluding", sum(grp$sample_id_harmonised %in% ex), "columns from", length(ex), "libraries listed in", opt$exclude, "\n")
  grp <- grp[!sample_id_harmonised %in% ex]
}

ncond <- function(meta) c(AD = sum(meta$condition == "AD"), Control = sum(meta$condition == "Control"))

# same unit construction, gene filter and fit as 04_de_sensitivity.R
read_class <- function(cl) {
  dt <- fread(cmd = paste("zcat", shQuote(file.path(pb_dir, paste0("pb_class13__", safe(cl), ".tsv.gz")))))
  m <- as.matrix(dt[, -1, with = FALSE]); storage.mode(m) <- "double"; rowsum(m, dt$gene)
}
make_units <- function(m, g) {
  M <- t(rowsum(t(m[, g$group_id, drop = FALSE]), g$donor_id))
  meta <- g[, .(study = study[1], condition = condition[1], n_cells = sum(n_cells)), by = donor_id]
  meta <- meta[match(colnames(M), meta$donor_id)]
  keep <- meta$condition %in% c("AD", "Control") & meta$n_cells >= opt$min_cells
  list(M = M[, keep, drop = FALSE], meta = meta[keep])
}
clean_design <- function(X, coef) {
  X <- X[, colSums(abs(X)) > 0, drop = FALSE]
  if (!coef %in% colnames(X)) return(NULL)
  q <- qr(X)
  if (q$rank < ncol(X)) { keep <- q$pivot[seq_len(q$rank)]; if (!(which(colnames(X) == coef) %in% keep)) return(NULL); X <- X[, sort(keep), drop = FALSE] }
  if (nrow(X) - ncol(X) < 1) return(NULL)
  X
}
study_mask <- function(M, study) { tot <- rowsum(t(M), study); (t(tot) > 0)[, match(study, rownames(tot)), drop = FALSE] * 1 }
nsig_fit <- function(M, X, coef, study) {
  nz <- rowSums(M) > 0
  dge <- normLibSizes(DGEList(M[nz, , drop = FALSE])); v <- voom(dge, X)
  v$E[study_mask(dge$counts, study) == 0] <- NA
  fit <- lmFit(v, X)
  ok <- is.finite(fit$coefficients[, coef]) & is.finite(fit$sigma) & fit$df.residual > 0
  fit <- suppressWarnings(eBayes(fit[ok, ], robust = TRUE))
  sum(p.adjust(fit$p.value[, coef], "BH") < opt$fdr)
}

RNGkind("L'Ecuyer-CMRG")
rows <- list()
classes <- sort(unique(grp$cell_type_label))
if (nzchar(opt$classes)) classes <- classes[safe(classes) %in% strsplit(opt$classes, ",")[[1]]]
for (cl in classes) {
  m <- read_class(cl); g <- grp[cell_type_label == cl]
  U <- make_units(m, g)
  inf <- U$meta[, .(nA = sum(condition == "AD"), nC = sum(condition == "Control")), by = study][nA > 0 & nC > 0, study]
  keep <- U$meta$study %in% inf
  M <- U$M[, keep, drop = FALSE]; meta <- U$meta[keep]
  if (any(ncond(meta) < 3) || length(inf) < 2) next
  ge <- filterByExpr(DGEList(M), group = meta$condition); M <- M[ge, , drop = FALSE]
  for (s in inf) {
    ns <- ncond(meta[study == s])
    ix <- which(meta$study != s); mr <- meta[ix]; Mr <- M[, ix, drop = FALSE]
    iA <- which(mr$condition == "AD"); iC <- which(mr$condition == "Control")
    # the pseudo-study must leave at least 3 AD and 3 control donors outside it
    if (length(iA) - ns[1] < 3 || length(iC) - ns[2] < 3) {
      rows[[length(rows) + 1]] <- data.table(class = cl, study = s, n_AD = ns[1], n_C = ns[2], status = "too few donors outside the study for a pseudo-study of its size")
      next
    }
    res <- unlist(mclapply(seq_len(opt$ndraw), function(d) {
      set.seed(opt$seed + 104729 * d + nchar(s) + nchar(cl))
      pz <- rep(0, nrow(mr)); pz[c(sample(iA, ns[1]), sample(iC, ns[2]))] <- 1
      st <- factor(mr$study); ad <- as.numeric(mr$condition == "AD")
      X <- cbind(if (nlevels(st) > 1) model.matrix(~ st) else matrix(1, nrow(mr), 1, dimnames = list(NULL, "(Intercept)")),
                 pseudo = pz, condAD = ad, pxAD = pz * ad)
      X <- clean_design(X, "pxAD")
      if (is.null(X)) NA_real_ else nsig_fit(Mr, X, "pxAD", mr$study)
    }, mc.cores = opt$ncores))
    rows[[length(rows) + 1]] <- data.table(class = cl, study = s, n_AD = ns[1], n_C = ns[2], n_draws = sum(is.finite(res)),
                                           null_q50 = median(res, na.rm = TRUE), null_q95 = unname(quantile(res, .95, na.rm = TRUE)),
                                           null_max = max(res, na.rm = TRUE), status = "tested", draws = paste(res, collapse = ","))
    cat(cl, s, "null q95", rows[[length(rows)]]$null_q95, "\n")
  }
  fwrite(rbindlist(rows, fill = TRUE), file.path(opt$out, "study_interaction_null.tsv"), sep = "\t")
}
cat("DONE\n")
