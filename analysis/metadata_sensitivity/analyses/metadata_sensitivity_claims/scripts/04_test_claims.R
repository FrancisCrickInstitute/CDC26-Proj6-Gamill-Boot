# B5 step 04: test every mapped claim in the full data of its own study, in each half of each metadata flag that
# splits that study's donors, in matched random subsets of the same donor counts, and test the flag x condition
# interaction for the claim's gene in a model of all donors.
#
# One fixed method per claim type, chosen before any subset was tested (methods.md):
#   condition claims : donor pseudobulk (sum of raw counts), edgeR quasi-likelihood NB GLM, ~ condition
#   subtype claims   : paired donor pseudobulk, edgeR QL NB GLM, ~ donor + state (state vs reference, within donors)
# Genes: filterByExpr on the analysed donors, plus the claim genes forced in when they have >= 10 counts in total.
# Verdicts (ad-sc-claim-reproducer): reproduced = claimed direction and p < alpha and |log2FC| > min_abs_logfc;
#   direction_only = claimed direction otherwise; contradicted = opposite direction meeting the threshold;
#   not_reproduced = opposite direction otherwise; untestable = gene / cells / donors unavailable.
#   p is BH-adjusted over all genes tested in that analysis unless the claim's registered criterion is nominal.
# Usage: Rscript 04_test_claims.R <mapping.tsv> <out_tag> [n_random=200] [min_cells=10] [unit_filter_regex] [exclusions.tsv]
# v2 (after review): sample exclusions file as argument 6 (one-batch Estrella sensitivity); pseudobulks read from
#   work/pb_v2/ when present there, else work/pb/; interactions with a flag x group cell under 3 donors are estimated
#   but marked not assessable (column interaction_assessable), instead of "weak".
#   primary run: inputs/claim_mapping.tsv, tag "primary", 200, 10
#   exploratory (post hoc, Nguyen only): inputs/claim_mapping_exploratory.tsv, tag "explore_min3", 200, 3
.libPaths(c(Sys.getenv("R_LIBS_USER"), .libPaths()))
suppressPackageStartupMessages({ library(edgeR); library(parallel) })
args <- commandArgs(TRUE)
MAPPING <- args[1]
TAG <- args[2]
NRAND <- if (length(args) >= 3) as.integer(args[3]) else 200L
MIN_CELLS <- if (length(args) >= 4) as.integer(args[4]) else 10L  # a donor-group pseudobulk needs this many cells
UNIT_RE <- if (length(args) >= 5) args[5] else "."
EXCL <- if (length(args) >= 6) args[6] else "inputs/sample_exclusions.tsv"
OUT <- "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_claims"
CORES <- as.integer(Sys.getenv("B5_CORES", "4"))
MIN_DONORS <- 3L      # per group, in the full data and in a half (context file rule)
FORCE_MIN_COUNT <- 10 # claim genes kept in the test when they have at least this many counts in total
SEED <- 20261113L
set.seed(SEED)
cat("edgeR", as.character(packageVersion("edgeR")), "cores", CORES, "n_random", NRAND, "min_cells", MIN_CELLS, "mapping", MAPPING, "\n")

claims <- read.delim(file.path(OUT, MAPPING), stringsAsFactors = FALSE, na.strings = c("", "NA"))
donors <- read.delim(file.path(OUT, dirname(MAPPING), "donors.tsv"), stringsAsFactors = FALSE, na.strings = c("", "NA"))
excl <- read.delim(file.path(OUT, EXCL), stringsAsFactors = FALSE)
cat("sample exclusions:", EXCL, nrow(excl), "\n")
FLAGS <- c("sex", "apoe4", "age", "pmi", "chemistry", "region", "sort")
dir.create(file.path(OUT, "work/de"), showWarnings = FALSE, recursive = TRUE)
dir.create(file.path(OUT, "tables"), showWarnings = FALSE)

pb_cache <- list()
load_pb <- function(gse) {
  if (is.null(pb_cache[[gse]])) {
    pbdir <- if (file.exists(file.path(OUT, "work/pb_v2", paste0(gse, "_counts.tsv.gz")))) "work/pb_v2" else "work/pb"
    cat("pseudobulk", gse, "from", pbdir, "\n")
    cnt <- read.delim(gzfile(file.path(OUT, pbdir, paste0(gse, "_counts.tsv.gz"))), row.names = 1,
                      check.names = FALSE)
    cd <- read.delim(file.path(OUT, pbdir, paste0(gse, "_coldata.tsv")), stringsAsFactors = FALSE)
    cd <- cd[!cd$sample_id %in% excl$sample_id, ]
    pb_cache[[gse]] <<- list(cnt = as.matrix(cnt[, cd$column]), cd = cd)
  }
  pb_cache[[gse]]
}

# donor x group pseudobulk (samples of a donor summed), with cell counts
donor_pb <- function(gse, group) {
  p <- load_pb(gse)
  cd <- p$cd[p$cd$group == group, ]
  if (nrow(cd) == 0) return(NULL)
  ds <- unique(cd$donor_id)
  m <- sapply(ds, function(d) rowSums(p$cnt[, cd$column[cd$donor_id == d], drop = FALSE]))
  if (is.null(dim(m))) m <- matrix(m, ncol = length(ds), dimnames = list(rownames(p$cnt), ds))
  n <- tapply(cd$n_cells, cd$donor_id, sum)[ds]
  list(m = m, n = n)
}

verdict <- function(lfc, p, dir, alpha, minlfc) {
  if (is.na(lfc) || is.na(p)) return("untestable")
  same <- if (dir == "up") lfc > 0 else lfc < 0
  sig <- (p < alpha) && (abs(lfc) > minlfc)
  if (same && sig) "reproduced" else if (same) "direction_only" else if (sig) "contradicted" else "not_reproduced"
}

# Fit one analysis. cols: sample columns of the count matrix; design built by caller. Returns a data.frame of
# the claim genes (logFC, PValue, FDR) and optionally the full table.
fit_one <- function(counts, design, coef, group_for_filter, genes, full = FALSE) {
  y <- DGEList(counts)
  keep <- filterByExpr(y, group = group_for_filter)
  tot <- rowSums(counts)
  keep <- keep | (rownames(counts) %in% genes & tot >= FORCE_MIN_COUNT)
  y <- y[keep, , keep.lib.sizes = FALSE]
  y <- normLibSizes(y)
  fit <- glmQLFit(y, design, robust = TRUE)
  res <- glmQLFTest(fit, coef = coef)
  tt <- topTags(res, n = Inf, sort.by = "none")$table
  out <- data.frame(gene = genes, logFC = tt[genes, "logFC"], PValue = tt[genes, "PValue"],
                    FDR = tt[genes, "FDR"], n_genes_tested = nrow(tt), stringsAsFactors = FALSE)
  if (full) attr(out, "full") <- tt
  out
}

score <- function(cl, est) {
  # cl: claim rows; est: fit_one output; returns per-claim logFC, p_used, verdict
  do.call(rbind, lapply(seq_len(nrow(cl)), function(i) {
    e <- est[est$gene == cl$gene[i], ]
    p <- if (cl$p_type[i] == "nominal") e$PValue else e$FDR
    data.frame(claim_id = cl$claim_id[i], logFC = e$logFC, PValue = e$PValue, FDR = e$FDR, p_used = p,
               verdict = verdict(e$logFC, p, cl$direction[i], cl$alpha[i], cl$min_abs_logfc[i]),
               stringsAsFactors = FALSE)
  }))
}

# Build the analysis for a set of donors. Returns list(counts, design, coef, filtgroup)
build <- function(u, dd, D) {
  if (u$type == "condition") {
    cond <- factor(ifelse(D$diag[match(dd, D$donor_id)] == u$case, "case", "control"), levels = c("control", "case"))
    list(counts = u$pb$m[, dd, drop = FALSE], design = model.matrix(~cond), coef = 2, fg = cond)
  } else {
    a <- u$pb$m[, dd, drop = FALSE]; b <- u$ref$m[, dd, drop = FALSE]
    colnames(a) <- paste0(dd, "|case"); colnames(b) <- paste0(dd, "|ref")
    donor <- factor(rep(dd, 2)); state <- factor(rep(c("case", "ref"), each = length(dd)), levels = c("ref", "case"))
    list(counts = cbind(a, b), design = model.matrix(~donor + state), coef = ncol(model.matrix(~donor + state)),
         fg = state)
  }
}

run_set <- function(u, dd, D, full = FALSE) {
  b <- build(u, dd, D)
  fit_one(b$counts, b$design, b$coef, b$fg, unique(u$claims$gene), full = full)
}

units <- unique(claims[claims$status %in% c("testable", "adapted", "exploratory"), c("unit", "study", "type", "group", "ref_group", "case", "control")])
units <- units[grepl(UNIT_RE, units$unit), ]
full_rows <- list(); half_rows <- list(); int_rows <- list(); draw_rows <- list(); unit_rows <- list()

for (k in seq_len(nrow(units))) {
  u <- as.list(units[k, ])
  u$claims <- claims[claims$unit == u$unit, ]
  cat("\n######## unit", u$unit, "(", nrow(u$claims), "claims )\n")
  u$pb <- donor_pb(u$study, u$group)
  D <- donors[donors$study == u$study, ]
  if (u$type == "condition") {
    elig <- D$donor_id[D$diag %in% c(u$case, u$control)]
    elig <- elig[elig %in% names(u$pb$n)[u$pb$n >= MIN_CELLS]]
    isCase <- D$diag[match(elig, D$donor_id)] == u$case
  } else {
    u$ref <- donor_pb(u$study, u$ref_group)
    elig <- intersect(names(u$pb$n)[u$pb$n >= MIN_CELLS], names(u$ref$n)[u$ref$n >= MIN_CELLS])
    isCase <- rep(TRUE, length(elig))
  }
  ncase <- sum(isCase); nctrl <- sum(!isCase)
  cat("eligible donors:", length(elig), "case", ncase, "control", nctrl, "\n")
  enough <- if (u$type == "condition") (ncase >= MIN_DONORS && nctrl >= MIN_DONORS) else (ncase >= MIN_DONORS)
  unit_rows[[u$unit]] <- data.frame(unit = u$unit, study = u$study, type = u$type, group = u$group,
                                    ref_group = u$ref_group, case = u$case, control = u$control,
                                    n_case = ncase, n_control = if (u$type == "condition") nctrl else NA,
                                    donors = paste(elig, collapse = ";"),
                                    cells = paste(round(u$pb$n[elig]), collapse = ";"), testable = enough)
  if (!enough) {
    for (i in seq_len(nrow(u$claims))) full_rows[[length(full_rows) + 1]] <- data.frame(
      claim_id = u$claims$claim_id[i], logFC = NA, PValue = NA, FDR = NA, p_used = NA, verdict = "untestable",
      n_case = ncase, n_control = nctrl, reason = sprintf("fewer than 3 donors with >= %d cells in a group (case %d, control %s)", MIN_CELLS, ncase, if (u$type == "condition") nctrl else "paired"), n_genes_tested = NA)
    next
  }
  est <- run_set(u, elig, D, full = TRUE)
  write.table(attr(est, "full"), gzfile(file.path(OUT, "work/de", paste0(u$unit, "__", TAG, "__full.tsv.gz"))), sep = "\t", quote = FALSE)
  sc <- score(u$claims, est)
  sc$n_case <- ncase; sc$n_control <- if (u$type == "condition") nctrl else NA
  sc$reason <- ifelse(is.na(sc$logFC), "gene not expressed (< 10 counts in total) in these donors", "")
  sc$n_genes_tested <- est$n_genes_tested[1]
  full_rows[[length(full_rows) + 1]] <- sc
  print(sc)

  for (fl in FLAGS) {
    fv <- D[[paste0("flag_", fl)]][match(elig, D$donor_id)]
    lv <- sort(unique(fv[!is.na(fv)]))
    nmiss <- sum(is.na(fv))
    if (length(lv) == 0) {
      half_rows[[length(half_rows) + 1]] <- data.frame(unit = u$unit, flag = fl, half = NA, split = "not recorded",
        n_case = NA, n_control = NA, n_missing = nmiss, assessable = FALSE, stringsAsFactors = FALSE)
      next
    }
    if (length(lv) == 1) {
      half_rows[[length(half_rows) + 1]] <- data.frame(unit = u$unit, flag = fl, half = lv, split = "no split (one value in this study)",
        n_case = sum(isCase & !is.na(fv)), n_control = if (u$type == "condition") sum(!isCase & !is.na(fv)) else NA,
        n_missing = nmiss, assessable = FALSE, stringsAsFactors = FALSE)
      next
    }
    for (h in lv) {
      inh <- !is.na(fv) & fv == h
      hc <- sum(inh & isCase); hk <- sum(inh & !isCase)
      ok <- if (u$type == "condition") (hc >= MIN_DONORS && hk >= MIN_DONORS) else (hc >= MIN_DONORS)
      row <- data.frame(unit = u$unit, flag = fl, half = h, split = "split", n_case = hc,
                        n_control = if (u$type == "condition") hk else NA, n_missing = nmiss, assessable = ok,
                        stringsAsFactors = FALSE)
      if (!ok) { half_rows[[length(half_rows) + 1]] <- row; next }
      hs <- score(u$claims, run_set(u, elig[inh], D))
      # matched random subsets: same number of case and control donors, drawn from all eligible donors
      cpool <- elig[isCase]; kpool <- elig[!isCase]
      ncomb <- choose(length(cpool), hc) * (if (u$type == "condition") choose(length(kpool), hk) else 1)
      if (ncomb <= NRAND) {
        cc <- combn(length(cpool), hc, simplify = FALSE)
        kk <- if (u$type == "condition") combn(length(kpool), hk, simplify = FALSE) else list(integer(0))
        sets <- unlist(lapply(cc, function(a) lapply(kk, function(b) c(cpool[a], kpool[b]))), recursive = FALSE)
        enumerated <- TRUE
      } else {
        sets <- list(); seen <- character(0)
        while (length(sets) < NRAND) {
          s <- c(sample(cpool, hc), if (u$type == "condition") sample(kpool, hk) else character(0))
          key <- paste(sort(s), collapse = ",")
          if (key %in% seen) next
          seen <- c(seen, key); sets[[length(sets) + 1]] <- s
        }
        enumerated <- FALSE
      }
      rr <- mclapply(seq_along(sets), function(j) {
        r <- tryCatch(score(u$claims, run_set(u, sets[[j]], D)), error = function(e) NULL)
        if (is.null(r)) return(NULL)
        r$draw <- j; r$is_half <- setequal(sets[[j]], elig[inh]); r
      }, mc.cores = CORES)
      rr <- do.call(rbind, rr)
      rr$unit <- u$unit; rr$flag <- fl; rr$half <- h
      draw_rows[[length(draw_rows) + 1]] <- rr
      for (i in seq_len(nrow(hs))) {
        cid <- hs$claim_id[i]; ri <- rr[rr$claim_id == cid, ]
        dirsign <- if (u$claims$direction[u$claims$claim_id == cid] == "up") 1 else -1
        stat <- function(lfc, p) dirsign * sign(lfc) * -log10(pmax(p, 1e-300))
        sh <- stat(hs$logFC[i], hs$PValue[i]); sr <- stat(ri$logFC, ri$PValue)
        half_rows[[length(half_rows) + 1]] <- cbind(row, data.frame(
          claim_id = cid, logFC = hs$logFC[i], PValue = hs$PValue[i], FDR = hs$FDR[i], p_used = hs$p_used[i],
          verdict = hs$verdict[i], n_random = nrow(ri), random_enumerated = enumerated,
          random_share_reproduced = mean(ri$verdict == "reproduced"),
          random_share_same_direction = mean(ri$verdict %in% c("reproduced", "direction_only")),
          random_median_logFC = median(ri$logFC, na.rm = TRUE),
          half_stat = sh, random_p_lower = (1 + sum(sr <= sh, na.rm = TRUE)) / (1 + sum(!is.na(sr))),
          stringsAsFactors = FALSE))
      }
      cat(sprintf("  %s=%s: case %d control %d, %d random sets (%s)\n", fl, h, hc, hk, length(sets),
                  if (enumerated) "all" else "sampled"))
    }
    # interaction in a model of all eligible donors with the flag recorded (two levels only)
    if (length(lv) == 2) {
      dd <- elig[!is.na(fv)]; f2 <- factor(fv[!is.na(fv)], levels = lv); ic <- isCase[!is.na(fv)]
      cells <- if (u$type == "condition") table(f2, factor(ifelse(ic, "case", "control"), levels = c("case", "control"))) else table(f2)
      ok <- all(cells >= 1)
      cdf <- as.data.frame(cells)
      ir <- data.frame(unit = u$unit, flag = fl, level_ref = lv[1], level_other = lv[2],
                       cell_counts = paste(apply(cdf, 1, function(r) paste(trimws(r), collapse = ":")), collapse = ";"),
                       min_cell = min(cells), stringsAsFactors = FALSE)
      if (ok) {
        if (u$type == "condition") {
          cond <- factor(ifelse(ic, "case", "control"), levels = c("control", "case"))
          X <- model.matrix(~f2 + cond + f2:cond); cf <- ncol(X)
          cnt <- u$pb$m[, dd, drop = FALSE]; fgp <- interaction(f2, cond)
        } else {
          a <- u$pb$m[, dd, drop = FALSE]; b <- u$ref$m[, dd, drop = FALSE]
          colnames(a) <- paste0(dd, "|case"); colnames(b) <- paste0(dd, "|ref")
          cnt <- cbind(a, b); donor <- factor(rep(dd, 2)); st <- rep(c(1, 0), each = length(dd))
          X <- cbind(model.matrix(~donor), state = st, state_x_flag = st * rep(as.numeric(f2 == lv[2]), 2))
          cf <- ncol(X); fgp <- interaction(rep(f2, 2), st)
        }
        if (nrow(X) - qr(X)$rank >= 2) {
          ie <- tryCatch(fit_one(cnt, X, cf, fgp, unique(u$claims$gene)), error = function(e) NULL)
          if (!is.null(ie)) for (i in seq_len(nrow(u$claims))) {
            e <- ie[ie$gene == u$claims$gene[i], ]
            int_rows[[length(int_rows) + 1]] <- cbind(ir, data.frame(claim_id = u$claims$claim_id[i],
              interaction_log2FC = e$logFC, interaction_PValue = e$PValue, residual_df = nrow(X) - qr(X)$rank,
              interaction_assessable = min(cells) >= MIN_DONORS,
              note = if (min(cells) < MIN_DONORS) "not assessable: a flag x group cell has < 3 donors" else "",
              stringsAsFactors = FALSE))
          }
        }
      } else {
        for (i in seq_len(nrow(u$claims))) int_rows[[length(int_rows) + 1]] <- cbind(ir, data.frame(
          claim_id = u$claims$claim_id[i], interaction_log2FC = NA, interaction_PValue = NA, residual_df = NA,
          interaction_assessable = FALSE, note = "not estimable: a flag x group cell has no donor", stringsAsFactors = FALSE))
      }
    }
  }
}

bind <- function(l) if (length(l)) do.call(rbind, lapply(l, function(x) { x[] <- lapply(x, function(v) if (is.factor(v)) as.character(v) else v); x })) else data.frame()
tag <- paste0("_", TAG, if (UNIT_RE == ".") "" else paste0("_", gsub("[^A-Za-z0-9]", "", UNIT_RE)))
write.table(bind(unit_rows), file.path(OUT, "tables", paste0("units", tag, ".tsv")), sep = "\t", quote = FALSE, row.names = FALSE)
write.table(bind(full_rows), file.path(OUT, "tables", paste0("full_results", tag, ".tsv")), sep = "\t", quote = FALSE, row.names = FALSE)
hr <- lapply(half_rows, function(x) { for (c in c("claim_id", "logFC", "PValue", "FDR", "p_used", "verdict", "n_random",
  "random_enumerated", "random_share_reproduced", "random_share_same_direction", "random_median_logFC", "half_stat",
  "random_p_lower")) if (!c %in% names(x)) x[[c]] <- NA; x })
write.table(bind(hr), file.path(OUT, "tables", paste0("half_results", tag, ".tsv")), sep = "\t", quote = FALSE, row.names = FALSE)
write.table(bind(int_rows), file.path(OUT, "tables", paste0("interaction_results", tag, ".tsv")), sep = "\t", quote = FALSE, row.names = FALSE)
write.table(bind(draw_rows), gzfile(file.path(OUT, "tables", paste0("random_draws", tag, ".tsv.gz"))), sep = "\t", quote = FALSE, row.names = FALSE)
writeLines(capture.output(sessionInfo()), file.path(OUT, "tables", paste0("sessionInfo_04", tag, ".txt")))
cat("DONE\n")
