# Sourced INSIDE the container by every step of B5 (metadata sensitivity of the published claims).
# Python: the Azimuth run's venv, read-only (h5py, pandas, anndata, scipy). R: container R 4.6.0 + B5's own library.
export PROJ=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot
export RES=$PROJ/results
export OUT=$RES/sort_audit/analyses/metadata_sensitivity_claims
export PY=$RES/azimuth_panhuman/env/venv/bin/python
export R_LIBS_USER=$OUT/env/Rlib
export PYTHONDONTWRITEBYTECODE=1
export PYTHONHASHSEED=0
export HOME=$OUT/.home
export XDG_CACHE_HOME=$OUT/.home/xdg-cache
export TMPDIR=/tmp
export OMP_NUM_THREADS=${SLURM_CPUS_PER_TASK:-${OMP_NUM_THREADS:-4}}
export MKL_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export B5_CORES=$OMP_NUM_THREADS
mkdir -p $HOME $XDG_CACHE_HOME $R_LIBS_USER
