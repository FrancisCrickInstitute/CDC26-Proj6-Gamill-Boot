#!/usr/bin/env bash
# Pin umap-learn < 0.6: umap-learn 0.6.0 rejects the non-contiguous knn_dists array that scanpy 1.12.5 passes (numba TypingError).
set -euo pipefail
O=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/TIER1_TIER2_nobig
uv pip install --python $O/env/py/bin/python "umap-learn>=0.5.7,<0.6"
uv pip freeze --python $O/env/py/bin/python > $O/env/python_requirements_frozen.txt
grep -E "^(umap-learn|pynndescent|numba|scanpy)==" $O/env/python_requirements_frozen.txt
$O/env/py/bin/python -c "import numpy as np, scanpy as sc, anndata as ad; a=ad.AnnData(np.random.default_rng(0).poisson(1,(500,50)).astype(np.float32)); sc.pp.pca(a, n_comps=10); sc.pp.neighbors(a); sc.tl.umap(a); sc.tl.leiden(a, flavor=\"igraph\", n_iterations=2, directed=False); print(\"neighbors+umap+leiden OK\")"
