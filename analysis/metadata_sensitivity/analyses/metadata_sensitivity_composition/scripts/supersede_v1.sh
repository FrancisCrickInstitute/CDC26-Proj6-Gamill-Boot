#!/usr/bin/env bash
# Move the outputs superseded by the review corrections into superseded/ (no-clobber; nothing is deleted).
# Run from the analysis folder (locally or on NEMO).
set -euo pipefail
mkdir -p superseded/tables superseded/figures superseded/work
for f in limma_results.tsv limma_fits.tsv effects.tsv calibration.tsv flag_design.tsv verdicts.tsv verdicts_consensus.tsv \
         headline_exc.md headline_all.md labelling_comparison.tsv labelling_summary.tsv sort_contrast.tsv meta_analysis.tsv \
         global_checks.tsv units_per_analysis.tsv; do
  [[ -e tables/$f ]] && mv -n tables/$f superseded/tables/$f
done
for f in figures/fig*.png; do [[ -e $f ]] && mv -n $f superseded/figures/; done
[[ -e work/units.tsv.gz ]] && mv -n work/units.tsv.gz superseded/work/units_v1_flags1205.tsv.gz
[[ -e report.md ]] && cp -p report.md superseded/report_v1.md
[[ -e methods.md ]] && cp -p methods.md superseded/methods_v1.md
ls superseded superseded/*
