---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3597
dispatched: 2026-11-13T14:07Z
agent: general
description: BR: B1 review into report
background: True
follow_up_to: ses_e2af83c6effeUa4WnCvTOCILUX
---
The B1 review is in: `analyses/review/B1_structure_review.md`. Its verdict is sound with corrections, two of them major. B1 is now correcting its analysis, and B3 is re-testing the astrocyte addendum. Until their corrected tables arrive, the report must say these things plainly. Section 3 belongs to RS3; I'll ask it to make the section changes, and you handle the summary, section 1 and the synthesis.

1. **Disease in the embedding.** With the design held fixed, AD vs control exceeds its null only in custom ALL. There, age and the PMI split exceed it too. Condition exceeds it in 2 of 4 objects. The summary should no longer say "AD exceeds the null with custom's integration" without that qualification.
2. **Sex.** "Sex does not structure any embedding" holds for the variance test only. The neighbour test finds sex segregating in custom ALL (q 0.002).
3. **Astrocytes.** The astrocyte shift is a candidate, not two-team evidence: the same donors appear in both teams, it is not robust to leaving out a study, and an exploratory check in GSE263468's 28 independent donors goes the other way. B3's +29/+15 addendum is subject to the same caveat until B3's re-test lands.
4. **Section 1 metadata facts, to correct:**
   - in GSE327289 every AD donor is in one batch and 5 of 12 controls are in the other, so AD vs control is not clean there;
   - condition fields differ by object (`ad_path_stage` is in custom ALL only; custom excGSE263468 uses `ad_stage`; fable5.1 ALL uses `disease_group`), so analyses take condition from `donor_flags.tsv`;
   - GSE243292's male call rests on XIST and chrY.
5. **Cluster rule.** Chance alone yields 0–0.4 defined clusters per object, so "none defined by AD or sex" carries little weight. Say so wherever the report counts them.

Fold these in alongside the B3 and B5 version-2 integration, and rerender once.
