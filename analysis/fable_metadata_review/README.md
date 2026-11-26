# Fable metadata UMAPs

The current gallery is `plots_ad_related/index.html`. It contains 25 new plots
made from Fable's existing integrated UMAP coordinates and exported metadata.

The displayed subset excludes DLB, PDD, PSP, Pick's disease (PiD), and CBD.
It retains controls, AD, EOAD, DSAD, preclinical AD neuropathology, and
amyloid-only pathological ageing: 347,109 nuclei from 396,375 input nuclei.
The excluded diagnoses account for 49,266 nuclei.

No UMAP was refitted. Coordinates and metadata are joined using exact cell IDs;
the script checks unique IDs, complete matching, and finite coordinates.
All retained nuclei are drawn in a fixed random order. Missing metadata is grey.
Neighbour-mixing scores were computed on the original full source graph and are
only displayed for retained cells; these scores were not recomputed after filtering.

Panels cover study, diagnosis, pathology, region, cell type, reported sex, age,
PMI, APOE, TREM2, amyloid/tau status, chemistry, enrichment, pooled donors, counts,
detected genes, mitochondrial fraction, estimated contamination, and neighbour
mixing. Separate study and diagnosis panels highlight each group against the
retained population. Legend counts represent nuclei, not independent donors.

Metadata coverage and study-by-metadata tables accompany the plots. Study,
region, diagnosis, and enrichment can be confounded. The plots do not estimate
independent covariate effects or establish replication.

Source directory on NEMO:
`results/fable5.1_skill/TIER1_TIER2_nobig/objects/06_annotation/`.
Files: `06_final_annotated_metadata.csv` and
`06_final_annotated_umap_integrated.csv`.

Remote output:
`results/biology_reproducibility/fable_metadata_umaps_20261113_v1/plots_ad_related/`.
The unfiltered rendering is preserved remotely under `plots/`.
`make_umaps_ad.py` records the filtering and plotting steps; `run_state.json`
records the job receipt. All source-data processing ran through NEMO Slurm.

Reported-sex labels are now harmonised to Female, Male and Missing. Original labels
are retained in `sex_metadata_harmonised.csv.gz`; the mapping is documented in
`sex_mapping_audit.csv`. Earlier sex outputs are preserved under
`plots_ad_related/before_sex_harmonisation/`. Source H5AD and CSV files are unchanged.
