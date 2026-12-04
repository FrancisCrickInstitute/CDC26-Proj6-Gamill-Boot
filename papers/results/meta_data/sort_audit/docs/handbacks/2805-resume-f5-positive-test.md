---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 2805
received: 2026-11-13T13:04Z
agent_session: ses_e2b478edeffe0Wo56kipyxXFo6
state: completed
description: Resume F5 positive test
---
<subagent sessionID="ses_e2b478edeffe0Wo56kipyxXFo6" state="completed" description="Resume F5 positive test">
**The NeuN sort captured almost every kind of neuron evenly, with one exception: chandelier cells came through at about a third of the rate of the median subclass.** All excitatory subclasses were captured evenly. Four other interneuron subclasses were captured at about 70–75%, a real shortfall but within the twofold margin. The result holds with the other teams' labels and with F2's.

## Positive control: passed
In the 10x stratum (26 paired units, 21 donors), each glial class came out depleted against neurons well beyond the tenfold line, with every upper 95% limit past it:

| Class | Depletion | 95% interval |
|---|---|---|
| Oligodendrocytes | 156-fold | 109 to 221 |
| Oligodendrocyte precursors | 62-fold | 48 to 79 |
| Microglia | 54-fold | 28 to 105 |
| Astrocytes | 37-fold | 22 to 60 |

It also passes at 500 genes and with all three other labellings. The Drop-seq stratum fails its own control for precursors (7.5-fold with the custom team's labels, 5.7-fold with F2's), so Drop-seq results are description only.

## Paired comparison, 10x (custom team's per-cell MapMyCells subclasses)
Relative capture is against the abundance-weighted median subclass (L2/3 IT, which is 1.00 by definition). Verdicts use the twofold margin, Benjamini-Hochberg, and require the t and jackknife intervals to agree.

| Subclass | Relative capture | 95% t interval | 95% jackknife | Verdict |
|---|---|---|---|---|
| **Chandelier** | **0.34** | 0.26 to 0.44 | 0.25 to 0.46 | **depleted** (at most 30% kept) |
| Sncg | 0.68 | 0.53 to 0.88 | 0.50 to 0.92 | captured |
| Pax6 | 0.70 | 0.55 to 0.88 | 0.54 to 0.91 | captured |
| Vip | 0.71 | 0.63 to 0.81 | 0.60 to 0.84 | captured |
| Sst | 0.75 | 0.66 to 0.86 | 0.64 to 0.89 | captured |
| Lamp5 | 0.91 | 0.82 to 1.00 | 0.82 to 1.01 | captured |
| Pvalb | 0.95 | 0.88 to 1.02 | 0.87 to 1.03 | captured |
| Lamp5 Lhx6 | 0.99 | 0.88 to 1.11 | 0.88 to 1.11 | captured |
| Nine excitatory subclasses | 0.98 to 1.13 | all within 0.74 to 1.48 | | captured |
| Sst Chodl | | | | not assessable |

- **Four of these are below even capture but within the margin:** Sncg, Pax6, Vip and Sst (q ≤ 0.017 against even capture).
- **Inhibitory neurons as a whole:** 0.79 (0.75 to 0.82).
- **Stability:** no verdict changes under the other summary references, at 500 genes, or with the probability cut. One exception: Sncg becomes "estimators disagree" at 500 genes. Chandelier also comes out at 0.34 in frontal units alone.
- **F2's labels** cover every nucleus and give the same result: Chandelier 0.35, every verdict the same. It is the same tool and reference, so not an independent check.
- **fable5.1 and clawbio** have no Chandelier label. They call 80–92% of these cells Pvalb, and their Pvalb comes out at 0.85 and 0.87. Folding a subclass at 0.34 into Pvalb predicts 0.87, so their labels are consistent with the loss but cannot confirm it by name. Vip, Sst and Lamp5 agree within 0.06.
- **The null:** every one of the 26 units with two unsorted libraries is Drop-seq, so the 10x stratum has no null. In the 18 usable Drop-seq units (15 donors), all subclasses fall between 0.77 and 1.21 and no interval excludes 1.
- **Classifier confidence** does not differ between fractions for any subclass (all within ±0.012).
- **By pathology group (an estimate only):** Chandelier, Vip, Sncg and Pax6 are captured less in high-pathology donors. Chandelier is at about 0.24 there. The same direction appears in all four labellings, but nothing survives BH.
- **Which subclasses are present:** coverage 0.93 (jackknife 0.89 to 0.97), Jaccard 0.92 (0.88 to 0.95). The only subclass on one side is Chandelier. It falls below the presence threshold after thinning, although 599 sorted nuclei carry the label.

## What the pool comparison adds
I compared frontal 10x nuclei against three unsorted studies (GSE243292, GSE284141, GSE303823). With K = 3, the smallest attainable p is 0.25, so no significance is claimed.

- **Five subclasses** come out "lower, outside the range and beyond the margin": Sst Chodl, Chandelier, L5 ET, Pax6, Sncg.
- **Only Chandelier is a sort effect.** GSE263468's own unsorted fraction sits at −0.05 log2 there, against −1.59 for the sorted fraction. That matches the paired −1.57.
- **The other four are study effects.** The study's own unsorted fraction deviates the same way, by −0.72 to −1.46.
- **Known-answer test:** one true positive, four false positives, no misses. The pool deviations correlate with the paired result at 0.64. Study effects (median 0.42 log2) are about three times the gate effects (0.13).
- **Whole composition:** within the range of the unsorted studies (Aitchison distance ranks 2 of 4; weighted Jaccard 0.77 against 0.63–0.81).

A pool comparison alone would have found the real loss and also reported four false ones. Only the internal control tells them apart.

## What I ran, inferred, and left out
- **Ran:** six NEMO jobs (63971452, 63971680, 63971712, 63972993, 63972994, 63973093). The code was first checked on synthetic tables with planted losses, which it recovered. Every threshold is in `RULES.md`, written before any label was read; nothing was changed after seeing results.
- **Inferred, not measured:**
  - that the curated labels' lower Pvalb capture is chandelier cells diluting it;
  - that the high-pathology pattern reflects NeuN staining loss;
  - that Drop-seq estimates are weakened by label error at low depth;
  - that the chandelier loss relates to PVALB-lineage cells falling in NeuN-low gates.
- **Left out:**
  - The crumblr mixed model: the container has neither it nor lme4, and nothing was installed. The "estimators agree" rule used the t and jackknife intervals instead.
  - The label-free neighbourhood check (spec 7.7). Without it, the spec does not allow "missed by the sort": Chandelier is "depleted, label-free check pending".
  - The marker prediction (spec 7.8): left to F6.
  - The spec 7.12 calibrations, so the pool's margin is twofold by default and no prediction interval is given at K = 3.
  - A pool comparison for Drop-seq: no unsorted Drop-seq comparator exists.
  - Whether each pair is one suspension and one sorting session: not checked against the sample sheet.

I did not touch META_DATA.xlsx or Track B's folders.

Everything is in `/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/positive/` and the same folder on NEMO. Start with `REPORT.md`; the full estimates are in `headline_paired_subclass.tsv`.
</subagent>
