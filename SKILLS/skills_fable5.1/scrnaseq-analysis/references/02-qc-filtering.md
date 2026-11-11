# Stage 2: Cell calling, ambient RNA, QC filtering, doublets

**Purpose:** remove droplets that are not single, intact cells, and flag technical
contamination, while removing as few real cells as possible. All of this is per sample
(per capture or lane), never on a merged matrix.

**Default:** trust the quantifier's cell calling unless there is reason not to; assess
ambient RNA and correct only when contamination is visible; flag outliers per sample with
MAD-based thresholds on log counts, log genes and top-20-gene fraction (5 MADs) and
mitochondrial fraction (3 MADs above the median and above 8%); run scDblFinder or Scrublet
per sample with the platform doublet rate; be permissive and revisit after annotation.
Use `scripts/python/qc_utils.py` or `scripts/R/qc_utils.R` for the MAD logic.

## Contents

1. Order of operations
2. Empty droplets
3. Ambient RNA
4. QC metrics and thresholds
5. Gene filtering
6. Doublets
7. Code
8. Pitfalls and checks
9. Citations

## 1. Order of operations

Per sample: cell calling (if re-doing it) -> ambient assessment/correction (optional) ->
compute QC metrics -> doublet scoring on lightly filtered cells -> MAD-based cell filtering
-> gene filtering (after concatenation, on the full dataset). Doublet detection goes before
heavy QC filtering because stringent filtering distorts the expected doublet rate and
removes good-cell x low-quality-cell doublets that help the classifier (scDblFinder docs,
pipeComp). Whether ambient correction should precede doublet detection is unresolved;
sc-best-practices runs SoupX then scDblFinder.

Record cell counts per sample after every step in the decision log.

## 2. Empty droplets

Cell Ranger (3 and later) uses an EmptyDrops-like two-step caller and is usually adequate.
Re-call cells from the raw matrix with `DropletUtils::emptyDrops()` when:

- the sample contains low-RNA cell types (neutrophils, platelets, some nuclei);
- there is no clean knee, or the called cell number looks implausible;
- you need consistent calling across platforms;
- you run CellBender, which produces its own cell probabilities.

`emptyDrops()` builds the ambient profile from barcodes with total counts at or below
`lower` (default 100), tests remaining barcodes against it by Monte Carlo, and keeps
barcodes above the knee regardless. Call at `FDR <= 0.001`, set a seed, check the
`Limited` column (raise `niters` if non-significant barcodes are limited), and check with
`test.ambient = TRUE` that p-values for assumed-empty barcodes are roughly uniform. Run it
on the raw matrix only; it gives nonsense on a filtered matrix. Results are version
sensitive (DropletUtils changed defaults), so record the version and compare the called
number with the knee plot. Knee-only thresholds are the worst option because they discard
low-RNA cell types. Python has no exact port; use the quantifier's filtered output or
CellBender.

## 3. Ambient RNA

Ambient (soup) RNA is cell-free mRNA captured in every droplet. It is per capture and its
composition differs between samples, which is why it can create false DE genes later.

When to correct: visible contamination (haemoglobin genes in non-erythroid cells, lineage
markers in every cluster), single-nucleus data (background 17 to 35% in nuclei vs 3 to 11%
in cells, Janssen et al. 2023), tissues with much cell death, and any analysis that depends
on marker genes or cell-type-specific DE. OSCA: for routine clustering, removal is usually
unnecessary.

Tools (all per sample, on raw counts, before normalisation; keep the uncorrected counts):

| Tool | Notes |
|---|---|
| CellBender `remove-background` (Python, GPU) | Most precise in Janssen et al. 2023. Input `raw_feature_bc_matrix.h5`; `--fpr 0.01` default (conservative), `--epochs 150`. Check ELBO convergence in the report; needs a visible empty-droplet plateau; tends to over-call cells, so still QC afterwards. Avoid v0.3.1 (withdrawn); use 0.3.2 or later. Load outputs with `cellbender.remove_background.downstream.anndata_from_h5(path, analyzed_barcodes_only=True)` in Python or `scCustomize::Read_CellBender_h5_Mat()` in R; plain `read_10x_h5` / `Read10X_h5` can fail on the extra fields. |
| SoupX (R) | Constant contamination fraction per channel estimated from cluster markers (`autoEstCont`, then `adjustCounts`). Needs raw droplets and a clustering. Typical rho 2 to 6% in PBMC. Underestimates in benchmarks. |
| DecontX (celda, R) | Bayesian mixture on clusters; works without empty droplets, so usable when only filtered matrices exist; weaker for nuclei. |

Caveats: corrected counts are model outputs with altered dispersion; no tool fully removes
ambient-driven DE (Berg et al. 2023). Never mix corrected and uncorrected samples in one
analysis. Decide and record which counts (corrected or raw) feed clustering, annotation and
DE; a reasonable pattern is corrected counts for clustering and annotation, raw counts for
pseudobulk DE with ambient-prone genes flagged, or corrected counts for DE with a
sensitivity analysis.

## 4. QC metrics and thresholds

Compute per cell: total counts, genes detected, mitochondrial fraction (`^MT-` human,
`^mt-` mouse), ribosomal fraction (`^RP[SL]`), haemoglobin fraction (`^HB[^P]`), fraction of
counts in the top 20 genes. Ribosomal and haemoglobin fractions are diagnostics, not
filters, by default.

Thresholding:

- Use per-sample adaptive thresholds. Median absolute deviation (MAD) on log1p values,
  computed within each sample, adapts to depth and chemistry. sc-best-practices: outlier
  if more than 5 MADs from the median on log1p total counts, log1p genes, or top-20 fraction;
  mitochondrial outlier if more than 3 MADs above the median and above 8%. pipeComp's default
  is stricter (2.5 MADs high, 5 low, outlier on at least 2 of 5 metrics). OSCA uses 3 MADs
  via `isOutlier(nmads = 3, log = TRUE, batch = )`.
- Be permissive. Stringent global filters bias against sub-populations with extreme but
  real properties (large cells, metabolically active cells); within-cluster filtering
  removed almost nothing in pipeComp, showing that stringent global filters discard
  biologically distinct cells. Flag, cluster, annotate, then decide.
- Mitochondrial thresholds are tissue specific. The historical 5% came from bulk
  low-energy tissues. Osorio and Cai 2021 (5.5M cells): 10% human, 5% mouse as general
  guides; liver, colon, adipose, brain, kidney, heart routinely exceed these;
  cardiomyocytes reach 30%. Nuclei should be near zero: high mito in nuclei means
  cytoplasmic contamination, so use a tight threshold (1 to 5%).
- MAD assumes a high-quality majority. If a whole sample is bad, thresholds from that
  sample are meaningless; compute them on good samples or treat the sample separately.
- Upper total-count filters remove large cells as well as doublets; prefer a dedicated
  doublet method.
- Model-based alternatives: miQC (mixture model on mito vs genes) and ddqc (per-cluster
  adaptive QC) exist for when MAD rules fit badly.

Re-assess after annotation: a cluster defined by high mito or low genes is low quality and
can be dropped then; a cluster of real cells that failed a threshold can be rescued.

## 5. Gene filtering

Remove genes detected in fewer than 3 (scanpy default) to 20 (sc-best-practices) cells,
after cell QC and on the concatenated dataset so gene sets align across samples. Do not
remove genes from the matrix for being mitochondrial or ribosomal; exclude them from the
HVG set instead if needed. In Flex data only probe-set genes exist.

## 6. Doublets

Expected rates: 10x Chromium standard chemistry about 0.8% per 1000 cells recovered (8% at
10 000); HT and GEM-X about half that (0.4% per 1000); Flex about 0.8% per 1000. These are
rates quoted by 10x from barnyard experiments (total multiplets, scaled for a 1:1 mix).

Recommended tool: scDblFinder (R; best overall in the STAR Protocols extension of Xi and
Li 2021, pipeComp, and sc-best-practices) or Scrublet (Python, `sc.pp.scrublet`). Run per
sample or capture (`samples =` / `batch_key =`), after empty-droplet removal and before
heavy QC filtering. Store the score and the call; do not remove blindly. After clustering,
look for doublet-enriched clusters (co-expression of two lineages, intermediate position,
high library size) and remove those as well.

- scDblFinder (>= 1.20): `scDblFinder(sce, samples = "sample", dbr.per1k = 0.008)`; use 0.004
  for HT kits. On older versions pass `dbr = 0.008 * ncol(sce) / 1000` instead. Cluster-based mode for data with clear clusters, random mode for continua. Targets
  heterotypic doublets. Complement with `findDoubletClusters()`.
- Scrublet: set `expected_doublet_rate` from the platform rate and cell number (the default
  0.05 is a placeholder); the automatic threshold fails on unimodal simulated-score
  histograms, so inspect the histogram and set `threshold` manually when needed.
- DoubletFinder: `paramSweep` then `find.pK`, `pN = 0.25`, homotypic adjustment; never on
  merged or integrated objects.
- Experimental ground truth (hashing, SNP demultiplexing with vireo, souporcell, demuxlet)
  detects only inter-sample doublets; `scDblFinder::recoverDoublets()` propagates to
  intra-sample ones.

Pitfalls: running on concatenated data (creates artificial cross-sample doublets);
proliferating, large or transitional cells flagged as doublets; scores are relative so
thresholds are not transferable between samples.

## 7. Code

### Python

```python
adata.var["mt"] = adata.var_names.str.startswith("MT-")
adata.var["ribo"] = adata.var_names.str.match(r"^RP[SL]\d")
adata.var["hb"] = adata.var_names.str.match(r"^HB[^P]")
sc.pp.calculate_qc_metrics(adata, qc_vars=["mt", "ribo", "hb"], percent_top=[20],
                           log1p=True, inplace=True)

# doublets: per sample, before heavy filtering, with that sample's own expected rate
for name, a in adatas.items():          # one AnnData per sample, before concatenation
    sc.pp.scrublet(a, expected_doublet_rate=0.008 * a.n_obs / 1000, random_state=0)
    if "threshold" not in a.uns.get("scrublet", {}):
        print(f"{name}: no automatic threshold; inspect histogram, set threshold= by hand")

# MAD-based flags per sample (see scripts/python/qc_utils.py for the function)
from qc_utils import flag_outliers_mad
adata.obs["qc_outlier"] = flag_outliers_mad(adata, sample_key="sample",
        metrics={"log1p_total_counts": 5, "log1p_n_genes_by_counts": 5,
                 "pct_counts_in_top_20_genes": 5},
        mt_key="pct_counts_mt", mt_nmads=3, mt_min_pct=8)
sc.pl.violin(adata, ["log1p_total_counts", "log1p_n_genes_by_counts", "pct_counts_mt"],
             groupby="sample", jitter=0.4, multi_panel=True)
adata = adata[~adata.obs["qc_outlier"]].copy()        # or keep and flag
sc.pp.filter_genes(adata, min_cells=20)
```

### R (Bioconductor)

```r
is.mito <- grepl("^MT-", rowData(sce)$Symbol)
sce <- scuttle::addPerCellQCMetrics(sce, subsets = list(Mito = is.mito), percent.top = 20)
set.seed(1)
sce <- scDblFinder::scDblFinder(sce, samples = "sample", dbr.per1k = 0.008)
low_lib  <- scuttle::isOutlier(sce$sum, log = TRUE, nmads = 5, type = "both", batch = sce$sample)
low_gene <- scuttle::isOutlier(sce$detected, log = TRUE, nmads = 5, type = "both", batch = sce$sample)
high_mt  <- scuttle::isOutlier(sce$subsets_Mito_percent, nmads = 3, type = "higher",
                               batch = sce$sample) & sce$subsets_Mito_percent > 8
sce$discard <- low_lib | low_gene | high_mt
table(sce$sample, sce$discard)
```

### R (Seurat v5)

```r
obj[["percent.mt"]] <- PercentageFeatureSet(obj, pattern = "^MT-")
obj[["percent.hb"]] <- PercentageFeatureSet(obj, pattern = "^HB[^P]")
# MAD thresholds per sample: see scripts/R/qc_utils.R (flag_outliers_mad)
VlnPlot(obj, c("nCount_RNA", "nFeature_RNA", "percent.mt"), group.by = "sample", pt.size = 0)
# The R helper flags on log counts, log genes and mito %; add the top-20-gene fraction via
# scuttle::perCellQCMetrics(percent.top = 20) if you want the full sc-best-practices set.
```

Empty droplets and ambient (R, per sample, raw matrix):

```r
raw <- DropletUtils::read10xCounts("raw_feature_bc_matrix")
set.seed(100)
e <- DropletUtils::emptyDrops(counts(raw), lower = 100, niters = 10000)
keep <- which(e$FDR <= 0.001)
table(Limited = e$Limited[is.na(e$FDR) | e$FDR > 0.001])
# SoupX needs raw droplets + clusters from a quick first-pass clustering:
sc <- SoupX::SoupChannel(counts(raw), counts(raw)[, keep]); sc <- SoupX::setClusters(sc, clusters)
sc <- SoupX::autoEstCont(sc)
corrected <- SoupX::adjustCounts(sc, roundToInt = TRUE)   # integers: needed for pseudobulk DE and seurat_v3 HVGs
```

CellBender (shell, per sample, GPU recommended):

```bash
cellbender remove-background --cuda --input raw_feature_bc_matrix.h5 \
  --output sample1_cellbender.h5 --fpr 0.01 --epochs 150
```

## 8. Pitfalls and checks

- One global threshold across samples of different depth or chemistry.
- Filtering mitochondrial fraction before annotation in metabolically active tissue.
- Heavy QC filtering before doublet detection.
- Treating nuclei like cells.
- Before moving on: per-sample before/after cell counts and thresholds are in the decision
  log; QC distributions per sample were inspected; doublet scores stored; the sample with
  the most cells removed has been looked at and explained.

## 9. Citations

- Heumos L et al. 2023. Nat Rev Genet 24:550; QC chapter
  https://www.sc-best-practices.org/preprocessing-visualization/quality-control/
- Germain PL, Sonrel A, Robinson MD. 2020. pipeComp. Genome Biol 21:227.
- OSCA quality control: https://bioconductor.org/books/release/OSCA.basic/quality-control.html
- Lun ATL et al. 2019. EmptyDrops. Genome Biol 20:63.
- Fleming SJ et al. 2023. CellBender. Nat Methods 20:1323. https://cellbender.readthedocs.io
- Young MD, Behjati S. 2020. SoupX. GigaScience 9:giaa151.
- Yang S et al. 2020. DecontX. Genome Biol 21:57.
- Janssen P et al. 2023. The effect of background noise and its removal on the analysis
  of single-cell expression data. Genome Biol 24:140.
- Berg M et al. 2023. FastCAR. BMC Genomics 24:722.
- Osorio D, Cai JJ. 2021. Systematic determination of the mitochondrial fraction in human
  and mice tissues for single-cell RNA-sequencing data quality control. Bioinformatics 37:963.
- Hippen AA et al. 2021. miQC. PLoS Comput Biol 17:e1009290. Subramanian A et al. 2022.
  ddqc. Genome Biol 23:267.
- Xi NM, Li JJ. 2021. Benchmarking computational doublet-detection methods. Cell Syst
  12:176. Germain PL et al. 2022. scDblFinder. F1000Research 10:979.
- McGinnis CS et al. 2019. DoubletFinder. Cell Syst 8:329. Wolock SL et al. 2019.
  Scrublet. Cell Syst 8:281.
- 10x Genomics technical note CG000428 (multiplet rates).
