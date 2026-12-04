---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 1900
dispatched: 2026-11-13T11:23Z
agent: general
description: A05 skill mixture-builder
background: True
follow_up_to: 
---
You are one of fourteen agents working in parallel on one project for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Together you are building a pipeline that tests whether sorted single-cell brain datasets contain what their authors say they contain, by cell-typing them without knowledge of the sort. Your package is **A05: the ClawBio skill `mixture-builder`**.

Read these before anything else, in this order:

1. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md`: what the project is (two pages).
2. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/plan/2026-11-13-implementation-plan.md`: sections 1 to 4 in full, and your row in section 5. It says where to work, the rules every agent follows, and the exact file formats that pass between packages. Thirteen other agents are building against those formats right now, so they are binding.
3. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/spec/2026-11-13-sort-audit-design.md`, section 6.6 (item 4 is yours) and 6.4.

## What the skill is for

The pipeline calls a cell "off-target" in a sorted dataset when a classifier says so and marker genes agree. Two artefacts can imitate that or hide it: a doublet (two nuclei in one droplet, one of each type) and a cell carrying stray RNA from another cell type. Nobody has published how the classifiers we use label either. So we make both artificially, from real cells whose type we are confident of, run them through the same classifiers, and see what they are called.

Your skill makes those artificial profiles. From a counts file (contract C1), two lists of cell IDs (call them A and B) and a recipe, it writes a new counts file in the same C1 format, holding:

- **synthetic doublets**: the summed counts of one A cell and one B cell, drawn from the same library where the recipe asks for that;
- **loaded cells**: an A cell with counts added from the average profile of the B cells, so that the added counts are a stated fraction of the cell's new total (the spec uses 5%, 15% and 35%);
- optionally the untouched A and B cells used, as controls;

and a truth table saying, for each new cell ID, what it is and which original cells and parameters made it. The skill knows nothing about cell types: A and B are just lists.

## What is hard about it

- **Realism of the added counts.** Decide how to draw the added counts (for example multinomial sampling from the B profile at the required depth) and justify it; state what it does not model. Whether a real doublet has the full depth of two nuclei is a known simplification: make the depth of a doublet a recipe parameter with a documented default.
- **Exactness.** Tests should assert, for planted inputs, that a doublet's counts are exactly the sum of its parents', that a loaded cell's added fraction is what the recipe says within sampling error, that totals are integers, and that the same seed gives the same output.
- **Leak-free output.** The output goes into the blind stage. Its cell IDs must not reveal which cells are artificial or what they were made from; that information lives only in the truth table, which is written to a separate place the caller names.
- **Size.** Inputs can be large, but the artificial sets are small (thousands of cells). Read only the rows you need.

## Done means

A skill that passes ClawBio's conformance checklist, with a synthetic demo and tests of the properties above. Keep it generic: nothing about brain, neurons or this project.

Your final message is the hand-back described in section 3 of the plan.
