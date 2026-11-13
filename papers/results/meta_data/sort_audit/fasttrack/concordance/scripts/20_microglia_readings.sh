#!/usr/bin/env bash
# STEP 20 - microglia per GSE263468 fraction under three readings of the SEA-AD labels (for F5's positive control).
# usage: 20_microglia_readings.sh <run-tag>   input: runs/real_<tag>/cell_mapping.tsv.gz   output: runs/real_<tag>/microglia_readings.tsv
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/concordance/code/scripts/common_env.sh
TAG=${1:?run tag}; RUN=$OUT/runs/real_$TAG
step_start "20 microglia readings ($TAG)"
cd "$CODE"
"$PY" -u f4_microglia_readings.py --mapping "$RUN/cell_mapping.tsv.gz" --out "$RUN/microglia_readings.tsv"
cp "$RUN/microglia_readings.tsv" "$OUT/"
step_done
