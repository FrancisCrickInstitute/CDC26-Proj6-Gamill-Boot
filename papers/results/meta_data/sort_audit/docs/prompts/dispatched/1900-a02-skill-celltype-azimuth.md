---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 1900
dispatched: 2026-11-13T11:23Z
agent: general
description: A02 skill celltype-azimuth
background: True
follow_up_to: 
---
You are one of fourteen agents working in parallel on one project for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Together you are building a pipeline that tests whether sorted single-cell brain datasets contain what their authors say they contain, by cell-typing them without knowledge of the sort. Your package is **A02: the ClawBio skill `celltype-azimuth`**.

Read these before anything else, in this order:

1. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md`: what the project is (two pages).
2. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/plan/2026-11-13-implementation-plan.md`: sections 1 to 4 in full, and your row in section 5. It says where to work, the rules every agent follows, and the exact file formats that pass between packages. Thirteen other agents are building against those formats right now, so they are binding.
3. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/spec/2026-11-13-sort-audit-design.md`, sections 6.2, 6.3 and 8.
4. `/Users/mj/Documents/Opencode/cdc26-sort-audit/code/README.md` and, under `code/nemo/azimuth_panhuman/`, the run's `README.md`, `actions_reasons_log.txt` and `scripts/02_annotate.py`. An earlier agent labelled 813,010 nuclei with this classifier yesterday and this morning. Its account of what it learned is `docs/handbacks/1357-resume-pan-human-azimuth-run.md`. Start from its work; do not rediscover it.

## What the skill is for

It labels every cell of a stripped dataset (contract C1) with Pan-human Azimuth (the `panhumanpy` package, version 1.0.0, model v1) and writes the label table of contract C4. It is the pipeline's primary classifier. It makes no decisions: fixed model, fixed parameters, one label path per cell.

## What the earlier run established, which the skill must build in

- The model wants raw integer counts and normalises them itself. Its built-in check looks only at the first 100 cells. Feed raw counts with the override off, and verify integer input yourself.
- Genes are matched by exact symbol and zero-filled when absent. Report how many of the model's 5,055 genes were found.
- Labelling in chunks of 50,000 cells gave labels identical to one pass, and keeps memory low. Keep the chunking and keep a test or check of that property.
- The three "refined" columns (`azimuth_broad`, `azimuth_medium`, `azimuth_fine`) are unreliable for brain and must not be the skill's output levels. Use the model's eight per-level labels as `level_1` to `level_8`. `unplaced` is true where the label is "Unassigned" or the levels do not form one path. `confidence` is the final-level confidence. Keep the package's own Cell Ontology crosswalk output as extra columns; note that the crosswalk crashes on missing labels and the earlier script works around it.
- `pyarrow` must be pinned (17.0.0) with this stack, or avoided. The plan says tables are `.tsv.gz`.

## What is hard about it

- **Two incompatible environments.** panhumanpy needs TensorFlow 2.17 and numpy 1.26. ClawBio's own environment is on numpy 2.4, and the skill must still use ClawBio's reproducibility helpers. One workable shape is a ClawBio-side script that calls a small runner inside a separate, locked environment through a given interpreter path; the skill then ships that environment's lock file. Choose the shape you can defend and explain it in SKILL.md.
- **Tests without the model.** The real model is a large download and will not run in ClawBio's CI. Test everything around it (input checks, chunking, table writing, the unplaced rule, the result file) against a stand-in for the model call, and mark tests that need the real package so they skip when it is absent. Say plainly in the hand-back which behaviour is only covered by the NEMO check.
- **The demo** must run without the model too, and say that it does.

## The check on NEMO

A working environment for the classifier exists at `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/azimuth_panhuman/env/` (ours; read it, do not change it). In `results/sort_audit/dev_azimuth/`, run your skill as a job on one study, the smallest of the first four (GSE303823, 87,470 nuclei; prepared object path in section 1 of the plan), from an input you put into the C1 format with a throwaway script. Compare its labels, cell by cell, with yesterday's table for that study in `results/azimuth_panhuman/GSE303823/`. Report the agreement at each level and explain every difference. Record time and peak memory.

Do not read any authors' label file, and do not tabulate labels by any study metadata: this classifier is the blind stage.

Your final message is the hand-back described in section 3 of the plan, plus the result of the NEMO check.
