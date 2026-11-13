---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 1900
dispatched: 2026-11-13T11:23Z
agent: general
description: A03 skill celltype-mapmycells
background: True
follow_up_to: 
---
You are one of fourteen agents working in parallel on one project for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Together you are building a pipeline that tests whether sorted single-cell brain datasets contain what their authors say they contain, by cell-typing them without knowledge of the sort. Your package is **A03: the ClawBio skill `celltype-mapmycells`**.

Read these before anything else, in this order:

1. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md`: what the project is (two pages).
2. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/plan/2026-11-13-implementation-plan.md`: sections 1 to 4 in full, and your row in section 5. It says where to work, the rules every agent follows, and the exact file formats that pass between packages. Thirteen other agents are building against those formats right now, so they are binding.
3. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/spec/2026-11-13-sort-audit-design.md`, sections 6.2, 6.3, 6.7 and 8.

## What the skill is for

It labels every cell of a stripped dataset (contract C1) with the Allen Institute's MapMyCells (the `cell_type_mapper` package, github.com/AllenInstitute/cell_type_mapper) against a named taxonomy, and writes the label table of contract C4. In this pipeline it is the second classifier, used with the SEA-AD middle temporal gyrus taxonomy: a second opinion on broad classes, and the only source of neuronal subtypes (subclass and supertype). It makes no decisions and does no clustering: one hierarchical label per cell.

## Starting points

- A teammate's skill already wraps this tool, with cluster-level smoothing that we do not want. Its wrapper and notes are saved at `/private/var/folders/bz/mcd91b7943dgjb_pkmry9wtc0000gn/T/opencode/skill_custom/scripts/07_annotate.py` and `.../skill_custom/references/07_annotation.md`. They show the command line, the output format (a CSV with `#` header lines, then one row per cell, plus a JSON with runner-up assignments), and the taxonomy table. Check all of it against the tool's current documentation.
- The teammate's settings for SEA-AD: mode `map_to_on_the_fly_markers` (the taxonomy ships no marker lookup), `--query_markers.n_per_utility 15`, `--reference_markers.log2_fold_min_th 0.5`, normalisation `raw`, 100 bootstrap iterations at factor 0.9, query genes as Ensembl IDs.
- The reference file is on NEMO in that teammate's run folder: `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/skills_custom/TIER1/env/references/mapmycells/precomputed_stats.20231120.sea_ad.MTG.h5` (263 MB). Take your own copy into your NEMO subfolder and record its checksum; the skill should also say where the file comes from publicly.

## What is hard about it

- **This tool cannot decline to label a cell.** `unplaced` is therefore always false, and the tool's own quality measures (bootstrap probability, average correlation) must be carried through at every level so that later steps can judge a call. One caution from our research: at bootstrap factor 0.9 nearly every cell is reported to score above 0.9 whether or not it is right. Find out from the documentation or source what each measure means and say in SKILL.md which is the more informative. Put the one you recommend in `confidence`.
- **Whether a cell's label depends on the other cells in the file.** Later steps assume it does not. With markers chosen "on the fly" that needs checking, not assuming. Label a subset and the whole, and compare. If labels do depend on the rest of the file, say exactly how, and whether fixing the marker set first removes the dependence.
- **The taxonomy's vocabulary.** Record the full list of labels at each level, from the reference file, as a table in the skill's output (another agent maps it to broad classes and needs it; write a copy to `/Users/mj/Documents/Opencode/cdc26-sort-audit/decisions/label_to_class/seaad_vocabulary.tsv` as soon as you have it, with columns `level`, `label`). We believe it has no class for lymphoid cells, pericytes or smooth muscle; confirm or correct that.
- **Environment.** The tool has its own dependencies, which may not sit with ClawBio's. If they do not, use a separate locked environment called through an interpreter path, and ship its lock file.
- **Tests without the tool.** Parse and convert against recorded example output; mark tests that need the real package so they skip when it is absent; make the demo run without it and say so.

## The check on NEMO

In `results/sort_audit/dev_mapmycells/`, build the environment in a job, then run the skill on the smallest of the first four studies (GSE303823, 87,470 nuclei; path in section 1 of the plan) from an input you put into the C1 format with a throwaway script. Report run time, peak memory, how many query genes matched the taxonomy, the distribution of each quality measure, and the result of the independence check. You may ask for up to 16 CPUs for this job.

Do not read any authors' label file, and do not tabulate labels by any study metadata: this classifier is the blind stage.

Your final message is the hand-back described in section 3 of the plan, plus the results of the NEMO check.
