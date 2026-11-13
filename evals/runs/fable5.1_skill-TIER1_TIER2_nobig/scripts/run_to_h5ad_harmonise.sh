#!/usr/bin/env bash
# Driver (inside container): R-extracted study -> raw h5ad -> obs inspection -> harmonised h5ad. Usage: run_to_h5ad_harmonise.sh <GSE>
set -euo pipefail
O=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/TIER1_TIER2_nobig
P=$O/env/py/bin/python
$P $O/scripts/01_load_to_h5ad.py $1
$P $O/scripts/01_inspect_obs.py $1
$P $O/scripts/02a_harmonise_metadata.py $1
