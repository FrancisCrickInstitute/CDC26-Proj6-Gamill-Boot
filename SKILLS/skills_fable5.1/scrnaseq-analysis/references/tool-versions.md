# Tool versions and API notes (checked 2026-11-11)

Versions below were read from PyPI, CRAN, Bioconductor 3.23 pages and project docs on the
date above. Re-check before pinning an environment; this file is a snapshot, not a lockfile.
Items marked "unconfirmed" could not be verified against an official source.

## Python

| Package | Version | Notes |
|---|---|---|
| scanpy | 1.12.5 (1.13 in beta) | 1.12 dropped Python <= 3.11, deprecated `louvain`, and added a warning that `rank_genes_groups` is not appropriate for most DE use cases. **1.13 deprecations:** `batch_key` becomes `batch` in `highly_variable_genes` and `scrublet`; in `scrublet` `random_state` becomes `rng` and `copy` becomes `out`; `mask_var` becomes `mask`; `use_highly_variable` removed from `pca`; `copy=`/`inplace=` deprecated in favour of `out=`; `scanpy.external` deprecated entirely (`bbknn` moves to `sc.pp`). Scanpy 2.0 will change graph computation slightly. |
| anndata | 0.13.4 | 0.13 removed `AnnData.concatenate()` (use `anndata.concat`), made backed sparse stores read-only, dropped zarr < 3. `anndata.read` removed in 0.12. |
| scvi-tools | 1.5.2 | Requires Python >= 3.12. 1.5.0 removed JAX. SCVI/SCANVI/SOLO APIs unchanged since 1.3. Default `max_epochs` 400 for <= 20 000 cells, scaled down above. |
| harmonypy | 2.1.0 | 2.0 was a C++ rewrite: `lamb` auto-estimated (pass `lamb=1` for old behaviour), looser convergence defaults matching R harmony 2. `Z_corr` is cells x PCs (no transpose). Versions < 1 returned PCs x cells (unconfirmed this session). |
| scanorama | 1.7.4 | `scanorama.integrate_scanpy(adatas)` -> `obsm["X_scanorama"]`. |
| bbknn | 1.6.0 | `bbknn.bbknn(adata, batch_key="batch", use_rep="X_pca")`. |
| scib-metrics | 0.6.2 | `silhouette_batch` replaced by `bras`; new `sbee` metric. |
| celltypist | 1.7.1 | Input must be log1p of counts normalised to 10 000 per cell. |
| decoupler | 2.3.1 | 2.0 rewrote the API (`dc.pp`, `dc.mt`, `dc.op`, `dc.pl`); 1.x code errors. `get_pseudobulk` -> `pp.pseudobulk` (no longer drops samples; use `pp.filter_samples`). 2.3 requires Python >= 3.12; `filter_by_prop` default `min_prop` is now 0.1. |
| pydeseq2 | 0.5.4 | `design="~ cov + condition"` formula string; `design_factors`, `continuous_factors`, `ref_level` deprecated. |
| CellBender | 0.4.0 | Python 3.10 to 3.12; 0.3.1 withdrawn. Load outputs with `cellbender.remove_background.downstream.anndata_from_h5(path, analyzed_barcodes_only=True)`; plain `read_10x_h5` may fail on the extra fields. |
| doubletdetection | 4.3.0 | `BoostClassifier().fit(raw_counts).predict()`. |
| pyscdblfinder | 0.3.2 | Third-party port of scDblFinder (omicverse group); `findDoubletClusters` and `recoverDoublets` not ported. |

## R

| Package | Version | Notes |
|---|---|---|
| Seurat | 6.0.0 (CRAN, 2026-11-07); SeuratObject 5.4.0 | The v5 Assay5/layers/`IntegrateLayers` API is unchanged in 6.0 (additions: scSLIDE, spatial loaders). 5.2 switched `FindClusters(algorithm = 4)` to `leidenbase`, so Leiden no longer needs reticulate. 5.3 made `HarmonyIntegration` call `harmony::RunHarmony`. `FindMarkers` defaults: `test.use = "wilcox"` (presto if installed; `"wilcox_limma"` reproduces v4), `logfc.threshold = 0.1`, `min.pct = 0.01`. |
| SeuratWrappers | GitHub | `FastMNNIntegration`, `scVIIntegration` (needs a conda env). `FastMNNIntegration` signature not located in the source this session (unconfirmed) though the official vignette calls it. |
| sctransform | 0.4.3 | `vst.flavor = "v2"` default in `SCTransform`. |
| harmony | 2.0.5 (CRAN) | `RunHarmony(obj, "sample")`; defaults theta 2, lambda 1, sigma 0.1, max.iter 10. |
| SoupX | 1.6.2 | Unchanged since 2022. |
| Azimuth | 0.5.0 (GitHub) | `RunAzimuth(obj, reference = "pbmcref")`. |
| BPCells | 0.3.1 (GitHub) | On-disk matrices; materialise with `as(mat, "dgCMatrix")` before conversion. |
| Bioconductor 3.23 (R 4.6) | DropletUtils 1.32, scuttle 1.22, scran 1.40, scater 1.40, scDblFinder 1.26, batchelor 1.28, bluster 1.22, SingleR 2.14, edgeR 4.10, DESeq2 1.52, limma 3.68, muscat 1.26, glmGamPoi 1.24, celda 1.28, zellkonverter 1.22, anndataR 1.2 | edgeR: `glmQLFit(legacy = FALSE)` is the default since 4.2 (new quasi-dispersion with adjusted deviances; `estimateDisp` optional); `normLibSizes` is the new name of `calcNormFactors` (both work). scDblFinder: `dbr.per1k = 0.008` default; run before QC filtering, per sample. bluster: `cluster.fun = "leiden"` works through the igraph suffix rule although the docs do not name it. |

## Format conversion

| Tool | Status | Notes |
|---|---|---|
| anndataR (scverse, Bioconductor) | maintained | `read_h5ad(file, as = "Seurat")`, `write_h5ad(obj, path)`; handles SeuratObject v5. Preferred. |
| zellkonverter | maintained | `readH5AD` / `writeH5AD(sce, file, X_name = "counts")`; Python via basilisk; experimental native R reader. |
| SeuratDisk | unmaintained (last commit 2023-11) | Fails on Seurat v5 objects; writes `scale.data` into X when present. Avoid. |
| sceasy | GitHub, no release | `convertFormat(obj, from = "seurat", to = "anndata", main_layer = "counts")`; needs `JoinLayers()` first. |
| MuDataSeurat | GitHub, 2023 | Multimodal; reports of failures on Assay5. |

Seurat v5 to h5ad checklist: `JoinLayers()` first; convert BPCells matrices to `dgCMatrix`;
put raw counts in X (or a named layer) explicitly; drop `scale.data` (`DietSeurat`); verify
cell and gene IDs, metadata types and embeddings after conversion.

## Sources

scanpy https://scanpy.readthedocs.io/en/stable/ (release notes) ; anndata
https://anndata.readthedocs.io/en/stable/ ; scvi-tools https://docs.scvi-tools.org/en/stable/ ;
CellBender https://cellbender.readthedocs.io/en/latest/ ; harmonypy
https://github.com/slowkow/harmonypy ; celltypist https://github.com/Teichlab/celltypist ;
decoupler https://decoupler.scverse.org/ ; pydeseq2 https://pydeseq2.readthedocs.io/ ;
scib-metrics https://scib-metrics.readthedocs.io/ ; Seurat NEWS
https://cran.r-project.org/web/packages/Seurat/news/news.html ; Seurat v5 integration vignette
https://satijalab.org/seurat/articles/seurat5_integration ; OSCA
https://bioconductor.org/books/release/OSCA.basic/ ; scDblFinder vignette
https://bioconductor.org/packages/release/bioc/vignettes/scDblFinder/inst/doc/scDblFinder.html ;
edgeR NEWS https://bioconductor.org/packages/release/bioc/news/edgeR/NEWS ; zellkonverter
https://theislab.github.io/zellkonverter/ ; anndataR https://anndatar.scverse.org/
