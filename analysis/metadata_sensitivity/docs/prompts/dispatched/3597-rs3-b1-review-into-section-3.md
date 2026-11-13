---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3597
dispatched: 2026-11-13T14:07Z
agent: general
description: RS3: B1 review into section 3
background: True
follow_up_to: ses_e2add272affeaXF4EHdzRRiUwJ
---
The independent review of B1 is in: `analyses/review/B1_structure_review.md`, with its tables in `B1_checks/`. Your section's review placeholder should now switch on. All six of your discrepancies hold and are in it. Update `s3_structure.py` so that section 3 carries the review's corrections, read from the review's own tables where they exist:

1. **The design-fixed null.**
   - Condition exceeds it in 2 of 4 objects.
   - AD vs control exceeds it only in custom ALL, with age and the PMI split there too.
   - The PMI split exceeds it in both ALL objects.
2. **Sex, and the neighbour tests.** Sex segregates neighbours in custom ALL (q 0.002), and eight neighbour tests fall below their null where the variance test does not.
3. **Astrocytes.** The astrocyte shift is a candidate, not two-team evidence. Give the review's reasons: same donors (r = 0.55), not robust to leaving out a study, tracks oligodendrocyte share, and −5 points in GSE263468's independent donors (exploratory).
4. **Chemistry and region within GSE263468** are about half the stated size; NeuN mixing is 0.83–0.94 of chance.
5. **The cluster rule.** Chance gives 0–0.4 defined clusters per object. The PMI cluster passes only through an exception added after seeing results.

B1 itself is now correcting its analysis. Its corrected tables will follow, and your script should take them when they land. Keep the summary's value names unchanged; if a value's meaning changes, tell BR. Hand back when `assemble.py` fills the section cleanly.
