#!/bin/bash
# Add-on 2: pin umap-learn <0.6 (0.6.0 numba signatures reject the non-C-contiguous knn_dists scanpy 1.12.5 passes).
set -euo pipefail
cd /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/GSE243292
uv pip install --python env/.venv/bin/python "umap-learn>=0.5.7,<0.6"
uv pip freeze --python env/.venv/bin/python > env/python_requirements.lock.txt
grep -i -E "umap|numba|pynndescent" env/python_requirements.lock.txt
env/.venv/bin/python -c "import numpy as np, anndata as ad, scanpy as sc; x=ad.AnnData(np.random.rand(500,20).astype(np.float32)); sc.pp.pca(x, n_comps=10); sc.pp.neighbors(x); sc.tl.umap(x); print(\"neighbors+umap OK\")"
echo INSTALL_DONE
