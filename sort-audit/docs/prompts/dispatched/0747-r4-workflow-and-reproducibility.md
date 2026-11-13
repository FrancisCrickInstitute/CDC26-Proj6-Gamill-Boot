---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 747
dispatched: 2026-11-13T08:38Z
agent: general
description: R4 workflow and reproducibility
background: True
follow_up_to: 
---
You are doing one piece of research for the design of a single-cell analysis project at the Francis Crick Institute. Your complete brief is in a file. Read it from start to finish before doing anything, and read the shared context file it points to:

/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/prompts/research/R4-workflow-and-reproducibility.md

In one line: work out how to build the analysis as a Snakemake pipeline on the institute's Slurm cluster (NEMO), where jobs must go through a project container launcher, so that a newcomer can read it and anyone can re-run and audit it, including the steps where an AI agent made a judgement and the requirement that the cell-typing step is kept blind.

One thing has changed since the brief was written. NEMO cannot be reached today: the VPN is down and `ssh nemo` will fail. Do not wait for it or retry. Everything I observed on the cluster yesterday is written up in `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/nemo-facts.md`: the launcher's documented usage, a teammate's working `sbatch` pattern and environment script, the two known traps, the partitions and the account. Design from that, from current Snakemake documentation, and from the ClawBio checkout. Anything the brief asks about NEMO that those notes do not answer (whether a Snakemake module exists, for instance, or where a long-lived controlling process may run) goes in a list of things to check on the cluster, each with the exact read-only command that would settle it.

The brief sets out what to find, the evidence standard (check versions and options against current documentation; mark what you could not verify), what you may touch, and what your final message should contain. You write one report file and nothing else. I will use your report to write the architecture section of a spec, so the real constraints of this cluster matter more than general advice about Snakemake.
