#!/usr/bin/env bash
# STEP 05 - format and timing check on F1's draft table before harvest/READY exists. Not a result:
# its numbers are not reported. It shows whether the code reads the real table and how long it takes.
# usage: 05_dryrun_draft.sh <run-tag> <workers> <draft cells.tsv.gz>
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/concordance/code/scripts/common_env.sh
TAG=${1:?run tag}; WORKERS=${2:-8}; CELLS=${3:?draft table}
RUN=$OUT/runs/dryrun_$TAG
step_start "05 dry run on a draft table ($TAG, $WORKERS workers)"
[ ! -e "$RUN" ] || { echo "STOP: $RUN exists already"; exit 6; }
mkdir -p "$RUN"
cd "$CODE"
sha256sum *.py > "$RUN/code_sha256.txt"
F2=()
if [ -s "$F2DIR/labels.tsv.gz" ]; then F2=(--f2-labels "$F2DIR/labels.tsv.gz"); fi
/usr/bin/time -v "$PY" -u f4_concordance.py --cells "$CELLS" ${F2[@]+"${F2[@]}"} --out "$RUN" --workers "$WORKERS" \
  2> "$RUN/time.txt" || { tail -30 "$RUN/time.txt"; exit 1; }
grep -E "Elapsed|Maximum resident" "$RUN/time.txt"
"$PY" -u f4_report.py --tables "$RUN" --out "$RUN/report_auto.md"
step_done
