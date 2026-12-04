#!/usr/bin/env bash
# F6 synthetic tests (Mac). Needs a Python with numpy 1.26, pandas 2.2, scipy 1.15, h5py 3.13, anndata 0.11.
# Usage: PY=/path/to/python bash tests/run_tests.sh <workdir>
# Checks the planted answers of tests/make_synthetic.py and that the sorted side cannot influence gene choice.
set -euo pipefail
PY=${PY:-python3}
W=${1:?workdir}
HERE=$(cd "$(dirname "$0")/.." && pwd)
S=$HERE/scripts
mkdir -p $W
run_all () {  # $1 = folder, $2 = extra generator flag
  $PY $HERE/tests/make_synthetic.py --outdir $1/in $2
  for g in GSE263468 GSE243292 GSE303823 GSE284141; do
    $PY $S/01_pseudobulk.py --study $g --h5ad $1/in/${g}_prepared.h5ad --labels custom --custom-h5ad $1/in/custom.h5ad \
      --outdir $1/pb/$g --chunk-nnz 2000000 > /dev/null
  done
  $PY $S/00c_library_table.py --pbdir $1/pb --out-libraries $1/libraries.tsv --out-classmap $1/classmap.tsv > /dev/null
  $PY $S/00d_gene_categories.py --pbdir $1/pb --hgnc $1/in/hgnc.tsv --ieg $HERE/config/ieg_stress_genes.tsv --out $1/genecat.tsv
  $PY - $HERE/config/f6_config.json $1/test_config.json <<'EOF'
import json, sys
c = json.load(open(sys.argv[1]))
c.update(T=30000, T_donor=5000, reps=8, ceiling_splits=4, ceiling_reps=3, donor_reps=4)
c["analyses"] = {"main": c["analyses"]["main"]}
json.dump(c, open(sys.argv[2], "w"), indent=1)
EOF
  $PY $S/02_profiles.py --pbdir $1/pb --libraries $1/libraries.tsv --classmap $1/classmap.tsv --genecat $1/genecat.tsv \
    --config $1/test_config.json --analysis main --outdir $1/out/main > $1/02.log 2>&1
}
run_all $W/normal ""
run_all $W/scrambled "--perturb-sorted"
$PY - $W <<'EOF'
import json, sys
import pandas as pd
W = sys.argv[1]
o = f"{W}/normal/out/main"
p = json.load(open(f"{W}/normal/in/planted.json"))
m = pd.read_csv(f"{o}/matches.tsv", sep="\t")
w = m[m.comparison == "within_paired_10x"].set_index("group")
assert w.loc["L5 IT", "best_match"] == "L6 IT" and w.loc["L6 IT", "best_match"] == "L5 IT", "label swap not exposed"
assert (w.loc[["L5 IT", "L6 IT"], "verdict"] == "does not match").all()
assert (w.drop(["L5 IT", "L6 IT"]).verdict.str.startswith("matches")).all()
f = pd.read_csv(f"{o}/gene_floor_summary.tsv", sep="\t").set_index("study")
d = pd.read_csv(f"{o}/genes_dropped.tsv", sep="\t")
gap = set(d[d.drop_reasons.str.contains("D2:GSE263468")].symbol)
assert set(p["gap_genes_GSE263468"]) <= gap, "quantification gaps not caught by the D2 floor"
assert json.load(open(f"{o}/centring_check.json"))["decision"]["keep_centring"]
g = pd.read_csv(f"{o}/genes_differ.tsv", sep="\t")
sst = set(g[(g.comparison == "within_paired_10x") & (g.group == "Sst")].symbol)
hit = len(sst & set(p["shift_genes"]))
assert hit >= 15, f"planted Sst shift: only {hit} of 20 genes flagged"
a = open(f"{W}/normal/out/main/gene_sets.tsv").read()
b = open(f"{W}/scrambled/out/main/gene_sets.tsv").read()
assert a == b, "sorted-side data changed the discriminating genes"
print("ALL SYNTHETIC CHECKS PASSED; Sst shift genes flagged:", hit, "of 20")
EOF
