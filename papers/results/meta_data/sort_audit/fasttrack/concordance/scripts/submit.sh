#!/usr/bin/env bash
# Submit one F4 step through the project launcher. Run on a NEMO login node; it only calls sbatch.
#   code/scripts/submit.sh <step> <cpus> <mem> <time> [--dependency=afterok:ID] -- <script> [args]
# Fast-track limits: at most 16 CPUs, 128 GB and 4 hours per job, four jobs at a time.
set -euo pipefail
PROJ=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot
OUT=$PROJ/results/sort_audit/fasttrack/concordance
STEP=$1; CPUS=$2; MEM=$3; TIME=$4; shift 4
DEP=()
if [ "${1:-}" != "--" ]; then DEP=("$1"); shift; fi
shift
[ "$CPUS" -le 16 ] || { echo "more than 16 CPUs requested"; exit 2; }
cd "$OUT"
mkdir -p logs
BABS_DOTENV=$PROJ/env/.env BABS_PROJECT_ROOT=$PROJ BABS_CMD=bash \
sbatch --parsable --job-name="f4_$STEP" --partition=ncpu --account=u_datachallenge --cpus-per-task="$CPUS" \
  --mem="$MEM" --time="$TIME" ${DEP[@]+"${DEP[@]}"} --output="logs/%x-%j.out" \
  "$PROJ/env/R-4.6.0" "$@"
