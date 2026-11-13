#!/usr/bin/env bash
# STEP 10 - the real concordance run on F1's harvested table (and F2's labels when they exist).
# usage: 10_concordance.sh <run-tag> <workers>
# inputs:  harvest/cells.tsv.gz (needs harvest/READY), mmc_gse263468/labels.tsv.gz (optional)
# outputs: runs/real_<tag>/ (tables, per_study/, per_cell_calls.tsv.gz, run_info.json, report_auto.md)
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/concordance/code/scripts/common_env.sh
TAG=${1:?run tag}; WORKERS=${2:-8}
RUN=$OUT/runs/real_$TAG
step_start "10 concordance ($TAG, $WORKERS workers)"
[ -f "$HARVEST/READY" ] || { echo "STOP: $HARVEST/READY does not exist"; exit 5; }
[ ! -e "$RUN" ] || { echo "STOP: $RUN exists already; use a new tag"; exit 6; }
mkdir -p "$RUN"
cd "$CODE"
sha256sum *.py > "$RUN/code_sha256.txt"
cp ANALYSIS_PLAN.md "$RUN/"
ls -la "$HARVEST" "$F2DIR" > "$RUN/inputs_listing.txt" 2>&1 || true
F2=()
if [ -s "$F2DIR/labels.tsv.gz" ]; then F2=(--f2-labels "$F2DIR/labels.tsv.gz"); echo "F2 labels found"; else echo "F2 labels not there yet: run without them"; fi
"$PY" -u f4_concordance.py --cells "$HARVEST/cells.tsv.gz" ${F2[@]+"${F2[@]}"} --out "$RUN" --workers "$WORKERS"
"$PY" -u f4_report.py --tables "$RUN" --out "$RUN/report_auto.md"
step_done
