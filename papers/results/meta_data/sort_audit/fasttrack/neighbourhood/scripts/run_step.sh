#!/usr/bin/env bash
# Runs INSIDE the container with F8's own venv: bash scripts/run_step.sh <python script> [args]
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/neighbourhood/scripts/common_env.sh
hostname; date -u +%FT%TZ; echo "threads=$NT python=$PY"
cd $OUT
$PY -u "$@"
date -u +%FT%TZ; echo STEP_DONE
