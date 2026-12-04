#!/usr/bin/env bash
# Run on the login node: submits one step through the project launcher and prints the job ID.
# Usage: bash scripts/submit.sh <label> <cpus> <mem> <time> [extra sbatch args] -- <script and args run by run_step.sh or r_step.sh>
# Set STEP=r to run an R script through r_step.sh instead of a Python script through run_step.sh.
set -euo pipefail
PROJ=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot
OUT=$PROJ/results/sort_audit/fasttrack/positive
label=$1; cpus=$2; mem=$3; time=$4; shift 4
extra=()
while [[ $# -gt 0 && $1 != "--" ]]; do extra+=("$1"); shift; done
shift
runner=scripts/run_step.sh
[[ ${STEP:-py} == r ]] && runner=scripts/r_step.sh
cd $OUT
BABS_DOTENV=$PROJ/env/.env BABS_PROJECT_ROOT=$PROJ BABS_CMD=bash \
  sbatch --parsable --account=u_datachallenge --partition=ncpu --job-name=f5_$label \
  --cpus-per-task=$cpus --mem=$mem --time=$time ${extra[@]+"${extra[@]}"} \
  --output=logs/%x-%j.out $PROJ/env/R-4.6.0 $runner "$@"
