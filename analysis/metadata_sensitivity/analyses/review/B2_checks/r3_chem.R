# Reviewer check: is the ALL chemistry x AD interaction (paired, GSE263468) a Drop-seq vs 10x v2 contrast?
.libPaths(c("../review_b3/Rlib", .libPaths()))
suppressPackageStartupMessages({library(limma); library(edgeR); library(data.table)})
grp <- fread("pb/all/pb_groups_class13.tsv", colClasses = list(character = c("group_id", "sample_id")))
lf <- fread("ref/b1/library_flags.tsv")[, .(sample_id_harmonised = sample_id, chemistry, region, sort_fraction)]
grp <- merge(grp, lf, by = "sample_id_harmonised")
for (cl in c("GABAergic interneuron", "glutamatergic neuron")) {
  f <- paste0("pb/all/pb_class13__", gsub(" ", "_", cl), ".tsv.gz")
  dt <- fread(cmd = paste("gzcat", f)); m <- as.matrix(dt[, -1, with = FALSE]); m <- rowsum(m, dt$gene)
  g <- grp[cell_type_label == cl & donor_id == "GSE263468_D50" & region == "Prefrontal cortex (BA9)"]
  a <- rowSums(m[, g[chemistry == "10x_3p_v2", group_id], drop = FALSE]); b <- rowSums(m[, g[chemistry == "dropseq", group_id], drop = FALSE])
  cat(cl, ": D50 BA9 nuclei v2 =", sum(g[chemistry == "10x_3p_v2", n_cells]), " Drop-seq =", sum(g[chemistry == "dropseq", n_cells]), "\n")
  y <- normLibSizes(DGEList(cbind(v2 = a, ds = b))); lc <- cpm(y, log = TRUE, prior.count = 2)
  chem <- lc[, "v2"] - lc[, "ds"]
  I <- fread(cmd = paste0("gzcat res/all3_A/flags/", gsub(" ", "_", cl), "__chemistry_interaction.tsv.gz"))
  I <- I[is.finite(logFC) & gene %in% names(chem)]
  sig <- I[adj.P.Val < 0.05]
  cat("  interaction genes FDR<0.05:", nrow(sig), "\n")
  cat("  r(interaction logFC, D50 v2 - Drop-seq logFC), all", nrow(I), "genes:", round(cor(I$logFC, chem[I$gene]), 2),
      "; FDR<0.05 genes:", round(cor(sig$logFC, chem[sig$gene]), 2),
      "; same sign:", round(mean(sign(sig$logFC) == sign(chem[sig$gene])), 2), "\n")
  # the same for the region and sort interactions (should not track chemistry)
  for (fl in c("region", "sort")) {
    J <- fread(cmd = paste0("gzcat res/all3_A/flags/", gsub(" ", "_", cl), "__", fl, "_interaction.tsv.gz"))[is.finite(logFC) & gene %in% names(chem)]
    cat("  control:", fl, "interaction logFC vs the same chemistry contrast: r =", round(cor(J$logFC, chem[J$gene]), 2), "\n")
  }
}
