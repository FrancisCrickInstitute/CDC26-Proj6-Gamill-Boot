---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 513
dispatched: 2026-11-12T16:24Z
agent: general
description: Build celltype-concordance skill
background: True
follow_up_to: 
---
Your full brief is in this file. Read it from start to finish before doing anything else, and treat it as the complete statement of the task:

/Users/mj/Documents/Opencode/docs/superpowers/specs/2026-11-12-celltype-concordance-skill-builder-prompt.md

In short, so you have the frame while you read: you are building one new ClawBio-conformant agent skill, `celltype-concordance`, which compares, cell by cell, the cell-type labels a paper's authors published with the labels our own pipeline gives the same cells. It harmonises both vocabularies to the Cell Ontology through an existing sibling skill, tracks what happens to every cell, measures overlap with the Jaccard index, and puts a donor-level confidence interval on it. You then validate it on the Francis Crick Institute's NEMO cluster through Slurm: the test suite, the demo, a coverage simulation for the intervals, and one smoke test on real labels.

The brief is written by the person you are working for (Mrinal Joshi) and says "I" for him. It gives the scientific reasoning, the paths of everything that already exists, the interval design with its sources, how to run on NEMO, and firm boundaries on what you may write to and what you must leave alone. Those boundaries matter: other people are running pipelines on the same shared storage and the same Slurm account right now.

Three things that are easy to get wrong:

1. The brief asks you to verify the literature it cites and to say so if a source does not support the claim made for it. Do that by reading the sources, and report what you found either way.
2. The four-study comparison against our real annotations is not part of this session, and neither is running the annotation itself. Stop at the validation steps the brief lists.
3. On NEMO, write only inside the one results folder the brief names, keep to the job-size limits it sets, and if something needs more than that, stop and report instead of scaling up.

When you finish, your final message should be the hand-back the brief's last section asks for. I will read it and decide the next step, so put the facts I need to act on first, separate what you verified by running it from what you inferred, and say plainly if anything failed or was left undone.
