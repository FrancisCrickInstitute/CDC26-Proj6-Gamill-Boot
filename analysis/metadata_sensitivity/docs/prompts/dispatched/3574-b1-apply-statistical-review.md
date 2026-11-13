---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3574
dispatched: 2026-11-13T14:07Z
agent: general
description: B1: apply statistical review
background: True
follow_up_to: ses_e2b428a17ffeC8KKjgolPIO0h4
---
An independent statistical review of your analysis is in: `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/review/B1_structure_review.md`. Its checks, scripts and output tables are in `B1_checks/` beside it, and it ran NEMO jobs 63973615–17. Verdict: sound with corrections, two of them major. All your R² values and permutation p-values reproduce exactly, and "donor is the largest structure; the NeuN sort does not move same-class nuclei" holds.

Its main findings:
1. **The null is too loose.** It treats donors as exchangeable within study, but batch, chemistry and region designs differ by condition. With the design held fixed:
   - Condition exceeds the null in 2 of 4 objects, not 4.
   - AD vs Control exceeds it only in custom ALL, where age and the PMI split also do.
   - The PMI split exceeds it in both ALL objects, yet the text calls PMI null.
2. **The astrocyte shift is not two-team evidence.**
   - Both teams measure the same donors (per-donor shares correlate at r = 0.55).
   - Custom's version loses significance when GSE138852, GSE284141 or GSE303823 is left out.
   - Its GFAP-high cluster absorbs whole donors.
   - Both versions track oligodendrocyte share, a dissection proxy.
   - An exploratory check in GSE263468's 28 independent donors gives −5 points (p 0.53).
3. **Sex.** "Sex does not structure any embedding" contradicts your own neighbour test (custom ALL, q 0.002). Eight neighbour tests fall below the null where the variance test does not. The plain mixing ratio compresses covariates with many levels.
4. **Smaller corrections.**
   - Chemistry and region inside GSE263468 donors are about half the stated size once each is held fixed for the other.
   - NeuN-sorted and unsorted nuclei mix at 0.83–0.94 of chance, so less than chance.
5. **Metadata facts.**
   - GSE243292's male call rests on both XIST (41 nuclei, at male levels) and chrY.
   - In GSE327289 every AD donor is in one batch, with 5 of 12 controls in the other, so AD vs control is not clean there.
   - `ad_path_stage` exists only in custom's ALL object. Custom's excGSE263468 object uses `ad_stage`; fable5.1's ALL uses `disease_group`.
   - The barcodes prove a v2-generation kit, not specifically 3′ v2.
6. **The cluster rule.**
   - Chance alone gives 0–0.4 "defined" clusters per object, so finding none defined by AD or sex says little.
   - The PMI-defined cluster passes only through an exception added after seeing results.
   - All six of RS3's discrepancies hold.

Apply the corrections:
- Update `report.md`, `methods.md` and `README.md`, keeping version 1 under `superseded/`, and log each change.
- **First, fix `donor_flags.tsv` and `README.md` if any fact the other analyses rely on changes.** Additions only, and record what changed and when, because B2–B5 read them.
- Take the review's design-fixed results as the corrected ones where it reran them.
- Rerun the neighbour-mixing nulls with the design held fixed (the review estimates about 30 minutes on NEMO). Check whether the two AD associations in custom ALL (clusters 4 and 25) survive, if that is quick.
- Put any disagreement in a reply section at the end of `report.md`.

Aim to hand back within about an hour, with what changed in the conclusions.
