#!/bin/bash
# Pass 2 inside one allocation: annotation rerun after removing artefact clusters.
set -euo pipefail
python scripts/02_annotate.py pass2
echo PASS2_DONE
