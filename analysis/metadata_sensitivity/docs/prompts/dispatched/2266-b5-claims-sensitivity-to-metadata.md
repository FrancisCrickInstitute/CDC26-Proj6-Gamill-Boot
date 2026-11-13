---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2266
dispatched: 2026-11-13T12:00Z
agent: general
description: B5 claims sensitivity to metadata
background: True
follow_up_to: 
---
You are working for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Read `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md`, then `fast-analyses-context.md` beside it, then `COORDINATION.md` at the package root, before anything else. The context file has the datasets, paths, shared definitions (donor as unit, the AD-against-control contrast, the metadata flags) and the rules for working on the cluster (NEMO); it is binding.

Your task is **B5: do the published findings of these studies hold when the data are filtered by a metadata flag?** Mrinal's question, in his words: filter by a flag such as sex and see "whether or not we can recapitulate the findings of the data set just on one filtered set". Other agents ask the same of cell-type differential expression in general (B2), of composition (B3) and of the clustering (B4). You take the authors' own findings.

## The findings

A teammate registered 59 claims from the six studies of the excGSE263468 pool: branch `jay/claims-reproducibility-20261113` of the project repository, `analysis/claims_validation_nobig/claims.csv` (read with `gh`; the context file says how). Each claim names a gene, a cell type or subtype, a direction, a comparison, the paper's method and its source. Read that package's `README.md` and `VALIDATION_CONTRACT.md`: they record which claims cannot be tested and why, and that its paper scripts are not yet approved to run, so write your own. The skill `ad-sc-claim-reproducer` (branch `claims-test`) defines the verdicts to use: reproduced, direction only, contradicted, not reproduced, untestable. Use those verdicts, with their definitions written in your `methods.md`.

## What to do

1. **Map each claim onto the data.** Many claims are about the authors' own subtypes (for example amyloid-responsive microglia against homeostatic microglia) or comparisons other than AD against control (for example DLB against control). Find, for each, the cells and the comparison in the data: the authors' per-cell labels are in the sidecars beside each study's prepared object (context file), and the comparison variables in the metadata. Claims that cannot be placed are untestable, with the reason. Do not infer a subtype from the claimed marker genes: that would make the test circular.
2. **Test each claim in the full data,** within its own study, by one fixed method per claim type, chosen before any subset is tested: donor pseudobulk with a negative-binomial model for condition comparisons; for subtype-against-reference claims, where the comparison is within donors, a paired donor-level pseudobulk comparison. State where your method differs from the paper's. Agent B2 is building broad-class pseudobulk matrices and will describe them in `PSEUDOBULK_README.md` in its NEMO folder `results/sort_audit/analyses/metadata_sensitivity_de/`; use them for broad-class claims if they fit, and build your own subtype-level pseudobulk from the per-study objects for the rest. Do not write in B2's folder.
3. **Test each claim in each half of each flag** that is assessable for its study (enough donors of each group in each half; the context file's rule). Agent B1 will publish `donor_flags.tsv` in `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_structure/`; use it when it appears.
4. **Separate a flag's effect from the loss of donors.** A claim that is reproduced in the full data and not in women alone may simply have lost power. For each claim and half, compare with many random subsets of the same donor counts: report the share of random subsets in which the claim is reproduced, beside the half's verdict. And test the flag-by-condition interaction for the claim's gene in a model of all donors. A difference in significance between two halves is not itself evidence (Gelman and Stern 2006).
5. **Claims that are already sex-specific** (the `sex_subset` column) are tested in their stated subset first.

Search for current best practice on replicating differential-expression findings in subsets, and read what you cite.

## Output

In `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_sensitivity_claims/`, and on NEMO in `results/sort_audit/analyses/metadata_sensitivity_claims/`: `report.md` leading with one table (claim by flag half: verdict, the share of matched random subsets that reproduce it, the interaction estimate), then the summary per study and per flag (how many claims hold in every half, how many depend on one), then details; `methods.md`; the claim-to-data mapping with reasons; code and an `actions_reasons_log.txt`.

Your final message: how many claims are reproduced in the full data; which hold in every assessable half; which depend on a flag beyond what matched random subsets explain; and what is untestable and why.
