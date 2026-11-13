---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 5017
received: 2026-11-13T17:07Z
agent_session: ses_e2aa80c12ffeX4uWykMjgqPVKT
state: completed
description: BS4: check B4 version 3
---
<subagent sessionID="ses_e2aa80c12ffeX4uWykMjgqPVKT" state="completed" description="BS4: check B4 version 3">
I've added the addendum to the end of `analyses/review/B4_clustering_review.md`. **Version 3 is sound, with small corrections.** Every finding is addressed. The nuclei-matched null was not run, but the report states and costs that as a limitation. §1.8 was written before any ALL library-flag result was read.

To test the size question, I ran one small NEMO job (63979122, 5 min, B4's own code, writing only to `review/b4/share_matched/`). It reran the two ALL "changes" halves, chemistry "other" and region "other", three times each. Each half kept its own libraries, but each study's share of the 50,000 nuclei was set to its draws' median share.

**2. The library-type-stratified null.** It is sound in principle, and library size does not explain the two departures.
- **Size.** With study shares matched, both halves still sit below every one of the 50 draws on AMI and kNN, in both arms. The gap closes by at most 32% for region and not at all for chemistry. The one exception is chemistry's within-neuron AMI, where one run sits at the 12th percentile.
- **What stays unmatched.** Donors: the chemistry "other" half has fewer effective donors than every draw, because 28 of 46 GSE263468 donors were run on one chemistry. Region is matched on donors (44th percentile).

**3. Chemistry technical, region biological.** I agree with both readings, with corrections. Both departures are robust over 8 runs (B4's five reruns plus my three), at or within two draws of the bottom of all 50.
- **Chemistry "other"** is technical. But chemistry or depth is not separated from the donor set. "Deeper 10x v3 libraries shape the clustering" is an untested hypothesis. The Chandelier loss depends on the seed: its best Jaccard is 0.08, 0.08 and 0.90 in my runs, against a draws' median of 0.96.
- **Region "other"** is biological in the sense of cortical area. The L4 IT, L6b and L2/3 IT neuron losses persist with shares matched. Two statements need correcting:
  - **The T-cell loss is an artefact.** B4 calls it "unexplained", but it comes from GSE327289's larger share in the half. With shares matched it recovers to a best Jaccard of 0.82–0.83, the draws' median.
  - **The kNN shortfall does not disappear.** The report says it disappears after the post-hoc adjustment (86th–94th percentile). With shares actually matched, kNN stays below every draw. The adjustment extrapolated beyond the draws' range and got it wrong.
- **What the region verdict means.** Like sort, region changes which neurons are present by design. So "changes" is the expected result of area-specific neuron types, not evidence that the clustering is unstable.

**4. The adjustment and the Clopper–Pearson labels.** Both are computed correctly.
- **Adjustment (`07_null_covariates.py`).** It should be used only for donor-level halves. For library-level halves it extrapolates, and the direct test contradicts it on region.
- **Labels.** As B4 applies them, a half can only be called "changes" once there are at least 146 draws. So in excGSE263468 (100 draws) too, every half can only come out "holds" or "unresolved". The report states this only for ALL. The age < 72 y arm U entry should also read "unresolved", as its table does.

**My own error.** In the first review I called the age ≥ 72 y neighbourhood borderline "clearly a cell-number artefact". B4's adjustment puts it at the 3rd–10th percentile, and my comparison with draws of equal size gave the 17th. It should read "partly cell number, still low after allowing for it". The report took my wording and should change with it.

**What still changes a conclusion:**
1. **Region "other":** delete "the kNN shortfall disappears after adjustment"; list the T-cell loss as a study-weighting artefact; say the verdict follows from area-specific neuron content.
2. **Chemistry "other":** call it technical but not separated from the donor set, and say the Chandelier loss depends on the seed.
3. **Age ≥ 72 y:** "partly cell number", not "about cell number".

The new scripts and job outputs are in `analyses/review/B4_checks/` (`c8`, `c9`, `nemo/share_matched/`), with the README updated.
</subagent>
