#!/usr/bin/env bash
# Run on the login node: submit one F2 job through the project launcher and print its job ID.
# Usage: bash scripts/submit.sh <label> <cpus> <mem> <time> [--dependency=...] -- <job script> [args]
# The job script runs inside the container (BABS_CMD=bash).
set -euo pipefail
PROJ=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot
OUT=$PROJ/results/sort_audit/fasttrack/mmc_gse263468
label=$1; cpus=$2; mem=$3; time=$4; shift 4
extra=()
while [[ $# -gt 0 && $1 != "--" ]]; do extra+=("$1"); shift; done
shift
cd $OUT
mkdir -p logs
BABS_DOTENV=$PROJ/env/.env BABS_PROJECT_ROOT=$PROJ BABS_CMD=bash \
  sbatch --parsable --account=u_datachallenge --partition=ncpu --job-name=f2_$label \
  --cpus-per-task=$cpus --mem=$mem --time=$time ${extra[@]+"${extra[@]}"} \
  --output=logs/%x-%j.out $PROJ/env/R-4.6.0 "$@"
