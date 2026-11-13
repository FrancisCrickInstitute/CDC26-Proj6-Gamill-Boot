---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2575
dispatched: 2026-11-13T13:16Z
agent: general
description: BR: bring in B3 composition
background: True
follow_up_to: ses_e2af83c6effeUa4WnCvTOCILUX
---
The first analysis has finished: **B3, the sensitivity of cell-type composition**, in `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_sensitivity_composition/` (`report.md`, `methods.md`, `actions_reasons_log.txt`, `tables/verdicts.tsv`, `tables/sort_contrast.tsv`, `tables/labelling_comparison.tsv`, `figures/`; more tables on NEMO in `results/sort_audit/analyses/metadata_sensitivity_composition/`). When you have finished the skeleton work you are on, bring it into the report as your brief describes: its section, its figures and tables made by your scripts from its tables, the summary and synthesis updated as far as one analysis allows, both renders rebuilt.

Points from its author's hand-back that the section must carry, each to be checked against the tables before you use it:

- Its verdict rule: a flag "matters" only if both the flag-by-condition interaction has q < 0.05 and a half departs from the full data more than matched random subsets (1,000, matched on donors per study and condition). The author wrote the rule down after seeing the full-data effects but before reading any interaction or calibration result. Say so.
- No flag meets the rule, in either pool, for any class, with any team's labels. Several flags meet one criterion only; list them as such.
- The largest effect comes from including sorted material. In the excGSE263468 pool that means GSE327289 alone, so sorting cannot be separated from that study.
- Power is low outside GSE263468 (some studies have 2 to 4 control donors): "does not matter detectably" is not "does not matter".
- The three teams' labels give the same verdicts and closely correlated effects, but one team's effects are stronger in the excGSE263468 pool, which is why only that team reaches q < 0.05 there.
- Departures from the brief: classes merged (vascular; perivascular macrophages with microglia; NK with T cells), propeller re-implemented and not checked against its package, sex inferred from expression for two studies, the condition definition mixes pathological and clinical criteria across studies.

An independent statistical review of B3 has started; its findings will reach you separately and go into the limitations section.
