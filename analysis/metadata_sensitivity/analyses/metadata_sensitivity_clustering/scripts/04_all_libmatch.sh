#!/usr/bin/env bash
# ALL pool, methods 1.8: design the library-type-matched draws, run them (with within-neuron measures), aggregate.
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_clustering/scripts/common_env.sh
cd $OUT
$PY -u scripts/02b_design_libmatch.py --tag ALL_custom --r 50 --seeds 5
$PY -u scripts/04_tasks.py --tag ALL_custom --tasks-file design/tasks_libmatch.json --workers 4 --budget-min 200 \
  --then-aggregate ALL_custom
date -u +%FT%TZ; echo STEP_DONE
