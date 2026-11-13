#!/usr/bin/env bash
# STEP 00d - repair of the environment built on 2026-11-12.
# pyarrow was left unpinned and resolved to 26.0.1, which refuses to import with numpy 1.26.4
# (required by tensorflow 2.17). Pin pyarrow to a release that supports numpy 1.x. Nothing else may
# change: the frozen environment is diffed before and after.
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/azimuth_panhuman/scripts/common_env.sh
hostname; date -u +%FT%TZ
cd $OUT
cp -n $ENVDIR/requirements_frozen.txt $ENVDIR/requirements_frozen_before_pyarrow_fix.txt
uv pip install --no-cache --python $PY -r $OUT/scripts/requirements_pinned.txt
uv pip freeze --python $PY > $ENVDIR/requirements_frozen.txt
echo "--- diff of the frozen environment, before -> after (expected: pyarrow only)"
diff $ENVDIR/requirements_frozen_before_pyarrow_fix.txt $ENVDIR/requirements_frozen.txt || true
echo "--- end diff"
$PY - <<'PYEOF'
import os
import numpy, pandas, pyarrow, tensorflow, keras, sklearn, scipy, anndata, h5py, panhumanpy
print("numpy", numpy.__version__, "| pandas", pandas.__version__, "| pyarrow", pyarrow.__version__,
      "| tensorflow", tensorflow.__version__, "| keras", keras.__version__, "| scikit-learn", sklearn.__version__,
      "| scipy", scipy.__version__, "| anndata", anndata.__version__, "| h5py", h5py.__version__,
      "| panhumanpy", panhumanpy.__version__)
df = pandas.DataFrame({"a": ["x", None, "z"], "b": [0.5, 1.0, 0.25], "c": [True, False, True], "d": [1, 2, 3]})
p = os.path.join(os.environ["ENVDIR"], "parquet_selftest.parquet")
df.to_parquet(p, index=False)
back = pandas.read_parquet(p)
assert back.equals(df), "parquet round trip changed the data"
os.remove(p)
print("parquet round trip OK")
PYEOF
date -u +%FT%TZ; echo STEP_DONE
