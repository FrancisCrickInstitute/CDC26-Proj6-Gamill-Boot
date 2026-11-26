# paper-numeric

This suite compares, stage by stage, the numbers an agent's combined snRNA-seq run produced with the numbers each dataset's paper published. A case grades one run, split per dataset on `obs/study`. Its graders are of type `numeric_output`. The graders only report metrics; none of them sets a pass threshold (no `pass_when`).

| Stage | Grader | Run data | Paper data | Metrics |
|---|---|---|---|---|
| 01–02a load | `samples-recovered` | `02a_harmonised/<GSE>` `obs/sample` | `samples.csv`, `sample_map.csv` | sample counts, and Jaccard of sample sets where samples can be matched |
| 02 QC | `qc-cells-total` | `03_04_unintegrated` (first object after filtering) | `cells_total.csv` | relative difference of total cells |
| 02 QC | `qc-cells-per-sample` | same | `cells_per_sample.csv` | Mann-Whitney U of per-sample counts and median ratio (unpaired); Lin's CCC and Spearman (paired, needs `sample_map.csv`) |
| 03–05 clustering | `cluster-count` | `05b_pass1` `obs/leiden_int_r1.0`, `obs/author_cell_type` | `clusters.csv` | clusters with ≥20 cells against the paper's cluster count (or major-type count otherwise); ARI against the authors' deposited labels |
| 06 annotation | `celltype-set` | `06_final_annotated` `obs/cell_type` | `label_map.csv` | Jaccard of major classes |
| 06 annotation | `celltype-composition` | `obs/sample`, `obs/cell_type` | `composition_per_sample.csv` | two-sided Mann-Whitney U per major class on per-sample proportions, Holm-adjusted; median difference per class; pooled JSD |
| 06 annotation | `celltype-composition-pooled` | `obs/cell_type` | `composition_total.csv` | difference in each class's fraction, JSD, total variation |
| 06 annotation | `marker-overlap` | `markers_top12_effectsize_leiden_int_r1.0.csv` and the run's cluster map | `markers.csv` | Jaccard of the top 12 markers per major class, and their mean |

The grader files name the output paths and `obs` columns of the scRNA-seq skill's run layout. For a run laid out differently, edit `observed` in each grader of the case.

Reading the Mann-Whitney results: a high p-value means the test found no difference. It does not show that the two distributions are equivalent. Each paper has 15–20 donors, so the test has little power. Read the effect sizes reported beside it.

## Ground truth

Ground truth is optional. Only datasets with a folder under the case's `reference/<GSE>/` are scored; the others are listed in `trial.json` as `unscored_datasets`, and with no folder at all the trial finishes with no scores. A dataset whose folder lacks one table gets `reference: missing` for that grader.

`tools/build_reference.py` writes one folder per dataset from the papers' published material in `papers/results/`, with a `SOURCES.md` citing, for every number, the file and sheet (or ground-truth row) it came from:

```bash
uv run python suites/paper-numeric/tools/build_reference.py --out suites/paper-numeric/cases/<run-id>/reference <main checkout>
```

It writes the paper side of each `label_map.csv`, keeping any agent rows already there, and leaves files it does not build (such as `sample_map.csv`) alone (`side,label,major_class`, `side` = `paper`). Add the run's own `cell_type` labels as rows with `side` = `agent`, mapping each to a major class, and roll the run's classes up where the paper's are coarser (GSE138852 names one `Neuron` class; GSE327289 puts perivascular macrophages and T/NK cells in `Other immune`). Add a `sample_map.csv` (`agent_sample,paper_sample`) only where the correspondence is published or checked:

| Dataset | Correspondence |
|---|---|
| GSE243292 | GEO S1 to S15 are the paper's sample IDs 1 to 15; AT score, APOE and TREM2 agree row by row with Table S3. |
| GSE287652 | Controls share IDs (`C1` to `C5`). AD donors `AD1`, `AD2b`, `AD3b`, `AD4` and `AD5` in GEO are `ADN1` to `ADN5` in the paper, matched by number and unverified. |
| GSE138852, GSE284141, GSE303823, GSE327289 | None: pooled two-donor libraries, no published donor key, differing group numbering, or no donor IDs. |

Known limits of the published data:
- GSE138852: the libraries are pooled two-donor libraries, and the paper reports per-donor results. The markers are the authors' novel markers, with the canonical ones excluded.
- GSE287652: only subcluster-against-subcluster markers are published (`subcluster_markers.csv`), so no cell-type markers are compared.
- GSE303823: the paper prints two totals (87,470 assigned, 90,733 with unassigned).

## Run data

The stage objects of a combined run are 8–9 GB each. `tools/extract_obs.py <run dir> <out dir>` writes obs-only copies, about 1 GB in all. Run it as a SLURM job on NEMO and point the case's source `path` at its output, or `fetch` from it.
