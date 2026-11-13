#!/usr/bin/env bash
# The ceiling for the two excGSE263468 objects: the full-data protocol with other seeds (no UMAP).
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_clustering/scripts/common_env.sh
cd $OUT
$PY -u scripts/03_reference.py --tag EXC_custom --seeds 1 2 3 4 5
$PY -u scripts/03_reference.py --tag EXC_fable --seeds 1 2
date -u +%FT%TZ; echo STEP_DONE
