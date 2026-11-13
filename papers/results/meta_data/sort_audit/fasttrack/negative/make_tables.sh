#!/usr/bin/env bash
# Runs inside the container: markdown tables from F3's outputs. Usage: bash scripts/make_tables.sh <labels dir> <status dir or -> <out md>
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/negative/scripts/common_env.sh
cd $OUT
ST=""; [ "$2" != "-" ] && ST="--status-dir $2"
$PY -u scripts/f3_tables.py --outdir "$1" $ST --sim out/sim/interval_coverage.tsv > "$3"
echo STEP_DONE
