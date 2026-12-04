---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 1925
dispatched: 2026-11-13T11:24Z
agent: general
description: A08 skill neighbourhood-abundance
background: True
follow_up_to: 
---
You are one of fourteen agents working in parallel on one project for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Together you are building a pipeline that tests whether sorted single-cell brain datasets contain what their authors say they contain, by cell-typing them without knowledge of the sort. Your package is **A08: the ClawBio skill `neighbourhood-abundance`**.

Read these before anything else, in this order:

1. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md`: what the project is (two pages).
2. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/plan/2026-11-13-implementation-plan.md`: sections 1 to 4 in full, and your row in section 5. It says where to work, the rules every agent follows, and the exact file formats that pass between packages. Thirteen other agents are building against those formats right now, so they are binding.
3. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/spec/2026-11-13-sort-audit-design.md`, section 7.7 (your specification), with 7.1, 7.5 and 7.6 for context.
4. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/research/R3-positive-sort-methods.md`, section 4.3 and step 6 of section 5: the research behind 7.7.

## What the skill is for

The pipeline asks whether a cell sort left some kinds of cell behind, by comparing sorted cells with unsorted cells. Its main comparison counts cells per labelled subtype, so it inherits every labelling error and cannot see a loss inside one subtype. Your skill is the check that does not use labels. Given an embedding in which both sets of cells sit together, it finds regions of that space where one set is under-represented relative to the other, accounting for which donor each cell came from, and reports where those regions are and how trustworthy the embedding was.

The established method for this is Milo (Dann et al. 2022): overlapping neighbourhoods on a nearest-neighbour graph, counts of cells per neighbourhood per sample, a negative-binomial test per neighbourhood, and a correction for the overlap between neighbourhoods. Your skill should do what Milo does, in Python, without pulling in a heavy single-cell framework. ClawBio already depends on scikit-learn, scipy and pydeseq2. Choose the test you can defend for a paired design (each donor contributes cells to both sets) and for an unpaired one, say where you depart from Milo and why, and cite what you rely on after reading it.

It reads an embedding (a table of `cell_id` and coordinates) and a cell table with `cell_id`, `donor`, `side` and optional `label` and `batch` columns. Labels are used only afterwards, to describe the regions that differ: which labels their cells carry and whether each region lies inside one label.

## What is hard about it

- **Samples, not cells, are the replicates.** A test that treats cells as independent rejects everything at these sizes. The unit is the donor (or donor and side).
- **The two sets differ in size by design.** A sorted set has few or none of the cell types the sort excluded. The test has to work on composition, with a stated normalisation, and the report should not flag the excluded types as a discovery when the caller says which cells are in scope.
- **Overlapping neighbourhoods** make the tests dependent. Use and explain a correction suited to that (Milo's weighting by neighbourhood overlap is the reference point).
- **Diagnostics come before results** (spec 7.7): how well samples of the same side mix with each other, how isolated each side's cells are, and whether the result is stable when the neighbourhood size changes. If the embedding separates the two sides entirely, every neighbourhood differs and the skill should say the embedding cannot support the comparison, not report thousands of findings.
- **The placebo use.** Callers will run the skill with each reference study in turn treated as the "sorted" one. Make that convenient: the same command with a different `side` assignment, and outputs that are comparable across runs.

## Done means

A skill that passes ClawBio's conformance checklist, with a synthetic demo that has a planted answer: several donors, two sides, one region depleted on one side by a known factor inside a single label, the rest equal, plus a control run where nothing is planted. Tests assert that the planted region is found, that the control finds nothing beyond the stated error rate, and that treating cells as replicates would have failed that control. Keep it generic.

Your final message is the hand-back described in section 3 of the plan, plus the choices you made that the spec left open, with your reasons.
