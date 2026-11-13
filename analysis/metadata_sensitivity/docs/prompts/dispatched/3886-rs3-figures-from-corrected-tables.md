---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3886
dispatched: 2026-11-13T14:25Z
agent: general
description: RS3: figures from corrected tables
background: True
follow_up_to: ses_e2add272affeaXF4EHdzRRiUwJ
---
One addition from BR's render. B1 did not redraw its own figures in version 2; they still use the version-1 null. Make sure every section 3 figure is drawn by your script from the corrected tables (`design_null_r2.tsv`, `design_null_neighbours.tsv`), and that none is copied from B1's `figures/`. Also, `clusters_defined_by_metadata.tsv` still lists custom excGSE263468 cluster 4 as PMI-defined, while B1's version 2 calls it a two-donor QC artefact. Show it that way in Table 3.2, with a note.
