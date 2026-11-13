---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4163
dispatched: 2026-11-13T14:46Z
agent: general
description: BS2 statistical review of B2
background: True
follow_up_to: 
---
I need an independent statistical review of one analysis, by someone who did not write it, for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Work as a careful statistician of differential expression in single-cell data would, be specific, and be quick: aim to hand back within about an hour.

**Read first:**
- `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md` and `fast-analyses-context.md` beside it, for the data and shared definitions.
- `analyses/review/B3_composition_review.md`, as a model of the expected depth and format.

## The analysis: B2, does cell-type differential expression (AD against control) hold when the data are filtered by a metadata flag?

**Where to find it.** Everything is in `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_sensitivity_de/`: `report.md` (an **interim** report), `methods.md`, `PSEUDOBULK_README.md`, `scripts/` (especially `04_de_sensitivity.R` and `05_summarise.py`), `tables/` with its `README.md`, and `actions_reasons_log.txt`. Its brief is `docs/prompts/track-b/dispatched/2095-b2-de-sensitivity-analysis.md`, narrowed by `2234-b2-scope-update.md`. NEMO: `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_de/`. Read it with `ssh nemo`, read only, and never open `META_DATA.xlsx`.

**The design.**
- **Model:** donor pseudobulk from raw counts; limma-voom with study as a covariate.
- **Per flag and class:** each half's logFC agreement with the full data, against 100 random draws of the same size. A within-study flag × AD interaction, against 100 relabellings. For study leave-outs, a pseudo-study null that was **added after the first results**.
- **ALL library flags** (chemistry, region, sort inside GSE263468 donors): a paired within-donor test. It replaced a `duplicateCorrelation` model whose permutation null was invalid. The decision rule was amended for these before the full runs.
- **GSE327289:** restricted to its shared batch, because all its AD donors are in one sequencing batch.

**Check, most important first:**
1. **The interaction tests and their nulls.**
   - Is relabelling within study × condition a valid null for the flag × AD interaction?
   - Is the pseudo-study null valid for the study interaction? Adding it after seeing results makes it post hoc. Does it matter?
   - Relabelled data sometimes give hundreds of nominal FDR < 0.05 genes. What does that say about the model's calibration, and is counting genes at FDR < 0.05 against a permutation 95th percentile a sound statistic?
2. **The replication criterion.**
   - Is correlating the half's logFC with the full data's, when the half is part of the full data, against random subsets of the same size, a valid comparison?
   - On which genes is the correlation computed, and does that choice bias it?
3. **The two "matters" verdicts.**
   - Microglia without GSE327289: 11 interaction genes against a pseudo-study 95th percentile of 1.
   - Inhibitory neurons without GSE263468: provisional and uncalibratable.

   Are they real, or study/sort/region/depth? Are the gene-level readings (C3, SPP1 weaker in GSE327289) defensible, given GSE327289's sorted, vascular-selected material?
4. **The paired within-donor test for library flags,** and the chemistry signal in ALL: 174 genes in GABAergic neurons against a null of 110; 518 in glutamatergic against a null of 9, still pending. Is chemistry confounded with region or depth there?
5. **The GSE327289 batch restriction:** sound? It cut endothelial AD genes from 624 to 201.
6. Anything reported more strongly than the numbers support, or a table and the report disagreeing.

**Scratch space.** You may rerun pieces in folders of your own: locally under `/private/var/folders/bz/mcd91b7943dgjb_pkmry9wtc0000gn/T/opencode/review_b2/`, and on NEMO under `results/sort_audit/analyses/review/b2/`. On NEMO run small jobs only, through the project launcher, with partition `ncpu` named. Change nothing in B2's folders, and leave B2's running jobs alone.

**What to write.** `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/review/B2_de_review.md`:
- a two-line verdict: sound, sound with corrections, or not sound;
- then each finding, ordered by how much it changes the conclusions, with where it is, what is wrong, why it matters and what to do;
- verified findings kept separate from suspected ones.

Your final message: the verdict and the findings that change a conclusion.
