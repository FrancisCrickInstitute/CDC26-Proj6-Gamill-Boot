#!/bin/bash
# Usage: scripts/submit.sh <py|R> <script> <cpus> <mem> <time> [partition]
# Submits <script> through the BABS container launcher as a SLURM job; log -> logs/<script>_<jobid>.out
set -euo pipefail
OUT=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/GSE243292
PROJ=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot
cd "$OUT"
lang=$1; script=$2; cpus=$3; mem=$4; time=$5; part=${6:-ncpu}
if [ "$lang" = py ]; then cmd="$OUT/env/.venv/bin/python"; else cmd=Rscript; fi
sf=${script%% *}; base=${sf##*/}; base=${base%.*}
export BABS_DOTENV=$PROJ/env/.env BABS_PROJECT_ROOT=$PROJ BABS_CMD=$cmd BABS_LAUNCHER_DIR=$OUT/env/.babs-launchers
export SINGULARITYENV_PYTHONUNBUFFERED=1 SINGULARITYENV_MPLBACKEND=Agg SINGULARITYENV_NUMBA_CACHE_DIR=/tmp/numba_cache_bootj SINGULARITYENV_MPLCONFIGDIR=/tmp/mpl_bootj SINGULARITYENV_CELLTYPIST_FOLDER=$OUT/env/celltypist SINGULARITYENV_R_LIBS_USER=$OUT/env/Rlib
sbatch --partition=$part --cpus-per-task=$cpus --mem=$mem --time=$time --output=logs/${base}_%j.out $PROJ/env/R-4.6.0 $script
