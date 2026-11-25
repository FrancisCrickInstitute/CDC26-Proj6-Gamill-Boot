# Step 6: batch assessment and integration (conditional)

## When to integrate

Integrate only after evidence from Step 4/5:

- cells of one class from different samples/batches form separate clusters;
- batch R² on early PCs is high and not explained by composition;
- PHATE shows sample-wise islands within a cell class.

If cells co-cluster by type across samples already, **skip**. Batch-aware HVG selection and
per-sample QC often suffice. This is the thesis stance (RPCA over CCA because CCA erased
signal; integration "mostly for visualisation purposes").

## What to correct on

- Correct on the **technical** batch (library, 10x run, chemistry, study) whenever it is not
  perfectly confounded with the condition.
- Donor-level correction is common in AD cohorts but absorbs donor-level biology (the
  disease). Acceptable when the goal is cell-type annotation in cell space, as long as
  condition effects are tested on raw counts (Step 8) and reported as such.
- Never feed a corrected matrix to DE.

## Methods (in order of preference)

1. **Harmony** (`harmonypy`, linear, fast; scIB: strong on simpler tasks):

```python
import harmonypy as hm
ho = hm.run_harmony(adata.obsm["X_pca"][:, :n_pcs], adata.obs, batch_key,
                    random_state=seed, max_iter_harmony=20)
Z = np.asarray(ho.Z_corr); Z = Z.T if Z.shape[0] != adata.n_obs else Z
adata.obsm["X_pca_harmony"] = Z
```

2. **scVI** (scvi-tools; counts, batch key, `pct_counts_mt` as continuous covariate,
   `n_latent=30`, `n_layers=2`, `gene_likelihood="nb"`, on HVGs), as in the thesis for large
   or cross-species tasks. GPU strongly recommended. **scANVI** when trusted labels exist
   (label-aware; scIB top performer).
3. BBKNN (graph only) and Scanorama are acceptable alternatives; Seurat RPCA (R) is the
   thesis original if an R route is explicitly wanted.

## Evaluate before choosing

`scib_metrics.benchmark.Benchmarker(adata, batch_key, label_key,
embedding_obsm_keys=["X_pca", "X_pca_harmony", "X_scVI"]).benchmark()`
with a provisional `label_key` (CellTypist majority label or the working Leiden clusters).
Weigh biological conservation above batch removal (scIB suggests 60/40). Also eyeball PHATE
per sample before/after.

## After integration

Re-run Step 4 with `--use-rep X_pca_harmony` (or `X_scVI`, `n_pcs: null`) to rebuild the
**single** graph, then Step 5. Keep the unintegrated results for comparison in the report.

## Future: cross-dataset integration

Same tools, with `batch_key = study` and `condition` kept out of the batch model, plus
orthologue mapping for mouse datasets and a scANVI reference built from the best-annotated
dataset. Out of scope here.
