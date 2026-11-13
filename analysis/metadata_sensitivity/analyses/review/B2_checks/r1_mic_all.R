# Reviewer check: microglia (exc pool), GSE327289 vs rest interaction. Reproduce B2, then probe it.
.libPaths(c("../review_b3/Rlib", .libPaths()))
suppressPackageStartupMessages({library(limma); library(edgeR); library(data.table)})
pool <- "all"; cl <- "microglial cell"
grp <- fread(file.path("pb", pool, "pb_groups_class13.tsv"), colClasses = list(character = c("group_id", "sample_id")))
ex <- readLines("ref/exclude_gse327289_tauopathy_batch_controls.txt"); grp <- grp[!sample_id_harmonised %in% ex]
dt <- fread(cmd = paste("gzcat", shQuote(file.path("pb", pool, "pb_class13__microglial_cell.tsv.gz"))))
m <- as.matrix(dt[, -1, with = FALSE]); storage.mode(m) <- "double"; m <- rowsum(m, dt$gene)
g <- grp[cell_type_label == cl]
M <- t(rowsum(t(m[, g$group_id, drop = FALSE]), g$donor_id))
meta <- g[, .(study = study[1], condition = condition[1], n_cells = sum(n_cells), lib = sum(lib_size)), by = donor_id][match(colnames(M), donor_id)]
keep <- meta$condition %in% c("AD", "Control") & meta$n_cells >= 10; M <- M[, keep]; meta <- meta[keep]
inf <- meta[, .(nA = sum(condition == "AD"), nC = sum(condition == "Control")), by = study][nA > 0 & nC > 0, study]
k <- meta$study %in% inf; M <- M[, k]; meta <- meta[k]
ge <- filterByExpr(DGEList(M), group = meta$condition); M <- M[ge, ]
cat("units", ncol(M), "genes", nrow(M), "\n"); print(meta[, .N, by = .(study, condition)][order(study)])
study_mask <- function(M, study) { tot <- rowsum(t(M), study); (t(tot) > 0)[, match(study, rownames(tot)), drop = FALSE] * 1 }
fitit <- function(M, X, coef, study, qw = FALSE, vg = NULL) {
  nz <- rowSums(M) > 0; dge <- normLibSizes(DGEList(M[nz, ]))
  v <- if (qw) voomWithQualityWeights(dge, X, var.group = vg) else voom(dge, X)
  v$E[study_mask(dge$counts, study) == 0] <- NA
  fit <- lmFit(v, X); ok <- is.finite(fit$coefficients[, coef]) & is.finite(fit$sigma) & fit$df.residual > 0
  fit <- eBayes(fit[ok, ], robust = TRUE)
  tt <- topTable(fit, coef = coef, n = Inf, sort.by = "none"); tt$gene <- rownames(tt); list(tt = tt, fit = fit, v = v)
}
ad <- as.numeric(meta$condition == "AD"); st <- factor(meta$study)
s <- "GSE327289"
X <- cbind(model.matrix(~ st), condAD = ad, sxAD = as.numeric(meta$study == s) * ad)
r0 <- fitit(M, X, "sxAD", meta$study)
cat("\n(a) reproduce: genes FDR<0.05 for GSE327289 x AD:", sum(r0$tt$adj.P.Val < 0.05), "\n")
B2 <- fread(cmd = "gzcat res/all3_B/flags/microglial_cell__study_int_GSE327289.tsv.gz")
cat("    B2 file:", sum(B2$adj.P.Val < 0.05, na.rm = TRUE), " max |logFC diff| vs B2:", max(abs(r0$tt[B2$gene[is.finite(B2$logFC)], "logFC"] - B2$logFC[is.finite(B2$logFC)]), na.rm = TRUE), "\n")
sig <- r0$tt$gene[r0$tt$adj.P.Val < 0.05]
# per-study AD effects for these genes
Xs <- cbind(model.matrix(~ 0 + st), sapply(levels(st), function(l) as.numeric(meta$study == l) * ad)); colnames(Xs) <- c(paste0("int_", levels(st)), paste0("AD_", levels(st)))
nz <- rowSums(M) > 0; dge <- normLibSizes(DGEList(M[nz, ])); vs <- voom(dge, Xs); vs$E[study_mask(dge$counts, meta$study) == 0] <- NA
fs <- eBayes(lmFit(vs, Xs), robust = TRUE)
out <- data.table(gene = sig, int_logFC = r0$tt[sig, "logFC"], int_FDR = signif(r0$tt[sig, "adj.P.Val"], 2), round(fs$coefficients[sig, paste0("AD_", levels(st))], 2))
cat("\n(b) the interaction genes: per-study AD log2FC\n"); print(out[order(int_FDR)])
# sample-variance check: residual SD by study (gene-wise median of |residual| ratio)
X0 <- cbind(model.matrix(~ st), condAD = ad)
r1 <- fitit(M, X0, "condAD", meta$study)
res <- residuals(r1$fit, r1$v)
sdst <- sapply(levels(st), function(l) median(apply(res[, meta$study == l, drop = FALSE], 1, function(x) sqrt(mean(x^2, na.rm = TRUE))), na.rm = TRUE))
cat("\n(c) median per-gene RMS residual (log-CPM) by study, full model:\n"); print(round(sdst, 3))
r2 <- fitit(M, X, "sxAD", meta$study, qw = TRUE, vg = meta$study)
cat("(c) with voomWithQualityWeights(var.group = study): genes FDR<0.05 =", sum(r2$tt$adj.P.Val < 0.05, na.rm = TRUE), "\n")
print(round(tapply(r2$v$targets$sample.weights, meta$study, mean), 2))
r3 <- fitit(M, X, "sxAD", meta$study, qw = TRUE, vg = NULL)
cat("(c) with sample-level quality weights: genes FDR<0.05 =", sum(r3$tt$adj.P.Val < 0.05, na.rm = TRUE), "\n")
# edgeR QL on the same design
y <- normLibSizes(DGEList(M)); y <- estimateDisp(y, X); q <- glmQLFTest(glmQLFit(y, X, robust = TRUE), coef = "sxAD")
cat("(c) edgeR QL: genes FDR<0.05 =", sum(p.adjust(q$table$PValue, "BH") < 0.05), "\n")
# (d) PVM vs microglia marker balance per donor
lc <- cpm(normLibSizes(DGEList(M)), log = TRUE, prior.count = 1)
pvm <- intersect(c("LYVE1", "MRC1", "F13A1", "CD163", "SIGLEC1", "MS4A6A", "CD163L1"), rownames(lc))
mg <- intersect(c("P2RY12", "CX3CR1", "TMEM119", "SALL1", "P2RY13", "SLC2A5"), rownames(lc))
cat("\n(d) PVM markers used:", pvm, "; microglia markers:", mg, "\n")
meta$pvm_mg <- colMeans(lc[pvm, ]) - colMeans(lc[mg, ])
print(meta[, .(n = .N, pvm_minus_mg = round(mean(pvm_mg), 2), sd = round(sd(pvm_mg), 2)), by = .(study, condition)][order(study, condition)])
f <- lm(pvm_mg ~ 0 + study + study:I(condition == "AD"), data = meta); print(round(coef(summary(f))[grep("AD", rownames(coef(summary(f)))), ], 3))
# (e) does adjusting for the PVM score remove the interaction?
X2 <- cbind(X, pvm = meta$pvm_mg - ave(meta$pvm_mg, meta$study), lognuc = log(meta$n_cells) - ave(log(meta$n_cells), meta$study))
r4 <- fitit(M, X2, "sxAD", meta$study)
cat("\n(e) with within-study-centred PVM score and log(nuclei) as covariates: genes FDR<0.05 =", sum(r4$tt$adj.P.Val < 0.05, na.rm = TRUE), "\n")
cat("    of the original genes still at FDR<0.05:", sum(r4$tt[sig, "adj.P.Val"] < 0.05, na.rm = TRUE), "\n")
# (f) leave one GSE327289 donor out
lo <- sapply(which(meta$study == s), function(i) { j <- setdiff(seq_len(ncol(M)), i); Xj <- X[j, ]; Xj <- Xj[, colSums(abs(Xj)) > 0]
  sum(fitit(M[, j], Xj, "sxAD", meta$study[j])$tt$adj.P.Val < 0.05, na.rm = TRUE) })
cat("\n(f) leave one GSE327289 donor out, genes FDR<0.05:", sort(lo), "\n")
cat("    donor dropped -> count:\n"); print(data.table(donor = meta$donor_id[meta$study == s], cond = meta$condition[meta$study == s], n = lo)[order(n)])
# depth by condition in GSE327289 vs others
cat("\n(g) microglial nuclei per donor (median) by study x condition\n"); print(meta[, .(nuc = as.numeric(median(n_cells)), lib_M = round(median(lib) / 1e6, 2)), by = .(study, condition)][order(study, condition)])
fwrite(out, "out_mic_gse327289_genes_all.tsv", sep = "\t")
