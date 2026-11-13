#!/usr/bin/env bash
# Build the analysis environment inside the container: R packages (env/Rlib) and a uv Python venv (env/py).
set -euo pipefail
O=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/TIER1_TIER2_nobig
cd $O/env
echo "== Python venv"
uv venv --python 3.12 $O/env/py
uv pip install --python $O/env/py/bin/python "scanpy>=1.11,<1.13" "anndata>=0.11" "scvi-tools>=1.3" scikit-misc harmonypy "scib-metrics>=0.5" celltypist h5py igraph leidenalg matplotlib seaborn pandas numpy scipy pyarrow
uv pip freeze --python $O/env/py/bin/python > $O/env/python_requirements_frozen.txt
$O/env/py/bin/python -c "import scanpy, anndata, scvi, celltypist, harmonypy, scib_metrics, torch; print(scanpy.__version__, anndata.__version__, scvi.__version__, celltypist.__version__, torch.__version__, torch.cuda.is_available())"
echo "== R packages"
Rscript $O/scripts/00_install_R.R
echo "== DONE"
