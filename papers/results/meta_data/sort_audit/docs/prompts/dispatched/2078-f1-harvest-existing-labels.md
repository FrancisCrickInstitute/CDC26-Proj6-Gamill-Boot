---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 2078
dispatched: 2026-11-13T11:42Z
agent: general
description: F1 harvest existing labels
background: True
follow_up_to: 
---
You are agent F1 of a six-agent fast track for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Your job is on the critical path: four other agents are waiting for what you produce, so speed matters, and so does getting the joins exactly right.

Read `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/plan/2026-11-13-fasttrack.md` first and in full. Your task is its section 3, using the sources in its section 1. Then read `docs/context/project-context.md` and `docs/context/nemo-facts.md` in the same folder, and sections 3 to 6 of `docs/research/R5-team-pipelines-and-pooled-dataset.md`, which describe each source object and its quirks.

## What you are making

One per-cell table on NEMO, `results/sort_audit/fasttrack/harvest/cells.tsv.gz`, that puts every cell-type label anyone has already produced for the seven Tier 1 and Tier 2 studies beside each cell's study, library, donor, region, chemistry, sort fraction and pathology, with one join key. Plus `vocab_to_class.tsv`, `README.md`, and a `READY` file written last.

## What is hard about it

- **Cell IDs differ between sources.** The same nucleus is `GSE263468:<barcode>` in one object, `GSE263468_<barcode>` in another, and a bare barcode in a third; barcodes themselves end in library codes. Build the key from each source's study and original barcode, and prove the join: for every source and study, report how many cells matched, how many did not, and why. A join that silently matches 95% is not acceptable without an account of the 5%. Where a team's object has fewer cells than the deposit, that is expected (its quality control); say how many and confirm they are the cells it dropped, not a key mismatch.
- **Reading 35 GB objects.** You need `obs` only, never the matrix. Read the `obs` group with `h5py` directly (anndata's on-disk encoding: categorical columns are `categories` and `codes`); that takes a minute and little memory. Run it as a job, not on a login node. `n_counts`, `n_genes` and `pct_mito` need the counts: compute them from the per-study prepared objects in `results/skills_custom/TIER1n2/data_prep/` by streaming the sparse matrix in row chunks, as a separate job per study, and do this second so the label columns are not held up by it. If it takes long, write `READY` without those three columns, say so, and add them in a second file.
- **The sort fraction.** Every source spells it differently (R5 section 5 lists the traps: in one object "All nuclei" means both GSE263468's unsorted fraction and every unsorted study). Derive `fraction` from the per-study prepared objects and the study, not from the merged objects, and state the rule. GSE327289 is `depletion_sorted` throughout. The Tier 2 studies with dye-only sorts are `unsorted`.
- **Broad classes.** Map each vocabulary to the twelve classes as the brief says, provisionally, recording every value with its count and your basis. Map from the label's meaning, not from what it would make a result look like. Labels that are QC flags, doublets, "unassigned", or from another organ map to `outside_vocabulary`. For Azimuth, take the class from the deepest level that names one of the twelve (its level 3 lumps oligodendrocyte precursors with oligodendrocytes and microglia with macrophages, so the deeper levels decide those).
- **The clawbio team's seven-study object** may or may not be final; check its folder and log, use it if it is complete, and say which.

## Order of work

1. As soon as you can, and before anything else is complete, write the label columns for the custom team's object plus the authors' labels plus our Azimuth labels, with the metadata columns, and write `READY`. Those three sources cover everything the other agents need to start. Note in `README.md` which columns are still to come.
2. Then add fable5.1 and clawbio columns and the count-derived columns, rewriting the table and updating `README.md`. Write `READY` again with a new timestamp in it each time the table changes.

Keep your scripts under `/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/harvest/` and copy the small outputs (`vocab_to_class.tsv`, `README.md`, the per-source match counts) back there. Your final message leads with the match counts per source and study, then anything that did not join.
