# Sourced INSIDE the container by every F5 step. Everything F5 writes stays inside $OUT.
export PROJ=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot
export OUT=$PROJ/results/sort_audit/fasttrack/positive
export HARVEST=$PROJ/results/sort_audit/fasttrack/harvest
export MMC=$PROJ/results/sort_audit/fasttrack/mmc_gse263468
# Read-only use of the Azimuth run's environment (pandas 2.2.3, numpy 1.26.4, scipy 1.15.2, CPython 3.12.3)
export PY=$PROJ/results/azimuth_panhuman/env/venv/bin/python
export HOME=$OUT/env/home
export MPLCONFIGDIR=$OUT/env/mplconfig
export XDG_CACHE_HOME=$OUT/env/xdg-cache
export PYTHONHASHSEED=0
export PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4}
export MKL_NUM_THREADS=$OMP_NUM_THREADS
export OPENBLAS_NUM_THREADS=$OMP_NUM_THREADS
mkdir -p $HOME $MPLCONFIGDIR $XDG_CACHE_HOME
