# Sourced INSIDE the container by every F4 step. Writes nothing outside $OUT except node-local /tmp,
# which is removed when the step ends. The Python environment is the Azimuth run's, used read-only.
export PROJ=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot
export FT=$PROJ/results/sort_audit/fasttrack
export OUT=$FT/concordance
export CODE=$OUT/code
export PY=$PROJ/results/azimuth_panhuman/env/venv/bin/python
export HARVEST=$FT/harvest
export F2DIR=$FT/mmc_gse263468
# --cleanenv hides SLURM_* inside the container: each step takes its worker count as an argument.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0
export WORK=$(mktemp -d /tmp/f4_concordance.XXXXXXXX)
export TMPDIR=$WORK MPLCONFIGDIR=$WORK/mpl XDG_CACHE_HOME=$WORK/xdg
trap 'rm -rf "$WORK"' EXIT

MIN_FREE_GB=50
check_space() {
  local free_kb
  free_kb=$(df -Pk "$OUT" | awk 'NR==2 {print $4}')
  echo "free space on the project share: $((free_kb / 1024 / 1024)) GB (stop below ${MIN_FREE_GB} GB)"
  if [ "$free_kb" -lt $((MIN_FREE_GB * 1024 * 1024)) ]; then
    echo "STOP: less than ${MIN_FREE_GB} GB free. Nothing was run."; exit 3
  fi
}
step_start() { hostname; date -u +%FT%TZ; echo "step: $1"; check_space; "$PY" --version; }
step_done() { du -sh "$OUT" | awk '{print "footprint of the F4 folder: " $1}'; date -u +%FT%TZ; echo STEP_DONE; }
