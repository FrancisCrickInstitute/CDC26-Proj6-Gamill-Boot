# Research brief R1: which datasets were sorted, for what, and what the authors say is in them

Read `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md` first. It explains the project, the two tests and where everything is.

## Why this is needed

I am writing the spec for the sort audit. Before I can design the negative sort test I need to know, for every dataset the team holds, whether it was sorted, what for, and what its authors claim the sorted material contains. Your report becomes three things in the spec: the list of datasets each test can run on, the sealed answer key that blind cell typing will later be scored against, and the list of things that must be hidden from the cell-typing step so that it stays blind.

You are a research agent. You are allowed, and expected, to read everything about each study. The blindness rule in the context file applies to the cell-typing step later, not to you.

## What to find out

Go through every GEO series under `data/` on NEMO (list the folder; expect about 30). Start from `datasets_ranking.md` in the project repository, then for each series read `data/<GSE>/background.md` on NEMO and, in the repository, `papers/context/<GSE>/<slug>/background.md` and the Methods in `papers/results/<GSE>/<slug>/paper.md`. Go to `supplement.md`, `ground_truth.md` or the supplementary workbooks when those do not settle a question. Some series have more than one paper.

For each series, establish:

1. **Was the material sorted or enriched before sequencing?** If so: for which population; by what method and marker (for example FANS on NeuN, with the antibody and gate if stated); whether selection was positive or negative; and which fractions were sequenced and deposited.
2. **Where the sort is recorded.** Per cell in the deposited object (which column, which values, how many cells in each), per sample, or only in the paper.
3. **Whether there is an internal control.** Unsorted material from the same donors and protocol in the same series is the cleanest comparison there is for both tests. Say which series have it and how many cells and donors on each side.
4. **What the authors say the sorted fraction contains.** The populations and proportions they report, any purity figure and the evidence for it, and any off-target cells they acknowledge.
5. **Whether the deposit is before or after the authors' own cleaning.** If they removed non-target clusters, doublets or low-quality cells before depositing, then blind cell typing of the deposit tests their cleaning and not the sort. This distinction matters a great deal to the design, so look for it specifically and quote what they say.
6. **The practical facts.** Species, tissue and region, single cell or single nucleus, chemistry, file format, cells by genes, whether raw integer counts are available, whether cell calling is still needed, whether per-cell author labels exist, number of donors, size on disk.

Then classify each series: usable for the negative test; usable as the sorted side of the positive test; usable in an unsorted pool; or excluded, with the reason (bulk, organoid, spatial, wrong species and so on). A series can be in more than one class. One I already know of: GSE263468 carries both NeuN-sorted nuclei and "All nuclei" from the same donors.

For each series usable in the negative test, add a short blinding note: every identifier or field that would tell a cell-typing step what was sorted (accession, file names, sample names, metadata columns and their values).

## Standards

Support each key claim with the file it came from and the sentence that says it, quoted. Where the sources disagree, give both. Where you could not find something, say "not found" and list what you read. Do not infer a sort from a dataset's cell-type composition: that is the very inference the project exists to test.

## Access

Read-only. Use `gh` for the repository and `ssh nemo` for the share. On NEMO, list folders and read small text files only (`ls`, `cat`, `head`, `grep`): no Python, no opening data objects, no Slurm jobs, and never `env/.env` or `env/.env.local`. Write nothing on NEMO. Two other agents are working in `results/celltype_concordance/` and `results/azimuth_panhuman/`; leave both alone.

## Deliverables

Write two files and nothing else:

- `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/research/R1-sorted-dataset-inventory.tsv`: one row per series, one column per fact above, plus the classification.
- `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/research/R1-sorted-dataset-inventory.md`: a section per sorted series with the quoted evidence and the blinding note, a short section listing the unsorted and excluded series, and a closing list of anything uncertain.

Your final message to me should give: the table of sorted series (population, method, where the sort is recorded, internal control or not, deposit before or after cleaning, cells, donors); the counts in each class; and the three or four findings most likely to change the design.
