---
title: "Track B: what metadata shapes the pooled data, and how sensitive the findings are to it"
subtitle: "Crick Data Challenge 2026, Project 6 (Gamill-Boot) · sort audit, Track B · for Mrinal Joshi"
date: "Final version, built {{v:build.date_utc}} UTC · Track B repository commit {{v:build.trackb_commit}} (branch {{v:build.trackb_branch}})"
---

::: {.caveat}
**Final.** All five analyses are in, in their final versions: {{v:s0.versions_list}}. Each was reviewed independently and corrected after its review; B4's ALL pool was completed after B4's review. Where a review qualifies a result, this report says so next to it.
:::

# Summary

**The question.** On the pooled Tier 1 and Tier 2 single-nucleus data, which metadata structures the data, and do the findings (cell populations, cell-type composition, differential expression, the published claims) hold when the data are split by a metadata flag such as sex? Every analysis uses donors as the unit, tests a flag directly with a flag-by-condition interaction, and compares each half with random subsets of the same size, so that a loss of power is not read as an effect.

**What the answer is.**

{{if:B1}}- **The donor is the largest structure in every team's embedding; disease leaves a small trace, sex a local one.** Donor (or library) explains {{v:s0.b1_donor_range}} of the within-class variance of the embeddings, depending on the team's integration; then nuclear depth, within-study batch, study and region. With the library design held fixed (B1 version 3), AD against control explains variance beyond its null only in {{v:s0.v2_ad_objects}}, where {{v:s0.v2_ad_age}}, so disease cannot be separated from age there; in neighbourhoods it exceeds its null in {{v:s0.v3_ad_neigh}}, not with {{v:s0.v3_ad_neigh_not}}: custom's lighter integration keeps a small AD signal. Sex explains no variance beyond the null in any object, but is a local neighbourhood signal in {{v:s0.v3_sex_neigh}}. None of the {{v:s0.b1_n_defined}} clusters that one metadata value defines is defined by {{v:s0.b1_group_covs_absent}}, which is what chance gives (B1's rule would define {{v:s0.rv_chance_range}} such clusters per object and covariate by chance). B1's post hoc Lamp5 candidate (a higher Lamp5 share of AD donors' inhibitory neurons in custom's ALL clustering) is not supported as a gain: B3's re-estimate finds Lamp5 flat against references outside GABAergic neurons ({{v:s5.lamp5_outside_range}} log2) while Sst falls, so relative sparing at most; the shift within GABAergic neurons depends on whose labels are used ({{v:s5.lamp5_within}}), and after selection its p is about {{v:s5.lamp5_after_sel}}. The GFAP-high astrocyte shift is a weak, unreplicated candidate (sections 3 and 5).{{endif:B1}}
- **Composition: lower GABAergic and higher microglial share in AD, solid for these donors, not established across studies.** Measured over the six classes present in every unit, with study as a fixed covariate, the GABAergic share is lower in AD ({{v:s5.full_gaba_range}} log2) and the microglial share higher ({{v:s5.full_micro_range}}), at BH q ≤ {{v:s5.full_both_qmax}} with every team's labels in both pools. With study treated as random, {{v:s5.re_any_excl0}} of the {{v:s5.re_n_fits}} intervals for the two classes exclude 0, and modelling GSE263468's region and chemistry mix shrinks the ALL microglia effect to {{v:s5.g63_micro_all}} (not significant with {{v:s5.g63_micro_ns_teams}} labels) (section 5).
- **No flag robustly modifies the composition finding, at a power that sees only large modifications.** Within-study interactions give {{v:s5.n_matters}} "matters" verdicts, both with {{v:s5.matters_teams}} labels only, and neither holds up: the PMI result is lost when one donor is left out, and the GSE138852 result rests on very few nuclei and one labelling (a post hoc minimum-count rule now excludes it); the design could detect only interactions of about {{v:s5.mde_cat_all}} log2 or more for the categorical flags in ALL. Sorted material: GSE327289 shows the opposite AD effect on microglia relative to astrocytes, inseparable from that study and dependent on whose labels are used; NeuN+ sorting, compared within donor and region, changes nothing. The GFAP-high astrocyte shift is a candidate, not a finding: selected in these data, shared donors across the two teams, and weakened by adjustment (section 5).
{{if:B4}}- **Cell populations (B4, final): no donor-level flag detectably changes the cluster structure; in ALL two library halves do, one through region-specific neurons and one through technology.** In excGSE263468 all {{v:s0.b4_exc_n}} testable halves hold ({{v:s0.b4_exc_flags}}; {{v:s0.b4_exc_R}} matched random subsets each, with Harmony, the pre-set primary), as do the {{v:s0.b4_fab_n}} sex halves of fable5.1's object; chemistry, region, sort and the study leave-outs are not separable from study there. In ALL the {{v:s0.b4_all_n}} halves of {{v:s0.b4_all_flags}} hold ({{v:s0.b4_all_R}} subsets each). Of the {{v:s0.b4_lib_n}} library halves, judged against random subsets matched on library type by a rule fixed before any ALL result was read, {{v:s0.b4_lib_changed_n}} change: both lie {{v:s0.b4_lib_below}}, and both are labelled {{v:s0.b4_lib_label}} because {{v:s0.b4_lib_R}} subsets cannot show a tail probability below the rule's threshold. Chemistry "other" (Drop-seq and 10x v2) is technical: without the deeper 10x v3 libraries the {{v:s0.b4_chem_pops}} clusters are not recovered. Region "other" is biological, through region-specific neuron populations: {{v:s0.b4_region_pops}}{{v:s0.b4_b1_region}}. "Holds" means no detectable change in the overall partition or the neighbourhoods; AMI is dominated by seed noise, and kNN preservation is the informative measure (section 4).{{endif:B4}}
{{if:B2}}- **Differential expression (B2, final): no flag detectably changes the AD genes where it can be tested.** None of the {{v:s0.b2_two_tested}} tests of a two-level flag in a cell type matters (flags tested: {{v:s0.b2_nde_exc}} in excGSE263468; {{v:s0.b2_nde_all}} in ALL). Chemistry and region in ALL are {{v:s0.b2_chem_region_all}}: inside GSE263468 both are tied to Drop-seq against 10x libraries, a technical confound. Leaving out one study shows no detectable effect (leave-outs tested: {{v:s0.b2_study_tested}}): the one "matters" call in each pool, {{v:s0.b2_study_calls}}, is at the rate chance gives ({{v:s0.b2_study_exp}} expected) and is carried by one control library. GSE327289's "microglia" are perivascular macrophages, now analysed apart, and their AD signal is borderline ({{v:s0.b2_pvm_limma}} genes with limma, {{v:s0.b2_pvm_edger}} with edgeR; {{v:s0.b2_pvm_donors}}). The AD genes for {{v:s0.b2_sorted_classes}} rest mostly on that one sorted study ({{v:s0.b2_sorted_share}} of their counts) (section 6).{{endif:B2}}
- **The published claims: whether they hold in each half cannot be answered with these claims.** Under the registry's rule {{v:s7.n_reproduced}} of {{v:s7.n_tested}} tested claims reproduce in the full data ({{v:s7.n_nominal_only}} only at an uncorrected threshold); under the reviewer's claim-level rule, {{v:s7.sc_claimlevel}}. {{v:s7.n_rep_unsplittable}} of the {{v:s7.n_reproduced}} cannot be split by any flag, the tenth fails in both halves as often as donor loss predicts, the testable interactions could detect only {{v:s7.int_mde_range}} log2, and the study with the most splittable donors has a batch present only in its controls (section 7).
- **Several flags cannot be tested at all.** In the excGSE263468 pool, {{v:s1.not_separable_excGSE263468}} split along study lines (not separable from study); in ALL they become testable only through GSE263468's donors (section 1).

{{insert:fig:summary-matrix}}

::: {.callout}
**Three things a reader must not miss.**

1. **The labels behind these analyses were not made blind.** They are the three teams' own cell labels and the authors' own labels and claims, made with knowledge of the design (including what was sorted). The blind cell typing of the sort-audit specification is a separate track.
2. **The pooled objects are after each team's quality control.** The teams removed different nuclei and donors (ClawBio's excGSE263468 object holds no non-AD dementia donor), so "the same data" differ between teams.
3. **Power is the binding limit.** Several studies have two to four control donors, most flags vary inside only one study, and a null verdict ("no detectable effect") means only that a large effect was not seen.
:::

{{insert:tab:summary-matrix}}

# 1. Data and design

**The pooled objects.** Five pooled objects were analysed ({{tab:objects}}): the custom, fable5.1 and ClawBio teams' objects of the excGSE263468 pool, and the custom and fable5.1 objects of the ALL pool. ClawBio's ALL object was not present on NEMO when its size and date were last checked ({{v:s1.stat_checked_utc}} UTC). The objects hold {{v:s1.nuclei_EXC_custom}}, {{v:s1.nuclei_EXC_fable}} and {{v:s1.nuclei_EXC_clawbio}} nuclei (excGSE263468; custom, fable5.1, ClawBio) and {{v:s1.nuclei_ALL_custom}} and {{v:s1.nuclei_ALL_fable}} (ALL; custom, fable5.1). ClawBio's excGSE263468 object holds {{v:s1.donors_EXC_clawbio}} donors, against {{v:s1.donors_EXC_custom}} for the others: it lacks {{v:s1.clawbio_missing_conditions}} donors.

{{insert:tab:objects}}

**Donors and conditions.** The deposited data hold {{v:s1.n_donors}} donors in {{v:s1.n_libraries}} libraries from {{v:s1.n_studies}} studies ({{fig:cohort}}, {{tab:studies}}): {{v:s1.n_AD}} AD, {{v:s1.n_Control}} control, {{v:s1.n_Intermediate}} intermediate and {{v:s1.n_NonAD_dementia}} with another neurodegenerative diagnosis. In GSE138852 each of the {{v:s1.n_pooled_units}} units is a library pooling two donors. The excGSE263468 pool holds {{v:s1.n_donors_excGSE263468}} donors ({{v:s1.n_AD_excGSE263468}} AD, {{v:s1.n_Control_excGSE263468}} control). Condition is the shared definition as B1 applied it: AD is the custom team's `ad_path_stage` High, control is Low. That stage comes from different criteria in different studies ({{v:s1.condition_sources}}), and "control" includes {{v:s1.n_control_lowpath}} low-pathology donors who were not diagnosed as controls ({{v:s1.control_lowpath_studies}}), against {{v:s1.n_control_strict}} diagnosed controls. Studies with few donors of a condition: {{v:s1.few_control_studies}}.

{{insert:fig:cohort}}

{{insert:tab:studies}}

**The flags** ({{tab:flags}}). Sex is the recorded sex, or where none is recorded the custom team's call from XIST and chrY expression ({{v:s1.n_sex_inferred}} donors in {{v:s1.sex_inferred_studies}}). Chemistry, region and sort are library-level: in GSE263468 one donor has several libraries that differ in all three. APOE is recorded for {{v:s1.flag_apoe4_donors}} donors in {{v:s1.flag_apoe4_studies}} studies, age for {{v:s1.flag_age_donors}}, the post-mortem interval (PMI) for {{v:s1.flag_pmi_donors}}. Age and PMI are split at each pool's donor median (ALL: {{v:s1.age_flag_ALL_median}} years and {{v:s1.pmi_flag_ALL_median}} hours; excGSE263468: {{v:s1.age_flag_excGSE263468_median}} years and {{v:s1.pmi_flag_excGSE263468_median}} hours). In the excGSE263468 pool PMI is recorded only for {{v:s1.pmi_excGSE263468_studies}} ({{v:s1.pmi_excGSE263468_donors}} donors), so its split compares donors of one study.

{{insert:tab:flags}}

**Metadata facts that affect every analysis** (from B1's tables, corrected after the review of B1):

- **GSE243292 is male-only and used a v2-generation kit.** Its chemistry is stated nowhere; all its barcodes are in the whitelist of the {{v:s1.g243_kit}}, most likely 3′ v2. It is male by both XIST and chrY: XIST is measured in its {{v:s1.g243_n_libs}} libraries but detected in a median of {{v:s1.g243_xist_median}} of nuclei, while {{v:s1.g243_chry_range}} of nuclei carry a chrY transcript.
- **In GSE327289, condition is entangled with sequencing batch.** Every AD donor was sequenced in {{v:s1.g327_n_ad_batches}} batch ({{v:s1.g327_ad_batch}}), every non-AD dementia donor in another ({{v:s1.g327_nonad_batch}}), and {{v:s1.g327_ctrl_other}} also have a library in that other batch. AD against control there should be contrasted within the AD batch, or with batch in the model (B1's corrected `README.md`).
- **The condition field differs between the pooled objects** ({{v:s1.condition_fields}}), with different values. Every analysis takes condition from B1's `donor_flags.tsv`, not from an object.
- **The PMI and APOE flags are thin in the excGSE263468 pool**, as above.

**Assessability.** A half with fewer than three donors of a condition cannot test AD against control ({{fig:assessability}}, {{tab:assessability}}). On the deposited donors, the halves that cannot are, in excGSE263468: {{v:s1.not_assessable_excGSE263468}}; in ALL: {{v:s1.not_assessable_ALL}}. Leaving a study out always leaves enough donors, but the study alone cannot be tested for {{v:s1.not_assessable_study_ALL}}. Each analysis then applies its own filters (a minimum number of nuclei per donor, sorted libraries removed), so its own counts can be smaller; its section gives them.

{{insert:fig:assessability}}

{{insert:tab:assessability}}

**Which flags split along study lines** ({{fig:flag-study}}, {{tab:separability}}). A flag can be told apart from study only where it varies inside a study that holds both conditions. In excGSE263468, {{v:s1.not_separable_excGSE263468}} do not vary inside any such study: they are **not separable from study**, and every analysis reports them as such, never as an effect. Age and PMI vary inside one study only there ({{v:s1.one_study_only_excGSE263468}}). In ALL every flag varies inside at least one study, but {{v:s1.one_study_only_ALL}} do so inside one study only: any statement about them rests on that study's donors.

{{insert:fig:flag-study}}

{{insert:tab:separability}}

**Version of the flags.** B1's flag tables are live; its version 2 added columns (batch, barcode whitelist, sex-gene counts) and changed no existing value. This section reads the version of {{v:s1.b1_flags_time}} UTC (SHA-256 {{v:s1.b1_flags_sha}}). The results of B3 and B5 shown in this version were computed on an earlier version, in which GSE138852's pooled libraries had no sex; B1 has since assigned one to each, as each library is single-sex. Those libraries are therefore outside the sex halves of sections 5 and 7.

# 2. How each question was tested

**Rules shared by every analysis.** The donor is the unit of replication (in GSE138852, the pooled library); cells are never replicates. The primary contrast is AD against control. Whether a flag matters is tested directly, by a flag-by-condition interaction in one model of all donors, not by comparing significance in two halves. Each half is compared with many random subsets of the same numbers of donors, so that a half that finds less because it is smaller is not read as an effect. A flag that splits along study lines is "not separable"; a half with fewer than three donors of a condition is "not assessable". Details are in each analysis's `methods.md`.

- **Metadata structure (B1).** Share of each team's embedding variance explained by each covariate within cell class (cell-type-adjusted principal component regression, scIB definition), tested against a restricted permutation null that shuffles donors within study or libraries within donor; neighbour mixing on the teams' own graphs; clusters in which one metadata value makes up at least 90% of the nuclei.
- **Cell populations (B4).** {{ifnot:B4}}Running; see section 4.{{endifnot:B4}}{{if:B4}}One fixed embedding and clustering protocol, taken from the teams' documented runs and not tuned per subset, run on the full data, on each half of each flag, and on many random subsets matched on donors per condition and study; each half's recovery of the full-data clusters (best-match Jaccard), agreement of the whole partition and preservation of neighbourhoods are compared with the matched subsets and with the full data's own seed-to-seed variation. In ALL, the halves of the library flags (chemistry, region, sort) are compared with random subsets matched on library type, by a rule fixed before any ALL result was read. Details in section 4 and B4's `methods.md`.{{endif:B4}}
- **Composition (B3, version 2).** Per donor, each class's log-ratio to the geometric mean of the six classes present in every unit; AD against control with study as a fixed covariate (limma, robust empirical Bayes), cross-checked with study as random (Hartung–Knapp intervals) and with propeller; the flag-by-condition interaction fitted only within studies that hold every level-by-condition cell (age and PMI continuous); a flag "matters" for a class if its interaction has BH q < 0.05 within the flag and pool-wide. Three teams' labels in turn.
- **Differential expression (B2).** {{ifnot:B2}}Running; see section 6.{{endifnot:B2}}{{if:B2}}Donor-by-cell-type pseudobulk; AD against control with study in the model; the flag-by-condition interaction in one model of all donors, with a permutation null; the agreement of each flag's two halves with each other, against relabelled halves. Details in section 6 and B2's `methods.md`.{{endif:B2}}
- **Published claims (B5, version 2).** Each of the registered claims tested within its own study on donor pseudobulk (edgeR quasi-likelihood; paired within donors for state-against-reference claims), under the registry's rule and, as a post hoc sensitivity, the reviewer's claim-level rule; in each half with at least three donors per group, against 200 matched random subsets; and with a flag-by-condition interaction, assessable only with at least three donors in every cell.

{{insert:tab:analyses}}

# 3. Which metadata shapes the pooled data? (B1)

{{insert:frag:s3_body}}

# 4. Do the cell populations hold? (B4)

{{insert:frag:s4_body}}

# 5. Does cell-type composition hold? (B3)

::: {.callout}
**What the review changed.** This section reads B3's second version, corrected after an independent statistical review (`analyses/review/B3_composition_review.md`); the first version is kept in `analyses/metadata_sensitivity_composition/superseded/`. The log-ratio is now built over the six classes present in every unit, so that classes absent from a unit no longer turn sequencing depth into "effects"; intervals are moderated-t, not the too-narrow bootstrap; study is also treated as random; the flag interaction is fitted within study; calibration against random subsets is dropped from the rule; the first version's sorted-material shifts are withdrawn. **Not blind:** the labels are the three teams' own.
:::

**The finding** ({{fig:comp-full}}). With sorted material excluded ({{v:s5.units_all}} units in ALL; {{v:s5.units_exc}} in excGSE263468) and study as a fixed covariate, AD donors have a lower share of GABAergic interneurons and a higher share of microglia, with every team's labels in both pools:

- **GABAergic**, ALL: custom {{v:s5.full_gaba_all_custom}}, fable5.1 {{v:s5.full_gaba_all_fable5.1}}, ClawBio {{v:s5.full_gaba_all_ClawBio}} (log2, 95% interval); BH q ≤ {{v:s5.full_gaba_all_qmax}}. excGSE263468: {{v:s5.full_gaba_exc_range}}, q ≤ {{v:s5.full_gaba_exc_qmax}}.
- **Microglia**, ALL: custom {{v:s5.full_micro_all_custom}}, fable5.1 {{v:s5.full_micro_all_fable5.1}}, ClawBio {{v:s5.full_micro_all_ClawBio}}; q ≤ {{v:s5.full_micro_all_qmax}}. excGSE263468: {{v:s5.full_micro_exc_range}}, q ≤ {{v:s5.full_micro_exc_qmax}}.
- **No other core class changes** at q < 0.05 in either pool.

**How far it generalises.** It is solid for these donors under a fixed-study model, and not established across studies:

- With study treated as random (four or five studies, Hartung–Knapp intervals), {{v:s5.re_any_excl0}} of the {{v:s5.re_n_fits}} intervals for GABAergic and microglia exclude 0 (I² up to {{v:s5.re_I2_max}}).
- Modelling GSE263468's mix of regions and chemistries, which differs between its AD and control donors, shrinks the ALL microglia effect to {{v:s5.g63_micro_all}}, no longer significant with {{v:s5.g63_micro_ns_teams}} labels; the GABAergic effect stays significant with {{v:s5.g63_gaba_all_nsig}} of three labellings.
- **The microglia increase is the weaker of the two.**

{{insert:fig:comp-full}}

**Does any flag modify it?** ({{fig:comp-verdicts}}, {{tab:comp-headline}}). The interaction is now fitted only within studies that hold every level-by-condition cell, so that differences between studies cannot leak into it. In excGSE263468, {{v:s5.flags_ns_exc}} are not separable from study and {{v:s5.flags_na_exc}} are not assessable; {{v:s5.flags_tested_exc}} can be tested. In ALL, {{v:s5.flags_na_all}} are not assessable. Of the {{v:s5.n_cells}} flag-by-class-by-labelling cells, {{v:s5.n_matters}} are "matters" ({{v:s5.matters_list}}) and {{v:s5.n_candidate}} "candidate" ({{v:s5.candidate_list}}). **Neither "matters" verdict holds up** ({{tab:comp-robust}}): the PMI result loses q < 0.05 when one donor is left out (largest q {{v:s5.pmi_loo_qmax}}). The GSE138852 glutamatergic result does not fail that check (it keeps q < 0.05 in {{v:s5.g138_loo_share}} of leave-outs); it is set aside because it holds with one labelling only and rests on very few glutamatergic nuclei per library. A minimum-count rule B3 added after the review (a median of at least 20 nuclei per unit in every study) now excludes it by rule; that rule changes no other verdict. It strengthens the excGSE263468 glutamatergic decrease with custom labels (from {{v:s5.min20_glut_exc_custom_v2}} to {{v:s5.min20_glut_exc_custom}}), which B3 reports but does not adopt.

{{insert:fig:comp-verdicts}}

{{insert:tab:comp-headline}}

{{insert:tab:comp-robust}}

::: {.caveat}
**What "no detectable modification" means.** The design detects only large modifications: for the categorical flags in ALL, interactions of about {{v:s5.mde_cat_all}} log2 at 80% power, against a finding of {{v:s5.full_gaba_range}} (GABAergic) and {{v:s5.full_micro_range}} (microglia); across all flags and pools, {{v:s5.mde_any}}. A flag would have to roughly cancel or reverse the effect to be seen. No equivalence margin was set, so no flag is shown to be irrelevant.

**Pre-specification, stated plainly.** B3's first-version rule was logged as written before any interaction or calibration result was read; the review found that its scratch files do not show that order, and B3 agrees its logged time was wrong. The revised rule, and the threshold that defines the six core classes (non-zero in at least 80% of units), were set after the first version's results were known, though before any corrected result was computed.
:::

{{insert:fig:comp-int-exc}}

{{insert:fig:comp-int-all}}

**Sorted material, corrected** ({{fig:comp-sort}}). B3 withdraws the first version's sort shifts: they were the log-ratio turning absent classes into "effects", or came from a few donors with only NeuN+ libraries.

- **GSE327289** (NeuN−/OLIG2− selected) is now compared only on what it contains, log2(microglia/astrocyte). Its AD effect there runs opposite to the unsorted studies: the difference is {{v:s5.g327_int_range}} log2 (p {{v:s5.g327_p_range}}; p < 0.05 in {{v:s5.g327_n_sig}} of {{v:s5.g327_n_fits}} labelling-by-pool fits; weakest {{v:s5.g327_weakest}}). It is one study of another region and cohort, so it is not separable from study. It also depends on whose labels are used: GSE327289's own AD effect ranges from {{v:s5.g327_alone_range}} log2 on the same donors (review addendum). Its "microglia" are plausibly perivascular macrophages: the authors label no microglia there{{v:s5.g327_pvm_n}}, macrophage markers are {{v:s5.g327_pvm_markers}} higher than in the other studies, and {{v:s5.g327_pvm_labellings}} put these nuclei in "microglial cell (incl. PVM)"; so the opposite effect may reflect which cells are counted rather than a different AD response, and it stays not separable from study (B2's review, `analyses/review/B2_de_review.md`; B3 `report.md`, section 2.1 and "In short").
- **GSE263468's NeuN+ fraction**, compared with the all-nuclei fraction within donor and region, changes the AD effect of no class (q ≥ {{v:s5.neun_min_q}}), nor log2(glutamatergic/GABAergic) (difference {{v:s5.neun_gg_diff}}, p {{v:s5.neun_gg_p}}).

{{insert:fig:comp-sort}}

**Whose labels** ({{tab:comp-labelling}}). In ALL the three labellings agree (r = {{v:s5.lab_r_all}}; {{v:s5.n_all_diff}} classes differ at q < 0.05). In excGSE263468 the custom labels make the two main effects {{v:s5.custom_stronger_exc}} log2 stronger than the other teams' labels do. The direction never depends on the labelling.

{{insert:tab:comp-labelling}}

{{insert:tab:comp-units}}

**Addendum: astrocytes, a candidate, not a finding** ({{tab:comp-astro}}). B1 saw AD donors put a larger share of their astrocytes in a GFAP-high cluster with the custom and fable5.1 clusterings. B3 re-estimated it at donor level with study as covariate, and re-tested it after the review of B1:

- **Not confirmatory.** The signal was selected in these data, so this is a re-estimate and its p-values are not confirmatory. The two teams' versions use the same donors (per-donor shares correlate at r = {{v:s5.astro_team_r}} over {{v:s5.astro_team_n}} donors, from the review's check), so two teams are not two replications.
- **Custom's clusters:** {{v:s5.astro_cus_all}} percentage points; {{v:s5.astro_cus_oligo}} with the oligodendrocyte share (a proxy for white-matter content) as covariate; {{v:s5.astro_cus_no3}} without the three AD donors whose astrocytes sit almost wholly in the GFAP-high cluster; {{v:s5.astro_cus_both}} with both adjustments.
- **fable5.1's clusters** hold at {{v:s5.astro_fab_both}} with both adjustments.
- **Leaving out one study** keeps p ≤ {{v:s5.astro_loso_pmax}} in the linear model (both teams), but custom's count (quasi-binomial) model is not significant in {{v:s5.astro_cus_qb_ns}} such fits.
- **The review of B1** found the shift going the other way in an exploratory check in GSE263468's independent donors (a number given in the review's prose, not in its tables).

{{insert:tab:comp-astro}}

**Addendum: Lamp5 interneurons, not a gain, and not a finding** ({{tab:comp-lamp5}}). B1 singled out a higher Lamp5 share of AD donors' inhibitory neurons in custom's ALL clustering, post hoc. B3 re-estimated it with four labellings (B3 `report.md`, Addendum B):

- **Within GABAergic neurons the shift depends on whose labels are used:** {{v:s5.lamp5_within}}, largely on the same nuclei.
- **Against references outside GABAergic neurons Lamp5 is flat** ({{v:s5.lamp5_outside_range}} log2; {{v:s5.lamp5_outside_pos_sig}} positive at p < 0.05), while Sst falls in {{v:s5.sst_neg_labellings}} labellings. The data therefore favour relative sparing of Lamp5 over a gain; that is a reading of ratios, as there are no absolute counts. The Sst and Vip pattern was noticed during this work and is descriptive, not a finding.
- **After selection** (B1's design-fixed AD tests in that object), p is about {{v:s5.lamp5_after_sel}}.
- **No flag modifies it detectably**, but the categorical flags could detect only changes of {{v:s5.lamp5_flag_mde}} percentage points.
- **A correction to B1:** B1's statement that GSE263468 holds most of the nuclei counts its NeuN+ libraries; in the unsorted data its share is much smaller, and B3 could not reproduce B1's GSE263468-alone estimate (B3's Addendum B).

{{insert:tab:comp-lamp5}}

::: {.callout}
**Independent review of B3 version 2: sound** (addendum to `analyses/review/B3_composition_review.md`). Points that remain:

- The astrocyte test is a donor-level re-estimate, not a confirmation; its p-values are not confirmatory. B3 has since re-tested it (addendum above).
- The GSE138852 glutamatergic result survives leaving one donor out but rests on very few nuclei per library and on one labelling; B3's post hoc minimum-count rule now excludes it.
- The GSE327289 microglia/astrocyte effect depends on whose labels are used ({{v:s5.g327_alone_range}} log2 on the same donors).
- The reviewer accepts B3's three disagreements with the first review (B3 `report.md`, "Reply to the review").
:::

**Other caveats specific to B3.** Classes merged for comparability (perivascular macrophages with microglia, NK with T cells, mural cells with fibroblasts); the four rare classes (endothelial, mural/fibroblast, T cells, ependymal) are outside the log-ratio and reported only descriptively in B3's report, as they are zero in many units (ClawBio has no ependymal label); propeller re-implemented, and found identical to the package by the review; condition mixes pathological and clinical criteria across studies (section 1); B3's tables give most effects in natural-log units without saying so (ratio {{v:s5.unit_ratio}} to the log2 values), and this report converts them to log2, as B3's report does.

# 6. Does cell-type differential expression hold? (B2)

{{insert:frag:s6_body}}

# 7. Do the published claims hold? (B5)

::: {.caveat}
**The flag question cannot be answered with these claims.** That is a statement about the design, not a finding that the claims are robust. Four reasons, from B5's corrected tables:

1. **The claims that reproduce cannot be split.** {{v:s7.n_rep_unsplittable}} of the {{v:s7.n_reproduced}} claims reproduced under the registry's rule have no half with at least three donors of each group: in their studies a sex split leaves {{v:s7.sex_split_GSE303823}} case/control donors (GSE303823) or {{v:s7.sex_split_GSE287652}} (GSE287652), and no other flag varies inside them.
2. **The tenth** ({{v:s7.rep_split_list}}) is reproduced in {{v:s7.rep_split_halves_reproduced}} of its {{v:s7.rep_split_n_halves}} assessable halves, but random subsets of the same size reproduce it in only {{v:s7.rep_split_random_share}} of draws (p(weaker) {{v:s7.rep_split_p_weaker}}): failing in a half is what losing donors predicts.
3. **The interaction tests cannot see a plausible flag effect.** Only {{v:s7.n_int_assessable}} of the {{v:s7.n_int_estimable}} estimated interactions have at least three donors in every cell ({{v:s7.int_assessable_desc}}); {{v:s7.n_int_nominal}} has p < 0.05, and the smallest difference they could detect with 80% power is {{v:s7.int_mde_range}} log2, larger than every effect tested.
4. **The study with the most splittable donors has a batch present only in its controls** (Estrella 2026: most controls carry a summed second library from another sub-study, and no AD donor does).

**Not blind:** the authors' labels and claims are used by design.
:::

::: {.callout}
**What the review changed.** This section reads B5's third version (the second, corrected after an independent review, plus sensitivity analysis S6) (`analyses/review/B5_claims_review.md`); earlier versions are in `analyses/metadata_sensitivity_claims/superseded/`. Two Grubman claims are now tested at broad class and all five Farrell claims on the registry's label column, as adaptations ("mural cell" stands in for pericyte and also includes smooth muscle cells); the claims reproduced only at an uncorrected threshold are counted apart; interactions with a cell of fewer than three donors are "not assessable"; and post hoc sensitivity analyses report every count under both the registry's rule and the reviewer's claim-level rule. "Direction is stable" is no longer a conclusion.
:::

**The claims in the full data** ({{fig:claims-grid}}, {{tab:claims-summary}}). Of the {{v:s7.n_claims}} registered claims, {{v:s7.n_tested}} are tested ({{v:s7.n_tested_authors}} on the authors' own labels, {{v:s7.n_adapted}} in adapted form) and {{v:s7.n_untestable}} are untestable ({{tab:claims-untestable}}). **Under the registry's rule**, {{v:s7.n_reproduced}} reproduce, from {{v:s7.reproduced_studies}}: {{v:s7.n_genome_wide}} at a corrected threshold ({{v:s7.genome_wide_list}}) and {{v:s7.n_nominal_only}} only at the registry's uncorrected threshold ({{v:s7.nominal_only_list}}; their BH FDR is {{v:s7.nominal_only_fdr_range}}). {{v:s7.n_direction_only}} point the paper's way but miss its threshold, {{v:s7.n_not_reproduced}} go the other way (near zero), and {{v:s7.n_contradicted}} are contradicted.

{{insert:fig:claims-grid}}

{{insert:tab:claims-summary}}

**How many reproduce depends on the rule and the analysis** ({{tab:claims-scenarios}}). Under the reviewer's claim-level rule (the gene's one-sided p, corrected across the tested claims) {{v:s7.sc_claimlevel}} of {{v:s7.sc_tested}} pass; with Holm instead of BH in that rule, {{v:s7.holm}}. Across the primary and the post hoc sensitivity analyses, the registry rule gives {{v:s7.sc_registry_range}} reproduced claims and the claim-level rule {{v:s7.sc_claimlevel_range}}. Every sensitivity analysis was chosen after the primary results were seen.

{{insert:tab:claims-scenarios}}

**The Chia DLB/PDD claims and striatal tissue** ({{tab:claims-s6}}). GSE303823's DLB and PDD donors hold striatal-like nuclei that its AD and control donors lack. B5's sensitivity analysis S6 takes that into account: with the striatal fraction as a covariate (S6a), {{v:s7.S6a_counts}}; keeping only DLB/PDD donors with less than 20% striatal tissue (S6b), {{v:s7.S6b_counts}}. The claims concerned ({{v:s7.s6_qualified}}) are marked †S6 in the grid. B5's reading: the MSR1 claims are not explained by tissue (their effect grows with the covariate); HSPA1A keeps its direction but its fold change drops by about 1 log2, so C04 is reproduced only without the adjustment and C06 holds only in S6b.

{{insert:tab:claims-s6}}

{{insert:fig:claims-summary}}

**What the halves can say.** Halves with at least three donors of each group exist only for {{v:s7.assessable_studies}}: {{v:s7.n_assessable_halves}} claim-halves of {{v:s7.n_assessable_claims}} claims. Matched random subsets of a half's size reproduce these claims in {{v:s7.random_share_range}} of draws, and no half did worse than its matched subsets (smallest p(weaker) {{v:s7.min_p_weaker}}); the halves share most of their donors with those subsets, so this check can only flag a gross departure. **Chemistry, region and sort never vary within a study**, so they cannot split any claim ({{v:s7.n_crs_split}} splits).

{{insert:tab:claims-untestable}}

::: {.callout}
**Independent review of B5 version 2: sound** (addendum to `analyses/review/B5_claims_review.md`). A point that remained: **Chia 2025 claims C03 to C06 carry a tissue confound.** GSE303823's DLB and PDD donors contain striatal-like nuclei and its AD and control donors do not. The MSR1 increase holds in donors with little striatal content; HSPA1A's direction holds, but the fold changes of C04 and C06 are probably inflated. B5's version 3 answers it with sensitivity analysis S6 (above). B5's disagreements with the first review are set out in its `report.md`, section "Reply to the review".
:::

**Other caveats specific to B5.** Sex is inferred from expression for {{v:s7.n_sex_inferred_studies}} studies ({{v:s7.sex_inferred_studies}}). One method for all claims means no covariates in the primary analysis and pseudobulk instead of cell-level tests for Nguyen, Grubman and Estrella; B5's `methods.md` lists where it differs from each paper.

{{insert:tab:claims-headline}}

# 8. Synthesis

With every analysis final and every one reviewed (B4's ALL pool after its review), the flag-by-finding matrix ({{fig:summary-matrix}}, {{tab:summary-matrix}}) reads as follows.

{{insert:frag:synthesis_lead}}
- **Which metadata matters.** For the embedding, donor and library dominate, and region and chemistry structure nuclei of the same donor inside GSE263468. Whether disease, sex, APOE, age or PMI structure it depends on the test and on how the library design is held: sex explains no variance in any object but is a local neighbourhood signal in one; AD explains variance beyond the null in one object only, where it cannot be separated from age, and shows in neighbourhoods only with custom's lighter integration (section 3). For the cell populations, no donor-level flag changes the cluster structure; in ALL, region does through region-specific neurons and chemistry through technology (section 4). For composition, no flag robustly modifies the finding, at a power that sees only large modifications (section 5). For differential expression, no flag detectably changes the AD genes where it can be tested (section 6). For the published claims, the question cannot be answered (section 7).
- **What is robust.** The lower GABAergic share in AD holds with every team's labels, in both pools and under every model B3 tried except study treated as random. The higher microglial share has the same direction everywhere but is weaker. No metadata-defined cluster carries AD, sex, APOE or age, though by chance few would be expected to.
- **Where the teams' pipelines disagree.** Integration strength decides how much donor and disease structure remains in an embedding (section 3); labels change composition effect sizes in the smaller pool and GSE327289's microglia/astrocyte effect, but not the direction of the finding (section 5).
- **Candidates, not findings.** The Lamp5 share of inhibitory neurons (B1, post hoc): not supported as a gain, relative sparing at most, and label-dependent (B3's re-estimate); the GFAP-high astrocyte shift (B1, B3 addendum), weak and unreplicated; the PMI-by-condition interaction for microglia (B3); GSE327289's opposite microglia/astrocyte effect (one study).
{{ifnot:B4}}- **Not yet in: the cell populations themselves (B4).** Running.{{endifnot:B4}}
{{if:B4}}- **The cell populations (B4, final).** No donor-level flag (sex, APOE ε4, age, PMI) detectably changes the overall partition or the neighbourhoods, in either pool. In ALL, the region half without frontal libraries and the chemistry half without 10x v3 libraries change the structure: region through neuron populations that are region-specific, which is expected biology, and chemistry through technology. Neither concerns AD against control.{{endif:B4}}
{{ifnot:B2}}- **Not yet in: differential expression (B2).** Running.{{endifnot:B2}}
{{if:B2}}- **Differential expression (B2, final).** No two-level flag detectably changes the AD genes where it can be tested, and no study leave-out does beyond chance. Chemistry and region in ALL are a technical confound and not separable. GSE327289's macrophages, analysed apart from microglia, give only a borderline signal, and the AD genes of the vascular cell types and T cells rest mostly on that one sorted study.{{endif:B2}}

# 9. Limitations

- **Not blind, and after quality control.** See the summary. A composition difference that a team's annotation created would pass through every analysis unchanged.
- **Power.** Most studies have few donors of a condition, and most flags vary inside one study at most. Null verdicts are statements about large effects only.
- **Confounding with study.** Chemistry, region and sort are not separable from study in excGSE263468, and are separable in ALL only through GSE263468, where region, chemistry and age are themselves entangled with condition. In GSE327289 condition is entangled with sequencing batch (section 1).
- **The condition definition** mixes pathological and clinical criteria across studies, and "control" includes low-pathology donors without a control diagnosis.
- **Decisions made after results.** B3's revised rule and core-class threshold, B5's sensitivity analyses, B3's astrocyte test, and B2's pseudo-study null for the study leave-outs and its separate perivascular-macrophage class were set after earlier results were known; each section says which.
- **Independent review.** B2: sound with corrections, three of them major; no "matters" verdict stands, and B2's final version 2.1 applies the corrections (`analyses/review/B2_de_review.md`; section 6). B4: sound with corrections, every "holds" stands; B4's versions 2 and 3 apply the corrections, and its ALL pool, which came after the review, has not been reviewed (`analyses/review/B4_clustering_review.md`). B3 and B5: sound after correction (reviews `analyses/review/B3_composition_review.md`, `B5_claims_review.md`, with addenda). B1: corrected in versions 2 and 3 after its review and the follow-up (`analyses/review/B1_structure_review.md`, with addendum).
- **Not done.** Each analysis lists what it did not run (its report, "not done" or "limited"):
  - **B1:** a donor-weighted R²; kBET, silhouette and gene-level variance partitioning.
  - **B2:** more permutations; a robust gene-level model (quality weights or dream); Freedman–Lane permutation; a minimum detectable interaction for each row.
  - **B3:** dedicated count models (sccomp, scCODA); an equivalence test, so no flag is shown to be irrelevant; subtype-level composition; the authors' own labels as a fourth labelling; a random-library-split calibration for the library flags.
  - **B4:** random subsets matched on nuclei per study and condition (the review's main fix for the null), and, for the library halves, matched on library size as well as type; extra full-data seeds for ALL; the chance level of the per-cluster screen in ALL; more than one run per half, except the reviewer's reruns of three halves.
  - **B5:** agreement of effect sizes between halves and the full data (not done, as instructed); within-study age and PMI splits.
- **What the design cannot see.** Anything below the broad cell classes for composition; any effect the teams' quality control removed; anything in the ClawBio ALL object, which did not exist.

# Appendix

## A. Build and provenance

This report was built on {{v:build.date_utc}} UTC by `analyses/report/scripts/build_report.sh`, from the analyses' tables at the versions identified by checksum in the table below. Track B's repository was at commit {{v:build.trackb_commit}} on branch `{{v:build.trackb_branch}}` ({{v:build.trackb_commit_time}}); the report folder may hold changes not yet pushed there. Every number in the text, figures and tables is produced by a script from those tables; none is typed by hand. The log of Track B is `docs/log-track-b.md`, and each analysis keeps an `actions_reasons_log.txt` of every step and job.

{{insert:tab:software}}

{{insert:tab:sources}}

{{if:B3}}{{insert:tab:comp-full-table}}{{endif:B3}}

{{if:B2}}{{insert:tab:de-full-table}}{{endif:B2}}
