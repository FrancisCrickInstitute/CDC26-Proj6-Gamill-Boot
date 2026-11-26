# Joint AD model without study adjustment

This is a matched sensitivity analysis of the joint final-dataset model. It uses
exactly the same donor/pool profiles and expressed genes as the primary joint
model for each cell type. TMM normalization is identical. Voom weights and limma
inference are re-estimated for each design:

- Adjusted: `~ stratum + group`, where stratum is study and brain region.
- Unadjusted: `~ group`.

Neither model includes age/sex in this comparison. Counts are summed within
biological donor/pool profiles; cells are not independent replicates. The input
is the approved final `TIER1_TIER2_nobig` dataset, restricted to AD/Control.

Study-region strata without both diagnoses remain excluded, as in the primary
joint model. This keeps population selection fixed. Expression filtering uses
the primary model's frozen gene set so FDR covers the same genes in both models.
The adjusted rerun must match the saved primary log fold changes and FDR values
to within 1e-8; otherwise the script stops.

The unadjusted AD effect can reflect both disease and study composition. It is
a sensitivity result, not stronger evidence of cross-study replication. The
14 Capillary EC claims use only one study, so removing the study term does not
change their results.

[Comparison plot](results/no_study/ad_with_without_study.pdf) ·
[Paired results](results/no_study/comparison.csv) ·
[Matched rerun checks](results/no_study/matched_checks.csv)

## Reproduction

NEMO job 63972760 used the previous production run's `ad_v2/no_study_code` and
`ad_v2/no_study_results`. Frozen code contains `no_study.R`, `run_no_study.py`
and `../claims.csv`. For a fresh output location, run
`python run_no_study.py <ad-root> <code-directory>` on a compute node with the
previously recorded R environment. The root must contain `ad_inputs` and the
verified `joint_results`, and must not already contain `no_study_results`.
The wrapper verifies input and prior-output hashes before fitting.

Full DE tables and runtime information remain on NEMO. Downloaded summaries
are verified against `results/no_study/VERIFIED_OUTPUTS.json`. Run
`python plot_no_study.py` locally to regenerate the comparison table and plot.
