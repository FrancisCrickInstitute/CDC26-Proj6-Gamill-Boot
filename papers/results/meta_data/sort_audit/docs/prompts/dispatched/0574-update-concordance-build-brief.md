---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 574
dispatched: 2026-11-12T17:41Z
agent: general
description: Update concordance build brief
background: True
follow_up_to: ses_e2f6b6314ffeL1MMwyRabBhMXd
---
Three updates to your brief. None of them changes what you are building, so carry on from where you are.

1. The network mount at `/Volumes/proj-data-challenge/` has dropped on this Mac. Read everything on the project share through `ssh nemo` instead, at `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/`. Do not try to remount it.

2. The source of "our" labels for the real run has changed. Mrinal wants a cell-typing algorithm that no team has already dispatched, so our labels will come from Pan-human Azimuth (the `panhumanpy` Python package, a neural-network classifier from the Satija lab) instead of the custom skill's MapMyCells. A separate agent is running that now and writing to `results/azimuth_panhuman/` on NEMO. Leave that folder alone. Its per-cell table will carry several label levels (`azimuth_broad`, `azimuth_medium`, `azimuth_fine`, `final_level_labels`, `full_hierarchical_labels`), a confidence column (`final_level_confidence`), and, for each level, the Cell Ontology name and ID that panhumanpy's own built-in crosswalk assigns (columns suffixed `_CL` and `_CL_ID`, with `unmapped` where it has none). Cell IDs keep the study prefix, e.g. `GSE243292:AAACCTGAGAGCTTCT-1-I2`.

   This matters for the design in one way. An annotator can now arrive with its own label-to-CL mapping. The skill should accept a supplied mapping for either side as an alternative to running `celltype-ontology-mapper` on that side, check every supplied CL ID against the loaded ontology release (exists, not obsolete), and record in the report where each side's mapping came from. Keep the mapper as the default route and keep the skill free of anything specific to one annotator. The custom skill's columns described in the brief remain a valid second input for later.

3. In your hand-back, give the real-run commands for the Pan-human Azimuth labels against the author sidecars for the four studies, in place of the custom skill's columns.
