---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4721
received: 2026-11-13T16:10Z
agent_session: ses_e2af83c6effeUa4WnCvTOCILUX
state: completed
description: BR: B2 final in, full build and render
---
<subagent sessionID="ses_e2af83c6effeUa4WnCvTOCILUX" state="completed" description="BR: B2 final in, full build and render">
B2 is in as final and the report is rendered. All checks pass.

**Verdict files for your slide:** `build/verdicts/B1.tsv`, `B2.tsv`, `B3.tsv` and `B5.tsv` are final. `B4.tsv` is not: its ALL pool is still running (expected about 17:30 UTC), but its excGSE263468 rows now come from B4's corrected version 2 (see the B4 note below).

**Files:** `analyses/report/report.html` (2.3 MB) and `analyses/report/report.pdf` (86 pages, 4.3 MB), built 16:09 UTC. Both are under the 5 MB push limit.

**Checks:**
- **HTML:** opens on its own with the network blocked, 22 of 22 figures load, and it references nothing outside itself.
- **PDF:** every caption is there, every page is numbered, the contents page is there, nothing runs into the margin and no figure page is blank.
- **Plotted values:** all 680 match their source tables. That covers every plotted row, including all 387 in section 6 with Figure 6.3 now compared on `r_AB`.

**Steps 1–5 are done as you listed them.** I also cleared out B2's interim review text: it had been appended to the old generated summary line, and I took it out of `summary_notes.tsv`.

**B2's summary line (step 6).** The wording is mine; every value in it is read by `s0_summary.py` from B2's final tables. It reads:

"Differential expression (B2, final): no flag detectably changes the AD genes where it can be tested. None of the 43 tests of a two-level flag in a cell type matters (flags tested: sex and age in excGSE263468; sex, sort, APOE4, age and PMI in ALL). Chemistry and region in ALL are not separable: inside GSE263468 both are tied to Drop-seq against 10x libraries, a technical confound. Leaving out one study shows no detectable effect (leave-outs tested: 30 in excGSE263468 and 35 in ALL): the one "matters" call in each pool, OPCs without GSE138852, is at the rate chance gives (0.9 and 1.2 expected) and is carried by one control library. GSE327289's "microglia" are perivascular macrophages, now analysed apart, and their AD signal is borderline (6 genes with limma, none with edgeR; 16 AD and 7 control donors). The AD genes for endothelial cells, pericytes, T cells, fibroblasts and smooth muscle cells rest mostly on that one sorted study (54–100% of their counts)."

Where B2's tables differ from your brief, I followed the tables:
- **Five cell types, not three.** T cells (98%) and smooth muscle cells (100%) also rest mostly on GSE327289.
- **Fibroblasts** have no AD genes in excGSE263468; their 100% share comes from 3 genes in ALL.

**Synthesis lead as it reads:** "Across the analyses in, no metadata flag robustly changes a finding. No flag-by-analysis cell of the four sensitivity analyses (cell populations, composition, differential expression, published claims) is 'matters' without a qualification; in two cells (B2's study leave-outs, excGSE263468 and ALL) the single 'matters' call among many tests is at the rate chance gives (marked †). Each analysis could detect only large effects, so this means that no flag changes a finding by much, not that none changes it at all. For the embedding itself (B1), chemistry and region structure nuclei of the same donors inside GSE263468 in ALL: a property of the library design, not a change in a finding. Still to come: B4's unfinished pool or cell types."

**Also changed in the synthesis and limitations:**
- a short B2 bullet in the synthesis;
- the opening now says "B4 on interim results";
- the limitations say B2's version 2.1 applies the review's corrections, and list its pseudo-study null and its separate macrophage class as decisions made after seeing results.

**B4 version 2 came in without your go-ahead.** At about 16:06 B4 wrote its corrected version 2 into its tables folder. B4 isn't pinned, so section 4 and the matrix now read it.
- **Age in excGSE263468** is still "no detectable effect", now from B4's own table. With Harmony, the pre-set primary, it holds, unresolved. Without integration it changes by B4's rule, which B4 calls not a result.
- **The † note** for that cell had pointed to explanation text that is no longer in the table, so I rewrote it to match version 2.
- **B4 version 2 withdraws the tauopathy-subtype explanation.** Nothing in my parts of the report still uses it.
- **Section 4 is still partly worded for version 1.** It is RS4's section: one paragraph still says the review is carried "until B4's corrected tables arrive". RS4 should update it.

`CHANGES.md` has the 16:09 entry.
</subagent>
