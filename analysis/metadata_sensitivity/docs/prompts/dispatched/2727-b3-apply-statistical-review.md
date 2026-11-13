---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2727
dispatched: 2026-11-13T13:37Z
agent: general
description: B3: apply statistical review
background: True
follow_up_to: ses_e2b4218cbffeJYv2Gd7gMxGD2i
---
An independent statistical review of your composition analysis is in: `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/review/B3_composition_review.md` (with the reviewer's checks in `B3_checks/` beside it). Its verdict: sound with corrections, two of them major. It verified your primary computation, your propeller re-implementation (identical to speckle's own code) and your verdicts against your stated rule. Its main findings:

1. **The sorted-material results are mostly an artefact of the log-ratio.** GSE327289 contains almost none of five of the ten classes, and the centred log-ratio turns that structural absence, together with a depth difference between its AD and control units, into apparent "effects" for classes the sort excludes. The fix it proposes: drop structurally absent classes from the log-ratio basis per study (or treat them as missing), and report GSE327289 only for the classes it can contain.
2. It also says the NeuN-sorted result is attributed to the wrong data, the interaction test is not a within-study test so the null verdicts are model-dependent for post-mortem interval, and every null verdict sits at a power that could only detect large effects.

Finish the astrocyte follow-up you are on first. Then apply the review's corrections, in its order of importance, and rerun what they touch. Where you disagree with a finding, say why in a reply section at the end of your `report.md`; do not change the review file. Update `report.md`, `methods.md` and the tables so they say what the corrected analysis shows, keep the superseded tables under a clearly named `superseded/` folder rather than deleting them, and log each change. Your hand-back: what changed in the conclusions.
