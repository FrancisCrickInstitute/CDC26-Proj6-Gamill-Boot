# Reviewer's checks of B5

These scripts back `../B5_claims_review.md`. Run them from a folder holding read-only copies of two folders from NEMO, under `results/sort_audit/analyses/metadata_sensitivity_claims/`:

- `pb/`: B5's `work/pb/` pseudobulks;
- `nemo_tables/`: B5's `tables/*primary*` and `inputs/` files.

They need R with edgeR 4.10.7 and DESeq2 1.52.0. The library path in the first line points to the reviewer's scratch library; change it to yours.

| Script | What it checks | Review finding |
|---|---|---|
| `r_b5_checks.R` §1 | Refits all 41 tested claims (output: `out_full_refit.csv`) | "What was checked" |
| `r_b5_checks.R` §2 | Chia with sex in the design | 1c |
| `r_b5_checks.R` §3 | Rodriguez-Rodriguez with DESeq2, the paper's method | 1b |
| `r_b5_checks.R` §4 | Estrella with the controls' MG libraries dropped; MG against H within the same controls | 2 |
| `r_b5_checks.R` §5 | The Grubman claims marked untestable, tested as broad-class adaptations or with a lower floor | 3 |
| `r_estrella_p.R` | The nominal p-values for finding 2 | 2 |
| `r_chia_msn.R` | Follow-up: Chia's MSR1 and HSPA1A against the medium-spiny-like (striatal) fraction of each DLB and PDD donor. Also needs B3's `tables/gse303823_neuron_check.tsv` in the working folder | Addendum, point 3 |
