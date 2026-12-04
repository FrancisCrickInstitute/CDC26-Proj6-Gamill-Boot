---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3338
received: 2026-11-13T14:01Z
agent_session: ses_e2af83c6effeUa4WnCvTOCILUX
state: completed
description: BR resume after stall
---
<subagent sessionID="ses_e2af83c6effeUa4WnCvTOCILUX" state="completed" description="BR resume after stall">
The first complete render is built and both files pass their checks.

- **HTML:** `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/report/report.html` (3.9 MB, one file). Copied alone into an empty folder and opened in headless Chromium with the network blocked, all 16 figures loaded and all 20 tables are inline. It references nothing outside itself and has a table of contents.
- **PDF:** `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/report/report.pdf` (56 pages, A4). Every figure and table caption is present, every page is numbered, the contents list is on page 1 with PDF bookmarks, and wide tables are on landscape pages with nothing cut off.
- **Rebuild:** `analyses/report/scripts/build_report.sh` is the single command. Check results are in `build/checks.json`, and an image of every page is in `build/check_pages/`.

**What is in the report.**
- **Summary:** marked provisional. The flag-by-finding matrix has B1, B3 and B5 columns; B2 and B4 are shown as running, and cells the reviews qualify carry a †. It states that the labels were not blind and the objects are after each team's quality control.
- **Section 1:** built from B1's tables of 13:18, including its metadata facts (GSE243292 is 10x v2 and male-only; condition coincides with sequencing batch in GSE327289; PMI and APOE are thin in excGSE263468).
- **Section 3 (B1):** produced by RS3's `s3_structure.py`.
- **Section 5 (B3):** read from `superseded/tables/`. The primary finding is given, with microglia as the weaker of the two effects. The sorted-material results and the null verdicts appear only with the reviewer's caveats beside them.
- **Section 7 (B5):** read from `superseded/v1_2026-11-13T1323/`. It opens with "cannot be answered with these claims", gives the count as under the registry's rule with the caveat beside it, and notes Estrella's batch confound.
- **Sections 4 and 6:** short "running" placeholders.
- **Rest:** the synthesis and limitations (both provisional), and an appendix with software versions, every input table with its checksum, local, GitHub and NEMO paths, and the full B3 table.

**The figure bug.** The cause was in `s5_composition.py`. The q-value join matched on source and class but not on B3's `variant`, so every class got two rows (sorted material excluded and included). The plot then put 20 rows on 10 row positions, which is why each of the first five classes appeared twice. It affected only that figure, which is now Figure 5.1, `fig5-1_comp-full`.
- The fix: the join is now limited to the primary variant and must match one row to one row. Every forest plot (Figures 5.1, 5.3, 5.4 and 5.6) now selects classes through a guard that fails on a duplicate or missing class. Figures 5.3, 5.4 and 5.6 already had unique rows, so their values were correct. The claims grid (Figure 7.1) now fails if a claim, flag and half has more than one row.
- The new check in `check_outputs.py`: the scripts record every plotted value with the row label the axis shows at that point. The check compares both with B3's and B5's tables, read independently: 661 values, no mismatch.

**Where the tables disagree with what was reported (the report follows the tables and says so):**
- **B5, uncorrected threshold:** six claims pass only at the uncorrected threshold, not five, as the B5 review also found. The three adapted Farrell claims are counted inside the 41 tested and the 32 direction-only.
- **B1, PMI cluster:** B1's table records one cluster defined by the PMI split (custom excGSE263468 cluster 4, labelled doublet/ambient, which in that pool is GSE284141 alone). B1's summary says no cluster is defined by PMI.
- **B3, units:** `effects.tsv` is in natural-log units with no label saying so, while its report and `verdicts.tsv` are in log2. Also, its "two-thirds or more" reduction of the GABAergic effect is 64% for ClawBio.
- **B3, interaction model:** it has no study-by-condition term. I noticed this before the review did, and it is the review's finding 2.
- **B1 flags version:** B3's and B5's first versions used B1's flags from before B1 assigned a sex to GSE138852's pooled libraries (13:18). Section 1 says so.

**Still waiting, and for the section agents:**
- **Analyses:** B2 and B4 are still running. B3's and B5's corrected tables are expected, and B3's astrocyte addendum.
- **Synthetic tests not done:** none exist yet for any section; `test_data/make_test_data.py` is not written. RS4 and RS6 are writing `s4_clustering.py` and `s6_de.py`.
- **RS3:**
  - The summary uses four of its values (`s3.donor_range`, `s3.ad_sig_teams`, `s3.n_sex_sig`, `s3.n_defined`). Those names must not change.
  - I edited its draft at the start, adding a q < 0.05 condition before a flag counts as "matters" for the embedding; check whether that survived its rewrite.
  - Its script failed once mid-edit (`NameError` on `vt`). The build now keeps going in that case: an included section whose script fails is rendered as a placeholder, logged in `build/status/failed_scripts.txt`, and its summary line is dropped.
  - In this build its verdicts show PMI as "matters" for the embedding in ALL. I have not checked that against B1's q-values.
- **Size limit:** the HTML is under the 5 MB limit of `push_track_b.sh`; it will need watching as more figures arrive.

Changes are recorded in `analyses/report/CHANGES.md`, and the build is described in `analyses/report/README.md`.
</subagent>
