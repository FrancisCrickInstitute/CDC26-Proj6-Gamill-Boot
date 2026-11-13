#!/usr/bin/env bash
# Copy the tables the final slide reads into inputs_final/, with md5 sums, so the slide can be rebuilt exactly.
set -euo pipefail
A=$(cd "$(dirname "$0")/.." && pwd)
D=$A/slides/inputs_final
mkdir -p "$D"
cp "$A/metadata_structure/tables/covariate_ranking_wide.tsv"               "$D/B1_covariate_ranking_wide.tsv"
cp "$A/metadata_sensitivity_clustering/tables/EXC_custom/headline.tsv"     "$D/B4_EXC_custom_headline.tsv"
cp "$A/metadata_sensitivity_clustering/tables/EXC_fable/headline.tsv"      "$D/B4_EXC_fable_headline.tsv"
cp "$A/metadata_sensitivity_clustering/tables/ALL_custom/headline.tsv"     "$D/B4_ALL_custom_headline.tsv"
cp "$A/metadata_sensitivity_clustering/tables/ALL_custom/headline_libmatch.tsv" "$D/B4_ALL_custom_headline_libmatch.tsv"
cp "$A/metadata_sensitivity_composition/tables/corr_full.tsv"              "$D/B3_corr_full.tsv"
cp "$A/metadata_sensitivity_de/tables/full_de_exc.tsv"                     "$D/B2_full_de_exc.tsv"
cp "$A/metadata_sensitivity_de/tables/full_de_all.tsv"                     "$D/B2_full_de_all.tsv"
cp "$A/metadata_sensitivity_claims/tables/claims_full_data_v2.tsv"         "$D/B5_claims_full_data.tsv"
for a in B1 B2 B3 B4 B5; do cp "$A/report/build/verdicts/$a.tsv" "$D/verdicts_$a.tsv"; done
cp "$A/report/scripts/review_notes.tsv" "$D/review_notes.tsv"
echo "Snapshot $(date -u +%Y-%m-%dT%H:%MZ)" > "$D/STAMP.txt"
(cd "$D" && md5 -r *.tsv > MD5SUMS.txt)
echo "snapshot written to $D"
