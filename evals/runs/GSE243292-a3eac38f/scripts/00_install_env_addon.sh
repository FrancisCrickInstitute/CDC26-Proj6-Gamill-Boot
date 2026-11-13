#!/bin/bash
# Add-on install: scikit-image (needed by scanpy scrublet automatic threshold). Updates the lock file.
set -euo pipefail
cd /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/GSE243292
uv pip install --python env/.venv/bin/python scikit-image
uv pip freeze --python env/.venv/bin/python > env/python_requirements.lock.txt
grep -i scikit env/python_requirements.lock.txt
echo INSTALL_DONE
