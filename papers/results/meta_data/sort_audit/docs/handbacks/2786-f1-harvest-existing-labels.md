---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 2786
received: 2026-11-13T12:57Z
agent_session: ses_e2b48855bffeclguRjGdiPETMf
state: completed
description: F1 harvest existing labels
---
<subagent sessionID="ses_e2b48855bffeclguRjGdiPETMf" state="completed" description="F1 harvest existing labels">
The table is finished and `READY` is written: `results/sort_audit/fasttrack/harvest/cells.tsv.gz`, 891,195 rows by 65 columns. Every source joined completely: no source has a cell missing from the deposit or a duplicate key, in any study.

## Match counts per source and study

`cell_key` is `<accession>:<barcode as deposited>`, taken from `orig_barcode` in the per-study prepared objects. Each source's own ID was turned into this key by removing its study prefix and separator.

| Source | GSE263468 | GSE243292 | GSE303823 | GSE284141 | GSE327289 | GSE138852 | GSE287652 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Deposit | 424,528 | 122,606 | 87,470 | 178,406 | 37,265 | 13,214 | 27,706 |
| Authors' labels | all | all | all | all | all | all | all |
| Our Azimuth labels | all | all | all | all | (not run) | (not run) | (not run) |
| Custom team, matched | 394,349 | 121,693 | 86,930 | 152,281 | 36,958 | 12,267 | 27,027 |
| fable5.1, matched | 386,399 | 108,353 | 82,387 | 147,243 | 35,245 | 12,417 | 23,937 |
| clawbio, matched | 391,305 | 113,809 | 54,168 | 139,825 | 17,155 | 12,847 | 18,637 |

## What did not join

Nothing. Because every team cell found its deposit cell, each shortfall is exactly the cells absent from that team's object, never a key mismatch. Who those absent cells are:

- **Custom team:** I applied its stated quality-control rule to our own counts. In six studies 100% of its absent cells fail the rule and 0% of its kept cells do. In GSE263468, 68.5% of the absent fail it. The rest are most likely the team's stricter mitochondrial cap, which counts every mitochondrial gene where I counted the 13 protein-coding ones. The totals agree with the clawbio log, though I did not check that cell by cell.
- **clawbio:** it loaded only AD and control donors of two studies. Its absent cells are all DLB and PDD nuclei of GSE303823 and all PSP, PiD and CBD nuclei of GSE327289, plus its quality-control losses. It also removed a third of GSE287652 (9,069 cells), spread over all four diagnoses.
- **fable5.1:** the absent cells are its per-sample outliers and the doublets it removed.

## Cross-checks that agree

- **Sort fraction:** derived from the per-study objects and the study. It agrees with all three teams' sort fields in every cell. GSE263468 has 259,454 NeuN-sorted and 165,074 unsorted cells; GSE327289 is depletion-sorted throughout.
- **Pathology group:** identical to the custom team's own staging in every cell.
- **The other agent's authors' label table:** all 307 value counts agree, and it treats the same column as the authors' label in the five studies where it marks one. It marks none for GSE284141 and GSE287652.
- **fable5.1's copy of the authors' labels:** equal to ours in 100% of shared cells.
- **GSE284141 cluster names:** the deposit holds only cluster numbers. All 38 clusters matched their names exactly on the published per-diagnosis cell counts.

## Decisions to know about

- **clawbio:** its seven-study final object did not exist yet; the job that writes it was still pending. I used its combined object from overnight, which carries labels the team had finalised per study. The step still to run evaluates those labels and does not change them (I checked its script). So `cla_in_final` means "in the combined object".
- **Order of work:** the count columns finished in about a minute, so the first table (12:02 UTC) already had every planned column, with no gap to fill later.
- **Version 2 (12:56 UTC):** after your note about keeping every label at its own level, I added 20 columns at the end. They hold the custom team's finest label (`cell_state`), GSE138852's authors' subclusters, and each team's per-cell CellTypist labels for two reference models, each with confidence and broad class. A comparison job confirmed the first 45 columns are unchanged in every cell.
- **Broad classes:** all provisional; every value is in `vocab_to_class.tsv`, none unmapped. The choices most worth reviewing:
  - Neurons not called excitatory or inhibitory go to `outside_vocabulary`, because the twelve classes have no generic neuron. This covers about 19,000 Azimuth "Miscellaneous neuron" cells.
  - Azimuth labels from other organs, such as eye and retina, also go to `outside_vocabulary`. In all, 6.2% of Azimuth cells land there.
  - "Microglia-PVM" maps to microglia, and fable5.1's "Microglia (PVM-like)" also maps to microglia because the team named it so.
  - VLMC maps to fibroblast.

## Caveats for anyone using the table

- **Not blind:** the teams' curated labels were made by pipelines that could see the sort column, and they are smoothed over clusters. The per-cell MapMyCells, CellTypist and Azimuth labels use no metadata.
- **Assumed pathology:** for GSE138852, GSE284141 and GSE303823 the pathology group comes from clinical diagnosis; the `pathology_basis` column says so.
- **Missing mitochondrial genes:** GSE327289 has none of the 13, so its `pct_mito` is empty rather than 0. GSE138852 has 11 of the 13.

I never touched `META_DATA.xlsx` or Track B's `analyses/` folders.

Files are in `results/sort_audit/fasttrack/harvest/` on NEMO; scripts and copies of the small outputs are in `/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/harvest/`:
- `README.md`
- `vocab_to_class.tsv`
- `match_counts.tsv`
- `dropped_cells_profile.tsv`
- `actions_reasons_log.txt`
</subagent>
