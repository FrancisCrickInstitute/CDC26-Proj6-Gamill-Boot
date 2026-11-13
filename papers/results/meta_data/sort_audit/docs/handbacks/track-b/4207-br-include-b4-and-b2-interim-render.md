---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4207
received: 2026-11-13T14:52Z
agent_session: ses_e2af83c6effeUa4WnCvTOCILUX
state: completed
description: BR: include B4 and B2 interim, render
---
<subagent sessionID="ses_e2af83c6effeUa4WnCvTOCILUX" state="completed" description="BR: include B4 and B2 interim, render">
B4 is in on its interim results and the report is rendered: `analyses/report/report.html` (1.9 MB) and `report.pdf` (64 pages). All checks passed. I rendered with B4 alone, since I couldn't wait on a clock for RS6. B2 goes in on the next render, once RS6 says section 6 fills cleanly.

**What changed:**
- **`analyses.json`:** B4 is `included: true, interim: true`, with the note "interim, 14:40 UTC hand-back". Section 4 is RS4's section.
- **Summary matrix:**
  - B4's column is labelled "B4, interim" and each of its cells carries an "i".
  - All of B4's ALL cells show as "awaiting result". Its own table says those runs are expected around 17:30 UTC.
  - Age in excGSE263468 shows as "matters" with a †: interim, with Harmony only; holds without integration; confounded with tauopathy subtype in GSE327289.
  - The † legend now covers caveats from the analysis itself as well as from the review.
- **Summary text:** a new B4 bullet, generated from B4's verdicts. In excGSE263468, sex, APOE4 and PMI show no detectable effect; age matters under the pre-registered rule, with the caveat; ALL is still running. B2 gets the same kind of bullet when it goes in.

**Checked against B4's interim report:**
- "Without integration it holds" is right. In B4's table, the arm without integration shows the age < 72 y half as "holds (borderline)" (1.9th percentile, p 0.038). Only the Harmony arm "changes".
- B4 reads the age result as probably not about age. That half is mostly GSE284141 donors, and it is confounded with tauopathy subtype inside GSE327289. The matters verdict also rests on only 52–61 of the 100 matched random subsets per half.

**File size:** with B4's UMAPs, the PDF had reached 5.0 MB, over the 5 MB limit of `push_track_b.sh`, so it would not have been pushed. I made two changes:
- PNGs are now saved with a 256-colour palette. The HTML went from 4.7 MB to 1.9 MB.
- Figures whose SVG is over 600 kB use the PNG in the PDF. The PDF went to 3.5 MB.

Every figure still loads in the HTML and appears in the PDF.

The changes are recorded in `CHANGES.md`.
</subagent>
