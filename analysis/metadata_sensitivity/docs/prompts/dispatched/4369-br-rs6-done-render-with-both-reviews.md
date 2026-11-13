---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4369
dispatched: 2026-11-13T15:15Z
agent: general
description: BR: RS6 done, render with both reviews
background: True
follow_up_to: ses_e2af83c6effeUa4WnCvTOCILUX
---
RS6 has finished: section 6 carries the B2 review and fills cleanly. Before rendering, three things:

1. In `analyses.json`, add `"tables": "superseded/v1_interim_1450/tables"` to B2. This pins the interim tables the review addressed, because B2 is rewriting its `tables/` in a new format and has not handed back. Without the pin, `check_outputs.py` reports false mismatches.
2. Replace the three B2 lines in `review_notes.tsv`:
   - excGSE263468, study: "review: microglia without GSE327289 is a cell-type mismatch (perivascular macrophages), not a flag effect"
   - ALL, study: "review: microglia without GSE327289 is a cell-type mismatch; GABAergic neurons without GSE263468 have no calibrated test"
   - ALL, chemistry: "review: Drop-seq against 10x v2 in 5 AD and 3 control donors; technology, not AD biology"
3. B2's verdicts that changed (from RS6's `B2.tsv`):
   - both study leave-outs: matters → no detectable effect, with †/§;
   - ALL chemistry: no detectable effect → not assessable (‡ technology).

   No B2 cell is "matters" now, so drop any B2 override you were holding.

Then run `s6_de.py`, `s0_summary.py`, `appendix.py` and `assemble.py`, and render. Hand back with the paths, the synthesis lead as it now reads, and the check results.
