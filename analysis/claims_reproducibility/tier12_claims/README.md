# Tier 1 and Tier 2 claims-to-code

Open `report.html` for the current table. `verdicts.csv` scores each of 81 claims once in its primary route. `all_method_verdicts.csv` preserves separate source, annotation, statistical-unit and covariate tests. Never pool those repeated rows into a reproduction rate.

Each paper folder contains claims, parameters (`config.yaml`, JSON-compatible YAML), label mapping, provenance and verdicts. A pending result is not a negative result. An untestable result identifies an unavailable label, ambiguous contrast, or non-identifiable model.

## Run order

1. Read the claims and provenance, then inspect source metadata with `inspect_sources.R` and `inspect_h5ad.py` on a compute node.
2. Export validated raw counts using `prepare_tier12.py`, `prepare_grubman.py`, or the deposited Seurat objects. Counts use exact cell IDs and duplicate gene symbols are summed. Input and completed-export receipts are required before downstream submission.
3. Run `test_claim_panel.R` against `run_claim_panel.R`. It tests a planted signal, wrong labels and a confounded covariate. `test_mast.R` checks the archive-specific MAST transformation and planted direction. Python scoring tests cover thresholds, missing genes and invalid contrasts.
4. Run the study entry points: `nguyen_panel.py`, `grubman2019_main_claim.R`, `rodriguez2025_main_claim.R`, `chia2025_main_claim.R`, `dharshini_author_mast.R`, and the generic `run_claim_panel.R` for retained-cell donor tests and design audits. `submit_panel.sh` and `submit_mast.sh` use explicit afterok dependencies. All compute runs through NEMO Slurm.
5. Gather completed estimate and status files, then run `score_panel.py --claims tier12_claims/claims.csv --inputs downloads/claim_panel --out tier12_claims`. Only runs with a COMPLETE receipt are included. Full gene tables remain on NEMO.

## Run on your own dataset

The generic analysis takes a gene-by-cell Matrix Market raw-count matrix (`counts.mtx.gz`), matching `genes.csv` (`gene`) and `metadata.csv`. Use `export_annotated.py` for raw `layers/counts` data on a compute node:

```bash
python export_annotated.py --input my_data.h5ad --out new_run/tier12_inputs_v2/MY_STUDY --sample-col participant --diagnosis-col condition --celltype-col annotation --gene-col gene_symbol
```

The exporter checks every stored count, preserves the supplied labels, and sums duplicate symbols. It has a synthetic test with alternate metadata names. Metadata must contain `donor_id`, `diagnosis`, `brain_region` and either `author_cell_type`/`author_subcluster` or `cell_type_coarse`. Optional fields are `age` and `sex`. Change the claim registry's `data_label`, `label_column`, `case` and `control` to map your existing names. The tests do not require that your labels use the paper's spelling.

For the deposited Seurat route, the Rodriguez entry point reads raw RNA counts from both legacy Assay and Assay5 layers; the original donor/subcluster mapping is documented in provenance. Other Seurat inputs need an explicit metadata mapping before reuse.

Parent-cell-only data do not establish exact subtype identity. The pipeline reports subtype claims as untestable until a reviewed mapping is provided. It does not name new groups using the gene under test.

For a new study, place exported inputs under `tier12_inputs_v2/<study>` in a new run folder, supply its claim registry under `scripts/claims.csv`, and invoke `Rscript run_claim_panel.R <run_folder> <study>`. Avoid reusing an existing output directory. The minimum donor-cell threshold is 20 for robustness analyses; original-paper routes record their own thresholds. Missing covariates skip only the affected adjusted fit.

## Limits

These are within-study reproductions, not independent replications. Fable preprocessing changes cell inclusion; deposited and retained routes are shown separately. Grubman provides six libraries with two pooled donors each. MAST designs that include donor as a fixed covariate alongside donor-level disease cannot estimate a unique disease effect. Broad cell-label tests cannot verify a subtype-specific claim. Read each paper's provenance before interpreting a verdict.
