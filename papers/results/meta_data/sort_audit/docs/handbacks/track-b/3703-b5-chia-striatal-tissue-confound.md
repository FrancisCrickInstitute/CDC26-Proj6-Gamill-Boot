---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3703
received: 2026-11-13T14:13Z
agent_session: ses_e2b373f7cffecM5ZPvEq0IbbAi
state: completed
description: B5: Chia striatal tissue confound
---
<subagent sessionID="ses_e2b373f7cffecM5ZPvEq0IbbAi" state="completed" description="B5: Chia striatal tissue confound">
I've added S6 for the Chia DLB/PDD claims, and `report.md` and the side-by-side table are updated (version 3). The primary count is unchanged at 10 reproduced of 45 tested, with C03–C06 now qualified. S6 shows that C05 holds, C06 holds in one variant only, and C04 holds only without the tissue adjustment.

**What I ran** (one NEMO job, finished): each donor's striatal fraction comes from B3's table. It is 0 in every AD and control donor, so C01 and C02 are unaffected. Both variants use the same test as the primary, are scored under both rules, and are labelled as chosen after the results were seen.

| Claim | Primary | S6a: striatal fraction as covariate | S6b: DLB/PDD donors under 20% striatal only |
|---|---|---|---|
| C03 MSR1, DLB microglia | +1.72, P 0.087, direction only | +2.15, P 0.087, direction only | untestable (only DLB_4 and DLB_6 are under 20%) |
| C04 HSPA1A, DLB oligodendrocytes | +2.95, P 0.0035, **reproduced** | +1.96, P 0.051, direction only | untestable (same 2 DLB donors) |
| C05 MSR1, PDD microglia | +1.76, P 0.0064, **reproduced** | +2.23, P 0.002, **reproduced** | +2.00, P 0.008, **reproduced** |
| C06 HSPA1A, PDD oligodendrocytes | +2.90, P 0.017, **reproduced** | +1.85, P 0.11, direction only | +2.22, P 0.023, **reproduced** |

**What changes in the conclusions**
- **The reviewer's reading holds.** MSR1 is not explained by striatal tissue: its effect gets larger with the covariate. HSPA1A keeps its direction, but its fold change drops by about 1 log2 with the covariate, so C04 and C06 are probably inflated by tissue composition.
- **Counts side by side** (reproduced under the registry rule / under the claim-level rule):

| Analysis | Registry rule | Claim-level rule |
|---|---|---|
| Primary | 10 of 45 | 40 |
| S6a | 8 of 45 | 39 |
| S6b | 9 of 43 tested | 38 |

  The earlier rows (S2–S5) are unchanged.
- **How C04–C06 are reported.** They stay counted under the registry rule, as you asked, with "qualified: striatal tissue in DLB/PDD donors, S6" beside them in the lead and full tables. The report says plainly that C04 is reproduced only without the tissue adjustment.
- **The flag conclusion is unchanged.** These are still claims whose sex halves have too few donors to assess.

**Other updates**
- The claim mapping now records, for C03–C06, that these donors are recorded as prefrontal cortex but their nuclear composition doesn't match.
- I added two items to the reply section: accepting the tissue point, and agreeing that the model's own standard error would be better for the detectable-difference figures. I didn't redo those in this pass; the conclusion doesn't depend on them.
- `methods.md` has a new section 9 for S6, and each step is in the log.
- Version 2 is kept in `superseded/v2_2026-11-13T1405/`. On NEMO it was copied there, nothing removed, and the updated mapping sits beside the old one as `inputs/v2/claim_mapping_v3_notes.tsv`.

Files are in `analyses/metadata_sensitivity_claims/` (NEMO: `results/sort_audit/analyses/metadata_sensitivity_claims/`, tables in `tables/local_copies/`):
- `report.md`
- `methods.md`
- `tables/sensitivity_chia_striatal_v3.tsv`
- `tables/counts_side_by_side_v2.tsv`
- `actions_reasons_log.txt`
</subagent>
