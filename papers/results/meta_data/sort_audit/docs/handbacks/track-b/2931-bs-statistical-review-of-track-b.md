---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2931
received: 2026-11-13T13:43Z
agent_session: ses_e2af287dfffe06ABumOZGAlfWL
state: completed
description: BS statistical review of Track B
---
<subagent sessionID="ses_e2af287dfffe06ABumOZGAlfWL" state="completed" description="BS statistical review of Track B">
I've written both reviews, B3 and B5. I never started B1, so there is nothing to pass on from it. Everything I re-ran used B3's and B5's own intermediate files locally (no jobs on NEMO), and nothing in either analysis folder was changed.

## B3: cell-type composition

**Verdict: sound with corrections, two of them major.** The core result holds: in the unsorted data, AD donors have a lower share of GABAergic interneurons and a higher share of microglia. Its numbers reproduce exactly from B3's own tables. The propeller re-implementation gives the same results as speckle's own two functions, taken from GitHub. The sorted-material section and the headline "no metadata flag matters" are not supported as written.

Findings that change a conclusion:

1. **The sort-related effects for cell types the sort removes are artefacts.** GSE327289's vascular-selected nuclei contain essentially no neurons, oligodendrocytes or OPCs. AD samples there also have about 530 nuclei against about 1,200 in controls. The log-ratio method turns those zeros plus the depth difference into a fake "AD effect" of about +0.54 log2 for every absent class. That explains B3's GABAergic shift (+0.49 to +0.70), its glutamatergic and OPC shifts, and its "sort × condition GABAergic interaction, q ≤ 0.012". About half of the microglia shift is the same artefact.
2. **The NeuN+ result is attributed to the wrong data.** B3's "within-donor" sort test in ALL also mixes in GSE327289. Adding each donor's NeuN+ libraries changes the OPC effect by 0.01. The OPC sign flip comes from 5–6 NeuN+-only donors (mostly controls) and from GSE327289. A correctly paired comparison (same donor, same brain region) finds no difference for any cell type (q ≥ 0.39).
3. **The flag × condition interaction mixes in differences between studies.** Fitted within study only, the post-mortem interval crosses B3's own "matters" rule:
   - for microglia, with all three teams' labels;
   - for oligodendrocytes, with the custom labels.

   This rests on GSE263468 alone, and there post-mortem interval is confounded with chemistry among the controls. It fails a correction across all flags, removing a single donor pushes its q to 0.045–0.10, and it does not hold with post-mortem interval as a continuous variable. So it is a fragile, unresolved candidate, but the null headline depends on the model.
4. **The design can only detect a flag that reverses the effect.** The smallest detectable interaction is about 1.4–2.5 log2 (the effects themselves are about 0.6). The random-subset check is invalid for flags that split a donor's own libraries (it fires in 40% of tests), and for the leave-one-study-out flag it repeats the interaction test (correlation 0.97).
5. **Several "interval excludes 0" claims don't hold.** B3's bootstrap intervals are 13–40% too narrow. With proper intervals:
   - the labelling differences shrink;
   - the microglia increase is not established under a random-effects meta-analysis.

There are also factual errors: GSE303823 is prefrontal cortex, not striatal tissue. ClawBio's labels contain no ependymal cells, so its ependymal "effect" is an artefact. And the rule was not shown to be fixed in advance: B3's scratch files show the results were on disk before the 13:10 log entry that says the rule came first.

## B5: the 59 published claims

**Verdict: sound with corrections.** The code is right: all 41 full-data fits and the random-subset statistic reproduce exactly, and the within-donor model is correctly specified. No claim was placed on the wrong cells or comparison. But "9 reproduced" depends on the test and threshold chosen, and the flag conclusion has no evidential content.

Findings that change a conclusion:

1. **The count of reproduced claims depends on the threshold and test.**
   - Six of the nine pass only at an uncorrected threshold, not five: Rodriguez-Rodriguez's RELN claim too.
   - B5 holds the other 35 claims to a genome-wide threshold, which is the wrong question for a named gene.
   - With one replication rule for all 41 (the gene's own one-sided p, corrected across the claims), 36 pass.
   - The Rodriguez-Rodriguez paper's own method (DESeq2, also donor-level) reproduces all 11 of its claims on B5's data, matching the paper's adjusted p-values. B5's edgeR test is what turns seven into "direction only".
   - Adding sex, as the Chia paper did, removes Chia C02 (HSPA1A in oligodendrocytes, AD): P goes from 0.037 to 0.26.
2. **The Estrella claims are confounded with a batch.** Five of its seven controls carry a second library from another sub-study, summed in; no AD donor has one. Within those same controls, that batch moves 12 of 14 claim genes by 0.7–1.3 log2. Using one batch shrinks the ribosomal, HLA-B and CLDN5 effects by 30–45%; the heat-shock effects hold. These claims supply 56 of the 62 assessable halves.
3. **Five "untestable" verdicts can be avoided.**
   - **Grubman C11 and C12.** The paper's own sentences ("C3 upregulated in AD astrocytes"; "APOE downregulated in AD OPC") support testing them in the broad class: FDR 0.030 and 0.046.
   - **Grubman C01–C03 (endothelial cells).** They become testable with a lower nuclei floor, though the result is fragile.
   - **Farrell C01–C02 (endothelial cells, pericytes).** Probably testable using the registry's own label column; I did not rerun these.
4. **"No claim depends on a flag beyond donor loss" is empty.** None of the reproduced claims has a half with enough donors to test. Random subsets keep the claimed direction 88–100% of the time, so "direction is stable" is uninformative. The interaction tests can only detect differences of about 4 log2.

Everything is in `cdc26-sort-audit/analyses/review/`:
- `B3_composition_review.md`
- `B5_claims_review.md`
- `B3_checks/` and `B5_checks/`, with the scripts I ran and a README in each
</subagent>
