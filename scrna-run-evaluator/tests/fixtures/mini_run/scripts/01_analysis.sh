#!/usr/bin/env bash
#SBATCH --job-name=mini-analysis
#SBATCH --cpus-per-task=2
#SBATCH --mem=8G
set -euo pipefail
singularity exec env.sif python scripts/01_analysis.py data/mini.h5ad results
