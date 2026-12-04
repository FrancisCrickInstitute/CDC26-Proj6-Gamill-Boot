---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3511
received: 2026-11-13T14:05Z
agent_session: ses_e2b373f7cffecM5ZPvEq0IbbAi
state: completed
description: B5 resume after stall
---
<subagent sessionID="ses_e2b373f7cffecM5ZPvEq0IbbAi" state="completed" description="B5 resume after stall">
I've applied the review's corrections and rewritten the report, and `tables/` holds a complete current set again. The registry's rule is still the primary result: **10 of 45 tested claims reproduce**, against 9 of 41 before. The flag conclusion now says plainly that the question cannot be answered with these claims, and why.

**What changed in the mapping**
- **Grubman C11 (C3) and C12 (APOE)** are now tested on the authors' broad astrocyte and OPC classes, marked as adaptations. My first version misread the paper's C3 sentence. Both come out direction only.
- **All five Farrell claims** now use the registry's own label column (the fable5.1 team's labels; the authors deposited none). That column has no "Pericyte" label, so I used "Mural cell", which also includes smooth muscle cells, and say so in the report.
  - C01 (APOE in endothelial cells) is now **reproduced**.
  - C03 and C05 (astrocytes) change from direction only to not reproduced: the sign is now opposite and the effect near zero.
- **Grubman's three endothelial claims** stay untestable in the primary at the 10-nucleus floor; a 2-nucleus floor is a separate sensitivity (S5 below).
- **Nominal tier:** six of the 10 pass only at the registry's uncorrected P (Chia C01, C02, C04, C05, C06; Rodriguez-Rodriguez C03), and none of those survives a genome-wide correction. Four pass genome-wide: Rodriguez-Rodriguez C01, C09, C11 and Farrell C01.
- **Untestable:** 14 claims (Nguyen 11, Grubman endothelial 3), down from 18.

**Counts side by side** (all sensitivities are labelled as chosen after the results were seen; number reproduced, of 45 tested unless stated):

| Analysis | Registry rule | Reviewer's claim-level rule |
|---|---|---|
| **Primary** | **10** | **40** |
| S2: Chia with sex, as the paper did (C02 P 0.037 → 0.26) | 9 | 38 |
| S3: Rodriguez-Rodriguez with DESeq2, the paper's method (all 11 of its claims reproduce) | 17 | 40 |
| S4: Estrella with one sequencing batch (Estrella 13 → 8 under the claim-level rule) | 10 | 33 |
| S2 + S3 + S4 together | 16 | 32 |
| S5: 2-nucleus floor (all 59 testable; Nguyen CD163, FTL, FTH1 reproduce) | 13 of 59 | 46 of 59 |

The claim-level count is itself a choice: with Holm instead of BH it is 21 of 45.

**The flag question cannot be answered with these claims**, for four reasons:
1. **Nine of the 10 reproduced claims cannot be split.** They are the Chia and Rodriguez-Rodriguez claims: splitting by sex leaves 2 controls (or 2 donors per group) in each half, and no other flag varies inside those studies.
2. **The tenth, Farrell C01, is not reproduced in either of its halves (4 against 3 donors).** Random subsets of that size reproduce it only 12% of the time, so the halves are no more informative than losing donors.
3. **The interaction tests are too weak.**
   - Only 14 of 64 estimated interactions have at least 3 donors in every cell (Estrella, by sex), and none has p < 0.05.
   - They could only detect a difference between halves of 1.3–4.2 log2. That is larger than the effect itself for every one of those genes (0.4–2.5 log2).
4. **Estrella's batch.** Five of its seven controls carry a second library from another sub-study. Using one batch shrinks the ribosomal, HLA-B and CLDN5 effects by 20–44%; heat-shock effects change by 1–14%. Its halves are no more informative after the refit.

Under the claim-level rule 15 more claims are reproduced and have halves, but that rule gives no verdict within a half, and no half did worse than random subsets of its size (smallest share 0.09). Interactions with fewer than 3 donors in a cell are now marked "not assessable" rather than "weak", which removes all five nominal hits from my first version. I dropped "direction is stable" as a conclusion.

**Where I disagree with the review** (reply section at the end of `report.md`; review file unchanged):
- **Grubman floor:** the review lowers the floor only for Grubman's endothelial claims while keeping Nguyen untestable. I used one floor (2 nuclei) for both in S5. At that floor Grubman MEF2C and NFKBIA have FDR 0.017 and 0.011, not below the registry's 0.01 as the review reports.
- **Age and PMI split within each study: not done.** The context file defines these flags by the pool median, which B2–B4 also use, and the extra halves would only come from Estrella.
- **A smaller correction:** my first version did not attribute the Rodriguez-Rodriguez gap to the unit of replication. It is the test (edgeR against DESeq2), now shown in S3.

**Other things you should know**
- B1 updated `donor_flags.tsv` at 13:19, adding sex for Grubman's pooled libraries. I picked it up: the halves are 2/2 and 1/1 libraries, so not assessable.
- The first label-extraction job failed on an index format; I fixed it and cancelled its dependent job.
- On NEMO nothing was moved or deleted. The first version is copied to `superseded/v1_2026-11-13T1323/`, and two leftover first-version files in `tables/local_copies/` are noted in `tables/README.md`.
- No effect-size agreement analysis; nothing pushed to GitHub.

Everything is in `analyses/metadata_sensitivity_claims/` (and the same folder on NEMO, with the assembled tables in `tables/local_copies/`); `tables/README.md` says what each table holds.
</subagent>
