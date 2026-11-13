---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2786
dispatched: 2026-11-13T13:39Z
agent: general
description: RS3 report section 3 (B1)
background: True
follow_up_to: 
---
You are writing one section of an analysis report, in parallel with other agents writing other sections, for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Speed matters: he wants the report as soon as possible. Aim to hand back within about 45 minutes.

## Context, briefly

The report is about metadata in a pooled single-nucleus RNA-seq dataset of Alzheimer's disease brain (seven studies, three teams' analyses of the same pool): which metadata structures the data, and whether findings survive filtering by a metadata flag. Read `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/report/REPORT_PLAN.md` (audience, structure, conventions), then skim `docs/context/fast-analyses-context.md` for the definitions.

## Your section: section 3, "Which metadata shapes the pooled data?", from analysis B1

B1's results are in `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_structure/`: `report.md`, `methods.md`, `README.md`, `tables/`, `figures/`. Read its report and methods first.

The report agent (BR) has built the machinery in `analyses/report/scripts/`: a section script per section writes its figures, tables, text fragments and values into `analyses/report/build/`, and `assemble.py` fills the report template from them. Read `rcommon.py` (helpers, and `NUMBERING`, the registered figure and table ids: section 3's are `structure-ranking` (figure and table), `structure-mixing`, `structure-dominance`, `structure-defined`, `structure-umap`), `rstyle.py` (the shared style), and `s5_composition.py` and `s7_claims.py` as the models to follow. Then write `scripts/s3_structure.py` the same way: it reads B1's tables, makes the section's figures and tables in the shared style, writes the section text as a fragment with its numbers coming from the tables (no number typed by hand), writes the section's values and `build/verdicts/B1.tsv` in the format the other sections use for the summary. Run it, check every output, and check that `assemble.py` fills section 3 without errors.

What the section must say, taken from B1's report and checked against its tables: the ranking of covariates by variance explained within cell class, with its null (donors shuffled within study, libraries within donor) and the covariates that have no valid null and are therefore not separable from study; the clusters one metadata value defines (48 by B1's rule, none by AD, control, sex, APOE, age or post-mortem interval), with B1's reading of each shown as a reading, not a measurement; where the three teams disagree; the astrocyte finding (more GFAP-high astrocytes in AD donors in two teams' clusterings), noting that the composition analysis is testing it; what was not covered (ClawBio's ALL object; kBET, silhouette, gene-level variance partitioning). UMAPs are pictures: no conclusion from distances in them. An independent statistical review of B1 is under way; leave a clearly marked place for its findings.

## Rules

- Write only `scripts/s3_structure.py` and the outputs it generates. Do **not** edit `rcommon.py`, `rstyle.py`, `assemble.py`, `render.py`, `appendix.py`, `provenance.py`, the template, or any other section's script. If you need something changed there (a new figure id, a helper), say so in your hand-back and work around it meanwhile.
- Do not render the report; the report agent does that.
- B1's folder is read-only to you. Large tables may be on NEMO under `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_structure/` (read with `ssh nemo`; read only; never open `META_DATA.xlsx`).

Your final message: what the section now shows, the figures and tables it makes, anything you need changed in the shared files, and anything in B1's tables that disagreed with its report.
