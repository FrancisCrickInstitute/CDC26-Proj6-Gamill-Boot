#!/usr/bin/env bash
# Smoke test on NEMO with the synthetic table (test/), so the container environment is checked before real data.
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/positive/scripts/common_env.sh
cd $OUT
hostname; date -u +%FT%TZ
D=test/smoke_out
mkdir -p $D
$PY -c "import numpy, pandas, scipy; print('numpy', numpy.__version__, 'pandas', pandas.__version__, 'scipy', scipy.__version__)"
$PY -u scripts/01_counts.py --cells test/cells_planted.tsv.gz --source cus --out $D/counts.tsv.gz --qc-out $D/qc_accounting.tsv
$PY -u scripts/02_paired.py --counts $D/counts.tsv.gz --qc g300 --outdir $D/g300/paired --levels class,subclass
$PY -u scripts/03_pool.py --counts $D/counts.tsv.gz --qc g300 --paired-dir $D/g300/paired --outdir $D/g300/pool --levels subclass
$PY -u scripts/01_counts.py --cells test/cells_planted.tsv.gz --source f2 --f2-labels test/f2labels_planted.tsv.gz --out $D/counts_f2.tsv.gz --qc-out $D/qc_f2.tsv
date -u +%FT%TZ; echo STEP_DONE
