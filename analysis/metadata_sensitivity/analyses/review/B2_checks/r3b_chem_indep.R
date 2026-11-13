# Same check with a v2 - Drop-seq contrast from donors outside the AD/control analysis (Intermediate: D30, D57, D92; BA9)
.libPaths(c("../review_b3/Rlib", .libPaths()))
suppressPackageStartupMessages({library(limma); library(edgeR); library(data.table)})
grp <- fread("pb/all/pb_groups_class13.tsv", colClasses = list(character = c("group_id", "sample_id")))
lf <- fread("ref/b1/library_flags.tsv")[, .(sample_id_harmonised = sample_id, chemistry, region, sort_fraction)]
grp <- merge(grp, lf, by = "sample_id_harmonised")
dons <- c("GSE263468_D30", "GSE263468_D57", "GSE263468_D92")
for (cl in c("GABAergic interneuron", "glutamatergic neuron")) {
  dt <- fread(cmd = paste0("gzcat pb/all/pb_class13__", gsub(" ", "_", cl), ".tsv.gz")); m <- as.matrix(dt[, -1, with = FALSE]); m <- rowsum(m, dt$gene)
  cols <- list(); lab <- c()
  for (d in dons) for (ch in c("10x_3p_v2", "dropseq")) {
    g <- grp[cell_type_label == cl & donor_id == d & region == "Prefrontal cortex (BA9)" & chemistry == ch]
    cols[[paste(d, ch)]] <- rowSums(m[, g$group_id, drop = FALSE])
  }
  M <- do.call(cbind, cols); y <- normLibSizes(DGEList(M)); lc <- cpm(y, log = TRUE, prior.count = 2)
  chem <- rowMeans(lc[, grep("v2", colnames(lc))] - lc[, grep("dropseq", colnames(lc))])
  I <- fread(cmd = paste0("gzcat res/all3_A/flags/", gsub(" ", "_", cl), "__chemistry_interaction.tsv.gz"))[is.finite(logFC) & gene %in% names(chem)]
  sig <- I[adj.P.Val < 0.05]
  cat(cl, ": r(interaction logFC, v2 - Drop-seq in 3 Intermediate donors) all genes", round(cor(I$logFC, chem[I$gene]), 2),
      "; FDR<0.05 genes", round(cor(sig$logFC, chem[sig$gene]), 2), "; same sign", round(mean(sign(sig$logFC) == sign(chem[sig$gene])), 2), "\n")
}
