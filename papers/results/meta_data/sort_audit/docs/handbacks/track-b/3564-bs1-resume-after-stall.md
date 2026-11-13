---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3564
received: 2026-11-13T14:07Z
agent_session: ses_e2adcad79ffeoleZp4BMXVgbYl
state: completed
description: BS1 resume after stall
---
<subagent sessionID="ses_e2adcad79ffeoleZp4BMXVgbYl" state="completed" description="BS1 resume after stall">
I've written the review to `analyses/review/B1_structure_review.md`, with the scripts and output tables in `analyses/review/B1_checks/`. Nothing in B1's folders was changed.

**Verdict: sound with corrections, two of them major.** The variance-explained computation is what the methods say, and all of B1's R² and permutation p-values reproduce exactly. The inventory and flags are usable. "Donor is the largest structure, and the NeuN sort does not move nuclei of the same class" holds. The disease-related conclusions, and several statements that disagree with B1's own tables, need correcting.

**Findings that change a conclusion (verified by rerun):**

1. **The null treats donors as interchangeable within a study, but batch and library design differ by group.** In GSE327289 every AD donor is in one sequencing batch; GSE284141 has two batches; GSE263468's chemistry and region mix differs by condition. With the design held fixed (NEMO jobs 63973615–17):
   - "Condition exceeds the null" survives in 2 of 4 objects. fable5.1 ALL goes from p 0.003 to 0.38–0.44, and ClawBio from 0.037 to 0.11–0.135.
   - AD vs Control survives only in custom ALL (p 0.007–0.011), driven by GSE263468, where age and the PMI split also exceed the null. In custom excGSE263468 it becomes p ≈ 0.05–0.06.
   - The PMI split exceeds the null in both ALL objects (p 0.015–0.030), yet the text calls PMI null. Its figure stars the split in four objects on raw p, the same criterion the text uses to promote AD.
2. **The astrocyte AD shift is not two-team evidence.**
   - It is the same donors measured twice; the two teams' per-donor shares correlate at r = 0.55.
   - Custom's version loses significance when GSE138852, GSE284141 or GSE303823 is left out (p 0.10–0.12). Its "GFAP-high" cluster absorbs whole donors: three AD donors have 98–100% of their astrocytes in it.
   - Both versions partly track the donor's oligodendrocyte share, a dissection proxy.
   - In the only independent donors, GSE263468's 28, the same split shows −5 pp (p 0.53). That test is exploratory: it uses a finer clustering resolution than the teams annotated.
3. **"Sex does not structure any embedding" contradicts B1's own neighbour test.** Sex segregates neighbours in custom ALL (q 0.002). Eight neighbour tests fall below their null where the variance test does not, four with q < 0.05. The plain mixing ratio also ranks donor among the *most* mixed covariates, because the ratio compresses covariates with many levels.
4. **Chemistry and region inside GSE263468 donors are about half the stated size** once each is held fixed for the other (custom 0.8% and 1.0%, not 1.6% and 1.8%), though both still exceed their nulls. NeuN-sorted and unsorted nuclei mix at 0.83–0.94 of chance: less than chance, not more.
5. **Metadata facts other analyses rely on:**
   - GSE243292 XIST is detected in 41 nuclei, at male levels, so the male-only call rests on both markers, not chrY alone.
   - "AD vs Control is clean" in GSE327289 is wrong: every AD donor is in one batch and 5 of 12 controls in the other.
   - `ad_path_stage` exists only in custom's ALL object. Custom's excGSE263468 object uses `ad_stage`, and fable5.1's ALL object uses `disease_group`, coded differently. Other agents should take condition from `donor_flags.tsv`.
   - GSE243292's barcodes prove a v2-generation 10x kit, not specifically 3′ v2. This does not change any flag.
6. **The cluster rule.** Permuting donor values shows chance alone yields 0–0.4 "defined" clusters per object, so finding none defined by AD or sex says little. The one PMI-defined cluster (custom excGSE263468 cluster 4) appears only through an exception B1 added after seeing results. It is a doublet/ambient cluster, 60% GSE284141, 82% of that from two short-PMI donors.

All six of RS3's discrepancies hold and are in the review.

**Suspected, not run:**
- Rerunning the neighbour-mixing nulls with the design held fixed (about 30 minutes on NEMO).
- A donor-weighted version of the variance test.
- Whether depth's within-class effect is partly cell-subtype biology.
- Whether the two AD associations in custom ALL (clusters 4 and 25, both q 0.035, missing from the report) survive with the design held fixed.
</subagent>
