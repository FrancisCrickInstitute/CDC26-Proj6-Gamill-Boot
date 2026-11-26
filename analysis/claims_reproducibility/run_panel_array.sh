set -euo pipefail
R=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/biology_reproducibility/jay_20261113T101009Z
studies=(GSE263468 GSE303823 GSE284141 GSE327289 GSE138852 GSE287652)
Rscript "$R/scripts/run_claim_panel.R" "$R" "${studies[$SLURM_ARRAY_TASK_ID]}"
