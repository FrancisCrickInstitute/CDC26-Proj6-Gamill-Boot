#!/bin/bash
# Track A: copy the package into the shared clone on branch sort-audit-package, leaving Track B's parts out.
set -e
PKG=/Users/mj/Documents/Opencode/cdc26-sort-audit
cd /Users/mj/Documents/CDC26-Proj6-Gamill-Boot
test "$(git branch --show-current)" = "sort-audit-package"
rsync -a --delete --exclude '.DS_Store' --exclude '__pycache__' --exclude '.venv' --exclude '.snakemake' \
  --exclude '.pytest_cache' --exclude '.hypothesis' --exclude '/analyses/' --exclude '/docs/log-track-b.md' \
  --exclude '/docs/prompts/track-b/' --exclude '/docs/context/fast-analyses-context.md' \
  --exclude '/tools/*track_b*' --exclude '/tools/*track-b*' --exclude '/fasttrack/*/ref/' --max-size=5m \
  --delete-excluded "$PKG/" papers/results/meta_data/sort_audit/
git add -A papers/results/meta_data/sort_audit
git status --short | head -20
