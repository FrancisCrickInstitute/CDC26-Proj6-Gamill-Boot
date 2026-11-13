#!/usr/bin/env bash
# Generic step runner executed INSIDE the container: bash scripts/run_step.sh <script.py|script.R> [args]
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_de/scripts/common_env.sh
hostname; date -u +%FT%TZ; echo "threads=$OMP_NUM_THREADS job=${SLURM_JOB_ID:-none}"
cd $OUT
case "$1" in
  *.py) $PY -u "$@" ;;
  *.R)  export NCORES=$OMP_NUM_THREADS; OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 Rscript "$@" ;;
  *.sh) bash "$@" ;;
  *) echo "unknown step type: $1"; exit 2 ;;
esac
date -u +%FT%TZ; echo STEP_DONE
