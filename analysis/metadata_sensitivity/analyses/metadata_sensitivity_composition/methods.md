# B3 methods (version 2): sensitivity of cell-type composition findings to metadata

What was done, why, and from which sources. Version 2, 2026-11-13, after an independent statistical review. Version 1's methods are in `superseded/methods_v1.md`. Results are in `report.md`; every command and job is in `actions_reasons_log.txt`.

## 1. The question, as defined here

- **Finding.** The change in each broad class's share between AD and control donors, in the pooled data. It is estimated as the study-adjusted difference in the class's log-ratio to the geometric mean of the classes in the log-ratio basis. Pools: TIER1+TIER2 excGSE263468, then ALL.
- **Does a flag matter?** It matters if the AD effect differs between the flag's levels within studies, beyond chance. Each test is reported with its minimum detectable size.
- **Whose labels.** The same analysis was run on each of three teams' labels, and the effects were compared on shared donors.
- **Follow-up.** B1's signal: the share of astrocytes in a GFAP-high state, AD against control.

## 2. Sources read, and what was taken from each

| Source | What was read | What it decided here |
|---|---|---|
| Phipson B. et al. (2022) propeller. *Bioinformatics* 38:4720. PMC9563678 | Full text | propeller transforms donor-level proportions (logit with a 0.5 offset, or arcsine square root) and fits limma with empirical Bayes; covariates go in the design. Its simulations show tests that ignore donor variability (chi-square, binomial, Poisson) give false positives, so pooled cell counts are never tested here. CLR followed by a plain linear model ("CODA") had increasing false discoveries as sample size grew, so the log-ratio model here uses limma's moderated variances, not a plain linear model. Logit has more power; arcsine is more robust to outlier donors. Empirical Bayes needs at least three cell types |
| speckle source, `R/getTransformedProps.R` and `R/propeller.ttest.R` (github.com/phipsonlab/speckle, main, read 2026-11-13) | Both functions | Re-implemented exactly: logit of (counts + 0.5) / (total + 0.5K); `lmFit`, `contrasts.fit`, `eBayes(robust = TRUE, trend = FALSE)`; BH across cell types. speckle itself was not installed (it imports Seurat) |
| Assefa A.T., Verbist B., Van den Berge K. (2024) voomCLR. bioRxiv 10.1101/2024.09.12.612645 | Introduction and Results 2.1–2.4 | CLR does not stabilise variance. CLR effects are biased with respect to absolute abundance; LinDA and voomCLR correct by subtracting the mode of the effects. propeller exceeded nominal FDR when the null is no change in absolute abundance. The paper uses limma `duplicateCorrelation` for repeated samples of a donor. Hence: effects here are read as **relative** (log-ratio) changes, the quantity the brief asks for, and no absolute-abundance bias correction is applied, because nuclei counts carry no absolute information. Repeated units of a donor are handled with `duplicateCorrelation` |
| Mangiola S. et al. (2023) sccomp. *PNAS* 120:e2203828120. PMC10438834 | Significance, Results, Methods steps 1–2 | A sum-constrained beta-binomial with outlier handling, fitted by Hamiltonian Monte Carlo, 7–120 s per fit. Its Table 1 credits propeller with modelling compositionality, cell-type-specific variability and information sharing, but not counts or outliers. Not chosen as the primary method: see section 3 |
| Büttner M. et al. (2021) scCODA. *Nat. Commun.* 12:6876 | Abstract, Introduction, Results, Discussion, Methods "Model description" | A Dirichlet-multinomial with a reference cell type, fitted by HMC (20,000 iterations by default). Strongest with few replicates; univariate tests on proportions inflate false positives under compositional change. Results are relative to the chosen reference. Not chosen: see section 3 |
| Gelman A., Stern H. (2006) *Am. Stat.* 60:328 | Abstract and introduction | A difference in significance is not a significant difference. The direct test of a flag is the flag × condition interaction, and the report never infers "the flag matters" from one half being significant and the other not |
| Team spelling table `technical_evals/cell_type_names.json` (GitHub branch `evals-technical`, commit a1b92391) | Whole file | The thirteen class names, their spellings, the parent `brain vascular cell` and the exclude list |
| Independent statistical review of version 1, `analyses/review/B3_composition_review.md`, with its checks in `B3_checks/` | Whole review; scripts `r1_reproduce.R`, `r2_pmi.R`, `p3_checks.py` read | Every correction of version 2 (section 3); the reply to it is at the end of `report.md` |

Cited second-hand, not read here: LinDA (Zhou et al. 2022, via Assefa et al.); Simmons (2022), a method comparison cited by Phipson et al.; DerSimonian and Laird (1986), the standard random-effects estimator.

## 3. Choices in version 2, and what changed from version 1

**Units.** A unit is a donor (GSE138852: a pooled library), or for chemistry, region and sort, a donor's libraries at one level. Every unit needs at least 200 nuclei of the classes in the basis; for the astrocyte test, at least 20 astrocytes. Cells are never units.

**Condition and flags.** B1's `donor_flags.tsv` and `library_flags.tsv`, version of 13:18 UTC, adopted unchanged:

- condition from the custom team's `ad_path_stage` (High = AD, Low = control; Intermediate and every "Other neurodegenerative" donor out, which includes GSE327289's tauopathy donors);
- GSE243292 in the "other" chemistry level;
- sex as recorded, else the XIST/chrY call, including the single-sex pooled GSE138852 libraries.

**Log-ratio basis (review findings 1a and 5).** A class enters the centred log-ratio (CLR) basis only if it is non-zero in at least 80% of units in every study of the analysis set, with every labelling.

- In the unsorted data that gives six classes: glutamatergic, GABAergic, astrocyte, oligodendrocyte, OPC, microglia.
- Endothelial, mural/fibroblast, T cells and ependymal are reported descriptively only. A log-ratio of mostly-zero counts measures sequencing depth.
- With GSE327289 the rule leaves astrocyte and microglia, so GSE327289 is analysed as log2(microglia/astrocyte) only.
- The 80% threshold was set after reading the zero fractions per class × study × labelling, before any corrected effect.

**Full-data model.** CLR of (counts + 0.5) over the basis; design `~ study + condition`; `limma::lmFit`, `eBayes(robust = TRUE)`, BH over the basis classes.

- **Intervals (review finding 7).** 95% moderated-t intervals, estimate ± t(0.975, df.total) × SE. Version 1's within-stratum bootstrap was 13–40% too narrow.
- **Cross-check.** propeller: the logit of (count + 0.5)/(total + 0.5K) over the same classes, the same design and limma. It is re-implemented from speckle's source, and the review verified it identical to speckle's functions.

**Study: fixed, and random as a check.** Study is a fixed covariate in the primary model. The cross-check is a DerSimonian–Laird random-effects meta-analysis of per-study limma estimates. Each study is fitted alone, and only studies with at least two units of each condition are included. Intervals are Hartung–Knapp–Sidik–Jonkman on k − 1 df (review finding 7).

**Interaction, the test of a flag (review finding 2).**

- **Categorical flags** (sex, APOE4, chemistry, region). Design `~ study + study:condition + study:level + condition:level`, on the studies that hold all four level × condition cells. Each such study has its own AD effect and its own flag effect, so between-study heterogeneity cannot enter the interaction.
  - Separable only if those studies give at least 3 AD and at least 3 control units at each level.
  - Where a donor contributes a unit to both levels, the units are blocked (`duplicateCorrelation`).
- **Age and PMI.** Continuous, centred within study: age per 10 years, log2 PMI per doubling. Design `~ study + study:condition + study:x + condition:x`, on the studies with at least 3 AD and 3 control units with x recorded and varying. B1's median splits are kept only to describe the halves.
- **Study left out.** The condition × (unit in study S) coefficient; assessable if S has at least 3 units of each condition.
- **Sign.** The level named second minus the level named first, stated in every row.
- **Multiplicity (review finding 3).** BH within the flag over the basis classes, and pool-wide over every testable flag × class of a labelling and pool.
- **Power (review finding 4).** The minimum detectable interaction is (t(0.975, df) + t(0.8, df)) × SE, also at α = 0.05/6.

**Verdict rule, revised after the review.** Written into the log at 13:50 UTC, after version 1's results and the review were known, and before any corrected result was computed:

| Verdict | Rule |
|---|---|
| matters | interaction q < 0.05 within the flag AND pool-wide |
| candidate | within the flag only |
| no detectable modification | otherwise, with the minimum detectable size |
| not separable / not assessable | as defined above |

The matched-random-subset calibration is no longer part of the verdict.

- **Why.** For donor-level flags it is nearly the same null as the interaction (review finding 3). For library-level flags it compares whole-donor random subsets with part-donor halves, which is invalid (finding 1d).
- **Kept as description** for sex, APOE4 and the study leave-outs: R = 1,000, matched on donors per study × condition, or per condition for a study left out.
- **Removed** for chemistry, region and sort, a departure from the brief made on the review's advice.

**Post hoc minimum count** (added after the review's follow-up, about 14:50 UTC; reported beside version 2, not replacing it).

- **The rule.** A class is used in a study only if its median count per unit there, in that labelling and pool, is at least 20. Otherwise that class is missing for every unit of that study, and limma fits each class on its available units.
- **How it runs.** Steps 12 and 15 with the argument 20, writing `*_studymin20.tsv`; compared with version 2 by `17_mincount_compare.py`.
- **A per-unit version, tried first and rejected.** It treated every unit × class cell below 20 as missing, which selects units on the outcome. It masked low-microglia Drop-seq control units of GSE263468, and so created a spurious PMI interaction. Its tables are kept in `superseded/tables_min20_perunit_rejected/`.

**Robustness.** For every interaction with q < 0.05 within its flag, the model is refitted leaving out one donor at a time, and the data it rests on are tabulated (`tables/corr_robustness*.tsv`).

**Sorted material (review findings 1a to 1d).**

- **GSE327289.** Analysed only as log2(microglia/astrocyte): alone; against the unsorted studies; pooled; and as the condition × GSE327289 interaction (OLS, t tests). The other classes are described.
- **NeuN+ (GSE263468).** Paired within donor × region, and donor × region × chemistry. The NeuN+ value minus the All-nuclei value, averaged per donor, is compared AD against control (Welch t, 95% interval).
  - The primary quantity is log2(glutamatergic/GABAergic). The secondary is CLR over the six classes, with BH over six.
  - The pooled "sorted" level of version 1, which mixed NeuN+ with GSE327289, is dropped.
- **Decomposition.** Version 1's ALL "with sorted material" shift is taken apart step by step.

**GSE263468's library mix (review finding 6).** GSE263468 is refitted as donor × region × chemistry units, with region and chemistry terms and donor as a block: alone, and inside the ALL pool with GSE263468-specific region and chemistry terms.

**Labelling comparison (review finding 7).** On donors shared by all three labellings: limma on each unit's CLR difference between two labellings, `~ study + condition`, with moderated-t intervals. Also the correlation and sign agreement of the effect vectors.

**Astrocyte follow-up (fixed in the log at 13:40 UTC, before computing).** It is a donor-level re-estimate of a signal selected in these data. Its p-values are not confirmatory, because the hypothesis was chosen after B1 saw the signal, on clusters drawn from the same nuclei.

- **Classes.** The two teams' own astrocyte states, which coincide exactly with B1's clusters: GFAP-high against all other astrocytes.
- **Scope.** excGSE263468 only.
- **Unit.** A donor with at least 20 astrocytes.
- **Response.** log((GFAP-high + 0.5)/(other + 0.5)), OLS `~ study + condition`, t test. Cross-checks: quasi-binomial GLM, and OLS on the share in percentage points.
- **Flags.** Version 1's rule as pre-specified, and the corrected within-study interaction.

**Lamp5 follow-up, Addendum B** (fixed in the log at 14:30 UTC, with additions at 15:05 UTC prompted by B1's reviewer, all before any Lamp5 model was fitted). B1 selected this post hoc from about 340 cluster tests. It is a donor-level re-estimate of a signal selected in these data, not a confirmation. It was run locally (steps 18–20), with no NEMO jobs.

- **Labellings.** Lamp5 is taken from four labellings:
  - custom `cell_type` "Lamp5" (= B1's cluster 25);
  - custom MapMyCells `mmc_subclass` Lamp5 + Lamp5 Lhx6, with its own GABAergic class;
  - fable5.1 `cell_type_fine` "Lamp5";
  - ClawBio `fine_celltype` containing "LAMP5".
- **Subtypes.** The other GABAergic nuclei are Pvalb, Sst, Vip or other.
- **Data and unit.** The ALL pool, unsorted primary data, without GSE327289. The unit is a donor with at least 50 GABAergic nuclei.
- **Responses.** OLS `~ study + condition` on:
  - the Lamp5 share of GABAergic nuclei, in percentage points;
  - log((Lamp5 + 0.5)/(other GABAergic + 0.5));
  - with a quasi-binomial GLM as a cross-check.
- **Compositional reading.** Each subtype is placed in six frames:
  - share of GABAergic;
  - CLR within GABAergic ("other" is a part only where its median per unit is at least 20);
  - log ratio to glutamatergic neurons;
  - share of all neurons;
  - share of the six-class nuclei;
  - a ten-part CLR (the six classes with GABAergic split into subtypes).

  The glutamatergic-referenced frames follow section 1e's study-level rule (a study's median glutamatergic count per unit at least 20). Reading rule, fixed in advance:
  - "gain" if Lamp5 rises against the references outside GABAergic neurons;
  - "relative sparing" if it is flat there while the other subtypes fall;
  - otherwise "cannot tell".
- **Sensitivity.**
  - Leave one study out.
  - The corrected within-study interaction for sex, APOE4, chemistry and region (nlme `lme` with a donor random intercept where a donor has units at both levels), age and PMI continuous, and study × condition, each with the minimum detectable size.
- **Artefact checks.**
  - log2 GABAergic count as a covariate, and units with at least 200 GABAergic nuclei.
  - Donor median genes and median mitochondrial percentage, from custom's pre-QC per-library table, weighted by nuclei.
  - GSE263468 as donor × region × chemistry units, with region and chemistry terms and a donor random intercept; and BA9 only.
- **Reconciliation with B1.** custom's clusters with GSE263468's sorted libraries kept.

**Not used.**

- sccomp and scCODA: Hamiltonian Monte Carlo fits are too slow for this many fits, and neither is installed in the container.
- An equivalence test: no margin was declared.
- A random library-split calibration.

## 4. Software

- **Container.** `env/R-4.6.0` (Bioconductor 3.23 image) through the project launcher on `ncpu`.
- **R.** R 4.6.0 with limma 3.68.5 and statmod 1.5.2 in `env/Rlib`; nlme from the R installation.
- **Python, steps 1–13 and 15's inputs.** The Azimuth run's environment, read-only: pandas 2.2.3, numpy 1.26.4, scipy 1.15.2, h5py 3.13.0.
- **Python, steps 7 and 14 (figures).** This folder's `env/py`: pandas 2.2.3, numpy 2.1.3, scipy 1.14.1, matplotlib 3.9.2.

## 5. Scripts (`scripts/`, run on NEMO through `scripts/submit.sh`)

| Step | Script | What | Current or superseded |
|---|---|---|---|
| 0 | `00_setup_R.R`, `00_setup_py.sh` | limma and statmod; Python env for the figures | current |
| 1 | `01_extract_obs.py` (+ `h5obs.py`) | `obs` of the pooled objects, ClawBio per-study labels, prepared objects | current |
| 2 | `02_build_counts.py` | barcode join, label → class, per-library counts | current |
| 3 | `03_build_units.py` [`--set core` / `--set astro`] | units for every analysis | current (`--set broad` units feed the descriptive and GSE327289 tables) |
| 4 | `04_limma_models.R` | version 1 models | superseded (outputs in `superseded/`) |
| 5 | `05_calibrate.py` [`--set core` / `--set astro`] | bootstrap and matched-random-subset calibration | `--set core`: descriptive calibration only; version 1 outputs superseded |
| 6, 7, 8 | `06_assemble.py`, `07_figures.py`, `08_report_tables.py` | version 1 verdicts, figures, report tables | superseded |
| 9–11 | `09_astro_counts.py`, `10_astro_models.R`, `11_astro_assemble.py` | astrocyte follow-up | current |
| 12 | `12_corrected_models.R` | the corrected models (full, halves, within-study interactions, labelling, meta-analysis, GSE327289, GSE263468 library groups, astrocyte within-study) | current |
| 13 | `13_library_level.py` | NeuN+ paired test, decomposition, descriptive tables, GSE263468 library groups, GSE303823 check | current |
| 14 | `14_corrected_assemble.py` | revised verdicts, report tables, figures 1–4 | current |
| 15 | `15_robustness.R` | leave-one-donor-out for every q < 0.05 interaction | current |
| 16 | `16_astro_checks.R` | astrocyte checks after B1's review: leave one study out, oligodendrocyte-share covariate, three whole-donor AD donors left out (run locally, base R) | current |
| 17 | `17_mincount_compare.py` | version 2 against the post hoc study-level minimum count (steps 12 and 15 with argument 20) | current |
| 18 | `18_lamp5_units.py` | Lamp5 follow-up: donor, flag-level and GSE263468 region × chemistry units of the GABAergic subtypes, four labellings, plus B1's basis (run locally) | current |
| 19 | `19_lamp5_models.R` | Lamp5 follow-up: full data in six frames, per study, leave one study out, within-study flags with power, artefact checks (run locally, base R + nlme) | current |
| 20 | `20_lamp5_label_crosstab.py` | Lamp5 follow-up: nucleus-level agreement of custom's and ClawBio's Lamp5 labels (run locally) | current |
| – | `supersede_v1.sh` | moved version 1's outputs to `superseded/` | run once |
