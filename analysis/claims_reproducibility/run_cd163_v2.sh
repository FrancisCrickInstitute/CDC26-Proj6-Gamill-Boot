#!/bin/bash
set -euo pipefail
cd /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/biology_reproducibility/jay_20261113T101009Z
PY=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/TIER1/env/.venv/bin/python
"$PY" scripts/prepare_cd163_v2.py --source source_metadata/microglia.h5ad --fable /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/TIER1/objects/06_annotated_final.h5ad --outdir cd163_inputs_v2
for cohort in deposited fable_retained; do
  "$PY" scripts/nguyen2020_main_claim.py --h5ad cd163_inputs_v2/${cohort}.h5ad --sample-col sampleID --subtype-col microglia_subpopulations --arm-label ARM --homeostatic-label Homeostatic --outdir cd163_wilcoxon_${cohort}
done
Rscript scripts/cd163_paired.R cd163_inputs_v2 cd163_paired
