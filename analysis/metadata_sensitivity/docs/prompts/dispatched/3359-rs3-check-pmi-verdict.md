---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3359
dispatched: 2026-11-13T14:01Z
agent: general
description: RS3: check PMI verdict
background: True
follow_up_to: ses_e2add272affeaXF4EHdzRRiUwJ
---
Two checks from BR's first render, in addition to what you are doing:

1. **PMI verdict.** In that build your verdicts mark PMI as "matters" for the embedding in ALL. B1's report says age, PMI and APOE ε4 are not beyond their nulls. Check against B1's `covariate_ranking.tsv` (p and q columns, per object): which PMI variable (numeric or median split), which object, p or q, and did your rule use q < 0.05? BR added a q < 0.05 condition to your draft early on; check it survived your rewrite. Make the verdict follow B1's q-values and the rule as stated.
2. **The PMI cluster.** B1's `clusters_defined_by_metadata.tsv` has one cluster defined by the PMI split: custom excGSE263468 cluster 4, doublet/ambient, all from GSE284141, the only study with PMI in that pool. Say so in the section: it is a study effect, not a PMI one, and B1's summary sentence "none by PMI" should be read with that.

Keep the value names the summary uses unchanged (`s3.donor_range`, `s3.ad_sig_teams`, `s3.n_sex_sig`, `s3.n_defined`). Tell BR and me in your hand-back what changed.
