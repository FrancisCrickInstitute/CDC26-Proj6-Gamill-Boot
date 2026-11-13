---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3657
received: 2026-11-13T14:09Z
agent_session: ses_e2af287dfffe06ABumOZGAlfWL
state: completed
description: BS: check B3 version 2
---
<subagent sessionID="ses_e2af287dfffe06ABumOZGAlfWL" state="completed" description="BS: check B3 version 2">
Both follow-ups are written, as addenda at the end of `B3_composition_review.md` and `B5_claims_review.md`.

## B3, version 2

**Verdict: sound.** Every finding of my review is fully addressed. Nothing remaining changes B3's conclusions.

**The new methods are sound.**
- **Six-class basis:** acceptable, because the 80% presence threshold was chosen on zero rates, not on results. It does make the headline firmer: microglia in ALL goes from q 0.07–0.10 to q ≤ 0.034. One gap: presence is not the same as enough nuclei. GSE138852's glutamatergic class passes with only 2–8 nuclei per library, and that is where the one surviving "matters" result sits. A minimum count per class would exclude it by rule.
- **Correct as built:** the within-study interaction (all four cells now required), continuous age and PMI centred within study, the Hartung–Knapp meta-analysis, the minimum-detectable-effect formula, and the leave-one-donor-out refits.
- **Leave-one-donor-out caveat:** it removes the PMI result (one control donor drives it). The GSE138852 glutamatergic result does survive it (largest q 0.09). B3 sets it aside because it holds with one team's labels only and rests on few nuclei, which is right, but "neither survives a check" overstates it.
- **log2(microglia/astrocyte) in GSE327289:** fine. Its size depends on whose labels are used (from −0.19 to −1.40 on the same donors).

**The astrocyte test is correctly built** (one value per donor, study as covariate, three scales). The word "confirmation" is wrong, though. The hypothesis was chosen after B1 saw the signal, and the clusters were drawn on the same nuclei. So it is a donor-level re-estimate showing the signal is not carried by a few donors; its p-values are not confirmatory.

**B3's three disagreements: I accept all three.**
- **Striatal neurons:** I was wrong. GSE303823 does hold medium-spiny-neuron-like nuclei, in 10 of its 12 DLB and PDD donors (up to 55% of a donor's nuclei) and in none of its AD or control donors.
- **PMI as a continuous variable in ALL:** this was my own recommendation.
- **Deleting the random-subset calibration:** this was one of the two options I offered, and B3 records it as a departure from the brief.

## B5, version 2

**Verdict: sound.** Its sensitivity results match my reruns. The flag section now says plainly that these claims and donors cannot answer the flag question.

**B5's corrections to my review are right:**
- **One nuclei floor:** apply the same floor to Grubman and Nguyen, so the 2-nucleus test is one sensitivity analysis across both. Its FDRs for MEF2C and NFKBIA (0.017 and 0.011) are more accurate than mine; at that floor only about 74 genes pass the filter.
- **Estrella shrinkage:** 20–44% is more accurate than my 30–45%.
- **Rodriguez-Rodriguez:** version 1 never blamed its gap on the unit of replication; my sentence was imprecise.
- **Age and PMI:** not splitting them within study is reasonable for consistency with B2–B4, and could not change the outcome.

## What still changes a conclusion

**Three of B5's ten reproduced claims carry a tissue confound.** This came from B3's striatal-neuron table and is not yet in B5's report. Chia's DLB and PDD donors (claims C03–C06; C04–C06 are counted as reproduced) contain striatal-like tissue, while their recorded region and all the controls are prefrontal cortex. A quick donor-level check (6 against 6 donors):
- **MSR1 in microglia:** the increase is not explained by it. Donors with little striatal content show the larger increase.
- **HSPA1A in oligodendrocytes:** the direction holds in donors with little striatal content (about 1.4 log2 above controls). Striatal-rich donors are about 1 log2 higher again, so the fold changes for C04 and C06 are probably inflated.

B5 should add striatal content as a covariate, or run a sensitivity analysis on the DLB and PDD donors with little of it, before counting C04–C06 as reproduced without qualification.

My check scripts are in `analyses/review/B3_checks/` and `analyses/review/B5_checks/`; the new one is `r_chia_msn.R`.
</subagent>
