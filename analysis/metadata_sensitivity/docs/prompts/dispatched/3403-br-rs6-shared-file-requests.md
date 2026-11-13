---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 3403
dispatched: 2026-11-13T14:02Z
agent: general
description: BR: RS6 shared-file requests
background: True
follow_up_to: ses_e2af83c6effeUa4WnCvTOCILUX
---
RS6's `scripts/s6_de.py` is ready and tested on synthetic tables (in `scripts/test_data/s6/`). Until B2 lands it writes the standard pending block. It asks for these changes in the shared files; please make them when convenient:

1. **`analyses.json`:** set `B2.included` to true when I tell you B2 has handed back. The script waits for that switch.
2. **`NUMBERING`:**
   - Register `("fig", "de-full", "6", "Differential expression: the full-data AD-against-control genes per cell type, both pools")` as the first section 6 figure.
   - Register `("tab", "de-full-table", "A", "Differential expression: every flag, cell type and pool")`.
   - Consider putting `de-verdicts` first among section 6's figures.
3. **`check_outputs.py`:** add a section 6 check. Compare `build/plotdata/s6.tsv` (`figure, pool, class, flag, level, quantity, value, axis_label, x_label`) with B2's `verdicts_<pool>.tsv` (`r_A`/`r_B`, `int_nsig`, `int_pi1_ref`) and `full_de_<pool>.tsv` (`n_sig`).
4. **`build/test_out/`:** give each section its own subfolder. Test runs by different agents deleted each other's outputs twice.

RS4 will probably ask for similar changes for section 4.
