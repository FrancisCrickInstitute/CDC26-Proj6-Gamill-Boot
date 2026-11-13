The most basic finding of the pooled data is its cell populations: the clusters a fixed embedding and clustering find. B4 asked whether they come back when the data are cut by a flag. It reran one fixed protocol (the custom team's own: genes, normalisation, PCA, Harmony by batch, a 20-neighbour graph, Leiden at resolution 1; methods fixed before any result) on every nucleus of an object, which gives the *reference* clusters, and then on each half of each flag, and compared each half with the reference restricted to the same nuclei. Because a smaller dataset clusters differently whatever the flag, each half was judged against random subsets with the same number of donors (libraries, for chemistry, region and sort) from each study and condition: {{v:s4.r_match}} per half, every run at most {{v:s4.n_target_max}} nuclei. A flag changes the structure only if its half does worse than these matched subsets (p ≤ 0.025 for the agreement of the whole partition, AMI, or for the preservation of each nucleus's neighbours). Objects: {{v:s4.objects}}.

**The answer.** In the custom team's excGSE263468 object, {{v:s4.exc_n_hold_H}} of {{v:s4.exc_n_testable}} testable halves ({{v:s4.exc_testable_flags}}) keep the structure as well as matched random subsets do; the structure changes in {{v:s4.exc_n_changes_H}}: {{v:s4.exc_changes_H}}. About {{v:s4.exc_expected_chance}} would be expected by chance alone, since the rule allows a 5% false-positive rate per half and nothing is corrected across halves. The halves sit between the {{v:s4.exc_ami_pct_range_H}} percentiles of their random subsets for AMI and the {{v:s4.exc_knn_pres_pct_range_H}} for neighbourhood preservation. {{v:s4.exc_ns_flags}} cannot be tested in this pool: each takes whole studies, so a half differs from the full data in study as much as in the flag (not separable from study; measured against size-only random subsets and shown, but given no verdict). In ALL, where GSE263468's libraries split chemistry, region and sort within that one study, {{v:s4.all_n_hold_H}} of {{v:s4.all_n_testable}} testable halves hold and {{v:s4.all_n_changes_H}} change: {{v:s4.all_changes_H}}. On the fable5.1 team's own object and protocol, the sex halves give the same kind of answer ({{v:s4.fable_n_hold_H}} of {{v:s4.fable_n_testable}} hold), so it does not depend on the team.

{{insert:tab:clustering-headline}}

{{insert:fig:clustering-calibration}}

**With and without integration.** Without Harmony, {{v:s4.exc_n_changes_U}} of the excGSE263468 halves change ({{v:s4.exc_changes_U}}), and {{v:s4.all_n_changes_U}} in ALL ({{v:s4.all_changes_U}}). The two arms disagree on {{v:s4.exc_arm_disagree}} in excGSE263468 and on {{v:s4.all_arm_disagree}} in ALL. Integration across batches is part of the team's protocol, so arm H carries the verdict.

**Which populations.** Of the {{v:s4.exc_n_ref_clusters_seen}} reference clusters of the excGSE263468 object, {{v:s4.exc_share_held}} of the cluster-and-half pairs that can be assessed in the testable halves hold (best Jaccard above 0.5, or within the random range). By B4's rule a cluster is lost with a flag when its best Jaccard in the half is 0.5 or less, below the 5th percentile of the same cluster in the matched random subsets, whose median is above 0.5: {{v:s4.exc_n_lost_flag}} such case(s) in excGSE263468 ({{v:s4.exc_lost_flag}}) and {{v:s4.all_n_lost_flag}} in ALL ({{v:s4.all_lost_flag}}). With about 40 clusters per half and no correction across them, a few such cases are expected by chance. {{v:s4.exc_n_lost_size_clusters}} cluster(s) dissolve in the matched random subsets as well ({{v:s4.exc_lost_size_clusters}}): they are lost with size, not with the flag. A cluster with fewer than 30 nuclei in a half is absent there, a matter of composition rather than structure: {{v:s4.exc_n_absent_testable}} case(s) in the testable halves of excGSE263468. Clusters made by one study (marked in the figure) or one donor (B1 found about twenty such clusters across the teams' objects) disappear from every half that lacks them, and their loss says nothing about the flag.

{{insert:fig:clustering-recovery}}

**The ceiling.** The clustering is not perfectly reproducible even on the same data. Rerun on every nucleus with other seeds, the excGSE263468 reference agrees with itself at an AMI of {{v:s4.exc_seed_ami_H}} (median, range); on 50,000 random nuclei from all donors, the size every half is run at, at {{v:s4.exc_cellsub_ami_H}}. That is the most a half can be expected to reach; the testable halves reach {{v:s4.exc_ami_range_H}}. B4's reference reproduces the team's own clustering at an AMI of {{v:s4.exc_ref_vs_team_H}}.

{{insert:tab:clustering-ceiling}}

{{insert:fig:clustering-umap}}

**Caveats specific to this analysis.**

- The labels that name the clusters are the teams' own, not made blind, and every object is after its team's quality control.
- Chemistry, region and sort take whole studies in excGSE263468 and cannot be separated from study there. In ALL they are tested only within the one study they divide ({{v:s4.all_one_study_split}}).
- Where a flag divides some studies and takes others whole, the test speaks for the divided studies only (the whole ones are identical in the half and in every random subset): {{v:s4.exc_partial_split}}.
- Every run uses at most 50,000 nuclei (a compute limit fixed before any run); the ceiling at that size is in the ceiling table.
- One run per half: the half's own seed-to-seed variation is not in its value, but the random subsets each have their own seed, so their spread includes it.
- In {{v:s4.n_hvg_fallback}} half run(s) the per-batch gene selection failed and fell back to study as the batch ({{v:s4.hvg_fallback_halves}}).
- UMAPs are pictures; every conclusion here rests on the three measures.
