#!/usr/bin/env bash
# Generic step runner executed INSIDE the container.
#   bash scripts/run_step.sh py <python script> [args]
#   bash scripts/run_step.sh R  <R script> [args]
#   bash scripts/run_step.sh py2 <python script> [args]   (B3's own env/py, for the figures)
#   bash scripts/run_step.sh sh <shell script>
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_composition/scripts/common_env.sh
hostname; date -u +%FT%TZ; echo "threads=$OMP_NUM_THREADS job=${SLURM_JOB_ID:-none}"
cd $OUT
lang=$1; shift
if [[ $lang == py ]]; then $PY -u "$@"; elif [[ $lang == py2 ]]; then $OUT/env/py/bin/python -u "$@"; elif [[ $lang == sh ]]; then bash "$@"; else Rscript "$@"; fi
date -u +%FT%TZ; echo STEP_DONE
