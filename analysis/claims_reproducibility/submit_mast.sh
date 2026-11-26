set -euo pipefail
P=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot
R=$P/results/biology_reproducibility/jay_20261113T101009Z
export BABS_DOTENV=$P/env/.env BABS_PROJECT_ROOT=$P BABS_LAUNCHER_DIR=$R/.babs-launchers BABS_CMD=bash
export SINGULARITYENV_R_LIBS_USER=$R/claims_Rlib:$P/results/fable5.1_skill/TIER1_TIER2_nobig/env/Rlib:$P/results/fable5.1_skill/TIER1/env/Rlib
export SINGULARITYENV_OMP_NUM_THREADS=4 SINGULARITYENV_OPENBLAS_NUM_THREADS=4
screen=$(sbatch --parsable --partition=ncpu --array=0-1 --dependency=afterok:63969085:63969058 --cpus-per-task=4 --mem=48G --time=01:00:00 --output=$R/logs/mast_screen_%A_%a.out "$P/env/R-4.6.0" "$R/scripts/run_mast_array.sh" screen)
echo "$screen"
sbatch --parsable --partition=ncpu --array=0-1 --dependency=afterok:$screen --cpus-per-task=4 --mem=48G --time=12:00:00 --output=$R/logs/mast_full_%A_%a.out "$P/env/R-4.6.0" "$R/scripts/run_mast_array.sh" all
