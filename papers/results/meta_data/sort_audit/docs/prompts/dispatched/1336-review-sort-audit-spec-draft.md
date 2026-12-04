---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 1336
dispatched: 2026-11-13T10:02Z
agent: general
description: Review sort-audit spec draft
background: True
follow_up_to: 
---
I need an independent review of a design spec before its owner approves it and work starts from it. You have not seen this project before, which is the point: I wrote the spec from five research reports and I want someone who did not write it to check it against them.

## The documents

All under `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/`:

- `spec/2026-11-13-sort-audit-design.md`: the spec under review, about 10,500 words.
- `context/project-context.md`: what the project is. Read this first. It is two pages.
- `context/user-requests.md`: what the owner, Mrinal Joshi, asked for, in his own words. Several messages were dictated, so the wording is loose. The long message describing "positive sort" and "negative sort" is the one that matters.
- `research/R1-sorted-dataset-inventory.md`, `R2-negative-sort-methods.md`, `R3-positive-sort-methods.md`, `R4-workflow-and-reproducibility.md`, `R5-team-pipelines-and-pooled-dataset.md`: the research the spec is built on. They are long (40 to 75 KB each).

In brief: a team at the Francis Crick Institute holds public single-cell brain datasets, some made from sorted material (for example nuclei selected for a neuronal marker). The spec designs a pipeline and a set of reusable skills that test, by cell-typing each dataset without knowledge of what it was sorted for, whether a sorted dataset contains populations it should not (the "negative" test) and whether the sort left part of its target population behind (the "positive" test). It is to run as a Snakemake workflow on the institute's Slurm cluster.

## What I want checked

The spec will be turned into an implementation plan and then built by several agents, each working on one part. Errors in it are multiplied. In order of importance:

1. **Where the spec misstates the research.** A number, a dataset fact, a method, a caveat or a recommendation that the spec gives differently from the report it came from, or states more confidently than the report does. Please check the facts in sections 3 and 4 against R1 and R5, the methods in section 6 against R2, section 7 against R3, and sections 9 to 11 against R4. Where the spec deliberately departs from a report, it should say so; flag departures that are silent.
2. **Where the spec contradicts itself**, or two sections assume different things about the same step (for instance about what happens before and after the freeze, where calibration sits, or which side of the blinding a step is on).
3. **Where an implementer would have to guess.** Requirements that can be read two ways, inputs or outputs that are never defined, a step that depends on something no other step produces.
4. **Where the reports disagree with each other** and the spec has picked a side without saying so. One I know of: R4 was written when the package lived at `sort-audit/` on a branch of that name, and the spec now places it at `papers/results/meta_data/sort_audit/`; that one is deliberate.
5. **What the owner asked for that the spec does not deliver, or delivers differently**, beyond the departures it already lists in section 13. And the reverse: anything in the spec that nobody asked for and that the tests do not need.
6. **Soundness.** If you see a flaw in the design itself (a statistical step that does not do what the spec claims, a blinding mechanism with a hole, an ordering that cannot work), say so, with your reasoning. I would much rather hear it now.

## How to report

Please do not edit the spec or any other file in the package. Write your review to `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/spec/2026-11-13-sort-audit-design.review.md`, and give me the same content, shortened, as your final message.

For each finding: the spec section, what the spec says (quoted briefly), what the source says (quoted briefly, with the report and section), why it matters, and what you would change. Sort findings by how much damage each would do if left in, most serious first, and mark each as one of: wrong, contradictory, ambiguous, unsupported, missing, or unnecessary. Separate what you verified by reading both documents from what you suspect but could not confirm.

If a section holds up, say so in a line; I need to know what was checked and found sound as much as what was found wrong. If you run short of time, cover items 1 and 2 fully before the rest, and tell me what you did not get to.

Everything is read-only apart from your one review file. You do not need the cluster or the project repository for this, and should not use them.
