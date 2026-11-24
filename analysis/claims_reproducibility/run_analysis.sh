#!/bin/bash
set -euo pipefail
cd /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/biology_reproducibility/jay_20261113T101009Z
Rscript scripts/test_pseudobulk.R scripts/pseudobulk_analysis.R
Rscript scripts/pseudobulk_analysis.R pseudobulk analyses scripts/donor_enrichment.csv
