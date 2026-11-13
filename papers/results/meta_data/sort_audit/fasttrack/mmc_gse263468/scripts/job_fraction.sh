#!/usr/bin/env bash
# F2 job: label every nucleus of one GSE263468 sort fraction with MapMyCells.
# Usage (inside the container): job_fraction.sh <neun_sorted|unsorted> <n_processors>
set -euo pipefail
source "$(dirname "$(readlink -f "$0")")/common_env.sh"
FRACTION=$1
NPROC=$2
echo "host=$(hostname) start=$(date -u +%FT%TZ) fraction=$FRACTION nproc=$NPROC"
cd "$OUT"
T0=$(date +%s)
"$PY" -u "$SCRIPTS/01_make_query.py" --prepared "$PREPARED" --fraction "$FRACTION" \
  --out "$OUT/query/query_${FRACTION}.h5ad"
T1=$(date +%s)
echo "query written in $((T1 - T0)) s"
bash "$SCRIPTS/02_run_mmc.sh" "$OUT/query/query_${FRACTION}.h5ad" "$OUT/runs/${FRACTION}" "$NPROC" 0
T2=$(date +%s)
echo "mapper finished in $((T2 - T1)) s; job total $((T2 - T0)) s; end=$(date -u +%FT%TZ)"
echo STEP_DONE
