# Claims reproducibility and metadata sensitivity

Evaluate whether published expression claims hold within their source study and
in additional studies. Use Fable Tier 1 as the initial agent-labelled input.
The requested extension is Tier 1 + Tier 2, where compatible labels, pathology,
regions and donor metadata permit the same comparison.

## Current state

- Branch: `jay/claims-reproducibility-20261113`.
- The claims-test branch scripts are preserved unchanged under `upstream/`.
  `upstream/REVISION.txt` records their source commit.
- NEMO access succeeded after the user connected the VPN on 13 November 2026.
- The metadata audit and raw-count aggregation have completed. The object has
  660,135 nuclei, 25,724 genes and 97 donor IDs. All count values passed validation;
  aggregation conserved 2,817,111,412 counts.
- SLURM job 63968722 runs donor-level DE, KCNIP4 tests, covariate sensitivity and
  variance summaries. Job 63968816 runs deposited and Fable-retained CD163 tests,
  replacing job 63968723 after an indexing error during data preparation.
  Job 63968817 compares study-specific effects after job 63968722 succeeds.
  These are submission receipts, not evidence of completed analysis.
- The claims skill requires nemo-guardrails. It was absent locally and its
  repository was unavailable to the active GitHub account. The user approved
  direct SSH/sbatch with "go" after the explicit permission question.

The final overview and fine-label UMAP images are downloaded under `downloads/`.
The exact remote run path and job IDs are recorded in `run_state.json`.
The paired CD163 tests control donor differences by pairing ARM and homeostatic
samples within the same donor. The original Wilcoxon test remains a cell-level
method reconstruction. Neither test rederives the deposited state labels.

## First completed result: CD163

| Data | ARM cells | Homeostatic cells | log2 fold change | BH-adjusted p |
|---|---:|---:|---:|---:|
| Deposited microglia | 1,119 | 229 | 5.06 | 2.75e-7 |
| Exact Fable-retained microglia | 1,007 | 190 | 4.82 | 3.80e-6 |

The Wilcoxon reconstruction reproduces the paper's positive CD163 state contrast
(reported log2 fold change 5.1). This uses deposited state annotations and is not
independent annotation validation or cross-study replication.

The donor-level paired test is untestable under the initial minimum of 10 cells
per donor and state: only two deposited donors and one Fable-retained donor meet
that rule. A support audit at five cells gives four and three paired donors;
at one cell it gives nine and eight. These are support counts, not alternative
significance tests. The original threshold was not relaxed to obtain a result.

The completed tables are under `downloads/first_results/` locally and
`cd163_wilcoxon_deposited/`, `cd163_wilcoxon_fable_retained/`, `cd163_paired/`
in the remote run. Donor-level robustness remains unresolved.

For the KCNIP4 claim, use `cross_study/source_KCNIP4_claims.csv` when available.
This restricts the claim to the early contrast in BA9 and BA17. Late-stage and
BA7 estimates are exploratory and must not be counted as tests of that claim.

## Verified input locations

Project root on NEMO:
`/nemo/project/proj-datachallenge/2026/proj6-gamill-boot`

Paths below are relative to that root:

- Counts and annotations: `results/fable5.1_skill/TIER1/objects/06_annotated_final.h5ad`.
- Overview: `results/fable5.1_skill/TIER1/figures/06_annotation/umap_final_overview.png`.
- Fine labels: `results/fable5.1_skill/TIER1/figures/06_annotation/umap_final_fine_labels.png`.
- Original covariate summary: `results/fable5.1_skill/TIER1/tables/03_pc_covariate_r2.csv`.
- Sample sheets: `results/fable5.1_skill/TIER1/tables/01_sample_sheet_GSE*.csv`.
- Container instructions: `env/README.md`.

The UMAP is a display of the integration. Variance and expression tests must use
the appropriate expression matrix, not UMAP coordinates or corrected expression
values as raw counts.

## Initial claims

| Claim | Contrast | Source | Required distinction |
|---|---|---|---|
| CD163 increases in ARM | ARM versus homeostatic microglia | Nguyen 2020, Results and Fig. 4 | This is a state comparison, not AD versus control |
| KCNIP4 increases in resilient Ex5 neurons early in pathology | Intermediate versus low pathology, BA9 and BA17 separately | Dharshini 2026, Results and Fig. 7 | Broad excitatory labels do not establish Ex5 identity |

These claims were checked against the local paper text. Histology, mouse and
cell-culture claims cannot be tested using these RNA-seq objects.

## Analysis comparisons

1. **Within-study method reproduction.** Use source-study counts and deposited
   annotations where available. Reproduce the paper's population, contrast,
   method and thresholds. Then repeat on the agent's matching annotations.
   Label differences are a separate sensitivity analysis.
2. **Within-study statistical robustness.** Use donors as biological replicates.
   Compare paper-method estimates with donor-aware estimates and leave-one-donor-out
   sensitivity. Cell resampling does not establish independent replication.
3. **Across-study replication.** Estimate the same eligible contrast in each
   study. Keep the source study separate from independent replication studies.
   Report effect sizes, uncertainty, direction and significance. Combine estimates
   only where the populations and contrasts match; larger pooled cell counts
   alone do not establish replication. Check donor/cohort overlap first.
4. **Metadata sensitivity.** Compare unadjusted and adjusted fits on the same
   complete-case donors, then separately quantify losses from missing metadata.
   Report effect changes, sign changes and claim verdict changes. Do not select
   the model that best reproduces a claim.
5. **Expression variance.** Assess expression variation within cell types using
   donor/sample pseudobulk and unintegrated expression PCs. Separate marginal
   association from conditional contribution. Confounded covariates may not
   have identifiable independent effects. Report model rank and residual degrees
   of freedom. Repeated regions or libraries require donor blocking.

## Covariates to verify

| Variable | Role | Handling |
|---|---|---|
| Study and donor | Replication and dependence | Namespace donor IDs by study; audit repeated cohorts |
| Cell type and subtype | Analysis population | Explicit mapping; unmatched labels remain untestable |
| Diagnosis, pathology, Braak and AT score | Contrast | Preserve distinctions; no automatic pooled AD definition |
| Brain region | Biological context | Region-specific claims and stratified comparisons |
| Age and sex | Biological covariates | Check overlap and estimability before adjustment |
| APOE and TREM2 genotype | Effect modifiers and covariates | Use only verified genotype fields; no expression proxies |
| PMI and RIN | Tissue quality | Audit missingness and donor/block granularity |
| Chemistry, batch and sorting fraction | Technical covariates | Check confounding and repeated libraries |
| Library size, detected genes, cell counts | Measurement and precision | Distinguish normalization/offsets from biological covariates |

GSE263468 has multiple regions, chemistries and sorting fractions per donor.
Its published low-pathology group includes PART and low AD neuropathologic
change; it must not be replaced by a simple Braak cutoff. GSE243292 has only
two A−T− donors and all 15 donors are male. Full multivariable models may be
unsupported. DS-AD, early-onset AD, pathological ageing and DLB must remain
distinct unless a specific contrast justifies combining them.

## Execution and output contract

Use a new run directory under `results/biology_reproducibility/`, with a unique
timestamp. Preserve all existing inputs and outputs. Run data inspection and
analysis through SLURM on compute nodes. Record commands, parameters, package
versions, input paths and file sizes/timestamps, failures and deviations.

The first job runs `inspect_h5ad.py` to export the exact metadata schema and
candidate matrix information. It does not choose a count matrix or declare
sampled integer values proof of raw counts. Review provenance before aggregation.

Planned outputs are claim and label mappings, donor/sample inclusion tables,
metadata coverage, design diagnostics, full expression result tables, per-claim
verdicts, covariate sensitivity tables, variance summaries and scientific figures.
Use explicit `untestable` reasons for absent labels, missing contrasts or
insufficient independent donors. An unsupported test is not a negative result.

## Upstream script review

- Nguyen's script tests cell-level Wilcoxon results. Its integer-count check only
  checks one maximum and is insufficient. Validate the actual count source.
- Nguyen's automatic state assignment excludes CD163 from the naming signature,
  but CD163 can still enter clustering features. Any new clustering must also
  exclude the tested gene, and proposed states need review before a claim verdict.
- Dharshini's primary verdict can be positive without its high-confidence
  consensus criterion. Report primary and consensus verdicts separately.
- Dharshini's existing pseudobulk path uses condition only. It does not provide
  the requested covariate sensitivity analysis.
- The original scripts are method reconstructions by the challenge team, not
  verified copies of the authors' code. Preserve that distinction in reports.
