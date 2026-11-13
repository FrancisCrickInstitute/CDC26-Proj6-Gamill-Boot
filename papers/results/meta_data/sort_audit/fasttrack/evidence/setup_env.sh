#!/usr/bin/env bash
# Build F7's venv INSIDE the container (job): system python 3.12, packages pinned in requirements_frozen.txt
# (the set the synthetic test passed with on the Mac), then run the synthetic test on the cluster.
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/evidence/scripts/common_env.sh
hostname; date -u +%FT%TZ
cd $OUT
uv --version
if [ ! -x $PY ]; then uv venv --python /usr/bin/python3 $ENVDIR/venv; fi
VIRTUAL_ENV=$ENVDIR/venv uv pip install -r scripts/requirements_frozen.txt
VIRTUAL_ENV=$ENVDIR/venv uv pip freeze > $ENVDIR/requirements_installed.txt
$PY -c "import scanpy, anndata, h5py, skimage; from importlib.metadata import version as v; print('scanpy', v('scanpy'), 'anndata', v('anndata'), 'h5py', v('h5py'), 'scikit-image', v('scikit-image'))"
mkdir -p $OUT/test_synthetic
$PY -u scripts/tests/test_evidence.py $OUT/test_synthetic/run_$(date -u +%Y%m%dT%H%M%S)
date -u +%FT%TZ; echo STEP_DONE
