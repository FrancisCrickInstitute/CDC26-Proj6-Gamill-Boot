# Sourced INSIDE the container by every step of B4 (metadata sensitivity of the embedding and clustering).
export PROJ=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot
export RES=$PROJ/results
export OUT=$RES/sort_audit/analyses/metadata_sensitivity_clustering
export ENVDIR=$OUT/env
export UV_CACHE_DIR=$ENVDIR/uv-cache
export UV_PYTHON_INSTALL_DIR=$ENVDIR/python
export UV_LINK_MODE=copy
export PY=$ENVDIR/venv/bin/python
export PYTHONDONTWRITEBYTECODE=1
export PYTHONHASHSEED=0
export HOME=$OUT/.home
export XDG_CACHE_HOME=$OUT/.home/xdg-cache
export MPLCONFIGDIR=$OUT/.home/mplconfig
export NUMBA_CACHE_DIR=$OUT/.home/numba-cache
export TMPDIR=/tmp
export OMP_NUM_THREADS=${SLURM_CPUS_PER_TASK:-${OMP_NUM_THREADS:-4}}
export MKL_NUM_THREADS=$OMP_NUM_THREADS
export OPENBLAS_NUM_THREADS=$OMP_NUM_THREADS
export NUMBA_NUM_THREADS=$OMP_NUM_THREADS
export B4_THREADS=$OMP_NUM_THREADS
mkdir -p $HOME $XDG_CACHE_HOME $MPLCONFIGDIR $NUMBA_CACHE_DIR
