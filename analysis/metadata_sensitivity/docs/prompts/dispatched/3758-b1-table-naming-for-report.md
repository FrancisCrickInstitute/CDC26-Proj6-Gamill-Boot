---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3758
dispatched: 2026-11-13T14:18Z
agent: general
description: B1: table naming for report
background: True
follow_up_to: ses_e2b428a17ffeC8KKjgolPIO0h4
---
A note so the report can take your corrected results without changes. For the design-fixed null results, either:
- write a TSV in `tables/` with "design" in its file name, and columns `object`, `covariate`, `p_design` (or `p`), and optionally `q`, `r2` and `null_mean`;
- or add columns with "design" in their names to `covariate_ranking.tsv`.

Keep the existing columns as they are. Include the rerun neighbour-mixing nulls the same way if you finish them.
