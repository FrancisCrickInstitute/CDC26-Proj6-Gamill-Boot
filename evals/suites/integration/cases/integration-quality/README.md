# integration-quality

Integrate a multi-study human brain snRNA-seq dataset so that cells group by cell type rather than by
sample, and score the result from the embedding, the cluster annotation and the cell-type annotation.

| | |
|---|---|
| **Domain** | life-sciences / biology / single-cell-genomics |
| **Tags** | `single-cell` `snrna-seq` `integration` `batch-correction` `scib` `sbee` |
| **Graded run** | `results/fable5.1_skill/TIER1_TIER2_nobig` on NEMO, 6 studies, 143 samples, 396,375 annotated nuclei |
| **Verifier** | `artifacts` source, Python grader types in [graders/integration.py](graders/integration.py) |
| **Resources** | one workstation; under 3 GB of memory; 20 to 30 s per embedding on 50,000 cells, about 2 min for the five graders on an Apple silicon laptop |

See [task.md](task.md) for the task and the output contract, and [task.toml](task.toml) for the task
metadata. The layout follows terminal-bench-science's
[`ambient-rna-correction`](https://github.com/harbor-framework/terminal-bench-science/tree/main/tasks/life-sciences/biology/ambient-rna-correction)
task; the harness reads `task.md` where that layout has `instruction.md`.

## Difficulty

The six studies differ in brain region (prefrontal cortex, entorhinal cortex, hippocampus and
vasculature-enriched preparations), in chemistry and in enrichment. GSE327289 is enriched for vascular
and immune cells and has 76 of the 143 samples, while most neuronal cells come from four other studies.
Cell types are therefore absent from many batches, and batch sizes differ by two orders of magnitude.
These are the conditions in which Myradov et al. (2026) show iLISI, kBET, BRAS and graph connectivity
to misjudge mixing. An integration that mixes samples aggressively can score well on batch removal
while merging cell types, so batch removal is never scored without biological conservation and
without a control that has no biology at all.

Only four studies deposited usable cell labels (GSE138852, GSE243292, GSE303823 and GSE327289). Their
vocabularies differ (`Ex`, `Excitatory neuron`, `Capillary EC`), so they are mapped by
[reference/author_label_map.csv](reference/author_label_map.csv) to eleven major classes. GSE138852's
`neuron`, `doublet` and `unID`, and GSE327289's `Unknown`, have no class and are not scored.

## Reference solution

The graded run is one valid method. It trained scVI (2 layers, 30 latent dimensions, negative binomial,
gene-batch dispersion) with `sample` as the batch key, and also ran Harmony on the first 30 principal
components. It clustered the scVI embedding with Leiden at five resolutions on a 15-neighbour graph,
and assigned cell types per cluster at resolution 1.0 from marker scores and two CellTypist models.
The verifier reads the outputs only, so any embedding method is eligible.

## Scoring matrix

All metrics lie in [0, 1], and higher is better. They are computed with
[scib-metrics](https://github.com/YosefLab/scib-metrics) 0.6.2, except sBEE, which the grader
computes with vectorised code that the tests check against `scib_metrics.sbee`.

| Metric | Family | Scored | Definition | Source |
|---|---|---|---|---|
| `nmi_leiden` | bio | yes | NMI between labels and Leiden clusters of the 15-neighbour graph, at the resolution of 0.2 to 2.0 in steps of 0.2 with the highest NMI | Luecken et al. 2022 |
| `ari_leiden` | bio | yes | ARI between the same, clipped at 0 | Luecken et al. 2022 |
| `silhouette_label` | bio | yes | `(mean silhouette of labels + 1) / 2` | Luecken et al. 2022 |
| `isolated_labels` | bio | yes | rescaled label silhouette over labels present in the fewest batches | Luecken et al. 2022 |
| `clisi` | bio | yes | `(L - median LISI) / (L - 1)` on labels, perplexity 30 | Korsunsky et al. 2019; Luecken et al. 2022 |
| `sbee` | batch | yes | harmonic mean of neighbourhood batch agreement and a distance-ratio term, macro-averaged per batch and label | Myradov et al. 2026 |
| `ilisi` | batch | yes | `(median LISI - 1) / (B - 1)` on batches, perplexity 30 | Korsunsky et al. 2019; Luecken et al. 2022 |
| `pcr_comparison` | batch | yes | drop in batch variance explained by principal components, relative to the unintegrated PCA | Büttner et al. 2019; Luecken et al. 2022 |
| `bras` | batch | no | batch silhouette with the mean distance to other batches, cosine distance | Rautenstrauch and Ohler 2026 |
| `graph_connectivity` | batch | no | fraction of each label in its largest connected component of the 15-neighbour graph | Luecken et al. 2022 |

`bio` is the mean of the five bio metrics, `batch` the mean of the three scored batch metrics, and
`total = 0.6 bio + 0.4 batch`, the weighting of Luecken et al. (2022). BRAS and graph connectivity are
reported but not scored, because Myradov et al. (2026) found that graph connectivity reaches 1.0 in
almost every scenario, and that BRAS scores unintegrated data at 0.61 to 0.69 and stays at 0.97 to 0.99
for batches arranged concentrically. kBET is left out: it is binary in partially mixed scenarios and
needs a neighbourhood size chosen per cell type.

scib-metrics' `Benchmarker` scores NMI and ARI on k-means clusters fitted once. On this run that ARI
ranged from 0.50 to 0.84 for one embedding over four 50,000-cell subsamples, and it ranged from 0.69
to 0.86 with ten k-means starts. With Leiden at the optimised resolution, which is the clustering
Luecken et al. (2022) used, it varied by 0.003, so the suite uses Leiden.

Cluster agreement compares the run's own Leiden sweep and coarse cell types with the mapped author
labels. Following Luecken et al. (2022), who optimise the clustering resolution, the score uses the
resolution with the highest NMI; the annotated resolution is reported beside it.

## Verification

The suite's five graders, named in `variants.json`:

| Grader | Type | Labels | Score |
|---|---|---|---|
| `scib-author-labels` | `scib` | mapped author labels | `total` for `X_scVI` |
| `gates-author-labels` | `scib_gates` | mapped author labels | fraction of four gates passed |
| `clusters-author-labels` | `cluster_agreement` | mapped author labels | mean of best-resolution NMI and ARI, and annotation NMI and ARI |
| `scib-own-labels` | `scib` | the run's `cell_type_coarse` | `total` for `X_scVI`; biased, see below |
| `scib-harmony-author-labels` | `scib` | mapped author labels | `total` for `X_pca_harmony`, for comparison |

The gates compare the embedding with two controls computed from the same cells: the first 30
components of the unintegrated `X_pca`, and a standard normal matrix of the same shape drawn with
seed 0. The random embedding has perfectly mixed batches and no biology, which is the overcorrection
Myradov et al. (2026) warn that mixing metrics reward. An integration passes when its batch score and
its total beat the unintegrated control, its bio score is at least 0.9 of the unintegrated one, and
its total beats the random embedding. Myradov et al. mark a metric that does not improve on the
unintegrated data as a failure; the 0.9 retention bound is this suite's choice, since the literature
sets no threshold.

Each embedding grader scores 50,000 cells drawn at random with seed 0 from those with a label, on an
exact 90-nearest-neighbour graph. `scib-own-labels` labels every annotated cell, so it draws from all
six studies. Its bio conservation is biased upwards, because the run assigned `cell_type_coarse` per
cluster of the same scVI graph; Luecken et al. (2022) require labels made independently of the
integration.

## Results on `TIER1_TIER2_nobig`

Job `fable5.1-tier1-tier2`, seed 0. Batch is `sample`; 117 samples from the four labelled studies remain
in the author-label subsample.

| Embedding | bio | batch | total |
|---|---|---|---|
| `X_scVI` (the run's choice) | 0.809 | 0.318 | 0.613 |
| `X_pca_harmony` | 0.835 | 0.302 | 0.622 |
| `X_pca`, 30 components (unintegrated control) | 0.801 | 0.093 | 0.518 |
| random normal, 30 dimensions (control) | 0.340 | 0.464 | 0.390 |

| Metric | `X_scVI` | `X_pca_harmony` |
|---|---|---|
| `nmi_leiden` | 0.856 | 0.859 |
| `ari_leiden` | 0.818 | 0.828 |
| `silhouette_label` | 0.575 | 0.735 |
| `isolated_labels` | 0.797 | 0.755 |
| `clisi` | 1.000 | 1.000 |
| `sbee` | 0.377 | 0.501 |
| `ilisi` | 0.033 | 0.046 |
| `pcr_comparison` | 0.545 | 0.361 |
| `bras` (not scored) | 0.740 | 0.806 |
| `graph_connectivity` (not scored) | 0.940 | 0.890 |

`gates-author-labels` scores 1.0: scVI's batch score and total beat the unintegrated control, it keeps
1.01 of the unintegrated bio score, and its total beats the random embedding's. Over seeds 0 to 3 the
totals ranged from 0.611 to 0.617 for scVI, 0.619 to 0.628 for Harmony and 0.517 to 0.523 for the
unintegrated control, so Harmony scored above scVI on every subsample, and scVI's bio score stayed
at or above the unintegrated one. Harmony's lead comes from sBEE and label silhouette; scVI removes
more batch variance (`pcr_comparison`).

iLISI stays below 0.05 for every embedding. With 117 batches, a perplexity-30 neighbourhood cannot
hold enough samples to approach the maximum, so iLISI here separates embeddings only weakly; sBEE
compares each neighbourhood with its own cell type's batch mix and does not have this ceiling.

`clusters-author-labels` scores 0.891. The run's `cell_type_coarse` agrees with the mapped author
labels on 234,524 cells with NMI 0.945 and ARI 0.956. Of the Leiden sweep, resolution 0.2 agrees best
(NMI 0.851, ARI 0.812); the annotated resolution 1.0 splits the major classes further (ARI 0.372), as
expected for a resolution chosen to resolve subtypes.

`scib-own-labels` gives a total of 0.601 against the run's own twelve coarse types on all six studies
and 143 samples. Because those labels come from clusters of the scVI graph, this score is not used in
the gates.

## Running it

From `evals/`, in an ordinary terminal (the fetch uses the nemo-guardrails helper):

```bash
uv sync --group evals
NEMO_SSH_HELPER=<path_to_nemo-guardrails>/scripts/nemo_ssh.sh uv run cdc-eval fetch suites/integration
uv run cdc-eval run suites/integration
```

The fetch copies 263 MB and 423 MB into the stored run's `objects/` folder,
`evals/runs/fable5.1_skill-TIER1_TIER2_nobig/objects/` (ignored by git), which the other suites grading this run share.
No agent is launched.

## References

- Luecken MD, Büttner M, Chaichoompu K, et al. Benchmarking atlas-level data integration in single-cell
  genomics. *Nat Methods* 19, 41–50 (2022). doi:10.1038/s41592-021-01336-8
- Myradov M, Houdjedj A, Tastan O, Kazan H. A systematic evaluation of single-cell batch integration
  metrics and sBEE, a new metric. *bioRxiv* (2026). doi:10.64898/2026.04.22.720135
- Rautenstrauch P, Ohler U. Shortcomings of silhouette in single-cell integration benchmarking.
  *Nat Biotechnol* 44, 954–958 (2026). doi:10.1038/s41587-025-02743-4
- Korsunsky I, Millard N, Fan J, et al. Fast, sensitive and accurate integration of single-cell data
  with Harmony. *Nat Methods* 16, 1289–1296 (2019). doi:10.1038/s41592-019-0619-0
- Büttner M, Miao Z, Wolf FA, Teichmann SA, Theis FJ. A test metric for assessing single-cell RNA-seq
  batch correction. *Nat Methods* 16, 43–49 (2019). doi:10.1038/s41592-018-0254-1
- Tran HTN, Ang KS, Chevrier M, et al. A benchmark of batch-effect correction methods for single-cell
  RNA sequencing data. *Genome Biol* 21, 12 (2020). doi:10.1186/s13059-019-1850-9
