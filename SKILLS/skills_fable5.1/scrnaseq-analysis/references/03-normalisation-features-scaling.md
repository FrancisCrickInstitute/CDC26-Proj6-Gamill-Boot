# Stage 3: Normalisation, feature selection, scaling

**Purpose:** turn raw UMI counts into values suitable for finding structure (PCA, graph,
clusters) without destroying the raw counts needed later for DE.

**Default:** shifted logarithm on median-depth size factors; 2000 to 3000 highly variable
genes selected per batch on raw counts (`seurat_v3` / `vst`); z-score with clipping (or no
scaling) before PCA; no covariate regression by default.

## Contents

1. Keep raw counts
2. Normalisation: what the benchmark says and which method for which task
3. Feature selection
4. Scaling and regression
5. Cell cycle
6. Code
7. Pitfalls and checks
8. Citations

## 1. Keep raw counts

Every downstream stage that does inference (pseudobulk DE, scran size factors, Pearson
residuals, scVI, SCTransform, count splitting) needs raw integer counts. Store them before
touching anything:

- scanpy: `adata.layers["counts"] = adata.X.copy()`
- Seurat v5: the `counts` layer of the RNA assay stays untouched by `NormalizeData`
- SingleCellExperiment: `assay(sce, "counts")`

Store each normalisation as its own layer or assay. Never overwrite one with another and
never apply `log1p` twice (a surprisingly common error when reloading objects).

## 2. Normalisation

### What the evidence says

Ahlmann-Eltze and Huber 2023 benchmarked 22 transformations across four families (delta
method: shifted log, acosh, log-CPM; residuals: Pearson, analytic Pearson, sctransform v2;
latent expression: Sanity, Dino; count factor models: GLM-PCA, NewWave) on consistency,
simulation with known neighbours, and deep-data downsampling. Conclusions:

- Shifted log followed by PCA performed as well as or better than the sophisticated
  alternatives. Nothing consistently beat it.
- Do not use CPM (per million) as the input to the shifted log. CPM implies an
  overdispersion of about 50, far above observed values. Scaling to the median library
  size is best; Seurat's 10 000 is acceptable.
- The number of PCs mattered much more than the choice of transformation. HVG selection
  and z-scoring made little difference to neighbour recovery.
- GLM-PCA, Sanity and NewWave were slower by orders of magnitude and not better.

### Which method for which task

| Task | Use |
|---|---|
| PCA, neighbours, clustering, UMAP | Shifted log: `log1p(counts / size_factor)` with size factors proportional to total counts and mean ~1 (target_sum = median). Alternative: analytic Pearson residuals (theta = 100, clipped at sqrt(n_cells)) or SCTransform v2. |
| HVG selection and rare-cell detection | Pearson residuals or deviance are more sensitive (Lause et al. 2021), but seurat_v3 on counts is fine as a default. |
| Marker display, dot plots, violins | Shifted-log values or SCTransform corrected counts. Never Pearson residuals (signed, gene-affine, not interpretable as expression). |
| Per-gene accuracy (fold changes, batch modelling on expression) | scran pooling size factors (`quickCluster` then `computeSumFactors`), which correct composition bias. |
| Differential expression between conditions | None of the above. Pseudobulk raw counts (see `07-differential-expression.md`). |

### Method notes

- **Shifted log.** Pseudo-count 1 is the practical default; theory suggests `1/(4*alpha)`
  but the adaptive version gave limited benefit.
- **scran pooling** (Lun, Bach, Marioni 2016). Needs a coarse pre-clustering
  (`quickCluster`); `computeSumFactors(min.mean = 0.1)` for UMI data. OSCA: library-size
  factors are usually sufficient for clustering; deconvolution matters when per-gene
  accuracy matters.
- **SCTransform v2** (Choudhary and Satija 2022). Regularised NB GLM per gene with the
  depth slope fixed at ln(10), fitted on a 2000-cell subsample with glmGamPoi; fixes the
  v1 problem of inflated residuals for very low counts (v1 called thousands of false DE
  genes between identical NK cells). Default in Seurat v5 (`vst.flavor = "v2"`), returns
  3000 variable features and corrected counts.
- **Analytic Pearson residuals** (Lause, Berens, Kobak 2021). Closed form,
  `(X - mu) / sqrt(mu + mu^2/theta)` with theta = 100, clipped at +/- sqrt(n_cells).
  `sc.experimental.pp.normalize_pearson_residuals`.

Disagreement to be aware of: pipeComp (Germain et al. 2020) found sctransform gave the best
subpopulation separability; Ahlmann-Eltze and Huber did not find it worth singling out;
Luecken and Theis 2019 recommend scran as default. All are defensible. Record which you
used and why.

## 3. Feature selection

- Select 2000 to 3000 genes (anything from 1000 to 5000 is defensible; pipeComp saw
  performance plateau around 4000).
- Compute per batch and combine. `batch_key` in scanpy, `block=` in `modelGeneVar`, split
  layers in Seurat v5 (which runs `FindVariableFeatures` per layer and derives a consensus
  set). This stops batch-specific genes dominating the HVG set and is a lightweight batch
  correction in its own right (Luecken et al. 2022: HVG selection improved integration in
  74% of comparisons).
- Match the flavour to the input. `seurat_v3` / Seurat `vst` expect raw counts.
  scanpy's default `seurat` flavour and `cell_ranger` expect log data. `seurat_v3_paper`
  ranks by number of batches first, matching Seurat's `SelectIntegrationFeatures`.
- Deviance-based selection (`scry::devianceFeatureSelection`, Townes et al. 2019) on raw
  counts is recommended by sc-best-practices and ranked best by pipeComp; use it when you
  want a normalisation-independent ranking.
- Excluding gene families from the HVG set (mitochondrial, ribosomal, haemoglobin,
  immunoglobulin or TCR variable genes, sex-chromosome genes, cell-cycle genes, MALAT1) is
  a situational judgement, not a benchmarked rule. Exclude them from the HVG set, never
  from the matrix, when they are known to dominate PCs for technical reasons. OSCA warns
  that housekeeping genes often carry real biology.
- Keep the full ranking (scanpy stores it in `var`; `modelGeneVar` returns a table) so the
  number can be revisited without recomputing.

The Seurat vs Scanpy default discrepancy is real: Rich et al. 2024 found the two
programs' default HVG sets overlap with Jaccard 0.22 on PBMC 10k. Choose a flavour
explicitly rather than relying on defaults, and record it.

## 4. Scaling and regression

- Z-scoring HVGs gives every gene equal weight in PCA. Seurat clips at 10 (`scale.max`);
  scanpy does not clip by default, so pass `max_value = 10`. Skipping scaling altogether is
  also defensible (sc-best-practices and Luecken and Theis prefer not to scale;
  Ahlmann-Eltze and Huber saw no benefit from it). Luecken et al. 2022: scaling increased
  batch removal but reduced biological conservation in integration tasks.
- Do not regress out total counts or mitochondrial fraction by default. pipeComp found
  this nearly always harmful; scanpy's own docs warn `regress_out` tends to over-correct.
  Depth-aware normalisation (SCTransform v2, Pearson residuals) is the better fix for
  depth effects.
- If you must regress several covariates, do it jointly in one call, not serially.
- Regression densifies sparse matrices; expect memory use to jump.

## 5. Cell cycle

Score every dataset; regress only with a reason.

- Score with the Tirosh et al. 2016 lists (43 S-phase, 54 G2/M genes; `Seurat::cc.genes.updated.2019`,
  or the same lists in scanpy via `score_genes_cell_cycle`). For mouse, convert symbols
  (case conversion covers most; check the handful of divergent names).
- Overlay `phase` on the embedding and check whether any cluster is defined by it.
- Regress only when cycling demonstrably drives clustering and is not the biology of
  interest. Prefer the "difference" approach (regress `S_score - G2M_score`) so
  proliferating versus quiescent remains visible while S/G2M separation within cycling
  cells is removed. In development and haematopoiesis, cycling status is often the biology.
- Cell-cycle genes can be dropped from the HVG set as a gentler alternative to regression.

## 6. Code

### Python (scanpy >= 1.10)

```python
adata.layers["counts"] = adata.X.copy()

sc.pp.highly_variable_genes(adata, flavor="seurat_v3", n_top_genes=2000,
                            layer="counts", batch_key="sample")
sc.pp.normalize_total(adata, target_sum=None)          # median library size
sc.pp.log1p(adata)
adata.layers["lognorm"] = adata.X.copy()

# optional: exclude technical gene families from the HVG set (not from the matrix)
exclude = adata.var_names.str.match(r"^(MT-|RP[SL]\d|HB[AB]|MALAT1)")
adata.var.loc[exclude, "highly_variable"] = False

sc.tl.score_genes_cell_cycle(adata, s_genes=s_genes, g2m_genes=g2m_genes)

sc.pp.scale(adata, max_value=10)                       # acts on X; HVG mask used by PCA
# Alternative for HVG/rare cells:
# sc.experimental.pp.normalize_pearson_residuals(adata, theta=100)  -> separate layer
```

### R (Seurat v5)

```r
obj[["RNA"]] <- split(obj[["RNA"]], f = obj$sample)      # per-sample layers
obj <- NormalizeData(obj, normalization.method = "LogNormalize", scale.factor = 1e4)
obj <- FindVariableFeatures(obj, selection.method = "vst", nfeatures = 2000)
obj <- JoinLayers(obj)                                    # CellCycleScoring needs one data layer
obj <- CellCycleScoring(obj, s.features = cc.genes.updated.2019$s.genes,
                        g2m.features = cc.genes.updated.2019$g2m.genes)
obj[["RNA"]] <- split(obj[["RNA"]], f = obj$sample)      # back to per-sample layers
obj <- ScaleData(obj, scale.max = 10)                    # vars.to.regress = NULL by default
# Alternative: obj <- SCTransform(obj, vst.flavor = "v2", vars.to.regress = NULL)
```

### R (Bioconductor)

```r
set.seed(1)
clust <- scran::quickCluster(sce, block = sce$sample)
sce <- scran::computeSumFactors(sce, clusters = clust, min.mean = 0.1)
sce <- scuttle::logNormCounts(sce)
dec <- scran::modelGeneVar(sce, block = sce$sample)
hvg <- scran::getTopHVGs(dec, n = 2000)
# or: scry::devianceFeatureSelection(sce, assay = "counts", batch = sce$sample)
```

## 7. Pitfalls and checks

- Running `seurat_v3` on log data, or the `seurat` flavour on counts.
- Overwriting `X` with scaled values and later using it for marker plots.
- Regressing mitochondrial fraction in tissues where it is biology (cardiomyocytes,
  hepatocytes, proximal tubule).
- Before moving on: raw counts stored; the layer used for PCA is recorded in the decision
  log; HVGs were selected per batch; the HVG list does not consist mainly of
  mitochondrial, ribosomal or ambient genes.

## 8. Citations

- Ahlmann-Eltze C, Huber W. 2023. Comparison of transformations for single-cell RNA-seq
  data. Nat Methods 20:665. https://doi.org/10.1038/s41592-023-01814-1
- Lun ATL, Bach K, Marioni JC. 2016. Pooling across cells to normalize single-cell RNA
  sequencing data with many zero counts. Genome Biol 17:75.
- Hafemeister C, Satija R. 2019. sctransform. Genome Biol 20:296. Choudhary S, Satija R.
  2022. sctransform v2. Genome Biol 23:27.
- Lause J, Berens P, Kobak D. 2021. Analytic Pearson residuals. Genome Biol 22:258.
- Townes FW et al. 2019. Feature selection and dimension reduction for single-cell RNA-seq
  based on a multinomial model. Genome Biol 20:295.
- Germain PL et al. 2020. pipeComp. Genome Biol 21:227.
- Luecken MD, Theis FJ. 2019. Current best practices in single-cell RNA-seq analysis: a
  tutorial. Mol Syst Biol 15:e8746.
- Heumos L et al. 2023. Best practices for single-cell analysis across modalities. Nat Rev
  Genet 24:550. https://www.sc-best-practices.org
- Tirosh I et al. 2016. Science 352:189 (cell-cycle gene lists).
- Rich JM et al. 2024. The impact of package selection and versioning on single-cell
  RNA-seq analysis. bioRxiv 10.1101/2024.04.04.588111
- OSCA normalisation and feature selection chapters:
  https://bioconductor.org/books/release/OSCA.basic/
