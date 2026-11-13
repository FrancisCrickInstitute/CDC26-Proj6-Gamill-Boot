# Sourced INSIDE the container by every step of B3 (metadata sensitivity of composition).
# Python: the Azimuth run's venv, used read-only (pandas, h5py, numpy). Nothing is written into it.
export PROJ=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot
export RES=$PROJ/results
export OUT=$RES/sort_audit/analyses/metadata_sensitivity_composition
export PY=$RES/azimuth_panhuman/env/venv/bin/python
export PYTHONDONTWRITEBYTECODE=1
export PYTHONHASHSEED=0
export HOME=$OUT/.home
export XDG_CACHE_HOME=$OUT/.home/xdg-cache
export MPLCONFIGDIR=$OUT/.home/mplconfig
export R_LIBS_USER=$OUT/env/Rlib
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4}
export MKL_NUM_THREADS=$OMP_NUM_THREADS
export OPENBLAS_NUM_THREADS=$OMP_NUM_THREADS
mkdir -p $HOME $XDG_CACHE_HOME $MPLCONFIGDIR $R_LIBS_USER
