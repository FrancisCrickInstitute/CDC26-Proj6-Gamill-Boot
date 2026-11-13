---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3441
dispatched: 2026-11-13T14:04Z
agent: general
description: B4: local tables for report
background: True
follow_up_to: ses_e2b377c25ffeiJaJBk3QSq3XDf
---
A note for when you finish, so the report can take your results immediately. Section 4 reads only your local folder, `analyses/metadata_sensitivity_clustering/tables/`, which is empty now. Copy your NEMO `tables/<object>/` folders there (EXC_custom, ALL_custom, EXC_fable, and any others). Each should hold `headline.tsv`, `all_runs.tsv`, `cluster_recovery.tsv`, `ceiling.tsv`, `reference_clusters.tsv` and `ceiling_per_cluster.tsv`, as your `05_aggregate.py` writes them. If you can, add a `top_donor_frac` column to `reference_clusters.tsv`, so one-donor clusters can be shown separately from flag losses. Keep your UMAP coordinate files on NEMO where they are; the report fetches them read-only. If a column changes from `05_aggregate.py`, say so in your hand-back. Mrinal wants speed: write `report.md` and hand back as soon as the first verdicts exist, marking the rest pending.
