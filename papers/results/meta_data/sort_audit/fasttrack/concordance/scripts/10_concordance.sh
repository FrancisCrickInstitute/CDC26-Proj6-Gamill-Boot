#!/usr/bin/env bash
# STEP 10 - the real run: cell mapping first, then trajectories and every statistic computed from it.
# usage: 10_concordance.sh <run-tag> <workers> [f1|a13] [old run tag to diff against]
# inputs:  harvest/cells.tsv.gz (needs harvest/READY); mmc_gse263468/labels.tsv.gz (used only with its READY);
#          with a13: code/decisions/ (A13's label_to_class tables and author_labels.tsv)
# outputs: runs/real_<tag>/ (mapping, README, trajectories/, statistics, per_study/, sensitivity, report_auto.md,
#          tidy/, diff/); the mapping, README, tidy tables and diff tables copied to $OUT/
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/concordance/code/scripts/common_env.sh
TAG=${1:?run tag}; WORKERS=${2:-8}; CLASSES=${3:-f1}; OLD=${4:-}
RUN=$OUT/runs/real_$TAG
step_start "10 concordance ($TAG, $WORKERS workers, classes $CLASSES)"
[ -f "$HARVEST/READY" ] || { echo "STOP: $HARVEST/READY does not exist"; exit 5; }
[ ! -e "$RUN" ] || { echo "STOP: $RUN exists already; use a new tag"; exit 6; }
mkdir -p "$RUN"
cd "$CODE"
sha256sum *.py > "$RUN/code_sha256.txt"
[ "$CLASSES" = a13 ] && find decisions -name '*.tsv' -exec sha256sum {} + > "$RUN/decisions_sha256.txt"
md5sum "$HARVEST/cells.tsv.gz" > "$RUN/inputs_md5.txt"
cp ANALYSIS_PLAN.md "$RUN/"
ls -la "$HARVEST/READY" "$HARVEST/cells.tsv.gz" "$F2DIR/READY" "$F2DIR/labels.tsv.gz" > "$RUN/inputs_listing.txt" 2>&1 || true
CL=(--classes "$CLASSES")
[ "$CLASSES" = a13 ] && CL+=(--decisions "$CODE/decisions")
echo "=== 1 cell mapping"; date -u +%T
"$PY" -u f4_cell_mapping.py --cells "$HARVEST/cells.tsv.gz" --f2-dir "$F2DIR" --out "$RUN" "${CL[@]}" > "$RUN/mapping.log"
tail -3 "$RUN/mapping.log"
echo "=== 2 trajectories"; date -u +%T
"$PY" -u f4_trajectories.py --mapping "$RUN/cell_mapping.tsv.gz" --out "$RUN/trajectories"
echo "=== 3 statistics"; date -u +%T
"$PY" -u f4_concordance.py --mapping "$RUN/cell_mapping.tsv.gz" --out "$RUN" --workers "$WORKERS" > "$RUN/concordance.log"
tail -3 "$RUN/concordance.log"
echo "=== 4 sensitivity: Azimuth unplaced cells keep Azimuth's class"; date -u +%T
"$PY" -u f4_concordance.py --mapping "$RUN/cell_mapping.tsv.gz" --out "$RUN/sensitivity_az_unplaced_kept" \
  --workers "$WORKERS" --az-unplaced keep > "$RUN/sensitivity.log"
echo "=== 5 tidy tables"; date -u +%T
"$PY" -u f4_tidy.py --run "$RUN" --out "$RUN/tidy"
if [ -n "$OLD" ]; then
  echo "=== 6 difference from run $OLD"; date -u +%T
  "$PY" -u f4_diff.py --old "$OUT/runs/real_$OLD" --new "$RUN" --out "$RUN/diff"
fi
echo "=== 7 report tables"; date -u +%T
"$PY" -u f4_report.py --tables "$RUN" --out "$RUN/report_auto.md" || echo "report generation failed (tables are complete)"
cp "$RUN/cell_mapping.tsv.gz" "$RUN/cell_mapping_README.md" "$RUN"/tidy/*.tsv "$OUT/"
[ -n "$OLD" ] && cp "$RUN"/diff/*.tsv "$OUT/"
step_done
