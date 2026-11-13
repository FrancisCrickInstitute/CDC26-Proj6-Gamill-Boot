## Technical rubric: step 1 (cell types)

Is the workflow's cell-type output complete and correct? For every dataset in a run, the run's label for
each nucleus is compared with the authors' own label. Both are first translated into common Cell
Ontology names. The run is also checked against a marker gene list and QC ranges set by the team's
biologists, and, by an LLM judge, against its own recorded evidence. Most checks give a level from 5
(best) to 1.

### Script checks (`technical.py`)

| Check | What it asks | Measured as | Level 5 | Level 4 | Level 3 | Level 2 | Level 1 |
|---|---|---|---|---|---|---|---|
| **Cell agreement** (main check, per dataset) | Does each nucleus get the same label as the authors gave it? | Share of nuclei whose label matches the authors' | 95% or more | 90% – 95% | 80% – 90% | 70% – 80% | under 70% |
| **Proportions** (per dataset) | Are the cell types found in the same proportions as the authors found? | Biggest gap between the run's and the authors' share of any cell type | 2 points or less | 2 – 4 points | 4 – 6 points | 6 – 10 points | over 10 points |
| **Markers** | Are the cell types backed by the right genes? | Share of cell types whose top 25 marker genes include at least 2 genes from `marker_panel.json` | all | 85% or more | 70% or more | 50% or more | under 50% |
| **Format** | Did the run produce all the expected outputs? | Every pattern in `format.must_exist` is found, and none in `format.must_not_exist` | pass / fail | | | | |
| **QC** | Was quality control sensible? | Each value in `qc_ranges` is inside its range | number in range, e.g. 4 / 4 | | | | |

### LLM-judged checks (`judge-annotation` skill)

| Check | What it asks | Level 5 | Level 3 | Level 1 |
|---|---|---|---|---|
| **Labels supported** | Is each cluster's cell type backed by the evidence the run recorded? | Every label backed by at least two kinds of evidence that agree | Most well backed; some rest on one kind, or evidence partly conflicts | Labels stated with little evidence, or the evidence points elsewhere |
| **Uncertainty handled** | Are doubtful clusters treated honestly? | Mixed or low-quality clusters marked as such, with a reason | Some flagged, others labelled confidently despite weak evidence | Everything labelled confidently, even against the run's own evidence |
| **Decisions explained** | Are choices and problems recorded with reasons? | Every deviation, shortcut, failure and rerun recorded, with why and its effect | Most recorded; some reasons missing | No record, or key choices unexplained |
| **Report matches tables** | Does the report agree with the run's own tables? | Cell types, counts and fractions match | Small mismatches | Contradictions, or results not in the tables |

Levels 4 and 2 sit between the descriptions on either side.

### Notes

- **Points** are percentage points: 31% against 29% is a gap of 2 points.
- **Cell types the authors don't use** are left out of cell agreement and proportions, so a finer split
  than the authors' isn't marked as an error. Where the authors use a broader type (e.g. `brain vascular
  cell` for endothelial cells, pericytes and fibroblasts together), the run's finer types are compared at
  that broader level instead.
- **Proportions** are each side's share of its own nuclei, worked out from the per-cell labels.
- **Coverage** is the share of the run's labelled nuclei that were actually compared with the authors
  (unknown labels, unmatched barcodes and types the authors don't use all lower it). It's reported
  next to cell agreement, which only describes the nuclei compared. **Proportions get no level when
  coverage is below `min_coverage`** (0.9 for now), because the dropped nuclei distort the shares.
- **Markers get no level when nothing could be judged**, e.g. when the markers file lists clusters
  rather than cell types. The result says why.
- **The ranges are placeholders.** The marker list, QC ranges and cell-type name list are drafts for
  the team's biologists to review. The numbers actually used are in `technical_config.json`,
  `marker_panel.json` and `cell_type_names.json`; update this table when they change.
