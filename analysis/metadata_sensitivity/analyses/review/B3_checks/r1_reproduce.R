# Review of B3, part 1: reproduce B3's limma fits from its units table, check the propeller re-implementation
# against speckle's own functions (sourced verbatim from GitHub), and refit the interactions within study.
.libPaths(c("Rlib", .libPaths()))
suppressPackageStartupMessages({ library(limma) })
source("speckle/getTransformedProps.R"); source("speckle/propeller.ttest.R")
C <- c("glut","gaba","astro","oligo","opc","micro","endo","vasc","tcell","epend")
u <- read.delim(gzfile("in/units.tsv.gz"), colClasses = "character", na.strings = character(0))
for (k in c("n_classed", C)) u[[k]] <- as.numeric(u[[k]])
lr <- read.delim("in/limma_results.tsv")
LN2 <- log(2)
clr <- function(m) { l <- log(m + 0.5); sweep(l, 2, colMeans(l)) }
cnt <- function(d) { m <- t(as.matrix(d[, C])); colnames(m) <- d$unit_id; m }

## 1. Reproduce the full-data CLR fits and compare with limma_results.tsv
cat("== 1. reproduce full-data CLR fits (max abs difference vs limma_results.tsv)\n")
for (src in c("cus_exc","fab_exc","cla_exc","cus_all","fab_all","cla_all")) for (var in c("primary","with_sorted")) {
  d <- u[u$source == src & u$variant == var & u$analysis == "full", ]
  d$condition <- factor(d$condition, levels = c("Control","AD"))
  X <- model.matrix(~ study + condition, d)
  eb <- eBayes(lmFit(clr(cnt(d)), X), robust = TRUE)
  ref <- lr[lr$source == src & lr$variant == var & lr$analysis == "full" & lr$model == "clr", ]
  ref <- ref[match(C, ref$class), ]
  cat(sprintf("%s %-11s est %.1e  p %.1e  n=%d\n", src, var, max(abs(eb$coefficients[, "conditionAD"] - ref$estimate)),
              max(abs(eb$p.value[, "conditionAD"] - ref$p)), nrow(d)))
}

## 2. propeller: speckle's own getTransformedProps + propeller.ttest (cell-means design, contrast) vs B3's re-implementation
cat("\n== 2. speckle functions vs B3 propeller_logit (full data, primary)\n")
for (src in c("cus_exc","cus_all","fab_all","cla_all")) {
  d <- u[u$source == src & u$variant == "primary" & u$analysis == "full", ]
  # expand to one entry per nucleus, as speckle expects
  cl <- unlist(lapply(seq_len(nrow(d)), function(i) rep(C, times = as.numeric(d[i, C]))))
  sm <- unlist(lapply(seq_len(nrow(d)), function(i) rep(d$unit_id[i], d$n_classed[i])))
  pl <- suppressMessages(getTransformedProps(clusters = factor(cl, levels = C), sample = factor(sm, levels = d$unit_id), transform = "logit"))
  grp <- factor(d$condition, levels = c("AD","Control")); st <- factor(d$study)
  des <- model.matrix(~ 0 + grp + st)
  cont <- c(1, -1, rep(0, ncol(des) - 2))
  out <- propeller.ttest(pl, design = des, contrasts = cont, robust = TRUE, trend = FALSE, sort = FALSE)
  ref <- lr[lr$source == src & lr$variant == "primary" & lr$analysis == "full" & lr$model == "propeller_logit", ]
  ref <- ref[match(rownames(out), ref$class), ]
  cat(sprintf("%s: max |t diff| %.2e, max |p diff| %.2e, max |FDR diff| %.2e\n", src,
              max(abs(out$Tstatistic - ref$t)), max(abs(out$P.Value - ref$p)), max(abs(out$FDR - ref$q_bh))))
}

## 3. Interaction: B3's model vs a within-study model
# B3:  ~ study + lvl + condition + condition:lvl   (common AD effect and common flag effect across studies)
# W:   ~ study + study:condition + study:lvl + condition:lvl, on studies holding both levels and both conditions
#      (each study its own AD effect and own flag effect; the interaction comes only from within-study contrasts)
# D:   library-level flags: donor fixed effects instead of duplicateCorrelation: ~ donor + lvl + condition:lvl
fitcoef <- function(Y, X, coef, block = NULL) {
  q <- qr(X); X <- X[, sort(q$pivot[seq_len(q$rank)]), drop = FALSE]
  if (!(coef %in% colnames(X))) return(NULL)
  if (!is.null(block)) { cr <- duplicateCorrelation(Y, X, block = block)$consensus.correlation
    fit <- lmFit(Y, X, block = block, correlation = cr) } else { cr <- NA; fit <- lmFit(Y, X) }
  eb <- eBayes(fit, robust = TRUE); j <- which(colnames(X) == coef)
  data.frame(class = rownames(Y), est = eb$coefficients[, j] / LN2, se = eb$stdev.unscaled[, j] * sqrt(eb$s2.post) / LN2,
             p = eb$p.value[, j], q = p.adjust(eb$p.value[, j], "BH"), df = eb$df.total, corr = cr)
}
res <- list()
todo <- list(c("cus_exc","primary","sex"), c("cus_all","primary","sex"), c("cus_all","primary","chemistry"),
             c("cus_all","primary","region"), c("cus_all","primary","apoe4"), c("cus_all","primary","pmi"),
             c("cus_all","with_sorted","sort"),
             c("fab_all","primary","chemistry"), c("fab_all","primary","region"), c("fab_all","with_sorted","sort"),
             c("cla_all","primary","chemistry"), c("cla_all","primary","region"), c("cla_all","with_sorted","sort"),
             c("fab_all","primary","sex"), c("cla_all","primary","sex"), c("fab_all","primary","apoe4"), c("cla_all","primary","apoe4"),
             c("fab_all","primary","pmi"), c("cla_all","primary","pmi"))
for (t in todo) {
  d <- u[u$source == t[1] & u$variant == t[2] & u$analysis == "inter" & u$flag == t[3], ]
  lv <- sort(unique(d$level)); d$lvl <- factor(d$level, levels = lv)
  d$condition <- factor(d$condition, levels = c("Control","AD"))
  Y <- clr(cnt(d)); coef <- paste0("lvl", lv[2], ":conditionAD")
  blk <- if (any(duplicated(d$donor_id))) d$donor_id else NULL
  b3 <- fitcoef(Y, model.matrix(~ study + lvl + condition + condition:lvl, d), coef, blk)
  both <- names(which(tapply(d$level, d$study, function(x) length(unique(x))) > 1 &
                      tapply(as.character(d$condition), d$study, function(x) length(unique(x))) > 1))
  dw <- d[d$study %in% both, ]; Yw <- Y[, d$study %in% both, drop = FALSE]
  ad <- as.numeric(dw$condition == "AD"); l2 <- as.numeric(dw$lvl == lv[2])
  S <- sapply(both, function(s) as.numeric(dw$study == s))
  Xw <- cbind(S, S * ad, S * l2, AD_x_lvl = ad * l2)
  colnames(Xw) <- c(paste0("st_", both), paste0("stAD_", both), paste0("stLvl_", both), "AD_x_lvl")
  w <- fitcoef(Yw, Xw, "AD_x_lvl", if (any(duplicated(dw$donor_id))) dw$donor_id else NULL)
  out <- data.frame(source = t[1], flag = t[3], class = C, b3_est = b3$est, b3_se = b3$se, b3_q = b3$q, b3_corr = b3$corr[1],
                    w_est = w$est, w_se = w$se, w_p = w$p, w_q = w$q, w_corr = w$corr[1], w_studies = paste(both, collapse = ","),
                    w_n = nrow(dw))
  if (!is.null(blk)) {   # donor fixed effects, within-donor only
    dd <- dw[dw$donor_id %in% dw$donor_id[duplicated(dw$donor_id)], ]
    Yd <- Y[, match(dd$unit_id, colnames(Y)), drop = FALSE]
    D <- sapply(unique(dd$donor_id), function(x) as.numeric(dd$donor_id == x))
    a2 <- as.numeric(dd$condition == "AD"); m2 <- as.numeric(dd$lvl == lv[2])
    Xd <- cbind(D, lvl = m2, AD_x_lvl = a2 * m2)
    dfx <- fitcoef(Yd, Xd, "AD_x_lvl")
    out$d_est <- dfx$est; out$d_se <- dfx$se; out$d_p <- dfx$p; out$d_q <- dfx$q; out$d_ndonors <- length(unique(dd$donor_id))
    out$d_nAD <- length(unique(dd$donor_id[dd$condition == "AD"])); out$d_nCtrl <- length(unique(dd$donor_id[dd$condition == "Control"]))
  }
  res[[length(res) + 1]] <- out
}
library(utils)
R <- do.call(rbind, lapply(res, function(x) { for (k in c("d_est","d_se","d_p","d_q","d_ndonors","d_nAD","d_nCtrl")) if (!k %in% names(x)) x[[k]] <- NA; x }))
write.table(R, "out_interactions.tsv", sep = "\t", quote = FALSE, row.names = FALSE)
cat("\n== 3. interactions: B3 model vs within-study (W) vs within-donor fixed effects (D); log2\n")
op <- options(width = 250)
print(format(R[, c("source","flag","class","b3_est","b3_se","b3_q","b3_corr","w_est","w_se","w_q","w_corr","w_studies","d_est","d_se","d_q","d_nAD","d_nCtrl")], digits = 2), row.names = FALSE)
