#!/usr/bin/env bash
# Inside the container: tidy extracts. Usage: bash scripts/run_tidy.sh <labels dir> <status dir or -> <out dir>
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/negative/scripts/common_env.sh
cd $OUT
ST=""; [ "$2" != "-" ] && ST="--status $2"
$PY -u scripts/f3_tidy.py --labels "$1" $ST --outdir "$3"
echo STEP_DONE
