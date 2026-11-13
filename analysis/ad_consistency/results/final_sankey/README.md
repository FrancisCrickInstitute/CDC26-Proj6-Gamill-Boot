# Final AD claim flow

The main `ad_claim_flow` PNG, PDF and SVG contain only stage names, category
labels and counts. They have no overall title, subtitle, footnotes or legend.
The background is transparent for slide placement. Unlabelled exports are also
retained as `ad_claim_flow_unlabelled`. Each stage contains the same 26 registered
AD claims. Ribbon width counts claims, not cells.

The stages, left to right, are:

1. Original published claim, grouped by source paper: Chia 2, Grubman 10,
   Estrella 14.
2. Within-study code reproduction on original paper data: 8 reproduced under
   the registered paper-specific criterion, 4 direction-only, 14 untestable after original-data design audit.
3. Within-study code reproduction on that study's retained cells in the final
   integration: 8 reproduced, 4 direction-only, 14 untestable with the available
   exact-paper method/labels.
4. Completed study-adjusted joint AD-related/control model using all eligible
   cells in the final integration, aggregated by donor/pool: 1 estimate (NFKBIA
   in broad endothelium) matches the published direction and passes full-gene
   FDR; 25 match direction without passing FDR. The case grouping explicitly
   includes AD, EOAD, DSAD and preclinical AD neuropathology. Fourteen capillary
   claims still use a single study.

Colours are green for registered reproduction/support, blue for matching direction
without significance, grey for not run, brown for untestable, and amber for an
uncertain opposite estimated direction. Source-paper nodes are slate blue.

The final stage changes the statistical model and decision rule. Earlier stages
retain paper-specific rules, including nominal-P rules where registered. The joint
stage uses donor/pool limma-voom with study-region adjustment and full-gene BH FDR
< 0.05. Therefore a green-to-blue transition is not evidence that adding cells
alone removed a result. The standardized joint model does not reproduce the exact
paper method. Untestable earlier claims can have joint estimates because the
joint model tests a standardized gene/cell-type contrast.

“All eligible cells” refers to AD-related/control cells meeting the documented cell-type
and donor-support rules; it is not a test treating all cells as independent donors.
Farrell EOAD/DSAD and Rodriguez preclinical samples are included in this broad
joint model; shared controls are counted once. Original clinical AD/control
results and separately labelled sensitivity analyses remain available. This diagram does not substitute
meta-analysis or direction agreement for either within-study reproduction stage.

`claim_transitions.csv` contains exact claim assignments, original verification
record names, effects, P values and FDR values. `stage_counts.json` gives the node
counts. `PROVENANCE.json` hashes the input files and plotting code. Rebuild with
`python analysis/ad_consistency/final_sankey.py`.

Estrella original data were audited directly. The exact fixed-donor method is
non-identifiable; its separate donor-level adaptation is not substituted for an
exact-method reproduction verdict. See `../../estrella_original/README.md`.
