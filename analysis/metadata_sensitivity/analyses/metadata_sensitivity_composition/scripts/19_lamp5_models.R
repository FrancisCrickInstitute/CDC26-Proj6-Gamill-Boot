# B3 Addendum B, step 19 (run LOCALLY, base R + nlme): the Lamp5 share of a donor's GABAergic neurons, AD vs control.
# Post hoc: B1 selected custom ALL cluster 25 among ~340 cluster tests. A donor-level re-estimate of a signal selected in
# these data; p-values are not confirmatory. Rules fixed in actions_reasons_log.txt at 14:30Z and 15:05Z.
#   A. full data, four labellings: Lamp5 share (pp, OLS ~ study + condition), log-ratio Lamp5 : other GABAergic (log2),
#      quasi-binomial; each subtype in six frames of reference (share of GABAergic; CLR within GABAergic; against
#      glutamatergic; share of all neurons; share of six-class nuclei; ten-part CLR = six classes with GABAergic split)
#   B. per study; C. leave one study out; D. flags with the within-study interaction and minimum detectable size;
#   E. artefact checks (GABAergic count, library quality, GSE263468 region and chemistry); F. B1's basis (sorted kept)
# Inputs : work/lamp5_units.tsv.gz (step 18), work/core_units.tsv.gz, work/b1/donor_flags.tsv
# Outputs: tables/lamp5_full.tsv, lamp5_studies.tsv, lamp5_loso.tsv, lamp5_flags.tsv, lamp5_artefacts.tsv, md_lamp5_*.md
suppressPackageStartupMessages(library(nlme))
args <- commandArgs(trailingOnly = TRUE)
OUT <- if (length(args)) args[1] else "."
SUB <- c("lamp5", "pvalb", "sst", "vip", "other")
CORE <- c("glut", "gaba", "astro", "oligo", "opc", "micro")
LN2 <- log(2); MIN <- 3
SRC <- c(cus_all = "custom clusters", cus_all_mmc = "custom MapMyCells", fab_all = "fable5.1", cla_all = "ClawBio")
FIVE <- c("GSE138852", "GSE243292", "GSE263468", "GSE284141", "GSE303823")
u <- read.delim(gzfile(file.path(OUT, "work/lamp5_units.tsv.gz")), colClasses = "character", na.strings = character(0))
for (k in c(SUB, "gaba", "glut", "nonneuronal", "n_classed", "median_genes", "median_counts", "median_pct_mt")) u[[k]] <- as.numeric(u[[k]])
cu <- read.delim(gzfile(file.path(OUT, "work/core_units.tsv.gz")), colClasses = "character", na.strings = character(0))
cu <- cu[cu$analysis == "full" & cu$variant == "primary" & cu$pool == "all", ]
for (k in CORE) cu[[k]] <- as.numeric(cu[[k]])
don <- read.delim(file.path(OUT, "work/b1/donor_flags.tsv"), colClasses = "character", na.strings = character(0))
for (k in c("astro", "oligo", "opc", "micro")) u[[k]] <- NA_real_
i <- which(u$analysis == "full" & u$source %in% cu$source)
j <- match(paste(u$source[i], u$donor_id[i]), paste(cu$source, cu$donor_id))
stopifnot(!anyNA(j), all(cu$gaba[j] == u$gaba[i]), all(cu$glut[j] == u$glut[i]))
for (k in c("astro", "oligo", "opc", "micro")) u[[k]][i] <- cu[[k]][j]
FULL <- function(src) u[u$source == src & u$analysis == "full", ]
# count rules (15:05Z): "other" is a log-ratio part only where its median per unit >= 20; a study's glutamatergic
# reference is used only where its median per unit there >= 20 (section 1e's rule)
PARTS <- sapply(names(SRC), function(s) list(if (median(FULL(s)$other) >= 20) SUB else SUB[1:4]))
GLUTLOW <- sapply(names(SRC), function(s) { d <- FULL(s); m <- tapply(d$glut, d$study, median); list(names(m)[m < 20]) })

sdum <- function(st) { lv <- sort(unique(st)); S <- sapply(lv, function(s) as.numeric(st == s))
  if (is.null(dim(S))) S <- matrix(S, ncol = 1, dimnames = list(NULL, lv)); colnames(S) <- paste0("st_", lv); S }
bdes <- function(d) cbind(sdum(d$study), AD = as.numeric(d$condition == "AD"))
reduce <- function(X, keep) { X <- X[, colSums(abs(X)) > 0, drop = FALSE]; q <- qr(X); ok <- sort(q$pivot[seq_len(q$rank)])
  if (!(keep %in% colnames(X)[ok])) return(NULL); X[, ok, drop = FALSE] }
res <- function(est, se, df, n, model) data.frame(estimate = est, se = se, p = 2 * pt(-abs(est / se), df), df = df,
  ci_lo = est - qt(0.975, df) * se, ci_hi = est + qt(0.975, df) * se, mde_05 = (qt(0.975, df) + qt(0.8, df)) * se,
  n_units = n, model = model)
olsfit <- function(y, X, coef) {
  k <- !is.na(y); y <- y[k]; X <- reduce(X[k, , drop = FALSE], coef)
  if (is.null(X) || nrow(X) - ncol(X) < 2) return(NULL)
  XtXi <- solve(crossprod(X)); b <- XtXi %*% crossprod(X, y); df <- nrow(X) - ncol(X)
  s2 <- sum((y - X %*% b)^2) / df; j <- which(colnames(X) == coef)
  res(b[j], sqrt(XtXi[j, j] * s2), df, nrow(X), "OLS")
}
lmefit <- function(y, X, coef, donor) {
  k <- !is.na(y); y <- y[k]; donor <- donor[k]; X <- reduce(X[k, , drop = FALSE], coef)
  if (is.null(X)) return(NULL)
  colnames(X) <- make.names(colnames(X)); cf <- make.names(coef)
  dd <- data.frame(y = y, X, donor = donor, check.names = FALSE)
  m <- lme(as.formula(paste("y ~ 0 +", paste(colnames(X), collapse = " + "))), random = ~ 1 | donor, data = dd, method = "REML")
  tt <- summary(m)$tTable; i <- which(rownames(tt) == cf)
  res(tt[i, "Value"], tt[i, "Std.Error"], tt[i, "DF"], nrow(X), "lme, donor random intercept")
}
anyfit <- function(y, X, coef, donor) if (any(duplicated(donor))) lmefit(y, X, coef, donor) else olsfit(y, X, coef)
qbfit <- function(s, f, X, coef) {
  X <- reduce(X, coef); if (is.null(X)) return(NULL)
  g <- glm(cbind(s, f) ~ X - 1, family = quasibinomial()); cs <- summary(g)$coefficients
  i <- which(rownames(cs) == paste0("X", coef)); res(cs[i, 1] / LN2, cs[i, 2] / LN2, g$df.residual, nrow(X), "quasi-binomial")
}
y_share <- function(d) 100 * d$lamp5 / d$gaba
y_lr <- function(d) log2((d$lamp5 + 0.5) / (d$gaba - d$lamp5 + 0.5))
primary3 <- function(d, X, coef = "AD", donor = d$donor_id) {
  out <- list(share_pp = anyfit(y_share(d), X, coef, donor), logratio_log2 = anyfit(y_lr(d), X, coef, donor))
  if (!any(duplicated(donor))) out$quasibinomial_log2 <- qbfit(d$lamp5, d$gaba - d$lamp5, X, coef)
  out
}
bind <- function(L) { L <- L[!sapply(L, is.null)]; cols <- unique(unlist(lapply(L, names)))
  do.call(rbind, lapply(L, function(x) { for (k in cols) if (!k %in% names(x)) x[[k]] <- NA; x[, cols] })) }
nn <- function(d) c(n_ad = sum(d$condition == "AD"), n_ctrl = sum(d$condition == "Control"))

# ---------------------------------------------------------------- A. full data, six frames
quantities <- function(d, src) {
  Q <- list(); add <- function(frame, part, y) Q[[length(Q) + 1]] <<- list(frame = frame, part = part, y = y)
  parts <- PARTS[[src]]; low <- d$study %in% GLUTLOW[[src]]; six <- !anyNA(d$astro)
  lg <- log(as.matrix(d[, parts]) + 0.5); clrg <- (lg - rowMeans(lg)) / LN2
  if (six) {
    p10 <- c("glut", parts, "astro", "oligo", "opc", "micro"); l10 <- log(as.matrix(d[, p10]) + 0.5); c10 <- (l10 - rowMeans(l10)) / LN2
    l6 <- log(as.matrix(d[, CORE]) + 0.5); c6 <- (l6 - rowMeans(l6)) / LN2; tot6 <- rowSums(d[, CORE])
  }
  for (s in c(SUB, "gaba")) {
    if (s != "gaba") add("share of GABAergic, pp", s, 100 * d[[s]] / d$gaba)
    if (s != "gaba" && !(s %in% parts)) next
    if (s != "gaba") add("CLR within GABAergic, log2", s, clrg[, s])
    y <- log2((d[[s]] + 0.5) / (d$glut + 0.5)); y[low] <- NA; add("against glutamatergic, log2", s, y)
    y <- 100 * d[[s]] / (d$gaba + d$glut); y[low] <- NA; add("share of all neurons, pp", s, y)
    y <- log2((d[[s]] + 0.5) / (d$gaba + d$glut + 0.5)); y[low] <- NA; add("share of all neurons, log2", s, y)
    if (six) {
      add("share of six-class nuclei, log2", s, log2((d[[s]] + 0.5) / (tot6 + 0.5)))
      add("ten-part CLR (six classes, GABAergic split), log2", s, if (s == "gaba") c6[, "gaba"] else c10[, s])
    }
  }
  Q
}
A <- list()
for (src in names(SRC)) {
  d <- FULL(src); X <- bdes(d)
  for (q in quantities(d, src)) {
    r <- olsfit(q$y, X, "AD"); if (is.null(r)) next
    A[[length(A) + 1]] <- cbind(source = src, basis = "primary", frame = q$frame, part = q$part, r,
                                n_ad = sum(d$condition == "AD" & !is.na(q$y)), n_ctrl = sum(d$condition == "Control" & !is.na(q$y)),
                                mean_all = mean(q$y, na.rm = TRUE))
  }
  r <- qbfit(d$lamp5, d$gaba - d$lamp5, X, "AD")
  A[[length(A) + 1]] <- cbind(source = src, basis = "primary", frame = "quasi-binomial Lamp5 : other GABAergic, log2", part = "lamp5", r, t(nn(d)), mean_all = NA)
  A[[length(A) + 1]] <- cbind(source = src, basis = "primary", frame = "log-ratio Lamp5 : other GABAergic, log2", part = "lamp5",
                              olsfit(y_lr(d), X, "AD"), t(nn(d)), mean_all = mean(y_lr(d)))
}
# F. B1's basis: custom clusters with GSE263468's sorted libraries kept
d <- u[u$source == "cus_all" & u$analysis == "full_withsorted", ]
for (sel in c("all studies", "B1's five studies")) {
  dd <- if (sel == "all studies") d else d[d$study %in% FIVE, ]
  A[[length(A) + 1]] <- cbind(source = "cus_all", basis = paste0("B1 basis (GSE263468 sorted kept), ", sel), frame = "share of GABAergic, pp",
                              part = "lamp5", olsfit(y_share(dd), bdes(dd), "AD"), t(nn(dd)), mean_all = mean(y_share(dd)))
}
A <- bind(A)
write.table(A, file.path(OUT, "tables/lamp5_full.tsv"), sep = "\t", quote = FALSE, row.names = FALSE)

# ---------------------------------------------------------------- B. per study, C. leave one study out
B <- list(); C <- list()
for (src in names(SRC)) {
  d <- FULL(src)
  for (st in sort(unique(d$study))) {
    ds <- d[d$study == st, ]; n <- nn(ds)
    diff <- if (all(n >= 1)) mean(y_share(ds)[ds$condition == "AD"]) - mean(y_share(ds)[ds$condition == "Control"]) else NA
    r <- if (all(n >= 2)) olsfit(y_share(ds), cbind(int = 1, AD = as.numeric(ds$condition == "AD")), "AD") else NULL
    B[[length(B) + 1]] <- data.frame(source = src, study = st, t(n), mean_ctrl = mean(y_share(ds)[ds$condition == "Control"]),
                                     mean_ad = if (n[1]) mean(y_share(ds)[ds$condition == "AD"]) else NA, diff_pp = diff,
                                     p = if (is.null(r)) NA else r$p, lamp5_nuclei = sum(ds$lamp5))
  }
  for (st in FIVE) {
    dl <- d[d$study != st, ]
    for (m in names(r3 <- primary3(dl, bdes(dl)))) if (!is.null(r3[[m]]))
      C[[length(C) + 1]] <- cbind(source = src, left_out = st, response = m, r3[[m]], t(nn(dl)))
  }
}
B <- bind(B); C <- bind(C)
write.table(B, file.path(OUT, "tables/lamp5_studies.tsv"), sep = "\t", quote = FALSE, row.names = FALSE)
write.table(C, file.path(OUT, "tables/lamp5_loso.tsv"), sep = "\t", quote = FALSE, row.names = FALSE)

# ---------------------------------------------------------------- D. flags: within-study interaction, power
LEV <- list(sex = c("female", "male"), apoe4 = c("no_e4", "e4_carrier"), chemistry = c("10x_v3", "other"), region = c("frontal", "other"))
within_study <- function(d, l1, l2) {
  d <- d[d$level %in% c(l1, l2), ]
  need <- c(paste("AD", l1), paste("AD", l2), paste("Control", l1), paste("Control", l2))
  cells <- table(factor(d$study), factor(paste(d$condition, d$level), levels = need))
  ok <- rownames(cells)[apply(cells > 0, 1, all)]
  dw <- d[d$study %in% ok, ]
  cnt4 <- sapply(need, function(z) sum(paste(dw$condition, dw$level) == z))
  list(d = dw, studies = ok, cnt4 = cnt4, separable = length(ok) > 0 && all(cnt4 >= MIN))
}
D <- list()
for (src in names(SRC)) {
  full <- FULL(src)
  for (flag in names(LEV)) {
    if (flag %in% c("sex", "apoe4")) { d <- full; d$level <- full[[paste0(flag, "_flag")]] } else
      d <- u[u$source == src & u$analysis == "inter" & u$flag == flag, ]
    l1 <- LEV[[flag]][1]; l2 <- LEV[[flag]][2]; ws <- within_study(d, l1, l2)
    meta <- data.frame(source = src, flag = flag, contrast = paste0("AD effect at ", l2, " minus at ", l1),
                       studies = paste(ws$studies, collapse = ","), cells = paste(names(ws$cnt4), ws$cnt4, sep = "=", collapse = "; "),
                       separable = ws$separable)
    if (!length(ws$studies)) { D[[length(D) + 1]] <- meta; next }
    dw <- ws$d; ad <- as.numeric(dw$condition == "AD"); lv <- as.numeric(dw$level == l2); S <- sdum(dw$study)
    X <- cbind(S, S * ad, S * lv, ADxL = ad * lv)
    colnames(X) <- c(colnames(S), paste0(colnames(S), "_AD"), paste0(colnames(S), "_L"), "ADxL")
    for (resp in c("share_pp", "logratio_log2")) {
      r <- anyfit(if (resp == "share_pp") y_share(dw) else y_lr(dw), X, "ADxL", dw$donor_id)
      D[[length(D) + 1]] <- if (is.null(r)) cbind(meta, response = resp) else cbind(meta, response = resp, r)
    }
  }
  for (flag in c("age", "pmi")) {
    d <- full; x <- as.numeric(don[[if (flag == "age") "age" else "pmi_h"]][match(d$donor_id, don$donor_id)])
    x <- if (flag == "age") x / 10 else log2(x); keep <- !is.na(x) & is.finite(x); d <- d[keep, ]; x <- x[keep]
    okst <- names(which(tapply(seq_len(nrow(d)), d$study, function(i)
      sum(d$condition[i] == "AD") >= MIN && sum(d$condition[i] == "Control") >= MIN && sd(x[i]) > 0)))
    sel <- d$study %in% okst; d <- d[sel, ]; x <- x[sel]
    meta <- data.frame(source = src, flag = paste0(flag, "_continuous"),
                       contrast = if (flag == "age") "change in AD effect per 10 years" else "change in AD effect per doubling of PMI",
                       studies = paste(okst, collapse = ","), cells = sprintf("AD=%d; Control=%d", sum(d$condition == "AD"), sum(d$condition == "Control")),
                       separable = length(okst) > 0)
    if (!length(okst)) { D[[length(D) + 1]] <- meta; next }
    xc <- x - ave(x, d$study); ad <- as.numeric(d$condition == "AD"); S <- sdum(d$study)
    X <- cbind(S, S * ad, S * xc, ADxX = ad * xc)
    colnames(X) <- c(colnames(S), paste0(colnames(S), "_AD"), paste0(colnames(S), "_X"), "ADxX")
    for (resp in c("share_pp", "logratio_log2")) {
      r <- olsfit(if (resp == "share_pp") y_share(d) else y_lr(d), X, "ADxX")
      D[[length(D) + 1]] <- if (is.null(r)) cbind(meta, response = resp) else cbind(meta, response = resp, r)
    }
  }
  for (st in FIVE) {
    ins <- as.numeric(full$study == st); ad <- as.numeric(full$condition == "AD"); nS <- c(sum(ins & ad), sum(ins & !ad))
    meta <- data.frame(source = src, flag = paste0("study:", st), contrast = paste0("AD effect in ", st, " minus in the others"),
                       studies = st, cells = sprintf("in study: AD=%d, Control=%d", nS[1], nS[2]), separable = all(nS >= MIN))
    for (resp in c("share_pp", "logratio_log2")) {
      r <- if (all(nS >= 2)) olsfit(if (resp == "share_pp") y_share(full) else y_lr(full), cbind(bdes(full), ADxS = ad * ins), "ADxS") else NULL
      D[[length(D) + 1]] <- if (is.null(r)) cbind(meta, response = resp) else cbind(meta, response = resp, r)
    }
  }
}
D <- bind(D); D$q_pool <- NA
for (key in unique(paste(D$source, D$response))) {
  i <- which(paste(D$source, D$response) == key & !is.na(D$p) & D$separable %in% TRUE)
  D$q_pool[i] <- p.adjust(D$p[i], "BH")
}
D$verdict <- ifelse(!(D$separable %in% TRUE) | is.na(D$p), "not assessable",
                    ifelse(D$p < 0.05 & D$q_pool < 0.05, "matters", ifelse(D$p < 0.05, "candidate", "no detectable modification")))
write.table(D, file.path(OUT, "tables/lamp5_flags.tsv"), sep = "\t", quote = FALSE, row.names = FALSE)

# ---------------------------------------------------------------- E. artefact checks
E <- list()
addE <- function(src, check, d, r3, term = NULL) {
  for (m in names(r3)) if (!is.null(r3[[m]])) E[[length(E) + 1]] <<- cbind(source = src, check = check, coef = "AD", response = m, r3[[m]], t(nn(d)))
  if (!is.null(term)) for (m in names(term)) if (!is.null(term[[m]])) E[[length(E) + 1]] <<- cbind(source = src, check = check, coef = attr(term, "name"), response = m, term[[m]], t(nn(d)))
}
termfit <- function(d, X, coef, name, donor = d$donor_id) { t <- list(share_pp = anyfit(y_share(d), X, coef, donor), logratio_log2 = anyfit(y_lr(d), X, coef, donor)); attr(t, "name") <- name; t }
gdes <- function(L, base) {   # GSE263468 region and chemistry dummies (BA9 and 10x v3 as reference; zero elsewhere)
  rg <- c(BA7 = "Precuneus (BA7)", BA17 = "Primary visual cortex (BA17)"); ch <- c(v2 = "10x_3p_v2", dropseq = "dropseq")
  R <- sapply(rg, function(z) as.numeric(L$region == z)); H <- sapply(ch, function(z) as.numeric(L$chemistry == z))
  colnames(R) <- paste0("g63_", names(rg)); colnames(H) <- paste0("g63_", names(ch)); cbind(base, R, H)
}
for (src in names(SRC)) {
  d <- FULL(src); X <- bdes(d)
  addE(src, "all donors (primary)", d, primary3(d, X))
  X1 <- cbind(X, lgaba = log2(d$gaba))
  addE(src, "+ log2 GABAergic count", d, primary3(d, X1), termfit(d, X1, "lgaba", "log2 GABAergic count"))
  d2 <- d[d$gaba >= 200, ]; addE(src, "units with >= 200 GABAergic nuclei", d2, primary3(d2, bdes(d2)))
  X3 <- cbind(X, lgenes = log2(d$median_genes))
  addE(src, "+ log2 donor median genes per nucleus", d, primary3(d, X3), termfit(d, X3, "lgenes", "log2 median genes"))
  X4 <- cbind(X3, pctmt = d$median_pct_mt)
  addE(src, "+ log2 median genes + median % mitochondrial", d, primary3(d, X4), termfit(d, X4, "pctmt", "median % mitochondrial"))
  # GSE263468
  g <- d[d$study == "GSE263468", ]; addE(src, "GSE263468 alone, donors", g, primary3(g, cbind(int = 1, AD = as.numeric(g$condition == "AD"))))
  L <- u[u$source == src & u$analysis == "g63lib", ]
  XL <- gdes(L, cbind(int = 1, AD = as.numeric(L$condition == "AD")))
  addE(src, "GSE263468, donor x region x chemistry units, + region + chemistry", L, primary3(L, XL),
       termfit(L, XL, "g63_BA17", "BA17 (V1) vs BA9, within donor"))
  E[[length(E) + 1]] <- cbind(source = src, check = "GSE263468, donor x region x chemistry units, + region + chemistry", coef = "BA7 vs BA9, within donor",
                              response = "share_pp", anyfit(y_share(L), XL, "g63_BA7", L$donor_id), t(nn(L)))
  L9 <- L[L$region == "Prefrontal cortex (BA9)", ]
  X9 <- gdes(L9, cbind(int = 1, AD = as.numeric(L9$condition == "AD")))
  addE(src, "GSE263468, BA9 only, + chemistry", L9, primary3(L9, X9))
  P2 <- rbind(d[d$study != "GSE263468", c("donor_id", "study", "condition", "region", "chemistry", SUB, "gaba")],
              L[, c("donor_id", "study", "condition", "region", "chemistry", SUB, "gaba")])
  P2$region[P2$study != "GSE263468"] <- ""; P2$chemistry[P2$study != "GSE263468"] <- ""
  XP <- gdes(P2, bdes(P2))
  addE(src, "all studies, GSE263468 as donor x region x chemistry units + its region + chemistry", P2, primary3(P2, XP))
}
E <- bind(E)
write.table(E, file.path(OUT, "tables/lamp5_artefacts.tsv"), sep = "\t", quote = FALSE, row.names = FALSE)

# ---------------------------------------------------------------- markdown
fp <- function(p) ifelse(is.na(p), "", ifelse(p < 0.001, "<0.001", sprintf("%.3f", p)))
sg <- function(x, nd = 1) ifelse(is.na(x), "", gsub("-", "−", sprintf(paste0("%+.", nd, "f"), x)))
ci <- function(r, nd = 1) paste0(sg(r$estimate, nd), " [", sg(r$ci_lo, nd), ", ", sg(r$ci_hi, nd), "]")
PN <- c(lamp5 = "Lamp5", pvalb = "Pvalb", sst = "Sst", vip = "Vip", other = "other", gaba = "all GABAergic")
md <- c("| Labelling | Basis | AD/control donors | Lamp5 share of GABAergic, AD − control, pp [95% CI], p | Log-ratio Lamp5 : other GABAergic, log2 [95% CI], p | Quasi-binomial, log2, p |", "|---|---|---|---|---|---|")
for (src in names(SRC)) {
  a <- A[A$source == src & A$basis == "primary", ]
  s <- a[a$frame == "share of GABAergic, pp" & a$part == "lamp5", ]; l <- a[a$frame == "log-ratio Lamp5 : other GABAergic, log2", ]
  q <- a[a$frame == "quasi-binomial Lamp5 : other GABAergic, log2", ]
  md <- c(md, sprintf("| %s | primary (unsorted) | %d/%d | %s, p=%s | %s, p=%s | %s, p=%s |", SRC[src], s$n_ad, s$n_ctrl, ci(s), fp(s$p), ci(l, 2), fp(l$p), sg(q$estimate, 2), fp(q$p)))
}
for (b in grep("^B1 basis", unique(A$basis), value = TRUE)) {
  s <- A[A$basis == b, ]; md <- c(md, sprintf("| custom clusters | %s | %d/%d | %s, p=%s | | |", sub("B1 basis ", "B1's basis ", b), s$n_ad, s$n_ctrl, ci(s), fp(s$p)))
}
writeLines(md, file.path(OUT, "tables/md_lamp5_full.md"))
FR <- c("share of GABAergic, pp", "CLR within GABAergic, log2", "against glutamatergic, log2", "share of all neurons, log2",
        "share of six-class nuclei, log2", "ten-part CLR (six classes, GABAergic split), log2")
md <- c(paste0("| Labelling | Subtype | ", paste(FR, collapse = " | "), " |"), paste0("|---|---|", strrep("---|", length(FR))))
for (src in names(SRC)) for (p in names(PN)) {
  cells <- sapply(FR, function(f) { r <- A[A$source == src & A$basis == "primary" & A$frame == f & A$part == p, ]
    if (!nrow(r)) "–" else paste0(sg(r$estimate, if (grepl("pp", f)) 1 else 2), " (", fp(r$p), ")") })
  md <- c(md, paste0("| ", SRC[src], " | ", PN[p], " | ", paste(cells, collapse = " | "), " |"))
}
writeLines(md, file.path(OUT, "tables/md_lamp5_composition.md"))
md <- c("| Labelling | Study | AD/control donors | Lamp5 nuclei | Lamp5 share, control → AD, % | AD − control, pp | p |", "|---|---|---|---|---|---|---|")
for (i in seq_len(nrow(B))) { r <- B[i, ]
  md <- c(md, sprintf("| %s | %s | %d/%d | %d | %.1f → %s | %s | %s |", SRC[r$source], r$study, r$n_ad, r$n_ctrl, r$lamp5_nuclei, r$mean_ctrl,
                      ifelse(is.na(r$mean_ad), "–", sprintf("%.1f", r$mean_ad)), sg(r$diff_pp), fp(r$p))) }
writeLines(md, file.path(OUT, "tables/md_lamp5_studies.md"))
md <- c("| Labelling | Left out | AD/control donors | Share, pp [95% CI], p | Log-ratio, log2, p | Quasi-binomial, log2, p |", "|---|---|---|---|---|---|")
for (src in names(SRC)) for (st in FIVE) { r <- C[C$source == src & C$left_out == st, ]; s <- r[r$response == "share_pp", ]
  l <- r[r$response == "logratio_log2", ]; q <- r[r$response == "quasibinomial_log2", ]
  md <- c(md, sprintf("| %s | %s | %d/%d | %s, p=%s | %s, p=%s | %s, p=%s |", SRC[src], st, s$n_ad, s$n_ctrl, ci(s), fp(s$p), sg(l$estimate, 2), fp(l$p), sg(q$estimate, 2), fp(q$p))) }
writeLines(md, file.path(OUT, "tables/md_lamp5_loso.md"))
md <- c("| Flag: interaction | Labelling | Studies (units per cell) | Share: interaction, pp [95% CI], p | Detectable at 80% power, pp | Log-ratio: interaction, log2, p | Detectable, log2 | Model | Verdict (share · log-ratio) |", "|---|---|---|---|---|---|---|---|---|")
for (key in unique(paste(D$flag, D$source))) { r <- D[paste(D$flag, D$source) == key, ]; s <- r[r$response %in% "share_pp", ]; l <- r[r$response %in% "logratio_log2", ]
  if (!nrow(s)) { md <- c(md, sprintf("| %s: %s | %s | %s | | | | | | not assessable |", r$flag[1], r$contrast[1], SRC[r$source[1]], ifelse(r$studies[1] == "", "none", r$studies[1]))); next }
  md <- c(md, sprintf("| %s: %s | %s | %s (%s) | %s, p=%s | %s | %s, p=%s | %s | %s | %s · %s |", s$flag, s$contrast, SRC[s$source], s$studies, s$cells,
                      ci(s), fp(s$p), sprintf("%.1f", s$mde_05), sg(l$estimate, 2), fp(l$p), sprintf("%.2f", l$mde_05), ifelse(is.na(s$model), "", s$model), s$verdict, l$verdict)) }
writeLines(md, file.path(OUT, "tables/md_lamp5_flags.md"))
md <- c("| Labelling | Check | AD/control units | Term | Share, pp [95% CI], p | Log-ratio, log2, p | Quasi-binomial, log2, p | Model |", "|---|---|---|---|---|---|---|---|")
for (key in unique(paste(E$source, E$check, E$coef, sep = "\r"))) { r <- E[paste(E$source, E$check, E$coef, sep = "\r") == key, ]
  s <- r[r$response == "share_pp", ]; l <- r[r$response == "logratio_log2", ]; q <- r[r$response == "quasibinomial_log2", ]
  md <- c(md, sprintf("| %s | %s | %d/%d | %s | %s, p=%s | %s | %s | %s |", SRC[s$source], s$check, s$n_ad, s$n_ctrl, s$coef, ci(s), fp(s$p),
                      if (nrow(l)) paste0(sg(l$estimate, 2), ", p=", fp(l$p)) else "", if (nrow(q)) paste0(sg(q$estimate, 2), ", p=", fp(q$p)) else "", s$model)) }
writeLines(md, file.path(OUT, "tables/md_lamp5_artefacts.md"))
cat("parts:", paste(names(PARTS), sapply(PARTS, length), collapse = "; "), "| glut-low studies:", paste(names(GLUTLOW), sapply(GLUTLOW, paste, collapse = ","), collapse = "; "), "\n")
cat("DONE\n")
