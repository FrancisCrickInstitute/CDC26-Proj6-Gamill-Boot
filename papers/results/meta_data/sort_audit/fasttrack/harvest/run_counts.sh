#!/usr/bin/env bash
# INSIDE the container: bash scripts/run_counts.sh GSE... [GSE...]  (one 02_counts.py run per study, in order)
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/harvest/scripts/common_env.sh
hostname; date -u +%FT%TZ; echo "job=${SLURM_JOB_ID:-none}"
cd $OUT
for s in "$@"; do
  $PY -u scripts/02_counts.py --study "$s" --prep-dir "$PREP" --out-dir "$OUT/counts"
done
date -u +%FT%TZ; echo STEP_DONE
