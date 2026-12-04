#!/usr/bin/env bash
# F2 job: assemble labels.tsv.gz from both fraction runs, check it, describe the quality measures,
# and run the file-independence comparison.
# Usage (inside the container): job_assemble.sh <subset_n>
set -euo pipefail
source "$(dirname "$(readlink -f "$0")")/common_env.sh"
N=${1:-5000}
echo "host=$(hostname) start=$(date -u +%FT%TZ)"
cd "$OUT"
"$PY" -u "$SCRIPTS/03_assemble.py" \
  --run "$OUT/runs/neun_sorted" "$OUT/query/query_neun_sorted.cells.txt.gz" \
  --run "$OUT/runs/unsorted" "$OUT/query/query_unsorted.cells.txt.gz" \
  --prepared "$PREPARED" --taxonomy "$OUT/precheck/taxonomy_sea_ad_mtg.tsv" \
  --broad-map "$SCRIPTS/supertype_to_broad.tsv" --outdir "$OUT"
"$PY" -u "$SCRIPTS/04_independence.py" \
  --full "$OUT/runs/neun_sorted" --subset0 "$OUT/runs/subset_n${N}_seed0" \
  --subset1 "$OUT/runs/subset_n${N}_seed1" --subset0-repeat "$OUT/runs/subset_n${N}_seed0_repeat" \
  --other-runs "$OUT/runs/unsorted" --outdir "$OUT/independence"
echo "end=$(date -u +%FT%TZ)"
echo STEP_DONE
