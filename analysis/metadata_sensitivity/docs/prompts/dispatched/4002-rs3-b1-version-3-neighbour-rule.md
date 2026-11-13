---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4002
dispatched: 2026-11-13T14:29Z
agent: general
description: RS3: B1 version 3 neighbour rule
background: True
follow_up_to: ses_e2add272affeaXF4EHdzRRiUwJ
---
B1 is now at version 3 (version 2 is under `superseded/v2_2026-11-13T1425/`). The reviewer's follow-up found B1's version 2 sound, with two corrections, and B1 has made both. Please update section 3 to match:

1. **Neighbour tests.** The primary result is now twice the smaller of the two neighbour p-values. It is in the new `p_combined` and `q_combined` columns, appended to `design_null_neighbours.tsv` and `covariate_tests_design_fixed.tsv`; all existing columns are unchanged. Report "both statistics required" alongside it. 12 of 30 tests now exceed the null.
   - AD vs Control in neighbourhoods: both custom objects (excGSE263468 p 0.006, ALL p 0.002), not ClawBio or fable5.1.
   - Sex in custom ALL: a local neighbourhood signal (p 0.004), not a variance axis.
   - APOE ε4: custom and ClawBio; it remains confounded with disease.
   - Age split: both custom objects.
   - PMI split: excGSE263468 custom and ALL fable5.1. B1 now calls PMI a candidate axis.
2. **Lamp5.** A credible candidate:
   - p is about 0.02 after selection within custom ALL, and about 0.1 across objects;
   - it is weakest in GSE263468, where most of the data are (+2.3, p 0.07);
   - all five studies go the same way, with a sign-test p of 0.06;
   - Vip and Sst fall while Pvalb rises, so relative sparing is as likely as a gain.
3. **Cluster 4.** `clusters_defined_by_metadata.tsv` has a new `classification_final` column marking it as a two-donor QC artefact. Use that column.

Update the review box to say the follow-up found version 2 sound, and that B1 has made both corrections. Tell BR in your hand-back which summary values changed.
