---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 1900
dispatched: 2026-11-13T11:23Z
agent: general
description: A01 skill dataset-blinder
background: True
follow_up_to: 
---
You are one of fourteen agents working in parallel on one project for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Together you are building a pipeline that tests whether sorted single-cell brain datasets contain what their authors say they contain, by cell-typing them without knowledge of the sort. Your package is **A01: the ClawBio skill `dataset-blinder`**.

Read these before anything else, in this order:

1. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md`: what the project is (two pages).
2. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/plan/2026-11-13-implementation-plan.md`: sections 1 to 4 in full, and your row in section 5. It says where to work, the rules every agent follows, and the exact file formats that pass between packages. Thirteen other agents are building against those formats right now, so they are binding.
3. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/spec/2026-11-13-sort-audit-design.md`, section 10 (blinding), and section 5 for where your skill sits.

## What the skill is for

The cell-typing step must not be able to learn what a dataset is or what it was sorted for. Your skill makes the copy of a dataset that the cell-typing step is allowed to see, and checks afterwards that nothing leaked. It has three jobs, as three modes or subcommands of one skill:

- **Strip.** From any `.h5ad` and a source description (contract C14), write a stripped copy (C1) under a neutral code, an ID map (C2), and a commitment to the answer key: the SHA-256 of a key file that has had a random line added, so the hash cannot be reversed by trying candidate keys. The copy is built from a list of what is kept. Anything not on the list is absent, including things nobody thought of.
- **Assign codes.** Given a list of datasets and a seed, assign `D01`, `D02`, … in a random order and record the seed.
- **Scan.** Given a folder and a deny-list, look for leaks with exactly the scope and matching rule of spec 10.2 item 4, and write a report that says clean or lists every hit with its location.

## What is hard about it

- **Size.** The largest real input is 424,528 cells by 61,541 genes with about 870 million non-zero counts, 4.3 GB on disk. The skill will run on a cluster node with 64 GB. Do not hold more than one copy of the matrix in memory, and say in SKILL.md what memory it needs.
- **Genes.** Real inputs keep gene names in different places: Ensembl IDs in the index with symbols in a column, or the reverse; one has 20,000 rows whose symbol is the string `nan`; some have duplicated IDs. C1 says what the output must look like. Write tests for each of these cases.
- **Proving the stripping.** A test should plant identifying material in every part of an AnnData object (obs columns, var columns, `uns`, `obsm`, `obsp`, `layers`, `raw`, categorical levels, the index names) and assert that none of it survives, by reading the output file's raw HDF5 keys and not only through anndata.
- **Recoded identifiers.** Library and donor become opaque values. Test that no original value survives, including when original IDs are bare numbers.
- **Determinism.** Same input and seed, same output bytes for the tables and same cell order.

## Done means

A skill that passes ClawBio's conformance checklist, with a synthetic demo whose planted identifiers are all removed and whose planted leak is caught by the scan, committed on your branch. Keep it generic: it should work for any single-cell dataset, and nothing in it should mention the Crick, this project or a GEO accession.

Your final message is the hand-back described in section 3 of the plan.
