#!/usr/bin/env bash
# Reviewer of B1: runs rv_perm.py on the four objects whose embeddings are only on NEMO. Reads B1's folder, writes only here.
set -euo pipefail
R=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses
ME=$R/review/b1
export HOME=$ME/.home PYTHONDONTWRITEBYTECODE=1 TMPDIR=/tmp
export OMP_NUM_THREADS=${SLURM_CPUS_PER_TASK:-4} OPENBLAS_NUM_THREADS=${SLURM_CPUS_PER_TASK:-4} MKL_NUM_THREADS=${SLURM_CPUS_PER_TASK:-4}
mkdir -p $HOME $ME/out
PY=$R/metadata_structure/env/venv/bin/python
hostname; date -u +%FT%TZ
for t in "$@"; do $PY -u $ME/scripts/rv_perm.py $t $R/metadata_structure $ME/out 999; done
date -u +%FT%TZ; echo DONE
