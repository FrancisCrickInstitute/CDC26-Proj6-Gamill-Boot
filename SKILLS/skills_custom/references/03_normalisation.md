# Step 3: normalisation, feature selection, cell cycle, scaling

## Two matrices, two purposes (thesis rule)

| Matrix | Where | Used for |
|---|---|---|
| raw counts | `layers["counts"]` | pseudobulk DE, scVI, CellTypist input, Scrublet |
| shifted log | `X` and `layers["lognorm"]` | gene-level comparison, marker tests, scores, plots |
| regressed + scaled HVGs | `obsm["X_hvg_scaled"]` | PCA only |

## Normalisation (light touch)

`sc.pp.normalize_total(adata, target_sum=1e4)` then `sc.pp.log1p(adata)`.

- The shifted logarithm with a size factor benchmarks as well as or better than SCTransform,
  scran and latent-factor models for downstream PCA/clustering (Ahlmann-Eltze & Huber 2023);
  it is also what the thesis used for all gene-level comparisons.
- A **fixed** `target_sum` (1e4, thesis value) is preferred over scanpy's median default so
  every dataset in the collection is on the same scale. Avoid CPM-style 1e6 (inflates
  overdispersion of low counts).
- Analytic Pearson residuals (`sc.experimental.pp.normalize_pearson_residuals`) are a valid
  alternative for *feature selection* and rare-type detection; do not use them as `X`.

## Feature selection

`sc.pp.highly_variable_genes(adata, flavor="seurat_v3_paper", n_top_genes=3000,
layer="counts", batch_key=batch_key)` (`seurat_v3` when there is a single batch).

- Batch-aware selection avoids batch-specific genes and is a mild batch correction by itself.
- Exclude `mt`, `ribo`, `hb` genes from the HVG set (config `norm.exclude_from_hvg`); add
  `sex` (`XIST`, chrY genes) when the cohort is mixed-sex and sex is not a question.
- 2,000–4,000 genes suit brain data; the thesis used 6,000–10,000 within SCTransform. More
  genes → more rare-type resolution but more noise/compute.

## Cell cycle (removed by default, per user instruction)

- Gene set: `assets/cell_cycle_cardoso_thesis_mouse.tsv` (thesis Sup. Table; columns `s`,
  `g2m`, `g1`). As in the companion notebook, S-like = `(s ∪ g1) \ g2m`, G2M = `g2m`. For
  human data symbols are upper-cased and intersected with `var_names`. Alternative:
  `assets/cell_cycle_tirosh2016.csv`.
- `sc.tl.score_genes_cell_cycle(adata, s_genes=..., g2m_genes=...)` on `lognorm` →
  `S_score`, `G2M_score`, `phase`; plus `cc_diff = S_score − G2M_score` and
  `cycle_state ∈ {Other, Cycling, M-phase}` (thesis naming).
- Regression target is the **difference** (thesis): it removes within-cycle phase
  differences but keeps cycling vs non-cycling separation (relevant for proliferating
  microglia/OPCs). Use `regress_keys: [S_score, G2M_score]` to remove all cycle signal, or
  `[]` if the user wants cell cycle retained.

## Regression and scaling (on the HVG matrix only)

```python
hv = adata[:, adata.var.highly_variable].copy(); hv.X = hv.X.toarray()
sc.pp.regress_out(hv, keys=["pct_counts_mt", "cc_diff"], n_jobs=n_jobs)
sc.pp.scale(hv, max_value=10)
adata.obsm["X_hvg_scaled"] = hv.X.astype("float32")
```

- Regressing mito % mirrors the thesis SCT call; for nuclei it is nearly a no-op and can be
  dropped.
- Scaling to unit variance with clipping at 10 is the classic pre-PCA step (user listed
  scaling explicitly). It is applied only to the HVG working matrix, never to `X`.
- `regress_out` is linear and moderate; it is the "light touch" counterpart of SCT's
  `vars.to.regress`. Do not regress sample/batch here; that is Step 6's job.

## Outputs

`figures/03_norm/hvg.png`, `cycle_state_by_sample.png`; `tables/03_norm/hvg.csv`,
`cell_cycle_genes_used.csv`, `summary.json`.
