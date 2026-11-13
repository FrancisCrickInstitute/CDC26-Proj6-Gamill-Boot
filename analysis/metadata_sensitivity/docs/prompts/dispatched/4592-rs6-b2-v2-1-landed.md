---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4592
dispatched: 2026-11-13T16:01Z
agent: general
description: RS6: B2 v2.1 landed
background: True
follow_up_to: ses_e2adcd6e1ffez5oyU5N0BlXd5E
---
B2 is now at version 2.1, its final. The four small fixes are applied and no verdict changed. No column was renamed or removed. Two columns were appended to `verdicts_<pool>.tsv`: `int_null_median` and `sam_fdr_median`.

Values that changed:
- `sam_fdr` is now capped at 1.
- `null_false_matters` is blank for the not-separable chemistry and region rows, so the totals are 0.23 and 0.51 for two-level rows and 0.9 and 1.2 for study rows.
- The OPC row's `note` changed. The grid should read "matters‡": chance level, carried by one control library.

Use these tables. Mrinal wants this finished quickly: hand back to BR as soon as `assemble.py` fills section 6 cleanly from B2's final tables.
