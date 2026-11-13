.libPaths(c("../review_b3/Rlib", .libPaths()))
suppressPackageStartupMessages({library(limma); library(edgeR); library(data.table)})
grp <- fread("pb/exc/pb_groups_class13.tsv", colClasses = list(character = c("group_id", "sample_id")))
ex <- readLines("ref/exclude_gse327289_tauopathy_batch_controls.txt"); grp <- grp[!sample_id_harmonised %in% ex]
dt <- fread(cmd = "gzcat pb/exc/pb_class13__microglial_cell.tsv.gz"); m <- as.matrix(dt[, -1, with = FALSE]); m <- rowsum(m, dt$gene)
g <- grp[cell_type_label == "microglial cell" & condition %in% c("AD", "Control")]
M <- t(rowsum(t(m[, g$group_id]), g$donor_id)); meta <- g[, .(study = study[1], condition = condition[1], n = sum(n_cells)), by = donor_id][match(colnames(M), donor_id)]
k <- meta$n >= 10; M <- M[, k]; meta <- meta[k]
lc <- cpm(DGEList(M), log = TRUE, prior.count = 1)
genes <- c("LYVE1", "MRC1", "F13A1", "CD163", "SIGLEC1", "P2RY12", "CX3CR1", "SALL1", "TMEM119", "SPP1", "C3", "CD74", "PTPRC", "CLDN5", "PDGFRB")
out <- sapply(split(seq_len(ncol(lc)), paste(meta$study, meta$condition)), function(i) apply(lc[genes, i, drop = FALSE], 1, median))
print(round(out, 1))
