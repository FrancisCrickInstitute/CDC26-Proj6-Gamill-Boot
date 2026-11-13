---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2945
dispatched: 2026-11-13T13:43Z
agent: general
description: B5: apply statistical review
background: True
follow_up_to: ses_e2b373f7cffecM5ZPvEq0IbbAi
---
An independent statistical review of your claims analysis is in: `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/review/B5_claims_review.md`, with the reviewer's checks and scripts in `B5_checks/` beside it. Its verdict: sound with corrections. Every fit and the random-subset statistic reproduce exactly, and no claim was placed on the wrong cells. But "9 reproduced" depends on the test and threshold, and the flag conclusion carries no evidence. Its main findings:

1. **Reproduced count.** Six of the nine pass at an uncorrected threshold only, not five: Rodriguez-Rodriguez's RELN claim also does. Holding named-gene claims to a genome-wide FDR asks the wrong question. Under one claim-level rule (the gene's own one-sided p, corrected across the 41 claims), 36 pass. The Rodriguez-Rodriguez paper's own method (DESeq2, donor level) reproduces all 11 of its claims. Adding sex as the Chia paper did removes Chia C02 (p 0.037 → 0.26).
2. **Estrella is confounded with a batch.** Five of its seven controls carry a second library from another sub-study, summed in; no AD donor has one. Using one batch shrinks the ribosomal, HLA-B and CLDN5 effects by 30–45%; heat-shock holds.
3. **Five "untestable" verdicts can be avoided**: Grubman C11–C12 at broad class, Grubman C01–C03 with a lower nuclei floor, Farrell C01–C02 probably via the registry's label column.
4. "No claim depends on a flag beyond donor loss" is empty, because no reproduced claim has an assessable half and the interaction tests detect only about 4 log2.

Apply the corrections and rerun what they touch, with one rule on the reproduction threshold. **Keep the registry's pre-specified rule as the primary result. Report the reviewer's claim-level rule, the paper-method checks (DESeq2 for Rodriguez-Rodriguez, sex for Chia) and the one-batch Estrella fit as sensitivity analyses, labelled as chosen after the results were seen.** Show both counts side by side. Rewrite the flag conclusion so it says plainly that the design cannot answer the question for these claims, and why. Do not start an effect-size agreement analysis between halves and full data. Mrinal has not decided on that.

Where you disagree with a finding, say why in a reply section at the end of your `report.md`, and do not change the review file. Keep superseded tables under `superseded/` and log each change. Your hand-back: what changed in the conclusions, with the new numbers.
