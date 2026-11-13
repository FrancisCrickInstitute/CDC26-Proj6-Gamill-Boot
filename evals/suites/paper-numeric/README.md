# paper-numeric

This suite compares, stage by stage, the numbers an agent's combined snRNA-seq run produced with the numbers each dataset's paper published. It has one case per run, named after the run as in the other suites: `fable5.1_skill-TIER1_TIER2_nobig` (NEMO `results/fable5.1_skill/TIER1_TIER2_nobig`), split per dataset on `obs/study`. Its graders are of type `numeric_output`. The graders only report metrics; none of them sets a pass threshold (no `pass_when`).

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

A dataset whose paper does not publish a table gets `reference: missing` for that grader. It does not end the trial in error.

Reading the Mann-Whitney results: a high p-value means the test found no difference. It does not show that the two distributions are equivalent. Each paper has 15–20 donors, so the test has little power. Read the effect sizes reported beside it.

To grade another run on the same datasets, copy the case directory under the new run's id, point `variants.json` at `../../../../runs/<run-id>`, and add the run's labels to `AGENT_LABELS` in `tools/agent_maps.py`.

## Ground truth

`cases/fable5.1_skill-TIER1_TIER2_nobig/reference/<GSE>/` holds one folder per dataset. Each folder's `SOURCES.md` cites, for every number, the file and sheet (or ground-truth row) it came from. Regenerate the folders in this order, because the first script rewrites every CSV:

```bash
uv run python suites/paper-numeric/tools/build_reference.py   # paper side, from papers/results/
uv run python suites/paper-numeric/tools/agent_maps.py        # agent side of label_map.csv, sample_map.csv
```

`agent_maps.py` maps this run's `cell_type` labels to major classes. A run with other labels needs entries added to `AGENT_LABELS`. Samples are matched only for GSE243292 (checked) and GSE287652 (by number, unverified); the other datasets get only the unpaired metrics.

Known limits of the published data:
- GSE138852: the agent's samples are pooled two-donor libraries, and the paper reports per-donor results. The markers are the authors' novel markers, with the canonical ones excluded.
- GSE287652: only subcluster-against-subcluster markers are published (`subcluster_markers.csv`), so no cell-type markers are compared.
- GSE303823: the paper prints two totals (87,470 assigned, 90,733 with unassigned).

## Run data

The stage objects are 8–9 GB each. A job on NEMO wrote obs-only copies of them (`tools/extract_obs.py`, job 63971927) to `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/evals/extracts/fable5.1_skill/TIER1_TIER2_nobig`. `fetch` copies about 1 GB of these into the stored run, `evals/runs/fable5.1_skill-TIER1_TIER2_nobig/objects/`, with the two marker tables into its `tables/`. `runs/` is git-ignored: run data and analysis outputs are never committed.

```bash
NEMO_SSH_HELPER=<nemo-guardrails>/scripts/nemo_ssh.sh uv run cdc-eval fetch suites/paper-numeric
uv run cdc-eval run suites/paper-numeric
```
