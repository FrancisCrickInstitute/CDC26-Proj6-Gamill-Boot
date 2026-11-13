# B3 step 4: the moderated tests, with limma, on the units of step 3.
#
# For every source (team labelling) x pool x variant:
#   full, half : log-ratio regression. Response = CLR of (counts + 0.5) per unit (log of each class over the
#                geometric mean of all classes). Design ~ study + condition (Control is the reference), so the
#                coefficient conditionAD is the study-adjusted change in log-ratio, AD minus control.
#                limma lmFit + eBayes(robust = TRUE) moderates the residual variances across the classes.
#                Cross-check with propeller (logit of (counts + 0.5) / (total + 0.5 K), same design), the method of
#                Phipson et al. 2022, re-implemented from speckle's getTransformedProps and propeller.ttest.
#   inter      : the direct test of whether a flag matters. Design ~ study + level + condition + condition:level;
#                the coefficient condition:level is tested. Where a donor contributes a unit to both levels
#                (library-level flags), the two units are a block: duplicateCorrelation, then lmFit with
#                block and correlation. Columns aliased with study (a level that is constant within every
#                study) are dropped and reported.
# Writes tables/limma_results.tsv (one row per fit x class) and tables/limma_fits.tsv (one row per fit).
suppressPackageStartupMessages({
  .libPaths(c(Sys.getenv("R_LIBS_USER"), .libPaths()))
  library(limma)
})
args <- commandArgs(trailingOnly = TRUE)
OUT <- if (length(args)) args[1] else
  "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_composition"
CLASS_IDS <- c("glut", "gaba", "astro", "oligo", "opc", "micro", "endo", "vasc", "tcell", "epend")
u <- read.delim(gzfile(file.path(OUT, "work/units.tsv.gz")), colClasses = "character", na.strings = character(0))
for (k in c("n_classed", CLASS_IDS)) u[[k]] <- as.numeric(u[[k]])

clr <- function(m) {          # m: classes x units counts
  l <- log(m + 0.5)
  sweep(l, 2, colMeans(l))
}
logit_props <- function(m) {  # speckle::getTransformedProps(transform = "logit")
  p <- sweep(m + 0.5, 2, colSums(m + 0.5), "/")
  log(p / (1 - p))
}
drop_aliased <- function(X, keep) {
  q <- qr(X)
  ok <- sort(q$pivot[seq_len(q$rank)])
  dropped <- setdiff(colnames(X), colnames(X)[ok])
  if (!(keep %in% colnames(X)[ok])) return(list(X = NULL, dropped = dropped))
  list(X = X[, ok, drop = FALSE], dropped = dropped)
}

fit_one <- function(d, analysis) {
  cnt <- t(as.matrix(d[, CLASS_IDS]))
  colnames(cnt) <- d$unit_id
  d$condition <- factor(d$condition, levels = c("Control", "AD"))
  nst <- length(unique(d$study))
  if (analysis == "inter") {
    lv <- sort(unique(d$level))
    d$lvl <- factor(d$level, levels = lv)
    form <- if (nst > 1) ~ study + lvl + condition + condition:lvl else ~ lvl + condition + condition:lvl
    coef <- paste0("conditionAD:lvl", lv[2])
  } else {
    form <- if (nst > 1) ~ study + condition else ~ condition
    coef <- "conditionAD"
  }
  X <- model.matrix(form, data = d)
  colnames(X) <- make.names(colnames(X))
  coef <- make.names(coef)
  if (!(coef %in% colnames(X))) {
    alt <- grep("^conditionAD.lvl|^lvl.*conditionAD", colnames(X), value = TRUE)
    coef <- alt[1]
  }
  if (sum(d$condition == "AD") < 2 || sum(d$condition == "Control") < 2)
    return(list(status = "fewer than 2 units of a condition"))
  da <- drop_aliased(X, coef)
  if (is.null(da$X)) return(list(status = paste("tested coefficient not estimable; aliased:", paste(da$dropped, collapse = ","))))
  X <- da$X
  if (nrow(X) - ncol(X) < 2) return(list(status = "fewer than 2 residual df"))
  res <- list()
  ys <- list(clr = clr(cnt))
  if (analysis != "inter") ys$propeller_logit <- logit_props(cnt)
  block <- NULL; corr <- NA
  if (analysis == "inter" && any(duplicated(d$donor_id))) block <- d$donor_id
  for (nm in names(ys)) {
    Y <- ys[[nm]]
    if (!is.null(block)) {
      dc <- duplicateCorrelation(Y, X, block = block)
      corr <- dc$consensus.correlation
      fit <- lmFit(Y, X, block = block, correlation = corr)
    } else {
      fit <- lmFit(Y, X)
    }
    eb <- eBayes(fit, robust = TRUE)
    j <- which(colnames(X) == coef)
    res[[nm]] <- data.frame(class = rownames(Y), model = nm, coef_name = coef,
                            estimate = eb$coefficients[, j],
                            se = eb$stdev.unscaled[, j] * sqrt(eb$s2.post),
                            t = eb$t[, j], p = eb$p.value[, j], df_total = eb$df.total,
                            q_bh = p.adjust(eb$p.value[, j], "BH"), stringsAsFactors = FALSE)
  }
  list(status = "ok", res = do.call(rbind, res), dropped = paste(da$dropped, collapse = ","),
       block = !is.null(block), corr = corr, n_units = nrow(d),
       n_ad = sum(d$condition == "AD"), n_ctrl = sum(d$condition == "Control"), n_studies = nst,
       df_resid = nrow(X) - ncol(X))
}

groups <- unique(u[, c("source", "pool", "variant", "analysis", "flag")])
rows <- list(); fits <- list()
for (i in seq_len(nrow(groups))) {
  g <- groups[i, ]
  sub <- u[u$source == g$source & u$pool == g$pool & u$variant == g$variant & u$analysis == g$analysis &
           u$flag == g$flag, ]
  levs <- if (g$analysis == "half") unique(sub$level) else "(both)"
  for (lv in levs) {
    d <- if (g$analysis == "half") sub[sub$level == lv, ] else sub
    if (g$analysis == "full") lv <- "all"
    r <- tryCatch(fit_one(d, g$analysis), error = function(e) list(status = paste("error:", conditionMessage(e))))
    key <- data.frame(source = g$source, pool = g$pool, variant = g$variant, analysis = g$analysis, flag = g$flag,
                      level = lv, stringsAsFactors = FALSE)
    fits[[length(fits) + 1]] <- cbind(key, status = r$status,
      n_units = if (is.null(r$n_units)) nrow(d) else r$n_units,
      n_ad = sum(d$condition == "AD"), n_ctrl = sum(d$condition == "Control"),
      n_studies = length(unique(d$study)), df_resid = if (is.null(r$df_resid)) NA else r$df_resid,
      aliased_dropped = if (is.null(r$dropped)) "" else r$dropped,
      blocked_by_donor = if (is.null(r$block)) NA else r$block,
      within_donor_corr = if (is.null(r$corr)) NA else r$corr)
    if (r$status == "ok") rows[[length(rows) + 1]] <- cbind(key, r$res, row.names = NULL)
  }
}
dir.create(file.path(OUT, "tables"), showWarnings = FALSE)
write.table(do.call(rbind, rows), file.path(OUT, "tables/limma_results.tsv"), sep = "\t", quote = FALSE, row.names = FALSE)
write.table(do.call(rbind, fits), file.path(OUT, "tables/limma_fits.tsv"), sep = "\t", quote = FALSE, row.names = FALSE)
cat("limma", as.character(packageVersion("limma")), "fits:", length(fits), "ok:", length(rows), "\n")
