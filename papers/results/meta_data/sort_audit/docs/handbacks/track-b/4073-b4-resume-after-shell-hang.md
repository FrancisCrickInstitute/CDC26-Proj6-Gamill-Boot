---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4073
received: 2026-11-13T14:37Z
agent_session: ses_e2b377c25ffeiJaJBk3QSq3XDf
state: completed
description: B4 resume after shell hang
---
<subagent sessionID="ses_e2b377c25ffeiJaJBk3QSq3XDf" state="completed" description="B4 resume after shell hang">
I've written an interim `report.md` with first verdicts for the excGSE263468 pool. The custom team's object is not final yet (51–61 of 100 random subsets per half have run), the fable5.1 sex check is final, and the ALL pool and seed ceiling are still running.

## Headline (excGSE263468, 50,000 nuclei per subset)

Each cell is the half's value, then the median of its matched random subsets and the half's percentile among them. Arm H is the custom team's protocol (Harmony on study and sequencing batch); arm U is the same without integration. The rule was fixed before any results: "changes" if the half's one-sided p ≤ 0.025 on AMI or on neighbourhood preservation.

| Flag | Half | AMI, H | kNN preservation, H | Verdict H | Verdict U |
|---|---|---|---|---|---|
| sex | female | 0.838 (0.834; 60th) | 0.499 (0.535; 8th) | holds | holds |
| sex | male | 0.839 (0.840; 45th) | 0.562 (0.562; 49th) | holds | holds |
| apoe4 | ε4 carrier | 0.820 (0.808; 83rd) | 0.287 (0.296; 10th) | holds | holds |
| apoe4 | no ε4 | 0.803 (0.775; 96th) | 0.258 (0.239; 92nd) | holds | holds |
| age | ≥ 72 y | 0.688 (0.679; 80th) | 0.181 (0.189; 1.6th) | holds, borderline | holds, borderline |
| age | < 72 y | 0.804 (0.822; 0th, p = 0.019) | 0.352 (0.353; 27th) | **changes** (interim) | holds (1.9th) |
| pmi | ≥ / < 26.5 h | 0.822 (98th) / 0.757 (12th) | 8th / 65th | holds | holds |
| chemistry, region, sort, study leave-outs | – | runs pending | | not separable from study | |
| **fable5.1 object, sex** (final) | female / male | 0.829 (18th) / 0.852 (89th) | 70th / 62nd | holds | holds |

## Which populations depend on which flag

- **Sex:** it does not change the structure, in either team's object or either arm. This is the firmest result.
- **Age < 72 y:** only about 8% of this half varies between the half and its random subsets: the 27 younger GSE327289 donors. These are enriched for CBD and Pick's disease (10 of 24 tauopathy donors against 5 of 24 older ones), so the flag is confounded with tauopathy subtype. The effect is small, and no single population is lost. I read it as provisional.
- **Per-cluster losses a flag could explain:** 4 of 156 eligible half × cluster pairs in arm H and 10 of 170 in arm U, which is about what chance gives. Only one recurs across arms: Sst interneurons merge into another cluster in the female half (best Jaccard 0.39 against a null median of 0.91). It does not appear in the fable5.1 object.
- **Lost with size, not with a flag:** the oligodendrocyte subclusters, a small OPC cluster, an astrocyte subcluster and the doublet and stress clusters dissolve in random subsets too.
- **One-donor and one-study clusters** are reported separately as absent when their donor or study is missing. They match B1's list: ependymal, the GSE303823 striatal-like and MSN-like neurons, GSE287652 heat-shock clusters, and the GSE284141 single-sample clusters.

The Harmony point is in the report wherever it applies: in GSE327289 the AD donors are all in one batch, so arm H partly removes AD and tauopathy structure there. The comparison stays fair because random subsets are matched on condition. But for the age and apoe4 halves, arm U is the one to read.

## B1 points

None changed a job.
- **GSE243292 is 10x v2:** it was already "other" in my copy.
- **Condition field:** I take `condition` from B1's `donor_flags.tsv`, never from an object.
- **Sex for the GSE138852 pools:** B1's 13:19 rewrite gave these libraries a sex. I refreshed the flags and redid the design before any subset result existed.
- **One-donor clusters:** the per-cluster table now flags them and keeps them apart from flag losses.
- **Integration differs by team:** discussed in the report; the sex answer is the same either way.
- **48 metadata-defined clusters:** I don't compare against B1's count.

I don't need B1's NEMO `work/` folder any more; I extract everything from the team objects myself.

## Pending
- **Remaining excGSE263468 subsets:** running, done about 15:40 UTC.
- **Seed ceiling:** running (custom seeds 1–5, fable5.1 seeds 1–2), done about 15:00. The fable5.1 cell-subsample baseline is AMI 0.84, and the sex halves sit inside it.
- **Study-level halves:** queued behind the random subsets in the same jobs.
- **ALL pool:** 50 random subsets per half, not 100, to save time; decided before any ALL subset ran. Job 63974237 finishes the ALL tasks and then re-aggregates all three objects, about 17:30 UTC.

After that, someone needs to run `rsync -a nemo:…/metadata_sensitivity_clustering/{tables,figures}/ <local folder>/` and update the report's numbers.

**Tables:** local `tables/` now has EXC_custom and EXC_fable. EXC_custom has no `ceiling_per_cluster.tsv` yet, and its `ceiling.tsv` is empty until the seeds and baseline finish.

**Columns added by `05_aggregate.py`:**
- `reference_clusters.tsv`: `top_donor`, `top_donor_frac` (as you asked), `donors_for_90pct`, `one_or_two_donor_cluster`, `defining_donors`, `team_cluster_best`, `team_cluster_jaccard`, `b1_defined_by`.
- `cluster_recovery.tsv`: `ref_n_cells`, `one_or_two_donor_cluster`, `defining_donors`, `top_study`, `top_study_frac`, `b1_defined_by`, and two new `fate` values, "absent: its defining donor(s) not in this half" and "absent: its study not in this half".

The UMAP coordinates stay on NEMO in `work/<tag>/results/*_umap.npz` and `work/<tag>/reference/seed0/umap_*.npy`.
</subagent>
