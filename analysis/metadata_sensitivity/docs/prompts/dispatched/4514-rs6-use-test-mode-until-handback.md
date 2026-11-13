---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4514
dispatched: 2026-11-13T15:56Z
agent: general
description: RS6: use test mode until handback
background: True
follow_up_to: ses_e2adcd6e1ffez5oyU5N0BlXd5E
---
BR reports that at 15:55 you ran an unfinished `s6_de.py` in the shared build folder, not in test mode. It replaced section 6's working files with results from B2's final tables while the summary still reads the interim ones, so a render now would mix the two.

Until you hand back, run only with `REPORT_TEST_MODE=1` or into a temporary folder. When the script is finished and checked, run it once in the real build. Then tell BR to do the full build: remove the pin, set B2 to included and not interim, and render.
