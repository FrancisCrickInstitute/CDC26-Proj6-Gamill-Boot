---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2552
dispatched: 2026-11-13T13:11Z
agent: general
description: BR: standalone HTML and PDF
background: True
follow_up_to: ses_e2af83c6effeUa4WnCvTOCILUX
---
An addition from Mrinal; carry on with what you are doing and build it in. He wants an HTML version and a PDF version of the full report, each with all the figures, tables and relevant information embedded. I have updated the "Output" section of `analyses/report/REPORT_PLAN.md`; read it again. In short:

- **`report.html` must be one self-contained file**: figures embedded in the file (base64 data URIs or inline SVG, not links to `figures/`), tables inline, styling inline, a table of contents, and nothing loaded from the internet when it opens. Test it by copying it alone to an empty temporary folder and opening it there; every figure must still show.
- **`report.pdf` must contain every figure and table**, legible on A4, with page numbers and a table of contents, and wide tables fitted (landscape pages or split), not cut off.
- **Both stand alone**: summary, methods in brief, data provenance (pooled object, team, date), caveats, software versions, the build's date and commit, and an appendix listing every table behind every figure with its path.

Make the build a single command (for example `scripts/build_report.sh`) that regenerates the figures from the tables and renders both files, so that each update is one step. Check both outputs after every build: open the PDF and confirm the page count and that figures render; confirm the HTML has no external references.
