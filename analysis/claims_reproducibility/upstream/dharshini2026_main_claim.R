#!/usr/bin/env Rscript
# =============================================================================================
# Main claim test: Dharshini et al. 2026, Nat Commun 17:2223 (doi:10.1038/s41467-026-68920-4)
#
# CLAIM   KCNIP4 is upregulated in resilient Ex5 (L4 IT) neurons at early AD stages
#         ('early' = intermediate vs low pathology), in both BA17 and BA9.
# SOURCE  Abstract; Results "Increased KCNIP4 expression is associated with resilience in AD";
#         Fig 6a (high-confidence DE heatmap), Fig 7b.
# PAPER   'High-confidence' DE gene = significant in the MAST/lme4 mixed model
#         (zlm ~ condition + (1|donor) + cngeneson + Assay + Age + Sex + RIN + total_counts,
#          method='glmer'; expressed in >20% of nuclei in a group, |logFC| > 0.1, FDR < 0.05)
#         AND in either bootstrap resampling (100 x 50% of nuclei, same call in >= 20/100)
#         or pseudobulk DESeq2 (BH padj < 0.05). The exact effect size is in Supplementary Data 9.
#
# One file. Works on the paper's data (GSE263468 / CELLxGENE release, which carry the authors'
# Author_Annotation labels) or your own, from two starting points:
#
#   1. Neuronal subtypes labelled (uses your labels as they are):
#        Rscript dharshini2026_main_claim.R --input data.h5ad --celltype-col Author_Annotation \
#           --target Ex5 --group-col pathology --low Low --intermediate Intermediate --high High \
#           --region-col region --donor-col donor
#
#   2. Only excitatory neurons labelled: the script clusters them (Seurat, the paper's 30 PCs and
#      resolution 1.0) and calls Ex5 from the paper's Ex5 markers. KCNIP4 is NOT among those
#      markers, so the test cannot pass just because of how Ex5 was picked. Check the printed table.
#        ... --celltype-col celltype --excit-label Excitatory   (instead of --target)
#
# Same script, other claims: --target Ex2, --comparison late, --regions BA9, --genes CSMD1,GRIN2A
# ('--genes all' tests every expressed gene, as the paper did; this is what the job array runs).
#
# Input: .h5ad (raw counts in layers/counts, raw/X or X) or .rds (SingleCellExperiment / Seurat).
# Outputs (--outdir): main_claim_verdict.csv (one row per region, skill verdict format),
#   de_results_<target>_<comparison>_<region>.csv (all tested genes), run_info.json.
# Composition check (Ex5 relatively preserved in high vs low pathology): --mode composition.
# =============================================================================================

suppressPackageStartupMessages({
  library(optparse); library(Matrix)
})

PAPER <- list(gene = "KCNIP4", target = "Ex5", min_genes = 300, max_pct_mito = 5,
              min_pct_expr = 0.20, min_abs_logfc = 0.1, fdr = 0.05, boot_frac = 0.5,
              boot_min_hits = 0.20, pb_min_nuclei = 20, excit_pcs = 30, excit_res = 1.0)
# Ex5 markers from Results / Methods (top cluster markers + CUX2/RORB). KCNIP4 deliberately absent.
EX5_MARKERS <- c("EYA4", "KCNH8", "LAMA3", "VAV3", "KCNIP1", "TRPC3", "CUX2", "RORB")

opt <- parse_args(OptionParser(option_list = list(
  make_option("--input", help = ".h5ad or .rds"),
  make_option("--counts", default = "auto", help = "auto | X | raw | layer name [default %default]"),
  make_option("--gene-col", default = NULL, help = "var column with gene symbols (e.g. feature_name)"),
  make_option("--celltype-col", default = "Author_Annotation"),
  make_option("--target", default = PAPER$target, help = "label of the tested subtype [default %default]"),
  make_option("--excit-label", default = NULL, help = "route 2: label of excitatory neurons to cluster"),
  make_option("--ex5-clusters", default = NULL, help = "route 2: override which clusters are Ex5 (comma list)"),
  make_option("--group-col", default = "pathology"),
  make_option("--low", default = "low"), make_option("--intermediate", default = "intermediate"),
  make_option("--high", default = "high"),
  make_option("--comparison", default = "early", help = "early (intermediate vs low) | late (high vs intermediate)"),
  make_option("--region-col", default = "region"),
  make_option("--regions", default = "BA17,BA9", help = "comma list; 'all' = ignore region"),
  make_option("--donor-col", default = "donor"),
  make_option("--covariates", default = "Assay,Age,Sex,RIN", help = "obs columns; missing ones are dropped with a warning"),
  make_option("--genes", default = PAPER$gene, help = "comma list, or 'all' (paper; needed for a true FDR)"),
  make_option("--bootstrap", type = "integer", default = 0, help = "iterations (paper: 100) [default off]"),
  make_option("--no-pseudobulk", action = "store_true", default = FALSE),
  make_option("--skip-qc", action = "store_true", default = FALSE),
  make_option("--cores", type = "integer", default = 1),
  make_option("--mode", default = "de", help = "de | composition"),
  make_option("--outdir", default = "dharshini2026_main_claim_out"),
  make_option("--seed", type = "integer", default = 1)
)), convert_hyphens_to_underscores = TRUE)
if (is.null(opt$input)) stop("--input is required")
dir.create(opt$outdir, showWarnings = FALSE, recursive = TRUE)
set.seed(opt$seed)
info <- list(paper = "Dharshini 2026 Nat Commun 17:2223", params = PAPER, args = opt, notes = character())
note <- function(...) { msg <- paste0(...); message("NOTE: ", msg); info$notes <<- c(info$notes, msg) }

# ---------------------------------------------------------------------------------- load data
read_h5ad <- function(path, which, gene_col) {
  suppressPackageStartupMessages(library(hdf5r))
  h <- H5File$new(path, mode = "r"); on.exit(h$close_all())
  read_vec <- function(o) {                     # any anndata 1-D encoding -> R vector
    if (!inherits(o, "H5Group")) return(o$read())
    nm <- names(o)
    if (all(c("categories", "codes") %in% nm)) {  # categorical (categories may itself be encoded)
      cats <- as.character(read_vec(o[["categories"]])); codes <- o[["codes"]]$read()
      return(ifelse(codes < 0, NA, cats[pmax(codes, 0) + 1]))
    }
    if (all(c("values", "mask") %in% nm)) {      # nullable int/bool/string arrays
      v <- o[["values"]]$read(); v[as.logical(o[["mask"]]$read())] <- NA; return(v)
    }
    NULL
  }
  read_df <- function(g) {                       # anndata >= 0.8 dataframe group
    idx <- h5attr(g, "_index"); cols <- setdiff(names(g), c(idx, "__categories"))
    df <- data.frame(row.names = as.character(read_vec(g[[idx]])))
    for (cn in cols) {
      v <- tryCatch(read_vec(g[[cn]]), error = function(e) NULL)
      if (!is.null(v) && length(v) == nrow(df)) df[[cn]] <- v
    }
    df
  }
  if (!"obs" %in% names(h) || !inherits(h[["obs"]], "H5Group"))
    stop("obs is not in the anndata >= 0.8 layout; re-save the file with a recent anndata")
  obs <- read_df(h[["obs"]])
  read_mat <- function(o, ncell, ngene) {        # returns genes x cells
    if (inherits(o, "H5Group")) {
      enc <- h5attr(o, "encoding-type")
      x <- o[["data"]]$read(); i <- o[["indices"]]$read(); p <- o[["indptr"]]$read()
      if (enc == "csr_matrix")   # cells x genes CSR == genes x cells CSC
        return(sparseMatrix(i = i + 1, p = p, x = as.numeric(x), dims = c(ngene, ncell)))
      m <- sparseMatrix(i = i + 1, p = p, x = as.numeric(x), dims = c(ncell, ngene))
      return(t(m))
    }
    m <- o$read(); if (nrow(m) == ncell) m <- t(m); Matrix(m, sparse = TRUE)
  }
  pick <- which
  if (pick == "auto") pick <- if ("layers" %in% names(h) && "counts" %in% names(h[["layers"]])) "counts"
                              else if ("raw" %in% names(h)) "raw" else "X"
  if (pick == "raw") { var <- read_df(h[["raw/var"]]); obj <- h[["raw/X"]] }
  else { var <- read_df(h[["var"]]); obj <- if (pick == "X") h[["X"]] else h[["layers"]][[pick]] }
  m <- read_mat(obj, nrow(obs), nrow(var))
  genes <- if (!is.null(gene_col)) as.character(var[[gene_col]]) else rownames(var)
  dimnames(m) <- list(make.unique(genes), rownames(obs))
  list(counts = m, obs = obs, source = paste0("h5ad:", pick))
}
read_rds <- function(path) {
  o <- readRDS(path)
  if (inherits(o, "SingleCellExperiment"))
    return(list(counts = as(SummarizedExperiment::assay(o, "counts"), "dgCMatrix"),
                obs = as.data.frame(SummarizedExperiment::colData(o)), source = "sce:counts"))
  if (inherits(o, "Seurat")) {
    m <- tryCatch(SeuratObject::LayerData(o, layer = "counts"),
                  error = function(e) SeuratObject::GetAssayData(o, slot = "counts"))
    return(list(counts = as(m, "dgCMatrix"), obs = o@meta.data, source = "seurat:counts"))
  }
  stop("unsupported .rds object: ", class(o)[1])
}
dat <- if (grepl("\\.h5ad$", opt$input)) read_h5ad(opt$input, opt$counts, opt$gene_col) else read_rds(opt$input)
counts <- dat$counts; obs <- dat$obs
if (any(abs(counts@x - round(counts@x)) > 1e-6)) stop("matrix is not raw counts (non-integer values); use --counts")
info$counts_source <- dat$source
message(sprintf("loaded %d genes x %d nuclei (%s)", nrow(counts), ncol(counts), dat$source))

need <- c(opt$celltype_col, opt$group_col, opt$donor_col)
if (opt$regions != "all") need <- c(need, opt$region_col)
miss <- setdiff(need, colnames(obs)); if (length(miss)) stop("missing obs columns: ", paste(miss, collapse = ", "))

# ------------------------------------------------------------------------- QC (paper Methods)
if (!opt$skip_qc) {
  ng <- Matrix::colSums(counts > 0)
  mt <- grepl("^MT-", toupper(rownames(counts)))
  pmt <- if (any(mt)) 100 * Matrix::colSums(counts[mt, , drop = FALSE]) / pmax(Matrix::colSums(counts), 1) else 0
  keep <- ng >= PAPER$min_genes & pmt <= PAPER$max_pct_mito
  info$qc <- c(before = ncol(counts), after = sum(keep))
  message(sprintf("QC (>= %d genes, <= %d%% mito): %d -> %d nuclei", PAPER$min_genes, PAPER$max_pct_mito, ncol(counts), sum(keep)))
  counts <- counts[, keep]; obs <- obs[keep, , drop = FALSE]
}
ct <- as.character(obs[[opt$celltype_col]])

# ------------------------------------------- route 2: call Ex5 from excitatory clusters (Seurat)
if (!is.null(opt$excit_label)) {
  if (!requireNamespace("Seurat", quietly = TRUE)) stop("route 2 needs the Seurat package")
  suppressPackageStartupMessages(library(Seurat))
  ex <- which(ct == opt$excit_label)
  if (length(ex) < 200) stop("fewer than 200 cells labelled ", opt$excit_label)
  so <- CreateSeuratObject(counts[, ex], meta.data = obs[ex, , drop = FALSE])
  so <- NormalizeData(so, verbose = FALSE); so <- FindVariableFeatures(so, nfeatures = 2000, verbose = FALSE)
  so <- ScaleData(so, verbose = FALSE)
  so <- RunPCA(so, npcs = PAPER$excit_pcs, verbose = FALSE)
  so <- FindNeighbors(so, dims = 1:PAPER$excit_pcs, verbose = FALSE)
  so <- FindClusters(so, resolution = PAPER$excit_res, verbose = FALSE)
  cl <- as.character(Idents(so))
  mk <- intersect(EX5_MARKERS, rownames(so))
  if (length(mk) < 3) stop("fewer than 3 Ex5 markers present: ", paste(mk, collapse = ","))
  e <- as.matrix(GetAssayData(so, layer = "data")[mk, , drop = FALSE])
  tab <- t(sapply(split(seq_along(cl), cl), function(ix) rowMeans(e[, ix, drop = FALSE])))
  z <- scale(tab); score <- rowMeans(z, na.rm = TRUE)
  # all clusters scoring >= 75% of the best (over-clustering often splits Ex5); --ex5-clusters overrides
  chosen <- if (!is.null(opt$ex5_clusters)) strsplit(opt$ex5_clusters, ",")[[1]] else names(score)[score > 0 & score >= 0.75 * max(score)]
  out <- data.frame(cluster = rownames(tab), n = as.integer(table(cl)[rownames(tab)]), round(tab, 3),
                    ex5_score = round(score, 2), called_Ex5 = rownames(tab) %in% chosen)
  out <- out[order(-out$ex5_score), ]
  write.csv(out, file.path(opt$outdir, "ex5_calling.csv"), row.names = FALSE)
  message("Ex5 calling (KCNIP4 not used); check before trusting the verdict:")
  print(out, row.names = FALSE)
  ct[ex] <- ifelse(cl %in% chosen, opt$target, paste0("excit_cl", cl))
  note("route 2: Ex5 called from excitatory clusters ", paste(chosen, collapse = ","),
       " by Ex5 marker score; single-dataset Seurat clustering, not the paper's Harmony-integrated Leiden")
}

regions <- if (opt$regions == "all") "all" else strsplit(opt$regions, ",")[[1]]
reg_of <- if (opt$regions == "all") rep("all", ncol(counts)) else as.character(obs[[opt$region_col]])
grp <- as.character(obs[[opt$group_col]])

# ------------------------------------------------------------------- composition mode (extra)
if (opt$mode == "composition") {
  suppressPackageStartupMessages(library(betareg))
  neuron <- grepl("^(Ex|In)[0-9]+", ct) | ct == opt$target
  res <- do.call(rbind, lapply(regions, function(r) {
    sel <- neuron & (reg_of == r | r == "all") & grp %in% c(opt$low, opt$high)
    d <- aggregate(list(is_t = ct[sel] == opt$target), list(donor = obs[[opt$donor_col]][sel], group = grp[sel]),
                   function(v) c(frac = mean(v), n = length(v)))
    d <- data.frame(donor = d$donor, group = factor(d$group, c(opt$low, opt$high)), frac = d$is_t[, "frac"], n = d$is_t[, "n"])
    d$y <- (d$frac * (nrow(d) - 1) + 0.5) / nrow(d)          # Smithson-Verkuilen squeeze into (0,1)
    f <- betareg(y ~ group, data = d, type = "BC")
    co <- summary(f)$coefficients$mean[2, ]
    data.frame(region = r, comparison = "high vs low", n_donors = nrow(d),
               mean_frac_low = mean(d$frac[d$group == opt$low]), mean_frac_high = mean(d$frac[d$group == opt$high]),
               coef = co[1], p = co[4], verdict = ifelse(co[1] > 0 & co[4] < 0.05, "reproduced",
                                                  ifelse(co[1] > 0, "direction_only", ifelse(co[4] < 0.05, "contradicted", "not_reproduced"))))
  }))
  res$paper <- ifelse(res$region == "BA9", "increased; scCODA log2FC 1.75, GLMM FDR 0.008",
                      ifelse(res$region == "BA17", "increased; scCODA log2FC 0.46, GLMM p 0.06 (n.s.)", ""))
  write.csv(res, file.path(opt$outdir, "composition_verdict.csv"), row.names = FALSE)
  print(res, row.names = FALSE)
  message("NOTE: betareg on donor proportions (the preprint's test); the published paper used scCODA and a beta GLMM.")
  quit(save = "no")
}

# ------------------------------------------------------------------------- DE (paper Methods)
suppressPackageStartupMessages({ library(MAST); library(DESeq2) })
options(mc.cores = opt$cores)
cmp <- switch(opt$comparison, early = c(ref = opt$low, case = opt$intermediate),
              late = c(ref = opt$intermediate, case = opt$high), stop("--comparison must be early or late"))
cmp_label <- if (opt$comparison == "early") "intermediate vs low" else "high vs intermediate"
covs_req <- strsplit(opt$covariates, ",")[[1]]
genes_req <- if (opt$genes == "all") "all" else strsplit(opt$genes, ",")[[1]]
if (!identical(genes_req, "all"))
  note("only ", paste(genes_req, collapse = ","), " tested: FDR is over these genes, not genome-wide; use --genes all for the paper's FDR")

fit_mast <- function(cnt, meta, genes) {
  # paper: zlm(~ condition + (1|donor) + cngeneson + Assay + Age + Sex + RIN + total_counts, method='glmer')
  lib <- Matrix::colSums(cnt)
  passenger <- character()
  if (length(genes) == 1) {                      # MAST drops a dimension with one gene: fit a passenger alongside
    others <- setdiff(rownames(cnt), genes)
    passenger <- others[which.max(Matrix::rowMeans(cnt[others, , drop = FALSE] > 0))]
    genes <- c(genes, passenger)
  }
  meta$cngeneson <- as.numeric(scale(Matrix::colSums(cnt > 0)))
  meta$total_counts <- as.numeric(scale(lib))
  logm <- as.matrix(log2(t(t(cnt[genes, , drop = FALSE]) / lib * 1e6) + 1))  # log2(CPM+1), MAST convention
  sca <- suppressMessages(FromMatrix(logm, cData = meta, fData = data.frame(primerid = genes, row.names = genes),
                                     check_sanity = FALSE))
  fixed <- c("cngeneson", covs_use, "total_counts")
  form <- as.formula(paste("~ condition +", paste(fixed, collapse = " + "), "+ (1 | donor)"))
  zf <- suppressMessages(suppressWarnings(zlm(form, sca, method = "glmer", ebayes = FALSE,
                                              strictConvergence = FALSE, parallel = opt$cores > 1)))
  s <- suppressMessages(suppressWarnings(summary(zf, doLRT = "conditioncase", parallel = opt$cores > 1)))$datatable
  h <- s[s$component == "H" & s$contrast == "conditioncase", c("primerid", "Pr(>Chisq)")]
  l <- s[s$component == "logFC" & s$contrast == "conditioncase", c("primerid", "coef")]
  m <- merge(as.data.frame(h), as.data.frame(l), by = "primerid", all = TRUE)
  names(m) <- c("gene", "pval", "logFC")
  m <- m[!m$gene %in% passenger, , drop = FALSE]
  m$padj <- p.adjust(m$pval, "BH")
  m$sig <- !is.na(m$padj) & m$padj < PAPER$fdr & abs(m$logFC) > PAPER$min_abs_logfc
  list(res = m, formula = paste(deparse(form), collapse = ""))
}

run_region <- function(r) {
  sel <- ct == opt$target & (reg_of == r | r == "all") & grp %in% cmp
  if (sum(sel) == 0) return(list(row = data.frame(region = r, verdict = "untestable",
                                                  reason = "no nuclei for this target/region/groups")))
  cnt <- counts[, sel, drop = FALSE]
  meta <- data.frame(condition = factor(ifelse(grp[sel] == cmp["case"], "case", "ref"), c("ref", "case")),
                     donor = factor(obs[[opt$donor_col]][sel]), row.names = colnames(cnt))
  covs_use <<- character()
  for (cv in covs_req) {
    if (!cv %in% colnames(obs)) { note("covariate ", cv, " not in obs; dropped"); next }
    v <- obs[[cv]][sel]
    if (length(unique(v[!is.na(v)])) < 2) { note("covariate ", cv, " constant in ", r, "; dropped"); next }
    meta[[cv]] <- if (is.numeric(v)) as.numeric(scale(v)) else factor(v)
    covs_use <<- c(covs_use, cv)
  }
  meta <- meta[complete.cases(meta), , drop = FALSE]; cnt <- cnt[, rownames(meta), drop = FALSE]
  nd <- tapply(meta$donor, meta$condition, function(x) length(unique(x)))
  message(sprintf("\n[%s] %s %s: %d nuclei (%s %d, %s %d), donors ref %d / case %d", r, opt$target, cmp_label, ncol(cnt),
                  cmp["ref"], sum(meta$condition == "ref"), cmp["case"], sum(meta$condition == "case"), nd["ref"], nd["case"]))
  if (any(is.na(nd)) || any(nd < 2)) return(list(row = data.frame(region = r, verdict = "untestable",
                                                                  reason = "fewer than 2 donors in a group")))
  # paper filter: expressed in > 20% of nuclei in at least one condition
  pct <- sapply(levels(meta$condition), function(l) Matrix::rowMeans(cnt[, meta$condition == l, drop = FALSE] > 0))
  expressed <- rownames(cnt)[apply(pct, 1, max) > PAPER$min_pct_expr]
  genes <- if (identical(genes_req, "all")) expressed else intersect(genes_req, expressed)
  absent <- setdiff(if (identical(genes_req, "all")) character() else genes_req, rownames(cnt))
  low_expr <- setdiff(intersect(genes_req, rownames(cnt)), expressed)
  if (length(genes) == 0) {
    why <- if (length(absent)) "gene not in data" else "gene expressed in <= 20% of nuclei in both groups (paper filter)"
    return(list(row = data.frame(region = r, verdict = "untestable", reason = why)))
  }
  mast <- fit_mast(cnt, meta, genes); de <- mast$res
  de$pct_ref <- pct[de$gene, "ref"]; de$pct_case <- pct[de$gene, "case"]

  # pseudobulk DESeq2 (paper: pyDESeq2 0.3.5; R DESeq2 here)
  de$pb_logFC <- NA; de$pb_padj <- NA
  if (!opt$no_pseudobulk) {
    pb <- sapply(split(seq_len(ncol(cnt)), meta$donor), function(ix) Matrix::rowSums(cnt[, ix, drop = FALSE]))
    cd <- data.frame(condition = meta$condition[match(colnames(pb), meta$donor)], row.names = colnames(pb))
    keep_pb <- rownames(cnt)[Matrix::rowSums(cnt > 0) >= PAPER$pb_min_nuclei]   # paper: expressed in >= 20 nuclei
    dds <- DESeqDataSetFromMatrix(round(pb[keep_pb, , drop = FALSE]), cd, ~ condition)
    dds <- tryCatch(DESeq(dds, quiet = TRUE), error = function(e) { note("DESeq2 failed in ", r, ": ", conditionMessage(e)); NULL })
    if (!is.null(dds)) {
      pr <- as.data.frame(results(dds, contrast = c("condition", "case", "ref")))
      de$pb_logFC <- pr[de$gene, "log2FoldChange"]; de$pb_padj <- pr[de$gene, "padj"]
    }
  }
  de$pb_sig <- !is.na(de$pb_padj) & de$pb_padj < PAPER$fdr & sign(de$pb_logFC) == sign(de$logFC)

  # bootstrap (paper: 100 x 50% of nuclei, same significant call in >= 20 of 100)
  de$boot_hits <- NA
  if (opt$bootstrap > 0) {
    hits <- setNames(numeric(nrow(de)), de$gene)
    for (b in seq_len(opt$bootstrap)) {
      ix <- unlist(lapply(split(seq_len(ncol(cnt)), meta$condition), function(v) sample(v, ceiling(length(v) * PAPER$boot_frac))))
      rb <- tryCatch(fit_mast(cnt[, ix], droplevels(meta[ix, , drop = FALSE]), de$gene)$res, error = function(e) NULL)
      if (is.null(rb)) next
      rb <- rb[match(de$gene, rb$gene), ]
      hits <- hits + as.numeric((rb$sig & sign(rb$logFC) == sign(de$logFC)) %in% TRUE)
      if (b %% 10 == 0) message(sprintf("  bootstrap %d/%d", b, opt$bootstrap))
    }
    de$boot_hits <- as.numeric(hits)
  }
  de$boot_sig <- !is.na(de$boot_hits) & de$boot_hits >= PAPER$boot_min_hits * max(opt$bootstrap, 1)
  de$high_confidence <- de$sig & (de$pb_sig | de$boot_sig)

  comp_str <- paste0(cmp_label, ", ", r)
  out <- data.frame(gene = de$gene, cell_type = opt$target, comparison = comp_str, logFC = de$logFC,
                    pval = de$pval, padj = de$padj, method = "MAST zlm glmer (1|donor)",
                    pct_ref = de$pct_ref, pct_case = de$pct_case, pb_logFC = de$pb_logFC, pb_padj = de$pb_padj,
                    boot_hits = de$boot_hits, high_confidence = de$high_confidence)
  write.csv(out, file.path(opt$outdir, sprintf("de_results_%s_%s_%s.csv", opt$target, opt$comparison, r)), row.names = FALSE)

  g <- if (identical(genes_req, "all")) PAPER$gene else genes_req[1]
  if (!g %in% de$gene) return(list(row = data.frame(region = r, verdict = "untestable",
                                                    reason = "claim gene filtered out (<= 20% expressed)"), formula = mast$formula))
  x <- de[de$gene == g, ]
  verdict <- if (x$sig && x$logFC > 0) "reproduced" else if (x$logFC > 0) "direction_only" else if (x$sig) "contradicted" else "not_reproduced"
  list(formula = mast$formula, row = data.frame(
    region = r, claim_id = "DHARSHINI2026_MAIN", gene = g, paper_cell_type = PAPER$target, data_cell_type = opt$target,
    claimed_direction = "up", comparison = comp_str, observed_logFC = x$logFC, observed_padj = x$padj,
    observed_direction = ifelse(x$logFC > 0, "up", "down"), pct_ref = round(x$pct_ref, 3), pct_case = round(x$pct_case, 3),
    pseudobulk_log2FC = x$pb_logFC, pseudobulk_padj = x$pb_padj, bootstrap_hits = x$boot_hits,
    high_confidence = x$high_confidence, n_nuclei = ncol(cnt), n_donors_ref = nd["ref"], n_donors_case = nd["case"],
    verdict = verdict, reason = ""))
}

covs_use <- character()
results <- lapply(regions, run_region)
rows <- lapply(results, `[[`, "row")
allcols <- unique(unlist(lapply(rows, names)))
verdicts <- do.call(rbind, lapply(rows, function(d) { d[setdiff(allcols, names(d))] <- NA; d[allcols] }))
write.csv(verdicts, file.path(opt$outdir, "main_claim_verdict.csv"), row.names = FALSE)
info$mast_formula <- unique(unlist(lapply(results, `[[`, "formula")))
info$versions <- list(R = R.version.string, MAST = as.character(packageVersion("MAST")),
                      lme4 = as.character(packageVersion("lme4")), DESeq2 = as.character(packageVersion("DESeq2")))
info$verdicts <- verdicts
if (requireNamespace("jsonlite", quietly = TRUE))
  jsonlite::write_json(info, file.path(opt$outdir, "run_info.json"), auto_unbox = TRUE, pretty = TRUE, null = "null")

g <- if (identical(genes_req, "all")) PAPER$gene else genes_req[1]
cat(sprintf("\nCLAIM   %s up in %s, %s (paper: high-confidence DE in BA17 and BA9)\n", g, opt$target, cmp_label))
for (i in seq_len(nrow(verdicts))) {
  v <- verdicts[i, ]
  if (v$verdict == "untestable") { cat(sprintf("OURS    [%s] untestable: %s\n", v$region, v$reason)); next }
  cat(sprintf("OURS    [%s] MAST logFC %.2f, FDR %.2e | pseudobulk log2FC %s, padj %s | high-confidence: %s\n",
              v$region, v$observed_logFC, v$observed_padj,
              ifelse(is.na(v$pseudobulk_log2FC), "NA", sprintf("%.2f", v$pseudobulk_log2FC)),
              ifelse(is.na(v$pseudobulk_padj), "NA", sprintf("%.2e", v$pseudobulk_padj)), v$high_confidence))
}
cat(sprintf("VERDICT %s\n", paste(sprintf("%s: %s", verdicts$region, toupper(verdicts$verdict)), collapse = "; ")))
