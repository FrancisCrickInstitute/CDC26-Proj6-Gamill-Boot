# B5 step 08 (v3, POST HOC sensitivity S6, chosen after the results and the reviewer's follow-up were seen):
# Chia 2025 claims C03-C06 (DLB, PDD against Control) with the tissue confound found by B3: medium-spiny-neuron-like
# (striatal) nuclei in 10 of the 12 DLB/PDD donors, none in AD or control donors, all recorded as prefrontal cortex.
# Per-donor striatal fraction = B3's tables/gse303823_neuron_check.tsv, source cus_exc (custom team's "MSN-like" cell
# state): n_hit / n, the share of the donor's nuclei in the custom excGSE263468 object.
#   S6a: same edgeR quasi-likelihood test as the primary, design ~ striatal_fraction + condition (all donors).
#   S6b: same test, ~ condition, DLB/PDD donors with striatal fraction < 20% only (the reviewer's cut); the 3-donor rule
#        applies, so a comparison left with fewer than 3 case donors is untestable.
# C01 and C02 (AD against Control) are unaffected: every AD and control donor has fraction 0.
.libPaths(c(Sys.getenv("R_LIBS_USER"), .libPaths()))
suppressPackageStartupMessages(library(edgeR))
OUT <- "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_claims"
claims <- read.delim(file.path(OUT, "inputs/v2/claim_mapping.tsv"), stringsAsFactors = FALSE, na.strings = c("", "NA"))
donors <- read.delim(file.path(OUT, "inputs/v2/donors.tsv"), stringsAsFactors = FALSE, na.strings = c("", "NA"))
msn <- read.delim(file.path(OUT, "inputs/v2/gse303823_neuron_check.tsv"), stringsAsFactors = FALSE)
msn <- msn[msn$source == "cus_exc", ]; msn$frac <- msn$n_hit / msn$n
FORCE <- 10; MIN_CELLS <- 10; MIN_DONORS <- 3; CUT <- 0.20
p <- list(cnt = as.matrix(read.delim(gzfile(file.path(OUT, "work/pb/GSE303823_counts.tsv.gz")), row.names = 1, check.names = FALSE)),
          cd = read.delim(file.path(OUT, "work/pb/GSE303823_coldata.tsv"), stringsAsFactors = FALSE))
verdict <- function(lfc, pv, dir, alpha, minlfc) {
  if (is.na(lfc) || is.na(pv)) return("untestable")
  same <- if (dir == "up") lfc > 0 else lfc < 0; sig <- pv < alpha && abs(lfc) > minlfc
  if (same && sig) "reproduced" else if (same) "direction_only" else if (sig) "contradicted" else "not_reproduced"
}
fit <- function(m, X, fg, genes) {
  y <- DGEList(m); keep <- filterByExpr(y, group = fg) | (rownames(m) %in% genes & rowSums(m) >= FORCE)
  y <- normLibSizes(y[keep, , keep.lib.sizes = FALSE])
  topTags(glmQLFTest(glmQLFit(y, X, robust = TRUE), coef = ncol(X)), n = Inf, sort.by = "none")$table[genes, ]
}
rows <- list()
for (u in unique(claims$unit[grepl("^chia", claims$unit)])) {
  cl <- claims[claims$unit == u, ]; c1 <- cl[1, ]
  cd <- p$cd[p$cd$group == c1$group, ]; ds <- unique(cd$donor_id)
  m <- sapply(ds, function(d) rowSums(p$cnt[, cd$column[cd$donor_id == d], drop = FALSE]))
  n <- tapply(cd$n_cells, cd$donor_id, sum)[ds]
  D <- donors[donors$study == "GSE303823", ]
  el <- D$donor_id[D$diag %in% c(c1$case, c1$control)]; el <- el[el %in% names(n)[n >= MIN_CELLS]]
  cond <- factor(ifelse(D$diag[match(el, D$donor_id)] == c1$case, "case", "control"), levels = c("control", "case"))
  fr <- msn$frac[match(el, msn$donor_id)]
  stopifnot(!anyNA(fr))
  cat(sprintf("\n== %s: donors %d (case %d, control %d); case striatal fractions: %s\n", u, length(el), sum(cond == "case"),
              sum(cond == "control"), paste(sprintf("%s %.2f", sub("GSE303823_", "", el[cond == "case"]), fr[cond == "case"]), collapse = ", ")))
  # S6a: covariate (only where the cases' fractions vary; for AD all are 0 and the model would be unchanged)
  if (c1$case != "AD") {
    X <- model.matrix(~ fr + cond)
    tt <- fit(m[, el, drop = FALSE], X, cond, unique(cl$gene))
    for (i in seq_len(nrow(cl))) {
      e <- tt[cl$gene[i], ]; pv <- if (cl$p_type[i] == "nominal") e$PValue else e$FDR
      rows[[paste0("a", cl$claim_id[i])]] <- data.frame(analysis = "S6a striatal fraction as covariate", claim_id = cl$claim_id[i],
        n_case = sum(cond == "case"), n_control = sum(cond == "control"), logFC = e$logFC, PValue = e$PValue, FDR = e$FDR,
        p_used = pv, verdict = verdict(e$logFC, pv, cl$direction[i], cl$alpha[i], cl$min_abs_logfc[i]), note = "", stringsAsFactors = FALSE)
    }
  }
  # S6b: DLB/PDD donors with striatal fraction < 20% only
  if (c1$case != "AD") {
    keep <- cond == "control" | fr < CUT
    nc <- sum(cond[keep] == "case"); nk <- sum(cond[keep] == "control")
    cat(sprintf("   low-striatal subset: case %d (%s), control %d\n", nc, paste(sub("GSE303823_", "", el[keep & cond == "case"]), collapse = ","), nk))
    for (i in seq_len(nrow(cl))) {
      if (nc < MIN_DONORS || nk < MIN_DONORS) {
        rows[[paste0("b", cl$claim_id[i])]] <- data.frame(analysis = "S6b DLB/PDD donors with striatal fraction < 20%",
          claim_id = cl$claim_id[i], n_case = nc, n_control = nk, logFC = NA, PValue = NA, FDR = NA, p_used = NA,
          verdict = "untestable", note = sprintf("only %d case donors below 20%%", nc), stringsAsFactors = FALSE)
        next
      }
      cc <- droplevels(cond[keep]); X <- model.matrix(~ cc)
      e <- fit(m[, el[keep], drop = FALSE], X, cc, unique(cl$gene))[cl$gene[i], ]
      pv <- if (cl$p_type[i] == "nominal") e$PValue else e$FDR
      rows[[paste0("b", cl$claim_id[i])]] <- data.frame(analysis = "S6b DLB/PDD donors with striatal fraction < 20%",
        claim_id = cl$claim_id[i], n_case = nc, n_control = nk, logFC = e$logFC, PValue = e$PValue, FDR = e$FDR, p_used = pv,
        verdict = verdict(e$logFC, pv, cl$direction[i], cl$alpha[i], cl$min_abs_logfc[i]), note = "", stringsAsFactors = FALSE)
    }
  }
}
res <- do.call(rbind, rows)
print(res, row.names = FALSE)
write.table(res, file.path(OUT, "tables/sensitivity_chia_striatal_v3.tsv"), sep = "\t", quote = FALSE, row.names = FALSE)
writeLines(capture.output(sessionInfo()), file.path(OUT, "tables/sessionInfo_08_v3.txt"))
cat("DONE\n")
