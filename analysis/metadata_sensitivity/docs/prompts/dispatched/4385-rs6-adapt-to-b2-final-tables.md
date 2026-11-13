---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4385
dispatched: 2026-11-13T15:15Z
agent: general
description: RS6: adapt to B2 final tables
background: True
follow_up_to: ses_e2adcd6e1ffez5oyU5N0BlXd5E
---
B2 has handed back its final version 2, with every job finished. Read `analyses/metadata_sensitivity_de/report.md` (§6 is its reply to the review) and `methods.md` §6b. Its final tables for both pools are in local `tables/`; the column changes are listed in `tables/README.md`. Adapt `s6_de.py` to them; the script follows the tables, not the reverse.

**Renamed columns:**
- `r_A`/`r_B` → `r_full_A`/`r_full_B`
- `p_A`/`p_B` → `p_size_*` and `p_study_*`
- `int_perm_q95` → `int_null_q95`
- `int_p_nsig` → `int_p`
- `r_AB_perm_q05` → `r_AB_null_q05`

`null_used` is gone.

**New columns:** `p_r_AB`, `int_null_mean`, `int_null_p_ge1`, `sam_fdr`, `null_false_matters`, `int_method`, `reason`, `study_share_of_counts`, `other_studies_nsig`. `full_de_<pool>.tsv` gains `largest_study` and `largest_study_share`.

**What the section should now say**, checked against the tables:

1. **New rules.** Replication is half against half, tested against relabelled halves; subset-against-full-data agreement is now descriptive only. Study rows are decided by the interaction against pseudo-studies; that null was added after the first results, so label it post hoc, and where it can't be drawn the row is "not assessable". Each interaction count carries the null mean, the 95th percentile and a SAM-style FDR. The expected number of chance "matters" calls is stated for each pool.
2. **Microglia.** GSE327289 is out of the microglia class: its perivascular macrophages are analysed separately, with 6 AD genes. No microglia study row matters.
3. **GABAergic without GSE263468:** not assessable.
4. **Chemistry in ALL:** not separable, a technical confound (Drop-seq vs 10x v2). **Region in ALL** is also not separable now: in the paired controls the frontal units hold 28–44% less Drop-seq material. Sort is balanced.
5. **Endothelial, pericyte and fibroblast cells without GSE327289:** not assessable. Their AD findings are mostly GSE327289's.
6. **OPC without GSE138852:** "matters" under the new rule, but one such call per pool against about 1.5 expected by chance. Present it as chance level, as B2 does.
7. **Sex, APOE ε4, age, PMI and sort** don't detectably change the AD findings where testable. No two-level flag matters anywhere; about 0.2 and 0.5 such calls are expected by chance.

Drop the interim box and the review-override marks wherever B2's own verdicts now say the same thing. Keep a review box saying B2 version 2 addresses the review; a follow-up check is under way. Then tell BR to remove the `superseded/v1_interim_1450/tables` pin and set B2 to included, not interim. Hand back when `assemble.py` fills cleanly, listing the summary verdicts that changed.
