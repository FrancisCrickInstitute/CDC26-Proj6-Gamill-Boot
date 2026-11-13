#!/bin/bash
# Pass2 chain inside one allocation: exclusion list -> stage 3 -> stage 5 (sequential, same container)
set -euo pipefail
cd /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/GSE243292
PY=env/.venv/bin/python
$PY scripts/05b_exclude_artefact_clusters.py 04_integrated_pass1.h5ad leiden_harmony_r1.0 8 05b_excluded_artefact_clusters_pass1.csv
$PY scripts/03_norm_hvg_pca_unintegrated.py pass2 tables/05b_excluded_artefact_clusters_pass1.csv
$PY scripts/04_reference_labels_and_integration.py pass2
echo PASS2_DONE
