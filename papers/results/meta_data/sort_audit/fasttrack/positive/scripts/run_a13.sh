#!/usr/bin/env bash
# Rerun of the positive control on A13's SEA-AD label-to-class table (supertype reading), custom team's and F2's
# MapMyCells labels, and the check that no neuronal result moves. Old outputs are copied to f1_provisional/ first.
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/positive/scripts/common_env.sh
cd $OUT
hostname; date -u +%FT%TZ
A13=ref/a13_seaad_mtg_label_to_class.tsv
md5sum $A13 $HARVEST/cells.tsv.gz $MMC/labels.tsv.gz
for src in cus f2; do
  for qc in g300 g500 g300_p50; do
    d=f1_provisional/tables/$src/$qc/paired
    if [[ ! -e $d ]]; then mkdir -p $d; cp -p tables/$src/$qc/paired/* $d/; fi
  done
done
for src in cus f2; do
  D=tables/a13/$src
  mkdir -p $D
  if [[ $src == cus ]]; then
    $PY -u scripts/01_counts.py --cells $HARVEST/cells.tsv.gz --source cus --a13-table $A13 --out $D/counts.tsv.gz --qc-out $D/qc_accounting.tsv
  else
    $PY -u scripts/01_counts.py --cells $HARVEST/cells.tsv.gz --source f2 --f2-labels $MMC/labels.tsv.gz --a13-table $A13 --out $D/counts.tsv.gz --qc-out $D/qc_accounting.tsv
  fi
  for qc in g300 g500 g300_p50; do
    $PY -u scripts/02_paired.py --counts $D/counts.tsv.gz --qc $qc --outdir $D/$qc/paired --levels class,subclass,supertype
  done
done
$PY -u scripts/06_compare_a13.py --old f1_provisional/tables --new tables/a13 --out tables/a13
date -u +%FT%TZ; echo STEP_DONE
