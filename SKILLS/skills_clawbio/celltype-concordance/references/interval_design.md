# Interval design for celltype-concordance

How the confidence intervals were chosen, what each source was checked to say, and what the coverage simulation showed. Read this before changing anything in `celltype_concordance_stats.py`.

## The problem

For one class, the Jaccard index is J = |A ∩ B| / |A ∪ B|. Among the cells in the union, it is the proportion that are in both sets. Nuclei from one donor share a batch and labels are given to whole clusters, so cells are not independent: the unit of inference is the donor. J is then a ratio estimator, Σ y_d / Σ m_d over donors, where m_d is the donor's union and y_d its intersection.

Typical studies have 15 to 50 donors, hundreds to thousands of cells per donor per class, donors of very unequal size, and agreement near 1. No published comparison covers that combination, which is why the choice below rests on a simulation as well as on the sources.

## What the skill computes

**Per-class Jaccard and overall agreement (primary: `wilson`)**

1. Residuals r_d = y_d − J·m_d, weights w_d = m_d / Σm, raw sum S = Σ r_d² / (Σm)².
2. Variance v = S · Σw² / tr(A), with A = Rᵀ diag(w²) R and R = I − 1wᵀ. This is unbiased when donor proportions are exchangeable. With equal-sized donors Σw² / tr(A) is exactly K/(K−1).
3. Degrees of freedom df = tr(A)² / tr(A²) (Satterthwaite). With equal-sized donors it is exactly K−1.
4. Effective sample size n_eff = J(1−J)/v · (z/t_df)², truncated at the cell count.
5. Wilson score interval on n_eff. Clopper-Pearson on the same n_eff is reported beside it.
6. Variance estimate of zero (always the case when J is exactly 0 or 1): n_eff is the number of donors that have at least one cell of the class.
7. Donors with no cell of the class are dropped before anything is counted, so they add no degrees of freedom.
8. Fewer than two donors: no interval.

**Donor-unit interval (`donor_unit`)**: Wilson with n = number of donors. It treats each donor as a single observation, which is the worst case (all cells of a donor agree or disagree together), so it holds whatever the intracluster correlation.

**Pooled Jaccard**: a/(2−a) for overall agreement a, so its interval is the agreement interval transformed.

**Mean Jaccard over classes, cell-weighted mean, kappa, ARI, AMI**: delete-one-donor jackknife on pseudo-values, t quantile on the Satterthwaite degrees of freedom of the donor sizes. If every leave-one-out value is identical the interval is reported as not estimable, not as zero width.

**Cross-checks**: donor-level percentile bootstrap; cell-level ("naive") interval, shown only for contrast.

## Sources

"Read" means the text itself was read for this skill on 2026-11-12/13. Identifiers were resolved through Crossref, not typed.

| Source | Status | What it says that is used here |
|---|---|---|
| Dean & Pagano 2015, J Surv Stat Methodol 3:484, doi:10.1093/jssam/smv024 | Abstract read; body paywalled. The adjustment formula was read in Franco et al. (their eq. 20) | Seven intervals on the effective sample size in a 30 × 7 cluster design. "Our results confirmed the importance of adjusting for the design degrees of freedom." Wald and Arcsine not recommended. With high ICC and p below 0.10 or above 0.90, Agresti-Coull and Clopper-Pearson perform best. Wilson is among those that "perform well". A truncation framework for data more efficient than a simple random sample or with zero standard error. Adjusted n_eff = n_eff·(z/t_d)². |
| Franco, Little, Louis & Slud 2019, J Surv Stat Methodol 7:334, doi:10.1093/jssam/smy019 | Read in full (PMC6690503) | Recommends Wilson or the uniform-prior interval on the effective sample size; Wald "should not be used". All intervals undercover with clustering when the design effect comes from the simple design-based variance; "the principal cause of undercoverage … is uncertainty in estimating the effective sample size". A Kish-type model-based design effect did better than the Dean-Pagano adjustment in their simulations. Clopper-Pearson "should only be used if conservative coverage is paramount". Samples with zero estimated variance were set aside. Clusters were of equal size, at most 7; "coverage of all of the intervals tends to fall below nominal as cluster sizes increase"; the ratio estimator and unequal clusters are left to future work. |
| Korn & Graubard 1998, Survey Methodology 24:193 | Read in full (Statistics Canada scan) | n* = p(1−p)/var; n*_df = n*·(t_{n−1}/t_d)², with d = clusters − strata, used in Clopper-Pearson with x = p·n*_df. Truncate n*_df at n when the design effect is known to exceed 1. When p̂ = 0 they use the binomial interval on n, and their own Discussion gives a case where that undercovers badly (35% of samples) and notes the limit that would hold: the binomial bound on the number of clusters. |
| Bell & McCaffrey 2002, Survey Methodology 28:169 | Abstract, introduction and Theorem 1 read (Statistics Canada PDF) | With few primary sampling units, or when an estimate depends mainly on a few of them, linearisation standard errors "can have large negative bias" and "the standard degrees of freedom may be far too liberal". Theorem 1: with the n/(n−1) factor the estimator is biased low unless every unit contributes equally. Proposes residuals adjusted to remove the bias and a Satterthwaite approximation for the degrees of freedom. The jackknife's bias "tends to be positive". |
| Imbens & Kolesár 2016, Rev Econ Stat 98:701, doi:10.1162/REST_a_00552 | Identifier resolved only; not read | Cited as the standard later reference for the same correction. Nothing here rests on it. |
| Satterthwaite 1946, Biometrics Bulletin 2:110, doi:10.2307/3002019 | Identifier resolved only; not read | Origin of the degrees-of-freedom approximation; the formula used is the standard one for a quadratic form. |
| Field & Welsh 2007, J R Stat Soc B 69:369, doi:10.1111/j.1467-9868.2007.00593.x | Abstract, section 3.4 and conclusions read | Resampling whole clusters "yields consistent variance estimates as the number of clusters increases" under both models studied. The two-stage bootstrap (clusters, then observations within them) generates excess variation: "the two-stage and reverse two-stage bootstraps are inferior". Balanced one-way arrays, continuous outcomes, asymptotic in the number of clusters. |
| Ukoumunne et al. 2003, Stat Med 22:3805, doi:10.1002/sim.1643 | Abstract read; body paywalled | Bootstrap intervals for the intraclass correlation: coverage "markedly lower than the nominal level for data sets with only 10 clusters", close to nominal "only … when there were 50 clusters". |
| Severiano et al. 2011, PLoS ONE 6:e19539, doi:10.1371/journal.pone.0019539 | Read (PMC3097183) | For pair-counting agreement measures (Wallace, Rand, adjusted Rand, Fowlkes-Mallows, Mirkin, Jaccard) the pseudo-value jackknife "performs better than the bootstrap" (percentile and BCa), "especially when the agreement between partitions is low". The resampled unit is the individual entity under independent sampling, not a cluster. |
| Maier-Hein et al. 2024, Nat Methods 21:195, doi:10.1038/s41592-023-02151-z | Main text read (PMC11182665) | IoU and Dice as default overlap metrics. "A common flaw pertains to ignoring hierarchical data structure … when aggregating metric values"; pixels of one image are correlated, so "to respect the hierarchical data structure, metric values should first be computed per image and then be aggregated". Confidence intervals recommended for all metrics. |
| Bradley 1978, Br J Math Stat Psychol 31:144, doi:10.1111/j.2044-8317.1978.tb00581.x | Identifier resolved; criterion taken from papers that quote it; article not read | Liberal criterion of robustness: empirical error rate within 0.5α to 1.5α. For a 95% interval, coverage of 0.925 to 0.975. It was stated for test size; using it for interval coverage is the usual extension. |
| Hennig 2007, Comput Stat Data Anal 52:258, doi:10.1016/j.csda.2006.11.025, and the `fpc::clusterboot` documentation | Documentation read; article identifier resolved, article not read | "A valid, stable cluster should yield a mean Jaccard similarity value of 0.75 or more"; 0.6 to 0.75 doubtful; 0.85 and above "highly stable"; 0.5 or less "dissolved". This is about the stability of one clustering under resampling of the same data. |

### Where the sources do not support a plain reading of the design

- **The survey intervals were validated on equal-sized clusters of at most 7 units.** Donors here hold thousands of cells and differ in size by an order of magnitude. Franco et al. say outright that coverage falls as clusters grow and that unequal clusters are untested. The simulation below shows the consequence.
- **Franco et al. found a model-based design effect better than the degrees-of-freedom adjustment.** Adapted to the ratio estimator with unequal donors, it is the worst of the donor-level intervals here (`wilson_kish`).
- **Clopper-Pearson is not uniformly the wider interval.** At a perfect sample its lower bound (α/2)^(1/n) lies above Wilson's n/(n+z²) once n exceeds about 45, so "conservative" does not mean "contains Wilson". In the simulation it covers slightly more often than Wilson and overcovers more often.
- **Severiano et al. resampled individual entities and found the jackknife's advantage largest at low agreement.** It supports the jackknife over percentile and BCa bootstraps for agreement indices; it does not test a delete-one-donor jackknife, nor high agreement.
- **Metrics Reloaded recommends computing the metric per unit and then aggregating.** The skill pools counts over donors (a ratio estimator) and uses the donor as the resampling unit. Both respect the hierarchy but they are different estimands, so the mean of per-donor values is also written (`donor_mean_jaccard`, `tables/jaccard_per_donor.tsv`).
- **Hennig's 0.75 is a cluster-stability convention.** It is used as the default threshold because no source gives one for agreement between two annotations. It is printed in every report and should be replaced by a threshold the user can justify.

## Coverage simulation

`validation/coverage_simulation.py`, **full grid**, run on a Slurm cluster in the project container on 2026-11-13 (seven jobs of at most 8 CPUs and one hour, merged); the tables are kept in `validation/full_run_2026-11-13/`. Seed 20261112; 2,000 replicates per per-class scenario (Monte Carlo standard error of a coverage near 0.95: 0.005); 500 per summary scenario (standard error 0.010).

Per-class scenarios: 8, 15, 20 or 46 donors; true Jaccard 0.6, 0.75, 0.9, 0.95, 0.99; donor size log-normal (σ = 0.8) around 30, 300 or 3,000 cells, so some donors have no cell of a small class; two heterogeneity models. *Beta*: donor agreement varies smoothly, intracluster correlation 0.005, 0.02, 0.1 or 0.3 (240 scenarios). *Minority*: 20% of donors carry all the disagreement and the rest agree perfectly (36 scenarios).

Coverage of a nominal 95% interval, judged against 0.925 to 0.975. Counts are scenarios inside the range / under it / over it. "Under" is the failure that matters: the interval misses too often.

| Interval | Typical study (90 scenarios) | Lowest | Median | Median width | All beta scenarios (240) | Minority model (36) |
|---|---|---|---|---|---|---|
| `wilson` (primary) | 79 / 6 / 5 | 0.843 | 0.968 | 0.0551 | 158 / 28 / 54 | 26 / 0 / 10 |
| `clopper_pearson` | 63 / 6 / 21 | 0.854 | 0.971 | 0.0579 | 118 / 26 / 96 | 18 / 0 / 18 |
| `donor_unit` | 0 / 0 / 90 | 0.993 | 1.000 | 0.2689 | 12 / 0 / 228 | 9 / 0 / 27 |
| `wilson_uncorrected` (K/(K−1), K−1 df) | 28 / 62 / 0 | 0.750 | 0.920 | 0.0394 | 75 / 165 / 0 | 12 / 24 / 0 |
| `wilson_design` (no df adjustment) | 13 / 77 / 0 | 0.722 | 0.901 | 0.0364 | 44 / 196 / 0 | 1 / 35 / 0 |
| `wilson_kish` (model-based design effect) | 1 / 89 / 0 | 0.629 | 0.762 | 0.0551 | 37 / 203 / 0 | 0 / 36 / 0 |
| `jackknife` | 72 / 18 / 0 | 0.717 | 0.959 | 0.0547 | 164 / 73 / 3 | 1 / 35 / 0 |
| `bootstrap` (donor percentile) | 11 / 79 / 0 | 0.686 | 0.903 | 0.0350 | 22 / 218 / 0 | 0 / 36 / 0 |
| `naive` (cells) | 0 / 90 / 0 | 0.046 | 0.226 | 0.0061 | 2 / 238 / 0 | 0 / 36 / 0 |

"Typical study" is the beta model with 15 or more donors, intracluster correlation of 0.1 or less, and medium or large donors.

What this shows:

1. **The interval as the survey literature writes it undercovers here.** `wilson_uncorrected` is below 0.925 in 62 of 90 typical scenarios, with a median of 0.920. The misses fall on both sides, which points at the variance and the degrees of freedom, not at the Wilson form. Correcting both for unequal donor sizes moves the median to 0.968 with 6 of 90 below the range and 5 above it.
2. **The degrees-of-freedom adjustment is necessary** (`wilson_design` is worse than `wilson_uncorrected` everywhere), as Dean & Pagano found.
3. **The remaining failures are one regime: agreement of 0.95 or more with disagreement concentrated in few donors.** The primary interval is below the range only in these cells of the grid:

   | Model | ICC | True Jaccard | Scenarios under | Lowest coverage | `donor_unit` coverage there |
   |---|---|---|---|---|---|
   | beta | 0.1 | 0.99 | 9 | 0.814 | 0.993 |
   | beta | 0.3 | 0.95 | 10 | 0.867 | 0.969 |
   | beta | 0.3 | 0.99 | 9 | 0.680 | 0.971 |

   There the misses are one-sided: the lower bound is too high, because a sample without one of the rare discordant donors shows almost no variance. `donor_unit` covers at 0.969 or more in every one of those scenarios, at 1.3 to 4.2 times the width (median 2.2).
4. **Setting n_eff to the number of donors when the variance estimate is zero is the better rule.** In the 25 scenarios where a zero estimate occurs in more than 5% of samples, mean coverage is 0.932 with the donor rule and 0.782 with the cell-count rule (lowest 0.485).
5. **The donor bootstrap undercovers with few donors** (coverage 0.35 to 0.89 across beta scenarios at 8 donors, 0.66 to 0.94 at 46), in line with Ukoumunne et al.
6. **The cell-level interval is wrong by a wide margin** (median coverage 0.23 in typical scenarios).
7. **Clopper-Pearson buys little.** On the same effective sample size it covers slightly more often than Wilson and is over the range in 21 of 90 typical scenarios against 5; it fails in the same regime.

Summary measures (24 scenarios: 8 to 46 donors, seven classes with brain-like prevalences, accuracy 0.8, 0.9 or 0.97, intracluster correlation 0.01 or 0.1):

| Measure | Primary interval | Inside / under / over | Lowest | Median | Donor bootstrap: lowest / median | Naive: median |
|---|---|---|---|---|---|---|
| Overall agreement | Wilson on n_eff | 20 / 0 / 4 | 0.940 | 0.961 | 0.838 / 0.895 | 0.531 |
| Pooled Jaccard | transformed | 20 / 0 / 4 | 0.940 | 0.961 | 0.838 / 0.895 | 0.531 |
| Mean Jaccard over classes | jackknife t | 21 / 0 / 3 | 0.938 | 0.961 | 0.796 / 0.901 | 0.610 |
| Cell-weighted mean Jaccard | jackknife t | 23 / 0 / 1 | 0.928 | 0.955 | 0.832 / 0.898 | 0.504 |
| Cohen's kappa | jackknife t | 22 / 0 / 2 | 0.934 | 0.954 | 0.844 / 0.898 | 0.520 |
| ARI | jackknife t | 19 / 5 / 0 | 0.908 | 0.956 | 0.818 / 0.892 | 0.488 |
| AMI | jackknife t | 21 / 0 / 3 | 0.932 | 0.955 | 0.762 / 0.878 | 0.548 |

The jackknife is under the range in 5 of 120 measure-by-scenario cells (lowest 0.908); with 500 replicates a coverage is known to about ±0.02.

## Decisions

| Question | Decision | Why |
|---|---|---|
| Primary interval for a class | Wilson on the effective sample size, with the variance and degrees of freedom corrected for unequal donor sizes | The uncorrected form fails the stated criterion in typical scenarios; the corrected form meets it except in the regime in point 3 |
| Conservative companion | Clopper-Pearson on the same n_eff, and the donor-unit interval | Clopper-Pearson because the survey sources recommend it for extreme proportions; donor-unit because it is the only interval that covers when disagreement sits in few donors |
| Zero variance estimate | n_eff = number of donors with a cell of the class | Point 4; Korn & Graubard's own counter-example |
| Donors with no cell of the class | Not counted | They carry no information about that class |
| Summary measures | Delete-one-donor jackknife, t on Satterthwaite degrees of freedom | No closed form; jackknife covers near nominal where the bootstrap does not |
| Verdict | Primary interval against the threshold: concordant, discordant or inconclusive | Identity cannot be proven; an interval can only be placed relative to a threshold fixed in advance |

## What the intervals do not cover

- **Mapping uncertainty.** The intervals are for sampling variation between donors. A different label-to-CL mapping, or a different level, changes the estimate itself. `tables/sensitivity.tsv` shows that spread.
- **Donors as a sample.** The interval describes donors like those in the study. It says nothing about another cohort, tissue or protocol.
- **Concentrated disagreement near 1.** See point 3. When a class's Jaccard is above 0.95, quote the donor-unit interval beside the primary one.
