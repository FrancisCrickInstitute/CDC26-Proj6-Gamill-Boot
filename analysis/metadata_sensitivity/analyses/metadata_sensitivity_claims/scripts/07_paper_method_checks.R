# B5 step 07 (v2, POST HOC sensitivity, chosen after the results and the review were seen):
# the papers' own model choices on B5's donor pseudobulks, full data only.
#   Chia 2025: edgeR QL as in the primary, plus sex, the covariate the paper's stated model uses (~ sex + condition).
#   Rodriguez-Rodriguez 2025: DESeq2 Wald, ~ condition, the paper's stated method (genes with >= 10 counts in total).
# Each claim scored with the registry's rule (alpha, logFC floor; nominal P for Chia and Rodriguez C03).
.libPaths(c(Sys.getenv("R_LIBS_USER"), .libPaths()))
suppressPackageStartupMessages({ library(edgeR); library(DESeq2) })
OUT <- "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_claims"
claims <- read.delim(file.path(OUT, "inputs/v2/claim_mapping.tsv"), stringsAsFactors = FALSE, na.strings = c("", "NA"))
donors <- read.delim(file.path(OUT, "inputs/v2/donors.tsv"), stringsAsFactors = FALSE, na.strings = c("", "NA"))
FORCE <- 10; MIN_CELLS <- 10
load_pb <- function(g) {
  d <- if (file.exists(file.path(OUT, "work/pb_v2", paste0(g, "_counts.tsv.gz")))) "work/pb_v2" else "work/pb"
  list(cnt = as.matrix(read.delim(gzfile(file.path(OUT, d, paste0(g, "_counts.tsv.gz"))), row.names = 1, check.names = FALSE)),
       cd = read.delim(file.path(OUT, d, paste0(g, "_coldata.tsv")), stringsAsFactors = FALSE))
}
unit_data <- function(u) {
  cl <- claims[claims$unit == u, ][1, ]; p <- load_pb(cl$study); cd <- p$cd[p$cd$group == cl$group, ]
  ds <- unique(cd$donor_id)
  m <- sapply(ds, function(d) rowSums(p$cnt[, cd$column[cd$donor_id == d], drop = FALSE]))
  n <- tapply(cd$n_cells, cd$donor_id, sum)[ds]
  D <- donors[donors$study == cl$study, ]
  el <- D$donor_id[D$diag %in% c(cl$case, cl$control)]; el <- el[el %in% names(n)[n >= MIN_CELLS]]
  Dm <- D[match(el, D$donor_id), ]
  list(m = m[, el, drop = FALSE], cond = factor(ifelse(Dm$diag == cl$case, "case", "control"), levels = c("control", "case")),
       sex = factor(Dm$flag_sex), cl = claims[claims$unit == u, ])
}
verdict <- function(lfc, p, dir, alpha, minlfc) {
  if (is.na(lfc) || is.na(p)) return("untestable")
  same <- if (dir == "up") lfc > 0 else lfc < 0; sig <- p < alpha && abs(lfc) > minlfc
  if (same && sig) "reproduced" else if (same) "direction_only" else if (sig) "contradicted" else "not_reproduced"
}
rows <- list()
for (u in unique(claims$unit[grepl("^chia", claims$unit)])) {
  s <- unit_data(u); genes <- unique(s$cl$gene)
  y <- DGEList(s$m); keep <- filterByExpr(y, group = s$cond) | (rownames(s$m) %in% genes & rowSums(s$m) >= FORCE)
  y <- normLibSizes(y[keep, , keep.lib.sizes = FALSE]); X <- model.matrix(~ s$sex + s$cond)
  tt <- topTags(glmQLFTest(glmQLFit(y, X, robust = TRUE), coef = ncol(X)), n = Inf, sort.by = "none")$table
  for (i in seq_len(nrow(s$cl))) {
    c1 <- s$cl[i, ]; e <- tt[c1$gene, ]; p <- if (c1$p_type == "nominal") e$PValue else e$FDR
    rows[[c1$claim_id]] <- data.frame(claim_id = c1$claim_id, analysis = "Chia with sex (edgeR QL, ~ sex + condition)",
      n_case = sum(s$cond == "case"), n_control = sum(s$cond == "control"),
      sexes = paste0("case F", sum(s$sex[s$cond == "case"] == "female"), "/M", sum(s$sex[s$cond == "case"] == "male"),
                     ", control F", sum(s$sex[s$cond == "control"] == "female"), "/M", sum(s$sex[s$cond == "control"] == "male")),
      logFC = e$logFC, PValue = e$PValue, FDR = e$FDR, p_used = p,
      verdict = verdict(e$logFC, p, c1$direction, c1$alpha, c1$min_abs_logfc), stringsAsFactors = FALSE)
  }
}
for (u in unique(claims$unit[grepl("^rodriguez", claims$unit)])) {
  s <- unit_data(u); genes <- unique(s$cl$gene)
  dds <- DESeqDataSetFromMatrix(round(s$m), data.frame(cond = s$cond, row.names = colnames(s$m)), ~ cond)
  dds <- dds[rowSums(counts(dds)) >= 10, ]
  dds <- DESeq(dds, quiet = TRUE)
  r <- results(dds, name = "cond_case_vs_control")
  for (i in seq_len(nrow(s$cl))) {
    c1 <- s$cl[i, ]; lfc <- r[c1$gene, "log2FoldChange"]; pv <- r[c1$gene, "pvalue"]; pa <- r[c1$gene, "padj"]
    p <- if (c1$p_type == "nominal") pv else pa
    rows[[c1$claim_id]] <- data.frame(claim_id = c1$claim_id, analysis = "Rodriguez-Rodriguez with DESeq2 (Wald, ~ condition)",
      n_case = sum(s$cond == "case"), n_control = sum(s$cond == "control"), sexes = "",
      logFC = lfc, PValue = pv, FDR = pa, p_used = p,
      verdict = verdict(lfc, p, c1$direction, c1$alpha, c1$min_abs_logfc), stringsAsFactors = FALSE)
  }
}
res <- do.call(rbind, rows)
print(res, row.names = FALSE)
write.table(res, file.path(OUT, "tables/sensitivity_paper_methods_v2.tsv"), sep = "\t", quote = FALSE, row.names = FALSE)
writeLines(capture.output(sessionInfo()), file.path(OUT, "tables/sessionInfo_07_v2.txt"))
cat("DONE\n")
