---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2095
dispatched: 2026-11-13T11:48Z
agent: general
description: F1 concordance on existing labels
background: True
follow_up_to: 
---
You are working for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute, on a project about how far single-cell cell-type labels can be trusted. Read `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md`, then `fast-analyses-context.md` beside it, before anything else. The second file has the datasets, paths, shared definitions and the rules for working on the cluster (NEMO); it is binding.

Your task is **F1: measure how well cell typing agrees with the authors' labels, using the labels that already exist.** Four other agents start at the same time on related tasks; yours is the core overlap analysis. Mrinal wants these numbers as soon as they can be produced properly.

## The question

For every cell the authors of each study labelled: what did they call it, what did each pipeline call it, and where they differ, what did it become? And for each cell type: how much do the two labellings overlap, measured by the Jaccard index, with a confidence interval that respects the fact that cells from one donor are not independent?

The "pipelines" are the three teams' annotations of the pooled datasets (fable5.1, custom, ClawBio; whichever have finished) and our own Pan-human Azimuth labels for the four Tier 1 studies. Do not run any new cell typing. Compare each pipeline with the authors, and the pipelines with each other.

## The tool

Mrinal's ClawBio skill `celltype-concordance` does exactly this computation: per-cell comparison on a shared vocabulary, a status for every cell, per-class Jaccard with a donor-level interval (Wilson on the design-effect-adjusted effective sample size, with Clopper-Pearson beside it), a delete-one-donor jackknife for summary measures, and verdicts against a threshold. It is committed in `/Users/mj/Documents/ClawBio-worktrees/celltype-concordance` on branch `feat/celltype-concordance`; another agent is still validating it on NEMO and owns that worktree. Read its `SKILL.md` and use it from a copy of one commit (record the hash); do not edit the worktree. The brief it was built from, with the reasoning behind the statistics, is `/Users/mj/Documents/Opencode/docs/superpowers/specs/2026-11-12-celltype-concordance-skill-builder-prompt.md`. If you hit a defect in the skill, work around it in your own scripts, record it, and report it; do not fix the skill.

## What to do

1. **Assemble per-cell label tables**, one per study and pipeline, from the `obs` of the pooled objects (never loading the matrices), from the Azimuth tables, and from the authors' sidecars. Cell identifiers are written differently in different objects (for example `GSE263468:` against `GSE263468_` prefixes). Join on exact identity after named, reversible normalisations only, report the match rate for every pair, and stop and report if a join is poor. For GSE284141 the deposit carries only cluster numbers; their names are in the project repository (`papers/results/meta_data/cell_types/cell_types_top4.tsv` on branch `cell-type-ontology-mapping`).
2. **Put every vocabulary on the thirteen common class names** through the team's `cell_type_names.json` spelling table, and record every label it does not cover with its cell count. For labels it misses, map them yourself with the reason, or leave them unmapped and say so. Never drop cells silently: cells a pipeline removed in its quality control are counted as such.
3. **Run the concordance** for every study, pipeline against authors, and pipeline against pipeline, at the class level, and at a finer level where both sides have one (the authors' subtypes against MapMyCells subclasses or Azimuth's deeper levels). Report verdicts at Jaccard thresholds of 0.5, 0.75 and 0.9 as a table, labelled provisional: Mrinal has not chosen a threshold.
4. **Check against the teammate's harness**, which already reports per-cell agreement with the authors' major classes (97.7% to 99.8% in its first run). Your agreement figures at the same level should match it; explain any difference.

## Output

In `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/concordance_existing_labels/`: a `report.md` that leads with one table (study by pipeline: per-cell agreement, mean Jaccard with its interval, the classes whose interval falls below 0.75), then the per-class tables, the transition tables (author class to pipeline class, as counts), the cell accounting, and the label mappings you used. Per-cell trajectory tables stay on NEMO in `results/sort_audit/analyses/concordance_existing_labels/`; give their paths.

Your final message: the headline table; what you could not do and why; how the numbers compare with the teammate's harness; any defect found in the skill.
