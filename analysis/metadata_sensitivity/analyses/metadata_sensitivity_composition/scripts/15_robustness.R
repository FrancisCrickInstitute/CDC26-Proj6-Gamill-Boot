# B3 review corrections, step 15: leave-one-donor-out for every interaction with q < 0.05 within its flag
# (the "matters" and "candidate" rows of the revised rule), refitting step 12's model each time; plus the
# data each such result rests on. Output: tables/corr_robustness.tsv, tables/corr_robustness_data.tsv
suppressPackageStartupMessages({ .libPaths(c(Sys.getenv("R_LIBS_USER"), .libPaths())); library(limma) })
args <- commandArgs(trailingOnly = TRUE)
OUT <- if (length(args)) args[1] else
  "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_composition"
MINC <- if (length(args) >= 2) as.numeric(args[2]) else 0   # post hoc study-level minimum count, as in step 12
SUF <- if (MINC > 0) paste0("_studymin", MINC) else ""
CORE <- c("glut", "gaba", "astro", "oligo", "opc", "micro")
cu <- read.delim(gzfile(file.path(OUT, "work/core_units.tsv.gz")), colClasses = "character", na.strings = character(0))
for (k in c("n_classed", CORE)) cu[[k]] <- as.numeric(cu[[k]])
don <- read.delim(file.path(OUT, "work/b1/donor_flags.tsv"), colClasses = "character", na.strings = character(0))
ir <- read.delim(file.path(OUT, paste0("tables/corr_interactions", SUF, ".tsv")), na.strings = c("", "NA"))
hits <- ir[!is.na(ir$q_within) & ir$q_within < 0.05 & ir$separable %in% TRUE, ]
clr <- function(m) { l <- log(m + 0.5); z <- sweep(l, 2, colMeans(l)); mk <- attr(m, "mask"); if (!is.null(mk)) z[mk] <- NA; z }
MEDTAB <- NULL
if (MINC > 0) {
  fu <- cu[cu$variant == "primary" & cu$analysis == "full", ]
  MEDTAB <- t(sapply(split(fu[, CORE], paste(fu$source, fu$pool, fu$study)), function(x) apply(x, 2, median)))
}
cntm <- function(d, cls = CORE) {
  m <- t(as.matrix(d[, cls])); colnames(m) <- d$unit_id
  if (!is.null(MEDTAB) && all(c("source", "pool", "study") %in% names(d))) {
    key <- paste(d$source, d$pool, d$study)
    attr(m, "mask") <- t(MEDTAB[key, cls, drop = FALSE] < MINC)
  }
  m
}
sdum <- function(st) { lv <- sort(unique(st)); S <- sapply(lv, function(s) as.numeric(st == s)); if (is.null(dim(S))) S <- matrix(S, ncol = 1); colnames(S) <- paste0("st_", lv); S }
fitq <- function(Y, X, coef, block = NULL) {
  q <- qr(X); X <- X[, sort(q$pivot[seq_len(q$rank)]), drop = FALSE]
  if (!(coef %in% colnames(X)) || nrow(X) - ncol(X) < 2) return(NULL)
  if (!is.null(block) && any(duplicated(block))) {
    cr <- duplicateCorrelation(Y, X, block = block)$consensus.correlation; fit <- lmFit(Y, X, block = block, correlation = cr)
  } else fit <- lmFit(Y, X)
  eb <- eBayes(fit, robust = TRUE); j <- which(colnames(X) == coef)
  data.frame(cls = rownames(Y), est = eb$coefficients[, j] / log(2), p = eb$p.value[, j], q = p.adjust(eb$p.value[, j], "BH"))
}
LEV <- list(sex = c("female", "male"), apoe4 = c("no_e4", "e4_carrier"), chemistry = c("10x_v3", "other"), region = c("frontal", "other"))
build <- function(src, pool, flag) {   # returns data, design builder and coefficient name, as in step 12
  full <- cu[cu$source == src & cu$pool == pool & cu$variant == "primary" & cu$analysis == "full", ]
  if (startsWith(flag, "study:")) {
    st <- sub("study:", "", flag)
    list(d = full, X = function(d) { ad <- as.numeric(d$condition == "AD"); cbind(sdum(d$study), AD = ad, ADxS = ad * as.numeric(d$study == st)) },
         coef = "ADxS", block = FALSE)
  } else if (grepl("_continuous", flag)) {
    v <- sub("_continuous", "", flag)
    x <- as.numeric(don[[if (v == "age") "age" else "pmi_h"]][match(full$donor_id, don$donor_id)])
    full$x <- if (v == "age") x / 10 else log2(x)
    studies <- strsplit(ir$studies[ir$source == src & ir$pool == pool & ir$flag == flag][1], ",")[[1]]
    d <- full[!is.na(full$x) & full$study %in% studies, ]
    list(d = d, X = function(d) { xc <- d$x - ave(d$x, d$study); ad <- as.numeric(d$condition == "AD"); S <- sdum(d$study)
      X <- cbind(S, S * ad, S * xc, ADxX = ad * xc); colnames(X) <- c(colnames(S), paste0(colnames(S), ":AD"), paste0(colnames(S), ":X"), "ADxX"); X },
      coef = "ADxX", block = FALSE)
  } else {
    d <- cu[cu$source == src & cu$pool == pool & cu$variant == "primary" & cu$analysis == "inter" & cu$flag == flag, ]
    studies <- strsplit(ir$studies[ir$source == src & ir$pool == pool & ir$flag == flag][1], ",")[[1]]
    d <- d[d$study %in% studies & d$level %in% LEV[[flag]], ]
    list(d = d, X = function(d) { ad <- as.numeric(d$condition == "AD"); lv <- as.numeric(d$level == LEV[[flag]][2]); S <- sdum(d$study)
      X <- cbind(S, S * ad, S * lv, ADxL = ad * lv); colnames(X) <- c(colnames(S), paste0(colnames(S), ":AD"), paste0(colnames(S), ":L"), "ADxL"); X },
      coef = "ADxL", block = TRUE)
  }
}
rows <- list(); drows <- list()
for (i in seq_len(nrow(hits))) {
  h <- hits[i, ]; b <- build(h$source, h$pool, h$flag); d <- b$d
  # which donors can move the estimate: those in the studies that inform it
  inf_st <- if (startsWith(h$flag, "study:")) unique(d$study) else unique(d$study)
  donors <- unique(d$donor_id[d$study %in% inf_st])
  ests <- c(); qs <- c(); ps <- c()
  for (dn in donors) {
    dd <- d[d$donor_id != dn, ]
    r <- tryCatch(fitq(clr(cntm(dd)), b$X(dd), b$coef, if (b$block) dd$donor_id else NULL), error = function(e) NULL)
    if (is.null(r)) next
    ests <- c(ests, r$est[r$cls == h$cls]); qs <- c(qs, r$q[r$cls == h$cls]); ps <- c(ps, r$p[r$cls == h$cls])
  }
  rows[[i]] <- data.frame(source = h$source, pool = h$pool, flag = h$flag, cls = h$cls, estimate_log2 = h$estimate / log(2),
                          q_within = h$q_within, q_pool = h$q_pool, n_loo = length(ests), loo_est_min = min(ests), loo_est_max = max(ests),
                          loo_q_within_max = max(qs), loo_share_q_lt_005 = mean(qs < 0.05), loo_p_max = max(ps))
  if (grepl("_continuous", h$flag)) {
    dd <- d[, c("donor_id", "study", "condition", "x", CORE)]; dd$flag <- h$flag; dd$source <- h$source; dd$pool <- h$pool
    drows[[length(drows) + 1]] <- dd
  } else if (startsWith(h$flag, "study:")) {
    st <- sub("study:", "", h$flag); dd <- d[d$study == st, c("donor_id", "study", "condition", CORE)]
    dd$x <- NA; dd$flag <- h$flag; dd$source <- h$source; dd$pool <- h$pool; drows[[length(drows) + 1]] <- dd[, c("donor_id", "study", "condition", "x", CORE, "flag", "source", "pool")]
  }
}
write.table(do.call(rbind, rows), file.path(OUT, paste0("tables/corr_robustness", SUF, ".tsv")), sep = "\t", quote = FALSE, row.names = FALSE)
if (length(drows)) write.table(do.call(rbind, lapply(drows, function(x) x[, c("source", "pool", "flag", "donor_id", "study", "condition", "x", CORE)])),
                               file.path(OUT, paste0("tables/corr_robustness_data", SUF, ".tsv")), sep = "\t", quote = FALSE, row.names = FALSE)
cat("hits:", nrow(hits), "\n"); print(do.call(rbind, rows), digits = 3)
