
## 2. Does each label mean the same thing? One row per neuronal subclass

**Within.** GSE263468 NeuN-sorted against unsorted nuclei, 10x, 26 paired units (donor × region × chemistry), 21 donors:
- 124,435 sorted nuclei and 100,565 unsorted nuclei in the custom team's object, ≥ 300 genes, not `Exclude (QC)`;
- 440 discriminating genes, chosen from GSE243292, GSE303823 and GSE284141 only;
- centred Spearman correlation at a common depth of 100,000 counts.

**Across.** GSE263468 NeuN-sorted 10x nuclei from BA9 (20 donors) against each frontal unsorted 10x study. Each comparison uses 437 to 588 genes, chosen from the unsorted studies not taking part in it.

How to read the columns:
- **Position.** (ρ − floor) / (ceiling − floor). The floor is the subclass's similarity to its nearest *different* subclass between unsorted studies. The ceiling is the similarity of two random halves of each side's donors.
- **95% CI.** Delete-one-donor jackknife, with donors removed from both fractions together.
- **Across, verdict letters.** M = matches; **X** = does not match; n/a = fewer than 30 nuclei or 100,000 counts on the unsorted side.
- **Δρ.** ρ(sorted, study X) − ρ(GSE263468 unsorted, study X), on the same genes. It is the effect of the sort on cross-study similarity.
- **Last column.** The share of directed unsorted study pairs in which the same subclass is the best match. It shows how identifiable the label is without any sort.

| Subtype | Within: best match (reciprocal) | ρ [95% CI] | floor → ceiling (position) | Verdict | Across: verdicts vs GSE263468u / 243292 / 303823 / 284141 | Across: ρ (min–max) | Δρ sorted − GSE263468 unsorted (vs 3 others) | Unsorted studies: same-subtype best match |
|---|---|---|---|---|---|---|---|---|
| L2/3 IT | L2/3 IT (yes) | 0.844 [0.842, 0.846] | 0.49 → 0.84 (1.01) | matches | M / M / M / M | 0.76–0.86 | −0.021 to −0.007 | 1.00 |
| L4 IT | L4 IT (yes) | 0.843 [0.841, 0.845] | 0.57 → 0.84 (1.02) | matches | M / M / M / M | 0.75–0.85 | −0.018 to −0.005 | 1.00 |
| L5 IT | L5 IT (yes) | 0.830 [0.829, 0.832] | 0.57 → 0.83 (1.00) | matches | M / M / M / M | 0.74–0.84 | −0.019 to −0.003 | 1.00 |
| L6 IT | L6 IT (yes) | 0.853 [0.852, 0.854] | 0.45 → 0.86 (0.99) | matches | M / M / M / M | 0.78–0.86 | −0.014 to +0.002 | 1.00 |
| L6 IT Car3 | L6 IT Car3 (yes) | 0.872 [0.869, 0.875] | 0.43 → 0.87 (1.01) | matches | M / M / M / M | 0.76–0.87 | −0.008 to −0.001 | 1.00 |
| L5 ET | L5 ET (yes) | 0.646 [0.558, 0.735] | 0.42 → 0.65 (0.98) | matches | n/a / **X** / **X** / **X** | 0.09–0.56 | n/a (38 unsorted BA9 nuclei) | 0.33 |
| L5/6 NP | L5/6 NP (yes) | 0.831 [0.827, 0.835] | 0.20 → 0.83 (1.00) | matches | M / M / **X** / M | 0.18–0.84 | −0.005 to +0.003 | 0.83 |
| L6 CT | L6 CT (yes) | 0.815 [0.810, 0.820] | 0.46 → 0.81 (1.01) | matches | M / M / M / M | 0.61–0.83 | −0.010 to +0.010 | 1.00 |
| L6b | L6b (yes) | 0.849 [0.847, 0.852] | 0.46 → 0.84 (1.02) | matches | M / M / M / M | 0.78–0.85 | −0.014 to +0.001 | 1.00 |
| Lamp5 | Lamp5 (yes) | 0.866 [0.864, 0.869] | 0.60 → 0.86 (1.03) | matches | M / M / M / M | 0.79–0.86 | −0.003 to +0.003 | 1.00 |
| Lamp5 Lhx6 | Lamp5 Lhx6 (yes) | 0.883 [0.880, 0.886] | 0.60 → 0.87 (1.03) | matches | M / M / M / M | 0.83–0.87 | −0.003 to +0.012 | 1.00 |
| Pax6 | Pax6 (yes) | 0.825 [0.812, 0.838] | 0.38 → 0.81 (1.03) | matches | M / M / M / M | 0.58–0.82 | −0.001 to +0.019 | 1.00 |
| Sncg | Sncg (yes) | 0.817 [0.805, 0.829] | 0.44 → 0.81 (1.03) | matches | M / M / **X** / M | 0.38–0.81 | −0.004 to +0.013 | 0.75 |
| Vip | Vip (yes) | 0.829 [0.825, 0.833] | 0.44 → 0.82 (1.02) | matches | M / M / M / M | 0.68–0.82 | −0.012 to +0.009 | 1.00 |
| Pvalb | Pvalb (yes) | 0.851 [0.849, 0.853] | 0.46 → 0.85 (1.01) | matches | M / M / M / M | 0.68–0.85 | −0.008 to +0.002 | 1.00 |
| Chandelier | Chandelier (yes) | 0.870 [0.861, 0.878] | 0.46 → 0.86 (1.03) | matches | M / M / M / M | 0.78–0.86 | −0.005 to +0.001 | 1.00 |
| Sst | Sst (yes) | 0.828 [0.823, 0.832] | 0.33 → 0.81 (1.03) | matches | M / M / **X** / M | 0.32–0.82 | −0.006 to +0.011 | 0.83 |
| Sst Chodl | Sst Chodl (yes) | 0.756 [0.699, 0.814] | 0.28 → 0.74 (1.05) | matches | M / M / M / M | 0.44–0.74 | −0.019 to +0.036 | 1.00 |

What it means:

- **No verdict is "matches with a shift".** Within the study, every sorted subclass is as similar to its unsorted counterpart as two halves of the same fraction are to each other.
- **The five across-study failures are not the sort's.**
  - *GSE303823's L5/6 NP, Sncg and Sst.* The unsorted fraction of GSE263468 fails against them identically (Δρ ≈ 0). GSE303823's own L5/6 NP, Sncg and Sst are not recognised by the other unsorted studies either: 3 of 12, 3 of 12 and 2 of 12 directed pairs fail, all of them involving GSE303823. That study contains non-cortical tissue (spec 3.2). Its "L5 ET" (1,323 nuclei, against about 240 elsewhere), "L5/6 NP", "Sst" and "Sncg" absorb neurons the cortical taxonomy has no place for.
  - *L5 ET.* It is the best match of itself in only 2 of 6 directed pairs of unsorted studies. Within GSE263468 it matches at its ceiling (0.65). The label holds within a study but does not travel between studies, sorted or not.
- **Sensitivities agree.**
  - Pearson in place of Spearman: the same best matches, except that L5/6 NP matches against GSE303823 under Pearson.
  - Uncentred profiles: the same best matches, except three. L5 ET matches against GSE243292 and GSE284141 uncentred. L6 CT against GSE303823 goes to L6b. L5/6 NP against GSE303823 goes to L5 IT.
  - All genes in place of the discriminating set: much lower ρ (0.24 median between unsorted studies, because most genes carry no subtype information) and the same pattern.
  - All three GSE263468 regions on the sorted side: identical verdicts.
  - ≥ 500 genes per nucleus: identical verdicts, and within-study ρ changed by ≤ 0.013.

The tidy tables:
- `verdicts_by_subtype.tsv`: every comparison and analysis, with its baselines.
- `similarity_matrix.tsv`: every subtype-by-subtype ρ of every comparison and baseline pair, for the primary (centred) variant, with the SD over the 20 thinnings.

## 3. Baselines, and the centring check

Measured on pairs of unsorted frontal studies only: GSE263468 unsorted BA9, GSE243292, GSE303823 and GSE284141, giving 6 pairs and 210 directed (pair, subclass) values.

| Variant | Median ρ, same subclass | Median ρ, nearest different subclass | Median margin | Same subclass is best match |
|---|---|---|---|---|
| Centred Spearman (**kept**) | 0.758 | 0.454 | **0.266** | 94.8% |
| Uncentred Spearman | 0.874 | 0.759 | 0.095 | 93.3% |
| Centred Pearson | 0.797 | 0.484 | 0.281 | 96.2% |
| Centred, all 7,467 genes | 0.240 | 0.150 | 0.084 | 91.9% |

Centring within each source is kept by the rule fixed in advance: its median margin is larger. It mainly lowers the floor; it does not raise same-subtype ρ.

The ceilings (two halves of a source's donors) are 0.72 to 0.88 for the common subclasses in GSE263468 and GSE284141, lower in GSE243292 (shallow), and lowest in GSE303823. They are in `tables/main/ceilings.tsv`. The normal range per subclass is in `tables/main/normal_range.tsv`.

## 4. Genes that differ, grouped by likely cause

**Rule (fixed in advance).** |log2 fold change| ≥ 1 at a common depth, and larger than the largest difference between any two unsorted studies for that subclass.

**Two additions made after the first real run.** Both are descriptive; no threshold changed.
1. The same rule applied to random halves of one side's donors, as a null (`genes_differ_flag_null.tsv`).
2. For cross-study comparisons, the category "study difference": the same difference, in the same direction and ≥ 1 log2, is present between GSE263468's own unsorted fraction and that study. The comparison of sorted GSE263468 with study X inherits every GSE263468-specific difference. Each of these exceeds "the largest unsorted pair" about half the time by chance, because that pair already contains it.

Counts of flagged (gene, subclass) pairs, excluding L5 ET and Sst Chodl:

| Cause | Within GSE263468 | vs GSE263468 unsorted BA9 | vs GSE243292 | vs GSE303823 | vs GSE284141 |
|---|---|---|---|---|---|
| Study difference (also GSE263468 unsorted vs that study) | n/a | n/a | 3,972 | 3,089 | 1,180 |
| Glial marker (non-neuronal ambient) | 1 | 0 | 255 | 189 | 88 |
| Other-neuron marker (neuronal ambient) | 2 | 2 | 17 | 17 | 8 |
| Mitochondrial or ribosomal | 0 | 0 | 21 | 9 | 6 |
| Sex-linked | 0 | 0 | 37 | 18 | 1 |
| *RBFOX3* (gate marker) | 0 | 0 | 13 | 7 | 0 |
| Stress or immediate-early | 0 | 0 | 1 | 1 | 1 |
| Other | 0 | 1 | 750 | 644 | 194 |
| **Total** | **3** | **3** | 5,066 | 3,974 | 1,478 |

**Within GSE263468.** Three flagged pairs in 16 subclasses. The same rule flags 1 to 34 genes between random halves of one fraction's donors. L5 ET (1,132 flags) and Sst Chodl (69) have 45 to 166 nuclei a side; the halves null flags more for them (1,793 to 3,658 and 443 to 599). Drop-seq is the same: 0 or 1 flags in 12 subclasses, and in the other 6 (at most about 800 nuclei a side) fewer flags than the halves null. **No gene-level effect of the sort is detected.**

**Across studies.** Most flags are differences between GSE263468 and the other study that its unsorted nuclei share:
- 78% against GSE243292 and GSE303823;
- 80% against GSE284141.

Most of the rest sit just over the line: the sorted difference exceeds 1 while the unsorted one falls just short of it.

Whole categories, as the median log2 fold change over every expressed gene of the category, median over 16 subclasses (`gene_category_shift.tsv`):

| Category | Sorted vs unsorted, same donors | Sorted GSE263468 vs GSE243292 (its unsorted fraction vs GSE243292) |
|---|---|---|
| Glial markers (about 1,540 genes) | 0.00 (−0.01 to 0.01) | −0.08 (−0.09) |
| Other-neuron markers (neuronal ambient) | +0.12 (0.02 to 0.23) | −0.49 (−0.62) |
| Mitochondrial and ribosomal | +0.14 (0.05 to 0.26) | −0.77 (−0.82) |
| Stress or immediate-early | +0.04 | −0.70 (−0.74) |
| *RBFOX3* | 0.00 (Chandelier +0.92) | +1.55 (+1.37) |
| All other genes | +0.01 | +0.05 (+0.02) |

**Reading.**
- Inside GSE263468, sorting shifts whole categories only slightly. Sorted neurons carry a little more transcript of other neurons and of mitochondria and ribosomes, as expected when the ambient pool of a NeuN-sorted suspension is neuronal. They carry no less glial transcript.
- The large category differences are between GSE263468 (both fractions) and the other studies:
  - less mitochondrial, ribosomal and immediate-early transcript in GSE263468. Both its fractions passed a sorter, which removes cytoplasmic ambient RNA (Caglayan 2022, R3 4.4). This is my reading; cause not tested;
  - 1.4- to 2.6-fold more *RBFOX3* in its neurons. GSE263468's quantification differs: spliced plus unspliced reads (spec 4.4).

## 5. RBFOX3: how the NeuN transcript relates to neurons and to other cell types

### 5.1 By neuronal subclass, unsorted nuclei only (the prediction of spec 7.8)

`rbfox3_by_subtype.tsv`, documented in `rbfox3_by_subtype.README.md`.

**Timing.** The code that computes it (`02_profiles.py`, 11:59 UTC) and the ranking rule (`03_summarise.py`, 13:00:20 UTC) were written before F5's result existed (13:01:20 UTC). F6 first opened an F5 output at about 13:35 UTC.

**Method.** Centred log2 CPM, median over the four frontal 10x studies.

| Rank | Subclass | Score (centred log2 CPM) | Range over 4 studies | Detection at 1,000 counts (median) |
|---|---|---|---|---|
| 1 | L5 IT | +0.70 | 0.61 to 0.81 | 39% |
| 2 | Lamp5 | +0.61 | 0.46 to 0.77 | 35% |
| 3 | L6 CT | +0.59 | 0.29 to 0.78 | 36% |
| 4 | Lamp5 Lhx6 | +0.58 | 0.41 to 0.64 | 36% |
| 5 | L6 IT | +0.56 | 0.45 to 0.64 | 35% |
| 6 | L6b | +0.52 | 0.43 to 0.68 | 34% |
| 7 | L6 IT Car3 | +0.50 | 0.44 to 0.57 | 32% |
| 8 | L2/3 IT | +0.43 | 0.39 to 0.53 | 33% |
| 9 | Sncg | +0.34 | −0.07 to 0.59 | 30% |
| 10 | L4 IT | +0.09 | 0.01 to 0.17 | 26% |
| 11 | Pax6 | −0.11 | −0.40 to 0.04 | 22% |
| 12 | L5 ET | −0.12 | −0.17 to 0.23 | 23% |
| 13 | Sst | −0.22 | −0.31 to −0.05 | 22% |
| 14 | L5/6 NP | −0.28 | −0.32 to −0.20 | 21% |
| 15 | Vip | −0.30 | −0.38 to −0.17 | 21% |
| 16 | Sst Chodl | −0.72 | −0.80 to −0.38 | 15% |
| 17 | Pvalb | −0.77 | −1.04 to −0.43 | 17% |
| 18 | **Chandelier** | **−2.45** | **−3.29 to −1.76** | **5%** |

**Consistency.** Spearman between studies is 0.85 to 0.93 for each of the six pairs (`tables/rbfox3_rank_consistency.tsv`).

**Detection in GSE263468 was checked first** (spec 7.8). *RBFOX3* passes both detection floors there, at 669 CPM in its unsorted neurons against 255 to 462 elsewhere.

**Against the literature (R3 4.5).**
- Expected and seen: Vip and Pvalb low (Pressl 2024; Ruf 2026), Lamp5 high.
- Not seen: layer 4 IT is mid-ranked, not low, and L2/3 IT is mid-ranked, not top.

### 5.2 Against F5's relative capture (A): a confirmatory test of the prespecified prediction

**The prediction (spec 7.8; R3 5, step 8).** Subclasses that express less of the gate's marker are the ones the sort loses. The test is a rank correlation, across subclasses, between the marker ranking and relative capture from the paired comparison, expected positive.

**The inputs.**
- The ranking: `score_median_centred_log2cpm` in `rbfox3_by_subtype.tsv`, fixed before F5's result existed (5.1).
- F5's paired estimates: `headline_paired_subclass.tsv`, rows `source=cus, qc=g300, stratum=10x`, `log2_rc`. 17 subclasses are assessable; Sst Chodl is not.

**Intervals, and why these.** The two quantities are each estimated from donors, and GSE263468's donors feed both: its unsorted BA9 nuclei enter the RBFOX3 score, and its paired units give the capture. So four intervals are reported:

1. **Joint donor bootstrap** (2,000 draws).
   - GSE263468 donors are resampled once and used in both the capture estimate and the RBFOX3 score. F5's estimator was re-implemented and reproduces its table to 1e−16.
   - The other three studies' donors are resampled independently.
   - It shows how much the correlation moves with the donors who happen to be in the data. It holds the set of 17 subclasses fixed, so it cannot say whether that set shows an association by chance.
2. **One-sided permutation test over subclasses** (100,000 permutations). This tests the prespecified hypothesis itself: is the rank association across these subclasses larger than chance arrangements give? Subclasses, not donors, are the units of that hypothesis. It is the test to read for "does RBFOX3 predict capture".
3. **Delete-one-donor jackknife** over GSE263468's donors (23), as R3 named, with leave-one-donor-out ranges.
4. **Leave-one-subclass-out ranges**, to show influence.

| Predictor | Subclasses | Statistic | Estimate | One-sided permutation p | Donor bootstrap 95% | Jackknife 95% | Leave one subclass out |
|---|---|---|---|---|---|---|---|
| **Prespecified RBFOX3 score** | all 17 | **Spearman** | **0.35** | **0.083** | 0.24 to 0.57 | 0.04 to 0.67 | 0.22 to 0.51 |
| | without Chandelier (16) | Spearman | 0.22 | 0.20 | 0.08 to 0.48 | −0.16 to 0.60 | 0.11 to 0.40 |
| | interneurons (8) | Spearman | 0.38 | 0.18 | 0.26 to 0.71 | 0.08 to 0.69 | 0.07 to 0.64 |
| | interneurons without Chandelier (7) | Spearman | 0.07 | 0.45 | −0.11 to 0.57 | −0.39 to 0.53 | −0.37 to 0.43 |
| | excitatory (9) | Spearman | −0.25 | 0.75 | −0.63 to 0.27 | −1.32 to 0.82 | −0.38 to 0.07 |
| | all 17 | Pearson | 0.79 | 0.007 | 0.68 to 0.84 | 0.69 to 0.88 | 0.32 to 0.84 |
| | without Chandelier | Pearson | 0.32 | 0.12 | 0.15 to 0.46 | 0.14 to 0.49 | 0.22 to 0.43 |
| | interneurons | Pearson | 0.83 | 0.045 | 0.71 to 0.89 | 0.73 to 0.92 | 0.15 to 0.96 |
| **Share of nuclei with zero RBFOX3 counts at 1,000 counts** (predicted negative) | all 17 | Spearman | −0.38 | 0.066 | −0.58 to −0.21 | −0.63 to −0.13 | −0.58 to −0.26 |
| | without Chandelier | Spearman | −0.26 | 0.17 | −0.50 to −0.06 | −0.56 to 0.04 | −0.49 to −0.19 |
| | interneurons | Spearman | −0.48 | 0.12 | −0.74 to −0.26 | −0.80 to −0.15 | −0.75 to −0.21 |
| | interneurons without Chandelier | Spearman | −0.21 | 0.33 | −0.61 to 0.11 | −0.70 to 0.27 | −0.60 to 0.26 |
| | all 17 | Pearson | −0.70 | 0.005 | −0.75 to −0.59 | −0.78 to −0.61 | −0.77 to −0.36 |
| Score without GSE263468 (no shared donors) | all 17 | Spearman | 0.39 | 0.060 | 0.24 to 0.58 | 0.15 to 0.63 | 0.27 to 0.56 |

The full table, including Pearson for every subset, is `rbfox3_vs_capture.tsv`. The values per subclass are in `rbfox3_vs_capture_by_subclass.tsv`.

**What it means.**
- **The prespecified test is positive in direction but not significant.** Spearman is 0.35 over 17 subclasses, one-sided p = 0.08. The donor bootstrap and the jackknife show the estimate is stable to which donors were sampled. The permutation test shows that, across 17 subclasses, a rank correlation this size arises by chance about one time in twelve.
- **One subclass carries it.**
  - Chandelier cells have the lowest transcript by far: zero RBFOX3 counts in 95% of nuclei at 1,000 counts, against 61 to 85% for every other subclass. They are the one subclass depleted, at 0.34.
  - That is why Pearson (0.79, p = 0.007) and the zero-count share as a Pearson correlation (−0.70, p = 0.005) are strong.
  - Without chandelier cells, the rank association is weak (0.22, p = 0.20), and within interneurons it vanishes (0.07).
- **The ranking does not explain the rest.**
  - Pvalb, second lowest (zero-count share 83%), is captured at 0.95.
  - Sncg (rank 9) is captured at 0.68.
  - Excitatory subclasses span little capture (0.98 to 1.12) and show no relation.
  - The modest depletion of Sncg, Pax6, Vip and Sst (0.68 to 0.75) has another cause, or one this transcript does not measure.
- **Independence check.** A score built without GSE263468, so sharing no donors with the capture estimate, gives the same answer (Spearman 0.39, p = 0.06).
- **Status for other datasets.** Per spec 7.8, the marker counts as validated only if it predicts capture here. On the prespecified rank test it does not reach that, so for other NeuN-sorted datasets it is supporting evidence at most, and only for the one extreme subclass. Whether "RBFOX3 transcript about 5-fold below the neuronal mean" is a usable flag for loss is a hypothesis with one supporting case.

**Caveat (Chung 2021; R3 4.5).** The gate selects on NeuN protein, which depends on amount and phosphorylation. Within nuclei, transcript and protein have been found inversely related. A subclass-level transcript ranking predicting protein-level capture is an inference, made here as spec 7.8 prescribes. It is not a measurement of what the sorter saw.

### 5.3 Across the twelve broad classes, unsorted material (B)

`rbfox3_by_class.tsv`:
- per study (GSE263468 unsorted 10x and Drop-seq separately, GSE243292, GSE303823, GSE284141, GSE138852, GSE287652);
- per class;
- by two labellings, both read through A13's definitive tables (`decisions/label_to_class/`, copied to `config/a13/`): the custom team's curated `cell_state`, and SEA-AD MapMyCells per cell through the supertype, with `Micro-PVM_1` → other myeloid.

Medians and ranges below are over the six 10x sources with ≥ 30 nuclei of the class, custom-team labelling:

| Class | Nuclei | Fold below all neurons (CPM) | Detection at 1,000 counts | Any count, raw |
|---|---|---|---|---|
| Excitatory neurons | 148,835 | 0.93 (above the neuronal mean) | 27% (22 to 47%) | 70% |
| Inhibitory neurons | 55,965 | 1.5 | 22% (15 to 32%) | 61% |
| *Chandelier (subclass, for reference)* | | *about 7 (4 to 12)* | *5%* | |
| Endothelial | 4,741 | 5.9 (3.6 to 24) | 3.5% (1.6 to 12%) | 10% |
| Mural | 4,018 | 10 (2.5 to 263) | 2.4% (0 to 11%) | 4.5% |
| Microglia | 21,355 | 11 (3.4 to 34) | 3.1% (1.4 to 6.7%) | 4.5% |
| Astrocytes | 49,686 | 17 (9.7 to 47) | 1.7% (0.7 to 2.6%) | 3.2% |
| Oligodendrocytes | 164,934 | 18 (9.6 to 46) | 1.5% (0.8 to 2.4%) | 2.3% |
| Oligodendrocyte precursors | 24,699 | 20 (6.4 to 68) | 1.2% (0.6 to 3.6%) | 3.5% |
| Ependymal (GSE303823 only) | 1,097 | 116 | 0.2% | 0.9% |
| Fibroblast, lymphoid, other myeloid | too few nuclei in most studies | | | |

The SEA-AD labelling gives the same picture: glia 10- to 16-fold below neurons, vascular and myeloid 6- to 9-fold.

**Reading.**
- **Glia sit a median 17- to 20-fold below neurons in RBFOX3 transcript** (range 6- to 68-fold between studies). 1 to 3% of glial nuclei would show a count at 1,000 counts, against 22 to 27% of neurons. Microglia and vascular cells sit a median 6- to 11-fold below.
- The low but non-zero glial values are what ambient neuronal RNA in an unsorted suspension would give. The fold below neurons is largest in GSE263468 (45- to 70-fold for glia), whose suspensions passed a sorter. This is my reading.
- **No non-neuronal class carries RBFOX3 transcript often enough to suggest a NeuN-positive population.** The glial nuclei in the NeuN-sorted fraction (5.4) are not RBFOX3-high either.
- **Chandelier cells sit inside the non-neuronal range by this measure.** Their detection at 1,000 counts (5%) is between microglia and endothelial cells, and below every other neuronal subclass (Pvalb 17%).

### 5.4 GSE263468, sorted against unsorted, per class and per subclass (C)

`rbfox3_sorted_vs_unsorted.tsv`: 26 paired 10x units, 21 donors.
- **Paired.** Donors with ≥ 10 nuclei of the group in both fractions; mean donor log2 ratio with a t interval.
- **Pooled.** All nuclei of each fraction summed.

| Group | Nuclei sorted / unsorted | CPM sorted / unsorted | Detection at 1,000, sorted / unsorted | Paired donors: mean log2 ratio [95% t] (donors sorted-higher / n) |
|---|---|---|---|---|
| Excitatory neurons | 94,557 / 40,932 | 747 / 743 | 48% / 48% | −0.01 [−0.06, 0.04] (10 / 21) |
| Inhibitory neurons | 28,311 / 14,575 | 449 / 447 | 33% / 32% | +0.05 [0.02, 0.09] (15 / 21) |
| **Chandelier** | 595 / 621 | **117 / 57** | **10.1% / 5.3%** | **+0.89 [0.43, 1.36] (14 / 15)** |
| Vip | 6,512 / 3,481 | 457 / 433 | 32% / 29% | +0.13 [0.05, 0.22] (16 / 21) |
| Sst | 5,113 / 2,997 | 475 / 490 | 35% / 35% | +0.17 [−0.10, 0.43] (13 / 21) |
| Pvalb | 9,139 / 4,247 | 278 / 269 | 23% / 22% | +0.01 [−0.08, 0.10] (13 / 20) |
| Sncg, Pax6, Lamp5, Lamp5 Lhx6 | | | | −0.12 to +0.02, intervals spanning 0 |
| All excitatory subclasses | | | | −0.04 to +0.07, intervals spanning 0 |
| Astrocytes (custom) | 671 / 9,286 | 25 / 13 | 2.6% / 1.5% | −0.44 [−1.55, 0.67] (10 / 18) |
| Oligodendrocytes (custom) | 600 / 28,083 | 25 / 14 | 1.7% / 1.3% | −1.34 [−2.95, 0.27] (6 / 12) |
| Microglia (custom) | 158 / 3,595 | 49 / 20 | 3.8% / 1.4% | 5 donors only |
| OPC (custom) | 104 / 3,973 | 20 / 9 | 1.4% / 1.0% | 3 donors only |
| OPC (SEA-AD per cell) | 140 / 3,949 | 139 / 11 | 12.3% / 1.1% | 5 donors only |
| Endothelial, mural, fibroblast (SEA-AD) | 50 / 120 together | 650 to 780 / 280 to 330 | 34 to 53% / 17 to 19% | too few |

**Description, not interpretation.** Sorting selects on protein; the transcript is downstream and noisy within a nucleus.

- **Neurons.** Within a subclass, sorted and unsorted nuclei carry the same RBFOX3 transcript, with three exceptions.
  - **Chandelier cells: the sorted ones carry twice the transcript.** Pooled 117 against 57 CPM; 14 of 15 donors higher. Of all subclasses, this one sits nearest the bottom of the RBFOX3 range, so a gate on NeuN level would cut it, keeping the higher part. That fits the capture result (0.34) and the ranking. It also means the sorted chandelier population is not a random sample of chandelier cells.
  - Vip and, less clearly, Sst show smaller shifts in the same direction (+0.13 and +0.17).
  - Pvalb shows none.
- **Glia in the NeuN-sorted fraction.**
  - Pooled, they carry about twice the RBFOX3 transcript of the same class in the unsorted fraction: 1.7 to 3.8% against 1.0 to 1.5% at 1,000 counts. Paired over donors the difference is not consistent, and the intervals span 0.
  - They remain 14- to 35-fold below neurons. So by transcript they look like glia carrying slightly more neuronal ambient RNA, which a NeuN-sorted suspension has by design. They do not look like neurons or neuron-glia doublets.
  - **The exceptions are small groups.**
    - The 140 nuclei that SEA-AD MapMyCells calls OPCs in the sorted fraction (12% detection, 139 CPM) look partly neuronal. F5 saw the same in Drop-seq: at low depth the classifier calls some neurons OPCs.
    - About 50 sorted nuclei called vascular sit at neuronal RBFOX3 levels, so they are more likely doublets or misclassified neurons.
  - F3's per-cell statuses can test this directly with `rbfox3_per_cell.tsv.gz`.

### 5.5 A per-nucleus file for F3 (D)

`results/sort_audit/fasttrack/profiles/rbfox3_per_cell.tsv.gz` on NEMO, documented in `rbfox3_per_cell.README.md`:
- **Rows.** 891,195: every nucleus of the seven deposits.
- **Columns.** `cell_key` (F1's key), `study`, `rbfox3_count` (raw), `total_counts_U0`, `total_counts_all` and `n_genes`.
- **`total_counts_U0`.** The denominator of every CPM in this report: counts over the 9,784 genes measured in the four frontal studies that pass the detection floors, *RBFOX3* included. 8,004 of those genes are present in GSE138852 and 9,515 in GSE327289.
- **`total_counts_all`.** Counts over every gene of the deposit.
- **Detection at 1,000 counts.** The expected share of nuclei with at least one *RBFOX3* count when each nucleus is binomially thinned to 1,000 counts. It uses `total_counts_all`.

## 6. Secondary analyses

| Analysis | Result |
|---|---|
| Drop-seq, within GSE263468 (56 paired units, 33 donors; `tables/dropseq/`) | 18 of 18 reciprocal matches, ρ 0.45 to 0.81, positions 0.91 to 1.16. Genes: as 10x. Its references are the 10x frontal studies (not chemistry-matched) |
| Entorhinal studies as references (`tables/entorhinal/`) | Against GSE287652: 17 of 18 match (L5 ET does not). GSE138852 is too small to give profiles at 100,000 counts for most subclasses. Centring is kept there too (margin 0.27) |
| ≥ 500 genes per nucleus (`tables/main_500genes/`) | Identical verdicts; within-study ρ within 0.013 |
| All three GSE263468 regions on the sorted side against other studies | Identical verdicts (`cross_allregions_*` in `verdicts_by_subtype.tsv`) |

## 7. Caveats that bear on these numbers

- **Labels.** The labels are the custom team's per-cell MapMyCells SEA-AD subclasses. They take no metadata, so the sort cannot have influenced them. They exist only for nuclei that passed that team's QC: 394,349 of 424,528 in GSE263468. The class tables also use that team's curated `cell_state` (cluster-smoothed, made by a pipeline that could see the sort column), and that team's `Exclude (QC)` clusters were left out on both sides.
- **The reference is not independent of the sort.** SEA-AD was built mostly from NeuN-sorted nuclei (spec 7.13). A neuron type the gate loses is thin in the reference, and would match badly everywhere, not just on one side.
- **GSE263468's quantification.** 891 genes fail the tenfold detection floor in GSE263468 (814 only there), including *SNAP25* (10 CPM against 803 to 973), *PLP1*, *AQP4*, *GFAP*, *SCN1A* and *THY1*. They are excluded from every comparison and listed in `tables/main/genes_dropped.tsv`.
- **Study-level differences.** GSE263468's neuronal *RBFOX3* is 1.4- to 2.6-fold higher than in the other frontal studies, which is why RBFOX3 is compared within study, centred, everywhere.
- **Depth.** Drop-seq is analysed apart. Ceilings are lower in the shallow GSE243292.
- **GSE303823** contains non-cortical tissue (spec 3.2). It is the source of most failures to match, sorted or not.
- **Intervals.** The jackknife replicates use depth-scaled, not thinned, profiles; this deviates from plan section 4. Monte Carlo noise in each replicate would be multiplied by D − 1. The intervals are centred on the thinned estimate.
- **The same-donor comparison has no study difference in it.** Its ceiling (halves of different donors) is a conservative yardstick.
- **Synaptic genes.** No synaptic gene list was available offline, so "non-nuclear ambient" is annotated only for mitochondrial and ribosomal genes.

## 8. What was run, what was inferred, what was left out

**Ran** (NEMO jobs, all in `actions_reasons_log.txt`):

| Job | Step |
|---|---|
| 63971431 | Inspection |
| 63971722 to 63971727 | First pseudobulk pass (custom-object labels) |
| 63973082 | Pass with F1's labels: every cell's label, library and gene count agree with the first pass |
| 63973083, 63973263, 63973319 | Analyses. Main results are identical across the three runs; the later runs added descriptive gene tables |
| 63973277, 63973320 | Summaries |
| 63973378 | Per-nucleus RBFOX3 |
| 63973401 | RBFOX3 tables and the F5 comparison |

Job 63973256 was cancelled by me before it wrote anything.

**Synthetic tests** (`tests/run_tests.sh`) pass:
- a planted label swap is exposed;
- planted quantification gaps are caught;
- planted shift genes are found (18 of 20);
- the gene choice is byte-identical when the sorted side is scrambled.

**Inferred, not tested.**
- Which non-cortical neurons GSE303823's mismatching labels hold.
- That lower mitochondrial, ribosomal and immediate-early transcript in GSE263468 reflects its suspensions having passed a sorter.
- That the extra RBFOX3 in sorted chandelier nuclei reflects the gate selecting high-NeuN cells.
- That glial nuclei's low RBFOX3 is ambient RNA.

**Left out.**
- MetaNeighbor and a proportionality measure (R3 sensitivity analyses).
- F2's labels: the check against them is not done.
- A synaptic-gene category.
- Figures: the report agent is making them.
- GSE327289 and the Tier 2 depletion study in the profile comparison. They contain no neurons to compare.

## 9. Files

| File | What |
|---|---|
| `verdicts_by_subtype.tsv` | Per subclass and comparison: best match, reciprocity, ρ with jackknife CI, floor, normal range, ceiling, position, verdict, Δρ against GSE263468 unsorted, identifiability among unsorted studies |
| `similarity_matrix.tsv` | Every subtype × subtype ρ (primary variant), all comparisons and baseline pairs, with SD over thinnings |
| `rbfox3_by_subtype.tsv` (+ README) | Prespecified RBFOX3 ranking by neuronal subclass, unsorted only |
| `rbfox3_vs_capture.tsv`, `rbfox3_vs_capture_by_subclass.tsv` | (A) |
| `rbfox3_by_class.tsv` | (B) |
| `rbfox3_sorted_vs_unsorted.tsv` | (C) |
| `rbfox3_per_cell.tsv.gz` (NEMO only, 12.6 MB; + README) | (D) |
| `tables/<analysis>/` | Baselines, ceilings, genes dropped and kept, gene sets, genes that differ, category shifts, donor-level values, inventory of profiles |
| `config/f6_config.json`, `config/ieg_stress_genes.tsv`, `config/a13/` | Fixed parameters and lists |
| `scripts/`, `tests/` | Code; `run_pass2.sh`, `run_analyses.sh`, `run_summarise.sh` are the job drivers |
