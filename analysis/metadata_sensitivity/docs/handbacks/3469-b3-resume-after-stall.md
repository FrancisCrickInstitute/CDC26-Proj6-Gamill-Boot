---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3469
received: 2026-11-13T14:05Z
agent_session: ses_e2b4218cbffeJYv2Gd7gMxGD2i
state: completed
description: B3 resume after stall
---
<subagent sessionID="ses_e2b4218cbffeJYv2Gd7gMxGD2i" state="completed" description="B3 resume after stall">
The astrocyte follow-up and the review's corrections are both done. `report.md` is now version 2 (local and NEMO copies match), with the astrocyte addendum, a reply to the review and a hand-back at the end. Version 1's report, methods, tables and figures are kept unchanged in `superseded/`.

**The three checks.** I used B1's flag tables throughout, so all three were already right:
- the condition comes from the custom team's `ad_path_stage`;
- GSE243292 is in the "other" chemistry level;
- GSE327289's Low and Intermediate tauopathy donors are excluded as non-AD dementia, leaving 16 AD and 7 controls.

B1 updated its flag tables at 13:18. The only change is that the six pooled GSE138852 libraries now have a sex. The corrected analysis uses that version.

**Astrocyte addendum.** The test was chosen after B1 saw the signal, so it is a confirmation in the same data, not an independent one. The teams' labels match B1's clusters exactly.
- In the six-study pool without GSE327289, with study as covariate, the GFAP-high share of a donor's astrocytes is higher in AD with both teams' clusters:
  - custom: +29 percentage points [+10, +48], p = 0.003;
  - fable5.1: +15 percentage points [+5, +25], p = 0.004.
- The log-ratio and quasi-binomial versions agree in direction (p 0.005 to 0.048). Including GSE327289, as B1 did, gives back B1's +23 and +13.
- No flag modifies it detectably, though the test could only detect large modifications.
- It is the only result that can't be tested in the seven-study pool: no team splits astrocytes this way there.
- I didn't test two alternative explanations: more white matter in the AD dissections, or annotation that could see the metadata.

**What changed in the conclusions**
1. **The main finding is firmer within these donors, but not shown to hold across studies.**
   - I now build the log-ratio only over the six classes present in every unit: glutamatergic, GABAergic, astrocyte, oligodendrocyte, OPC, microglia.
   - On that basis, lower GABAergic share in AD (−0.58 to −0.89 log2) and higher microglia share (+0.50 to +1.09) reach q < 0.05 with every labelling in both pools.
   - With study treated as random (Hartung–Knapp intervals over 4–5 studies), neither interval excludes 0.
   - Modelling GSE263468's region and chemistry mix shrinks the seven-study microglia effect to +0.37 to +0.43; with ClawBio's labels it is no longer significant.
2. **"No flag matters" now comes with its power, and two exceptions that don't hold up.**
   - The flag is now tested only within studies that hold every combination of flag level and condition.
   - These tests could only detect modifications of about 1.2–3 log2; the finding itself is 0.5–1.1.
   - Two results reach "matters", both with custom labels only. PMI for microglia rests on one control donor of GSE284141 (q = 0.62 without it). GSE138852's glutamatergic effect rests on 2–8 nuclei per library, and the other two labellings don't show it.
3. **The sorted-material conclusions are replaced.**
   - GSE327289 is now compared only on microglia relative to astrocytes. Its AD effect runs opposite to the unsorted studies (−1.3 to −1.9 log2 in five of six fits), and this can't be separated from GSE327289 being a different study.
   - Version 1's shifts for the classes GSE327289 doesn't contain are withdrawn as artefacts of the log-ratio.
   - Comparing NeuN+ with All-nuclei material within the same donor and region changes nothing.
   - Version 1's OPC "sign flip" came from five or six donors with only NeuN+ libraries, mostly controls, and from GSE327289's zero counts, not from sorting.
4. **Dependence on whose labels is smaller.** In the seven-study pool the three labellings agree. In the six-study pool, custom's two main effects are 0.2–0.35 log2 stronger; fable5.1 and ClawBio give the same effects.

**Where I disagreed with the review (reply section):**
- GSE303823 is recorded as prefrontal cortex, and my striatal statements were wrong where they touched this analysis; ClawBio has no ependymal label. But the deposit does hold a striatal-marker neuron population. It sits entirely in DLB/PDD donors (none in AD or control donors), so it doesn't affect the analysis.
- PMI in the seven-study pool does not "matter" when tested as a continuous variable within study, which the review itself recommended.
- I deleted the random-subset calibration for chemistry, region and sort rather than rebuilding it. That departs from the brief, on the review's advice.

On the two further points: bootstrap intervals are replaced by t intervals throughout, and with the Hartung–Knapp correction both random-effects intervals include 0, as stated above.

**Provisional:**
- the revised verdict rule was written after the review and after version 1's results were known, though before any corrected result;
- the 80% threshold for the six-class basis was set after looking at how often each class is zero;
- version 1's "13:10Z" timestamp for its rule was my own estimate and is wrong against the file times. The report says so.

**Not done:**
- sccomp and scCODA;
- an equivalence test;
- the authors' labels as a fourth labelling.

The new scripts (09–15) are logged; nothing was pushed to GitHub.

Files are in `analyses/metadata_sensitivity_composition/`:
- report.md
- methods.md
- actions_reasons_log.txt
- tables/corr_verdicts.tsv
- tables/astro_verdicts.tsv
- figures/
- superseded/
</subagent>
