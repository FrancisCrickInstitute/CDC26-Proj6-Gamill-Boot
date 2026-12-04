#!/usr/bin/env bash
# Run on the login node: submits one step through the project launcher and prints the job ID.
# Usage: bash scripts/submit.sh <label> <cpus> <mem> <time> [extra sbatch args] -- <runner> [args]
#   <runner> is scripts/run_step.sh <python script> [args], or scripts/setup_env.sh
set -euo pipefail
PROJ=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot
OUT=$PROJ/results/sort_audit/fasttrack/neighbourhood
label=$1; cpus=$2; mem=$3; time=$4; shift 4
extra=()
while [[ $# -gt 0 && $1 != "--" ]]; do extra+=("$1"); shift; done
shift
cd $OUT
mkdir -p logs
BABS_DOTENV=$PROJ/env/.env BABS_PROJECT_ROOT=$PROJ BABS_CMD=bash \
  sbatch --parsable --account=u_datachallenge --partition=ncpu --job-name=f8_$label \
  --cpus-per-task=$cpus --mem=$mem --time=$time ${extra[@]+"${extra[@]}"} \
  --output=logs/%x-%j.out $PROJ/env/R-4.6.0 "$@"
