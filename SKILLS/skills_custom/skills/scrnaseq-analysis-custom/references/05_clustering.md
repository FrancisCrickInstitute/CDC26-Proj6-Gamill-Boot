# Step 5: clustering, structure in the cell space

## Leiden on the shared graph

```python
for r in [0.1, 0.2, 0.4, 0.6, 0.8, 1.0, 1.5]:
    sc.tl.leiden(adata, resolution=r, flavor="igraph", n_iterations=2, directed=False,
                 random_state=seed, key_added=f"leiden_r{r}")
```

- igraph flavour: fast, deterministic with a seed, no disconnected clusters with 2
  iterations (sc-best-practices). `rapids_singlecell.tl.leiden` is a drop-in on GPU.
- Start **high** (1.0–1.5 for brain, 0.8 for organoids) and merge downwards; over-clustering
  then merging is safer than under-clustering (user instruction, thesis practice).

## Clustree (pyclustree) and stability

```python
from pyclustree import clustree
fig = clustree(adata, [f"leiden_r{r}" for r in resolutions], show_fraction=True,
               edge_weight_threshold=0.05)
```

- Read the tree top-down: clusters that split cleanly and persist across resolutions are
  robust; clusters that re-mix (edges crossing) are unstable and candidates for merging at a
  coarser level.
- `tables/05_cluster/stability.csv`: for each cluster at each resolution, the mean (over the
  other resolutions) of its best Jaccard overlap, a Python stand-in for clustree's
  `sc3_stability` colouring used in the thesis. Low stability + small size → outlier or merge.
- The script also writes the pairwise transition tables between consecutive resolutions.

## Markers as *supporting* evidence (catch-22 acknowledged)

`sc.tl.rank_genes_groups(adata, groupby=key, method="wilcoxon", layer="lognorm",
use_raw=False, pts=True)` then `sc.tl.filter_rank_genes_groups(min_in_group_fraction=0.25,
max_out_group_fraction=0.5, min_fold_change=1)`.

- Use markers to decide **whether two clusters differ biologically** (distinct programmes) or
  only in depth/quality (markers are ribosomal/mito/MALAT1, or none pass the filter). Do not
  report these p-values as discoveries (double dipping).
- `sc.tl.dendrogram` on cluster centroids (PCA space) gives the merge order a second opinion.

## Merging and outliers

- Provide an explicit map in `config.yaml` (as in the thesis `case_when`):

```yaml
cluster:
  working_resolution: 1.0
  merge:                      # new label: [clusters at working resolution]
    "Oligodendrocyte": ["0", "3", "7"]
    "Microglia": ["5"]
```

  Unlisted clusters keep their numeric id. Result in `obs["cluster"]`.
- Outlier rule: clusters with < `outlier_fraction` (1 %) of cells are flagged in
  `obs["cluster_outlier"]`; the thesis excluded such clusters from downstream analysis after
  checking they were not a rare real population (e.g. T cells in brain are rare *and* real;
  check markers before dropping).
- Doublet clusters: mean `doublet_score` z-scored across clusters > 2, intermediate
  `n_genes` and co-expression of two lineage programmes → drop and record.

## Sub-clustering

Only within a well-defined cell type, on a graph rebuilt from that subset (new HVGs, PCA,
neighbours). Treat sub-cluster markers with the same caution; expect depth-driven splits in
neurons.

## Outputs

`figures/05_cluster/clustree.png`, `phate_leiden_ladder.png`, `phate_cluster.png` (and `umap_*`),
`markers_dotplot_leiden_r<res>.png`, `dendrogram_leiden_r<res>.png`;
`tables/05_cluster/cluster_sizes.csv`, `stability.csv`, `transitions_leiden_r*_to_leiden_r*.csv`,
`markers_leiden_r<res>.csv` (all), `markers_leiden_r<res>_filtered.csv` (passing the
in/out-fraction and fold-change filter), `cluster_qc.csv`, `summary.json`.
Resolution keys are `leiden_r<res>` with `<res>` printed compactly (`leiden_r1`, `leiden_r0.6`, `leiden_r1.5`).
