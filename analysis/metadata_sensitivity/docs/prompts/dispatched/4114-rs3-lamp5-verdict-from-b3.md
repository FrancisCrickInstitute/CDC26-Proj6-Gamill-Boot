---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4114
dispatched: 2026-11-13T14:39Z
agent: general
description: RS3: Lamp5 verdict from B3
background: True
follow_up_to: ses_e2add272affeaXF4EHdzRRiUwJ
---
B3 has re-estimated B1's Lamp5 candidate (`metadata_sensitivity_composition/report.md` Addendum B, `tables/lamp5_full.tsv`). The verdict is not a Lamp5 gain, and not a finding:

- **No gain outside GABAergic neurons.** Against references outside GABAergic neurons Lamp5 is flat, while Sst falls, so the data favour relative sparing.
- **Label-dependent.** The within-GABAergic shift is +3.8 / +2.3 / +2.7 / +0.3 points across custom clusters, custom MapMyCells, fable5.1 and ClawBio.
- **Selection.** After selection from about 340 tests, p is about 0.35.
- **Two corrections to B1:**
  - "GSE263468 holds 65% of the nuclei" counts its NeuN+ libraries; in unsorted data the figure is 28%.
  - B3 could not reproduce B1's GSE263468-only +2.3.

In section 3, keep B1's numbers as B1's, but add a short note after the Lamp5 paragraph giving B3's re-estimate and verdict, with a pointer to section 5. Hand back when `assemble.py` fills cleanly.
