# Sort audit: implementation plan

Written 2026-11-13 by the orchestrating agent. It turns the design spec (`docs/spec/2026-11-13-sort-audit-design.md`, second draft) into twenty work packages for twenty agents. Mrinal asked for this to be planned, built and run on the Tier 1 and Tier 2 studies on NEMO as fast as it can be done well.

Every agent reads sections 1 to 4 of this plan, then its own work package in section 5, then the spec sections its package names. The spec is the authority on what to build and why. This plan is the authority on who builds what, where, and how the pieces fit.

## 1. The goal of this round

Run the Tier 1 and Tier 2 studies through the pipeline on NEMO, in two runs. Mrinal's instruction (2026-11-13, late morning) is to use the set the team calls `TIER1+TIER2_excGSE263468` first: it is the one set all three team pipelines have finished.

- **Run 1: the six studies of `TIER1+TIER2_excGSE263468`.** Every row of the table below except the first.
- **Run 2: GSE263468.** It follows as soon as run 1 is through the freeze. It is the only dataset with sorted and unsorted nuclei from the same donors, so the NeuN tests need it.

Every package that prepares inputs (A12, A13, A14) covers all seven studies and delivers the six of run 1 first.

| Study | Nuclei | Prepared object on NEMO | Sorted material |
|---|---|---|---|
| GSE263468 (run 2) | 424,528 | yes | 128 NeuN-sorted libraries, 115 unsorted |
| GSE243292 | 122,606 | yes | none |
| GSE303823 | 87,470 | yes | none |
| GSE284141 | 178,406 | yes | none |
| GSE327289 | 37,265 | yes | all (depletion, then the authors' selection) |
| GSE138852 | 13,214 | yes | none (DNA-dye sort only) |
| GSE287652 | 27,706 | yes | none (DNA-dye sort for some samples) |

Prepared objects: `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/skills_custom/TIER1n2/data_prep/<GSE>/<GSE>_prepared.h5ad`. They are another team's files: read them, never change them.

Run 1 ends with: the blind stage and the freeze for the six; then, after Mrinal approves unblinding, calibration on the five unsorted studies, the comparison of our labels with the authors' for every study that has them, and the negative test for GSE327289. Run 2 adds the negative test and the positive test for GSE263468, with the five unsorted studies of run 1 as its pool.

## 2. Where things live

| Thing | Place |
|---|---|
| This package (spec, plan, workflow, config, decisions, docs) | `/Users/mj/Documents/Opencode/cdc26-sort-audit/` on Mrinal's Mac. The orchestrating agent copies it to GitHub. Agents do not push anything |
| ClawBio, the skill library | `/Users/mj/Documents/ClawBio` (main checkout; do not work in it) |
| A skill under construction | Its own worktree `/Users/mj/Documents/ClawBio-worktrees/<skill-name>`, branch `feat/<skill-name>`, created from branch `feat/celltype-ontology-mapper` (which holds `celltype-ontology-mapper` 0.2.2). Create it with `git -C /Users/mj/Documents/ClawBio worktree add /Users/mj/Documents/ClawBio-worktrees/<skill-name> -b feat/<skill-name> feat/celltype-ontology-mapper`, then run `uv sync` in it |
| The integration branch | `feat/sort-audit-skills`, worktree `/Users/mj/Documents/ClawBio-worktrees/sort-audit-skills`. Created by package A15. Nobody else touches it |
| Our work on NEMO | `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/`, one subfolder per package as named in section 5. Reach NEMO with `ssh nemo '<command>'` |
| What is known about NEMO | `docs/context/nemo-facts.md` and `docs/research/R4-workflow-and-reproducibility.md` sections 3 and 4 |
| The classifier run already done | `code/nemo/azimuth_panhuman/` (scripts, logs, summaries) and on NEMO `results/azimuth_panhuman/` (label tables, and a working environment under `env/`) |

Three worktrees that already exist belong to other work and are read-only for everyone here: `celltype-ontology-mapper`, `paper-celltype-extractor`, `celltype-concordance`.

## 3. Rules for every agent

**Building a skill.** ClawBio's `AGENTS.md` and `templates/SKILL-TEMPLATE.md` are binding: every template section, tests written first and seen to fail, a Hypothesis property test for any maths, synthetic demo data that says it is synthetic, `--input`, `--output` and `--demo`, the reproducibility bundle through `clawbio.common.reproducibility`, and every command through `uv run`. Use `author: Mrinal Joshi`. Keep Crick paths, project names and GEO accessions out of the skill. Two departures from `AGENTS.md`, to avoid ten branches colliding: **do not** register the skill in `clawbio/cli.py` and **do not** regenerate `skills/catalog.json`. Package A15 does both once. Commit on your own branch; do not push.

**Dependencies.** numpy, pandas, scipy, scikit-learn, matplotlib, anndata and pyyaml are core. scanpy is in the `scrna` extra (`uv sync --extra scrna`). Add anything else only if the task cannot be done without it, as a named extra, with tests that skip when it is missing.

**Tables.** Every table that passes between two packages is a tab-separated file, gzipped when large (`.tsv.gz`), with a header row. Read with `keep_default_na=False` and explicit dtypes: `NA`, `False` and the empty string occur as values. Booleans are written `true` and `false`. No parquet.

**NEMO.** Nothing runs on a login node except listing, reading small text files and submitting jobs. Jobs go through the project launcher with `BABS_CMD` set and `--partition=ncpu` named. Unless your package says otherwise: at most 8 CPUs, 64 GB and 60 minutes per job, at most four jobs queued or running at once. Write only inside your own subfolder of `results/sort_audit/`. Never delete, move or overwrite anything outside it, never cancel a job that is not yours, never read `env/.env` or `env/.env.local`. Check free space (`df -h /nemo/project/proj-datachallenge`) before a large write and stop below 50 GB free. Send code to NEMO with `rsync` or `scp` of files, never by pasting into a terminal. The cluster is down on Monday 16 November from 10:00 to 18:00; leave nothing queued across it.

**The answer key.** `docs/research/R1-sorted-dataset-inventory.md` and the spec say what each dataset was sorted for. Agents building skills do not need that knowledge and their skills must not contain it: a skill is tested on synthetic data with a planted answer. No agent may tune a threshold, a marker panel or a parameter by looking at how a real sorted dataset comes out.

**Honesty.** Your final message is read by the orchestrating agent, who acts on it. Put first what was asked for and whether it works. Separate what you ran from what you inferred. If something failed, was skipped, or is a stub, say so plainly. If a contract in section 4 is wrong or cannot be met, say so and say what you did instead; do not quietly change it.

**Hand-back.** End with: the paths and commit hashes of what you made; the test commands you ran and their real pass and fail counts; what is unfinished; anything another package needs to know; questions.

## 4. Contracts between packages

Column names are exact. Extra columns are allowed and ignored by readers.

**C1. Stripped copy** (`dataset-blinder` writes; classifiers, the profiler and `mixture-builder` read). An `.h5ad` holding only:
- `X`: raw integer counts, CSR;
- `obs` index: `<code>_<7-digit number>`, in shuffled order;
- `obs["library"]`, `obs["donor"]`: opaque strings (`L001`, `P001`);
- `var` index: Ensembl gene ID without version; `var["symbol"]`: gene symbol, possibly empty. A gene with neither is dropped; where two rows share an Ensembl ID their counts are summed.
- Nothing else: no other `obs` or `var` columns, no `uns`, `obsm`, `obsp`, `layers`, `raw`.

**C2. ID map** (`dataset-blinder` writes; sealed side reads). `idmap.tsv.gz`: `cell_id`, `orig_cell_id`, `library`, `orig_library`, `donor`, `orig_donor`.

**C3. Sealed cell metadata** (package A14 writes). One `cells.tsv.gz` per study: `accession`, `orig_cell_id`, `orig_library`, `orig_donor`, `region`, `region_group` (`frontal`, `parietal`, `occipital`, `temporal`, `entorhinal`), `chemistry`, `chemistry_family` (`10x`, `dropseq`, `smartseq`), `pathology_group` (`low`, `intermediate`, `high`, or empty), `modality` (`nucleus`, `cell`), `author_label` (the authors' per-cell label string, empty where the deposit has none).

**C4. Label table** (each classifier skill writes). `tables/labels.tsv.gz`: `cell_id`; `level_1` … `level_k`, most general first, empty where the classifier gave none; `confidence` (the classifier's own measure, empty if it has none); `unplaced` (`true` where the classifier declined to label the cell or its levels do not form one path). `result.json` records `classifier`, `version`, `reference`, `level_names` (for example `["class", "subclass", "supertype"]`) and `confidence_kind`.

**C5. Evidence table** (`cell-evidence-profiler` writes). `tables/evidence.tsv.gz`: `cell_id`, `library`, `n_counts`, `n_genes`, `pct_mito`, `doublet_score`, `doublet_flag`, and one `marker_frac__<class>` column per broad class. `tables/panel_used.tsv`: `broad_class`, `gene_id`, `symbol`, `kept`, `detection_rate`.

**C6. The twelve broad classes**, spelled exactly: `excitatory_neuron`, `inhibitory_neuron`, `astrocyte`, `oligodendrocyte`, `oligodendrocyte_precursor`, `microglia`, `other_myeloid`, `lymphoid`, `endothelial`, `mural`, `fibroblast`, `ependymal`. A thirteenth value, `outside_vocabulary`, is not a class.

**C7. Marker panels** (A12 writes). `config/marker_panels.tsv`: `broad_class`, `symbol`, `gene_id`, `source`.

**C8. Label-to-class table** (A13 writes, one per classifier). `label_to_class.tsv`: `classifier`, `level`, `label`, `broad_class` (C6, or `outside_vocabulary`), `cl_id`, `cl_label`, `basis`. To get a cell's class: go from its most specific level to its most general and take the first label whose `broad_class` is one of the twelve; if none, `outside_vocabulary`.

**C9. Answer key** (A12 writes). `decisions/answer_key/answer_key.tsv`, one row per library: `accession`, `orig_library`, `fraction` (`sorted`, `unsorted`), `gate`, `gate_kind` (`positive`, `depletion`, `selection`, `none`), `target_classes` (C6 names joined by `;`, empty when unsorted), `target_classes_alt` (a second reading, or empty), `deposit_cleaning` (`before`, `after`), `in_pool` (`true` if the library is unsorted reference material), `pool_flags`, `source`.

**C10. Assembled cell table** (the workflow's `assemble_cells` step writes, in A10; both audit skills read). `cells.tsv.gz`, one row per cell of every dataset in a run:
- identity: `cell_id`, `dataset`, `library`, `donor`, `unit` (donor, region and chemistry joined);
- design: `fraction`, `gate_kind`, `target_classes`, `in_pool`, `region_group`, `chemistry_family`, `pathology_group`, `modality`;
- primary classifier: `p_class`, `p_unplaced`, `p_confidence`, `p_label`;
- second classifier: `s_class`, `s_subclass`, `s_supertype`, `s_quality`;
- evidence: every column of C5 except `cell_id` and `library`, plus `passes_qc`;
- authors: `author_label`, `author_class` (C6 or empty).

**C11. Skill rules.** `sort-purity-audit` and `sort-completeness-audit` each ship `references/rules_default.yaml` holding every value the spec says is fixed at lock 1 (spec 6.2, 7.2), with a comment on each giving the spec section. A run passes `--rules <file>`; the skill records the file's hash in its result.

**C12. Two modes.** Both audit skills take `--mode calibrate` (reads C10 restricted to `in_pool` cells; writes `calibration.json` and its tables) and `--mode score` (reads C10 and `--calibration <dir>`; refuses to run without it).

**C13. Launching.** A workflow rule runs a skill as `workflow/scripts/launch.sh --root <folder the container may see> --threads <n> --receipt <file> -- <command and arguments>`. `launch_local.sh` has the same interface and uses no container. A11 writes the first, A10 the second.

**C14. Source description** (A14 writes one per study; `dataset-blinder` reads). `source.yaml` with keys: `path`; `counts` (`X` or `layers/<name>`); `gene_id` (`index` or `var/<column>`); `symbol` (`index` or `var/<column>`); `cell_id` (`index`); `library` (`obs/<column>`); `donor` (`obs/<column>`).

**C15. Snakemake.** Version 9.27.1 with `snakemake-executor-plugin-slurm` 2.8.0, pinned in `controller/` (already created, with its lock file). A10 uses it on the Mac; A11 builds the same lock on NEMO.

**C16. Decision records** follow spec 9.4: a folder `decisions/<step>/<scope>/` holding `decision.tsv` (the table a rule reads), `DECISION.md` (what was decided and why, with `status: proposed`), `request/` (what the decision was made from), `response/`, and `provenance.json`. Only Mrinal changes a status to `accepted`.

## 5. Work packages

Wave 1 starts now and its fourteen packages run in parallel. Waves 2 and 3 are started by the orchestrating agent as their inputs arrive.

### Wave 1

| ID | Package | Makes | Spec | NEMO subfolder |
|---|---|---|---|---|
| A01 | Skill `dataset-blinder` | C1 and C2 from any `.h5ad` given a small description of where its counts, gene names, library and donor are; a key commitment; a leak scan with the scope of spec 10.2 item 4 | 10 | none |
| A02 | Skill `celltype-azimuth` | C4 from C1 with Pan-human Azimuth, per cell. Start from the scripts of the run already done. Check on NEMO that it reproduces that run's labels on one study | 6.3, 8 | `dev_azimuth/` |
| A03 | Skill `celltype-mapmycells` | C4 from C1 with Allen MapMyCells (`cell_type_mapper`) against the SEA-AD MTG taxonomy, hierarchical, per cell, no cluster step. Check on NEMO on one study, and check that a cell's label does not depend on which other cells are in the file | 6.3, 8 | `dev_mapmycells/` |
| A04 | Skill `cell-evidence-profiler` | C5 from C1 and C7, with the pruning rule of spec 6.2 | 6.2, 6.3 | none |
| A05 | Skill `mixture-builder` | Synthetic doublets and cells loaded with foreign counts, in the C1 format, with a truth table | 6.6 item 4 | none |
| A06 | Skill `sort-purity-audit` | The negative test from C10: statuses, both purities, intervals, floor, detection limit, detection calls, controls; and the interval simulation of spec 6.6 | 6 | none |
| A07 | Skill `expression-profile-correlator` | Spec 7.9 from counts and a cell table | 7.9 | none |
| A08 | Skill `neighbourhood-abundance` | Spec 7.7 from an embedding and a cell table | 7.7 | none |
| A09 | Skill `sort-completeness-audit` | The positive test from C10 and the outputs of A07 and A08 | 7 | none |
| A10 | The workflow | `workflow/` (Snakefile, one rule file per stage, `assemble_cells`, the three locks, the approval gate, receipts), `launch_local.sh`, a synthetic three-study dataset under `.test/` with a planted answer, and tests of every gate. Runs end to end on the synthetic data with stand-in commands where a skill is not yet merged | 5, 9, 10 | none |
| A11 | Running on NEMO | `controller/` (Snakemake pinned), `profiles/nemo/`, `profiles/nemo-oneshot/`, `workflow/scripts/launch.sh`, `workflow/scripts/run_skill.sh`, `run_on_nemo.sh`; and the answers to the five questions of spec 9.6, from small test jobs | 9 | `probe/` |
| A12 | Answer key and panels | C9 for all seven studies, C7, and `config/pool_manifest.tsv`, each as a decision record with its sources quoted | 3, 6.2, 10.3 | none |
| A13 | Label-to-class tables | C8 for Pan-human Azimuth and for the SEA-AD taxonomy, each made on the classifier's whole vocabulary; the mapping of the authors' deposit label strings to C6 for the seven studies; the training-data check of spec section 8 for both classifiers | 6.2, 8, 9.4 | none |
| A14 | Ingest on NEMO | C3 for the seven studies, each prepared object checked against its deposit; the description file `dataset-blinder` needs for each; the barcode comparison of spec 3.4 | 3.4, 4.1, 5 | `ingest/` |

### Wave 2

| ID | Package | Makes | Needs |
|---|---|---|---|
| A15 | Integration | Branch `feat/sort-audit-skills` with all nine skills merged, registered and in the catalog; the workflow calling the real skills; the whole graph passing on the synthetic data, on the Mac and then on NEMO | A01 to A11 |
| A16 | Statistics review | A written review of A06, A09 and A07 by an agent that did not write them: does each computation do what the spec says, and are the intervals right | A06, A07, A09 |
| A17 | Code and gate review | A written review of the other skills and of the workflow's locks and gates, including an attempt to get past each gate | A01 to A05, A08, A10 |
| A18 | Documentation | `docs/START_HERE.md`, `docs/HOW_TO_RUN.md`, `workflow/documentation.md`, the rule graph, and `tools/audit_package.py` (spec 11) | A10, A11 |

### Wave 3

| ID | Package | Makes | Needs |
|---|---|---|---|
| A19 | Run 1 to the freeze | On NEMO, in `run1/`: stripped copies, both classifiers and the evidence for the six studies of run 1; locks 1 and 2; the leak scan. Stops and reports. Then the same for GSE263468 in `run2/` | A12 to A15, review findings fixed |
| A20 | Calibration and scoring | Lock 3; the comparison with the authors' labels; the negative test for GSE327289 (run 1) and GSE263468 (run 2); the positive test for GSE263468; the reports | A19 and Mrinal's approval |
