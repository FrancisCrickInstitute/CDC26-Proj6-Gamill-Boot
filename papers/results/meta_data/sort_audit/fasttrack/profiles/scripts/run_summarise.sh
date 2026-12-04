#!/usr/bin/env bash
# F6 summary tables, inside the container. Usage: bash scripts/run_summarise.sh
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/profiles/scripts/common_env.sh
cd $OUT
hostname; date -u +%FT%TZ
$PY -u scripts/03_summarise.py --tables tables --config config/f6_config.json --rbfox3-out rbfox3_by_subtype.tsv \
  --similarity-out similarity_matrix.tsv --verdicts-out verdicts_by_subtype.tsv
cp rbfox3_by_subtype.tsv tables/rbfox3_by_subtype.tsv
date -u +%FT%TZ; echo STEP_DONE
