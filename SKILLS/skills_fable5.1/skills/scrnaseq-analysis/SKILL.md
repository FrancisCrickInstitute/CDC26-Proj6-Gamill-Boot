---
name: scrnaseq-analysis
description: >
  Gold-standard, statistically sound workflow for single-cell RNA-seq analysis, from loading
  counts through QC, normalisation, clustering, integration and annotation to pseudobulk
  differential expression, in Python (scanpy/scverse) or R (Seurat, Bioconductor). Use this
  skill whenever the user mentions scRNA-seq, snRNA-seq, 10x Genomics, Cell Ranger, AnnData,
  Seurat, Scanpy, SingleCellExperiment, h5ad, UMAP, Leiden clustering, cell type annotation,
  doublets, ambient RNA, batch correction/Harmony/scVI, marker genes, or differential
  expression between conditions in single-cell data, even if they only ask for one step
  (e.g. "find DE genes between treated and control cells" or "annotate these clusters").
  Also use it to review or critique an existing single-cell analysis plan or script.
---

# scRNA-seq analysis: best-practice workflow

This skill guides an agent through a single-cell RNA-seq analysis up to and including
differential expression. It is language agnostic: every stage has Python (scanpy/scverse)
and R (Seurat v5+, Bioconductor/OSCA) routes. The priorities, in order, are statistical
validity, reproducibility, and clarity of evidence. Speed and prettiness come last.

The reasoning and the citations live in `references/`. Read the stage file before doing
that stage; it is short and it will stop you from making the standard mistakes.

## How to work

1. **Start with `references/00-design-and-reproducibility.md`.** Settle the question,
   the unit of replication, confounding, and the environment before touching data. Copy
   `assets/decision_log_template.md` into the project and fill it as you go.
2. **Work stage by stage** (table below). Each stage ends with checks; do not move on
   until they pass. Save an object per stage.
3. **Look before you decide.** Several decisions (integrate or not, which resolution,
   which cells are doublets, whether a design has enough replicates) can only be made from
   plots and tables. Produce them, read them, record the decision and the reason.
4. **Ask the user** when a decision changes the biology and the data cannot settle it:
   tissue-specific QC thresholds, which cell types the question is about, whether a
   confounded design should still be tested, what the batch variable is.
5. **Stop after differential expression.** Differential abundance, enrichment,
   trajectories and cell-cell communication are out of scope; name them as next steps.
6. **Report** with `assets/report_template.md`. Every number in the report traces to a
   parameter in the decision log.

## The stages

| # | Stage | Default | Reference |
|---|---|---|---|
| 0 | Design, environment, conventions | Sample is the replicate; pinned env; explicit params | `references/00-design-and-reproducibility.md` |
| 1 | Loading | Per sample, Ensembl IDs, sample sheet joined, raw matrix kept | `references/01-loading.md` |
| 2 | Cell calling, ambient RNA, QC, doublets | Per-sample MAD thresholds (5 MADs; mito 3 MADs and > 8%), scDblFinder/Scrublet with platform rate; scores kept, predicted doublets and doublet clusters removed after inspection | `references/02-qc-filtering.md` |
| 3 | Normalisation, HVGs, scaling | Shifted log at median depth; 2000 HVGs per batch on counts; scale with clip 10 or no scaling; no regression by default | `references/03-normalisation-features-scaling.md` |
| 4 | PCA, graph, clustering, embedding | 50 PCs computed, 30 to 50 used; k 15 to 20; Leiden at several resolutions; UMAP for display only | `references/04-dimred-clustering.md` |
| 5 | Integration | Only if a batch effect is seen; Harmony for simple designs, scVI/scANVI for complex; score with scib-metrics; embedding never used for DE | `references/05-integration.md` |
| 6 | Annotation and markers | Reference tool + canonical markers + manual curation on clusters; hierarchy; Cell Ontology; marker p-values rank only | `references/06-annotation.md` |
| 7 | Differential expression | Pseudobulk (sum counts per sample x cell type) with edgeR QL / DESeq2 / limma-voom; >= 3 replicates; sanity checks for ambient, sex, stress genes | `references/07-differential-expression.md` |

Stages 2 (cell calling, ambient, doublets) and the per-batch HVG step in 3 are the ones
most often skipped in ad hoc analyses; they are not optional here.

Tool versions and API changes checked on 2026-11-11: `references/tool-versions.md`.

## Principles that override convenience

- **Cells are not replicates.** Any inference about a condition (disease, treatment,
  genotype, time) is made at the sample level with pseudobulk or a mixed model that has a
  sample random effect. Wilcoxon, t-test, logistic regression and MAST without a random
  effect, applied to cells, give false discoveries that grow with cell number (Squair et al.
  2021; Zimmerman et al. 2021; Murphy and Skene 2022; Junttila et al. 2022).
- **Raw counts are sacred.** Keep them in a layer. Pseudobulk DE, scran size factors,
  Pearson residuals, scVI, SCTransform and count splitting all need them. Never run DE on
  normalised, scaled or batch-corrected values (Das et al. 2023).
- **Marker-gene p-values are not evidence.** Clusters were defined on the same data, so
  tests between them are circular (double dipping, Neufeld et al. 2022) and cells are not
  independent. Use markers for ranking and annotation with effect sizes; use count splitting
  or pseudobulk when a valid between-cluster test is needed; use stability or scSHC for
  cluster validity.
- **2D embeddings are pictures.** Distances, sizes and gaps on UMAP/t-SNE are not
  interpretable and nothing quantitative is computed on them (Chari and Pachter 2023; Lause
  et al. 2024). The neighbour graph and PCA/integrated space are where inference happens.
- **Per sample, then merge.** Cell calling, ambient profiles, doublet rates, QC thresholds
  and HVG selection are all per capture or per batch. Concatenate after.
- **Be permissive early.** Flag cells and clusters rather than deleting them; stringent
  global filters remove real but unusual cells (pipeComp). Revisit after annotation.
- **Look before correcting.** Integration is applied only when the unintegrated data show a
  batch effect, with the batch key chosen deliberately, and scored on both batch removal
  and biological conservation. A confounded design cannot be rescued computationally.
- **Explicit beats default.** Seurat and Scanpy defaults differ enough to change results
  (Rich et al. 2024). Set and record every parameter; pin versions; set seeds.

## Decision points the agent must make and record

| Decision | How to decide | Where |
|---|---|---|
| Cells or nuclei; platform | From the user / sample sheet | 00, 01, 02 |
| Re-call cells from the raw matrix? | Low-RNA cell types expected, no clean knee, implausible cell number | 02 |
| Ambient correction? | Haemoglobin/lineage markers everywhere, nuclei, marker-driven questions | 02 |
| Mito threshold | Tissue (Osorio and Cai 2021); nuclei near zero | 02 |
| Normalisation | Shifted log by default; Pearson residuals/SCTransform v2 when rare cells or depth effects matter | 03 |
| Regress covariates? | No by default; cell cycle only if it drives clustering and is not the biology | 03 |
| Number of PCs | 30 to 50; never from the elbow alone | 04 |
| Resolution | Markers + stability (clustree, bootstrapped Jaccard) + scSHC if needed | 04 |
| Integrate? Which method? Batch key? | Unintegrated plots and crosstabs; design complexity; scib-metrics | 05 |
| Annotation level for DE | From the biological question | 06, 07 |
| DE method and design | Replicates per group; paired or not; covariates from pseudobulk PCA | 07 |
| Fewer than 3 replicates | n = 2 minimal design, say so; n = 1 descriptive only | 07 |

## Scripts and assets

All paths in this skill are relative to the skill's own folder, `${CLAUDE_SKILL_DIR}` (shown
as the skill's base directory when it loads). Copy templates into the project rather than
editing them in place, and when a template needs the helper scripts' location (the R
template's `SKILL_SCRIPTS`), set it to `${CLAUDE_SKILL_DIR}/scripts/R` resolved to an
absolute path.

- `scripts/python/qc_utils.py`: per-sample MAD outlier flags, QC summary table, platform
  doublet rate. No scanpy dependency; has a self-test (`python qc_utils.py`).
- `scripts/R/qc_utils.R`: the same in base R, on a metadata data frame (`obj@meta.data` or
  `as.data.frame(colData(sce))`).
- `scripts/python/pseudobulk_pydeseq2.py`: pseudobulk with decoupler 2.x and PyDESeq2,
  one cell type at a time, with replicate checks and LFC shrinkage. CLI and importable.
- `scripts/R/pseudobulk_edger.R`: pseudobulk with scuttle and edgeR 4 quasi-likelihood,
  per cell type, with replicate checks, `glmTreat` option and ambient/sex/stress gene flags.
  CLI and sourceable.
- `scripts/python/workflow_template.py` and `scripts/R/workflow_template_seurat.R`:
  end-to-end templates for stages 1 to 7 with CHECKPOINT comments. Copy, fill the
  PARAMETERS block, run stage by stage. They are templates, not pipelines: the checkpoints
  need a human or an agent reading plots.
- `assets/decision_log_template.md`: the record of every threshold and choice.
- `assets/report_template.md`: the structure of the final write-up.

Bioconductor (SingleCellExperiment) code for each stage is in the reference files; the
R template is Seurat-based because that is the more common entry point, and the two
interoperate through `as.SingleCellExperiment` and `anndataR`.

## Minimal command sequences

Python (scanpy), the spine of stages 2 to 6, parameters explicit:

```python
sc.pp.calculate_qc_metrics(a, qc_vars=["mt","ribo","hb"], percent_top=[20], log1p=True, inplace=True)
sc.pp.scrublet(a, expected_doublet_rate=0.008 * a.n_obs / 1000)          # per sample
adata = ad.concat(adatas, label="sample", index_unique="-", join="inner", merge="same")
sc.pp.highly_variable_genes(adata, flavor="seurat_v3", n_top_genes=2000, layer="counts", batch_key="sample")
sc.pp.normalize_total(adata, target_sum=None); sc.pp.log1p(adata); adata.layers["lognorm"] = adata.X.copy()
sc.tl.pca(adata, n_comps=50); sc.pp.neighbors(adata, n_neighbors=15, n_pcs=30)
sc.tl.leiden(adata, resolution=1.0, flavor="igraph", n_iterations=2, key_added="leiden_r1.0")
sc.tl.umap(adata, min_dist=0.5)
sc.tl.rank_genes_groups(adata, "leiden_r1.0", method="wilcoxon", layer="lognorm", use_raw=False)
```

R (Seurat v5+):

```r
obj <- merge(objs[[1]], objs[-1], add.cell.ids = samples)                 # per-sample layers
obj <- NormalizeData(obj) |> FindVariableFeatures(nfeatures = 2000) |> ScaleData(scale.max = 10) |> RunPCA(npcs = 50)
obj <- IntegrateLayers(obj, method = HarmonyIntegration, orig.reduction = "pca", new.reduction = "harmony")  # only if needed
obj <- FindNeighbors(obj, reduction = "harmony", dims = 1:30) |> FindClusters(algorithm = 4, resolution = 1) |> RunUMAP(reduction = "harmony", dims = 1:30)
obj <- JoinLayers(obj); mk <- FindAllMarkers(obj, test.use = "wilcox", only.pos = TRUE)
```

Pseudobulk DE, either language: `scripts/python/pseudobulk_pydeseq2.py` or
`scripts/R/pseudobulk_edger.R` (sum counts per sample x cell type; filter pseudobulks
with < 10 cells; `filterByExpr` per cell type; TMM; `~ covariates + condition`;
BH per cell type; shrink LFCs for ranking).

## What a finished analysis contains

- Processed objects per stage with raw counts, log-normalised values, embeddings, clusters,
  labels, QC metrics and doublet scores.
- Figures: per-sample QC distributions; PC checks; embedding by sample, condition, QC
  covariates, clusters and labels; marker dot plot; per-sample composition; pseudobulk PCA
  per cell type; volcano/MA plots.
- Tables: cells per sample at every step; cluster to label map with markers; DE results per
  cell type with n samples per group, n cells per pseudobulk, shrunken log2FC, FDR.
- The filled decision log and the report, with software versions and seeds.

## Key sources

- Heumos L et al. 2023. Best practices for single-cell analysis across modalities. Nat Rev
  Genet 24:550 and the companion book https://www.sc-best-practices.org
- Amezquita RA et al. 2020. Orchestrating single-cell analysis with Bioconductor (OSCA).
  Nat Methods 17:137. https://bioconductor.org/books/release/OSCA/
- Luecken MD, Theis FJ. 2019. Current best practices in single-cell RNA-seq analysis. Mol
  Syst Biol 15:e8746.
- Germain PL, Sonrel A, Robinson MD. 2020. pipeComp. Genome Biol 21:227.
- Ahlmann-Eltze C, Huber W. 2023. Comparison of transformations for single-cell RNA-seq
  data. Nat Methods 20:665.
- Luecken MD et al. 2022. Benchmarking atlas-level data integration. Nat Methods 19:41.
- Squair JW et al. 2021. Confronting false discoveries in single-cell differential
  expression. Nat Commun 12:5692.
- Neufeld A et al. 2022. Count splitting. Biostatistics. Grabski IN et al. 2023. scSHC.
  Nat Methods 20:1196.
- Chari T, Pachter L. 2023. The specious art of single-cell genomics. PLoS Comput Biol.
- Rich JM et al. 2024. The impact of package selection and versioning on single-cell
  RNA-seq analysis. bioRxiv.

Per-stage citations with URLs are at the end of each reference file.
