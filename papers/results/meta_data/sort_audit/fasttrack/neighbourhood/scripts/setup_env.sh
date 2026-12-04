#!/usr/bin/env bash
# Build F8's venv INSIDE the container (job): the container's python 3.12, packages pinned in requirements.txt.
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/neighbourhood/scripts/common_env.sh
hostname; date -u +%FT%TZ
cd $OUT
uv --version
/usr/bin/python3 --version
if [ ! -x $PY ]; then uv venv --python /usr/bin/python3 $ENVDIR/venv; fi
VIRTUAL_ENV=$ENVDIR/venv uv pip install -r scripts/requirements.txt
VIRTUAL_ENV=$ENVDIR/venv uv pip freeze > $ENVDIR/requirements_installed.txt
$PY -c "from importlib.metadata import version as v; print(*[f'{p} {v(p)}' for p in ['scanpy','anndata','harmonypy','scikit-misc','scikit-learn','numpy','scipy','pandas','h5py']], sep='; ')"
date -u +%FT%TZ; echo STEP_DONE
