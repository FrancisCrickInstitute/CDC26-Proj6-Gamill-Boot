#!/usr/bin/env bash
# Runs 01_evidence.py INSIDE the container for each study named, one after another.
# Usage (through submit.sh): RUNNER=run_studies.sh bash scripts/submit.sh <label> <cpus> <mem> <time> -- <threads> <GSE> [<GSE> ...]
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/evidence/scripts/common_env.sh
hostname; date -u +%FT%TZ; echo "job=${SLURM_JOB_ID:-none} nproc=$(nproc)"
cd $OUT
threads=$1; shift
for gse in "$@"; do
  echo "=== $gse $(date -u +%FT%TZ)"
  $PY -u scripts/01_evidence.py --study $gse --prep-dir $PREP --panel scripts/marker_panels.tsv \
      --out-dir $OUT/per_study --threads $threads
done
date -u +%FT%TZ; echo STEP_DONE
