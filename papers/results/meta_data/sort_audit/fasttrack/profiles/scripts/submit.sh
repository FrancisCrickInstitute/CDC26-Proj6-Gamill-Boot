#!/usr/bin/env bash
# Submit one F6 step as a Slurm job through the project launcher. Run on a NEMO login node.
# Usage: bash scripts/submit.sh <name> <cpus> <mem> <time> [--dependency=afterok:ID] -- <script.py> [args]
set -euo pipefail
PROJ=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot
OUT=$PROJ/results/sort_audit/fasttrack/profiles
name=$1; cpus=$2; mem=$3; time=$4; shift 4
extra=()
while [[ $# -gt 0 && $1 != "--" ]]; do extra+=("$1"); shift; done
shift  # the --
cd $OUT
# a .sh target is a multi-step driver run as is; a .py target goes through run_step.sh
if [[ $1 == *.sh ]]; then runner=(); else runner=(scripts/run_step.sh); fi
BABS_DOTENV=$PROJ/env/.env BABS_PROJECT_ROOT=$PROJ BABS_CMD=bash \
  sbatch --parsable --partition=ncpu --account=u_datachallenge --job-name=f6_$name \
  --cpus-per-task=$cpus --mem=$mem --time=$time --output=$OUT/logs/%x-%j.out "${extra[@]}" \
  $PROJ/env/R-4.6.0 "${runner[@]}" "$@"
