---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4050
dispatched: 2026-11-13T14:37Z
agent: general
description: BR: render now, B4 interim next
background: True
follow_up_to: ses_e2af83c6effeUa4WnCvTOCILUX
---
Render now, so Mrinal has a current HTML and PDF with B1 version 3.

Then a change of plan for B4. It has written an interim report, and the ALL pool won't finish for about 3 hours. RS4 is fixing its guard (the `EmptyDataError`) and building section 4 from the interim results, marked interim. When RS4 tells you section 4 fills cleanly:
- set B4 to included, with an interim flag;
- have the summary matrix show B4's verdicts as interim, with pending cells for ALL;
- render again.

Do the same for B2 when it lands, interim or final.
