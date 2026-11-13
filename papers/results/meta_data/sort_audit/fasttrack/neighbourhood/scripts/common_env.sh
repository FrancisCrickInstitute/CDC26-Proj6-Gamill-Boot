# Sourced INSIDE the container by every F8 step. Everything F8 writes stays inside $OUT.
export PROJ=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot
export RES=$PROJ/results
export OUT=$RES/sort_audit/fasttrack/neighbourhood
export HARVEST=$RES/sort_audit/fasttrack/harvest
export MMC=$RES/sort_audit/fasttrack/mmc_gse263468
export POS=$RES/sort_audit/fasttrack/positive
export PREP=$RES/skills_custom/TIER1n2/data_prep/GSE263468/GSE263468_prepared.h5ad
export FINAL=$RES/skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad
export ENVDIR=$OUT/env
# Downloads go to the project's shared uv cache, so no private cache is left behind.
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
# --cleanenv hides SLURM_CPUS_PER_TASK; nproc reads the CPU affinity Slurm set for the job.
export NT=$(nproc)
export OMP_NUM_THREADS=$NT
export MKL_NUM_THREADS=$NT
export OPENBLAS_NUM_THREADS=$NT
export NUMBA_NUM_THREADS=$NT
mkdir -p $HOME $XDG_CACHE_HOME $MPLCONFIGDIR $NUMBA_CACHE_DIR
