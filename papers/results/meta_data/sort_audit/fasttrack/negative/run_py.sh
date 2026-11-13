#!/usr/bin/env bash
# Inside the container: run one of F3's scripts with arguments. Usage: bash scripts/run_py.sh scripts/<x>.py [args]
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/negative/scripts/common_env.sh
cd $OUT
$PY -u "$@"
echo STEP_DONE
