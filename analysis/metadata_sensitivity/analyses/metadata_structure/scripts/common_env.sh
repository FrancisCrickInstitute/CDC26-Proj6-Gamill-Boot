# Sourced INSIDE the container by every step of B1 (metadata structure).
# Python: step 00 uses the Azimuth run's venv read-only (h5py, pandas, pyarrow); later steps use B1's own venv
# built by 00_build_env.sh under $OUT/env.
export PROJ=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot
export RES=$PROJ/results
export OUT=$RES/sort_audit/analyses/metadata_structure
export AZPY=$RES/azimuth_panhuman/env/venv/bin/python
export ENVDIR=$OUT/env
export UV_CACHE_DIR=$ENVDIR/uv-cache
export UV_PYTHON_INSTALL_DIR=$ENVDIR/python
export UV_LINK_MODE=copy
export B1PY=$ENVDIR/venv/bin/python
# B1's venv counts as ready only once 00_build_env.sh has written its frozen requirements (its last action).
if [[ -s $ENVDIR/requirements_frozen.txt ]]; then export PY=$B1PY; else export PY=$AZPY; fi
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
mkdir -p $HOME $XDG_CACHE_HOME $MPLCONFIGDIR $NUMBA_CACHE_DIR
