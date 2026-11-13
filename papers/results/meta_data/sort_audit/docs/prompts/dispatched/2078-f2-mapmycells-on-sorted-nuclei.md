---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 2078
dispatched: 2026-11-13T11:42Z
agent: general
description: F2 MapMyCells on sorted nuclei
background: True
follow_up_to: 
---
You are agent F2 of a six-agent fast track for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Your job is the one new piece of cell typing he asked for: per-cell subtype labels for the NeuN-sorted nuclei of GSE263468, made by a method that cannot see which nuclei were sorted.

Read `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/plan/2026-11-13-fasttrack.md` first and in full, then `docs/context/project-context.md` and `docs/context/nemo-facts.md` in the same folder.

## What you are making

On NEMO in `results/sort_audit/fasttrack/mmc_gse263468/`: `labels.tsv.gz` with the columns the brief's section 3 gives for your file, for every one of GSE263468's 424,528 nuclei, made with Allen MapMyCells (`cell_type_mapper`) against the SEA-AD middle temporal gyrus taxonomy, hierarchical, per cell, no clustering step.

Run it as two jobs in parallel: the 259,454 NeuN-sorted nuclei first, and the 165,074 unsorted nuclei of the same study second. Mrinal asked for the sorted nuclei; the unsorted ones are typed in the same way so that the comparison between the two fractions, which is the main analysis downstream, compares like with like.

## How

- The custom team has run this tool on this taxonomy. Its wrapper and notes are saved at `/private/var/folders/bz/mcd91b7943dgjb_pkmry9wtc0000gn/T/opencode/skill_custom/scripts/07_annotate.py` and `.../references/07_annotation.md`; its settings are `map_to_on_the_fly_markers`, `--query_markers.n_per_utility 15`, `--reference_markers.log2_fold_min_th 0.5`, normalisation `raw`, 100 bootstrap iterations at factor 0.9. The reference file is at `results/skills_custom/TIER1/env/references/mapmycells/precomputed_stats.20231120.sea_ad.MTG.h5`. Check whether that team's environment with `cell_type_mapper` installed can be used read-only from your job; if not, build one in your own folder. Use the same settings, so that your labels and the team's per-cell labels for the other studies are comparable, and record them.
- **Input.** The prepared object `results/skills_custom/TIER1n2/data_prep/GSE263468/GSE263468_prepared.h5ad` holds raw counts and the sort column. Write a query file per fraction that holds only the raw counts, Ensembl gene IDs and cell IDs, nothing else, and run the tool on that. The tool must not be given the sort column, the sample IDs, or anything else from `obs`.
- **One question to settle, because downstream steps depend on it.** With markers chosen "on the fly", a cell's label may depend on which other cells are in the file. Check it: label a random subset of a few thousand sorted nuclei on its own and compare with the same nuclei's labels from the full run. Report the agreement at each level. If labels do depend on the file, say how much, because the two fractions are run as separate files.
- Record run time, peak memory, how many query genes matched the taxonomy, and the distribution of each quality measure. One of our earlier research reports warns that at bootstrap factor 0.9 nearly every cell scores above 0.9 whether or not it is right; look at the tool's other measure (average correlation) too and say which is more informative.
- Ask for up to 16 CPUs and 128 GB per job; keep within 4 hours.

## What not to do

Do not open the authors' labels, and do not tabulate your labels by sort fraction or by any metadata. Your output is a label table; the analysis agents do the comparisons. Do not touch the files of agent A03, which is building a reusable MapMyCells skill in `results/sort_audit/dev_mapmycells/`.

Keep your scripts under `/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/mmc_gse263468/` and copy small outputs back there. When `labels.tsv.gz` is complete for both fractions and checked (one row per nucleus, unique keys matching the `cell_key` rule in the brief), write `READY` beside it. Your final message leads with whether both fractions are labelled, the run times, and the result of the independence check.
