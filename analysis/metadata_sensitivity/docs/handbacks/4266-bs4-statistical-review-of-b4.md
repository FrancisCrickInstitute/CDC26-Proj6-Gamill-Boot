---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4266
received: 2026-11-13T15:03Z
agent_session: ses_e2aa80c12ffeX4uWykMjgqPVKT
state: completed
description: BS4 statistical review of B4
---
<subagent sessionID="ses_e2aa80c12ffeX4uWykMjgqPVKT" state="completed" description="BS4 statistical review of B4">
I've written the review. My verdict is **sound with corrections**: B4's design and code are correct and every "holds" verdict stands. The one "changes" (age < 72 y) is not a real result, and what "holds" can claim is narrower than the report says.

**What I ran:**
- **Recomputed the headline.** I copied B4's per-run results read-only at 14:58 UTC, when each half had 85–99 of its random comparison subsets done (the report had 51–61). Restricted to B4's interim runs, my numbers match B4's table exactly.
- **Reran three halves on NEMO.** One small job of my own (63974315, `ncpu`, 6 min) ran the female, age < 72 y and age ≥ 72 y halves with six new seeds each, using B4's own code. It wrote only to `results/sort_audit/analyses/review/b4/`; B4's folders and jobs were not touched.

**Findings that change a conclusion:**

1. **The age < 72 y "changes" is not a result.** I verified each point:
   - **It flips as subsets finish.** The cut-off allows no subset as low as the half below 79 subsets and one from 79 onwards, so the label moves:

     | Subsets done | Arm H (Harmony) | Arm U (no integration) |
     |---|---|---|
     | 52 (B4's interim) | changes | holds |
     | 64 | holds | holds |
     | 85 | holds | changes (about 72% chance it still says so at 100) |

   - **The half's single run was a low draw.** Six reruns of the same half put its AMI at the 2nd–46th percentile of the comparison subsets (median 12th).
   - **Tauopathy subtype does not explain it.** B4's counts are right (10 of 24 younger tauopathy donors are CBD or PiD, against 5 of 24 older). But random draws would give 10 or more with probability 0.11, and among the comparison subsets the CBD/PiD count does not predict AMI.
   - **Corrected reading:** holds, with a small, consistent AMI shortfall in arm H, cause unknown.

2. **"Holds" means less than it sounds.**
   - **AMI is mostly seed noise.** The spread of AMI across the comparison subsets is almost all seed-to-seed noise from a single run (the half's own seed spread is 0.6–1.07 times it). kNN preservation is the informative measure.
   - **AMI cannot see one population.** Merging any single reference cluster into a neighbour moves AMI by at most 1.7 standard deviations of that spread; Sst moves it by 0.4.
   - **The headline should say** "no detectable change in the overall partition or neighbourhoods".

3. **The comparison subsets match donors, not nuclei or cell mix, and the halves sit at the extremes of both.** The age ≥ 72 y neighbourhood "borderline" comes from cell numbers: the half ran on more cells than 95 of 99 subsets, and kNN preservation falls as cells increase. Among comparable subsets it is at the 17th percentile. Borderline percentiles move by up to about 20 points in either direction after adjustment. The fix is to match nuclei per study and condition in each subset.

4. **Reading arm U for age and APOE has no basis.** Harmony on batch does not remove differences within one condition, which is all these tests compare. Arm H was the pre-set primary arm, and the switch to U came after H's result. Two batch facts are also wrong: the "12 controls" are 12 libraries from 7 donors, and AD and controls share a batch.

5. **The per-cluster screen.** I estimated the number of chance flags from the comparison subsets themselves: about 3.9 per arm, not "up to about 8".
   - **Arm H:** 4 flagged, which is chance, as B4 says.
   - **Arm U:** 10 flagged, not chance as B4 says. Several compare a half holding few of a cluster's cells with subsets holding many.
   - **The female-half Sst merge** recurs in only 1 of 6 reruns in H and 0 of 6 in U.

6. **Sex holds**, but in the custom team's object the female half's neighbourhoods were low in all seven runs (1st–9th percentile), partly because a few large donors dominate it. The fable5.1 object does not show this.

**Suspected only (the ALL pool was still running):**
- **Library-level flags will "change" by construction.** Chemistry, region and sort in ALL split libraries that hold different cells by design (NeuN+ libraries hold only neurons), so that verdict would carry no information.
- **The sorted half is mislabelled.** It also includes all of GSE327289.
- **Donor-level comparison subsets won't hold GSE263468's mix fixed.** They will not keep its library types, regions or chemistries constant.

**Provisional:** all numbers are from the 14:58 snapshot, and B4's final verdicts at 100 subsets may differ slightly. I did not review the custom seed ceiling, the ALL pool, B4's counts extraction or the UMAPs.

Files are in `analyses/review/`:
- B4_clustering_review.md
- B4_checks/ (scripts, outputs and a README)
</subagent>
