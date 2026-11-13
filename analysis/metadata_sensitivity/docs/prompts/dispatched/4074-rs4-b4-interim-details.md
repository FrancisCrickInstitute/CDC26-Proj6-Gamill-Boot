---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4074
dispatched: 2026-11-13T14:37Z
agent: general
description: RS4: B4 interim details
background: True
follow_up_to: ses_e2adcfccfffevYxGw6u90bB0fv
---
B4 has handed back its interim. Details for your section 4 build:

- **New columns from B4's `05_aggregate.py`:**
  - `reference_clusters.tsv` adds `top_donor`, `top_donor_frac`, `donors_for_90pct`, `one_or_two_donor_cluster`, `defining_donors`, `team_cluster_best`, `team_cluster_jaccard` and `b1_defined_by`.
  - `cluster_recovery.tsv` adds `ref_n_cells`, `one_or_two_donor_cluster`, `defining_donors`, `top_study`, `top_study_frac` and `b1_defined_by`, plus two new `fate` values: "absent: its defining donor(s) not in this half" and "absent: its study not in this half".
- **Files not there yet:** EXC_custom has no `ceiling_per_cluster.tsv`, and its `ceiling.tsv` is empty until the seed jobs finish (about 15:00 UTC).
- **ALL pool:** it uses 50 matched subsets per half, not 100, decided before any ALL subset ran. It finishes at about 17:30 UTC.
- **UMAP coordinates:** on NEMO in `work/<tag>/results/*_umap.npz` and `work/<tag>/reference/seed0/umap_*.npy`.
- **Headline:**
  - Sex holds in both teams' objects and both arms.
  - Age < 72 y "changes" (interim, p = 0.019, AMI, arm H), confounded with tauopathy subtype in GSE327289; arm U holds.
  - Per-cluster flag losses are at chance level, except Sst interneurons merging in the female half (custom only).
  - For the age and APOE halves, arm U is the one to read, because Harmony partly removes AD structure in GSE327289.
