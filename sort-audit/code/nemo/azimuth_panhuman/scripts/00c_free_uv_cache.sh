#!/usr/bin/env bash
# STEP 00c - remove this analysis's PRIVATE uv download cache (a duplicate of the venv, UV_LINK_MODE=copy).
# The project disk went to 99% full overnight; the cache is only needed to rebuild the venv.
# Guarded so that it can only ever remove the cache directory inside results/azimuth_panhuman.
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/azimuth_panhuman/scripts/common_env.sh
TARGET=/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/azimuth_panhuman/env/uv-cache
hostname; date -u +%FT%TZ
if [ "$UV_CACHE_DIR" != "$TARGET" ]; then echo "UV_CACHE_DIR ($UV_CACHE_DIR) is not the private cache; refusing"; exit 1; fi
if [ -L "$TARGET" ]; then echo "$TARGET is a symlink; refusing"; exit 1; fi
if find "$ENVDIR/venv" -type l -lname "$TARGET/*" -print -quit | grep -q .; then echo "venv links into the cache; refusing"; exit 1; fi
du -sh "$TARGET"
rm -rf -- "$TARGET"
echo "removed $TARGET"
$PY -c "import panhumanpy, tensorflow, anndata, pyarrow; print('venv still imports: panhumanpy', panhumanpy.__version__, '| tensorflow', tensorflow.__version__, '| anndata', anndata.__version__, '| pyarrow', pyarrow.__version__)"
date -u +%FT%TZ; echo STEP_DONE
