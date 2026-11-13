---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4417
received: 2026-11-13T15:17Z
agent_session: ses_e2b4218cbffeJYv2Gd7gMxGD2i
state: completed
description: B3: GSE327289 microglia are PVM
---
<subagent sessionID="ses_e2b4218cbffeJYv2Gd7gMxGD2i" state="completed" description="B3: GSE327289 microglia are PVM">
I've added the wording to `report.md`. The GSE327289 result itself is unchanged and still not separable from study. I refitted nothing; this changes only how the result is read.

**Beside the result (section 2.1, after the Reading paragraph):**
> **GSE327289's "microglia" are plausibly perivascular macrophages.** The authors label no microglia in GSE327289: their immune nuclei are "PVM" (7,172 nuclei). In pseudobulk, their macrophage markers are 2–8 log2 higher and their microglial markers 1–5 log2 lower than in the other studies (B2's review). All three labellings put these nuclei in "microglial cell (incl. PVM)" (custom: 7,655 nuclei, all "Microglia-PVM", a class that does not separate the two). The opposite AD effect therefore plausibly compares perivascular macrophages in GSE327289 with microglia elsewhere. It remains not separable from study.

**In "In short" (the GSE327289 bullet, before its last sentence):**
> Its "microglia" are plausibly a different cell type. The authors label no microglia: their immune nuclei are perivascular macrophages, with macrophage markers 2–8 log2 higher and microglial markers 1–5 log2 lower than in the other studies (B2's review). So the reversal may reflect what is being counted rather than a different AD response. It is one study, so this cannot be told apart from a study effect.

**Also, so the report stays consistent:** I added one clause to the hand-back's GSE327289 item: "Its immune nuclei are plausibly perivascular macrophages, not microglia (B2's review)." Remove it if you want the change limited to the two places you named.

**What I checked locally:** all three teams' labels put these nuclei in the combined microglia/PVM class. Custom's are all "Microglia-PVM", a class that can't tell the two cell types apart. So the class name in my tables hides the difference rather than contradicting the review.

**What I took from B2's review without checking:** the authors' "PVM" label and the marker differences. The authors' labels aren't in my per-nucleus tables, and I didn't rerun the pseudobulk.

The step is logged in `actions_reasons_log.txt`. `report.md` and the log are synced to NEMO, and their md5 sums match.
</subagent>
