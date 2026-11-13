#!/usr/bin/env bash
# Runs the design step for the three objects with the numbers fixed in methods.md section 1.
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_clustering/scripts/common_env.sh
cd $OUT
$PY -u scripts/02_design.py --tag EXC_custom --r-match 100 --r-size 20 --r-cellsub 20
$PY -u scripts/02_design.py --tag ALL_custom --r-match 100 --r-size 20 --r-cellsub 20
$PY -u scripts/02_design.py --tag EXC_fable --r-match 100 --r-size 0 --r-cellsub 10 --flags sex
date -u +%FT%TZ; echo STEP_DONE
