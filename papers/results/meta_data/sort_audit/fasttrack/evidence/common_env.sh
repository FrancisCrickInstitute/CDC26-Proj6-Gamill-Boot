# Sourced INSIDE the container by every F7 step.
# Python: F7's own venv (scanpy for Scrublet), built by setup_env.sh from requirements_frozen.txt.
# Downloads go to the project's shared uv cache, so no private cache is left behind.
export PROJ=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot
export RES=$PROJ/results
export OUT=$RES/sort_audit/fasttrack/evidence
export PREP=$RES/skills_custom/TIER1n2/data_prep
export ENVDIR=$OUT/env
export UV_CACHE_DIR=$PROJ/env/caches/uv
export UV_LINK_MODE=copy
export UV_PYTHON_DOWNLOADS=never
export PY=$ENVDIR/venv/bin/python
export PYTHONDONTWRITEBYTECODE=1
export PYTHONHASHSEED=0
export HOME=$OUT/.home
export XDG_CACHE_HOME=$OUT/.home/xdg-cache
export MPLCONFIGDIR=$OUT/.home/mplconfig
export NUMBA_CACHE_DIR=$OUT/.home/numba-cache
# Workers run Scrublet one library each, single-threaded; the pool size is passed as --threads.
export OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export NUMBA_NUM_THREADS=1
mkdir -p $HOME $XDG_CACHE_HOME $MPLCONFIGDIR $NUMBA_CACHE_DIR
