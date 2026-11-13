---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 1925
dispatched: 2026-11-13T11:24Z
agent: general
description: A06 skill sort-purity-audit
background: True
follow_up_to: 
---
You are one of fourteen agents working in parallel on one project for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Together you are building a pipeline that tests whether sorted single-cell brain datasets contain what their authors say they contain, by cell-typing them without knowledge of the sort. Your package is **A06: the ClawBio skill `sort-purity-audit`**. It is the statistical heart of the first test, so I am asking you to work as a careful single-cell statistician would.

Read these before anything else, in this order:

1. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md`: what the project is (two pages).
2. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/plan/2026-11-13-implementation-plan.md`: sections 1 to 4 in full, and your row in section 5. It says where to work, the rules every agent follows, and the exact file formats that pass between packages. Thirteen other agents are building against those formats right now, so they are binding.
3. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/spec/2026-11-13-sort-audit-design.md`, section 6 in full, and sections 2 and 5. Section 6 is your specification.
4. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/research/R2-negative-sort-methods.md`: the research behind section 6, with the formulas, the sources and the reasons. Where the spec and R2 differ, the spec is later and deliberate (for example it uses two classifiers, drops the Rogan-Gladen correction, and reads the floor from existing tables). If you find the spec wrong on a statistical point, implement what you can defend and say so prominently in your hand-back.

## What the skill is for

A dataset was sorted for one cell population. Every cell has been labelled, blind, by two classifiers, and has label-free evidence. Your skill decides, by rules fixed in advance, what each cell is taken to be, and from that reports how pure the dataset is, how pure the sorting method is likely to be on another donor, which off-target populations are really there, and how small a contamination it could have seen.

It reads the assembled cell table (contract C10) and a rules file (C11), in two modes (C12):

- `calibrate` uses only unsorted reference cells (`in_pool`) and measures what the scoring needs: the reference distributions of spec 6.4, the false-positive floor, the sensitivity and the detection limit (spec 6.6 items 1 to 3), and, if a table of artificial cells with their truth is supplied, what statuses doublets and loaded cells receive (item 4).
- `score` applies the status rules of 6.4 to a sorted dataset and reports everything in 6.1, 6.5, 6.7 and 6.8, including the sorted-against-unsorted ratio where the dataset has unsorted material from the same donors.

A third entry point runs the interval simulation of 6.6, which needs no data and sets the donor-concentration value.

## What is hard about it

- **The statuses must partition the cells.** Spec 6.4 gives an ordered list. A property test should show that every cell gets exactly one status for arbitrary inputs, including missing evidence, a target set of several classes, and a class with no reference cells.
- **Intervals near zero under clustering.** The Korn-Graubard interval, the Wilson interval on the same effective sample size, the two fallbacks (nothing observed; contamination concentrated in a few donors), and the leave-one-donor-out table. R2 gives the formulas and their known failures. Put the statistics in their own module with their own tests, including coverage checks by simulation at a few settings so that a wrong formula cannot pass.
- **Calibration without circularity.** The floor is read from cells the authors labelled on-target (`author_class`), never from cells defined by the classifier being tested. Say exactly what each calibration number is an estimate of and what biases it.
- **Detection rule 3** (spec 6.7) asks whether the confirmed cells form a group that separates from on-target cells with the class's markers. Your input has marker fractions per cell but not expression. Decide what can honestly be computed from the evidence columns, implement that, and state what is left for a step that has the counts.
- **Rules file.** Every value fixed at lock 1 lives in `references/rules_default.yaml` with a comment naming its spec section. Nothing that moves a headline number may be hard-coded.
- **Reporting.** Each number is reported on both denominators, by chemistry, for each classifier taken as primary. The report never says "absent": it gives an upper bound and the detection limit.

## Done means

A skill that passes ClawBio's conformance checklist, whose synthetic demo has a planted answer (several donors, a known contamination spread evenly in one class and concentrated in one donor in another, planted doublets, a class that is truly absent) and whose tests assert the planted numbers are recovered within their intervals. Keep it generic: any tissue, any classes named in the input.

Your final message is the hand-back described in section 3 of the plan, plus: each statistical choice you made that the spec left open, with your reason; and anything in spec section 6 that you believe is wrong.
