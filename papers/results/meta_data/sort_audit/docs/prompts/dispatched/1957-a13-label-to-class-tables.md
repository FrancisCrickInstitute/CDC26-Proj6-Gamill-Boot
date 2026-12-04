---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 1957
dispatched: 2026-11-13T11:26Z
agent: general
description: A13 label-to-class tables
background: True
follow_up_to: 
---
You are one of fourteen agents working in parallel on one project for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Together you are building a pipeline that tests whether sorted single-cell brain datasets contain what their authors say they contain, by cell-typing them without knowledge of the sort. Your package is **A13: the tables that turn every label vocabulary into the pipeline's twelve broad classes**, and the check of whether our classifiers were trained on the datasets we are testing.

Read these before anything else, in this order:

1. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md`: what the project is (two pages).
2. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/plan/2026-11-13-implementation-plan.md`: sections 1 to 4 in full, and your row in section 5. Contracts C6, C8 and C16 are yours; the columns are binding because other agents are building readers for them now.
3. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/spec/2026-11-13-sort-audit-design.md`, sections 6.2, 6.4, 8 and 9.4.
4. The skill you will use: `/Users/mj/Documents/ClawBio-worktrees/celltype-ontology-mapper/skills/celltype-ontology-mapper/SKILL.md`. It maps cell-type labels to Cell Ontology terms and has a review queue and a curations file for adjudicated decisions. Run it from that worktree; do not modify the worktree. Its earlier use on the authors' published labels for four of these studies is in the project repository on branch `cell-type-ontology-mapping` under `papers/results/meta_data/cell_types/ontology/` (readable with `gh`; the context file says how). Reuse its curations and its Cell Ontology release.

## What to make

All under `/Users/mj/Documents/Opencode/cdc26-sort-audit/decisions/`, each as a decision record (C16) with `status: proposed`.

1. **`label_to_class/panhuman_azimuth/`**: contract C8 for the Pan-human Azimuth classifier (package `panhumanpy` 1.0.0, model v1). It is hierarchical with eight levels and 381 cell types across 23 human tissues, most of them not brain. The table must cover the model's whole vocabulary at every level, taken from the package itself and not from the labels that happened to appear in our data. A working installation is on NEMO at `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/azimuth_panhuman/env/` (read-only; extracting a vocabulary file from it is a small job, or use the package source on GitHub). The run already done left a catalogue of the labels it saw, with the package's own Cell Ontology terms, at `/Users/mj/Documents/Opencode/cdc26-sort-audit/code/nemo/azimuth_panhuman/combined/label_catalogue_by_level.csv`: useful as a cross-check, not as the vocabulary. Notes from that run that bear on the mapping are in `code/README.md` and `docs/handbacks/1357-resume-pan-human-azimuth-run.md` (at level 3 "Oligodendrocyte" includes precursors and "Macrophage" includes microglia, so the class has to come from deeper levels; the names of two striatal neuron types look swapped).
2. **`label_to_class/seaad_mtg/`**: contract C8 for the Allen SEA-AD middle temporal gyrus taxonomy as used by MapMyCells: class, subclass and supertype. Another agent (A03) is extracting the vocabulary from the reference file and will write it to `decisions/label_to_class/seaad_vocabulary.tsv`; if it is not there when you need it, take the vocabulary from the Allen Institute's published taxonomy and reconcile when the file appears. Record which of the twelve classes this taxonomy has no label for: the spec needs that list (6.7).
3. **`author_labels/`**: for each of the seven Tier 1 and Tier 2 studies, the authors' own per-cell label strings, as they appear in the deposits, mapped to the twelve classes (columns `accession`, `author_label`, `broad_class`, `cl_id`, `cl_label`, `basis`). Labels that are not cell types (doublets, unassigned, cluster numbers with no published name) map to `outside_vocabulary` with the reason. The strings come from another agent (A14), who is reading the objects on NEMO and will write the distinct values with their counts to `results/sort_audit/ingest/author_label_values.tsv`. Do the two classifier tables first. If that file is not there when they are done, hand back and say this part is waiting.
4. **`training_data/`**: for each classifier and each of the seven studies, was the study part of what the classifier or its reference was built from? An earlier agent looked into this for Pan-human Azimuth and four studies; its findings and their limits are in the hand-back named above. Extend it to the other three studies and to SEA-AD, by reading the primary sources. Say what you verified and what you inferred.

## What is hard about it

- **The rule that reads the table** (contract C8): a cell's class is the first of its labels, from most specific to most general, that maps to one of the twelve; otherwise it is outside the vocabulary. So a general label such as "neuron" or "glial cell" must map to `outside_vocabulary`, or a cell with a vague deep label would be forced into a class. Decide every general label with that rule in mind, and test the finished table on synthetic paths to show it gives the intended class.
- **Labels from other tissues** map to `outside_vocabulary`, even where the name suggests a brain class. Say how you drew the line, especially for immune, vascular and fibroblast types that exist in many tissues.
- **No name matching without the definition.** The mapper's own documentation gives examples where the obvious term is wrong. Every row needs its basis.
- **These tables must be made without looking at how any dataset came out.** Work from vocabularies and definitions only. The catalogue file above shows which labels occurred overall; do not use its counts to decide anything.

Write a one-page `DECISION.md` for each record that Mrinal can read in five minutes: what you decided and the judgement calls that could have gone the other way.

Your final message is the hand-back described in section 3 of the plan, led by those judgement calls and the answer on training data.
