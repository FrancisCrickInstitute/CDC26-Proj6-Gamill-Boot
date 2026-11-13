# Context for the fast analyses (2026-11-13, afternoon)

> **Update, about 12:30 UTC.** Track A has moved to another session and its two agents here were stopped. This session works on Track B only. Agents now on Track B: B1 (metadata structure of the embeddings), B2 (sensitivity of differential expression), B3 (sensitivity of composition), B4 (sensitivity of the embedding and clustering themselves), B5 (sensitivity of the 59 published claims). Do not write in `fasttrack/`, `workflow/`, `decisions/`, `config/` or any folder another agent owns; `COORDINATION.md` at the package root lists them. Track B's own log is `docs/log-track-b.md`.

> **Per-cell metadata already extracted.** A stopped agent copied the `obs` of every pooled object, the authors' sidecars, the Azimuth tables and the per-study prepared objects to parquet on NEMO: `results/sort_audit/analyses/concordance_existing_labels/obs/*.parquet`, described in `inspect/*.json` beside it. Unchecked. Use it to save time if it holds what you need, after checking it against the source objects; do not write in that folder.

Shared background for the Track B agents. Read `project-context.md` beside this file first. Written by the orchestrating agent for Mrinal Joshi.

## Why there are fast analyses

A full pipeline is being built by other agents (`docs/plan/`), with blind cell typing from scratch. Mrinal has asked for results sooner, on two tracks, using what the teams have already computed:

- **Track A: how well cell typing agrees, using the labels that already exist.** Three teams have already cell-typed the pooled datasets. Skip new cell typing, except for the NeuN-sorted nuclei of GSE263468 if any have no labels. Compute the overlap metrics: per-cell trajectories (what each author-labelled cell was called by each pipeline), per-class Jaccard with donor-level confidence intervals and jackknife, and the sort checks for GSE263468.
- **Track B: what in the metadata shapes the data.** Which metadata variables structure the embedding and the clustering (can a metadata value define a cluster?), and a sensitivity analysis: when the data are filtered by a metadata flag (for example female only, male only), do the findings still hold?

These labels and analyses are not blind in the sense of the full pipeline's spec. Say so wherever a result is reported.

## The datasets

Seven Tier 1 and Tier 2 studies: GSE263468, GSE243292, GSE303823, GSE284141 (Tier 1); GSE327289, GSE138852, GSE287652 (Tier 2). The team calls the pool of all seven `TIER1+TIER2 ALL`, and the pool without GSE263468 `TIER1+TIER2_excGSE263468` (folder names `TIER1n2`, `TIER1_TIER2`, `_nobig`, `excGSE263468`, `EXCLUDING_GSE263468`). Mrinal's status board, about 11:30 UTC:

| Pooled set | fable5.1 team | custom team | ClawBio team |
|---|---|---|---|
| TIER1 + TIER2 ALL | finished | finished | running |
| TIER1 + TIER2 excluding GSE263468 | finished | finished | finished |

The finished pooled objects on NEMO, under `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/`. Sizes and contents are from the research report `docs/research/R5-team-pipelines-and-pooled-dataset.md` (sections 3, 5 and 6), which read the teams' scripts and logs but did not open the objects:

| Pooled set | Team | Path | Nuclei |
|---|---|---|---|
| ALL | custom | `skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad` (35 GB) | 831,505 |
| ALL | fable5.1 | `fable5.1_skill/TIER1_TIER2/objects/06_annotated.h5ad` | 795,981 |
| excGSE263468 | custom | `skills_custom/TIER1n2excGSE263468/final/TIER1n2excGSE263468_annotated.h5ad` (10 GB) | 401,767 |
| excGSE263468 | fable5.1 | `fable5.1_skill/TIER1_TIER2_nobig/objects/06_annotation/06_final_annotated.h5ad` (9 GB) | 396,375 |
| excGSE263468 | ClawBio | `clawbio_skill/TIER1_TIER2_EXCLUDING_GSE263468/data/final/TIER1_TIER2_EXCLUDING_GSE263468_atlas_annotated.h5ad` (5 GB) | 355,586 |

The ClawBio ALL object, when it lands, is expected at `clawbio_skill/TIER1_TIER2/data/final/TIER1_TIER2_annotated.h5ad`. Each team folder has an `actions_reasons_log.txt` saying what was done. The objects are after each team's quality control, and the teams removed different cells.

Other inputs already on NEMO:

- Per-study objects with raw counts and every deposited cell: `skills_custom/TIER1n2/data_prep/<GSE>/<GSE>_prepared.h5ad`, with the authors' per-cell labels beside each in `author_labels_sidecar*.csv.gz`, and `sample_metadata_harmonised.csv`.
- Our own Pan-human Azimuth labels for every nucleus of the four Tier 1 studies (813,010), including all 259,454 NeuN-sorted nuclei of GSE263468: `azimuth_panhuman/<GSE>/<GSE>_panhuman_azimuth_labels.csv.gz`. Read with `keep_default_na=False`. Use `final_level_labels` and the per-level columns; the three "refined" columns are unreliable for brain. Details: `code/README.md` in this package.
- A teammate's evaluation harness, `evals/tech_eval_test/technical_evals/` (also in the repository, branch `evals-technical`): `cell_type_names.json` maps many spellings of cell-type names onto thirteen common class names, and `technical.py` already scores each run's labels against the authors' at that level. Reuse the name mapping; do not duplicate its scoring, extend it.

In the project repository (`FrancisCrickInstitute/CDC26-Proj6-Gamill-Boot`, read with `gh`):

- Branch `interface-branch`: `docs/datasets_backgrounds/snRNAseq_AD_metadata_inventory.xlsx`, `docs/datasets_studies.csv`, `docs/uos_notes.md`, `docs/uos_table_high_cell_type.csv`. The team's inventory of metadata per study and its "units of study" notes.
- Branch `jay/claims-reproducibility-20261113`: `analysis/claims_validation_nobig/`. A teammate's package that tests 59 published claims from the six studies of the excGSE263468 pool (`claims.csv`: gene, cell type, direction, comparison, and a `sex_subset` column). Its README says metadata sensitivity analyses "require separate panels". These claims are the published findings that a sensitivity analysis can check.
- Branch `claims-test`: the skill `ad-sc-claim-reproducer`, which reproduces differential-expression claims and scores each as reproduced, direction only, contradicted, not reproduced or untestable.
- Branch `cell-type-ontology-mapping`: `papers/results/meta_data/cell_types/` (the cell types each Tier 1 paper published, mapped to the Cell Ontology, with a `harmonised_class` column) and this package under `papers/results/meta_data/sort_audit/`.
- `papers/results/<GSE>/<slug>/ground_truth.md` on `main`: each paper's findings as the team recorded them.

ClawBio (public skill library, `/Users/mj/Documents/ClawBio`): `celltype-concordance` (Mrinal's, committed on branch `feat/celltype-concordance` in worktree `/Users/mj/Documents/ClawBio-worktrees/celltype-concordance`, being validated on NEMO now); `scrna-embedding` (batch-mixing diagnostics); `rnaseq-de` (pseudobulk differential expression with pydeseq2); `de-summary`; `diff-visualizer`; and, in an open pull request, `scrna-embedding-audit` (ClawBio PR #542, branch `feat/scrna-embedding-audit`), which scores embeddings against labels and batch with nine scib-metrics definitions re-implemented in numpy and scikit-learn. Use skills read-only from their own checkouts; never edit another agent's worktree.

## Shared definitions, so that the five agents agree

- **Donor** is the unit of replication everywhere. Cells are never treated as independent replicates. In GSE138852 each library pools two donors and the library is the unit.
- **Condition.** The primary contrast is Alzheimer's against control, using the harmonised per-cell field the custom team wrote (`High (AD)` against `Control/low`). **Correction, 13:50 UTC: in the custom team's objects that field is `ad_path_stage`; `ad_pathology_stage` is the fable5.1 team's field, with other values.** B1's `donor_flags.tsv` uses the right one. Donors marked `Intermediate` or `Non-AD dementia` are left out of that contrast and kept for descriptive analyses. Check the field exists and is per donor before relying on it; if a pooled object lacks it, take it from `sample_metadata_harmonised.csv`.
- **Broad cell classes** are the thirteen names of the team's `cell_type_names.json`, reached through its spelling table.
- **Metadata flags for the sensitivity analysis**, each a split of donors (or libraries) into two groups. Use these definitions, check each exists, and drop any that does not:
  - `sex`: female, male.
  - `chemistry`: 10x v3, anything else.
  - `region`: frontal (BA9, BA46, prefrontal, frontal), any other region.
  - `sort`: nuclei with no cell-type selection, nuclei selected by a sort (GSE263468's NeuN-positive fraction; all of GSE327289).
  - `apoe4`: at least one ε4 allele, none; only where genotypes are recorded.
  - `age`: at or above the median donor age of the pool, below it.
  - `pmi`: post-mortem interval at or above the median, below it.
  - `study`: each study left out in turn.
  Also record, per flag, how many donors of each condition fall in each group: a split that leaves fewer than three donors of a condition in a group cannot test that condition there.

## Rules

- **`/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/META_DATA.xlsx`: never read, list, open or copy it** without asking Mrinal first. This is an organisation rule recorded in the team's own skill.
- Other teams' files are read-only. Never change, move or delete them; never cancel a job that is not yours; never read `env/.env` or `env/.env.local`.
- Write on NEMO only in your own folder, `results/sort_audit/analyses/<your folder>/`. Write locally only in `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/<your folder>/`: code, small tables, figures, `report.md` and an `actions_reasons_log.txt` in the style of the teams' logs (each step, the command, the job ID, what came out, why).
- Nothing runs on a login node beyond listing, reading small text files and submitting jobs. Jobs go through the project launcher with `BABS_CMD` set and `--partition=ncpu` named; `docs/context/nemo-facts.md` and `docs/research/R4-workflow-and-reproducibility.md` section 3 say how. A Python environment with `anndata`, `h5py`, `pandas` and `scanpy`-era libraries exists at `results/azimuth_panhuman/env/` (read-only; build your own in your folder if you need other packages). The container has R 4.6.0 with Bioconductor 3.23.
- Up to 16 CPUs, 128 GB and 4 hours per job, at most four of your jobs queued or running at once. Read only the parts of an object you need (`obs`, one `obsm` entry, or the counts in chunks); never load a 35 GB object whole. Check free space before a large write.
- Send code to NEMO as files (`rsync`, `scp`), never by pasting into a terminal.
- Do not push anything to GitHub. The orchestrating agent does that.
- Your final message is read by the orchestrating agent, who will act on it. Lead with what was asked for and whether it is done. Separate what you ran from what you inferred, and say plainly what failed, was skipped or is provisional.
