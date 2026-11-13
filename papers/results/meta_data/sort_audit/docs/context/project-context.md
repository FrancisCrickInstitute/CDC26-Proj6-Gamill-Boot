# Project context: the sort audit

> **Two sessions now work in this package** (2026-11-13, midday): Track A (cell typing, the sort tests) and Track B (metadata structure and sensitivity). Read `COORDINATION.md` at the package root before writing anything.

Shared background for every agent working on this project. Written 2026-11-12 by the orchestrating agent for Mrinal Joshi. Facts below were checked on that date unless marked otherwise.

## The team and its question

Crick Data Challenge 2026, Project 6 ("Gamill-Boot"): which cell-type-specific transcriptional changes in the Alzheimer's disease brain reproduce across public single-cell and single-nucleus RNA-seq datasets, and how far can agent-run analyses be trusted to find out? Mrinal Joshi is a member of the team. Several teammates are running agent-driven pipelines in parallel on the same data.

## The idea this project implements

Many public brain datasets were made from sorted material: nuclei or cells enriched for one population before sequencing, for example NeuN-positive nuclei for neurons, or a microglia sort. Sorting buys depth in the population of interest. It also makes the dataset hard to trust, for two reasons, and Mrinal wants a test for each.

**The negative sort test (purity).** Did the sort let anything else in? Take the whole sorted dataset. Give it to a cell-typing step that has been told nothing about what the dataset is supposed to contain. See which cell populations it recovers and with what confidence. If the authors say "neurons" and blind cell typing also finds oligodendrocytes, the deposited population is not pure. The same test applies to any sorted population, not only neurons.

**The positive sort test (completeness).** Did the sort capture all of the population? A sort marker can miss part of a cell type (NeuN does not label every neuron). To test this, pool many unsorted studies, cell-type the pool, and pull out the population of interest computationally ("pseudo-enrichment": pooling gives enough cells of each subtype without sorting). Then compare that population with the sorted one: are the same subtypes present, in comparable proportions, with the same expression profiles? Where they differ, the sort may have missed something. Overlap measures such as the Jaccard index, with honest confidence intervals, are part of the answer.

**Blindness is the point of both tests.** The agent or step that assigns cell types must not know what the authors sorted for or what they reported. A dataset's accession number, file names, metadata columns and paper would all give that away.

**Order of work.** The negative test comes first and runs on the sorted datasets already on NEMO. The positive test needs the pooled unsorted dataset, which teammates are building and which is expected on NEMO on the morning of 2026-11-13. Its location is not yet known.

## What Mrinal has asked for

1. A set of reusable skills: the cell-typing skill, the supporting skills it needs (for example a correlation mapper for comparing expression profiles), and one skill for each test, each runnable on any subset of data.
2. The whole thing constructed as a Snakemake pipeline that runs on NEMO and that a human can read and follow.
3. Everything documented as one package that someone else could pick up and re-run: what was done, why, every prompt given to an agent, and the context each agent had.
4. The work done by a group of sub-agents, in this order: a thorough spec that Mrinal reviews, then an implementation plan, then implementation.

## Where things are

**Project repository** (private): `FrancisCrickInstitute/CDC26-Proj6-Gamill-Boot`. Read it with `gh` (for example `gh api "repos/FrancisCrickInstitute/CDC26-Proj6-Gamill-Boot/contents/<path>?ref=<branch>" --jq .content | base64 -d`). `main` is protected and needs one approving review.

- `datasets_ranking.md`: the team's overview of 30 GEO series, tiered by usability.
- `papers/context/<GSE>/<slug>/background.md`: the study's background.
- `papers/results/<GSE>/<slug>/`: `paper.md`, `supplement.md`, `ground_truth.md`, `rubric.md`, `supp_files_index.md`, `code/`.
- `papers/results/papers_and_sup/<GSE>/`: the PDFs and supplementary workbooks.
- `papers/results/meta_data/cell_types/`: cell types the authors of the top four datasets published (`cell_types_top4.tsv`). On branch `cell-type-ontology-mapping` (open PR #8) the folder `ontology/` maps those 141 labels to the Cell Ontology, release 2026-06-08.
- Branches `skill_custom`, `skill_clawbio`, `claude/scrnaseq-best-practices-384bf8`: three teams' analysis skills under `SKILLS/`.

**NEMO** (the Crick HPC): `ssh nemo '<command>'` works from this Mac as user `ext-joshim`. Project root: `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot`.

- `data/<GSE>/`: the GEO supplementary files for each series, with a `background.md` describing the files, dimensions and metadata. `data/readme.md` describes the download.
- `env/`: the container launcher (`R-4.6.0`) and its `README.md`. Never read `env/.env` or `env/.env.local`.
- `results/clawbio_skill/`, `results/fable5.1_skill/`, `results/skills_custom/`: teammates' pipeline runs. Each keeps an `actions_reasons_log.txt`.
- `results/skills_custom/TIER1/data_prep/<GSE>/`: one clean object per study for the top four datasets (`<GSE>_prepared.h5ad`, raw counts, study-prefixed cell IDs) and the authors' per-cell labels held out in `author_labels_sidecar.csv.gz`.
- `results/celltype_concordance/` and `results/azimuth_panhuman/`: being written right now by two other agents of ours (see below). Leave them alone.
- Slurm account `u_datachallenge`, default partition `ncpu`, also `nhmem` and `nint`. The cluster is busy. Nothing may run on the login nodes beyond listing or reading small files and submitting jobs.
- The project share is not mounted on this Mac. Read it through `ssh`.

**ClawBio** (public skill library, github.com/ClawBio/ClawBio): local checkout at `/Users/mj/Documents/ClawBio`. `AGENTS.md` and `templates/SKILL-TEMPLATE.md` are its rules for building a skill. Existing skills that matter here: `scrna-orchestrator`, `scrna-embedding`, `nfcore-scrnaseq-wrapper`, `geo-fetch`, `article-data-fetcher`, `celltype-specificity-profiler`.

**Skills Mrinal has built or is building** (ClawBio-conformant, in local worktrees under `/Users/mj/Documents/ClawBio-worktrees/`, not yet on GitHub):

- `paper-celltype-extractor`: records which cell types a study's authors published, with counts and sources.
- `celltype-ontology-mapper` (v0.2.1): maps cell-type labels to Cell Ontology terms as an SSSOM mapping set.
- `celltype-concordance`: being built now. Compares, cell by cell, the authors' labels with ours, on Cell Ontology terms, with per-class Jaccard and donor-level confidence intervals. Its brief, including the statistical design and its sources, is at `/Users/mj/Documents/Opencode/docs/superpowers/specs/2026-11-12-celltype-concordance-skill-builder-prompt.md`.

**Cell typing already dispatched.** Teammates' pipelines have used CellTypist and Allen MapMyCells. Ours is Pan-human Azimuth (the `panhumanpy` Python package), running now over the top four datasets, blind to the authors' labels, writing per-cell labels with Cell Ontology terms to `results/azimuth_panhuman/`.

## This package

`/Users/mj/Documents/Opencode/cdc26-sort-audit/` is the documentation package. `docs/prompts/` holds every agent brief verbatim, `docs/context/` the context agents were given, `docs/research/` the research reports, `docs/log.md` the activity log. The Snakemake workflow will live under `workflow/` once the spec is approved.
