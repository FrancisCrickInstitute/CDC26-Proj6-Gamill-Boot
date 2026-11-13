---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2658
dispatched: 2026-11-13T13:34Z
agent: general
description: B2/B4 notes from B1 findings
background: True
follow_up_to: ses_e2b4246c5ffeY6MLMLYv9urbTk
---
B1 has finished and found four things about the metadata that bear on your analysis. Check each against what you have done and correct if needed; carry on otherwise.

1. **The condition field in the custom team's objects is `ad_path_stage`, not `ad_pathology_stage`.** `ad_pathology_stage` is the fable5.1 team's field, with different values. The shared context file named the wrong one. If you took the condition from a pooled object rather than from B1's `donor_flags.tsv`, check which field and values you used. B1's flags use the right one.
2. **In GSE327289, 21 tauopathy donors that the field marks Low or Intermediate are non-AD dementia, not controls**, and condition coincides with sequencing batch there (all tauopathy donors in one batch, all AD donors in the other, controls in both). AD against control is clean; anything involving the tauopathies is confounded with batch.
3. **GSE243292 is 10x v2** (all its barcodes are in the v2 whitelist; stated nowhere), so for the `chemistry` flag it belongs with "other", not 10x v3. And it is male-only, called from chrY alone because its deposit has no XIST counts.
4. **Thin flags in the excGSE263468 pool**: PMI exists only for GSE284141's 16 donors; APOE ε4 carriers have no controls; the PMI-above-median group has one.

B1's updated tables (additions only, 13:19 UTC) and its `README.md` are in `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/metadata_structure/tables/`. In your report, say which of these you checked and whether any changed a result.
