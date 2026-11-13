::: {.callout}
**Interim.** This section is built from B4's interim report ({{v:s4.b4_date}}) and the tables behind it. **Final:** {{v:s4.status_final}}. **Interim:** {{v:s4.status_interim}}. **Pending:** {{v:s4.status_pending}}. A verdict marked interim rests on fewer random subsets than planned and can still move.
:::

The most basic finding of the pooled data is its cell populations: the clusters that an embedding and clustering find. B4 asked whether they come back when the data are cut by a flag. It ran one fixed protocol, the team's own (variable genes, normalisation, PCA, Harmony, a nearest-neighbour graph, Leiden at the team's resolution; fixed before any result), on every nucleus of an object, which gives the *reference* clusters; then on each half of each flag; and compared each half with the reference restricted to the same nuclei. A smaller dataset clusters differently whatever the flag, so each half is judged against random subsets with the same number of donors (libraries, for chemistry, region and sort) from each study and condition, {{v:s4.r_design}}, every run on at most {{v:s4.n_target_max}} nuclei. A flag changes the structure only if its half does worse than these matched subsets: p ≤ 0.025 for the agreement of the whole partition (adjusted mutual information, AMI) or for the share of each nucleus's neighbours that it keeps. The same was run without integration, as a second version. Objects: {{v:s4.objects_desc}}.

**The answer so far.** In the custom team's excGSE263468 object, {{v:s4.exc_n_hold_H}} of {{v:s4.exc_n_tested}} testable halves ({{v:s4.exc_tested_flags}}) keep the structure as well as matched random subsets do with Harmony ({{v:s4.exc_n_hold_both}} in both versions), and the structure changes {{v:s4.exc_changes_clause_H}}. Across {{v:s4.exc_n_tested}} halves about {{v:s4.exc_expected_chance}} such results are expected by chance (the rule allows 5% per half, with no correction across halves). {{v:s4.exc_ns_flags_cap}} take whole studies in this pool, so they cannot be separated from study, nor can leaving out a study; their verdict is fixed by design and their measures are still running. {{v:s4.fable_clause}}

The ALL pool is pending (B4 runs it with 50 matched random subsets per half, decided before any ALL subset ran; expected about 17:30 UTC).

{{insert:tab:clustering-headline}}

{{v:s4.sex_paragraph}}

{{v:s4.changes_paragraphs}}

{{v:s4.borderline_paragraph}} {{v:s4.small_flags}} Size moves the measures far more than any flag does: AMI ranges over {{v:s4.exc_ami_range_H}} across the halves, because they differ in which studies and how many donors they hold, while the matched random subsets of one half spread by about ±{{v:s4.exc_ami_null_halfwidth_H}} (half the range from their 5th to 95th percentile, median over halves). That is why every half is read against its own matched subsets.

{{insert:fig:clustering-calibration}}

**With and without integration.** Without integration AMI is higher than with Harmony in {{v:s4.share_U_higher_ami}} of the {{v:s4.n_runs}} runs and neighbourhood preservation in {{v:s4.share_U_higher_knn_pres}}, as there are fewer steps whose result depends on which nuclei are present. In excGSE263468 the two versions disagree on {{v:s4.exc_arm_disagree}}. B1 found that, within a cell class, donor explains far more of the custom team's embedding than of fable5.1's, because the custom team corrected study-plus-sequencing batch and fable5.1 each sample (section 3).

**What Harmony removes in GSE327289.** B4 found that GSE327289's AD donors all sit in one sequencing batch and its tauopathy donors in the other, with its controls split between them. The custom team's Harmony key includes that batch, so the version with Harmony removes much of what separates AD from tauopathy, and part of what separates AD from control, inside GSE327289. The comparison of a half with its random subsets stays fair (the draws are matched on condition, and so on batch for AD and tauopathy donors), but the version with Harmony cannot show structure that follows condition inside GSE327289. It bears on the halves whose varying part is largely GSE327289 (‡ in the table and figures): {{v:s4.caveat_halves}}. For these, B4 advises reading the version without integration. The same caveat applies to any reading of condition-related structure in GSE327289 with this protocol.

**Which populations.** For each reference cluster in each half, B4 compared the cluster's best match in the half with its best match in the matched random subsets. With Harmony, {{v:s4.exc_n_lost_flag_H}} of {{v:s4.exc_n_eligible_H}} eligible pairs of a cluster and a half are lost with the flag ({{v:s4.exc_lost_flag_list_H}}); a 5% screen expects about {{v:s4.exc_lost_expected_H}}. Without integration it is {{v:s4.exc_n_lost_flag_U}} of {{v:s4.exc_n_eligible_U}} (about {{v:s4.exc_lost_expected_U}} expected), mostly other clusters. In the fable5.1 object, {{v:s4.fable_n_lost_flag_H}} of {{v:s4.fable_n_eligible_H}} with Harmony and {{v:s4.fable_n_lost_flag_U}} of {{v:s4.fable_n_eligible_U}} without. Only {{v:s4.exc_recur}} is lost in both versions, and not in the fable5.1 object; B4 reads the screen as showing no population that depends on a flag, with that one to re-check when the random subsets are complete. Another {{v:s4.exc_n_lost_size_H}} pairs, over {{v:s4.exc_n_lost_size_clusters_H}} clusters, are lost with size, not with the flag: the same clusters dissolve in random subsets of the same size ({{v:s4.exc_lost_size_clusters_H}}). These are fragile partitions of the full data at the team's resolution, such as an oligodendrocyte continuum split several ways, not populations a flag removes. Clusters made by one or two donors ({{v:s4.exc_donor_clusters}}) or by one study ({{v:s4.exc_study_clusters}}), which B1 also lists, are absent from every half that lacks their donor or study ({{v:s4.exc_n_absent_donor_H}} and {{v:s4.exc_n_absent_study_H}} pairs with Harmony): composition, not structure, and kept apart from the flag losses.

{{insert:fig:clustering-recovery}}

**The ceiling: pending.** Table 4.2, the seed-to-seed variation of the full-data clustering, awaits B4's reruns with other seeds (expected about 15:00 UTC). One part is in: on the fable5.1 object, {{v:s4.n_target_max}} random nuclei from all donors recover the full-data partition at a median AMI of {{v:s4.fable_cellsub_ami_mr_H}} with Harmony over {{v:s4.fable_cellsub_n_H}} seeds, so a subset of that size reaches about {{v:s4.fable_cellsub_ami_median_H}} whatever is removed; the flag halves are judged against matched subsets, not against 1. B4's reference reproduces the teams' own clusterings: AMI {{v:s4.exc_ref_vs_team_H}} with the custom team's and {{v:s4.fable_ref_vs_team_H}} with fable5.1's (with Harmony).

{{insert:fig:clustering-umap}}

**Caveats specific to this analysis.**

- Interim: the verdicts rest on fewer random subsets than planned (see the box at the top of this section).
- The labels that name the clusters are the teams' own, not made blind; they play no part in any measure. Every object is after its team's quality control.
- Chemistry, region and sort take whole studies in excGSE263468 and cannot be separated from study there.
- Where a flag divides some studies and takes others whole, the test speaks for the divided studies only (the whole ones are identical in the half and in every random subset): {{v:s4.exc_partial_split}}.
- With Harmony, structure that follows condition inside GSE327289 is largely removed (above); read the version without integration for the halves marked ‡.
- Every run uses at most {{v:s4.n_target_max}} nuclei, a compute limit fixed before any run, so a population needs at least 30 nuclei in a run (about {{v:s4.min_share_run}} of it) to be assessed.
- Neighbourhood preservation is low in absolute terms: a subset's own variable genes, PCA and Harmony differ from the full data's, so neighbour sets overlap only partly even when clusters agree. It is informative only against the random subsets.
- The per-cluster losses are a screen at about the chance rate, not findings.
- {{v:s4.hvg_fallback_clause}}
- The UMAPs are pictures; every conclusion here rests on the three measures.
