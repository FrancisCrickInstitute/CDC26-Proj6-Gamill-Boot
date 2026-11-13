# B3: does a metadata flag change the cell-type composition findings?

Track B, agent B3, for Mrinal Joshi. **Version 2, 2026-11-13, about 14:15 UTC**, corrected after an independent statistical review (`analyses/review/B3_composition_review.md`). Version 1 (13:30 UTC) and its tables and figures are in `superseded/`, unchanged. Methods and sources: `methods.md`. Every step, command and job: `actions_reasons_log.txt`. Tables on NEMO: `results/sort_audit/analyses/metadata_sensitivity_composition/tables/`; the same files are in `tables/` here.

**Not blind.** The cell-type labels are the three teams' own (custom, fable5.1, ClawBio). They were made by pipelines that could see the metadata, the sort fraction included, so they are not the blind labels of the sort-audit spec.

## In short (corrected)

- **The finding, now measured over the six classes present in every unit.** With the sorted material removed and study as a fixed covariate, AD donors have a lower share of GABAergic interneurons and a higher share of microglia. The effect is the change in the log-ratio to the geometric mean of six classes: glutamatergic, GABAergic, astrocyte, oligodendrocyte, OPC and microglia.

  | Class | excGSE263468 | ALL | BH q |
  |---|---|---|---|
  | GABAergic | −0.68 to −0.89 log2 | −0.58 to −0.62 log2 | ≤ 0.017 |
  | Microglia | +0.74 to +1.09 log2 | +0.50 to +0.60 log2 | ≤ 0.034 |

  The two hold with all three teams' labels, and propeller agrees in direction.
- **Two caveats limit how far the finding generalises.**
  - **Studies treated as random.** A random-effects meta-analysis across the four to five studies with Hartung–Knapp intervals gives the same point estimates, but its intervals include 0 for both classes in every labelling and pool (I² up to 67%).
  - **GSE263468's region and chemistry mix.** Modelling it shrinks the ALL microglia effect to +0.37 to +0.43. With ClawBio's labels it is then no longer significant.

  The finding is solid for these donors under a fixed-study model. Across studies it is not established.
- **No metadata flag robustly changes the finding.** The interaction is now tested within study, as the review asked.
  - **Two "matters" verdicts under the revised rule.** Both are with the custom labels, in excGSE263468 only. Neither survives a check:
    - **PMI × condition for microglia.** It rests on GSE284141 alone (12 AD, 4 controls), and on one control donor: leaving that donor out gives q = 0.62. fable5.1 and ClawBio reach only "candidate", and leaving the same donor out undoes those as well.
    - **GSE138852's own glutamatergic effect.** It rests on 2–8 glutamatergic nuclei per library with custom labels, and neither other labelling shows it.
  - **One further candidate.** GSE303823's glutamatergic effect in ALL, with fable5.1 labels only (pool-wide q 0.12).
  - **Everything else shows no detectable modification.**
- **What "no detectable modification" means here.** The design can only detect large modifications. With 80% power at α = 0.05, the smallest detectable interaction is:
  - 1.2–1.6 log2 for sex, chemistry, region and APOE4 in ALL;
  - about 1.9 log2 for sex in excGSE263468.

  The finding itself is 0.5 to 1.1 log2, so a flag would have to roughly cancel or reverse it to be seen.
- **Most flags cannot be tested in excGSE263468.** APOE4, chemistry and region split along study lines there, and are not separable. Age and PMI are testable only inside GSE284141, where 4 controls make them nearly uninformative. In ALL, GSE263468 makes chemistry, region and APOE4 testable within one study.
- **Sorted material, corrected.** Version 1's sort results were mostly artefacts of the log-ratio and misattributed, as the review found:
  - **GSE327289**, the vascular/immune-selected nuclei, contains no neurons, oligodendrocytes or OPCs. It is now compared only on what it holds, log2(microglia/astrocyte). There its AD effect runs the other way to the unsorted studies: the interaction is −1.5 to −1.9 log2, p 0.003 to 0.04, in five of six fits (fable5.1 in ALL: −0.5, p = 0.44). It is one study, so this cannot be told apart from a study effect.
  - **GSE263468's NeuN+ fraction, compared within donor and region,** does not change the AD effect of any class (q ≥ 0.77). It does not change log2(glutamatergic/GABAergic) either: difference +0.14 to +0.17, p 0.12 to 0.20.
  - **Version 1's OPC "sign flip"** came from 5–6 donors that have only NeuN+ libraries, mostly controls, and from GSE327289's zeros. It did not come from sorting.
- **Whose labels.** In ALL the three labellings agree (r = 0.99 to 1.00; no class differs at q < 0.05). In excGSE263468, fable5.1 and ClawBio agree exactly (r = 1.00). The custom labels give a GABAergic effect about 0.2 log2 stronger and a microglia effect 0.3 log2 stronger than ClawBio's, with q ≈ 0.01. The verdicts do not depend on the labelling, apart from the custom-only results above.
- **Astrocyte addendum (B1's signal).** This test was chosen after B1 saw the signal, so it is a confirmation in the same data, not an independent one. Donor-level, with study as covariate, the share of astrocytes in the GFAP-high state is higher in AD with both teams' clusters:
  - custom: +29 percentage points, p = 0.003;
  - fable5.1: +15 percentage points, p = 0.004.

  No flag modifies it detectably.

## Table 1. Flag by cell type (corrected)

**How to read it.**

- **One row per flag × class.** A flag that is not separable or not assessable with every labelling gets one row.
- **Full data and halves.** Change in the class's log-ratio to the geometric mean of the six core classes, AD minus control, adjusted for study. The 95% interval is limma's moderated-t interval.
  - Half 1 and half 2 are the flag's levels in the order of the contrast's subtraction: female · male, no ε4 · ε4 carrier, 10x v3 · other, frontal · other.
  - For age and PMI, the halves are B1's median split, shown for description only. Those flags are tested as continuous variables.
  - For a study, half 1 is the data without it and half 2 is the study alone.
- **Interaction: the direct test.** It is fitted only within studies that hold every level × condition cell. Each such study gets its own AD effect and its own flag effect, so differences between studies cannot leak into the interaction.
  - Its sign is always the level named second minus the level named first, as stated in the row's label.
  - Age and PMI are continuous, centred within study: change in the AD effect per 10 years of age, or per doubling of PMI.
  - q within flag: BH over the six classes. q pool-wide: BH over every testable flag × class of that pool and labelling.
- **Detectable.** The interaction this design detects with 80% power at α = 0.05.
- **Verdict.** The revised rule, written after the review and before the corrected results were computed:

  | Verdict | Rule |
  |---|---|
  | matters | both q < 0.05 |
  | candidate | q < 0.05 within the flag only |
  | no detectable modification | otherwise |
  | not separable | no study holds every cell |
  | not assessable | fewer than 3 AD or 3 control units at a level in those studies, or a study left out with fewer than 3 of a condition |

- **Effect numbers** are from the custom labels. The verdict column gives all three labellings, which share their donors: three labellings are not three replications.

### 1a. TIER1+TIER2 excGSE263468 (six studies; sorted material, GSE327289, excluded)

{T1EXC}

### 1b. TIER1+TIER2 ALL (seven studies; sorted material, GSE263468 NeuN+ and GSE327289, excluded)

{T1ALL}

### 1c. Power: the smallest interaction each test could detect (log2, median over the six classes)

{POWER}

### 1d. The four results with q < 0.05 within their flag, checked by leaving out one donor at a time

| Result | Labelling | Interaction (log2) | q within · pool-wide | Leave one donor out: estimate range; largest q | What it rests on |
|---|---|---|---|---|---|
| PMI (continuous) × condition, microglia, excGSE263468 | custom | +4.50 per doubling | 0.006 · 0.018 (**matters**) | +2.46 to +5.23; 0.62 | GSE284141 only: 12 AD (PMI 4–84 h), 4 controls (PMI 19–29 h). Dropping control D13 (29 h, microglia 0.4% of the six classes) removes it |
| same | fable5.1; ClawBio | +3.67; +3.36 | 0.019 · 0.12 (candidate) | largest q 0.56; 0.59 | same donors |
| GSE138852's AD effect minus the others', glutamatergic, excGSE263468 | custom | +2.47 | 0.005 · 0.018 (**matters**) | +1.90 to +3.12; 0.09 | 2–8 glutamatergic nuclei per GSE138852 library with custom labels (entorhinal cortex, pooled libraries). fable5.1: q 0.41; ClawBio, with 7–157 per library: q 0.26 |
| GSE303823's AD effect minus the others', glutamatergic, ALL | fable5.1 | −1.72 | 0.012 · 0.12 (candidate) | −2.12 to −1.30; 0.14 | 4 AD and 4 control donors. custom −1.26 (q 0.14), ClawBio −1.62 (q 0.08) |

**Reading.** Neither "matters" verdict is a robust property of the flag:

- **The PMI result** hangs on a single control donor, and its controls span only 19–29 hours.
- **The GSE138852 result** is a property of the custom team's very low glutamatergic counts in an entorhinal study.

The candidates are of the same kind. The review's own within-study refit of the older ten-class model made PMI "matter" in ALL. With the six-class basis, that ALL result has q 0.06–0.09 within the flag, and 0.36 or more pool-wide.

## 2. Sorted material (corrected)

### 2.1 GSE327289 (NeuN−/OLIG2− selected), only for what it can contain

**What GSE327289 holds** (excGSE263468 labellings):

{GSE327289DESC}

GSE327289 holds no glutamatergic neurons, OPCs or ependymal cells; GABAergic neurons and oligodendrocytes are absent in 57–100% of its units. Only astrocytes and microglia pass the basis rule once GSE327289 is included. Endothelial, mural and T cells are abundant in GSE327289, but zero in some units of the unsorted studies. So GSE327289 is compared on log2(microglia/astrocyte):

{GSE327289}

**Reading.** In GSE327289's selected fraction, the AD effect on microglia relative to astrocytes runs the other way to the unsorted studies. The interaction is −1.5 to −1.9 log2, p ≤ 0.04, with five of six labelling × pool fits; fable5.1 in ALL gives −0.5, p = 0.44.

Including GSE327289 in a pool cancels the unsorted studies' microglia : astrocyte effect. That is what the sort flag does to this pool. It cannot be attributed to sorting as such: GSE327289 is also one study, of another region (inferior temporal cortex) and another cohort.

Version 1's shifts for glutamatergic, GABAergic, OPC, oligodendrocyte and ependymal were the log-ratio turning zero counts and GSE327289's AD/control depth difference into "effects". They are withdrawn.

### 2.2 GSE263468's NeuN+ fraction, paired within donor and region

For each donor × region with both fractions (50 pairs; 57 when also paired on chemistry), the value in the NeuN+ libraries minus the value in the All-nuclei libraries, averaged per donor, is compared AD against control (17 AD and 12 control donors).

{NEUN}

**Reading.** NeuN+ sorting does not detectably change the AD effect of any class. That includes the neuronal ratio a NeuN sort is meant to preserve. The All-nuclei and NeuN+ material agree within about 0.15 log2 for log2(glutamatergic/GABAergic).

### 2.3 Where version 1's ALL "with sorted material" shift came from

Core-basis effects, adding the sorted material step by step:

{DECOMP}

**Reading.**

- Summing each donor's NeuN+ libraries into the donors already analysed moves no effect by more than 0.03.
- The large moves come from the 5–6 GSE263468 donors that have only NeuN+ libraries (5 of them controls). Their almost purely neuronal composition enters the control mean.
- A naive pool that sums sorted libraries into donors is therefore biased by which donors lack unsorted material, not by sorting.

## 3. How much the result depends on whose labels (corrected)

Same donors in every labelling, apart from one GSE263468 control. The labellings still differ in more than labels: each team ran its own QC (`tables/join_report.tsv`). Differences come from limma on each unit's log-ratio difference between two labellings, with moderated-t intervals.

**Full-data effects by labelling** (six-class basis; log2 [95% CI]; BH q from the log-ratio model, then from propeller as a cross-check):

{FULL}

**Paired differences between labellings, shared donors:**

{LABELLING}

**Reading.**

- **ALL.** The three labellings agree: r = 0.99–1.00, all six signs the same, no class differing at q < 0.05.
- **excGSE263468.** fable5.1 and ClawBio are interchangeable (r = 1.00). The custom labels make the GABAergic effect stronger by about 0.2 log2 (q ≈ 0.01 against both) and the microglia effect stronger by 0.27–0.35 log2 (q 0.009 against ClawBio, 0.12 against fable5.1).
- **Why custom differs is not determined.** It is not GSE303823's striatal-marker neurons: they sit entirely in DLB/PDD donors, outside the contrast (`tables/gse303823_neuron_check.tsv`).
- **What a reader should take.** The direction of the finding does not depend on whose labels are used. Its size in excGSE263468 depends somewhat on them, and so does whether it reaches q < 0.05 in a smaller pool. Version 1 reported this as up to 5 of 10 classes; with t intervals and the six-class basis it is 2 of 6 classes, for the custom labels only.

## 4. Details

### 4.1 Data and units

- **Labels.** The three teams' six-study and seven-study labels, joined by barcode to the custom team's per-study prepared objects. Every nucleus matched (`tables/join_report.tsv`), and the label-to-class mapping is in `tables/label_to_class.tsv`.
- **Condition and flags.** Condition and flags are B1's (`analyses/metadata_structure/tables/donor_flags.tsv`, `library_flags.tsv`), version of 13:18 UTC. AD = custom `ad_path_stage` High; control = Low; Intermediate and non-AD dementia are out.
- **Units.** A donor (GSE138852: a pooled library); for library-level flags, a donor's libraries at one level. At least 200 nuclei of the six core classes per unit.
- **Log-ratio basis.** Classes non-zero in at least 80% of units in every study, with every labelling. Those are the six core classes in the unsorted data, and astrocyte and microglia once GSE327289 is included. The 80% threshold was chosen after looking at the share of zero units per class and study, and before any corrected effect was computed.

AD/control units per study in the primary analyses (identical for the three labellings): GSE138852 3/3 (libraries pooling two donors), GSE243292 8/2, GSE263468 17/12 (ALL only; All-nuclei libraries), GSE284141 12/4, GSE287652 0/10 (controls only: absorbed by its study term), GSE303823 4/4. GSE327289 (16/7) appears only in section 2.1.

### 4.2 The four classes outside the log-ratio basis, descriptively

Endothelial, mural/fibroblast, T cells and ependymal are zero in many units:

- ependymal: 67–100% of units zero (ClawBio has no ependymal label at all);
- T cells: 34–70%;
- endothelial: up to 28% in ALL.

For such classes a log-ratio measures sequencing depth more than composition, so they are not tested. Median donor shares by condition (unsorted studies):

{RARE}

### 4.3 Study as a covariate, against study as random

**The primary model, and its cross-check.** The primary model has study as a fixed covariate. The cross-check is a DerSimonian–Laird random-effects meta-analysis of per-study estimates, with Hartung–Knapp–Sidik–Jonkman intervals on k − 1 degrees of freedom:

{META}

**Reading.** The point estimates agree with the covariate model. But with only four or five studies and moderate heterogeneity (I² 37–67% for GABAergic and microglia), no interval excludes 0. The finding holds for these donors. It is not established as something every study would show.

### 4.4 GSE263468's library mix

GSE263468's units sum libraries from three regions and three chemistries, in proportions that differ between AD and control donors. Refitting with GSE263468 as donor × region × chemistry units, with region and chemistry terms and donor as a block (* p < 0.05):

{G63}

**Reading.**

- GABAergic stays lower in AD in every fit of the ALL pool.
- The ALL microglia effect shrinks from +0.50 to +0.60 to +0.37 to +0.43, and with ClawBio labels it is no longer significant.
- Within GSE263468 alone, neither class keeps p < 0.05 once region and chemistry are modelled.
- Also in GSE263468, age is nearly collinear with condition (15 of 17 AD donors above the pool's median age, 10 of 12 controls below), so its AD effect is also an age contrast.

### 4.5 Agreement with matched random subsets (description, no longer in the verdict)

The review showed this criterion is nearly the same null as the interaction for donor-level flags, and invalid for library-level flags, where whole-donor random subsets are not comparable with part-donor halves. It is therefore reported only for sex, APOE4 and the study leave-outs.

Root-mean-square distance of a half's six effects from the full data, against 1,000 random subsets:

- for flags: matched on donors per study × condition;
- for a study left out: matched on donors per condition.

{CALIB}

GSE303823 is the study whose removal moves the result more than chance, in both pools (p 0.010–0.10). It is also the study behind the one remaining candidate.

### 4.6 Figures (`figures/`)

- `fig1_full_effects.png`: corrected full-data effects, three labellings, both pools.
- `fig2_interactions_exc.png`, `fig2_interactions_all.png`: every testable within-study interaction with its 95% interval. The grey band is the median detectable size.
- `fig3_labelling_differences.png`: paired labelling differences.
- `fig4_sorted_material.png`: GSE327289's log2(microglia/astrocyte), and the paired NeuN+ test.

Version 1's figures are in `superseded/figures/`.

## 5. Provisional, skipped, not done

- **Not blind.** The teams' labels could see the metadata and are smoothed over clusters.
- **The condition rule** is the custom team's pathology stage. It mixes Braak-based, A/T-based and clinical definitions across studies. GSE263468's controls include PART and low-Braak donors with an AD diagnosis.
- **Power.** Every "no detectable modification" means "no modification of about 1.2 log2 or more" in ALL. In excGSE263468 the threshold is about 1.5–3 log2 or more, depending on the flag. No equivalence margin was set, so no flag is shown to be irrelevant.
- **Pre-specification, stated plainly.**
  - **Version 1's rule.** Its log said the verdict rule was written "at 13:10Z, before reading any interaction or calibration result". The rule was written into the log before I opened those tables. But "13:10Z" was my own estimate, not a clock reading, and the file times the review found show it was wrong: tables copied at 13:05, the assembly script modified at 13:07. The files do not prove the order.
  - **Version 1's separability rule** was changed after a code-test run that printed design counts.
  - **The revised rule (13:50Z)** was written after the review and after version 1's results were known. It was fixed before any corrected result was computed.
  - **The 80% basis threshold** was chosen after looking at zero fractions.
- **The astrocyte test** was chosen after B1 saw the signal. It is a confirmation in the same data.
- **Not done.**
  - sccomp and scCODA, which would be better count models (`methods.md`).
  - A random-library-split calibration for library-level flags; the review offered deleting it as the alternative, and that was done.
  - An equivalence test.
  - Subtype-level analysis.
  - The authors' own labels as a fourth labelling.
- **speckle.** speckle could not be installed in the container; propeller was re-implemented from its source. The review confirmed the re-implementation is identical to speckle's own functions (max difference 2e-14).

## Addendum A. Astrocytes: the GFAP-high share (B1's signal)

**This test was chosen after B1 had seen the signal, in the same data. It is a confirmation in the same data, not an independent replication.** Its design was fixed in the log at 13:40 UTC, before it was computed.

**What was tested.** The share of a donor's astrocytes in the GFAP-high state, AD against control, at donor level with study as a covariate. Clusters:

- **custom:** cell state "Astrocyte GFAP-high" (cluster 8) against every other astrocyte state (cluster 7 "protoplasmic", and 303 "reactive CHI3L1+" nuclei of one GSE303823 sample);
- **fable5.1:** "Astrocyte (GFAP-high)" (cluster 11) against all other astrocytes (clusters 10 and 14 "protoplasmic-like", and cluster 37 "GFAP-high; stress/IEG-high").

These are exactly B1's clusters (`tables/astro_label_by_cluster.tsv`). The secondary definition, which counts fable5.1's cluster 37 as GFAP-high, gives identical results, because cluster 37 holds no nucleus of an AD or control donor. ClawBio keeps one astrocyte class.

**Scope.** Pool: excGSE263468. No team's ALL labels split astrocytes this way: custom ALL has one astrocyte state, and fable5.1 ALL marks only 679 nuclei GFAP-high. Units: donors with at least 20 astrocytes.

**Full data** (OLS t intervals):

{ASTROFULL}

**Reading.** The GFAP-high share is higher in AD with both teams' clusters, on every scale. The custom log-ratio is large and wide because some donors have almost no GFAP-high astrocytes, so its share and quasi-binomial estimates are the steadier figures. With GSE327289 included, B1's setting, the shares reproduce B1's +23 and +13 percentage points.

Per study, the effect is positive in GSE138852, GSE284141 and GSE303823. It is negative in GSE243292, which has 2 controls (`tables/astro_models.tsv`).

**Flags.** The pre-specified rule of version 1 (`tables/astro_flags.md`, `astro_verdicts.tsv`): sex and the three testable study leave-outs "do not matter detectably". APOE4, chemistry and region are not separable; age, PMI and the GSE243292 and GSE287652 leave-outs are not assessable. With the corrected within-study interaction:

{ASTROWITHIN}

**Reading.** No flag modifies the GFAP-high shift detectably. Power on this log-ratio scale is low: detectable interactions of 2–8 log2.

**Two alternative explanations, not tested.**

- **Dissection.** GFAP-high astrocytes are typical of white matter and the glia limitans, so a difference in how much white matter the AD and control samples contain would produce the same signal.
- **Annotation.** The two teams' annotation steps could see the metadata. B1's clusters are data-driven, but their boundaries were drawn by those pipelines.

## Reply to the review

I accept findings 1a, 1b, 1c, 1d, 2, 3, 4, 5, 6, 7 and 8, and the corrections above follow them. Where I depart from the review, or add to it:

1. **GSE303823 and striatal neurons (finding 5).**
   - **Agreed:**
     - the recorded region of GSE303823 is prefrontal cortex;
     - my version 1 sentences about "striatal and ventricular tissue" and "GSE303823's striatal neurons" were wrong where they bear on this analysis;
     - ClawBio has no ependymal label.
   - **Not agreed: "nothing supports GSE303823's striatal neurons".** The deposit does hold a population with striatal medium-spiny markers (PPP1R1B, DRD1, DRD2, PENK): custom's "MSN-like striatal" cell state, fable5.1's "Neuron (unresolved)", and our Azimuth run all found it. It sits entirely in DLB and PDD donors: 0 nuclei in AD and control donors, and up to 2,986 per DLB donor (`tables/gse303823_neuron_check.tsv`). So it is real but outside the contrast, and the review's conclusion that it does not affect this analysis stands.
2. **The PMI interaction (finding 2).** I agree the within-study interaction is the right test. Applied with the six-class basis, it does not reproduce the review's "PMI matters" in ALL: q within flag 0.06–0.09, pool-wide 0.36 or more. The review's refit used the ten-class log-ratio, whose zero-dominated classes it itself criticises in finding 5. Where PMI does cross the revised rule (excGSE263468, custom labels), it rests on one control donor (section 1d). So I report PMI as the review recommends, an unresolved candidate, but for a narrower reason: there are too few controls with recorded PMI, not a chemistry confound.
3. **Calibration (finding 3).** The review's option of redrawing random subsets as library-level splits within donor would keep the brief's calibration for library-level flags. I took the other option it offered and deleted it, because the interaction already answers the same question. The brief asked for the calibration, so this is a departure from the brief, made on the review's advice.
4. **"Every null verdict sits at a power that could only detect a reversal" (finding 4).** This holds for the categorical flags and the study leave-outs. In ALL, the continuous age and PMI tests could detect 0.5–0.7 log2 per 10 years or per doubling. That is the size of the finding itself, so those two are moderately informative nulls.
5. **The meta-analysis (finding 7).** The review found that the GABAergic random-effects interval excludes 0 with custom labels. With the six-class basis it includes 0 with every labelling. This strengthens the review's point rather than contradicting it.

## Hand-back: what changed in the conclusions

1. **The finding is firmer within these data, weaker as a generalisation.**
   - **Within these donors.** With the log-ratio built only over classes present in every unit, lower GABAergic and higher microglial shares in AD reach q < 0.05 with every labelling in both pools. In version 1 that was so only for some.
   - **Across studies.** Treating study as random, no interval excludes 0. Modelling GSE263468's region and chemistry mix also weakens the ALL microglia effect.
2. **"No flag matters" now comes with its power, and two exceptions that do not hold up.**
   - The tests could only see modifications of about 1.2–3 log2.
   - The two "matters" verdicts under the revised within-study rule are custom-label-only. One rests on one control donor (PMI), the other on single-digit counts (GSE138852 glutamatergic).
3. **The sort conclusions are replaced.**
   - **GSE327289.** It now matters only for microglia relative to astrocytes, opposite to the unsorted studies and not separable from study. Version 1's other five class shifts were artefacts of the log-ratio.
   - **NeuN+ within donor.** It changes nothing.
   - **The OPC flip.** It came from NeuN+-only control donors, not from sorting.
4. **Label dependence is smaller.**
   - In ALL, the three labellings agree.
   - In excGSE263468, the custom labels make the two main effects 0.2–0.35 log2 stronger than the other two teams'.
5. **New: the GFAP-high astrocyte share is higher in AD** with custom's and fable5.1's clusters (+29 and +15 percentage points, p ≈ 0.004). No flag modifies it detectably. It is a confirmation in the same data that B1 used, not an independent replication.
