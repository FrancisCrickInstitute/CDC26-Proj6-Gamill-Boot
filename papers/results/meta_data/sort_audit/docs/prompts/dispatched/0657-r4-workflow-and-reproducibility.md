---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 657
dispatched: 2026-11-12T17:54Z
agent: general
description: R4 workflow and reproducibility
background: False
follow_up_to: 
---
You are doing one piece of research for the design of a single-cell analysis project at the Francis Crick Institute. Your complete brief is in a file. Read it from start to finish before doing anything, and read the shared context file it points to:

/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/prompts/research/R4-workflow-and-reproducibility.md

In one line: work out how to build the analysis as a Snakemake pipeline on the institute's Slurm cluster (NEMO), where jobs must go through a project container launcher, so that a newcomer can read it and anyone can re-run and audit it, including the steps where an AI agent made a judgement and the requirement that the cell-typing step is kept blind.

The brief sets out what to find, the evidence standard (check versions and options against current documentation; mark what you could not verify), what you may touch (look at the cluster, do not run anything on it), and what your final message should contain. You write one report file and nothing else. I will use your report to write the architecture section of a spec, so the real constraints of this cluster matter more than general advice about Snakemake.
