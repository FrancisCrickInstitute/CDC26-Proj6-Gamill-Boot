#!/usr/bin/env bash
# Aggregate every object given on the command line (default: all three), with figures.
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_clustering/scripts/common_env.sh
cd $OUT
tags=${@:-EXC_custom EXC_fable ALL_custom}
for t in $tags; do
  if [[ -f work/$t/reference/seed0/info.json ]]; then
    $PY -u scripts/05_aggregate.py --tag $t
    $PY -u scripts/07_null_covariates.py --tag $t
  fi
done
date -u +%FT%TZ; echo STEP_DONE
