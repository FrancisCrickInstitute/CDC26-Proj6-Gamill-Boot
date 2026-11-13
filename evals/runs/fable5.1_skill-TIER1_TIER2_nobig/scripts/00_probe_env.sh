#!/usr/bin/env bash
# Probe the container: python, uv, R packages, GPU, network. Run via launcher with BABS_CMD=bash.
hostname; date -Is
echo "== python"; which python3; python3 --version
echo "== uv"; which uv && uv --version
echo "== R"; R --version | head -1
Rscript /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/TIER1_TIER2_nobig/scripts/00_probe_pkgs.R
echo "== GPU"; nvidia-smi -L 2>&1 | head -3
echo "== network"
curl -sS -o /dev/null -w "pypi %{http_code}\n" --max-time 15 https://pypi.org/simple/scanpy/
curl -sS -o /dev/null -w "celltypist %{http_code}\n" --max-time 15 https://celltypist.cog.sanger.ac.uk/models/models.json
echo "== cpus"; nproc; free -g | head -2
