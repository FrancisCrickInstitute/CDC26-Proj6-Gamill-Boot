# Follow-up: B2's PVM (GSE327289) AD result. (1) reproduce 6 genes; (2) do they track residual microglial admixture?
# (3) refit on the authors' own PVM label (same donors, same batch restriction).
.libPaths(c("../review_b3/Rlib", .libPaths()))
suppressPackageStartupMessages({library(limma); library(edgeR); library(data.table)})
ex <- readLines("ref/exclude_gse327289_tauopathy_batch_controls.txt")
B2 <- fread(cmd = "gzcat v2/res/exc3_pvm_gse327289/full/microglial_cell.tsv.gz")
sig <- B2[adj.P.Val < 0.05][order(P.Value)]; cat("B2 PVM genes:\n"); print(sig[, .(gene, logFC = round(logFC, 2), FDR = signif(adj.P.Val, 2), logFC_edgeR = round(logFC_edgeR, 2), FDR_edgeR = signif(FDR_edgeR, 2))])
fitAD <- function(M, meta) { M0 <- M
  ge <- filterByExpr(DGEList(M), group = meta$condition); M <- M[ge, ]
  X <- model.matrix(~ condition, data = meta); dge <- normLibSizes(DGEList(M)); v <- voom(dge, X)
  f <- eBayes(lmFit(v, X), robust = TRUE); tt <- topTable(f, coef = 2, n = Inf, sort.by = "none"); tt$gene <- rownames(tt)
  list(tt = data.table(tt), lc = cpm(normLibSizes(DGEList(M0)), log = TRUE, prior.count = 1))
}
# (1) custom class in GSE327289
grp <- fread("pb/exc/pb_groups_class13.tsv", colClasses = list(character = c("group_id", "sample_id")))[!sample_id_harmonised %in% ex]
dt <- fread(cmd = "gzcat pb/exc/pb_class13__microglial_cell.tsv.gz"); m <- as.matrix(dt[, -1, with = FALSE]); m <- rowsum(m, dt$gene)
g <- grp[cell_type_label == "microglial cell" & study == "GSE327289" & condition %in% c("AD", "Control")]
M <- t(rowsum(t(m[, g$group_id]), g$donor_id)); meta <- g[, .(condition = condition[1], n = sum(n_cells)), by = donor_id][match(colnames(M), donor_id)]
k <- meta$n >= 10; M <- M[, k]; meta <- meta[k]; meta$condition <- factor(meta$condition, levels = c("Control", "AD"))
r1 <- fitAD(M, meta); cat("\n(1) reproduce, custom class: FDR<0.05 =", sum(r1$tt$adj.P.Val < 0.05), "\n")
# (2) residual microglia score (SALL1, CX3CR1, P2RY12, P2RY13) per donor; correlation with the 6 genes across donors
mg <- intersect(c("SALL1", "CX3CR1", "P2RY12", "P2RY13", "TMEM119"), rownames(r1$lc))
meta$mg <- colMeans(r1$lc[mg, ])
cat("(2) microglia score by condition (mean log2CPM of", mg, "):", round(tapply(meta$mg, meta$condition, mean), 2), " t-test P =", signif(t.test(mg ~ condition, meta)$p.value, 2), "\n")
cr <- sapply(sig$gene, function(x) cor(r1$lc[x, ], meta$mg)); cat("    correlation of each PVM gene with the microglia score across the 23 donors:\n"); print(round(cr, 2))
X2 <- model.matrix(~ condition + mg, data = meta); ge <- filterByExpr(DGEList(M), group = meta$condition)
v2 <- voom(normLibSizes(DGEList(M[ge, ])), X2); f2 <- eBayes(lmFit(v2, X2), robust = TRUE); t2 <- topTable(f2, coef = 2, n = Inf, sort.by = "none")
cat("    adjusted for the microglia score: FDR<0.05 =", sum(t2$adj.P.Val < 0.05), "; the 6 genes' logFC:", round(t2[sig$gene, "logFC"], 2), " FDR:", signif(t2[sig$gene, "adj.P.Val"], 2), "\n")
# (3) authors' PVM label
ga <- fread("pb/exc/pb_groups_author__orig_MajorCellType.tsv", colClasses = list(character = c("group_id", "sample_id")))[!sample_id_harmonised %in% ex]
da <- fread(cmd = "gzcat pb/exc/pb_author_orig_MajorCellType.tsv.gz"); ma <- as.matrix(da[, -1, with = FALSE]); ma <- rowsum(ma, da$gene)
ga <- ga[cell_type_label == "PVM" & condition %in% c("AD", "Control")]
Ma <- t(rowsum(t(ma[, ga$group_id]), ga$donor_id)); mta <- ga[, .(condition = condition[1], n = sum(n_cells)), by = donor_id][match(colnames(Ma), donor_id)]
k <- mta$n >= 10; Ma <- Ma[, k]; mta <- mta[k]; mta$condition <- factor(mta$condition, levels = c("Control", "AD"))
cat("\n(3) authors' PVM label: donors AD/Control =", table(mta$condition)[c("AD", "Control")], "; median nuclei", median(mta$n), "\n")
r3 <- fitAD(Ma, mta); cat("    FDR<0.05 =", sum(r3$tt$adj.P.Val < 0.05), "\n")
mg3 <- intersect(mg, rownames(r3$lc)); cat("    microglia score in authors' PVM by condition:", round(tapply(colMeans(r3$lc[mg3, ]), mta$condition, mean), 2), "\n")
j <- merge(r1$tt[, .(gene, lfc_custom = logFC)], r3$tt[, .(gene, lfc_author = logFC, FDR_author = adj.P.Val)], by = "gene")
cat("    r(logFC custom class, authors' PVM) over", nrow(j), "genes:", round(cor(j$lfc_custom, j$lfc_author), 2), "\n")
print(j[gene %in% sig$gene, .(gene, lfc_custom = round(lfc_custom, 2), lfc_author = round(lfc_author, 2), FDR_author = signif(FDR_author, 2))])
cat("    authors' PVM genes at FDR<0.05:", head(r3$tt[adj.P.Val < 0.05][order(P.Value), gene], 20), "\n")
