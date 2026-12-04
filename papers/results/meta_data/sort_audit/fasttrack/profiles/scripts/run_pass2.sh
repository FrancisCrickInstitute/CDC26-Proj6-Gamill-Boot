#!/usr/bin/env bash
# F6 pass 2, inside the container: labels from F1's harvested table, pseudobulks, library table,
# gene categories. Usage: bash scripts/run_pass2.sh
set -euo pipefail
source /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/profiles/scripts/common_env.sh
cd $OUT
hostname; date -u +%FT%TZ; echo "threads=$OMP_NUM_THREADS"
STUDIES="GSE263468 GSE243292 GSE303823 GSE284141 GSE138852 GSE287652"
H=$PROJ/results/sort_audit/fasttrack/harvest
$PY -u scripts/00b_harvest_labels.py --harvest $H/cells.tsv.gz --studies $STUDIES --first-pass work/pb \
  --outdir work/labels --classmap work/classmap_harvest.tsv --report work/labels_report.json
for s in $STUDIES; do
  $PY -u scripts/01_pseudobulk.py --study $s --labels-tsv work/labels/$s.tsv.gz --outdir work/pb_harvest/$s
done
$PY -u scripts/00c_library_table.py --pbdir work/pb_harvest --harvest $H/cells.tsv.gz \
  --classmap-in work/classmap_harvest.tsv --out-libraries work/libraries.tsv --out-classmap work/classmap.tsv
$PY -u scripts/00d_gene_categories.py --pbdir work/pb_harvest --hgnc ref/hgnc_complete_set.txt \
  --ieg config/ieg_stress_genes.tsv --out work/gene_categories.tsv
date -u +%FT%TZ; echo STEP_DONE
