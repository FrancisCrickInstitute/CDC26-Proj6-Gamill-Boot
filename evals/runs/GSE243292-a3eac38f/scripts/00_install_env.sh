#!/bin/bash
# Build the analysis environment inside the BABS Bioconductor 3.23 / R 4.6.0 container.
# Python: uv venv at env/.venv (system python 3.12). R: project library at env/Rlib.
set -euo pipefail
OUT=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/GSE243292
cd "$OUT"
uv venv --python /usr/bin/python3 env/.venv
uv pip install --python env/.venv/bin/python \
  "scanpy[leiden]>=1.11,<1.13" "anndata>=0.11" scikit-misc "harmonypy>=2" "celltypist>=1.7" \
  "scib-metrics>=0.5" igraph leidenalg matplotlib seaborn pandas numpy scipy h5py
uv pip freeze --python env/.venv/bin/python > env/python_requirements.lock.txt
env/.venv/bin/python -c "import scanpy, anndata, harmonypy, celltypist, scib_metrics; print(scanpy.__version__, anndata.__version__, celltypist.__version__)"
mkdir -p env/Rlib
Rscript -e ".libPaths(c(\"env/Rlib\", .libPaths())); options(Ncpus=4); BiocManager::install(c(\"scDblFinder\",\"SingleCellExperiment\",\"anndataR\",\"rhdf5\",\"BiocParallel\"), lib=\"env/Rlib\", update=FALSE, ask=FALSE); for (p in c(\"scDblFinder\",\"SingleCellExperiment\",\"anndataR\")) cat(p, as.character(packageVersion(p, lib.loc=\"env/Rlib\")), \"\\n\")"
Rscript -e ".libPaths(c(\"env/Rlib\", .libPaths())); ip <- installed.packages(lib.loc=\"env/Rlib\")[, c(\"Package\",\"Version\")]; write.table(ip, \"env/R_packages.lock.tsv\", sep=\"\\t\", row.names=FALSE, quote=FALSE)"
echo INSTALL_DONE
