# Statistical review of B3: sensitivity of cell-type composition to metadata

Reviewer: an agent that wrote none of Track B's analyses, for Mrinal Joshi. 2026-11-13. Material reviewed: `analyses/metadata_sensitivity_composition/` (report, methods, log, scripts 01–08, tables, the brief `2095`), the tables on NEMO (identical to the local copies by md5 for `verdicts`, `limma_results`, `calibration`, `effects` and `sort_contrast`), and B1's flag tables that B3 used. The reviewer's re-analyses are in `B3_checks/`. They read copies of B3's `work/units.tsv.gz`, `work/counts_sample.tsv.gz`, B1's `donor_flags.tsv` and `library_flags.tsv`, and B3's tables. All of them ran locally with limma 3.68.5, the same version B3 used. No NEMO jobs were needed.

## Verdict

**Sound with corrections, and two of the corrections are major.** The primary computation is correct: lower GABAergic and higher microglial share in AD in the unsorted data, study as covariate, the propeller cross-check.
**The sorted-material section and the headline "no flag matters" are not supported as written.** The sort shifts for classes the sort excludes are artefacts of the log-ratio method, not biology. The NeuN+ result is attributed to the wrong data. The interaction test is not a within-study test, so the null verdicts are model-dependent for PMI. Every null verdict is at a power that could only detect a flag that reverses the effect.

## What was checked, and how

| Check | Method | Result |
|---|---|---|
| Log-ratio (CLR) limma fits | Refitted every full-data fit from `units.tsv.gz` | Identical to `limma_results.tsv` (max difference 1e-15) |
| Step 5's OLS effects against limma's coefficients | Joined `effects.tsv` and `limma_results.tsv`, 1,470 rows | Identical (max difference 7e-15) |
| propeller re-implementation | Sourced speckle's own `getTransformedProps` and `propeller.ttest` from GitHub (`phipsonlab/speckle`, main, commit 3fe9cf4), expanded the counts to one entry per nucleus, ran speckle's cell-means design with a contrast | t, p and FDR identical to B3's `propeller_logit` rows (max difference 2e-14) for four labelling × pool fits. The re-implementation is faithful: same logit with 0.5 offset over (total + 0.5K), `eBayes(robust=TRUE, trend=FALSE)`, BH across classes. Treatment coding of condition with study instead of speckle's `~0+group+covariates` with a contrast gives the same test |
| Verdicts follow the stated rule | Recomputed from the columns of `verdicts.tsv` | 750 of 750 match |
| Calibration p formula | Read `05_calibrate.py` | (1 + #{random ≥ observed}) / (R′ + 1), where R′ is the number of estimable draws. R′ falls to 417 to 1,000 in some halves (`n_random`). Draws without both conditions inside a study are dropped, which conditions the null on balance. Affects only halves the verdict does not use |
| Not re-checked | | Steps 1–2 (obs extraction, barcode join, label-to-class table) were read but not rerun. B1's flags were taken as published |

## Findings, ordered by how much they change the conclusions

### 1. The sorted-material results are mostly artefacts or misattributed (report "In short" bullet 4; section 2; Table 1a note; Table 1b sort rows)

**1a. GSE327289 lacks five of the ten classes, and the log-ratio turns that absence plus a depth difference into "effects".** *Verified by rerun* (`p3_checks.py` §3).

- **What the data hold.** In GSE327289's NeuN−/OLIG2− units, glutamatergic, OPC, oligodendrocyte and ependymal counts are zero in 83–100% of units, and GABAergic in 43–100%. ClawBio has zeros in all of them.
- **The depth difference.** AD units have a median of about 530 classed nuclei, controls about 1,200.
- **What CLR does with that.** For a class with zero counts, the CLR value is log(0.5) minus the unit's geometric mean. Its "AD effect" is therefore minus the change in the geometric mean, whatever the class. That value is +0.54 log2. With ClawBio labels, GSE327289's AD effect is exactly +0.54 for glutamatergic, GABAergic, oligodendrocyte, OPC and ependymal alike. With custom labels it is +0.33, +0.84, +0.30, +0.56 and +0.90.
- **What that does to the report's numbers.** Pooling this study with the unsorted studies explains:
  - the shifts in Table 2 (exc) for glutamatergic (+0.30 to +0.40), GABAergic (+0.49 to +0.70), OPC (+0.25 to +0.34) and ependymal (+0.18 to +0.36);
  - the "sort × condition interaction, GABAergic −1.3 to −1.9, q 0.004–0.012" under Table 1a.

  None of these is information about GABAergic neurons or OPCs. The sorted fraction contains none.
- **Microglia, which is present.** GSE327289's microglial effect (−1.18 to −1.33) is about −0.7 log2 relative to the classes actually present (ClawBio: the microglial count falls 1.79 log2 against a mean fall of 1.08 for the five present classes). The rest is the same geometric-mean term. So the "microglia shift −0.72 to −0.80" overstates what this study contributes, and the figure that remains is a property of one gated fraction.

**Fix.**

- Drop structurally absent classes from the log-ratio basis per study, or treat them as missing, not zero.
- Report GSE327289 only for the classes it can contain (astrocyte, microglia, endothelial, mural, T cell).
- Remove the GABAergic, glutamatergic, OPC, oligodendrocyte and ependymal rows of the exc sort contrast and of its interaction note.

**1b. The ALL "within-donor NeuN+ test" is not within-donor, and the OPC sign flip is not caused by the NeuN+ fraction.** *Verified* (`p3_checks.py` §2; `r1_reproduce.R` §3).

- **What ALL with sorted material actually adds.** It adds GSE327289, and 5–6 GSE263468 donors that have only NeuN+ libraries (5 of them controls). It does not add only GSE263468's NeuN+ libraries.
- **B3's sort interaction mixes the two kinds of sort.** Its design, `study + lvl + condition + condition:lvl`, pools NeuN+ material with GSE327289's vascular selection into one "sorted" level.
- **The ALL shift, decomposed** (custom labels; fable5.1 and ClawBio agree):

| Step | OPC effect (log2) |
|---|---|
| Primary | −0.22 |
| Add each donor's NeuN+ libraries to the donors already in the primary data | −0.21 (no class moves by more than 0.14) |
| Add the 5 NeuN+-only donors | +0.04 |
| Add GSE327289 | +0.18 |

So the "sign flip of the OPC effect from including the NeuN+ fraction" comes from:
  - a few control donors who contribute almost pure neuronal composition to GSE263468's control mean;
  - GSE327289's zero OPC counts.

  Within-donor sorting does none of it. The report's sentence "In ALL, the NeuN+ fraction of GSE263468 is compared within donors, which is the cleaner test" is wrong for both the shift and the interaction.

**1c. The correct paired analysis is null.** *Verified* (`p3_checks.py` §1; `r1_reproduce.R` model D).

- **The analysis.** GSE263468 only. NeuN+ minus All-nuclei CLR within donor × region, averaged per donor, AD against control: 17 AD and 12 control donors, 50 donor-region pairs. Also paired additionally on chemistry: 57 pairs.
- **Result for the ten classes.** No class has a different AD effect in the two fractions, in any labelling (BH q ≥ 0.39).
- **The quantity a NeuN sort is meant to preserve, log2(glutamatergic/GABAergic).** Its AD effect is +0.42 to +0.48 in NeuN+ against +0.26 to +0.32 in All-nuclei material: a difference of +0.14 to +0.17, p 0.12 to 0.20.
- **Region mismatch.** In 4 of 30 donors with both fractions (3 controls, 1 AD), the fractions came from different regions. B3's units sum over regions, so they are not region-paired.
- **What this means for the report.** The report's conclusion for ALL ("the interaction is not significant") survives, but for this reason, not for the one given.

**1d. The "NeuN+ half departs from the full data" calibration hits are artefacts of construction.** *Verified by reading the code and the tables.*

- **What is compared with what.** `matched_random` draws whole-donor units of the full (summed) data. The library-level halves (sort, region, chemistry) are partial-donor units, made of different material from the same donors.
- **Why that produces hits.** Matching on study × condition reproduces nearly the same donors. The null spread is therefore close to zero, and any difference in material is "significant".
- **How often it fires.** Across assessable, separable library-level tests, at least one half has calibration p < 0.05 in **40%** of tests, against 9% for donor-level flags (`p3_checks.py` §5).
- **Mislabelling.** The "NeuN+ half" also contains GSE327289.
- **Fix.** Delete the calibration result for library-level flags, or redraw the random subsets as random library-level splits within donor.

### 2. The interaction is not a within-study test, so "no flag matters" is model-dependent (Table 1; methods "Interaction")

*Verified by rerun* (`r1_reproduce.R` §3, `r2_pmi.R`, `r5_pmi_chem.R`; `B3_checks/out_interactions.tsv`).

**The model.** `~ study + lvl + condition + condition:lvl` assumes one AD effect and one flag effect common to every study. The interaction is then estimated partly from between-study contrasts. For example:

- for sex, GSE243292 is all male;
- for chemistry, GSE138852 and GSE243292 sit at "other" and GSE284141 and GSE303823 at v3;
- for region, GSE138852 sits at "other" and GSE243292, GSE284141 and GSE303823 at frontal;
- for PMI, GSE284141 has no low-PMI controls.

Between-study heterogeneity of the AD effect is real (the report's own I² reaches 69% for microglia), and it leaks into the interaction.

**The separability check does not match this.** It counts within-study units, and it accepts a study that holds both levels and both conditions without requiring all four level × condition cells. GSE284141 is counted for PMI, and GSE243292 for APOE4, although neither informs the interaction.

**Refitted within study.** The model `~ study + study:condition + study:lvl + condition:lvl`, on studies with all four cells, gives:

- **Sex, APOE4, chemistry, region, sort.** Still nothing at q < 0.05 in any labelling.
- **PMI (ALL).**

| Model | Oligodendrocyte interaction (log2) | q | Microglia interaction (log2) | q |
|---|---|---|---|---|
| B3's model | −1.8 to −1.9 | 0.09–0.14 | −1.1 to −1.2 | 0.16–0.32 |
| Within-study model, all three labellings | −2.6 to −2.8 | 0.011–0.018 | −1.8 to −2.0 | 0.018–0.040 |

  The PMI interaction comes entirely from GSE263468: 7/10 AD and 6/6 controls, high/low PMI.
- **Applied to B3's own rule**, with the halves' calibration p (microglia low-PMI half p = 0.004–0.007; oligodendrocyte p = 0.046 for custom labels), the within-study fit makes **PMI "matter" for microglia with all three labellings, and for oligodendrocyte with custom labels**.

**The PMI signal is fragile.**

- It does not survive BH across the 60 flag × class tests of the ALL pool (q 0.07 to 0.24).
- Leaving one donor out pushes q up to 0.045 to 0.10.
- A continuous log(PMI) × condition term, centred within study, is not significant (q 0.21 to 0.43).
- In GSE263468, high-PMI controls are mostly Drop-seq and low-PMI controls mostly 10x. Modelling library groups with region and chemistry terms gives −1.0 to −1.3 log2, q 0.21 to 0.35.

**How to report it.** As an unresolved, chemistry-confounded candidate. Not as "does not matter detectably", and not as "matters".

**Fix.**

- Use the within-study interaction as the test.
- Require all four cells per study in the separability check.
- Model age and PMI as continuous variables centred within study, not as pool-wide median splits. Those splits leave age not assessable (15 AD / 2 control donors in the upper half) and halves unbalanced.

### 3. The verdict rule: coherent, but its two criteria largely test the same hypothesis, and one of them is broken for half the flags (report §1, methods "Verdict rules")

*Partly verified* (`p3_checks.py` §5); partly reasoning.

**Donor-level flags.** Random subsets matched on donors per study × condition amount to a within-stratum permutation of the flag. The statistic |half − full| is roughly proportional to |half₁ − half₂|. The calibration is therefore a permutation test of the same null as the interaction (Spearman ρ between the two p-values 0.41).

**Study flag.** Leaving out a study and testing condition × (in study) are the same comparison (ρ = 0.97).

**Library-level flags.** The calibration is invalid (finding 1d).

**What the conjunction amounts to.** Requiring both criteria is therefore mostly the interaction q alone, plus noise. It is not wrong. It is conservative, and it adds no independent protection. "At least one of two halves" roughly doubles the per-test rate of the calibration criterion. The halves are complementary, so their p-values are strongly dependent.

**Multiplicity.**

- **What was corrected.** BH across the ten classes within each flag only.
- **What was not.** Per labelling there are about 14 assessable, separable flag families (4 in exc, 10 in ALL). Under the global null, the chance that at least one family shows q < 0.05 is roughly 1 − 0.95¹⁴ ≈ 50%.
- **What it means here.** Because every verdict is null, the uncorrected multiplicity did not produce false positives. It does matter for any "matters" verdict produced by the corrected model in finding 2.
- **Fix.** Report pool-wide BH as well.

**Pre-specification.**

- **What the log claims.** That the rule was "written down BEFORE reading any interaction test or calibration result" at 13:10Z.
- **What the timestamps show** (B3's scratch files in the shared temp folder):
  - the complete calibration and limma tables were copied locally at 13:05:42–44;
  - `06_assemble.py`, which encodes the rule, was last modified at 13:07;
  - verdicts were computed from it locally at 13:07:25, and on NEMO at 13:08;
  - a script printing verdict counts and "matters" rows was written at 13:06:00.
- **What can be concluded.** The rule may well have been fixed in code before the results were looked at. The log does not show that, and its order is not the order of the files. The separability rule was also changed after a code-test run at 13:02, when the interaction results of 13:01 existed.
- **Fix.** State this plainly in the report.

### 4. The design cannot detect anything smaller than a reversal of the effect (missing from the report)

*Computed from B3's own interaction standard errors* (`r4_region_mde.R` (b)).

**Minimum detectable interaction**, 80% power, custom labels, log2, median over classes:

| Flag (pool) | α = 0.05 (one class tested alone) | α = 0.005 (the BH threshold for one true effect among ten) |
|---|---|---|
| sex (ALL) | 1.4 | 1.9 |
| sex (exc) | 1.8 | 2.4 |
| chemistry (ALL) | 1.4 | 1.8 |
| region (ALL) | 1.4 | 1.8 |
| PMI (ALL) | 1.6 | 2.1 |
| APOE4 (ALL) | 2.0 | 2.6 |
| sort (ALL) | 0.8 | 1.1 |
| study left out | 1.4–2.5 | 1.9–3.2 |

**Against the findings themselves.** For the two classes that carry the finding, the minimum detectable interaction at α = 0.005 is:

- GABAergic: 1.5 (sex), 1.7 (PMI), 2.2 (APOE4) log2;
- microglia: 1.8 (sex), 2.2 (PMI), 2.9 (APOE4) log2.

The full-data effects are −0.63 (GABAergic) and +0.59 (microglia). A flag would therefore have to turn the effect around (for example +1.5 in one half and −0.3 in the other) to be detected. The calibration criterion lowers power further.

**What "does not matter detectably" means here.** "Does not reverse the AD effect by more than about 1.5 to 2 log2." Section 5 of the report says power is low, but the headline does not.

**Fix.**

- Report each interaction with its confidence interval, and the minimum detectable size per flag.
- Phrase the headline accordingly.
- If a claim of no effect is wanted, declare an equivalence margin and test against it.

### 5. Rare and absent classes are measured mostly as sequencing depth (Tables 1–3, Figure 1)

*Verified* (`p3_checks.py` §3; tables).

**What the analysed AD/control units hold.**

- **Ependymal.** ClawBio never labels ependymal cells: zero in 100% of its units. The custom and fable5.1 labellings hold about 37 ependymal nuclei in total across the 79 ALL units, with no more than 15 in any one study.
- **T cells.** 75–90% come from GSE284141.
- **Endothelial and mural.** Zero in 15–28% of ALL units.

**Why that matters.** For such classes the CLR value is mostly log(0.5) minus the geometric mean, a function of depth. AD/control depth differs within studies, for example GSE263468 (median 2,380 against 3,030 nuclei) and GSE303823 (8,290 against 5,660). This also shifts the present classes slightly, by a share of the depth difference equal to the share of zero classes.

**What to change.**

- ClawBio's ependymal "effects" (and its +0.18 [+0.03, +0.35] "bold" sort shift) are an identity, not a measurement.
- The report's T cell, ependymal and vascular rows should not be read as composition.
- The rare-class labelling differences in section 3 ("T cells is the class that differs most") are partly depth.

**Fact errors in the same place.** GSE303823 is **prefrontal cortex** (its GEO background on NEMO and the harmonised `region`). It is not "striatal and ventricular tissue", and nothing supports "GSE303823's striatal neurons". In the analysed units GSE303823 contributes 2–4 ependymal nuclei. Its 1,100-odd ependymal nuclei are in donors outside the AD/control contrast.

**Fix.**

- Build the log-ratio over classes present in every analysed unit of a labelling, or use a count model with zero handling.
- Report rare classes descriptively.
- Correct the tissue statements.

### 6. GSE263468's unit sums libraries from different regions and chemistries, unbalanced by condition (§4.1, primary ALL analysis)

*Verified* (`p3_checks.py` §6, `r4_region_mde.R` (a)).

**The imbalance.** Controls' All-nuclei material is 70% prefrontal (BA9) and 14% V1. AD material is 52% and 29%. 10x v2 makes up 18% of control nuclei and 2% of AD nuclei.

**What modelling it does.** Fitting GSE263468 at donor × region × chemistry level, with region and chemistry terms and donor as a block, moves its AD effects by up to about 0.5 log2. For example:

| Labelling | Class | Donor-summed | With region and chemistry terms |
|---|---|---|---|
| custom | microglia | +0.39 | +0.09 |
| custom | endothelial | −0.48 | −0.15 |
| fable5.1 | astrocyte | +0.40 | +0.21 |

None of these is significant either way. GSE263468 supplies 29 of the 79 ALL units, and the only within-study variation for every "separable" flag in ALL.

**Fix.** Model library groups with region and chemistry, or at least report the sensitivity.

**A related confound.** In GSE263468, age is nearly collinear with condition: 15 of 17 AD donors are above the pool median, and 10 of 12 controls below it. Every ALL interaction is identified there. Any flag × condition interaction in ALL is therefore also a flag × age interaction, in a Braak-defined contrast whose "controls" include PART cases.

### 7. Intervals are too narrow, so several "interval excludes 0" statements do not hold (Tables 1–3, section 3, section 4.2)

*Verified* (`p3_checks.py` §4; labelling and meta-analysis checks).

**The bootstrap.**

- **Why it is too narrow.** It resamples units within study × condition strata of 2 to 4 units. That underestimates the variance by (n − 1)/n per stratum.
- **How much.** Its 95% intervals are, at the median, 0.78 (exc) and 0.87 (ALL) of the width of limma's t intervals. For single-study halves the ratio is 0.61 to 0.68 (GSE138852, GSE243292, GSE284141).
- **What survives with t intervals.**
  - Labelling differences: custom against fable5.1 in exc goes from 5 classes excluding 0 to 1 (GABAergic only; microglia +0.24 no longer excludes 0); ClawBio against fable5.1 in ALL goes from 3 to 0. ClawBio against custom is unchanged (4 and 4).
  - The full-data intervals that exclude 0 while q ≈ 0.3–0.5: exc glutamatergic, custom −0.47 [−0.91, −0.04], q = 0.42; ClawBio endothelial +0.52 [+0.14, +0.92], q = 0.29.

**The meta-analysis.** DerSimonian–Laird with normal intervals, on k = 4–5 studies, is too narrow. With Hartung–Knapp–Sidik–Jonkman intervals:

- the microglia random-effects interval includes 0 in all six labelling × pool fits;
- GABAergic excludes 0 only with custom labels.

So "a random-effects meta-analysis gives the same picture" holds for the point estimates only. The microglia increase is heterogeneous across studies and not established when study is treated as random. That is consistent with its CLR q of 0.07 to 0.10 in ALL.

**Fix.**

- Use t intervals, or a bootstrap at the study-and-donor level with a small-sample correction.
- Use HKSJ for the meta-analysis.
- Re-derive the "CI excludes 0" statements.

### 8. Reporting details that mislead

*Verified against the tables.*

- **Sign convention.** The interaction column's sign changes between flags without a note. For sex, chemistry, region, APOE4, age and PMI it is half 2 − half 1. For sort and study it is half 1 − half 2: unsorted − sorted, without − only. The reason is that the coefficient is "second level alphabetically minus first".
- **Proportion.** "Shrinks the GABAergic effect by two-thirds or more": ClawBio is 64%. Moot after finding 1a.
- **Range.** "The ten effects correlate at r = 0.88 to 0.99" holds for sorted-excluded data. With sorted material r goes down to 0.82.
- **Label.** "The NeuN+ half" in Table 1b's sort rows is NeuN+ plus GSE327289 (finding 1d).
- **Labels shared across labellings.** Three labellings sharing donors are not replications. The report says so once, but "(all three)" in the verdict column reads as robustness.

## Questions asked, answered briefly

1. **Does each computation do what the methods say?**
   - Yes for the CLR regression, the propeller re-implementation (verified against speckle's own functions), OLS = limma, the bootstrap mechanics and the verdict code.
   - No in four places:
     - the interaction is not a within-study test (finding 2);
     - the separability check does not require all four cells (finding 2);
     - the calibration for library-level flags compares different material (1d);
     - the "within-donor" sort comparison is not within donor (1b).
   - The meta-analysis is computed as described, but its intervals are too narrow (7).
2. **Is the verdict rule sound?**
   - Coherent but largely redundant (3).
   - Its pre-specification is not demonstrable from the files (3).
   - Multiplicity is controlled only within ten classes (3).
   - Detectable interactions are 1.4–2.5 log2 at α = 0.05 and 1.8–3.2 at the BH threshold (sort: 0.8 and 1.1), larger than the effects being tested (4).
3. **Confounding and design.**
   - What changes a conclusion:
     - study-line flags leaking into the interaction (2);
     - library-level region and chemistry imbalance in GSE263468 (6);
     - age collinear with condition in GSE263468 (6);
     - structural zeros (1a, 5).
   - What does not:
     - Sex inference for GSE243292 and GSE287652: 100% nuclear agreement. GSE287652 is control-only and GSE243292 all male, so neither informs the within-study sex interaction.
     - Class merges (PVM into microglia, NK into T, mural and fibroblast together).
4. **The sorted-material result.**
   - It is not modelled as a paired within-donor and within-region comparison.
   - When it is (1c), there is no difference.
   - The largest reported effects are artefacts (1a) or misattributed (1b).
5. **Overstatements.**
   - "No metadata flag matters detectably" without power (4) and despite model-dependence (2).
   - The sort section (1).
   - Narrow intervals (7).
   - Tissue facts (5).

## What would change in the report

| Statement | Change |
|---|---|
| "No metadata flag matters detectably…" | No flag passes under B3's model. Under a within-study interaction, PMI crosses the rule for microglia (all three labellings) and oligodendrocyte (custom), driven by GSE263468 and confounded with chemistry, and not robust. Detectable interactions are ≥ 1.4 log2, so smaller modifications cannot be excluded |
| "The sort flag changes the finding most…" | Delete for the classes absent from GSE327289. For microglia, report about −0.7 log2 relative change within the gated fraction, as a property of that study. NeuN+ sorting, compared within donor and region, does not change the AD effect of any class (q ≥ 0.39), nor glutamatergic/GABAergic (difference +0.15 log2, p ≈ 0.15) |
| "Including the NeuN+ fraction flips the sign of the OPC effect" | Wrong attribution: NeuN+-only control donors and GSE327289 do it. NeuN+ material summed into donors changes OPC by 0.01 |
| Labelling differences, "up to 5 of 10 classes" | Up to 4, mostly ClawBio against custom; custom against fable5.1 differs only in GABAergic |
| Meta-analysis "same picture" | Same point estimates. With HKSJ the microglia increase is not established |
| GSE303823 "striatal and ventricular" | Prefrontal cortex |

---

## Addendum: follow-up check of version 2 (2026-11-13, about 14:20 UTC)

I read `report.md` version 2 in full, including the reply section, and scripts 12 (corrected models), 15 (leave-one-donor-out) and 10 (astrocytes). I checked the new tables against the report: `corr_*`, `core_*`, `astro_*` and `gse303823_neuron_check.tsv`. Version 1 is preserved in `superseded/`. I did not rerun the corrected models; this follow-up reads code and tables.

### Verdict on version 2

**Sound.** Every finding of the review is addressed, most of them fully. Three new points need small corrections, two of them in wording. One observation bears on B5's analysis rather than B3's.

### 1. Status of each finding

| Finding | Status | Where |
|---|---|---|
| 1a. Absent classes in GSE327289 turned into effects | **Addressed** | The basis is restricted to classes present in every unit. GSE327289 is compared only on log2(microglia/astrocyte) (§2.1). The v1 shifts are withdrawn |
| 1b. The ALL "within-donor" sort test and the OPC flip | **Addressed** | §2.3 decomposition. The same pattern as my rerun: summed NeuN+ libraries move nothing (≤ 0.03); the NeuN+-only donors move everything |
| 1c. Paired NeuN+ against All-nuclei comparison | **Addressed** | §2.2. The figures reproduce mine (log2 glut/GABA +0.14 to +0.17, p 0.12–0.20) |
| 1d. Calibration for library-level flags | **Addressed (by deletion)** | §4.5 keeps it, descriptively, for sex, APOE4 and the study leave-outs |
| 2. Interaction not within study; separability check | **Addressed** | Code checked (`12_corrected_models.R` C): study, study × AD, study × level, AD × level, fitted only in studies with all four cells; donor block for library-level flags. Age and PMI are continuous, centred within study, with study-specific slopes. Pool-wide BH is added |
| 3. Verdict rule redundant; pre-specification | **Addressed** | The revised rule needs both the within-flag and the pool-wide q < 0.05; calibration is out of the verdict. §5 states the timing plainly, including that v1's 13:10 time was an estimate |
| 4. Power | **Addressed** | Minimum detectable effect per row and per flag (§1c), and in the headline |
| 5. Rare classes and fact errors | **Addressed** | Rare classes are descriptive (§4.2); tissue facts corrected. On the striatal neurons, B3 is right and I was wrong (point 4 below) |
| 6. GSE263468 library mix | **Addressed** | §4.4. The headline now says the ALL microglia effect shrinks to +0.37 to +0.43, and is not significant with ClawBio's labels |
| 7. Intervals and meta-analysis | **Addressed** | Bootstrap replaced by moderated-t intervals; Hartung–Knapp–Sidik–Jonkman meta-analysis; labelling differences tested by limma on the unit-level difference |
| 8. Reporting details | **Addressed** | The sign convention is stated in every row label |

### 2. The new methods

**Six-class log-ratio basis, with an 80% presence threshold chosen after looking at zero rates: acceptable, with one gap.**

- **Why the timing is acceptable.** The threshold was chosen on zero rates, not on effects, so the risk that choosing it after looking biases the AD effects is small, and B3 says when it was chosen.
- **What it changes.** It does tighten the headline. Microglia in ALL goes from q 0.07–0.10 (ten classes) to q ≤ 0.034. Part of "firmer within these data" is the choice of basis.
- **The gap: presence is not the same as adequate counts.** GSE138852's glutamatergic class passes the threshold with the custom labels while holding only 2–8 nuclei per library. The one "matters" verdict that survives leaving out a donor (largest q 0.09, 96% of drops keep q < 0.05) is of exactly that kind. B3 dismisses it because it is label-dependent and rests on few nuclei, which is right. A minimum count per class and unit (for example 20 nuclei) would exclude it by rule rather than by judgement.
- **A cheap check worth adding.** Pairwise log-ratios that do not depend on the basis, such as log(GABAergic/glutamatergic) and log(microglia/oligodendrocyte).

**Within-study interaction: correct.**

- **The design.** It is the model I recommended, and separability now requires every level × condition cell within a study.
- **One thin spot.** Separability sums the cell counts over the qualifying studies. Sex in excGSE263468 passes on 4 female controls spread over three studies, and the minimum detectable effect (about 1.9 log2) reflects how thin that is.
- **Continuous age and PMI.** The specification is correct: centred within study, with study-specific slopes. In excGSE263468 the PMI test rests on GSE284141's 4 controls, whose PMI spans only 19–29 hours. The control slope is therefore barely identified, and that is why one donor removes the result. B3 reports this.

**Hartung–Knapp meta-analysis: correct.**

- **The formula.** SE² = Σwᵢ(yᵢ − μ)² / ((k − 1)Σwᵢ), with t on k − 1 degrees of freedom. This is the untruncated version. With I² of 37–67% for the two classes of interest the truncation would not matter.
- **What it shows.** No interval excludes 0, and B3's reading ("not established as something every study would show") is right.

**Minimum detectable effect: correct.**

- **The formula.** (t₀.₉₇₅,df + t₀.₈,df) × SE, plus a version Bonferroni-corrected over the six classes.
- **B3's claim for continuous age and PMI.** B3 calls these tests "moderately informative" because their detectable effect (0.5–0.7 log2 per 10 years, or per doubling of PMI) is about the size of the finding. That holds only if the variables vary by about one unit within study. Within-study PMI spans several doublings in GSE263468 but less than one among GSE284141's controls. Quote the detectable effect over the interquartile range, not per unit.

**Leave-one-donor-out checks: correct.**

- **The method.** `15_robustness.R` refits the identical model, leaving out each donor in turn.
- **PMI.** Leaving out GSE284141's control D13 takes q to 0.62. That fully supports "rests on one control donor".
- **GSE138852 glutamatergic.** It survives leaving out donors (largest q 0.09). Its dismissal rests on label dependence and few nuclei, not on this check, and the report's §1d should say so plainly. The current wording "Neither survives a check" slightly overstates for this one.

**log2(microglia/astrocyte) for GSE327289: sound.**

- **Why it works.** The two classes are present in every unit. The 0.5 pseudocount biases units with few astrocytes slightly, about −0.05 to −0.1 log2 for counts around 5–10, small next to −1.3 to −1.9.
- **What it depends on.** The effect depends on whose labels are used. With the same 16/7 donors, the GSE327289-only AD effect ranges from −0.19 (fable5.1, ALL labels) to −1.40 (custom, ALL labels), and only one of the six GSE327289-only fits has p < 0.05. Since the interaction is not separable from study anyway, report it as "points the other way in GSE327289, with label-dependent size".

### 3. The astrocyte addendum

**The test is correctly built.**

- one value per donor;
- study as a covariate;
- three scales: log-ratio, share, and a quasi-binomial GLM on the counts, which handles overdispersion;
- donors with at least 20 astrocytes.

**But the wording claims too much.**

- **Why it cannot confirm.** The hypothesis was chosen after B1 saw the signal. The GFAP-high clusters were drawn on the same nuclei, by pipelines that could see condition. So the p-values (0.002–0.005) are not confirmatory, and "a confirmation in the same data" is a contradiction in terms.
- **What the analysis does show.** The cluster-level signal is not a cell-level pseudoreplication artefact: it holds when each donor counts once, it is positive in three of the four informative studies, and it does not depend on one or two donors.
- **Not independent support.** The two teams' clusterings share nuclei and donors, so their agreement is not two pieces of evidence.
- **Fix.** Describe the result as "a donor-level re-estimate of a signal selected in these data", without "confirmation". Keep the dissection caveat (white-matter content), which is the most plausible alternative explanation.

### 4. B3's points of disagreement

1. **Striatal neurons in GSE303823: I accept B3's correction.** `gse303823_neuron_check.tsv` shows a medium-spiny-like population in 10 of the 12 DLB and PDD donors, up to 2,651 of 4,865 nuclei (DLB_7) with custom labels. It is absent from all AD and control donors. My "nothing supports it" was wrong. B3 is also right that it does not touch the AD-against-control contrast.

   **This bears on B5.** It suggests that several DLB and PDD samples contain striatal tissue although the recorded region is prefrontal cortex. Chia's DLB and PDD claims (C03–C06) compare those donors' microglia and oligodendrocytes with prefrontal controls, so they may be confounded with region. I flag this in the B5 addendum.
2. **PMI in ALL as a continuous variable: accepted.** It was my recommendation. Within flag q is 0.06–0.09, and pool-wide q is 0.30 or more; "unresolved candidate" is the right label. The chemistry imbalance among GSE263468's controls that I noted is still in the design, but it no longer matters, because nothing is significant.
3. **Deleting the calibration for library-level flags: accepted.** It was one of the two options I offered, and the within-study interaction answers the same question. B3 records it as a departure from the brief, which is correct.

### What still changes a conclusion

Nothing in B3's conclusions. The two wording fixes are:

- the astrocyte result is a donor-level re-estimate, not a confirmation;
- §1d should say the GSE138852 result survives leaving out donors and is set aside because it is label-dependent and rests on few nuclei.

The striatal tissue in GSE303823's DLB and PDD donors changes a conclusion in B5, not in B3.
