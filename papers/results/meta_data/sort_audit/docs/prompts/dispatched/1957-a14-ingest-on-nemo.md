---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 1957
dispatched: 2026-11-13T11:26Z
agent: general
description: A14 ingest on NEMO
background: True
follow_up_to: 
---
You are one of fourteen agents working in parallel on one project for Mrinal Joshi, a scientist on a data-challenge team at the Francis Crick Institute. Together you are building a pipeline that tests whether sorted single-cell brain datasets contain what their authors say they contain, by cell-typing them without knowledge of the sort. Your package is **A14: ingest**. You establish, on the institute's cluster (NEMO), exactly what is in each input dataset, and write the per-cell metadata the rest of the pipeline is built on.

Read these before anything else, in this order:

1. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/context/project-context.md`: what the project is (two pages), and `docs/context/nemo-facts.md` beside it: how jobs are run on NEMO.
2. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/plan/2026-11-13-implementation-plan.md`: sections 1 to 4 in full, and your row in section 5. Contracts C3 and C14 are yours; the columns are binding because other agents are building readers for them now.
3. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/spec/2026-11-13-sort-audit-design.md`, sections 3.2, 3.4, 4.1, 4.4 and 7.3.
4. `/Users/mj/Documents/Opencode/cdc26-sort-audit/docs/research/R5-team-pipelines-and-pooled-dataset.md`, sections 3.3, 5 and 6 (what a teammate's "prepared" objects are said to contain), and `R1-sorted-dataset-inventory.md` for what each deposit is.

## Why this matters

The seven input objects were prepared by another team's pipeline. For four of them an earlier agent of ours has opened the files; for three we know them only from that team's scripts. Everything downstream assumes each object holds raw integer counts for every cell its authors deposited, with a usable library and donor for each cell. If that is wrong for one study, every result for it is wrong, quietly. You are the check. You are on the sealed side of the pipeline: you may and must read sort columns, sample names and the authors' labels.

## What to make

On NEMO, in `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/ingest/`, with copies of the small files under `/Users/mj/Documents/Opencode/cdc26-sort-audit/config/ingest/`. Cover all seven Tier 1 and Tier 2 studies; finish the six of run 1 first (the plan's section 1 says which). Inputs: `results/skills_custom/TIER1n2/data_prep/<GSE>/<GSE>_prepared.h5ad`, with the files beside each (`prepare_summary.json`, sample tables, the authors' label sidecar), and the deposits under `data/<GSE>/` with a `background.md` each. All of these are other people's files: read only.

1. **A check of each prepared object against its deposit**, as a table and a short note per study: cells and genes against the deposit; whether the counts are integers and where they are; whether cell identifiers are unique; which columns hold library, donor, region, chemistry and sort fraction, and their values; anything that does not match what R5 or R1 says. One known oddity to explain: the GSE327289 object is said to have 17,176 genes against 17,191 in the deposit.
2. **`author_label_values.tsv`**: for every study, each distinct value of each authors' label column with its number of cells (columns `accession`, `column`, `value`, `n_cells`). Another agent is waiting for this file to map the labels, so produce it as early as you can and put a copy at `/Users/mj/Documents/Opencode/cdc26-sort-audit/config/ingest/author_label_values.tsv`. Also `library_values.tsv`: every library identifier with its cells, donor, region, chemistry and sort fraction; the agent writing the answer key needs it.
3. **Sealed cell metadata** (contract C3), one file per study. The region groups and chemistry families are defined in spec 7.3. Pathology group comes from each study's own donor table: say which column and which values you mapped to low, intermediate and high, and leave it empty where the study gives nothing usable. Where one library pools several donors, the donor is the library, and say so.
4. **A source description** (contract C14) per study, for the skill that will make the stripped copies.
5. **The barcode comparison** of spec 3.4, as far as it can be done cheaply: between the seven studies, and between GSE263468 and the two libraries of GSE129308 named in R1 (the deposit is a small archive of per-library files). The comparison of GSE327289 with GSE268599 needs barcode lists out of a 10.9 GB archive; do it only if the barcode files can be listed and extracted to node-local `/tmp` without unpacking the rest, and say if you did not. Apply the rule in the spec for when two libraries count as the same, and report the overlaps you find with the expected chance overlap beside them.

## How to work on NEMO

Reading an object's metadata is a job, not a login-node command. A Python environment with `anndata`, `h5py` and `pandas` already exists at `results/azimuth_panhuman/env/` (ours; use it read-only, or build a small one in your folder). The earlier agent's reader, which opens these files without loading the count matrix, is at `/Users/mj/Documents/Opencode/cdc26-sort-audit/code/nemo/azimuth_panhuman/scripts/01_inspect_inputs.py`, with the columns it found for four studies in `code/nemo/azimuth_panhuman/inspect/inputs_inspection.json`. Follow the NEMO rules in section 3 of the plan. Checking that counts are integers needs a sample of the matrix, not all of it. Keep an `actions_reasons_log.txt` in your folder: each step, the command, the job ID, what came out.

## What to watch for

- A check that passes because it compared a file with a summary derived from the same file proves nothing. Compare with the deposit, or with numbers the authors published, and say which.
- If an object fails a check, do not repair it. Report exactly what is wrong and what it affects.

Your final message is the hand-back described in section 3 of the plan, led by a one-line verdict per study (usable as it is, usable with a stated caveat, or not usable) and the overlaps found.
