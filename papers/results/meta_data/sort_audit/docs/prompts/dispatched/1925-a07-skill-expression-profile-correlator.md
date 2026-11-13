---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 1925
dispatched: 2026-11-13T11:24Z
agent: general
description: A07 skill expression-profile-correlator
background: True
follow_up_to: 
---
You are one of fourteen agents working in parallel on one project for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Together you are building a pipeline that tests whether sorted single-cell brain datasets contain what their authors say they contain, by cell-typing them without knowledge of the sort. Your package is **A07: the ClawBio skill `expression-profile-correlator`** (Mrinal calls it the correlation mapper).

Read these before anything else, in this order:

1. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md`: what the project is (two pages).
2. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/plan/2026-11-13-implementation-plan.md`: sections 1 to 4 in full, and your row in section 5. It says where to work, the rules every agent follows, and the exact file formats that pass between packages. Thirteen other agents are building against those formats right now, so they are binding.
3. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/spec/2026-11-13-sort-audit-design.md`, section 7.9 (your specification), with 7.1, 7.2 and 4.4 for context.
4. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/research/R3-positive-sort-methods.md`, sections 4.4 and 6: the research behind 7.9, with sources and the reasons for each step.

## What the skill is for

Two sets of cells come from different preparations, for example sorted nuclei from one study and unsorted nuclei from others. Each cell carries a group label (a cell subtype). The skill answers two questions. Does a label mean the same thing on both sides, that is, is the group called X on one side most like the group called X on the other? And is the difference in a group's expression profile between the sides larger than the difference unsorted studies show among themselves? It is a check on labels. It is deliberately not presented as evidence that a sort was complete, because depth, stray RNA and the way reads were counted all move expression profiles.

It reads one or more counts files (contract C1, or any `.h5ad` with raw counts) and a cell table with `cell_id`, `study`, `donor`, `group` and `side`, and follows the eight computation steps and the report of R3 section 6.

## What is hard about it

- **Within-study centring** (step 4) is our researcher's own idea, not a published procedure. Implement it as an option, and implement the check that decides whether it is kept: it stays only if it raises same-group similarity between unsorted studies relative to the floor. Report the check's numbers either way.
- **Genes must be chosen without looking at the comparison.** Discriminating genes come from the reference side only, with one study left out in turn so that no study selects its own genes. A test should fail if information from the other side can influence the gene list.
- **Depth.** Sums of counts are thinned to a common total by binomial sampling, repeated and averaged, so that a deeper study does not look more self-similar. Test that thinning does what it claims on planted data.
- **Baselines give the verdict its meaning**: the same group between two halves of one study's donors (ceiling), the same group between two reference studies (normal range), different groups (floor). With few studies these are small samples; report them as ranges with counts, not as distributions.
- **Gene gaps.** One real dataset barely detects some well-known genes because of how its authors counted reads. Genes must pass a detection floor in every study involved, and the report must list what was dropped and why.
- **Size.** Hundreds of thousands of cells; only per-donor sums are needed, so accumulate them in chunks and never hold a dense matrix of cells.
- **Gene categories** for the "genes that differ" table (mitochondrial, ribosomal, sex-linked, immediate-early and stress genes) need small reference lists shipped with the skill, each with its source.

## Done means

A skill that passes ClawBio's conformance checklist, with a synthetic demo that has a planted answer: groups that match across sides, one group whose labels are swapped on one side (which the reciprocal best match must expose), one group with a planted shift in a known set of genes, a study-wide bias that centring should remove, and unequal depth. Tests assert the planted outcomes. Keep it generic: any tissue, any grouping.

Your final message is the hand-back described in section 3 of the plan, plus the choices you made that the spec left open, with your reasons.
