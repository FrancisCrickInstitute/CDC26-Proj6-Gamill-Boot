# B3 follow-up, step 10: tests for the astrocyte GFAP-high share (one response per unit, so no empirical Bayes).
#   full, half : y = log((GFAP-high + 0.5) / (other astrocytes + 0.5)); OLS y ~ study + condition; two-sided t test.
#                Cross-checks, same design: quasi-binomial GLM on the counts; OLS on the share (percentage points).
#   inter      : OLS y ~ study + level + condition + condition:level, the condition:level coefficient. If a donor
#                contributes a unit to both levels, nlme::lme with a donor random intercept instead.
# Design columns aliased with study are dropped (recorded). Input work/astro_units.tsv.gz (step 3 --set astro).
# Output tables/astro_models.tsv.
args <- commandArgs(trailingOnly = TRUE)
OUT <- if (length(args)) args[1] else
  "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_composition"
u <- read.delim(gzfile(file.path(OUT, "work/astro_units.tsv.gz")), colClasses = "character", na.strings = character(0))
for (k in c("gfap", "oastro", "n_classed")) u[[k]] <- as.numeric(u[[k]])

reduce <- function(X, keep) {
  q <- qr(X); ok <- sort(q$pivot[seq_len(q$rank)])
  list(X = if (keep %in% colnames(X)[ok]) X[, ok, drop = FALSE] else NULL,
       dropped = paste(setdiff(colnames(X), colnames(X)[ok]), collapse = ","))
}
ols <- function(y, X, j) {
  XtXi <- solve(crossprod(X)); b <- XtXi %*% crossprod(X, y)
  df <- nrow(X) - ncol(X); s2 <- sum((y - X %*% b)^2) / df
  k <- which(colnames(X) == j); est <- b[k]; se <- sqrt(XtXi[k, k] * s2); t <- est / se
  c(estimate = est, se = se, t = t, p = 2 * pt(-abs(t), df), df = df)
}

fit_one <- function(d, analysis) {
  d$condition <- factor(d$condition, levels = c("Control", "AD"))
  d$y <- log((d$gfap + 0.5) / (d$oastro + 0.5))
  d$share <- d$gfap / (d$gfap + d$oastro)
  nst <- length(unique(d$study))
  if (sum(d$condition == "AD") < 2 || sum(d$condition == "Control") < 2)
    return(list(status = "fewer than 2 units of a condition"))
  if (analysis == "inter") {
    lv <- sort(unique(d$level)); d$lvl <- factor(d$level, levels = lv)
    form <- if (nst > 1) ~ study + lvl + condition + condition:lvl else ~ lvl + condition + condition:lvl
  } else {
    form <- if (nst > 1) ~ study + condition else ~ condition
  }
  X <- model.matrix(form, data = d); colnames(X) <- make.names(colnames(X))
  coef <- if (analysis == "inter") grep("conditionAD.lvl|lvl.*conditionAD", colnames(X), value = TRUE)[1] else "conditionAD"
  r <- reduce(X, coef)
  if (is.null(r$X)) return(list(status = paste("tested coefficient not estimable; aliased:", r$dropped)))
  X <- r$X
  if (nrow(X) - ncol(X) < 2) return(list(status = "fewer than 2 residual df"))
  out <- list()
  if (analysis == "inter" && any(duplicated(d$donor_id))) {
    suppressPackageStartupMessages(library(nlme))
    dd <- data.frame(y = d$y, X[, -1, drop = FALSE], donor = d$donor_id)
    m <- lme(as.formula(paste("y ~", paste(colnames(X)[-1], collapse = " + "))), random = ~ 1 | donor,
             data = dd, method = "REML")
    tt <- summary(m)$tTable; i <- which(rownames(tt) == coef)
    out$lme_logratio <- c(estimate = tt[i, "Value"], se = tt[i, "Std.Error"], t = tt[i, "t-value"],
                          p = tt[i, "p-value"], df = tt[i, "DF"])
  } else {
    out$ols_logratio <- ols(d$y, X, coef)
  }
  if (analysis != "inter") {
    out$ols_share <- ols(d$share, X, coef)
    gm <- glm(cbind(d$gfap, d$oastro) ~ X - 1, family = quasibinomial())
    s <- summary(gm)$coefficients; i <- which(rownames(s) == paste0("X", coef))
    out$quasibinomial <- c(estimate = s[i, 1], se = s[i, 2], t = s[i, 3], p = s[i, 4], df = gm$df.residual)
  }
  list(status = "ok", res = out, dropped = r$dropped)
}

groups <- unique(u[, c("source", "pool", "variant", "analysis", "flag")])
rows <- list()
for (i in seq_len(nrow(groups))) {
  g <- groups[i, ]
  sub <- u[u$source == g$source & u$pool == g$pool & u$variant == g$variant & u$analysis == g$analysis & u$flag == g$flag, ]
  levs <- if (g$analysis == "half") unique(sub$level) else "(both)"
  for (lv in levs) {
    d <- if (g$analysis == "half") sub[sub$level == lv, ] else sub
    if (g$analysis == "full") lv <- "all"
    r <- tryCatch(fit_one(d, g$analysis), error = function(e) list(status = paste("error:", conditionMessage(e))))
    base <- data.frame(source = g$source, pool = g$pool, variant = g$variant, analysis = g$analysis, flag = g$flag,
                       level = lv, n_ad = sum(d$condition == "AD"), n_ctrl = sum(d$condition == "Control"),
                       n_studies = length(unique(d$study)), status = r$status,
                       aliased_dropped = if (is.null(r$dropped)) "" else r$dropped, stringsAsFactors = FALSE)
    if (r$status == "ok") {
      for (m in names(r$res)) rows[[length(rows) + 1]] <- cbind(base, model = m, as.data.frame(as.list(r$res[[m]])), row.names = NULL)
    } else {
      rows[[length(rows) + 1]] <- cbind(base, model = "", estimate = NA, se = NA, t = NA, p = NA, df = NA)
    }
  }
}
res <- do.call(rbind, rows)
write.table(res, file.path(OUT, "tables/astro_models.tsv"), sep = "\t", quote = FALSE, row.names = FALSE)
cat("fits:", nrow(res), "ok:", sum(res$status == "ok"), "\n")
