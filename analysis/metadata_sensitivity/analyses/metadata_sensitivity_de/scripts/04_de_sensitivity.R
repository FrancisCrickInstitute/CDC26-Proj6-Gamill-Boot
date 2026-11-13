# B2: AD-against-control differential expression per broad class on donor pseudobulk, and its sensitivity to
# metadata flags. limma-voom (TMM) with study as a fixed covariate; donors (GSE138852: libraries) are the units.
#
# For each class:
#   full fit        ~ study + condition on every AD / Control donor of the studies that hold both conditions.
#   per flag        (sex, apoe4, age, pmi: donor flags; chemistry, region, sort: library flags; study: leave one out)
#     cross-tab     flag level x study x condition (units)
#     interaction   ~ study + study:condition + flag + flag:condition  (within-study; flag:condition is the test);
#                   not estimable -> the flag is not separable from study. Library flags that vary inside a donor
#                   (GSE263468 in the ALL pool) use donor x level units; their interaction is tested on within-donor
#                   differences (level A - level B) of donors with both levels, regressed on AD (paired_setup/fit).
#     subsets       ~ study + condition in each flag level; replication of the full fit (logFC correlation, sign
#                   agreement, pi1, Jaccard of FDR<0.05 sets) over the full fit's reference genes; half A vs half B.
#     nulls         (1) size-matched: random donor sets with the subset's AD and control counts, from all units;
#                   (2) study-matched: the flag's labels permuted within study x condition (library flags: swapped
#                   within donor), refitting the interaction model and both halves -> null for the interaction and
#                   for replication with the study composition held fixed.
# Usage: Rscript 04_de_sensitivity.R --pool exc --out results/exc --ndraw 100 --nperm 100 [--classes a,b] [--flags x,y]
suppressPackageStartupMessages({
  .libPaths(c(Sys.getenv("R_LIBS_USER"), .libPaths()))
  library(limma); library(edgeR); library(data.table); library(parallel)
})

# ---------------------------------------------------------------- arguments
args <- commandArgs(trailingOnly = TRUE)
opt <- list(pool = "exc", out = NULL, exclude = "", ndraw = 100L, nperm = 100L, seed = 20261113L, classes = "", flags = "",
            ncores = as.integer(Sys.getenv("NCORES", "4")), min_cells = 10L, min_per_cond = 3L, fdr = 0.05,
            ref_min = 20L, ref_top = 100L)
for (i in seq(1, length(args), by = 2)) {
  k <- sub("^--", "", args[i]); v <- args[i + 1]
  opt[[k]] <- if (is.integer(opt[[k]])) as.integer(v) else if (is.numeric(opt[[k]])) as.numeric(v) else v
}
if (is.null(opt$out)) opt$out <- file.path("results", opt$pool)
dir.create(opt$out, recursive = TRUE, showWarnings = FALSE)
for (d in c("full", "flags", "null")) dir.create(file.path(opt$out, d), showWarnings = FALSE)
cat(sprintf("pool=%s ndraw=%d nperm=%d ncores=%d seed=%d\n", opt$pool, opt$ndraw, opt$nperm, opt$ncores, opt$seed))
t0 <- Sys.time()
tick <- function(...) cat(sprintf("[%6.1f min] ", as.numeric(difftime(Sys.time(), t0, units = "mins"))), ..., "\n", sep = "")

pb_dir <- file.path("pseudobulk", opt$pool)
grp <- fread(file.path(pb_dir, "pb_groups_class13.tsv"), colClasses = list(character = c("group_id", "sample_id")))
for (cc in c("sex_flag", "apoe4_flag", "age_flag", "pmi_flag", "chemistry_flag", "region_flag", "sort_flag"))
  grp[is.na(get(cc)), (cc) := ""]
safe <- function(x) gsub("^_|_$", "", gsub("[^A-Za-z0-9]+", "_", x))
# optional: libraries to leave out (B1/orchestrator 14:10: in GSE327289 every AD donor is in the AD-progression
# sequencing batch; 5 of its 7 control donors also have a library in the tauopathy batch -> those 5 libraries are
# dropped so that AD and control are compared within the shared batch; no donor is lost)
if (!is.null(opt$exclude) && nzchar(opt$exclude)) {
  ex <- readLines(opt$exclude)
  cat("excluding", sum(grp$sample_id_harmonised %in% ex), "columns from", length(ex), "libraries listed in", opt$exclude, "\n")
  grp <- grp[!sample_id_harmonised %in% ex]
}


FLAGS <- list(  # flag -> column, level A, level B, unit
  sex = list(col = "sex_flag", A = "female", B = "male", unit = "donor"),
  apoe4 = list(col = "apoe4_flag", A = "e4_carrier", B = "no_e4", unit = "donor"),
  age = list(col = "age_flag", A = "ge_median", B = "lt_median", unit = "donor"),
  pmi = list(col = "pmi_flag", A = "ge_median", B = "lt_median", unit = "donor"),
  chemistry = list(col = "chemistry_flag", A = "10x_v3", B = "other", unit = "library"),
  region = list(col = "region_flag", A = "frontal", B = "other", unit = "library"),
  sort = list(col = "sort_flag", A = "sorted", B = "unsorted", unit = "library"))
flag_names <- if (nzchar(opt$flags)) strsplit(opt$flags, ",")[[1]] else c(names(FLAGS), "study")

# ---------------------------------------------------------------- helpers
read_class <- function(cl) {
  dt <- fread(cmd = paste("zcat", shQuote(file.path(pb_dir, paste0("pb_class13__", safe(cl), ".tsv.gz")))))
  m <- as.matrix(dt[, -1, with = FALSE]); storage.mode(m) <- "double"
  rowsum(m, dt$gene)                                    # duplicate symbols summed
}

# sum a class's sample columns into units: donor (key = donor) or donor x flag level (key = donor||level)
make_units <- function(m, g, level_col = NULL) {
  kk <- if (is.null(level_col)) g$donor_id else paste(g$donor_id, g[[level_col]], sep = "||")
  M <- t(rowsum(t(m[, g$group_id, drop = FALSE]), kk))
  g2 <- copy(g); g2[, key := kk]
  meta <- g2[, .(donor_id = donor_id[1], study = study[1], condition = condition[1], n_cells = sum(n_cells),
                 n_samples = .N, sex_flag = sex_flag[1], apoe4_flag = apoe4_flag[1], age_flag = age_flag[1],
                 pmi_flag = pmi_flag[1], chemistry_flag = paste(sort(unique(chemistry_flag)), collapse = "+"),
                 region_flag = paste(sort(unique(region_flag)), collapse = "+"),
                 sort_flag = paste(sort(unique(sort_flag)), collapse = "+")), by = key]
  meta <- meta[match(colnames(M), meta$key)]
  keep <- meta$condition %in% c("AD", "Control") & meta$n_cells >= opt$min_cells
  list(M = M[, keep, drop = FALSE], meta = meta[keep])
}

# design with aliased / empty columns removed; returns NULL if the coefficient of interest is not estimable
clean_design <- function(X, coef) {
  X <- X[, colSums(abs(X)) > 0, drop = FALSE]
  if (!coef %in% colnames(X)) return(NULL)
  q <- qr(X)
  if (q$rank < ncol(X)) {
    keep <- q$pivot[seq_len(q$rank)]
    if (!(which(colnames(X) == coef) %in% keep)) return(NULL)
    X <- X[, sort(keep), drop = FALSE]
  }
  if (nrow(X) - ncol(X) < 1) return(NULL)
  X
}

design_main <- function(meta) {
  st <- factor(meta$study)
  X <- if (nlevels(st) > 1) model.matrix(~ st) else matrix(1, nrow(meta), 1, dimnames = list(NULL, "(Intercept)"))
  X <- cbind(X, condAD = as.numeric(meta$condition == "AD"))
  clean_design(X, "condAD")
}

# within-study interaction: study intercepts, study-specific AD effects, flag, flag x AD (the test)
design_int <- function(meta, fA) {
  st <- factor(meta$study)
  X <- if (nlevels(st) > 1) model.matrix(~ 0 + st) else matrix(1, nrow(meta), 1, dimnames = list(NULL, paste0("st", levels(st))))
  ad <- as.numeric(meta$condition == "AD")
  SC <- X * ad; colnames(SC) <- paste0(colnames(X), ":AD")
  X <- cbind(X, SC, flagA = fA, flagAxAD = fA * ad)
  clean_design(X, "flagAxAD")
}

# design for a single-study-flag test (study left out vs the rest): ~ study + condition + (study==s):condition
design_study_int <- function(meta, s) {
  st <- factor(meta$study)
  if (nlevels(st) < 2) return(NULL)
  X <- model.matrix(~ st)
  ad <- as.numeric(meta$condition == "AD")
  X <- cbind(X, condAD = ad, sxAD = as.numeric(meta$study == s) * ad)
  clean_design(X, "sxAD")
}

study_mask <- function(M, study) {          # genes x units: 0 where the unit's study has no count for the gene
  tot <- rowsum(t(M), study)                # studies x genes
  (t(tot) > 0)[, match(study, rownames(tot)), drop = FALSE] * 1
}

# limma-voom fit. A study with no count for a gene gives no information on it: those observations are set to
# missing (not zero), so that unmeasured genes (outer gene joins) neither shrink effects nor deflate variances.
fit_lv <- function(M, X, coef, study, block = NULL, cor = NULL) {
  nz <- rowSums(M) > 0
  dge <- normLibSizes(DGEList(M[nz, , drop = FALSE]))
  v <- voom(dge, X)
  v$E[study_mask(dge$counts, study) == 0] <- NA
  if (!is.null(block)) {
    if (is.null(cor)) cor <- suppressWarnings(duplicateCorrelation(v, X, block = block))$consensus.correlation
    fit <- lmFit(v, X, block = block, correlation = cor)
  } else fit <- lmFit(v, X)
  ok <- is.finite(fit$coefficients[, coef]) & is.finite(fit$sigma) & fit$df.residual > 0
  fit <- suppressWarnings(eBayes(fit[ok, ], robust = TRUE))
  tt <- data.frame(gene = rownames(M), logFC = NA_real_, AveExpr = NA_real_, t = NA_real_, P.Value = NA_real_, df = NA_real_)
  rownames(tt) <- tt$gene
  g <- rownames(fit$coefficients)
  tt[g, "logFC"] <- fit$coefficients[, coef]; tt[g, "AveExpr"] <- fit$Amean; tt[g, "t"] <- fit$t[, coef]
  tt[g, "P.Value"] <- fit$p.value[, coef]; tt[g, "df"] <- fit$df.total
  tt$adj.P.Val <- p.adjust(tt$P.Value, "BH")
  list(tt = tt, cor = cor)
}

pi1 <- function(p) { p <- p[is.finite(p)]; if (length(p) < 5) return(NA_real_); 1 - min(1, mean(p > 0.5) / 0.5) }

metrics <- function(sub, full, ref, sigF) {
  g <- ref[ref %in% sub$gene[is.finite(sub$logFC)]]
  a <- sub[g, "logFC"]; b <- full[g, "logFC"]
  sigS <- sub$gene[which(sub$adj.P.Val < opt$fdr)]
  u <- union(sigS, sigF)
  c(r = if (length(g) > 2) cor(a, b) else NA, rho = if (length(g) > 2) cor(a, b, method = "spearman") else NA,
    sign = mean(sign(a) == sign(b)), pi1 = pi1(sub[g, "P.Value"]),
    rep_rate = mean(sub[g, "P.Value"] < 0.05 & sign(a) == sign(b)),
    jaccard = if (length(u)) length(intersect(sigS, sigF)) / length(u) else NA, n_sig = length(sigS), n_ref = length(g))
}
pair_metrics <- function(A, B, ref) {
  g <- ref[ref %in% A$gene[is.finite(A$logFC)] & ref %in% B$gene[is.finite(B$logFC)]]
  c(r_AB = if (length(g) > 2) cor(A[g, "logFC"], B[g, "logFC"]) else NA, sign_AB = mean(sign(A[g, "logFC"]) == sign(B[g, "logFC"])))
}

# Library flags that vary inside donors (GSE263468 in ALL): the flag x AD interaction is tested on the within-donor
# differences d = logCPM(level A) - logCPM(level B) of donors that have both levels, regressed on AD (and study).
# Under no interaction, d has the same mean in AD and control donors, so AD labels are exchangeable between these
# donors within study: the permutation null permutes them. Donors with one level only do not enter this test.
paired_setup <- function(M2, m2, fl, A, B) {
  dd <- unique(m2$donor_id[fl == A]); dd <- dd[dd %in% m2$donor_id[fl == B]]
  ia <- match(paste(dd, A, sep = "||"), m2$key); ib <- match(paste(dd, B, sep = "||"), m2$key)
  okd <- !is.na(ia) & !is.na(ib); dd <- dd[okd]; ia <- ia[okd]; ib <- ib[okd]
  dm <- m2[ia]
  nc <- ncond(dm)
  res <- list(ok = all(nc >= opt$min_per_cond), n = nc, donors = dd, meta = dm)
  if (!res$ok) return(res)
  Ms <- M2[, c(ia, ib), drop = FALSE]; Ms <- Ms[rowSums(Ms) > 0, , drop = FALSE]
  n <- length(dd)
  donorf <- factor(rep(dd, 2)); levA <- rep(c(1, 0), each = n)
  v <- voom(normLibSizes(DGEList(Ms)), model.matrix(~ donorf + levA))
  res$D <- v$E[, 1:n, drop = FALSE] - v$E[, n + (1:n), drop = FALSE]
  res$W <- 1 / (1 / v$weights[, 1:n, drop = FALSE] + 1 / v$weights[, n + (1:n), drop = FALSE])
  res$genes <- rownames(M2)
  res
}
paired_fit <- function(P, cond) {
  st <- factor(P$meta$study); ad <- as.numeric(cond == "AD")
  X <- if (nlevels(st) > 1) cbind(model.matrix(~ st), AD = ad) else cbind("(Intercept)" = 1, AD = ad)
  fit <- suppressWarnings(eBayes(lmFit(P$D, X, weights = P$W), robust = TRUE))
  tt <- data.frame(gene = P$genes, logFC = NA_real_, AveExpr = NA_real_, t = NA_real_, P.Value = NA_real_, df = NA_real_)
  rownames(tt) <- tt$gene
  g <- rownames(fit$coefficients)
  tt[g, "logFC"] <- fit$coefficients[, "AD"]; tt[g, "t"] <- fit$t[, "AD"]; tt[g, "P.Value"] <- fit$p.value[, "AD"]
  tt[g, "df"] <- fit$df.total
  tt$adj.P.Val <- p.adjust(tt$P.Value, "BH")
  tt
}
permute_within_study <- function(cond, study) {
  out <- cond
  for (s in unique(study)) { ix <- which(study == s); if (length(ix) > 1) out[ix] <- sample(cond[ix]) }
  out
}

ncond <- function(meta) c(AD = sum(meta$condition == "AD"), Control = sum(meta$condition == "Control"))

# permute flag labels within study x condition (donor flags) or swap within donor (library flags)
permute_flag <- function(meta, fl, unit) {
  out <- fl
  if (unit == "library") {
    both <- meta[, .(nb = uniqueN(fl[.I])), by = donor_id]
    isboth <- meta$donor_id %in% both$donor_id[both$nb > 1]
    for (d in unique(meta$donor_id[isboth])) {
      ix <- which(meta$donor_id == d)
      if (runif(1) < 0.5) out[ix] <- rev(fl[ix])
    }
    strata <- paste(meta$study, meta$condition)[!isboth]
    idx <- which(!isboth)
  } else {
    strata <- paste(meta$study, meta$condition); idx <- seq_along(fl)
  }
  for (s in unique(strata)) { ix <- idx[strata == s]; if (length(ix) > 1) out[ix] <- sample(fl[ix]) }
  out
}

# ---------------------------------------------------------------- main loop over classes
classes <- sort(unique(grp$cell_type_label))
if (nzchar(opt$classes)) classes <- classes[safe(classes) %in% strsplit(opt$classes, ",")[[1]]]
RNGkind("L'Ecuyer-CMRG")
summ_full <- list(); summ_sub <- list(); summ_int <- list(); xtabs <- list()

for (cl in classes) {
  tick("class ", cl)
  m <- read_class(cl)
  g <- grp[cell_type_label == cl]
  U <- make_units(m, g)
  # informative studies: hold both conditions in this class
  inf <- U$meta[, .(nA = sum(condition == "AD"), nC = sum(condition == "Control")), by = study][nA > 0 & nC > 0, study]
  keep <- U$meta$study %in% inf
  M <- U$M[, keep, drop = FALSE]; meta <- U$meta[keep]
  nc <- ncond(meta)
  if (any(nc < opt$min_per_cond)) {
    summ_full[[cl]] <- data.table(class = cl, n_AD = nc[1], n_Control = nc[2], n_studies = length(inf),
                                  status = "not assessable (fewer than 3 donors of a condition)")
    next
  }
  # gene universe fixed from the full data
  ge <- filterByExpr(DGEList(M), group = meta$condition)
  M <- M[ge, , drop = FALSE]
  X <- design_main(meta)
  F <- fit_lv(M, X, "condAD", meta$study)$tt
  # edgeR QL on the same data, as a robustness check of the full fit
  y <- normLibSizes(DGEList(M)); y <- estimateDisp(y, X); qf <- glmQLFTest(glmQLFit(y, X, robust = TRUE), coef = "condAD")
  qt <- topTags(qf, n = Inf, sort.by = "none")$table
  F$logFC_edgeR <- qt[F$gene, "logFC"]; F$FDR_edgeR <- qt[F$gene, "FDR"]
  fwrite(F, file.path(opt$out, "full", paste0(safe(cl), ".tsv.gz")), sep = "\t")
  sigF <- F$gene[which(F$adj.P.Val < opt$fdr)]
  ref <- if (length(sigF) >= opt$ref_min) sigF else F$gene[order(F$P.Value)][seq_len(min(opt$ref_top, nrow(F)))]
  ref_kind <- if (length(sigF) >= opt$ref_min) "FDR<0.05" else sprintf("top %d by P (fewer than %d at FDR<0.05)", opt$ref_top, opt$ref_min)
  summ_full[[cl]] <- data.table(class = cl, n_AD = nc[1], n_Control = nc[2], n_studies = length(inf),
                                studies = paste(inf, collapse = ","), n_genes = nrow(F), n_sig = length(sigF),
                                n_up = sum(F$adj.P.Val < opt$fdr & F$logFC > 0, na.rm = TRUE), n_down = sum(F$adj.P.Val < opt$fdr & F$logFC < 0, na.rm = TRUE),
                                n_sig_edgeR = sum(F$FDR_edgeR < opt$fdr, na.rm = TRUE),
                                r_logFC_limma_edgeR = cor(F$logFC, F$logFC_edgeR, use = "complete"),
                                jaccard_limma_edgeR = { a <- sigF; b <- F$gene[which(F$FDR_edgeR < opt$fdr)]; if (length(union(a, b))) length(intersect(a, b)) / length(union(a, b)) else NA },
                                ref_set = ref_kind, n_ref = length(ref), status = "tested")
  tick("  full fit: ", nrow(F), " genes, ", length(sigF), " at FDR<0.05")

  # size-matched null, cached by (nA, nC)
  null_cache <- list()
  size_null <- function(nA, nC) {
    k <- paste(nA, nC)
    if (!is.null(null_cache[[k]])) return(null_cache[[k]])
    iA <- which(meta$condition == "AD"); iC <- which(meta$condition == "Control")
    seeds <- opt$seed + seq_len(opt$ndraw) + nA * 1000 + nC
    res <- mclapply(seq_len(opt$ndraw), function(d) {
      set.seed(seeds[d])
      ix <- c(sample(iA, nA), sample(iC, nC))
      Xd <- design_main(meta[ix])
      if (is.null(Xd)) return(NULL)
      metrics(fit_lv(M[, ix, drop = FALSE], Xd, "condAD", meta$study[ix])$tt, F, ref, sigF)
    }, mc.cores = opt$ncores)
    res <- do.call(rbind, res[!vapply(res, is.null, TRUE)])
    null_cache[[k]] <<- res
    fwrite(data.table(class = cl, nA = nA, nC = nC, res), file.path(opt$out, "null", sprintf("size_%s_%d_%d.tsv", safe(cl), nA, nC)), sep = "\t")
    res
  }
  emp_p <- function(obs, null) if (is.na(obs) || is.null(null) || !nrow(null)) NA else (1 + sum(null <= obs, na.rm = TRUE)) / (1 + sum(is.finite(null)))
  q <- function(x, p) if (is.null(x) || !length(x)) NA else unname(quantile(x, p, na.rm = TRUE))

  for (fn in flag_names) {
    # ------------------------------------------------ study: leave one out
    if (fn == "study") {
      for (s in inf) {
        ix <- which(meta$study != s); sm <- meta[ix]; n2 <- ncond(sm)
        row <- data.table(class = cl, flag = "study", level = paste("leave out", s), n_AD = n2[1], n_Control = n2[2],
                          n_studies = uniqueN(sm$study))
        if (any(n2 < opt$min_per_cond)) { summ_sub[[length(summ_sub) + 1]] <- row[, status := "not assessable"]; next }
        Xs <- design_main(sm)
        S <- fit_lv(M[, ix, drop = FALSE], Xs, "condAD", sm$study)$tt
        fwrite(S, file.path(opt$out, "flags", sprintf("%s__study_lo_%s.tsv.gz", safe(cl), s)), sep = "\t")
        mt <- metrics(S, F, ref, sigF); nl <- size_null(n2[1], n2[2])
        summ_sub[[length(summ_sub) + 1]] <- cbind(row, as.data.table(as.list(mt)),
          null_size_r_q05 = q(nl[, "r"], .05), null_size_r_q50 = q(nl[, "r"], .5), null_size_r_q95 = q(nl[, "r"], .95),
          p_size_r = emp_p(mt["r"], nl[, "r", drop = FALSE]), null_size_J_q025 = q(nl[, "jaccard"], .025),
          null_size_J_q975 = q(nl[, "jaccard"], .975), p_size_J = emp_p(mt["jaccard"], nl[, "jaccard", drop = FALSE]),
          null_size_pi1_q05 = q(nl[, "pi1"], .05), p_size_pi1 = emp_p(mt["pi1"], nl[, "pi1", drop = FALSE]),
          status = "tested")
        # study x condition interaction (heterogeneity of the AD effect: study s against the rest)
        Xi <- design_study_int(meta, s)
        if (!is.null(Xi)) {
          I <- fit_lv(M, Xi, "sxAD", meta$study)$tt
          fwrite(I, file.path(opt$out, "flags", sprintf("%s__study_int_%s.tsv.gz", safe(cl), s)), sep = "\t")
          summ_int[[length(summ_int) + 1]] <- data.table(class = cl, flag = "study", contrast = paste(s, "vs rest"),
            estimable = TRUE, n_units = nrow(meta), n_sig_int = sum(I$adj.P.Val < opt$fdr, na.rm = TRUE), n_sig_int_fdr10 = sum(I$adj.P.Val < 0.1, na.rm = TRUE),
            pi1_int_all = pi1(I$P.Value), pi1_int_ref = pi1(I[ref, "P.Value"]))
        }
      }
      next
    }
    # ------------------------------------------------ the seven flags
    fd <- FLAGS[[fn]]
    if (fd$unit == "library") {
      U2 <- make_units(m, g, fd$col); km <- U2$meta$study %in% inf
      M2 <- U2$M[ge, km, drop = FALSE]; m2 <- U2$meta[km]
      fl <- m2[[fd$col]]
    } else {
      M2 <- M; m2 <- meta; fl <- m2[[fd$col]]
    }
    ok <- fl %in% c(fd$A, fd$B)
    M2 <- M2[, ok, drop = FALSE]; m2 <- m2[ok]; fl <- fl[ok]
    xt <- m2[, .(units = .N, donors = uniqueN(donor_id)), by = .(study, condition, level = fl)]
    xtabs[[length(xtabs) + 1]] <- cbind(class = cl, flag = fn, xt)
    lev <- c(fd$A, fd$B)
    cnt <- sapply(lev, function(L) ncond(m2[fl == L]))
    assess <- all(cnt >= opt$min_per_cond)
    fA <- as.numeric(fl == fd$A)
    Xi <- design_int(m2, fA)
    block <- if (fd$unit == "library" && any(duplicated(m2$donor_id))) m2$donor_id else NULL
    PR <- if (!is.null(block)) paired_setup(M2, m2, fl, fd$A, fd$B) else NULL
    int_row <- data.table(class = cl, flag = fn, contrast = paste(fd$A, "vs", fd$B, "x AD"),
                          estimable = if (is.null(PR)) !is.null(Xi) else PR$ok,
                          int_method = if (is.null(PR)) "within-study model, all donors" else "paired within-donor differences",
                          n_pair_AD = if (is.null(PR)) NA_integer_ else PR$n[[1]], n_pair_C = if (is.null(PR)) NA_integer_ else PR$n[[2]],
                          n_units = nrow(m2), n_donors = uniqueN(m2$donor_id), repeated_donors = !is.null(block),
                          n_AD_A = cnt["AD", 1], n_C_A = cnt["Control", 1], n_AD_B = cnt["AD", 2], n_C_B = cnt["Control", 2],
                          assessable = assess)
    # subsets (each level)
    subfits <- list()
    for (L in lev) {
      ix <- which(fl == L); sm <- m2[ix]; n2 <- ncond(sm)
      row <- data.table(class = cl, flag = fn, level = L, n_AD = n2[1], n_Control = n2[2], n_studies = uniqueN(sm$study))
      Xs <- if (all(n2 >= opt$min_per_cond)) design_main(sm) else NULL
      if (is.null(Xs)) { summ_sub[[length(summ_sub) + 1]] <- row[, status := "not assessable"]; next }
      S <- fit_lv(M2[, ix, drop = FALSE], Xs, "condAD", sm$study)$tt
      subfits[[L]] <- S
      fwrite(S, file.path(opt$out, "flags", sprintf("%s__%s_%s.tsv.gz", safe(cl), fn, safe(L))), sep = "\t")
      mt <- metrics(S, F, ref, sigF); nl <- size_null(n2[1], n2[2])
      summ_sub[[length(summ_sub) + 1]] <- cbind(row, as.data.table(as.list(mt)),
        null_size_r_q05 = q(nl[, "r"], .05), null_size_r_q50 = q(nl[, "r"], .5), null_size_r_q95 = q(nl[, "r"], .95),
        p_size_r = emp_p(mt["r"], nl[, "r", drop = FALSE]), null_size_J_q025 = q(nl[, "jaccard"], .025),
        null_size_J_q975 = q(nl[, "jaccard"], .975), p_size_J = emp_p(mt["jaccard"], nl[, "jaccard", drop = FALSE]),
        null_size_pi1_q05 = q(nl[, "pi1"], .05), p_size_pi1 = emp_p(mt["pi1"], nl[, "pi1", drop = FALSE]),
        status = "tested")
    }
    ab <- if (length(subfits) == 2) pair_metrics(subfits[[1]], subfits[[2]], ref) else c(r_AB = NA, sign_AB = NA)
    int_row[, `:=`(r_AB = ab["r_AB"], sign_AB = ab["sign_AB"])]
    if (is.null(PR) && is.null(Xi)) {
      int_row[, status := "not separable (flag does not vary within any study holding both conditions)"]
      summ_int[[length(summ_int) + 1]] <- int_row; next
    }
    if (!is.null(PR) && !PR$ok) {
      int_row[, status := "not assessable (fewer than 3 AD or 3 control donors with both levels)"]
      summ_int[[length(summ_int) + 1]] <- int_row; next
    }
    I <- if (is.null(PR)) fit_lv(M2, Xi, "flagAxAD", m2$study)$tt else paired_fit(PR, PR$meta$condition)
    fwrite(I, file.path(opt$out, "flags", sprintf("%s__%s_interaction.tsv.gz", safe(cl), fn)), sep = "\t")
    int_row[, `:=`(n_sig_int = sum(I$adj.P.Val < opt$fdr, na.rm = TRUE),
                   n_sig_int_fdr10 = sum(I$adj.P.Val < 0.1, na.rm = TRUE), pi1_int_all = pi1(I$P.Value), pi1_int_ref = pi1(I[ref, "P.Value"]))]
    # study-matched permutation null: interaction + both halves
    perm <- mclapply(seq_len(opt$nperm), function(p) {
      set.seed(opt$seed + 7919 * p + nchar(fn))
      flp <- permute_flag(m2, fl, fd$unit)
      out <- c(n_sig_int = NA, pi1_int_all = NA, pi1_int_ref = NA)
      if (is.null(PR)) {
        Xp <- design_int(m2, as.numeric(flp == fd$A))
        Ip <- if (!is.null(Xp)) fit_lv(M2, Xp, "flagAxAD", m2$study)$tt else NULL
      } else {
        Ip <- paired_fit(PR, permute_within_study(PR$meta$condition, PR$meta$study))
      }
      if (!is.null(Ip))
        out <- c(n_sig_int = sum(Ip$adj.P.Val < opt$fdr, na.rm = TRUE), pi1_int_all = pi1(Ip$P.Value), pi1_int_ref = pi1(Ip[ref, "P.Value"]))
      hs <- list()
      for (L in lev) {
        ix <- which(flp == L); sm <- m2[ix]; n2 <- ncond(sm)
        Xs <- if (all(n2 >= opt$min_per_cond)) design_main(sm) else NULL
        mt <- rep(NA_real_, 8); names(mt) <- c("r", "rho", "sign", "pi1", "rep_rate", "jaccard", "n_sig", "n_ref")
        if (!is.null(Xs)) { hs[[L]] <- fit_lv(M2[, ix, drop = FALSE], Xs, "condAD", sm$study)$tt; mt <- metrics(hs[[L]], F, ref, sigF) }
        names(mt) <- paste0(names(mt), "_", if (L == fd$A) "A" else "B")
        out <- c(out, mt)
      }
      c(out, if (length(hs) == 2) pair_metrics(hs[[1]], hs[[2]], ref) else c(r_AB = NA, sign_AB = NA))
    }, mc.cores = opt$ncores)
    perm <- do.call(rbind, perm)
    fwrite(data.table(class = cl, flag = fn, perm), file.path(opt$out, "null", sprintf("perm_%s_%s.tsv", safe(cl), fn)), sep = "\t")
    pp <- function(obs, x, upper = TRUE) { x <- x[is.finite(x)]; if (!length(x) || is.na(obs)) NA else
      if (upper) (1 + sum(x >= obs)) / (1 + length(x)) else (1 + sum(x <= obs)) / (1 + length(x)) }
    int_row[, `:=`(perm_n_sig_q95 = q(perm[, "n_sig_int"], .95), p_perm_n_sig = pp(n_sig_int, perm[, "n_sig_int"]),
                   perm_pi1_ref_q95 = q(perm[, "pi1_int_ref"], .95), p_perm_pi1_ref = pp(pi1_int_ref, perm[, "pi1_int_ref"]),
                   perm_r_AB_q05 = q(perm[, "r_AB"], .05), p_perm_r_AB = pp(r_AB, perm[, "r_AB"], upper = FALSE),
                   n_perm = nrow(perm), status = "tested")]
    summ_int[[length(summ_int) + 1]] <- int_row
    # study-matched replication null for each level (append to the subset rows of this class x flag)
    for (L in lev) {
      sfx <- if (L == fd$A) "A" else "B"
      w <- which(vapply(summ_sub, function(r) r$class[1] == cl && r$flag[1] == fn && r$level[1] == L, TRUE))
      if (!length(w) || summ_sub[[w]]$status != "tested") next
      r_obs <- summ_sub[[w]]$r; j_obs <- summ_sub[[w]]$jaccard
      pr <- perm[, paste0("r_", sfx)]; pj <- perm[, paste0("jaccard_", sfx)]
      tmp <- copy(summ_sub[[w]])
      tmp[, `:=`(null_study_r_q05 = q(pr, .05), null_study_r_q50 = q(pr, .5), p_study_r = pp(r_obs, pr, upper = FALSE),
                 null_study_J_q025 = q(pj, .025), null_study_J_q975 = q(pj, .975), p_study_J = pp(j_obs, pj, upper = FALSE),
                 null_study_degenerate = isTRUE(sd(pr, na.rm = TRUE) < 1e-8))]
      summ_sub[[w]] <- tmp
    }
    tick("  ", fn, ": interaction ", int_row$n_sig_int, " genes; perm q95 ", int_row$perm_n_sig_q95)
  }
  fwrite(rbindlist(summ_full, fill = TRUE), file.path(opt$out, "summary_full.tsv"), sep = "\t")
  fwrite(rbindlist(summ_sub, fill = TRUE), file.path(opt$out, "summary_subsets.tsv"), sep = "\t")
  fwrite(rbindlist(summ_int, fill = TRUE), file.path(opt$out, "summary_interactions.tsv"), sep = "\t")
  fwrite(rbindlist(xtabs, fill = TRUE), file.path(opt$out, "crosstabs.tsv"), sep = "\t")
}
writeLines(capture.output(sessionInfo()), file.path(opt$out, "sessionInfo.txt"))
tick("DONE")
