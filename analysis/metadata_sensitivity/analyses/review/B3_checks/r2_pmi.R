# Review of B3, part 2: the PMI interaction under the within-study model; robustness; multiplicity across flags.
.libPaths(c("Rlib", .libPaths()))
suppressPackageStartupMessages({ library(limma) })
C <- c("glut","gaba","astro","oligo","opc","micro","endo","vasc","tcell","epend")
LN2 <- log(2)
u <- read.delim(gzfile("in/units.tsv.gz"), colClasses = "character", na.strings = character(0))
for (k in c("n_classed", C)) u[[k]] <- as.numeric(u[[k]])
df <- read.delim("in/b1/donor_flags.tsv", colClasses = "character", na.strings = character(0))
clr <- function(m) { l <- log(m + 0.5); sweep(l, 2, colMeans(l)) }
cnt <- function(d) { m <- t(as.matrix(d[, C])); colnames(m) <- d$unit_id; m }
fit <- function(Y, X, coef) {
  q <- qr(X); X <- X[, sort(q$pivot[seq_len(q$rank)]), drop = FALSE]
  eb <- eBayes(lmFit(Y, X), robust = TRUE); j <- which(colnames(X) == coef)
  data.frame(class = rownames(Y), est = eb$coefficients[, j] / LN2, se = eb$stdev.unscaled[, j] * sqrt(eb$s2.post) / LN2,
             p = eb$p.value[, j], q = p.adjust(eb$p.value[, j], "BH"))
}
op <- options(width = 220)
for (src in c("cus_all","fab_all","cla_all")) {
  d <- u[u$source == src & u$variant == "primary" & u$analysis == "inter" & u$flag == "pmi", ]
  d$pmi_h <- as.numeric(df$pmi_h[match(d$donor_id, df$donor_id)])
  if (src == "cus_all") { cat("PMI flag by study x condition (units):\n"); print(table(d$study, paste(d$condition, d$level)))
    cat("PMI hours by study x condition:\n"); print(aggregate(pmi_h ~ study + condition, d, function(x) round(c(min = min(x), med = median(x), max = max(x)), 1))) }
  Y <- clr(cnt(d)); ad <- as.numeric(d$condition == "AD"); lo <- as.numeric(d$level == "lt_median")
  S <- sapply(sort(unique(d$study)), function(s) as.numeric(d$study == s))
  # B3: common AD and common PMI effects;  W2: study-specific AD effect, common PMI effect;  W: both study-specific
  b3 <- fit(Y, cbind(S, AD = ad, LO = lo, ADxLO = ad * lo), "ADxLO")
  w2 <- fit(Y, cbind(S, S * ad, LO = lo, ADxLO = ad * lo), "ADxLO")
  w  <- fit(Y, cbind(S, S * ad, S * lo, ADxLO = ad * lo), "ADxLO")
  # continuous PMI (log hours, centred within study), study-specific AD and PMI slopes, common AD x PMI slope (per doubling)
  lp <- log2(d$pmi_h); lpc <- lp - ave(lp, d$study)
  wc <- fit(Y, cbind(S, S * ad, S * lpc, ADxPMI = ad * lpc), "ADxPMI")
  # GSE263468 only
  g <- d$study == "GSE263468"
  w63 <- fit(Y[, g], cbind(1, AD = ad[g], LO = lo[g], ADxLO = ad[g] * lo[g]), "ADxLO")
  w84 <- tryCatch(fit(Y[, !g], cbind(1, AD = ad[!g], LO = lo[!g], ADxLO = ad[!g] * lo[!g]), "ADxLO"), error = function(e) NULL)
  cat(sprintf("\n== %s (n = %d units)\n", src, nrow(d)))
  out <- data.frame(class = C, B3 = sprintf("%+.2f (q %.3f)", b3$est, b3$q), W2 = sprintf("%+.2f (q %.3f)", w2$est, w2$q),
                    W = sprintf("%+.2f (%.2f) q %.3f", w$est, w$se, w$q), cont_per_doubling = sprintf("%+.2f q %.3f", wc$est, wc$q),
                    GSE263468_only = sprintf("%+.2f q %.3f", w63$est, w63$q),
                    GSE284141_only = if (is.null(w84)) "–" else sprintf("%+.2f q %.3f", w84$est, w84$q))
  print(out, row.names = FALSE)
  # leave one donor out, W model, oligo and micro
  loo <- t(sapply(seq_len(nrow(d)), function(i) { r <- fit(Y[, -i], cbind(S, S * ad, S * lo, ADxLO = ad * lo)[-i, ], "ADxLO"); c(r$est[r$class == "oligo"], r$q[r$class == "oligo"], r$est[r$class == "micro"], r$q[r$class == "micro"]) }))
  cat(sprintf("LOO (W): oligo est %.2f..%.2f, max q %.3f; micro est %.2f..%.2f, max q %.3f\n", min(loo[, 1]), max(loo[, 1]), max(loo[, 2]), min(loo[, 3]), max(loo[, 3]), max(loo[, 4])))
}

## multiplicity: BH over every flag x class of the ALL pool (6 flags x 10 classes), within-study model, per labelling
ir <- read.delim("out_interactions.tsv")
cat("\n== BH across all 60 flag x class interaction tests of ALL (within-study model W), per labelling\n")
for (src in c("cus_all","fab_all","cla_all")) {
  x <- ir[ir$source == src & ir$flag %in% c("sex","chemistry","region","apoe4","pmi","sort"), ]
  x$q_all <- p.adjust(x$w_p, "BH")
  x <- x[order(x$w_p), ][1:4, c("flag","class","w_est","w_p","w_q","q_all")]
  cat(src, "\n"); print(format(x, digits = 3), row.names = FALSE)
}
