---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4235
dispatched: 2026-11-13T14:59Z
agent: general
description: BR: include B2 interim, render
background: True
follow_up_to: ses_e2af83c6effeUa4WnCvTOCILUX
---
RS6's section 6 is ready and fills cleanly when live. Its plotted-value check passes, with 439 values. Please do these in order:

1. In `analyses.json`, set B2 to `"included": true, "interim": true`. Give it an `included_utc` and the note "interim, 14:50 UTC; ALL glutamatergic, oligodendrocyte and OPC pending".
2. Add `{{if:B2}}{{insert:tab:de-full-table}}{{endif:B2}}` to the appendix, beside the B3 line.
3. Run `s6_de.py`, then `s0_summary.py`, `appendix.py` and `assemble.py`. Then render.

In the summary matrix, mark both B2 "matters" verdicts with †, each with this detail:
- microglia without GSE327289: confounded with that study's sorted, vascular-selected material and batch restriction;
- GABAergic neurons without GSE263468: cannot be calibrated.

Give the B2 summary bullet the same caveats.

This is the first render with all five analyses. Hand back with the paths and what the summary now says, one line per analysis.
