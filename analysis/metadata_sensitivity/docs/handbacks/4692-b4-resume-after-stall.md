---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4692
received: 2026-11-13T16:06Z
agent_session: ses_e2b377c25ffeiJaJBk3QSq3XDf
state: completed
description: B4 resume after stall
---
<subagent sessionID="ses_e2b377c25ffeiJaJBk3QSq3XDf" state="completed" description="B4 resume after stall">
I've done (a) and (b), and estimated (c) without starting it. The excGSE263468 results are now final at 100 random subsets per half: every testable half holds in arm H. The ALL pool is still running.

**(a) ALL library-flag halves.** I wrote `methods.md` section 1.8 at about 15:05 UTC by the NEMO clock, before reading any ALL subset result; I had only counted finished runs.
- **Old draws:** the draws within study × condition for chemistry, region and sort are declared uninformative by construction. They are kept as description only, cut at 20 per half.
- **Replacement null:** 50 draws per half, stratified by library type (within study × condition × the other two library attributes), plus 5 seeded reruns of each half.
- **Within neurons:** every run also gets the measures on exactly 5,000 neurons, picked with the team's `cell_class`. Sort is judged within neurons; chemistry and region on the whole structure.
- **Label:** the "sorted" half is now "GSE263468 NeuN+ libraries + all of GSE327289 (NeuN−/OLIG2−)".
- **Running:** this is coded and running (jobs 63974953, 63976466), about 255 of 330 runs done. If it can't finish by 18:00 UTC, the verdicts stay uninformative, as declared.

**(b) Review findings 1–6.** Version 1 of the report, methods and tables is in `superseded/`; each change is logged and listed in report section 9.
- **Verdicts:** arm H is the only primary arm, with U reported beside it. The instruction to read U for age and APOE is withdrawn. "Holds" now reads as "no detectable change in the overall partition or in neighbourhoods", and the report says AMI can't see a single population being lost.
- **age < 72 y:** reported as not a result. At R = 100 it holds in arm H (p 0.040) but is unresolved: its confidence interval straddles 0.025. In arm U it crosses the line by the rule (p 0.020, one draw below). The tauopathy reading is withdrawn.
- **Intervals:** each p now has a Clopper–Pearson interval. Unresolved in arm H: age ≥ 72 y, age < 72 y, pmi ≥ 26.5 h. In arm U the female half is unresolved too.
- **Cell-number adjustment (post hoc):** `07_null_covariates.py`, adapted from the reviewer's checks c2/c2b, gives each half's percentile after adjusting for nuclei, effective donors, study shares and class mix. Age ≥ 72 y is re-read as a cell-number effect. The ε4-carrier half drops to the 3rd–5th percentile on kNN after adjustment, still above the threshold.
- **Batch facts:** corrected to 12 libraries from 7 control donors, with AD and controls in the same batch.
- **Per-cluster screen:** read against about 3.9 expected flags per arm. Arm H has 4, which is chance. Arm U has 10, above chance and partly count artefacts. The Sst merge is a seed event.
- **Sex:** fable5.1 is the clean result. In the custom object the female half's neighbourhood preservation is consistently low but below the threshold.
- **Seed ceiling (now final):** custom arm H gives AMI 0.886 between full-data seeds, and 3–6 of the 40 reference clusters dissolve between seeds.
- **New finding:** leaving out GSE138852 or GSE327289 enlarges the gene set the protocol picks variable genes from (9.6k to 16–26k genes). That explains most of the neighbourhood loss in the halves that are not separable from study. The testable halves are unaffected.
- **Reply to the review:** no substantive disagreement; two notes are in report section 9.

**(c) Nuclei-matched subsets.** About 30 minutes to code. Then about 45 minutes for excGSE263468 with four 16-CPU jobs (90 with two), plus about 25 minutes for the donor-level ALL halves. Slots free up when ALL ends, so results could exist around 18:15–18:45 UTC. Not started.

**Still to do:**
- **When ALL ends:** ALL is now expected around 16:40 UTC, earlier than your 17:30 estimate, because I added two helper jobs. After all four ALL jobs end, I need to run `05_aggregate_all.sh ALL_custom` once more, which also runs the new covariate script; the forward jobs' built-in aggregation doesn't include it. Then copy `tables/ALL_custom/` here and update the report. Please resume me for that.
- **Columns:** `headline.tsv` gains `*_tail_ci` and `cp_label_H/U`. New files: `headline_libmatch.tsv` (ALL only), `null_covariates.tsv`, `adjusted_percentiles.tsv`, `run_covariates.tsv`. `reference_clusters.tsv` already had `top_donor_frac`.
- **B1's NEMO `work/` folder:** I no longer need it.
</subagent>
