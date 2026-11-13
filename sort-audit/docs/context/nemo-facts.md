# NEMO: what was observed on 2026-11-12

Facts about the Crick's NEMO cluster and the project share, recorded by the orchestrating agent from commands it ran and files it read on 2026-11-12. Use these when NEMO cannot be reached. Anything not listed here is unknown and must be checked on the cluster.

## Access

- `ssh nemo` from Mrinal's Mac resolves to `login.nemo.thecrick.org` as user `ext-joshim`. It needs the Crick GlobalProtect VPN (portal `remote.crick.ac.uk`). Without the VPN the hostname does not resolve. A first connection can take about two minutes.
- Project root: `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot`, containing `data/`, `env/` and `results/`.
- `/nemo/project` was 7.0T with 1.4T free (81% used).

## Slurm

`sinfo -s` showed these partitions:

| Partition | Time limit | Nodes | Note |
|---|---|---|---|
| `ncpu` | 7 days | 91 (`cn...`) | default; almost fully allocated when checked |
| `nhmem` | 3 days | 2 (`hn...`) | high memory |
| `nint` | 12 hours | 2 | interactive |
| `ga100`, `gl40`, `gh100` | 7 days | 38, 17, 16 | GPU |
| `vis` | 16 hours | 2 | |

`sacctmgr show assoc user=ext-joshim` gave account `u_datachallenge`, partitions `ncpu`, `nhm` (truncated in the output, presumably `nhmem`) and `nint`, QOS `normal` and `short`. No GPU partition is in that association.

Teammates on the same account: `ext-lynnc` (ClawBio pipeline), `bootj` (fable5.1 pipeline), `ext-rodrigf` (custom pipeline). Their jobs request up to 32 CPUs and 600 to 800 GB.

## The container launcher (from `env/README.md`)

- Script: `env/R-4.6.0` (`launcher` is a symlink to it). Image: `ghcr.io/franciscrickinstitute/babs-environments/bioconductor_docker:3.23-R-4.6.0-v1.14.0` (Bioconductor 3.23, R 4.6.0), run with Singularity on NEMO (`Singularity/3.11.3` module; images under `/flask/apps/containers/all-singularity-images`).
- "Do not run compute on the login node. Use `sbatch` for anything that runs over data. Short commands such as `--version` are fine."
- A job is submitted by passing the launcher to `sbatch`, with three variables set:

  ```bash
  cd <analysis-dir>
  BABS_DOTENV=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/env/.env \
  BABS_PROJECT_ROOT=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot \
  BABS_CMD=Rscript \
  sbatch --partition=<partition> --cpus-per-task=4 --mem=16G --time=04:00:00 \
    /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/env/R-4.6.0 analysis.R
  ```

- `BABS_CMD` chooses what runs in the container. Special values: `rstudio`, `shiny`, `jupyter`, `http`, `shell`, `debug`. Anything else is run as a command with the remaining arguments (`R`, `Rscript`, `python3`, `uv`, `bash`, `./run.sh`).
- The launcher sources `.env`, `.env.local`, `.env.$USER`, `.env.local.$USER` as shell code. Do not read `.env` or `.env.local`.
- It binds the project root, `/tmp` and the shared caches into the container, and runs with `--cleanenv`: only `SINGULARITYENV_*` variables pass in.
- `NUM_THREADS` defaults to 2 and is overridden by `SLURM_CPUS_PER_TASK` inside a job (for OpenMP, OpenBLAS and BiocParallel).
- Shared caches under `env/caches/` (`uv`, `renv`, `pip`), group-writable. Never run `uv cache clean`; use `uv cache prune`.
- Runtime state goes to `./.babs-launchers` in the directory the job is launched from.

## A working pattern (ClawBio pipeline, `results/clawbio_skill/GSE243292/`)

Submission, from its `actions_reasons_log.txt`:

```bash
cd $OUT && BABS_DOTENV=<proj>/env/.env BABS_PROJECT_ROOT=<proj> BABS_CMD=bash \
  sbatch --partition=ncpu --cpus-per-task=4 --mem=16G --time=02:00:00 \
  --output=logs/%x-00setup-%j.out <proj>/env/R-4.6.0 scripts/00_setup_env.sh
```

Environment setup ran as a job (3 min 46 s): `git clone` of ClawBio at a pinned commit, then `uv sync --frozen --python 3.12 --extra scrna --extra spatial`, plus model downloads. So compute nodes have internet access and `uv` works inside the container.

`scripts/common_env.sh`, sourced inside the container by every step:

```bash
export OUT=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/clawbio_skill/GSE243292
export DATA=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/data/GSE243292
export ENVDIR=$OUT/env
export CLAWBIO_DIR=$ENVDIR/ClawBio
export UV_CACHE_DIR=$ENVDIR/uv-cache
export UV_PYTHON_INSTALL_DIR=$ENVDIR/python
export UV_LINK_MODE=copy
export UV_PROJECT_ENVIRONMENT=$ENVDIR/venv
export NUMBA_CACHE_DIR=$ENVDIR/numba-cache
export MPLCONFIGDIR=$ENVDIR/mplconfig
export XDG_CACHE_HOME=$ENVDIR/xdg-cache
export PYTHONHASHSEED=0
export PYTHONPATH=$CLAWBIO_DIR
export OMP_NUM_THREADS=${SLURM_CPUS_PER_TASK:-${OMP_NUM_THREADS:-4}}
export MKL_NUM_THREADS=$OMP_NUM_THREADS
export OPENBLAS_NUM_THREADS=$OMP_NUM_THREADS
export NUMBA_NUM_THREADS=$OMP_NUM_THREADS
export PY=$ENVDIR/venv/bin/python
```

`scripts/run_step.sh`, the generic step runner:

```bash
#!/usr/bin/env bash
set -euo pipefail
source <OUT>/scripts/common_env.sh
hostname; date -u +%FT%TZ; echo "threads=$OMP_NUM_THREADS job=${SLURM_JOB_ID:-none}"
cd $OUT
$PY -u "$@"
date -u +%FT%TZ; echo STEP_DONE
```

Chaining: `sbatch --parsable --dependency=afterok:<prev> ...`.

## Traps teammates have already hit

- `--cleanenv` hides `SLURM_CPUS_PER_TASK` inside the container. One job reserved 32 CPUs and used 4. The fix was `${SLURM_CPUS_PER_TASK:-${OMP_NUM_THREADS:-4}}` together with the launcher exporting `SINGULARITYENV_OMP_NUM_THREADS`.
- A dependency set through the `SBATCH_DEPENDENCY` environment variable was not honoured through the launcher; three chained jobs started at once and failed. Pass `--dependency=` on the command line.
- ClawBio skills refuse to write into a non-empty output directory.
- Team rule on the share: no destructive actions (no `rm`, no `mv`).

## Resource use seen in teammates' logs

| Step | Cells | Request | Time |
|---|---|---|---|
| QC and doublets, one study | 122,606 | 8 CPUs, 96 GB | not recorded here |
| scVI embedding, one study | 113,888 | 16 CPUs, 160 GB | 52 min |
| QC, four studies merged | 813,010 | 16 CPUs, 600 GB | about 49 min |

## Data already prepared (custom pipeline, `results/skills_custom/TIER1/data_prep/<GSE>/`)

| Study | Nuclei | Donors | Prepared object | Author label columns in the sidecar |
|---|---|---|---|---|
| GSE263468 | 424,528 | 46 (243 samples; NeuN+ 259,454, All nuclei 165,074) | 4.3 GB | `Major_celltypes`, `author_annotation` |
| GSE243292 | 122,606 | 15 | 0.6 GB | `final_celltype` |
| GSE303823 | 87,470 | 20 | 1.2 GB | `cell.type`, three cluster columns |
| GSE284141 | 178,406 (pre-QC; 89,649 in the authors' object) | 16 | 1.4 GB | `seurat_clusters` |

Cell IDs are prefixed with the study (`GSE243292:AAACCTGAGAGCTTCT-1-I2`). Each folder has `prepare_summary.json` and `sample_metadata_harmonised.csv`. The four-study merge held 813,010 nuclei, 761,715 after QC.

## Cell typing dispatched by the three team pipelines

CellTypist in all three; Allen MapMyCells (`cell_type_mapper`, SEA-AD MTG taxonomy) in the custom pipeline; scANVI mentioned but not enabled. No Azimuth, SingleR or other reference mapper.
