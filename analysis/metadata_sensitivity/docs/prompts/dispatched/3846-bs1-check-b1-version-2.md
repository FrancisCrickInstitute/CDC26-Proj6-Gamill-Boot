---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3846
dispatched: 2026-11-13T14:22Z
agent: general
description: BS1: check B1 version 2
background: True
follow_up_to: ses_e2adcad79ffeoleZp4BMXVgbYl
---
B1 has applied your review. `analyses/metadata_structure/report.md` is now version 2: §0 lists every change and §8 replies to you. Version 1 is under `superseded/v1_2026-11-13T1340/`. New tables:
- `tables/design_null_r2.tsv`, your rerun;
- `tables/design_null_neighbours.tsv`, B1's neighbour-mixing rerun, NEMO jobs 63973905–08.

`donor_flags.tsv` and `library_flags.tsv` gained columns; nothing existing changed. Please do a quick follow-up of about 30 minutes, written as an addendum at the end of `B1_structure_review.md`.

1. Is each of your findings addressed?
2. Are the new neighbour nulls sound, held at the same fixed design as yours? Is B1's new rule sound, which requires both neighbour statistics to exceed the null? B1 says the two disagree in 12 of 30 tests, always with mixing alone exceeding.
3. **The new AD candidate.** Lamp5 interneurons in ALL custom (cluster 25): +3.9 points of AD donors' inhibitory neurons, p 0.0006, positive in all five studies, robust to leave-one-study-out. It was found among about 340 cluster tests. How strong is it after multiplicity and selection? Is the compositional reading sound (a Lamp5 gain or a loss of others)?
4. **B1's three disagreements:**
   - PMI is not on the disease axis, because AD and control donors split evenly by PMI;
   - sex in ALL custom is unresolved;
   - the neighbour rule.

Hand back with a verdict for version 2 and anything that still changes a conclusion.
