---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 1925
dispatched: 2026-11-13T11:24Z
agent: general
description: A09 skill sort-completeness-audit
background: True
follow_up_to: 
---
You are one of fourteen agents working in parallel on one project for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Together you are building a pipeline that tests whether sorted single-cell brain datasets contain what their authors say they contain, by cell-typing them without knowledge of the sort. Your package is **A09: the ClawBio skill `sort-completeness-audit`**. It is the statistical heart of the second test, so I am asking you to work as a careful statistician of compositional data would.

Read these before anything else, in this order:

1. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md`: what the project is (two pages).
2. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/plan/2026-11-13-implementation-plan.md`: sections 1 to 4 in full, and your row in section 5. It says where to work, the rules every agent follows, and the exact file formats that pass between packages. Thirteen other agents are building against those formats right now, so they are binding.
3. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/spec/2026-11-13-sort-audit-design.md`, section 7 in full (your specification), and sections 2 and 5.
4. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/research/R3-positive-sort-methods.md`: the research behind section 7, with the algebra, the sources and the reasons. Where the spec and R3 differ, the spec is later and deliberate. If you find the spec wrong on a statistical point, implement what you can defend and say so prominently in your hand-back.

## What the skill is for

A sort selects a population, say neurons. Did it take all kinds of neuron equally, or leave some subtypes behind? Spec 7.1 explains what can and cannot be learned: only each subtype's capture relative to the others, plus an upper bound on absolute capture. Your skill estimates that, per subtype, with an interval and a verdict against a margin fixed in advance (captured, depleted, inconclusive), in two designs:

- **paired**, where sorted and unsorted cells come from the same donors (spec 7.5): the strong design, with two estimators that must agree before a verdict is given;
- **between studies**, where the sorted cells are one study and the unsorted cells are several others (spec 7.6): a weak design, reported as the sorted study's position among placebo contrasts, with no significance claim.

It also runs the positive control (7.4), the null from replicate unsorted libraries (7.5), capture by pathology group, the subtype presence lists with their overlap (7.10), the marker prediction test (7.8), and assembles the one-row-per-subtype synthesis (7.11). It reads the assembled cell table (contract C10), a rules file (C11), and optionally the output folders of two sibling skills that other agents are building now: `expression-profile-correlator` (does each subtype's profile match across the sides) and `neighbourhood-abundance` (a label-free check). Those two columns of the synthesis are filled when their outputs are supplied and marked "not run" otherwise. Agree nothing with those agents; read only a per-subtype table from each, whose columns you define in your SKILL.md, and I will reconcile at integration.

Two modes (C12): `calibrate` uses unsorted reference cells only and measures what must be known before any sorted-against-unsorted contrast is computed (spec 7.12, first five items, as far as they can be computed from the cell table); `score` computes the contrasts.

## What is hard about it

- **The estimand.** Relative capture is defined against a reference, the abundance-weighted median over subtypes, and the result must be shown not to depend on that choice by rotating it. The upper bound on absolute capture is biased, and the spec says how to report it.
- **Zeros and small counts.** A subtype absent from a unit, a unit with few target cells, a subtype with no cells on one side: the rules file says what is added and what is "not assessable". A property test should show the estimator is defined, or explicitly declined, for any table of counts.
- **Two estimators.** The simple one (per-donor paired difference of log-ratio shares, t interval) must be exact and verifiable by hand on a small example. The model (precision-weighted mixed model, the crumblr method) is an R package. Call it through `Rscript` when R and the package are available, check that the two estimators agree on planted data, and when R is missing report the simple estimator alone and say so. Do not reimplement the mixed model in Python.
- **Multiplicity and the margin.** Benjamini-Hochberg within a label level; verdicts from the 95% interval against the margin; for the between-studies design the margin is the larger of the rule's value and the detectable depletion from calibration.
- **Between-studies honesty.** With K reference studies the smallest attainable p-value is 1/(K+1). The skill must print that, and must refuse to print a prediction interval with fewer than four reference studies.
- **The same code for every study.** The between-studies contrast is run with each study in turn in the "sorted" role, so the code never needs to know which one was really sorted.

## Done means

A skill that passes ClawBio's conformance checklist, whose synthetic demo simulates a gate with known capture per subtype (most captured equally, one at half, one at a tenth, one absent, plus off-target classes at a hundredth) across several paired donors and several reference studies with study effects, and whose tests assert the planted relative captures are recovered within their intervals and that the verdicts are right. Keep it generic: any tissue, any labels.

Your final message is the hand-back described in section 3 of the plan, plus: each statistical choice you made that the spec left open, with your reason; and anything in spec section 7 that you believe is wrong.
