#!/usr/bin/env bash
# STEP 00 - what the container and the node offer. Reads nothing from any dataset.
set -uo pipefail
echo "== python"; "$PY" -c "import anndata, h5py, pandas, scipy, numpy, yaml; print(anndata.__version__, h5py.__version__, pandas.__version__, scipy.__version__, numpy.__version__, yaml.__version__)"
echo "== R"; Rscript -e 'cat(R.version.string, "\n"); for (p in c("Matrix","SeuratObject","Seurat","rhdf5","hdf5r","data.table")) cat(p, requireNamespace(p, quietly=TRUE), if (requireNamespace(p, quietly=TRUE)) as.character(packageVersion(p)) else "", "\n"); print(.libPaths())'
echo "== node /tmp"; df -h /tmp | tail -1; echo "TMPDIR=${TMPDIR:-unset}"
echo "== memory"; free -g | head -2
echo "== tar"; tar --version | head -1
echo "== project space"; df -h /nemo/project/proj-datachallenge | tail -1
