#!/usr/bin/env bash
# B3 step 0b, run INSIDE the container: a small Python environment for the figures (the Azimuth venv used for the
# other steps has no matplotlib). Uses the launcher's shared uv cache; installs into $OUT/env/py only.
set -euo pipefail
OUT=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_composition
export UV_PYTHON_INSTALL_DIR=$OUT/env/uv-python
export UV_LINK_MODE=copy
uv --version
uv venv --python 3.12 $OUT/env/py
uv pip install --python $OUT/env/py/bin/python "pandas==2.2.3" "numpy==2.1.3" "scipy==1.14.1" "matplotlib==3.9.2"
$OUT/env/py/bin/python -c "import pandas, numpy, scipy, matplotlib; print(pandas.__version__, numpy.__version__, scipy.__version__, matplotlib.__version__)"
echo SETUP_DONE
