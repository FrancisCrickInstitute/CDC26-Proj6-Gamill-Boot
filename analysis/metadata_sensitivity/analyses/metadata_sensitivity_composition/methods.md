# B3 methods: sensitivity of cell-type composition findings to metadata

What was done, why, and from which sources. Results are in `report.md`; every command and job is in `actions_reasons_log.txt`.

## 1. The question, as defined here

- **Finding.** The change in each broad cell class's share between AD and control donors, in the pooled data. It is estimated as the study-adjusted difference in the class's centred log-ratio: its log share relative to the geometric mean of all classes. Pools: TIER1+TIER2 excGSE263468 first, then ALL.
- **Does a flag matter?** It matters if the AD-versus-control change differs between the flag's two groups beyond what chance and loss of power explain. Three things are measured for each flag:
  - the effect in each half against the full data, with donor-bootstrap intervals and sign agreement;
  - whether each half departs from the full data more than random subsets of the same size do;
  - the flag × condition interaction in one model of all donors.
- **Whose labels.** The same analysis was run on each of three teams' labels (custom, fable5.1, ClawBio), and the effects were compared on shared donors.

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

Cited second-hand, not read here: LinDA (Zhou et al. 2022, via Assefa et al.); Simmons (2022), a method comparison cited by Phipson et al.; DerSimonian and Laird (1986), the standard random-effects estimator.

## 3. Choices

**Primary model: log-ratio regression with limma.**

- **Response.** Per unit, the centred log-ratio (CLR) of class counts + 0.5: log of each class over the geometric mean of the ten classes.
- **Design.** `~ study + condition`, control as reference. The tested coefficient is AD minus control.
- **Fit.** `limma::lmFit`, then `eBayes(robust = TRUE)`, which moderates the ten residual variances. BH across the ten classes.

Why this model:

- It is compositional: each class is measured against all the others.
- Its coefficient is the "log-ratio change per cell type" the brief asks for.
- One model serves the full data, each half and the interaction.
- It takes covariates and within-donor blocks.
- It is fast enough for the 1,000 random subsets and 1,000 bootstrap resamples per half, which a Bayesian sampler is not.

Its known weaknesses come from the sources above, and the analysis answers each:

- **Variance.** CLR is not variance-stabilising. Here the residual variances are moderated, and the verdict needs a second, non-parametric criterion (calibration), not a p-value alone.
- **Relative, not absolute.** Effects are relative. They are reported as such ("share relative to the geometric mean"), and absolute-abundance claims are not made.
- **Rare classes.** Rare classes rest on small counts and are flagged in the report.

**Cross-check 1: propeller (logit).** Same design. It is run on the full data and every half, and reported beside the log-ratio results. Logit was chosen over arcsine for power (Phipson et al.). Its outlier sensitivity is the reason it is a cross-check and not the primary test.

**Cross-check 2: random-effects meta-analysis.** DerSimonian–Laird, over the per-study estimates (each study fitted alone with the same limma model; studies with at least two units of each condition). It answers the brief's "study as a covariate, or per-study estimates combined by meta-analysis". The primary analysis uses **study as a fixed covariate**:

- there are five to seven studies, too few to estimate a between-study variance well;
- a study with one condition only (GSE287652) is then simply absorbed by its own intercept.

**Not used: sccomp and scCODA.** Both are better count models, but:

- each fit is a Hamiltonian Monte Carlo run of seconds to minutes, and this design needs about 300,000 fits (random subsets and bootstrap);
- neither is installed in the container (sccomp needs Stan; scCODA needs TensorFlow or JAX through pertpy).

They would be a sensible cross-check of the full-data finding alone. That was not done.

**Never tested.** Pooled cell counts (chi-square or Fisher on cells).

**Interaction (the direct test of a flag).**

- **Model.** All units, design `~ study + level + condition + condition:level`. The `condition:level` coefficient is tested with limma (robust eBayes), BH across the ten classes.
- **Repeated donors.** For chemistry, region and sort, a donor can contribute a unit to each level. Its units are then a block (`duplicateCorrelation`, then `lmFit` with block and correlation).
- **Aliasing.** Design columns aliased with study are dropped, and the drop is recorded in `tables/limma_fits.tsv`.
- **Study flag.** The interaction is condition × (unit in study S).

**Calibration against matched random subsets.**

- **Draws.** For each half, 1,000 random subsets are drawn without replacement from the full data's units.
- **Matching.** On the half's number of donors per study × condition. This is stricter than the brief's "per condition", so that a difference in study mix is not mistaken for the flag. Matching on condition only is also computed and is in `tables/calibration.tsv`. For the study flag, condition-only matching is the primary one, since its halves remove or keep a whole study.
- **Statistic.** Per class, |effect(subset) − effect(full)|. Calibration p = (1 + number of random subsets at least as far) / 1,001. The overall version uses the root-mean-square over the ten classes. Sign agreement is recorded for the half and for the random subsets.

**Intervals.** 1,000 bootstrap resamples of units within study × condition (cells are never resampled); 95% percentile intervals. The comparison between labellings and the sort contrast use paired bootstrap resamples: the same donors are drawn for both sides.

**Units and thresholds**, fixed before any model was fitted:

| Setting | Value |
|---|---|
| Classed nuclei per unit | at least 200 |
| Pseudocount | 0.5 |
| Bootstrap resamples B | 1,000 |
| Random subsets R | 1,000 |
| Seeds | 20261113 (step 5), 20261114 and 20261115 (step 6) |
| Minimum per condition in a half | 3 AD and 3 control units |

**Verdict rules.** Written into `actions_reasons_log.txt` at 13:10 UTC, after the full-data effects were seen and before any interaction or calibration result was read.

| Verdict | Rule |
|---|---|
| not assessable | A half has fewer than 3 AD or fewer than 3 control units, or the interaction cannot be estimated |
| not separable | Counting only studies that hold both levels and both conditions, a level has fewer than 3 AD or fewer than 3 control units |
| matters | Interaction BH q < 0.05, and calibration p < 0.05 in at least one half |
| does not matter detectably | Assessable and separable, but not both criteria. A single criterion is noted, not promoted |
| study flag | Not assessable if the study has fewer than 3 units of a condition. Otherwise, matters if the interaction q < 0.05 and leaving the study out gives calibration p < 0.05 |

The sort flag is judged in the data that include sorted libraries.

**Sorted material.** The primary analysis of **both** pools excludes sorted libraries: GSE263468's NeuN+ fraction and all of GSE327289. The brief asked this for ALL; it was applied to excGSE263468 too, so that the two pools are comparable. The contrast includes them, summing a donor's sorted and unsorted libraries, as a naive pool would. The shift between the two is quantified with a paired bootstrap (`tables/sort_contrast.tsv`).

**Classes.** The thirteen common names of `cell_type_names.json`, reached through its spelling table, plus the B3 table in `scripts/02_build_counts.py` for team spellings the table lacks: SEA-AD subclass names, `Microglia/PVM`, `T/NK`, `Mural cell` and others. Every value and its basis is in `tables/label_to_class.tsv`. For cross-team comparability four names are merged:

- pericyte, smooth muscle cell and fibroblast are reported under their parent, as "brain vascular cell (mural/fibroblast)", with endothelial kept separate;
- perivascular macrophages are counted with microglia (two of three teams lump them);
- NK cells are counted with T cells (no team separates them).

QC labels and unresolved neurons are excluded from the denominators.

**Condition and flags.** B1's tables, adopted unchanged after checking that their definitions match the shared context and that their donor and library IDs match the reference (386 of 386 libraries).

**Joins.** Each cell's key is `<accession>:<barcode as deposited>`. Each team's cells were joined to the custom team's per-study prepared objects, which carry the harmonised sample and donor for every deposited nucleus. Result: 0 unmatched in 39 source × study combinations, and every team donor ID mapped to one reference donor with purity ≥ 0.99 (`tables/join_report.tsv`, `tables/donor_crosswalk.tsv`).

## 4. Software

- **Container.** `env/R-4.6.0` (Bioconductor 3.23 image), run through the project launcher on `ncpu`.
- **R.** R 4.6.0 with limma 3.68.5 and statmod 1.5.2, installed into this folder's `env/Rlib`.
- **Python, steps 1 to 6.** The Azimuth run's environment, used read-only: pandas 2.2.3, numpy 1.26.4, scipy 1.15.2, h5py 3.13.0.
- **Python, figures (step 7).** This folder's `env/py`: pandas 2.2.3, numpy 2.1.3, scipy 1.14.1, matplotlib 3.9.2.

## 5. Scripts, in order (`scripts/`, run on NEMO through `scripts/submit.sh`)

| Step | Script | In | Out |
|---|---|---|---|
| 0 | `00_setup_R.R`, `00_setup_py.sh` | | `env/Rlib`, `env/py` |
| 1 | `01_extract_obs.py` (with `h5obs.py`, copied from `fasttrack/harvest/`) | the five pooled objects, ClawBio per-study tables, seven prepared objects | `work/obs/` |
| 2 | `02_build_counts.py` | `work/obs/`, `cell_type_names.json` | `work/counts_sample.tsv.gz`, `tables/label_to_class.tsv`, `join_report.tsv`, `donor_crosswalk.tsv` |
| 3 | `03_build_units.py` | counts; B1's `donor_flags.tsv`, `library_flags.tsv` | `work/units.tsv.gz`, `tables/units_per_analysis.tsv` |
| 4 | `04_limma_models.R` | units | `tables/limma_results.tsv`, `limma_fits.tsv` |
| 5 | `05_calibrate.py` | units | `tables/effects.tsv`, `calibration.tsv`, `flag_design.tsv` |
| 6 | `06_assemble.py` | steps 4 and 5 | `tables/verdicts.tsv`, `verdicts_consensus.tsv`, `headline_*.md`, `labelling_comparison.tsv`, `labelling_summary.tsv`, `sort_contrast.tsv`, `meta_analysis.tsv`, `global_checks.tsv` |
| 7 | `07_figures.py` | the tables | `figures/fig1`–`fig5` |
