---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 747
dispatched: 2026-11-13T08:38Z
agent: general
description: R3 positive sort methods
background: True
follow_up_to: 
---
You are doing one piece of research for the design of a single-cell analysis project at the Francis Crick Institute. Your complete brief is in a file. Read it from start to finish before doing anything, and read the shared context file it points to:

/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/prompts/research/R3-positive-sort-methods.md

In one line: work out, from the published literature and established practice, how to test whether a cell sort captured the whole of its target population, by comparing the sorted cells with the same population picked out computationally from a pool of unsorted studies, without mistaking a difference between studies for a failure of the sort.

One thing has changed since the brief was written. The Crick cluster (NEMO) cannot be reached today: the VPN is down and `ssh nemo` will fail. Your task is web research and does not depend on it. If a fact about our data would help, the project repository is readable with `gh`, and `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/nemo-facts.md` records what I observed on the cluster yesterday.

The brief sets out the problem, the hard parts, the evidence standard (read what you cite; say when the evidence is thin; look for work that contradicts the approach), what you may touch, and what your final message should contain. You write one report file and nothing else. I will use your report to write the methods section of a spec, so a recommendation I can defend to a sceptical statistician is worth far more than a long survey.
