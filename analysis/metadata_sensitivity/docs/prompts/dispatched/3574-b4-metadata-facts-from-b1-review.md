---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3574
dispatched: 2026-11-13T14:07Z
agent: general
description: B4: metadata facts from B1 review
background: True
follow_up_to: ses_e2b377c25ffeiJaJBk3QSq3XDf
---
The review of B1 corrected two metadata facts. Check them against what you did, without stopping running jobs unless a fact invalidates them.

1. **Condition field names differ by object.** `ad_path_stage` exists only in the custom team's ALL object. Its excGSE263468 object uses `ad_stage`, and fable5.1's ALL object uses `disease_group`, coded differently. If you matched random subsets on condition read from an object rather than from B1's `donor_flags.tsv`, check which field you used.
2. **GSE327289: every AD donor is in one sequencing batch.** 5 of its 12 controls are in the other.

Also from the review: chance alone gives 0–0.4 "metadata-defined" clusters per object under B1's rule. Bear that in mind if you compare against B1's 48. Say in your hand-back whether anything changed.
