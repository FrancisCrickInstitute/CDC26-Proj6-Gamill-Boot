#!/usr/bin/env Rscript
# export_rds.R: dump the raw counts and metadata held in an R single-cell
# object to plain files that scrna_ingest.py turns into an AnnData.
#
# Supported objects:
#   * Seurat v2 ("seurat", @raw.data)
#   * Seurat v3/v4 (Assay, @counts)
#   * Seurat v5 (Assay5, @layers$counts, including split counts.* layers)
#   * SingleCellExperiment / SummarizedExperiment (assays$counts)
#   * a bare dgCMatrix / dgTMatrix / dgRMatrix / dense matrix / data.frame
#
# Base R only. Slots are read with attr(), which works whether or not
# Seurat, SeuratObject or Matrix are installed, so any object version can be
# read without the matching package version.
#
# usage: Rscript export_rds.R <input.rds[.gz]> <outdir> [assay] [allow_data 0|1]
#
# Writes into <outdir>:
#   manifest.tsv            one row per exported matrix part
#   <tag>_a.bin, <tag>_b.bin, <tag>_x.bin   sparse components (little endian)
#   <tag>_features.txt, <tag>_cells.txt     dimnames (features x cells)
#   obs.csv                 per-cell metadata (if any)
#   var.csv                 per-feature metadata (if any)
#   notes.txt               what was found and chosen

args <- commandArgs(trailingOnly = TRUE)
if (length(args) < 2) {
  stop("usage: Rscript export_rds.R <input.rds[.gz]> <outdir> [assay] [allow_data 0|1]")
}
infile <- args[1]
outdir <- args[2]
assay_req <- if (length(args) >= 3 && nzchar(args[3])) args[3] else NA_character_
allow_data <- length(args) >= 4 && args[4] == "1"
dir.create(outdir, showWarnings = FALSE, recursive = TRUE)

notes <- character(0)
note <- function(...) {
  m <- paste0(...)
  notes <<- c(notes, m)
  message("[export_rds] ", m)
}
sl <- function(o, name) attr(o, name, exact = TRUE)
# is.data.frame() calls inherits(), which needs S4 class definitions.
is_df <- function(x) "data.frame" %in% as.character(class(x))

# ---------------------------------------------------------------- reading ----
read_any <- function(path) {
  err <- NULL
  obj <- tryCatch(readRDS(path), error = function(e) { err <<- e; NULL })
  if (is.null(err)) return(obj)
  note("readRDS failed (", conditionMessage(err), "); retrying as a double-gzipped stream")
  con <- gzcon(gzfile(path, "rb"))
  on.exit(close(con))
  readRDS(con)
}

obj <- read_any(infile)
# Compare class strings rather than calling inherits()/is(): those look up the
# S4 class definition and fail when the defining package is not installed.
obj_classes <- as.character(class(obj))
top_class <- obj_classes[1]
note("object class: ", top_class)

# --------------------------------------------------------------- matrices ----
mdim <- function(m) {
  d <- sl(m, "Dim")
  if (is.null(d)) d <- dim(m)
  as.numeric(d)
}
mdimnames <- function(m) {
  dn <- sl(m, "Dimnames")
  if (is.null(dn)) dn <- dimnames(m)
  if (is.null(dn)) dn <- list(NULL, NULL)
  dn
}

parts <- list()
write_matrix <- function(m, tag, features, cells, assay = "", layer = "") {
  cls <- class(m)[1]
  d <- mdim(m)
  if (cls %in% c("dgCMatrix", "lgCMatrix", "ngCMatrix", "igCMatrix")) {
    fmt <- "csc"; a <- sl(m, "i"); b <- sl(m, "p"); x <- sl(m, "x")
  } else if (cls %in% c("dgTMatrix", "lgTMatrix", "ngTMatrix")) {
    fmt <- "coo"; a <- sl(m, "i"); b <- sl(m, "j"); x <- sl(m, "x")
  } else if (cls %in% c("dgRMatrix", "lgRMatrix", "ngRMatrix")) {
    fmt <- "csr"; a <- sl(m, "j"); b <- sl(m, "p"); x <- sl(m, "x")
  } else if (is.matrix(m) || is_df(m)) {
    m <- as.matrix(m)
    storage.mode(m) <- "double"
    nz <- which(m != 0)
    fmt <- "coo"
    a <- (nz - 1) %% nrow(m)
    b <- (nz - 1) %/% nrow(m)
    x <- m[nz]
    d <- dim(m)
  } else {
    stop("unsupported matrix class '", cls, "' for ", tag,
         ". On-disk matrices (DelayedArray, HDF5Array, BPCells) must be ",
         "realised in memory in R first, e.g. as(m, 'dgCMatrix').")
  }
  if (is.null(x)) x <- rep(1, length(a))  # pattern matrix
  if (length(features) != d[1] || length(cells) != d[2]) {
    stop("dimnames do not match matrix dims for ", tag, ": ", length(features),
         " features / ", length(cells), " cells vs ", d[1], " x ", d[2])
  }
  wb <- function(v, suffix, size) {
    con <- file(file.path(outdir, paste0(tag, suffix)), "wb")
    writeBin(v, con, size = size, endian = "little")
    close(con)
  }
  wb(as.integer(a), "_a.bin", 4)
  wb(as.integer(b), "_b.bin", 4)
  wb(as.double(x), "_x.bin", 8)
  writeLines(as.character(features), file.path(outdir, paste0(tag, "_features.txt")))
  writeLines(as.character(cells), file.path(outdir, paste0(tag, "_cells.txt")))
  parts[[length(parts) + 1]] <<- data.frame(
    tag = tag, format = fmt, nrow = d[1], ncol = d[2], nnz = length(x),
    assay = assay, layer = layer, matrix_class = cls, stringsAsFactors = FALSE)
  note("exported ", tag, ": ", d[1], " features x ", d[2], " cells (", cls, ", ",
       assay, if (nzchar(layer)) paste0("/", layer) else "", ")")
}

# LogMap (Seurat v5 cells/features maps): a logical matrix stored as an S4
# object. Read its data part without needing the class definition.
logmap_rows <- function(lm, col) {
  dn <- sl(lm, "dimnames")
  d <- sl(lm, "dim")
  if (is.null(dn) || is.null(d)) return(NULL)
  j <- match(col, dn[[2]])
  if (is.na(j)) return(NULL)
  # Strip attributes and the S4 bit directly: as.logical()/unclass() would
  # look up the LogMap class definition and need SeuratObject installed.
  v <- lm
  attributes(v) <- NULL
  v <- asS4(v, FALSE, complete = FALSE)
  mat <- matrix(as.logical(v), nrow = d[1], ncol = d[2])
  dn[[1]][mat[, j]]
}

atomic_df <- function(df, what) {
  if (is.null(df)) return(NULL)
  if (!is_df(df)) {
    # S4Vectors DataFrame
    lst <- sl(df, "listData")
    rn <- sl(df, "rownames")
    n <- sl(df, "nrows")
    if (is.null(lst)) return(NULL)
    keep <- vapply(lst, function(v) is.atomic(v) || is.factor(v), logical(1))
    if (any(!keep)) note("dropping non-atomic ", what, " columns: ", paste(names(lst)[!keep], collapse = ", "))
    lst <- lst[keep]
    if (length(lst) == 0) {
      df <- data.frame(row.names = if (!is.null(rn)) rn else seq_len(n))
    } else {
      df <- as.data.frame(lst, stringsAsFactors = FALSE, check.names = FALSE)
      if (!is.null(rn)) rownames(df) <- rn
    }
    return(df)
  }
  keep <- vapply(df, function(v) (is.atomic(v) || is.factor(v)) && is.null(dim(v)), logical(1))
  if (any(!keep)) note("dropping non-atomic ", what, " columns: ", paste(names(df)[!keep], collapse = ", "))
  df[, keep, drop = FALSE]
}

write_df <- function(df, file) {
  if (is.null(df) || nrow(df) == 0) return(invisible())
  utils::write.csv(df, file.path(outdir, file), row.names = TRUE)
}

# ------------------------------------------------------------ Seurat v3+ ----
assay_count_layers <- function(a) {
  layers <- sl(a, "layers")
  if (!is.null(layers)) return(grep("^counts(\\.|$)", names(layers), value = TRUE))
  m <- sl(a, "counts")
  if (!is.null(m) && prod(mdim(m)) > 0) return("counts")
  character(0)
}

export_assay <- function(a, aname, layer_names, all_cells) {
  layers <- sl(a, "layers")
  if (!is.null(layers)) {  # Seurat v5 Assay5
    fmap <- sl(a, "features"); cmap <- sl(a, "cells")
    for (L in layer_names) {
      m <- layers[[L]]
      dn <- mdimnames(m)
      feats <- if (!is.null(dn[[1]])) dn[[1]] else logmap_rows(fmap, L)
      cells <- if (!is.null(dn[[2]])) dn[[2]] else logmap_rows(cmap, L)
      if (is.null(feats) || is.null(cells)) stop("cannot recover feature/cell names for layer ", L)
      write_matrix(m, paste0("part", length(parts) + 1), feats, cells, aname, L)
    }
    vm <- atomic_df(sl(a, "meta.data"), "feature")
    all_feats <- sl(fmap, "dimnames")[[1]]
    if (!is.null(vm) && ncol(vm) > 0 && nrow(vm) == length(all_feats)) {
      rownames(vm) <- all_feats
      write_df(vm, "var.csv")
    }
  } else {                 # Seurat v3/v4 Assay
    L <- layer_names[1]
    m <- sl(a, L)
    dn <- mdimnames(m)
    vm <- atomic_df(sl(a, "meta.features"), "feature")
    feats <- if (!is.null(dn[[1]])) dn[[1]] else rownames(vm)
    cells <- if (!is.null(dn[[2]])) dn[[2]] else all_cells
    write_matrix(m, "part1", feats, cells, aname, L)
    if (!is.null(vm) && ncol(vm) > 0) write_df(vm, "var.csv")
  }
}

export_seurat <- function(obj) {
  ver <- sl(obj, "version")
  if (!is.null(ver)) note("Seurat object version: ", as.character(ver))
  assays <- sl(obj, "assays")
  meta <- atomic_df(sl(obj, "meta.data"), "cell")
  note("assays present: ", paste(names(assays), collapse = ", "))
  active <- sl(obj, "active.assay")
  with_counts <- names(assays)[vapply(assays, function(a) length(assay_count_layers(a)) > 0, logical(1))]
  if (!is.na(assay_req)) {
    if (!assay_req %in% names(assays)) stop("assay '", assay_req, "' not found; have: ", paste(names(assays), collapse = ", "))
    aname <- assay_req
  } else if ("RNA" %in% with_counts) {
    aname <- "RNA"
  } else if (!is.null(active) && active %in% with_counts) {
    aname <- active
  } else if (length(with_counts) > 0) {
    aname <- with_counts[1]
  } else {
    aname <- if (!is.null(active)) active else names(assays)[1]
  }
  a <- assays[[aname]]
  layer_names <- assay_count_layers(a)
  if (length(layer_names) == 0) {
    msg <- paste0("assay '", aname, "' holds no counts (counts slot/layer is empty)")
    if (!allow_data) stop(msg, ". Re-run with --allow-non-integer to export the 'data' slot instead.")
    note(msg, "; exporting 'data' because allow_data=1")
    layer_names <- if (!is.null(sl(a, "layers"))) grep("^data(\\.|$)", names(sl(a, "layers")), value = TRUE) else "data"
  }
  if (aname == "SCT") note("WARNING: using SCT assay counts. These are SCTransform-corrected counts, not raw UMIs.")
  note("using assay '", aname, "', layers: ", paste(layer_names, collapse = ", "))
  export_assay(a, aname, layer_names, rownames(meta))
  write_df(meta, "obs.csv")
}

# ------------------------------------------------------------ Seurat v2 -----
export_seurat_v2 <- function(obj) {
  m <- sl(obj, "raw.data")
  layer <- "raw.data"
  if (is.null(m) || prod(mdim(m)) == 0) {
    if (!allow_data) stop("Seurat v2 object has empty @raw.data. Re-run with --allow-non-integer to export @data.")
    m <- sl(obj, "data"); layer <- "data"
  }
  dn <- mdimnames(m)
  write_matrix(m, "part1", dn[[1]], dn[[2]], "RNA", layer)
  write_df(atomic_df(sl(obj, "meta.data"), "cell"), "obs.csv")
}

# ------------------------------------------------- SingleCellExperiment -----
export_sce <- function(obj) {
  lst <- sl(sl(sl(obj, "assays"), "data"), "listData")
  note("assays present: ", paste(names(lst), collapse = ", "))
  nm <- if (!is.na(assay_req)) assay_req else if ("counts" %in% names(lst)) "counts" else
    grep("raw|umi|count", names(lst), ignore.case = TRUE, value = TRUE)[1]
  if (is.na(nm) || is.null(lst[[nm]])) {
    if (!allow_data) stop("no counts assay in SingleCellExperiment (have: ", paste(names(lst), collapse = ", "), ")")
    nm <- names(lst)[1]
    note("no counts assay; exporting '", nm, "' because allow_data=1")
  }
  m <- lst[[nm]]
  cd <- atomic_df(sl(obj, "colData"), "cell")
  rd <- atomic_df(sl(obj, "elementMetadata"), "feature")
  dn <- mdimnames(m)
  feats <- if (!is.null(dn[[1]])) dn[[1]] else sl(obj, "NAMES")
  cells <- if (!is.null(dn[[2]])) dn[[2]] else rownames(cd)
  if (is.null(feats)) feats <- paste0("feature", seq_len(mdim(m)[1]))
  write_matrix(m, "part1", feats, cells, "sce", nm)
  if (!is.null(cd)) { rownames(cd) <- cells; write_df(cd, "obs.csv") }
  if (!is.null(rd) && ncol(rd) > 0 && nrow(rd) == length(feats)) { rownames(rd) <- feats; write_df(rd, "var.csv") }
}

# ------------------------------------------------------------- dispatch -----
if ("Seurat" %in% obj_classes) {
  export_seurat(obj)
} else if ("seurat" %in% obj_classes) {
  note("Seurat v2 object")
  export_seurat_v2(obj)
} else if (any(c("SingleCellExperiment", "SummarizedExperiment", "RangedSummarizedExperiment") %in% obj_classes) ||
           (!is.null(sl(obj, "assays")) && !is.null(sl(obj, "colData")))) {
  export_sce(obj)
} else if (is.matrix(obj) || is_df(obj) || grepl("^[dlni]g[CTR]Matrix$", top_class)) {
  dn <- mdimnames(obj)
  if (is.null(dn[[1]]) || is.null(dn[[2]])) stop("bare matrix has no row/column names")
  write_matrix(obj, "part1", dn[[1]], dn[[2]], "", "matrix")
} else if (is.list(obj)) {
  stop("RDS holds a list (", paste(names(obj), collapse = ", "),
       "). Save the single-cell object you want on its own, or pass one element.")
} else {
  stop("unsupported object class: ", paste(class(obj), collapse = "/"))
}

utils::write.table(do.call(rbind, parts), file.path(outdir, "manifest.tsv"),
                   sep = "\t", quote = FALSE, row.names = FALSE)
writeLines(c(paste0("R ", R.version$major, ".", R.version$minor), notes),
           file.path(outdir, "notes.txt"))
