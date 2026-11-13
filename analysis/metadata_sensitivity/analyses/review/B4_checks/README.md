# Reviewer's checks of B4

These scripts back `../B4_clustering_review.md`. They read copies of B4's NEMO work files for `EXC_custom` and `EXC_fable` (`results/*.json`, `results/*_clusters.parquet`, `design/tasks.json`, `design/halves.tsv`, `cells.parquet`, `reference/seed0/clusters_{H,U}.npy`), taken read-only at 14:58 UTC on 2026-11-13 (743 EXC_custom runs: the 8 halves and 85–99 matched draws each). Place them under `nemo_copy/<tag>/` and run from that folder's parent, with Python, pandas, numpy, scipy and scikit-learn. Run `c1_headline.py` first: it writes `out_EXC_custom_all_runs.tsv`, which the others read.

| Script | What it checks | Review finding |
|---|---|---|
| `c1_headline.py` | Recomputes every percentile and one-sided p from the per-run records, with all draws present at the snapshot | 1, 4 |
| `c2_covariates.py` | Nuclei available, effective donors, study shares, broad-class mix and restricted-reference entropy of each half and draw; percentiles adjusted for them within the null | 3, 7 |
| `c2b_adjust_technical.py` | The same adjustment with technical covariates only (nuclei, effective donors, cells used, study shares) | 3 |
| `c3_cluster_screen.py` | The per-cluster "lost with the flag" rule applied to each matched draw against the others: its false-positive rate, the expected count, and cell counts of flagged pairs | 6 |
| `c4_age_lt.py` | The age halves: CBD/PiD enrichment, and whether CBD/PiD count or GSE327289 nuclei predicts AMI and kNN within the null | 1 |
| `c5_ami_sensitivity.py` | How far AMI moves when one reference population is merged into a neighbour, against the null's spread | 2 |
| `c6_pvalue_resolution.py` | Clopper–Pearson intervals for each tail probability, Gaussian tail p, the chance that each verdict is "changes" at R = 100, AMI–kNN correlation, kNN against cells used (age ≥ 72 y) | 1, 3, 4 |
| `c7_rerun_summary.py` | The reruns below, placed in B4's null | 1, 2, 6, 7 |
| `nemo/rv_rerun_halves.py`, `nemo/rv_run.sh` | NEMO job 63974315 (`ncpu`, 16 CPU, 64 GB, 6 min, through the project launcher): three halves (`sex=female`, `age=lt_median`, `age=ge_median`), six new seeds each, with B4's own protocol and comparison code (an identical copy of `b4lib.py`, md5 `e49fb2ed509ec1433c94ae40ce66bbd0`). B4's work folder is read only; every output and cache is under `results/sort_audit/analyses/review/b4/` | 1, 2, 6, 7 |

**Addendum checks (version 3, about 17:00 UTC).** These read B4's local `tables/ALL_custom/` and copies of its `design/tasks_libmatch.json` and `halves_libmatch.tsv` (in `nemo_copy/`).

| Script | What it checks | Addendum point |
|---|---|---|
| `nemo/share_matched/rv_share_matched.py`, `rv_run2.sh`, `share_targets.json` | NEMO job 63979122 (`ncpu`, 16 CPU, 96 GB, 5 min). The two ALL "changes" halves (`chemistry=other`, `region=other`), 3 seeds each. Each half's own libraries are used, but each study's share of the 50,000 nuclei is set to the median share in that half's library-type-matched draws. The code is B4's current `b4lib.py` (md5 `67c66f2fa4ad45cbc86a1cc87999a6bc`), including `compare_within` for 5,000 neurons. Outputs are in `nemo/share_matched/out/` | 2, 3 |
| `c8_share_matched_summary.py` | The share-matched runs placed among B4's draws, beside B4's five unmatched reruns | 2, 3 |
| `c9_libmatch_details.py` | How many libraries each draw shares with the half; per-cluster Jaccard in the share-matched runs; GSE263468 donors by chemistry and region | 2, 3 |

`out/` holds each script's printed output (`*.txt`) and tables (`*.tsv`); `nemo/out/` holds the 18 rerun records and `nemo/bs4_rerun-63974315.out` the job log.
