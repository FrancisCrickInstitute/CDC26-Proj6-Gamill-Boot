---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 1033
received: 2026-11-13T09:27Z
agent_session: ses_e2bf046bcffe4JKYLvwSYQBPRN
state: completed
description: R1 sorted dataset inventory
---
<subagent sessionID="ses_e2bf046bcffe4JKYLvwSYQBPRN" state="completed" description="R1 sorted dataset inventory">
The inventory is written: 30 series, of which 5 were sorted for a cell population, 16 are usable only in an unsorted pool, and 9 are excluded. NEMO was readable after your update, so the only pending items are ones that need a job.

## Sorted series

| Series | Sorted for | Method | Where the sort is recorded | Unsorted control | Deposit vs authors' cleaning | Cells | Donors |
|---|---|---|---|---|---|---|---|
| GSE263468 | Neurons (NeuN+), alongside "All nuclei" | FANS on NeuN, positive | Per cell: `SORT` = `NeuN` / `All Nuclei` (prepared object: `sort_fraction`) | Yes: 165,074 All nuclei (41 donors) vs 259,454 NeuN+ (46 donors) | After | 424,528 | 46 |
| GSE129308 | Neuronal somas (MAP2+), split AT8+ / AT8− | FACS on MAP2 and AT8, positive | Per sample: file name and GSM title suffix | One donor only: 3,555 All nuclei, 7,125 NeuN+, 6,069 MAP2+ | Before | 140,085 | 16 |
| GSE146639 | Microglia | FACS on CD45+ CD11B+, positive | Per sample: GEO `cell type: microglia` | No | Before | 11,775 Smart-seq2, plus two unfiltered 10x libraries | 14 |
| GSE268599 | NeuN−/OLIG2− nuclei ("astrocyte-enriched") | FANS, negative | Paper and GEO protocol text only | No | Before | 1,230,371 | 32 |
| GSE327289 | NeuN−/OLIG2−, then only nuclei the authors labelled vascular or immune | FANS, negative, then selection by annotation | Paper, GEO, file name | No | After, and after cell-type selection | 37,265 | 71 |

## Counts in each class

- **Negative test:** 4 usable (GSE263468 NeuN+ fraction, GSE129308, GSE146639, GSE268599) and 1 limited (GSE327289, which can only test the authors' selection).
- **Sorted side of the positive test:** the same 4, plus GSE327289 in the same limited sense.
- **Unsorted pool:** 17, counting the All nuclei fraction of GSE263468. Six have no special caveat; eleven do (region, disease, cell calling still needed, or a DNA-dye-only sort).
- **Excluded:** 9 (one spatial, four organoid, two bulk, one developmental, one paediatric epilepsy surgery).

## Findings most likely to change the design

1. **The negative test means different things in different series.** Only GSE129308, GSE146639 and GSE268599 were deposited before the authors' cleaning. GSE263468, the largest and the only one with a real internal control, is post-QC, so blind typing there tests the sort and the QC together.

2. **GSE263468 has no author-stated purity, and the contamination to detect is under 1%.** The paper says only "enriched for neurons". The authors' deposited labels put 2,220 non-neuronal nuclei (0.86%) in the NeuN+ fraction, and the All nuclei fraction is itself 63.6% neuronal. I computed this from the team's label sidecar, not from the object. The sort is also constant within a library, so sample IDs leak it.

3. **Two of the five sorts are depletions, with no single target population to score.** For GSE268599 the test has to be "are neurons and oligodendrocytes absent, and what else is there". No file says which of the two collected fractions the 146 deposited libraries are; that they are NeuN−/OLIG2− is the team's inference.

4. **Two overlaps between series, both unconfirmed at barcode level:**
   - GSE129308's three unexplained libraries are one donor's MAP2+ somas, NeuN+ nuclei and All nuclei. The two nuclei libraries appear to be GSE263468 samples C0019 and C0020, which would give one NeuN+ library before and after the authors' cleaning.
   - 17 of the 23 "AD Progression" libraries in GSE327289 carry the names of BA20 libraries in GSE268599, which would give author labels for part of a pre-cleaning deposit.

   Both also mean a pool could double-count nuclei.

`datasets_ranking.md` says about 80% of GSE263468's nuclei are NeuN-sorted; the files say 61.1% are NeuN-sorted and 85.3% are neurons.

Beyond the brief's named sources, I read public GEO sample records and the small text tables under `results/skills_custom/TIER1/`. The second holds a teammate's cell typing of GSE263468 by sort fraction, which will need hiding from the cell-typing step.

## Still pending (each needs a job)

- Barcode checks for the two overlaps above.
- Fraction identity of each GSE268599 library.
- Chemistry (v2 or v3) of each GSE129308 library.
- Cell counts after cell calling for the unfiltered series.

Files are in `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/research/`:
- R1-sorted-dataset-inventory.md
- R1-sorted-dataset-inventory.tsv
</subagent>
