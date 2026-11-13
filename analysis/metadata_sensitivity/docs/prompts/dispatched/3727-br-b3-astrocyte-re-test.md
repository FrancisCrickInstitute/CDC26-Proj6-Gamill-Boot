---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3727
dispatched: 2026-11-13T14:18Z
agent: general
description: BR: B3 astrocyte re-test
background: True
follow_up_to: ses_e2af83c6effeUa4WnCvTOCILUX
---
B3 has finished the astrocyte re-test and the reviewer's wording points (`report.md` Addendum A.2, new section 1e; `tables/md_mincount_studymin20.md`, `mincount_comparison_studymin20.tsv`). For section 5 and the summary:

- **Astrocytes are a candidate, not a finding.**
  - The test is a donor-level re-estimate of a signal selected in these data, so its p-values are not confirmatory.
  - The two teams' versions use the same donors (r = 0.55).
  - Custom: +29 → +18.6 with oligodendrocyte share as covariate, +19.8 without the three whole-donor AD donors, and +10.9 (p 0.15) with both.
  - fable5.1 holds at +11.7 (p 0.016) with both adjustments.
  - Leaving out one study, p ≤ 0.039 in the linear model. Custom's count model is not significant in 3 of 4 such fits.
  - B1's review found −5 points in GSE263468's donors, an exploratory check.
- **GSE138852 glutamatergic**: set aside because it holds with one labelling and rests on 2–8 nuclei, not because it fails a check. A post hoc minimum-count rule (median ≥ 20 per unit per study) now excludes it by rule.
- **The post hoc minimum-count rule changes nothing else.** It strengthens the excGSE263468 glutamatergic decrease (custom −0.79, q 0.018), but that is reported, not adopted.

Take these in the next render.
