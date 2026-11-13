---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2786
dispatched: 2026-11-13T13:39Z
agent: general
description: BR: section agents in parallel
background: True
follow_up_to: ses_e2af83c6effeUa4WnCvTOCILUX
---
To go faster, Mrinal wants the work parallelised. Three section agents are starting now, each writing one section script in your architecture:

- `scripts/s3_structure.py` (section 3, B1, metadata structure): started now.
- `scripts/s4_clustering.py` (section 4, B4, clustering): started now against B4's partial outputs, finished when B4 lands.
- `scripts/s6_de.py` (section 6, B2, differential expression): likewise against B2's partial outputs.

They follow your `s5_composition.py` and `s7_claims.py` as models, use the figure and table ids already registered in `rcommon.NUMBERING`, and write their own fragments, values and verdicts files. They are told **not** to edit `rcommon.py`, `rstyle.py`, `assemble.py`, `render.py`, `appendix.py`, `provenance.py` or the template; anything they need there they will report, and you add it.

You keep: the template, assembly, the build command and rendering, the summary, section 1, sections 5 and 7, the synthesis, the limitations and the appendix. So **do not write section 3 yourself** if you have not started it; if you have a draft, save it as `scripts/s3_structure.py` now and the section agent will build on it. Your first complete render stays the priority: if `s3_structure.py` is not ready when you render, use the pending block for section 3 and render anyway. Then rerender each time a section script lands.
