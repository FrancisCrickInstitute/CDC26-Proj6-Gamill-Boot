#!/usr/bin/env bash
# Runs INSIDE the container: bash scripts/r_step.sh <R script> [args]. Uses the container's own R library only.
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/positive/scripts/common_env.sh
hostname; date -u +%FT%TZ; echo "threads=$OMP_NUM_THREADS"
cd $OUT
Rscript "$@"
date -u +%FT%TZ; echo STEP_DONE
