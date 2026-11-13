# Research brief R5: what the team's pipelines have produced, and where the pooled dataset will appear

Read `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md` first. It explains the project, the two tests and where everything is.

## Why this is needed

I am writing the spec for the sort audit. Our pipeline will not start from raw GEO files if it does not have to: teammates have already loaded, cleaned and in some cases merged and normalised these datasets on NEMO, and a pooled dataset of unsorted studies is expected there on the morning of 2026-11-13. I need to know exactly what exists, in what form, and where the pooled dataset is most likely to land, so that the spec can define what our pipeline takes as input and so that I can watch the right place. Mrinal described the pooled dataset as "fully normalised" but did not say who is building it or where it will be.

## What to find out

Three teams are running on NEMO under `results/`: `clawbio_skill/` (folders `GSE243292` and `TIER1`), `fable5.1_skill/` (`TIER1` and `TIER1_TIER2`), and `skills_custom/` (`TIER1` and `TIER1n2`). Each keeps an `actions_reasons_log.txt`, scripts, configs and job logs. For each run:

1. **Which datasets it covers** and how it names its tiers. `datasets_ranking.md` in the repository defines the tiers.
2. **What objects it has written and what it will write**, with paths: per-study prepared objects, merged objects, normalised or integrated objects, annotated objects. For each, as far as the scripts, configs, logs and summary files show: cells and genes, where the raw counts are, what normalisation was applied, gene identifiers, the cell ID format, and the `obs` columns, above all study, donor, sample, region, chemistry and anything recording a sort fraction.
3. **What was filtered out and when.** Our tests need every cell the authors deposited, including ones a QC step would remove. Note which objects are before QC and which after, and how many cells each step removed.
4. **Whether the authors' labels and sort metadata were held out**, where they were put, and whether any object the annotation steps read still contains them.
5. **Where it has got to.** Which steps are done, which are queued or running (`squeue` shows the team's jobs and their working directories), and any stated plan or estimate for the rest.

Then the main question: **what is "the pooled dataset" and where will it be?** Look for a merged, normalised object of the unsorted studies in any of the runs, and for statements of intent in the logs, in `README` files on the share, and in the repository (its `README.md`, the open and recently merged pull requests, issues, and the branches `evals`, `interface-branch`, `skill_custom`, `skill_clawbio` and `claude/scrnaseq-best-practices-384bf8`). Give me your best identification with the evidence, the runner-up, and a short list of exact paths worth watching for a new file or folder.

Finally, compare what exists with what our tests need and say what is missing. The negative test needs, per sorted dataset, an object with raw counts, every deposited cell, and nothing that reveals the sort. The positive test needs the pool with a per-cell study, donor and sort-fraction field, cell-type labels on a shared vocabulary, and the sorted datasets handled the same way.

## Standards

Report what the files say and quote the line when a fact matters (a path, a cell count, a filter). Separate what you read from what you inferred. You cannot open data objects from the login node, so where a schema is not written down anywhere, say it is unknown: do not guess from a script that may not have run.

## Access

Read-only, through `ssh nemo` and `gh`. On NEMO: list folders, read small text files (`ls`, `cat`, `head`, `tail`, `grep`), and query the queue (`squeue`, `sacct`). No Python, no opening data objects, no Slurm jobs, nothing written on NEMO, and never `env/.env` or `env/.env.local`. Do not contact anyone. Two other agents of ours are working in `results/celltype_concordance/` and `results/azimuth_panhuman/`; leave both alone.

## Deliverable

Write one file: `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/research/R5-team-pipelines-and-pooled-dataset.md`.

Your final message to me should give: a table of the objects that exist now (path, what it is, cells, before or after QC, whether it reveals the sort); your identification of the pooled dataset and the paths to watch; what is missing for each of our two tests; and anything you were unable to determine.
