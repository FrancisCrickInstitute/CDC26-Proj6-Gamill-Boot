# Follow-up: OPC x leave out GSE138852 ("matters" in both pools under the version 2 rule). Reproduce, show the genes,
# GSE138852's OPC depth, and leave one GSE138852 library out.
.libPaths(c("../review_b3/Rlib", .libPaths()))
suppressPackageStartupMessages({library(limma); library(edgeR); library(data.table)})
ex <- readLines("ref/exclude_gse327289_tauopathy_batch_controls.txt")
study_mask <- function(M, study) { tot <- rowsum(t(M), study); (t(tot) > 0)[, match(study, rownames(tot)), drop = FALSE] * 1 }
fitit <- function(M, X, coef, study) {
  nz <- rowSums(M) > 0; dge <- normLibSizes(DGEList(M[nz, ])); v <- voom(dge, X); v$E[study_mask(dge$counts, study) == 0] <- NA
  fit <- lmFit(v, X); ok <- is.finite(fit$coefficients[, coef]) & is.finite(fit$sigma) & fit$df.residual > 0
  fit <- eBayes(fit[ok, ], robust = TRUE); tt <- topTable(fit, coef = coef, n = Inf, sort.by = "none"); tt$gene <- rownames(tt); tt }
for (pool in c("exc", "all")) {
  grp <- fread(file.path("pb", pool, "pb_groups_class13.tsv"), colClasses = list(character = c("group_id", "sample_id")))[!sample_id_harmonised %in% ex]
  dt <- fread(cmd = paste0("gzcat pb/", pool, "/pb_class13__oligodendrocyte_precursor_cell.tsv.gz")); m <- as.matrix(dt[, -1, with = FALSE]); m <- rowsum(m, dt$gene)
  g <- grp[cell_type_label == "oligodendrocyte precursor cell"]
  M <- t(rowsum(t(m[, g$group_id]), g$donor_id))
  meta <- g[, .(study = study[1], condition = condition[1], n = sum(n_cells), lib = sum(lib_size)), by = donor_id][match(colnames(M), donor_id)]
  k <- meta$condition %in% c("AD", "Control") & meta$n >= 10; M <- M[, k]; meta <- meta[k]
  inf <- meta[, .(a = sum(condition == "AD"), c = sum(condition == "Control")), by = study][a > 0 & c > 0, study]
  k <- meta$study %in% inf; M <- M[, k]; meta <- meta[k]
  M <- M[filterByExpr(DGEList(M), group = meta$condition), ]
  ad <- as.numeric(meta$condition == "AD"); st <- factor(meta$study); s <- "GSE138852"
  X <- cbind(model.matrix(~ st), condAD = ad, sxAD = as.numeric(meta$study == s) * ad)
  tt <- fitit(M, X, "sxAD", meta$study); sig <- tt[tt$adj.P.Val < 0.05, ]
  cat("\n==", pool, ": GSE138852 x AD genes FDR<0.05 =", nrow(sig), ":", paste(sig$gene, round(sig$logFC, 2), collapse = "; "), "\n")
  cat("   GSE138852 OPC units (pooled libraries):\n"); print(meta[study == s, .(donor_id, condition, nuclei = n, UMIs = lib)])
  cat("   median OPC nuclei per unit, other studies:", median(meta[study != s, n]), "\n")
  lc <- cpm(normLibSizes(DGEList(M)), log = TRUE, prior.count = 1)
  if (nrow(sig)) { cat("   log2CPM of these genes in GSE138852's units:\n"); print(round(lc[sig$gene, meta$study == s, drop = FALSE], 1)) }
  lo <- sapply(which(meta$study == s), function(i) { j <- setdiff(seq_len(ncol(M)), i); Xj <- X[j, ]; Xj <- Xj[, colSums(abs(Xj)) > 0]
    sum(fitit(M[, j], Xj, "sxAD", meta$study[j])$adj.P.Val < 0.05, na.rm = TRUE) })
  cat("   leave one GSE138852 unit out -> genes:", paste(meta$donor_id[meta$study == s], lo, sep = ": ", collapse = "; "), "\n")
}
