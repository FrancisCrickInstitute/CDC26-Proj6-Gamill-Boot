#!/usr/bin/env bash
# STEP 10 - the real run: cell mapping first, then trajectories and every statistic computed from it.
# usage: 10_concordance.sh <run-tag> <workers>
# inputs:  harvest/cells.tsv.gz (needs harvest/READY); mmc_gse263468/labels.tsv.gz (used only with its READY)
# outputs: runs/real_<tag>/cell_mapping.tsv.gz, cell_mapping_README.md, trajectories/, the statistics tables,
#          per_study/, sensitivity_az_unplaced_kept/, report_auto.md; the mapping and README copied to $OUT/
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
ls -la "$HARVEST/READY" "$HARVEST/cells.tsv.gz" "$F2DIR/READY" "$F2DIR/labels.tsv.gz" > "$RUN/inputs_listing.txt" 2>&1 || true
echo "=== 1 cell mapping"; date -u +%T
"$PY" -u f4_cell_mapping.py --cells "$HARVEST/cells.tsv.gz" --f2-dir "$F2DIR" --out "$RUN"
echo "=== 2 trajectories"; date -u +%T
"$PY" -u f4_trajectories.py --mapping "$RUN/cell_mapping.tsv.gz" --out "$RUN/trajectories"
echo "=== 3 statistics"; date -u +%T
"$PY" -u f4_concordance.py --mapping "$RUN/cell_mapping.tsv.gz" --out "$RUN" --workers "$WORKERS" > "$RUN/concordance.log"
tail -3 "$RUN/concordance.log"
echo "=== 4 sensitivity: Azimuth unplaced cells keep Azimuth's class"; date -u +%T
"$PY" -u f4_concordance.py --mapping "$RUN/cell_mapping.tsv.gz" --out "$RUN/sensitivity_az_unplaced_kept" \
  --workers "$WORKERS" --az-unplaced keep > "$RUN/sensitivity.log"
echo "=== 5 report tables"; date -u +%T
"$PY" -u f4_report.py --tables "$RUN" --out "$RUN/report_auto.md" || echo "report generation failed (tables are complete)"
cp "$RUN/cell_mapping.tsv.gz" "$RUN/cell_mapping_README.md" "$OUT/"
step_done
