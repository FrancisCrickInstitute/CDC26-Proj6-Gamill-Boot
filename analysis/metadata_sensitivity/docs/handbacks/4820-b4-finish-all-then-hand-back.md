---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4820
received: 2026-11-13T16:53Z
agent_session: ses_e2b377c25ffeiJaJBk3QSq3XDf
state: completed
description: B4: finish ALL, then hand back
---
<subagent sessionID="ses_e2b377c25ffeiJaJBk3QSq3XDf" state="completed" description="B4: finish ALL, then hand back">
All four ALL jobs finished at 16:35 UTC with no failed task. I aggregated ALL with the covariate script, copied all three objects' tables locally, and `report.md` (version 3) now includes the ALL verdicts. The nuclei-matched subsets were not started and stay a stated limitation.

**ALL, donor-level flags (50 random subsets per half):** sex, APOE ε4, age and PMI all hold in both arms.
- The female half is again the lowest on neighbourhood preservation (6th percentile in arm H, p 0.078, unresolved), as in excGSE263468.
- Sex therefore holds in both pools and in both teams' objects.

**ALL, library-level flags**, judged by the rule fixed in `methods.md` §1.8 before any ALL result was read. The library-type-matched runs finished at about 16:20, well before the 18:00 limit.

| Half | Primary measures, arm H | Verdict (rule) | Interval label |
|---|---|---|---|
| chemistry 10x v3 | above every random subset | holds | holds |
| chemistry other (Drop-seq, v2) | below every random subset on AMI and kNN, both arms, within neurons too, all 5 reruns at the 0th–2nd percentile | **changes** | unresolved |
| region frontal | kNN at the 6th percentile | holds | unresolved |
| region other (BA7, BA17 and the non-frontal studies) | AMI below every random subset, both arms, whole and within neurons, all 5 reruns | **changes** | unresolved |
| sorted (GSE263468 NeuN+ libraries plus all of GSE327289) | within neurons: 18th / 54th percentile | holds | holds |
| unsorted | within neurons: 10th / 52nd percentile | holds (arm U changes) | holds |

- **Why "unresolved":** with 50 subsets per half, no tail probability can be shown to be below 0.025, so the two "changes" are labelled unresolved as declared in §1.8. They are still the strongest departures in the whole analysis, unlike the age < 72 y half.
- **What they mean:**
  - Chemistry looks technical: depth, plus the donor sets profiled with each chemistry.
  - Region looks biological. It loses a frontal L4 IT cluster, and a non-frontal L2/3 IT cluster that B1 found to be 92% non-frontal.
  - Chandelier interneurons are not separated without the 10x v3 libraries (best Jaccard 0.08 against 0.96).
- **Caveat:** matching on library type does not match library size, so these halves still differ from their random subsets in nuclei and in GSE263468's share. The post-hoc adjustment extrapolates there and is not used to read them.
- **Old study × condition draws:** the 20–30 draws for these halves remain uninformative, as declared; their "holds" in `headline.tsv` means nothing.

**Also changed:**
- **RS4 wording check:** the tables were right. Only halves without GSE138852 move to the larger gene set; leaving out GSE327289 stays at 9,808 genes. Section 1.2 and the log are corrected.
- **Not run for ALL:** the extra full-data seeds (its ceiling is the cell-subsample baseline only) and an estimate of the per-cluster screen's chance level. Both are stated in the report.

**Columns and files:**
- `cluster_recovery*.tsv` gain `null_median_n` in all three objects.
- New ALL-only file: `cluster_recovery_libmatch.tsv`.
- Already reported: the `*_tail_ci` and `cp_label_H/U` columns, `headline_libmatch.tsv`, `null_covariates.tsv`, `adjusted_percentiles.tsv`, `run_covariates.tsv`, and the `top_donor_frac` column in `reference_clusters.tsv`.

Version 2 of the report and methods is in `superseded/`; each step is in `actions_reasons_log.txt`. I don't need B1's NEMO `work/` folder, and I have no jobs left running.
</subagent>
