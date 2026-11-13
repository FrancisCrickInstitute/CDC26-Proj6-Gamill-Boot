# Stage 1 (loading), R part: extract RAW integer counts + all original cell metadata from the
# published Seurat .rds objects, without modifying the inputs. Writes, per study:
#   objects/01_raw/<GSE>_counts.h5   CSC sparse (genes x cells): data, indices, indptr, shape, genes, barcodes
#   objects/01_raw/<GSE>_obs.csv.gz  all original metadata columns (author labels kept for traceability only)
#   tables/01_load/<GSE>_metadata_summary.txt
# Usage: Rscript 01_load_rds.R <GSE>
OUT <- "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/TIER1_TIER2_nobig"
DATA <- "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/data"
.libPaths(c(file.path(OUT, "env", "Rlib"), .libPaths()))
suppressPackageStartupMessages({ library(Matrix); library(SeuratObject); library(rhdf5); library(data.table) })
args <- commandArgs(trailingOnly = TRUE); gse <- args[1]
set.seed(0)
rd_gz <- function(f) { con <- gzcon(gzfile(f, "rb")); on.exit(close(con)); readRDS(con) }  # double-gzipped RDS
get_counts <- function(so, assay = "RNA") {
  a <- so[[assay]]
  if (inherits(a, "Assay5")) {
    lay <- grep("^counts", SeuratObject::Layers(a), value = TRUE)
    if (length(lay) > 1) { so <- JoinLayers(so, assay = assay); a <- so[[assay]] }
    m <- SeuratObject::LayerData(a, layer = "counts")
  } else m <- slot(a, "counts")
  as(m, "CsparseMatrix")
}
write_counts_h5 <- function(m, file) {
  stopifnot(inherits(m, "dgCMatrix"))
  isint <- all(m@x == round(m@x)); cat("integer counts:", isint, " min:", min(m@x), " max:", max(m@x), "\n")
  if (!isint) stop("counts are not integer - refusing to write as raw counts")
  if (file.exists(file)) stop("output exists; not overwriting: ", file)
  h5createFile(file)
  h5createDataset(file, "data", dims = length(m@x), storage.mode = "integer", chunk = min(1e6, length(m@x)), level = 4)
  h5write(as.integer(m@x), file, "data")
  h5createDataset(file, "indices", dims = length(m@i), storage.mode = "integer", chunk = min(1e6, length(m@i)), level = 4)
  h5write(m@i, file, "indices")
  h5write(as.numeric(m@p), file, "indptr")
  h5write(as.integer(dim(m)), file, "shape")
  h5write(rownames(m), file, "genes"); h5write(colnames(m), file, "barcodes")
  H5close()
}
summarise_meta <- function(md, file) {
  sink(file)
  cat("dim(meta):", dim(md), "\n\n"); str(md, list.len = 200)
  for (cn in colnames(md)) {
    v <- md[[cn]]; nu <- length(unique(v))
    if (nu <= 80) { cat("\n==", cn, "(", nu, "levels )\n"); print(table(v, useNA = "ifany")) }
    else if (is.numeric(v)) { cat("\n==", cn, "numeric\n"); print(summary(v)) }
    else cat("\n==", cn, ":", nu, "unique values; head:", head(as.character(v), 3), "\n")
  }
  sink()
}
t0 <- Sys.time()
if (gse == "GSE303823") {
  so <- readRDS(file.path(DATA, gse, "GSE303823_rna_annotated.rds"))
  m <- get_counts(so, "RNA"); md <- so@meta.data
} else if (gse == "GSE327289") {
  so <- readRDS(file.path(DATA, gse, "GSE327289_Vascular_Cells.rds"))
  m <- get_counts(so, "RNA"); md <- so@meta.data
} else if (gse == "GSE287652") {
  so <- rd_gz(file.path(DATA, gse, "GSE287652_General_clusters.RDS.gz"))
  m <- get_counts(so, "RNA"); md <- so@meta.data
  # author major class = membership in the published subset objects (traceability only)
  md$author_major_from_subsets <- NA_character_
  for (s in c("Astro", "Exc_neu_integrated_with_Leng", "Inh_neu", "Micro", "Oligo", "OPC")) {
    f <- file.path(DATA, gse, paste0("GSE287652_", s, ".rds.gz"))
    x <- rd_gz(f); hit <- rownames(md) %in% colnames(x)
    cat(s, ": subset cells", ncol(x), " matched in General:", sum(hit), "\n")
    md$author_major_from_subsets[hit] <- s; rm(x); gc()
  }
} else if (gse == "GSE284141") {
  # Counts from the pre-QC Cell Ranger filtered matrix (178k barcodes) so QC/doublets can be redone;
  # the Seurat object is read only for donor-level metadata and the authors QC-pass flag.
  so <- rd_gz(file.path(DATA, gse, "GSE284141_Farrell_seurat_object.rds.gz"))
  md_auth <- so@meta.data; rm(so); gc()
  fwrite(cbind(cell = rownames(md_auth), md_auth), file.path(OUT, "objects/01_raw/GSE284141_author_obs.csv.gz"))
  feats <- fread(file.path(DATA, gse, "GSE284141_Farrell_features.tsv.gz"), header = FALSE)
  bcs <- fread(file.path(DATA, gse, "GSE284141_Farrell_barcodes.tsv.gz"), header = FALSE)[[1]]
  mtxf <- file.path(DATA, gse, "GSE284141_Farrell_matrix.mtx.gz"); hl <- readLines(gzfile(mtxf), n = 50); nsk <- sum(grepl("^%", hl))
  dims <- as.integer(strsplit(trimws(hl[nsk + 1]), " +")[[1]]); cat("mtx dims:", dims, "\n")
  mm <- fread(mtxf, skip = nsk + 1, header = FALSE, sep = " ")
  m <- sparseMatrix(i = as.integer(mm[[1]]), j = as.integer(mm[[2]]), x = as.numeric(mm[[3]]), dims = dims[1:2])
  rm(mm); gc()
  # gene key: symbol (made unique) with Ensembl kept in a side table
  sym <- make.unique(feats[[2]]); rownames(m) <- sym; colnames(m) <- bcs
  fwrite(data.table(symbol_unique = sym, symbol = feats[[2]], ensembl = feats[[1]], type = feats[[3]]),
         file.path(OUT, "objects/01_raw/GSE284141_genes.csv.gz"))
  md <- data.frame(row.names = bcs, barcode = bcs)
  md$author_qc_pass <- bcs %in% rownames(md_auth)
  cat("author QC-pass barcodes matched in mtx:", sum(md$author_qc_pass), "of", nrow(md_auth), "\n")
} else stop("unknown study ", gse)
cat(gse, "counts:", dim(m), " nnz:", length(m@x), " load time:", format(Sys.time() - t0), "\n")
stopifnot(identical(colnames(m), rownames(md)))
write_counts_h5(m, file.path(OUT, "objects/01_raw", paste0(gse, "_counts.h5")))
fwrite(cbind(cell = rownames(md), md), file.path(OUT, "objects/01_raw", paste0(gse, "_obs.csv.gz")))
summarise_meta(md, file.path(OUT, "tables/01_load", paste0(gse, "_metadata_summary.txt")))
if (gse == "GSE284141") summarise_meta(md_auth, file.path(OUT, "tables/01_load", "GSE284141_author_metadata_summary.txt"))
cat("DONE", gse, format(Sys.time() - t0), "\n")
