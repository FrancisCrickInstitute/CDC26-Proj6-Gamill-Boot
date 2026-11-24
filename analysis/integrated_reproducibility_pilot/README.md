# Integrated reproducibility pilot

Develop study-specific disease-effect comparisons on the curated integrated
`TIER1n2excGSE263468_annotated.h5ad` object, independently of the existing
claims-reproduction run. This is a downsampled development run, not final evidence.

- Source: `results/skills_custom/TIER1n2excGSE263468/final/` on NEMO.
- Remote output: `results/biology_reproducibility/integrated_pilot_20261113_v1/`.
- Sampling: at most 100 QC-passing nuclei per study, donor/pool, region and cell type;
  fixed seed 20261113; all genes; cell IDs saved for exact reconstruction.
- Expression: raw `layers/counts`, summed by donor/pool within each study, region
  and cell type. Duplicate gene symbols are summed. Normalised X and Harmony
  coordinates are not expression-test inputs.
- Contrasts: AD, EOAD, DSAD, preclinical AD pathology and pathological ageing versus
  control, separately. TMM/limma-voom models use replicate units, with optional
  age and reported-sex adjustment and matched complete-case baseline estimates.
- Cross-study comparisons preserve diagnosis and region labels. They are
  exploratory concordance summaries, not independent replication verdicts.
- Grubman pools remain pooled replicate units. Microglia/PVM remains a mixed label.
  Exact ARM and Ex5 claims are not tested by substituting these broad labels.

`run_state.json` records submissions. `prepare.py`, `analyse.R`, and `summarise.py`
produce selection, analysis, and summary outputs. `remote.py` contains explicit
submission settings; reruns need new output directories. All data compute runs
in NEMO Slurm, with two CPUs and 16 GB memory for this pilot. Inspect completion
receipts and logs rather than assuming a submission has succeeded.

The first preparation stopped on inconsistent amyloid-status entries for a
GSE327289 donor. Preparation v2 normalises missing-value strings and records any
remaining conflicts in unused amyloid/tau fields. These fields do not define this
pilot's diagnosis contrasts. Diagnosis and other required replicate metadata
must remain consistent; conflicts in those fields stop the run.

Validation includes deterministic selection under row reordering, donor-stratum
retention, QC exclusion, excluded-study rejection, a planted expression effect,
and rejection of a confounded statistical design. The source loader documents
raw integer counts and verifies them; this pipeline additionally validates every
count chunk read and checks conservation of selected counts through aggregation.
