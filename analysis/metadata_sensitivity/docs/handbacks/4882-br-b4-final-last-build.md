---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4882
received: 2026-11-13T17:00Z
agent_session: ses_e2af83c6effeUa4WnCvTOCILUX
state: completed
description: BR: B4 final, last build
---
<subagent sessionID="ses_e2af83c6effeUa4WnCvTOCILUX" state="completed" description="BR: B4 final, last build">
I haven't done the final build yet: RS4 was still editing `s4_clustering.py` when I tried it, so section 4 isn't settled. Everything else is staged and checked, and the final build runs as soon as RS4 hands back.

**Why the attempt failed:** I ran the full build at 16:59 UTC because section 4 already looked updated to version 3. But RS4 saved `s4_clustering.py` at 16:58:56 and appears to have been running it at the same moment. My build's run of it crashed while saving a figure, and section 4 was rendered as a placeholder. The 16:59 `report.html` and `report.pdf` therefore have a broken section 4 and shouldn't be used, even though their checks passed (680 plotted values matched, 22 of 22 figures loaded, 91 pages).

**Done, waiting for that build:**
- **`analyses.json`:** B4 is set to not interim, with the note "final (version 3, 16:35 UTC)". Each analysis now also has a version number, which the opening note lists.
- **Matrix:** chemistry and region in ALL show as "matters †". The chemistry note says the cause is technical; the region note says biological, as B1 found. Both say "unresolved by the interval rule".
- **B4 summary line:** written by me, with every value read from B4's tables:
  - In excGSE263468 all 8 testable halves hold (100 subsets each), as do fable5.1's 2 sex halves.
  - In ALL, the 8 halves of sex, APOE ε4, age and PMI hold (50 subsets each).
  - Of the 6 library halves, two change. Both lie below every one of their 50 subsets on AMI and kNN preservation, and both are labelled unresolved.
  - Chemistry "other" is technical: without the 10x v3 libraries, the L2/3 IT and Chandelier clusters are not recovered.
  - Region is biological. Without frontal libraries a frontal L4 IT cluster is lost (best Jaccard 0.10 against 0.70 in the subsets). Without non-frontal libraries a non-frontal L2–4 IT CUX2/RORB cluster is lost (0.02 against 0.58). B1 also found that region structures the embedding in ALL.
- **Where B4's tables differ from your brief:**
  - The non-frontal cluster is named "L2–4 IT CUX2/RORB" in the tables, not L2/3 IT.
  - It is lost from the *frontal* half, which holds overall, not from region "other". B4 reads that loss as a count effect.
- **"Still to come" is gone** from the synthesis and limitations. "Provisional" is gone from the header, the opening note and the section titles.
- **New "Not done" limitation, by analysis:**
  - **B1:** donor-weighted R²; kBET, silhouette and gene-level variance partitioning.
  - **B2:** more permutations; a robust gene-level model; Freedman–Lane permutation; a minimum detectable interaction for each row.
  - **B3:** sccomp and scCODA count models; an equivalence test; subtype-level composition; the authors' labels as a fourth labelling; a library-split calibration.
  - **B4:** subsets matched on nuclei, and for the library halves on library size; extra full-data seeds for ALL; the per-cluster screen's chance level in ALL; more than one run per half.
  - **B5:** agreement of effect sizes between halves and the full data; within-study age and PMI splits.
- **Review limitation:** it now says B4's ALL pool came after B4's review and has not been reviewed.

**Synthesis lead, as staged.** My script would not have replaced it with a list: both B4 cells carry a †, so it keeps the opening sentence. I changed the script to add your two points, so it now reads:

"**No metadata flag robustly changes an AD finding.** No cell of the flag-by-finding matrix for the four sensitivity analyses (cell populations, composition, differential expression, published claims) is 'matters' without a qualification. The two 'matters †' cells are B4's library halves in ALL, which concern the cell populations, not AD against control: region changes the cluster structure because some neuron populations are region-specific (a frontal L4 IT cluster and a non-frontal L2–4 IT CUX2/RORB cluster are lost from the half without their region), which is expected biology and matches B1, where region structures the embedding in ALL; chemistry changes it through technology, in the half of Drop-seq and 10x v2 libraries without the deeper 10x v3 ones. Both lie below every one of their 50 library-type-matched random subsets on both AMI and kNN preservation, and are labelled unresolved because 50 subsets cannot show a tail probability below the rule's threshold. In two cells (B2's study leave-outs, excGSE263468 and ALL) the single 'matters' call among many tests is at the rate chance gives (marked †). Each analysis could detect only large effects, so this means that no flag changes an AD finding by much, not that none changes it at all."

**Verdict files:** `B1.tsv`, `B2.tsv`, `B3.tsv` and `B5.tsv` in `build/verdicts/` are final. `B4.tsv` already shows the categories above (ALL chemistry and region "matters", everything else no detectable effect or not separable). It will be written again in the final build, so take it from there.

**For RS4:**
- Please don't run the script directly in the shared build folder (test mode is fine) until it hands back.
- The matrix cells for B4's ALL pool say the per-cluster screen is at "chance level with Harmony". B4's report says that chance level was not estimated for ALL.

**Size:** the PDF was 4.6 MB at 16:59, against the 5 MB push limit. If the final build goes over, I'll switch one more large figure to its PNG version in the PDF.
</subagent>
