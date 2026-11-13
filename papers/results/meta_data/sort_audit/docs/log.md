# Activity and decision log

Kept by the orchestrating agent. Times are given only where they were observed. The exact dispatch time of every agent message is in the header of its file under `docs/prompts/dispatched/`.

## 2026-11-12

1. **Context gathered.** Found the ClawBio skill conventions, Mrinal's two existing skills (`paper-celltype-extractor`, `celltype-ontology-mapper`), the project repository and the NEMO project share. The details came from an earlier session of Mrinal's and from reading the repository and the share.
2. **Brief for the `celltype-concordance` skill written and shown to Mrinal.** He then asked for all compute to run on NEMO, for the best published confidence interval for Jaccard, and for the cell-typing skill on the `skill_custom` branch to be used.
3. **Interval design chosen from the literature.** Donor as the unit; per-class Jaccard treated as a clustered proportion with a Wilson interval on the design-effect-adjusted effective sample size; delete-one-donor jackknife for summary measures; confirmation by coverage simulation. Sources are in the brief (`/Users/mj/Documents/Opencode/docs/superpowers/specs/2026-11-12-celltype-concordance-skill-builder-prompt.md`). The build agent is required to verify each source.
4. **Build agent dispatched** for `celltype-concordance` (local worktree, validation on NEMO).
5. **Mrinal asked for a cell-typing algorithm that no team had dispatched.** Checked every team pipeline's logs, configs and scripts on NEMO: CellTypist in all three, Allen MapMyCells in the custom pipeline, nothing else. Chose Pan-human Azimuth (`panhumanpy`): per cell, CPU, no clustering, built-in Cell Ontology crosswalk.
6. **Azimuth agent dispatched** to label every nucleus of the top four datasets on NEMO, blind to the authors' labels. Its setup job (63930771) ran 17:51 to 18:04 UTC and completed. No study was annotated before the outage.
7. **Mrinal described the sort audit** (negative and positive sort tests) and asked for a spec, then a plan, then implementation, by a group of sub-agents, as a Snakemake pipeline inside a fully documented package.
8. **This package created.** Shared context written; five research briefs written (R1 to R5).
9. **Network outage.** All five research agents failed at launch (`getaddrinfo ENOTFOUND`), and the two running agents were cut off. Nothing was lost on disk.

## 2026-11-13

1. **08:37 GMT.** Network back; NEMO unreachable because the Crick VPN was down. Recorded yesterday's observations of the cluster in `docs/context/nemo-facts.md` so that agents could work without it. Resumed the build agent. Launched R1 to R4. Held R5 and the Azimuth agent, which need the cluster.
2. **08:39 UTC.** Mrinal reconnected the VPN. Listed the share. Teammates wrote several large merged and annotated objects overnight, including three whose names say they exclude GSE263468, and created a top-level `evals/` folder. Resumed the Azimuth agent. Launched R5 with those listings as starting points. Told R1 and R4 that the cluster is reachable again.

3. **Checked whether any of three overnight objects is the pooled dataset.** Mrinal asked about `results/skills_custom/TIER1n2excGSE263468/`, `results/clawbio_skill/TIER1_TIER2_EXCLUDING_GSE263468/` and `results/fable5.1_skill/TIER1_TIER2_nobig/`. From the head of each run's `actions_reasons_log.txt`: all three are the same six studies (GSE243292, GSE303823, GSE284141, GSE327289, GSE138852, GSE287652), each team's own Tier 1 plus Tier 2 re-analysis with GSE263468 left out "on user instruction". None is described as a pool of unsorted studies, and all three include GSE327289, which its `background.md` describes as "NeuN-/OLIG2- FACS vascular/immune-enriched nuclei". So none is the unsorted pool. Left there, as instructed.
4. **09:12 UTC. Snapshots taken and pushed.** Copied the Azimuth run's scripts and logs from NEMO and the in-progress `celltype-concordance` skill into `code/` (see `code/README.md`), regenerated the prompt archive, and pushed this package to GitHub (project repository, branch `sort-audit`, folder `sort-audit/`).

5. **Records moved onto Mrinal's branch.** The first push went to a new branch, `sort-audit`, one commit on top of `cell-type-ontology-mapping`, so as not to add unfinished work to open PR #8 without asking. Mrinal confirmed that `cell-type-ontology-mapping` is where it belongs, and that branch was fast-forwarded to include it. From here on, pushes go to `cell-type-ontology-mapping`.

6. **Research reports R2, R1 and R5 received.** R2: methods for the negative test. R1: five of the thirty series were sorted for a cell population; what each one's authors say is in it. R5: what teammates' pipelines wrote overnight; no object on NEMO is a pool of unsorted studies. Spec sections 1 to 4 and 6 drafted from them (`docs/spec/2026-11-13-sort-audit-design.md`).
7. **Package moved inside the repository, to `papers/results/meta_data/sort_audit/`.** The team's sandbox settings (`.claude/sandbox.local.json`) stop its analysis agents from reading `papers/results/**` and `evals/**`, because those hold the answers their runs are scored against. This package holds answers too: R1 gives the authors' cell-type composition by sort fraction, and the spec says what each dataset was sorted for. At the repository root it would have become readable by those agents as soon as PR #8 merged. Under `papers/results/` the existing rule covers it, and the protected settings file does not need editing. When the workflow is built, the parts a blind agent must be able to read get their own location (spec section 10).

8. **Research report R4 received** (Snakemake on NEMO, blinding, the package). Two blockers it found: the project share is full (42 GB free of 7.0 TB at 09:39 UTC, checked again by the orchestrating agent), and the cluster is down for maintenance on Monday 16 November, 10:00 to 18:00. It also corrected four statements in its brief; the one that had been passed to other agents (`SBATCH_DEPENDENCY`) was corrected with the build agent. Spec sections 5 and 8 to 12 drafted from it. Section 7 waits on R3.
9. **09:39 UTC. The Azimuth run is progressing.** Six of its jobs completed this morning and two were running; all four studies have an output folder. Two earlier jobs failed (one of them a clean-up of its download cache when the share filled).
10. **Build agent warned about the full share** and given the scheduling facts from R4: keep under about 2 GB on the share, name the partition, always set `BABS_CMD`, leave nothing queued over the weekend.

11. **Research report R3 received** (methods for the positive test). Its main point: compositions cannot show whether a sort captured all of a population, only whether capture was uneven across subtypes. Spec section 7 written from it, then section 13 (decisions for Mrinal). The spec is a complete draft and is with Mrinal for review. An independent reviewer agent was asked to check it against the five research reports.

12. **About 10:15 UTC. The Azimuth run finished.** All 813,010 nuclei of the four studies are labelled, one row each, IDs unchanged (jobs 63967922 to 63967925, 4 to 12 minutes each, at most 12.6 GB). Its scripts, logs, manifests and summaries were copied into `code/nemo/azimuth_panhuman/`; the label tables stay on NEMO. The agent's account is in `docs/handbacks/`. `tools/archive_prompts.py` now archives every agent's final message as well as every brief.
13. **The share has space again.** `df` at about 10:15 UTC showed 3.5 TB used of 7.0 TB. Someone on the team freed space; the blocker in spec 9.1 no longer holds as written.

14. **Independent review of the spec received** (`docs/spec/2026-11-13-sort-audit-design.review.md`). It found the facts carried over accurately from the research and found four structural problems, with eleven smaller groups of findings. The spec was revised (second draft). The main changes:
    - *When rules are fixed.* The first draft gave three different answers. There are now three locks: configuration before the blind stage, labels at the freeze, and measured values (from unsorted material only) before any sorted data are scored.
    - *Order of work.* The second classifier is now built before the first freeze, because three rules of the negative test need it. Work that had no owner (the answer key, rules files, marker panels, vocabulary mappings, loaders) has one.
    - *Positive controls.* Both pass lines contradicted the authors' own labels and would have failed a correct pipeline. They are rewritten with numbers from R1.
    - *Calibration.* The "strict blank" gave a floor of zero by construction and is gone. Blanks and spike-ins are read from the frozen label tables; only synthetic doublets and loaded cells are built and labelled.
    - *Per-cell statuses* are now an ordered list that partitions the cells, with stated quantiles.
    - *Target sets* are per library; GSE327289's is the authors' selection, not a complement; GSE146639 is scored against two.
    - *Blinding.* The claim that operating agents are blind is dropped; blindness is a property of the computation. GSE268599's fraction assignment is no longer inferred from the data it would then be scored on.
    - *Added:* the comparison with the authors' own labels (the question Mrinal first asked), matched-region counts per dataset, intervals on the subtype Jaccard.
    - *Removed:* the Rogan-Gladen correction, the RO-Crate export, the re-labelling of blanks.
15. **Mrinal's instruction, about 10:45 UTC:** once the spec work is done, dispatch a swarm of twenty sub-agents to plan, implement and run the Tier 1 and Tier 2 studies on NEMO as soon as possible. Taken as approval to proceed on the defaults of spec section 13, with the first run holding the seven Tier 1 and Tier 2 studies. The stop for his approval before unblinding stays.

16. **Second draft of the spec and the implementation plan pushed** (commit `979d32e`). The plan has twenty work packages in three waves and the file formats that pass between them. Wave 1 dispatched: nine skill builders (A01 to A09) first, then the workflow, NEMO, answer-key, mapping and ingest packages (A10 to A14).
17. **Mrinal's instruction, about 11:30 UTC:** use `TIER1+TIER2_excGSE263468` right now; it is the one set all three team pipelines have finished. The first run is therefore those six studies, and GSE263468 becomes the second run. Consequence recorded in the plan: of the six, only GSE327289 holds sorted material, and its deposit is the authors' own selection, so run 1 can calibrate, compare our labels with the authors' and the teams', and run a limited negative test. The NeuN tests wait for run 2.

18. **Mrinal's instruction, about 12:00 UTC:** run `TIER1+TIER2 ALL`. The first run is all seven studies again, GSE263468 included, as one run. Plan and spec updated. The agents preparing inputs (A12, A13, A14) were already covering all seven, so none was interrupted.

19. **Mrinal's instruction, about 12:20 UTC: skip cell typing where the teams have done it, type only the sorted cells, and get to the overlap metrics as fast as possible.** Checked first: the NeuN-sorted nuclei were already typed by two teams' seven-study runs (custom, fable5.1) and by our Azimuth run; the clawbio seven-study run was not final at 09:19. A fast track was written (`docs/plan/2026-11-13-fasttrack.md`) and six agents dispatched: F1 harvests every existing label into one per-cell table; F2 types GSE263468's sorted nuclei (and, in parallel, its unsorted nuclei, so the two fractions are typed identically) with MapMyCells per cell, blind; F3 runs the negative test; F4 the per-class Jaccard and other overlap measures with delete-one-donor jackknife intervals; F5 the positive test; F6 the expression-profile comparison. The full build (A01 to A14) continues beside it; its results replace the fast track's where they differ.

20. **About 11:50 UTC: fifteen stalled agents stopped.** All agents on the model `claude-fable-5-2` (the concordance builder and A01 to A14) had been stuck since about 11:35 retrying a provider rate limit, making no progress. On Mrinal's instruction they were interrupted through OpenCode's API (`POST /api/session/<id>/interrupt`); every one returned `interrupted: true`. No Slurm job was cancelled. The six fast-track agents run on `claude-opus-5-5` and were not affected. What the stopped agents left:
    - *Concordance builder*: five commits on `feat/celltype-concordance`; its NEMO tests, interval simulation and GSE263468 smoke test had all run (jobs up to 63970489). Only the reading of those results and the hand-back were missing.
    - *A14 (ingest)*: `config/ingest/author_label_values.tsv` (provisional) and three probe scripts. No NEMO output.
    - *A01 to A13*: nothing of substance. Empty worktrees exist for nine skills; they are left in place.
21. **Their work redistributed, where still relevant to the fast track:**
    - *Finish `celltype-concordance`*: a new agent reads the NEMO results, fixes small failures, commits, and hands back. Relevant because F4 uses its statistics module and the skill is a deliverable.
    - *A13 redone*: the definitive label-to-class tables, now ordered to replace F1's provisional mappings as soon as possible, plus the two teams' vocabularies.
    - *F7, new*: the marker panels (from A12) and per-cell marker evidence (from A04), so that F3 can assign the per-cell statuses of spec 6.4. F1 and F3 were told what is coming.
    - *Deferred*, because the fast track covers their purpose for this round: the seven skills A01 to A03 and A05 to A09, the answer key (A12), the rest of ingest (A14). Their briefs stay in `docs/prompts/dispatched/` for when the full pipeline resumes.
    - *Queued*: the Snakemake workflow and the NEMO launch work (A10, A11). Rather than build them in the abstract, one agent will wrap the fast-track scripts that actually ran as a Snakemake workflow on NEMO, once F1 to F7 have reported.

19. **Mrinal's instruction, about 12:15 UTC: two fast tracks, in parallel, on what the teams have already computed.** Track A: skip new cell typing (except for any NeuN-sorted nuclei of GSE263468 with no label) and produce the overlap metrics now: per-cell trajectories, per-class Jaccard with donor-level intervals and jackknife, and the sort checks. Track B: which metadata structures the embedding and clustering, and a sensitivity analysis of the findings to metadata flags (sex and others).
    - *Repository survey first* (all 17 branches). Found and passed to the agents: a teammate's package testing 59 published claims from the six studies of the excGSE263468 pool, with a `sex_subset` column (`jay/claims-reproducibility-20261113`); the `ad-sc-claim-reproducer` skill (`claims-test`); the team's metadata inventory and units-of-study notes (`interface-branch`); the teammate's evaluation harness and its spelling table for thirteen class names (`evals-technical`). In ClawBio: `celltype-concordance` (committed, `a0dc927c`), `scrna-embedding`, `rnaseq-de`, and the open pull request #542 `scrna-embedding-audit`. The claim reproducer records an organisation rule: never open `META_DATA.xlsx` on the share without asking Mrinal; added to every brief.
    - *Shared context for the five agents*: `docs/context/fast-analyses-context.md` (objects and paths, donor as unit, the AD-against-control contrast, the metadata flags, rules).
    - *Dispatched*: F1 (concordance on existing labels, all studies and pipelines), F2 (NeuN sort checks on GSE263468 on existing labels), B1 (which metadata structures the embeddings; publishes the metadata inventory and per-donor flags first), B2 (sensitivity of differential expression and of the 59 claims), B3 (sensitivity of cell-type composition).
    - *The build of the full pipeline (wave 1, fourteen agents) continues.* The fast tracks do not wait for it, and their labels are not blind, which every report states.

## What the Azimuth run changes in the spec

Applied in the second draft, together with the independent reviewer's findings.

- **Which label column is the class level** (spec 6.2, 6.3). `level_3_labels` is the usable class level, but there Oligodendrocyte includes precursors and Macrophage includes microglia, so the broad class has to be read from `final_level_labels` through the crosswalk. The three refined columns are not usable for brain.
- **Pan-human Azimuth does not resolve neuronal subtypes onto the Cell Ontology** (spec 7, 8). 57% of nuclei map to plain "neuron" at the final level. The subtype level of the positive test therefore rests on the second classifier, or on Azimuth's own label names without the ontology.
- **GSE263468's gene gaps are confirmed and explained** (spec 4.4): the unspliced part of the authors' matrix is empty for those genes. About 3% of the model's commonly detected genes are depleted more than tenfold. Labels from other organs appear in this study at a few percent (for example "Ciliary body cell" on 3.0% of its unsorted nuclei).
- **Drop-seq nuclei are labelled much less confidently** (median 0.77, 30% below 0.5, against 0.97 to 0.99 on 10x). This supports making the 10x units the primary stratum (spec 7.5) and bears on the confidence threshold (spec 6.2).
- **GSE303823 contains striatum** in 8 of its 20 samples (12.6% of nuclei labelled medium spiny neurons, with striatal markers). The model's D1 and D2 names look swapped.
- **Training data.** None of the four studies appears to be in Azimuth's training corpus. The agent verified what it could and inferred the rest from dates.
- **A first look that is not the test.** By these labels the NeuN-sorted nuclei of GSE263468 are 98.4% neurons and its unsorted nuclei 66.0%. By the authors' labels the figures are 99.1% and 63.6%.
- **6,932 nuclei of GSE263468 are flagged in CELLxGENE as also held in another dataset**, which fits the overlap R1 inferred (spec 3.4).

## Agents and their state at 09:12 UTC, 2026-11-13

| Agent | Session | Task | State |
|---|---|---|---|
| Build | `ses_e2f6b6314ffeL1MMwyRabBhMXd` | Build and validate `celltype-concordance` | Running. Resumed after the outage |
| Azimuth | `ses_e2f2504b3ffegpAQXbAVGedJra` | Label every nucleus of the top four datasets with Pan-human Azimuth on NEMO | Running. Resumed after the outage |
| R1 | `ses_e2bf046bcffe4JKYLvwSYQBPRN` | Which datasets were sorted, and what the authors say is in them | Running |
| R2 | `ses_e2bf03356ffeU4hz80r5T0XmHk` | Methods for the negative sort test | Running |
| R3 | `ses_e2bf01efaffeqOK6c9PtVIRmRH` | Methods for the positive sort test | Running |
| R4 | `ses_e2bf007b2ffeZIBSwjoRpXYoCW` | Snakemake on NEMO, blinding, reproducibility | Running |
| R5 | `ses_e2beca055ffe4fIjkF9Md5rM9H` | What teammates' pipelines produced; which object is the pool | Running |

## Decisions and caveats to carry into the spec

- **Blindness of the Azimuth run.** The brief given to the Azimuth agent mentions that GSE263468 is about 60% NeuN-sorted, as a plausibility check on the label mix. Pan-human Azimuth takes no metadata, so the labels cannot be affected unless parameters are tuned after looking at results, which the brief forbids. The agent was still not blind to the sort. In the pipeline proper, blindness has to be enforced by design and not by instruction.
- **The pooled dataset is not yet identified.** Candidates appeared overnight (see R5). Mrinal has not said who is building it or where it will be.
- **Nothing has been pushed anywhere.** All skill work is on local branches; nothing has been written to the project repository.
