---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2786
dispatched: 2026-11-13T13:39Z
agent: general
description: BS1 statistical review of B1
background: True
follow_up_to: 
---
I need an independent statistical review of one analysis, by someone who did not write it, for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Please work as a careful statistician of single-cell and clustered data would, be specific, and be quick: aim to hand back within about an hour.

Read first: `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md` and `fast-analyses-context.md` beside it (the datasets and the shared definitions), and, as a model of the expected depth and format, the review another reviewer wrote of a sister analysis: `analyses/review/B3_composition_review.md`.

## The analysis: B1, which metadata structures the pooled data's embeddings and clusterings

Everything is in `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_structure/` (`report.md`, `methods.md`, `README.md`, `scripts/`, `tables/`, `figures/`, `actions_reasons_log.txt`), with extracted data on NEMO in `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_structure/` (read with `ssh nemo`; read only; never open `META_DATA.xlsx`). Its brief: `docs/prompts/track-b/dispatched/2095-b1-metadata-structure-of-embeddings.md`.

What to check, most important first:

1. **Variance explained within cell class, and its null** (donors shuffled within study, libraries within donor). Is it computed as described, on which embedding dimensions, with what weighting? Is the permutation valid for each covariate, including those that vary per library or per cell (nuclear depth, sort fraction)? Is ranking covariates whose nulls differ meaningful?
2. **The rule for a cluster defined by one metadata value** (one value ≥ 90%, expected share given the cluster's cell types < 75%, recorded for at least half its nuclei; or one or two donors ≥ 90%). Is the expected share computed sensibly? How many such clusters would chance and cluster size give?
3. **The astrocyte finding** (more GFAP-high astrocytes in AD donors in two teams' clusterings): is the donor-level test right, and is the agreement between teams independent evidence, given that both clusterings use the same nuclei?
4. **The metadata facts it reports** that the other analyses now rely on: GSE243292 is 10x v2 (from its barcodes) and male-only (from chrY alone); condition coincides with sequencing batch for the tauopathies in GSE327289; which field holds the condition in each team's objects. Spot-check what can be checked from the tables.
5. Anything reported more strongly than the numbers support, or a table and the report disagreeing.

You may rerun pieces locally or on NEMO to check them, in scratch folders of your own (locally under `/private/var/folders/bz/mcd91b7943dgjb_pkmry9wtc0000gn/T/opencode/review_b1/`; on NEMO under `results/sort_audit/analyses/review/b1/`, small jobs only, through the project launcher with the partition `ncpu` named). Change nothing in the analysis folder.

Write `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/review/B1_structure_review.md`: a two-line verdict (sound / sound with corrections / not sound), then each finding with where it is, what is wrong, why it matters and what to do, ordered by how much it changes the conclusions, separating what you verified from what you suspect. Your final message: the verdict and the findings that change a conclusion.
