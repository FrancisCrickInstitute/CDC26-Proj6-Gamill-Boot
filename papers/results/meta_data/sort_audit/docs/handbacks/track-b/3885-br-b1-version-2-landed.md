---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3885
received: 2026-11-13T14:25Z
agent_session: ses_e2af83c6effeUa4WnCvTOCILUX
state: completed
description: BR: B1 version 2 landed
---
<subagent sessionID="ses_e2af83c6effeUa4WnCvTOCILUX" state="completed" description="BR: B1 version 2 landed">
B1 version 2 is in, and the report rebuilt cleanly with RS3's latest section 3. I rendered once rather than waiting, because I couldn't tell whether B2 or B4 is close. If either lands soon I'll take it in the next render.

- **Files:** `analyses/report/report.html` (3.5 MB) and `report.pdf` (54 pages).
- **Checks:** all passed. The HTML opens alone with the network blocked and every figure loads. The PDF has every caption, page numbers and the contents page. Every plotted value matches its source table.

**What changed in the summary.** The B1 bullet now reads its numbers straight from B1's version-2 tables, not from RS3's values. Your points checked out against them:
- **AD against control:** with the design held fixed it exceeds its null only in ALL custom (p 0.007, q 0.019). Age is beyond its null there too (p 0.035), so disease and age cannot be separated.
- **Sex:** it explains no variance beyond the null in any object. Only one of the two neighbour statistics flags it, in ALL custom (mixing p 0.002, enrichment p 0.14), so it is reported as unresolved.
- **Metadata-defined clusters:** none of the 48 is defined by condition, sex, APOE or age, and the report says this is what chance gives (0.0 to 0.4 such clusters per object and covariate).
- **Lamp5:** +3.9 percentage points of AD donors' inhibitory neurons (p 0.0006), positive in 5 of 5 studies, and leaving any one study out keeps p ≤ 0.006. It is labelled post hoc: B1's table has 349 donor-level cluster tests (its report says "about 340"), and the shift could equally be a loss of other inhibitory types.
- **Astrocytes:** a weak, unreplicated candidate.
- **Synthesis:** now lists Lamp5 and the astrocyte shift as candidates, not findings.

**Section 1:**
- GSE243292's kit comes from B1's new barcode-whitelist column (10x v2 generation, most likely 3′ v2); it is male by both XIST and chrY.
- GSE327289's AD against control should be compared within the AD batch, or with batch in the model.
- The report notes that version 2 added columns to the flag tables and changed no existing value.

**What looked wrong:**
- **Cluster 4 in B1's tables:** `clusters_defined_by_metadata.tsv` (14:19) still lists custom excGSE263468 cluster 4 as defined by the PMI split. B1's version 2 calls it a two-donor QC artefact. The summary no longer mentions it, so nothing contradicts the table, but the row is still there.
- **B1's figures not redrawn:** B1 left its figures from version 1, which use the old null; its version-2 report says so. Section 3 belongs to RS3, which should check that its figures use the corrected tables.

The B1 follow-up review is marked "under way" in the status box and in the limitations. B2 and B4 are still placeholders. CHANGES.md is updated.
</subagent>
