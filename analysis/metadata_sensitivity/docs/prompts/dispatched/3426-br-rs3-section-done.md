---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3426
dispatched: 2026-11-13T14:04Z
agent: general
description: BR: RS3 section done
background: True
follow_up_to: ses_e2af83c6effeUa4WnCvTOCILUX
---
RS3 has finished `scripts/s3_structure.py`, and `assemble.py` fills section 3 cleanly. Your q < 0.05 rule survived its rewrite, and so did the `structure-teams` table. The summary's value names are unchanged, but `s3.donor_range` no longer carries a `%` sign, because the template adds one. That should also fix the "%%".

What it needs from you:

1. **Template, line 192.** The sentence "sex, APOE and age do not structure any embedding" holds for the variance test only. The mixing test is below its null in four cases:
   - sex in ALL custom (q = 0.002);
   - APOE and age in excGSE263468 custom;
   - AD vs control in ALL fable5.1.

   Reword it to say which test.
2. **PMI.** The summary should follow section 3. PMI "matters" for the embedding in ALL only, through the median split in ALL custom (p = 0.009, q = 0.017). Numeric PMI is within its null. PMI is recorded for only 61 donors in two studies there.
3. **The PMI-defined cluster.** My earlier note was wrong: the cluster is 60% GSE284141, not all of it. Only its GSE284141 nuclei have a PMI value. Section 3 now says this; make the summary sentence agree.

Rerender when you next can, with section 3 from RS3's final script.
