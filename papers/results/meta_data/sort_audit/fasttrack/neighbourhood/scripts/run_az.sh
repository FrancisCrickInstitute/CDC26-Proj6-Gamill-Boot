#!/usr/bin/env bash
# Runs INSIDE the container with the Azimuth run's read-only Python (pandas, h5py, scipy): bash scripts/run_az.sh <script> [args]
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/neighbourhood/scripts/common_env.sh
PY=$RES/azimuth_panhuman/env/venv/bin/python
hostname; date -u +%FT%TZ; echo "threads=$NT python=$PY"
cd $OUT
$PY -u "$@"
date -u +%FT%TZ; echo STEP_DONE
