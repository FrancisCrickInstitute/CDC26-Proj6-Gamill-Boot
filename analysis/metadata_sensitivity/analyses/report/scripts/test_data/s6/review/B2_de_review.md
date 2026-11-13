# SYNTHETIC review of B2

## Verdict

**Sound with corrections, and two of them are major.** Synthetic.

For 9 of the 11 exc interaction genes, the AD effect in GSE327289 has the opposite sign to the rest; GENEA is near zero there (−0.1).

- Leaving out one GSE327289 donor gives anywhere from 0 to 9 genes.
- Dropping any one of two donors (synthetic) gives none at all.
- **ALL.** The 14 genes are stable: 10–20 when one donor is left out.

Without GSE327289 every one of the 252 full-data microglia genes keeps its sign. In ALL, all 462 genes keep their sign.

**Who is in the test.** Only donors with both levels: **11 AD and 6 control**, for both classes.

In 5 of the 8 donors the v3 and "other" units come from different regions. The ratio of v3 to "other" UMIs ranges from 0.5 to 99 across the eight donors.

A random donor group of the study's size gives at least one FDR < 0.05 gene with probability 2% to 40% (median 9%). For GABAergic interneurons in ALL it is 15–30%.

**Criterion (a).** GSE263468 holds 50% of the class's counts.

The shortfall correlates with the share: Spearman 0.61 (exc, 30 rows) and 0.66 (ALL, 20 rows).

GSE327289 holds 70% of the endothelial counts, 60% of the pericyte counts and 75% of the fibroblast counts, and all of the T cells.

- Across the sets, 50–100% give no gene, yet the maxima reach 1,234 genes.
