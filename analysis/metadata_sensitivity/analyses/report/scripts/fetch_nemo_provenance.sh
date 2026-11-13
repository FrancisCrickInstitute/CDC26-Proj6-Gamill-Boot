#!/usr/bin/env bash
# Record the size and modification time of each pooled object on NEMO (read only: `stat`, nothing opened).
# Run by hand when an object may have changed; the build itself never connects to NEMO.
# Output: analyses/report/inputs/nemo_object_stat.tsv (object path relative to results/, bytes, modified UTC),
# with the time of the check in its last column.
set -euo pipefail
HERE=$(cd "$(dirname "$0")/.." && pwd)
OUT="$HERE/inputs/nemo_object_stat.tsv"
mkdir -p "$HERE/inputs"
CHECKED=$(date -u +"%Y-%m-%d %H:%M")
{
  printf "path\tbytes\tmodified_utc\tchecked_utc\n"
  ssh -o ConnectTimeout=20 nemo 'cd /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results && for p in \
    skills_custom/TIER1n2excGSE263468/final/TIER1n2excGSE263468_annotated.h5ad \
    fable5.1_skill/TIER1_TIER2_nobig/objects/06_annotation/06_final_annotated.h5ad \
    clawbio_skill/TIER1_TIER2_EXCLUDING_GSE263468/data/final/TIER1_TIER2_EXCLUDING_GSE263468_atlas_annotated.h5ad \
    skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad \
    fable5.1_skill/TIER1_TIER2/objects/06_annotated.h5ad \
    clawbio_skill/TIER1_TIER2/data/final/TIER1_TIER2_annotated.h5ad; do
      if [ -e "$p" ]; then TZ=UTC stat -c "%n	%s	%y" "$p"; else printf "%s\t\tnot present\n" "$p"; fi; done' \
  | awk -F'\t' -v c="$CHECKED" 'BEGIN{OFS="\t"} {t=$3; if (t!="not present") t=substr(t,1,16); print $1,$2,t,c}'
} > "$OUT"
cat "$OUT"
