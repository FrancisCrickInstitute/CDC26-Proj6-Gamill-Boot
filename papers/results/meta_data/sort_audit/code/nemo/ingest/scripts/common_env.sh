# Sourced INSIDE the container by every step of package A14 (ingest).
# Everything this package writes stays inside $OUT. All inputs are read-only.
export PROJ=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot
export OUT=$PROJ/results/sort_audit/ingest
export PREP=$PROJ/results/skills_custom/TIER1n2/data_prep
export DATA=$PROJ/data
# Python environment of the Pan-human Azimuth run (ours), used read-only: anndata 0.11.3, h5py 3.13.0,
# pandas 2.2.3, scipy 1.15.2, numpy 1.26.4, pyyaml 6.0.3. Nothing is written into it.
export PY=$PROJ/results/azimuth_panhuman/env/venv/bin/python
export PYTHONDONTWRITEBYTECODE=1
export PYTHONHASHSEED=0
# The launcher runs Singularity with --containall, so HOME inside the container is ephemeral.
export HOME=$OUT/runtime/home
export XDG_CACHE_HOME=$OUT/runtime/xdg-cache
export MPLCONFIGDIR=$OUT/runtime/mplconfig
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4}
export MKL_NUM_THREADS=$OMP_NUM_THREADS
export OPENBLAS_NUM_THREADS=$OMP_NUM_THREADS
# Node-local scratch for anything unpacked from a deposit. Removed by run_step.sh when the step ends.
export SCRATCH=/tmp/a14_ingest_$(id -un)_$$
mkdir -p $HOME $XDG_CACHE_HOME $MPLCONFIGDIR
