#!/usr/bin/env bash
# STEP 00 - build the Python environment inside the BABS container (runs as a SLURM job), fetch the
# Pan-human Azimuth v1 weights through the package's own loader, then inspect the four inputs.
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/azimuth_panhuman/scripts/common_env.sh
hostname; date -u +%FT%TZ; echo "threads=$OMP_NUM_THREADS"
which uv python3 curl || true
uv --version
cd $OUT
if [ ! -x "$PY" ]; then
  uv venv --python 3.12 $ENVDIR/venv
fi
uv pip install --python $PY -r $OUT/scripts/requirements_pinned.txt
uv pip freeze --python $PY > $ENVDIR/requirements_frozen.txt
echo "frozen packages: $(wc -l < $ENVDIR/requirements_frozen.txt)"
grep -i -E "^(panhumanpy|tensorflow|keras|numpy|pandas|scipy|scikit-learn|anndata|h5py|pyarrow|umap-learn)==" $ENVDIR/requirements_frozen.txt
$PY -u $OUT/scripts/00b_fetch_model.py
$PY -u $OUT/scripts/01_inspect_inputs.py
du -sh $ENVDIR/venv $ENVDIR/python $ENVDIR/uv-cache $ENVDIR/home 2>/dev/null || true
echo "setup finished"; date -u +%FT%TZ
