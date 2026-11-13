# F5: did the NeuN sort of GSE263468 capture every kind of neuron evenly?

Agent F5 of the fast track, 2026-11-13, 11:44 to 13:25 UTC. NEMO: `results/sort_audit/fasttrack/positive/`. Local copy: `/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/positive/`. Spec: section 7 of `docs/spec/2026-11-13-sort-audit-design.md`; research: R3.

## 0. Fixed before any label was read

All of these were written to `RULES.md` at 11:56 UTC, before `harvest/READY` existed. The addendum for the other teams' labels (rules 22 to 25) was written at 13:00 UTC, before those labels were tabulated by fraction. No value was changed after a result was seen.

| What | Value | Source |
|---|---|---|
| Labels, primary | Custom team's per-cell MapMyCells SEA-AD subclass (`cus_mmc_subclass`). Parent: excitatory against inhibitory. Supertype: exploratory | brief; spec 7.2 |
| Checks | F2's per-cell MapMyCells labels (every nucleus); fable5.1 `fab_fine`; clawbio `cla_fine` (curated, not blind) | Mrinal, 12:55 UTC |
| Target set | Broad class from the same labelling is excitatory or inhibitory neuron; no confidence cut (sensitivity: subclass probability ≥ 0.5) | spec 7.3 |
| Quality | ≥ 300 genes and ≤ 5% counts on the 13 protein-coding mitochondrial genes; repeated at ≥ 500 genes | spec 7.2, 6.2 |
| Unit | Donor × region × chemistry; libraries summed; **≥ 200 target-set cells on each side** | spec 7.5; value mine |
| Assessable subtype | Median over donors of its **unsorted** count ≥ 5 (decided without looking at the sorted side) | value mine |
| Half-count | 0.5 added to every count before logs (crumblr's default) | spec 7.2 |
| Estimand | log2 relative capture: per donor, the mean over its units of CLR(sorted) − CLR(unsorted); mean over donors; minus the abundance-weighted median over subtypes (weights: unsorted shares) | spec 7.1, 7.5 |
| Intervals | 95% t over donors (D − 1 df); delete-one-donor jackknife; leave-one-out range | plan 4 |
| Margin and verdict | Relative capture 1/2. BH at q = 0.05 within label level and stratum on the test of "relative capture = 1/2"; captured / depleted / inconclusive; stated only where the t and jackknife verdicts agree | spec 7.2 |
| Positive control | Each glial class against neurons, same estimator. Pass: upper 95% limit below 1/10 for oligodendrocytes, their precursors, microglia and astrocytes, in the 10x stratum | spec 7.4 |
| Presence | Each donor thinned to 1,000 target-set cells (10x) or 300 (Drop-seq), 100 draws; present with ≥ 10 cells in ≥ 3 donors | spec 7.10; N mine |
| Pool | Frontal × 10x; GSE263468's own unsorted fraction withheld from the controls; placebo contrasts; p = rank/(K + 1) | spec 7.6 |

The authors' labels already give inhibitory neurons as 21.2% of neurons sorted against 23.7% unsorted (R1). That was known in advance and is not a result of this work.

## 1. Positive control: passed

Read with F1's provisional classes. Section 9 reruns it with A13's tables: microglia move by under 2-fold, and no verdict changes.

The estimator sees the gate's intended exclusion. In the 10x stratum (26 paired units, 21 donors), against neurons:

| Class | Share of nuclei, sorted / unsorted | Depletion relative to neurons | 95% interval (t; the jackknife is identical for this mean) | Tenfold line |
|---|---|---|---|---|
| Oligodendrocyte | 0.50% / 27.9% | **156-fold** | 109 to 221 | passed |
| Oligodendrocyte precursor | 0.11% / 3.9% | **62-fold** | 48 to 79 | passed |
| Microglia | 0.13% / 3.5% | **54-fold** | 28 to 105 | passed |
| Astrocyte | 0.57% / 9.2% | **37-fold** | 22 to 60 | passed |

Denominator: nuclei of GSE263468 in the custom team's object passing ≥ 300 genes, 10x paired units. The authors' labels suggested about 100, 90, 55 and 35. The control passes at 500 genes, with the probability cut, and with F2's, fable5.1's and clawbio's labels. Rare classes (endothelial, mural, fibroblast, lymphoid, perivascular myeloid) come out only 2 to 5-fold depleted. They have about one nucleus per unsorted library, so the half-count dominates them. They are not part of the pass line.

**One stratum fails its own control.** In Drop-seq (54 units, 32 donors), MapMyCells oligodendrocyte precursors are depleted only 7.5-fold (95% 5.8 to 9.6) with the custom team's labels and 5.7-fold with F2's. Sorted Drop-seq nuclei called precursors are 0.52% against 0.11% on 10x. At about 300 genes per nucleus, the classifier calls some neurons precursors. With the teams' curated labels the Drop-seq control passes (57-fold). So the Drop-seq results below are a description, not a test.

## 2. Paired comparison (primary): relative capture per neuronal subclass

10x stratum: 26 paired units, 21 donors, 0 units set aside. Labels: custom team's per-cell MapMyCells subclass, ≥ 300 genes. The reference is the abundance-weighted median; L2/3 IT is that median and therefore 1.00 by definition.

| Subclass | Unsorted share of neurons | Nuclei, sorted / unsorted | Relative capture | 95% t interval | 95% jackknife | Verdict (BH, both intervals) | Absolute capture at most |
|---|---|---|---|---|---|---|---|
| **Chandelier** | 1.1% | 599 / 625 | **0.34** | 0.26 to 0.44 | 0.25 to 0.46 | **depleted** | 0.30 |
| Sncg | 1.2% | 1,316 / 661 | 0.68 | 0.53 to 0.88 | 0.50 to 0.92 | captured | 0.60 |
| Pax6 | 0.6% | 671 / 346 | 0.70 | 0.55 to 0.88 | 0.54 to 0.91 | captured | 0.62 |
| Vip | 6.6% | 6,528 / 3,490 | 0.71 | 0.63 to 0.81 | 0.60 to 0.84 | captured | 0.63 |
| Sst | 5.0% | 5,124 / 3,013 | 0.75 | 0.66 to 0.86 | 0.64 to 0.89 | captured | 0.67 |
| Lamp5 | 3.0% | 3,525 / 1,650 | 0.91 | 0.82 to 1.00 | 0.82 to 1.01 | captured | 0.81 |
| Pvalb | 7.2% | 9,158 / 4,259 | 0.95 | 0.88 to 1.02 | 0.87 to 1.03 | captured | 0.84 |
| L6b | 3.1% | 3,979 / 1,684 | 0.98 | 0.91 to 1.06 | 0.90 to 1.07 | captured | 0.87 |
| Lamp5 Lhx6 | 1.3% | 1,621 / 717 | 0.99 | 0.88 to 1.11 | 0.88 to 1.11 | captured | 0.88 |
| L2/3 IT | 34.1% | 42,577 / 18,934 | 1.00 (reference) | 0.94 to 1.07 | none (it is the reference) | captured | 0.89 |
| L5 IT | 10.1% | 13,497 / 5,833 | 1.01 | 0.95 to 1.08 | 0.96 to 1.07 | captured | 0.90 |
| L5 ET | 0.3% | 499 / 195 | 1.04 | 0.74 to 1.48 | 0.73 to 1.48 | captured | 0.93 |
| L4 IT | 14.2% | 17,570 / 7,701 | 1.05 | 0.97 to 1.14 | 1.00 to 1.11 | captured | 0.93 |
| L6 CT | 3.1% | 4,124 / 1,695 | 1.07 | 0.97 to 1.18 | 0.98 to 1.16 | captured | 0.95 |
| L6 IT | 5.6% | 7,998 / 3,153 | 1.09 | 1.01 to 1.18 | 1.01 to 1.18 | captured | 0.97 |
| L6 IT Car3 | 1.7% | 2,336 / 960 | 1.12 | 0.97 to 1.29 | 0.97 to 1.29 | captured | 1.00 |
| L5/6 NP | 1.6% | 2,354 / 931 | 1.13 | 0.97 to 1.31 | 0.99 to 1.28 | captured | 1.00 |
| Sst Chodl | 0.2% | 173 / 84 | | | | not assessable (median 4 per donor, rule needs 5) | |

What it means:

- **"Captured"** means the interval lies above one half: the subclass lost at most half its nuclei relative to the median subclass.
- **"Depleted"** means it lies below one half.
- **"Absolute capture at most"** is the most of a subclass the sort can have kept. Example: at most 30% of chandelier cells, if the best-captured subclass was kept entirely. This bound overstates loss, because the largest of many noisy estimates runs high.

**What it says.** Sixteen subclasses are captured and one is depleted. Every excitatory subclass is captured evenly, at 0.98 to 1.13. The interneurons split three ways:

- **Chandelier cells are depleted about threefold** (0.34, 95% 0.26 to 0.44). At supertype level the loss sits in Chandelier_1: 0.23 (0.17 to 0.33), depleted; Chandelier_2 is 0.62, inconclusive.
- **Sncg, Pax6, Vip and Sst are under-captured by a quarter to a third** (0.68 to 0.75). Each is clearly below even capture (BH q ≤ 0.017) but within the twofold margin, so "captured".
- **Pvalb, Lamp5 and Lamp5 Lhx6 are captured close to evenly.**

At the parent level, inhibitory neurons as a whole: 0.79 (95% 0.75 to 0.82), captured.

**Does the reference matter?** Not for any verdict.

- *The three summary references* (unweighted median, abundance-weighted mean capture, geometric mean) change no verdict. Chandelier comes out between 0.34 and 0.38 under all of them.
- *Each subclass in turn as the single reference*: Chandelier stays depleted against 10 of 16 references (every excitatory subclass, Pvalb, Lamp5 Lhx6). Against the five other under-captured interneurons and the noisy L5 ET it becomes inconclusive (0.30 to 0.50). (`rotation_single_subclass_10x.tsv`)

**Sensitivity.** The table is unchanged in every subclass at ≥ 500 genes and with only nuclei of subclass probability ≥ 0.5 (largest change 0.01). The single exception: at 500 genes Sncg becomes "inconclusive (estimators disagree)" (0.67; t lower limit 0.51, jackknife lower limit 0.49). Restricted to frontal 10x units (15 donors), Chandelier is 0.34 (0.26 to 0.45), depleted. Vip is 0.82 and Sst 0.78 there.

### Checks with other labellings

| Subclass | Custom MapMyCells (primary) | F2 MapMyCells, every nucleus | fable5.1 `fab_fine` | clawbio `cla_fine` group |
|---|---|---|---|---|
| Chandelier | **0.34 (0.26 to 0.44) depleted** | **0.35 (0.27 to 0.45) depleted** | no such label | no such label |
| Pvalb | 0.95 (0.88 to 1.02) | 0.95 (0.89 to 1.01) | 0.85 (0.79 to 0.90) | InN PVALB 0.87 (0.82 to 0.92) |
| Vip | 0.71 (0.63 to 0.81) | 0.72 (0.63 to 0.82) | 0.69 (0.58 to 0.82) | InN VIP 0.70 (0.61 to 0.81) |
| Sst | 0.75 (0.66 to 0.86) | 0.76 (0.67 to 0.87) | 0.76 (0.67 to 0.86) | InN SST 0.74 (0.65 to 0.85) |
| Sncg | 0.68 (0.53 to 0.88) | 0.70 (0.55 to 0.89) | no such label | InN ADARB2 0.65 (0.51 to 0.83), inconclusive (estimators disagree) |
| Pax6 | 0.70 (0.55 to 0.88) | 0.75 (0.59 to 0.95) | no such label | (in InN ADARB2) |
| Lamp5 | 0.91 (0.82 to 1.00) | 0.91 (0.82 to 1.00) | 0.89 (0.84 to 0.95) | InN LAMP5 0.89 (0.81 to 0.99) |
| Sst Chodl | not assessable | 0.74 (0.55 to 1.00) captured | no such label | no such label |
| Excitatory subclasses | 0.98 to 1.13 | 0.99 to 1.15 | 1.03 to 1.11 (L5/6 NP 1.53) | 1.00 to 1.15 |

10x, 21 donors, 26 units in every column; 95% t intervals.

- **F2's labels repeat the primary result in every subclass.** They cover the 7% of nuclei the custom team's QC dropped (424,528 labelled against 394,349). Every verdict is the same.
- **F2 is not an independent classifier.** It is the same tool with the same reference: 99.5% of the custom team's Chandelier calls are Chandelier in F2's labels as well.
- **The two curated labellings have no Chandelier, Sncg or Pax6 label.** Where a subclass exists in both, the estimate agrees to within 0.06 and the verdict is the same.
- **They fold Chandelier into Pvalb.** Of the custom team's Chandelier cells, fable5.1 calls 80% (sorted) and 92% (unsorted) Pvalb, and clawbio calls 83% and 92% InN PVALB (`tables/crosstab_interneurons.tsv`). Folding a subclass at 0.34 into one at 0.95, in the unsorted proportions 1.1 : 7.2, predicts 0.87 for the merged group. fable5.1 measures 0.85 and clawbio 0.87. So the other teams' labels are consistent with the chandelier loss, but cannot confirm it by name.
- One side observation: fable5.1's object lacks 19% of the sorted nuclei MapMyCells calls Chandelier, against 7% of the unsorted ones, which fable5.1's QC or doublet removal took out.

### Drop-seq, beside (description only; its positive control failed for precursors)

54 units, 32 donors.

- Chandelier: 0.60 (0.49 to 0.74), inconclusive.
- Pax6 0.74, Vip 0.78, Sst 0.84; every other subclass 0.86 to 1.13.
- The direction matches 10x, but the Chandelier effect is weaker: the 10x and Drop-seq estimates differ (BH q = 0.014), so by rule 5 the strata are not combined.
- Label error at about 300 genes per nucleus would attenuate a real depletion (R3 4.2). That is consistent with this pattern but not shown.

### The null: two unsorted libraries against each other

- **No 10x unit has two unsorted libraries.** All 26 replicate units are Drop-seq, so the primary stratum has no null.
- **18 Drop-seq units (15 donors) qualified.** Every subclass's "relative capture" between two unsorted halves lies between 0.77 and 1.21 (median absolute log2 0.07), and no interval excludes 1.
- **Chandelier's null is 0.90 (0.65 to 1.25).**
- The per-donor spread is somewhat larger in the null than in the paired Drop-seq comparison (median SD 0.65 against 0.50 log2), because each half is a single library.

### Classifier confidence by fraction (spec 7.5)

- **No subclass differs** in mean bootstrap probability between sorted and unsorted nuclei of the same donors (10x; every difference within ±0.012, every interval spans 0). Chandelier: 0.997 against 0.996.
- **What this rules out:** the sorted fraction's different stray RNA visibly shifting labels.
- **What it does not show:** that the labels are right.

### By pathology group (an estimate, not a test)

10x, 7 low, 6 intermediate and 8 high-pathology donors; log2 relative capture, 95% t interval.

| Subclass | Low | Intermediate | High | High minus low (BH q) |
|---|---|---|---|---|
| Chandelier | −1.35 (−1.80 to −0.89) | −1.18 (−2.37 to 0.00) | −2.06 (−2.68 to −1.44) | −0.65 (−1.35 to 0.05), q 0.33 |
| Vip | −0.37 (−0.66 to −0.07) | −0.17 (−0.38 to 0.04) | −0.83 (−1.22 to −0.44) | −0.40 (−0.85 to 0.04), q 0.33 |
| Sncg | −0.29 (−0.58 to 0.00) | −0.17 (−0.53 to 0.20) | −1.08 (−2.05 to −0.12) | −0.73 (−1.71 to 0.24), q 0.41 |
| Pax6 | −0.31 (−0.87 to 0.24) | 0.00 (−0.39 to 0.40) | −1.08 (−1.77 to −0.40) | −0.71 (−1.51 to 0.09), q 0.33 |
| Sst | −0.52 (−0.91 to −0.13) | −0.19 (−0.64 to 0.27) | −0.47 (−0.85 to −0.09) | 0.11 (−0.38 to 0.60), q 0.77 |
| Pvalb | −0.13 (−0.29 to 0.03) | 0.03 (−0.06 to 0.11) | −0.10 (−0.38 to 0.17) | 0.09 (−0.20 to 0.39), q 0.73 |

**What the table shows.**

- Chandelier, Vip, Sncg and Pax6 are captured less in high-pathology donors than in low.
- In high-pathology donors, chandelier capture is about one quarter (2^−2.06 = 0.24). Vip, Sncg and Pax6 there sit at or just inside the twofold margin.
- The same direction appears with F2's labels (Vip −0.44, Chandelier −0.63), fable5.1's (Vip −0.65) and clawbio's (InN VIP −0.50, InN ADARB2 −0.73).
- No difference survives BH. The only one that does is L5 IT, +0.25 (q 0.043), towards *better* capture.

**What it means.** This matches the reported fall of NeuN staining with pathology (Gabitto 2024, via R3). With 6 to 8 donors per group it is a direction to test, not a finding. It matters for Alzheimer's-against-control comparisons in NeuN-sorted data: interneuron loss in high-pathology donors would be overstated by the sort.

## 3. Which subclasses are present (spec 7.10)

Paired 10x units; each donor thinned to 1,000 neurons, 100 draws. Intervals: leave one sorted-side donor out at a time.

| Statistic | Estimate | Jackknife 95% | Leave-one-donor-out range | Donors, sorted / unsorted |
|---|---|---|---|---|
| Coverage (share of subclasses present unsorted that are present sorted) | **0.93** | 0.89 to 0.97 | 0.92 to 0.93 | 20 / 18 |
| Subclasses on the unsorted side only (mean over draws) | 1.11 | 0.53 to 1.69 | 1.11 to 1.33 | |
| Subclasses on the sorted side only | 0.25 | 0.03 to 0.47 | 0.17 to 0.25 | |
| Jaccard index of the two lists | **0.92** | 0.88 to 0.95 | 0.90 to 0.92 | |

- **The one subclass on the unsorted side only is Chandelier.** It is present in 100% of unsorted draws and 20% of sorted ones.
- Its relative capture's upper limit (0.44 t, 0.46 jackknife) is below the margin. So by spec 7.10 it is called "absent" from the sorted fraction at this thinning.
- **Read that as "below the presence threshold after thinning", not "missing"**: 599 sorted nuclei carry the label.
- With F2's labels: coverage 0.93, Jaccard 0.91, and the same single subclass.
- Drop-seq: coverage 0.98, Jaccard 0.96, no subclass on one side only.
- Supertype (exploratory): coverage 0.86 (0.82 to 0.90), Jaccard 0.80 (0.77 to 0.84). Unsorted only: Chandelier_1 (absent by the rule), Vip_4 and Vip_13 (not assessable). Sorted only, borderline: L5/6 NP_2, Lamp5_1.

## 4. Against the pool (secondary)

Matched design: frontal region × 10x.

- **Controls (K = 3):** the unsorted studies GSE243292 (15 donors), GSE284141 (16) and GSE303823 (16).
- **Treated:** GSE263468's NeuN-sorted frontal 10x nuclei (20 donors).
- **Own unsorted fraction** (17 donors): shown beside, withheld from the controls.
- **Placebo:** each control in turn against the other two. **The smallest attainable p-value is 1/(K + 1) = 0.25, so no significance is claimed.**
- **What this cannot see:** the margin is twofold, because the detectable-depletion calibration of spec 7.12 was not run. No prediction interval is given (K < 4).

| Subclass | Sorted deviation from the unsorted studies, log2 (95% donor interval) | GSE263468's own unsorted fraction, same contrast | Placebo range | Rank p | Wording |
|---|---|---|---|---|---|
| Sst Chodl | −1.81 (−2.60 to −1.02) | −1.07 | −0.80 to 1.35 | 0.25 | lower, outside the range and beyond the margin |
| **Chandelier** | **−1.59 (−2.05 to −1.13)** | **−0.05** | −0.51 to 0.25 | 0.25 | lower, outside the range and beyond the margin |
| L5 ET | −1.40 (−2.24 to −0.56) | −1.46 | −0.75 to 1.04 | 0.25 | lower, outside the range and beyond the margin |
| Pax6 | −1.35 (−1.76 to −0.94) | −0.95 | −0.33 to 0.29 | 0.25 | lower, outside the range and beyond the margin |
| Sncg | −1.19 (−1.74 to −0.63) | −0.72 | −1.01 to 0.95 | 0.25 | lower, outside the range and beyond the margin |
| Sst | −0.94 (−1.35 to −0.54) | −0.58 | −1.23 to 1.24 | 0.75 | within |
| Vip | −0.65 (−0.96 to −0.35) | −0.30 | −0.25 to 0.22 | 0.25 | outside the range, within the margin |
| L6 IT Car3 | −0.50 (−0.83 to −0.16) | −0.77 | −0.14 to 0.12 | 0.25 | outside the range, within the margin |
| the other ten | −0.69 to +0.68 | | | | within |

**What the pool adds.** It finds Chandelier, and it also flags four subclasses that the paired comparison does not.

- **Chandelier's flag reflects the sort.** The sorted fraction sits 1.59 log2 below the unsorted studies, while the study's own unsorted fraction sits at −0.05. The gap is therefore the gate's, and it matches the paired estimate (−1.57).
- **The other four flags reflect the study.** For Sst Chodl, L5 ET, Pax6 and Sncg, GSE263468's own unsorted fraction deviates the same way (−0.72 to −1.46). What separates them from the pool is the study, not the sort.

**Known-answer test** (rule 19), scored against the paired result:

- The pool calls 5 subclasses lower beyond the margin; the paired comparison calls 1 depleted. **1 true positive, 4 false positives, no misses.**
- Over 17 subclasses, the pool deviation correlates with the paired relative capture at Pearson 0.64 (Spearman 0.47). Against the frontal-only paired result: 0.59 and 0.49.
- **Study effects are about three times the gate effects.** The median absolute deviation of GSE263468's unsorted fraction from the pool (a pure study effect) is 0.42 log2. The median placebo deviation is the same, 0.42. The median absolute gate effect in the paired comparison is 0.13.
- Within GSE263468, the unpaired contrast (sorted minus own unsorted) correlates 0.99 with the paired result. **What separates the pool comparison from the truth is between-study difference, not pairing.**

**Other designs.**

- *Low-pathology donors only* (K = 2, GSE243292 has 2 low donors and drops out): only Chandelier is lower beyond the margin; correlation with the paired result 0.85.
- *All regions on 10x* (K = 4, entorhinal studies added, region not matched, flagged): 7 subclasses flagged. The prediction interval, whose coverage is unverified at K = 4, puts Chandelier and Vip outside.

**Whole composition.**

- *Aitchison distance* from the controls' centre: sorted 3.16, against placebos 2.51, 3.14 and 5.14 (rank 2 of 4, within the range). The own unsorted fraction scores 2.30.
- *Abundance-weighted Jaccard*: sorted 0.77, against placebos 0.63 to 0.81. The own unsorted fraction scores 0.81.
- *Driver of the largest placebo:* GSE303823. Its "neurons" include about 12% L5/6 NP, 5% L5 ET and 1.3% Sst Chodl calls, consistent with its non-cortical tissue (spec 3.2).

**Presence between studies.**

- The sorted fraction's subclass list covers 0.85 to 0.92 of each unsorted study's list.
- Unsorted studies cover one another at 0.90 to 1.00.
- GSE263468's unsorted fraction covers them at 0.89 to 0.97.

**What this means for other NeuN-sorted datasets.** Against three unsorted studies, a pool comparison would have found this study's one real loss. It would also have reported four false ones, and nothing in that design alone separates them. The internal control is what tells them apart.

## 5. What the answer is, and how sure

- **Relative capture, not absolute.** A loss shared by every subclass is invisible here. The uniform part of the loss is unmeasured; the sorter's event counts would be needed for it.
- **Excitatory neurons were captured evenly.** All nine subclasses are within 0.98 to 1.13 of the median, with intervals inside 0.74 to 1.48.
- **Chandelier cells were captured at about a third of the rate of the median subclass.**
- **Sncg, Pax6, Vip and Sst were captured at about 70 to 75%,** within the twofold margin.
- **The interneuron deficit is probably larger in high-pathology donors** (an estimate).
- The chandelier result holds:
  - under both MapMyCells runs;
  - under every reference rotation that does not use another depleted interneuron as the reference;
  - at both quality thresholds and with the probability cut;
  - in frontal units alone;
  - and in the pool comparison, where GSE263468's own unsorted fraction rules out a study effect.
- It agrees with the curated labellings, which fold chandelier cells into Pvalb and show exactly the predicted dilution.
- It is consistent with the published observation that PVALB-lineage interneurons fall in NeuN-low gates (Pressl 2024, via R3). That is my inference, not tested here.

**What the spec does not yet allow us to say.** By spec 7.11, "missed by the sort" needs the label-free neighbourhood check (7.7) to agree. That has not been run, so Chandelier is "depleted in the paired comparison, label-free check pending". The marker prediction (7.8) is also pending; see section 7.

## 6. Caveats that bear on these numbers

- **The classifier and its reference.** MapMyCells against SEA-AD MTG, a temporal reference applied to BA9, BA7 and BA17. SEA-AD was built mostly from NeuN-sorted nuclei, so a type the gate loses is thin in the reference too (spec 7.13). Chandelier is a small class. A second run of the same tool (F2) is not an independent check, and the curated labellings cannot name chandelier cells.
- **The custom team's labels** are per cell and were made without metadata. They exist only for nuclei that passed that team's QC: 157,350 of 175,399 sorted and 108,618 of 116,824 unsorted 10x nuclei. F2's labels cover every nucleus and give the same result.
- **The fable5.1 and clawbio labels** are curated per cluster by pipelines that could see the sort column. They are a check, not a blind result.
- **Quality and doublets.** The deposit is after the authors' QC (≥ 300 genes, high-mito and three doublet clusters removed). No doublet score was available; doublets were not removed by us on either side.
- **Gene gaps.** GSE263468's matrix has gene-specific gaps (SNAP25 and others). Their effect on subclass calls is not measured.
- **Drop-seq.** At about 300 genes per nucleus the Drop-seq stratum failed the positive control for precursors, and its estimates are attenuated.
- **The unsorted comparator** passed a sorter on a DNA dye and is itself selected by nuclear isolation and QC. Relative capture is against that preparation, not against tissue.
- **Pairing.** Whether each unit is one suspension and one sorting session was not checked against the sample sheet (spec 7.5).
- **No mixed model.** crumblr, variancePartition and lme4 are not in the project container (job 63971452), and nothing was installed. The verdict rule "both estimators agree" was applied to the t and jackknife intervals instead.
- **The jackknife at the reference.** It has no interval for the subtype that is itself the weighted median (L2/3 IT); its verdict rests on the t interval.

## 7. What was run, what was inferred, what was left out

**Run** (every job: `actions_reasons_log.txt`).

| Job | What | Result |
|---|---|---|
| 63971452 | Does the container hold crumblr? | No |
| 63971680 | Smoke test of all scripts on a synthetic table | OK |
| 63971712 | Custom team's labels: counts, paired analysis, pool, at three QC variants | All files in `tables/cus/` |
| 63972993 | fable5.1 and clawbio labels: paired analysis at two QC variants | `tables/fab/`, `tables/cla/` |
| 63972994 | F2's labels: paired analysis at three QC variants | `tables/f2/` |
| 63973093 | Where custom MapMyCells interneurons go in the other labellings | `tables/crosstab_interneurons.tsv` |

The code was tested first on synthetic tables with planted capture (`test/make_synthetic.py`):

- *Planted run:* Vip 0.30 was recovered as 0.30, Pvalb 0.45 as 0.46, L4 IT 0.70 as 0.74. Sst Chodl 0.25 was recovered as 0.30; it is rare, and the half-count pulls it towards 1.
- *Null run:* all subclasses were captured.

**Inferred, not measured.**

- That folding Chandelier into Pvalb explains the curated labellings' lower Pvalb capture (an arithmetic prediction that matches).
- That the high-pathology pattern reflects NeuN staining loss.
- That label error at Drop-seq depth attenuates its estimates.
- That Chandelier's loss relates to NeuN-low gating of PVALB-lineage cells.

**Left out.**

- *The mixed model* (crumblr): not in the container.
- *The label-free neighbourhood check* (spec 7.7): not in this brief. Without it, no subclass can be called "missed by the sort".
- *The marker prediction* (spec 7.8): it needs expression. F6 is computing per-subtype expression profiles and is the one to rank subtypes by RBFOX3 in unsorted material and set that against the relative capture here (`headline_paired_subclass.tsv`).
- *The calibrations of spec 7.12:* detectable depletion and prediction-interval coverage for the pool, and label stability when 10x is thinned to Drop-seq depth. The pool's margin is therefore twofold by default, and its wording carries no significance.
- *Pool comparison for Drop-seq:* impossible; no unsorted Drop-seq study exists besides GSE263468's own fraction.
- *Pool comparison with F2's or the other teams' labels:* F2 typed only GSE263468, and no new typing was run for any other study (Mrinal's decision).
- *Same-run pairing and per-library gating sessions:* not checked.

## 8. Files

| File | What |
|---|---|
| `RULES.md` | Every rule, fixed before the data were read, with its source |
| `headline_paired_subclass.tsv` | Paired subclass estimates for all four labellings, both strata, all QC variants |
| `report_tables.md` | Every table, generated by `scripts/04_report_tables.py` |
| `tables/<source>/<qc>/paired/` | Positive control, paired estimates and rotations, null, pathology, presence, confidence, unit lists, per level and stratum (`source`: cus, f2, fab, cla) |
| `tables/cus/<qc>/pool/` | Pool display, deviations and placebos, whole composition, presence, known-answer tables |
| `tables/crosstab_interneurons.tsv` | Custom MapMyCells interneuron subclasses against the other labellings |
| `scripts/` | `01_counts.py`, `02_paired.py`, `03_pool.py`, `04_report_tables.py`, `05_crosstab.py`, `f5_lib.py`, run and submit scripts |
| `tables/a13/` | Rerun on A13's tables (section 9): `positive_control_f1_vs_a13.tsv`, `neuronal_unchanged_check.tsv`, `<source>/<qc>/paired/`, and the class transitions in `<source>/qc_accounting_a13_transitions.tsv` |
| `f1_provisional/` | Copies of the paired outputs as first computed, with F1's provisional classes |
| `ref/a13_seaad_mtg_label_to_class.tsv` | The A13 table used (md5 `571fc234…`) |
| `actions_reasons_log.txt` | Each step, command, job and outcome |

## 9. Rerun on A13's tables (job 63973534, 13:40 UTC)

**Which reading was used.** Not the subclass alone, for either labelling:

- *Custom team's labels:* F1's provisional `cus_mmc_broad`, which already reads the supertype inside `Microglia-PVM` and `VLMC`.
- *F2's labels:* F2's `mmc_broad`, which does the same.

The only difference from A13 is `Micro-PVM_1`, which now goes to other myeloid (Mrinal's decision). In GSE263468 that moves 18 sorted and 165 unsorted nuclei for the custom team's labels, and 30 and 182 for F2's.

**Rerun.** One job (63973534, 1 min 26 s) on A13's SEA-AD table (`ref/a13_seaad_mtg_label_to_class.tsv`, read through the supertype; md5 `571fc234…`). The estimator, intervals, units and QC variants are unchanged. The first outputs are kept in `f1_provisional/`; the new ones are in `tables/a13/`.

**Positive control, A13 reading.** Fold depletion against neurons, with its 95% donor-level t interval in fold terms. g300 throughout; F1's provisional reading in brackets.

| Class | Custom, 10x | F2, 10x | Custom, Drop-seq | F2, Drop-seq |
|---|---|---|---|---|
| Oligodendrocyte | 156 (109–221) [156] | 152 (106–218) [152] | 26 (17–40) [26] | 26 (18–39) [26] |
| Oligodendrocyte precursor | 62 (48–80) [62] | 59 (43–82) [59] | **7.5 (5.8–9.6)** [7.5] | **5.7 (4.6–7.0)** [5.7] |
| Microglia | 55 (29–105) [54] | 52 (27–100) [51] | 20 (14–30) [19] | 17 (13–24) [16] |
| Astrocyte | 37 (22–60) [37] | 36 (22–58) [36] | 14 (11–19) [14] | **12 (9.3–16)** [12] |

**10x passes under both labellings and every QC variant, as before.** Microglia move by under 2-fold (custom 54 → 55, F2 51 → 52), and nothing else moves.

**Drop-seq microglia passes the tenfold line at ≥ 300 genes under A13** (custom 20-fold, lower limit 14; F2 17-fold, lower limit 12.5). It also passed under F1's reading.

My donor-level estimator gives lower factors than F4's pooled share ratio (21.0 and 34.3). That is because a sorted Drop-seq unit holds 0 to 2 microglia, and the half-count pulls those units towards 1.

**The Drop-seq stratum still fails its own control, unchanged by the reading.**

- *Precursors fail everywhere:* 5.4 to 7.6-fold in every Drop-seq variant.
- *Other classes fail in some variants:*
  - astrocytes with F2's labels (12-fold; lower limit 9.3);
  - at ≥ 500 genes, astrocytes and microglia under both labellings.

**The conclusion of section 1 stands:** Drop-seq results are description only. Every row is in `tables/a13/positive_control_f1_vs_a13.tsv`.

Other myeloid now has enough cells to estimate (10x: 9 sorted, 133 unsorted; 11-fold). It is not part of the pass line.

**Neuronal results do not move.** No cell crosses the neuron boundary under A13: every neuronal supertype maps to its subclass's class. All 54 paired neuronal tables (class, subclass, supertype × three strata × three QC variants × two labellings) are identical to the first run. Every verdict is the same, and the largest difference in any estimate, interval or count is 0 (`tables/a13/neuronal_unchanged_check.tsv`). The fable5.1, clawbio and pool analyses do not read SEA-AD classes and were not rerun.

**Input version.** The rerun read F1's harvest version 2 (md5 `ec285d08…`, 20 label columns added). F1 states that the version 1 columns are unchanged, and the identical neuronal tables and identical counts for every class except microglia and other myeloid bear that out.
