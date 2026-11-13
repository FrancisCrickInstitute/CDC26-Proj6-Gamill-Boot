---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3704
dispatched: 2026-11-13T14:13Z
agent: general
description: BR: B5 version 3 (S6)
background: True
follow_up_to: ses_e2af83c6effeUa4WnCvTOCILUX
---
B5 is now at version 3 (version 2 kept in `superseded/v2_2026-11-13T1405/`). It adds sensitivity analysis S6 for the Chia DLB/PDD claims, in `tables/sensitivity_chia_striatal_v3.tsv`, with the side-by-side counts updated.

- **Primary count:** unchanged at 10 reproduced of 45. C03–C06 now carry the qualifier "striatal tissue in DLB/PDD donors, S6".
- **S6a**, striatal fraction as a covariate: 8 of 45 under the registry rule, 39 under the claim-level rule.
- **S6b**, DLB/PDD donors with under 20% striatal tissue only: 9 of 43 and 38.
- **The MSR1 claims are not explained by tissue.** Their effect grows with the covariate.
- **HSPA1A keeps its direction, but its fold change drops by about 1 log2.** C04 is reproduced only without the adjustment; C06 holds in S6b only.

Add the S6 rows to section 7's sensitivity table, and show the qualifier beside C03–C06 wherever the reproduced claims are listed. Take this in the next render along with the rest.
