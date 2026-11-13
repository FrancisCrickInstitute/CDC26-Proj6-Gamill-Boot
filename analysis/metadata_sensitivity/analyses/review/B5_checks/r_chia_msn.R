.libPaths(c("../review_b3/Rlib", .libPaths())); suppressPackageStartupMessages(library(edgeR))
cnt <- as.matrix(read.delim(gzfile("pb/GSE303823_counts.tsv.gz"), row.names = 1, check.names = FALSE))
cd <- read.delim("pb/GSE303823_coldata.tsv"); msn <- read.delim("gse303823_neuron_check.tsv"); msn <- msn[msn$source == "cus_exc", ]
msn$frac <- msn$n_hit / msn$n
for (g in list(c("Microglia", "MSR1"), c("Oligodendrocyte", "HSPA1A"))) {
  c2 <- cd[cd$group == g[1], ]; m <- sapply(unique(c2$donor_id), function(d) rowSums(cnt[, c2$column[c2$donor_id == d], drop = FALSE]))
  y <- normLibSizes(DGEList(m)); lc <- cpm(y, log = TRUE, prior.count = 1)[g[2], ]
  dd <- data.frame(donor = names(lc), logcpm = lc, msn = msn$frac[match(names(lc), msn$donor_id)], grp = sub("GSE303823_([A-Z]+)_.*", "\\1", names(lc)))
  dd$tier <- ifelse(dd$grp %in% c("DLB", "PDD"), ifelse(dd$msn >= 0.2, "DLB/PDD MSN>=20%", "DLB/PDD MSN<20%"), dd$grp)
  cat("\n==", g[2], "in", g[1], "(log2 CPM by group)\n"); print(aggregate(logcpm ~ tier, dd, function(x) round(c(mean = mean(x), n = length(x)), 2)))
  s <- dd[dd$grp %in% c("DLB", "PDD"), ]; ct <- cor.test(s$logcpm, s$msn, method = "spearman", exact = FALSE)
  cat(sprintf("Within DLB/PDD (n=%d): Spearman rho(log2 CPM, MSN-like fraction) = %.2f, p = %.3f\n", nrow(s), ct$estimate, ct$p.value))
}
