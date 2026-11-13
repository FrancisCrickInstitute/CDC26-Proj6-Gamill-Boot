---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 574
dispatched: 2026-11-12T17:41Z
agent: general
description: Run Pan-human Azimuth on NEMO
background: True
follow_up_to: 
---
I need you to produce cell-type labels for about 813,000 human brain nuclei from four published Alzheimer's snRNA-seq studies, using Pan-human Azimuth, on the Francis Crick Institute's NEMO cluster. You are working for Mrinal Joshi, a member of a Crick data-challenge team (Project 6). This brief is everything you know about the task, so read it all first.

## Why this is wanted

The team is measuring how far its own cell typing agrees, cell by cell, with the labels each paper's authors published. A separate agent is building the tool that does the comparison. Your job is to supply "our" side of it: one label per nucleus, for every nucleus, made with an algorithm that no one on the team has already run. The three team pipelines on NEMO have used CellTypist and Allen MapMyCells. None has used Azimuth, which is why it was chosen.

Two properties of your output decide whether the comparison is worth anything:

- **It must be blind to the authors' labels.** Do not open, read or use any author annotation: not the `author_labels_sidecar.csv.gz` files, not label or cluster columns that may survive in an object's `obs`. Do not compare your labels with the authors' in any way, even as a sanity check. That comparison is the next step and it is not yours.
- **Every nucleus in each input must get a row.** Do no QC filtering and drop nothing. If the tool cannot label a cell, keep the row and say so in it.

## The method

Pan-human Azimuth is the Satija lab's current Azimuth: a neural-network classifier trained across 23 human tissues, distributed as the Python package `panhumanpy` (PyPI, version 1.0.0 when I checked; docs at https://satijalab.org/pan_human_azimuth/, source at https://github.com/satijalab/panhumanpy, paper "Organism-scale annotation with Pan-human Azimuth", bioRxiv 2026). I chose it over classic R Azimuth because it runs on CPU from an `.h5ad`, labels each cell independently, and ships a crosswalk from its labels to Cell Ontology terms, which the comparison needs.

What I know of the interface, from its tutorial: `panhumanpy.AzimuthNN(query, feature_names_col=...)` takes an AnnData or an h5ad path and runs inference in minibatches; `.cells_meta` is a DataFrame with `azimuth_broad`, `azimuth_medium`, `azimuth_fine`, `final_level_labels`, `full_hierarchical_labels` and a confidence column (`final_level_confidence`, formerly `final_level_softmax_prob`); `.map_to_cell_ontology(column, include_cl_id=True)` adds `<column>_CL` and `<column>_CL_ID`, with `unmapped` where there is no term. Model weights download from Zenodo into a cache on first use. Genes are matched by symbol.

What I do not know, and you must find out from the package's own documentation and source before running anything: what normalisation the model expects as input, what its built-in normalisation check does and when `normalization_override` is appropriate, and how it handles genes missing from the query. Getting the input scale wrong will produce confident nonsense, so settle this by reading, then confirm it with the checks below. Pin the package version and record the model version it used.

## The inputs

A teammate's pipeline has already written one clean object per study, with raw integer counts, gene symbols and Ensembl IDs side by side, and cell IDs prefixed by study (`GSE243292:AAACCTGAGAGCTTCT-1-I2`). Use these, read-only:

`/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/skills_custom/TIER1/data_prep/<GSE>/<GSE>_prepared.h5ad`

| Study | Nuclei | Notes |
|---|---|---|
| GSE263468 | 424,528 | 4.3 GB on disk, 61,541 genes, three chemistries including Drop-seq. The largest by far |
| GSE284141 | 178,406 | A pre-QC Cell Ranger matrix. Only 89,649 of these are in the authors' object. Label all of them anyway |
| GSE243292 | 122,606 | |
| GSE303823 | 87,470 | |

`prepare_summary.json` beside each object describes it, including where the counts are (`X` or a layer). Inspect each object's structure before use: where the raw counts live, which `var` column holds symbols, and whether the cell IDs are unique. Keep the cell IDs exactly as they are. If a prepared object turns out to be unusable, the original deposits are under `data/<GSE>/` with a `background.md` each, but tell me before going down that road for a Seurat `.rds`, because those need a lot of memory.

## Running on NEMO

`ssh nemo '<command>'` works from this machine (a first connection can take two minutes). You are user `ext-joshim`, Slurm account `u_datachallenge`, default partition `ncpu`. The cluster is busy, and teammates have large jobs queued on the same account. The project share is not mounted on this Mac, so read everything through `ssh`.

Nothing may run on the login nodes beyond listing or reading small files and submitting jobs. Jobs go through the project's container launcher at `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/env/R-4.6.0` (Singularity, driven by the variables `BABS_DOTENV`, `BABS_PROJECT_ROOT` and `BABS_CMD`). Read `env/README.md` there first. For a working pattern, including how to get `uv` and a Python environment inside the container, read `results/clawbio_skill/GSE243292/scripts/` (`00_setup_env.sh`, `common_env.sh`, `run_step.sh`) and that folder's `actions_reasons_log.txt`. Two traps are already recorded there: the launcher runs Singularity with `--cleanenv`, so `SLURM_CPUS_PER_TASK` is invisible inside the container, and a dependency set through the `SBATCH_DEPENDENCY` environment variable is not honoured, so pass `--dependency` on the command line. Do not read `env/.env` or `env/.env.local`.

Work only inside `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/azimuth_panhuman/`, which you create. Everything else on the share is read-only to you. Never delete, move or overwrite anything outside your folder, and never cancel a job that is not yours. Another agent is working in `results/celltype_concordance/`; leave it alone. The project disk is 81% full, so do not copy the input objects and do not write annotated copies of the expression data. Your outputs are small tables.

Job sizes: the environment setup job at most 4 CPUs, 16 GB, one hour. Each annotation job at most 16 CPUs, 128 GB, four hours, and no more than five jobs queued or running at once. Start with the smallest study as a pilot, look at its memory and run time (`sacct`), and size the others from that. If something needs more than these limits, stop and tell me.

Keep an `actions_reasons_log.txt` in your folder in the style of the other teams' logs: each step, the exact command, the job ID, what came out, and why you made each decision.

## What to produce

For each study, in your folder:

- A per-cell table (`.csv.gz`, or parquet if it is available without fuss): the cell ID, every label level panhumanpy returns, the confidence column, and the Cell Ontology name and ID for each label level from its built-in crosswalk. One row per nucleus in the input, in input order.
- A small manifest: input path, size and modification time; cells in and rows out; package and model versions and the weights file's checksum; the normalisation applied; how many of the model's genes were found in the query; job ID, peak memory and run time.

And once, for all four: the list of distinct labels at each level with their CL terms and how many nuclei carry each, and a list of the labels the crosswalk left unmapped.

## Checking your own work without touching the authors' labels

- Rows out equal cells in, and IDs are unique and unchanged.
- The label mix is plausible for adult human cortex: mostly neurons and oligodendrocytes, with astrocytes, microglia, OPCs and a few vascular cells. GSE263468 is about 60% NeuN-sorted, so expect it to be neuron-heavy. Labels from tissues that cannot be in cortex in any number (hepatocytes, say) point at an input problem.
- Canonical markers agree with the predicted broad class on a random subsample: for instance SNAP25, SLC17A7, GAD1, AQP4, MBP or PLP1, PDGFRA, CSF1R or P2RY12, CLDN5. This is the check that catches a wrong input scale or a gene-name mismatch.
- The confidence distribution per study, and per chemistry for GSE263468. Drop-seq nuclei are shallow, and I would like to know if they are labelled much less confidently.

Report these as you found them. If a check looks wrong, say so plainly and do not tune anything to make it look better.

## One question to answer by reading

Was any of these four datasets (GSE263468, GSE243292, GSE303823, GSE284141, or the papers behind them) in Pan-human Azimuth's training corpus? If so, agreement with the authors would be inflated. The paper's methods and the `satijalab/pha-training-data` repository should say what the brain training data were. Tell me what you found and where, or that you could not determine it.

## What to send back

Lead with whether all four studies are labelled and where the tables are. Then: rows per study against the expected counts; the label mix per study at the broad level; the results of each check; versions; job IDs with peak memory and run time; the answer to the training-data question; and anything that failed, was skipped or that you are unsure of. Keep what you verified by running it separate from what you inferred.
