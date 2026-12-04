#!/usr/bin/env bash
# Checks with the other teams' curated labels (fable5.1 fab_fine; clawbio cla_fine), paired analysis only.
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/positive/scripts/common_env.sh
cd $OUT
hostname; date -u +%FT%TZ
for src in fab cla; do
  D=tables/$src
  mkdir -p $D
  $PY -u scripts/01_counts.py --cells $HARVEST/cells.tsv.gz --source $src --out $D/counts.tsv.gz --qc-out $D/qc_accounting.tsv
  for qc in g300 g500; do
    $PY -u scripts/02_paired.py --counts $D/counts.tsv.gz --qc $qc --outdir $D/$qc/paired
  done
done
date -u +%FT%TZ; echo STEP_DONE
