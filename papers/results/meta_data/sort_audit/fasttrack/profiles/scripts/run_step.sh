#!/usr/bin/env bash
# Generic F6 step runner, executed INSIDE the container: bash scripts/run_step.sh <script.py> [args]
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/profiles/scripts/common_env.sh
hostname; date -u +%FT%TZ; echo "threads=$OMP_NUM_THREADS job=${SLURM_JOB_ID:-none}"
cd $OUT
$PY -u "$@"
date -u +%FT%TZ; echo STEP_DONE
