# Sourced INSIDE the container by every step of the F1 harvest.
# Python: the Azimuth run's venv, used read-only (pandas, h5py, scipy, numpy). Nothing is written into it.
export PROJ=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot
export RES=$PROJ/results
export OUT=$RES/sort_audit/fasttrack/harvest
export PREP=$RES/skills_custom/TIER1n2/data_prep
export PY=$RES/azimuth_panhuman/env/venv/bin/python
export PYTHONDONTWRITEBYTECODE=1
export PYTHONHASHSEED=0
export HOME=$OUT/.home
export XDG_CACHE_HOME=$OUT/.home/xdg-cache
export MPLCONFIGDIR=$OUT/.home/mplconfig
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4}
export MKL_NUM_THREADS=$OMP_NUM_THREADS
export OPENBLAS_NUM_THREADS=$OMP_NUM_THREADS
mkdir -p $HOME $XDG_CACHE_HOME $MPLCONFIGDIR
