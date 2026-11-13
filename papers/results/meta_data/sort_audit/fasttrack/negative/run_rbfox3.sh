#!/usr/bin/env bash
# Inside the container: statuses x RBFOX3. Usage: bash scripts/run_rbfox3.sh <per-cell status> <rbfox3 per cell> <out tsv>
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/negative/scripts/common_env.sh
cd $OUT
$PY -u scripts/f3_rbfox3.py --per-cell "$1" --rbfox3 "$2" --out "$3"
echo STEP_DONE
