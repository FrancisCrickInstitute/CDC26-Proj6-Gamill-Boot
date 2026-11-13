# Reviewer's checks of B2

These scripts back `../B2_de_review.md`. They were run from a scratch folder holding read-only copies of B2's files from NEMO (`results/sort_audit/analyses/metadata_sensitivity_de/`):

- `pb/exc/` and `pb/all/`: `pb_groups_class13.tsv` and the `pb_class13__<class>.tsv.gz` files for microglial cell (both pools), endothelial cell (exc), GABAergic interneuron and glutamatergic neuron (ALL), and the GSE327289 authors'-label value tables;
- `res/`: `summary_*.tsv` and `null/` of `exc3`, `all3_A`, `all3_B`; `exc3_studynull/` and `all3_studynull/`; the microglia GSE327289 interaction files and the ALL chemistry, region and sort interaction files;
- `ref/`: B2's `ref/` (B1's flag tables and the GSE327289 exclusion list).

R 4.6 with limma 3.68.5 and edgeR 4.10.7 (the versions B2 used; library in `../review_b3/Rlib`), Python with pandas, numpy and scipy. Nothing ran on NEMO; nothing in B2's folders was changed. Outputs are the `out_*` files.

| Script | What it checks | Review finding |
|---|---|---|
| `r1_mic.R`, `r1_mic_all.R` | Reproduces B2's GSE327289 × AD microglia interaction (11 genes exc, 25 ALL; logFC identical to 1e-13). Per-study AD effects of those genes; residual SD by study; quality weights and edgeR QL; a PVM-minus-microglia marker score; adjustment for it; leave one GSE327289 donor out; nuclei per donor | 1, 5 |
| `r2_markers.R` | PVM and microglia marker expression in the "microglial cell" pseudobulk, per study × condition | 1 |
| `r3_chem.R`, `r3b_chem_indep.R` | Correlates the ALL chemistry × AD interaction log fold changes with a 10x v2 − Drop-seq contrast at the same region, in control D50 and in three Intermediate donors outside the analysis | 2 |
| `p_checks.py` | Shape of the relabelling and pseudo-study nulls; the chemistry pairs in GSE263468 (chemistry, region, sort, depth of each level); GSE327289 libraries by batch; leave-one-study-out shortfall against the left-out study's share of counts | 2, 3, 4, 5, 6 |
