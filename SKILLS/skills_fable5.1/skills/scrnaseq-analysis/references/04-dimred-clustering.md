# Stage 4: Dimensionality reduction and clustering

**Purpose:** find the structure in the data (neighbourhoods, clusters) in a space where
noise has been reduced, and produce a 2D picture for communication only.

**Default:** PCA with 50 components computed and 30 to 50 used; kNN graph on the PCA (or
integrated) embedding with k = 15 to 20; Leiden at several resolutions; UMAP for
visualisation only.

## Contents

1. PCA and choosing the number of components
2. The neighbour graph
3. Clustering with Leiden
4. Choosing a resolution and checking cluster validity
5. 2D embeddings: what they are for and what they are not
6. Code
7. Pitfalls and checks
8. Citations

## 1. PCA

- Run PCA on the scaled (or unscaled log) HVG matrix. scanpy uses the `highly_variable`
  mask automatically; Seurat uses `VariableFeatures` and needs them in `ScaleData`.
- Compute 50 components. Use 30 to 50 downstream unless the scree plot or biology argues
  otherwise. The elbow method tends to underestimate dimensionality (pipeComp) and using
  too few PCs "significantly and adversely affects results" (Seurat); over-estimating has
  little cost. JackStraw is slow and no longer routinely used. Ahlmann-Eltze and Huber 2023
  found the number of PCs affected neighbour recovery more than the normalisation did.
- Check the leading PCs against total counts, mitochondrial fraction, cell-cycle scores,
  sample and batch. A PC1 that is mostly library size suggests normalisation or QC problems
  (Townes et al. 2019: with log-normalised UMI data, zero fraction can drive PC1).
- GLM-PCA is a niche alternative; it is slow and was not better in benchmarks.

## 2. Neighbour graph

- Build the kNN graph on `X_pca` or the integrated embedding (`X_pca_harmony`,
  `X_scVI`, Seurat reduction `harmony` or `integrated.rpca`). Never on UMAP coordinates.
- k = 15 (scanpy default) to 20 (Seurat `k.param`); 10 to 30 is the usual range. Larger k
  gives coarser clusters; smaller k makes noise look like structure.
- Seurat computes a shared-nearest-neighbour (Jaccard) graph; scanpy uses UMAP's fuzzy
  connectivities. Both feed clustering and UMAP, so the UMAP is not independent
  validation of the clusters.

## 3. Clustering

Use Leiden (Traag, Waltman, van Eck 2019). Louvain can produce badly connected and even
disconnected communities (up to 16% disconnected in their tests); Leiden guarantees
connected communities and is faster. scanpy has deprecated `louvain`; Seurat still
defaults to Louvain (`algorithm = 1`), so set `algorithm = 4` (since Seurat 5.2 this uses the
leidenbase package, so no Python is needed).

- scanpy: `sc.tl.leiden(adata, resolution=r, flavor="igraph", n_iterations=2,
  directed=False, key_added=f"leiden_r{r}")`. The igraph flavour is the recommended call
  and will become the default.
- Seurat: `FindClusters(obj, algorithm = 4, resolution = r, random.seed = 0)`.
- Bioconductor: `bluster::clusterCells(sce, use.dimred = "PCA", BLUSPARAM = NNGraphParam(k = 15,
  cluster.fun = "leiden", cluster.args = list(objective_function = "modularity", resolution = 1)))`.
  `"leiden"` reaches `igraph::cluster_leiden` through bluster's suffix rule (it is not named in
  the docs), and igraph's default objective is CPM, which yields hundreds of tiny clusters on an
  SNN graph; always pass `objective_function = "modularity"`.

Run a sweep of resolutions (for example 0.2, 0.5, 1.0, 2.0) and store each under its own
key. Resolution influences the number of clusters far more than the number of PCs does.

## 4. Choosing a resolution and checking validity

There is no true number of clusters; clustering is a microscope with adjustable
magnification (OSCA). The choice is made by what the clusters are for. Evidence to use:

- **Markers.** Clusters should be separable by known marker genes at the level of
  annotation you need. Over-cluster, annotate, then merge clusters that share markers.
- **Stability.** clustree (Zappia and Oshlack 2018) shows which branches persist across
  resolutions. Bootstrapped Jaccard per cluster (scclusteval, Tang et al. 2020:
  < 0.6 unstable, > 0.85 highly stable; `bluster::bootstrapStability` for ARI). Stability
  measures reproducibility, not correctness: a poor separation can be highly stable.
- **Formal significance.** scSHC (Grabski, Street, Irizarry 2023) tests each split with a
  parametric bootstrap; heuristic pipelines split a single simulated population into
  5 to 9 clusters. Its post-hoc mode merges clusters from any existing clustering. Caveats:
  assumes unimodal expression within a population; continuous variation (cell cycle) can
  trigger splits; needs 20 or more cells per batch per cluster; about 90 minutes per
  100 000 cells.
- **Marker p-values do not validate clusters.** The clusters were defined on the same
  data, so tiny p-values are guaranteed (double dipping; see `06-annotation.md`).

After clustering, overlay the QC covariates on the clusters: doublet score, total counts,
genes detected, mitochondrial fraction, cell-cycle phase, sample. A cluster defined mainly
by one of these is a QC artefact, not a cell type. Remove doublet-enriched and low-quality
clusters, then recompute HVGs, PCA, graph and clusters.

Sub-clustering is valid and often necessary for lineages of interest; re-select HVGs and
PCs inside the subset. Deep nesting builds on possibly wrong parent labels, so stop when
sub-clusters no longer have distinct markers present in more than one sample.

## 5. 2D embeddings

UMAP and t-SNE are for looking, not measuring. Chari and Pachter 2023 showed 2D
embeddings distort distances badly (equidistant cells end up 4 to 200 times apart) and that
an arbitrary target shape can score as well on distance metrics. Lause, Berens and Kobak
2024 replied that on neighbourhood metrics UMAP and t-SNE preserve local structure far
better than 2D PCA. Both sides agree on the practical rule: do not interpret distances,
cluster sizes, gaps between clusters, or axes; never run quantitative inference (DE,
trajectories, densities, distances) on 2D coordinates. Use embeddings to generate
hypotheses and check them in PCA or graph space.

Parameters: scanpy `sc.tl.umap(min_dist=0.5, random_state=0)` (umap-learn's own default is
0.1); Seurat `RunUMAP(dims = 1:30)`. For t-SNE at large n, use PCA initialisation,
perplexity around n/100 and exaggeration (Kobak and Berens 2019). Initialisation sets the
global layout for both methods (Kobak and Linderman 2021). Fix seeds and record them.

## 6. Code

### Python

```python
sc.tl.pca(adata, n_comps=50, svd_solver="arpack")
sc.pl.pca_variance_ratio(adata, n_pcs=50, log=True)
sc.pp.neighbors(adata, n_neighbors=15, n_pcs=30, use_rep="X_pca")   # or use_rep="X_pca_harmony"
for r in (0.2, 0.5, 1.0, 2.0):
    sc.tl.leiden(adata, resolution=r, flavor="igraph", n_iterations=2,
                 directed=False, key_added=f"leiden_r{r}", random_state=0)
sc.tl.umap(adata, min_dist=0.5, random_state=0)
sc.pl.umap(adata, color=["sample", "leiden_r1.0", "doublet_score", "pct_counts_mt",
                         "log1p_total_counts", "phase"], ncols=3)
```

### R (Seurat v5)

```r
obj <- RunPCA(obj, npcs = 50)
ElbowPlot(obj, ndims = 50)
obj <- FindNeighbors(obj, reduction = "pca", dims = 1:30, k.param = 20)   # reduction = "harmony" after integration
for (r in c(0.2, 0.5, 1, 2)) obj <- FindClusters(obj, algorithm = 4, resolution = r, random.seed = 0)
obj <- RunUMAP(obj, reduction = "pca", dims = 1:30, seed.use = 0)
clustree::clustree(obj, prefix = "RNA_snn_res.")
DimPlot(obj, group.by = c("sample", "RNA_snn_res.1"))
FeaturePlot(obj, c("nCount_RNA", "percent.mt", "doublet_score", "S.Score"))
```

### R (Bioconductor)

```r
sce <- scater::runPCA(sce, subset_row = hvg, ncomponents = 50)
sce$cluster <- bluster::clusterCells(sce, use.dimred = "PCA",
                 BLUSPARAM = bluster::NNGraphParam(k = 15, cluster.fun = "leiden",
                   cluster.args = list(objective_function = "modularity", resolution = 1)))
sce <- scater::runUMAP(sce, dimred = "PCA", n_dimred = 30)
```

## 7. Pitfalls and checks

- Building the graph on UMAP coordinates, or re-using a graph built before integration.
- Using 10 PCs because an elbow plot looked like it.
- Treating UMAP proximity or island size as evidence.
- Keeping a cluster whose only markers are mitochondrial, ribosomal or cell-cycle genes.
- Before moving on: resolutions tried and the one chosen are in the decision log with the
  reason; QC overlays showed no artefact clusters, or the artefact clusters were removed and
  the pipeline re-run from HVG selection.

## 8. Citations

- Traag VA, Waltman L, van Eck NJ. 2019. From Louvain to Leiden. Sci Rep 9:5233.
- Zappia L, Oshlack A. 2018. clustree. GigaScience 7:giy083.
- Tang M et al. 2020. Evaluating single-cell cluster stability using the Jaccard
  similarity index (scclusteval). Bioinformatics 37:2212.
- Grabski IN, Street K, Irizarry RA. 2023. Significance analysis for clustering with
  single-cell RNA-sequencing data (scSHC). Nat Methods 20:1196.
- Chari T, Pachter L. 2023. The specious art of single-cell genomics. PLoS Comput Biol
  19:e1011288. Lause J, Berens P, Kobak D. 2024. The art of seeing the elephant in the
  room: 2D embeddings of single-cell data do make sense. PLoS Comput Biol.
- Kobak D, Berens P. 2019. The art of using t-SNE for single-cell transcriptomics. Nat
  Commun 10:5416. Kobak D, Linderman GC. 2021. Nat Biotechnol 39:156.
- Townes FW et al. 2019. Genome Biol 20:295. Germain PL et al. 2020. pipeComp. Genome
  Biol 21:227. Ahlmann-Eltze C, Huber W. 2023. Nat Methods 20:665.
- OSCA clustering chapters: https://bioconductor.org/books/release/OSCA.basic/clustering.html
  and https://bioconductor.org/books/release/OSCA.advanced/clustering-redux.html
- sc-best-practices: https://www.sc-best-practices.org/cellular-structure/clustering.html
