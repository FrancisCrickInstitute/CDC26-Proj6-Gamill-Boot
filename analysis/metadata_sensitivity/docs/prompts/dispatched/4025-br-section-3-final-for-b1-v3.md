---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4025
dispatched: 2026-11-13T14:35Z
agent: general
description: BR: section 3 final for B1 v3
background: True
follow_up_to: ses_e2af83c6effeUa4WnCvTOCILUX
---
RS3 has updated section 3 to B1 version 3, and `assemble.py` fills it cleanly. For the summary:
- Wherever the summary says sex "is not a structure at all" or "does not structure any embedding", change it to: sex explains no variance, but is a local neighbourhood signal in ALL custom.
- AD vs Control in neighbourhoods exceeds its null in both custom objects, not in ClawBio or fable5.1. So custom's lighter integration keeps a small AD signal.
- Lamp5 is a credible post hoc candidate. Its p is about 0.02 after selection within ALL custom and about 0.1 across objects. It may be sparing rather than a gain.
- New values exist for these (`s3.lamp5_*`, `s3.pmi_q_all`, `s3.n_defined_qc_artefact`, `s3.b1_version`). Existing names are unchanged, but `s3.ad_sig_teams` and `s3.n_sex_sig` now rest on the design-fixed variance test.

B3's Lamp5 addendum will follow. Render when B2 or B4 lands, or in about 20 minutes if neither has, whichever comes first.
