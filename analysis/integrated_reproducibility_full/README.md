# Full integrated reproducibility run

Run the validated pilot models on all QC-passing nuclei in
`TIER1n2excGSE263468_annotated.h5ad`. This run removes only the sampling cap;
biological replicate definitions, minimum support, contrasts and statistical
models remain the same. Pilot outputs are preserved separately.

The remote run is under
`results/biology_reproducibility/integrated_full_20261113_v1/` on NEMO.
`run_state.json` records exact source and submission receipts. The preparation
and analysis jobs use two CPUs, 16 GB RAM and a 45-minute limit each. The analysis
starts only after preparation succeeds and checks its completion receipt.

Counts are aggregated from `layers/counts` by study, donor or deposited donor
pool, brain region, and curated cell type. The preparation preserves selected
cell IDs, checks raw count values and verifies count conservation. GSE263468
must remain absent. QC uses the source object's `qc_recommended_keep` flag.

Models estimate each disease contrast separately within its source study and
region. TMM/limma-voom uses donor or deposited-pool replicate units. Age/sex
adjustment uses reported sex and records matched complete-case baselines.
Required diagnosis and replicate metadata conflicts stop preparation. Unused
amyloid/tau metadata conflicts are recorded without defining diagnosis from them.

Cross-study summaries describe exploratory agreement. Different regions,
diagnostic definitions, unresolved cohort overlap, and broad or mixed cell
labels prevent automatic claims of independent replication. Exact ARM and Ex5
claims still require validated subtype mappings. Grubman pools do not become
individual donors. Increasing cell counts does not create additional donors.

`compare_pilot.py` compares corresponding full-data and pilot models and gene
effects. This measures sampling sensitivity; the two runs are not independent.

Validation: three selection/count-aggregation tests passed, including all-cell
selection, QC filtering, count conservation and duplicate-symbol aggregation.
The unchanged statistical model passed the pilot's planted-effect and confounded-
design tests. `script_sha256.json` records the local script snapshot.
