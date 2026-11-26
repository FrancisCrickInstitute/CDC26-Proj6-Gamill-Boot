# Full differential-expression tables

This directory contains all expressed-gene results for the nine completed
study-specific primary/age-sex models and the six completed joint primary/age-sex
models. It excludes the stopped no-study-adjustment comparison.

`manifest.csv` maps each compressed CSV to its cell type, study, model and SHA256.
All tables were downloaded from NEMO and verified against the original worker
receipts. CSV files can be read directly with pandas or R through gzip.

Tables include log2 fold change, moderated statistics, nominal P, full-gene BH
FDR, standard error and confidence intervals. The `all` joint model adjusts for
study-region where multiple strata exist. The `age_sex` model is a separate
complete-case sensitivity; it is not the main result.

Raw cell-level matrices and donor inclusion metadata remain on NEMO. Their
locations and checksums are recorded in the parent analysis documentation.
