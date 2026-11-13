---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2605
dispatched: 2026-11-13T13:24Z
agent: general
description: BR: bring in B5 claims
background: True
follow_up_to: ses_e2af83c6effeUa4WnCvTOCILUX
---
The second analysis has finished: **B5, the sensitivity of the 59 published claims**, in `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_sensitivity_claims/` (`report.md`, which leads with the claim-by-half table; `methods.md`; `tables/claim_mapping.tsv`; `actions_reasons_log.txt`; `scripts/`; more on NEMO in `results/sort_audit/analyses/metadata_sensitivity_claims/`). Bring it into the report after B3, the same way.

Points from its author's hand-back that the section must carry, each checked against the tables first:

- 41 of the 59 claims are testable; 18 are not, each with a reason (too few donors or nuclei in a reference state, a subcluster present in only one condition, no deposited labels, an unmapped subpopulation).
- 9 of the 41 are reproduced in the full data, all from two studies; the other 32 point in the paper's direction but miss its threshold; none is contradicted. Five of the nine (Chia 2025) pass only the registry's uncorrected threshold and none survives correction. Make that distinction visible in the table and the figure.
- No reproduced claim can be shown to hold in every half: a sex split leaves fewer than three donors per group in both studies, and no other flag varies inside them. This is the main limitation and belongs in the section's first paragraph, not at the end.
- Chemistry, region and sort never vary within a study, so they cannot split any claim.
- No claim depends on a flag beyond what the loss of donors explains: 5 of 51 interaction tests at uncorrected p < 0.05, about what chance predicts, none surviving correction.
- Separately reported and outside the counts: three Farrell claims tested only in adapted form, and a post hoc rerun of the Nguyen claims with a lower nucleus floor.
- Sex is inferred from expression for two studies.

A good figure here is the claim-by-flag-half grid of verdicts, with untestable and not-assessable cells shown as such, so a reader sees at once how much of the grid could be tested at all.
