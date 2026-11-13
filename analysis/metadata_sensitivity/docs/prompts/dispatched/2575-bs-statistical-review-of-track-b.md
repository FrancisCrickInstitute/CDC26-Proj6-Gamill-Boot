---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2575
dispatched: 2026-11-13T13:16Z
agent: general
description: BS statistical review of Track B
background: True
follow_up_to: 
---
I need an independent statistical review of a set of analyses, one at a time as they finish, by someone who wrote none of them. You are that reviewer. The work is for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute; the analyses are about whether findings from pooled single-nucleus RNA-seq data of Alzheimer's disease brain are sensitive to metadata (sex, chemistry, brain region, sorting, APOE4, age, post-mortem interval, which studies are included). Please work as a careful statistician of clustered and compositional data would, and be specific.

Read first: `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md`, `fast-analyses-context.md` beside it (the datasets, the shared definitions and the statistical rules every analysis was asked to follow), and `docs/log-track-b.md`.

## The first analysis to review: B3, the sensitivity of cell-type composition

Everything is in `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_sensitivity_composition/`: `report.md`, `methods.md`, `actions_reasons_log.txt`, `scripts/`, `tables/`, `figures/`, with larger tables on NEMO in `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_composition/` (readable with `ssh nemo`; read only; never open `META_DATA.xlsx`). Its brief is `docs/prompts/track-b/dispatched/2095-b3-composition-sensitivity-analysis.md`.

What I want checked, most important first:

1. **Does each computation do what the methods say?** Read the code, not only the methods. The log-ratio regression with study as a covariate; the flag-by-condition interaction; the 1,000 random subsets matched on donors per study and condition, and how a half's "departure" from the full data is measured against them; the propeller re-implementation (it was not checked against the speckle package; compare it with speckle's source); the meta-analysis; the donor bootstrap.
2. **Is the verdict rule sound, and was it fixed honestly?** A flag "matters" only if the interaction has q < 0.05 and a half departs from the full data more than the matched random subsets. The author wrote the rule after seeing the full-data effects and before any interaction or calibration result. Is requiring both criteria defensible, too conservative, or incoherent (they test different things)? What is the multiplicity across flags, classes, pools and labellings, and is it handled? With so few donors, what effect size could the design detect at all? Estimate it if the tables allow; "does not matter detectably" means little without it.
3. **Confounding and design.** Donors nested in studies; flags that follow study lines; the condition defined differently across studies; sex inferred from expression for two studies; the labellings sharing donors; classes merged. Does any of this change a conclusion?
4. **The sorted-material result**, which is the largest effect reported. Is the within-donor NeuN-sorted against unsorted comparison in GSE263468 modelled correctly (paired by donor and region)?
5. **Anything reported more strongly than the numbers support**, or a table and the report disagreeing.

You may rerun pieces of the analysis locally or on NEMO to check them (in a scratch folder of your own: locally under `/private/var/folders/bz/mcd91b7943dgjb_pkmry9wtc0000gn/T/opencode/review_b3/`, on NEMO under `results/sort_audit/analyses/review/`; small jobs only, through the project launcher, partition `ncpu` named). Do not change anything in the analysis folder.

## Output

Write `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/review/B3_composition_review.md`: a verdict in two lines (sound / sound with corrections / not sound), then each finding with where it is, what is wrong, why it matters, and what to do, ordered by how much it would change the conclusions. Separate what you verified by reading or rerunning code from what you suspect.

Your final message: the verdict and the findings that change a conclusion. I will send you the other analyses (B1, B2, B4, B5) as they finish; review each the same way into its own file.
