---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4040
received: 2026-11-13T14:36Z
agent_session: ses_e2af83c6effeUa4WnCvTOCILUX
state: completed
description: BR: section 3 final for B1 v3
---
<subagent sessionID="ses_e2af83c6effeUa4WnCvTOCILUX" state="completed" description="BR: section 3 final for B1 v3">
I've made the summary changes, but haven't rendered: `report.md` is rebuilt from current tables and fills cleanly, while `report.html` and `report.pdf` are still the 14:45 versions. I can't time 20 minutes, so I'll render on your next message, or when B2 or B4 lands.

**What changed in the summary** (B1 bullet and synthesis, from B1 version 3's tables):
- **Sex:** no longer "not a structure". It explains no variance beyond the null in any object, but is a local neighbourhood signal in ALL custom (combined p 0.004, q 0.007).
- **AD against control:**
  - Variance: beyond the design-fixed null only in ALL custom (p 0.007, q 0.019), where age is beyond its null too (p 0.035). So disease can't be separated from age there.
  - Neighbourhoods: beyond the null in both custom objects (combined p 0.002 and 0.006), not with ClawBio or fable5.1. So custom's lighter integration keeps a small AD signal.
- **Lamp5:** now a credible post hoc candidate: +3.9 points of AD donors' inhibitory neurons, positive in 5 of 5 studies. After selection, p is about 0.02 (Bonferroni over ALL custom's 35 AD tests) and 0.10 (over all 171 AD tests of the five objects). A higher Lamp5 share may be sparing rather than a gain.
- **Status box and limitations:** they now say B1 appears in version 3, after its review and follow-up.

The summary computes these numbers itself from B1's tables, not from RS3's `s3.*` values. That keeps it working if RS3 renames anything; section 3 itself is RS3's.

**What looked wrong:**
- **RS4's `s4_clustering.py` now fails** (`EmptyDataError`: it reads a B4 table that is empty) even though B4 isn't marked included. The full build catches the failure and keeps section 4 as the "running" placeholder, so the render is safe. RS4 should check `included("B4")` before reading B4's files. B4's folder has a `report.md` from 14:36, so B4 may be about to land.
- **B1 cluster 4:** `clusters_defined_by_metadata.tsv` still has one row defining custom excGSE263468 cluster 4 by the PMI split. B1 itself calls that cluster a two-donor QC artefact (RS3 reports it as `s3.n_defined_qc_artefact` = 1). The summary doesn't mention the cluster, so nothing contradicts it.

Still waiting for: B2, B4, and B3's Lamp5 addendum.
</subagent>
