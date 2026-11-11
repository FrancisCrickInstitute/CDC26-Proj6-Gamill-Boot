# Stage 5: Batch correction and integration

**Purpose:** make cells of the same type from different samples, lanes, chemistries or
studies share neighbourhoods, so clustering and annotation reflect biology rather than
processing, without erasing condition effects.

**Default:** first look at the unintegrated data. If a batch effect is present, use
Harmony on the PCA for simple designs (a handful of samples, same chemistry, one lab) and
scVI or scANVI for complex ones (many donors, several studies or chemistries). Evaluate
with scib-metrics. Use the integrated embedding only for neighbours, clustering, UMAP and
label transfer. Differential expression always goes back to raw counts.

## Contents

1. Decide whether to integrate
2. Choose the batch variable
3. Methods and what the benchmarks say
4. Evaluate the result
5. Over-correction
6. Code
7. Pitfalls and checks
8. Citations

## 1. Decide whether to integrate

Run the standard pipeline unintegrated (HVG per batch, PCA, neighbours, Leiden, UMAP).
Colour the embedding by sample, batch, chemistry and condition. Tabulate cluster x sample.
A batch effect is present when clusters are dominated by one sample where the same cell
type is expected in all samples. A cluster present in only one sample can also be real
(a sample-specific population), so look at its markers before deciding.

Integration is not mandatory. Single-lab experiments with one chemistry often overlap
already, and every correction method removes some biological variation. sc-best-practices
says so explicitly. Integrating malignant cells across patients is a known trap: tumour
cells differ genuinely between patients (copy-number driven), so integrate only the
non-malignant compartment, or re-check malignant results unintegrated.

Fully confounded designs (all of condition A on one day or chemistry, all of condition B on
another) cannot be rescued. Say so in the report; the fix is experimental (multiplexing,
balanced processing).

## 2. Choose the batch variable

The batch key defines what gets removed. "Sample" is the usual default and gives the
strongest correction but is most likely to be confounded with biology (one donor per
condition). Coarser keys (donor, processing day, study) are safer when samples are
confounded with the variable of interest. For multi-study atlases, scvi-tools users set
`batch_key` to sample or study and pass chemistry, suspension type and assay as
categorical covariates. There is no single rule: try two or three definitions and score
them.

Always select HVGs per batch before integrating (`batch_key`, `block =`, split layers):
Luecken et al. 2022 found this improved integration in 74% of comparisons. Scaling
increased batch removal but reduced biological conservation in that benchmark.

## 3. Methods and what the benchmarks say

Luecken et al. 2022 benchmarked 16 methods on 13 tasks (over a million cells, 85 batches)
with 14 metrics, weighting biological conservation 0.6 and batch removal 0.4.

| Method | Output | Benchmark verdict | Use when |
|---|---|---|---|
| Harmony | corrected embedding | Strong on simple tasks and simulations, best usability; outside the top third on complex nested tasks. The only consistently well-calibrated method in Antonsson and Melsted 2025 (it does little when there is no batch effect). | Default for simple designs. |
| scVI | embedding (latent space) | Top tier on complex, nested-batch tasks; no labels needed. Poorly calibrated in Antonsson and Melsted 2025 (alters data even without batch). | Many donors or studies, large data, no trusted labels. |
| scANVI | embedding | Top tier; uses cell-type labels (can be partial) to preserve labelled biology. | Complex tasks when labels exist for at least some cells. |
| Scanorama | embedding and corrected expression | Top tier without labels. | Alternative to scVI without a GPU. |
| scGen | corrected expression | Ranked first most often but needs labels and did not scale to a million cells. | Rare. |
| Seurat RPCA | embedding (v5 `IntegrateLayers`) | Conservative (less correction than CCA); consistently strong in Arevalo et al. 2024 (image-based profiling, so indirect evidence). | R users, simple designs. |
| Seurat CCA | embedding | Favours batch removal; merged distinct cell types in complex tasks. | Avoid for complex designs. |
| fastMNN | embedding | Balanced on RNA tasks; MNN was poorly calibrated in Antonsson and Melsted 2025. | Bioconductor users. |
| BBKNN | graph only | Fastest; favours batch removal; no corrected values for scoring. | Quick overview of very large data. |
| ComBat | corrected expression | Fast; partly failed on nested batches; the corrected matrix must not be used for DE. | Rare. |

sc-best-practices distils this to: Harmony and Seurat for simple batch correction; scVI,
scANVI, scGen, Scanorama for complex integration; run several and score them.

## 4. Evaluate the result

Visual inspection is necessary but not sufficient (OSCA calls mixing on UMAP "a comforting
illusion"). Use scib-metrics to score candidate embeddings on both axes:

- Batch removal: silhouette batch, iLISI, kBET, graph connectivity, PC regression.
- Biological conservation: isolated-label scores, NMI/ARI of clusters vs labels, cell-type
  silhouette, cLISI.

Scores are min-max scaled within a run, so they compare methods within that run only; most
biological metrics need labels (a coarse first-pass annotation is enough). Also check that
canonical markers still mark the same clusters and that condition-specific states expected
from the biology still exist.

## 5. Over-correction

Any method that forces batches to mix removes biology confounded with batch. Diagnostics:
cluster x condition tables before and after; markers of expected condition-specific states;
both batch and bio metrics, never batch mixing alone; re-run the populations of interest
unintegrated. scANVI and scGen preserve the biology encoded in their labels, but signal
absent from the labels (spatial location, disease state) can still be removed. Harmonise
label vocabularies across datasets before using scANVI.

## 6. Code

### Python

```python
sc.pp.highly_variable_genes(adata, n_top_genes=2000, flavor="seurat_v3",
                            layer="counts", batch_key="sample")
sc.tl.pca(adata, n_comps=50)

# Harmony (call harmonypy directly; scanpy.external is deprecated from scanpy 1.13)
import harmonypy as hm
ho = hm.run_harmony(adata.obsm["X_pca"], adata.obs, ["sample"], random_state=0)
Z = ho.Z_corr                                     # harmonypy >= 2: cells x PCs; older: PCs x cells
adata.obsm["X_pca_harmony"] = Z if Z.shape[0] == adata.n_obs else Z.T

# scVI / scANVI (GPU recommended)
import scvi
hv = adata[:, adata.var["highly_variable"]].copy()      # scvi-tools recommends training on HVGs
scvi.model.SCVI.setup_anndata(hv, layer="counts", batch_key="sample",
                              categorical_covariate_keys=["chemistry"])
vae = scvi.model.SCVI(hv, n_layers=2, n_latent=30, gene_likelihood="nb")
vae.train()
adata.obsm["X_scVI"] = vae.get_latent_representation()
lvae = scvi.model.SCANVI.from_scvi_model(vae, adata=hv, labels_key="coarse_label",
                                         unlabeled_category="Unknown")
lvae.train(max_epochs=20, n_samples_per_label=100)
adata.obsm["X_scANVI"] = lvae.get_latent_representation()

# Evaluate
from scib_metrics.benchmark import Benchmarker
bm = Benchmarker(adata, batch_key="sample", label_key="coarse_label",
                 embedding_obsm_keys=["X_pca", "X_pca_harmony", "X_scVI", "X_scANVI"], n_jobs=-1)
bm.benchmark(); bm.plot_results_table(min_max_scale=False); results = bm.get_results()

# Downstream on the chosen embedding
sc.pp.neighbors(adata, use_rep="X_pca_harmony", n_neighbors=15)
sc.tl.leiden(adata, resolution=1.0, flavor="igraph", n_iterations=2, key_added="leiden_int")
sc.tl.umap(adata)
```

### R (Seurat v5)

```r
obj[["RNA"]] <- split(obj[["RNA"]], f = obj$sample)
obj <- NormalizeData(obj) |> FindVariableFeatures() |> ScaleData() |> RunPCA()
obj <- IntegrateLayers(obj, method = HarmonyIntegration, orig.reduction = "pca",
                       new.reduction = "harmony")
# alternatives: RPCAIntegration (k.weight = 100; lower for small batches), CCAIntegration,
# FastMNNIntegration (SeuratWrappers), scVIIntegration (reticulate + conda env)
obj <- FindNeighbors(obj, reduction = "harmony", dims = 1:30) |>
       FindClusters(algorithm = 4, resolution = 1) |>
       RunUMAP(reduction = "harmony", dims = 1:30)
obj <- JoinLayers(obj)     # before markers / DE / export
```

### R (Bioconductor)

```r
set.seed(1)
mnn <- batchelor::fastMNN(sce, batch = sce$Sample, subset.row = hvg, k = 20, d = 50)
reducedDim(sce, "MNN") <- reducedDim(mnn, "corrected")
# or harmony::RunHarmony(sce, group.by.vars = "Sample")
```

Harmony defaults (R, harmony >= 1.2): `theta = 2`, `sigma = 0.1`, `lambda = 1`,
`max_iter = 10`. Increase `theta` for stronger correction.

## 7. Pitfalls and checks

- Using corrected expression values (ComBat, Seurat v3 `IntegrateData`, scGen, MNN
  corrected matrix) for DE or for marker fold changes. OSCA shows MNN correction creating
  artificial DE between cell types and smoothing out a real disease effect (INS-IGF2
  example). Das et al. 2023: batch-corrected data rarely improves DE; batch as a model
  covariate on raw counts does.
- Treating condition as batch.
- Reporting UMAP mixing as proof of success.
- Before moving on: the decision to integrate (or not) is justified in the decision log;
  the embedding used for the graph is named; candidate methods were scored or at least
  compared visually with markers; condition-specific biology was checked.

## 8. Citations

- Luecken MD et al. 2022. Benchmarking atlas-level data integration in single-cell
  genomics. Nat Methods 19:41. https://doi.org/10.1038/s41592-021-01336-8
- Antonsson SE, Melsted P. 2025. Batch correction methods used in single cell RNA
  sequencing analyses are often poorly calibrated. Genome Res 35:1832.
- Arevalo J et al. 2024. Evaluating batch correction methods for image-based cell profiling.
  Nat Commun.
- Das S et al. 2023. Benchmarking integration of single-cell differential expression.
  Nat Commun 14:1364.
- Kujawa T et al. 2022. Influence of single-cell RNA sequencing data integration on the
  performance of differential gene expression analysis. Front Genet 13:1009316.
- Korsunsky I et al. 2019. Harmony. Nat Methods 16:1289.
- Lopez R et al. 2018. scVI. Nat Methods. Xu C et al. 2021. scANVI. Mol Syst Biol.
  Gayoso A et al. 2022. scvi-tools. Nat Biotechnol.
  https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/harmonization.html
- Hao Y et al. 2024. Seurat v5. Nat Biotechnol 42:293.
  https://satijalab.org/seurat/articles/seurat5_integration
- Haghverdi L et al. 2018. MNN. Nat Biotechnol 36:421.
- scib-metrics: https://scib-metrics.readthedocs.io ; OpenProblems batch integration
  leaderboard: https://openproblems.bio/benchmarks/batch_integration
- OSCA, using corrected values:
  https://bioconductor.org/books/release/OSCA.multisample/using-corrected-values.html
- sc-best-practices integration chapter:
  https://www.sc-best-practices.org/cellular-structure/integration.html
