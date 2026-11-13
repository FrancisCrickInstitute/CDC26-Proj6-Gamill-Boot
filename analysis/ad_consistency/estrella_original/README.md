# Estrella original-data analysis

The original deposited `GSE327289_Vascular_Cells.rds` was analysed directly.
The AD/control capillary selection contains 5,723 cells from 16 AD and 7 control
donors. Source and code hashes are recorded in `results/VERIFIED_OUTPUTS.json`.

## Exact-method audit

The author script `Endothelial_Cells_FindMarkers.R`, lines 68–80, uses Seurat
MAST with `latent.vars = c("Donor")` for each diagnosis versus CTRL. With one
diagnosis per donor, a fixed-donor model cannot separately identify diagnosis.
On the actual original-data design, `~ group + Donor` has 24 columns but rank 23;
`~ Donor` also has rank 23. Adding diagnosis provides no independent design column.
This is recorded in `results/design_audit.json`, rather than inferred only from
a description. The 14 exact-method claim verdicts are therefore `untestable`.
No valid exact-method P values are invented or taken from a rank-deficient fit.

## Separately labelled donor-level adaptation

Raw counts were summed per donor, with at least 20 cells per donor. TMM and
robust limma-voom were applied to all expressed genes, as in the integrated
analysis. All 14 estimated effects match the published positive direction, but
none passes full-gene BH FDR < 0.05. These are adaptation results, not exact MAST
reproduction. Original and retained-cell estimates are similar; the comparison
is saved in `results/original_vs_integrated.csv`.

[Claim estimates](results/claim_effects.csv) ·
[Full DE table](results/donor_DE.csv.gz) ·
[Exact-method verdicts](results/paper_method_verdicts.csv)

## Provenance and reproduction

The final run is NEMO job 63973167, with frozen files in the production run's
`estrella_original_code_v2` and `estrella_original_audit_v2`. The first attempt
stopped while serializing metadata tables, before any statistical fit. That
attempt is preserved remotely. The corrected run completed and all downloaded
outputs passed checksum verification. Local scripts match the frozen worker.

`run.py` takes the production root, verifies the original RDS remains unchanged,
and calls `analyse.R`. Frozen code also includes `../fit.R` and `../claims.csv`.
Execute on a compute node with the recorded R environment, using a fresh output
directory. The exact donor confounding audit and donor adaptation are separate
outputs. No input diagnosis, annotation or result was changed to obtain a pass.
