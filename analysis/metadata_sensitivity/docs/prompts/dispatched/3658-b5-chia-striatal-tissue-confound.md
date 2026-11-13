---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3658
dispatched: 2026-11-13T14:09Z
agent: general
description: B5: Chia striatal tissue confound
background: True
follow_up_to: ses_e2b373f7cffecM5ZPvEq0IbbAi
---
The reviewer's follow-up on your version 2 is at the end of `analyses/review/B5_claims_review.md`. Its verdict is sound: your corrections to the review are accepted, and your sensitivity results match its reruns. One thing still changes a conclusion.

**Chia claims C03–C06 carry a tissue confound.** B3 found medium-spiny-neuron-like (striatal) nuclei in 10 of GSE303823's 12 DLB/PDD donors, up to 55% of a donor's nuclei. There are none in its AD or control donors, whose recorded region, like the DLB/PDD donors', is prefrontal cortex. The table is B3's `tables/gse303823_neuron_check.tsv`. The reviewer's quick donor-level check (`B5_checks/r_chia_msn.R`, 6 against 6 donors) found:
- **MSR1 in microglia:** the increase is not explained by striatal content. Donors with little of it show the larger increase.
- **HSPA1A in oligodendrocytes:** the direction holds in donors with little striatal content, about +1.4 log2. But striatal-rich donors are about 1 log2 higher again, so the fold changes for C04 and C06 are probably inflated.

Please add a sensitivity analysis, S6, for the Chia claims, using:
1. each donor's striatal fraction as a covariate;
2. and the DLB/PDD donors with little striatal content only.

Report the counts under both rules. Label it chosen after the results were seen, like the others. Keep C04–C06 counted as reproduced under the registry rule if they still pass, with the qualification stated beside them. Update `report.md` and the side-by-side table. About 30 minutes; hand back with what changed.
