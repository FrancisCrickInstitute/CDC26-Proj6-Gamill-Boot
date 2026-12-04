---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 2327
received: 2026-11-13T11:56Z
agent_session: ses_e2b44d46cffebNz0Sk3emocmln
state: completed
description: Finish celltype-concordance skill
---
<subagent sessionID="ses_e2b44d46cffebNz0Sk3emocmln" state="completed" description="Finish celltype-concordance skill">
# Hand-back: `celltype-concordance` validation

Everything on NEMO passed. I changed nothing in the skill, made no commit and ran no new job. The one thing that falls short of the brief: 28,774 smoke-test cells did not roll up into their major class. Every one traces to the Cell Ontology hierarchy, not to the skill.

## State I found the work in, and what I changed

- **Worktree:** clean, five commits on `09e2c611`.
- **NEMO:** no job of this validation was running. Each of the three steps had a last attempt that completed with exit code 0. The two simulation jobs marked "cancelled" (63968668, 63968669) were cancelled by our own user. Part B of the grid would not have fitted in one hour, so the previous agent split it into smaller jobs. Part A had already finished inside 63968669 and was kept.
- **Simulation inputs:** the pieces ran at three different commits. The statistics module is the same in all of them, and the only script change is an `--accuracy` filter applied after the seeds are drawn, so the merged result is valid.
- **What was missing:** the previous agent never logged steps 00 to 03. I rebuilt them from the logs and `sacct`, marked them as rebuilt, and appended them to `actions_reasons_log.txt` (71 → 152 lines) with an entry for this review.
- **Other jobs:** some jobs under `ext-joshim` belong to the Azimuth session or the fast-track agents (f1, f2). I didn't touch them.

## Where things are

- **Worktree:** `/Users/mj/Documents/ClawBio-worktrees/celltype-concordance`, branch `feat/celltype-concordance`. Not pushed.
- **Commits:** `1480b17d`, `f93ed8fa`, `54d8a2bb`, `baabdb44`, `a0dc927c`, on top of mapper 0.2.2 at `09e2c611`.
- **NEMO folder:** `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/celltype_concordance/`, 26 MB.

## Tests and conformance

| Where | Command | Result |
|---|---|---|
| NEMO, job 63970488 (`a0dc927c`, Python 3.12.3) | `pytest`, this skill | **129 passed, 0 failed** |
| same job | `pytest`, the mapper skill | **54 passed, 0 failed** |
| same job | demo, run directly and through the ClawBio runner | exit 0; all checksums verify |
| Local (`a0dc927c`, Python 3.13) | `uv run pytest tests/ skills/celltype-concordance/tests skills/celltype-ontology-mapper/tests` | **669 passed, 6 skipped, 2 xfailed, 0 failed** (494 + 129 + 54) |
| Local | `uv run agentskills validate skills/celltype-concordance` | valid |

On conformance, all 18 checklist items are present. SKILL.md is 377 lines, the skill is registered in `clawbio/cli.py` and the catalog, and `clawbio.py list` shows it.

Earlier attempts of the tests: 63968666 (124 passed) and 63970107 (128 passed). These were reruns after new commits, not after failures.

## Demo against the planted truth (every number matches)

| Quantity | Result | Planted |
|---|---|---|
| Cell statuses | 935 compared / 1 no author label / 2 not a cell type / 18 removed by QC / 4 doublet or low quality / 3 no CL term (sum 963) | same |
| Agreement, both labelled | 903/935 = 0.965775 (0.9490 to 0.9772) | 903/935 |
| Agreement, all author-labelled | 903/960 = 0.940625 | 903/960 |
| Accepted mappings only | 871/903 | 871/903 |
| Oligodendrocyte / OPC Jaccard (32 of 320 swapped) | 288/320 = 0.900 / 80/112 = 0.714 | same |
| Other five classes | 1.000 | 1.000 |

## Coverage simulation (merge job 63970278)

Full grid: 276 per-class scenarios at 2,000 replicates and 24 summary scenarios at 500. The tables are byte-identical to `validation/full_run_2026-11-13/` on the branch.

"Typical study" means 15 or more donors, intracluster correlation (ICC) of 0.1 or less, and medium or large donors (90 scenarios). Coverage is judged against Bradley's range for a 95% interval, 0.925 to 0.975.

| Interval | Typical: inside / under / over | Lowest | Median | Median width |
|---|---|---|---|---|
| **Wilson, corrected (primary)** | **79 / 6 / 5** | 0.843 | 0.968 | 0.055 |
| Clopper-Pearson | 63 / 6 / 21 | 0.854 | 0.971 | 0.058 |
| Donor-unit | 0 / 0 / 90 | 0.993 | 1.000 | 0.269 |
| Wilson as the survey papers write it | 28 / 62 / 0 | 0.750 | 0.920 | 0.039 |
| Jackknife | 72 / 18 / 0 | 0.717 | 0.959 | 0.055 |
| Donor bootstrap | 11 / 79 / 0 | 0.686 | 0.903 | 0.035 |
| Naive (cell-level) | 0 / 90 / 0 | 0.046 | 0.226 | 0.006 |

**Which interval is primary:** Wilson stays primary, with its variance and degrees of freedom corrected for donors of unequal size. Strictly, it does not meet your rule, because 6 of the 90 typical scenarios fall below the range. But it covers best of all the candidates, and the misses are confined to one regime: true Jaccard 0.99 at ICC 0.1, coverage 0.843 to 0.889. The 5 over-range scenarios are marginal (0.976 to 0.980).

In that regime the donor-unit interval covers at 0.993 or more. The report prints it beside Wilson and tells you to quote it for any class above 0.95.

For the summary measures, the jackknife and the transformed Wilson interval are inside the range in 19 to 23 of 24 scenarios each. The donor bootstrap under-covers (median 0.89 to 0.90).

## Smoke test: GSE263468, `author_annotation` against `Major_celltypes` (job 63970489)

- **Scale:** 424,528 cells, 46 donors, 243 samples. Exact-ID match rate 100%, every cell compared, none without a donor.
- **Agreement:** broad 0.999569 (0.999405 to 0.999688); fine 0.932221 (0.928528 to 0.935737).
- **Repeats:** all three attempts gave identical numbers.

28,774 cells did not roll up. I checked each reason against `cl-basic` 2026-06-08:

| Cells | Author label (CL term) | Major class (CL term) | Why |
|---|---|---|---|
| 19,009 / 7,465 / 2,117 | In1 / In2 / In3 PVALB subtypes → CL:4023018 pvalb GABAergic interneuron | `Inhibitory` → CL:0010011 cerebral cortex GABAergic interneuron (PR #8 decision) | CL places pvalb under "GABAergic interneuron", "neuron of the forebrain" and "MGE-derived interneuron", but **not** under CL:0010011. Its siblings sst, VIP and lamp5 are under it. These cells agree at broad level and count against agreement only at fine level, where this one gap explains the whole drop to 0.932. |
| 133 / 28 / 22 | Pericytes → brain pericyte; Endothelial → endothelial cell; VLMC → vascular leptomeningeal cell | `Vascular` → CL:4023072 brain vascular cell (PR #8 decision) | CL:4023072 has no `is_a` descendants, and it is itself one of the skill's broad-class anchors. The three author terms sit under other anchors (pericyte, endothelial cell, fibroblast), so these cells count as different broad classes. |

The skill's Gotchas already describe both gaps. I made no fix: changing them means changing PR #8 mapping decisions, or changing how broad-class anchors work. Neither is small, and the decisions are yours.

The check of author totals against the extraction table found 37 of 38 labels differing from the published counts. In10 and In11 differ by about ±2,930 in opposite directions, which looks like the two indices are swapped between the deposit and the paper's table.

## Sources

I did not re-read any source myself. The table gives the status recorded in `references/interval_design.md`.

| Source | Status recorded |
|---|---|
| Franco et al. 2019 | Read in full |
| Korn & Graubard 1998 | Read in full |
| Severiano et al. 2011 | Read |
| Maier-Hein et al. 2024 | Main text read |
| Field & Welsh 2007 | Abstract, §3.4 and conclusions read |
| Bell & McCaffrey 2002 (added by the previous agent) | Abstract, introduction and Theorem 1 read |
| Dean & Pagano 2015 | Abstract only (paywalled); the adjustment formula was read via Franco et al. |
| Ukoumunne et al. 2003 | Abstract only |
| Bradley 1978 | Not read; the criterion comes from papers that quote it |
| Hennig 2007 | `fpc::clusterboot` documentation read; article not read |
| Imbens & Kolesár 2016, Satterthwaite 1946 | Identifiers resolved only |

Where the sources contradict or qualify the brief:
- **Franco et al.** favour a model-based design effect. Adapted to this case it is the worst interval here (`wilson_kish`, 1 of 90 inside). They also tested only equal clusters of at most 7, and say coverage falls as clusters grow.
- **Korn & Graubard** show, in their own Discussion, that using the cell count when the variance estimate is zero under-covers. So the skill uses the number of donors instead.
- **Severiano et al.** resampled individual items, not donors, and found the jackknife's advantage mainly at low agreement.
- **Metrics Reloaded** computes the metric per image and then aggregates. That is a different estimand from the pooled ratio the skill uses, so the skill writes the mean of per-donor values as well.
- **Hennig's 0.75** is a cluster-stability convention, not a source for agreement between two annotations.

## What does not work yet or was not tested

- **The real Azimuth run** has not been run (as briefed). `scripts/10_real_run_azimuth.sh` is prepared, and every flag it uses exists in the skill. I did not check its inputs, because they sit outside the folder I was allowed to touch:
  - the Azimuth file path and its `cell_id` and `*_CL_ID` columns;
  - whether `<GSE>_prepared.h5ad` has `donor_id` and `sample_id` in its cell metadata.
- **Curations the previous agent wrote** are counted as reviewed, so the smoke run reports "mapping review complete" and status `ok`:
  - three proposed curations for the vascular labels;
  - twelve crosswalk rows, including the In10/In11 swap.
- **The two hierarchy gaps** above will recur in the real run wherever one side resolves PVALB or a vascular subtype.
- **Interval coverage** is below range for classes at 0.95 or above when the disagreement sits in a few donors (see the simulation).
- **Blindness check:** no list of the studies Azimuth was trained on is passed, so the check of reference overlap will say "not verified".
- **Python 3.14** is untested; ClawBio asks for 3.12 to 3.14, and only 3.12 and 3.13 were run.

## Commands for the real run

Run from your Mac. Each line submits one job (2 CPUs, 16 GB, 1 hour). The smoke test needed 4.5 minutes for 424k cells at that size.

```bash
ssh nemo 'cd /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/celltype_concordance && scripts/submit.sh 10az-GSE263468 2 16G 01:00:00 -- scripts/10_real_run_azimuth.sh GSE263468 <tag> crosswalk'
ssh nemo 'cd /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/celltype_concordance && scripts/submit.sh 10az-GSE243292 2 16G 01:00:00 -- scripts/10_real_run_azimuth.sh GSE243292 <tag> crosswalk'
ssh nemo 'cd /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/celltype_concordance && scripts/submit.sh 10az-GSE303823 2 16G 01:00:00 -- scripts/10_real_run_azimuth.sh GSE303823 <tag> crosswalk'
ssh nemo 'cd /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/celltype_concordance && scripts/submit.sh 10az-GSE284141 2 16G 01:00:00 -- scripts/10_real_run_azimuth.sh GSE284141 <tag> crosswalk'
```

- `crosswalk` uses panhumanpy's own CL IDs (`azimuth_broad/medium/fine/final_level_labels` with their `*_CL_ID` columns). Replace it with `mapper` to send our labels through `celltype-ontology-mapper` instead.
- Author-side inputs per study:
  - **GSE263468:** `Major_celltypes` and `author_annotation`, plus the crosswalk and curations files;
  - **GSE243292:** `final_celltype`, plus a crosswalk;
  - **GSE303823:** `cell.type`;
  - **GSE284141:** `seurat_clusters`, plus the cluster-name table.
- The four jobs together reach the four-job limit; the fast-track agents' jobs run under the same user.

## Questions for you

1. Do you confirm or replace the three proposed vascular curations and the twelve crosswalk rows, including the In10/In11 swap? Should In10/In11 be checked against the paper's table?
2. For the PVALB gap, which do you want: accept that about 6.7% of GSE263468 shows as a fine-level disagreement that is really CL's doing; compare "Inhibitory neuron" at CL:0011005 GABAergic interneuron (a change to a PR #8 decision); or report the gap upstream to CL?
3. Should the broad-class anchors merge pericyte, endothelial cell, VLMC/fibroblast, smooth muscle and brain vascular cell into one vascular class? That would be a code change; I didn't start it.
4. Do you keep 0.75 (Hennig) as the verdict threshold, or set your own before any real number is seen?
5. Is any of the four studies in Pan-human Azimuth's training data? If you can say which, pass them with `--reference-studies` so the blindness check can flag it.
6. For classes above 0.95, should the verdict use the donor-unit interval rather than Wilson?
</subagent>
