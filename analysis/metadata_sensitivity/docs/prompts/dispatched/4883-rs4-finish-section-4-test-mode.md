---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4883
dispatched: 2026-11-13T17:00Z
agent: general
description: RS4: finish section 4, test mode
background: True
follow_up_to: ses_e2adcfccfffevYxGw6u90bB0fv
---
BR's final build crashed at 16:59. It ran `s4_clustering.py` at the same moment you were saving and running it in the shared build folder.

- **Until you hand back:** run only in test mode (`REPORT_TEST_MODE=1`) or into a temporary folder. Run once in the real build only when the script is finished, then tell BR straight away. BR is waiting on you for the final build.
- **One correction:** the B4 ALL matrix cells say the per-cluster screen is at "chance level with Harmony". B4's report says that chance level was **not estimated** for ALL. Change the ALL wording to say it was not estimated.
- **Cluster names for the region result:**
  - The non-frontal cluster is "L2–4 IT CUX2/RORB" in B4's tables.
  - It is lost from the frontal half, which holds overall.
  - The frontal L4 IT cluster is lost from the region "other" half.

  Follow the tables.
