# Farrell and Rodriguez claim validation

The panel adds five Farrell APOE claims and eleven Rodriguez gene-expression claims. The Sankey now has 42 registered claims from five papers. The data scope remains the six approved studies in `TIER1+TIER2_excGSE263468`.

Each paper has a distinct executable R script. The scripts select the paper's own samples, author cell types and disease contrasts. `fit.R` from the parent directory supplies the existing donor-level TMM/limma-voom estimator. Raw RNA counts are summed per donor. Donors need at least 20 selected cells; a model needs six donors total and at least two per group. These are standardized DE checks, not exact recreations of every published statistical method.

Farrell uses deposited clusters 7 (endothelial), 24 (pericytes), 11 (Astro_2), 10 (Micro_2), and 4 (Astro_1). The first four claims compare DSAD with EOAD. Astro_1 compares DSAD with control. Cluster definitions come from the deposited author supplement, not from the expression of the claim gene.

Rodriguez uses C1–C4 versus AD2/AD2b, AD3/AD3b, AD4 and AD5. It excludes C5 and AD1 to match the paper's main comparison. Repeat library suffixes are collapsed to biological donor IDs. Only cell IDs in the paper's General_clusters object are eligible; external Leng cells are excluded from the excitatory object. Astro_s2, Inh_s0 and Inh_s1 use the author subclusters. SPRY4-AS1 can use its stated alias LOC101926941 if needed.

## Integrated-data tests

Exact study-prefixed barcodes transfer author labels to the final integrated object. No new clustering or gene-set scoring is needed. The analysis sums raw `layers/counts`, not corrected expression or embedding coordinates. All matched eligible cells contribute; there is no downsampling.

The final stage preserves each new claim's disease contrast and author population. These precise contrasts and labels have validated support in one source study only. The final and retained estimates are therefore identical for these 16 claims. They are **not independent cross-study replications**, and are not evidence about a broader AD/control contrast. The table records `k=1` and the source accession. The original 26 claims retain the completed joint AD-related/control analysis, with study-region adjustment where multiple studies contribute.

## Decision rule and validation contract

A claim is supported when its estimated direction matches and nominal P < 0.05. Matching direction with P ≥ 0.05 is direction-only. Opposite effects are separated by nominal significance. Missing or filtered genes and insufficient donor support are not testable. FDR values remain in result tables but do not determine the Sankey categories. This is targeted claim support under a nominal rule, not control of false discoveries across all 42 claims.

Production runs execute frozen code on NEMO compute nodes. They do not ask an LLM to judge results. Output receipts record code hashes and output hashes. The integrated preparation verifies the exact canonical input SHA256. Source decompression records hashes. Statistical scripts and claim rows must be reviewed before a new run; changing code or data requires a new versioned output directory. The shared fit helper is copied into each frozen code snapshot. No scheduler status polling is used.

`run_paper.py RUN PAPER original` prepares and tests original data. `prepare_integrated.py RUN` transfers labels and sums retained counts after both original jobs finish. `run_paper.py RUN PAPER retained` runs each paper's retained-cell DE. Results, coverage and receipts are saved under `results/`; full DE tables retain all tested genes.

The initial Rodriguez run could not read raw counts from the excitatory subtype object. The completed version uses raw counts from the general object and author labels from each subtype object. Frozen `v1` and `v2` code snapshots are retained with the results; Farrell's original estimates came from `v1`, while the completed Rodriguez and retained-cell tests use `v2`. Failed initial results do not enter the Sankey. Inspection scripts are preparation tools, separate from validation.
