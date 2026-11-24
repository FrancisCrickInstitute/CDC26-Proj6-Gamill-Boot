set -euo pipefail
P=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot
R=$P/results/biology_reproducibility/jay_20261113T101009Z
export BABS_DOTENV=$P/env/.env BABS_PROJECT_ROOT=$P BABS_LAUNCHER_DIR=$R/.babs-launchers BABS_CMD=Rscript
export SINGULARITYENV_R_LIBS_USER=$R/claims_Rlib:$P/results/fable5.1_skill/TIER1_TIER2_nobig/env/Rlib:$P/results/fable5.1_skill/TIER1/env/Rlib
export SINGULARITYENV_OMP_NUM_THREADS=4 SINGULARITYENV_OPENBLAS_NUM_THREADS=4
for study in GSE263468 GSE303823 GSE284141 GSE327289 GSE138852 GSE287652; do
 sbatch --parsable --partition=ncpu --cpus-per-task=4 --mem=32G --time=03:00:00 --output=$R/logs/panel_${study}_%j.out "$P/env/R-4.6.0" "$R/scripts/run_claim_panel.R" "$R" "$study"
done
for region in BA9 BA17; do
 screen=$(sbatch --parsable --partition=ncpu --cpus-per-task=4 --mem=48G --time=01:00:00 --output=$R/logs/mast_screen_${region}_%j.out "$P/env/R-4.6.0" "$R/scripts/dharshini_author_mast.R" "$R" "$region" screen)
 echo "$region screen $screen"
 sbatch --parsable --partition=ncpu --dependency=afterok:$screen --cpus-per-task=4 --mem=48G --time=12:00:00 --output=$R/logs/mast_full_${region}_%j.out "$P/env/R-4.6.0" "$R/scripts/dharshini_author_mast.R" "$R" "$region" all
done
