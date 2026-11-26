set -euo pipefail
ulimit -s 65536
R=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/biology_reproducibility/jay_20261113T101009Z
Rscript "$R/scripts/dharshini_author_mast_v2.R" "$R" BA9 "$1"
