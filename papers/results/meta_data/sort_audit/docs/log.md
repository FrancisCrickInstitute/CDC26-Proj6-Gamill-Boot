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
