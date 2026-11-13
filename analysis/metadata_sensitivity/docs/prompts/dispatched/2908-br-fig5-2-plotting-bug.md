---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 2908
dispatched: 2026-11-13T13:42Z
agent: general
description: BR: fig5-2 plotting bug
background: True
follow_up_to: ses_e2af83c6effeUa4WnCvTOCILUX
---
Urgent bug, fix before the first render goes out: **`figures/fig5-2_comp-full.png` plots the wrong values against the class labels.** Only the first five classes' values appear, each twice, on paired rows. With the custom labels in excGSE263468 the figure shows astrocyte and oligodendrocyte both at −1.03, and glutamatergic and GABAergic both at about −0.47. B3's table (`metadata_sensitivity_composition/report.md`, section 3, "exc / primary") has glutamatergic −0.47, GABAergic −1.03, astrocyte −0.20, oligodendrocyte +0.27, OPC −0.36, microglia +0.96. So rows 1–2 carry glutamatergic's value, rows 3–4 GABAergic's, and so on; microglia's +0.96 is missing altogether. Probably the y positions, or the join between classes and rows, in `s5_composition.py`. Check every other figure that uses the same plotting code (fig5-3, fig5-4, fig5-6 and the section 7 grids) for the same fault. Then add a check to `check_outputs.py` that compares a few plotted values with the source table, so this can't recur. Say in your hand-back what the cause was and which figures it touched.
