# B3: does a metadata flag change the cell-type composition findings?

Track B, agent B3, for Mrinal Joshi. 2026-11-13, first complete version at about 13:30 UTC. Methods and sources: `methods.md`. Every step, command and job: `actions_reasons_log.txt`. Tables on NEMO: `results/sort_audit/analyses/metadata_sensitivity_composition/tables/` (same files in `tables/` here).

**Not blind.** The cell-type labels are the three teams' own (custom, fable5.1, ClawBio), made by pipelines that could see the metadata, including the sort fraction. They are not the blind labels of the sort-audit spec.

## In short

- **The finding being tested.** With the sorted material removed, AD donors have a **lower share of GABAergic interneurons** and a **higher share of microglia** than control donors. This holds in both pools and with all three teams' labels. The two effects are log2 −0.5 to −1.0 and +0.5 to +1.0, measured as the study-adjusted change in each class's log-ratio to the geometric mean of all classes. Both reach BH q < 0.05 only for some labellings: GABAergic in two of three in ALL, both classes with the custom labels in excGSE263468. propeller (logit) and a random-effects meta-analysis of the per-study estimates give the same picture. No other class changes clearly.
- **No metadata flag matters detectably, in either pool, for any cell type, with any team's labels.** The rule, fixed before any interaction or calibration result was read (the full-data effects had been seen), needs both a flag × condition interaction at q < 0.05 and a subset that departs from the full data more than random subsets of the same size. No flag passes both.
- **Most flags cannot be tested in excGSE263468**, because there they split along study lines. Chemistry, region and sort are **not separable** from study. APOE4, age and PMI are **not assessable**: a half has fewer than three AD or three control donors. Only sex, and leaving out GSE138852, GSE284141 or GSE303823, can be tested. GSE263468 is what makes chemistry, region, APOE4, PMI and sort testable in ALL, because those flags vary within its donors. Age is still not assessable there (2 control donors at or above the median age).
- **The sort flag changes the finding most, but it cannot be separated from study where its effect is largest.** Adding GSE327289's vascular-selected nuclei to excGSE263468 turns the microglia effect from about +0.7 to +1.0 into about 0. The shift is −0.72 to −0.80 log2, with the 95% interval excluding 0 for all three labellings. It also shrinks the GABAergic effect by two-thirds or more (shift +0.49 to +0.70). The sort × condition interaction is strong (microglia q < 0.001, GABAergic q ≤ 0.012, all three labellings), but sorted material in this pool is one study, so the verdict is "not separable". In ALL, where GSE263468's NeuN+ fraction can be compared within donors, the interaction is not significant. The NeuN+ half does depart from the full data more than random subsets do, for glutamatergic and oligodendrocyte with all three labellings; the unsorted half departs for OPC. Including the NeuN+ fraction flips the sign of the OPC effect (shift +0.39 to +0.48, interval excludes 0).
- **Whose labels: the verdicts do not depend on it; the effect sizes do, a little.** On the same donors, the ten effects correlate at r = 0.88 to 0.99 between labellings. The largest difference is 0.47 log2, and up to 5 of 10 classes differ beyond their bootstrap interval for a given pair. The custom labels give GABAergic and microglia effects about 0.25 log2 stronger than the other two in excGSE263468. That is why only the custom labels reach q < 0.05 there: a difference in significance that is partly, not wholly, a real difference in effect.

## Table 1. Flag by cell type

How to read it:

- **Rows.** One row per flag × cell type. A flag that is not separable or not assessable for every class and every labelling gets one row.
- **Effects.** Log2 change in the class's log-ratio to the geometric mean of all ten classes, AD minus control, adjusted for study. The 95% interval comes from 1,000 bootstrap resamples of donors within study × condition.
- **Numbers shown** are from the custom labels. The verdict column gives all three labellings.
- **Half 1 and Half 2** are the flag's two groups, in the order named in column 2 (AD/control units). For a study left out, Half 1 is the data without that study and Half 2 is the study alone.
- **Agreement vs matched random subsets.** The calibration p is the share of 1,000 random subsets that depart from the full-data effect at least as much as this half does. The random subsets have the same number of donors per study × condition as the half; for a study left out, the same number per condition. Small p means the half departs from the full data more than chance would.
- **Interaction.** The flag × condition coefficient, from limma (robust empirical Bayes), with BH q across the ten classes of that flag. This is the direct test of whether the flag matters.
- **Verdict.** "matters" needs both interaction q < 0.05 and calibration p < 0.05 in a half. A note marks where one criterion holds alone.

### 1a. TIER1+TIER2 excGSE263468 (six studies; sorted = GSE327289)

| Flag (data) | Halves: AD/control units | Cell type | Full data | Half 1 | Half 2 | Agreement vs matched random subsets: p (half 1; half 2) | Interaction flag × condition: log2, q | Verdict (custom; fable5.1; ClawBio) |
|---|---|---|---|---|---|---|---|---|
| sex (sorted excluded) | female: 10/7; male: 14/13 | glutamatergic neuron | −0.47 [−0.91, −0.04] | −0.63 [−1.36, +0.12] | −1.04 [−1.40, −0.67] | 0.883; 0.168 | −0.37, q=0.969 | no detectable effect (all three) |
| sex (sorted excluded) | female: 10/7; male: 14/13 | GABAergic interneuron | −1.03 [−1.59, −0.48] | −0.37 [−1.24, +0.53] | −1.14 [−1.55, −0.76] | 0.121; 0.623 | −0.24, q=0.969 | no detectable effect (all three) |
| sex (sorted excluded) | female: 10/7; male: 14/13 | astrocyte | −0.20 [−0.69, +0.24] | +0.00 [−0.89, +0.97] | +0.08 [−0.64, +0.76] | 0.647; 0.444 | +0.24, q=0.969 | no detectable effect (all three) |
| sex (sorted excluded) | female: 10/7; male: 14/13 | oligodendrocyte | +0.27 [−0.25, +0.82] | +1.39 [+0.12, +2.57] | −0.54 [−0.99, −0.07] | 0.084; 0.168 | −0.90, q=0.969 | no detectable effect (all three) |
| sex (sorted excluded) | female: 10/7; male: 14/13 | oligodendrocyte precursor cell | −0.36 [−0.63, −0.07] | +0.01 [−0.35, +0.38] | −0.30 [−0.68, +0.05] | 0.429; 0.685 | −0.08, q=0.977 | no detectable effect (all three) |
| sex (sorted excluded) | female: 10/7; male: 14/13 | microglial cell (incl. PVM) | +0.96 [+0.28, +1.63] | +1.07 [+0.68, +1.55] | +1.31 [+0.03, +2.49] | 0.822; 0.356 | +0.29, q=0.969 | no detectable effect (all three) |
| sex (sorted excluded) | female: 10/7; male: 14/13 | endothelial cell | +0.54 [−0.07, +1.14] | −0.54 [−1.41, +0.28] | +0.90 [+0.49, +1.34] | 0.013; 0.163 | −0.00, q=0.997 | no detectable effect (all three) — custom: outside the random-subset range, but interaction q>=0.05 |
| sex (sorted excluded) | female: 10/7; male: 14/13 | brain vascular cell (mural/fibroblast) | +0.13 [−0.30, +0.53] | −0.27 [−0.61, +0.08] | +0.61 [+0.15, +1.13] | 0.106; 0.334 | −0.12, q=0.977 | no detectable effect (all three) |
| sex (sorted excluded) | female: 10/7; male: 14/13 | T cell (incl. NK) | +0.21 [−0.31, +0.72] | −0.29 [−0.89, +0.31] | +0.27 [−0.38, +0.95] | 0.488; 0.827 | +0.41, q=0.969 | no detectable effect (all three) |
| sex (sorted excluded) | female: 10/7; male: 14/13 | ependymal cell | −0.05 [−0.49, +0.35] | −0.38 [−1.73, +0.94] | −0.16 [−0.49, +0.19] | 0.616; 0.575 | +0.78, q=0.969 | no detectable effect (all three) |
| chemistry (sorted excluded) | 10x_v3: 16/18; other: 11/5 | all ten | | | | | | not separable in all three: no study holds both levels with both conditions: the flag splits along study lines |
| region (sorted excluded) | frontal: 24/10; other: 3/13 | all ten | | | | | | not separable in all three: no study holds both levels with both conditions: the flag splits along study lines |
| apoe4 (sorted excluded) | e4_carrier: 6/0; no_e4: 2/2 | all ten | | | | | | not assessable in all three: a half has fewer than 3 AD or 3 control units |
| age (sorted excluded) | ge_median: 0/0; lt_median: 12/4 | all ten | | | | | | not assessable in all three: a half has fewer than 3 AD or 3 control units |
| pmi (sorted excluded) | ge_median: 7/1; lt_median: 5/3 | all ten | | | | | | not assessable in all three: a half has fewer than 3 AD or 3 control units |
| sort (sorted included) | unsorted: 27/23; sorted: 16/7 | all ten | | | | | | not separable in all three: no study holds both levels with both conditions: the flag splits along study lines |
| study left out: GSE138852 (sorted excluded) | without: 24/20; only: 3/3 | glutamatergic neuron | −0.47 [−0.91, −0.04] | −0.92 [−1.40, −0.44] | +1.50 [+0.26, +2.72] | 1e-03 (leave-out half) | −2.42, q=0.096 | no detectable effect (all three) — custom: outside the random-subset range, but interaction q>=0.05 |
| study left out: GSE138852 (sorted excluded) | without: 24/20; only: 3/3 | GABAergic interneuron | −1.03 [−1.59, −0.48] | −0.98 [−1.49, −0.49] | −1.25 [−3.95, +0.65] | 0.651 (leave-out half) | +0.26, q=0.818 | no detectable effect (all three) |
| study left out: GSE138852 (sorted excluded) | without: 24/20; only: 3/3 | astrocyte | −0.20 [−0.69, +0.24] | −0.01 [−0.61, +0.57] | −1.04 [−1.70, −0.38] | 0.085 (leave-out half) | +1.03, q=0.435 | no detectable effect (all three) |
| study left out: GSE138852 (sorted excluded) | without: 24/20; only: 3/3 | oligodendrocyte | +0.27 [−0.25, +0.82] | +0.13 [−0.45, +0.71] | +0.90 [−0.11, +1.87] | 0.313 (leave-out half) | −0.77, q=0.554 | no detectable effect (all three) |
| study left out: GSE138852 (sorted excluded) | without: 24/20; only: 3/3 | oligodendrocyte precursor cell | −0.36 [−0.63, −0.07] | −0.24 [−0.58, +0.09] | −0.88 [−1.56, −0.19] | 0.159 (leave-out half) | +0.63, q=0.554 | no detectable effect (all three) |
| study left out: GSE138852 (sorted excluded) | without: 24/20; only: 3/3 | microglial cell (incl. PVM) | +0.96 [+0.28, +1.63] | +1.25 [+0.43, +2.19] | −0.35 [−0.89, +0.46] | 0.082 (leave-out half) | +1.61, q=0.239 | no detectable effect (all three) |
| study left out: GSE138852 (sorted excluded) | without: 24/20; only: 3/3 | endothelial cell | +0.54 [−0.07, +1.14] | +0.49 [−0.06, +1.02] | +0.73 [−1.43, +3.27] | 0.737 (leave-out half) | −0.24, q=0.818 | no detectable effect (all three) |
| study left out: GSE138852 (sorted excluded) | without: 24/20; only: 3/3 | brain vascular cell (mural/fibroblast) | +0.13 [−0.30, +0.53] | +0.36 [−0.07, +0.76] | −0.87 [−2.34, +0.16] | 0.051 (leave-out half) | +1.23, q=0.435 | no detectable effect (all three) |
| study left out: GSE138852 (sorted excluded) | without: 24/20; only: 3/3 | T cell (incl. NK) | +0.21 [−0.31, +0.72] | +0.06 [−0.47, +0.56] | +0.89 [−0.75, +2.56] | 0.223 (leave-out half) | −0.83, q=0.554 | no detectable effect (all three) |
| study left out: GSE138852 (sorted excluded) | without: 24/20; only: 3/3 | ependymal cell | −0.05 [−0.49, +0.35] | −0.14 [−0.67, +0.35] | +0.36 [−0.40, +1.18] | 0.306 (leave-out half) | −0.50, q=0.707 | no detectable effect (all three) |
| study left out: GSE243292 (sorted excluded) | without: 19/21; only: 8/2 | all ten | | | | | | not assessable in all three: the study has fewer than 3 AD or 3 control donors, so its own effect cannot be estimated |
| study left out: GSE284141 (sorted excluded) | without: 15/19; only: 12/4 | glutamatergic neuron | −0.47 [−0.91, −0.04] | −0.20 [−0.82, +0.39] | −0.92 [−1.47, −0.38] | 0.279 (leave-out half) | +0.72, q=0.670 | no detectable effect (all three) |
| study left out: GSE284141 (sorted excluded) | without: 15/19; only: 12/4 | GABAergic interneuron | −1.03 [−1.59, −0.48] | −1.22 [−2.10, −0.45] | −0.70 [−1.32, −0.05] | 0.483 (leave-out half) | −0.52, q=0.670 | no detectable effect (all three) |
| study left out: GSE284141 (sorted excluded) | without: 15/19; only: 12/4 | astrocyte | −0.20 [−0.69, +0.24] | −0.07 [−0.71, +0.53] | −0.44 [−1.24, +0.28] | 0.521 (leave-out half) | +0.37, q=0.687 | no detectable effect (all three) |
| study left out: GSE284141 (sorted excluded) | without: 15/19; only: 12/4 | oligodendrocyte | +0.27 [−0.25, +0.82] | +0.59 [−0.13, +1.24] | −0.26 [−1.14, +0.50] | 0.293 (leave-out half) | +0.85, q=0.583 | no detectable effect (all three) |
| study left out: GSE284141 (sorted excluded) | without: 15/19; only: 12/4 | oligodendrocyte precursor cell | −0.36 [−0.63, −0.07] | −0.03 [−0.37, +0.32] | −0.91 [−1.40, −0.43] | 0.037 (leave-out half) | +0.88, q=0.583 | no detectable effect (all three) — custom: outside the random-subset range, but interaction q>=0.05 |
| study left out: GSE284141 (sorted excluded) | without: 15/19; only: 12/4 | microglial cell (incl. PVM) | +0.96 [+0.28, +1.63] | +1.05 [+0.29, +1.83] | +0.79 [−0.40, +2.06] | 0.707 (leave-out half) | +0.26, q=0.777 | no detectable effect (all three) |
| study left out: GSE284141 (sorted excluded) | without: 15/19; only: 12/4 | endothelial cell | +0.54 [−0.07, +1.14] | +0.32 [−0.49, +1.21] | +0.91 [+0.12, +1.75] | 0.412 (leave-out half) | −0.60, q=0.670 | no detectable effect (all three) |
| study left out: GSE284141 (sorted excluded) | without: 15/19; only: 12/4 | brain vascular cell (mural/fibroblast) | +0.13 [−0.30, +0.53] | −0.19 [−0.75, +0.33] | +0.68 [+0.05, +1.32] | 0.154 (leave-out half) | −0.87, q=0.583 | no detectable effect (all three) |
| study left out: GSE284141 (sorted excluded) | without: 15/19; only: 12/4 | T cell (incl. NK) | +0.21 [−0.31, +0.72] | −0.15 [−0.84, +0.50] | +0.84 [+0.01, +1.80] | 0.180 (leave-out half) | −0.99, q=0.583 | no detectable effect (all three) |
| study left out: GSE284141 (sorted excluded) | without: 15/19; only: 12/4 | ependymal cell | −0.05 [−0.49, +0.35] | −0.08 [−0.79, +0.53] | +0.01 [−0.35, +0.38] | 0.861 (leave-out half) | −0.09, q=0.897 | no detectable effect (all three) |
| study left out: GSE287652 (sorted excluded) | without: 27/13; only: 0/10 | all ten | | | | | | not assessable in all three: the study has fewer than 3 AD or 3 control donors, so its own effect cannot be estimated |
| study left out: GSE303823 (sorted excluded) | without: 23/19; only: 4/4 | glutamatergic neuron | −0.47 [−0.91, −0.04] | −0.26 [−0.68, +0.18] | −1.11 [−2.21, +0.02] | 0.160 (leave-out half) | +0.86, q=0.516 | no detectable effect (all three) |
| study left out: GSE303823 (sorted excluded) | without: 23/19; only: 4/4 | GABAergic interneuron | −1.03 [−1.59, −0.48] | −1.03 [−1.75, −0.38] | −1.04 [−2.13, +0.06] | 0.980 (leave-out half) | +0.02, q=0.982 | no detectable effect (all three) |
| study left out: GSE303823 (sorted excluded) | without: 23/19; only: 4/4 | astrocyte | −0.20 [−0.69, +0.24] | −0.34 [−0.86, +0.15] | +0.22 [−0.87, +1.22] | 0.301 (leave-out half) | −0.56, q=0.516 | no detectable effect (all three) |
| study left out: GSE303823 (sorted excluded) | without: 23/19; only: 4/4 | oligodendrocyte | +0.27 [−0.25, +0.82] | −0.15 [−0.65, +0.29] | +1.57 [+0.06, +3.13] | 0.017 (leave-out half) | −1.72, q=0.142 | no detectable effect (all three) — custom: outside the random-subset range, but interaction q>=0.05 |
| study left out: GSE303823 (sorted excluded) | without: 23/19; only: 4/4 | oligodendrocyte precursor cell | −0.36 [−0.63, −0.07] | −0.67 [−1.03, −0.33] | +0.59 [+0.08, +1.08] | 0.004 (leave-out half) | −1.26, q=0.142 | no detectable effect (all three) — custom: outside the random-subset range, but interaction q>=0.05 |
| study left out: GSE303823 (sorted excluded) | without: 23/19; only: 4/4 | microglial cell (incl. PVM) | +0.96 [+0.28, +1.63] | +0.69 [−0.16, +1.60] | +1.77 [+1.02, +2.50] | 0.194 (leave-out half) | −1.08, q=0.357 | no detectable effect (all three) |
| study left out: GSE303823 (sorted excluded) | without: 23/19; only: 4/4 | endothelial cell | +0.54 [−0.07, +1.14] | +0.71 [−0.03, +1.47] | +0.01 [−1.27, +1.17] | 0.318 (leave-out half) | +0.70, q=0.516 | no detectable effect (all three) |
| study left out: GSE303823 (sorted excluded) | without: 23/19; only: 4/4 | brain vascular cell (mural/fibroblast) | +0.13 [−0.30, +0.53] | +0.32 [−0.19, +0.83] | −0.46 [−0.66, −0.21] | 0.151 (leave-out half) | +0.78, q=0.516 | no detectable effect (all three) |
| study left out: GSE303823 (sorted excluded) | without: 23/19; only: 4/4 | T cell (incl. NK) | +0.21 [−0.31, +0.72] | +0.63 [+0.05, +1.23] | −1.06 [−2.16, +0.14] | 0.018 (leave-out half) | +1.70, q=0.160 | no detectable effect (all three) — custom: outside the random-subset range, but interaction q>=0.05 |
| study left out: GSE303823 (sorted excluded) | without: 23/19; only: 4/4 | ependymal cell | −0.05 [−0.49, +0.35] | +0.10 [−0.19, +0.40] | −0.48 [−1.92, +0.87] | 0.239 (leave-out half) | +0.58, q=0.516 | no detectable effect (all three) |

**Under Table 1a: the sort row hides a strong interaction.** Its interaction, AD effect in GSE327289's sorted nuclei against the other five studies, is microglia +1.9 to +2.1 log2 (q < 0.001) and GABAergic −1.3 to −1.9 (q 0.004 to 0.012), in all three labellings. In GSE327289's vascular-selected fraction, AD donors have relatively *fewer* microglia, the opposite of the unsorted studies. Because sorted material here is one whole study, this cannot be told apart from a study effect: hence "not separable". `tables/verdicts.tsv` holds the numbers.

### 1b. TIER1+TIER2 ALL (seven studies; sorted = GSE263468 NeuN+ fraction and GSE327289)

| Flag (data) | Halves: AD/control units | Cell type | Full data | Half 1 | Half 2 | Agreement vs matched random subsets: p (half 1; half 2) | Interaction flag × condition: log2, q | Verdict (custom; fable5.1; ClawBio) |
|---|---|---|---|---|---|---|---|---|
| sex (sorted excluded) | female: 21/10; male: 20/22 | glutamatergic neuron | −0.30 [−0.62, +0.03] | −0.71 [−1.13, −0.30] | −0.23 [−0.50, +0.01] | 0.107; 0.712 | +0.41, q=0.533 | no detectable effect (all three) |
| sex (sorted excluded) | female: 21/10; male: 20/22 | GABAergic interneuron | −0.63 [−1.00, −0.30] | −0.56 [−1.07, −0.00] | −0.45 [−0.72, −0.17] | 0.788; 0.233 | +0.19, q=0.908 | no detectable effect (all three) |
| sex (sorted excluded) | female: 21/10; male: 20/22 | astrocyte | +0.12 [−0.28, +0.51] | −0.06 [−0.76, +0.68] | +0.49 [+0.02, +0.98] | 0.578; 0.086 | +0.49, q=0.533 | no detectable effect (all three) |
| sex (sorted excluded) | female: 21/10; male: 20/22 | oligodendrocyte | +0.35 [−0.17, +0.90] | +1.15 [−0.21, +2.72] | −0.07 [−0.63, +0.54] | 0.175; 0.317 | −0.61, q=0.533 | no detectable effect (all three) |
| sex (sorted excluded) | female: 21/10; male: 20/22 | oligodendrocyte precursor cell | −0.22 [−0.46, +0.03] | −0.11 [−0.62, +0.52] | −0.11 [−0.41, +0.17] | 0.697; 0.333 | +0.04, q=0.959 | no detectable effect (all three) |
| sex (sorted excluded) | female: 21/10; male: 20/22 | microglial cell (incl. PVM) | +0.59 [+0.15, +1.04] | +0.90 [+0.04, +1.64] | +0.71 [+0.04, +1.39] | 0.438; 0.586 | +0.02, q=0.959 | no detectable effect (all three) |
| sex (sorted excluded) | female: 21/10; male: 20/22 | endothelial cell | +0.06 [−0.41, +0.56] | +0.04 [−1.09, +0.97] | +0.07 [−0.41, +0.57] | 0.968; 0.974 | −0.54, q=0.533 | no detectable effect (all three) |
| sex (sorted excluded) | female: 21/10; male: 20/22 | brain vascular cell (mural/fibroblast) | +0.05 [−0.41, +0.52] | +0.04 [−0.90, +1.10] | −0.16 [−0.69, +0.40] | 0.983; 0.522 | −0.74, q=0.533 | no detectable effect (all three) |
| sex (sorted excluded) | female: 21/10; male: 20/22 | T cell (incl. NK) | −0.13 [−0.60, +0.38] | −0.45 [−1.55, +0.43] | −0.33 [−0.89, +0.20] | 0.508; 0.419 | +0.08, q=0.959 | no detectable effect (all three) |
| sex (sorted excluded) | female: 21/10; male: 20/22 | ependymal cell | +0.10 [−0.37, +0.58] | −0.23 [−1.48, +0.97] | +0.09 [−0.38, +0.54] | 0.485; 0.980 | +0.66, q=0.533 | no detectable effect (all three) |
| chemistry (sorted excluded) | 10x_v3: 23/23; other: 25/14 | glutamatergic neuron | −0.30 [−0.62, +0.03] | −0.68 [−1.13, −0.20] | +0.01 [−0.43, +0.43] | 0.071; 0.237 | +0.66, q=0.896 | no detectable effect (all three) |
| chemistry (sorted excluded) | 10x_v3: 23/23; other: 25/14 | GABAergic interneuron | −0.63 [−1.00, −0.30] | −0.75 [−1.20, −0.25] | −0.48 [−0.93, −0.06] | 0.453; 0.083 | +0.22, q=0.896 | no detectable effect (all three) |
| chemistry (sorted excluded) | 10x_v3: 23/23; other: 25/14 | astrocyte | +0.12 [−0.28, +0.51] | +0.20 [−0.32, +0.74] | +0.06 [−0.45, +0.58] | 0.559; 0.657 | −0.09, q=0.969 | no detectable effect (all three) |
| chemistry (sorted excluded) | 10x_v3: 23/23; other: 25/14 | oligodendrocyte | +0.35 [−0.17, +0.90] | +0.57 [−0.09, +1.24] | +0.12 [−0.58, +0.91] | 0.395; 0.258 | −0.33, q=0.896 | no detectable effect (all three) |
| chemistry (sorted excluded) | 10x_v3: 23/23; other: 25/14 | oligodendrocyte precursor cell | −0.22 [−0.46, +0.03] | −0.25 [−0.55, +0.03] | −0.31 [−0.67, +0.07] | 0.790; 0.350 | −0.04, q=0.969 | no detectable effect (all three) |
| chemistry (sorted excluded) | 10x_v3: 23/23; other: 25/14 | microglial cell (incl. PVM) | +0.59 [+0.15, +1.04] | +0.99 [+0.30, +1.68] | +0.34 [−0.22, +0.91] | 0.024; 0.116 | −0.58, q=0.896 | no detectable effect (all three) — custom: outside the random-subset range, but interaction q>=0.05 |
| chemistry (sorted excluded) | 10x_v3: 23/23; other: 25/14 | endothelial cell | +0.06 [−0.41, +0.56] | +0.26 [−0.38, +0.81] | −0.13 [−0.85, +0.55] | 0.592; 0.773 | −0.46, q=0.896 | no detectable effect (all three) |
| chemistry (sorted excluded) | 10x_v3: 23/23; other: 25/14 | brain vascular cell (mural/fibroblast) | +0.05 [−0.41, +0.52] | −0.03 [−0.54, +0.44] | +0.16 [−0.45, +0.75] | 0.707; 0.523 | +0.25, q=0.896 | no detectable effect (all three) |
| chemistry (sorted excluded) | 10x_v3: 23/23; other: 25/14 | T cell (incl. NK) | −0.13 [−0.60, +0.38] | −0.36 [−0.94, +0.19] | +0.10 [−0.49, +0.79] | 0.416; 0.378 | +0.39, q=0.896 | no detectable effect (all three) |
| chemistry (sorted excluded) | 10x_v3: 23/23; other: 25/14 | ependymal cell | +0.10 [−0.37, +0.58] | +0.05 [−0.53, +0.56] | +0.13 [−0.48, +0.79] | 0.815; 0.860 | −0.02, q=0.969 | no detectable effect (all three) |
| region (sorted excluded) | frontal: 38/21; other: 17/19 | glutamatergic neuron | −0.30 [−0.62, +0.03] | −0.52 [−0.82, −0.23] | −0.19 [−0.77, +0.48] | 1e-03; 0.994 | +0.32, q=0.744 | no detectable effect (all three) — custom: outside the random-subset range, but interaction q>=0.05 |
| region (sorted excluded) | frontal: 38/21; other: 17/19 | GABAergic interneuron | −0.63 [−1.00, −0.30] | −0.60 [−0.96, −0.31] | −0.86 [−1.50, −0.25] | 0.593; 0.140 | −0.26, q=0.744 | no detectable effect (all three) |
| region (sorted excluded) | frontal: 38/21; other: 17/19 | astrocyte | +0.12 [−0.28, +0.51] | +0.20 [−0.24, +0.61] | −0.32 [−0.78, +0.12] | 0.585; 0.055 | −0.52, q=0.744 | no detectable effect (all three) |
| region (sorted excluded) | frontal: 38/21; other: 17/19 | oligodendrocyte | +0.35 [−0.17, +0.90] | +0.09 [−0.54, +0.70] | +0.57 [−0.02, +1.13] | 0.059; 0.679 | +0.48, q=0.744 | no detectable effect (all three) |
| region (sorted excluded) | frontal: 38/21; other: 17/19 | oligodendrocyte precursor cell | −0.22 [−0.46, +0.03] | −0.16 [−0.41, +0.10] | −0.77 [−1.28, −0.24] | 0.526; 1e-03 | −0.61, q=0.541 | no detectable effect (all three) — custom: outside the random-subset range, but interaction q>=0.05 |
| region (sorted excluded) | frontal: 38/21; other: 17/19 | microglial cell (incl. PVM) | +0.59 [+0.15, +1.04] | +0.50 [−0.09, +1.09] | +0.36 [−0.43, +1.22] | 0.485; 0.651 | −0.14, q=0.792 | no detectable effect (all three) |
| region (sorted excluded) | frontal: 38/21; other: 17/19 | endothelial cell | +0.06 [−0.41, +0.56] | +0.06 [−0.39, +0.48] | +0.43 [−0.44, +1.32] | 0.967; 0.489 | +0.36, q=0.744 | no detectable effect (all three) |
| region (sorted excluded) | frontal: 38/21; other: 17/19 | brain vascular cell (mural/fibroblast) | +0.05 [−0.41, +0.52] | +0.19 [−0.26, +0.69] | +0.33 [−0.39, +1.05] | 0.268; 0.450 | +0.15, q=0.792 | no detectable effect (all three) |
| region (sorted excluded) | frontal: 38/21; other: 17/19 | T cell (incl. NK) | −0.13 [−0.60, +0.38] | −0.07 [−0.55, +0.44] | +0.35 [−0.20, +0.91] | 0.902; 0.410 | +0.42, q=0.744 | no detectable effect (all three) |
| region (sorted excluded) | frontal: 38/21; other: 17/19 | ependymal cell | +0.10 [−0.37, +0.58] | +0.31 [−0.13, +0.77] | +0.11 [−0.42, +0.70] | 1e-03; 0.994 | −0.20, q=0.792 | no detectable effect (all three) — custom: outside the random-subset range, but interaction q>=0.05 |
| apoe4 (sorted excluded) | e4_carrier: 16/3; no_e4: 9/11 | glutamatergic neuron | −0.30 [−0.62, +0.03] | +0.02 [−0.60, +0.54] | +0.07 [−0.42, +0.55] | 0.461; 0.161 | +0.25, q=0.934 | no detectable effect (all three) |
| apoe4 (sorted excluded) | e4_carrier: 16/3; no_e4: 9/11 | GABAergic interneuron | −0.63 [−1.00, −0.30] | −0.43 [−1.08, +0.18] | −0.14 [−0.52, +0.23] | 0.663; 0.030 | +0.52, q=0.745 | no detectable effect (all three) — custom: outside the random-subset range, but interaction q>=0.05 |
| apoe4 (sorted excluded) | e4_carrier: 16/3; no_e4: 9/11 | astrocyte | +0.12 [−0.28, +0.51] | +0.35 [−0.58, +1.35] | +0.47 [−0.26, +1.19] | 0.684; 0.339 | +0.16, q=0.957 | no detectable effect (all three) |
| apoe4 (sorted excluded) | e4_carrier: 16/3; no_e4: 9/11 | oligodendrocyte | +0.35 [−0.17, +0.90] | +1.40 [−0.82, +3.87] | +0.36 [−0.49, +1.23] | 0.266; 0.995 | −1.00, q=0.745 | no detectable effect (all three) |
| apoe4 (sorted excluded) | e4_carrier: 16/3; no_e4: 9/11 | oligodendrocyte precursor cell | −0.22 [−0.46, +0.03] | +0.14 [−0.57, +0.83] | −0.21 [−0.60, +0.20] | 0.283; 0.932 | −0.48, q=0.745 | no detectable effect (all three) |
| apoe4 (sorted excluded) | e4_carrier: 16/3; no_e4: 9/11 | microglial cell (incl. PVM) | +0.59 [+0.15, +1.04] | +0.56 [−0.53, +1.98] | +0.85 [−0.00, +1.63] | 0.974; 0.372 | +0.06, q=0.957 | no detectable effect (all three) |
| apoe4 (sorted excluded) | e4_carrier: 16/3; no_e4: 9/11 | endothelial cell | +0.06 [−0.41, +0.56] | −0.63 [−1.63, +0.19] | −0.70 [−1.54, +0.17] | 0.419; 0.086 | −0.04, q=0.957 | no detectable effect (all three) |
| apoe4 (sorted excluded) | e4_carrier: 16/3; no_e4: 9/11 | brain vascular cell (mural/fibroblast) | +0.05 [−0.41, +0.52] | +0.37 [−1.29, +1.92] | −0.38 [−1.43, +0.68] | 0.660; 0.290 | −0.81, q=0.745 | no detectable effect (all three) |
| apoe4 (sorted excluded) | e4_carrier: 16/3; no_e4: 9/11 | T cell (incl. NK) | −0.13 [−0.60, +0.38] | −0.73 [−2.26, +0.77] | −0.42 [−1.05, +0.30] | 0.393; 0.290 | +0.42, q=0.915 | no detectable effect (all three) |
| apoe4 (sorted excluded) | e4_carrier: 16/3; no_e4: 9/11 | ependymal cell | +0.10 [−0.37, +0.58] | −1.05 [−2.56, +0.50] | +0.10 [−0.62, +0.93] | 0.105; 0.995 | +0.92, q=0.745 | no detectable effect (all three) |
| age (sorted excluded) | ge_median: 15/2; lt_median: 14/14 | all ten | | | | | | not assessable in all three: a half has fewer than 3 AD or 3 control units |
| pmi (sorted excluded) | ge_median: 15/10; lt_median: 14/6 | glutamatergic neuron | −0.30 [−0.62, +0.03] | −0.38 [−0.82, +0.02] | +0.16 [−0.38, +0.65] | 0.606; 0.159 | +0.40, q=0.608 | no detectable effect (all three) |
| pmi (sorted excluded) | ge_median: 15/10; lt_median: 14/6 | GABAergic interneuron | −0.63 [−1.00, −0.30] | −0.41 [−0.96, +0.10] | −0.38 [−0.73, −0.03] | 0.616; 0.588 | +0.05, q=0.912 | no detectable effect (all three) |
| pmi (sorted excluded) | ge_median: 15/10; lt_median: 14/6 | astrocyte | +0.12 [−0.28, +0.51] | +0.38 [−0.20, +0.97] | +0.29 [−0.59, +1.25] | 0.259; 0.667 | −0.30, q=0.798 | no detectable effect (all three) |
| pmi (sorted excluded) | ge_median: 15/10; lt_median: 14/6 | oligodendrocyte | +0.35 [−0.17, +0.90] | +0.83 [+0.01, +1.61] | −0.78 [−1.45, −0.08] | 0.253; 0.046 | −1.76, q=0.143 | no detectable effect (all three) — custom: outside the random-subset range, but interaction q>=0.05 |
| pmi (sorted excluded) | ge_median: 15/10; lt_median: 14/6 | oligodendrocyte precursor cell | −0.22 [−0.46, +0.03] | −0.44 [−0.85, −0.02] | −0.25 [−0.64, +0.15] | 0.367; 0.865 | +0.10, q=0.886 | no detectable effect (all three) |
| pmi (sorted excluded) | ge_median: 15/10; lt_median: 14/6 | microglial cell (incl. PVM) | +0.59 [+0.15, +1.04] | +0.74 [−0.07, +1.56] | −0.58 [−1.15, −0.01] | 0.744; 0.007 | −1.19, q=0.189 | no detectable effect (all three) — custom: outside the random-subset range, but interaction q>=0.05 |
| pmi (sorted excluded) | ge_median: 15/10; lt_median: 14/6 | endothelial cell | +0.06 [−0.41, +0.56] | +0.11 [−0.54, +0.78] | −0.29 [−1.38, +0.76] | 0.866; 0.684 | −0.31, q=0.798 | no detectable effect (all three) |
| pmi (sorted excluded) | ge_median: 15/10; lt_median: 14/6 | brain vascular cell (mural/fibroblast) | +0.05 [−0.41, +0.52] | −0.07 [−0.90, +0.82] | +0.60 [−0.42, +1.57] | 0.758; 0.253 | +0.81, q=0.534 | no detectable effect (all three) |
| pmi (sorted excluded) | ge_median: 15/10; lt_median: 14/6 | T cell (incl. NK) | −0.13 [−0.60, +0.38] | −0.52 [−1.32, +0.25] | +0.54 [−0.24, +1.36] | 0.180; 0.122 | +1.32, q=0.189 | no detectable effect (all three) |
| pmi (sorted excluded) | ge_median: 15/10; lt_median: 14/6 | ependymal cell | +0.10 [−0.37, +0.58] | −0.23 [−0.86, +0.43] | +0.70 [−0.06, +1.48] | 0.222; 0.187 | +0.87, q=0.311 | no detectable effect (all three) |
| sort (sorted included) | unsorted: 44/35; sorted: 34/22 | glutamatergic neuron | −0.26 [−0.60, +0.07] | −0.30 [−0.63, +0.03] | +0.17 [−0.12, +0.48] | 0.995; 1e-03 | −0.35, q=0.791 | no detectable effect (all three) — custom: outside the random-subset range, but interaction q>=0.05 |
| sort (sorted included) | unsorted: 44/35; sorted: 34/22 | GABAergic interneuron | −0.52 [−0.90, −0.18] | −0.63 [−0.97, −0.29] | −0.15 [−0.56, +0.22] | 0.966; 0.067 | −0.33, q=0.791 | no detectable effect (all three) |
| sort (sorted included) | unsorted: 44/35; sorted: 34/22 | astrocyte | +0.25 [−0.16, +0.65] | +0.12 [−0.26, +0.51] | +0.19 [−0.56, +0.86] | 0.205; 0.934 | −0.00, q=0.997 | no detectable effect (all three) |
| sort (sorted included) | unsorted: 44/35; sorted: 34/22 | oligodendrocyte | +0.57 [−0.03, +1.12] | +0.35 [−0.20, +0.95] | +0.20 [−0.56, +0.90] | 0.191; 1e-03 | +0.14, q=0.950 | no detectable effect (all three) — custom: outside the random-subset range, but interaction q>=0.05 |
| sort (sorted included) | unsorted: 44/35; sorted: 34/22 | oligodendrocyte precursor cell | +0.18 [−0.17, +0.52] | −0.22 [−0.48, +0.04] | +0.13 [−0.24, +0.52] | 0.020; 1.000 | −0.20, q=0.791 | no detectable effect (all three) — custom: outside the random-subset range, but interaction q>=0.05 |
| sort (sorted included) | unsorted: 44/35; sorted: 34/22 | microglial cell (incl. PVM) | +0.37 [−0.06, +0.82] | +0.59 [+0.13, +1.07] | +0.00 [−0.57, +0.55] | 0.972; 0.068 | +0.25, q=0.791 | no detectable effect (all three) |
| sort (sorted included) | unsorted: 44/35; sorted: 34/22 | endothelial cell | −0.10 [−0.51, +0.36] | +0.06 [−0.47, +0.53] | −0.14 [−0.68, +0.38] | 0.107; 1.000 | +0.08, q=0.980 | no detectable effect (all three) |
| sort (sorted included) | unsorted: 44/35; sorted: 34/22 | brain vascular cell (mural/fibroblast) | −0.09 [−0.48, +0.33] | +0.05 [−0.44, +0.52] | −0.25 [−0.66, +0.18] | 0.564; 0.386 | +0.27, q=0.791 | no detectable effect (all three) |
| sort (sorted included) | unsorted: 44/35; sorted: 34/22 | T cell (incl. NK) | −0.45 [−0.96, +0.05] | −0.13 [−0.59, +0.39] | −0.36 [−0.98, +0.25] | 0.080; 0.892 | +0.18, q=0.950 | no detectable effect (all three) |
| sort (sorted included) | unsorted: 44/35; sorted: 34/22 | ependymal cell | +0.06 [−0.36, +0.48] | +0.10 [−0.36, +0.57] | +0.21 [−0.23, +0.68] | 0.878; 0.381 | −0.04, q=0.980 | no detectable effect (all three) |
| study left out: GSE138852 (sorted excluded) | without: 41/32; only: 3/3 | glutamatergic neuron | −0.30 [−0.62, +0.03] | −0.38 [−0.69, −0.08] | +0.45 [−1.34, +2.71] | 0.172 (leave-out half) | −0.83, q=0.588 | no detectable effect (all three) |
| study left out: GSE138852 (sorted excluded) | without: 41/32; only: 3/3 | GABAergic interneuron | −0.63 [−1.00, −0.30] | −0.58 [−0.88, −0.27] | −1.16 [−3.51, +0.65] | 0.300 (leave-out half) | +0.59, q=0.588 | no detectable effect (all three) |
| study left out: GSE138852 (sorted excluded) | without: 41/32; only: 3/3 | astrocyte | +0.12 [−0.28, +0.51] | +0.22 [−0.20, +0.65] | −0.77 [−1.29, −0.24] | 0.161 (leave-out half) | +0.98, q=0.588 | no detectable effect (all three) |
| study left out: GSE138852 (sorted excluded) | without: 41/32; only: 3/3 | oligodendrocyte | +0.35 [−0.17, +0.90] | +0.27 [−0.34, +0.89] | +1.10 [+0.14, +1.81] | 0.369 (leave-out half) | −0.82, q=0.588 | no detectable effect (all three) |
| study left out: GSE138852 (sorted excluded) | without: 41/32; only: 3/3 | oligodendrocyte precursor cell | −0.22 [−0.46, +0.03] | −0.16 [−0.43, +0.10] | −0.71 [−1.50, +0.10] | 0.235 (leave-out half) | +0.54, q=0.588 | no detectable effect (all three) |
| study left out: GSE138852 (sorted excluded) | without: 41/32; only: 3/3 | microglial cell (incl. PVM) | +0.59 [+0.15, +1.04] | +0.65 [+0.09, +1.16] | +0.00 [−0.35, +0.38] | 0.428 (leave-out half) | +0.65, q=0.588 | no detectable effect (all three) |
| study left out: GSE138852 (sorted excluded) | without: 41/32; only: 3/3 | endothelial cell | +0.06 [−0.41, +0.56] | +0.05 [−0.44, +0.51] | +0.16 [−2.10, +2.65] | 0.873 (leave-out half) | −0.11, q=0.905 | no detectable effect (all three) |
| study left out: GSE138852 (sorted excluded) | without: 41/32; only: 3/3 | brain vascular cell (mural/fibroblast) | +0.05 [−0.41, +0.52] | +0.11 [−0.39, +0.64] | −0.47 [−1.44, +0.29] | 0.431 (leave-out half) | +0.57, q=0.679 | no detectable effect (all three) |
| study left out: GSE138852 (sorted excluded) | without: 41/32; only: 3/3 | T cell (incl. NK) | −0.13 [−0.60, +0.38] | −0.27 [−0.77, +0.22] | +1.16 [−0.54, +2.87] | 0.095 (leave-out half) | −1.43, q=0.588 | no detectable effect (all three) |
| study left out: GSE138852 (sorted excluded) | without: 41/32; only: 3/3 | ependymal cell | +0.10 [−0.37, +0.58] | +0.09 [−0.44, +0.55] | +0.23 [−1.09, +2.21] | 0.858 (leave-out half) | −0.14, q=0.905 | no detectable effect (all three) |
| study left out: GSE243292 (sorted excluded) | without: 36/33; only: 8/2 | all ten | | | | | | not assessable in all three: the study has fewer than 3 AD or 3 control donors, so its own effect cannot be estimated |
| study left out: GSE263468 (sorted excluded) | without: 27/23; only: 17/12 | glutamatergic neuron | −0.30 [−0.62, +0.03] | −0.53 [−1.07, +0.02] | −0.03 [−0.46, +0.37] | 0.131 (leave-out half) | −0.50, q=0.841 | no detectable effect (all three) |
| study left out: GSE263468 (sorted excluded) | without: 27/23; only: 17/12 | GABAergic interneuron | −0.63 [−1.00, −0.30] | −0.90 [−1.44, −0.37] | −0.32 [−0.73, +0.08] | 0.115 (leave-out half) | −0.58, q=0.841 | no detectable effect (all three) |
| study left out: GSE263468 (sorted excluded) | without: 27/23; only: 17/12 | astrocyte | +0.12 [−0.28, +0.51] | −0.07 [−0.54, +0.42] | +0.34 [−0.32, +0.95] | 0.282 (leave-out half) | −0.40, q=0.841 | no detectable effect (all three) |
| study left out: GSE263468 (sorted excluded) | without: 27/23; only: 17/12 | oligodendrocyte | +0.35 [−0.17, +0.90] | +0.23 [−0.33, +0.74] | +0.50 [−0.52, +1.61] | 0.600 (leave-out half) | −0.27, q=0.898 | no detectable effect (all three) |
| study left out: GSE263468 (sorted excluded) | without: 27/23; only: 17/12 | oligodendrocyte precursor cell | −0.22 [−0.46, +0.03] | −0.22 [−0.53, +0.13] | −0.22 [−0.60, +0.18] | 0.999 (leave-out half) | +0.00, q=0.999 | no detectable effect (all three) |
| study left out: GSE263468 (sorted excluded) | without: 27/23; only: 17/12 | microglial cell (incl. PVM) | +0.59 [+0.15, +1.04] | +0.76 [+0.16, +1.39] | +0.39 [−0.39, +1.12] | 0.451 (leave-out half) | +0.36, q=0.887 | no detectable effect (all three) |
| study left out: GSE263468 (sorted excluded) | without: 27/23; only: 17/12 | endothelial cell | +0.06 [−0.41, +0.56] | +0.53 [−0.06, +1.17] | −0.48 [−1.21, +0.33] | 0.037 (leave-out half) | +1.01, q=0.771 | no detectable effect (all three) — custom: outside the random-subset range, but interaction q>=0.05 |
| study left out: GSE263468 (sorted excluded) | without: 27/23; only: 17/12 | brain vascular cell (mural/fibroblast) | +0.05 [−0.41, +0.52] | +0.13 [−0.22, +0.52] | −0.04 [−1.02, +0.97] | 0.719 (leave-out half) | +0.16, q=0.956 | no detectable effect (all three) |
| study left out: GSE263468 (sorted excluded) | without: 27/23; only: 17/12 | T cell (incl. NK) | −0.13 [−0.60, +0.38] | −0.17 [−0.71, +0.40] | −0.07 [−0.89, +0.74] | 0.863 (leave-out half) | −0.10, q=0.956 | no detectable effect (all three) |
| study left out: GSE263468 (sorted excluded) | without: 27/23; only: 17/12 | ependymal cell | +0.10 [−0.37, +0.58] | +0.25 [−0.27, +0.78] | −0.07 [−0.88, +0.72] | 0.460 (leave-out half) | +0.32, q=0.898 | no detectable effect (all three) |
| study left out: GSE284141 (sorted excluded) | without: 32/31; only: 12/4 | glutamatergic neuron | −0.30 [−0.62, +0.03] | −0.21 [−0.61, +0.18] | −0.64 [−1.21, −0.08] | 0.376 (leave-out half) | +0.43, q=0.625 | no detectable effect (all three) |
| study left out: GSE284141 (sorted excluded) | without: 32/31; only: 12/4 | GABAergic interneuron | −0.63 [−1.00, −0.30] | −0.69 [−1.11, −0.30] | −0.41 [−1.03, +0.21] | 0.627 (leave-out half) | −0.28, q=0.675 | no detectable effect (all three) |
| study left out: GSE284141 (sorted excluded) | without: 32/31; only: 12/4 | astrocyte | +0.12 [−0.28, +0.51] | +0.20 [−0.18, +0.63] | −0.21 [−1.03, +0.57] | 0.441 (leave-out half) | +0.41, q=0.625 | no detectable effect (all three) |
| study left out: GSE284141 (sorted excluded) | without: 32/31; only: 12/4 | oligodendrocyte | +0.35 [−0.17, +0.90] | +0.52 [−0.17, +1.27] | −0.32 [−1.01, +0.41] | 0.264 (leave-out half) | +0.84, q=0.625 | no detectable effect (all three) |
| study left out: GSE284141 (sorted excluded) | without: 32/31; only: 12/4 | oligodendrocyte precursor cell | −0.22 [−0.46, +0.03] | −0.12 [−0.41, +0.16] | −0.60 [−1.16, −0.09] | 0.180 (leave-out half) | +0.48, q=0.625 | no detectable effect (all three) |
| study left out: GSE284141 (sorted excluded) | without: 32/31; only: 12/4 | microglial cell (incl. PVM) | +0.59 [+0.15, +1.04] | +0.69 [+0.15, +1.19] | +0.17 [−0.84, +1.30] | 0.393 (leave-out half) | +0.52, q=0.625 | no detectable effect (all three) |
| study left out: GSE284141 (sorted excluded) | without: 32/31; only: 12/4 | endothelial cell | +0.06 [−0.41, +0.56] | −0.20 [−0.74, +0.39] | +1.12 [+0.45, +1.73] | 0.079 (leave-out half) | −1.32, q=0.625 | no detectable effect (all three) |
| study left out: GSE284141 (sorted excluded) | without: 32/31; only: 12/4 | brain vascular cell (mural/fibroblast) | +0.05 [−0.41, +0.52] | −0.08 [−0.65, +0.52] | +0.57 [−0.09, +1.24] | 0.363 (leave-out half) | −0.65, q=0.625 | no detectable effect (all three) |
| study left out: GSE284141 (sorted excluded) | without: 32/31; only: 12/4 | T cell (incl. NK) | −0.13 [−0.60, +0.38] | −0.14 [−0.67, +0.42] | −0.07 [−1.05, +0.90] | 0.913 (leave-out half) | −0.07, q=0.925 | no detectable effect (all three) |
| study left out: GSE284141 (sorted excluded) | without: 32/31; only: 12/4 | ependymal cell | +0.10 [−0.37, +0.58] | +0.02 [−0.56, +0.56] | +0.41 [−0.04, +0.84] | 0.520 (leave-out half) | −0.38, q=0.675 | no detectable effect (all three) |
| study left out: GSE287652 (sorted excluded) | without: 44/25; only: 0/10 | all ten | | | | | | not assessable in all three: the study has fewer than 3 AD or 3 control donors, so its own effect cannot be estimated |
| study left out: GSE303823 (sorted excluded) | without: 40/31; only: 4/4 | glutamatergic neuron | −0.30 [−0.62, +0.03] | −0.18 [−0.54, +0.17] | −1.07 [−2.16, −0.02] | 0.091 (leave-out half) | +0.89, q=0.405 | no detectable effect (all three) |
| study left out: GSE303823 (sorted excluded) | without: 40/31; only: 4/4 | GABAergic interneuron | −0.63 [−1.00, −0.30] | −0.58 [−0.95, −0.24] | −1.01 [−2.13, +0.10] | 0.417 (leave-out half) | +0.43, q=0.617 | no detectable effect (all three) |
| study left out: GSE303823 (sorted excluded) | without: 40/31; only: 4/4 | astrocyte | +0.12 [−0.28, +0.51] | +0.10 [−0.31, +0.55] | +0.24 [−0.88, +1.24] | 0.811 (leave-out half) | −0.14, q=0.851 | no detectable effect (all three) |
| study left out: GSE303823 (sorted excluded) | without: 40/31; only: 4/4 | oligodendrocyte | +0.35 [−0.17, +0.90] | +0.20 [−0.38, +0.82] | +1.37 [−0.28, +3.08] | 0.184 (leave-out half) | −1.17, q=0.405 | no detectable effect (all three) |
| study left out: GSE303823 (sorted excluded) | without: 40/31; only: 4/4 | oligodendrocyte precursor cell | −0.22 [−0.46, +0.03] | −0.34 [−0.63, −0.07] | +0.60 [+0.13, +1.08] | 0.022 (leave-out half) | −0.95, q=0.337 | no detectable effect (all three) — custom: outside the random-subset range, but interaction q>=0.05 |
| study left out: GSE303823 (sorted excluded) | without: 40/31; only: 4/4 | microglial cell (incl. PVM) | +0.59 [+0.15, +1.04] | +0.42 [−0.12, +0.99] | +1.68 [+0.91, +2.44] | 0.104 (leave-out half) | −1.26, q=0.337 | no detectable effect (all three) |
| study left out: GSE303823 (sorted excluded) | without: 40/31; only: 4/4 | endothelial cell | +0.06 [−0.41, +0.56] | +0.04 [−0.46, +0.58] | +0.20 [−1.37, +1.37] | 0.829 (leave-out half) | −0.16, q=0.851 | no detectable effect (all three) |
| study left out: GSE303823 (sorted excluded) | without: 40/31; only: 4/4 | brain vascular cell (mural/fibroblast) | +0.05 [−0.41, +0.52] | +0.14 [−0.38, +0.68] | −0.53 [−0.85, −0.21] | 0.337 (leave-out half) | +0.67, q=0.615 | no detectable effect (all three) |
| study left out: GSE303823 (sorted excluded) | without: 40/31; only: 4/4 | T cell (incl. NK) | −0.13 [−0.60, +0.38] | +0.01 [−0.51, +0.53] | −1.03 [−2.08, +0.20] | 0.164 (leave-out half) | +1.04, q=0.405 | no detectable effect (all three) |
| study left out: GSE303823 (sorted excluded) | without: 40/31; only: 4/4 | ependymal cell | +0.10 [−0.37, +0.58] | +0.18 [−0.31, +0.68] | −0.45 [−2.16, +0.99] | 0.340 (leave-out half) | +0.64, q=0.615 | no detectable effect (all three) |

**Partial evidence, one criterion only, with all three labellings.** Each of these sits outside the matched random-subset range, but none has interaction q < 0.05. Because they share donors, three labellings agreeing is not three independent replications.

- excGSE263468: sex (endothelial); leaving out GSE303823 (oligodendrocyte, OPC).
- ALL: APOE4 (GABAergic); chemistry (microglia); PMI (microglia); region (glutamatergic, OPC); sort (glutamatergic, oligodendrocyte, OPC); leaving out GSE303823 (OPC).

Over all assessable, separable tests, calibration p < 0.05 occurred in 5% to 17.5% of tests per labelling and pool, against 5% if nothing mattered (`tables/global_checks.tsv`). The highest rates are ClawBio (17.5%, 21 of 120) and fable5.1 (12.5%, 15 of 120) for the ALL flags; 8 of those 21 and 8 of those 15 are the sort flag's halves. No interaction anywhere reached q < 0.05 among the assessable, separable flags.

## 2. What the sorted material does (the contrast the brief asked for)

Primary analyses exclude sorted libraries. The contrast below includes them, as a naive pool would: each GSE263468 donor's NeuN+ and All-nuclei libraries are summed, and GSE327289 is added. Shift = effect with sorted material minus effect without, with a 95% interval from a paired bootstrap of donors. **Bold**: interval excludes 0.

| Pool | Cell type | custom: without → with sorted (shift [95% CI]) | fable5.1: without → with sorted (shift [95% CI]) | ClawBio: without → with sorted (shift [95% CI]) |
|---|---|---|---|---|
| exc | glutamatergic neuron | −0.47 → −0.17 (**+0.30 [+0.09, +0.49]**) | −0.57 → −0.18 (**+0.39 [+0.14, +0.64]**) | −0.53 → −0.12 (**+0.40 [+0.18, +0.63]**) |
| exc | GABAergic interneuron | −1.03 → −0.33 (**+0.70 [+0.30, +1.07]**) | −0.78 → −0.13 (**+0.65 [+0.39, +0.95]**) | −0.77 → −0.28 (**+0.49 [+0.30, +0.71]**) |
| exc | astrocyte | −0.20 → −0.30 (−0.10 [−0.65, +0.40]) | −0.02 → −0.22 (−0.20 [−0.63, +0.23]) | +0.03 → −0.08 (−0.11 [−0.54, +0.36]) |
| exc | oligodendrocyte | +0.27 → +0.28 (+0.01 [−0.30, +0.32]) | +0.24 → +0.40 (+0.16 [−0.05, +0.39]) | +0.28 → +0.38 (+0.10 [−0.11, +0.31]) |
| exc | oligodendrocyte precursor cell | −0.36 → −0.01 (**+0.34 [+0.18, +0.50]**) | −0.21 → +0.12 (**+0.33 [+0.17, +0.48]**) | −0.12 → +0.13 (**+0.25 [+0.11, +0.40]**) |
| exc | microglial cell (incl. PVM) | +0.96 → +0.15 (**−0.80 [−1.12, −0.43]**) | +0.72 → −0.05 (**−0.77 [−1.14, −0.42]**) | +0.67 → −0.05 (**−0.72 [−1.04, −0.40]**) |
| exc | endothelial cell | +0.54 → +0.29 (−0.25 [−0.59, +0.11]) | +0.62 → +0.30 (−0.31 [−0.62, +0.00]) | +0.52 → +0.28 (−0.25 [−0.52, +0.00]) |
| exc | brain vascular cell (mural/fibroblast) | +0.13 → −0.05 (−0.17 [−0.41, +0.07]) | +0.03 → −0.13 (−0.16 [−0.41, +0.10]) | +0.11 → −0.02 (−0.13 [−0.49, +0.23]) |
| exc | T cell (incl. NK) | +0.21 → −0.18 (−0.39 [−0.86, +0.04]) | −0.17 → −0.46 (−0.29 [−0.77, +0.20]) | −0.26 → −0.47 (−0.21 [−0.71, +0.26]) |
| exc | ependymal cell | −0.05 → +0.31 (**+0.36 [+0.13, +0.59]**) | +0.15 → +0.34 (**+0.19 [+0.00, +0.39]**) | +0.05 → +0.24 (**+0.18 [+0.03, +0.35]**) |
| all | glutamatergic neuron | −0.30 → −0.26 (+0.04 [−0.22, +0.30]) | −0.23 → −0.18 (+0.05 [−0.21, +0.28]) | −0.21 → −0.21 (+0.00 [−0.25, +0.25]) |
| all | GABAergic interneuron | −0.63 → −0.52 (+0.12 [−0.19, +0.42]) | −0.60 → −0.33 (+0.27 [−0.04, +0.55]) | −0.50 → −0.34 (+0.16 [−0.17, +0.48]) |
| all | astrocyte | +0.12 → +0.25 (+0.13 [−0.21, +0.49]) | +0.20 → +0.19 (−0.00 [−0.48, +0.44]) | +0.28 → +0.36 (+0.08 [−0.33, +0.53]) |
| all | oligodendrocyte | +0.35 → +0.57 (+0.22 [−0.27, +0.71]) | +0.40 → +0.43 (+0.03 [−0.51, +0.62]) | +0.47 → +0.77 (+0.30 [−0.24, +0.83]) |
| all | oligodendrocyte precursor cell | −0.22 → +0.18 (**+0.39 [+0.10, +0.71]**) | −0.21 → +0.27 (**+0.48 [+0.18, +0.86]**) | −0.11 → +0.29 (**+0.40 [+0.09, +0.74]**) |
| all | microglial cell (incl. PVM) | +0.59 → +0.37 (−0.22 [−0.53, +0.10]) | +0.54 → +0.43 (−0.12 [−0.43, +0.21]) | +0.58 → +0.39 (−0.19 [−0.50, +0.14]) |
| all | endothelial cell | +0.06 → −0.10 (−0.16 [−0.50, +0.13]) | −0.17 → −0.23 (−0.05 [−0.48, +0.33]) | −0.07 → −0.18 (−0.11 [−0.47, +0.21]) |
| all | brain vascular cell (mural/fibroblast) | +0.05 → −0.09 (−0.14 [−0.41, +0.11]) | +0.02 → −0.11 (−0.13 [−0.42, +0.14]) | −0.03 → −0.21 (−0.17 [−0.45, +0.12]) |
| all | T cell (incl. NK) | −0.13 → −0.45 (−0.32 [−0.71, +0.08]) | +0.16 → −0.26 (−0.42 [−0.90, +0.01]) | −0.28 → −0.64 (−0.36 [−0.76, +0.08]) |
| all | ependymal cell | +0.10 → +0.06 (−0.04 [−0.38, +0.27]) | −0.11 → −0.21 (−0.10 [−0.47, +0.24]) | −0.12 → −0.22 (−0.10 [−0.45, +0.25]) |

In excGSE263468 the shift is GSE327289's doing, and GSE327289 differs from the other five studies in more than its sort: it is inferior temporal cortex, a different cohort, and its non-AD dementia donors are left out. So this table shows what including that study does. It cannot show what sorting as such does. In ALL, the NeuN+ fraction of GSE263468 is compared within donors, which is the cleaner test of sorting. There the only shift with an interval excluding 0, in all three labellings, is OPC (+0.39 to +0.48 log2, a sign flip).

## 3. How much the result depends on whose labels

Same donors in every labelling (the unit sets are identical except one GSE263468 control in the custom sorted-included data). The labellings still differ in more than labels: each team ran its own QC and kept different nuclei (`tables/join_report.tsv`).

**Full-data effects by labelling.** Log2 [95% donor-bootstrap CI], with BH q from the log-ratio model and from propeller (logit) as a cross-check. "exc" = excGSE263468, "all" = ALL; "primary" = sorted excluded.

**exc / primary**

| Cell type | custom: log2 [95% CI], q (CLR); q (propeller) | fable5.1: log2 [95% CI], q (CLR); q (propeller) | ClawBio: log2 [95% CI], q (CLR); q (propeller) |
|---|---|---|---|
| glutamatergic neuron | −0.47 [−0.91, −0.04], q=0.420; 0.468 | −0.57 [−1.23, +0.00], q=0.326; 0.276 | −0.53 [−1.04, +0.08], q=0.471; 0.308 |
| GABAergic interneuron | −1.03 [−1.59, −0.48], q=0.019; 0.017 | −0.78 [−1.37, −0.28], q=0.081; 0.086 | −0.77 [−1.29, −0.25], q=0.099; 0.082 |
| astrocyte | −0.20 [−0.69, +0.24], q=0.697; 0.830 | −0.02 [−0.51, +0.42], q=0.940; 0.948 | +0.03 [−0.45, +0.51], q=0.906; 0.967 |
| oligodendrocyte | +0.27 [−0.25, +0.82], q=0.697; 0.145 | +0.24 [−0.27, +0.77], q=0.750; 0.276 | +0.28 [−0.23, +0.80], q=0.776; 0.308 |
| oligodendrocyte precursor cell | −0.36 [−0.63, −0.07], q=0.420; 0.553 | −0.21 [−0.50, +0.09], q=0.750; 0.689 | −0.12 [−0.42, +0.18], q=0.823; 0.757 |
| microglial cell (incl. PVM) | +0.96 [+0.28, +1.63], q=0.019; 0.017 | +0.72 [+0.15, +1.32], q=0.081; 0.141 | +0.67 [+0.13, +1.23], q=0.099; 0.200 |
| endothelial cell | +0.54 [−0.07, +1.14], q=0.420; 0.468 | +0.62 [+0.04, +1.10], q=0.326; 0.417 | +0.52 [+0.14, +0.92], q=0.291; 0.493 |
| brain vascular cell (mural/fibroblast) | +0.13 [−0.30, +0.53], q=0.794; 0.778 | +0.03 [−0.44, +0.46], q=0.940; 0.948 | +0.11 [−0.65, +0.87], q=0.906; 0.967 |
| T cell (incl. NK) | +0.21 [−0.31, +0.72], q=0.706; 0.713 | −0.17 [−0.76, +0.45], q=0.832; 0.886 | −0.26 [−0.84, +0.28], q=0.823; 0.757 |
| ependymal cell | −0.05 [−0.49, +0.35], q=0.889; 0.885 | +0.15 [−0.29, +0.57], q=0.832; 0.886 | +0.05 [−0.32, +0.44], q=0.906; 0.967 |

Units (AD/control): ClawBio 27/23; custom 27/23; fable5.1 27/23

**all / primary**

| Cell type | custom: log2 [95% CI], q (CLR); q (propeller) | fable5.1: log2 [95% CI], q (CLR); q (propeller) | ClawBio: log2 [95% CI], q (CLR); q (propeller) |
|---|---|---|---|
| glutamatergic neuron | −0.30 [−0.62, +0.03], q=0.412; 0.310 | −0.23 [−0.53, +0.08], q=0.515; 0.408 | −0.21 [−0.56, +0.17], q=0.660; 0.363 |
| GABAergic interneuron | −0.63 [−1.00, −0.30], q=0.037; 0.008 | −0.60 [−0.94, −0.24], q=0.044; 0.009 | −0.50 [−0.87, −0.14], q=0.087; 0.017 |
| astrocyte | +0.12 [−0.28, +0.51], q=0.856; 0.873 | +0.20 [−0.18, +0.58], q=0.515; 0.735 | +0.28 [−0.17, +0.69], q=0.465; 0.530 |
| oligodendrocyte | +0.35 [−0.17, +0.90], q=0.412; 0.206 | +0.40 [−0.18, +0.96], q=0.473; 0.174 | +0.47 [−0.12, +1.09], q=0.352; 0.217 |
| oligodendrocyte precursor cell | −0.22 [−0.46, +0.03], q=0.412; 0.351 | −0.21 [−0.46, +0.02], q=0.473; 0.303 | −0.11 [−0.35, +0.11], q=0.660; 0.363 |
| microglial cell (incl. PVM) | +0.59 [+0.15, +1.04], q=0.069; 0.065 | +0.54 [+0.11, +0.98], q=0.104; 0.167 | +0.58 [+0.15, +1.05], q=0.087; 0.176 |
| endothelial cell | +0.06 [−0.41, +0.56], q=0.856; 0.873 | −0.17 [−0.71, +0.40], q=0.750; 0.779 | −0.07 [−0.58, +0.46], q=0.882; 0.734 |
| brain vascular cell (mural/fibroblast) | +0.05 [−0.41, +0.52], q=0.856; 0.873 | +0.02 [−0.42, +0.48], q=0.942; 0.982 | −0.03 [−0.51, +0.43], q=0.909; 0.734 |
| T cell (incl. NK) | −0.13 [−0.60, +0.38], q=0.856; 0.873 | +0.16 [−0.30, +0.66], q=0.750; 0.779 | −0.28 [−0.75, +0.17], q=0.596; 0.442 |
| ependymal cell | +0.10 [−0.37, +0.58], q=0.856; 0.873 | −0.11 [−0.63, +0.34], q=0.750; 0.779 | −0.12 [−0.53, +0.27], q=0.730; 0.530 |

Units (AD/control): ClawBio 44/35; custom 44/35; fable5.1 44/35

**exc / with_sorted**

| Cell type | custom: log2 [95% CI], q (CLR); q (propeller) | fable5.1: log2 [95% CI], q (CLR); q (propeller) | ClawBio: log2 [95% CI], q (CLR); q (propeller) |
|---|---|---|---|
| glutamatergic neuron | −0.17 [−0.50, +0.11], q=0.701; 0.998 | −0.18 [−0.63, +0.18], q=0.691; 0.968 | −0.12 [−0.46, +0.21], q=0.901; 0.941 |
| GABAergic interneuron | −0.33 [−0.78, +0.14], q=0.653; 0.982 | −0.13 [−0.48, +0.25], q=0.691; 0.939 | −0.28 [−0.63, +0.03], q=0.487; 0.827 |
| astrocyte | −0.30 [−0.92, +0.23], q=0.653; 0.982 | −0.22 [−0.71, +0.29], q=0.691; 0.968 | −0.08 [−0.59, +0.43], q=0.901; 0.827 |
| oligodendrocyte | +0.28 [−0.13, +0.73], q=0.653; 0.057 | +0.40 [+0.07, +0.76], q=0.523; 0.018 | +0.38 [+0.06, +0.70], q=0.487; 0.039 |
| oligodendrocyte precursor cell | −0.01 [−0.24, +0.20], q=0.940; 0.531 | +0.12 [−0.10, +0.34], q=0.691; 0.264 | +0.13 [−0.08, +0.33], q=0.663; 0.336 |
| microglial cell (incl. PVM) | +0.15 [−0.33, +0.70], q=0.701; 0.364 | −0.05 [−0.50, +0.39], q=0.825; 0.900 | −0.05 [−0.48, +0.41], q=0.931; 0.827 |
| endothelial cell | +0.29 [−0.19, +0.74], q=0.653; 0.301 | +0.30 [−0.11, +0.70], q=0.672; 0.235 | +0.28 [−0.05, +0.63], q=0.487; 0.282 |
| brain vascular cell (mural/fibroblast) | −0.05 [−0.37, +0.28], q=0.940; 0.732 | −0.13 [−0.48, +0.20], q=0.691; 0.931 | −0.02 [−0.54, +0.52], q=0.934; 0.827 |
| T cell (incl. NK) | −0.18 [−0.75, +0.37], q=0.701; 0.982 | −0.46 [−1.02, +0.06], q=0.523; 0.900 | −0.47 [−1.01, +0.08], q=0.487; 0.807 |
| ependymal cell | +0.31 [+0.01, +0.62], q=0.653; 0.283 | +0.34 [+0.02, +0.65], q=0.523; 0.232 | +0.24 [−0.02, +0.51], q=0.487; 0.282 |

Units (AD/control): ClawBio 43/30; custom 43/30; fable5.1 43/30

**all / with_sorted**

| Cell type | custom: log2 [95% CI], q (CLR); q (propeller) | fable5.1: log2 [95% CI], q (CLR); q (propeller) | ClawBio: log2 [95% CI], q (CLR); q (propeller) |
|---|---|---|---|
| glutamatergic neuron | −0.26 [−0.60, +0.07], q=0.369; 0.852 | −0.18 [−0.49, +0.11], q=0.481; 0.899 | −0.21 [−0.54, +0.09], q=0.417; 0.903 |
| GABAergic interneuron | −0.52 [−0.90, −0.18], q=0.140; 0.388 | −0.33 [−0.69, +0.03], q=0.416; 0.899 | −0.34 [−0.78, +0.05], q=0.246; 0.825 |
| astrocyte | +0.25 [−0.16, +0.65], q=0.391; 0.125 | +0.19 [−0.33, +0.71], q=0.481; 0.405 | +0.36 [−0.09, +0.85], q=0.246; 0.125 |
| oligodendrocyte | +0.57 [−0.03, +1.12], q=0.238; 0.029 | +0.43 [−0.28, +1.00], q=0.416; 0.116 | +0.77 [+0.15, +1.43], q=0.086; 0.015 |
| oligodendrocyte precursor cell | +0.18 [−0.17, +0.52], q=0.506; 0.142 | +0.27 [−0.08, +0.62], q=0.416; 0.187 | +0.29 [−0.04, +0.69], q=0.246; 0.125 |
| microglial cell (incl. PVM) | +0.37 [−0.06, +0.82], q=0.282; 0.087 | +0.43 [−0.02, +0.86], q=0.416; 0.116 | +0.39 [−0.04, +0.82], q=0.246; 0.125 |
| endothelial cell | −0.10 [−0.51, +0.36], q=0.752; 0.475 | −0.23 [−0.72, +0.29], q=0.481; 0.899 | −0.18 [−0.60, +0.26], q=0.442; 0.903 |
| brain vascular cell (mural/fibroblast) | −0.09 [−0.48, +0.33], q=0.752; 0.504 | −0.11 [−0.52, +0.34], q=0.636; 0.899 | −0.21 [−0.62, +0.23], q=0.424; 0.975 |
| T cell (incl. NK) | −0.45 [−0.96, +0.05], q=0.282; 0.720 | −0.26 [−0.74, +0.28], q=0.481; 0.899 | −0.64 [−1.18, −0.13], q=0.086; 0.307 |
| ependymal cell | +0.06 [−0.36, +0.48], q=0.805; 0.306 | −0.21 [−0.62, +0.22], q=0.481; 0.899 | −0.22 [−0.66, +0.19], q=0.417; 0.975 |

Units (AD/control): ClawBio 61/47; custom 61/46; fable5.1 61/47

**Agreement between labellings**, on the donors all three share. Differences come from a paired donor bootstrap (`tables/labelling_comparison.tsv`, `labelling_summary.tsv`):

| Pool | Data | Pair | Shared donors | Pearson r of the ten effects | Same sign (of 10) | Largest difference (log2) | Classes whose difference CI excludes 0 |
|---|---|---|---|---|---|---|---|
| all | sorted excluded | ClawBio vs custom | 79 | 0.92 | 7 | 0.22 | 4 |
| all | sorted excluded | ClawBio vs fable5.1 | 79 | 0.88 | 8 | 0.44 | 3 |
| all | sorted excluded | custom vs fable5.1 | 79 | 0.91 | 7 | 0.28 | 1 |
| all | sorted included | ClawBio vs custom | 107 | 0.96 | 9 | 0.19 | 1 |
| all | sorted included | ClawBio vs fable5.1 | 107 | 0.90 | 10 | 0.38 | 1 |
| all | sorted included | custom vs fable5.1 | 107 | 0.92 | 9 | 0.27 | 2 |
| exc | sorted excluded | ClawBio vs custom | 50 | 0.91 | 7 | 0.47 | 4 |
| exc | sorted excluded | ClawBio vs fable5.1 | 50 | 0.99 | 9 | 0.10 | 0 |
| exc | sorted excluded | custom vs fable5.1 | 50 | 0.93 | 8 | 0.38 | 5 |
| exc | sorted included | ClawBio vs custom | 73 | 0.82 | 8 | 0.29 | 3 |
| exc | sorted included | ClawBio vs fable5.1 | 73 | 0.95 | 10 | 0.15 | 1 |
| exc | sorted included | custom vs fable5.1 | 73 | 0.84 | 8 | 0.28 | 3 |

| Pool | Pair | Cell type | Effect a | Effect b | Difference a − b [95% CI] |
|---|---|---|---|---|---|
| all | ClawBio − custom | GABAergic interneuron | −0.50 | −0.63 | +0.13 [+0.06, +0.21] |
| all | ClawBio − custom | astrocyte | +0.28 | +0.12 | +0.16 [+0.05, +0.26] |
| all | ClawBio − custom | oligodendrocyte | +0.47 | +0.35 | +0.12 [+0.03, +0.20] |
| all | ClawBio − custom | oligodendrocyte precursor cell | −0.11 | −0.22 | +0.11 [+0.02, +0.18] |
| all | ClawBio − fable5.1 | GABAergic interneuron | −0.50 | −0.60 | +0.10 [+0.00, +0.21] |
| all | ClawBio − fable5.1 | oligodendrocyte precursor cell | −0.11 | −0.21 | +0.10 [+0.03, +0.17] |
| all | ClawBio − fable5.1 | T cell (incl. NK) | −0.28 | +0.16 | −0.44 [−0.82, −0.05] |
| all | custom − fable5.1 | T cell (incl. NK) | −0.13 | +0.16 | −0.28 [−0.56, −0.01] |
| exc | ClawBio − custom | GABAergic interneuron | −0.77 | −1.03 | +0.26 [+0.10, +0.42] |
| exc | ClawBio − custom | astrocyte | +0.03 | −0.20 | +0.23 [+0.05, +0.41] |
| exc | ClawBio − custom | oligodendrocyte precursor cell | −0.12 | −0.36 | +0.24 [+0.10, +0.36] |
| exc | ClawBio − custom | microglial cell (incl. PVM) | +0.67 | +0.96 | −0.28 [−0.51, −0.07] |
| exc | custom − fable5.1 | GABAergic interneuron | −1.03 | −0.78 | −0.25 [−0.39, −0.11] |
| exc | custom − fable5.1 | astrocyte | −0.20 | −0.02 | −0.18 [−0.37, −0.01] |
| exc | custom − fable5.1 | oligodendrocyte precursor cell | −0.36 | −0.21 | −0.15 [−0.27, −0.03] |
| exc | custom − fable5.1 | microglial cell (incl. PVM) | +0.96 | +0.72 | +0.24 [+0.01, +0.47] |
| exc | custom − fable5.1 | T cell (incl. NK) | +0.21 | −0.17 | +0.38 [+0.05, +0.72] |

What this says:

- **Direction and rough size of the main finding do not depend on the team.** Lower GABAergic and higher microglia in AD is seen with every labelling.
- **Calling it significant does.** In excGSE263468 only the custom labels reach q < 0.05, and their effects are measurably larger (by about 0.25 log2, interval excluding 0) than fable5.1's and ClawBio's. fable5.1 and ClawBio agree almost exactly there (r = 0.99, no class differs).
- **Not the obvious explanation.** One candidate was GSE303823's striatal neurons, which custom labels GABAergic and fable5.1 leaves unresolved (10,569 nuclei excluded). It does not explain the gap: leaving GSE303823 out leaves the custom GABAergic effect unchanged (−1.03 with it, −1.03 without). The cause is not determined.
- **The rare classes vary most between teams.** T cells is the class that differs most: fable5.1 gives +0.16 in ALL where custom and ClawBio give −0.13 and −0.28, with the difference interval excluding 0. Treat the rare classes (T cells, ependymal, the vascular classes) as label-dependent.
- **The verdicts of Table 1 are identical for all three labellings,** flag by flag and class by class.

## 4. Details

### 4.1 Data and units

- **Labels.** The custom, fable5.1 and ClawBio six-study (excGSE263468) objects and their seven-study (ALL) labels. The ClawBio seven-study labels are its per-study final labels, because its cross-study object was not final.
- **Join to sample and donor.** By barcode to the custom team's per-study prepared objects: every nucleus of every source matched, and every team donor ID mapped to one reference donor.
- **Classes.** The thirteen common names of the team's `cell_type_names.json`. Pericyte, smooth muscle cell and fibroblast are reported together as "brain vascular cell (mural/fibroblast)", because not every team separates them. Perivascular macrophages are counted with microglia, and NK cells with T cells, for the same reason. QC labels and unresolved neurons are excluded from the denominators. Every label value, its count, its class and the basis are in `tables/label_to_class.tsv`.
- **Condition and flags.** Taken unchanged from B1 (`analyses/metadata_structure/tables/donor_flags.tsv`, `library_flags.tsv`). AD = custom `ad_path_stage` High; control = Low; Intermediate and non-AD dementia are out.
- **Units.** A unit is a donor (for GSE138852, a library of two pooled donors), or for chemistry, region and sort, a donor's libraries at one level of the flag. Units with fewer than 200 classed nuclei are dropped.

AD/control units per study in the primary analyses (identical for the three labellings):

| Study | excGSE263468 | ALL |
|---|---|---|
| GSE138852 (libraries of two pooled donors) | 3/3 | 3/3 |
| GSE243292 | 8/2 | 8/2 |
| GSE263468 (All-nuclei fraction only; 6 donors drop out: 5 have only NeuN+ libraries, and D95's one All-nuclei library has fewer than 200 classed nuclei) | – | 17/12 |
| GSE284141 | 12/4 | 12/4 |
| GSE287652 (controls only: absorbed by its study term, so it informs only the residual variance) | 0/10 | 0/10 |
| GSE303823 | 4/4 | 4/4 |
| GSE327289 (sorted; contrast only) | 16/7 | 16/7 |

### 4.2 Study as covariate, checked by meta-analysis

The primary model has study as a fixed covariate. A DerSimonian–Laird random-effects meta-analysis of the per-study estimates (each study fitted alone, moderated SEs; studies with at least two units of each condition) agrees in direction and size for the classes with the clearer effects (GABAergic, microglia, glutamatergic). For the small effects (endothelial, mural/fibroblast, T cells) the two estimates differ by up to 0.3 log2 and sometimes in sign, with intervals spanning 0 in both. Heterogeneity between studies is low for GABAergic (I² 0% to 24%), moderate to high for microglia and oligodendrocyte (I² 39% to 69%), and varies by labelling for glutamatergic (0% to 64%):

| Pool | Cell type | custom: covariate model; random-effects meta [95% CI], I² | fable5.1: covariate model; random-effects meta [95% CI], I² | ClawBio: covariate model; random-effects meta [95% CI], I² |
|---|---|---|---|---|
| exc | glutamatergic neuron | −0.47; −0.42 [−1.39, +0.56], 64% | −0.57; −0.64 [−1.22, −0.06], 0% | −0.53; −0.57 [−1.22, +0.09], 20% |
| exc | GABAergic interneuron | −1.03; −1.02 [−1.62, −0.42], 0% | −0.78; −0.78 [−1.36, −0.19], 0% | −0.77; −0.72 [−1.28, −0.17], 0% |
| exc | astrocyte | −0.20; −0.14 [−0.78, +0.51], 24% | −0.02; +0.02 [−0.49, +0.53], 0% | +0.03; +0.07 [−0.45, +0.59], 0% |
| exc | oligodendrocyte | +0.27; +0.19 [−0.88, +1.26], 67% | +0.24; +0.13 [−0.82, +1.08], 65% | +0.28; +0.20 [−0.82, +1.21], 69% |
| exc | oligodendrocyte precursor cell | −0.36; −0.25 [−1.04, +0.54], 64% | −0.21; −0.12 [−0.67, +0.44], 26% | −0.12; −0.19 [−0.67, +0.29], 0% |
| exc | microglial cell (incl. PVM) | +0.96; +0.99 [+0.12, +1.85], 59% | +0.72; +0.78 [−0.10, +1.65], 69% | +0.67; +0.66 [−0.12, +1.44], 50% |
| exc | endothelial cell | +0.54; +0.48 [−0.14, +1.10], 0% | +0.62; +0.59 [+0.02, +1.15], 0% | +0.52; +0.57 [+0.06, +1.08], 0% |
| exc | brain vascular cell (mural/fibroblast) | +0.13; +0.06 [−0.71, +0.83], 58% | +0.03; +0.04 [−0.75, +0.83], 56% | +0.11; +0.43 [−0.19, +1.05], 0% |
| exc | T cell (incl. NK) | +0.21; +0.10 [−0.77, +0.97], 46% | −0.17; −0.06 [−0.71, +0.58], 4% | −0.26; −0.04 [−0.65, +0.57], 0% |
| exc | ependymal cell | −0.05; +0.01 [−0.52, +0.54], 0% | +0.15; +0.19 [−0.33, +0.71], 0% | +0.05; +0.12 [−0.36, +0.60], 0% |
| all | glutamatergic neuron | −0.30; −0.28 [−0.67, +0.10], 0% | −0.23; −0.29 [−0.94, +0.36], 54% | −0.21; −0.31 [−0.91, +0.29], 48% |
| all | GABAergic interneuron | −0.63; −0.57 [−0.97, −0.18], 2% | −0.60; −0.56 [−1.04, −0.08], 24% | −0.50; −0.48 [−0.91, −0.05], 17% |
| all | astrocyte | +0.12; +0.08 [−0.33, +0.49], 0% | +0.20; +0.17 [−0.24, +0.58], 0% | +0.28; +0.28 [−0.13, +0.69], 0% |
| all | oligodendrocyte | +0.35; +0.25 [−0.55, +1.04], 59% | +0.40; +0.23 [−0.43, +0.88], 39% | +0.47; +0.27 [−0.56, +1.11], 64% |
| all | oligodendrocyte precursor cell | −0.22; −0.15 [−0.56, +0.25], 21% | −0.21; −0.16 [−0.52, +0.21], 14% | −0.11; −0.09 [−0.42, +0.24], 5% |
| all | microglial cell (incl. PVM) | +0.59; +0.70 [+0.06, +1.34], 56% | +0.54; +0.67 [−0.02, +1.36], 61% | +0.58; +0.67 [+0.08, +1.26], 46% |
| all | endothelial cell | +0.06; +0.22 [−0.46, +0.89], 41% | −0.17; +0.07 [−0.64, +0.78], 45% | −0.07; +0.19 [−0.57, +0.96], 60% |
| all | brain vascular cell (mural/fibroblast) | +0.05; +0.00 [−0.49, +0.50], 22% | +0.02; −0.04 [−0.69, +0.61], 53% | −0.03; −0.01 [−0.61, +0.60], 44% |
| all | T cell (incl. NK) | −0.13; −0.22 [−0.74, +0.29], 8% | +0.16; +0.13 [−0.41, +0.68], 11% | −0.28; −0.17 [−0.64, +0.29], 0% |
| all | ependymal cell | +0.10; +0.19 [−0.28, +0.66], 0% | −0.11; −0.05 [−0.50, +0.40], 0% | −0.12; −0.03 [−0.43, +0.37], 0% |

Studies in the meta-analysis: exc: GSE138852,GSE243292,GSE284141,GSE303823; all: GSE138852,GSE243292,GSE263468,GSE284141,GSE303823

### 4.3 What the sort contrast and the calibration can and cannot show

- **Calibration for non-separable flags.** When a flag is not separable, random subsets matched on study × condition reproduce nearly the same donors as the half. Their calibration p is therefore uninformative, and Figure 3 leaves those flags out.
- **Random subsets are whole-donor units.** The halves of library-level flags (chemistry, region, sort) are parts of donors. A baseline difference in composition between regions or fractions cancels in the AD − control contrast only if it is the same in AD and control donors. That is exactly what the interaction tests.
- **Rare classes.** Ependymal nuclei come almost only from GSE303823 (striatal and ventricular tissue), and T cells and the vascular classes are rare outside GSE327289. Their log-ratios rest on small counts (0.5 pseudocount) and are the least stable.

### 4.4 Figures (`figures/`)

- `fig1_full_effects.png`: full-data effects per class, three labellings, sorted excluded (filled) and included (open), both pools.
- `fig2_flag_halves_exc.png`, `fig2_flag_halves_all.png`: each testable flag's two halves against the full data (custom labels).
- `fig3_calibration.png`: each half's distance from the full data against matched random subsets (custom labels).
- `fig4_labelling_differences.png`: paired differences between labellings.
- `fig5_sort_contrast.png`: the shift caused by including sorted material.

## 5. Provisional, skipped, not done

- **The teams' labels are not blind**, and the curated ones are smoothed over clusters. A composition difference that a team's annotation created would pass through unchanged.
- **The condition rule is the custom team's pathology stage** (Braak for GSE263468 and GSE327289, A/T score for GSE243292, clinical diagnosis for GSE303823, GSE284141 and GSE138852). It mixes pathological and clinical definitions across studies. GSE263468's "control" includes PART and Braak 0–II donors with an AD neuropathological diagnosis.
- **Small numbers.** GSE243292 has 2 controls, GSE284141 has 4, GSE303823 has 4 and 4, and GSE138852's units are pooled libraries. Power to detect an interaction is low everywhere outside GSE263468. "Does not matter detectably" is not "does not matter".
- **Sex** is the recorded sex, else the custom team's XIST/chrY call (B1's rule). That inference covers GSE243292 and GSE287652, where nothing is recorded; the share of inferred calls is in B1's `donor_flags.tsv`.
- **Age and PMI medians** are over all donors of the pool, B1's choice, so the halves are unbalanced (in ALL, 15 AD and 2 control donors at or above the median age).
- **Not done.** sccomp and scCODA were read and not run (`methods.md` says why). There is no subtype-level analysis: the brief asked for the broad classes, and the team vocabulary stops there. The authors' own labels were not used as a fourth labelling.
- **Software.** speckle (propeller) could not be installed in the container in reasonable time (it imports Seurat). Its two functions were re-implemented from its source, and limma 3.68.5 was installed in this folder. Any difference from speckle's own output would be numerical only, but that was not checked against speckle itself.
