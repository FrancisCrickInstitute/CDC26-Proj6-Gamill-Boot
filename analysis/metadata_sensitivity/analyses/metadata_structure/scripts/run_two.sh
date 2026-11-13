#!/usr/bin/env bash
# Runs step 02 for EXC_clawbio then ALL_fable in one job (keeps B1 at four jobs at once).
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_structure/scripts/common_env.sh
cd $OUT
for t in EXC_clawbio ALL_fable; do echo "== $t"; $PY -u scripts/02_structure_metrics.py $t --perm 999 --out results/$t; done
echo STEP_DONE
