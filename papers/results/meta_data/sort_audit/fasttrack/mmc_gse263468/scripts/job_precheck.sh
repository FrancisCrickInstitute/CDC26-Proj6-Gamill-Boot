#!/usr/bin/env bash
# F2 job: environment, reference and gene checks before mapping (reads var and the reference only).
set -euo pipefail
source "$(dirname "$(readlink -f "$0")")/common_env.sh"
echo "host=$(hostname) start=$(date -u +%FT%TZ)"
cd "$OUT"
"$PY" -u "$SCRIPTS/00_precheck.py" --prepared "$PREPARED" --ref-stats "$REF_STATS" \
  --ref-stats-team "$REF_STATS_TEAM_RUN" --team-query "$TEAM_QUERY_GSE263468" --outdir "$OUT/precheck"
"$PY" -m cell_type_mapper.cli.map_to_on_the_fly_markers --help > "$OUT/precheck/otf_cli_help.txt" 2>&1 || true
df -h /tmp "$OUT"
echo "end=$(date -u +%FT%TZ)"
echo STEP_DONE
