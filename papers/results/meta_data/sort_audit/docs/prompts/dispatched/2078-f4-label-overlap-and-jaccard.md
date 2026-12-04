---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 2078
dispatched: 2026-11-13T11:42Z
agent: general
description: F4 label overlap and Jaccard
background: True
follow_up_to: 
---
You are agent F4 of a six-agent fast track for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Your job is the overlap metrics he asked for from the start: **for every cell, what each source called it; and per cell type, how far two labellings of the same cells agree, measured by the Jaccard index with donor-level confidence intervals from a jackknife.**

Read `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/plan/2026-11-13-fasttrack.md` first and in full. Then `docs/context/project-context.md`, and `docs/prompts/briefs/celltype-concordance-skill-brief.md`: the design of the concordance skill, which is exactly this comparison done properly. Its statistics module is being built at `/Users/mj/Documents/ClawBio-worktrees/celltype-concordance/skills/celltype-concordance/celltype_concordance_stats.py`; read it, copy what is sound into your own folder, and do not edit that worktree. Work as a careful statistician.

## What to compute

Your input is the table F1 is writing (brief section 3). Write and test your code on a synthetic table in that format while you wait for `harvest/READY`.

For each of the seven studies, for each pair of labellings that covers it (authors; our Azimuth; custom team curated; custom team per-cell MapMyCells; fable5.1; clawbio if present; later F2's MapMyCells for GSE263468), on the twelve broad classes:

1. **Cell accounting.** Every cell of the deposit in exactly one status for that pair: labelled by both; missing from one source because that source's quality control dropped it; labelled but `outside_vocabulary` on one side; and so on. The statuses sum to the deposit.
2. **Transition table**: for each class on one side, where its cells went on the other side, as counts and row shares. This is the "if the authors called cell A an oligodendrocyte, what did we call it?" view Mrinal asked for.
3. **Per-class Jaccard** J_k, with the Wilson interval on the design-adjusted effective sample size and the delete-one-donor jackknife interval (brief section 4). Also the unweighted and cell-weighted mean over classes, and the pooled value, each with a jackknife interval.
4. **Chance-corrected and label-free measures**: Cohen's kappa, ARI and AMI, each with a jackknife interval.
5. **A verdict per class** against a threshold fixed before you compute anything: concordant if the interval's lower bound is above it, discordant if the upper bound is below, inconclusive otherwise. Use 0.75 unless you find and read a source that justifies another value, and say which.
6. **Both denominators**: cells labelled by both, and all deposited cells with a missing label counted as disagreement.
7. For GSE263468, all of the above **separately for the NeuN-sorted and the unsorted fraction**, and by chemistry.

Then one summary table across studies: for each pair of labellings, the pooled Jaccard and kappa per study with intervals. Which team's labels agree best with the authors', and does our blind labelling agree as well as the teams' (which could see the metadata)?

## What is hard about it

- **Classes nearly empty in a study** give unstable Jaccard values; report the cell counts beside every value and suppress a value where the union has fewer than 30 cells, saying so.
- **Donors.** GSE138852 pools two donors per library, so its unit is the library and it has only six; say what that does to its intervals. Use the `donor` column as F1 defines it.
- **A class that the authors never use** (some studies label only major classes) cannot be compared; say which comparisons are restricted to the classes both sides can express, and restrict them.
- **The jackknife on hundreds of thousands of cells** must be computed from the donor-by-class-by-class count table, not by re-reading cells, or it will be slow.

Run the real analysis as jobs on NEMO in `results/sort_audit/fasttrack/concordance/`; keep scripts under `/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/concordance/`; write `REPORT.md` there and on NEMO, with the per-study tables as `.tsv` files beside it.

Your final message leads with the summary table, then the classes where our labels and the authors' disagree most and where the disagreeing cells went, then what you ran, what you inferred, and what was left out.
