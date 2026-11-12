# Step 8: differential expression, structure in the gene space II

Two questions, two tools:

| Question | Unit of replication | Tool | Status of p-values |
|---|---|---|---|
| What characterises cluster/type X? | cells (not independent) | Wilcoxon on `lognorm` | descriptive |
| How does condition change gene expression in type X? | samples/donors | pseudobulk + PyDESeq2 | inferential |

## Markers (descriptive)

`sc.tl.rank_genes_groups(adata, groupby="cell_type", method="wilcoxon", layer="lognorm",
use_raw=False, pts=True, tie_correct=False)` → log2FC, pct in/out, BH-adjusted p. Report as
"markers", not "DE genes". Thesis used the same test and stated the independence caveat.

## Condition DE (inferential, pseudobulk)

Rationale: cells from one donor are pseudoreplicates; cell-level tests inflate false
discoveries (Squair et al. 2021; Zimmerman et al. 2021; Chen et al. 2023 eLife re-analysis of
Mathys 2019). Sum-aggregated pseudobulk with bulk GLMs performed best in benchmarks.

```python
import decoupler as dc
pdata = dc.pp.pseudobulk(adata, sample_col=sample_col, groups_col="cell_type",
                         layer="counts", mode="sum")
dc.pp.filter_samples(pdata, min_cells=10, min_counts=1000)
sub = pdata[pdata.obs["cell_type"] == ct].copy()
dc.pp.filter_by_expr(sub, group=condition_key, min_count=10, min_total_count=15,
                     large_n=10, min_prop=0.7)
dc.pp.filter_by_prop(sub, min_prop=0.1, min_smpls=2)
from pydeseq2.dds import DeseqDataSet, DefaultInference
from pydeseq2.ds import DeseqStats
dds = DeseqDataSet(adata=sub, design="~ sex + age_z + condition", refit_cooks=True,
                   inference=DefaultInference(n_cpus=n_jobs))
dds.deseq2()
st = DeseqStats(dds, contrast=["condition", "AD", "control"], alpha=0.05)
st.summary(); st.lfc_shrink(coeff="condition[T.AD]"); res = st.results_df
```

Design rules ("good modelling practices based on metadata"):

- `sample_col` = donor (or library if one per donor). ≥ 3 samples per group, otherwise skip
  the cell type and say so.
- Covariates: known confounders (sex, age, PMI, batch/study/chemistry) and anything that
  explains pseudobulk PCA variance within the cell type. Numeric covariates are z-scored
  (`age_z`). Keep the model small relative to the number of samples.
- Reference level is the first category (the script orders `[ref, test, …]`).
- Ordinal severity (Braak, CERAD) can be a numeric covariate or a factor; decide with the
  user. Interaction designs (`~ cell_type * condition`) are possible on the combined
  pseudobulk but harder to read; default is one model per cell type.
- Report per cell type: n samples per group, genes tested, DEGs at padj < 0.05 (and
  |log2FC| > 0.25), top genes, and the pseudobulk PCA.
- Robustness: a second method (edgeR QL via rpy2, or `limma-trend`) is optional; agreement
  across methods strengthens claims.

## Gene-set level follow-up (optional, after DE)

decoupler (`dc.mt.ulm` with CollecTRI/PROGENy/MSigDB) on the `stat` column; UCell-like
rank scores for signatures on cells (`decoupler` AUCell or `sc.tl.score_genes`; thesis
preferred composition-independent rank scores).

## Future: differential abundance (not run here)

- **Milo** (pertpy `pt.tl.Milo`): neighbourhoods on the **same kNN graph**
  (`make_nhoods` → `count_nhoods(sample_col)` → `da_nhoods(design="~ sex + condition")`,
  SpatialFDR); thesis method, needs the graph from Step 4.
- **scCODA** (pertpy `pt.tl.Sccoda`) on `cell_type` proportions per sample with covariates.
