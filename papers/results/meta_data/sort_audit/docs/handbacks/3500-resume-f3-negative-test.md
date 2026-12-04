---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 3500
received: 2026-11-13T13:45Z
agent_session: ses_e2b480474ffeOgsYSCgUc1vZ2j
state: completed
description: Resume F3 negative test
---
<subagent sessionID="ses_e2b480474ffeOgsYSCgUc1vZ2j" state="completed" description="Resume F3 negative test">
The NeuN-sorted fraction of GSE263468 does contain non-neurons: about 0.7–0.8% of its 259,454 nuclei by each team's labels, mostly astrocytes and oligodendrocytes. The sort still depleted non-neurons about 60-fold, well past the tenfold check. Everything below uses A13's class tables and the rule that a neuron of unknown type counts as on-target. The full status job (63973544) was still running when I wrote this, so its two sensitivity analyses are not in the report yet.

| Labelling | Off-target % of all sorted nuclei (Korn-Graubard 95%) | Sorted ÷ unsorted within donor (95% t, 41 donors) | Tenfold check | Classes that clear the detection rules |
|---|---|---|---|---|
| Custom team, curated | 0.82 (0.57–1.16), 2,140 nuclei | 0.018 (0.014–0.024) | passes | astrocytes P, microglia P; 10x also oligodendrocytes P, precursors P |
| Custom team, MapMyCells per cell | 1.46 (1.13–1.85) | 0.055 (0.042–0.071) | passes | none pooled (below its own false-positive level); 10x: astrocytes P, oligodendrocytes P |
| fable5.1, curated | 0.70 (0.47–1.01) | 0.016 (0.012–0.020) | passes | astrocytes P, microglia P |
| clawbio, curated | 0.71 (0.47–1.03) | 0.016 (0.013–0.021) | passes | astrocytes P, microglia P |
| All three curated teams agree on the class | 0.69 (0.46–1.00), 1,784 nuclei, 42 of 46 donors | – | – | – |
| Teams + F2 labels for nuclei their QC dropped | 0.91–0.94 | 0.021–0.023 | passes | astrocytes, oligodendrocytes, microglia |
| Azimuth (ours, no metadata) | 0.41 (0.27–0.61) | 0.021 (0.016–0.027) | passes | astrocytes, oligodendrocytes, microglia, all P (but it undercounts glia here) |
| F2 MapMyCells (no metadata) | 1.68 (1.33–2.10) | 0.062 (0.048–0.081) | passes | 10x: astrocytes P, oligodendrocytes P |
| Teams' CellTypist labels (6) | 3.2–8.8 | 0.12–0.25 | **fails** | not usable as a measure |
| Authors (comparator) | 0.86 (0.59–1.20) | 0.019 (0.014–0.024) | passes | – |

P means a protocol-level claim: the lower interval limit is above that labelling's false-positive level.

- **Marker evidence (F7's data) reconciles the labellings.** Whichever labelling leads, 0.58–0.72% of sorted nuclei are confirmed non-neuronal single nuclei: about 740–810 astrocytes, 525–650 oligodendrocytes, 120–170 microglia and 100–120 precursors. Another 0.06–0.17% are hybrids, possibly doublets. MapMyCells' extra calls are mostly not confirmed (0.53–0.68% of sorted nuclei).
- **Astrocytes and microglia clear every rule that can be run.** Oligodendrocytes and precursors clear all but one: agreement with Azimuth, which leaves most of them unplaced in this dataset because of its gene gaps. MapMyCells agrees on 96% of them.
- **Precursors rest on a weak marker panel.** Only three genes, two of them detected in 14–22% of all nuclei.
- **RBFOX3 (NeuN):** the confirmed non-neuronal nuclei are RBFOX3-negative, as true glia should be. 4.4% (3.1–6.1) have any count, against 73% of sorted neurons and 66% expected at their depth if they carried it like neurons. Unconfirmed MapMyCells calls carry it at nearly the neuronal rate (39%), so those are misclassified neurons. This is mRNA; the sort gate is NeuN protein.
- **One weak sort:** donor D91's sorted fraction is 8–9% non-neuronal under every labelling except Azimuth (5.1%), only about 7-fold depleted. No pooled interval is suppressed by it.
- **The team labels lean on shared method.** The curated labels could see the sort column and are smoothed over clusters; their 98% agreement with each other and with the authors is partly shared method.
- **Interval coverage:** a no-data simulation found the brief's Korn-Graubard interval covers 86–94% rather than 95% with unequal donor sizes. A bias-reduced version is printed beside every headline interval.

**GSE327289.** This checks the authors' selection of vascular and immune nuclei, not the sort. With microglia counted alongside the perivascular macrophages (the teams' labels can't separate them), 1.7–4.0% of the 37,265 nuclei fall outside the selection by each team. That is mostly astrocytes, in most donors. Marker evidence confirms fewer than 0.3% of these as single astrocytes; most are hybrids or unconfirmed. The teams also disagree on which nuclei they are: two pick from the authors' "Fibroblasts", the other two from the authors' "Unknown". With microglia counted as off-target the shares are 3.7–21.9%, which mostly reflects that naming question. There is no unsorted control here, so no false-positive level.

**What I ran:**
- Every analysis ran as Slurm jobs on NEMO, all logged.
- The label analysis was run on F1's provisional mapping, then again on A13's. On the sorted fraction the team numbers did not change at all. In GSE327289, 5,773 of the custom team's MapMyCells microglia moved to other myeloid.
- The neuron rule moved 2,843 Azimuth, 101 fable5.1 and 30 custom sorted nuclei to on-target.
- Also run: the per-cell marker statuses, the RBFOX3 cross-tabulation, the GSE327289 extras and the interval simulation.
- Every threshold was fixed before the number it affects, except the A13 tables and the neuron rule, which came from you after results were seen. Both versions are kept.

**What I inferred:** that the vascular calls are classifier false positives, that Azimuth's shortfall comes from the dataset's gene gaps, and that donor D91's sort was weak.

**What was left out:**
- Clustering and differential expression for the marker rule (only its marker-evidence part was run).
- The spike-in detection limit, and the synthetic-doublet and ambient-RNA artefact tests.
- A false-positive level, cross-labelling agreement and new cell typing for GSE327289.
- The comparison against unsorted studies and the 1/99 and 10/90 quantile settings: job 63973544 was still running, output to `out/a13/status_full/`.

Everything is in `/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/negative/`, and the same on NEMO under `results/sort_audit/fasttrack/negative/`:
- REPORT.md
- THRESHOLDS.md
- tidy/ (with its own README)
- f1_provisional/
</subagent>
