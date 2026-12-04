# F2: MapMyCells per-cell labels for GSE263468 (fast track)

Agent F2, 2026-11-13, 11:40 to 12:05 UTC. NEMO folder: `results/sort_audit/fasttrack/mmc_gse263468/`. Scripts: `scripts/` (the same files are in `/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/mmc_gse263468/scripts/`).

## Status

`labels.tsv.gz` is complete. It has one row for each of GSE263468's 424,528 deposited nuclei: 259,454 NeuN-sorted and 165,074 unsorted, each fraction mapped in its own job. Every check passed (`checks.json`): 424,528 rows, keys unique, the key set equal to the deposit's, every key of the form `GSE263468:<barcode as deposited>`, and no empty values. Every label path is in the taxonomy and every supertype has a broad class. The key set is also identical to the `cell_id` set of our Azimuth table for GSE263468 (`qc/crosscheck.json`), so the two join without loss. `READY` is written.

| File | Content |
|---|---|
| `labels.tsv.gz` | `cell_key`, `mmc_class`, `mmc_subclass`, `mmc_supertype`, `mmc_class_prob`, `mmc_subclass_prob`, `mmc_supertype_prob`, `mmc_broad` (the columns in section 3 of the brief). `_prob` is the bootstrapping probability, the same quantity as the custom team's `mmc_*_prob` |
| `labels_qc.tsv.gz` | `cell_key`, the taxonomy IDs per level (`CS20230505_*`), `avg_correlation` and `aggregate_probability` per level |
| `vocab_to_class.tsv` | One row per supertype (139): `source`, `column`, `value`, `n_cells` (all nuclei pooled), `broad_class`, `basis`, `subclass`, `broad_class_from_subclass_only` |

## Method

Allen MapMyCells (`cell_type_mapper` 1.7.5, git `5c49988`), `map_to_on_the_fly_markers`, hierarchical (class > subclass > supertype), per cell, with no clustering step. Settings are the custom team's: SEA-AD MTG `precomputed_stats.20231120.sea_ad.MTG.h5` (md5 `60ee2e7e…`, the same file the team mapped with); `query_markers.n_per_utility 15`; `reference_markers.log2_fold_min_th 0.5`; normalisation `raw`; 100 bootstrap iterations at factor 0.9; `rng_seed 0`; 16 processors. `verbose_csv True` only adds the second quality measure to the output.

The environment was the team's `results/skills_custom/TIER1n2/env/.venv`, used read only. No bytecode was written, every cache pointed into our folder, and the venv has no new files since 11:52.

Each fraction's query file (`query/query_<fraction>.h5ad`) held three things only: raw counts, unversioned Ensembl IDs (`var` index) and `cell_key` (`obs` index). `obs` has no columns, and `uns`, `obsm` and the layers are empty. The fraction was chosen when the file was written, from the prepared object's `sort_fraction`. The mapper never saw it, nor the sample IDs or anything else from `obs`.

All 61,541 genes of the prepared object were kept, identical in every query file. Of the reference's 36,601 genes, 36,476 are in the query and 125 are absent. The runs used 1,996 distinct marker genes across 28 parent nodes.

## Run time and memory

| Job (Slurm ID) | Nuclei | Elapsed | Of which: writing the query / mapper (type assignment) | Peak memory (Slurm MaxRSS) |
|---|---|---|---|---|
| NeuN-sorted (63971510) | 259,454 | 5 min 09 s | 70 s / 235 s (157 s) | 18.9 GiB |
| Unsorted (63971511) | 165,074 | 4 min 04 s | 64 s / 175 s (113 s) | 15.3 GiB |
| Independence subset, 3 runs (63971512) | 5,000 | 3 min 23 s | 32 s / 47 to 49 s per run | 7.0 GiB |
| Assemble and compare (63971642) | 424,528 | 57 s | | 10.7 GiB |

Requests were 16 CPUs and 128 GB for each fraction job, which is far more than needed. The team's own GSE263468 run took 848 s with 32 processors. Its log shows `OMP_NUM_THREADS=32` in every worker, an oversubscription that we avoided by setting the BLAS threads to 1. MaxRSS is Slurm's figure for the batch step. Neither my in-job memory sampler nor the cgroup peak was readable inside the container.

## Does a nucleus's label depend on the other nuclei in the file?

**Only through the random bootstrap draws, and by no more than changing the random seed.** The tool's code chooses markers from the reference and the query's gene list, not from the query's expression values. Because the gene list is the same in every file, every run used exactly the same marker genes (`independence/independence_summary.json`). The bootstrap draws its random marker subsets per chunk of cells, so a nucleus's draws depend on which file and chunk it is in.

The test used 5,000 NeuN-sorted nuclei, drawn at random (seed 20261113) and mapped on their own:

| Level | Full run vs subset alone (same seed): same label | Subset, seed 0 vs seed 1 (noise floor): same label | Subset, seed 0 vs seed 0 again |
|---|---|---|---|
| class | 99.80% (4,990/5,000; 95% CI 99.63 to 99.89) | 99.88% (99.74 to 99.95) | 100% |
| subclass | 99.18% (4,959; 98.89 to 99.40) | 99.12% (98.82 to 99.34) | 100% |
| supertype | 98.18% (4,909; 97.77 to 98.52) | 97.64% (97.18 to 98.03) | 100% |

The intervals are Wilson intervals, treating nuclei as independent. This is a technical check, not a donor-level estimate.

- Splitting the file changes about as many labels as re-running with another seed: 0.2% of nuclei at class, 0.8% at subclass, 1.8% at supertype. A run repeated on the same file is identical.
- The composition hardly moves. The total variation distance between the 5,000 nuclei's label compositions in the full and subset runs is 0.0016 at class, 0.0022 at subclass and 0.0086 at supertype (seed vs seed: 0.0004, 0.0024, 0.0096). No single type's share changes by more than 0.08 percentage points. This is the quantity that matters for comparing the two fractions, which were run as separate files.
- The changes fall on uncertain nuclei. With a full-run probability of 1, 99.6 to 100% of labels are kept. Between 0.5 and 0.9, 95 to 97% are kept. Below 0.5, 74 to 77% at subclass and supertype (`independence/agreement_by_prob_band.tsv`).

## Quality measures: which one is informative?

Distributions over all 424,528 nuclei pooled (`qc/quality_measures.tsv`, `qc/quality_histograms.tsv`):

| Level | Bootstrapping probability: ≥ 0.9 / exactly 1 / 10th percentile | avg_correlation: median (IQR) / 10th percentile | aggregate_probability: ≥ 0.9 |
|---|---|---|---|
| class | 95.3% / 87.0% / 0.98 | 0.60 (0.47 to 0.71) / 0.37 | 95.3% |
| subclass | 88.1% / 76.9% / 0.86 | 0.50 (0.37 to 0.61) / 0.27 | 85.0% |
| supertype | 74.0% / 50.9% / 0.70 | 0.40 (0.29 to 0.50) / 0.20 | 64.2% |

AUC for predicting that a label is reproduced, using the measure's value in the first run:

| Level | Bootstrapping probability (full vs subset; seed vs seed) | avg_correlation | aggregate_probability |
|---|---|---|---|
| class | 0.999; 0.997 | 0.963; 0.965 | 0.999; 0.997 |
| subclass | 0.964; 0.983 | 0.859; 0.828 | 0.987; 0.988 |
| supertype | 0.833; 0.856 | 0.667; 0.655 | 0.962; 0.962 |

Spearman correlation with the number of genes detected (`qc/quality_vs_depth.tsv`):

| Level | Bootstrapping probability | avg_correlation |
|---|---|---|
| class | 0.38 | 0.67 |
| subclass | 0.32 | 0.56 |
| supertype | 0.29 | 0.59 |

**Conclusion.** The earlier warning holds at class level: 95% of nuclei score at least 0.9 and 87% score exactly 1, so the bootstrap probability separates only the bottom few percent there. It holds less at supertype, where 26% score below 0.9.

avg_correlation has more spread, but it mostly measures sequencing depth. Its median rises from 0.43 to 0.73 at class level across the five depth quintiles (`qc/quality_by_depth_band.tsv`). It also predicts whether a label holds up much worse than the probabilities do.

For flagging uncertain labels, use the bootstrapping probability at class and subclass, and the aggregate probability (the product down the hierarchy) at supertype. Do not use avg_correlation as a filter without allowing for depth: depth differs between the two query files (median counts per nucleus 3,315 and 2,416), so a cut on it would remove nuclei unequally from the fractions.

Caveat: being reproduced under re-sampling is what the bootstrap probability estimates by construction, and it is not correctness. No measure here was tested against true cell types.

## mmc_broad

`mmc_broad` takes the broad class from the subclass, except for supertypes that name another of the spec's twelve classes. This rule was written from the taxonomy (`precheck/taxonomy_sea_ad_mtg.tsv`, `scripts/supertype_to_broad.tsv`) before any label was read:

- Under VLMC: `SMC-SEAAD`, `Pericyte_1` and `Pericyte_2-SEAAD` → `mural`; `VLMC_1` → `fibroblast`.
- Under Microglia-PVM: `Monocyte` → `other_myeloid`; `Lymphocyte` → `lymphoid`; the `Micro-PVM_*` supertypes → `microglia`. The taxonomy does not separate perivascular macrophages from microglia.

This differs from F1's "broad class from the subclass" rule for `cus_mmc_broad`. Under that rule, pericytes and smooth muscle become fibroblast, and monocytes and lymphocytes become microglia. `vocab_to_class.tsv` carries both columns so the two can be made consistent. Both mappings are provisional until the definitive SEA-AD mapping arrives.

## Caveats

- **Every nucleus has a label.** There was no quality control and no doublet removal, and MapMyCells always returns the nearest type. Low-quality nuclei and doublets carry a label, usually with a lower probability.
- **Region mismatch.** The reference is middle temporal gyrus; GSE263468 is frontal (BA9), precuneus (BA7) and primary visual cortex (BA17). Area-specific neurons, such as primary visual cortex's layer 4 neurons, map to the nearest MTG type.
- **Gene list differs from the team's GSE263468 run.** I kept all 61,541 genes; the team kept 43,692 after its gene QC on seven merged studies. Ours includes 1,712 more reference genes. The two runs share 1,949 of about 1,996 marker genes (Jaccard 0.95; per-node median 0.93, minimum 0.58 at one subclass node). Same-cell labels from the two runs will therefore differ slightly, beyond the bootstrap noise above.
- **Depth.** GSE263468 mixes 10x v2, 10x v3 and Drop-seq libraries, so depth differs between nuclei. Depth drives avg_correlation and, more weakly, the probabilities.
- The independence intervals treat nuclei as independent; they are not donor-level intervals.

## Not done (by instruction)

No author labels were opened. No label was tabulated by sort fraction or by any metadata: the quality distributions pool both runs, and the independence check reports only agreement rates. Nothing was written outside this folder.

## Log of failures

The first assembly job (63971586) stopped after 22 s. With `verbose_csv`, `cell_type_mapper` 1.7.5 names the average correlation `<level>_correlation_coefficient`, not `<level>_avg_correlation`. I fixed the reader (`scripts/mmc_io.py`) and re-ran it as 63971642. Nothing else failed.
