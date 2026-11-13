#!/usr/bin/env bash
# Generic step runner executed INSIDE the container: bash scripts/run_step.sh <python script> [args]
# Set B1_USE_AZPY=1 to force the Azimuth venv (used before B1's own venv exists).
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_structure/scripts/common_env.sh
if [[ ${B1_USE_AZPY:-0} == 1 ]]; then PY=$AZPY; fi
hostname; date -u +%FT%TZ; echo "threads=$OMP_NUM_THREADS job=${SLURM_JOB_ID:-none} py=$PY"
cd $OUT
$PY -u "$@"
date -u +%FT%TZ; echo STEP_DONE
