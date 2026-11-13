#!/usr/bin/env bash
# F2 job: join-key check against our Azimuth table (cell_id column only) and marker comparison with the
# custom team's GSE263468 MapMyCells run.
set -euo pipefail
source "$(dirname "$(readlink -f "$0")")/common_env.sh"
echo "host=$(hostname) start=$(date -u +%FT%TZ)"
cd "$OUT"
"$PY" -u "$SCRIPTS/05_crosscheck.py" --labels "$OUT/labels.tsv.gz" \
  --azimuth "$PROJ/results/azimuth_panhuman/GSE263468/GSE263468_panhuman_azimuth_labels.csv.gz" \
  --ours "$OUT/runs/neun_sorted" \
  --team-run "$PROJ/results/skills_custom/TIER1n2/tables/07_annotate/mapmycells_per_study/GSE263468" \
  --out "$OUT/qc/crosscheck.json"
echo "end=$(date -u +%FT%TZ)"
echo STEP_DONE
