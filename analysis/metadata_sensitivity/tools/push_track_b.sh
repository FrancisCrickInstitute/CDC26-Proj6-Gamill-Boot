#!/usr/bin/env bash
# Copy Track B's records and code into its own clone of the project repository and push
# them to branch `metadata-sensitivity`, folder `analysis/metadata_sensitivity/`.
#
# Track B never uses the shared clone at /Users/mj/Documents/CDC26-Proj6-Gamill-Boot,
# which belongs to the Track A session (see COORDINATION.md).
#
# Usage: tools/push_track_b.sh "commit message"
set -euo pipefail

PKG=$(cd "$(dirname "$0")/.." && pwd)
CLONE=/Users/mj/Documents/CDC26-Proj6-Gamill-Boot-trackB
DEST=$CLONE/analysis/metadata_sensitivity
MSG=${1:?commit message required}

python3 "$PKG/tools/archive_track_b.py"

mkdir -p "$DEST/docs/context" "$DEST/docs/prompts" "$DEST/tools" "$DEST/analyses"
cp "$PKG/docs/log-track-b.md" "$DEST/docs/log.md"
cp "$PKG/docs/context/fast-analyses-context.md" "$PKG/docs/context/project-context.md" \
   "$PKG/docs/context/nemo-facts.md" "$DEST/docs/context/"
cp "$PKG/docs/context/user-requests-track-b.md" "$DEST/docs/context/user-requests.md"
rsync -a --delete "$PKG/docs/prompts/track-b/" "$DEST/docs/prompts/"
rsync -a --delete "$PKG/docs/handbacks/track-b/" "$DEST/docs/handbacks/"
cp "$PKG/tools/archive_track_b.py" "$PKG/tools/push_track_b.sh" "$DEST/tools/"

# Each Track B agent's folder: code, small tables, figures and reports only.
for d in "$PKG"/analyses/metadata_* "$PKG"/analyses/report "$PKG"/analyses/review "$PKG"/analyses/slides; do
  [ -d "$d" ] || continue
  rsync -a --delete --max-size=5m \
    --exclude '.venv/' --exclude 'env/' --exclude '__pycache__/' --exclude '*.pyc' \
    --exclude '.DS_Store' --exclude '*.h5ad' --exclude '*.parquet' --exclude '.babs-launchers/' \
    "$d/" "$DEST/analyses/$(basename "$d")/"
done

cd "$CLONE"
# The pattern is split into adjacent quoted pieces so that this file does not match itself.
if grep -r -I -l -i -E 'g''hp_|git''hub_pat_|sk''-ant-|PRIVATE'' KEY|Bearer [A-Za-z0-9._-]{20,}' analysis/metadata_sensitivity; then
  echo "possible secret found; not committing" >&2
  exit 1
fi
git add -A analysis/metadata_sensitivity
if git diff --cached --quiet; then
  echo "nothing to commit"
  exit 0
fi
git commit -q -m "$MSG"
git push -q -u origin metadata-sensitivity
git log --oneline -1
