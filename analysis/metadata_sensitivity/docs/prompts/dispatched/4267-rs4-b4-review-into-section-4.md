---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4267
dispatched: 2026-11-13T15:03Z
agent: general
description: RS4: B4 review into section 4
background: True
follow_up_to: ses_e2adcfccfffevYxGw6u90bB0fv
---
The independent review of B4 is in: `analyses/review/B4_clustering_review.md`, with checks in `B4_checks/`. Verdict: sound with corrections. B4 is applying it, and its corrected tables will follow. Until then, update section 4 so it carries the review:

1. **Age < 72 y "changes" is not a result.** In the review's snapshot the label flips with the subset count: H changes at 52 subsets, holds at 64, and U changes at 85. Six reruns put the half at the 2nd–46th percentile. Tauopathy subtype doesn't explain it. Show it as holding, with a small AMI shortfall in arm H, cause unknown. Mark it as from the review until B4's tables say so.
2. **What "holds" means.** AMI's spread is mostly seed noise, and it can't see one population merging (Sst moves it 0.4 SD). kNN preservation is the informative measure. Use the wording "no detectable change in the overall partition or neighbourhoods".
3. **Random subsets match donors, not nuclei.** The age ≥ 72 y kNN "borderline" is a cell-number effect (17th percentile among comparable subsets).
4. **Arm H is the primary.** Reading arm U for age and APOE has no basis: Harmony on batch doesn't remove differences within one condition. Two batch facts in B4's text are wrong:
   - the "12 controls" are 12 libraries from 7 donors;
   - AD and control share a batch.

   Drop the ‡ reasoning that rests on them, or restate it.
5. **Per-cluster screen.** Chance gives about 3.9 per arm, so arm U's 10 is above chance. The Sst merge recurs in 1 of 6 reruns.
6. **ALL library flags will "change" by construction.** The "sorted" half also includes GSE327289. Show these as pending, with this expectation stated.

Add a review box with the verdict. Hand back to BR when `assemble.py` fills cleanly.
