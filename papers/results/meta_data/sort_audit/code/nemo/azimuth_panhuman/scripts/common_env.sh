# Sourced INSIDE the container by every step script.
# Everything this analysis writes (venv, uv-managed Python, caches, model weights) stays inside $OUT.
export PROJ=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot
export OUT=$PROJ/results/azimuth_panhuman
export PREP=$PROJ/results/skills_custom/TIER1/data_prep
export ENVDIR=$OUT/env
export UV_CACHE_DIR=$ENVDIR/uv-cache
export UV_PYTHON_INSTALL_DIR=$ENVDIR/python
export UV_LINK_MODE=copy
# panhumanpy caches the Zenodo weights in ~/.cache/panhumanpy. The launcher runs Singularity with
# --containall, so the container HOME is ephemeral; point HOME at a directory inside $OUT instead.
export HOME=$ENVDIR/home
export XDG_CACHE_HOME=$ENVDIR/xdg-cache
export MPLCONFIGDIR=$ENVDIR/mplconfig
export NUMBA_CACHE_DIR=$ENVDIR/numba-cache
export PYTHONHASHSEED=0
export TF_CPP_MIN_LOG_LEVEL=1
# The launcher exports SINGULARITYENV_OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK; SLURM_* itself is not
# visible in the container (--cleanenv), so OMP_NUM_THREADS is the only reliable thread count here.
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4}
export MKL_NUM_THREADS=$OMP_NUM_THREADS
export OPENBLAS_NUM_THREADS=$OMP_NUM_THREADS
export NUMBA_NUM_THREADS=$OMP_NUM_THREADS
export TF_NUM_INTRAOP_THREADS=$OMP_NUM_THREADS
export TF_NUM_INTEROP_THREADS=2
export PY=$ENVDIR/venv/bin/python
mkdir -p $UV_CACHE_DIR $UV_PYTHON_INSTALL_DIR $HOME $XDG_CACHE_HOME $MPLCONFIGDIR $NUMBA_CACHE_DIR
