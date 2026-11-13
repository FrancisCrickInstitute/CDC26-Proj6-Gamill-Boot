# Six-study claims-to-code validation

**Status: development package; the restricted biological validation is pending.**
No six-study result or completion time is claimed. Historical reproduction runs used
other inputs and are not results for this package.

This package is restricted to `TIER1+TIER2_excGSE263468`, whose verified NEMO
folder is `TIER1_TIER2_nobig`. The final object contains 396,375 retained nuclei
and 34,221 genes. The only permitted count source is:

```
/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/fable5.1_skill/TIER1_TIER2_nobig/objects/06_annotation/06_final_annotated.h5ad
```

## Saved paper entry points

| Paper | Study | Registered claims | Entry point | Primary route |
|---|---|---:|---|---|
| Nguyen 2020 | GSE243292 | 11 | `papers/nguyen2020.py` | Microglial state Wilcoxon, BH correction |
| Grubman 2019 | GSE138852 | 12 | `papers/grubman2019.py` | Cell-level edgeR QLF; TMM assumption disclosed |
| Chia 2025 | GSE303823 | 6 | `papers/chia2025.py` | Stated raw donor pseudobulk, DESeq2 with sex |
| Rodriguez-Rodriguez 2025 | GSE287652 | 11 | `papers/rodriguez2025.py` | Raw donor pseudobulk, DESeq2 |
| Farrell 2025 | GSE284141 | 5 | `papers/farrell2025.py` | Untestable: exact published subtypes unavailable |
| Estrella 2026 | GSE327289 | 14 | `papers/estrella2026.py` | Untestable: published fixed-donor disease model is confounded |

Each paper script contains its own selection, analysis, scoring and receipt code.
The three R-based analyses embed their R model directly in the corresponding
Python script and save that exact model with each contrast. There is no central
analysis dispatcher or shared statistical model. Only lock checks and H5AD
metadata decoding use shared infrastructure. Four older paper scripts are
saved as non-executable text in `reference_methods/`, with historical provenance.
Those files depend on historical inputs and are not approved run commands.
Farrell and Estrella now have explicit entry points that record the known
limitations; those entry points do not invent substitute tests.

`claims.csv` contains 59 candidate claims, not an exhaustive set of every result
in each paper. Some source locators and quoted passages need final review before
freezing. Marker recovery is not independent validation of marker-based labels.
This package tests within-study reconstruction on retained nuclei. Cross-study
replication and metadata sensitivity analyses require separate registered panels.

## Preparation and execution

Follow [VALIDATION_CONTRACT.md](VALIDATION_CONTRACT.md). Preparation remains open:
audit each claim against its source, verify the metadata schema, join deposited
author labels by exact cell identity, and record all mappings and their provenance.
The example schema is **not a verified production schema**. Do not infer missing
subtypes from the claimed marker genes. Resolve Rodriguez diagnosis coding
explicitly; preserve Grubman's pooled-library units; deduplicate Estrella uploads.

Prepare the dependencies in an isolated compute environment: Python with numpy,
scipy, pandas, h5py, anndata and scanpy; R with Matrix, edgeR, DESeq2 and jsonlite.
The freeze records their installed versions. No dependency installation occurs in
validation. Use a NEMO compute allocation, not the login node, for object hashing,
count extraction and model fitting. Store all data and results outside this repo.

Example commands after preparation, with real audited files substituted:

```sh
python freeze.py --schema /path/to/audited_schema.json \
  --labels /path/to/author_labels.csv --prepared-by 'reviewer identity' \
  --label-provenance 'versioned mapping report and source checksums' \
  --out /path/to/run/lock.json
python papers/nguyen2020.py --lock /path/to/run/lock.json \
  --out /path/to/run/nguyen2020
```

Run each of the other five entry points with the same lock and a new output
directory. Success produces `verdicts.csv`, full gene-level DE tables where a
model can run, and `COMPLETE.json` with output hashes. Unexpected errors produce
`FAILED.txt` and no completion receipt. No result is valid without a checked
receipt. Compare the scientific tables on repeat runs; timestamps and compressed
file bytes need not be identical.

The frozen methods use all genes passing their declared filters, not only the
claimed genes. Duplicate gene symbols are summed. They use raw counts, not Harmony
coordinates or corrected expression. Chia uses nominal P<0.05 as stated in the
article; its public code differs. Rodriguez's inhibitory RELN claim uses nominal
P; other panel claims retain their registered thresholds. The Grubman cell-level
model does not account for donor independence and is a reconstruction limitation.

Development checks:

```sh
python -m unittest discover -s tests -v
python -m compileall -q .
python -m unittest discover -s tests -p test_paper_scripts.py -v
```

These checks do not establish biological reproduction or validate the production
metadata. A complete six-study run remains necessary.

Name each paper output directory with its paper identifier, then verify all six:

```sh
python verify_receipts.py --lock /path/to/run/lock.json --run-root /path/to/run
```

The verifier rejects missing papers, changed files, invalid claim coverage and
mismatched verdict counts. It also checks the current frozen source and runtime.
