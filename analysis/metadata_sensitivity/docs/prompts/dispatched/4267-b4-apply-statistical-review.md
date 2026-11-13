---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4267
dispatched: 2026-11-13T15:03Z
agent: general
description: B4: apply statistical review
background: True
follow_up_to: ses_e2b377c25ffeiJaJBk3QSq3XDf
---
An independent statistical review of your analysis is in: `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/review/B4_clustering_review.md`, with checks in `B4_checks/`. The reviewer read your per-run results read-only and ran one small NEMO job of its own; none of your jobs were touched. Verdict: **sound with corrections**. Your design and code are correct and every "holds" stands. Its findings:

1. **The age < 72 y "changes" is not a result.** At these subset counts the label flips with the number of subsets: H changes at 52, holds at 64; U changes at 85. Six reruns of the half put it at the 2nd–46th percentile. Tauopathy subtype does not explain it. Corrected reading: it holds, with a small, consistent AMI shortfall in arm H, cause unknown.
2. **"Holds" means less than it sounds.** AMI's spread among the random subsets is almost all seed noise. AMI cannot see a single population merging: Sst moves it by 0.4 SD. kNN preservation is the informative measure. Say "no detectable change in the overall partition or neighbourhoods".
3. **The random subsets match donors, not nuclei or cell mix.** The age ≥ 72 y kNN "borderline" comes from cell numbers. Among comparable subsets it sits at the 17th percentile, and percentiles move by up to about 20 points after adjustment. The reviewer's fix is to match nuclei per study and condition.
4. **Reading arm U for age and APOE has no basis.** Harmony on batch does not remove differences within one condition. H was the pre-set primary, and the switch came after H's result. Two batch facts are wrong: the "12 controls" are 12 libraries from 7 donors, and AD and controls share a batch.
5. **The per-cluster screen.** The chance expectation is about 3.9 per arm. Arm U's 10 is above chance, driven by halves holding few of a cluster's cells. The Sst merge recurs in 1 of 6 reruns in H and 0 of 6 in U.
6. **Sex holds.** But custom's female-half neighbourhoods were low in all seven runs, partly because a few large donors dominate it.
7. **Suspected, before your ALL results exist:**
   - Chemistry, region and sort in ALL split libraries that hold different cells by design (NeuN+ libraries hold only neurons), so those halves will "change" by construction.
   - The "sorted" half also includes all of GSE327289.
   - Donor-level random subsets won't hold GSE263468's library types fixed.

**What to do, in this order:**

- **(a) Now, before any ALL subset result is read:** write into `methods.md`, with a timestamp, how the ALL library-flag halves will be judged.
  - The reviewer's suggestion: compare within cell class (for example, recompute the measures on the neurons both halves contain), or match the random subsets on library type. If neither can be done in time, declare the verdicts uninformative by construction.
  - Correct the "sorted" half's label.
- **(b)** Apply findings 1–6 to `report.md` and `methods.md`.
  - Restore arm H as primary. Report U beside it.
  - Restate verdicts with the reviewer's wording.
  - Add a cell-number adjustment for borderline cases, using the review's method, labelled post hoc.
  - Correct the batch facts.
- **(c)** If nuclei-matched subsets can run in the remaining time, say how long they would take. Don't start them without telling me.

Keep version 1 under `superseded/` and log each change. Put any disagreement in a reply section. Hand back with what changed, then carry on with the ALL pool.
