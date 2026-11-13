# Sourced INSIDE the container by every B2 step (metadata sensitivity of differential expression).
# Python: the Azimuth run's venv, read-only (h5py, numpy, scipy, pandas). R: the container's R 4.6.0.
export PROJ=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot
export RES=$PROJ/results
export OUT=$RES/sort_audit/analyses/metadata_sensitivity_de
export PY=$RES/azimuth_panhuman/env/venv/bin/python
export R_LIBS_USER=$OUT/env/Rlib
export PYTHONDONTWRITEBYTECODE=1
export PYTHONHASHSEED=0
export HOME=$OUT/.home
export XDG_CACHE_HOME=$OUT/.home/xdg-cache
export MPLCONFIGDIR=$OUT/.home/mplconfig
export TMPDIR=/tmp
export OMP_NUM_THREADS=${SLURM_CPUS_PER_TASK:-${OMP_NUM_THREADS:-4}}
export MKL_NUM_THREADS=$OMP_NUM_THREADS
export OPENBLAS_NUM_THREADS=$OMP_NUM_THREADS
mkdir -p $HOME $XDG_CACHE_HOME $MPLCONFIGDIR $R_LIBS_USER
