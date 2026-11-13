---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3403
dispatched: 2026-11-13T14:02Z
agent: general
description: B2: local tables for report
background: True
follow_up_to: ses_e2b4246c5ffeY6MLMLYv9urbTk
---
A note for when you finish, so the report can take your results without delay. The report's section script reads only your local folder, `analyses/metadata_sensitivity_de/tables/`. For each pool (`exc`, `all`) it expects:
- `verdicts_<pool>.tsv`, as your `05_summarise.py` writes it, after merging the reruns (`exc2`, `all2_A`, `all2_B` and the sex reruns);
- `interactions_<pool>.tsv`, `full_de_<pool>.tsv`, `subsets_<pool>.tsv` and `crosstabs_<pool>.tsv`.

Make sure the final, merged versions are copied there from NEMO, not just left on NEMO. If a column name changes from the one in your current `05_summarise.py`, say so in your hand-back. Mrinal wants speed: as soon as the main verdicts exist, write `report.md` and hand back, marking anything still running as pending.
