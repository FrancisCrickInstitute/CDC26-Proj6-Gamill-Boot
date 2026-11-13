---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4140
received: 2026-11-13T14:41Z
agent_session: ses_e2af83c6effeUa4WnCvTOCILUX
state: completed
description: BR+RS3: Lamp5 verdict
---
<subagent sessionID="ses_e2af83c6effeUa4WnCvTOCILUX" state="completed" description="BR+RS3: Lamp5 verdict">
B3's Lamp5 re-estimate is in, and I've rendered: `analyses/report/report.html` and `report.pdf` (57 pages). All checks passed: the HTML opens alone with every figure, every caption is in the PDF, and the plotted values match their sources.

**What changed:**
- **Summary (B1 bullet) and synthesis:** Lamp5 is no longer a "credible candidate". It now reads "not supported as a gain; relative sparing at most, and label-dependent", with the numbers from B3's `lamp5_full.tsv`.
- **Section 5:** a new Lamp5 addendum with a table (Table 5.6). It shows Lamp5's share within GABAergic neurons for each labelling, and Lamp5 and Sst against references outside GABAergic neurons. The Sst and Vip pattern is marked descriptive, not a finding.

**Checked against B3's tables:**

| Point | Your message | Tables (what the report uses) |
|---|---|---|
| Lamp5 within GABAergic neurons | custom +3.8 (p 0.010), MapMyCells +2.3, fable5.1 +2.7, ClawBio +0.3 | custom clusters +3.8 (p 0.010), custom MapMyCells +2.3 (p 0.096), fable5.1 +2.7 (p 0.074), ClawBio +0.3 (p 0.81) — matches |
| Lamp5 against references outside GABAergic neurons | −0.42 to +0.06 log2, none positive at p < 0.05 | same — matches |
| Sst | falls in every labelling | negative in 4 of 4 labellings — matches |
| p after selection | about 0.35 (0.010 × 35) | 0.33: the unrounded p (0.0095) times B1's 35 design-fixed AD tests in ALL custom |
| Smallest change the categorical flags could detect | 8–15 points | 9–15 points in B3's `md_lamp5_flags.md` |

**The GSE263468 correction to B1** (65% of nuclei with NeuN+ counted, against 28% unsorted) is stated in words only. The 28% is in B3's report text, and my script couldn't read it out of B3's table, so the number isn't in the report yet. Section 3 is RS3's to correct.

**Still waiting:**
- **B4:** RS4's script still fails while B4 is not included, so section 4 stays a placeholder until RS4 says it fills cleanly; then I'll set B4 to included and interim.
- **B2:** not in yet.

The changes are recorded in `analyses/report/CHANGES.md`.
</subagent>
