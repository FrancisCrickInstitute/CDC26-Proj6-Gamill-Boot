# Sourced inside the container by every F2 step (agent F2, fast track, 2026-11-13).
export PROJ=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot
export OUT=$PROJ/results/sort_audit/fasttrack/mmc_gse263468
export SCRIPTS=$OUT/scripts

# Inputs (other people's files, read only)
export PREPARED=$PROJ/results/skills_custom/TIER1n2/data_prep/GSE263468/GSE263468_prepared.h5ad
export REF_STATS=$PROJ/results/skills_custom/TIER1/env/references/mapmycells/precomputed_stats.20231120.sea_ad.MTG.h5
export REF_STATS_TEAM_RUN=$PROJ/results/skills_custom/TIER1n2/env/references/mapmycells/precomputed_stats.20231120.sea_ad.MTG.h5
export TEAM_QUERY_GSE263468=$PROJ/results/skills_custom/TIER1n2/tables/07_annotate/mapmycells_per_study/GSE263468/query.h5ad

# The custom team's environment with cell_type_mapper 1.7.5, used read only:
# no bytecode is written into it, and every cache points into this folder.
export VENV=$PROJ/results/skills_custom/TIER1n2/env/.venv
export PY=$VENV/bin/python
export PYTHONDONTWRITEBYTECODE=1
export PYTHONHASHSEED=0
export XDG_CACHE_HOME=$OUT/env/xdg-cache
export MPLCONFIGDIR=$OUT/env/mplconfig
export NUMBA_CACHE_DIR=$OUT/env/numba-cache

# cell_type_mapper forks one worker per processor; it asks for single-threaded numpy in each.
export OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1
