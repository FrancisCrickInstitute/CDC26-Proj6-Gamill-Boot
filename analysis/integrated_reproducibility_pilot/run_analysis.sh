set -euo pipefail
run="$1"
python="$2"
Rscript "$run/scripts/analyse.R" "$run/pseudobulk_v2" "$run/analysis"
"$python" "$run/scripts/summarise.py" "$run"
