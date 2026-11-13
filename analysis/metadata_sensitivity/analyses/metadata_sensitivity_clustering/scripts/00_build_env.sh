#!/usr/bin/env bash
# Build B4's own Python environment under $OUT/env (inside the container, as a job).
# Versions follow the custom team's frozen environment (scanpy 1.11.5, harmonypy 2.1.0, igraph 1.0.0, leidenalg 0.12.0,
# pynndescent 0.7.0, umap-learn 0.5.12, scikit-misc 0.5.3) except scipy, held below 1.17 because scipy 1.17 broke
# scanpy 1.11.5 twice in that team's run (getnnz removed; slack entries in obsp after neighbors).
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_clustering/scripts/common_env.sh
hostname; date -u +%FT%TZ
mkdir -p $ENVDIR
cd $ENVDIR
uv --version
uv venv --python 3.12 $ENVDIR/venv
uv pip install --python $ENVDIR/venv/bin/python \
  "scanpy==1.11.5" "anndata<0.13" "harmonypy==2.1.0" "igraph==1.0.0" "leidenalg==0.12.0" "pynndescent==0.7.0" \
  "umap-learn==0.5.12" "scikit-misc==0.5.3" "scipy>=1.15,<1.17" "numpy<2.4" "pandas<3" "scikit-learn" \
  "pyarrow" "h5py" "matplotlib" "faiss-cpu" "threadpoolctl"
$ENVDIR/venv/bin/python - <<'EOF'
import inspect
import numpy, scipy, pandas, sklearn, scanpy, anndata, harmonypy, igraph, leidenalg, pynndescent, umap, skmisc, h5py, faiss
for m in (numpy, scipy, pandas, sklearn, scanpy, anndata, harmonypy, igraph, leidenalg, pynndescent, umap, h5py):
    print(m.__name__, getattr(m, "__version__", "?"))
print("faiss", faiss.__version__)
print("harmonypy.run_harmony", inspect.signature(harmonypy.run_harmony))
EOF
uv pip freeze --python $ENVDIR/venv/bin/python > $ENVDIR/requirements_frozen.txt
date -u +%FT%TZ; echo STEP_DONE
