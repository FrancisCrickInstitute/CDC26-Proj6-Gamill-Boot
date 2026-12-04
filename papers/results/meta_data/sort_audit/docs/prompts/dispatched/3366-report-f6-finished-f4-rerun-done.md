---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 3366
dispatched: 2026-11-13T13:37Z
agent: general
description: Report: F6 finished, F4 rerun done
background: True
follow_up_to: ses_e2af93b1effeDCxIRW8oeV9qOo
---
Two more landed; fold them into your current pass, then rebuild.

1. **F6 has finished.** Read `fasttrack/profiles/REPORT.md` and its hand-back, the newest file containing `f6` or `profiles` in `docs/handbacks/`. Use these tables:
   - `rbfox3_by_class.tsv`
   - `rbfox3_vs_capture.tsv` and `rbfox3_vs_capture_by_subclass.tsv`
   - `rbfox3_sorted_vs_unsorted.tsv`
   - `verdicts_by_subtype.tsv`
   - `similarity_matrix.tsv`

   This fills section 5.8 (the formal RBFOX3 test, now done) and 5.9 (profile comparison, no longer pending). Points to carry, with numbers taken from the files:
   - **RBFOX3 by class:** the transcript is neuronal. Glia sit about 17–20-fold below neurons; chandelier cells are the one neuronal subclass in the non-neuronal range.
   - **The prespecified test:** RBFOX3 predicts capture across subclasses at Spearman 0.35, one-sided permutation p = 0.083, so it does not reach significance. Without chandelier it is 0.22. Pvalb is the exception.
   - **Chandelier nuclei, sorted against unsorted:** sorted ones carry about twice the transcript (donor-paired log2 +0.89, 95% 0.43–1.36, higher in 14 of 15 donors). This is consistent with a gate that keeps the NeuN-higher part of a NeuN-low population.
   - **Glia in the sorted fraction** look like glia carrying neuronal ambient RNA, not neurons or doublets.
   - **Profiles:** every subclass matches itself and sits at its ceiling. The sort leaves no gene-level mark within the study. Across-study failures are study differences, not sort effects.
   - Correct the ordering claim: F6's ranking rule predates F5's result, not only F6's seeing it.

   Update Figure 6 if needed, add the class-level RBFOX3 figure, and update section 1.
2. **F4's rerun has finished** (section 0 of `fasttrack/concordance/REPORT.md`). Drop the "provisional" mark from section 3. The headline Jaccards are unchanged except GSE327289 (custom curated 0.957 → 0.954). The custom team's per-cell MapMyCells now agrees on perivascular macrophages (other myeloid Jaccard 0.42 → 0.990).

F5 is rechecking its Drop-seq microglia control under the new class tables (the 10x control is unaffected). Note that as pending in 5.1. Pending after that: F8 only, plus F3's finishing touches. Keep the HTML and PDF current.
