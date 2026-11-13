---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2605
dispatched: 2026-11-13T13:24Z
agent: general
description: BS: also review B5 claims
background: True
follow_up_to: ses_e2af287dfffe06ABumOZGAlfWL
---
The next analysis for review, once you have finished B3: **B5, the sensitivity of the 59 published claims to metadata**, in `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_sensitivity_claims/` (`report.md`, `methods.md`, `tables/claim_mapping.tsv`, `actions_reasons_log.txt`, `scripts/`; more on NEMO in `results/sort_audit/analyses/metadata_sensitivity_claims/`). Its brief: `docs/prompts/track-b/dispatched/2266-b5-claims-sensitivity-to-metadata.md`. The registered claims are in the project repository, branch `jay/claims-reproducibility-20261113`, `analysis/claims_validation_nobig/claims.csv`.

Review it the same way, into `analyses/review/B5_claims_review.md`. Points I would look at in particular:

1. The claim-to-data mapping: is any claim placed on cells or a comparison that does not match what the paper claimed, and is any "untestable" verdict avoidable?
2. The method per claim type: donor pseudobulk with edgeR for condition claims, a within-donor comparison for subtype-against-reference claims. Is the within-donor model right (donor as a blocking factor, and how donors lacking one state are handled)? Do the inclusion rules (10 nuclei per donor, 3 donors per group) bias which claims count as reproduced?
3. "Reproduced": five of the nine reproduced claims pass only the registry's uncorrected threshold. Is calling them reproduced defensible, and how should the report present them?
4. The random-subset calibration (200 subsets of the same size) and the interaction tests: are they computed correctly, and is the conclusion "no claim depends on a flag beyond donor loss" supported, given that most halves were not assessable?
5. Anything reported more strongly than the numbers support.
