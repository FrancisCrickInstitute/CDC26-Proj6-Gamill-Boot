# B3: does a metadata flag change the cell-type composition findings?

Track B, agent B3, for Mrinal Joshi. **Version 2, 2026-11-13, about 14:05 UTC**, corrected after an independent statistical review (`analyses/review/B3_composition_review.md`). Version 1 (13:30 UTC) and its tables and figures are in `superseded/`, unchanged. Methods and sources: `methods.md`. Every step, command and job: `actions_reasons_log.txt`. Tables on NEMO: `results/sort_audit/analyses/metadata_sensitivity_composition/tables/`; the same files are in `tables/` here.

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
  - **Two "matters" verdicts under the revised rule.** Both are with the custom labels, in excGSE263468 only, and I set both aside:
    - **PMI × condition for microglia: fails leaving out one donor.** It rests on GSE284141 alone (12 AD, 4 controls), and on one control donor: leaving that donor out gives q = 0.62. fable5.1 and ClawBio reach only "candidate", and leaving the same donor out undoes those as well.
    - **GSE138852's own glutamatergic effect: survives leaving out any one donor (largest q 0.09).** I set it aside for two other reasons: it holds with one labelling only (fable5.1 q 0.41, ClawBio q 0.26), and it rests on 2–8 glutamatergic nuclei per library. A study-level minimum count, added post hoc (section 1e), excludes it by rule.
  - **One further candidate.** GSE303823's glutamatergic effect in ALL, with fable5.1 labels only (pool-wide q 0.12).
  - **Everything else shows no detectable modification.**
- **What "no detectable modification" means here.** The design can only detect large modifications. With 80% power at α = 0.05, the smallest detectable interaction is:
  - 1.2–1.6 log2 for sex, chemistry, region and APOE4 in ALL;
  - about 1.9 log2 for sex in excGSE263468.

  The finding itself is 0.5 to 1.1 log2, so a flag would have to roughly cancel or reverse it to be seen.
- **Most flags cannot be tested in excGSE263468.** APOE4, chemistry and region split along study lines there, and are not separable. Age and PMI are testable only inside GSE284141, where 4 controls make them nearly uninformative. In ALL, GSE263468 makes chemistry, region and APOE4 testable within one study.
- **Sorted material, corrected.** Version 1's sort results were mostly artefacts of the log-ratio and misattributed, as the review found:
  - **GSE327289**, the vascular/immune-selected nuclei, contains no neurons, oligodendrocytes or OPCs. It is now compared only on what it holds, log2(microglia/astrocyte). There its AD effect points the other way to the unsorted studies, with a label-dependent size: the interaction is −1.3 to −1.9 log2, p 0.003 to 0.051, in five of six fits (fable5.1 in ALL: −0.5, p = 0.44). Its "microglia" are plausibly a different cell type. The authors label no microglia: their immune nuclei are perivascular macrophages, with macrophage markers 2–8 log2 higher and microglial markers 1–5 log2 lower than in the other studies (B2's review). So the reversal may reflect what is being counted rather than a different AD response. It is one study, so this cannot be told apart from a study effect.
  - **GSE263468's NeuN+ fraction, compared within donor and region,** does not change the AD effect of any class (q ≥ 0.76). It does not change log2(glutamatergic/GABAergic) either: difference +0.14 to +0.17, p 0.12 to 0.20.
  - **Version 1's OPC "sign flip"** came from 5–6 donors that have only NeuN+ libraries, mostly controls, and from GSE327289's zeros. It did not come from sorting.
- **Whose labels.** In ALL the three labellings agree (r = 0.99 to 1.00; no class differs at q < 0.05). In excGSE263468, fable5.1 and ClawBio agree exactly (r = 1.00). The custom labels give a GABAergic effect about 0.2 log2 stronger and a microglia effect 0.3 log2 stronger than ClawBio's, with q ≈ 0.01. The verdicts do not depend on the labelling, apart from the custom-only results above.
- **Astrocyte addendum (B1's signal): a candidate, not a finding.** The test is a donor-level re-estimate of a signal selected in these data. Its p-values are not confirmatory: the hypothesis was chosen after B1 saw the signal, on clusters drawn from the same nuclei by pipelines that could see condition. It shows the signal holds when each donor counts once.
  - **The two teams' versions are not independent evidence:** they are the same donors measured with two clusterings (per-donor r = 0.55).
  - **Donor-level, with study as covariate,** the share of astrocytes in the GFAP-high state is higher in AD: custom +29 percentage points, fable5.1 +15 (p ≈ 0.004).
  - **custom's version is fragile.** With its three whole-donor AD donors removed and white-matter content (oligodendrocyte share) adjusted for, it falls to +11 points, p = 0.15. Under a count model it is not robust to leaving out one study.
  - **fable5.1's version** survives every check (+11 to +20 points, p ≤ 0.044), but tracks the oligodendrocyte share.
  - **Not seen** in GSE263468's independent donors (B1's review). No metadata flag modifies it detectably.
- **Lamp5 addendum (B1's post hoc candidate): relative sparing, not a gain; not a finding** (Addendum B). It is post hoc, selected from about 340 tests: a donor-level re-estimate of a signal selected in these data, not a confirmation.
  - **The re-estimate.** With custom's clusters, AD donors' Lamp5 share of GABAergic neurons is +3.8 percentage points (p 0.010). It survives leaving out any study, the GABAergic count, library quality and region.
  - **It depends on the labelling.** MapMyCells and fable5.1 give +2.3 to +2.7 (p 0.07–0.10). ClawBio gives +0.3 on 85–91% the same nuclei.
  - **Against references outside GABAergic neurons, Lamp5 is flat** (−0.42 to +0.06 log2). Sst falls in every labelling and frame (−0.27 to −0.78), and Vip in most.
  - **The data therefore favour relative sparing of Lamp5 as Sst and Vip lose ground,** not a Lamp5 gain.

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

| Flag: interaction tested | Studies holding every cell (units per cell) | Cell type | Full data, custom: log2 [95% CI] | Half 1 · Half 2, custom | Interaction log2 [95% CI], custom | q within flag · q pool-wide, custom | Detectable at 80% power (log2), custom | Verdict: custom; fable5.1; ClawBio |
|---|---|---|---|---|---|---|---|---|
| sex: AD effect at male minus at female | GSE138852,GSE284141,GSE303823 (AD female=11; AD male=8; Control female=4; Control male=7) | glutamatergic neuron | −0.33 [−0.93, +0.28] | −0.76 · −0.10 | +0.37 [−0.92, +1.67] | 0.667 · 0.705 | 1.83 | no detectable modification (same with each labelling) |
| sex: AD effect at male minus at female | GSE138852,GSE284141,GSE303823 (AD female=11; AD male=8; Control female=4; Control male=7) | GABAergic interneuron | −0.89 [−1.38, −0.41] | −0.46 · −1.03 | −0.77 [−2.02, +0.47] | 0.606 · 0.556 | 1.76 | no detectable modification (same with each labelling) |
| sex: AD effect at male minus at female | GSE138852,GSE284141,GSE303823 (AD female=11; AD male=8; Control female=4; Control male=7) | astrocyte | −0.07 [−0.56, +0.43] | −0.27 · +0.07 | +0.13 [−1.36, +1.62] | 0.855 · 0.906 | 2.11 | no detectable modification (same with each labelling) |
| sex: AD effect at male minus at female | GSE138852,GSE284141,GSE303823 (AD female=11; AD male=8; Control female=4; Control male=7) | oligodendrocyte | +0.41 [−0.17, +1.00] | +1.27 · −0.08 | −0.87 [−2.57, +0.84] | 0.606 · 0.566 | 2.41 | no detectable modification (same with each labelling) |
| sex: AD effect at male minus at female | GSE138852,GSE284141,GSE303823 (AD female=11; AD male=8; Control female=4; Control male=7) | oligodendrocyte precursor cell | −0.22 [−0.65, +0.22] | −0.46 · −0.09 | +0.54 [−0.21, +1.30] | 0.606 · 0.498 | 1.08 | no detectable modification (same with each labelling) |
| sex: AD effect at male minus at female | GSE138852,GSE284141,GSE303823 (AD female=11; AD male=8; Control female=4; Control male=7) | microglial cell (incl. PVM) | +1.09 [+0.54, +1.65] | +0.67 · +1.22 | +0.59 [−0.83, +2.01] | 0.606 · 0.632 | 2.01 | no detectable modification (same with each labelling) |
| APOE4: AD effect at e4_carrier minus at no_e4 | none (AD no_e4=0; AD e4_carrier=0; Control no_e4=0; Control e4_carrier=0) | all six | | | | | | not separable with every labelling |
| chemistry: AD effect at other minus at 10x_v3 | none (AD 10x_v3=0; AD other=0; Control 10x_v3=0; Control other=0) | all six | | | | | | not separable with every labelling |
| region: AD effect at other minus at frontal | none (AD frontal=0; AD other=0; Control frontal=0; Control other=0) | all six | | | | | | not separable with every labelling |
| age (continuous): change in AD effect per 10 years of age | GSE284141 (AD=12; Control=4) | glutamatergic neuron | −0.33 [−0.93, +0.28] | −0.51 · – | +0.36 [−0.91, +1.63] | 0.581 · 0.705 | 1.79 | no detectable modification (same with each labelling) |
| age (continuous): change in AD effect per 10 years of age | GSE284141 (AD=12; Control=4) | GABAergic interneuron | −0.89 [−1.38, −0.41] | −0.30 · – | +0.70 [−0.48, +1.88] | 0.576 · 0.556 | 1.67 | no detectable modification (same with each labelling) |
| age (continuous): change in AD effect per 10 years of age | GSE284141 (AD=12; Control=4) | astrocyte | −0.07 [−0.56, +0.43] | −0.03 · – | +0.81 [−1.10, +2.72] | 0.576 · 0.629 | 2.69 | no detectable modification (same with each labelling) |
| age (continuous): change in AD effect per 10 years of age | GSE284141 (AD=12; Control=4) | oligodendrocyte | +0.41 [−0.17, +1.00] | +0.15 · – | −0.81 [−2.61, +0.99] | 0.576 · 0.614 | 2.54 | no detectable modification (same with each labelling) |
| age (continuous): change in AD effect per 10 years of age | GSE284141 (AD=12; Control=4) | oligodendrocyte precursor cell | −0.22 [−0.65, +0.22] | −0.51 · – | +0.26 [−0.71, +1.22] | 0.581 · 0.705 | 1.36 | no detectable modification (same with each labelling) |
| age (continuous): change in AD effect per 10 years of age | GSE284141 (AD=12; Control=4) | microglial cell (incl. PVM) | +1.09 [+0.54, +1.65] | +1.20 · – | −1.32 [−3.13, +0.49] | 0.576 · 0.498 | 2.55 | no detectable modification (same with each labelling) |
| PMI (continuous): change in AD effect per doubling of PMI | GSE284141 (AD=12; Control=4) | glutamatergic neuron | −0.33 [−0.93, +0.28] | −0.57 · – | −0.88 [−3.20, +1.43] | 0.519 · 0.648 | 3.26 | no detectable modification (same with each labelling) |
| PMI (continuous): change in AD effect per doubling of PMI | GSE284141 (AD=12; Control=4) | GABAergic interneuron | −0.89 [−1.38, −0.41] | +0.10 · – | −1.68 [−3.59, +0.24] | 0.166 · 0.426 | 2.70 | no detectable modification (same with each labelling) |
| PMI (continuous): change in AD effect per doubling of PMI | GSE284141 (AD=12; Control=4) | astrocyte | −0.07 [−0.56, +0.43] | −0.43 · – | −1.47 [−4.00, +1.06] | 0.356 · 0.556 | 3.57 | no detectable modification (same with each labelling) |
| PMI (continuous): change in AD effect per doubling of PMI | GSE284141 (AD=12; Control=4) | oligodendrocyte | +0.41 [−0.17, +1.00] | +0.09 · – | +0.91 [−2.55, +4.36] | 0.588 · 0.705 | 4.87 | no detectable modification (same with each labelling) |
| PMI (continuous): change in AD effect per doubling of PMI | GSE284141 (AD=12; Control=4) | oligodendrocyte precursor cell | −0.22 [−0.65, +0.22] | −0.10 · – | −1.38 [−2.85, +0.09] | 0.166 · 0.382 | 2.07 | no detectable modification (same with each labelling) |
| PMI (continuous): change in AD effect per doubling of PMI | GSE284141 (AD=12; Control=4) | microglial cell (incl. PVM) | +1.09 [+0.54, +1.65] | +0.91 · – | +4.50 [+2.11, +6.90] | 0.006 · 0.018 | 3.38 | matters; candidate; candidate |
| study GSE138852: AD effect in GSE138852 minus in the other studies | GSE138852 (in study: AD=3, Control=3) | glutamatergic neuron | −0.33 [−0.93, +0.28] | −0.79 · +1.69 | +2.47 [+1.06, +3.89] | 0.005 · 0.018 | 2.01 | matters; no detectable modification; no detectable modification |
| study GSE138852: AD effect in GSE138852 minus in the other studies | GSE138852 (in study: AD=3, Control=3) | GABAergic interneuron | −0.89 [−1.38, −0.41] | −0.85 · −1.06 | −0.21 [−1.46, +1.04] | 0.742 · 0.834 | 1.78 | no detectable modification (same with each labelling) |
| study GSE138852: AD effect in GSE138852 minus in the other studies | GSE138852 (in study: AD=3, Control=3) | astrocyte | −0.07 [−0.56, +0.43] | +0.11 · −0.86 | −0.97 [−2.23, +0.29] | 0.261 · 0.498 | 1.80 | no detectable modification (same with each labelling) |
| study GSE138852: AD effect in GSE138852 minus in the other studies | GSE138852 (in study: AD=3, Control=3) | oligodendrocyte | +0.41 [−0.17, +1.00] | +0.26 · +1.09 | +0.83 [−0.63, +2.29] | 0.378 · 0.556 | 2.09 | no detectable modification (same with each labelling) |
| study GSE138852: AD effect in GSE138852 minus in the other studies | GSE138852 (in study: AD=3, Control=3) | oligodendrocyte precursor cell | −0.22 [−0.65, +0.22] | −0.11 · −0.69 | −0.58 [−1.71, +0.56] | 0.378 · 0.566 | 1.62 | no detectable modification (same with each labelling) |
| study GSE138852: AD effect in GSE138852 minus in the other studies | GSE138852 (in study: AD=3, Control=3) | microglial cell (incl. PVM) | +1.09 [+0.54, +1.65] | +1.38 · −0.17 | −1.55 [−2.91, −0.19] | 0.078 · 0.293 | 1.94 | no detectable modification (same with each labelling) |
| study GSE243292: AD effect in GSE243292 minus in the other studies | GSE243292 (in study: AD=8, Control=2) | all six | | | | | | not assessable with every labelling |
| study GSE284141: AD effect in GSE284141 minus in the other studies | GSE284141 (in study: AD=12, Control=4) | glutamatergic neuron | −0.33 [−0.93, +0.28] | −0.22 · −0.51 | −0.29 [−1.56, +0.98] | 0.910 · 0.753 | 1.80 | no detectable modification (same with each labelling) |
| study GSE284141: AD effect in GSE284141 minus in the other studies | GSE284141 (in study: AD=12, Control=4) | GABAergic interneuron | −0.89 [−1.38, −0.41] | −1.24 · −0.30 | +0.94 [−0.04, +1.92] | 0.354 · 0.382 | 1.40 | no detectable modification (same with each labelling) |
| study GSE284141: AD effect in GSE284141 minus in the other studies | GSE284141 (in study: AD=12, Control=4) | astrocyte | −0.07 [−0.56, +0.43] | −0.09 · −0.03 | +0.06 [−0.98, +1.10] | 0.910 · 0.910 | 1.48 | no detectable modification (same with each labelling) |
| study GSE284141: AD effect in GSE284141 minus in the other studies | GSE284141 (in study: AD=12, Control=4) | oligodendrocyte | +0.41 [−0.17, +1.00] | +0.57 · +0.15 | −0.42 [−1.64, +0.80] | 0.910 · 0.681 | 1.74 | no detectable modification (same with each labelling) |
| study GSE284141: AD effect in GSE284141 minus in the other studies | GSE284141 (in study: AD=12, Control=4) | oligodendrocyte precursor cell | −0.22 [−0.65, +0.22] | −0.05 · −0.51 | −0.46 [−1.35, +0.44] | 0.910 · 0.566 | 1.27 | no detectable modification (same with each labelling) |
| study GSE284141: AD effect in GSE284141 minus in the other studies | GSE284141 (in study: AD=12, Control=4) | microglial cell (incl. PVM) | +1.09 [+0.54, +1.65] | +1.03 · +1.20 | +0.17 [−0.99, +1.32] | 0.910 · 0.841 | 1.64 | no detectable modification (same with each labelling) |
| study GSE287652: AD effect in GSE287652 minus in the other studies | GSE287652 (in study: AD=0, Control=10) | all six | | | | | | not assessable with every labelling |
| study GSE303823: AD effect in GSE303823 minus in the other studies | GSE303823 (in study: AD=4, Control=4) | glutamatergic neuron | −0.33 [−0.93, +0.28] | +0.04 · −1.44 | −1.48 [−2.84, −0.13] | 0.196 · 0.293 | 1.93 | no detectable modification (same with each labelling) |
| study GSE303823: AD effect in GSE303823 minus in the other studies | GSE303823 (in study: AD=4, Control=4) | GABAergic interneuron | −0.89 [−1.38, −0.41] | −0.73 · −1.37 | −0.64 [−1.76, +0.48] | 0.385 · 0.556 | 1.60 | no detectable modification (same with each labelling) |
| study GSE303823: AD effect in GSE303823 minus in the other studies | GSE303823 (in study: AD=4, Control=4) | astrocyte | −0.07 [−0.56, +0.43] | −0.05 · −0.12 | −0.07 [−1.23, +1.09] | 0.909 · 0.910 | 1.65 | no detectable modification (same with each labelling) |
| study GSE303823: AD effect in GSE303823 minus in the other studies | GSE303823 (in study: AD=4, Control=4) | oligodendrocyte | +0.41 [−0.17, +1.00] | +0.14 · +1.24 | +1.10 [−0.23, +2.43] | 0.310 · 0.466 | 1.89 | no detectable modification (same with each labelling) |
| study GSE303823: AD effect in GSE303823 minus in the other studies | GSE303823 (in study: AD=4, Control=4) | oligodendrocyte precursor cell | −0.22 [−0.65, +0.22] | −0.38 · +0.26 | +0.64 [−0.37, +1.65] | 0.385 · 0.556 | 1.44 | no detectable modification (same with each labelling) |
| study GSE303823: AD effect in GSE303823 minus in the other studies | GSE303823 (in study: AD=4, Control=4) | microglial cell (incl. PVM) | +1.09 [+0.54, +1.65] | +0.98 · +1.43 | +0.45 [−0.83, +1.73] | 0.580 · 0.681 | 1.82 | no detectable modification (same with each labelling) |

### 1b. TIER1+TIER2 ALL (seven studies; sorted material, GSE263468 NeuN+ and GSE327289, excluded)

| Flag: interaction tested | Studies holding every cell (units per cell) | Cell type | Full data, custom: log2 [95% CI] | Half 1 · Half 2, custom | Interaction log2 [95% CI], custom | q within flag · q pool-wide, custom | Detectable at 80% power (log2), custom | Verdict: custom; fable5.1; ClawBio |
|---|---|---|---|---|---|---|---|---|
| sex: AD effect at male minus at female | GSE138852,GSE263468,GSE284141,GSE303823 (AD female=22; AD male=14; Control female=7; Control male=16) | glutamatergic neuron | −0.29 [−0.66, +0.09] | −0.86 · −0.08 | +0.66 [−0.21, +1.53] | 0.397 · 0.496 | 1.23 | no detectable modification (same with each labelling) |
| sex: AD effect at male minus at female | GSE138852,GSE263468,GSE284141,GSE303823 (AD female=22; AD male=14; Control female=7; Control male=16) | GABAergic interneuron | −0.62 [−0.93, −0.31] | −0.53 · −0.65 | −0.14 [−0.84, +0.56] | 0.684 · 0.855 | 1.00 | no detectable modification (same with each labelling) |
| sex: AD effect at male minus at female | GSE138852,GSE263468,GSE284141,GSE303823 (AD female=22; AD male=14; Control female=7; Control male=16) | astrocyte | +0.14 [−0.21, +0.48] | −0.16 · +0.30 | +0.39 [−0.54, +1.31] | 0.684 · 0.766 | 1.32 | no detectable modification (same with each labelling) |
| sex: AD effect at male minus at female | GSE138852,GSE263468,GSE284141,GSE303823 (AD female=22; AD male=14; Control female=7; Control male=16) | oligodendrocyte | +0.37 [−0.06, +0.80] | +1.12 · +0.01 | −0.86 [−1.96, +0.25] | 0.397 · 0.496 | 1.58 | no detectable modification (same with each labelling) |
| sex: AD effect at male minus at female | GSE138852,GSE263468,GSE284141,GSE303823 (AD female=22; AD male=14; Control female=7; Control male=16) | oligodendrocyte precursor cell | −0.20 [−0.46, +0.05] | −0.30 · −0.18 | +0.16 [−0.30, +0.63] | 0.684 · 0.766 | 0.66 | no detectable modification (same with each labelling) |
| sex: AD effect at male minus at female | GSE138852,GSE263468,GSE284141,GSE303823 (AD female=22; AD male=14; Control female=7; Control male=16) | microglial cell (incl. PVM) | +0.60 [+0.22, +0.99] | +0.73 · +0.60 | −0.21 [−1.13, +0.71] | 0.684 · 0.855 | 1.31 | no detectable modification (same with each labelling) |
| APOE4: AD effect at e4_carrier minus at no_e4 | GSE263468 (AD no_e4=7; AD e4_carrier=10; Control no_e4=9; Control e4_carrier=3) | glutamatergic neuron | −0.29 [−0.66, +0.09] | −0.16 · −0.32 | −0.06 [−1.14, +1.02] | 0.905 · 0.969 | 1.53 | no detectable modification (same with each labelling) |
| APOE4: AD effect at e4_carrier minus at no_e4 | GSE263468 (AD no_e4=7; AD e4_carrier=10; Control no_e4=9; Control e4_carrier=3) | GABAergic interneuron | −0.62 [−0.93, −0.31] | −0.38 · −0.77 | −0.44 [−1.30, +0.43] | 0.905 · 0.700 | 1.22 | no detectable modification (same with each labelling) |
| APOE4: AD effect at e4_carrier minus at no_e4 | GSE263468 (AD no_e4=7; AD e4_carrier=10; Control no_e4=9; Control e4_carrier=3) | astrocyte | +0.14 [−0.21, +0.48] | +0.24 · +0.01 | −0.13 [−1.25, +0.98] | 0.905 · 0.919 | 1.58 | no detectable modification (same with each labelling) |
| APOE4: AD effect at e4_carrier minus at no_e4 | GSE263468 (AD no_e4=7; AD e4_carrier=10; Control no_e4=9; Control e4_carrier=3) | oligodendrocyte | +0.37 [−0.06, +0.80] | +0.12 · +1.06 | +0.69 [−0.69, +2.07] | 0.905 · 0.700 | 1.96 | no detectable modification (same with each labelling) |
| APOE4: AD effect at e4_carrier minus at no_e4 | GSE263468 (AD no_e4=7; AD e4_carrier=10; Control no_e4=9; Control e4_carrier=3) | oligodendrocyte precursor cell | −0.20 [−0.46, +0.05] | −0.44 · −0.20 | +0.20 [−0.56, +0.95] | 0.905 · 0.855 | 1.07 | no detectable modification (same with each labelling) |
| APOE4: AD effect at e4_carrier minus at no_e4 | GSE263468 (AD no_e4=7; AD e4_carrier=10; Control no_e4=9; Control e4_carrier=3) | microglial cell (incl. PVM) | +0.60 [+0.22, +0.99] | +0.62 · +0.22 | −0.25 [−1.49, +0.99] | 0.905 · 0.855 | 1.76 | no detectable modification (same with each labelling) |
| chemistry: AD effect at other minus at 10x_v3 | GSE263468 (AD 10x_v3=7; AD other=14; Control 10x_v3=5; Control other=9) | glutamatergic neuron | −0.29 [−0.66, +0.09] | −0.70 · +0.05 | +0.54 [−0.41, +1.49] | 0.456 · 0.673 | 1.35 | no detectable modification (same with each labelling) |
| chemistry: AD effect at other minus at 10x_v3 | GSE263468 (AD 10x_v3=7; AD other=14; Control 10x_v3=5; Control other=9) | GABAergic interneuron | −0.62 [−0.93, −0.31] | −0.76 · −0.44 | +0.95 [+0.22, +1.68] | 0.073 · 0.364 | 1.03 | no detectable modification (same with each labelling) |
| chemistry: AD effect at other minus at 10x_v3 | GSE263468 (AD 10x_v3=7; AD other=14; Control 10x_v3=5; Control other=9) | astrocyte | +0.14 [−0.21, +0.48] | +0.19 · +0.10 | −0.26 [−1.30, +0.78] | 0.621 · 0.855 | 1.48 | no detectable modification (same with each labelling) |
| chemistry: AD effect at other minus at 10x_v3 | GSE263468 (AD 10x_v3=7; AD other=14; Control 10x_v3=5; Control other=9) | oligodendrocyte | +0.37 [−0.06, +0.80] | +0.56 · +0.17 | −0.46 [−1.67, +0.76] | 0.545 · 0.766 | 1.73 | no detectable modification (same with each labelling) |
| chemistry: AD effect at other minus at 10x_v3 | GSE263468 (AD 10x_v3=7; AD other=14; Control 10x_v3=5; Control other=9) | oligodendrocyte precursor cell | −0.20 [−0.46, +0.05] | −0.26 · −0.26 | +0.38 [−0.36, +1.12] | 0.456 · 0.700 | 1.05 | no detectable modification (same with each labelling) |
| chemistry: AD effect at other minus at 10x_v3 | GSE263468 (AD 10x_v3=7; AD other=14; Control 10x_v3=5; Control other=9) | microglial cell (incl. PVM) | +0.60 [+0.22, +0.99] | +0.98 · +0.38 | −1.16 [−2.39, +0.07] | 0.193 · 0.496 | 1.75 | no detectable modification (same with each labelling) |
| region: AD effect at other minus at frontal | GSE263468 (AD frontal=14; AD other=14; Control frontal=11; Control other=6) | glutamatergic neuron | −0.29 [−0.66, +0.09] | −0.44 · +0.01 | +0.01 [−0.84, +0.85] | 0.988 · 0.988 | 1.21 | no detectable modification (same with each labelling) |
| region: AD effect at other minus at frontal | GSE263468 (AD frontal=14; AD other=14; Control frontal=11; Control other=6) | GABAergic interneuron | −0.62 [−0.93, −0.31] | −0.52 · −0.65 | −0.24 [−0.96, +0.48] | 0.603 · 0.773 | 1.02 | no detectable modification (same with each labelling) |
| region: AD effect at other minus at frontal | GSE263468 (AD frontal=14; AD other=14; Control frontal=11; Control other=6) | astrocyte | +0.14 [−0.21, +0.48] | +0.28 · −0.11 | −0.32 [−1.20, +0.55] | 0.603 · 0.766 | 1.24 | no detectable modification (same with each labelling) |
| region: AD effect at other minus at frontal | GSE263468 (AD frontal=14; AD other=14; Control frontal=11; Control other=6) | oligodendrocyte | +0.37 [−0.06, +0.80] | +0.17 · +0.77 | +0.38 [−0.66, +1.41] | 0.603 · 0.766 | 1.48 | no detectable modification (same with each labelling) |
| region: AD effect at other minus at frontal | GSE263468 (AD frontal=14; AD other=14; Control frontal=11; Control other=6) | oligodendrocyte precursor cell | −0.20 [−0.46, +0.05] | −0.08 · −0.57 | −0.43 [−1.06, +0.21] | 0.603 · 0.551 | 0.90 | no detectable modification (same with each labelling) |
| region: AD effect at other minus at frontal | GSE263468 (AD frontal=14; AD other=14; Control frontal=11; Control other=6) | microglial cell (incl. PVM) | +0.60 [+0.22, +0.99] | +0.58 · +0.56 | +0.61 [−0.46, +1.67] | 0.603 · 0.673 | 1.52 | no detectable modification (same with each labelling) |
| age (continuous): change in AD effect per 10 years of age | GSE263468,GSE284141 (AD=29; Control=16) | glutamatergic neuron | −0.29 [−0.66, +0.09] | −0.27 · +0.31 | +0.04 [−0.42, +0.49] | 0.893 · 0.969 | 0.64 | no detectable modification (same with each labelling) |
| age (continuous): change in AD effect per 10 years of age | GSE263468,GSE284141 (AD=29; Control=16) | GABAergic interneuron | −0.62 [−0.93, −0.31] | −0.19 · −0.36 | +0.05 [−0.32, +0.41] | 0.893 · 0.919 | 0.52 | no detectable modification (same with each labelling) |
| age (continuous): change in AD effect per 10 years of age | GSE263468,GSE284141 (AD=29; Control=16) | astrocyte | +0.14 [−0.21, +0.48] | +0.35 · +0.53 | −0.14 [−0.70, +0.42] | 0.893 · 0.855 | 0.80 | no detectable modification (same with each labelling) |
| age (continuous): change in AD effect per 10 years of age | GSE263468,GSE284141 (AD=29; Control=16) | oligodendrocyte | +0.37 [−0.06, +0.80] | +0.00 · −0.15 | +0.08 [−0.55, +0.71] | 0.893 · 0.919 | 0.90 | no detectable modification (same with each labelling) |
| age (continuous): change in AD effect per 10 years of age | GSE263468,GSE284141 (AD=29; Control=16) | oligodendrocyte precursor cell | −0.20 [−0.46, +0.05] | −0.19 · −0.26 | −0.06 [−0.33, +0.22] | 0.893 · 0.855 | 0.39 | no detectable modification (same with each labelling) |
| age (continuous): change in AD effect per 10 years of age | GSE263468,GSE284141 (AD=29; Control=16) | microglial cell (incl. PVM) | +0.60 [+0.22, +0.99] | +0.31 · −0.08 | +0.04 [−0.54, +0.62] | 0.893 · 0.969 | 0.82 | no detectable modification (same with each labelling) |
| PMI (continuous): change in AD effect per doubling of PMI | GSE263468,GSE284141 (AD=29; Control=16) | glutamatergic neuron | −0.29 [−0.66, +0.09] | +0.42 · −0.50 | −0.42 [−0.80, −0.03] | 0.075 · 0.451 | 0.55 | no detectable modification (same with each labelling) |
| PMI (continuous): change in AD effect per doubling of PMI | GSE263468,GSE284141 (AD=29; Control=16) | GABAergic interneuron | −0.62 [−0.93, −0.31] | −0.12 · −0.53 | −0.26 [−0.58, +0.06] | 0.132 · 0.496 | 0.45 | no detectable modification (same with each labelling) |
| PMI (continuous): change in AD effect per doubling of PMI | GSE263468,GSE284141 (AD=29; Control=16) | astrocyte | +0.14 [−0.21, +0.48] | +0.55 · +0.26 | −0.32 [−0.67, +0.04] | 0.120 · 0.496 | 0.51 | no detectable modification (same with each labelling) |
| PMI (continuous): change in AD effect per doubling of PMI | GSE263468,GSE284141 (AD=29; Control=16) | oligodendrocyte | +0.37 [−0.06, +0.80] | −0.52 · +0.71 | +0.55 [+0.03, +1.07] | 0.075 · 0.451 | 0.74 | no detectable modification (same with each labelling) |
| PMI (continuous): change in AD effect per doubling of PMI | GSE263468,GSE284141 (AD=29; Control=16) | oligodendrocyte precursor cell | −0.20 [−0.46, +0.05] | +0.01 · −0.56 | −0.18 [−0.44, +0.07] | 0.154 · 0.545 | 0.36 | no detectable modification (same with each labelling) |
| PMI (continuous): change in AD effect per doubling of PMI | GSE263468,GSE284141 (AD=29; Control=16) | microglial cell (incl. PVM) | +0.60 [+0.22, +0.99] | −0.32 · +0.62 | +0.62 [+0.16, +1.08] | 0.057 · 0.364 | 0.66 | no detectable modification (same with each labelling) |
| study GSE138852: AD effect in GSE138852 minus in the other studies | GSE138852 (in study: AD=3, Control=3) | glutamatergic neuron | −0.29 [−0.66, +0.09] | −0.39 · +0.63 | +1.01 [−0.23, +2.25] | 0.348 · 0.496 | 1.77 | no detectable modification (same with each labelling) |
| study GSE138852: AD effect in GSE138852 minus in the other studies | GSE138852 (in study: AD=3, Control=3) | GABAergic interneuron | −0.62 [−0.93, −0.31] | −0.58 · −0.98 | −0.40 [−1.46, +0.65] | 0.473 · 0.766 | 1.50 | no detectable modification (same with each labelling) |
| study GSE138852: AD effect in GSE138852 minus in the other studies | GSE138852 (in study: AD=3, Control=3) | astrocyte | +0.14 [−0.21, +0.48] | +0.22 · −0.58 | −0.80 [−1.96, +0.36] | 0.348 · 0.550 | 1.65 | no detectable modification (same with each labelling) |
| study GSE138852: AD effect in GSE138852 minus in the other studies | GSE138852 (in study: AD=3, Control=3) | oligodendrocyte | +0.37 [−0.06, +0.80] | +0.27 · +1.28 | +1.01 [−0.43, +2.45] | 0.348 · 0.550 | 2.05 | no detectable modification (same with each labelling) |
| study GSE138852: AD effect in GSE138852 minus in the other studies | GSE138852 (in study: AD=3, Control=3) | oligodendrocyte precursor cell | −0.20 [−0.46, +0.05] | −0.17 · −0.53 | −0.36 [−1.21, +0.49] | 0.473 · 0.766 | 1.21 | no detectable modification (same with each labelling) |
| study GSE138852: AD effect in GSE138852 minus in the other studies | GSE138852 (in study: AD=3, Control=3) | microglial cell (incl. PVM) | +0.60 [+0.22, +0.99] | +0.65 · +0.18 | −0.47 [−1.75, +0.82] | 0.473 · 0.766 | 1.83 | no detectable modification (same with each labelling) |
| study GSE243292: AD effect in GSE243292 minus in the other studies | GSE243292 (in study: AD=8, Control=2) | all six | | | | | | not assessable with every labelling |
| study GSE263468: AD effect in GSE263468 minus in the other studies | GSE263468 (in study: AD=17, Control=12) | glutamatergic neuron | −0.29 [−0.66, +0.09] | −0.41 · −0.14 | +0.27 [−0.48, +1.02] | 0.715 · 0.766 | 1.07 | no detectable modification (same with each labelling) |
| study GSE263468: AD effect in GSE263468 minus in the other studies | GSE263468 (in study: AD=17, Control=12) | GABAergic interneuron | −0.62 [−0.93, −0.31] | −0.78 · −0.43 | +0.34 [−0.28, +0.97] | 0.715 · 0.698 | 0.90 | no detectable modification (same with each labelling) |
| study GSE263468: AD effect in GSE263468 minus in the other studies | GSE263468 (in study: AD=17, Control=12) | astrocyte | +0.14 [−0.21, +0.48] | +0.06 · +0.23 | +0.17 [−0.53, +0.87] | 0.753 · 0.855 | 1.00 | no detectable modification (same with each labelling) |
| study GSE263468: AD effect in GSE263468 minus in the other studies | GSE263468 (in study: AD=17, Control=12) | oligodendrocyte | +0.37 [−0.06, +0.80] | +0.35 · +0.39 | +0.04 [−0.83, +0.91] | 0.927 · 0.976 | 1.25 | no detectable modification (same with each labelling) |
| study GSE263468: AD effect in GSE263468 minus in the other studies | GSE263468 (in study: AD=17, Control=12) | oligodendrocyte precursor cell | −0.20 [−0.46, +0.05] | −0.10 · −0.33 | −0.23 [−0.74, +0.28] | 0.715 · 0.766 | 0.73 | no detectable modification (same with each labelling) |
| study GSE263468: AD effect in GSE263468 minus in the other studies | GSE263468 (in study: AD=17, Control=12) | microglial cell (incl. PVM) | +0.60 [+0.22, +0.99] | +0.88 · +0.28 | −0.59 [−1.36, +0.17] | 0.715 · 0.496 | 1.09 | no detectable modification (same with each labelling) |
| study GSE284141: AD effect in GSE284141 minus in the other studies | GSE284141 (in study: AD=12, Control=4) | glutamatergic neuron | −0.29 [−0.66, +0.09] | −0.28 · −0.31 | −0.03 [−0.97, +0.92] | 0.977 · 0.986 | 1.35 | no detectable modification (same with each labelling) |
| study GSE284141: AD effect in GSE284141 minus in the other studies | GSE284141 (in study: AD=12, Control=4) | GABAergic interneuron | −0.62 [−0.93, −0.31] | −0.75 · −0.08 | +0.68 [−0.10, +1.46] | 0.523 · 0.496 | 1.11 | no detectable modification (same with each labelling) |
| study GSE284141: AD effect in GSE284141 minus in the other studies | GSE284141 (in study: AD=12, Control=4) | astrocyte | +0.14 [−0.21, +0.48] | +0.14 · +0.13 | −0.01 [−0.89, +0.87] | 0.977 · 0.988 | 1.25 | no detectable modification (same with each labelling) |
| study GSE284141: AD effect in GSE284141 minus in the other studies | GSE284141 (in study: AD=12, Control=4) | oligodendrocyte | +0.37 [−0.06, +0.80] | +0.46 · +0.02 | −0.44 [−1.53, +0.65] | 0.977 · 0.766 | 1.55 | no detectable modification (same with each labelling) |
| study GSE284141: AD effect in GSE284141 minus in the other studies | GSE284141 (in study: AD=12, Control=4) | oligodendrocyte precursor cell | −0.20 [−0.46, +0.05] | −0.19 · −0.27 | −0.08 [−0.72, +0.56] | 0.977 · 0.919 | 0.91 | no detectable modification (same with each labelling) |
| study GSE284141: AD effect in GSE284141 minus in the other studies | GSE284141 (in study: AD=12, Control=4) | microglial cell (incl. PVM) | +0.60 [+0.22, +0.99] | +0.63 · +0.50 | −0.12 [−1.09, +0.85] | 0.977 · 0.919 | 1.38 | no detectable modification (same with each labelling) |
| study GSE287652: AD effect in GSE287652 minus in the other studies | GSE287652 (in study: AD=0, Control=10) | all six | | | | | | not assessable with every labelling |
| study GSE303823: AD effect in GSE303823 minus in the other studies | GSE303823 (in study: AD=4, Control=4) | glutamatergic neuron | −0.29 [−0.66, +0.09] | −0.12 · −1.38 | −1.26 [−2.33, −0.18] | 0.136 · 0.451 | 1.53 | no detectable modification; candidate; no detectable modification |
| study GSE303823: AD effect in GSE303823 minus in the other studies | GSE303823 (in study: AD=4, Control=4) | GABAergic interneuron | −0.62 [−0.93, −0.31] | −0.51 · −1.31 | −0.80 [−1.71, +0.12] | 0.183 · 0.496 | 1.30 | no detectable modification (same with each labelling) |
| study GSE303823: AD effect in GSE303823 minus in the other studies | GSE303823 (in study: AD=4, Control=4) | astrocyte | +0.14 [−0.21, +0.48] | +0.17 · −0.06 | −0.23 [−1.26, +0.80] | 0.661 · 0.855 | 1.47 | no detectable modification (same with each labelling) |
| study GSE303823: AD effect in GSE303823 minus in the other studies | GSE303823 (in study: AD=4, Control=4) | oligodendrocyte | +0.37 [−0.06, +0.80] | +0.26 · +1.07 | +0.81 [−0.47, +2.08] | 0.255 · 0.606 | 1.82 | no detectable modification (same with each labelling) |
| study GSE303823: AD effect in GSE303823 minus in the other studies | GSE303823 (in study: AD=4, Control=4) | oligodendrocyte precursor cell | −0.20 [−0.46, +0.05] | −0.28 · +0.30 | +0.58 [−0.16, +1.32] | 0.183 · 0.496 | 1.05 | no detectable modification (same with each labelling) |
| study GSE303823: AD effect in GSE303823 minus in the other studies | GSE303823 (in study: AD=4, Control=4) | microglial cell (incl. PVM) | +0.60 [+0.22, +0.99] | +0.48 · +1.38 | +0.90 [−0.23, +2.02] | 0.183 · 0.496 | 1.60 | no detectable modification (same with each labelling) |

### 1c. Power: the smallest interaction each test could detect (log2, median over the six classes)

| Pool | Flag | Median detectable interaction, α = 0.05 (custom; fable5.1; ClawBio) | at α = 0.05/6 |
|---|---|---|---|
| all | age_continuous | 0.72; 0.67; 0.73 | 0.91; 0.85; 0.92 |
| all | apoe4 | 1.56; 1.56; 1.64 | 1.98; 1.98; 2.08 |
| all | chemistry | 1.41; 1.45; 1.47 | 1.79; 1.83; 1.86 |
| all | pmi_continuous | 0.53; 0.52; 0.57 | 0.67; 0.66; 0.71 |
| all | region | 1.22; 1.21; 1.26 | 1.54; 1.52; 1.58 |
| all | sex | 1.27; 1.19; 1.28 | 1.60; 1.50; 1.61 |
| all | study:GSE138852 | 1.71; 1.66; 1.74 | 2.14; 2.08; 2.18 |
| all | study:GSE263468 | 1.04; 1.02; 1.04 | 1.30; 1.27; 1.31 |
| all | study:GSE284141 | 1.30; 1.27; 1.31 | 1.63; 1.60; 1.65 |
| all | study:GSE303823 | 1.50; 1.45; 1.53 | 1.88; 1.82; 1.91 |
| exc | age_continuous | 2.16; 1.75; 1.86 | 2.80; 2.28; 2.42 |
| exc | pmi_continuous | 3.32; 3.01; 3.03 | 4.30; 3.92; 3.93 |
| exc | sex | 1.92; 1.93; 1.95 | 2.45; 2.47; 2.49 |
| exc | study:GSE138852 | 1.87; 1.82; 1.82 | 2.34; 2.29; 2.29 |
| exc | study:GSE284141 | 1.56; 1.46; 1.48 | 1.96; 1.83; 1.86 |
| exc | study:GSE303823 | 1.74; 1.64; 1.65 | 2.18; 2.05; 2.08 |

### 1d. The five results with q < 0.05 within their flag (three of them the same PMI test), checked by leaving out one donor at a time

| Result | Labelling | Interaction (log2) | q within · pool-wide | Leave one donor out: estimate range; largest q | What it rests on |
|---|---|---|---|---|---|
| PMI (continuous) × condition, microglia, excGSE263468 | custom | +4.50 per doubling | 0.006 · 0.018 (**matters**) | +2.46 to +5.23; 0.62 | GSE284141 only: 12 AD (PMI 4–84 h), 4 controls (PMI 19–29 h). Dropping control D13 (29 h, microglia 0.4% of the six classes) removes it |
| same | fable5.1; ClawBio | +3.67; +3.36 | 0.019 · 0.12 (candidate) | largest q 0.56; 0.59 | same donors |
| GSE138852's AD effect minus the others', glutamatergic, excGSE263468 | custom | +2.47 | 0.005 · 0.018 (**matters**) | +1.90 to +3.12; 0.09 | 2–8 glutamatergic nuclei per GSE138852 library with custom labels (entorhinal cortex, pooled libraries). fable5.1: q 0.41; ClawBio, with 7–157 per library: q 0.26 |
| GSE303823's AD effect minus the others', glutamatergic, ALL | fable5.1 | −1.72 | 0.012 · 0.12 (candidate) | −2.12 to −1.30; 0.14 | 4 AD and 4 control donors. custom −1.26 (q 0.14), ClawBio −1.62 (q 0.08) |

**Reading.** I set both "matters" verdicts aside, for different reasons:

- **The PMI result fails leaving out one donor.** It hangs on a single control donor, and its controls span only 19–29 hours, so the control slope is barely identified.
- **The GSE138852 result survives leaving out one donor** (largest q 0.09; 96% of the refits keep q < 0.05). I set it aside because it holds with one labelling only and rests on 2–8 glutamatergic nuclei per library in an entorhinal study. The post hoc minimum count of section 1e excludes it by rule.

The candidates are of the same kind. The review's within-study refit made PMI "matter" in ALL, with PMI as a median split and the ten-class log-ratio. The review also recommended treating PMI as continuous, and its own continuous result there was q 0.21–0.43. With the six-class basis and continuous PMI, the ALL result has q 0.06–0.09 within the flag, and 0.30 or more pool-wide.

### 1e. Post hoc: a minimum count per class (added after the review's follow-up, about 14:50 UTC)

**The gap the review found.** Being present in 80% of units, the basis rule, is not the same as having enough nuclei. GSE138852's glutamatergic class passes it while holding 2–8 nuclei per library with custom labels.

**The rule, added post hoc** (20 is the review's example, fixed before refitting): a class is used in a study only if its median count per unit in that study is at least 20. Otherwise that class is missing for every unit of the study. The log-ratio is still computed over all six classes, and limma fits each class on the units it has.

**What it touches.** In the primary data it removes exactly one thing: GSE138852's glutamatergic class with custom labels (median 5.5 per unit in excGSE263468, 14.5 in ALL) and fable5.1 labels (6.5 and 11). ClawBio's labels give a median of at least 20 there.

**A per-unit rule, tried first and rejected.** That rule treats every unit × class cell with fewer than 20 nuclei as missing. It drops units because the class being measured is rare in them, which is selection on the outcome.

- **What it did.** It masked 5–6 GSE263468 units for microglia: Drop-seq libraries, mostly of high-PMI controls with almost no microglia. That made continuous PMI × condition "matter" for microglia in ALL with fable5.1 and ClawBio labels.
- **Why that is an artefact.** It comes from the censoring, and from the Drop-seq / high-PMI confound in GSE263468's controls that the review noted.
- **Where it is.** Its tables are kept in `superseded/tables_min20_perunit_rejected/` and not used.

**Results with the study-level rule** (`tables/*_studymin20.tsv`, `tables/mincount_comparison_studymin20.tsv`; robustness `tables/corr_robustness_studymin20.tsv`):

| What | Labelling (pool) | Class | Version 2 | Study-level minimum: median ≥ 20 nuclei per unit |
|---|---|---|---|---|
| full-data effect | ClawBio (all) | gaba | −0.58, q=0.002 | −0.58, q=0.002 |
| full-data effect | ClawBio (all) | micro | +0.50, q=0.034 | +0.50, q=0.034 |
| full-data effect | ClawBio (exc) | gaba | −0.70, q=0.017 | −0.70, q=0.017 |
| full-data effect | ClawBio (exc) | micro | +0.74, q=0.017 | +0.74, q=0.017 |
| full-data effect | custom (all) | gaba | −0.62, q=0.001 | −0.62, q=0.001 |
| full-data effect | custom (all) | micro | +0.60, q=0.007 | +0.60, q=0.007 |
| full-data effect | custom (exc) | gaba | −0.89, q=0.001 | −0.89, q=0.001 |
| full-data effect | custom (exc) | micro | +1.09, q=0.001 | +1.09, q=0.001 |
| full-data effect | fable5.1 (all) | gaba | −0.61, q=0.001 | −0.61, q=0.001 |
| full-data effect | fable5.1 (all) | micro | +0.53, q=0.023 | +0.53, q=0.022 |
| full-data effect | fable5.1 (exc) | gaba | −0.68, q=0.017 | −0.68, q=0.023 |
| full-data effect | fable5.1 (exc) | micro | +0.82, q=0.013 | +0.82, q=0.008 |
| verdict change: study:GSE138852 | custom (all) | glut | no detectable modification (q 0.348 · 0.496) | not assessable |
| verdict change: study:GSE138852 | custom (exc) | glut | matters (q 0.005 · 0.018) | not assessable |
| verdict change: study:GSE138852 | fable5.1 (all) | glut | no detectable modification (q 0.120 · 0.299) | not assessable |
| verdict change: study:GSE138852 | fable5.1 (exc) | glut | no detectable modification (q 0.412 · 0.486) | not assessable |

**Reading.**

- **GSE138852 glutamatergic.** It becomes "not assessable" with custom and fable5.1 labels, so it is excluded by rule. Its exclusion no longer rests on judgement alone.
- **No other verdict changes.** Of the earlier "matters" verdicts, only custom's PMI result in excGSE263468 is left, and it still fails leaving out one control donor (q 0.62).
- **The finding is unchanged.** The GABAergic and microglia full-data effects stay the same.
- **Glutamatergic, which v2 did not report as a finding, strengthens.** Removing GSE138852's few glutamatergic nuclei makes the glutamatergic decrease in AD stronger in excGSE263468: custom −0.33 → −0.79 (q 0.018), fable5.1 −0.47 → −0.65 (q 0.044). In ALL it stays above q 0.05 (q 0.07–0.08). This comes from a post hoc rule, so it is reported here and not adopted as a finding.

## 2. Sorted material (corrected)

### 2.1 GSE327289 (NeuN−/OLIG2− selected), only for what it can contain

**What GSE327289 holds** (excGSE263468 labellings):

| Class | Median share, GSE327289 (%) | Median share, unsorted studies (%) | Units with zero, GSE327289 (custom; fable5.1; ClawBio) |
|---|---|---|---|
| glutamatergic neuron | 0.0 | 23.4 | 100%; 100%; 100% |
| GABAergic interneuron | 0.0 | 9.5 | 57%; 100%; 100% |
| oligodendrocyte | 0.0 | 40.7 | 88%; 100%; 100% |
| oligodendrocyte precursor cell | 0.0 | 4.9 | 100%; 100%; 100% |
| astrocyte | 3.0 | 11.6 | 0%; 0%; 0% |
| microglial cell (incl. PVM) | 15.0 | 5.1 | 0%; 0%; 0% |
| endothelial cell | 42.9 | 1.0 | 0%; 0%; 0% |
| mural/fibroblast | 20.6 | 0.8 | 0%; 0%; 0% |
| T cell (incl. NK) | 15.3 | 0.0 | 0%; 0%; 0% |
| ependymal cell | 0.0 | 0.0 | 100%; 100%; 100% |

GSE327289 holds no glutamatergic neurons, OPCs or ependymal cells; GABAergic neurons and oligodendrocytes are absent in 57–100% of its units. Only astrocytes and microglia pass the basis rule once GSE327289 is included. Endothelial, mural and T cells are abundant in GSE327289, but zero in some units of the unsorted studies. So GSE327289 is compared on log2(microglia/astrocyte):

| Labelling (pool) | What | AD/control units | AD effect on log2(microglia/astrocyte) [95% CI] | p |
|---|---|---|---|---|
| ClawBio (all) | GSE327289 alone | 16/7 | −0.98 [−2.40, +0.44] | 0.166 |
| ClawBio (all) | unsorted studies (primary) | 44/35 | +0.30 [−0.29, +0.90] | 0.312 |
| ClawBio (all) | unsorted studies + GSE327289 | 60/42 | −0.01 [−0.57, +0.55] | 0.973 |
| ClawBio (all) | GSE327289 minus the unsorted studies | 60/42 | −1.28 [−2.57, +0.00] | 0.051 |
| ClawBio (exc) | GSE327289 alone | 16/7 | −0.98 [−2.40, +0.44] | 0.166 |
| ClawBio (exc) | unsorted studies (primary) | 27/23 | +0.64 [−0.15, +1.43] | 0.108 |
| ClawBio (exc) | unsorted studies + GSE327289 | 43/30 | +0.03 [−0.68, +0.75] | 0.927 |
| ClawBio (exc) | GSE327289 minus the unsorted studies | 43/30 | −1.62 [−3.06, −0.19] | 0.028 |
| custom (all) | GSE327289 alone | 16/7 | −1.40 [−2.36, −0.44] | 0.007 |
| custom (all) | unsorted studies (primary) | 44/35 | +0.47 [−0.16, +1.09] | 0.140 |
| custom (all) | unsorted studies + GSE327289 | 60/42 | +0.01 [−0.53, +0.56] | 0.963 |
| custom (all) | GSE327289 minus the unsorted studies | 60/42 | −1.87 [−3.08, −0.65] | 0.003 |
| custom (exc) | GSE327289 alone | 16/7 | −0.71 [−2.23, +0.81] | 0.341 |
| custom (exc) | unsorted studies (primary) | 27/23 | +1.16 [+0.29, +2.03] | 0.011 |
| custom (exc) | unsorted studies + GSE327289 | 43/30 | +0.46 [−0.33, +1.24] | 0.249 |
| custom (exc) | GSE327289 minus the unsorted studies | 43/30 | −1.87 [−3.44, −0.31] | 0.020 |
| fable5.1 (all) | GSE327289 alone | 16/7 | −0.19 [−1.92, +1.53] | 0.816 |
| fable5.1 (all) | unsorted studies (primary) | 44/35 | +0.35 [−0.24, +0.94] | 0.244 |
| fable5.1 (all) | unsorted studies + GSE327289 | 60/42 | +0.22 [−0.38, +0.81] | 0.471 |
| fable5.1 (all) | GSE327289 minus the unsorted studies | 60/42 | −0.54 [−1.92, +0.84] | 0.437 |
| fable5.1 (exc) | GSE327289 alone | 16/7 | −0.79 [−2.23, +0.66] | 0.271 |
| fable5.1 (exc) | unsorted studies (primary) | 27/23 | +0.74 [−0.06, +1.53] | 0.070 |
| fable5.1 (exc) | unsorted studies + GSE327289 | 43/30 | +0.16 [−0.56, +0.89] | 0.653 |
| fable5.1 (exc) | GSE327289 minus the unsorted studies | 43/30 | −1.52 [−2.98, −0.06] | 0.041 |

**Reading.** In GSE327289's selected fraction, the AD effect on microglia relative to astrocytes points the other way to the unsorted studies, with a size that depends on whose labels are used. GSE327289 alone gives −0.19 (fable5.1, ALL labels) to −1.40 (custom, ALL labels) on the same 16 AD and 7 control donors, and only one of the six GSE327289-only fits has p < 0.05. The interaction is −1.3 to −1.9 log2, p 0.003 to 0.051, with five of six labelling × pool fits; fable5.1 in ALL gives −0.5, p = 0.44.

**GSE327289's "microglia" are plausibly perivascular macrophages.** The authors label no microglia in GSE327289: their immune nuclei are "PVM" (7,172 nuclei). In pseudobulk, their macrophage markers are 2–8 log2 higher and their microglial markers 1–5 log2 lower than in the other studies (B2's review). All three labellings put these nuclei in "microglial cell (incl. PVM)" (custom: 7,655 nuclei, all "Microglia-PVM", a class that does not separate the two). The opposite AD effect therefore plausibly compares perivascular macrophages in GSE327289 with microglia elsewhere. It remains not separable from study.

Including GSE327289 in a pool cancels the unsorted studies' microglia : astrocyte effect. That is what the sort flag does to this pool. It cannot be attributed to sorting as such: GSE327289 is also one study, of another region (inferior temporal cortex) and another cohort.

Version 1's shifts for glutamatergic, GABAergic, OPC, oligodendrocyte and ependymal were the log-ratio turning zero counts and GSE327289's AD/control depth difference into "effects". They are withdrawn.

### 2.2 GSE263468's NeuN+ fraction, paired within donor and region

For each donor × region with both fractions (50 pairs; 57 when also paired on chemistry), the value in the NeuN+ libraries minus the value in the All-nuclei libraries, averaged per donor, is compared AD against control (17 AD and 12 control donors).

| Labelling | Paired on | Pairs | Donors AD/control | Quantity | AD effect, NeuN+ | AD effect, All nuclei | Difference [95% CI] | p (q over the six classes) |
|---|---|---|---|---|---|---|---|---|
| custom | donor × region | 50 | 17/12 | log2(glut/GABA) | +0.42 | +0.26 | +0.15 [−0.06, +0.37] | 0.149 |
| custom | donor × region | 50 | 17/12 | CLR glut | +0.04 | −0.12 | +0.16 [−0.40, +0.72] | 0.561 (0.959) |
| custom | donor × region | 50 | 17/12 | CLR gaba | −0.38 | −0.38 | +0.00 [−0.52, +0.53] | 0.990 (0.990) |
| custom | donor × region | 50 | 17/12 | CLR astro | +0.18 | +0.30 | −0.12 [−1.15, +0.90] | 0.799 (0.959) |
| custom | donor × region | 50 | 17/12 | CLR oligo | +0.05 | +0.37 | −0.32 [−0.96, +0.32] | 0.310 (0.959) |
| custom | donor × region | 50 | 17/12 | CLR opc | −0.24 | −0.35 | +0.11 [−0.38, +0.61] | 0.647 (0.959) |
| custom | donor × region | 50 | 17/12 | CLR micro | +0.34 | +0.17 | +0.17 [−0.56, +0.90] | 0.627 (0.959) |
| custom | donor × region × chemistry | 57 | 17/12 | log2(glut/GABA) | +0.44 | +0.27 | +0.17 [−0.05, +0.39] | 0.117 |
| fable5.1 | donor × region | 50 | 17/12 | log2(glut/GABA) | +0.46 | +0.31 | +0.14 [−0.08, +0.36] | 0.196 |
| fable5.1 | donor × region | 50 | 17/12 | CLR glut | +0.11 | −0.05 | +0.16 [−0.43, +0.74] | 0.582 (0.817) |
| fable5.1 | donor × region | 50 | 17/12 | CLR gaba | −0.34 | −0.36 | +0.02 [−0.53, +0.56] | 0.950 (0.950) |
| fable5.1 | donor × region | 50 | 17/12 | CLR astro | +0.09 | +0.29 | −0.21 [−1.23, +0.82] | 0.681 (0.817) |
| fable5.1 | donor × region | 50 | 17/12 | CLR oligo | −0.08 | +0.38 | −0.46 [−1.10, +0.17] | 0.140 (0.817) |
| fable5.1 | donor × region | 50 | 17/12 | CLR opc | −0.23 | −0.39 | +0.16 [−0.53, +0.84] | 0.637 (0.817) |
| fable5.1 | donor × region | 50 | 17/12 | CLR micro | +0.46 | +0.12 | +0.34 [−0.50, +1.17] | 0.405 (0.817) |
| fable5.1 | donor × region × chemistry | 57 | 17/12 | log2(glut/GABA) | +0.47 | +0.32 | +0.16 [−0.06, +0.38] | 0.153 |
| ClawBio | donor × region | 50 | 17/12 | log2(glut/GABA) | +0.47 | +0.31 | +0.15 [−0.09, +0.39] | 0.198 |
| ClawBio | donor × region | 50 | 17/12 | CLR glut | +0.06 | −0.08 | +0.14 [−0.47, +0.75] | 0.638 (0.765) |
| ClawBio | donor × region | 50 | 17/12 | CLR gaba | −0.41 | −0.39 | −0.01 [−0.58, +0.55] | 0.959 (0.959) |
| ClawBio | donor × region | 50 | 17/12 | CLR astro | +0.10 | +0.35 | −0.26 [−1.25, +0.74] | 0.596 (0.765) |
| ClawBio | donor × region | 50 | 17/12 | CLR oligo | +0.00 | +0.39 | −0.38 [−1.01, +0.24] | 0.215 (0.765) |
| ClawBio | donor × region | 50 | 17/12 | CLR opc | −0.25 | −0.39 | +0.14 [−0.36, +0.64] | 0.564 (0.765) |
| ClawBio | donor × region | 50 | 17/12 | CLR micro | +0.50 | +0.13 | +0.37 [−0.44, +1.18] | 0.347 (0.765) |
| ClawBio | donor × region × chemistry | 57 | 17/12 | log2(glut/GABA) | +0.48 | +0.32 | +0.16 [−0.08, +0.40] | 0.177 |

**Reading.** NeuN+ sorting does not detectably change the AD effect of any class. That includes the neuronal ratio a NeuN sort is meant to preserve. The All-nuclei and NeuN+ material agree within about 0.15 log2 for log2(glutamatergic/GABAergic).

### 2.3 Where version 1's ALL "with sorted material" shift came from

Core-basis effects, adding the sorted material step by step:

| Labelling | Step | glutamatergic neuron | GABAergic interneuron | astrocyte | oligodendrocyte | oligodendrocyte precursor cell | microglial cell (incl. PVM) |
|---|---|---|---|---|---|---|---|
| ClawBio | primary (sorted excluded) | −0.30 | −0.58 | +0.19 | +0.39 | −0.20 | +0.50 |
| ClawBio | + NeuN+ libraries summed into the same donors | −0.30 | −0.61 | +0.17 | +0.40 | −0.18 | +0.52 |
| ClawBio | + 6 donors with NeuN+ libraries only (1 AD) | −0.67 | −0.88 | +0.30 | +0.64 | −0.02 | +0.63 |
| custom | primary (sorted excluded) | −0.29 | −0.62 | +0.14 | +0.37 | −0.20 | +0.60 |
| custom | + NeuN+ libraries summed into the same donors | −0.29 | −0.65 | +0.12 | +0.39 | −0.18 | +0.62 |
| custom | + 5 donors with NeuN+ libraries only (1 AD) | −0.60 | −0.89 | +0.19 | +0.58 | −0.03 | +0.75 |
| fable5.1 | primary (sorted excluded) | −0.24 | −0.61 | +0.18 | +0.38 | −0.23 | +0.53 |
| fable5.1 | + NeuN+ libraries summed into the same donors | −0.24 | −0.63 | +0.15 | +0.39 | −0.21 | +0.54 |
| fable5.1 | + 6 donors with NeuN+ libraries only (1 AD) | −0.62 | −0.90 | +0.28 | +0.63 | −0.04 | +0.64 |

**Reading.**

- Summing each donor's NeuN+ libraries into the donors already analysed moves no effect by more than 0.03.
- The large moves come from the 5–6 GSE263468 donors that have only NeuN+ libraries (1 AD, the rest controls). Their almost purely neuronal composition enters the control mean.
- A naive pool that sums sorted libraries into donors is therefore biased by which donors lack unsorted material, not by sorting.

## 3. How much the result depends on whose labels (corrected)

Same donors in every labelling, apart from one GSE263468 control. The labellings still differ in more than labels: each team ran its own QC (`tables/join_report.tsv`). Differences come from limma on each unit's log-ratio difference between two labellings, with moderated-t intervals.

**Full-data effects by labelling** (six-class basis; log2 [95% CI]; BH q from the log-ratio model, then from propeller as a cross-check):

| Pool | Cell type | custom: log2 [95% CI], q (log-ratio); q (propeller) | fable5.1: log2 [95% CI], q (log-ratio); q (propeller) | ClawBio: log2 [95% CI], q (log-ratio); q (propeller) |
|---|---|---|---|---|
| exc | glutamatergic neuron | −0.33 [−0.93, +0.28], q=0.380; 0.281 | −0.47 [−1.07, +0.14], q=0.259; 0.139 | −0.45 [−1.11, +0.20], q=0.338; 0.197 |
| exc | GABAergic interneuron | −0.89 [−1.38, −0.41], q=0.001; 0.010 | −0.68 [−1.15, −0.20], q=0.017; 0.057 | −0.70 [−1.17, −0.23], q=0.017; 0.062 |
| exc | astrocyte | −0.07 [−0.56, +0.43], q=0.793; 0.810 | +0.08 [−0.40, +0.57], q=0.729; 0.961 | +0.10 [−0.38, +0.59], q=0.809; 0.938 |
| exc | oligodendrocyte | +0.41 [−0.17, +1.00], q=0.328; 0.052 | +0.34 [−0.21, +0.89], q=0.328; 0.139 | +0.36 [−0.24, +0.95], q=0.350; 0.162 |
| exc | oligodendrocyte precursor cell | −0.22 [−0.65, +0.22], q=0.380; 0.474 | −0.10 [−0.52, +0.31], q=0.729; 0.585 | −0.05 [−0.45, +0.35], q=0.810; 0.717 |
| exc | microglial cell (incl. PVM) | +1.09 [+0.54, +1.65], q=0.001; 0.010 | +0.82 [+0.31, +1.33], q=0.013; 0.057 | +0.74 [+0.23, +1.26], q=0.017; 0.092 |
| all | glutamatergic neuron | −0.29 [−0.66, +0.09], q=0.160; 0.200 | −0.24 [−0.63, +0.14], q=0.251; 0.255 | −0.30 [−0.74, +0.15], q=0.222; 0.263 |
| all | GABAergic interneuron | −0.62 [−0.93, −0.31], q=0.001; 0.005 | −0.61 [−0.93, −0.30], q=0.001; 0.006 | −0.58 [−0.89, −0.27], q=0.002; 0.012 |
| all | astrocyte | +0.14 [−0.21, +0.48], q=0.438; 0.501 | +0.18 [−0.15, +0.51], q=0.283; 0.402 | +0.19 [−0.16, +0.54], q=0.272; 0.374 |
| all | oligodendrocyte | +0.37 [−0.06, +0.80], q=0.160; 0.090 | +0.38 [−0.04, +0.80], q=0.133; 0.078 | +0.39 [−0.07, +0.84], q=0.185; 0.097 |
| all | oligodendrocyte precursor cell | −0.20 [−0.46, +0.05], q=0.160; 0.253 | −0.23 [−0.49, +0.04], q=0.133; 0.206 | −0.20 [−0.45, +0.06], q=0.193; 0.263 |
| all | microglial cell (incl. PVM) | +0.60 [+0.22, +0.99], q=0.007; 0.030 | +0.53 [+0.14, +0.91], q=0.023; 0.078 | +0.50 [+0.12, +0.88], q=0.034; 0.084 |

AD/control units: ClawBio all 44/35; ClawBio exc 27/23; custom all 44/35; custom exc 27/23; fable5.1 all 44/35; fable5.1 exc 27/23

**Paired differences between labellings, shared donors:**

| Pool | Pair | Shared donors | r of the six effects | Same sign (of 6) | Cell type | Effect a | Effect b | Difference a − b [95% CI] | q |
|---|---|---|---|---|---|---|---|---|---|
| exc | ClawBio − custom | 50 | 0.97 | 5 | glutamatergic neuron | −0.45 | −0.33 | −0.13 [−0.44, +0.19] | 0.473 |
| exc | ClawBio − custom | 50 | 0.97 | 5 | GABAergic interneuron | −0.70 | −0.89 | +0.19 [+0.07, +0.31] | 0.009 |
| exc | ClawBio − custom | 50 | 0.97 | 5 | astrocyte | +0.10 | −0.07 | +0.17 [−0.00, +0.34] | 0.077 |
| exc | ClawBio − custom | 50 | 0.97 | 5 | oligodendrocyte | +0.36 | +0.41 | −0.05 [−0.21, +0.10] | 0.473 |
| exc | ClawBio − custom | 50 | 0.97 | 5 | oligodendrocyte precursor cell | −0.05 | −0.22 | +0.17 [+0.02, +0.32] | 0.049 |
| exc | ClawBio − custom | 50 | 0.97 | 5 | microglial cell (incl. PVM) | +0.74 | +1.09 | −0.35 [−0.56, −0.14] | 0.009 |
| exc | ClawBio − fable5.1 | 50 | 1.00 | 6 | glutamatergic neuron | −0.45 | −0.47 | +0.01 [−0.56, +0.58] | 0.968 |
| exc | ClawBio − fable5.1 | 50 | 1.00 | 6 | GABAergic interneuron | −0.70 | −0.68 | −0.02 [−0.14, +0.09] | 0.968 |
| exc | ClawBio − fable5.1 | 50 | 1.00 | 6 | astrocyte | +0.10 | +0.08 | +0.02 [−0.12, +0.16] | 0.968 |
| exc | ClawBio − fable5.1 | 50 | 1.00 | 6 | oligodendrocyte | +0.36 | +0.34 | +0.01 [−0.14, +0.17] | 0.968 |
| exc | ClawBio − fable5.1 | 50 | 1.00 | 6 | oligodendrocyte precursor cell | −0.05 | −0.10 | +0.05 [−0.10, +0.21] | 0.968 |
| exc | ClawBio − fable5.1 | 50 | 1.00 | 6 | microglial cell (incl. PVM) | +0.74 | +0.82 | −0.07 [−0.27, +0.12] | 0.968 |
| exc | custom − fable5.1 | 50 | 0.98 | 5 | glutamatergic neuron | −0.33 | −0.47 | +0.14 [−0.28, +0.55] | 0.509 |
| exc | custom − fable5.1 | 50 | 0.98 | 5 | GABAergic interneuron | −0.89 | −0.68 | −0.21 [−0.34, −0.09] | 0.008 |
| exc | custom − fable5.1 | 50 | 0.98 | 5 | astrocyte | −0.07 | +0.08 | −0.15 [−0.35, +0.05] | 0.194 |
| exc | custom − fable5.1 | 50 | 0.98 | 5 | oligodendrocyte | +0.41 | +0.34 | +0.07 [−0.11, +0.25] | 0.509 |
| exc | custom − fable5.1 | 50 | 0.98 | 5 | oligodendrocyte precursor cell | −0.22 | −0.10 | −0.12 [−0.26, +0.02] | 0.183 |
| exc | custom − fable5.1 | 50 | 0.98 | 5 | microglial cell (incl. PVM) | +1.09 | +0.82 | +0.27 [+0.01, +0.54] | 0.124 |
| all | ClawBio − custom | 79 | 0.99 | 6 | glutamatergic neuron | −0.30 | −0.29 | −0.01 [−0.22, +0.20] | 0.909 |
| all | ClawBio − custom | 79 | 0.99 | 6 | GABAergic interneuron | −0.58 | −0.62 | +0.04 [−0.05, +0.12] | 0.817 |
| all | ClawBio − custom | 79 | 0.99 | 6 | astrocyte | +0.19 | +0.14 | +0.06 [−0.05, +0.16] | 0.795 |
| all | ClawBio − custom | 79 | 0.99 | 6 | oligodendrocyte | +0.39 | +0.37 | +0.02 [−0.06, +0.09] | 0.909 |
| all | ClawBio − custom | 79 | 0.99 | 6 | oligodendrocyte precursor cell | −0.20 | −0.20 | +0.01 [−0.06, +0.07] | 0.909 |
| all | ClawBio − custom | 79 | 0.99 | 6 | microglial cell (incl. PVM) | +0.50 | +0.60 | −0.11 [−0.19, −0.02] | 0.114 |
| all | ClawBio − fable5.1 | 79 | 1.00 | 6 | glutamatergic neuron | −0.30 | −0.24 | −0.05 [−0.25, +0.14] | 0.880 |
| all | ClawBio − fable5.1 | 79 | 1.00 | 6 | GABAergic interneuron | −0.58 | −0.61 | +0.03 [−0.04, +0.10] | 0.880 |
| all | ClawBio − fable5.1 | 79 | 1.00 | 6 | astrocyte | +0.19 | +0.18 | +0.02 [−0.09, +0.12] | 0.903 |
| all | ClawBio − fable5.1 | 79 | 1.00 | 6 | oligodendrocyte | +0.39 | +0.38 | +0.01 [−0.09, +0.10] | 0.912 |
| all | ClawBio − fable5.1 | 79 | 1.00 | 6 | oligodendrocyte precursor cell | −0.20 | −0.23 | +0.03 [−0.05, +0.11] | 0.880 |
| all | ClawBio − fable5.1 | 79 | 1.00 | 6 | microglial cell (incl. PVM) | +0.50 | +0.53 | −0.03 [−0.13, +0.08] | 0.880 |
| all | custom − fable5.1 | 79 | 1.00 | 6 | glutamatergic neuron | −0.29 | −0.24 | −0.04 [−0.17, +0.08] | 0.840 |
| all | custom − fable5.1 | 79 | 1.00 | 6 | GABAergic interneuron | −0.62 | −0.61 | −0.00 [−0.07, +0.06] | 0.879 |
| all | custom − fable5.1 | 79 | 1.00 | 6 | astrocyte | +0.14 | +0.18 | −0.04 [−0.18, +0.09] | 0.840 |
| all | custom − fable5.1 | 79 | 1.00 | 6 | oligodendrocyte | +0.37 | +0.38 | −0.01 [−0.11, +0.09] | 0.879 |
| all | custom − fable5.1 | 79 | 1.00 | 6 | oligodendrocyte precursor cell | −0.20 | −0.23 | +0.02 [−0.06, +0.10] | 0.840 |
| all | custom − fable5.1 | 79 | 1.00 | 6 | microglial cell (incl. PVM) | +0.60 | +0.53 | +0.08 [−0.02, +0.18] | 0.722 |

**Reading.**

- **ALL.** The three labellings agree: r = 0.99–1.00, all six signs the same, no class differing at q < 0.05.
- **excGSE263468.** fable5.1 and ClawBio are interchangeable (r = 1.00). The custom labels make the GABAergic effect stronger by about 0.2 log2 (q ≈ 0.01 against both) and the microglia effect stronger by 0.27–0.35 log2 (q 0.009 against ClawBio, 0.12 against fable5.1).
- **Why custom differs is not determined.** It is not GSE303823's striatal-marker neurons: they sit entirely in DLB/PDD donors, outside the contrast (`tables/gse303823_neuron_check.tsv`).
- **What a reader should take.** The direction of the finding does not depend on whose labels are used. Its size in excGSE263468 depends somewhat on them, and so does whether it reaches q < 0.05 in a smaller pool. Version 1 reported this as up to 5 of 10 classes. With t intervals and the six-class basis it is up to 3 of 6 classes: custom against ClawBio differ in GABAergic, OPC and microglia, custom against fable5.1 in GABAergic only, and fable5.1 against ClawBio in none.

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

| Pool | Class | Labelling | Units with zero | Median share AD (%) | Median share control (%) |
|---|---|---|---|---|---|
| all | endothelial cell | ClawBio | 22% | 0.30 | 0.22 |
| all | endothelial cell | custom | 23% | 0.29 | 0.22 |
| all | endothelial cell | fable5.1 | 28% | 0.33 | 0.22 |
| all | ependymal cell | ClawBio | 100% | 0.00 | 0.00 |
| all | ependymal cell | custom | 78% | 0.00 | 0.00 |
| all | ependymal cell | fable5.1 | 67% | 0.00 | 0.00 |
| all | T cell (incl. NK) | ClawBio | 70% | 0.00 | 0.00 |
| all | T cell (incl. NK) | custom | 53% | 0.00 | 0.00 |
| all | T cell (incl. NK) | fable5.1 | 39% | 0.03 | 0.03 |
| all | mural/fibroblast | ClawBio | 22% | 0.35 | 0.47 |
| all | mural/fibroblast | custom | 16% | 0.48 | 0.48 |
| all | mural/fibroblast | fable5.1 | 15% | 0.35 | 0.46 |
| exc | endothelial cell | ClawBio | 12% | 1.06 | 1.10 |
| exc | endothelial cell | custom | 6% | 0.61 | 0.40 |
| exc | endothelial cell | fable5.1 | 2% | 1.03 | 0.99 |
| exc | ependymal cell | ClawBio | 100% | 0.00 | 0.00 |
| exc | ependymal cell | custom | 86% | 0.00 | 0.00 |
| exc | ependymal cell | fable5.1 | 88% | 0.00 | 0.00 |
| exc | T cell (incl. NK) | ClawBio | 52% | 0.00 | 0.07 |
| exc | T cell (incl. NK) | custom | 38% | 0.01 | 0.04 |
| exc | T cell (incl. NK) | fable5.1 | 34% | 0.02 | 0.07 |
| exc | mural/fibroblast | ClawBio | 4% | 0.79 | 1.07 |
| exc | mural/fibroblast | custom | 0% | 0.71 | 0.66 |
| exc | mural/fibroblast | fable5.1 | 0% | 0.86 | 1.11 |

### 4.3 Study as a covariate, against study as random

**The primary model, and its cross-check.** The primary model has study as a fixed covariate. The cross-check is a DerSimonian–Laird random-effects meta-analysis of per-study estimates, with Hartung–Knapp–Sidik–Jonkman intervals on k − 1 degrees of freedom:

| Pool | Cell type | custom: covariate model; random effects [95% HKSJ CI], I² | fable5.1: covariate model; random effects [95% HKSJ CI], I² | ClawBio: covariate model; random effects [95% HKSJ CI], I² |
|---|---|---|---|---|
| exc | glutamatergic neuron | −0.33; −0.29 [−2.27, +1.68], 77% | −0.47; −0.55 [−1.39, +0.30], 24% | −0.45; −0.46 [−1.89, +0.97], 57% |
| exc | GABAergic interneuron | −0.89; −0.87 [−1.75, +0.02], 37% | −0.68; −0.74 [−1.81, +0.34], 66% | −0.70; −0.72 [−1.73, +0.29], 60% |
| exc | astrocyte | −0.07; −0.12 [−1.14, +0.90], 46% | +0.08; +0.11 [−0.74, +0.96], 17% | +0.10; +0.20 [−0.60, +0.99], 0% |
| exc | oligodendrocyte | +0.41; +0.37 [−1.09, +1.84], 69% | +0.34; +0.26 [−1.16, +1.68], 68% | +0.36; +0.20 [−1.22, +1.62], 60% |
| exc | oligodendrocyte precursor cell | −0.22; −0.24 [−0.94, +0.46], 22% | −0.10; −0.14 [−0.51, +0.24], 0% | −0.05; −0.06 [−0.50, +0.38], 0% |
| exc | microglial cell (incl. PVM) | +1.09; +1.00 [−0.32, +2.32], 67% | +0.82; +0.87 [−0.27, +2.00], 60% | +0.74; +0.81 [−0.28, +1.91], 45% |
| all | glutamatergic neuron | −0.29; −0.37 [−1.01, +0.28], 33% | −0.24; −0.29 [−1.30, +0.72], 62% | −0.30; −0.36 [−1.23, +0.51], 49% |
| all | GABAergic interneuron | −0.62; −0.62 [−1.29, +0.05], 49% | −0.61; −0.60 [−1.31, +0.10], 53% | −0.58; −0.56 [−1.20, +0.08], 46% |
| all | astrocyte | +0.14; +0.10 [−0.40, +0.61], 4% | +0.18; +0.18 [−0.32, +0.69], 6% | +0.19; +0.25 [−0.18, +0.68], 0% |
| all | oligodendrocyte | +0.37; +0.34 [−0.67, +1.34], 63% | +0.38; +0.26 [−0.62, +1.15], 56% | +0.39; +0.23 [−0.69, +1.14], 52% |
| all | oligodendrocyte precursor cell | −0.20; −0.24 [−0.51, +0.03], 0% | −0.23; −0.28 [−0.56, −0.01], 0% | −0.20; −0.20 [−0.54, +0.14], 10% |
| all | microglial cell (incl. PVM) | +0.60; +0.73 [−0.06, +1.52], 53% | +0.53; +0.66 [−0.24, +1.57], 61% | +0.50; +0.63 [−0.16, +1.42], 49% |

Studies: exc: GSE138852,GSE243292,GSE284141,GSE303823 (k = 4); all: GSE138852,GSE243292,GSE263468,GSE284141,GSE303823 (k = 5)

**Reading.** The point estimates agree with the covariate model. But with only four or five studies and moderate heterogeneity (I² 37–67% for GABAergic and microglia), no interval excludes 0. The finding holds for these donors. It is not established as something every study would show.

### 4.4 GSE263468's library mix

GSE263468's units sum libraries from three regions and three chemistries, in proportions that differ between AD and control donors. Refitting with GSE263468 as donor × region × chemistry units, with region and chemistry terms and donor as a block (* p < 0.05):

| Labelling | Fit | glutamatergic neuron | GABAergic interneuron | astrocyte | oligodendrocyte | oligodendrocyte precursor cell | microglial cell (incl. PVM) |
|---|---|---|---|---|---|---|---|
| ClawBio | GSE263468 alone, donor-summed | −0.12 | −0.45* | +0.30 | +0.42 | −0.37* | +0.21 |
| ClawBio | GSE263468 alone, library groups + region + chemistry, donor block | −0.22 | −0.33 | +0.25 | +0.46 | −0.26 | +0.09 |
| ClawBio | ALL pool, donor-summed (primary) | −0.30 | −0.58* | +0.19 | +0.39 | −0.20 | +0.50* |
| ClawBio | ALL pool, GSE263468 as library groups + its region + chemistry, donor block | −0.32 | −0.49* | +0.19 | +0.42* | −0.17 | +0.37 |
| custom | GSE263468 alone, donor-summed | −0.14 | −0.43* | +0.23 | +0.39 | −0.33* | +0.28 |
| custom | GSE263468 alone, library groups + region + chemistry, donor block | −0.25 | −0.31 | +0.25 | +0.43 | −0.22 | +0.11 |
| custom | ALL pool, donor-summed (primary) | −0.29 | −0.62* | +0.14 | +0.37 | −0.20 | +0.60* |
| custom | ALL pool, GSE263468 as library groups + its region + chemistry, donor block | −0.32 | −0.51* | +0.17 | +0.39 | −0.17 | +0.43* |
| fable5.1 | GSE263468 alone, donor-summed | −0.07 | −0.41* | +0.22 | +0.40 | −0.36* | +0.21 |
| fable5.1 | GSE263468 alone, library groups + region + chemistry, donor block | −0.14 | −0.29 | +0.16 | +0.41 | −0.30 | +0.16 |
| fable5.1 | ALL pool, donor-summed (primary) | −0.24 | −0.61* | +0.18 | +0.38 | −0.23 | +0.53* |
| fable5.1 | ALL pool, GSE263468 as library groups + its region + chemistry, donor block | −0.24 | −0.50* | +0.15 | +0.39 | −0.22 | +0.43* |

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

| Pool | Labelling | Flag | Half | RMS distance from full data (log2) | Random subsets: median · 95th percentile | p |
|---|---|---|---|---|---|---|
| all | ClawBio | apoe4 | e4_carrier | 0.37 | 0.42 · 0.77 | 0.628 |
| all | ClawBio | apoe4 | no_e4 | 0.18 | 0.21 · 0.36 | 0.622 |
| all | ClawBio | sex | female | 0.46 | 0.26 · 0.50 | 0.077 |
| all | ClawBio | sex | male | 0.21 | 0.15 · 0.27 | 0.169 |
| all | ClawBio | study:GSE138852 | without | 0.08 | 0.05 · 0.10 | 0.173 |
| all | ClawBio | study:GSE243292 | without | 0.08 | 0.06 · 0.12 | 0.270 |
| all | ClawBio | study:GSE263468 | without | 0.15 | 0.14 · 0.25 | 0.469 |
| all | ClawBio | study:GSE284141 | without | 0.06 | 0.09 · 0.16 | 0.776 |
| all | ClawBio | study:GSE287652 | without | 0.00 | 0.09 · 0.17 | 1.000 |
| all | ClawBio | study:GSE303823 | without | 0.13 | 0.06 · 0.12 | 0.022 |
| exc | ClawBio | apoe4 | no_e4 | 0.64 | 0.69 · 0.93 | 0.821 |
| exc | ClawBio | sex | female | 0.47 | 0.38 · 0.63 | 0.274 |
| exc | ClawBio | sex | male | 0.25 | 0.21 · 0.36 | 0.309 |
| exc | ClawBio | study:GSE138852 | without | 0.18 | 0.11 · 0.19 | 0.079 |
| exc | ClawBio | study:GSE243292 | without | 0.16 | 0.13 · 0.24 | 0.354 |
| exc | ClawBio | study:GSE284141 | without | 0.20 | 0.20 · 0.34 | 0.492 |
| exc | ClawBio | study:GSE287652 | without | 0.00 | 0.19 · 0.35 | 1.000 |
| exc | ClawBio | study:GSE303823 | without | 0.24 | 0.12 · 0.22 | 0.020 |
| all | custom | apoe4 | e4_carrier | 0.33 | 0.38 · 0.69 | 0.633 |
| all | custom | apoe4 | no_e4 | 0.18 | 0.20 · 0.35 | 0.583 |
| all | custom | sex | female | 0.41 | 0.25 · 0.48 | 0.117 |
| all | custom | sex | male | 0.18 | 0.15 · 0.24 | 0.262 |
| all | custom | study:GSE138852 | without | 0.07 | 0.05 · 0.10 | 0.233 |
| all | custom | study:GSE243292 | without | 0.09 | 0.06 · 0.11 | 0.221 |
| all | custom | study:GSE263468 | without | 0.15 | 0.14 · 0.25 | 0.444 |
| all | custom | study:GSE284141 | without | 0.07 | 0.09 · 0.15 | 0.761 |
| all | custom | study:GSE287652 | without | 0.00 | 0.09 · 0.17 | 1.000 |
| all | custom | study:GSE303823 | without | 0.11 | 0.06 · 0.12 | 0.067 |
| exc | custom | apoe4 | no_e4 | 0.66 | 0.70 · 1.03 | 0.699 |
| exc | custom | sex | female | 0.48 | 0.38 · 0.60 | 0.197 |
| exc | custom | sex | male | 0.24 | 0.20 · 0.33 | 0.272 |
| exc | custom | study:GSE138852 | without | 0.25 | 0.10 · 0.19 | 0.013 |
| exc | custom | study:GSE243292 | without | 0.16 | 0.14 · 0.24 | 0.358 |
| exc | custom | study:GSE284141 | without | 0.18 | 0.20 · 0.35 | 0.592 |
| exc | custom | study:GSE287652 | without | 0.00 | 0.20 · 0.36 | 1.000 |
| exc | custom | study:GSE303823 | without | 0.21 | 0.13 · 0.25 | 0.096 |
| all | fable5.1 | apoe4 | e4_carrier | 0.38 | 0.40 · 0.77 | 0.571 |
| all | fable5.1 | apoe4 | no_e4 | 0.20 | 0.20 · 0.36 | 0.491 |
| all | fable5.1 | sex | female | 0.41 | 0.25 · 0.50 | 0.121 |
| all | fable5.1 | sex | male | 0.17 | 0.15 · 0.25 | 0.311 |
| all | fable5.1 | study:GSE138852 | without | 0.08 | 0.05 · 0.11 | 0.153 |
| all | fable5.1 | study:GSE243292 | without | 0.08 | 0.06 · 0.12 | 0.232 |
| all | fable5.1 | study:GSE263468 | without | 0.15 | 0.14 · 0.25 | 0.404 |
| all | fable5.1 | study:GSE284141 | without | 0.08 | 0.09 · 0.16 | 0.642 |
| all | fable5.1 | study:GSE287652 | without | 0.00 | 0.09 · 0.17 | 1.000 |
| all | fable5.1 | study:GSE303823 | without | 0.14 | 0.06 · 0.12 | 0.010 |
| exc | fable5.1 | apoe4 | no_e4 | 0.60 | 0.71 · 0.98 | 0.875 |
| exc | fable5.1 | sex | female | 0.38 | 0.39 · 0.63 | 0.529 |
| exc | fable5.1 | sex | male | 0.19 | 0.21 · 0.36 | 0.614 |
| exc | fable5.1 | study:GSE138852 | without | 0.13 | 0.10 · 0.20 | 0.278 |
| exc | fable5.1 | study:GSE243292 | without | 0.16 | 0.14 · 0.26 | 0.384 |
| exc | fable5.1 | study:GSE284141 | without | 0.23 | 0.19 · 0.33 | 0.297 |
| exc | fable5.1 | study:GSE287652 | without | 0.00 | 0.18 · 0.32 | 1.000 |
| exc | fable5.1 | study:GSE303823 | without | 0.21 | 0.12 · 0.23 | 0.096 |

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
- **The astrocyte test** is a donor-level re-estimate of a signal selected in these data. Its p-values are not confirmatory: the hypothesis was chosen after B1 saw the signal, on clusters drawn from the same nuclei by pipelines that could see condition.
- **The Lamp5 test (Addendum B)** is post hoc in the same way, selected by B1 from about 340 cluster tests. Its Sst and Vip reading was noticed while doing it, and is descriptive only.
- **Not done.**
  - sccomp and scCODA, which would be better count models (`methods.md`).
  - A random-library-split calibration for library-level flags; the review offered deleting it as the alternative, and that was done.
  - An equivalence test.
  - Subtype-level analysis.
  - The authors' own labels as a fourth labelling.
- **speckle.** speckle could not be installed in the container; propeller was re-implemented from its source. The review confirmed the re-implementation is identical to speckle's own functions (max difference 2e-14).

## Addendum A. Astrocytes: the GFAP-high share (B1's signal): a candidate

**Status: a candidate, not a finding.** The two teams' versions are the same donors measured with two clusterings (per-donor shares correlate at r = 0.55, B1's review), so they are **not independent evidence**. **The test is a donor-level re-estimate of a signal selected in these data. Its p-values are not confirmatory: the hypothesis was chosen after B1 saw the signal, on clusters drawn from the same nuclei by pipelines that could see condition.** What it can show:

- the cluster-level signal holds when each donor counts once, so it is not cell-level pseudoreplication;
- it does not rest on any single donor (leave-one-donor-out in B1's review);
- with custom's clusters, three whole-donor AD donors carry about a third of it (A.2).

Its design was fixed in the log at 13:40 UTC, before it was computed. That does not make it confirmatory, because the hypothesis itself came from these data.

**What was tested.** The share of a donor's astrocytes in the GFAP-high state, AD against control, at donor level with study as a covariate. Clusters:

- **custom:** cell state "Astrocyte GFAP-high" (cluster 8) against every other astrocyte state (cluster 7 "protoplasmic", and 303 "reactive CHI3L1+" nuclei of one GSE303823 sample);
- **fable5.1:** "Astrocyte (GFAP-high)" (cluster 11) against all other astrocytes (clusters 10 and 14 "protoplasmic-like", and cluster 37 "GFAP-high; stress/IEG-high").

These are exactly B1's clusters (`tables/astro_label_by_cluster.tsv`). The secondary definition, which counts fable5.1's cluster 37 as GFAP-high, gives identical results, because cluster 37 holds no nucleus of an AD or control donor. ClawBio's labels have one astrocyte class. Its clustering has one large and three small astrocyte clusters; two of the small ones are donor-defined, and none shows an AD shift (B1's review).

**Scope.** Pool: excGSE263468. No team's ALL labels split astrocytes this way: custom ALL has one astrocyte state, and fable5.1 ALL marks only 679 nuclei GFAP-high. Units: donors with at least 20 astrocytes.

**Full data** (OLS t intervals):

| Teams' clusters | Data | AD/control donors | Log-ratio GFAP-high : other astrocytes, log2 [95% t CI], p | Share, percentage points [95% t CI], p | Quasi-binomial, log2, p |
|---|---|---|---|---|---|
| custom | sorted excluded (primary) | 27/23 | +3.01 [+0.97, +5.05], p=0.005 | +29.3 [+10.3, +48.3], p=0.003 | +1.67, p=0.048 |
| custom | GSE327289 included (B1's setting) | 30/26 | +2.27 [+0.28, +4.27], p=0.026 | +23.4 [+4.5, +42.2], p=0.016 | +1.60, p=0.043 |
| fable5.1 | sorted excluded (primary) | 27/23 | +1.04 [+0.34, +1.74], p=0.005 | +15.0 [+5.1, +25.0], p=0.004 | +0.65, p=0.017 |
| fable5.1 | GSE327289 included (B1's setting) | 35/29 | +0.90 [+0.34, +1.46], p=0.002 | +13.4 [+5.2, +21.5], p=0.002 | +0.66, p=0.006 |

**Reading.** The GFAP-high share is higher in AD with both teams' clusters, on every scale. The custom log-ratio is large and wide because some donors have almost no GFAP-high astrocytes, so its share and quasi-binomial estimates are the steadier figures. With GSE327289 included, B1's setting, the shares reproduce B1's +23 and +13 percentage points.

Per study, the effect is positive in GSE138852, GSE284141 and GSE303823. It is negative in GSE243292, which has 2 controls (`tables/astro_models.tsv`).

**Flags.** The pre-specified rule of version 1 (`tables/astro_flags.md`, `astro_verdicts.tsv`): sex and the three testable study leave-outs "do not matter detectably". APOE4, chemistry and region are not separable; age, PMI and the GSE243292 and GSE287652 leave-outs are not assessable. With the corrected within-study interaction:

| Teams' clusters | Flag | Studies holding every cell (units) | Interaction log2 [95% CI] | p | Detectable at 80% power | Verdict (revised rule) |
|---|---|---|---|---|---|---|
| custom | sex: AD effect at male minus at female | GSE138852,GSE284141,GSE303823 (AD female=11; AD male=8; Control female=4; Control male=7) | +5.52 [−0.02, +11.07] | 0.051 | 7.83 | no detectable modification |
| custom | apoe4: AD effect at e4_carrier minus at no_e4 | none (AD no_e4=0; AD e4_carrier=0; Control no_e4=0; Control e4_carrier=0) | –  | – | – | not separable |
| custom | chemistry: AD effect at other minus at 10x_v3 | none (AD 10x_v3=0; AD other=0; Control 10x_v3=0; Control other=0) | –  | – | – | not separable |
| custom | region: AD effect at other minus at frontal | none (AD frontal=0; AD other=0; Control frontal=0; Control other=0) | –  | – | – | not separable |
| custom | study:GSE138852: AD effect in GSE138852 minus in the others | GSE138852 (AD=3, Control=3) | +2.44 [−2.83, +7.70] | 0.356 | 7.48 | no detectable modification |
| custom | study:GSE243292: AD effect in GSE243292 minus in the others | GSE243292 (AD=8, Control=2) | −5.05 [−10.00, −0.10] | 0.046 | 7.03 | not assessable |
| custom | study:GSE284141: AD effect in GSE284141 minus in the others | GSE284141 (AD=12, Control=4) | +0.18 [−4.10, +4.46] | 0.933 | 6.08 | no detectable modification |
| custom | study:GSE287652: AD effect in GSE287652 minus in the others | GSE287652 (AD=0, Control=10) | –  | – | – | not assessable |
| custom | study:GSE303823: AD effect in GSE303823 minus in the others | GSE303823 (AD=4, Control=4) | +2.10 [−2.64, +6.85] | 0.376 | 6.74 | no detectable modification |
| fable5.1 | sex: AD effect at male minus at female | GSE138852,GSE284141,GSE303823 (AD female=11; AD male=8; Control female=4; Control male=7) | −0.46 [−2.63, +1.71] | 0.661 | 3.06 | no detectable modification |
| fable5.1 | apoe4: AD effect at e4_carrier minus at no_e4 | none (AD no_e4=0; AD e4_carrier=0; Control no_e4=0; Control e4_carrier=0) | –  | – | – | not separable |
| fable5.1 | chemistry: AD effect at other minus at 10x_v3 | none (AD 10x_v3=0; AD other=0; Control 10x_v3=0; Control other=0) | –  | – | – | not separable |
| fable5.1 | region: AD effect at other minus at frontal | none (AD frontal=0; AD other=0; Control frontal=0; Control other=0) | –  | – | – | not separable |
| fable5.1 | study:GSE138852: AD effect in GSE138852 minus in the others | GSE138852 (AD=3, Control=3) | −0.00 [−1.83, +1.83] | 0.999 | 2.61 | no detectable modification |
| fable5.1 | study:GSE243292: AD effect in GSE243292 minus in the others | GSE243292 (AD=8, Control=2) | −1.72 [−3.43, −0.01] | 0.048 | 2.43 | not assessable |
| fable5.1 | study:GSE284141: AD effect in GSE284141 minus in the others | GSE284141 (AD=12, Control=4) | +0.12 [−1.35, +1.60] | 0.866 | 2.10 | no detectable modification |
| fable5.1 | study:GSE287652: AD effect in GSE287652 minus in the others | GSE287652 (AD=0, Control=10) | –  | – | – | not assessable |
| fable5.1 | study:GSE303823: AD effect in GSE303823 minus in the others | GSE303823 (AD=4, Control=4) | +1.31 [−0.29, +2.91] | 0.105 | 2.28 | no detectable modification |

**Reading.** No flag modifies the GFAP-high shift detectably. Power on this log-ratio scale is low: detectable interactions of 2–8 log2.

**Two alternative explanations.**

- **Dissection.** GFAP-high astrocytes are typical of white matter and the glia limitans, so a difference in how much white matter the AD and control samples contain would produce the same signal. Checked in A.2 with the oligodendrocyte share as a proxy.
- **Annotation.** The two teams' annotation steps could see the metadata. B1's clusters are data-driven, but their boundaries were drawn by those pipelines. Not checked.

### A.2 Checks after B1's review

Added at about 14:30 UTC, after the review of B1 (`analyses/review/B1_structure_review.md`). Run locally on the same unit tables (`scripts/16_astro_checks.R`; `tables/astro_checks.tsv`). These checks were chosen after both reviews, so they are post hoc. Three were asked for:

1. leave one study out;
2. the donor's oligodendrocyte share (of the six core classes, same team's labels) as a covariate, as a proxy for white matter in the dissection;
3. the three AD donors whose astrocytes sit 98–100% in custom's GFAP-high cluster (GSE303823 ADD_5, GSE138852 AD1_AD2, GSE284141 D04) left out.

Checks 2 and 3 are also run together.

| Teams' clusters | Check | AD/control donors | GFAP-high share, AD − control, pp [95% CI], p | Log-ratio, log2, p | Quasi-binomial, log2, p | Oligodendrocyte share: slope per 10 points, p |
|---|---|---|---|---|---|---|
| custom | all donors (as in the addendum) | 27/23 | +29.3 [+10.3, +48.3], p=0.003 | +3.01, p=0.005 | +1.67, p=0.048 |  |
| custom | leave out GSE138852 | 24/20 | +22.7 [+1.2, +44.1], p=0.039 | +2.56, p=0.031 | +1.34, p=0.130 |  |
| custom | leave out GSE243292 | 19/21 | +39.8 [+17.4, +62.2], p=<0.001 | +4.01, p=0.002 | +2.75, p=0.016 |  |
| custom | leave out GSE284141 | 15/19 | +29.1 [+5.5, +52.7], p=0.018 | +2.95, p=0.032 | +1.09, p=0.226 |  |
| custom | leave out GSE303823 | 23/19 | +25.5 [+3.9, +47.0], p=0.022 | +2.49, p=0.013 | +1.52, p=0.086 |  |
| custom | + oligodendrocyte share as covariate | 27/23 | +18.6 [+1.3, +35.9], p=0.035 | +2.03, p=0.041 | +1.13, p=0.101 | +8.8 pp, p=<0.001 |
| custom | without the 3 whole-donor AD donors | 24/23 | +19.8 [+2.6, +37.0], p=0.025 | +1.61, p=0.030 | +0.66, p=0.305 |  |
| custom | without them, + oligodendrocyte share | 24/23 | +10.9 [−3.9, +25.8], p=0.145 | +0.86, p=0.174 | +0.45, p=0.402 | +8.0 pp, p=<0.001 |
| fable5.1 | all donors (as in the addendum) | 27/23 | +15.0 [+5.1, +25.0], p=0.004 | +1.04, p=0.005 | +0.65, p=0.017 |  |
| fable5.1 | leave out GSE138852 | 24/20 | +14.6 [+3.0, +26.3], p=0.015 | +1.04, p=0.015 | +0.59, p=0.050 |  |
| fable5.1 | leave out GSE243292 | 19/21 | +20.2 [+8.6, +31.9], p=0.001 | +1.38, p=0.002 | +0.86, p=0.008 |  |
| fable5.1 | leave out GSE284141 | 15/19 | +13.4 [+0.4, +26.4], p=0.044 | +1.00, p=0.044 | +0.32, p=0.251 |  |
| fable5.1 | leave out GSE303823 | 23/19 | +11.3 [+1.7, +20.9], p=0.022 | +0.72, p=0.018 | +0.73, p=0.017 |  |
| fable5.1 | + oligodendrocyte share as covariate | 27/23 | +10.8 [+1.7, +19.8], p=0.021 | +0.73, p=0.024 | +0.55, p=0.031 | +4.6 pp, p=<0.001 |
| fable5.1 | without the 3 whole-donor AD donors | 24/23 | +15.5 [+4.9, +26.2], p=0.005 | +1.09, p=0.006 | +0.62, p=0.032 |  |
| fable5.1 | without them, + oligodendrocyte share | 24/23 | +11.7 [+2.3, +21.2], p=0.016 | +0.81, p=0.017 | +0.57, p=0.032 | +4.8 pp, p=<0.001 |

**Reading.**

- **custom's clusters: fragile.**
  - The share effect survives each check on its own (p ≤ 0.039).
  - With the whole-donor AD donors removed and the oligodendrocyte share adjusted for, it falls to +10.9 points [−3.9, +25.8], p = 0.15.
  - The count-weighted quasi-binomial version is already non-significant without GSE138852, GSE284141 or GSE303823 (p 0.09–0.23), without the three whole-donor donors (p 0.31), or with the oligodendrocyte covariate (p 0.10).
- **Why my leave-one-study-out p-values differ from the review's** (custom 0.10–0.12 there, 0.018–0.039 here on the share). The review's test included GSE327289 and permuted labels within study, while this one excludes GSE327289 and uses OLS with study as a covariate. Under the count model my results agree with the review's: custom is not robust to leaving out one study.
- **fable5.1's clusters: smaller and steadier.**
  - +11 to +20 percentage points, with p ≤ 0.044 on the share and log-ratio in every check, including both adjustments together (+11.7, p = 0.016).
  - Its quasi-binomial version loses significance only without GSE284141 (p 0.25).
  - The three whole-donor donors do not drive it: without them it is +15.5 points.
- **Oligodendrocyte share** predicts the GFAP-high share strongly in both versions: +8.8 and +4.6 points per 10 points of oligodendrocyte share, p < 0.001. Adjusting for it removes about a third of custom's effect and a quarter of fable5.1's. The oligodendrocyte share may itself shift with AD (neuron loss raises glial shares), so this is a sensitivity analysis, not a correction.
- **Not seen in independent donors.** In GSE263468's 28 donors, the only donors not in this pool, a finer split of the ALL custom clustering gives −5 points, p 0.53 (B1's review). That analysis is exploratory, at a different clustering resolution, and I did not rerun it.

### A.3 Conclusion, restated

**The higher GFAP-high astrocyte share in AD is a candidate, not a finding.**

- **Where it comes from.** It is seen in one set of donors, the four excGSE263468 studies with both conditions, measured with two teams' clusterings. Those two versions are not independent evidence.
- **custom's version** does not survive removing three donors whose astrocytes that cluster absorbs whole, together with adjusting for white-matter content. It is also not robust to leaving out a single study under a count model.
- **fable5.1's version** is smaller, about +11 to +15 percentage points, and survives every check here. It still partly tracks the oligodendrocyte share.
- **Replication.** It has not been seen in GSE263468's independent donors.
- **Next.** An independent test needs other donors, and astrocyte states defined the same way in them.

## Addendum B. Lamp5 share of GABAergic neurons (B1's post hoc candidate)

**Status: post hoc, selected from about 340 tests. This is a donor-level re-estimate of a signal selected in these data, not a confirmation.**

- **How it was selected.** B1 picked custom ALL cluster 25 (Lamp5 interneurons) after the fact, among about 340 cluster tests (349 in B1's `cluster_donor_level_tests_all.tsv`: 171 AD, 178 sex).
- **Why the p-values are not confirmatory.** They come from the same nuclei, labelled by pipelines that could see condition.
- **The labellings are not independent evidence.** All four share their donors.
- **When the design was fixed.** In the log at 14:30 UTC. The additions prompted by B1's reviewer were fixed at 15:05 UTC, before any Lamp5 model was fitted.
- **How it was run.** Locally (scripts 18–20), with no NEMO jobs.

**Verdict: the data favour relative sparing of Lamp5 over a Lamp5 gain, and the shift itself depends on the labelling.**

- **Measured outside GABAergic neurons, Lamp5 does not rise.** It is flat against glutamatergic neurons, against all neurons, against the six-class nuclei and in a ten-part log-ratio basis.
- **What falls is Sst, and less clearly Vip.** The rise of Lamp5's share within GABAergic neurons is the arithmetic consequence.
- **The within-GABAergic rise depends on the labelling.** It is +3.8 percentage points with custom's clusters and +2.3 to +2.7 with MapMyCells and fable5.1 (p 0.07–0.10). With ClawBio it is +0.3, although ClawBio's LAMP5 nuclei are 85% the same nuclei.

**What was tested.**

- **Data.** The ALL pool, unsorted primary data only (GSE263468's NeuN+ libraries and GSE327289 excluded). AD against control per B1's flags.
- **Unit.** A donor with at least 50 GABAergic nuclei. Each of the GABAergic nuclei is assigned to Lamp5, Pvalb, Sst, Vip or other (`tables/lamp5_label_map.tsv`).
- **Model.** OLS `~ study + condition`, with t intervals.

All three teams' labels resolve Lamp5:

| Labelling | Lamp5 | GABAergic set |
|---|---|---|
| custom clusters | `cell_type` "Lamp5" = cluster 25, B1's cluster (Chandelier counted as other) | custom's GABAergic class |
| custom MapMyCells | `mmc_subclass` Lamp5 + Lamp5 Lhx6, per nucleus | `mmc_class` "Neuronal: GABAergic" |
| fable5.1 | `cell_type_fine` "Lamp5" | fable5.1's inhibitory class |
| ClawBio | `fine_celltype` containing "LAMP5" (BMP7, RELN, ADAMTS20, LHX6 types) | ClawBio's inhibitory class |

### B.1 The re-estimate

| Labelling | Basis | AD/control donors | Lamp5 share of GABAergic, AD − control, pp [95% CI], p | Log-ratio Lamp5 : other GABAergic, log2 [95% CI], p | Quasi-binomial, log2, p |
|---|---|---|---|---|---|
| custom clusters | primary (unsorted) | 41/32 | +3.8 [+1.0, +6.6], p=0.010 | +0.37 [+0.08, +0.66], p=0.014 | +0.43, p=<0.001 |
| custom MapMyCells | primary (unsorted) | 43/35 | +2.3 [−0.4, +5.1], p=0.096 | +0.19 [−0.07, +0.44], p=0.152 | +0.20, p=0.033 |
| fable5.1 | primary (unsorted) | 41/32 | +2.7 [−0.3, +5.6], p=0.074 | +0.17 [−0.07, +0.41], p=0.159 | +0.23, p=0.010 |
| ClawBio | primary (unsorted) | 41/33 | +0.3 [−2.4, +3.0], p=0.807 | −0.06 [−0.36, +0.23], p=0.676 | +0.13, p=0.167 |
| custom clusters | B1's basis (GSE263468 sorted kept), all studies | 42/36 | +3.7 [+1.2, +6.2], p=0.004 | | |
| custom clusters | B1's basis (GSE263468 sorted kept), B1's five studies | 42/27 | +3.7 [+1.2, +6.2], p=0.004 | | |

**Reading.**

- **custom's clusters reproduce B1's size:** +3.8 percentage points, against B1's +3.9.
  - The p of 0.010 is that of a hypothesis chosen in these data. Multiplied by the 35 AD tests in custom ALL, it is 0.35.
  - B1's reviewer's bounds on B1's own p of 0.0006 reproduce: 0.0006 × 35 = 0.021, and 0.0006 × 171 = 0.10. With the screen's own p of 0.002 they are 0.07 and 0.34.
  - On B1's basis, with GSE263468's sorted nuclei kept, the estimate is +3.7, p = 0.004.
- **The other labellings give smaller shifts.** MapMyCells gives +2.3 and fable5.1 +2.7 (p 0.10 and 0.07), and ClawBio +0.3.
  - The count model (quasi-binomial), which weights large donors more, reaches p < 0.05 for MapMyCells and fable5.1, but not for ClawBio.
- **It is the same population** (`tables/lamp5_label_crosstab.tsv`, step 20; the 619,760 nuclei both teams keep). Of custom's cluster-25 nuclei, 91% are ClawBio LAMP5; of ClawBio's LAMP5 nuclei, 85% are custom Lamp5 (most of the rest custom Vip). Only the boundary of the population differs between the two labellings. That a 10–15% boundary difference on the same nuclei removes the shift shows how fragile it is.

**Per study** (AD − control in the Lamp5 share, percentage points; p where both groups have at least 2 donors; `tables/md_lamp5_studies.md`):

| Study | AD/control donors (custom) | Lamp5 nuclei, custom (share of all) | custom clusters | custom MapMyCells | fable5.1 | ClawBio |
|---|---|---|---|---|---|---|
| GSE138852 | 1/2 | 62 (1%) | +24.1 | +12.1 (p 0.204) | +16.2 (p 0.086) | −0.1 (p 0.992) |
| GSE243292 | 7/2 | 1,098 (16%) | +4.5 (p 0.358) | +2.2 (p 0.574) | +4.0 (p 0.304) | −1.6 (p 0.662) |
| GSE263468 | 17/11 | 1,912 (28%) | +1.0 (p 0.607) | +0.1 (p 0.955) | −0.7 (p 0.735) | −1.0 (p 0.590) |
| GSE284141 | 12/4 | 2,562 (38%) | +3.4 (p 0.029) | +3.1 (p 0.028) | +3.4 (p 0.050) | +2.0 (p 0.009) |
| GSE287652 | 0/9 | 310 (5%) | – | – | – | – |
| GSE303823 | 4/4 | 883 (13%) | +6.1 (p 0.272) | +3.3 (p 0.621) | +5.3 (p 0.480) | +4.8 (p 0.515) |
| Studies with a positive difference | | | 5/5 | 5/5 | 4/5 | 2/5 |

- **"GSE263468 holds 65% of the cluster's nuclei" (B1's reviewer)** is true only with its NeuN+ sorted libraries: 7,687 of GSE263468's 10,818 cluster-25 nuclei are sorted.
  - In the unsorted primary data, GSE263468 holds 28% and GSE284141 38%. GSE263468 is still the largest study by donors (28 of 73).
  - In the unsorted data, GSE263468 alone gives +1.0 (p 0.61). With its sorted nuclei kept it gives +1.4 (p 0.34; 18 AD, 15 controls).
  - B1's +2.3 (p 0.07) is on B1's own units and permutation test. I have not reproduced it, and I do not know what accounts for the difference.
- **Five positive studies out of five** holds for custom's clusters and MapMyCells. The two-sided sign-test p is 0.06, as the reviewer says, and with custom's clusters GSE138852 contributes one AD donor. fable5.1 gives 4 of 5, ClawBio 2 of 5.
- **GSE284141 is the only study where the shift reaches p ≤ 0.05 on its own** (12 AD, 4 controls): +2.0 to +3.4, p 0.009–0.050, in all four labellings.

### B.2 A Lamp5 gain, or a loss of the other inhibitory types?

Shares within GABAergic neurons cannot tell these apart: if Sst and Vip neurons are lost, Lamp5's share rises with no Lamp5 gain. The table places each subtype in six frames of reference (AD − control, study as covariate; `tables/lamp5_full.tsv`). The first two are within GABAergic neurons; the other four are against references outside them:

1. **Share of GABAergic.** Percentage points.
2. **CLR within GABAergic.** The log-ratio to the geometric mean of the subtypes.
   - "Other" is a part only where its median count per unit is at least 20: MapMyCells and ClawBio. For custom's clusters and fable5.1 it holds Chandelier cells only or nothing.
3. **Against glutamatergic neurons.**
4. **Share of all neurons.**
5. **Share of the six-class nuclei.** The six classes are the main analysis's basis.
6. **Ten-part CLR.** The six classes with GABAergic split into its subtypes.

Frames 3 to 6 are in log2. Frames 3 and 4 leave out GSE138852 where its median glutamatergic count per unit is below 20 (section 1e's rule: custom clusters and fable5.1). MapMyCells has no six-class basis of its own, so frames 5 and 6 are not given for it. The "all GABAergic" row in the ten-part column is the six-class CLR of section 1, refitted on these units.

| Labelling | Subtype | share of GABAergic, pp | CLR within GABAergic, log2 | against glutamatergic, log2 | share of all neurons, log2 | share of six-class nuclei, log2 | ten-part CLR (six classes, GABAergic split), log2 |
|---|---|---|---|---|---|---|---|
| custom clusters | Lamp5 | +3.8 (0.010) | +0.28 (0.018) | +0.02 (0.930) | +0.06 (0.720) | −0.17 (0.357) | −0.01 (0.923) |
| custom clusters | Pvalb | +2.7 (0.160) | +0.21 (0.155) | −0.16 (0.393) | −0.11 (0.456) | −0.24 (0.315) | −0.09 (0.663) |
| custom clusters | Sst | −3.5 (0.062) | −0.30 (0.047) | −0.48 (0.037) | −0.44 (0.030) | −0.75 (<0.001) | −0.59 (0.001) |
| custom clusters | Vip | −3.0 (0.234) | −0.19 (0.184) | −0.37 (0.104) | −0.32 (0.088) | −0.64 (0.012) | −0.49 (0.007) |
| custom clusters | all GABAergic | – | – | −0.22 (0.179) | −0.17 (0.126) | −0.47 (0.005) | −0.46 (0.001) |
| custom MapMyCells | Lamp5 | +2.3 (0.096) | +0.16 (0.141) | −0.01 (0.968) | +0.05 (0.744) | – | – |
| custom MapMyCells | Pvalb | +1.1 (0.517) | +0.09 (0.476) | −0.08 (0.687) | −0.02 (0.898) | – | – |
| custom MapMyCells | Sst | −2.4 (0.164) | −0.16 (0.215) | −0.33 (0.158) | −0.27 (0.115) | – | – |
| custom MapMyCells | Vip | −1.2 (0.421) | −0.12 (0.290) | −0.28 (0.170) | −0.23 (0.132) | – | – |
| custom MapMyCells | other | +0.2 (0.875) | +0.03 (0.768) | −0.13 (0.504) | −0.08 (0.606) | – | – |
| custom MapMyCells | all GABAergic | – | – | −0.15 (0.379) | −0.09 (0.303) | – | – |
| fable5.1 | Lamp5 | +2.7 (0.074) | +0.15 (0.141) | −0.14 (0.492) | −0.10 (0.532) | −0.26 (0.051) | −0.13 (0.223) |
| fable5.1 | Pvalb | +2.9 (0.081) | +0.21 (0.022) | −0.10 (0.531) | −0.06 (0.602) | −0.20 (0.213) | −0.07 (0.583) |
| fable5.1 | Sst | −4.6 (0.010) | −0.37 (0.016) | −0.54 (0.034) | −0.50 (0.024) | −0.78 (<0.001) | −0.65 (<0.001) |
| fable5.1 | Vip | −0.9 (0.587) | +0.00 (0.959) | −0.21 (0.231) | −0.17 (0.197) | −0.41 (0.004) | −0.28 (0.011) |
| fable5.1 | all GABAergic | – | – | −0.21 (0.202) | −0.17 (0.133) | −0.37 (0.002) | −0.40 (0.001) |
| ClawBio | Lamp5 | +0.3 (0.807) | −0.01 (0.912) | −0.28 (0.296) | −0.23 (0.239) | −0.42 (0.007) | −0.26 (0.034) |
| ClawBio | Pvalb | +0.3 (0.833) | +0.02 (0.888) | −0.26 (0.196) | −0.20 (0.142) | −0.39 (0.026) | −0.24 (0.103) |
| ClawBio | Sst | −4.0 (0.024) | −0.26 (0.099) | −0.53 (0.078) | −0.47 (0.041) | −0.66 (0.002) | −0.51 (0.006) |
| ClawBio | Vip | −1.7 (0.278) | −0.11 (0.268) | −0.38 (0.098) | −0.33 (0.040) | −0.51 (<0.001) | −0.36 (0.002) |
| ClawBio | other | +5.1 (0.031) | +0.36 (0.031) | +0.09 (0.683) | +0.14 (0.400) | −0.04 (0.828) | +0.11 (0.553) |
| ClawBio | all GABAergic | – | – | −0.21 (0.254) | −0.16 (0.141) | −0.35 (0.005) | −0.37 (0.003) |

**Reading.**

- **Within GABAergic neurons, the pattern is the one B1's reviewer described.** With custom's clusters: Lamp5 +3.8, Pvalb +2.7, Sst −3.5 and Vip −3.0 percentage points. The reviewer's figures, on B1's basis, are Pvalb +3.4, Sst −3.1 and Vip −4.2. This part of the table cannot separate the two readings.
- **Against references outside GABAergic neurons, Lamp5 does not rise in any labelling.**
  - With custom's clusters it is +0.02 against glutamatergic neurons, +0.06 as a share of all neurons, −0.17 as a share of the six-class nuclei, and −0.01 in the ten-part basis.
  - Across labellings the range is −0.42 to +0.06 log2. No labelling gives a positive value with p < 0.05.
  - With ClawBio, Lamp5 even falls against the six-class nuclei (−0.42, p 0.007) and in the ten-part basis (−0.26, p 0.034).
  - A gain as large as the within-GABAergic shift (+0.37 log2 with custom's clusters) lies outside custom's 95% intervals against the six-class nuclei (upper bound +0.19) and in the ten-part basis (+0.25). Against all neurons and against glutamatergic neurons, the intervals just include it (upper bounds +0.41 and +0.44).
- **Sst falls in every labelling and every frame:** within GABAergic neurons and against every reference outside them. Outside them it falls by −0.27 to −0.78 log2, with p < 0.05 in 11 of 14 fits.
- **Vip falls clearly against the six-class nuclei and in the ten-part basis:** −0.28 to −0.64, p ≤ 0.012, with all three teams' labels. Against all neurons the fall is weaker: −0.17 to −0.33, p 0.04–0.20.
- **Pvalb holds against neurons:** −0.02 to −0.26 against glutamatergic and all neurons, none with p < 0.05. Against the six-class nuclei, only ClawBio's falls (−0.39, p 0.026).
- **All GABAergic neurons together** fall by −0.09 to −0.17 against all neurons (p 0.13–0.30), and by −0.35 to −0.47 against the six-class nuclei (p ≤ 0.005). The latter is smaller than section 1's −0.58 to −0.62, because here units need at least 50 GABAergic nuclei and the fit is OLS, not limma.
- **Under the rule fixed at 15:05 UTC, the reading is relative sparing.** Lamp5 is flat against references outside GABAergic neurons while Sst and Vip fall. More precisely, Lamp5 and Pvalb hold while Sst and Vip lose ground. A Lamp5 gain is not supported.
- **Limits of this reading.**
  - Every reference here is itself compositional, and there are no absolute cell counts. "Flat against glutamatergic neurons and against the six-class nuclei" is the best anchor these data offer. It does not show that Lamp5 cell numbers are unchanged.
  - The Sst and Vip pattern was noticed here, after the fact. It is descriptive, and I report it without adopting it as a finding. It is in line with published reports of Sst interneuron vulnerability in AD, which I have not checked here.

### B.3 Leave one study out, and the flags

| Labelling | Share, AD − control, pp: range over the five leave-outs | Largest p (share) | Leave-outs with p < 0.05 (share) | Log-ratio, log2: range | Quasi-binomial: leave-outs with p < 0.05 |
|---|---|---|---|---|---|
| custom clusters | +2.8 to +6.3 (largest without GSE263468) | 0.045 | 5/5 | +0.28 to +0.66 | 5/5 |
| custom MapMyCells | +1.5 to +4.3 (largest without GSE263468) | 0.283 | 1/5 | +0.11 to +0.40 | 2/5 |
| fable5.1 | +1.6 to +5.7 (largest without GSE263468) | 0.272 | 1/5 | +0.10 to +0.45 | 4/5 |
| ClawBio | −0.3 to +1.5 (largest without GSE263468) | 0.948 | 0/5 | −0.14 to +0.05 | 1/5 |

- **custom's clusters hold in every leave-out** (p ≤ 0.045). The estimate is largest without GSE263468 (+6.3).
- **MapMyCells and fable5.1 reach p < 0.05 only without GSE263468.**
- **ClawBio shows nothing in any leave-out.**

**Flags** (the corrected within-study interaction, as in section 1; lme with a donor random intercept where a donor has units at both levels; `tables/md_lamp5_flags.md` has all four labellings in full):

| Flag: interaction | Studies (units per cell, custom) | custom: share interaction, pp [95% CI], p | Detectable at 80% power, pp (custom) | Verdict, share · log-ratio: custom; MapMyCells; fable5.1; ClawBio |
|---|---|---|---|---|
| sex: AD effect at male minus at female | GSE263468,GSE284141,GSE303823 (AD female=21; AD male=12; Control female=5; Control male=14) | +3.8 [−2.7, +10.4], p=0.245 | 9.3 | none · none; none · none; none · none; none · none |
| apoe4: AD effect at e4_carrier minus at no_e4 | GSE263468 (AD no_e4=7; AD e4_carrier=10; Control no_e4=9; Control e4_carrier=2) | +2.2 [−7.7, +12.1], p=0.651 | 14.1 | not assessable · not assessable; none · none; not assessable · not assessable; not assessable · not assessable |
| chemistry: AD effect at other minus at 10x_v3 | GSE263468 (AD 10x_v3=7; AD other=14; Control 10x_v3=5; Control other=8) | −5.1 [−15.2, +4.9], p=0.230 | 13.5 | none · none; none · none; none · none; none · none |
| region: AD effect at other minus at frontal | GSE263468 (AD frontal=14; AD other=14; Control frontal=10; Control other=6) | −2.5 [−9.5, +4.5], p=0.455 | 9.9 | none · none; none · none; none · none; none · none |
| age_continuous: change in AD effect per 10 years | GSE263468,GSE284141 (AD=29; Control=15) | +1.0 [−2.2, +4.3], p=0.535 | 4.6 | none · none; none · none; none · none; none · none |
| pmi_continuous: change in AD effect per doubling of PMI | GSE263468,GSE284141 (AD=29; Control=15) | −0.2 [−3.2, +2.8], p=0.900 | 4.3 | none · none; none · none; none · none; none · none |
| study:GSE138852: AD effect in GSE138852 minus in the others | GSE138852 (in study: AD=1, Control=2) |  |  | not assessable · not assessable; not assessable · not assessable; not assessable · not assessable; not assessable · not assessable |
| study:GSE243292: AD effect in GSE243292 minus in the others | GSE243292 (in study: AD=7, Control=2) | +0.8 [−8.2, +9.9], p=0.856 | 12.9 | not assessable · not assessable; not assessable · not assessable; not assessable · not assessable; not assessable · not assessable |
| study:GSE263468: AD effect in GSE263468 minus in the others | GSE263468 (in study: AD=17, Control=11) | −5.3 [−10.9, +0.2], p=0.060 | 7.9 | none · candidate; none · none; candidate · candidate; none · none |
| study:GSE284141: AD effect in GSE284141 minus in the others | GSE284141 (in study: AD=12, Control=4) | −0.4 [−7.4, +6.5], p=0.902 | 9.9 | none · none; none · none; none · none; none · none |
| study:GSE303823: AD effect in GSE303823 minus in the others | GSE303823 (in study: AD=4, Control=4) | +2.8 [−5.3, +10.8], p=0.498 | 11.5 | none · none; none · none; none · none; none · none |

- **No flag "matters" with any labelling.**
- **The one candidate is GSE263468 × condition.** With custom's clusters and fable5.1, the AD effect is 5–6 percentage points smaller in GSE263468 than in the other studies. It is 4.2 smaller with MapMyCells and 2.6 with ClawBio. It is a candidate with fable5.1 on both the share and the log-ratio (p 0.027 and 0.014), and with custom's clusters on the log-ratio only (p 0.036). This is the weakness B1's reviewer pointed to.
- **Power.**
  - **Categorical flags and study leave-outs** detect only modifications of 8–15 percentage points, two to four times the effect, so their nulls exclude only reversals.
  - **Age and PMI, continuous,** detect about 4–5 percentage points per 10 years or per doubling, about the size of the effect. They are informative only where the variable spreads within study: through GSE263468, where age is nearly collinear with condition (section 4.4), and through GSE284141, which has 4 controls.
- **APOE4 is not assessable** with three of the four labellings: only two control donors in GSE263468 carry ε4.

### B.4 Could it be produced artificially?

AD − control in the Lamp5 share, percentage points, p (AD/control units); `tables/md_lamp5_artefacts.md` also gives the log-ratio and the quasi-binomial:

| Check | Term | custom clusters | custom MapMyCells | fable5.1 | ClawBio |
|---|---|---|---|---|---|
| all donors (primary) | AD | +3.8, p=0.010 (41/32) | +2.3, p=0.096 (43/35) | +2.7, p=0.074 (41/32) | +0.3, p=0.807 (41/33) |
| + log2 GABAergic count | AD | +3.5, p=0.016 (41/32) | +2.2, p=0.110 (43/35) | +2.4, p=0.100 (41/32) | +0.2, p=0.889 (41/33) |
| + log2 GABAergic count | log2 GABAergic count | −0.7, p=0.231 (41/32) | −0.8, p=0.126 (43/35) | −1.2, p=0.052 (41/32) | −0.7, p=0.245 (41/33) |
| units with >= 200 GABAergic nuclei | AD | +4.0, p=<0.001 (33/22) | +1.9, p=0.160 (35/24) | +2.8, p=0.033 (33/21) | +1.2, p=0.300 (33/21) |
| + log2 donor median genes per nucleus | AD | +4.0, p=0.007 (41/32) | +2.7, p=0.053 (43/35) | +2.9, p=0.057 (41/32) | +0.8, p=0.584 (41/33) |
| + log2 donor median genes per nucleus | log2 median genes | +1.0, p=0.452 (41/32) | +2.0, p=0.103 (43/35) | +1.1, p=0.426 (41/32) | +1.9, p=0.124 (41/33) |
| + log2 median genes + median % mitochondrial | AD | +3.6, p=0.020 (41/32) | +2.3, p=0.124 (43/35) | +2.2, p=0.165 (41/32) | +0.5, p=0.716 (41/33) |
| + log2 median genes + median % mitochondrial | median % mitochondrial | +0.8, p=0.439 (41/32) | +0.9, p=0.371 (43/35) | +1.4, p=0.185 (41/32) | +0.5, p=0.648 (41/33) |
| GSE263468 alone, donors | AD | +1.0, p=0.607 (17/11) | +0.1, p=0.955 (17/12) | −0.7, p=0.735 (17/11) | −1.0, p=0.590 (17/11) |
| GSE263468, donor x region x chemistry units, + region + chemistry | AD | +1.8, p=0.279 (35/20) | +0.9, p=0.539 (38/21) | +0.7, p=0.672 (35/20) | +0.3, p=0.817 (35/20) |
| GSE263468, donor x region x chemistry units, + region + chemistry | BA17 (V1) vs BA9, within donor | −3.3, p=0.055 (35/20) | −3.8, p=0.009 (38/21) | −5.9, p=0.003 (35/20) | −4.8, p=0.004 (35/20) |
| GSE263468, donor x region x chemistry units, + region + chemistry | BA7 vs BA9, within donor | +0.6, p=0.755 (35/20) | −0.6, p=0.703 (38/21) | −2.0, p=0.306 (35/20) | −1.8, p=0.291 (35/20) |
| GSE263468, BA9 only, + chemistry | AD | +3.8, p=0.104 (16/12) | +1.9, p=0.401 (17/13) | +2.5, p=0.322 (16/12) | +0.6, p=0.789 (16/12) |
| all studies, GSE263468 as donor x region x chemistry units + its region + chemistry | AD | +3.7, p=0.005 (59/41) | +2.5, p=0.049 (64/44) | +2.7, p=0.039 (59/41) | +0.8, p=0.471 (59/42) |

- **Few nuclei: no.**
  - The donor's GABAergic count does not predict its Lamp5 share: −0.7 to −1.2 percentage points per doubling, p ≥ 0.05.
  - Adjusting for it leaves the AD effect in place.
  - Units with at least 200 GABAergic nuclei give custom +4.0 (p < 0.001) and fable5.1 +2.8 (p 0.033).
- **Library quality: no.** Donor median genes per nucleus and median mitochondrial percentage do not predict the share (p ≥ 0.10). Adjusting for them moves the AD estimate by at most 0.5 percentage points.
- **Region (BA9 against BA17): no, it works the other way.**
  - **Within donor, V1 (BA17) has a lower Lamp5 share than BA9** in every labelling: −3.3 to −5.9 percentage points, p 0.003–0.055.
  - **AD donors' GSE263468 material is more often V1:** 20% of their GABAergic nuclei, against 7% for controls.
  - **So region lowers GSE263468's donor-level AD effect; it cannot produce it.** With custom's clusters, modelling region and chemistry moves GSE263468's estimate from +1.0 to +1.8, and BA9 alone gives +3.8 (p 0.10), the cross-study size. With the other labellings, BA9 alone gives +0.6 to +2.5.
  - **Region explains part of GSE263468's weakness, not all of it.** GSE263468's AD effect is also an age contrast (section 4.4).
- **All studies, with GSE263468 as region × chemistry units:** custom +3.7 (p 0.005), MapMyCells +2.5 (p 0.049), fable5.1 +2.7 (p 0.039), ClawBio +0.8 (p 0.47).

### B.5 Conclusion, restated

**Post hoc, selected from about 340 tests. A donor-level re-estimate of a signal selected in these data, not a confirmation.**

- **What holds.** With custom's clusters, AD donors have a higher Lamp5 share of their GABAergic neurons: +3.8 percentage points.
  - This survives leaving out any study, the count model, the donor's GABAergic count, library quality, and region and chemistry.
  - It is not cell-level pseudoreplication.
- **What does not.**
  - Its size depends on whose labels are used. MapMyCells and fable5.1 give about two-thirds of it, without p < 0.05 on the share. ClawBio gives none, with mostly the same nuclei.
  - In GSE263468, the study with the most donors, it is weak in the unsorted data. Region accounts for part of that.
- **Which reading the data favour.** Not a Lamp5 gain. Against glutamatergic neurons, all neurons and the six-class nuclei, Lamp5 holds while Sst, and less clearly Vip, lose ground. The data favour relative sparing of Lamp5 (and Pvalb), within the limit that every reference is compositional.
- **Status: not a finding.** If B1 keeps the observation, the more accurate wording is "Sst and Vip interneurons lose ground in AD donors while Lamp5 and Pvalb hold". That wording is itself post hoc and descriptive.
- **Next.** An independent test needs other donors, with subtypes counted against a reference outside GABAergic neurons, chosen in advance.

## Reply to the review

I accept findings 1a, 1b, 1c, 1d, 2, 3, 4, 5, 6, 7 and 8, and the corrections above follow them. Where I depart from the review, or add to it:

1. **GSE303823 and striatal neurons (finding 5).**
   - **Agreed:**
     - the recorded region of GSE303823 is prefrontal cortex;
     - my version 1 sentences about "striatal and ventricular tissue" and "GSE303823's striatal neurons" were wrong where they bear on this analysis;
     - ClawBio has no ependymal label.
   - **Not agreed: "nothing supports GSE303823's striatal neurons".** The deposit does hold a population with striatal medium-spiny markers (PPP1R1B, DRD1, DRD2, PENK): custom's "MSN-like striatal" cell state, fable5.1's "Neuron (unresolved)", and our Azimuth run all found it. It sits entirely in DLB and PDD donors: 0 nuclei in AD and control donors, and up to 2,986 per DLB donor (`tables/gse303823_neuron_check.tsv`). So it is real but outside the contrast, and the review's conclusion that it does not affect this analysis stands.
2. **The PMI interaction (finding 2).** I agree the interaction must be tested within study, and I followed the review's own recommendation to treat PMI as continuous, centred within study. I did not rerun the median split.
   - **In ALL**, with the six-class basis, PMI does not reach q < 0.05 within its flag (0.06–0.09) or pool-wide (0.30 or more). That is consistent with the review's own continuous result (q 0.21–0.43).
   - **Where PMI does cross the revised rule** (excGSE263468, custom labels; candidate with the other two), it rests on one control donor, GSE284141_D13 (section 1d).
   - **So I report PMI as the review recommends,** as an unresolved candidate. My reason is the narrower one: too few controls with recorded PMI. The review's chemistry confound may also apply, but it is not what these data show here.
3. **Calibration (finding 3).** The review's option of redrawing random subsets as library-level splits within donor would keep the brief's calibration for library-level flags. I took the other option it offered and deleted it, because the interaction already answers the same question. The brief asked for the calibration, so this is a departure from the brief, made on the review's advice.
4. **"Every null verdict sits at a power that could only detect a reversal" (finding 4).** This holds for the categorical flags and the study leave-outs. In ALL, the continuous age and PMI tests could detect 0.5–0.7 log2 per 10 years or per doubling. That is about the size of the finding, but only where the variable spreads by about one unit within study. PMI spans several doublings in GSE263468, but less than one among GSE284141's controls. Those two nulls are therefore informative mainly through GSE263468 (the review's follow-up).
5. **The meta-analysis (finding 7).** The review found that the GABAergic random-effects interval excludes 0 with custom labels. With the six-class basis it includes 0 with every labelling. This strengthens the review's point rather than contradicting it.

## Hand-back: what changed in the conclusions

1. **The finding is firmer within these data, weaker as a generalisation.**
   - **Within these donors.** With the log-ratio built only over classes present in every unit, lower GABAergic and higher microglial shares in AD reach q < 0.05 with every labelling in both pools. In version 1 that was so only for some.
   - **Across studies.** Treating study as random, no interval excludes 0. Modelling GSE263468's region and chemistry mix also weakens the ALL microglia effect.
2. **"No flag matters" now comes with its power, and two exceptions that do not hold up.**
   - The tests could only see modifications of about 1.2–3 log2.
   - The two "matters" verdicts under the revised within-study rule are custom-label-only. The PMI one fails leaving out one control donor. The GSE138852 glutamatergic one survives leaving out any donor, but holds with one labelling only and rests on 2–8 nuclei per library; a post hoc study-level minimum count excludes it by rule.
3. **The sort conclusions are replaced.**
   - **GSE327289.** It now matters only for microglia relative to astrocytes, opposite to the unsorted studies and not separable from study. Its immune nuclei are plausibly perivascular macrophages, not microglia (B2's review). Version 1's other five class shifts were artefacts of the log-ratio.
   - **NeuN+ within donor.** It changes nothing.
   - **The OPC flip.** It came from NeuN+-only control donors, not from sorting.
4. **Label dependence is smaller.**
   - In ALL, the three labellings agree.
   - In excGSE263468, the custom labels make the two main effects 0.2–0.35 log2 stronger than the other two teams'.
5. **New, a candidate: the GFAP-high astrocyte share is higher in AD** with custom's and fable5.1's clusters (+29 and +15 percentage points, p ≈ 0.004). This is a donor-level re-estimate of a signal selected in the same data B1 used; its p-values are not confirmatory, and the two teams' versions are the same donors, not independent evidence. custom's version does not survive removing three whole-donor AD donors together with adjusting for oligodendrocyte share (+11, p = 0.15). fable5.1's survives every check (+11 to +20) but tracks white-matter content. It was not seen in GSE263468's independent donors.
6. **New, Addendum B: B1's post hoc Lamp5 candidate is relative sparing, not a gain; not a finding.** It was selected from about 340 tests; this is a donor-level re-estimate of a signal selected in these data, not a confirmation.
   - **The re-estimate.** With custom's clusters, the Lamp5 share of AD donors' GABAergic neurons is +3.8 percentage points (p 0.010).
     - It is robust to leaving out a study, to the GABAergic count, to library quality and to region.
     - Region works against it: V1 has a lower Lamp5 share, and AD donors contribute more V1 material.
   - **It depends on the labelling.** MapMyCells and fable5.1 give +2.3 to +2.7 (p 0.07–0.10), and ClawBio +0.3, on 85–91% the same nuclei.
   - **The reading.** Against glutamatergic neurons, all neurons and the six-class nuclei, Lamp5 is flat, while Sst (in every labelling) and Vip lose ground. The data favour relative sparing of Lamp5 and Pvalb as Sst and Vip decline, within the limit that every reference is compositional.
