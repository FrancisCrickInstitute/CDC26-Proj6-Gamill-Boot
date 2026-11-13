---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2945
dispatched: 2026-11-13T13:43Z
agent: general
description: BR: B5 review and B3 review detail
background: True
follow_up_to: ses_e2af83c6effeUa4WnCvTOCILUX
---
The statistical review of B5 is in: `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/review/B5_claims_review.md`. Verdict: sound with corrections. Points for the claims section and the summary, in the first render if it is not out yet and otherwise the next one:

- "9 reproduced" depends on the test and threshold. Six of the nine pass at an uncorrected threshold only, not five; Rodriguez-Rodriguez's RELN claim also does. Under a claim-level rule (the gene's one-sided p, corrected across the 41 claims), 36 pass. The Rodriguez-Rodriguez paper's own method reproduces all 11 of its claims. State the count as "under the registry's rule", with this caveat beside it.
- Estrella's claims are confounded with a batch: five of seven controls carry a summed second library from another sub-study, and no AD donor does.
- The flag conclusion for claims carries no evidence. No reproduced claim has an assessable half, and the interaction tests detect only about 4 log2. Say "cannot be answered with these claims", not "no claim depends on a flag".

B5 is now correcting. It keeps the registry rule as primary and adds the reviewer's rule, labelled post hoc. Its corrected tables will follow.

The same reviewer's full B3 findings are in `B3_composition_review.md`. Beyond what I sent earlier:
- B3's bootstrap intervals are 13–40% too narrow. With proper intervals, the microglia increase is not established under a random-effects meta-analysis; GABAergic holds.
- Fitted within study, the post-mortem interval interaction crosses B3's rule for microglia. That rests on one study and is fragile.
- GSE303823 is prefrontal cortex, not striatal.
- ClawBio has no ependymal label.
- B3's scratch files show its decision rule may not have been fixed before its results existed.

In the composition section, present microglia as weaker than GABAergic, and keep the reviewer's caveats visible until B3's corrected tables arrive.
