# Review of B5: reproduce full-data fits; alternative analyses that bear on the verdicts.
.libPaths(c("../review_b3/Rlib", .libPaths()))
suppressPackageStartupMessages({ library(edgeR); library(DESeq2) })
FORCE <- 10
donors <- read.delim("nemo_tables/donors.tsv", stringsAsFactors = FALSE, na.strings = c("", "NA"))
claims <- read.delim("nemo_tables/claim_mapping.tsv", stringsAsFactors = FALSE, na.strings = c("", "NA"))
full <- rbind(read.delim("nemo_tables/full_results_primary_chiagrubmanrodrigueznguyen.tsv"),
              read.delim("nemo_tables/full_results_primary_estrella.tsv"), read.delim("nemo_tables/full_results_primary_farrell.tsv"))
pbc <- list()
load_pb <- function(g) {
  if (is.null(pbc[[g]])) {
    cnt <- as.matrix(read.delim(gzfile(sprintf("pb/%s_counts.tsv.gz", g)), row.names = 1, check.names = FALSE))
    cd <- read.delim(sprintf("pb/%s_coldata.tsv", g), stringsAsFactors = FALSE)
    pbc[[g]] <<- list(cnt = cnt, cd = cd)
  }
  pbc[[g]]
}
donor_pb <- function(g, group, keep_sample = NULL) {
  p <- load_pb(g); cd <- p$cd[p$cd$group == group, ]
  if (!is.null(keep_sample)) cd <- cd[keep_sample(cd$sample_id), ]
  ds <- unique(cd$donor_id)
  m <- sapply(ds, function(d) rowSums(p$cnt[, cd$column[cd$donor_id == d], drop = FALSE]))
  list(m = m, n = tapply(cd$n_cells, cd$donor_id, sum)[ds])
}
edger <- function(m, X, coef, fg, genes) {
  y <- DGEList(m); keep <- filterByExpr(y, group = fg) | (rownames(m) %in% genes & rowSums(m) >= FORCE)
  y <- normLibSizes(y[keep, , keep.lib.sizes = FALSE])
  tt <- topTags(glmQLFTest(glmQLFit(y, X, robust = TRUE), coef = coef), n = Inf, sort.by = "none")$table
  tt[genes, c("logFC", "PValue", "FDR")]
}
deseq <- function(m, coldata, design, name, genes) {
  dds <- DESeqDataSetFromMatrix(round(m), coldata, design)
  dds <- dds[rowSums(counts(dds)) >= 10, ]
  dds <- suppressMessages(DESeq(dds, quiet = TRUE))
  r <- results(dds, name = name)
  data.frame(gene = genes, log2FC = r[genes, "log2FoldChange"], p = r[genes, "pvalue"], padj = r[genes, "padj"])
}
condition_set <- function(unit, keep_sample = NULL, min_cells = 10, group = NULL) {
  cl <- claims[claims$unit == unit, ][1, ]
  pb <- donor_pb(cl$study, if (is.null(group)) cl$group else group, keep_sample)
  D <- donors[donors$study == cl$study, ]
  el <- D$donor_id[D$diag %in% c(cl$case, cl$control)]
  el <- el[el %in% names(pb$n)[pb$n >= min_cells]]
  cond <- factor(ifelse(D$diag[match(el, D$donor_id)] == cl$case, "case", "control"), levels = c("control", "case"))
  list(m = pb$m[, el, drop = FALSE], cond = cond, donors = el, D = D[match(el, D$donor_id), ], n = pb$n[el])
}

cat("== 1. reproduce B5's full-data claim-gene fits (edgeR QL, ~ condition)\n")
units <- unique(claims$unit[claims$status %in% c("testable", "adapted") & claims$type == "condition"])
rep_rows <- list()
for (u in units) {
  s <- condition_set(u); if (sum(s$cond == "case") < 3 || sum(s$cond == "control") < 3) next
  g <- unique(claims$gene[claims$unit == u])
  r <- edger(s$m, model.matrix(~ s$cond), 2, s$cond, g)
  for (cid in claims$claim_id[claims$unit == u]) {
    gg <- claims$gene[claims$claim_id == cid]; f <- full[full$claim_id == cid, ]
    rep_rows[[cid]] <- data.frame(claim_id = cid, logFC = r[gg, "logFC"], P = r[gg, "PValue"], b5_logFC = f$logFC, b5_P = f$PValue)
  }
}
R1 <- do.call(rbind, rep_rows)
cat(sprintf("%d claims refitted; max |logFC diff| %.2e; max |P diff| %.2e\n", nrow(R1), max(abs(R1$logFC - R1$b5_logFC)), max(abs(R1$P - R1$b5_P))))

cat("\n== 2. Chia: with sex in the design, as the paper's stated model\n")
for (u in grep("^chia", units, value = TRUE)) {
  s <- condition_set(u); sex <- factor(s$D$flag_sex)
  g <- unique(claims$gene[claims$unit == u]); cid <- claims$claim_id[claims$unit == u]
  r0 <- edger(s$m, model.matrix(~ s$cond), 2, s$cond, g)
  r1 <- edger(s$m, model.matrix(~ sex + s$cond), 3, s$cond, g)
  cat(sprintf("%-26s %s  case/control %d/%d  sexes case %s control %s | no sex: logFC %+.2f P %.4f | with sex: logFC %+.2f P %.4f\n",
              u, g, sum(s$cond == "case"), sum(s$cond == "control"), paste(table(sex[s$cond == "case"]), collapse = "/"),
              paste(table(sex[s$cond == "control"]), collapse = "/"), r0$logFC, r0$PValue, r1$logFC, r1$PValue))
}

cat("\n== 3. Rodriguez-Rodriguez: the paper's own method (DESeq2 on the same donor pseudobulks)\n")
for (u in grep("^rodriguez", units, value = TRUE)) {
  s <- condition_set(u); g <- unique(claims$gene[claims$unit == u])
  cd <- data.frame(cond = s$cond, row.names = colnames(s$m))
  dr <- deseq(s$m, cd, ~ cond, "cond_case_vs_control", g)
  for (cid in claims$claim_id[claims$unit == u]) {
    gg <- claims$gene[claims$claim_id == cid]; f <- full[full$claim_id == cid, ]; x <- dr[dr$gene == gg, ]
    cat(sprintf("%-18s %-10s edgeR logFC %+.2f FDR %.3f (%s) | DESeq2 log2FC %+.2f padj %.3g p %.3g | paper %s\n", cid, gg, f$logFC, f$FDR,
                f$verdict, x$log2FC, x$padj, x$p, claims$paper_effect[claims$claim_id == cid]))
  }
}

cat("\n== 4. Estrella: controls' second library (the 'MG' tauopathy sub-study samples) dropped\n")
u <- "estrella_CapEC_AD_vs_Control"; g <- unique(claims$gene[claims$unit == u])
s0 <- condition_set(u); s1 <- condition_set(u, keep_sample = function(x) !grepl("MG$", x))
r0 <- edger(s0$m, model.matrix(~ s0$cond), 2, s0$cond, g); r1 <- edger(s1$m, model.matrix(~ s1$cond), 2, s1$cond, g)
print(data.frame(gene = g, summed_logFC = round(r0$logFC, 2), summed_FDR = signif(r0$FDR, 2), H_only_logFC = round(r1$logFC, 2), H_only_FDR = signif(r1$FDR, 2)), row.names = FALSE)
# is the MG batch itself different? within the 5 controls with both, MG library vs H library (paired)
p <- load_pb("GSE327289"); cd <- p$cd[p$cd$group == "Capillary EC", ]; two <- names(which(table(cd$donor_id) == 2))
cd2 <- cd[cd$donor_id %in% two, ]; m2 <- p$cnt[, cd2$column]
bat <- factor(ifelse(grepl("MG$", cd2$sample_id), "MG", "H"), levels = c("H", "MG")); dn <- factor(cd2$donor_id)
rb <- edger(m2, model.matrix(~ dn + bat), ncol(model.matrix(~ dn + bat)), bat, g)
cat("Same 5 controls, MG library against H library (paired), claim genes: logFC ", paste(sprintf("%s %+.2f", g, rb$logFC), collapse = "; "), "\n")

cat("\n== 5. Grubman claims marked untestable that the paper states for a broad class (adaptations, 3 vs 3 libraries)\n")
for (x in list(c("grubman_mg_AD_vs_Control", "type:astro", "C3", "up", "C11: 'C3 was upregulated in AD astrocytes ... specifically in a2'"),
               c("grubman_mg_AD_vs_Control", "type:OPC", "APOE", "down", "C12: 'APOE was downregulated in AD OPC (O1)'"),
               c("grubman_mg_AD_vs_Control", "type:endo", "HLA-E", "up", "C01 with a 2-nucleus floor"),
               c("grubman_mg_AD_vs_Control", "type:endo", "MEF2C", "up", "C02 with a 2-nucleus floor"),
               c("grubman_mg_AD_vs_Control", "type:endo", "NFKBIA", "up", "C03 with a 2-nucleus floor"))) {
  s <- condition_set(x[1], group = x[2], min_cells = if (x[2] == "type:endo") 2 else 10)
  r <- edger(s$m, model.matrix(~ s$cond), 2, s$cond, x[3])
  cat(sprintf("%-60s cells/library %s: logFC %+.2f, P %.3g, FDR %.3g (claimed %s; registry alpha 0.01, |logFC| > 0.5)\n", x[5],
              paste(round(s$n), collapse = ","), r$logFC, r$PValue, r$FDR, x[4]))
}
write.csv(R1, "out_full_refit.csv", row.names = FALSE)
