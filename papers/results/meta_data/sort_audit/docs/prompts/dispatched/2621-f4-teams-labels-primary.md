---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 2621
dispatched: 2026-11-13T12:50Z
agent: general
description: F4: teams' labels primary
background: True
follow_up_to: ses_e2b47ca30ffe6FnaN1wuc9aEvo
---
A decision from Mrinal that changes which labelling is primary. Carry on; adjust what you headline.

**Use the teams' labels wherever possible.** No new cell typing will be run for the Tier 2 studies. In `cell_mapping.tsv.gz` and in everything built on it:

- The primary comparison for every study is the paper's label against each team's label (custom team curated and per-cell MapMyCells, fable5.1, and clawbio where present). Report each team separately; where they agree with each other is itself worth a line.
- Our Pan-human Azimuth labels (four Tier 1 studies) and F2's MapMyCells labels (GSE263468) are secondary. Their main use is the cells the teams have no label for, chiefly cells dropped by a team's quality control, so that every cell of a paper still gets a mapping. Mark in the file which source supplied each cell's label.
- The summary table leads with the teams. Our labels come after, with the note that they are the only ones made without access to metadata.

Two settings, fixed now and before you look at any real number: keep the verdict threshold at 0.75 unless you have already found a source that justifies another value; and where a fine-level disagreement comes only from the Cell Ontology hierarchy (for example PVALB interneurons, which the ontology does not place under "cerebral cortex GABAergic interneuron"), count it as a disagreement but report the number of such cells separately, so that it can be read either way.
