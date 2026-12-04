#!/usr/bin/env bash
# STEP 00 - F4's tests and a synthetic demo run, in the container, with the Python used for the real run.
# usage: 00_tests.sh <run-tag> <workers>
# inputs: code/*.py   outputs: runs/tests_<tag>/{tests.txt, synthetic/, demo/}
set -uo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/concordance/code/scripts/common_env.sh
TAG=${1:?run tag}; WORKERS=${2:-4}
RUN=$OUT/runs/tests_$TAG
step_start "00 tests ($TAG)"
mkdir -p "$RUN"
cd "$CODE"
sha256sum *.py > "$RUN/code_sha256.txt"
"$PY" -c "import numpy, pandas, scipy, sklearn; print('numpy', numpy.__version__, 'pandas', pandas.__version__, 'scipy', scipy.__version__, 'sklearn', sklearn.__version__)"
"$PY" -u test_f4_concordance.py 2>&1 | tee "$RUN/tests.txt"
RC=${PIPESTATUS[0]}
echo "tests exit code: $RC"
"$PY" -u make_synthetic.py --out "$RUN/synthetic" --seed 1
mkdir -p "$RUN/synthetic/f2" && mv "$RUN/synthetic/f2_labels.tsv.gz" "$RUN/synthetic/f2/labels.tsv.gz" && echo ok > "$RUN/synthetic/f2/READY"
{ "$PY" -u f4_cell_mapping.py --cells "$RUN/synthetic/cells.tsv.gz" --f2-dir "$RUN/synthetic/f2" --out "$RUN/demo" \
  && "$PY" -u f4_trajectories.py --mapping "$RUN/demo/cell_mapping.tsv.gz" --out "$RUN/demo/trajectories" \
  && "$PY" -u f4_concordance.py --mapping "$RUN/demo/cell_mapping.tsv.gz" --out "$RUN/demo" --workers "$WORKERS"; } \
  > "$RUN/demo.log" 2>&1
RC2=$?
tail -5 "$RUN/demo.log"
if [ -f "$CODE/f4_report.py" ]; then
  "$PY" -u f4_report.py --tables "$RUN/demo" --out "$RUN/demo/report_auto.md" > "$RUN/report.log" 2>&1
  echo "report exit code: $?"
fi
echo "demo exit code: $RC2"
step_done
exit $(( RC || RC2 ))
