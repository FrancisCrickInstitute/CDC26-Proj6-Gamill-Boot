#!/usr/bin/env bash
# Copy the result tables the figures read into report/data/, so that the figures can be rebuilt
# from the report folder alone. Every source is a local copy that the analysis agent itself wrote
# back from NEMO (results/sort_audit/fasttrack/<folder>/). Nothing here computes anything.
# Run from anywhere: bash report/figures/scripts/00_collect_data.sh
set -euo pipefail
PKG="$(cd "$(dirname "$0")/../../.." && pwd)"
FT="$PKG/fasttrack"
D="$PKG/report/data"
mkdir -p "$D"/{f1,f4,f5,f3,f6,f8}

copy() {  # copy <source> <dest dir>; skip quietly (with a note) if the analysis has not written it yet
  if [ -e "$1" ]; then cp -p "$1" "$2"/; else echo "not yet available: $1" >&2; fi
}

# F1 harvest
copy "$FT/harvest/match_counts.tsv" "$D/f1"
copy "$FT/harvest/dropped_cells_profile.tsv" "$D/f1"
copy "$FT/harvest/vocab_to_class.tsv" "$D/f1"

# F4 mapping and concordance (tidy exports, run real_r1)
for f in cell_mapping_summary.tsv per_class_jaccard_vs_authors.tsv summary_metrics_vs_authors.tsv \
         transitions_author_label.tsv cell_accounting_vs_authors.tsv contrasts_vs_authors.tsv \
         summary_metrics_between_labellings.tsv sensitivity_azimuth_unplaced_kept_summary.tsv; do
  copy "$FT/concordance/$f" "$D/f4"
done
copy "$FT/concordance/results/real_r1/source_coverage.tsv" "$D/f4"

# F5 positive sort test (custom team's per-cell MapMyCells, >= 300 genes, unless named otherwise)
copy "$FT/positive/headline_paired_subclass.tsv" "$D/f5"
P="$FT/positive/tables/cus/g300"
cp -p "$P/paired/positive_control.tsv" "$D/f5/positive_control_cus_g300.tsv"
cp -p "$FT/positive/tables/f2/g300/paired/positive_control.tsv" "$D/f5/positive_control_f2_g300.tsv"
cp -p "$P/paired/pathology_subclass_10x.tsv" "$D/f5/pathology_subclass_10x_cus_g300.tsv"
cp -p "$P/paired/presence_subclass_10x.tsv" "$D/f5/presence_subclass_10x_cus_g300.tsv"
cp -p "$P/pool/known_answer_frontal_10x_subclass_vs_paired_10x.tsv" "$D/f5/"
cp -p "$P/pool/pool_display_frontal_10x_subclass.tsv" "$D/f5/"
cp -p "$P/pool/pool_deviation_frontal_10x_subclass.tsv" "$D/f5/"
cp -p "$P/pool/pool_summary.json" "$D/f5/pool_summary_cus_g300.json"

# F3 negative sort test, F6 profiles, F8 neighbourhood: tidy tables, as each lands
if [ -d "$FT/negative/tidy" ]; then cp -p "$FT/negative/tidy/"*.tsv "$D/f3/" 2>/dev/null || true; fi
copy "$FT/negative/REPORT.md" "$D/f3"
for f in rbfox3_by_subtype.tsv similarity_matrix.tsv verdicts_by_subtype.tsv REPORT.md; do
  copy "$FT/profiles/$f" "$D/f6"
done
for f in rbfox3_rank_consistency.tsv headline_matches.tsv; do copy "$FT/profiles/tables/$f" "$D/f6"; done
if [ -d "$FT/neighbourhood" ]; then
  for f in "$FT/neighbourhood/"*.tsv "$FT/neighbourhood/REPORT.md"; do copy "$f" "$D/f8"; done
fi
echo "collected into $D"
