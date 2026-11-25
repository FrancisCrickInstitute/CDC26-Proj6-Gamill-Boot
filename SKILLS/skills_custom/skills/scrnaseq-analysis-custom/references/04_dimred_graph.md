# Step 4: PCA, artefact diagnostics, one kNN graph, PHATE (and UMAP as cross-check)

## PCA to a "relatively large" dimensionality

`sc.pp.pca(tmp, n_comps=100, svd_solver="arpack", random_state=seed)` on
`obsm["X_hvg_scaled"]` (dense). Stored in `obsm["X_pca"]`, `uns["pca"]`,
`varm["PCs"]` (HVG rows filled, others zero).

Why 50–100: enough to hold rare-type variance; the thesis used 50–100 and built graphs on
48. The *choice* of how many to feed the graph is made after inspection.

## Diagnostics (all written to `figures/04_dimred/` and `tables/04_dimred/`)

1. **Variance**: scree + cumulative; an elbow suggestion is printed (not binding).
2. **PC vs QC covariates**: Spearman ρ between each PC and `log1p_total_counts`,
   `log1p_n_genes_by_counts`, `pct_counts_mt`, `pct_counts_ribo`,
   `pct_counts_in_top_20_genes`, `S_score`, `G2M_score`, `doublet_score`. |ρ| > 0.5 on an
   early PC flags a technical axis.
3. **PC vs batch/sample**: one-way R² of each PC explained by `sample_key` and `batch_key`.
   High R² on PC1–5 with no cell-class explanation → candidate for Step 6.
4. **Loadings**: top ± genes per PC (first 20 PCs) with family flags: mt, ribo, hb, heat-shock
   (`HSP*`, `DNAJ*`), immediate-early/dissociation (`FOS, JUN, EGR1, IER2, ATF3`), sex
   (`XIST`, chrY), `MALAT1`. A PC dominated by a flagged family is technical.

Decision rules:

- Early PCs separate neurons/glia/vascular (brain) or lineages (organoids) → fine.
- Early PCs track counts/genes → QC floors too lenient or ambient RNA; consider tighter
  quantile caps, CellBender, or (last resort) regressing `log1p_total_counts`.
- PCs track stress/IEG genes in sc (not sn) data → dissociation artefact; exclude those genes
  from HVGs or score and regress the signature.
- PCs track sex → exclude sex genes from HVGs.
- PCs track sample within a cell class → Step 6.

## One kNN graph

`sc.pp.neighbors(adata, n_neighbors=20, n_pcs=50, use_rep="X_pca", metric="euclidean",
random_state=seed)` (thesis: k = 20 on PCs 1:48). After integration pass
`use_rep="X_pca_harmony"` or `"X_scVI"` (then `n_pcs=None`).

- k = 15–30 is the useful range; larger k smooths small populations away, smaller k
  fragments. Keep one value and reuse the graph for Leiden, PHATE and future Milo.
- The graph lives in `obsp["connectivities"]` (symmetric fuzzy affinities) and
  `obsp["distances"]`; `uns["graph"]` records the parameters.

## PHATE from the same graph

```python
import phate
op = phate.PHATE(n_components=2, knn_dist="precomputed_affinity", t="auto",
                 n_jobs=n_jobs, random_state=seed)
adata.obsm["X_phate"] = op.fit_transform(adata.obsp["connectivities"].tocsr())
```

- `knn_dist="precomputed_affinity"` is mandatory: the zero diagonal of a kNN graph is
  otherwise auto-detected as a distance matrix. PHATE then skips its own PCA/kNN and
  diffuses on our graph; `knn`/`decay` are ignored.
- Landmarking (default 2,000 landmarks) keeps it tractable for > 100k cells.
- Fallback (`phate.mode: pca`): PHATE on `X_pca[:, :n_pcs]` with the thesis defaults
  (`knn=5, decay=40, t="auto"`, seed 12). This is the thesis/companion-notebook setting but
  uses a second, internal kNN graph; use it only if the precomputed path fails and say so.
- PHATE is preferred for its global structure (continua, trajectories). Do not interpret
  distances between distant islands quantitatively.

## UMAP (optional cross-check)

`sc.tl.umap(adata, random_state=seed)` on the same graph. Use it to confirm that cluster
adjacency in PHATE is not an artefact; never as the sole embedding.

## Outputs

`figures/04_dimred/pca_variance.png`, `pca_covariate_corr.png`, `pca_batch_r2.png`,
`phate_overview.png`, `umap_overview.png` (sample, batch, condition, QC metrics, cycle state,
doublet score); `tables/04_dimred/pca_covariate_spearman.csv`, `pca_batch_r2.csv`,
`pca_loadings.csv`, `summary.json`.
