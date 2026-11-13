---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2234
dispatched: 2026-11-13T12:00Z
agent: general
description: B2 scope update
background: True
follow_up_to: ses_e2b4246c5ffeY6MLMLYv9urbTk
---
Two updates; carry on with what you are doing.

1. **The 59 published claims are moving to a new agent, B5**, so that you can concentrate on cell-type differential expression and its sensitivity to the metadata flags. Do not start the claims part. B5 will look for your pseudobulk matrices: as soon as they exist, write in your NEMO folder a `PSEUDOBULK_README.md` giving their paths, format (genes by samples, counts), the sample table (donor, study, cell type, condition, cells per sample) and the cell-type labels used, and put a copy beside your local `report.md`. B5 will read them and will not write in your folder.
2. **Track A (cell typing, label overlap, the sort tests) has moved to another session** and its two agents here were stopped. Track B is now this session's only work. Do not write in `fasttrack/` or in any folder listed in `COORDINATION.md` at the package root. Nothing else changes for you.
