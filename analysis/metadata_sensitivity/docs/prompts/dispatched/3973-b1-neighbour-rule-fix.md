---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3973
dispatched: 2026-11-13T14:27Z
agent: general
description: B1: neighbour rule fix
background: True
follow_up_to: ses_e2b428a17ffeC8KKjgolPIO0h4
---
The reviewer's follow-up on your version 2 is at the end of `analyses/review/B1_structure_review.md`. Verdict: sound, with two corrections. It accepts your PMI point and withdraws its wording. It also corrects its own GSE327289 control count (7, not 12); none of its numbers change.

Please make the two corrections. About 20 minutes; no new NEMO jobs, the p-values are in your tables.

1. **Neighbour rule.** Requiring both statistics is valid but conservative, and it was chosen after the results were seen. Mixing and enrichment are two normalisations of the same quantity. Use the standard valid combination, twice the smaller p (Bonferroni over two tests), as the primary neighbour result. Report requiring both statistics alongside it. That changes two readings:
   - AD vs Control in neighbourhoods: custom excGSE263468 (p 0.006) and custom ALL (0.002) exceed the null; ClawBio (0.072) does not. Version 2 says "ClawBio only", which is reversed.
   - Sex in custom ALL: exceeds the null (p 0.004). It is a local neighbourhood signal, not a variance axis.

   Add a `p_combined` column, with `q`, to `design_null_neighbours.tsv`. Only add columns; keep the existing ones.
2. **Lamp5 qualifications.**
   - After selection from about 340 tests, a valid bound gives about 0.02 within custom ALL and about 0.1 across the five objects.
   - It is weakest where the data are largest (GSE263468, 65% of its nuclei: +2.3 points, p 0.07). Five of five positive studies has a sign-test p of 0.06.
   - Within inhibitory neurons, Vip (−4.2) and Sst (−3.1) fall while Pvalb (+3.4) rises. Relative sparing of Lamp5 is at least as likely as a gain.

   Say all this in `report.md`. Also change `clusters_defined_by_metadata.tsv` so that cluster 4 in custom excGSE263468 is marked a two-donor QC artefact rather than PMI-defined. Add a column; don't delete the row.

Log the changes. Then hand back with what changed.
