set -euo pipefail
R=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/biology_reproducibility/jay_20261113T101009Z
regions=(BA9 BA17)
Rscript "$R/scripts/dharshini_author_mast.R" "$R" "${regions[$SLURM_ARRAY_TASK_ID]}" "$1"
