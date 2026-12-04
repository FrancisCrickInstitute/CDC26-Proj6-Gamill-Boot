---
session: ses_e2b4ad9c0ffeo78KXCtS1fu0lm
message: 4250
received: 2026-11-13T15:02Z
agent_session: ses_e2af83c6effeUa4WnCvTOCILUX
state: completed
description: BR: include B2 interim, render
---
<subagent sessionID="ses_e2af83c6effeUa4WnCvTOCILUX" state="completed" description="BR: include B2 interim, render">
This is the first render with all five analyses. B4 and B2 are in on interim results and are marked as interim throughout.

- **Files:** `analyses/report/report.html` (2.3 MB) and `analyses/report/report.pdf` (77 pages, 4.1 MB). Both are under the 5 MB push limit.
- **Checks:** all passed. The HTML opens alone with the network blocked, every figure loads, and it references nothing outside itself. The PDF has every figure and table caption, page numbers, a contents page, and nothing cut off. 732 plotted values match their source tables.
- **Done as asked:** B2 is set to `included: true, interim: true` with the 14:50 UTC note. Its full table is Table A.4 in the appendix, beside B3's. Both B2 "matters" verdicts carry a † in the matrix with your two caveats, and the B2 summary line carries the same caveats.

**What the summary now says, one line per analysis:**
- **B1, metadata structure:** the donor is the largest structure in every embedding (4.0% to 23.4% of within-class variance). With the design held fixed, AD explains variance only in ALL custom, where it can't be separated from age, and shows in neighbourhoods only with custom's lighter integration. Sex explains no variance but is a local neighbourhood signal in ALL custom. No cluster is defined by condition, sex, APOE or age, which is what chance gives. Lamp5 is not supported as a gain: relative sparing at most, and it depends on whose labels are used.
- **B4, cell populations (interim):** in excGSE263468, sex, APOE4 and PMI show no detectable effect. Age "matters" by B4's rule, with a †: interim, Harmony only, holds without integration, confounded with tauopathy subtype in GSE327289. ALL is still running.
- **B3, composition:** a lower GABAergic share (−0.89 to −0.58 log2) and a higher microglial share (+0.50 to +1.09) in AD, q ≤ 0.034 with every labelling. This is solid for these donors but not established across studies: with study treated as random, 0 of 12 intervals exclude zero. No flag robustly modifies it, and only large modifications could have been detected. The astrocyte shift is a candidate.
- **B2, differential expression (interim):** sex and age show no detectable effect in excGSE263468. In ALL, sex, chemistry, region, sort, APOE4, age and PMI show none, but some cell types there are still running. The only "matters" verdicts are two study leave-outs, each with a †: microglia without GSE327289, and GABAergic neurons without GSE263468, which can't be calibrated.
- **B5, published claims:** whether the claims hold within one value of a flag can't be answered with these claims. 10 of 45 tested claims reproduce under the registry's rule (6 only at an uncorrected threshold), and 40 under the reviewer's claim-level rule. 9 of the 10 can't be split by any flag, and the testable interactions could detect only 1.3 to 4.2 log2.

Three things need watching:
- **Generated lines:** the B2 and B4 summary lines are generated from their verdict files. They follow the verdicts exactly but read mechanically. When the final versions land I'll write them by hand, from the same values.
- **Sort in ALL disagrees between analyses:** B2 shows "no detectable effect" from its paired within-donor test, B4 is still running, and B3 shows "no detectable effect" from the NeuN+ paired test. These are consistent, but B2's verdict there rests on only two cell types.
- **Fixed in the generated text:** "pre-registered rule" now reads "the analysis's rule" for every analysis. Only B4 called its rule pre-registered.

The changes are recorded in `CHANGES.md`.
</subagent>
