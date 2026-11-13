#!/usr/bin/env bash
# One command: regenerate every figure and table from the analyses' tables, assemble report.md, render
# report.html (self-contained) and report.pdf, and check both.
#   scripts/build_report.sh            full build
#   scripts/build_report.sh --test     run the section scripts on the synthetic tables in scripts/test_data/
#                                      (writes only under build/test_out/; never touches the report)
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
REPORT=$(cd "$HERE/.." && pwd)
PY="$REPORT/.venv/bin/python"
if [ ! -x "$PY" ]; then
  echo "creating the Python environment (uv) from scripts/requirements.txt"
  uv venv "$REPORT/.venv" --python 3.12
  uv pip install --python "$PY" -r "$HERE/requirements.txt"
fi
cd "$HERE"

SECTIONS="s1_design s3_structure s4_clustering s5_composition s6_de s7_claims"
key_of() {
  case "$1" in
    s3_structure) echo B1 ;; s4_clustering) echo B4 ;; s5_composition) echo B3 ;; s6_de) echo B2 ;;
    s7_claims) echo B5 ;; *) echo "" ;;
  esac
}

if [ "${1:-}" = "--test" ]; then
  # Each section's test writes only under build/test_out/<script>/ and clears only that folder.
  # Optional second argument: one section script name (e.g. s6_de) to test alone.
  export REPORT_TEST_MODE=1
  ONLY=${2:-}
  for s in $SECTIONS; do
    [ -n "$ONLY" ] && [ "$s" != "$ONLY" ] && continue
    [ -f "$s.py" ] || { echo "skip $s (no script)"; continue; }
    rm -rf "$REPORT/build/test_out/$s"
    echo "== test $s"
    REPORT_TEST_SECTION="$s" "$PY" "$s.py"
  done
  echo "test outputs: build/test_out/<script>/"
  exit 0
fi

# generated outputs are rebuilt from scratch every time
rm -rf "$REPORT/build/fragments" "$REPORT/build/values" "$REPORT/build/sources" "$REPORT/build/verdicts" \
  "$REPORT/build/status" "$REPORT/build/plotdata"
mkdir -p "$REPORT/build/status"
rm -f "$REPORT"/figures/*.png "$REPORT"/figures/*.svg "$REPORT"/tables/*.tsv
for s in $SECTIONS; do
  key=$(key_of "$s")
  if [ -f "$s.py" ]; then
    echo "== $s"
    if ! "$PY" "$s.py"; then
      if [ -n "$key" ] && [ "$("$PY" -c "import json;print(json.load(open('analyses.json'))['$key']['included'])")" = "True" ]; then
        echo "WARNING: $s.py FAILED although $key is included: its section is rendered as a placeholder this time" >&2
        echo "$s" >> "$REPORT/build/status/failed_scripts.txt"
      else
        echo "WARNING: $s.py failed; $key is not included yet, so its section stays a placeholder" >&2
      fi
      "$PY" pending.py "$key"
    fi
  else
    echo "== $s: no script yet; placeholder for $key"
    "$PY" pending.py "$key"
  fi
done
"$PY" s0_summary.py
"$PY" provenance.py
"$PY" appendix.py
"$PY" assemble.py
"$PY" render.py
"$PY" check_outputs.py
