---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4298
dispatched: 2026-11-13T15:04Z
agent: general
description: RS6: B2 review into section 6
background: True
follow_up_to: ses_e2adcd6e1ffez5oyU5N0BlXd5E
---
The independent review of B2 is in: `analyses/review/B2_de_review.md` (checks in `B2_checks/`). Verdict: sound with corrections, three of them major. B2 is applying it and will send corrected tables. Until those arrive, update section 6 to carry the review, with a review box.

1. **Microglia without GSE327289** compares two cell types. GSE327289's immune nuclei are perivascular macrophages, and 10 of the 11 genes have the *opposite* sign there, not a weaker effect. The result is fragile in excGSE263468. Show it as "†: cell-type mismatch, not a flag effect".
2. **Chemistry in ALL** is Drop-seq against 10x v2, in 8 donors (5 AD, 3 control). Its effects correlate 0.90–0.92 with a pure technology contrast; region and depth differ too. Not AD biology.
3. **GABAergic neurons without GSE263468** become "not assessable": the study rule is met by random pseudo-studies 17–45% of the time. Drop the sentence "lost precision, not a different effect".
4. **The replication r** mostly measures data share. Say so wherever Figure 6.2 or the text uses it, and point to half-against-half agreement.
5. **Calibration and provenance:**
   - Limma's nominal interaction FDR is optimistic here.
   - Label the pseudo-study P as a check added after the first results.
   - Say that the endothelial, pericyte, fibroblast and T-cell findings rest mostly on GSE327289, with 7 controls.

Hand back to BR when `assemble.py` fills cleanly, listing the summary verdicts that changed.
