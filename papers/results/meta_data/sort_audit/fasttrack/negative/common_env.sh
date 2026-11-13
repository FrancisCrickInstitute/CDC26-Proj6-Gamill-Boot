# Sourced INSIDE the container by run_step.sh. Everything F3 writes stays inside $OUT.
# Python: the Pan-human Azimuth run's venv, used read-only (numpy 1.26.4, pandas 2.2.3, scipy 1.15.2).
export PROJ=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot
export FT=$PROJ/results/sort_audit/fasttrack
export OUT=$FT/negative
export HOME=$OUT/.home
export XDG_CACHE_HOME=$OUT/.home/xdg-cache
export MPLCONFIGDIR=$OUT/.home/mplconfig
export PYTHONHASHSEED=0
export PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4}
export MKL_NUM_THREADS=$OMP_NUM_THREADS
export OPENBLAS_NUM_THREADS=$OMP_NUM_THREADS
export PY=$PROJ/results/azimuth_panhuman/env/venv/bin/python
mkdir -p $HOME $XDG_CACHE_HOME $MPLCONFIGDIR
