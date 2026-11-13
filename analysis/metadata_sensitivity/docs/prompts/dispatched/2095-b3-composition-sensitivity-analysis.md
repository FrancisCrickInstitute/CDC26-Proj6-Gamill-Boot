---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2095
dispatched: 2026-11-13T11:48Z
agent: general
description: B3 composition sensitivity analysis
background: True
follow_up_to: 
---
You are working for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Read `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md`, then `fast-analyses-context.md` beside it, before anything else. The second file has the datasets, paths, shared definitions (donor as unit, the AD-against-control contrast, the metadata flags) and the rules for working on the cluster (NEMO); it is binding.

Your task is **B3: a sensitivity analysis of cell-type composition findings to metadata.** Mrinal's question: filter the data by a metadata flag, for example sex, and see whether the findings still hold in each part. Does a piece of metadata change the outcome? Another agent (B1) is building the metadata inventory and the per-donor flags and will publish them as `donor_flags.tsv` in `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_structure/`; use it when it appears. A third (B2) does differential expression. You do composition, which needs only cell labels and metadata, never the expression matrix, so you should be first with results: aim to have a first table within a few hours.

## What counts as a finding

The change in each cell type's share between AD and control donors, per broad class (the thirteen common names of the context file, from each team's labels), in the pooled data: excGSE263468 first (three teams' labels), then ALL. Also report how the answer depends on whose labels are used: that is a sensitivity to the pipeline, and Mrinal will want it beside the sensitivity to metadata.

## Do it the statistically valid way

Search for current best practice and read what you cite before choosing. The points I already know matter, and you should check:

- **Compositions are compositional and donor-level.** One cell type's increase forces others down. Test donor-level proportions with a method built for this: propeller (Phipson 2022), sccomp, scCODA, or log-ratio regression; read their assumptions and say which you chose and why. Never test pooled cell counts (chi-square or Fisher on cells): it treats cells as replicates.
- **Study as a covariate**, or per-study estimates combined by meta-analysis; say which.
- **A difference in significance is not a significant difference** (Gelman and Stern 2006). The direct test of whether a flag matters is the interaction between flag and condition in a model of all donors.
- **Smaller subsets lose power.** Calibrate every subset against many random subsets with the same number of donors per condition: a flag matters only if its subset agrees with the full-data result worse than random subsets of the same size do.
- **Compare effect sizes:** the log-ratio change per cell type in each subset against the full data, with intervals from resampling donors; sign agreement.
- **Confounding.** A flag that splits along study lines cannot be separated from study; mark it "not separable". A subset with fewer than three donors of either condition is not assessable.
- **Sorted material.** GSE263468's NeuN-sorted nuclei and GSE327289's vascular selection distort composition by design. Run the ALL analysis with sorted material excluded as the primary, and with it included as a contrast that shows what the `sort` flag does.

## Output

In `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_sensitivity_composition/`: `report.md` leading with one table (flag by cell type: effect in full data, in each half, agreement against matched random subsets, interaction test, verdict: matters, does not matter detectably, not separable, not assessable), then the comparison across the three teams' labels, then details and figures; `methods.md` with the sources you read and your choices. Tables also on NEMO in `results/sort_audit/analyses/metadata_sensitivity_composition/`.

Your final message: the headline table; which flags matter for which cell types; how much the result depends on whose labels; what is provisional.
