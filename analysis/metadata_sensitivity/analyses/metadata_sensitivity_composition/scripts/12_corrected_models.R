# B3 review corrections, step 12: the corrected models (rules fixed in actions_reasons_log.txt at 13:50Z).
# Log-ratio basis: the six core classes (glut, gaba, astro, oligo, opc, micro). All effects in natural log here;
# step 14 converts to log2. Intervals: limma moderated t (est +/- qt(0.975, df.total) * se), or OLS t.
# Inputs : work/core_units.tsv.gz (step 3 --set core), work/units.tsv.gz (broad), work/b1/donor_flags.tsv,
#          work/g63_libgroups.tsv.gz (step 13), work/astro_units.tsv.gz (step 3 --set astro)
# Outputs: tables/corr_full.tsv, corr_halves.tsv, corr_interactions.tsv, corr_labelling.tsv, corr_meta.tsv,
#          corr_gse327289.tsv, corr_g63_sensitivity.tsv, astro_within_study.tsv
suppressPackageStartupMessages({ .libPaths(c(Sys.getenv("R_LIBS_USER"), .libPaths())); library(limma) })
args <- commandArgs(trailingOnly = TRUE)
OUT <- if (length(args)) args[1] else
  "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_composition"
# optional second argument (post hoc, after the review's follow-up, 14:50Z): a class is used in a study only if its
# MEDIAN count per unit in that study (primary full units of that labelling and pool) is at least N; otherwise that
# class is missing for every unit of the study (the CLR is still computed over all six classes). A per-unit rule was
# tried first and rejected: it drops units because the outcome class is rare in them (selection on the outcome).
# Outputs carry the suffix _studymin<N>. Without the argument, version 2 exactly.
MINC <- if (length(args) >= 2) as.numeric(args[2]) else 0
SUF <- if (MINC > 0) paste0("_studymin", MINC) else ""
CORE <- c("glut", "gaba", "astro", "oligo", "opc", "micro")
ALLC <- c(CORE, "endo", "vasc", "tcell", "epend")
rd <- function(f, num) { x <- read.delim(gzfile(file.path(OUT, f)), colClasses = "character", na.strings = character(0))
  for (k in intersect(num, names(x))) x[[k]] <- as.numeric(x[[k]]); x }
cu <- rd("work/core_units.tsv.gz", c("n_classed", CORE))
bu <- rd("work/units.tsv.gz", c("n_classed", ALLC))
au <- rd("work/astro_units.tsv.gz", c("n_classed", "gfap", "oastro"))
gl <- rd("work/g63_libgroups.tsv.gz", c("n_classed", CORE))
don <- read.delim(file.path(OUT, "work/b1/donor_flags.tsv"), colClasses = "character", na.strings = character(0))
MIN <- 3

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
logitp <- function(m) { p <- sweep(m + 0.5, 2, colSums(m + 0.5), "/"); log(p / (1 - p)) }
reduce <- function(X, keep) { q <- qr(X); ok <- sort(q$pivot[seq_len(q$rank)])
  if (!(keep %in% colnames(X)[ok])) return(NULL); X[, ok, drop = FALSE] }
ebfit <- function(Y, X, coef, block = NULL) {
  X <- reduce(X, coef); if (is.null(X) || nrow(X) - ncol(X) < 2) return(NULL)
  corr <- NA
  if (!is.null(block) && any(duplicated(block))) {
    corr <- duplicateCorrelation(Y, X, block = block)$consensus.correlation
    fit <- lmFit(Y, X, block = block, correlation = corr)
  } else fit <- lmFit(Y, X)
  eb <- eBayes(fit, robust = TRUE); j <- which(colnames(X) == coef)
  se <- eb$stdev.unscaled[, j] * sqrt(eb$s2.post); df <- eb$df.total
  data.frame(cls = rownames(Y), estimate = eb$coefficients[, j], se = se, t = eb$t[, j], p = eb$p.value[, j], df = df,
             ci_lo = eb$coefficients[, j] - qt(0.975, df) * se, ci_hi = eb$coefficients[, j] + qt(0.975, df) * se,
             q_within = p.adjust(eb$p.value[, j], "BH"),
             mde_05 = (qt(0.975, df) + qt(0.8, df)) * se,
             mde_bh = (qt(1 - 0.05 / (2 * nrow(Y)), df) + qt(0.8, df)) * se,
             within_donor_corr = corr, n_units = nrow(X), stringsAsFactors = FALSE)
}
olsfit <- function(y, X, coef) {
  X <- reduce(X, coef); if (is.null(X) || nrow(X) - ncol(X) < 2) return(NULL)
  XtXi <- solve(crossprod(X)); b <- XtXi %*% crossprod(X, y); df <- nrow(X) - ncol(X)
  s2 <- sum((y - X %*% b)^2) / df; k <- which(colnames(X) == coef); se <- sqrt(XtXi[k, k] * s2)
  data.frame(estimate = b[k], se = se, t = b[k] / se, p = 2 * pt(-abs(b[k] / se), df), df = df,
             ci_lo = b[k] - qt(0.975, df) * se, ci_hi = b[k] + qt(0.975, df) * se,
             mde_05 = (qt(0.975, df) + qt(0.8, df)) * se, n_units = nrow(X))
}
sdum <- function(st) { lv <- sort(unique(st)); S <- sapply(lv, function(s) as.numeric(st == s)); if (is.null(dim(S))) S <- matrix(S, ncol = 1); colnames(S) <- paste0("st_", lv); S }
base_design <- function(d) { ad <- as.numeric(d$condition == "AD"); S <- sdum(d$study); cbind(S, AD = ad) }

# ---------------------------------------------------------------- A. full data, primary, core basis
full_rows <- list()
for (key in unique(paste(cu$source, cu$pool))) {
  d <- cu[paste(cu$source, cu$pool) == key & cu$variant == "primary" & cu$analysis == "full", ]
  X <- base_design(d)
  for (mdl in c("clr", "propeller_logit")) {
    Y <- if (mdl == "clr") clr(cntm(d)) else logitp(cntm(d))
    r <- ebfit(Y, X, "AD"); r$model <- mdl; r$source <- d$source[1]; r$pool <- d$pool[1]
    r$n_ad <- sum(d$condition == "AD"); r$n_ctrl <- sum(d$condition == "Control")
    full_rows[[length(full_rows) + 1]] <- r
  }
}
write.table(do.call(rbind, full_rows), file.path(OUT, paste0("tables/corr_full", SUF, ".tsv")), sep = "\t", quote = FALSE, row.names = FALSE)

# ---------------------------------------------------------------- B. halves (description), core basis
half_rows <- list()
h <- cu[cu$analysis == "half" & cu$variant == "primary", ]
for (key in unique(paste(h$source, h$pool, h$flag, h$level))) {
  d <- h[paste(h$source, h$pool, h$flag, h$level) == key, ]
  if (sum(d$condition == "AD") < 2 || sum(d$condition == "Control") < 2) next
  r <- ebfit(clr(cntm(d)), base_design(d), "AD"); if (is.null(r)) next
  r$source <- d$source[1]; r$pool <- d$pool[1]; r$flag <- d$flag[1]; r$level <- d$level[1]
  r$n_ad <- sum(d$condition == "AD"); r$n_ctrl <- sum(d$condition == "Control")
  half_rows[[length(half_rows) + 1]] <- r
}
write.table(do.call(rbind, half_rows), file.path(OUT, paste0("tables/corr_halves", SUF, ".tsv")), sep = "\t", quote = FALSE, row.names = FALSE)

# ---------------------------------------------------------------- C. interactions
LEV <- list(sex = c("female", "male"), apoe4 = c("no_e4", "e4_carrier"), chemistry = c("10x_v3", "other"),
            region = c("frontal", "other"), age = c("lt_median", "ge_median"), pmi = c("lt_median", "ge_median"))
within_study <- function(d, l1, l2) {
  d <- d[d$level %in% c(l1, l2), ]
  cells <- table(d$study, paste(d$condition, d$level))
  need <- c(paste("AD", l1), paste("AD", l2), paste("Control", l1), paste("Control", l2))
  ok <- rownames(cells)[apply(cells[, intersect(need, colnames(cells)), drop = FALSE] > 0, 1, all) &
                        all(need %in% colnames(cells))]
  dw <- d[d$study %in% ok, ]
  cnt4 <- sapply(need, function(z) sum(paste(dw$condition, dw$level) == z))
  list(d = dw, studies = ok, cnt4 = cnt4, separable = length(ok) > 0 && all(cnt4 >= MIN))
}
int_rows <- list()
add_int <- function(r, meta) { if (is.null(r)) return(); for (k in names(meta)) r[[k]] <- meta[[k]]; int_rows[[length(int_rows) + 1]] <<- r }
for (key in unique(paste(cu$source, cu$pool))) {
  src <- strsplit(key, " ")[[1]][1]; pool <- strsplit(key, " ")[[1]][2]
  full <- cu[cu$source == src & cu$pool == pool & cu$variant == "primary" & cu$analysis == "full", ]
  # categorical flags, within study
  for (flag in c("sex", "apoe4", "chemistry", "region")) {
    d <- cu[cu$source == src & cu$pool == pool & cu$variant == "primary" & cu$analysis == "inter" & cu$flag == flag, ]
    l1 <- LEV[[flag]][1]; l2 <- LEV[[flag]][2]
    ws <- within_study(d, l1, l2)
    meta <- list(source = src, pool = pool, flag = flag, model = "within-study", contrast = paste0("AD effect at ", l2, " minus at ", l1),
                 studies = paste(ws$studies, collapse = ","), cells = paste(names(ws$cnt4), ws$cnt4, sep = "=", collapse = "; "),
                 separable = ws$separable)
    if (!length(ws$studies)) { int_rows[[length(int_rows) + 1]] <- data.frame(cls = CORE, meta, stringsAsFactors = FALSE); next }
    dw <- ws$d; ad <- as.numeric(dw$condition == "AD"); lv <- as.numeric(dw$level == l2); S <- sdum(dw$study)
    X <- cbind(S, S * ad, S * lv, ADxL = ad * lv)
    colnames(X) <- c(colnames(S), paste0(colnames(S), ":AD"), paste0(colnames(S), ":L"), "ADxL")
    r <- ebfit(clr(cntm(dw)), X, "ADxL", block = dw$donor_id)
    if (is.null(r)) r <- data.frame(cls = CORE)
    add_int(r, meta)
  }
  # age and PMI, continuous, centred within study
  for (flag in c("age", "pmi")) {
    d <- full
    x <- as.numeric(don[[if (flag == "age") "age" else "pmi_h"]][match(d$donor_id, don$donor_id)])
    x <- if (flag == "age") x / 10 else log2(x)
    keep <- !is.na(x) & is.finite(x)
    d <- d[keep, ]; x <- x[keep]
    okst <- names(which(tapply(seq_len(nrow(d)), d$study, function(i)
      sum(d$condition[i] == "AD") >= MIN && sum(d$condition[i] == "Control") >= MIN && sd(x[i]) > 0)))
    sel <- d$study %in% okst; d <- d[sel, ]; x <- x[sel]
    meta <- list(source = src, pool = pool, flag = paste0(flag, "_continuous"), model = "within-study, continuous",
                 contrast = if (flag == "age") "change in AD effect per 10 years of age" else "change in AD effect per doubling of PMI",
                 studies = paste(okst, collapse = ","), cells = sprintf("AD=%d; Control=%d", sum(d$condition == "AD"), sum(d$condition == "Control")),
                 separable = length(okst) > 0)
    if (!length(okst)) { int_rows[[length(int_rows) + 1]] <- data.frame(cls = CORE, meta, stringsAsFactors = FALSE); next }
    xc <- x - ave(x, d$study); ad <- as.numeric(d$condition == "AD"); S <- sdum(d$study)
    X <- cbind(S, S * ad, S * xc, ADxX = ad * xc)
    colnames(X) <- c(colnames(S), paste0(colnames(S), ":AD"), paste0(colnames(S), ":X"), "ADxX")
    add_int(ebfit(clr(cntm(d)), X, "ADxX"), meta)
  }
  # study left out: AD effect in study S minus in the others (the flag is the study)
  for (st in sort(unique(full$study))) {
    ins <- as.numeric(full$study == st); ad <- as.numeric(full$condition == "AD")
    nS <- c(sum(ins & ad), sum(ins & !ad))
    meta <- list(source = src, pool = pool, flag = paste0("study:", st), model = "study x condition",
                 contrast = paste0("AD effect in ", st, " minus in the other studies"), studies = st,
                 cells = sprintf("in study: AD=%d, Control=%d", nS[1], nS[2]), separable = all(nS >= MIN))
    if (any(nS < 2)) { int_rows[[length(int_rows) + 1]] <- data.frame(cls = CORE, meta, stringsAsFactors = FALSE); next }
    X <- cbind(base_design(full), ADxS = ad * ins)
    add_int(ebfit(clr(cntm(full)), X, "ADxS"), meta)
  }
}
fill <- function(x) { cols <- unique(unlist(lapply(int_rows, names))); for (k in cols) if (!k %in% names(x)) x[[k]] <- NA; x[, cols] }
IR <- do.call(rbind, lapply(int_rows, fill))
IR$q_pool <- NA
for (key in unique(paste(IR$source, IR$pool))) {   # pool-wide BH over every testable flag x class of that labelling
  i <- which(paste(IR$source, IR$pool) == key & !is.na(IR$p) & IR$separable %in% TRUE)
  IR$q_pool[i] <- p.adjust(IR$p[i], "BH")
}
write.table(IR, file.path(OUT, paste0("tables/corr_interactions", SUF, ".tsv")), sep = "\t", quote = FALSE, row.names = FALSE)

# ---------------------------------------------------------------- D. labelling differences (shared donors, core basis)
lab_rows <- list()
for (pool in c("exc", "all")) {
  srcs <- sort(unique(cu$source[cu$pool == pool]))
  F <- lapply(srcs, function(s) { d <- cu[cu$source == s & cu$pool == pool & cu$variant == "primary" & cu$analysis == "full", ]; d[order(d$donor_id), ] })
  names(F) <- srcs
  common <- Reduce(intersect, lapply(F, function(d) d$donor_id))
  for (i in 1:(length(srcs) - 1)) for (j in (i + 1):length(srcs)) {
    a <- F[[i]][match(common, F[[i]]$donor_id), ]; b <- F[[j]][match(common, F[[j]]$donor_id), ]
    Y <- clr(cntm(a)) - clr(cntm(b)); colnames(Y) <- a$unit_id
    r <- ebfit(Y, base_design(a), "AD")
    ea <- ebfit(clr(cntm(a)), base_design(a), "AD"); eb2 <- ebfit(clr(cntm(b)), base_design(b), "AD")
    r$a <- srcs[i]; r$b <- srcs[j]; r$pool <- pool; r$n_common <- length(common)
    r$effect_a <- ea$estimate; r$effect_b <- eb2$estimate
    r$pearson_r <- cor(ea$estimate, eb2$estimate); r$same_sign <- sum(sign(ea$estimate) == sign(eb2$estimate))
    lab_rows[[length(lab_rows) + 1]] <- r
  }
}
write.table(do.call(rbind, lab_rows), file.path(OUT, paste0("tables/corr_labelling", SUF, ".tsv")), sep = "\t", quote = FALSE, row.names = FALSE)

# ---------------------------------------------------------------- E. meta-analysis, Hartung-Knapp-Sidik-Jonkman
meta_rows <- list()
for (key in unique(paste(cu$source, cu$pool))) {
  full <- cu[paste(cu$source, cu$pool) == key & cu$variant == "primary" & cu$analysis == "full", ]
  per <- list()
  for (st in sort(unique(full$study))) {
    d <- full[full$study == st, ]
    if (sum(d$condition == "AD") < 2 || sum(d$condition == "Control") < 2) next
    r <- ebfit(clr(cntm(d)), cbind(Int = 1, AD = as.numeric(d$condition == "AD")), "AD")
    if (!is.null(r)) { r$study <- st; per[[st]] <- r }
  }
  P <- do.call(rbind, per)
  cov <- full_rows[[which(sapply(full_rows, function(z) paste(z$source[1], z$pool[1]) == key & z$model[1] == "clr"))]]
  for (k in CORE) {
    z <- P[P$cls == k & !is.na(P$estimate), ]; if (nrow(z) < 2) next; y <- z$estimate; v <- z$se^2; w <- 1 / v; kk <- length(y)
    mu_f <- sum(w * y) / sum(w); Q <- sum(w * (y - mu_f)^2)
    tau2 <- max(0, (Q - (kk - 1)) / (sum(w) - sum(w^2) / sum(w)))
    ws <- 1 / (v + tau2); mu <- sum(ws * y) / sum(ws)
    se_hk <- sqrt(sum(ws * (y - mu)^2) / ((kk - 1) * sum(ws)))
    meta_rows[[length(meta_rows) + 1]] <- data.frame(source = full$source[1], pool = full$pool[1], cls = k, k_studies = kk,
      studies = paste(z$study, collapse = ","), re_estimate = mu, se_hksj = se_hk,
      ci_lo = mu - qt(0.975, kk - 1) * se_hk, ci_hi = mu + qt(0.975, kk - 1) * se_hk,
      p_hksj = 2 * pt(-abs(mu / se_hk), kk - 1), tau2 = tau2, I2 = if (Q > 0) max(0, (Q - (kk - 1)) / Q) else 0,
      covariate_estimate = cov$estimate[cov$cls == k], covariate_q = cov$q_within[cov$cls == k])
  }
}
write.table(do.call(rbind, meta_rows), file.path(OUT, paste0("tables/corr_meta", SUF, ".tsv")), sep = "\t", quote = FALSE, row.names = FALSE)

# ---------------------------------------------------------------- F. GSE327289: log(microglia/astrocyte) only
g_rows <- list()
for (src in unique(bu$source)) {
  ws <- bu[bu$source == src & bu$variant == "with_sorted" & bu$analysis == "full", ]
  pr <- bu[bu$source == src & bu$variant == "primary" & bu$analysis == "full", ]
  S <- ws[ws$study == "GSE327289", ]; if (!nrow(S)) next
  y <- function(d) log((d$micro + 0.5) / (d$astro + 0.5))
  r1 <- olsfit(y(S), cbind(Int = 1, AD = as.numeric(S$condition == "AD")), "AD")
  r2 <- olsfit(y(pr), base_design(pr), "AD")
  comb <- rbind(pr, S)
  r3 <- olsfit(y(comb), base_design(comb), "AD")
  r4 <- olsfit(y(comb), cbind(base_design(comb), ADxS = as.numeric(comb$condition == "AD") * as.numeric(comb$study == "GSE327289")), "ADxS")
  for (nm in c("GSE327289 alone", "unsorted studies (primary)", "unsorted studies + GSE327289", "GSE327289 minus the unsorted studies")) {
    r <- switch(nm, "GSE327289 alone" = r1, "unsorted studies (primary)" = r2, "unsorted studies + GSE327289" = r3, r4)
    r$what <- nm; r$source <- src; r$pool <- bu$pool[bu$source == src][1]
    r$n_ad <- if (nm == "GSE327289 alone") sum(S$condition == "AD") else if (nm == "unsorted studies (primary)") sum(pr$condition == "AD") else sum(comb$condition == "AD")
    r$n_ctrl <- if (nm == "GSE327289 alone") sum(S$condition == "Control") else if (nm == "unsorted studies (primary)") sum(pr$condition == "Control") else sum(comb$condition == "Control")
    g_rows[[length(g_rows) + 1]] <- r
  }
}
write.table(do.call(rbind, g_rows), file.path(OUT, paste0("tables/corr_gse327289", SUF, ".tsv")), sep = "\t", quote = FALSE, row.names = FALSE)

# ---------------------------------------------------------------- G. GSE263468 region and chemistry (library groups)
s_rows <- list()
for (src in unique(gl$source)) {
  L <- gl[gl$source == src, ]
  D <- cu[cu$source == src & cu$variant == "primary" & cu$analysis == "full" & cu$study == "GSE263468", ]
  rA <- ebfit(clr(cntm(D)), cbind(Int = 1, AD = as.numeric(D$condition == "AD")), "AD"); rA$fit <- "GSE263468 alone, donor-summed"
  Xr <- model.matrix(~ condition + region + chemistry, transform(L, condition = factor(condition, levels = c("Control", "AD"))))
  colnames(Xr) <- make.names(colnames(Xr)); colnames(Xr)[colnames(Xr) == "conditionAD"] <- "AD"
  rB <- ebfit(clr(cntm(L)), Xr, "AD", block = L$donor_id); rB$fit <- "GSE263468 alone, library groups + region + chemistry, donor block"
  P <- cu[cu$source == src & cu$variant == "primary" & cu$analysis == "full", ]
  rC <- ebfit(clr(cntm(P)), base_design(P), "AD"); rC$fit <- "ALL pool, donor-summed (primary)"
  P2 <- rbind(P[P$study != "GSE263468", c("unit_id", "donor_id", "study", "condition", CORE)],
              data.frame(unit_id = L$unit_id, donor_id = L$donor_id, study = "GSE263468", condition = L$condition, L[, CORE]))
  g <- as.numeric(P2$study == "GSE263468")
  # GSE263468-specific region and chemistry dummies (zero for the other studies)
  rg <- rep("ref", nrow(P2)); ch <- rep("ref", nrow(P2)); ii <- which(g == 1)
  rg[ii] <- L$region[match(P2$unit_id[ii], L$unit_id)]; ch[ii] <- L$chemistry[match(P2$unit_id[ii], L$unit_id)]
  rlev <- setdiff(sort(unique(L$region)), sort(unique(L$region))[1]); clev <- setdiff(sort(unique(L$chemistry)), sort(unique(L$chemistry))[1])
  RC <- cbind(sapply(rlev, function(z) as.numeric(rg == z)), sapply(clev, function(z) as.numeric(ch == z)))
  colnames(RC) <- make.names(c(paste0("g63_", rlev), paste0("g63_", clev)))
  rD <- ebfit(clr(cntm(P2)), cbind(base_design(P2), RC), "AD", block = P2$donor_id)
  rD$fit <- "ALL pool, GSE263468 as library groups + its region + chemistry, donor block"
  for (r in list(rA, rB, rC, rD)) { r$source <- src; s_rows[[length(s_rows) + 1]] <- r }
}
write.table(do.call(rbind, s_rows), file.path(OUT, paste0("tables/corr_g63_sensitivity", SUF, ".tsv")), sep = "\t", quote = FALSE, row.names = FALSE)

# ---------------------------------------------------------------- H. astrocyte GFAP-high: within-study interactions
a_rows <- list()
for (src in c("cus_exc", "fab_exc")) {
  full <- au[au$source == src & au$variant == "primary" & au$analysis == "full", ]
  yfun <- function(d) log((d$gfap + 0.5) / (d$oastro + 0.5))
  for (flag in c("sex", "apoe4", "chemistry", "region")) {
    d <- au[au$source == src & au$variant == "primary" & au$analysis == "inter" & au$flag == flag, ]
    ws <- within_study(d, LEV[[flag]][1], LEV[[flag]][2])
    meta <- data.frame(source = src, flag = flag, contrast = paste0("AD effect at ", LEV[[flag]][2], " minus at ", LEV[[flag]][1]),
                       studies = paste(ws$studies, collapse = ","), cells = paste(names(ws$cnt4), ws$cnt4, sep = "=", collapse = "; "),
                       separable = ws$separable)
    r <- NULL
    if (length(ws$studies)) {
      dw <- ws$d; ad <- as.numeric(dw$condition == "AD"); lv <- as.numeric(dw$level == LEV[[flag]][2]); S <- sdum(dw$study)
      X <- cbind(S, S * ad, S * lv, ADxL = ad * lv)
      colnames(X) <- c(colnames(S), paste0(colnames(S), ":AD"), paste0(colnames(S), ":L"), "ADxL")
      r <- olsfit(yfun(dw), X, "ADxL")
    }
    a_rows[[length(a_rows) + 1]] <- if (is.null(r)) meta else cbind(meta, r)
  }
  for (st in sort(unique(full$study))) {
    ins <- as.numeric(full$study == st); ad <- as.numeric(full$condition == "AD")
    nS <- c(sum(ins & ad), sum(ins & !ad))
    meta <- data.frame(source = src, flag = paste0("study:", st), contrast = paste0("AD effect in ", st, " minus in the others"),
                       studies = st, cells = sprintf("AD=%d, Control=%d", nS[1], nS[2]), separable = all(nS >= MIN))
    r <- if (all(nS >= 2)) olsfit(yfun(full), cbind(base_design(full), ADxS = ad * ins), "ADxS") else NULL
    a_rows[[length(a_rows) + 1]] <- if (is.null(r)) meta else cbind(meta, r)
  }
}
fillA <- function(L) { cols <- unique(unlist(lapply(L, names))); do.call(rbind, lapply(L, function(x) { for (k in cols) if (!k %in% names(x)) x[[k]] <- NA; x[, cols] })) }
write.table(fillA(a_rows), file.path(OUT, paste0("tables/astro_within_study", SUF, ".tsv")), sep = "\t", quote = FALSE, row.names = FALSE)
cat("DONE\n")
