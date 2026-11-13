# Sourced INSIDE the container by every F6 step (scripts/run_step.sh).
# Python comes read-only from our Pan-human Azimuth run's environment (numpy 1.26.4, pandas 2.2.3,
# scipy 1.15.2, h5py 3.13.0, anndata 0.11.3). Nothing is installed; caches stay in this folder.
export PROJ=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot
export OUT=$PROJ/results/sort_audit/fasttrack/profiles
export PY=$PROJ/results/azimuth_panhuman/env/venv/bin/python
export HOME=$OUT/work/home
export XDG_CACHE_HOME=$OUT/work/xdg-cache
export MPLCONFIGDIR=$OUT/work/mplconfig
export PYTHONHASHSEED=0
export PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4}
export MKL_NUM_THREADS=$OMP_NUM_THREADS
export OPENBLAS_NUM_THREADS=$OMP_NUM_THREADS
export PYTHONPATH=$OUT/scripts
mkdir -p $HOME $XDG_CACHE_HOME $MPLCONFIGDIR
