---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2095
dispatched: 2026-11-13T11:48Z
agent: general
description: B2 DE sensitivity analysis
background: True
follow_up_to: 
---
You are working for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Read `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md`, then `fast-analyses-context.md` beside it, before anything else. The second file has the datasets, paths, shared definitions (donor as unit, the AD-against-control contrast, the metadata flags) and the rules for working on the cluster (NEMO); it is binding.

Your task is **B2: a sensitivity analysis of the differential-expression findings to metadata.** In Mrinal's words: filter by a metadata flag, for example sex, and see "whether or not we can recapitulate the findings of the data set just on one filtered set". Does a piece of metadata change the outcome? Another agent (B1) is building the metadata inventory and the per-donor flags and will publish them as `donor_flags.tsv` in `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_structure/`; use it when it appears, and meanwhile build your pseudobulk. A third (B3) does the same for cell-type composition; you do differential expression.

## What counts as a finding

Two sets, both reported:

1. **Cell-type-specific differential expression, AD against control,** per broad class, on donor pseudobulk from raw counts, in the pooled data (excGSE263468 first, then ALL).
2. **The published claims.** A teammate registered 59 claims from the six studies of the excGSE263468 pool (gene, cell type, direction, comparison) in `analysis/claims_validation_nobig/claims.csv` on branch `jay/claims-reproducibility-20261113`, and the skill `ad-sc-claim-reproducer` on branch `claims-test` scores claims as reproduced, direction only, contradicted, not reproduced or untestable. Test those claims the same way in the full data and in each subset, using the claim's own cell type and comparison where the data carry it, and say which claims cannot be tested and why. Do not copy the teammate's paper scripts as they stand: their README says they are not yet approved to run.

## Do it the statistically valid way

Search for current best practice and read what you cite before choosing. The points I already know matter, and you should check:

- **Pseudobulk by donor and cell type**, not cells as replicates (Squair 2021; Murphy and Skene 2022; Crowell 2020). Study as a covariate in the pooled model, or per-study models combined by meta-analysis; say which and why.
- **A difference in significance is not a significant difference** (Gelman and Stern 2006). Do not conclude that a flag matters because a gene is significant in women and not in men. The direct test is an interaction between the flag and the condition in a model of all donors.
- **Smaller subsets lose power.** A subset with half the donors finds fewer genes whatever the metadata. So calibrate every subset against random subsets of the same donors-per-condition size, drawn many times: a flag matters only if its subset replicates the full-data findings worse than random subsets of the same size do.
- **Compare effect sizes, not lists.** Correlation and sign agreement of log fold changes between subset and full data (and between the two halves of a flag), over the genes significant in the full data; replication rate (for example π1); and the Jaccard index of significant gene sets, with an interval from resampling donors.
- **Confounding.** A flag that splits along study lines (for example chemistry, region) cannot be separated from study. Report the cross-tabulation of each flag with study and condition, and mark a flag "not separable" rather than reporting an effect for it.
- **Not assessable.** A subset with fewer than three donors of either condition in a cell type is not tested there.

ClawBio's `rnaseq-de` skill runs pydeseq2 on pseudobulk matrices; use it if it fits, or pydeseq2 or edgeR directly (the container has R with Bioconductor).

## Compute

Pseudobulk needs the counts. Read them in chunks from the pooled objects (the custom team's objects keep raw counts in a layer; check), sum by donor and cell type, and keep only the pseudobulk matrices. Never load a whole object. Cell types: the custom team's labels mapped to the thirteen common names (context file). Size jobs within the limits in the context file.

## Output

In `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_sensitivity_de/`: `report.md` leading with one table (flag by cell type: replication against full data, the same for random subsets of matched size, the interaction test, and a verdict: matters, does not matter detectably, not separable, not assessable), then the claims table (each claim, in the full data and in each subset), then details and figures; `methods.md` with the sources you read and your choices. Pseudobulk matrices and full result tables stay on NEMO in `results/sort_audit/analyses/metadata_sensitivity_de/`.

Your final message: the headline table; which flags matter for which cell types; which claims hold in every subset and which do not; what is provisional.
