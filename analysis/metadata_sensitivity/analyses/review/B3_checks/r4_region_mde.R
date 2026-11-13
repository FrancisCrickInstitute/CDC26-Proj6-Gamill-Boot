# Review of B3, part 4: (a) GSE263468's AD effect with region and chemistry in the model (library groups within donor),
# against B3's donor-summed unit; (b) minimum detectable interaction from B3's own standard errors.
.libPaths(c("Rlib", .libPaths()))
suppressPackageStartupMessages({ library(limma) })
C <- c("glut","gaba","astro","oligo","opc","micro","endo","vasc","tcell","epend")
NM <- c("glutamatergic neuron"="glut","GABAergic interneuron"="gaba","astrocyte"="astro","oligodendrocyte"="oligo",
        "oligodendrocyte precursor cell"="opc","microglial cell"="micro","endothelial cell"="endo",
        "brain vascular cell (mural/fibroblast)"="vasc","T cell"="tcell","ependymal cell"="epend")
LN2 <- log(2)
cs <- read.delim(gzfile("in/counts_sample.tsv.gz"), colClasses = "character", na.strings = character(0))
cs$n <- as.numeric(cs$n)
lf <- read.delim("in/b1/library_flags.tsv", colClasses = "character", na.strings = character(0))
lr <- read.delim("in/limma_results.tsv")
clr <- function(m) { l <- log(m + 0.5); sweep(l, 2, colMeans(l)) }
cat("== (a) GSE263468 All-nuclei libraries: AD effect (log2), donor-summed (B3) vs donor x region x chemistry units with covariates\n")
for (src in c("cus_all","fab_all","cla_all")) {
  x <- cs[cs$source == src & cs$study == "GSE263468" & cs$class != "EXCLUDED", ]
  x$cid <- NM[x$class]
  x <- merge(x, lf[, c("sample_id","region","chemistry","sort_flag","condition")], by = "sample_id")
  x <- x[x$sort_flag == "unsorted" & x$condition %in% c("AD","Control"), ]
  x$key <- paste(x$donor_id, x$region, x$chemistry, sep = "|")
  x$cid <- factor(x$cid, levels = C); w <- xtabs(n ~ key + cid, x); w <- w[rowSums(w) >= 200, ]
  meta <- unique(x[, c("key","donor_id","region","chemistry","condition")]); meta <- meta[match(rownames(w), meta$key), ]
  Y <- clr(t(unclass(w)))
  meta$condition <- factor(meta$condition, levels = c("Control","AD"))
  X <- model.matrix(~ condition + region + chemistry, meta)
  dc <- duplicateCorrelation(Y, X, block = meta$donor_id)$consensus.correlation
  eb <- eBayes(lmFit(Y, X, block = meta$donor_id, correlation = dc), robust = TRUE)
  X0 <- model.matrix(~ condition, meta)
  dc0 <- duplicateCorrelation(Y, X0, block = meta$donor_id)$consensus.correlation
  eb0 <- eBayes(lmFit(Y, X0, block = meta$donor_id, correlation = dc0), robust = TRUE)
  b3 <- lr[lr$source == src & lr$variant == "primary" & lr$analysis == "half" & lr$flag == "study:GSE263468" & lr$level == "only" & lr$model == "clr", ]
  b3 <- b3[match(C, b3$class), ]
  cat(sprintf("%s: %d units from %d donors; within-donor correlation %.2f (covariates) / %.2f (none)\n", src, nrow(meta), length(unique(meta$donor_id)), dc, dc0))
  print(data.frame(class = C, B3_donor_summed = round(b3$estimate / LN2, 2), B3_q = round(b3$q_bh, 3),
                   units_no_covariates = round(eb0$coefficients[, "conditionAD"] / LN2, 2),
                   units_region_chemistry = round(eb$coefficients[, "conditionAD"] / LN2, 2),
                   q_region_chemistry = round(p.adjust(eb$p.value[, "conditionAD"], "BH"), 3)), row.names = FALSE)
}

cat("\n== (b) minimum detectable interaction (log2), 80% power, from B3's interaction SEs (custom labels, CLR)\n")
cat("   alpha 0.05 two-sided = one class tested alone; alpha 0.005 = the BH threshold for one true effect among ten\n")
it <- lr[lr$analysis == "inter" & lr$model == "clr" & lr$source %in% c("cus_exc","cus_all"), ]
it$mde05 <- (qt(0.975, it$df_total) + qnorm(0.8)) * it$se / LN2
it$mde005 <- (qt(0.9975, it$df_total) + qnorm(0.8)) * it$se / LN2
ag <- aggregate(cbind(se = se / LN2, mde05, mde005) ~ pool + variant + flag, it, median)
ag <- ag[!grepl("GSE243292|GSE287652", ag$flag), ]
print(format(ag, digits = 2), row.names = FALSE)
cat("\n   per class, ALL pool, alpha 0.005:\n")
w <- reshape(it[it$pool == "all" & !grepl("GSE243292|GSE287652", it$flag), c("flag","class","mde005")], idvar = "flag", timevar = "class", direction = "wide")
names(w) <- sub("mde005.", "", names(w)); print(format(w, digits = 2), row.names = FALSE)
