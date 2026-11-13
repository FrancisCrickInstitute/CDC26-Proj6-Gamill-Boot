---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4114
dispatched: 2026-11-13T14:39Z
agent: general
description: BR+RS3: Lamp5 verdict
background: True
follow_up_to: ses_e2af83c6effeUa4WnCvTOCILUX
---
B3 has finished the Lamp5 re-estimate (`metadata_sensitivity_composition/report.md` Addendum B; `tables/md_lamp5_composition.md`, `lamp5_full.tsv`). For the summary, synthesis and section 5, check these against its tables:

- **Verdict: not a Lamp5 gain, and not a finding.** Against references outside GABAergic neurons, Lamp5 is flat (−0.42 to +0.06 log2, none positive at p < 0.05), while Sst falls in every labelling. So the data favour relative sparing of Lamp5 over a gain. That is a reading of ratios, since there are no absolute counts.
- **It depends on whose labels are used.** Within GABAergic neurons the shift is +3.8 points (custom clusters, p 0.010), +2.3 (custom MapMyCells, p 0.10), +2.7 (fable5.1, p 0.07) and +0.3 (ClawBio, p 0.81), largely on the same nuclei.
- **After selection** from about 340 tests, p is about 0.35 (0.010 × 35).
- **No flag matters**, though categorical flags could detect only changes of 8–15 points.
- **The Sst and Vip pattern** was noticed during this work; it is descriptive, not a finding.
- **A correction:** B1's "GSE263468 holds 65% of the nuclei" counts its NeuN+ libraries. In unsorted data it is 28%. B3 could not reproduce B1's GSE263468-alone +2.3.

In the summary and synthesis, change Lamp5 from "credible candidate" to "not supported as a gain; relative sparing at most, and label-dependent". Section 3 belongs to RS3; I'm telling it the same. Take this in the next render.
