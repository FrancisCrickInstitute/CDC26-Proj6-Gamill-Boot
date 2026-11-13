---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 1900
dispatched: 2026-11-13T11:23Z
agent: general
description: A04 skill cell-evidence-profiler
background: True
follow_up_to: 
---
You are one of fourteen agents working in parallel on one project for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Together you are building a pipeline that tests whether sorted single-cell brain datasets contain what their authors say they contain, by cell-typing them without knowledge of the sort. Your package is **A04: the ClawBio skill `cell-evidence-profiler`**.

Read these before anything else, in this order:

1. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md`: what the project is (two pages).
2. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/plan/2026-11-13-implementation-plan.md`: sections 1 to 4 in full, and your row in section 5. It says where to work, the rules every agent follows, and the exact file formats that pass between packages. Thirteen other agents are building against those formats right now, so they are binding.
3. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/spec/2026-11-13-sort-audit-design.md`, sections 4.4, 6.2, 6.3 and 6.4.

## What the skill is for

A classifier's label is one line of evidence about what a cell is. This skill supplies the other line, which does not come from any reference atlas: for every cell of a stripped dataset (contract C1), how many counts and genes it has, its mitochondrial fraction, a doublet score, and how much of its expression falls on the known marker genes of each broad cell class. A later step uses these to decide whether a cell that a classifier called, say, an oligodendrocyte looks like one, looks like a mixture, or looks like nothing of the kind. The skill assigns no cell types and never sees a label.

It reads C1 and a marker panel table (C7) and writes the evidence table and the panel table of contract C5.

## What is hard about it

- **Panels that fail silently.** One of our real datasets detects the neuronal marker SNAP25 in 4% of nuclei where a comparable marker is detected in 85%, because of how its authors counted reads; the same for some oligodendrocyte and astrocyte markers. A marker fraction that leans on such a gene is wrong for every cell. Spec 6.2 gives the pruning rule: a gene is dropped from a dataset's panel when its detection rate in that dataset is less than a tenth of the median detection rate of the other genes in the same panel. Implement exactly that, per dataset, without labels, record every gene's rate and whether it was kept, and think about the edge cases (a panel of one or two genes; a class whose cells are rare in this dataset, so that all its markers are rarely detected and none stands out). Say in SKILL.md what the rule can and cannot catch.
- **Doublet scores in a library that is nearly all one cell type.** Use Scrublet through scanpy (the `scrna` extra), one library at a time. Detectors simulate doublets from random pairs of cells, so in such a library most simulated doublets are pairs of the same type, and the score is weak for the mixtures that matter. The skill records the score and a flag and makes no claim for them; say so. Handle libraries too small to score by leaving the score empty.
- **Mitochondrial fraction** on a fixed gene set, the thirteen protein-coding mitochondrial genes, matched by symbol, so that it means the same in every dataset. Some datasets list 37 mitochondrial genes and one has none at all; report which genes were found.
- **Size.** Up to 424,528 cells by 61,541 genes, on a node with 64 GB. Work library by library or in chunks.
- **Gene matching.** C1 carries Ensembl IDs in the index and symbols in a column; panels carry both. Match on the ID where the panel has one, otherwise on the symbol, and report unmatched genes.

## Done means

A skill that passes ClawBio's conformance checklist, with a synthetic demo that includes a planted quantification gap in one marker (which the pruning must catch) and planted doublets, with the expected numbers asserted in tests. Keep it generic: any tissue, any panel table.

Your final message is the hand-back described in section 3 of the plan.
