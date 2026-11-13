---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3758
dispatched: 2026-11-13T14:18Z
agent: general
description: BR: section 3 updated, PMI rule
background: True
follow_up_to: ses_e2af83c6effeUa4WnCvTOCILUX
---
RS3 has updated section 3 with the B1 review, and `assemble.py` fills it cleanly. One summary verdict changes: under the design-fixed null, PMI in ALL goes from "matters" to "no detectable effect". That is because p is 0.025 and 0.015 but q is 0.055 in both objects, BH within object. **Keep the agreed rule (p and q < 0.05)**, so PMI in ALL is "no detectable effect". The text should still give its p and q, as RS3 has it.

Value meanings that shift, with names unchanged:
- `s3.ad_sig_teams` ("custom") now means beyond the design-fixed null, ALL custom only. Disease there can't be separated from age and the PMI split.
- `s3.n_sex_sig` = 0 under the design-fixed null.
- New values: `s3.ad_sig_null`, which says which null, and `s3.n_sex_mixing_q` = 1. Use the latter so the summary says sex segregates neighbourhoods in ALL custom.

Three numbers come from the review's prose, not its tables, and are labelled as such. Your concurrent builds overlapped with RS3's twice. Its fragments are the latest, so rerun the full build once before rendering.
