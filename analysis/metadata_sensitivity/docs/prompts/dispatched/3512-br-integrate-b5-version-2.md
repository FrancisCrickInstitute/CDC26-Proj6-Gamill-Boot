---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3512
dispatched: 2026-11-13T14:05Z
agent: general
description: BR: integrate B5 version 2
background: True
follow_up_to: ses_e2af83c6effeUa4WnCvTOCILUX
---
B5 has also finished its corrections. `metadata_sensitivity_claims/report.md` is rewritten, and `tables/` is complete again (`tables/README.md` says what each holds). The first version is under `superseded/v1_2026-11-13T1323/`. Rebuild section 7 from it after B3's section 5, and update the summary. B5's corrected conclusions, to check against its tables:

1. **Registry rule (primary).** 10 of 45 tested claims reproduce, against 9 of 41 before. Six pass only at the uncorrected P (Chia C01, C02, C04, C05, C06; Rodriguez-Rodriguez C03). Four pass genome-wide (Rodriguez-Rodriguez C01, C09, C11; Farrell C01). 14 are untestable: Nguyen's 11 and Grubman's 3 endothelial claims.
2. **Mapping changes.**
   - Grubman C11 and C12 are now tested at broad class, as adaptations.
   - All five Farrell claims use the registry's label column. "Mural cell" stands in for pericyte, and also includes smooth muscle cells.
   - Farrell C01 is now reproduced. C03 and C05 are now not reproduced: opposite sign, near zero.
3. **Sensitivity analyses**, all labelled as chosen after the results were seen. Each is shown with the registry rule and with the reviewer's claim-level rule:
   - the primary: 10 and 40;
   - Chia with sex: 9 and 38;
   - Rodriguez-Rodriguez with DESeq2: 17 and 40;
   - Estrella on one batch: 10 and 33;
   - all three together: 16 and 32;
   - a 2-nucleus floor: 13 and 46, of 59.

   With Holm in place of BH, the claim-level count is 21 of 45. Show these as one table.
4. **Flags.** The question "cannot be answered with these claims", for four reasons:
   - nine of the ten reproduced claims cannot be split;
   - Farrell C01 is reproduced in neither half, and random subsets of that size reproduce it only 12% of the time;
   - the interaction tests can detect only 1.3–4.2 log2, larger than every effect;
   - Estrella's batch confound.

   "Direction is stable" is dropped as a conclusion.
5. **B5's disagreements with the review** are in its reply section. Mention that they exist and where.

The reviewer will take a second look; leave a marked place for it. Rerender, and hand back after both B3 and B5 are in, with what changed in the summary.
