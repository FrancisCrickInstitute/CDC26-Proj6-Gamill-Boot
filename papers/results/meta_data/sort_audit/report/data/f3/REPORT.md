# F3: the negative sort test on existing labels (fast track)

Agent F3, 2026-11-13. NEMO: `results/sort_audit/fasttrack/negative/` (current outputs in `out/a13/`). Local: `/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/negative/`. Tables for the integrated report: `tidy/` (index in `tidy/README.md`).

**Class mapping.** Everything below uses A13's label-to-class tables (`decisions/label_to_class/`, C8 readers, `Micro-PVM_1` → other myeloid) and Mrinal's rule that a neuron of unspecified type is on-target in the NeuN-sorted fraction. The earlier results on F1's provisional mapping are in `f1_provisional/`. Section 7 lists what moved; for the NeuN-sorted fraction almost nothing did.

**Question.** Does the NeuN-sorted fraction of GSE263468 contain nuclei that are not neurons, how many, and how sure can we be? The same, in its limited form, for GSE327289.

## Short answer

Yes. By each of the three teams' curated labellings, **0.70% to 0.82% of the 259,454 deposited NeuN-sorted nuclei are not neurons** (1,822 to 2,140 nuclei). Korn-Graubard 95% intervals run from about 0.47% to about 1.16%, over 46 donors.

- **Which classes.** Mostly astrocytes (0.33–0.37%) and oligodendrocytes (0.25–0.31%), then microglia (0.06–0.07%) and oligodendrocyte precursors (about 0.05%). Vascular cells are about 0.01%.
- **Agreement.** All three curated labellings agree on the class of 1,784 of these nuclei (0.69%, in 42 of 46 donors).
- **The nuclei teams' QC dropped.** Labelled by F2's MapMyCells, they raise the share to 0.91–0.94%.
- **Authors.** Their own labels say 0.86%.
- **Marker evidence.** Applied per nucleus (spec 6.4), it gives about **0.6–0.7% confirmed off-target single nuclei** whichever labelling is primary: 0.58–0.66% for the teams, 0.68–0.72% for the per-cell MapMyCells runs, 0.68% for the authors. Another 0.06–0.17% are hybrids (off-target markers with neuronal markers above the range of real glia).
- **RBFOX3.** The confirmed off-target nuclei carry essentially no RBFOX3 (NeuN) mRNA: 4.4% have any count, against 73% of the sorted neurons. They look like true glia that passed the gate, not like misclassified neurons or doublets.
- **Depletion.** Within donor, the sort depleted non-neuronal nuclei about **60-fold** (sorted-to-unsorted ratio 0.016–0.018 by the teams' labels, upper 95% limit at most 0.024). The tenfold positive control is passed with room to spare.
- **Detection.** Astrocytes and microglia clear every detection rule that can be run, with a protocol-level claim. Oligodendrocytes and precursors clear every rule except agreement with Azimuth, which cannot see them well in this dataset (section 3).
- **Donors.** One donor, D91, is the weakest sort by every labelling: 8–9% of its sorted nuclei are not neurons.

**Rules.** Every threshold was written into `THRESHOLDS.md` before the number it affects was seen.

- Sections 11 to 13 were added later (the teams lead; the teams' CellTypist labels; the interval simulation), each before any output of this analysis was opened.
- Section 14 (A13's tables, the unspecified-neuron rule) came from Mrinal after results had been seen; both sets of results are kept.
- No threshold of mine was changed after seeing a result.

**Known in advance and not results:** the authors' labels put 0.86% of the sorted nuclei outside neurons; our Azimuth run put 1.6% "not called neurons" (that figure counts unplaced and other-organ labels, reported separately here).

## 1. GSE263468, NeuN-sorted fraction (denominator: all 259,454 deposited nuclei, 46 donors)

Teams' labellings first, each separately; then where they agree; then our two metadata-free labellings; the authors' labels last, as a comparator.

| Labelling | Off-target n | Off-target % (KG 95%) [bias-reduced KG] | Not in the team's object | Sorted / unsorted ratio within donor (95% t, 41 donors) | Tenfold control | Detected by labels (rules 1, 2, 4): class, donors |
|---|---|---|---|---|---|---|
| **Custom team, curated** | 2,140 | **0.82** (0.57–1.16) [0.56–1.18] | 20,552 (7.9%) | **0.018** (0.014–0.024) | passes | astro 40/46 P, oligo 40/46, micro 33/46. 10x: astro, oligo, OPC, micro, all P. Drop-seq: astro P |
| **Custom team, MapMyCells per cell** | 3,788 | **1.46** (1.13–1.85) [1.12–1.87] | 20,552 (7.9%) | 0.055 (0.042–0.071) | passes | none pooled (below its own floor). 10x: astro 25/25 P, oligo 24/25 P, micro 20/25 |
| **fable5.1, curated** | 1,822 | **0.70** (0.47–1.01) [0.46–1.03] | 25,754 (9.9%) | **0.016** (0.012–0.020) | passes | astro 39/46 P, oligo 39/46, micro 31/46. 10x: astro P, oligo P, OPC, micro. Drop-seq: astro |
| **clawbio, curated** | 1,844 | **0.71** (0.47–1.03) [0.46–1.04] | 23,298 (9.0%) | **0.016** (0.013–0.021) | passes | astro 39/46 P, micro 31/46 (oligo 0.256% against a floor of 0.261%). 10x: astro P, oligo P, OPC P, micro. Drop-seq: astro P |
| Teams' CellTypist per cell (6 labellings) | 8,175–22,929 | 3.2–3.9 (MTG), 8.5–8.8 (PFC) | 7.9–9.9% | 0.12–0.14 (MTG), 0.24–0.25 (PFC) | **fails** | not usable as a measure here (section 4) |
| **All three curated teams agree on the class** | 1,784 | **0.69** (0.46–1.00) | – | – | – | astro 858, oligo 636, micro 144, OPC 120, endo 8, mural 1; 42/46 donors |
| Custom curated + F2 for its QC-dropped nuclei | 2,360 | 0.91 (0.64–1.25) | 0 | 0.021 (0.016–0.027) | passes | astro 40/46 P, oligo 40/46, micro 33/46 |
| fable5.1 + F2 for its QC-dropped nuclei | 2,420 | 0.93 (0.66–1.27) | 0 | 0.022 (0.017–0.027) | passes | astro 41/46 P, oligo 39/46, micro 33/46 |
| clawbio + F2 for its QC-dropped nuclei | 2,444 | 0.94 (0.67–1.28) | 0 | 0.023 (0.018–0.028) | passes | astro 41/46 P, oligo 40/46, micro 33/46 P |
| Ours: Azimuth (no metadata; confidence ≥ 0.5) | 1,071 | 0.41 (0.27–0.61) [0.26–0.62] | 0 (17.9% not placed) | 0.021 (0.016–0.027) | passes | astro 38/46 P, oligo 27/46 P, micro 24/46 P. **Undercounts glia here** (section 4) |
| Ours: F2 MapMyCells (no metadata) | 4,369 | 1.68 (1.33–2.10) [1.32–2.12] | 0 | 0.062 (0.048–0.081) | passes | none pooled (below its own floor). 10x: astro 25/25 P, oligo 24/25 P, micro 21/25 |
| Both metadata-free routes agree on the class | 1,058 | 0.41 (0.26–0.61) | – | – | – | astro 649, oligo 248, micro 107, OPC 14, endo 8, mural 6; 39/46 donors |
| Authors (comparator) | 2,220 | 0.86 (0.59–1.20) [0.58–1.22] | 0 | 0.019 (0.014–0.024) | passes | astro, oligo, OPC, micro (floor zero by construction) |

**How to read it**

- **Off-target**: any of the ten non-neuronal broad classes. `outside_vocabulary`, Azimuth's `unplaced`, and nuclei absent from a team's object are counted separately and are neither on- nor off-target. Unspecified neurons are on-target (section 1.5).
- **KG**: Korn-Graubard on the design-adjusted effective sample size, with donors as clusters (brief section 4). The bias-reduced version in brackets is closer to nominal coverage in our simulation (section 6).
- **Detection** (spec 6.7), from labels alone: rule 1, the share is above the labelling's own false-positive floor; rule 2, at least 30 nuclei (50 to quote a share); rule 4, another labelling calls the same class for most of them. Rule 3 needs marker evidence (section 3).
- **P**: protocol-level claim. The lower KG limit is also above the floor, and the interval is not suppressed for donor concentration.
- **"40/46"**: donors with at least one such nucleus.

**What each number means**

- **Off-target share**: of every nucleus the authors deposited as NeuN-sorted, the fraction a labelling places in a non-neuronal class. The interval is about protocol purity: what the sort would let through for another donor.
- **Ratio**: per donor, the off-target share of the sorted fraction divided by that of the same donor's unsorted nuclei; geometric mean over the 41 donors with both fractions. It is the sort's depletion, with the labelling's sensitivity cancelled.
- **Floor**: the 95th percentile, across donors, of the share of the authors' unsorted neurons that the labelling calls a given glial class. It is what the labelling would report for a perfectly pure sort.

### 1.1 By chemistry (off-target %, KG 95%; denominator all)

| Labelling | 10x (25 donors, 175,399 nuclei) | Drop-seq (37 donors, 84,055 nuclei) | Ratio 10x | Ratio Drop-seq |
|---|---|---|---|---|
| Custom curated | 0.98 (0.59–1.52) | 0.51 (0.35–0.71) | 0.020 (0.014–0.028) | 0.017 (0.013–0.023) |
| Custom MapMyCells | 1.09 (0.70–1.63) | 2.23 (1.96–2.52) | 0.025 (0.018–0.033) | 0.099 (0.080–0.124), point estimate only |
| fable5.1 curated | 0.82 (0.48–1.31) | 0.45 (0.29–0.66) | 0.018 (0.013–0.024) | 0.015 (0.011–0.021) |
| clawbio curated | 0.83 (0.49–1.33) | 0.46 (0.29–0.68) | 0.018 (0.013–0.024) | 0.016 (0.012–0.022) |
| Azimuth | 0.52 (0.30–0.83) | 0.19 (0.14–0.26) | 0.024 (0.016–0.035) | 0.022 (0.015–0.031) |
| F2 MapMyCells | 1.20 (0.79–1.73) | 2.70 (2.37–3.06) | 0.028 (0.021–0.037) | 0.116 (0.095–0.143), **fails** |
| Authors | 1.03 (0.63–1.58) | 0.50 (0.34–0.71) | 0.021 (0.015–0.030) | 0.017 (0.012–0.023) |

- **Curated labels.** They find about twice the off-target share in 10x as in Drop-seq libraries. The unsorted Drop-seq libraries are also less glial (23% against 41% by the same labels), so the depletion ratio is the same in both chemistries (0.015–0.020).
- **Per-cell MapMyCells labels go the other way.** In Drop-seq (about 300 genes per nucleus) their off-target calls are mostly their own false positives: floors of 1.2–1.8% per glial class. Their Drop-seq ratio fails, or only just passes, the tenfold line. The 10x libraries are the stratum to trust for per-cell labels.
- 10x v2 has 6 donors; its intervals are suppressed or flagged for concentration in most labellings (strata `chem:10x_3p_v2`, `chem:10x_3p_v3` in `tidy/offtarget_share.tsv`).

### 1.2 Per class (NeuN-sorted, denominator all, all chemistries; n and % with KG 95%)

| Class | Custom curated | fable5.1 | clawbio | Custom MapMyCells | Azimuth | F2 MapMyCells | Authors |
|---|---|---|---|---|---|---|---|
| Astrocyte | 960: 0.370 (0.249–0.529) | 865: 0.333 (0.216–0.491) | 870: 0.335 (0.217–0.495) | 1,392: 0.537 | 659: 0.254 | 1,521: 0.586 | 971: 0.374 |
| Oligodendrocyte | 813: 0.313 (0.172–0.525) | 658: 0.254 (0.130–0.446)‡ | 664: 0.256 (0.131–0.450)‡ | 1,055: 0.407 | 249: 0.096‡ | 1,077: 0.415 | 853: 0.329 |
| Oligodendrocyte precursor | 150: 0.058 (0.046–0.071) | 123: 0.047 (0.037–0.060) | 138: 0.053 (0.042–0.066) | 603: 0.232 | 16: 0.006‡ | 845: 0.326 | 150: 0.058 |
| Microglia | 193: 0.074 (0.041–0.124) | 148: 0.057 (0.032–0.095) | 156: 0.060 (0.034–0.098) | 187: 0.072 | 118: 0.045 | 232: 0.089 | 222: 0.086 |
| Other myeloid | 0 | 7: 0.003‡ | 0 | 33: 0.013 | 7: 0.003‡ | 69: 0.027 | 0 |
| Lymphoid | 0 | 0 | 0 | 46: 0.018 | 4: 0.002 | 23: 0.009 | 0 |
| Endothelial | 12: 0.005 | 12: 0.005 | 10: 0.004 | 139: 0.054 | 10: 0.004‡ | 171: 0.066 | 7: 0.003‡ |
| Mural | 12: 0.005 | 7: 0.003 | 2: 0.001‡ | 210: 0.081 | 6: 0.002‡ | 311: 0.120 | 17: 0.007 |
| Fibroblast | 0 | 0 | 4: 0.002 | 123: 0.047 | 2: 0.001‡ | 120: 0.046 | 0 |
| Ependymal | 0 | 2: 0.001‡ | 0 | 0 (no such label) | 0 (no such label) | 0 (no such label) | 0 |
| Neuron, type unknown (on-target by rule) | 30 | 101 | 0 | 0 | 2,843 | 0 | 0 |
| outside_vocabulary | 6,602: 2.54 | 6,149: 2.37 | 0 | 0 | 120: 0.05 | 0 | 0 |
| Azimuth unplaced | – | – | – | – | 46,192: 17.80 | – | – |

- ‡ The top donor holds 25–50% of these nuclei, so the interval may under-cover (section 6).
- Classes with zero nuclei have a donor-level upper bound of 6.3% of sorts (1 − 0.05^(1/46)). The cell-level bound, which assumes even spread, is in the tables.
- The per-cell MapMyCells' vascular, lymphoid and other-myeloid calls are not contamination. Their within-donor ratio is 0.6–0.8: sorted about as often as unsorted, which is what a classifier's false-positive rate looks like. None clears its floor, and marker evidence confirms almost none of them (section 3).
- The teams' `outside_vocabulary` nuclei are QC, doublet, mixed and low-quality labels (A13's team table).

### 1.3 Donors

- **Concentration.** The top donor contributes 15–17% of each team labelling's off-target nuclei (top two: 23–25%), so no pooled interval for all classes together is suppressed. Leave-one-donor-out ranges: custom 0.71–0.85%, fable5.1 0.60–0.72%, clawbio 0.60–0.73%.
- **Per-donor shares** by the curated labels: median 0.41–0.50%, maximum 8.1–8.6%. Donors above 1%: 8 of 46 for custom (exact 95% CI 8–31%), 5 of 46 for fable5.1 and clawbio (4–24%). Above 5%: 1 of 46.
- **Donor D91** is that one. Of its 3,681 sorted nuclei, 299–330 (8.1–8.9%) are non-neuronal by every team labelling, both MapMyCells runs and the authors (Azimuth: 189, 5.1%), against 59–64% of its 2,511 unsorted nuclei. Its sort depleted non-neurons only about 7-fold (ratio 0.13–0.14; Azimuth 0.12), against about 60-fold overall.
- Where a class is concentrated (oligodendrocytes: top donor 22–27%), the tables flag it (‡).

### 1.4 The nuclei the teams' QC dropped

| Team | Sorted nuclei dropped | Off-target among dropped, by F2 MapMyCells | Among kept | By Azimuth: dropped | Kept |
|---|---|---|---|---|---|
| Custom | 20,552 (7.9%) | 1.07% (0.64–1.68) | 1.74% (1.37–2.17) | 0.15% | 0.44% |
| fable5.1 | 25,754 (9.9%) | 2.32% (1.51–3.41) | 1.61% (1.27–2.02) | 0.50% | 0.40% |
| clawbio | 23,298 (9.0%) | 2.58% (1.38–4.36) | 1.60% (1.25–2.00) | 0.57% | 0.40% |

- **Custom.** Its QC (mostly a mitochondrial cap) did not remove non-neuronal nuclei preferentially.
- **fable5.1 and clawbio.** Their QC (median-absolute-deviation outliers and doublets) removed them about 1.5 times as often as it removed neurons. So filling the dropped nuclei raises fable5.1 and clawbio more (0.70 → 0.93%, 0.71 → 0.94%) than custom (0.82 → 0.91%).
- **Lower bound.** The deposit itself is after the authors' QC (17,442 nuclei in three doublet clusters, low-gene and high-mitochondrial nuclei removed), so every number here is a lower bound on what the sort let through.

### 1.5 Mrinal's rule: neurons of unspecified type are on-target

Sorted nuclei the rule moves from `outside_vocabulary` to on-target:

- Azimuth: 2,843 (1.10%; 4,922 without a confidence threshold). These are paths under `Neuron` with no class (`Neuron of brain`, `Miscellaneous neuron`, splatter and rhombic-lip neurons, `Neuron of retina`). Paths under `Neuron of retina` account for 3,520 nuclei across all four studies, before the confidence rule.
- fable5.1: 101; custom: 30 (their unresolved-neuron labels).
- clawbio, MapMyCells, CellTypist and the authors: none (every label has a class).

It changes no off-target count; it moves nuclei from "not placed" to "on-target".

## 2. Agreement between labellings on the off-target nuclei (NeuN-sorted, all chemistries)

Of the nuclei labelling A calls off-target and labelling B has labelled, the share B calls the same class:

| A → B | Same class (KG 95%) |
|---|---|
| Custom curated → fable5.1 / clawbio / authors | 98.3% / 98.6% / 98.3% |
| fable5.1 → custom / clawbio / authors | 98.3% / 98.6% / 97.8% |
| clawbio → custom / fable5.1 / authors | 98.0% / 98.1% / 98.1% |
| Curated (each team) → custom MapMyCells / F2 MapMyCells | 95.8–96.0% / 95.3–95.6% |
| Custom MapMyCells → curated teams | 51.3–54.1% |
| **Azimuth → custom MapMyCells / F2 MapMyCells (the two metadata-free routes)** | **97.6% (95.7–98.8) / 96.6% (94.7–98.0)** |
| Custom MapMyCells / F2 MapMyCells → Azimuth | 26.8% / 23.7% |
| Custom MapMyCells → F2 MapMyCells (same taxonomy, different QC and genes) | 86.8% (83.0–90.0) |

- **The curated labellings agree with each other and with the authors on about 98%** of each other's off-target nuclei. They are cluster-smoothed and were made with the sort column visible, from clusters that likely overlap, so this is consistency between them, not independent confirmation.
- **Curated against per-cell.** The curated off-target nuclei are almost all (95–96%) called the same class by the per-cell, metadata-free MapMyCells labels. The reverse fails: MapMyCells calls about twice as many nuclei off-target, and only about half of those are off-target in the curated labels. Section 3 shows that the extra half lacks marker support and carries neuronal RBFOX3.
- **The two metadata-free routes, Azimuth and MapMyCells, agree on 1,058 nuclei** (0.41%, 0.26–0.61%, 39 of 46 donors). These are the candidates that no sort-aware step touched. Azimuth is the limiting route (section 4), so this is a floor, not an estimate.

## 3. Marker evidence: per-cell statuses (spec 6.4) and RBFOX3

From F7's per-nucleus marker fractions. Reference distributions come from unsorted GSE263468 nuclei that both metadata-free classifiers (Azimuth and F2's MapMyCells) place in the same class, matched by chemistry. Quantiles are the spec defaults, 5th and 95th (job 63973433). Each labelling is taken as primary in turn.

| Labelling (primary) | On-target % | **Confirmed off-target single nuclei %** (KG 95%) | Hybrid % | Unsupported % | Unresolved % | Not in object % | Dataset purity bounds % |
|---|---|---|---|---|---|---|---|
| Custom curated | 88.71 | **0.661** (0.436–0.962) | 0.074 | 0.037 | 2.597 | 7.92 | 0.661–3.333 |
| Custom MapMyCells | 90.62 | **0.681** (0.454–0.982) | 0.133 | 0.531 | 0.115 | 7.92 | 0.681–0.929 |
| fable5.1 curated | 87.00 | **0.577** (0.367–0.863) | 0.060 | 0.029 | 2.405 | 9.93 | 0.577–3.043 |
| clawbio curated | 90.31 | **0.581** (0.368–0.873) | 0.062 | 0.032 | 0.035 | 8.98 | 0.581–0.678 |
| Custom curated + F2 fill | 96.55 | 0.683 (0.453–0.987) | 0.088 | 0.080 | 2.603 | 0 | 0.683–3.374 |
| fable5.1 + F2 fill | 96.70 | 0.683 (0.453–0.988) | 0.091 | 0.094 | 2.434 | 0 | 0.683–3.208 |
| clawbio + F2 fill | 99.06 | 0.684 (0.453–0.990) | 0.094 | 0.099 | 0.064 | 0 | 0.684–0.843 |
| Azimuth | 81.74 | 0.352 (0.218–0.539) | 0.033 | 0.008 | 17.870 | 0 | 0.352–18.255 |
| F2 MapMyCells | 98.32 | **0.719** (0.488–1.021) | 0.170 | 0.675 | 0.119 | 0 | 0.719–1.009 |
| Authors | 99.14 | 0.680 (0.450–0.985) | 0.084 | 0.036 | 0.056 | 0 | 0.680–0.820 |

The status columns:

- **Confirmed**: called off-target; that class's markers in the range of real cells of the class; neuronal markers no higher than real glia of that class carry.
- **Hybrid**: off-target markers in range, but neuronal markers above that range. A doublet, or an off-target nucleus with neuronal material.
- **Unsupported**: called off-target, but its markers are below range while neuronal markers are present. A classifier false positive.
- **Unresolved**: not placed, or no rule fits.

The dataset purity bounds run from confirmed (lower) to confirmed + hybrid + unresolved (upper). The upper bound is wide for custom, fable5.1 and Azimuth because their QC, doublet, generic and unplaced labels count as unresolved.

**Confirmed nuclei by class** converge across labellings, except Azimuth:

| Class | Custom | fable5.1 | clawbio | Custom MMC | F2 MMC | Authors | Azimuth |
|---|---|---|---|---|---|---|---|
| Astrocyte | 805 | 739 | 740 | 797 | 806 | 812 | 576 |
| Oligodendrocyte | 623 | 526 | 525 | 624 | 639 | 648 | 213 |
| Microglia | 149 | 119 | 121 | 141 | 169 | 166 | 91 |
| Precursor | 122 | 102 | 116 | 119 | 122 | 122 | 16 |
| Vascular and other myeloid | 17 | 12 | 6 | 86 | 130 | 16 | 18 |

So marker evidence reconciles the labellings. Every route that sees glia in this dataset ends with about 1,500–1,870 confirmed off-target single nuclei (0.58–0.72%). MapMyCells' surplus calls (1.5–1.7% called off-target) are mostly **unsupported** (0.53–0.68%), and its vascular calls are almost all unsupported.

**Detection, status version** (rules 1, 2, 3 marker part, 4; `tidy/status_detection.tsv`):

- **Astrocytes** are detected with a protocol-level claim by every team labelling, the authors' and Azimuth, pooled and in both chemistries: 0.28–0.31% confirmed by the teams (KG about 0.18–0.46%; Azimuth 0.22%) in 37–38 of 46 donors.
- **Microglia** are detected with a protocol-level claim, pooled and in 10x (0.046–0.057% confirmed; 29–32 of 46 donors).
- **Oligodendrocytes** (0.20–0.25% confirmed, 38 of 46 donors) pass rules 1, 2 and the marker rule for every team; **precursors** (0.04–0.05%) pass them for fable5.1 and clawbio, while for custom they also fall below the floor (0.047% against 0.065%). Both fail rule 4: the second classifier for team labels was fixed in advance as Azimuth, which agrees on just 33–38% (oligodendrocytes) and 13–15% (precursors), because it leaves most of them unplaced in this dataset. Per-cell MapMyCells agrees on 96% of the curated oligodendrocytes (section 2), and Azimuth's own oligodendrocyte calls are detected with a protocol-level claim. So oligodendrocytes are contamination by every line of evidence except the one classifier that cannot see them. Precursors rest on a weak marker panel (section 4).
- **Per-cell MapMyCells as primary** fails the marker rule for astrocytes and oligodendrocytes: only 59–67% of its calls are confirmed or hybrid, AUROC 0.80–0.87. Its confirmed nuclei, however, are the same in number as the teams'.

### 3.1 RBFOX3 (NeuN) in the sorted nuclei

From F6's per-cell RBFOX3 counts (`profiles/rbfox3_per_cell.tsv.gz`, all 424,528 nuclei joined; depth = F6's `total_counts_all`); `tidy/rbfox3_by_status.tsv`. Statuses by the custom curated labels; other labellings give the same picture.

| NeuN-sorted nuclei | n | With ≥ 1 RBFOX3 count (KG 95%) | RBFOX3 per 1,000 counts | Expected share detected at 1,000 counts | Expected if they carried RBFOX3 like neurons, at their depth |
|---|---|---|---|---|---|
| On-target (neurons) | 230,160 | 73.2% (67.7–78.3) | 0.674 | 49.0% | – |
| **Confirmed off-target** | 1,716 | **4.4%** (3.1–6.1) | 0.024 | 2.3% | 66.0% |
| Hybrid | 193 | 9.3% (5.6–14.5) | 0.131 | 12.3% | 56.2% |
| Unsupported (F2 MapMyCells as primary) | 1,752 | **39.4%** (35.3–43.7) | 0.583 | 44.2% | 52.3% |
| *Unsorted, confirmed glia (reference)* | 50,940 | 2.7% (2.3–3.2) | 0.014 | 1.4% | 63.0% |

- **The confirmed off-target nuclei are RBFOX3-negative, as true glia should be.** At their own depths, 66% would show RBFOX3 if they carried it like neurons; 4.4% do. By class, sorted astrocytes, oligodendrocytes, microglia and precursors show 3.5–4.8%. They carry somewhat more RBFOX3 than glia of the unsorted fraction (0.024 against 0.014 per 1,000 counts): a little neuronal material, consistent with ambient RNA or a few doublets, at about 1/30 of the neuronal rate. So these nuclei got through the NeuN gate without NeuN mRNA. They are gate impurity, not NeuN-positive glia (mRNA, not protein: see caveats).
- **Hybrids** are intermediate (9–11% detected), as doublets or glia carrying neuronal material would be.
- **The unsupported calls carry RBFOX3 at nearly the neuronal rate** (0.58 against 0.67 per 1,000 counts). They are neurons that MapMyCells misclassified. This independently confirms the status rules.

### 3.2 Sensitivity analyses (job 63973544; `tidy/status_sensitivity.tsv`, `tidy/status_sensitivity_detection.tsv`)

The full status run repeats section 3 with the second reference (unsorted nuclei of GSE243292, GSE303823, GSE284141, GSE138852 and GSE287652 that both metadata-free classifiers place in the same class) and with the status quantiles at 1/99 and 10/90 (spec 6.4, 6.8). Its primary configuration reproduces the primary-only run exactly (0 of 24,780 rows differ).

Confirmed off-target single nuclei, % of all NeuN-sorted nuclei (denominator all, all chemistries):

| Labelling | Internal 1/99 | **Internal 5/95 (primary)** | Internal 10/90 | Pool 1/99 | Pool 5/95 | Pool 10/90 |
|---|---|---|---|---|---|---|
| Custom curated | 0.78 | **0.66** | 0.57 | 0.72 | 0.57 | 0.46 |
| fable5.1 curated | 0.67 | **0.58** | 0.50 | 0.63 | 0.49 | 0.40 |
| clawbio curated | 0.67 | **0.58** | 0.50 | 0.63 | 0.50 | 0.40 |
| Custom MapMyCells | 0.94 | **0.68** | 0.58 | 0.80 | 0.60 | 0.46 |
| F2 MapMyCells | 1.05 | **0.72** | 0.60 | 0.86 | 0.63 | 0.47 |
| Azimuth | 0.40 | **0.35** | 0.30 | 0.38 | 0.32 | 0.27 |

- **The quantiles move the confirmed share in the expected direction.** By the teams' labels it runs from 0.40% at the strictest setting (pool reference, 10/90) to 0.78% at the loosest (internal, 1/99). The pool reference confirms about 15% fewer nuclei than the internal one: the unsorted studies' glia carry less neuronal ambient RNA than glia of the same preparation, so more sorted glia count as hybrids or unsupported against them. This is the effect spec 6.4 anticipated in preferring the internal control. Hybrids stay at or below 0.12% (teams) and unsupported calls at or below 0.08% (teams) in every setting. The per-cell MapMyCells' unsupported share stays at 0.36–0.72%.
- **Verdicts.** Of all detection calls on classes with at least 30 called nuclei, 14 change in at least one setting:
  - Astrocytes stay detected with a protocol-level claim, pooled and in 10x, by every team labelling in all six settings. Only in Drop-seq, at the strictest setting (pool reference, 10/90), do they fail the marker rule (custom, fable5.1, clawbio, Azimuth). There, 63–76 confirmed nuclei remain where the primary had 132–160.
  - Microglia stay detected by the teams in all settings. They lose the protocol-level claim only with the pool reference at 1/99, where the floor rises. The per-cell MapMyCells gains microglia detection in three settings.
  - Oligodendrocytes and precursors for the teams: no change. They fail only rule 4 (Azimuth's agreement) in every setting. Azimuth's own oligodendrocyte detection is lost at pool 10/90.
- **GSE327289** (secondary target set): confirmed nuclei outside the selection are 0.21–0.64% at 1/99, 0.05–0.29% at 5/95 and 0.02–0.15% at 10/90. They stay well under the 1.7–4.0% the labels alone give.

**Nothing in the headline moves.** The off-target shares, the within-donor ratios and the tenfold control do not use the statuses, so they are untouched. Confirmed contamination stays at about 0.4–0.8% of sorted nuclei by every team labelling. Astrocytes are detected at every setting except the strictest one in Drop-seq.

## 4. Caveats that bear on the numbers

- **Teams' labels are not blind and are smoothed.** The curated labels (`cus`, `fab`, `cla`) were made by pipelines that could see the sort column, and they are cluster-majority labels. Scattered off-target nuclei inside neuron clusters vanish, and small mixed clusters are relabelled wholesale. The 98% agreement among them, and with the authors, is partly shared method. The marker-confirmed counts (section 3) do not depend on that.
- **Per-cell labels have a false-positive floor that the curated labels hide.** MapMyCells (both runs) calls up to 1.3% of the authors' unsorted neurons astrocytes, and 0.8–1.1% oligodendrocytes, in the worst 5% of donors, driven by Drop-seq. Its pooled sorted shares sit below that floor; in 10x they clear it.
- **Azimuth undercounts glia in this dataset.** It calls only 15.3% of the unsorted nuclei non-neuronal, where every other labelling and the authors say 35–37%. The rest go to `unplaced` (17.8% of sorted nuclei). This follows the known gene gaps of GSE263468: PLP1, AQP4, SNAP25 and others are nearly absent because the unspliced counts are empty. Its 0.41% is a lower bound. Its depletion ratio (0.021) is unaffected, since sensitivity cancels. It also weakens rule 4 for oligodendrocytes and precursors (section 3).
- **The teams' per-cell CellTypist labels fail the positive control** (ratio 0.12–0.25, above the tenfold line). They call 3–9% of sorted nuclei non-neuronal; as primary, 2–7% of sorted nuclei are unsupported calls. They are reported in the tables and not used as a measure.
- **Marker panels.** F7's panels are pruned per study.
  - In GSE263468 **the precursor panel rests on three genes, VCAN, PCDH15 and LHFPL3** (PDGFRA pruned). PCDH15 and LHFPL3 are detected in 22% and 14% of all nuclei, far more than the 1–3% that are precursors, so the precursor marker fraction carries a high background in neurons. Precursor confirmation is weaker than for the other classes. Precursors that fail to confirm may still be precursors, and the "on-target markers above range" test for them rests on the same background.
  - The other panels lost one gene each (AQP4, PLP1, CLDN5, TMEM119, ACTA2, FOXJ1, NKG7), or two (fibroblast: LUM, COL1A2).
- **RBFOX3 is mRNA; the gate is NeuN protein.** A nucleus can be NeuN-protein-positive with little RBFOX3 mRNA in a shallow profile. The comparison with neurons at the same depth (66% expected) is what makes the result interpretable.
- **Drop-seq depth.** About 300 genes per nucleus. Per-cell labels are unreliable there; the 10x stratum is the one to quote for them.
- **Cells lost to QC.** The deposit is after the authors' QC; the teams then dropped another 7.9–9.9% of sorted nuclei. Section 1.4 accounts for the second step; the first cannot be recovered.
- **Doublets.** The off-target nuclei of the sorted fraction carry 2- to 5-fold fewer counts than the neurons of their library, like the same class in the unsorted fraction. Log2 ratios, custom curated, sorted against unsorted: astrocytes −1.05 against −1.38; oligodendrocytes −1.86 against −1.98; precursors −1.38 against −1.24; microglia −2.29 against −2.30. A neuron–glia doublet would carry more counts than a neuron. Together with the RBFOX3 result and the small hybrid share (0.06–0.17%), doublets explain little of the off-target signal.
- **Interval coverage.** The brief's Korn-Graubard interval under-covers by a few points with unequal donors (section 6).
- **clawbio.** Its labels come from its combined object, not its final object (which did not exist when F1 harvested); F1 checked that the final step does not change them. A13 did not cover clawbio, the CellTypist PFC labels or the authors' labels; F1's classes are used for those (A13 found no authors' class differing from F1).

## 5. GSE327289: the authors' selection, not the sort

The deposit is the authors' computational selection of vascular and immune nuclei from a NeuN−/OLIG2− sort (spec 3.1), so the test asks whether the teams find nuclei outside that selection. It says nothing about the sort.

- There is no unsorted fraction, so there is no false-positive floor and no within-study ratio; detection rules 1 and 4 are not applied.
- Teams' labels only (Mrinal's decision): 37,265 nuclei, 71 donors.
- Statuses use reference nuclei from the unsorted studies, whose panels were pruned differently, so the status numbers are flagged as resting on other studies.

**The target set.** It needed one decision, fixed in advance: the authors' perivascular macrophages (7,240) are on-target and microglia are not.

- The custom team's curated labels call most of the authors' perivascular macrophages microglia (its `cell_state` puts only 154 in its perivascular-macrophage state).
- Its per-cell MapMyCells now puts 6,206 in other myeloid via `Micro-PVM_1`.
- fable5.1 splits them.

So the primary target set mostly measures that naming question. **The secondary set (microglia counted with the perivascular macrophages) is the meaningful one.**

| Labelling | Nuclei labelled (donors) | Outside the selection, microglia on-target, % (KG 95%) | Astrocytes (donors) | Oligodendrocytes | Neurons | Confirmed by markers, % (KG) | Outside, microglia off-target, % |
|---|---|---|---|---|---|---|---|
| Custom curated | 36,958 (71) | **1.72** (1.41–2.08) | 555 (67/71) | 45 | 6 | 0.05 (0.03–0.08) | 21.9 |
| Custom MapMyCells | 36,958 (71) | **2.35** (1.53–3.44) | 764 (59/71) | 69 | 24 | 0.28 (0.13–0.54) | 6.2 |
| fable5.1 curated | 35,245 (71) | **3.98** (2.97–5.21) | 1,251 (69/71) | 222 | 7 | 0.14 (0.02–0.46) | 14.0 |
| clawbio curated | 17,155 (23; AD and control only) | **2.75** (1.74–4.13); 5.98 on its own nuclei | 855 (23/23) | 121 | 50 | 0.29 (0.13–0.57) | 3.7 |
| Teams' CellTypist PFC | 17,155–36,958 | 1.8–2.2 | 564–696 | 22–47 | 39–78 | 0.27–0.28 | 2.2–3.1 |
| Authors | 37,265 | 0 by construction; 2,515 "Unknown" (6.75%) | – | – | – | – | – |

Shares are of all 37,265 deposited nuclei.

- **Astrocytes.** All four team labellings find astrocytes the authors left in their vascular selection: 1.5–3.4% of the deposit, in most donors. Neurons and oligodendrocytes, which the sort itself was meant to remove, are 0.02–0.13% and 0.1–0.6%.
- **Marker evidence confirms few of them.** Against reference astrocytes of the unsorted studies, 16 (custom), 50 (fable5.1), 103 (MapMyCells) and 106 (clawbio) astrocyte calls are confirmed. Most of the rest are hybrids (astrocyte markers with vascular or immune markers above the range of real astrocytes) or unsupported.
- **The teams disagree on which nuclei are astrocytes.** The custom and fable5.1 curated labels call 425 and 876 of the authors' "Fibroblasts" astrocytes. clawbio (810 of the 1,464 it labels) and the custom team's MapMyCells (726) find theirs mostly among the authors' "Unknown" nuclei. Pairwise, the share of one curated team's astrocytes that another also calls astrocyte ranges from 6% to 60%. The authors' "Unknown" cluster is heterogeneous by every labelling: astrocyte-like, mural, endothelial, myeloid and lymphoid nuclei.
- **So the selection holds a few percent of nuclei outside its stated target, astrocytes above all**, by every team's labels (1.7–4.0%). Fewer than 0.3% are marker-confirmed single astrocytes, and the nuclei behind the number differ between teams. Intervals rest on 71 donors (clawbio 23).

## 6. How far to trust the intervals (simulation, no data)

`sim_intervals.py` (job 63971681; `results/sim/interval_coverage.tsv`) is the simulation spec 6.6 asks for. Donor sizes are like this fraction (lognormal, 15–46 donors) and true fractions 0.2–2%:

| Scenario (30–46 donors) | Korn-Graubard (brief) coverage | Bias-reduced KG coverage |
|---|---|---|
| Contamination spread evenly | 0.91–0.94 | 0.97 |
| Dispersed between donors | 0.86–0.93 | 0.93–0.98 |
| One donor carries half | 0.83–0.86 | 0.88–0.90 |
| A quarter of donors carry it | 0.98–0.99 | 1.00 |

- The brief's interval, used for the headline, is a few points short of 95% with unequal donor sizes.
- The bias-reduced Satterthwaite version, printed beside it, is close to nominal and about a quarter wider.
- Neither protects against one donor carrying most of the contamination. The fixed 0.5 top-donor suppression rule caught only a third of those cases, so a second flag (‡, top donor above 25%) was added before any output was opened (THRESHOLDS section 13).

## 7. What moved from F1's provisional mapping to A13's (`tidy/what_moved_f1_to_a13.tsv`)

**NeuN-sorted fraction.**

- Every team curated off-target count is unchanged (custom 2,140; fable5.1 1,822; clawbio 1,844), and so is the authors'.
- Moves:
  - Unspecified neurons to on-target: Azimuth 2,843, fable5.1 101, custom 30.
  - `Micro-PVM_1` from microglia to other myeloid: custom MapMyCells 18, F2 30, CellTypist MTG 1–4.
  - Azimuth paths stopping at `Macrophage` from other myeloid to outside: 41. Azimuth's off-target total goes from 1,112 to 1,071 (0.43% → 0.41%).
- The metadata-free agreement set goes from 1,099 to 1,058; Azimuth → MapMyCells agreement rises from 93.9–94.7% to 96.6–97.6%.
- Detection calls are unchanged except that microglia lose one donor in some labellings.

**Unsorted fraction.** Azimuth's other myeloid falls from 1,198 to 212, and 2,785 unspecified neurons appear. Azimuth's unsorted off-target share goes from 15.9% to 15.3%; its ratio stays 0.021.

**GSE327289.**

- Custom MapMyCells: 5,773 nuclei move from microglia to other myeloid, so its primary-set share falls from 21.7% to 6.2%.
- Custom curated: 154 move (perivascular-macrophage state).
- CellTypist MTG: 2,000–4,800 move.
- The secondary-set shares are unchanged.

## 8. What was run, what was inferred, what was left out

**Run** (NEMO jobs, all in `actions_reasons_log.txt`). Inputs: F1 table v2 (md5 ec285d08…), F2 labels (md5 d7278f61…), F7 evidence (sha256 33b268cb…), F6 RBFOX3, A13 tables (md5 d4334d2b…, 571fc234…, fa80be5c…).

| Step | Jobs | Note |
|---|---|---|
| Smoke tests | 63971629, 63971630 | |
| Simulation | 63971681 | |
| Label analysis, F1 mapping | 63973191 | provisional |
| Status, primary configuration, F1 mapping | 63973286 | provisional |
| Label analysis, A13 | 63973395 | current |
| Status, primary configuration with per-cell output, A13 | 63973433 | current |
| GSE327289 extras | 63973235 (F1), 63973397 (A13) | |
| RBFOX3 | 63973438 | |
| Tidy extracts and tables | 63973204, 63973255, 63973332–3, 63973398, 63973434, 63973439–40 | |
| What moved | 63973442 | |
| Superseded or cancelled before output was used | 63971824, 63973095, 63973193, 63973253, 63973396 | |
| Full status (second reference, quantile sensitivity), A13 | 63973544 | COMPLETED 00:40:58, exit 0; `out/a13/status_full/`; section 3.2 |

**Inferred, not measured.**

- That the per-cell MapMyCells' vascular and lymphoid calls are false positives: from ratios near 1, floors above the sorted share, and marker and RBFOX3 evidence.
- That Azimuth's low share reflects the gene gaps: from its 15% in unsorted nuclei.
- That donor D91's sort was weak: one donor, all labellings agree.
- That the confirmed off-target nuclei passed the gate as whole glial nuclei: from marker, RBFOX3 and depth evidence together, not from the sort itself.

**Left out.**

- Rule 3's clustering and differential expression (only its marker-evidence part is run).
- The detection limit by spike-in resampling (spec 6.6 item 3), and the synthetic-doublet and ambient artefacts (6.6 item 4).
- Clustering and description of the unresolved nuclei.
- The Rogan-Gladen correction (excluded by the spec).
- For GSE327289: no floor, no rules 1 and 4, no new cell typing (by decision).

## Files

- `THRESHOLDS.md`: every rule, with when it was fixed and why.
- `tidy/` (index in its README): the tables for the integrated report, including `status_counts.tsv`, `status_detection.tsv`, `rbfox3_by_status.tsv` and `what_moved_f1_to_a13.tsv`.
- `results/a13/`: raw outputs and `tables_labels.md` and `tables_status.md` (every table, all labellings and strata).
- `f1_provisional/`: the same on F1's provisional mapping, with that version of this report.
- Scripts:
  - `f3_stats.py`: intervals; `wilson`, `clopper_pearson` and `donor_design` copied from the celltype-concordance skill.
  - `f3_io.py`: loading, categories, A13 readers.
  - Analyses: `f3_negative.py`, `f3_status.py`, `f3_rbfox3.py`, `f3_gse327289_extra.py`, `sim_intervals.py`.
  - Tables: `f3_tidy.py`, `f3_tables.py`, `f3_what_moved.py`.
  - Testing: `make_synthetic.py`, `test_f3.py`.
  - Job wrappers: `run_step.sh`, `run_py.sh`, `run_tidy.sh`, `run_rbfox3.sh`, `make_tables.sh`, `common_env.sh`.
  - Log: `actions_reasons_log.txt`.
