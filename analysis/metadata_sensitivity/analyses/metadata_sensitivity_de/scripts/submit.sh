#!/usr/bin/env bash
# Run on the login node: submits one B2 step through the project launcher and prints the job ID.
# Usage: bash scripts/submit.sh <label> <cpus> <mem> <time> [sbatch extras...] -- <script> [args]
set -euo pipefail
PROJ=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot
OUT=$PROJ/results/sort_audit/analyses/metadata_sensitivity_de
label=$1; cpus=$2; mem=$3; time=$4; shift 4
extra=()
while [[ $# -gt 0 && $1 != "--" ]]; do extra+=("$1"); shift; done
shift
cd $OUT
mkdir -p logs
BABS_DOTENV=$PROJ/env/.env BABS_PROJECT_ROOT=$PROJ BABS_CMD=bash BABS_LAUNCHER_DIR=$OUT/.babs-launchers \
  sbatch --parsable --account=u_datachallenge --partition=ncpu --job-name=b2_$label \
  --cpus-per-task=$cpus --mem=$mem --time=$time --no-requeue ${extra[@]+"${extra[@]}"} \
  --output=logs/%x-%j.out $PROJ/env/R-4.6.0 scripts/run_step.sh "$@"
