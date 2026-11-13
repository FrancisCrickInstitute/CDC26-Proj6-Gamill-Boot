---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3574
dispatched: 2026-11-13T14:07Z
agent: general
description: B2: metadata facts from B1 review
background: True
follow_up_to: ses_e2b4246c5ffeY6MLMLYv9urbTk
---
The review of B1 corrected two metadata facts that may bear on your analysis. Check each against what you did; don't stop your running jobs unless a fact invalidates them.

1. **Condition field names differ by object.** `ad_path_stage` exists only in the custom team's ALL object; its excGSE263468 object uses `ad_stage`, and fable5.1's ALL object uses `disease_group`, coded differently. If you took condition from an object rather than from B1's `donor_flags.tsv`, check which field and values you used.
2. **GSE327289: every AD donor is in one sequencing batch; 5 of its 12 controls are in the other.** So AD vs control is not clean there, contrary to what I told you earlier. If GSE327289 enters your AD-vs-control models, say how batch is handled. Batch cannot be a covariate there without absorbing AD, so the honest options are:
   - restrict to the shared batch;
   - or report GSE327289's contribution as confounded.

Say in your hand-back which applied and whether a result changed.
