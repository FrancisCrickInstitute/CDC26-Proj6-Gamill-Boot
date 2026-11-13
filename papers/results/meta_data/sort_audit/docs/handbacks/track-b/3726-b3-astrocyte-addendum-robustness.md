---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3726
received: 2026-11-13T14:18Z
agent_session: ses_e2b4218cbffeJYv2Gd7gMxGD2i
state: completed
description: B3: astrocyte addendum robustness
---
<subagent sessionID="ses_e2b4218cbffeJYv2Gd7gMxGD2i" state="completed" description="B3: astrocyte addendum robustness">
All three of the reviewer's points are now in `report.md` and `methods.md`, and the astrocyte re-test is folded in. The local and NEMO copies match, and no jobs are left running.

**Astrocyte re-test** (Addendum A.2, run earlier on local data):

| Check | custom | fable5.1 |
|---|---|---|
| All donors | +29 percentage points, p = 0.003 | +15 percentage points, p = 0.004 |
| Leave one study out | p ≤ 0.039 | p ≤ 0.044 |
| Oligodendrocyte share as covariate (white-matter proxy) | +18.6, p = 0.035 | +10.8, p = 0.021 |
| Three whole-donor AD donors left out | +19.8, p = 0.025 | +15.5, p = 0.005 |
| Both of the last two | **+10.9, p = 0.15** | +11.7, p = 0.016 |

For custom, the count model (quasi-binomial) is not significant in three of the four leave-one-study-out fits. Status: a candidate, not a finding.

**Wording changes**

1. **The astrocyte test** (summary, Addendum A, section 5, hand-back, methods). "Confirmation" is gone everywhere. It now reads:
   > a donor-level re-estimate of a signal selected in these data. Its p-values are not confirmatory: the hypothesis was chosen after B1 saw the signal, on clusters drawn from the same nuclei by pipelines that could see condition.

   It shows the signal holds when each donor counts once and does not rest on any single donor. With custom's clusters, three whole-donor AD donors carry about a third of it. The two teams' versions are the same donors (r = 0.55), not independent evidence.
2. **The GSE138852 result** (summary, section 1d, hand-back). "Neither survives a check" is replaced. The PMI result fails leaving out one control donor (q 0.62). The GSE138852 glutamatergic result survives leaving out any one donor (largest q 0.09); I set it aside because it holds with one labelling only (fable5.1 q 0.41, ClawBio q 0.26) and rests on 2–8 nuclei per library.
3. **Minimum count** (new section 1e, labelled post hoc). A class is used in a study only if its median count per unit there is at least 20.
   - It removes only GSE138852's glutamatergic class (custom and fable5.1 labels), so that result is now excluded by rule, not judgement.
   - No other verdict changes, and the GABAergic and microglia effects are identical.
   - The glutamatergic decrease in excGSE263468 strengthens (custom −0.79, q 0.018; fable5.1 −0.65, q 0.044). It comes from a post hoc rule, so it is reported but not adopted as a finding.

**A rule I tried first and rejected.** Dropping each individual unit × class cell below 20 selects on the outcome. It masked a few low-microglia Drop-seq control units with high PMI in GSE263468, and that produced a spurious "matters" for PMI in the seven-study pool. Its tables are kept in `superseded/tables_min20_perunit_rejected/` with the reason, and are not used.

**Also folded in from the follow-up.** GSE327289's microglia-to-astrocyte effect is now described as pointing the other way with a size that depends on whose labels are used. The claim about the continuous age and PMI tests is qualified: they are informative mainly through GSE263468.

**Conclusions unchanged.** The main finding holds within these donors but is not established across studies. No flag robustly changes it, at a power that detects only large modifications. The astrocyte result remains a candidate.

Files are in `analyses/metadata_sensitivity_composition/`:
- report.md
- methods.md
- actions_reasons_log.txt
- scripts/17_mincount_compare.py
- tables/md_mincount_studymin20.md
- tables/mincount_comparison_studymin20.tsv
</subagent>
