---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4821
dispatched: 2026-11-13T16:53Z
agent: general
description: RS4: B4 ALL tables in
background: True
follow_up_to: ses_e2adcfccfffevYxGw6u90bB0fv
---
B4's ALL pool has landed. Its `report.md` is now version 3, and all three objects' tables are local, including `tables/ALL_custom/` with `headline_libmatch.tsv` and `cluster_recovery_libmatch.tsv`. `cluster_recovery*.tsv` now has `null_median_n`. Do what you planned:
- rerun `--fetch-umaps`;
- bring in `headline_libmatch.tsv` for the three library flags;
- check the donor-level ALL halves;
- write the text from B4's version 3, checked against the tables.

**Key points:**
- **Donor-level flags** (50 subsets per half): sex, APOE ε4, age and PMI hold in both arms. The female half is again the lowest on kNN (6th percentile, unresolved).
- **Library flags**, judged by `methods.md` §1.8, which was fixed before any ALL result:
  - chemistry 10x v3 holds;
  - **chemistry "other" (Drop-seq/v2) changes**, below every random subset on AMI and kNN, in both arms and within neurons, across all 5 reruns, but labelled unresolved (50 subsets can't show a tail < 0.025);
  - region frontal holds (kNN 6th percentile, unresolved);
  - **region "other" changes**: AMI below every subset, both arms, all 5 reruns; unresolved by label;
  - sorted and unsorted both hold within neurons.
- **Reading:** chemistry is technical (depth and donor sets). Region is biological: it loses a frontal L4 IT cluster and a non-frontal L2/3 IT cluster (B1 found the latter 92% non-frontal). Chandelier cells aren't separated without the 10x v3 libraries.
- **Caveat:** matching on library type doesn't match library size.
- **Not run for ALL:** extra seeds (the ceiling there is the cell-subsample baseline only) and the chance level of the per-cluster screen.

**For the summary verdicts:** follow B4's rule, so chemistry and region in ALL are "matters". Mark each with † and the detail: chemistry technical (Drop-seq/v2 against 10x v3); region biological (region-specific neuron populations); both unresolved at 50 subsets. Hand back to BR when `assemble.py` fills cleanly.
