#!/usr/bin/env bash
# Refresh the flags from B1's 13:19 tables, then redo the design (same R as 02_design_all.sh).
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_clustering/scripts/common_env.sh
cd $OUT
for t in EXC_custom ALL_custom EXC_fable; do $PY -u scripts/01b_update_flags.py --tag $t; done
bash scripts/02_design_all.sh
