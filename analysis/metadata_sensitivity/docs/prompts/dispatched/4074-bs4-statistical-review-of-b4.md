---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4074
dispatched: 2026-11-13T14:37Z
agent: general
description: BS4 statistical review of B4
background: True
follow_up_to: 
---
I need an independent statistical review of one analysis, by someone who did not write it, for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Work as a careful statistician of single-cell data and clustering would. Be specific, and be quick: aim to hand back within about an hour.

Read first: `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md` and `fast-analyses-context.md` beside it, for the data and shared definitions. As a model of the expected depth and format, read `analyses/review/B3_composition_review.md`.

## The analysis: B4, does the cluster structure hold when the data are filtered by a metadata flag?

Everything is in `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_sensitivity_clustering/`: `report.md` (an **interim** report, about 14:40 UTC), `methods.md` (with a protocol fixed before any result), `scripts/`, `tables/<object>/` and `actions_reasons_log.txt`. Its brief is `docs/prompts/track-b/dispatched/2266-b4-embedding-and-clustering-sensitivity.md`. Its NEMO folder is `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/analyses/metadata_sensitivity_clustering/`; read it with `ssh nemo`, read only, and never open `META_DATA.xlsx`.

**The design.** For each half of each flag, the analysis reclusters the half and compares it with the full-data reference. It uses AMI, kNN neighbourhood preservation and per-cluster best Jaccard, against 100 matched random subsets (same donors per study and condition; 50 for the ALL pool), at 50,000 nuclei. It runs two arms: H, the custom team's Harmony protocol, and U, without integration. It has a seed-to-seed ceiling. The verdict is "changes" if the one-sided p ≤ 0.025 for AMI or kNN.

Check, most important first:
1. **The matched random-subset null.** Is it the right comparison for a half? Does matching on donors per study and condition hold the half's other properties (nuclei per donor, cell-type mix, chemistry) fixed enough? Is the one-sided p with 51–100 subsets well defined, and how coarse is it? Is Bonferroni over two measures appropriate?
2. **The two arms.** In GSE327289 every AD donor is in one batch, so Harmony on study and batch partly removes AD structure. Is reading arm U for age and APOE right? Does integrating within each half (if that is what is done) bias the comparison?
3. **The measures.**
   - Is AMI against a reference clustering of the full data, at a fixed resolution, a sensible measure of whether "structure holds"?
   - Is kNN preservation computed on comparable spaces?
   - Are per-cluster losses rightly separated into flag, size and donor/study absence? Is "4 of 156 is about chance" right?
4. **The one "changes" verdict** (age < 72 y, interim, AMI p 0.019, arm H only). B4 reads it as confounded with tauopathy subtype in GSE327289. Is that right, and is the verdict stable as more subsets finish?
5. Anything reported more strongly than the numbers support, or a table and the report disagreeing.

**Scratch space.** You may rerun pieces in folders of your own: locally under `/private/var/folders/bz/mcd91b7943dgjb_pkmry9wtc0000gn/T/opencode/review_b4/`, and on NEMO under `results/sort_audit/analyses/review/b4/`. Keep NEMO jobs small, through the project launcher, with partition `ncpu` named. Change nothing in B4's folders. B4's jobs are still running, so do not touch them.

Write `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/review/B4_clustering_review.md`:
- a two-line verdict: sound, sound with corrections, or not sound;
- then each finding, ordered by how much it changes the conclusions, with where it is, what is wrong, why it matters and what to do;
- verified findings kept separate from suspected ones.

Your final message: the verdict and the findings that change a conclusion.
