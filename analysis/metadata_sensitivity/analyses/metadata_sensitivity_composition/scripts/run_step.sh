#!/usr/bin/env bash
# Generic step runner executed INSIDE the container.
#   bash scripts/run_step.sh py <python script> [args]
#   bash scripts/run_step.sh R  <R script> [args]
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_composition/scripts/common_env.sh
hostname; date -u +%FT%TZ; echo "threads=$OMP_NUM_THREADS job=${SLURM_JOB_ID:-none}"
cd $OUT
lang=$1; shift
if [[ $lang == py ]]; then $PY -u "$@"; else Rscript "$@"; fi
date -u +%FT%TZ; echo STEP_DONE
