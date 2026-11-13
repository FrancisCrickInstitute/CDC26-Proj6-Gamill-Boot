#!/usr/bin/env bash
# First pass: the custom team's per-cell MapMyCells labels. Runs INSIDE the container (submit.sh -> run_bash).
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/positive/scripts/common_env.sh
cd $OUT
hostname; date -u +%FT%TZ
D=tables/cus
mkdir -p $D
$PY -u scripts/01_counts.py --cells $HARVEST/cells.tsv.gz --source cus --out $D/counts.tsv.gz --qc-out $D/qc_accounting.tsv
for qc in g300 g500 g300_p50; do
  $PY -u scripts/02_paired.py --counts $D/counts.tsv.gz --qc $qc --outdir $D/$qc/paired
  if [[ -e $D/$qc/paired/STOPPED_POSITIVE_CONTROL_FAILED ]]; then echo "positive control failed at $qc"; continue; fi
  $PY -u scripts/03_pool.py --counts $D/counts.tsv.gz --qc $qc --paired-dir $D/$qc/paired --outdir $D/$qc/pool
done
date -u +%FT%TZ; echo STEP_DONE
