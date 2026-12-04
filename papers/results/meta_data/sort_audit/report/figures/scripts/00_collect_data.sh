#!/usr/bin/env bash
# Copy the result tables the figures read into report/data/, so that the figures can be rebuilt
# from the report folder alone. Every source is a local copy that the analysis agent itself wrote
# back from NEMO (results/sort_audit/fasttrack/<folder>/). Nothing here computes anything.
#
#   bash report/figures/scripts/00_collect_data.sh            # every analysis
#   bash report/figures/scripts/00_collect_data.sh f3 f6      # only the named ones (f1 f4 f5 f3 f6 f8)
set -euo pipefail
PKG="$(cd "$(dirname "$0")/../../.." && pwd)"
FT="$PKG/fasttrack"
D="$PKG/report/data"
WANT="${*:-f1 f4 f5 f3 f6 f8}"
want() { [[ " $WANT " == *" $1 "* ]]; }
mkdir -p "$D"/{f1,f4,f5,f3,f6,f8}

copy() {  # copy <source> <dest dir>; skip with a note if the analysis has not written it yet
  if [ -e "$1" ]; then cp -p "$1" "$2"/; else echo "not yet available: $1" >&2; fi
}

if want f1; then  # F1 harvest
  copy "$FT/harvest/match_counts.tsv" "$D/f1"
  copy "$FT/harvest/dropped_cells_profile.tsv" "$D/f1"
  copy "$FT/harvest/vocab_to_class.tsv" "$D/f1"
fi

if want f4; then  # F4 mapping and concordance (tidy exports at the top of its folder: the current run)
  for f in cell_mapping_summary.tsv per_class_jaccard_vs_authors.tsv summary_metrics_vs_authors.tsv \
           transitions_author_label.tsv cell_accounting_vs_authors.tsv contrasts_vs_authors.tsv \
           summary_metrics_between_labellings.tsv sensitivity_azimuth_unplaced_kept_summary.tsv \
           diff_vs_f1_provisional.tsv diff_summary_vs_f1_provisional.tsv class_changes.tsv REPORT.md; do
    copy "$FT/concordance/$f" "$D/f4"
  done
  copy "$FT/concordance/microglia_readings.tsv" "$D/f4"
  # source_coverage.tsv is written only in the run folder: take the A13 run's (real_r2_a13)
  copy "$FT/concordance/results/real_r2_a13/source_coverage.tsv" "$D/f4"
fi

if want f5; then  # F5 positive sort test (custom team's per-cell MapMyCells, >= 300 genes, unless named otherwise)
  copy "$FT/positive/headline_paired_subclass.tsv" "$D/f5"
  P="$FT/positive/tables/cus/g300"
  # positive control: F5's rerun on A13's class tables (section 9 of its report); neuronal tables were unchanged by it
  cp -p "$FT/positive/tables/a13/cus/g300/paired/positive_control.tsv" "$D/f5/positive_control_cus_g300.tsv"
  cp -p "$FT/positive/tables/a13/f2/g300/paired/positive_control.tsv" "$D/f5/positive_control_f2_g300.tsv"
  copy "$FT/positive/tables/a13/positive_control_f1_vs_a13.tsv" "$D/f5"
  copy "$FT/positive/tables/a13/neuronal_unchanged_check.tsv" "$D/f5"
  cp -p "$P/paired/pathology_subclass_10x.tsv" "$D/f5/pathology_subclass_10x_cus_g300.tsv"
  cp -p "$P/paired/presence_subclass_10x.tsv" "$D/f5/presence_subclass_10x_cus_g300.tsv"
  cp -p "$P/pool/known_answer_frontal_10x_subclass_vs_paired_10x.tsv" "$D/f5/"
  cp -p "$P/pool/pool_display_frontal_10x_subclass.tsv" "$D/f5/"
  cp -p "$P/pool/pool_deviation_frontal_10x_subclass.tsv" "$D/f5/"
  cp -p "$P/pool/pool_summary.json" "$D/f5/pool_summary_cus_g300.json"
fi

if want f3; then  # F3 negative sort test: its tidy tables, consensus counts and report
  [ -d "$FT/negative/tidy" ] && cp -p "$FT/negative/tidy/"*.tsv "$D/f3/"
  # the status sensitivities (job 63973544; F3 REPORT.md section 3.2): named so that a missing one is reported
  for f in status_sensitivity.tsv status_sensitivity_detection.tsv status_full_vs_primary_check.tsv; do
    copy "$FT/negative/tidy/$f" "$D/f3"
  done
  copy "$FT/negative/tidy/README.md" "$D/f3"
  [ -e "$FT/negative/results/a13/labels/consensus.tsv" ] && cp -p "$FT/negative/results/a13/labels/consensus.tsv" "$D/f3/consensus_a13.tsv"
  copy "$FT/negative/REPORT.md" "$D/f3"
fi

if want f6; then  # F6 profiles and RBFOX3
  for f in rbfox3_by_subtype.tsv rbfox3_by_class.tsv rbfox3_sorted_vs_unsorted.tsv rbfox3_vs_capture.tsv rbfox3_vs_capture_by_subclass.tsv \
           similarity_matrix.tsv verdicts_by_subtype.tsv REPORT.md; do
    copy "$FT/profiles/$f" "$D/f6"
  done
  for f in rbfox3_rank_consistency.tsv headline_matches.tsv; do copy "$FT/profiles/tables/$f" "$D/f6"; done
fi

if want f8 && [ -d "$FT/neighbourhood" ]; then  # F8 label-free neighbourhood check
  N="$FT/neighbourhood"
  # E1 to E3 (labels/) keep their names; E4, the depth-capped embedding (labels_cap/, milo_cap/), gets _cap
  for f in chandelier_verdict.tsv subclass_summary.tsv shuffle_labels.tsv agreement.tsv loss_groups.tsv \
           chandelier_summary_calibration.tsv chandelier_by_unit_depth.tsv loss_groups_by_unit_depth.tsv \
           describe_groups.tsv; do
    copy "$N/labels/$f" "$D/f8"
  done
  for f in chandelier_verdict subclass_summary shuffle_labels agreement; do
    [ -e "$N/labels_cap/$f.tsv" ] && cp -p "$N/labels_cap/$f.tsv" "$D/f8/${f}_cap.tsv"
  done
  copy "$N/milo/diagnostics.json" "$D/f8"
  [ -e "$N/milo_cap/diagnostics.json" ] && cp -p "$N/milo_cap/diagnostics.json" "$D/f8/diagnostics_cap.json"
  for f in REPORT.md RULES.md report_tables.md; do copy "$N/$f" "$D/f8"; done
fi
echo "collected ($WANT) into $D"
