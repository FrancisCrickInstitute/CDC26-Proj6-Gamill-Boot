The most basic finding of the pooled data is its cell populations: the clusters that an embedding and clustering find. B4 asked whether they come back when the data are cut by a flag. It ran one fixed protocol, the team's own (variable genes, normalisation, PCA, Harmony by batch, a nearest-neighbour graph, Leiden at the team's resolution; fixed before any result), on every nucleus of an object, which gives the *reference* clusters; then on each half of each flag; and compared each half with the reference restricted to the same nuclei. A smaller dataset clusters differently whatever the flag, so each half was judged against random subsets with the same number of donors (libraries, for chemistry, region and sort) from each study and condition: {{v:s4.r_match}} per half, every run on at most {{v:s4.n_target_max}} nuclei. A flag changes the structure only if its half does worse than these matched subsets: p ≤ 0.025 for the agreement of the whole partition (adjusted mutual information, AMI) or for the share of each nucleus's neighbours that it keeps. Objects: {{v:s4.objects_desc}}.

**The answer.** In the custom team's excGSE263468 object, {{v:s4.exc_n_hold_H}} of {{v:s4.exc_n_testable}} testable halves ({{v:s4.exc_testable_flags}}) keep the structure as well as matched random subsets do, and the structure changes {{v:s4.exc_changes_clause_H}}{{v:s4.exc_notrun_clause}}. About {{v:s4.exc_expected_chance}} would be expected by chance alone: the rule allows a 5% false-positive rate per half and nothing is corrected across halves. The testable halves sit between the {{v:s4.exc_ami_pct_range_H}} percentiles of their random subsets for AMI, and between the {{v:s4.exc_knn_pres_pct_range_H}} for neighbourhood preservation. {{v:s4.exc_ns_flags_cap}} take whole studies in this pool, so a half differs from the full data in study as much as in the flag: not separable from study (measured against size-only random subsets and shown, but given no verdict), as is leaving out a study. In ALL, where GSE263468's libraries divide chemistry, region and sort inside that one study, {{v:s4.all_n_hold_H}} of {{v:s4.all_n_testable}} testable halves hold and the structure changes {{v:s4.all_changes_clause_H}}{{v:s4.all_notrun_clause}}; about {{v:s4.all_expected_chance}} would be expected by chance. {{v:s4.fable_clause}}

{{insert:tab:clustering-headline}}

{{insert:fig:clustering-calibration}}

**With and without integration.** Without Harmony, in excGSE263468 the structure changes {{v:s4.exc_changes_clause_U}}; in ALL it changes {{v:s4.all_changes_clause_U}}. The two versions of the protocol disagree on {{v:s4.exc_arm_disagree}} in excGSE263468 and on {{v:s4.all_arm_disagree}} in ALL. Integration across batches is part of the team's protocol, so the version with Harmony carries the verdict.

**Which populations.** In the testable halves of the excGSE263468 object, {{v:s4.exc_share_held}} of the {{v:s4.exc_n_assessable_pairs}} pairs of a reference cluster ({{v:s4.exc_n_ref_clusters_seen}} clusters) and a half in which it has at least 30 nuclei keep a best Jaccard above 0.5. By B4's rule a cluster is lost with a flag when its best Jaccard in the half is 0.5 or less, below the 5th percentile of the same cluster in the matched random subsets, whose median is above 0.5. Cases in excGSE263468: {{v:s4.exc_lost_flag_clause}}; in ALL: {{v:s4.all_lost_flag_clause}}. With about {{v:s4.exc_n_ref_clusters_seen}} clusters per half and no correction across them, a few such cases are expected by chance; each needs reading against what makes the cluster. {{v:s4.exc_lost_size_clause}}. A cluster with fewer than 30 nuclei in a half is absent there, a matter of composition rather than structure ({{v:s4.exc_n_absent_testable}} pairs in the testable halves). Clusters made by one study (◆ in the figure; {{v:s4.exc_n_one_study_clusters}} in excGSE263468) or by one donor (section 3) vanish from every half that lacks them, and their loss says nothing about the flag.

{{insert:fig:clustering-recovery}}

**The ceiling.** The clustering is not exactly reproducible even on the same data. Rerun on every nucleus of the excGSE263468 object with {{v:s4.exc_seed_n_H}} other seeds, the reference agrees with itself at a median AMI of {{v:s4.exc_seed_ami_mr_H}}. On {{v:s4.n_target_max}} random nuclei from all donors, the size every half is run at, the median AMI is {{v:s4.exc_cellsub_ami_mr_H}} over {{v:s4.exc_cellsub_n_H}} seeds: the most a half can be expected to reach. The testable halves reach {{v:s4.exc_ami_range_H}}. B4's reference agrees with the clustering the custom team deposited at an AMI of {{v:s4.exc_ref_vs_team_H}}, so the protocol was reproduced.

{{insert:tab:clustering-ceiling}}

{{insert:fig:clustering-umap}}

**Caveats specific to this analysis.**

- The labels that name the clusters are the teams' own, not made blind, and every object is after its team's quality control.
- Chemistry, region and sort take whole studies in excGSE263468 and cannot be separated from study there; in ALL they are tested only inside the one study they divide ({{v:s4.all_one_study_split}}).
- Where a flag divides some studies and takes others whole, the test speaks for the divided studies only (the whole ones are identical in the half and in every random subset): {{v:s4.exc_partial_split}}.
- Every run uses at most {{v:s4.n_target_max}} nuclei, a compute limit fixed before any run; the ceiling at that size is in the ceiling table.
- Each half is run once, with its own seed; each random subset has its own seed too, so their spread includes the seed-to-seed variation.
- {{v:s4.hvg_fallback_clause}}
- The UMAPs are pictures; every conclusion here rests on the three measures.
