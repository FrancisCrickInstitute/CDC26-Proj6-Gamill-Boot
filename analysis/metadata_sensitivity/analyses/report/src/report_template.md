---
title: "Track B: what metadata shapes the pooled data, and how sensitive the findings are to it"
subtitle: "Crick Data Challenge 2026, Project 6 (Gamill-Boot) · sort audit, Track B · for Mrinal Joshi"
date: "Provisional version, built {{v:build.date_utc}} UTC · Track B repository commit {{v:build.trackb_commit}} (branch {{v:build.trackb_branch}})"
---

::: {.caveat}
**Provisional.** {{v:build.n_included}} of the {{v:build.n_analyses}} analyses are in this version ({{v:build.included_list}}); the others ({{v:build.awaiting_list}}) are still running and their sections are placeholders. An independent statistical review has qualified B3 (composition) and B5 (claims); both are correcting their analyses, and their corrected tables will replace the results shown here. Where the review qualifies a result, this report says so beside it.
:::

# Summary

**The question.** On the pooled Tier 1 and Tier 2 single-nucleus data, which metadata structures the data, and do the findings (cell populations, cell-type composition, differential expression, the published claims) hold when the data are split by a metadata flag such as sex? Every analysis uses donors as the unit, tests a flag directly with a flag-by-condition interaction, and compares each half with random subsets of the same size, so that a loss of power is not read as an effect.

**What the answer is so far.**

{{if:B1}}- **The donor is the largest structure in every team's embedding; sex barely structures any.** Donor (or library) explains {{v:s0.b1_donor_range}} of the within-class variance of the embeddings, depending on the team's integration; then nuclear depth, within-study batch, study and region. On the variance test, AD against control exceeds a within-study permutation null only with {{v:s0.b1_ad_sig_teams}}'s integration, and sex in {{v:s0.b1_n_sex_sig}} of {{v:s0.b1_n_sex_objects}} objects; the neighbour-mixing test is below its null in {{v:s0.b1_n_mixing_only}} further cases ({{v:s0.b1_mixing_only}}). PMI structures the embedding in {{v:s0.b1_pmi_flag_sig_pools}} only, through its median split in {{v:s0.b1_pmi_flag_sig}}; numeric PMI is {{v:s0.b1_pmi_numeric}}, and in ALL PMI is recorded for only {{v:s1.pmi_ALL_donors}} donors of {{v:s1.pmi_ALL_studies}}. Of the {{v:s0.b1_n_defined}} clusters that one metadata value defines, none is defined by {{v:s0.b1_group_covs_absent}}; every one is a donor, a study or a design variable, except {{v:s0.b1_n_group_cov_clusters}} defined by the PMI split: {{v:s0.b1_group_cov_clusters}}. That reflects that study, not PMI as a property of donors across studies (section 3).{{endif:B1}}
- **The composition finding: fewer GABAergic neurons and more microglia in AD, the microglia increase the weaker of the two.** With sorted material excluded and study as a covariate, the GABAergic share is lower in AD with all three teams' labels (log2 {{v:s5.full_gaba_all_range}} in ALL) and the microglial share higher ({{v:s5.full_micro_all_range}}); the GABAergic change passes BH q < 0.05 with {{v:s5.full_gaba_all_nsig}} of three labellings in ALL, microglia with {{v:s5.full_micro_all_nsig}}. The independent review confirms the computation; with its corrected intervals the microglia increase is not established under a random-effects meta-analysis, while the GABAergic decrease holds (section 5).
- **No flag meets B3's rule for changing that finding, but this is a statement about power, not an absence of effect.** The review finds that only an interaction large enough to reverse the effect could have been detected, and that a within-study interaction model makes the post-mortem interval cross the rule for microglia, on one study and fragilely. The sorted-material results are mostly an artefact of the log-ratio method and are not findings (section 5).
- **The published claims: whether they hold in each half cannot be answered with these claims.** {{v:s7.n_tested}} of {{v:s7.n_claims}} claims are testable; under the registry's rule {{v:s7.n_reproduced}} are reproduced in the full data, {{v:s7.n_nominal_only}} of them only at an uncorrected threshold. None of the {{v:s7.n_reproduced}} has a half with at least three donors of each group, and the interaction tests detect only very large differences (section 7).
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

**Metadata facts that affect every analysis** (B1, from the deposits and the barcodes):

- **GSE243292 is 10x v2 and male-only.** Its chemistry is stated nowhere; all its barcodes are in the 10x v2 whitelist. Its sex comes from chrY detection alone: the deposit has no XIST counts.
- **In GSE327289, condition coincides with sequencing batch for the tauopathies.** Every non-AD dementia donor was sequenced in one batch and every AD donor in another; controls are in both. AD against control is clean there; the non-AD dementia contrast is not.
- **The PMI and APOE flags are thin in the excGSE263468 pool**, as above.

**Assessability.** A half with fewer than three donors of a condition cannot test AD against control ({{fig:assessability}}, {{tab:assessability}}). On the deposited donors, the halves that cannot are, in excGSE263468: {{v:s1.not_assessable_excGSE263468}}; in ALL: {{v:s1.not_assessable_ALL}}. Leaving a study out always leaves enough donors, but the study alone cannot be tested for {{v:s1.not_assessable_study_ALL}}. Each analysis then applies its own filters (a minimum number of nuclei per donor, sorted libraries removed), so its own counts can be smaller; its section gives them.

{{insert:fig:assessability}}

{{insert:tab:assessability}}

**Which flags split along study lines** ({{fig:flag-study}}, {{tab:separability}}). A flag can be told apart from study only where it varies inside a study that holds both conditions. In excGSE263468, {{v:s1.not_separable_excGSE263468}} do not vary inside any such study: they are **not separable from study**, and every analysis reports them as such, never as an effect. Age and PMI vary inside one study only there ({{v:s1.one_study_only_excGSE263468}}). In ALL every flag varies inside at least one study, but {{v:s1.one_study_only_ALL}} do so inside one study only: any statement about them rests on that study's donors.

{{insert:fig:flag-study}}

{{insert:tab:separability}}

**Version of the flags.** B1's flag tables are live. This section reads the version of {{v:s1.b1_flags_time}} UTC (SHA-256 {{v:s1.b1_flags_sha}}). The results of B3 and B5 shown in this version were computed on an earlier version, in which GSE138852's pooled libraries had no sex; B1 has since assigned one to each, as each library is single-sex. Those libraries are therefore outside the sex halves of sections 5 and 7.

# 2. How each question was tested

**Rules shared by every analysis.** The donor is the unit of replication (in GSE138852, the pooled library); cells are never replicates. The primary contrast is AD against control. Whether a flag matters is tested directly, by a flag-by-condition interaction in one model of all donors, not by comparing significance in two halves. Each half is compared with many random subsets of the same numbers of donors, so that a half that finds less because it is smaller is not read as an effect. A flag that splits along study lines is "not separable"; a half with fewer than three donors of a condition is "not assessable". Details are in each analysis's `methods.md`.

- **Metadata structure (B1).** Share of each team's embedding variance explained by each covariate within cell class (cell-type-adjusted principal component regression, scIB definition), tested against a restricted permutation null that shuffles donors within study or libraries within donor; neighbour mixing on the teams' own graphs; clusters in which one metadata value makes up at least 90% of the nuclei.
- **Cell populations (B4).** Running; see section 4.
- **Composition (B3).** Per donor, each class's centred log-ratio; AD against control with study as a covariate (limma, robust empirical Bayes; propeller as a cross-check); the flag-by-condition interaction; each half against 1,000 random subsets matched on donors per study and condition. A flag "matters" for a class only if the interaction has BH q < 0.05 and a half departs from the full data beyond the matched subsets. Three teams' labels in turn.
- **Differential expression (B2).** Running; see section 6.
- **Published claims (B5).** Each of the registered claims tested within its own study on donor pseudobulk (edgeR quasi-likelihood; paired within donors for state-against-reference claims), in each half with at least three donors per group, against 200 matched random subsets, and with a flag-by-condition interaction; verdicts by the team's `ad-sc-claim-reproducer` rule.

{{insert:tab:analyses}}

# 3. Which metadata shapes the pooled data? (B1)

{{insert:frag:s3_body}}

# 4. Do the cell populations hold? (B4)

{{insert:frag:s4_body}}

# 5. Does cell-type composition hold? (B3)

::: {.caveat}
**Under correction.** An independent statistical review (`analyses/review/B3_composition_review.md`) found B3's primary computation correct and two of its conclusions not supported as written: the sorted-material results, and the headline that no flag matters. B3 is correcting them; this section reads the tables B3 first handed back, which it has since moved to `analyses/metadata_sensitivity_composition/superseded/`, and its corrected tables will replace them. Until then this section gives the primary finding as a finding, and the sorted-material results and the null verdicts only with the reviewer's caveats beside them. **Not blind:** the labels are the three teams' own.
:::

**The finding being tested** ({{fig:comp-full}}). With sorted material excluded ({{v:s5.units_all}} units in ALL; {{v:s5.units_exc}} in excGSE263468) and study as a covariate, AD donors have a lower share of GABAergic interneurons and a higher share of microglia than control donors, with all three teams' labels. The effect is the change in the class's log-ratio to the geometric mean of the ten classes:

- **GABAergic** (ALL): custom {{v:s5.full_gaba_all_custom}}, fable5.1 {{v:s5.full_gaba_all_fable5.1}}, ClawBio {{v:s5.full_gaba_all_ClawBio}}; BH q < 0.05 with {{v:s5.full_gaba_all_sig}}. In excGSE263468 the effect is {{v:s5.full_gaba_exc_range}}, with q < 0.05 for {{v:s5.full_gaba_exc_sig}} only.
- **Microglia** (ALL): custom {{v:s5.full_micro_all_custom}}, fable5.1 {{v:s5.full_micro_all_fable5.1}}, ClawBio {{v:s5.full_micro_all_ClawBio}}; q < 0.05 with {{v:s5.full_micro_all_sig}}. In excGSE263468, {{v:s5.full_micro_exc_range}}, with q < 0.05 for {{v:s5.full_micro_exc_sig}} only.
- **The microglia increase is the weaker of the two.** The review found B3's bootstrap intervals too narrow, and with intervals suited to four or five studies (Hartung–Knapp–Sidik–Jonkman) the random-effects meta-analysis no longer establishes the microglia increase in any labelling; the GABAergic decrease holds. No other class changes with q < 0.05 in either pool.

{{insert:fig:comp-full}}

**Does any flag change it?** ({{fig:comp-verdicts}}, {{tab:comp-headline}}). B3's rule: a flag matters for a class only if the flag-by-condition interaction has BH q < 0.05 across the ten classes **and** a half departs from the full data more than 1,000 random subsets matched on donors per study and condition. B3 says it wrote the rule down after seeing the full-data effects and before reading any interaction or calibration result; the review found that B3's scratch files do not show this order, so pre-specification cannot be confirmed. Under that rule, {{v:s5.n_matters}} of the {{v:s5.n_flag_class_cells}} flag-by-class cells "matter", in either pool, with any team's labels, and the three labellings give the same verdict in every cell ({{v:s5.n_verdict_disagreements}} disagreements). In excGSE263468, {{v:s5.flags_ns_exc}} are not separable from study and {{v:s5.flags_na_exc}} are not assessable; only {{v:s5.flags_tested_exc}} can be tested. In ALL, {{v:s5.flags_na_all}} are not assessable.

{{insert:fig:comp-verdicts}}

{{insert:tab:comp-headline}}

**One criterion only** ({{tab:comp-one-criterion}}). Several flags and classes meet one criterion of the rule and not the other; they are listed, not promoted. With all three labellings (which share donors, so this is not independent replication): in excGSE263468, {{v:s5.partial3_exc}}; in ALL, {{v:s5.partial3_all}}. Across all labellings, {{v:s5.n_partial_any_exc}} such flag-class cells in excGSE263468 and {{v:s5.n_partial_any_all}} in ALL; {{v:s5.n_partial_interaction_only}} meet the interaction criterion alone. Over all assessable, separable tests, calibration p < 0.05 occurred in {{v:s5.global_pcal_range}} of tests per labelling and pool, against 5% if nothing mattered.

{{insert:tab:comp-one-criterion}}

::: {.caveat}
**What the null verdicts can and cannot say (the review's findings 2 to 4).**

- **Power.** The review computed the smallest interaction the design could detect: for the classes that carry the finding, only an interaction large enough to reverse the AD effect. "No detectable effect" here means that no flag reverses the effect, not that no flag modifies it.
- **The interaction is not a within-study test.** B3's model has one AD effect common to all studies, so the interaction also absorbs differences in the AD effect between studies. Refitted within study, nothing changes for sex, APOE4, chemistry, region or sort, but the PMI interaction in ALL crosses B3's rule for microglia with all three labellings (and for oligodendrocytes with custom labels). That signal comes entirely from GSE263468, where high- and low-PMI controls also differ in chemistry; it does not survive a correction across all flags and classes, nor leaving single donors out. The review's reading, adopted here: an unresolved, chemistry-confounded candidate, neither "matters" nor "no detectable effect".
- **Calibration for library-level flags is not valid.** For chemistry, region and sort the halves are parts of donors while the random subsets are whole donors, so the calibration criterion fires by construction. Its hits for those flags in {{fig:comp-calibration}} and {{tab:comp-one-criterion}} are not evidence.
- **Multiplicity** was corrected only across the ten classes of each flag.
:::

{{insert:fig:comp-halves-exc}}

{{insert:fig:comp-halves-all}}

{{insert:fig:comp-calibration}}

**What including sorted material does: not a finding** ({{fig:comp-sort}}). B3 reported that adding sorted material moves the microglia effect by {{v:s5.sort_shift_exc_micro}} log2 in excGSE263468 (sorted material there is {{v:s5.sorted_studies_exc}} alone) and the GABAergic effect by {{v:s5.sort_shift_exc_gaba}}, and that in ALL it flips the sign of the OPC effect ({{v:s5.sort_shift_all_opc}}). The review found these to be mostly artefacts or misattributed:

- GSE327289's vascular-selected nuclei contain essentially none of five of the ten classes (glutamatergic, GABAergic, oligodendrocyte, OPC, ependymal). For an absent class the log-ratio "effect" is minus the change in the geometric mean, whatever the class, so the shifts for those classes carry no information about them.
- For microglia, which the fraction does contain, the shift overstates what the study contributes; what remains is a property of one gated fraction of one study, not separable from that study.
- In ALL, the OPC sign flip comes from a few control donors with only NeuN+ libraries and from GSE327289, not from comparing a donor's NeuN+ and all-nuclei material. Compared within donor and region, the NeuN+ fraction does not change the AD effect of any class.

{{insert:fig:comp-sort}}

**Whose labels** ({{tab:comp-labelling}}). On the same donors the ten effects correlate at r = {{v:s5.lab_r_range_primary}} between labellings with sorted material excluded ({{v:s5.lab_r_range_all}} including it); the largest difference is {{v:s5.lab_maxdiff_primary}} log2. In excGSE263468 the custom labels give GABAergic and microglia effects {{v:s5.custom_stronger_exc}} log2 stronger than the other two ({{v:s5.custom_stronger_exc_ci_excl0}} of B3's intervals exclude 0), which is why only the custom labels reach q < 0.05 there: a difference in significance that is partly, not wholly, a difference in effect. With the review's wider intervals, fewer of the between-labelling differences exclude 0 than B3's table shows. The rare classes (T cells, ependymal, the vascular classes) are measured mostly as sequencing depth (review finding 5): ClawBio has no ependymal label at all, so its ependymal "effects" are an identity, not a measurement.

{{insert:tab:comp-labelling}}

**Units and power** ({{tab:comp-units}}). Studies with few control units: {{v:s5.few_control_units}}. Power to detect an interaction is low everywhere outside GSE263468.

{{insert:tab:comp-units}}

**Other caveats specific to B3.**

- **Classes merged** for comparability across teams: pericytes, smooth muscle cells and fibroblasts as "mural/fibroblast"; perivascular macrophages with microglia; NK cells with T cells.
- **propeller** was re-implemented from its source, not run from its package; the review ran the package's own functions and found identical results.
- **Sex** is inferred from expression for two studies (B1's table, as B3 used it); B1 has since also assigned a sex to GSE138852's pooled libraries (section 1).
- **Condition** mixes pathological and clinical criteria across studies (section 1).
- **GSE303823 is prefrontal cortex**, not striatal tissue as B3's report says (review finding 5).
- **Units in B3's tables.** B3's `effects.tsv` gives the effects in natural-log units without saying so (ratio to `verdicts.tsv` {{v:s5.effects_tsv_unit_ratio}}); this report uses the log2 values of `verdicts.tsv`, as B3's report does.
- **A rounding in B3's report:** "shrinks the GABAergic effect by two-thirds or more" is {{v:s5.sort_gaba_reduction_exc}} in the tables ({{v:s5.sort_gaba_reduction_min_team}} is the lowest); moot after the review's finding on sorted material.

# 6. Does cell-type differential expression hold? (B2)

{{insert:frag:s6_body}}

# 7. Do the published claims hold? (B5)

::: {.caveat}
**The main limitation first.** Whether the published claims hold in each half of a flag **cannot be answered with these claims.** None of the {{v:s7.n_reproduced}} claims reproduced in the full data has a half with at least three donors of each group: in the two studies they come from, a sex split leaves {{v:s7.sex_split_GSE303823}} case/control donors (GSE303823) and {{v:s7.sex_split_GSE287652}} (GSE287652), and no other flag varies inside those studies. The interaction tests that could be run detect only very large differences (review). B5 is correcting its analysis after an independent review (`analyses/review/B5_claims_review.md`); this section reads the tables B5 first handed back, which it has since moved to `analyses/metadata_sensitivity_claims/superseded/v1_2026-11-13T1323/`, and its corrected tables will replace them. **Not blind:** the authors' own labels and claims are used throughout, by design.
:::

**The claims in the full data** ({{fig:claims-grid}}, {{tab:claims-summary}}). Of the {{v:s7.n_claims}} registered claims from the six studies of the excGSE263468 pool, {{v:s7.n_tested}} are testable ({{v:s7.n_tested_authors}} on the authors' own labels, {{v:s7.n_adapted}} Farrell 2025 claims in adapted form) and {{v:s7.n_untestable}} are not ({{tab:claims-untestable}}). **Under the registry's rule**, {{v:s7.n_reproduced}} are reproduced in the full data, all from {{v:s7.reproduced_studies}}; {{v:s7.n_direction_only}} point in the paper's direction but miss its threshold; {{v:s7.n_not_reproduced}} go the other way and {{v:s7.n_contradicted}} are contradicted. {{v:s7.n_nominal_only}} of the {{v:s7.n_reproduced}} pass only the registry's uncorrected threshold, with BH FDR {{v:s7.nominal_only_fdr_range}} ({{v:s7.nominal_only_list}}); {{v:s7.n_reproduced_corrected}} survive correction. The hand-back said five; the tables give {{v:s7.n_nominal_only}}, because Rodriguez-Rodriguez's RELN claim also passes at an uncorrected threshold only.

::: {.callout}
**How much "reproduced" depends on the test** (review of B5). The count is the registry's rule, applied with one donor-level method for all claims. Under a claim-level rule (the claim gene's one-sided p, corrected across the tested claims) the review counts many more claims as passing, and the Rodriguez-Rodriguez paper's own method reproduces all of its claims. Estrella 2026's claims are confounded with a batch: most of its controls carry a summed second library from another sub-study, and no AD donor does. B5 keeps the registry rule as primary and is adding the reviewer's rule, labelled post hoc.
:::

{{insert:fig:claims-grid}}

{{insert:tab:claims-summary}}

**What the halves can say** ({{fig:claims-summary}}). Halves with at least three donors of each group exist only for {{v:s7.assessable_studies}}: {{v:s7.n_assessable_halves}} claim-halves of {{v:s7.n_assessable_claims}} claims, none of them reproduced in the full data. In {{v:s7.n_assessable_direction_held}} of those {{v:s7.n_assessable_halves}} the claimed direction held. Matched random subsets of a half's size reproduce these claims in {{v:s7.random_share_range}} of draws, so no half was expected to reproduce them; no half did worse than its matched subsets (smallest p(weaker) {{v:s7.min_p_weaker}}). **Chemistry, region and sort never vary within a study**, so they cannot split any claim ({{v:s7.n_crs_split}} splits). Of {{v:s7.n_int_estimable}} estimable interaction tests, {{v:s7.n_int_nominal}} have uncorrected p < 0.05 (about {{v:s7.int_expected}} expected by chance), all {{v:s7.n_int_nominal_weak}} with fewer than three donors in a cell, and {{v:s7.n_int_bh}} survive correction (smallest BH {{v:s7.int_min_bh}}). This is not evidence that no claim depends on a flag: these tests could detect only very large differences.

{{insert:fig:claims-summary}}

{{insert:tab:claims-untestable}}

**Reported separately, outside every count.** A post hoc rerun of the {{v:s7.expl_n}} Nguyen 2020 claims with a lower nucleus floor ({{v:s7.expl_floor_note}} per state per donor), decided after seeing the per-donor counts, reproduces {{v:s7.expl_reproduced}} of them ({{v:s7.expl_reproduced_list}}); two of those genes were used by the authors to define the state, so they are partly circular. The three adapted Farrell claims are inside the counts above but rest on labels that are not the authors' (the authors' clusters named by our Azimuth labels).

**Other caveats specific to B5.** Sex is inferred from expression for {{v:s7.n_sex_inferred_studies}} studies ({{v:s7.sex_inferred_studies}}). One method for all claims means no covariates (Chia's paper adjusted for sex) and pseudobulk instead of cell-level tests for Nguyen, Grubman and Estrella; B5's `methods.md` lists where it differs from each paper.

{{insert:tab:claims-headline}}

# 8. Synthesis (provisional)

With three of five analyses in, the flag-by-finding matrix ({{fig:summary-matrix}}, {{tab:summary-matrix}}) reads as follows.

- **Which metadata matters.** For the embedding, donor and library dominate; region and chemistry structure nuclei of the same donor inside GSE263468; on the variance test sex, APOE and age structure no embedding, while the neighbour-mixing test is below its null in {{v:s0.b1_n_mixing_only}} cases ({{v:s0.b1_mixing_only}}); PMI does so in {{v:s0.b1_pmi_flag_sig_pools}} only, on few donors. For composition, no flag meets B3's rule, at a power that detects only a reversal, and the PMI interaction is an unresolved candidate (section 5). For the published claims the question cannot be answered.
- **What is robust so far.** The lower GABAergic share in AD holds with every team's labels, in both pools and under the reviewer's corrected intervals. The higher microglial share has the same direction everywhere but is weaker. No metadata-defined cluster carries AD, sex, APOE or age.
- **Where the teams' pipelines disagree.** Integration strength decides how much donor and disease structure remains in an embedding (section 3); label choice moves composition effects by up to {{v:s5.lab_maxdiff_primary}} log2 but not the verdicts (section 5).
- **What cannot be said yet.** Whether the cell populations themselves (B4) and differential expression (B2) hold; both are running.

# 9. Limitations

- **Not blind, and after quality control.** See the summary. A composition difference that a team's annotation created would pass through every analysis unchanged.
- **Power.** Most studies have few donors of a condition, and most flags vary inside one study at most. Null verdicts are statements about large effects only.
- **Confounding with study.** Chemistry, region and sort are not separable from study in excGSE263468, and are separable in ALL only through GSE263468, where region, chemistry and age are themselves entangled with condition (review of B3, finding 6).
- **The condition definition** mixes pathological and clinical criteria across studies, and "control" includes low-pathology donors without a control diagnosis.
- **Provisional results.** B3 and B5 are correcting their analyses after the independent review; B2 and B4 have not handed back. The review's findings are summarised beside each result they qualify; the reviews themselves are `analyses/review/B3_composition_review.md` and `analyses/review/B5_claims_review.md`.
- **What the design cannot see.** Anything below the broad cell classes for composition; any effect the teams' quality control removed; anything in the ClawBio ALL object, which did not exist.

# Appendix

## A. Build and provenance

This report was built on {{v:build.date_utc}} UTC by `analyses/report/scripts/build_report.sh`, from the analyses' tables at the versions identified by checksum in the table below. Track B's repository was at commit {{v:build.trackb_commit}} on branch `{{v:build.trackb_branch}}` ({{v:build.trackb_commit_time}}); the report folder may hold changes not yet pushed there. Every number in the text, figures and tables is produced by a script from those tables; none is typed by hand. The log of Track B is `docs/log-track-b.md`, and each analysis keeps an `actions_reasons_log.txt` of every step and job.

{{insert:tab:software}}

{{insert:tab:sources}}

{{insert:tab:comp-full-table}}
