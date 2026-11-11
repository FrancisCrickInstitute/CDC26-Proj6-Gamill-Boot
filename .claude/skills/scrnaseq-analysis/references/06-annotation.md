# Stage 6: Cell type annotation and marker genes

**Purpose:** assign each cluster a biologically meaningful label, at more than one level of
granularity, with evidence that will stand up to a referee.

**Default:** combine an automated reference-based method (CellTypist, SingleR, Azimuth,
or scANVI/scArches label transfer) with manual curation against canonical markers; annotate
clusters, not cells; keep "type" and "state" in separate columns; use Cell Ontology terms;
treat marker-gene p-values as a ranking, never as inference.

## Contents

1. Principles
2. Marker-based annotation
3. Automated reference-based annotation
4. Marker detection and the double-dipping problem
5. Problem clusters: doublets, low quality, unknown
6. LLM-based annotation
7. Code
8. Pitfalls and checks
9. Citations

## 1. Principles (sc-best-practices, Heumos et al. 2023)

- Automated labels are a starting point, not an end point. Expression of known markers is
  still the most accepted evidence for a cell type. Cross-check automated labels with a
  cluster x label crosstab, confidence scores and a dot plot of canonical markers.
- Annotate clusters, not single cells, for manual work. Single cells are sparse and can
  lack markers they express. Reference methods achieve the same smoothing via majority
  voting or neighbourhood pooling.
- Annotate at several levels (lineage, type, subtype), stored as separate columns. Keep
  cell *state* (cycling, activated, stressed, interferon-responding) separate from cell
  *type*.
- Use Cell Ontology (CL) terms alongside your free-text labels; CELLxGENE and most atlases
  require them, and they make cross-dataset comparison possible.
- Validate transferred labels manually. A reference that lacks the query's cell type will
  label it confidently and wrongly.

## 2. Marker-based annotation

- Curate marker lists from the literature for the tissue and species; supplement with
  PanglaoDB (Franzén et al. 2019) and CellMarker 2.0 (Hu et al. 2023) and the Azimuth
  reference marker tables. Marker validity is tissue and species specific.
- Score gene sets per cell (`sc.tl.score_genes`, Seurat `AddModuleScore`, AUCell, UCell,
  decoupler) and summarise per cluster. Scores have biased ranges and are not reliable as
  sole per-cell classifiers (Ciernik et al. 2026); use them to support cluster-level calls.
- Show the evidence: a dot plot of canonical markers by cluster, with fraction expressing
  and mean expression, on log-normalised values (not Pearson residuals, not scaled values
  for the fraction).
- Ambient RNA produces low-level haemoglobin, immunoglobulin, LYZ and lineage markers in
  every cluster. A marker is only evidence when it is high in one cluster and near absent
  in the others.

## 3. Automated reference-based annotation

| Tool | How | Notes |
|---|---|---|
| CellTypist (Python) | Logistic regression models; `celltypist.annotate(adata, model=..., majority_voting=True)` | Input must be log1p-normalised to 10 000 counts per cell. Outputs `predicted_labels`, `majority_voting`, `conf_score`. Models at several granularities (`Immune_All_High` vs `Immune_All_Low`). `mode="prob match"` allows multi-label or unassigned. |
| SingleR (R) | Spearman correlation to reference profiles with fine-tuning; `celldex` references | `pruneScores` / `delta.next` flag low confidence; can label clusters via `clusters =`. |
| Azimuth / Seurat reference mapping (R) | `FindTransferAnchors` + `MapQuery` | Returns labels at levels l1/l2/l3 and a `mapping.score`. References for PBMC, lung, kidney, motor cortex and more. |
| scANVI / scArches (Python) | `SCANVI.load_query_data`, `predict(soft=True)` | Transfer-learn the query onto a pretrained reference (Human Lung Cell Atlas is the exemplar). sc-best-practices sets uncertainty > 0.2 to "Unknown". |
| Symphony (R) | Compressed Harmony reference | Fast query mapping. |
| popV (Python) | Consensus of eight methods with a consensus score over the Cell Ontology | Flags hard-to-annotate populations. |

Check per label: the distribution of confidence or uncertainty; whether the label is
consistent within a cluster; whether disease or perturbation states (absent from healthy
references) have been forced into the nearest healthy label.

## 4. Marker detection and the double-dipping problem

Tools: `sc.tl.rank_genes_groups(method="wilcoxon")` (the default `t-test` is less
robust; `logreg` is another option) then `sc.tl.filter_rank_genes_groups`; Seurat
`FindAllMarkers(test.use = "wilcox", only.pos = TRUE)` (v5 uses presto for speed);
`scran::scoreMarkers` (Cohen's d, AUC, log fold change in detection; deliberately no
p-values). For multi-sample data pass `block = sample` (scran) or `latent.vars` (Seurat)
and use uncorrected log-normalised values, not integrated ones.

The p-values from these tests are not valid inference, for two reasons. First, the clusters
were chosen to maximise separation on the same data, so testing those genes on those cells
is circular (double dipping): five null genes can all come out significant (Neufeld et al.
2022). Second, cells are not independent replicates. sc-best-practices, OSCA and the scanpy
documentation all say marker p-values are inflated and useful only for ranking.

What to do:

- Report effect sizes (AUC, log fold change, fraction expressing in and out of the cluster)
  and use p-values only to order the list.
- Never present cluster-marker p-values as evidence that a cluster is real. Use stability
  or scSHC for that (see `04-dimred-clustering.md`).
- When a valid test between clusters is needed, use count splitting (Neufeld et al. 2022;
  R package `countsplit` >= 4.0, Python `count-split`): thin each count into a training and
  a test matrix (epsilon = 0.5), cluster on the training matrix, test on the test matrix.
  The Poisson version is exact; the negative-binomial thinning handles overdispersion.
  ClusterDE (Song et al. 2023) and selective inference (Gao, Bien, Witten 2022) are
  alternatives.
- Condition-vs-condition tests within a cell type are much less affected, because the
  clustering was not driven by condition; see `07-differential-expression.md`.

## 5. Problem clusters

- **Doublet clusters**: co-express markers of two lineages, sit between two parent
  clusters, have few unique markers and higher library size. Check doublet scores per
  cluster (`scDblFinder::findDoubletClusters`, mean Scrublet score). Remove and re-cluster.
- **Low-quality clusters**: defined by high mitochondrial fraction, low counts, ribosomal
  or stress genes (FOS, JUN, HSP), or haemoglobin. Remove, re-run from HVG selection.
- **Unknown or novel**: label "Unknown" rather than forcing the nearest reference label.
  Before claiming novelty: check transfer uncertainty, sub-cluster, inspect the top markers
  for contamination, and confirm the population is present in more than one sample.

## 6. LLM-based annotation

GPTCelltype (Hou and Ji 2024) sends the top markers per cluster to a language model and
reports agreement with manual annotation comparable to reference-based tools on major cell
types. Caveats: confident wrong labels, non-determinism and model drift (about 85%
reproducibility reported), weaker on fine subtypes, rare and disease states, and the marker
lists fed in are themselves double-dipped. Treat as a quick first pass to be checked against
markers and references, never as the final evidence.

## 7. Code

### Python

```python
# markers for ranking
sc.tl.rank_genes_groups(adata, groupby="leiden_r1.0", method="wilcoxon", layer="lognorm",
                        use_raw=False, pts=True)
sc.tl.filter_rank_genes_groups(adata, min_in_group_fraction=0.25,
                               max_out_group_fraction=0.5, min_fold_change=1)
sc.pl.rank_genes_groups_dotplot(adata, n_genes=5, values_to_plot="logfoldchanges",
                                key="rank_genes_groups_filtered")   # the filtered set

# canonical markers
markers = {"T cell": ["CD3D", "CD3E"], "CD8 T": ["CD8A", "CD8B"], "NK": ["NKG7", "GNLY"],
           "B cell": ["MS4A1", "CD79A"], "Monocyte": ["LYZ", "CD14", "FCGR3A"]}
sc.pl.dotplot(adata, markers, groupby="leiden_r1.0", layer="lognorm", standard_scale="var")

# CellTypist (input: log1p of counts normalised to 1e4)
import celltypist
celltypist.models.download_models(model=["Immune_All_Low.pkl"])
pred = celltypist.annotate(adata, model="Immune_All_Low.pkl", majority_voting=True)
adata = pred.to_adata()
pd.crosstab(adata.obs["leiden_r1.0"], adata.obs["majority_voting"])
```

### R

```r
# Seurat v5
obj <- JoinLayers(obj)
mk <- FindAllMarkers(obj, test.use = "wilcox", only.pos = TRUE, min.pct = 0.25,
                     logfc.threshold = 0.5, latent.vars = NULL)
DotPlot(obj, features = unlist(markers), group.by = "seurat_clusters") + RotatedAxis()

# SingleR
ref <- celldex::HumanPrimaryCellAtlasData()
pred <- SingleR::SingleR(test = sce, ref = ref, labels = ref$label.main,
                         clusters = sce$cluster)
table(pred$pruned.labels, useNA = "ifany")

# Bioconductor markers without p-values
mk <- scran::scoreMarkers(sce, groups = sce$cluster, block = sce$Sample)
```

## 8. Pitfalls and checks

- A single label column mixing lineage, subtype and state.
- Accepting a reference label for a cluster whose markers contradict it.
- Reporting Wilcoxon p-values as proof of a cluster or of DE.
- Before moving on: a cluster to label map at each level with the supporting markers is
  written down; every cluster is labelled or explicitly "Unknown"; doublet and
  low-quality clusters were removed and the pipeline re-run; per-sample composition per
  label was tabulated (needed for DE design).

## 9. Citations

- Heumos L et al. 2023. Nat Rev Genet 24:550; annotation chapter
  https://www.sc-best-practices.org/cellular-structure/annotation.html
- Domínguez Conde C et al. 2022. CellTypist. Science 376:eabl5197. https://celltypist.readthedocs.io
- Aran D et al. 2019. SingleR. Nat Immunol 20:163.
- Hao Y et al. 2021. Azimuth. Cell 184:3573.
- Lotfollahi M et al. 2022. scArches. Nat Biotechnol 40:121.
- Kang JB et al. 2021. Symphony. Nat Commun 12:5890.
- Ergen C et al. 2024. popV. Nat Genet 56:2731.
- Franzén O et al. 2019. PanglaoDB. Database baz046. Hu C et al. 2023. CellMarker 2.0.
  Nucleic Acids Res 51:D870.
- Ciernik L et al. 2026. Signature scoring benchmark. Genome Res 36:630.
- Zhang JM, Kamath GM, Tse DN. 2019. Valid post-clustering differential analysis for
  single-cell RNA-seq. Cell Syst 9:383.
- Neufeld A et al. 2022. Inference after latent variable estimation for single-cell RNA
  sequencing data. Biostatistics. https://anna-neufeld.github.io/countsplit/
- Gao LL, Bien J, Witten D. 2022. Selective inference for hierarchical clustering. JASA.
- Grabski IN, Street K, Irizarry RA. 2023. scSHC. Nat Methods 20:1196.
- Hou W, Ji Z. 2024. Assessing GPT-4 for cell type annotation in single-cell RNA-seq
  analysis. Nat Methods 21:1462.
- OSCA marker detection:
  https://bioconductor.org/books/release/OSCA.basic/marker-detection.html
