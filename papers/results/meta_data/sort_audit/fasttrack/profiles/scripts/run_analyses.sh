#!/usr/bin/env bash
# F6 analyses, inside the container. main first: the others take its centring decision.
# Usage: bash scripts/run_analyses.sh [analysis ...]   (default: main dropseq entorhinal main_500genes)
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/profiles/scripts/common_env.sh
cd $OUT
hostname; date -u +%FT%TZ; echo "threads=$OMP_NUM_THREADS"
ANALYSES=${*:-main dropseq entorhinal main_500genes}
for a in $ANALYSES; do
  $PY -u scripts/02_profiles.py --pbdir work/pb_harvest --libraries work/libraries.tsv --classmap work/classmap.tsv \
    --genecat work/gene_categories.tsv --config config/f6_config.json --analysis $a --outdir tables/$a
done
date -u +%FT%TZ; echo STEP_DONE
