---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 747
dispatched: 2026-11-13T08:38Z
agent: general
description: R2 negative sort methods
background: True
follow_up_to: 
---
You are doing one piece of research for the design of a single-cell analysis project at the Francis Crick Institute. Your complete brief is in a file. Read it from start to finish before doing anything, and read the shared context file it points to:

/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/prompts/research/R2-negative-sort-methods.md

In one line: work out, from the published literature and established practice, how to test whether a sorted single-cell dataset contains cell populations other than the one it was sorted for, and how to put an honest uncertainty on the answer.

One thing has changed since the brief was written. The Crick cluster (NEMO) cannot be reached today: the VPN is down and `ssh nemo` will fail. Your task is web research and does not depend on it. If a fact about our data would help, the project repository is readable with `gh`, and `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/nemo-facts.md` records what I observed on the cluster yesterday.

The brief sets out the problem, the hard parts, the evidence standard (read what you cite; say when the evidence is thin; look for work that contradicts the approach), what you may touch, and what your final message should contain. You write one report file and nothing else. I will use your report to write the methods section of a spec, so a recommendation I can defend to a sceptical statistician is worth far more than a long survey.
