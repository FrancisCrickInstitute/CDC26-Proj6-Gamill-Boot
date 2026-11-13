# Reviewer's checks of B3

These scripts back `../B3_composition_review.md`. Run them from a folder with an `in/` subfolder holding copies of:

- B3's `work/units.tsv.gz` and `work/counts_sample.tsv.gz`, and all of B3's `tables/*.tsv`;
- B1's `donor_flags.tsv` and `library_flags.tsv`, in `in/b1/`.

They need R with limma 3.68.5 and statmod (in `Rlib/`), and Python with pandas, numpy and scipy. `speckle/` holds speckle's two functions, verbatim from github.com/phipsonlab/speckle (main, commit 3fe9cf4).

| Script | What it checks | Review finding |
|---|---|---|
| `r1_reproduce.R` | Reproduces the CLR fits. Checks propeller against speckle's own functions. Refits each interaction within study (W) and within donor (D). Writes `out_interactions.tsv` | 2, 1b, 1c; the "checked" table |
| `r2_pmi.R` | The PMI interaction: B3's model against the within-study model, continuous PMI, leave one donor out, BH across 60 tests | 2 |
| `p3_checks.py` | Paired NeuN+ against All-nuclei comparison; the ALL sort shift decomposed; GSE327289 structural zeros; bootstrap interval widths; calibration against interaction p; GSE263468 region and chemistry mix | 1, 3, 5, 6, 7 |
| `r4_region_mde.R` | GSE263468 effects with region and chemistry terms; minimum detectable interaction | 4, 6 |
| `r5_pmi_chem.R` | The PMI interaction on library groups, with region and chemistry terms | 2 |
