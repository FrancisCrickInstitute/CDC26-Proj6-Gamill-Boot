# B3 astrocyte addendum, step 16: three checks asked for after B1's review (analyses/review/B1_structure_review.md).
# Run LOCALLY (base R only) on copies of NEMO's work/astro_units.tsv.gz and work/core_units.tsv.gz.
#   1. leave one study out, both teams
#   2. the donor's oligodendrocyte share (of the six core classes, same team's labels) as a covariate
#   3. the three AD donors whose astrocytes are 98-100% in custom's GFAP-high cluster left out
#      (GSE303823_ADD_5, GSE138852_AD1_AD2, GSE284141_D04; named by B1's review); also 2 and 3 together
# Models as in step 10: OLS on log((GFAP-high + 0.5)/(other + 0.5)); OLS on the share; quasi-binomial GLM.
# Output: tables/astro_checks.tsv, tables/md_astro_checks.md
args <- commandArgs(trailingOnly = TRUE)
OUT <- if (length(args)) args[1] else "."
rd <- function(f) read.delim(gzfile(file.path(OUT, f)), colClasses = "character", na.strings = character(0))
au <- rd("work/astro_units.tsv.gz"); cu <- rd("work/core_units.tsv.gz")
CORE <- c("glut", "gaba", "astro", "oligo", "opc", "micro")
for (k in c("gfap", "oastro")) au[[k]] <- as.numeric(au[[k]])
for (k in CORE) cu[[k]] <- as.numeric(cu[[k]])
WHOLE <- c("GSE303823_ADD_5", "GSE138852_AD1_AD2", "GSE284141_D04")
TEAM <- c(cus_exc = "custom", fab_exc = "fable5.1")

fit <- function(d, oligo = FALSE) {
  d$AD <- as.numeric(d$condition == "AD")
  st <- if (length(unique(d$study)) > 1) "factor(study) + " else ""
  ol <- if (oligo) " + oligo_share" else ""
  d$y <- log((d$gfap + 0.5) / (d$oastro + 0.5)); d$share <- 100 * d$gfap / (d$gfap + d$oastro)
  f1 <- as.formula(paste0("y ~ ", st, "AD", ol)); f2 <- as.formula(paste0("share ~ ", st, "AD", ol))
  f3 <- as.formula(paste0("cbind(gfap, oastro) ~ ", st, "AD", ol))
  a <- summary(lm(f1, d))$coefficients["AD", ]; b <- summary(lm(f2, d))$coefficients["AD", ]
  q <- summary(glm(f3, family = quasibinomial(), data = d))$coefficients["AD", ]
  df <- nrow(d) - length(coef(lm(f1, d)))
  out <- data.frame(n_ad = sum(d$AD), n_ctrl = sum(1 - d$AD),
                    logratio_log2 = a[1] / log(2), logratio_p = a[4],
                    share_pp = b[1], share_lo = b[1] - qt(0.975, df) * b[2], share_hi = b[1] + qt(0.975, df) * b[2], share_p = b[4],
                    quasibinomial_log2 = q[1] / log(2), quasibinomial_p = q[4])
  if (oligo) {
    o <- summary(lm(f2, d))$coefficients["oligo_share", ]
    out$oligo_slope_pp_per_10pct <- o[1] * 10; out$oligo_p <- o[4]
  }
  out
}
rows <- list()
for (src in names(TEAM)) {
  d <- au[au$source == src & au$variant == "primary" & au$analysis == "full", ]
  c6 <- cu[cu$source == src & cu$variant == "primary" & cu$analysis == "full", ]
  c6$oligo_share <- 100 * c6$oligo / rowSums(c6[, CORE])
  d$oligo_share <- c6$oligo_share[match(d$donor_id, c6$donor_id)]
  add <- function(label, dd, oligo = FALSE) rows[[length(rows) + 1]] <<- cbind(team = TEAM[[src]], check = label, fit(dd, oligo), row.names = NULL)
  add("all donors (as in the addendum)", d)
  for (st in c("GSE138852", "GSE243292", "GSE284141", "GSE303823"))
    add(paste("leave out", st), d[d$study != st, ])
  add("+ oligodendrocyte share as covariate", d[!is.na(d$oligo_share), ], TRUE)
  add("without the 3 whole-donor AD donors", d[!d$donor_id %in% WHOLE, ])
  add("without them, + oligodendrocyte share", d[!d$donor_id %in% WHOLE & !is.na(d$oligo_share), ], TRUE)
  cat(src, ": donors without an oligodendrocyte share:", sum(is.na(d$oligo_share)), "; whole-donor donors present:",
      paste(intersect(WHOLE, d$donor_id), collapse = ","), "\n")
}
R <- do.call(rbind, lapply(rows, function(x) { if (!"oligo_slope_pp_per_10pct" %in% names(x)) { x$oligo_slope_pp_per_10pct <- NA; x$oligo_p <- NA }; x }))
dir.create(file.path(OUT, "tables"), showWarnings = FALSE)
write.table(R, file.path(OUT, "tables/astro_checks.tsv"), sep = "\t", quote = FALSE, row.names = FALSE)
fp <- function(p) ifelse(p < 0.001, "<0.001", sprintf("%.3f", p))
sg <- function(x, nd = 1) gsub("-", "−", sprintf(paste0("%+.", nd, "f"), x))
md <- c("| Teams' clusters | Check | AD/control donors | GFAP-high share, AD − control, pp [95% CI], p | Log-ratio, log2, p | Quasi-binomial, log2, p | Oligodendrocyte share: slope per 10 points, p |",
        "|---|---|---|---|---|---|---|")
for (i in seq_len(nrow(R))) {
  r <- R[i, ]
  ol <- if (is.na(r$oligo_p)) "" else paste0(sg(r$oligo_slope_pp_per_10pct), " pp, p=", fp(r$oligo_p))
  md <- c(md, sprintf("| %s | %s | %d/%d | %s [%s, %s], p=%s | %s, p=%s | %s, p=%s | %s |", r$team, r$check, r$n_ad, r$n_ctrl,
                      sg(r$share_pp), sg(r$share_lo), sg(r$share_hi), fp(r$share_p), sg(r$logratio_log2, 2), fp(r$logratio_p),
                      sg(r$quasibinomial_log2, 2), fp(r$quasibinomial_p), ol))
}
writeLines(md, file.path(OUT, "tables/md_astro_checks.md"))
print(R[, c("team", "check", "n_ad", "n_ctrl", "share_pp", "share_p", "logratio_p", "quasibinomial_p", "oligo_slope_pp_per_10pct", "oligo_p")], digits = 3)
