#!/usr/bin/env bash
# Build B1's own Python environment under $OUT/env (inside the container, as a job).
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_structure/scripts/common_env.sh
hostname; date -u +%FT%TZ
mkdir -p $ENVDIR
cd $ENVDIR
uv --version
uv venv --python 3.12 $ENVDIR/venv
uv pip install --python $ENVDIR/venv/bin/python \
  "numpy<2.4" scipy pandas pyarrow h5py anndata scikit-learn matplotlib statsmodels pynndescent igraph leidenalg
$ENVDIR/venv/bin/python - <<'EOF'
import numpy, scipy, pandas, sklearn, matplotlib, statsmodels, h5py, anndata, pynndescent
for m in (numpy, scipy, pandas, sklearn, matplotlib, statsmodels, h5py, anndata, pynndescent):
    print(m.__name__, m.__version__)
EOF
uv pip freeze --python $ENVDIR/venv/bin/python > $ENVDIR/requirements_frozen.txt
date -u +%FT%TZ; echo STEP_DONE
