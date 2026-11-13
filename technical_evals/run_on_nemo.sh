#!/bin/bash
# Run the technical eval on Nemo as a SLURM job. Submit it from inside the technical_evals folder:
#
#     sbatch run_on_nemo.sh                               # every run in runs/
#     sbatch run_on_nemo.sh --run runs/skills_custom_TIER1.json   # one run
#
# Reading large .h5ad files must not be done on a login node, which is why this is a job.
# Change the resources below if a job runs out of memory or time (the log says which).
#SBATCH --job-name=technical-evals
#SBATCH --partition=ncpu
#SBATCH --cpus-per-task=2
#SBATCH --mem=64G
#SBATCH --time=02:00:00
#SBATCH --output=technical-evals-%j.out

set -euo pipefail
module load Anaconda3/2024.10-1   # Python 3.12 with h5py, needed to read .h5ad files
cd "$SLURM_SUBMIT_DIR"
python3 technical.py "$@"
