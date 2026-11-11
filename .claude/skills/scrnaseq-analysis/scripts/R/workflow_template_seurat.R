#!/usr/bin/env Rscript
# End-to-end scRNA-seq workflow template (Seurat v5/v6 + Bioconductor helpers), stages 1-7.
#
# Copy into the project, fill the PARAMETERS block, run stage by stage. Each stage saves its
# object. CHECKPOINT comments mark where a human must look before continuing. Reasoning for
# every choice is in the skill's references/ directory.
#
# Requirements: Seurat >= 5.2 (Leiden via leidenbase), SingleCellExperiment, scuttle,
# scDblFinder >= 1.20 (dbr.per1k argument; Bioconductor >= 3.20), harmony (optional),
# SingleR + celldex (optional), edgeR >= 4.2, clustree (optional), presto (optional, speed).
#
# QC note: this route flags on log counts, log genes and mito %. The top-20-gene fraction
# used by the Python route is available via scuttle::perCellQCMetrics(percent.top = 20)
# if you want all four metrics.

suppressPackageStartupMessages({
  library(Seurat); library(SingleCellExperiment); library(scuttle); library(scDblFinder)
})
SKILL_SCRIPTS <- "PATH/TO/skill/scripts/R"       # set to the skill's scripts/R directory
source(file.path(SKILL_SCRIPTS, "qc_utils.R"))
source(file.path(SKILL_SCRIPTS, "pseudobulk_edger.R"))   # defines to_sce, make_pseudobulk, run_pseudobulk_de

# ----------------------------------------------------------------------------- PARAMETERS
SAMPLE_SHEET <- "sample_sheet.csv"   # columns: sample, path, condition, batch, donor, sex, ...
OUT <- "processed"; dir.create(OUT, showWarnings = FALSE)
SPECIES <- "human"; IS_NUCLEI <- FALSE; SEED <- 0
DOUBLET_PER_1K <- 0.008              # 0.004 for 10x HT / GEM-X
REMOVE_DOUBLETS_NOW <- TRUE          # FALSE: keep flagged cells, remove doublet clusters at stage 4
MAD_NMADS <- 5; MT_NMADS <- 3; MT_MIN_PCT <- if (IS_NUCLEI) 1 else 8
MIN_CELLS_PER_GENE <- 20
N_HVG <- 2000; N_PCS <- 30; K_PARAM <- 20; RESOLUTIONS <- c(0.2, 0.5, 1, 2)
BATCH_KEY <- "sample"; INTEGRATE <- NULL   # NULL | "harmony" | "rpca"  (decide at stage 5)
CONDITION_KEY <- "condition"; CONTRAST <- c("disease", "control"); DE_COVARIATES <- c("sex")
set.seed(SEED)

# =============================================================================== STAGE 1
samples <- read.csv(SAMPLE_SHEET, stringsAsFactors = FALSE)
mt_pattern <- if (SPECIES == "human") "^MT-" else "^mt-"
objs <- lapply(seq_len(nrow(samples)), function(i) {
  m <- Read10X_h5(file.path(samples$path[i], "filtered_feature_bc_matrix.h5"))
  if (is.list(m)) m <- m[["Gene Expression"]]
  o <- CreateSeuratObject(m, project = samples$sample[i], min.cells = 0, min.features = 100)
  for (col in colnames(samples)) o[[col]] <- samples[[col]][i]
  o[["percent.mt"]] <- PercentageFeatureSet(o, pattern = mt_pattern)
  o[["percent.ribo"]] <- PercentageFeatureSet(o, pattern = "^R[Pp][SsLl]\\d")
  o[["percent.hb"]] <- PercentageFeatureSet(o, pattern = "^H[Bb][^Pp]")
  # ================================================================= STAGE 2 (per sample)
  # doublets per capture, before heavy QC filtering
  sce <- SingleCellExperiment(list(counts = LayerData(o, assay = "RNA", layer = "counts")))
  sce <- scDblFinder(sce, dbr.per1k = DOUBLET_PER_1K)
  o$doublet_score <- sce$scDblFinder.score; o$doublet_class <- sce$scDblFinder.class
  message("[load] ", samples$sample[i], ": ", ncol(o), " cells; doublets: ",
          sum(o$doublet_class == "doublet"))
  o
})
obj <- merge(objs[[1]], y = objs[-1], add.cell.ids = samples$sample)   # per-sample layers
rm(objs)

md <- obj@meta.data
md$log1p_nCount <- log1p(md$nCount_RNA); md$log1p_nFeature <- log1p(md$nFeature_RNA)
obj$qc_outlier <- flag_outliers_mad(md, "sample",
  metrics = c(log1p_nCount = MAD_NMADS, log1p_nFeature = MAD_NMADS),
  mt_col = "percent.mt", mt_nmads = MT_NMADS, mt_min_pct = MT_MIN_PCT)
print(qc_summary(obj@meta.data, "sample", "qc_outlier"))
p <- VlnPlot(obj, c("nCount_RNA", "nFeature_RNA", "percent.mt"), group.by = "sample",
             pt.size = 0, log = TRUE)
ggplot2::ggsave(file.path(OUT, "02_qc_by_sample.png"), p, width = 12, height = 4)
# CHECKPOINT: inspect per-sample distributions and the table; explain any sample losing >20%.
obj <- subset(obj, subset = qc_outlier == FALSE)
if (REMOVE_DOUBLETS_NOW) obj <- subset(obj, subset = doublet_class == "singlet")
saveRDS(obj, file.path(OUT, "02_qc.rds"))

# =============================================================================== STAGE 3
# CellCycleScoring (AddModuleScore) needs a single joined "data" layer, so score on the
# joined object, then split by sample again so HVGs are found per sample.
obj <- JoinLayers(obj)
obj <- NormalizeData(obj, normalization.method = "LogNormalize", scale.factor = 1e4)
if (SPECIES == "human")
  obj <- CellCycleScoring(obj, s.features = cc.genes.updated.2019$s.genes,
                          g2m.features = cc.genes.updated.2019$g2m.genes, set.ident = FALSE)
obj[["RNA"]] <- split(obj[["RNA"]], f = obj$sample)   # per-sample counts/data layers
obj <- FindVariableFeatures(obj, selection.method = "vst", nfeatures = N_HVG)
technical <- grep("^(MT-|mt-|R[Pp][SsLl]\\d|H[Bb][^Pp]|MALAT1|Malat1)", VariableFeatures(obj), value = TRUE)
VariableFeatures(obj) <- setdiff(VariableFeatures(obj), technical)
obj <- ScaleData(obj, scale.max = 10)           # vars.to.regress = NULL by default (see 03)

# =============================================================================== STAGE 4
obj <- RunPCA(obj, npcs = 50, seed.use = SEED)
ggplot2::ggsave(file.path(OUT, "04_elbow.png"), ElbowPlot(obj, ndims = 50))
obj <- FindNeighbors(obj, reduction = "pca", dims = 1:N_PCS, k.param = K_PARAM)
for (r in RESOLUTIONS) obj <- FindClusters(obj, algorithm = 4, resolution = r, random.seed = SEED)
obj <- RunUMAP(obj, reduction = "pca", dims = 1:N_PCS, seed.use = SEED)
p <- DimPlot(obj, group.by = c("sample", CONDITION_KEY, if (SPECIES == "human") "Phase", "RNA_snn_res.1"), ncol = 4) /
     FeaturePlot(obj, c("doublet_score", "percent.mt", "nCount_RNA"), ncol = 3)
ggplot2::ggsave(file.path(OUT, "04_overview_unintegrated.png"), p, width = 16, height = 10)
saveRDS(obj, file.path(OUT, "04_clustered_unintegrated.rds"))
# CHECKPOINT: batch effect present? QC-driven clusters? Decide INTEGRATE; record why.

# =============================================================================== STAGE 5
# Reduction names follow references/00: "harmony" or "integrated.rpca". Integrated clusters
# get their own graph name so the unintegrated RNA_snn_res.* columns are kept for comparison.
CLUSTER_KEY <- "RNA_snn_res.1"
if (!is.null(INTEGRATE)) {
  method <- switch(INTEGRATE, harmony = HarmonyIntegration, rpca = RPCAIntegration)
  red <- switch(INTEGRATE, harmony = "harmony", rpca = "integrated.rpca")
  obj <- IntegrateLayers(obj, method = method, orig.reduction = "pca",
                         new.reduction = red, verbose = FALSE)
  obj <- FindNeighbors(obj, reduction = red, dims = 1:N_PCS, k.param = K_PARAM,
                       graph.name = c("int_nn", "int_snn"))
  for (r in RESOLUTIONS) obj <- FindClusters(obj, graph.name = "int_snn", algorithm = 4,
                                             resolution = r, random.seed = SEED)
  obj <- RunUMAP(obj, reduction = red, dims = 1:N_PCS, seed.use = SEED)
  CLUSTER_KEY <- "int_snn_res.1"
  p <- DimPlot(obj, group.by = c("sample", CONDITION_KEY, CLUSTER_KEY), ncol = 3)
  ggplot2::ggsave(file.path(OUT, "05_overview_integrated.png"), p, width = 15, height = 5)
  saveRDS(obj, file.path(OUT, "05_integrated.rds"))
}
obj <- JoinLayers(obj)                          # required before markers / DE / export

# =============================================================================== STAGE 6
Idents(obj) <- CLUSTER_KEY
mk <- FindAllMarkers(obj, test.use = "wilcox", only.pos = TRUE, min.pct = 0.25,
                     logfc.threshold = 0.5)     # p-values rank only; see 06
write.csv(mk, file.path(OUT, "06_markers.csv"), row.names = FALSE)
MARKERS <- list(T = c("CD3D", "CD3E"), CD8T = "CD8A", NK = c("NKG7", "GNLY"),
                B = c("MS4A1", "CD79A"), Mono = c("LYZ", "CD14", "FCGR3A"), Platelet = "PPBP")
MARKERS <- lapply(MARKERS, intersect, rownames(obj))
ggplot2::ggsave(file.path(OUT, "06_canonical_markers.png"),
                DotPlot(obj, features = MARKERS) + RotatedAxis(), width = 12, height = 6)
if (requireNamespace("SingleR", quietly = TRUE) && requireNamespace("celldex", quietly = TRUE)) {
  ref <- celldex::HumanPrimaryCellAtlasData()
  sce <- as.SingleCellExperiment(obj)
  pred <- SingleR::SingleR(test = sce, ref = ref, labels = ref$label.main, clusters = sce[[CLUSTER_KEY]])
  print(data.frame(cluster = rownames(pred), label = pred$pruned.labels))
}
# CHECKPOINT: write the cluster -> label map by hand from dot plots + reference labels.
CLUSTER_TO_LABEL <- character(0)                 # e.g. c("0" = "CD4 T cell", "1" = "CD14 monocyte")
if (!length(CLUSTER_TO_LABEL)) message("[annotation] CLUSTER_TO_LABEL is empty; all clusters -> 'Unknown'")
lab <- unname(CLUSTER_TO_LABEL[as.character(obj[[CLUSTER_KEY, drop = TRUE]])])
if (is.null(lab)) lab <- rep(NA_character_, ncol(obj))
lab[is.na(lab)] <- "Unknown"
obj$cell_type <- lab
print(table(obj$cell_type, obj$sample))          # needed for the DE design
saveRDS(obj, file.path(OUT, "06_annotated.rds"))

# =============================================================================== STAGE 7
sce <- to_sce(obj)
summed <- make_pseudobulk(sce, sample_col = "sample", group_col = "cell_type", min_cells = 10)
saveRDS(summed, file.path(OUT, "07_pseudobulk.rds"))
for (ct in unique(summed$cell_type)) {
  tt <- tryCatch(run_pseudobulk_de(summed, ct, "cell_type", CONDITION_KEY, CONTRAST, DE_COVARIATES),
                 error = function(e) { message(conditionMessage(e)); NULL })
  if (!is.null(tt)) write.csv(tt, file.path(OUT, sprintf("07_de_%s.csv", gsub("[^A-Za-z0-9]+", "_", ct))),
                              row.names = FALSE)
}
# CHECKPOINT: pseudobulk PCA per cell type; ambient / sex / stress genes among top hits;
# replicates per group stated in the report. See references/07-differential-expression.md.
writeLines(capture.output(sessionInfo()), file.path(OUT, "sessionInfo.txt"))
