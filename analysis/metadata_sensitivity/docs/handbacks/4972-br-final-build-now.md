---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4972
received: 2026-11-13T17:05Z
agent_session: ses_e2af83c6effeUa4WnCvTOCILUX
state: completed
description: BR: final build now
---
<subagent sessionID="ses_e2af83c6effeUa4WnCvTOCILUX" state="completed" description="BR: final build now">
The final build is done and rendered at 17:04 UTC, with every check passing. All five analyses are in their final versions and no section script failed. `s4_clustering.py` was last changed at 17:01:41 and wasn't touched during the build.

**Files and size:**
- `analyses/report/report.html`: 2.6 MB.
- `analyses/report/report.pdf`: 92 pages, 4.6 MB (4,636,111 bytes). That is under the push script's 5 MB limit, so I didn't need to change any figures.

**Checks:**
- **HTML:** opens on its own with the network blocked, 22 of 22 figures load, and it references nothing outside itself.
- **PDF:** all captions are present, every page is numbered, the contents page is there, nothing runs into the margin and no figure page is blank.
- **Plotted values:** all 680 match their source tables.

**† rows:** my `review_notes.tsv` has the two rows for B4's ALL chemistry and region. Figure 0.1 shows both cells as "matters" with the †. I also took "so far" out of the Figure 0.1 caption.

**Verdict files:** all five files in `build/verdicts/` are now final and match the matrix, so you can rebuild the slide from them.

**Final synthesis lead:**

"**No metadata flag robustly changes an AD finding.** No cell of the flag-by-finding matrix for the four sensitivity analyses (cell populations, composition, differential expression, published claims) is 'matters' without a qualification. The two 'matters †' cells are B4's library halves in ALL, which concern the cell populations, not AD against control: region changes the cluster structure because some neuron populations are region-specific (a frontal L4 IT cluster and a non-frontal L2–4 IT CUX2/RORB cluster are lost from the half without their region), which is expected biology and matches B1, where region structures the embedding in ALL; chemistry changes it through technology, in the half of Drop-seq and 10x v2 libraries without the deeper 10x v3 ones. Both lie below every one of their 50 library-type-matched random subsets on both AMI and kNN preservation, and are labelled unresolved because 50 subsets cannot show a tail probability below the rule's threshold. In two cells (B2's study leave-outs, excGSE263468 and ALL) the single 'matters' call among many tests is at the rate chance gives (marked †). Each analysis could detect only large effects, so this means that no flag changes an AD finding by much, not that none changes it at all."

**Two small leftovers I didn't fix:**
- Section 4 still has a paragraph headed "The answer so far." It's RS4's section.
- The legend of Figure 0.1 still lists "awaiting result", though no cell uses it now.

`CHANGES.md` has the 17:04 entry. Nothing has been pushed to GitHub.
</subagent>
