---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3488
dispatched: 2026-11-13T14:05Z
agent: general
description: BR: integrate B3 version 2
background: True
follow_up_to: ses_e2af83c6effeUa4WnCvTOCILUX
---
B3 has finished its corrections: `metadata_sensitivity_composition/report.md` is now version 2, with new tables in `tables/` (`corr_*.tsv`, `core_*.tsv`, `astro_*.tsv`, and `md_*.md` fragments). Version 1 is unchanged under `superseded/`. Rebuild section 5 from version 2 and drop the "under correction" box, replacing it with a short note on what the review changed. B3's corrected conclusions, to check against its tables:

1. **The log-ratio now uses the six classes present in every unit.** On that basis AD has lower GABAergic share (−0.58 to −0.89 log2) and higher microglia share (+0.50 to +1.09), at q < 0.05 with every labelling in both pools, study as a fixed covariate.
2. **Not established across studies.** With study treated as random (Hartung–Knapp, 4–5 studies), both intervals include 0. Modelling GSE263468's region and chemistry mix shrinks the ALL microglia effect to +0.37 to +0.43, not significant with ClawBio labels. So: solid for these donors under a fixed-study model, not established as general.
3. **Flags are now tested within study.** There are two "matters" verdicts, both custom-only, and neither survives a check:
   - PMI × microglia rests on one GSE284141 control donor (q = 0.62 without it);
   - GSE138852's glutamatergic effect rests on 2–8 nuclei per library.

   The smallest detectable interaction is 1.2–3 log2, against an effect of 0.5–1.1.
4. **Sorted material.** GSE327289 is compared only on log2(microglia/astrocyte); there the AD effect runs the other way (−1.3 to −1.9), not separable from study. NeuN+ within donor and region changes nothing. Version 1's sort shifts are withdrawn.
5. **Astrocyte addendum**, labelled as a confirmation in the same data: GFAP-high share higher in AD with custom (+29 points, p = 0.003) and fable5.1 (+15, p = 0.004) clusters. Not testable in ALL.
6. **Provisional:** the revised rule and the 80% six-class threshold were set after version 1's results were known. Version 1's rule timestamp was wrong. The report must say both.

Update the summary's composition bullet and matrix column to match. A second look by the reviewer is starting now; leave a marked place for it. Rerender, and hand back with the paths and what changed in the summary.
