#!/usr/bin/env bash
# Run INSIDE the container. Uses B4's Python environment read-only; every cache and output goes to the reviewer's folder.
set -euo pipefail
RV=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/review/b4/share_matched
B4=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_clustering
export PY=$B4/env/venv/bin/python
export PYTHONDONTWRITEBYTECODE=1
export PYTHONHASHSEED=0
export HOME=$RV/.home
export XDG_CACHE_HOME=$RV/.home/xdg-cache
export MPLCONFIGDIR=$RV/.home/mplconfig
export NUMBA_CACHE_DIR=$RV/.home/numba-cache
export TMPDIR=/tmp
export OMP_NUM_THREADS=${SLURM_CPUS_PER_TASK:-16}
export MKL_NUM_THREADS=$OMP_NUM_THREADS
export OPENBLAS_NUM_THREADS=$OMP_NUM_THREADS
export NUMBA_NUM_THREADS=$OMP_NUM_THREADS
mkdir -p $HOME $XDG_CACHE_HOME $MPLCONFIGDIR $NUMBA_CACHE_DIR
cd $RV
hostname; date -u +%FT%TZ
$PY -u rv_share_matched.py "$@"
date -u +%FT%TZ; echo STEP_DONE
