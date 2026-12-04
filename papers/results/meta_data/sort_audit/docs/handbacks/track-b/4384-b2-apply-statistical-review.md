---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4384
received: 2026-11-13T15:15Z
agent_session: ses_e2b4246c5ffeY6MLMLYv9urbTk
state: completed
description: B2: apply statistical review
---
<subagent sessionID="ses_e2b4246c5ffeY6MLMLYv9urbTk" state="completed" description="B2: apply statistical review">
**The review's corrections are applied and every job has finished.** `report.md` is now version 2 and final, and `methods.md` (new section 6b), `tables/` with its `README.md`, and the actions log are updated. Version 1 is kept under `superseded/v1_interim_1450/`. Nothing is left running on NEMO.

## What changed in the conclusions

| Version 1 (14:50 interim) | Version 2 (final) |
|---|---|
| Microglia without GSE327289: **matters** (11 / 25 genes) | GSE327289's "microglia" are perivascular macrophages (PVM), so I took GSE327289 out of the microglia class and analysed its macrophages separately. **No microglia study row matters now.** Microglia genes: 194 (excGSE263468) and 170 (ALL) without GSE327289. The macrophages' own AD result is 6 genes (C3, LMO2, ABCC4, NAV3, RASGEF1C down; LYVE1 up). |
| Inhibitory neurons without GSE263468 (ALL): **matters (provisional)** | **Not assessable**: no reference distribution can be built for a study that large. |
| Chemistry × AD (174 GABAergic, 518 glutamatergic genes) | **Not separable: a technical confound.** It is Drop-seq against 10x v2 in 5 AD and 3 control donors, with region and depth confounded too. The pending glutamatergic result reads the same way. |
| Region in ALL: "does not matter detectably" | **Not separable**, from my own check after the review: in the paired controls the frontal units hold 28–44% less Drop-seq material than the other-region units, against 0–2% in AD donors. Sort is balanced. |
| Endothelial cells, pericytes, fibroblasts without GSE327289: "lost precision, not a different effect" | **Not assessable.** Their AD findings are mostly GSE327289's (it holds 62–78% of their counts, and has 7 controls); the report now says so. |
| OPCs without GSE138852: one criterion met | **Matters** under the new study rule (5 genes in excGSE263468, 2 in ALL; P = 0.04 and 0.03). That is one such call per pool against about 1.5 expected by chance, so the report calls it chance level, not a finding. |

**Unchanged:** sex, APOE ε4, age, PMI and sort do not detectably change the AD findings in any class where they can be tested, in either pool. No two-level flag "matters" anywhere; chance would give about 0.2 such calls in excGSE263468 and 0.5 in ALL.

## Rule changes (`methods.md` 6b)

- **Replication check:** a flag's two halves are now compared with each other, against relabelled halves. The old check (subset against the full data) mostly measured how much of the data a subset holds, so it is shown for description only.
- **Study rows:** decided only by the study × AD interaction against random pseudo-studies of the same size. That null was added after the first results, so its P values are labelled post hoc. Where it can't be drawn, the row is "not assessable".
- **Interaction counts:** each now carries the null's mean, its 95th percentile, and a SAM-style false-discovery estimate (null mean ÷ observed).
- **Expected chance calls:** each pool's expected number of false "matters" verdicts is now stated.

## Reply to the review (section 6 of the report)

I agree with all seven findings. Where I went further or differed:
- I also marked region in ALL not separable (above).
- For microglia I removed GSE327289 rather than splitting the class by marker genes, because a marker split would relabel cells on the genes being tested.
- One P < 0.05 per study row gives about 1.5 chance calls per pool, and with 100 draws no correction across study rows is possible.

**Not done:**
- 1,000 permutations (100 were run; ALL chemistry has only 56 distinct relabellings anyway).
- A robust gene-level model.
- Freedman–Lane permutation of residuals.
- A minimum detectable interaction per row.

So "does not matter detectably" means no large effect detectable with 3–15 donors per cell, not that there is no effect.

## B1's metadata facts

- **Condition field names:** I take condition only from B1's `donor_flags.tsv`, never from an object's own field, so nothing changed.
- **GSE327289's AD donors share one batch:** I restricted GSE327289 to that shared batch by dropping the 5 control libraries from the other batch; no donor is lost. This changed results: endothelial genes 624 → 201, microglia 398 → 297, pericyte 53 → 11, fibroblast 6 → 0, T cell 9 → 21 (`tables/batch_restriction_effect.tsv`).

## For the report script

The final merged `verdicts_`, `interactions_`, `full_de_`, `subsets_` and `crosstabs_<pool>.tsv` for both pools are in local `tables/`. **Column names changed in `verdicts_<pool>.tsv`:**
- `r_A`/`r_B` → `r_full_A`/`r_full_B`
- `p_A`/`p_B` → `p_size_*` and `p_study_*`
- `int_perm_q95` → `int_null_q95`, `int_p_nsig` → `int_p`, `r_AB_perm_q05` → `r_AB_null_q05`
- `null_used` removed
- new: `p_r_AB`, `int_null_mean`, `int_null_p_ge1`, `sam_fdr`, `null_false_matters`, `int_method`, `paired_donors`, `reason`, `study_share_of_counts`, `other_studies_nsig`, `int_null`
- `full_de_<pool>.tsv` gains `largest_study` and `largest_study_share`

`tables/README.md` lists all of these. `PSEUDOBULK_README.md` now tells B5 that GSE327289's microglia-class pseudobulk is perivascular macrophages.
</subagent>
