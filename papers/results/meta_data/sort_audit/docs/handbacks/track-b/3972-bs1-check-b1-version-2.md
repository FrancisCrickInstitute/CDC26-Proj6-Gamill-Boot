---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3972
received: 2026-11-13T14:27Z
agent_session: ses_e2adcad79ffeoleZp4BMXVgbYl
state: completed
description: BS1: check B1 version 2
---
<subagent sessionID="ses_e2adcad79ffeoleZp4BMXVgbYl" state="completed" description="BS1: check B1 version 2">
I've added the follow-up as an addendum at the end of `analyses/review/B1_structure_review.md`. I checked it against B1's new code and tables; nothing was rerun.

**Verdict on version 2: sound, with two corrections still to make.** All eight of my findings are addressed, and the corrected tests are the right ones. B1 runs the new neighbour tests at exactly the same fixed design as my rerun, and they are valid.

**What still changes a conclusion:**

1. **B1's new neighbour rule decides the disease and sex readings.** Mixing and enrichment are two normalisations of the same observed same-value fraction, and each is a valid permutation test. They disagree in 12 tests, always with mixing alone exceeding, because they weight different parts of the design, not because one is wrong. Requiring both is valid but conservative, and B1 chose it after seeing the results. The standard valid way to combine two tests is to double the smaller p. Under that:
   - AD vs Control exceeds the null in neighbourhoods in custom excGSE263468 (p 0.006) and custom ALL (0.002), but not ClawBio (0.072). Version 2 says "ClawBio only", the reverse.
   - Sex in custom ALL exceeds the null (p 0.004). It is a local neighbourhood signal, not a variance axis, rather than "unresolved".
   - B1 should pick one neighbour statistic (the excess same-value fraction is the natural one), or use this combination.
2. **The Lamp5 candidate (custom ALL cluster 25, +3.9 pp, p 0.0006) needs two qualifications.**
   - **Strength after selection.** B1 picked it from about 340 cluster tests and retested only it with the design fixed. A valid bound over custom ALL's 35 AD tests gives about 0.02 (0.007–0.06 allowing for permutation error), and about 0.1 across all five objects.
   - **Weakest where data are largest.** GSE263468, with 65% of the cluster's nuclei, shows the smallest effect (+2.3 pp, p 0.07). Five-of-five positive studies has a sign-test p of 0.06.
   - **The "gain" reading.** The statistic is a share of inhibitory neurons, and the other inhibitory types move the other way: Vip −4.2 pp, Sst −3.1 pp, Pvalb +3.4 pp. B3 finds fewer inhibitory neurons overall in AD, and Sst loss is the best-replicated change. So relative sparing of Lamp5 against Sst and Vip loss is at least as likely as a Lamp5 gain, and shares cannot tell them apart.

**On B1's three disagreements:**
- **PMI is not on the disease axis:** B1 is right, and I withdrew my wording. In GSE263468, PMI is balanced against both condition (7/18 AD and 8/17 controls above the median) and age. But calling the PMI split "a real axis" in ALL is too strong: it rests on two studies, has q 0.055, and has neighbour and cluster support in fable5.1 only.
- **Sex in custom ALL:** I partly agree. It is unresolved only under the both-statistics rule (see point 1).
- **The neighbour rule:** I disagree (see point 1).

**A correction to my own review.** GSE327289 has 7 controls, not 12. All 7 are in the AD Progression batch, and 5 also have Tauopathy libraries; B1's version 2 states this correctly. My batch blocks therefore never split that study, and its batch was handled by the design strata. No number in my results changes. I marked the three places in the original review and explained it in the addendum.
</subagent>
