# Completed joint analyses across the approved studies

The missing expanded joint analyses are now complete. All use the same approved
final `TIER1_TIER2_nobig` raw counts, donor/pool replication and study-region
adjustment. The original AD/control analysis remains available and unchanged.

## Main result

NFKBIA in broad endothelial cells is the one claim passing full-gene FDR < 0.05
in the broad AD-related joint model: log2 fold change +0.704, 95% interval
[+0.347, +1.062], nominal P = 0.000220, FDR = 0.0140, five contributing studies.
The broad case group includes AD, EOAD, DSAD and preclinical AD neuropathology.
This is a broader association, not an estimate restricted to clinical AD.

NFKBIA is also supported in the separately evaluated EOAD/preclinical and
DSAD/preclinical scenarios. Its direction remains positive in each leave-one-
study-out fit, but removing Estrella changes FDR to 0.547. The association is
therefore sensitive to study composition; it is not independent replication.
The age/sex complete-case sensitivity uses only two studies and gives FDR 0.0344.
Its log2 effect is +0.770 versus +0.738 in the same donors without age/sex adjustment.
This does not resolve missing covariates in the other studies.

| Joint scenario | Estimated claims | Nominal P < 0.05 | Full-gene FDR < 0.05 |
|---|---:|---:|---:|
| Original AD/control | 26 | 17 | 0 |
| AD + EOAD | 26 | 17 | 0 |
| AD + EOAD + preclinical | 26 | 17 | 1 |
| AD + DSAD + preclinical | 26 | 18 | 1 |
| AD + EOAD + DSAD + preclinical | 26 | 18 | 1 |

Each scenario has 12 claims with multiple-study coverage and 14 exact Capillary
EC claims with Estrella-only coverage. The latter estimates do not change.
Separate random-effects meta-analyses remain in `../expanded`: up to 11 claims
are estimable, and none passes panel FDR. A joint-model association and a
meta-analysis test answer different questions and need not agree.

These are exploratory sensitivity scenarios. FDR is across expressed genes
within each model, not across the collection of scenarios. No causal or
independent-replication claim is made from the newly significant association.

[Joint comparison plot](results/completed_joint_comparison.pdf) ·
[All scenario estimates](results/scenario_comparison.csv) ·
[Study sensitivity](results/study_sensitivity.csv) ·
[Age/sex sensitivity](results/age_sex_sensitivity.csv)

## Methods and checks

Preparation joins the verified primary and additional-study donor count sums.
The original Farrell/Rodriguez profiles are replaced by the expanded profiles;
control profiles are not duplicated. Source hashes and every count/metadata
input hash are verified. Gene IDs and measurement masks must match exactly.
Donor-region-cell-type keys must be unique.

Models retain the existing minimum 20 cells/profile, six profiles/model, two
profiles per diagnosis group and three residual degrees of freedom. Only
study-region strata with both case and control contribute. Raw gene counts
are TMM-normalized and tested with robust limma-voom across measured expressed
genes. All AD-related diagnoses are explicit in each scenario receipt.

The all-AD-related model counts each Farrell donor once, pooling its EOAD and
DSAD cases for this explicitly broad association. Separate meta-analysis
sensitivities never count the correlated EOAD/control and DSAD/control estimates
as independent studies. The age/sex analyses have matched baseline effects;
missing covariates never silently change the primary model.

Unadjusted pooled models remain excluded as requested. No clustering,
reintegration or gene-set scoring was launched. Missing author labels, absent
cell types and insufficient donors remain documented limitations, not failed
claims or invented annotations.

## Reproduction

Remote files are under the production run's `ad_complete_v1`: `code`,
`ad_inputs` and `results/<scenario>`. `prepare.py` takes the production root;
`run.py` takes `ad_complete_v1` and one scenario key. Run only on compute nodes
with the recorded R environment. Both preparation and result directories must
be fresh. Submission receipts are in `../../claims_production/run_state.json`.

`fetch.py` downloads verified summaries and primary/age-sex full DE tables;
`report.py` generates the local tables and figure. The four workers completed 84 fits: 28 primary/age-sex models and 56
leave-one-study-out models. Eight remaining model slots have explicit missing-
covariate or absent-contrast statuses. Primary/age-sex full-gene tables are saved locally. Full leave-one-
study-out DE tables and donor inclusion metadata remain on NEMO. All downloaded
outputs and frozen scripts were verified against worker receipts.
