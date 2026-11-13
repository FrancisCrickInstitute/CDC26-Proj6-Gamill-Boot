#!/usr/bin/env bash
# Second pass: F2's per-cell MapMyCells labels on every GSE263468 nucleus (paired analysis only).
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/positive/scripts/common_env.sh
cd $OUT
hostname; date -u +%FT%TZ
D=tables/f2
mkdir -p $D
$PY -u scripts/01_counts.py --cells $HARVEST/cells.tsv.gz --source f2 --f2-labels $MMC/labels.tsv.gz --out $D/counts.tsv.gz --qc-out $D/qc_accounting.tsv
for qc in g300 g500 g300_p50; do
  $PY -u scripts/02_paired.py --counts $D/counts.tsv.gz --qc $qc --outdir $D/$qc/paired
done
date -u +%FT%TZ; echo STEP_DONE
