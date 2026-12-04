#!/usr/bin/env bash
# F2 job: the file-independence check. A random subset of NeuN-sorted nuclei is labelled on its own,
# three times: seed 0 (the full runs' seed; compared with the full run), seed 1 (the noise floor of the
# bootstrap on an unchanged file), and seed 0 again (determinism).
# Usage (inside the container): job_subset.sh <n_cells> <subset_seed> <n_processors>
set -euo pipefail
source "$(dirname "$(readlink -f "$0")")/common_env.sh"
N=$1
SUBSEED=$2
NPROC=$3
Q="$OUT/query/query_subset_neun_sorted_n${N}.h5ad"
echo "host=$(hostname) start=$(date -u +%FT%TZ) n=$N subset_seed=$SUBSEED nproc=$NPROC"
cd "$OUT"
"$PY" -u "$SCRIPTS/01_make_query.py" --prepared "$PREPARED" --fraction neun_sorted \
  --subset-n "$N" --subset-seed "$SUBSEED" --out "$Q"
bash "$SCRIPTS/02_run_mmc.sh" "$Q" "$OUT/runs/subset_n${N}_seed0" "$NPROC" 0
bash "$SCRIPTS/02_run_mmc.sh" "$Q" "$OUT/runs/subset_n${N}_seed1" "$NPROC" 1
bash "$SCRIPTS/02_run_mmc.sh" "$Q" "$OUT/runs/subset_n${N}_seed0_repeat" "$NPROC" 0
echo "end=$(date -u +%FT%TZ)"
echo STEP_DONE
