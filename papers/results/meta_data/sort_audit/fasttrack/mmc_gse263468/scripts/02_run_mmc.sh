#!/usr/bin/env bash
# F2 step 2: Allen MapMyCells (cell_type_mapper, on-the-fly markers) on one query file, with the custom
# team's settings: SEA-AD MTG precomputed stats 20231120, n_per_utility 15, log2_fold_min_th 0.5,
# normalization raw, 100 bootstrap iterations at factor 0.9, rng_seed 0 (the team's seed), hierarchical.
# verbose_csv only adds the avg_correlation and aggregate_probability columns to the CSV.
#
# Usage: 02_run_mmc.sh <query.h5ad> <run_dir> <n_processors> [rng_seed]
# Writes <run_dir>/{mapping.csv,mapping.json,mapping.log,stdout.txt,stderr.txt,run_info.json,mem_samples.tsv}
set -euo pipefail
source "$(dirname "$(readlink -f "$0")")/common_env.sh"

QUERY=$1
RUN=$2
NPROC=$3
SEED=${4:-0}
mkdir -p "$RUN" "$XDG_CACHE_HOME" "$MPLCONFIGDIR" "$NUMBA_CACHE_DIR"

# cell_type_mapper copies the query and the reference into tmp_dir and removes its own copies at the end.
# Node-local /tmp when it has room (3x the query plus 2 GB), else a folder of ours.
need_kb=$(( $(du -k "$QUERY" | cut -f1) * 3 + 2000000 ))
free_kb=$(df -Pk /tmp | awk 'NR==2 {print $4}')
if [ "$free_kb" -gt "$need_kb" ]; then TMPBASE=/tmp; else TMPBASE=$OUT/tmp; mkdir -p "$TMPBASE"; fi

# memory: the job's cgroup peak when visible, and a 10 s sampler of summed RSS over this session
cg=$(awk -F: '$2 ~ /memory/ || $1 == "0" {print $3; exit}' /proc/self/cgroup || true)
cgpeak() {
  for f in /sys/fs/cgroup${cg}/memory.peak /sys/fs/cgroup/memory${cg}/memory.max_usage_in_bytes; do
    [ -r "$f" ] && { echo "$f $(cat "$f")"; return; }
  done
  echo "none"
}
SID=$(ps -o sid= -p $$ | tr -d ' ')
( while true; do
    echo -e "$(date -u +%FT%TZ)\t$(ps -o rss= -s "$SID" | awk '{s+=$1} END {print s}')"
    sleep 10
  done ) > "$RUN/mem_samples.tsv" 2>/dev/null &
SAMPLER=$!

echo "host=$(hostname) start=$(date -u +%FT%TZ) query=$QUERY run=$RUN nproc=$NPROC seed=$SEED tmp=$TMPBASE free_tmp_kb=$free_kb"
echo "cgroup_at_start=$(cgpeak)"
T0=$(date +%s)
set +e
"$PY" -m cell_type_mapper.cli.map_to_on_the_fly_markers \
  --query_path "$QUERY" \
  --extended_result_path "$RUN/mapping.json" \
  --csv_result_path "$RUN/mapping.csv" \
  --log_path "$RUN/mapping.log" \
  --precomputed_stats.path "$REF_STATS" \
  --type_assignment.normalization raw \
  --n_processors "$NPROC" \
  --type_assignment.bootstrap_iteration 100 \
  --type_assignment.bootstrap_factor 0.9 \
  --type_assignment.rng_seed "$SEED" \
  --query_markers.n_per_utility 15 \
  --reference_markers.log2_fold_min_th 0.5 \
  --verbose_csv True \
  --tmp_dir "$TMPBASE" \
  > "$RUN/stdout.txt" 2> "$RUN/stderr.txt"
RC=$?
set -e
T1=$(date +%s)
kill "$SAMPLER" 2>/dev/null || true
PEAK_CG=$(cgpeak)
PEAK_PS_KB=$(awk -F'\t' '$2 > m {m = $2} END {print m + 0}' "$RUN/mem_samples.tsv")
cat > "$RUN/run_info.json" <<EOF
{"query": "$QUERY", "run_dir": "$RUN", "host": "$(hostname)", "job_id": "${SLURM_JOB_ID:-unknown}",
 "n_processors": $NPROC, "rng_seed": $SEED, "tmp_dir": "$TMPBASE", "exit_code": $RC,
 "seconds_mapper": $((T1 - T0)), "end": "$(date -u +%FT%TZ)",
 "cgroup_peak_at_end": "$PEAK_CG", "max_summed_rss_kb_10s_samples": $PEAK_PS_KB,
 "settings": {"module": "cell_type_mapper.cli.map_to_on_the_fly_markers", "precomputed_stats": "$REF_STATS",
   "normalization": "raw", "bootstrap_iteration": 100, "bootstrap_factor": 0.9,
   "query_markers.n_per_utility": 15, "reference_markers.log2_fold_min_th": 0.5,
   "algorithm": "hierarchical (default)", "chunk_size": "10000 (default; capped at ceil(n_cells/n_processors))",
   "verbose_csv": true}}
EOF
cat "$RUN/run_info.json"
exit $RC
