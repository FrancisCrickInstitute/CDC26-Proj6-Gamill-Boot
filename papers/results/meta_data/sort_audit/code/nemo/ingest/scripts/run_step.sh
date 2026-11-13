#!/usr/bin/env bash
# Generic step runner executed INSIDE the container:
#   bash scripts/run_step.sh <script.py|script.R|script.sh> [args]
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/ingest/scripts/common_env.sh
mkdir -p "$SCRATCH"
trap 'rm -rf "$SCRATCH"' EXIT
hostname; date -u +%FT%TZ; echo "threads=$OMP_NUM_THREADS scratch=$SCRATCH"
cd "$OUT"
script=$1; shift
case "$script" in
  *.py) "$PY" -u "$script" "$@" ;;
  *.R)  Rscript "$script" "$@" ;;
  *.sh) bash "$script" "$@" ;;
  *) echo "unknown script type: $script" >&2; exit 2 ;;
esac
date -u +%FT%TZ; echo STEP_DONE
