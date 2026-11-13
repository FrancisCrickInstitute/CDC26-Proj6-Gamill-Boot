# Review of B3, part 5: is the GSE263468 PMI x condition interaction a chemistry effect?
# Units: donor x region x chemistry groups of All-nuclei libraries; CLR; donor as block.
.libPaths(c("Rlib", .libPaths()))
suppressPackageStartupMessages({ library(limma) })
C <- c("glut","gaba","astro","oligo","opc","micro","endo","vasc","tcell","epend")
NM <- c("glutamatergic neuron"="glut","GABAergic interneuron"="gaba","astrocyte"="astro","oligodendrocyte"="oligo",
        "oligodendrocyte precursor cell"="opc","microglial cell"="micro","endothelial cell"="endo",
        "brain vascular cell (mural/fibroblast)"="vasc","T cell"="tcell","ependymal cell"="epend")
LN2 <- log(2)
cs <- read.delim(gzfile("in/counts_sample.tsv.gz"), colClasses = "character", na.strings = character(0)); cs$n <- as.numeric(cs$n)
lf <- read.delim("in/b1/library_flags.tsv", colClasses = "character", na.strings = character(0))
df <- read.delim("in/b1/donor_flags.tsv", colClasses = "character", na.strings = character(0))
clr <- function(m) { l <- log(m + 0.5); sweep(l, 2, colMeans(l)) }
for (src in c("cus_all","fab_all","cla_all")) {
  x <- cs[cs$source == src & cs$study == "GSE263468" & cs$class != "EXCLUDED", ]
  x$cid <- factor(NM[x$class], levels = C)
  x <- merge(x, lf[, c("sample_id","region","chemistry","sort_flag","condition")], by = "sample_id")
  x <- x[x$sort_flag == "unsorted" & x$condition %in% c("AD","Control"), ]
  x$key <- paste(x$donor_id, x$region, x$chemistry, sep = "|")
  w <- xtabs(n ~ key + cid, x); w <- w[rowSums(w) >= 200, ]
  meta <- unique(x[, c("key","donor_id","region","chemistry","condition")]); meta <- meta[match(rownames(w), meta$key), ]
  meta$pmi <- df$pmi_flag_ALL[match(meta$donor_id, df$donor_id)]
  meta <- meta[meta$pmi %in% c("ge_median","lt_median"), ]; w <- w[meta$key, ]
  Y <- clr(t(unclass(w)))
  meta$AD <- as.numeric(meta$condition == "AD"); meta$LO <- as.numeric(meta$pmi == "lt_median")
  meta$v3 <- as.numeric(meta$chemistry == "10x_3p_v3"); meta$v2 <- as.numeric(meta$chemistry == "10x_3p_v2")
  res <- list()
  for (nm in c("no covariates", "+ region + chemistry")) {
    X <- if (nm == "no covariates") model.matrix(~ AD + LO + AD:LO, meta) else model.matrix(~ AD + LO + AD:LO + region + chemistry, meta)
    dc <- duplicateCorrelation(Y, X, block = meta$donor_id)$consensus.correlation
    eb <- eBayes(lmFit(Y, X, block = meta$donor_id, correlation = dc), robust = TRUE)
    res[[nm]] <- sprintf("%+.2f (q %.3f)", eb$coefficients[, "AD:LO"] / LN2, p.adjust(eb$p.value[, "AD:LO"], "BH"))
  }
  cat(sprintf("\n%s: %d library-group units, %d donors\n", src, nrow(meta), length(unique(meta$donor_id))))
  print(data.frame(class = C, res, check.names = FALSE), row.names = FALSE)
}
