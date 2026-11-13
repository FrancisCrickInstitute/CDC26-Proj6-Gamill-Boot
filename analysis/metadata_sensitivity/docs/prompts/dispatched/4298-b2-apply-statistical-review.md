---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4298
dispatched: 2026-11-13T15:04Z
agent: general
description: B2: apply statistical review
background: True
follow_up_to: ses_e2b4246c5ffeY6MLMLYv9urbTk
---
An independent statistical review of your analysis is in: `/Users/mj/Documents/Opencode/cdc26-sort-audit/analyses/review/B2_de_review.md`, with checks in `B2_checks/`. It ran locally on copies of your files, so your folders and jobs were untouched. **Verdict: sound with corrections, three major.** Your core design is correct: pseudobulk, limma-voom with study, the within-study interaction, the paired design and the GSE327289 batch restriction. The reviewer reproduced your microglia result exactly.

Findings that change conclusions:

1. **Microglia without GSE327289 compares two cell types.** GSE327289's immune nuclei are perivascular macrophages (the authors label no microglia; 7,172 PVM). In your pseudobulk, macrophage markers are 2–8 log2 higher there and microglial markers 1–5 lower. For 10 of the 11 genes the AD effect has the opposite sign, not "weaker". In excGSE263468 it is fragile: leaving out any one of three donors gives zero genes. Without GSE327289, all microglia genes keep their sign. **Fix:** take GSE327289 out of the microglia class, or split it, and report its macrophages separately.
2. **Chemistry in ALL (174 GABAergic, 518 glutamatergic genes) is Drop-seq against 10x v2, in 8 donors.**
   - Only 5 AD and 3 controls enter the test. For every AD donor the non-v3 material is Drop-seq; for 2 of 3 controls it is 10x v2.
   - The effects correlate 0.90–0.92 with a pure v2 − Drop-seq contrast from three other donors.
   - Region also differs within 6 of the 8 donors, and depth ratios run from 0.3 to 330.
   - 56 relabellings is the floor.

   Not AD biology.
3. **Inhibitory neurons without GSE263468 should read "not assessable".** The study rule asks only for ≥1 gene at FDR < 0.05, which random pseudo-studies reach 1–48% of the time (17–45% for GABAergic neurons in ALL). The same reasoning undercuts "lost precision, not a different effect" for endothelial, pericyte and fibroblast cells.
4. **The replication check mostly measures data share.** Fibroblasts have no significant genes yet r up to 1.00, and study leave-outs track the study's count share (Spearman 0.70–0.73). **Fix:** use the half-against-half agreement you already compute, or drop the check for study rows.

Also:
- Limma's nominal interaction FDR is too optimistic here. Add a false-discovery estimate: mean null count ÷ observed.
- Label the pseudo-study P as a check added afterwards.
- Say that the endothelial, pericyte, fibroblast and T-cell findings rest mostly on one sorted study with 7 controls.

**Do this:**
- Apply the corrections to `report.md`, `methods.md` and the tables. Rerun only what is cheap, locally or with small jobs.
- Let the pending ALL job finish. Read its glutamatergic chemistry result in light of finding 2.
- Keep version 1 under `superseded/`, log each change, and put any disagreements in a reply section.
- Copy the final tables locally and update `tables/README.md`, because the report reads them.

Hand back with what changed in the conclusions.
