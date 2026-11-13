---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4297
received: 2026-11-13T15:04Z
agent_session: ses_e2aa0278bffeb8PKnBvi77K502
state: completed
description: BS2 statistical review of B2
---
<subagent sessionID="ses_e2aa0278bffeb8PKnBvi77K502" state="completed" description="BS2 statistical review of B2">
I've written the review of B2 to `analyses/review/B2_de_review.md`, with the checking scripts and their outputs in `analyses/review/B2_checks/`.

**Verdict: sound with corrections, and three of them are major.** The core analysis is correct: donor pseudobulk, limma-voom with study as a covariate, the within-study interaction design, the paired within-donor design and the GSE327289 batch restriction. But neither "matters" verdict means what the report says, and the chemistry signal comes from the sequencing technology, not from Alzheimer's disease.

**What I ran:** everything locally on copies of B2's files, with the same limma and edgeR versions B2 used. Nothing ran on NEMO, and B2's folders and its running job were left alone. I reproduced B2's microglia interaction exactly (11 genes in the pool without GSE263468, 25 in ALL). I read the review of the ALL pool's interim results; its three pending classes (glutamatergic neurons, oligodendrocytes, OPCs) are covered only where outputs already existed.

## Findings that change a conclusion

1. **Microglia without GSE327289: those nuclei are perivascular macrophages, not microglia.** Verified.
   - GSE327289's own authors label no microglia. Their immune cells are "PVM" (7,172 nuclei). In the pseudobulk, macrophage markers are 2–8 log2 higher and microglial markers 1–5 log2 lower than in the other studies.
   - So the 11–25 "interaction" genes compare the AD effect in two different cell types. The AD effect in GSE327289 is not "weaker" for C3 and SPP1, as the report says: for 10 of the 11 genes it has the opposite sign.
   - In the pool without GSE263468 the result is fragile: leaving out any one of three donors gives zero genes. In ALL it is stable (15–35 genes).
   - Without GSE327289, all 297 (or 341 in ALL) microglia genes keep their sign. So "GSE327289 changes the microglial findings" overstates it.
   - Fix: take GSE327289 out of the microglia class (or split the class) and report its macrophages separately.

2. **The chemistry signal in ALL (174 GABAergic genes, 518 glutamatergic) is a Drop-seq versus 10x v2 difference in eight donors.** Verified.
   - Only 5 AD and 3 control donors enter the test, though the report's table shows the 24/16 and 25/17 halves.
   - For every AD donor, the non-v3 material is Drop-seq. For two of the three controls it is mostly 10x v2.
   - The interaction effects correlate 0.90–0.92 with a pure v2 − Drop-seq contrast from three donors outside the analysis, with 98–99% of genes agreeing in sign.
   - Region also differs within 6 of the 8 donors, and the depth ratio of the two library sets ranges from 0.3 to 330.
   - With 8 donors there are only 56 possible relabellings. The glutamatergic P value is the lowest one achievable. Neither class's result should be read as AD biology.

3. **The inhibitory-neuron "matters" (leaving out GSE263468) does not stand.** Verified from B2's tables.
   - For study rows the rule only asks for at least one gene at FDR < 0.05. B2's own random pseudo-studies reach that 1–48% of the time, and 17–45% for GABAergic neurons in ALL.
   - The two genes cannot be checked against any null, and the shortfall in agreement reflects GSE263468 holding 54% of the class's counts.
   - It should read "not assessable".
   - The same reasoning undercuts the report's sentence "lost precision, not a different effect" for endothelial cells, pericytes and fibroblasts.

4. **The replication check mostly measures how much of the data a subset holds.**
   - Fibroblasts have no significant genes, yet their subsets correlate up to r = 1.00 with the full data.
   - For study leave-outs, the shortfall tracks the left-out study's share of the counts (Spearman 0.70–0.73).
   - Fix: compare the two halves with each other (B2 already computes this), or drop the check for study rows.

## Answers to the other questions

- **Interaction nulls and the gene count.** Relabelling within study × condition is a valid null, though only approximate for the interaction alone. In 75% of the null sets, random relabellings give at least one false gene more than 5% of the time, so limma's nominal interaction FDR is too optimistic here. Counting genes against the 95th percentile is legal but fragile. A false-discovery estimate (mean null count ÷ observed count) would be more useful.
- **The pseudo-study null.** It only tests whether a study differs from random donor mixtures, not whether it differs more than a typical study would. Being added after the first results moved no verdict, because the rule never used it. The report's "P = 0.02" should be labelled as a check added afterwards.
- **GSE327289 batch restriction.** Sound. 200 of the 201 remaining endothelial genes were already among the 624, which is what removing batch genes looks like. But the endothelial, pericyte, fibroblast and T cell findings are mostly this one sorted study with 7 controls, and the report should say so.

**Suspected, not checked:** a flag's main effect makes the relabelling null approximate; the swap null for library flags is not fully depth-matched; part of the pooled microglia signature may be driven by macrophages; minimum detectable effects and the expected number of chance "matters" verdicts were not computed.
</subagent>
