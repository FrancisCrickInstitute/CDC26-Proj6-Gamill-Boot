---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 747
dispatched: 2026-11-13T08:38Z
agent: general
description: R1 sorted dataset inventory
background: True
follow_up_to: 
---
You are doing one piece of research for the design of a single-cell analysis project at the Francis Crick Institute. Your complete brief is in a file. Read it from start to finish before doing anything, and read the shared context file it points to:

/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/prompts/research/R1-sorted-dataset-inventory.md

In one line: go through about 30 public brain single-cell datasets the team holds and establish, with quoted evidence, which were sorted or enriched before sequencing, for what, and what their authors say the sorted material contains.

One thing has changed since the brief was written. The Crick cluster (NEMO) cannot be reached today: the VPN is down and `ssh nemo` will fail. Do not wait for it or retry. Work from the project repository, which holds the papers, their supplements, the study background files and `datasets_ranking.md` (that file summarises what the team found by inspecting the deposited files, including cell counts and metadata columns). A few facts from the cluster that I recorded yesterday are in `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/nemo-facts.md`. For every fact the brief asks for that can only be settled by reading a file on NEMO (most often: exactly which per-cell metadata column records the sort, and its values), say so in a "pending, needs NEMO" column and name the file that would settle it.

The brief sets what to find, the evidence standard, what you may and may not touch (everything is read-only; you write two report files and nothing else), and what your final message should contain. I will use your report to write a spec, so accuracy matters more than coverage: "not found, and here is what I read" is a good answer, and a guess presented as a fact is the one thing that would do damage.
