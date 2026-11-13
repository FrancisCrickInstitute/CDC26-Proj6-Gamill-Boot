---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2658
dispatched: 2026-11-13T13:34Z
agent: general
description: BS: also review B1
background: True
follow_up_to: ses_e2af287dfffe06ABumOZGAlfWL
---
The next analysis for review, after B3 and B5: **B1, which metadata structures the pooled data's embeddings and clusterings**, in `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_structure/` (`report.md`, `methods.md`, `README.md`, `scripts/`, `tables/`, `figures/`, `actions_reasons_log.txt`; extracted data on NEMO in `results/sort_audit/analyses/metadata_structure/`). Its brief: `docs/prompts/track-b/dispatched/2095-b1-metadata-structure-of-embeddings.md`. Review into `analyses/review/B1_structure_review.md`.

Points I would look at in particular:

1. **Variance explained within cell class, and its null** (donors shuffled within study, libraries within donor). Is the quantity computed as described, on which embedding dimensions, with what weighting? Is the permutation valid for each covariate, including those that vary per library or per cell (nuclear depth, sort fraction)? Is ranking covariates across different nulls meaningful?
2. **The rule for a cluster defined by one metadata value** (90% one value, an expected share below 75% given the cluster's cell types, recorded for at least half its nuclei; or one or two donors making up 90%). Is the expected share computed sensibly? Are 48 clusters across five objects about what chance and cluster size would give?
3. **The astrocyte finding** (more GFAP-high astrocytes in AD donors in two teams): is the donor-level test right, and is the cross-team agreement independent evidence given that both clusterings use the same nuclei?
4. **The metadata facts** it reports and the others now rely on (GSE243292 is 10x v2 from its barcodes; male-only from chrY alone; condition coinciding with batch in GSE327289; the condition field names). Spot-check the ones that can be checked from the tables.
5. Anything reported more strongly than the numbers support.
