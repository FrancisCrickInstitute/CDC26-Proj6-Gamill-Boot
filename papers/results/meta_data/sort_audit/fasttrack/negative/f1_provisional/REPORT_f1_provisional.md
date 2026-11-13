# F3: the negative sort test on existing labels (fast track)

Agent F3, 2026-11-13. NEMO: `results/sort_audit/fasttrack/negative/`. Local: `/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/negative/`.

**Question.** Does the NeuN-sorted fraction of GSE263468 contain nuclei that are not neurons, how many, and how sure can we be? The same, in its limited form, for GSE327289.

**Short answer.** Yes. By each of the three teams' curated labellings, **0.70% to 0.82% of the 259,454 deposited NeuN-sorted nuclei are not neurons** (1,822 to 2,140 nuclei; Korn-Graubard 95% intervals from about 0.47% to about 1.16%). They are mostly astrocytes (0.33–0.37%) and oligodendrocytes (0.25–0.31%), then microglia (0.06–0.07%) and oligodendrocyte precursors (about 0.05%); vascular cells are about 0.01%. All three teams agree on the class of 1,784 of them (0.69%, 42 of 46 donors). Counting the sorted nuclei that the teams' QC dropped, labelled by F2's MapMyCells, the share rises to **0.91–0.94%**. The authors' own labels say 0.86%. Within donor, the sort depleted non-neuronal nuclei about **60-fold** (sorted-to-unsorted ratio 0.016–0.018 by the teams' labels, upper 95% limit at most 0.024), so it passes the tenfold positive control with room to spare. Astrocytes clear every detection rule that can be run, in both chemistries. Oligodendrocytes, precursors and microglia clear them in the 10x libraries. One donor (D91) is the weakest sort by every labelling: 8–9% of its sorted nuclei are not neurons.

**Rules.** Every threshold was written into `THRESHOLDS.md` before the number it affects was seen; sections 11 to 13 were added later (Mrinal's decision that the teams' labels lead, the teams' CellTypist labels, the interval simulation), each before any output of this analysis was opened. Nothing was changed after a result was seen.

**Known in advance and not results:** the authors' labels put 0.86% of the sorted nuclei outside neurons; our Azimuth run put 1.6% of them "not called neurons" (that figure counts unplaced and other-organ labels, which are reported separately here).

## 1. Headline: GSE263468, NeuN-sorted fraction (denominator: all 259,454 deposited nuclei, 46 donors)

Teams' labellings first, each separately; then the agreement between them; then our two blind labellings; the authors' labels last, as a comparator.

| Labelling | Off-target n | Off-target % (KG 95%) [bias-reduced KG] | Not in the team's object | Sorted / unsorted ratio within donor (95% t, 41 donors) | Tenfold control | Classes detected (rules 1, 2, 4), donors |
|---|---|---|---|---|---|---|
| **Custom team, curated** | 2,140 | **0.82** (0.57–1.16) [0.55–1.18] | 20,552 (7.9%) | **0.018** (0.014–0.024) | passes | astro 40/46 P, oligo 40/46, micro 33/46. 10x: astro, oligo, OPC, micro (all P). Drop-seq: astro P |
| **Custom team, MapMyCells per cell** | 3,788 | **1.46** (1.13–1.85) [1.12–1.87] | 20,552 (7.9%) | 0.055 (0.042–0.071) | passes | none pooled (all below its floor). 10x: astro 25/25 P, oligo 24/25 P, micro 21/25 |
| **fable5.1, curated** | 1,822 | **0.70** (0.47–1.01) [0.46–1.03] | 25,754 (9.9%) | **0.016** (0.012–0.020) | passes | astro 39/46 P, oligo 39/46, micro 31/46. 10x: astro P, oligo P, OPC, micro. Drop-seq: astro |
| **clawbio, curated** | 1,844 | **0.71** (0.47–1.03) [0.46–1.04] | 23,298 (9.0%) | **0.016** (0.013–0.021) | passes | astro 39/46 P, micro 31/46 (oligo 0.256% against a floor of 0.261%). 10x: astro P, oligo P, OPC P, micro. Drop-seq: astro P |
| Teams' CellTypist per cell (6 labellings) | 8,175–22,929 | 3.2–3.9 (MTG), 8.5–8.8 (PFC) | 7.9–9.9% | 0.12–0.14 (MTG), 0.24–0.25 (PFC) | **fails** | not usable as a measure here (section 4) |
| All three curated teams agree on the class | 1,784 | **0.69** (0.46–1.00) | – | – | – | astro 858, oligo 636, micro 144, OPC 120, endo 8, mural 1; 42/46 donors |
| Custom curated + F2 for its QC-dropped nuclei | 2,360 | 0.91 (0.64–1.25) | 0 | 0.021 (0.016–0.027) | passes | astro 40/46 P, oligo 40/46, micro 34/46 |
| fable5.1 + F2 for its QC-dropped nuclei | 2,420 | 0.93 (0.66–1.27) | 0 | 0.022 (0.017–0.027) | passes | astro 41/46 P, oligo 39/46, micro 34/46 |
| clawbio + F2 for its QC-dropped nuclei | 2,444 | 0.94 (0.67–1.28) | 0 | 0.023 (0.018–0.028) | passes | astro 41/46 P, oligo 40/46, micro 34/46 P |
| Ours: Azimuth, blind (confidence ≥ 0.5) | 1,112 | 0.43 (0.28–0.63) [0.27–0.64] | 0 (18.9% not placed) | 0.021 (0.016–0.028) | passes | astro 38/46 P, oligo 27/46 P, micro 24/46 P. **Undercounts glia here** (section 4) |
| Ours: F2 MapMyCells, blind | 4,369 | 1.68 (1.33–2.10) [1.32–2.12] | 0 | 0.062 (0.048–0.081) | passes | none pooled (below its floor). 10x: astro 25/25 P, oligo 24/25 P, micro 22/25 |
| Both blind labellings agree on the class | 1,099 | 0.42 (0.27–0.63) | – | – | – | 39/46 donors |
| Authors (comparator) | 2,220 | 0.86 (0.59–1.20) [0.58–1.22] | 0 | 0.019 (0.014–0.024) | passes | astro, oligo, OPC, micro (floor zero by construction) |

How to read it. "Off-target" = any of the ten non-neuronal broad classes; `outside_vocabulary`, Azimuth's `unplaced`, and nuclei absent from a team's object are counted separately and are neither on- nor off-target. KG = Korn-Graubard on the design-adjusted effective sample size, donors as clusters (brief section 4); the bias-reduced version in brackets is the one closer to nominal coverage in our simulation (section 6). Detection, as far as the existing labels allow (spec 6.7): rule 1, the share is above the labelling's own false-positive floor; rule 2, at least 30 nuclei (50 to quote a share); rule 4, another labelling calls the same class for most of these nuclei. Rule 3 (marker evidence) is in section 3. "P" = protocol-level claim: the lower KG limit is also above the floor and the interval is not suppressed for donor concentration. "40/46" = donors with at least one such nucleus.

What each number means, in one sentence each:

- **Off-target share**: of every nucleus the authors deposited as NeuN-sorted, the fraction a labelling places in a non-neuronal class. The interval is about protocol purity: what another donor's sort would show.
- **Ratio**: per donor, the sorted fraction's off-target share divided by the same donor's unsorted share, geometric mean over the 41 donors that have both. It is the sort's depletion, with each labelling's sensitivity cancelled.
- **Floor**: for each labelling, the 95th percentile over donors of the share of the authors' unsorted *neurons* that the labelling calls a given glial class. It is what the labelling would report in a perfectly pure sort.

### 1.1 By chemistry (off-target %, KG 95%; denominator all)

| Labelling | 10x (25 donors, 175,399 nuclei) | Drop-seq (37 donors, 84,055 nuclei) | Ratio 10x | Ratio Drop-seq |
|---|---|---|---|---|
| Custom curated | 0.98 (0.59–1.52) | 0.51 (0.35–0.71) | 0.020 (0.014–0.028) | 0.017 (0.013–0.023) |
| Custom MapMyCells | 1.09 (0.70–1.63) | 2.23 (1.96–2.52) | 0.025 (0.018–0.033) | 0.099 (0.080–0.124), point estimate only |
| fable5.1 curated | 0.82 (0.48–1.31) | 0.45 (0.29–0.66) | 0.018 (0.013–0.024) | 0.015 (0.011–0.021) |
| clawbio curated | 0.83 (0.49–1.33) | 0.46 (0.29–0.68) | 0.018 (0.013–0.024) | 0.016 (0.012–0.022) |
| Azimuth | 0.54 (0.32–0.86) | 0.20 (0.14–0.26) | 0.024 (0.016–0.036) | 0.022 (0.015–0.031) |
| F2 MapMyCells | 1.20 (0.79–1.73) | 2.70 (2.37–3.06) | 0.028 (0.021–0.037) | 0.116 (0.095–0.143), **fails** |
| Authors | 1.03 (0.63–1.58) | 0.50 (0.34–0.71) | 0.021 (0.015–0.030) | 0.017 (0.012–0.023) |

The curated labels find about twice the off-target share in 10x as in Drop-seq libraries, but the unsorted Drop-seq libraries are also less glial (23% against 41% by the same labels), so the depletion ratio is the same in both chemistries (0.015–0.020). The per-cell MapMyCells labels go the other way: in Drop-seq (about 300 genes per nucleus) their off-target calls are mostly their own false positives (floors of 1.2–1.8% per glial class), and their Drop-seq ratio fails or only just passes the tenfold line. The 10x libraries are the stratum to trust for per-cell labels.

The three 10x chemistries are in `tidy/offtarget_share.tsv` (strata `chem:10x_3p_v2`, `chem:10x_3p_v3`); 10x v2 has only 6 donors and its interval is suppressed or flagged for concentration in most labellings.

### 1.2 Per class (NeuN-sorted, denominator all, all chemistries; n and % with KG 95%)

| Class | Custom curated | fable5.1 | clawbio | Custom MapMyCells | Azimuth | F2 MapMyCells | Authors |
|---|---|---|---|---|---|---|---|
| Astrocyte | 960: 0.370 (0.249–0.529) | 865: 0.333 (0.216–0.491) | 870: 0.335 (0.217–0.495) | 1,392: 0.537 | 659: 0.254 | 1,521: 0.586 | 971: 0.374 |
| Oligodendrocyte | 813: 0.313 (0.172–0.525) | 658: 0.254 (0.130–0.446)‡ | 664: 0.256 (0.131–0.450)‡ | 1,055: 0.407 | 249: 0.096‡ | 1,077: 0.415 | 853: 0.329 |
| Oligodendrocyte precursor | 150: 0.058 (0.046–0.071) | 123: 0.047 (0.037–0.060) | 138: 0.053 (0.042–0.066) | 603: 0.232 | 16: 0.006‡ | 845: 0.326 | 150: 0.058 |
| Microglia | 193: 0.074 (0.041–0.124) | 148: 0.057 (0.032–0.095) | 156: 0.060 (0.034–0.098) | 205: 0.079 | 118: 0.045 | 262: 0.101 | 222: 0.086 |
| Other myeloid | 0 | 7: 0.003‡ | 0 | 15: 0.006 | 48: 0.019 | 39: 0.015 | 0 |
| Lymphoid | 0 | 0 | 0 | 46: 0.018 | 4: 0.002 | 23: 0.009 | 0 |
| Endothelial | 12: 0.005 | 12: 0.005 | 10: 0.004 | 139: 0.054 | 10: 0.004‡ | 171: 0.066 | 7: 0.003‡ |
| Mural | 12: 0.005 | 7: 0.003 | 2: 0.001‡ | 210: 0.081 | 6: 0.002‡ | 311: 0.120 | 17: 0.007 |
| Fibroblast | 0 | 0 | 4: 0.002 | 123: 0.047 | 2: 0.001‡ | 120: 0.046 | 0 |
| Ependymal | 0 | 2: 0.001‡ | 0 | 0 | 0 (no such label) | 0 | 0 |
| outside_vocabulary | 6,632: 2.56 | 6,250: 2.41 | 0 | 0 | 2,922: 1.13 | 0 | 0 |
| Azimuth unplaced | – | – | – | – | 46,192: 17.80 | – | – |

‡ the top donor holds 25–50% of these nuclei, so the interval may under-cover (section 6). Classes with zero nuclei have a donor-level upper bound of 6.3% of sorts (1 − 0.05^(1/46)); a cell-level bound assuming even spread is in the tables. The per-cell MapMyCells' vascular and lymphoid calls are not contamination: their within-donor ratio is 0.6–0.8 (sorted about as often as unsorted), which is what a classifier's false-positive rate looks like, and none of them clears that labelling's floor. The custom team's 6,632 and fable5.1's 6,250 `outside_vocabulary` nuclei are their generic or unresolved neuron labels (F1's README).

### 1.3 Donors

- The top donor contributes 15–17% of each team labelling's off-target nuclei (top two: 23–25%), so no pooled interval for all classes together is suppressed. Leave-one-donor-out range: custom 0.71–0.85%, fable5.1 0.60–0.72%, clawbio 0.60–0.73%.
- Per-donor off-target shares by the curated labels: median 0.41–0.51%, maximum 8.1–8.6%. Donors above 1%: 8 of 46 (custom; exact 95% CI 8–31%), 5 of 46 (fable5.1, clawbio; 4–24%). Above 5%: 1 of 46.
- **Donor D91** is that one: 3,681 sorted nuclei, of which 299–330 (8.1–8.9%) are non-neuronal by every team labelling, both MapMyCells runs and the authors (Azimuth: 189, 5.1%), against 59–64% of its 2,511 unsorted nuclei. Its sort depleted non-neurons only about 7-fold (ratio 0.13–0.14; Azimuth 0.12), against about 60-fold overall.
- Where a class is concentrated (oligodendrocytes: top donor 22–27%), the table flags it (‡).

### 1.4 The nuclei the teams' QC dropped

| Team | Sorted nuclei dropped | Off-target among dropped, by F2 MapMyCells | among kept | By Azimuth: dropped | kept |
|---|---|---|---|---|---|
| Custom | 20,552 (7.9%) | 1.07% (0.64–1.68) | 1.74% (1.37–2.17) | 0.17% | 0.45% |
| fable5.1 | 25,754 (9.9%) | 2.32% (1.51–3.41) | 1.61% (1.27–2.02) | 0.57% | 0.41% |
| clawbio | 23,298 (9.0%) | 2.58% (1.38–4.36) | 1.60% (1.25–2.00) | 0.64% | 0.41% |

The custom team's QC (mostly a mitochondrial cap) did not remove non-neuronal nuclei preferentially. fable5.1's and clawbio's QC (median-absolute-deviation outliers and doublets) removed them about 1.5 times as often as it removed neurons. That is why filling the dropped nuclei raises fable5.1 and clawbio more (0.70 → 0.93%, 0.71 → 0.94%) than custom (0.82 → 0.91%). The deposit itself is already after the authors' QC (17,442 nuclei in three doublet clusters, low-gene and high-mitochondrial nuclei removed), so every number here is a lower bound on what the sort let through.

## 2. Agreement between labellings on the off-target nuclei (NeuN-sorted, all chemistries)

Of the nuclei labelling A calls off-target and labelling B has labelled, the share B also calls off-target, and the share B calls the same class (KG 95%):

| A → B | Same class |
|---|---|
| Custom curated → fable5.1 / clawbio / authors | 98.3% / 98.6% / 98.3% |
| fable5.1 → custom / clawbio / authors | 98.3% / 98.6% / 97.8% |
| clawbio → custom / fable5.1 / authors | 98.0% / 98.1% / 98.1% |
| Curated (any team) → custom MapMyCells / F2 MapMyCells | 96.0–96.3% / 95.4–96.1% |
| Custom MapMyCells → curated teams | 51.3–54.4% |
| **Azimuth → custom MapMyCells / F2 MapMyCells (the two blind routes)** | **94.7% (91.9–96.8) / 93.9% (90.8–96.2)** |
| Custom MapMyCells / F2 MapMyCells → Azimuth | 26.9% / 23.9% |
| Custom MapMyCells → F2 MapMyCells | 86.9% (83.0–90.1) |

- The three curated labellings and the authors agree on about 98% of each other's off-target nuclei. They are cluster-smoothed and were made with the sort column visible, from clusters that likely overlap, so this agreement is consistency between them, not independent confirmation.
- The curated off-target nuclei are almost all (95–96%) called the same class by the per-cell, metadata-free MapMyCells labels. The reverse fails: MapMyCells calls about twice as many nuclei off-target, and only about half of those are off-target in the curated labels. The extra half sits within MapMyCells' false-positive floor.
- **The two metadata-free routes, Azimuth and MapMyCells, agree on 1,099 nuclei (0.42%, 0.27–0.63%, 39 of 46 donors)**: 649 astrocytes, 248 oligodendrocytes, 116 microglia, 14 precursors, 8 endothelial, 6 mural. These are the strongest candidates for real contamination that no sort-aware step touched. Azimuth is the limiting route (next section), so this is a floor, not an estimate.

## 3. Marker evidence: per-cell statuses (spec 6.4)

*Status run pending at the time of writing; this section is filled from `out/status_primary/` when job 63973286 finishes.*

## 4. Caveats that bear on the numbers

- **Teams' labels are not blind and are smoothed.** The curated labels (`cus`, `fab`, `cla`) were made by pipelines that could see the sort column, and they are cluster-majority labels: scattered off-target nuclei inside neuron clusters vanish, and small mixed clusters are relabelled wholesale. The 98% agreement among them, and with the authors, is partly shared method.
- **Per-cell labels have a false-positive floor that the curated labels hide.** MapMyCells (both runs) calls 1.3% of the authors' unsorted neurons astrocytes and 0.8–1.1% oligodendrocytes in the worst 5% of donors, driven by Drop-seq. Its pooled sorted shares sit below that floor; in 10x they clear it.
- **Azimuth undercounts glia in this dataset.** It calls only 15.9% of the unsorted nuclei non-neuronal, where every other labelling and the authors say 35–37%; the rest go to `unplaced` (17.8% of sorted nuclei) and `outside_vocabulary`. This follows the known gene gaps of GSE263468 (PLP1, AQP4, SNAP25 and others are nearly absent because the unspliced counts are empty). Its 0.43% is therefore a lower bound; its depletion ratio (0.021) is unaffected, since sensitivity cancels.
- **The teams' per-cell CellTypist labels fail the positive control** (ratio 0.12–0.25, above the tenfold line): they call 3–9% of sorted nuclei non-neuronal, mostly within their own false-positive range. They are reported in the tables and not used as a measure.
- **Gene gaps and panels.** F7's marker panels are pruned per study. In GSE263468 the precursor panel rests on three genes, VCAN, PCDH15 and LHFPL3 (PDGFRA pruned). PCDH15 and LHFPL3 are detected in 22% and 14% of all nuclei, far more than the 1–3% that are precursors, so the precursor marker fraction carries a high background in neurons. Marker confirmation of precursor calls is therefore weak; a precursor call that fails to confirm may be a true precursor. The other panels lost one gene each (AQP4, PLP1, CLDN5, TMEM119, ACTA2, FOXJ1, NKG7), or two (fibroblast: LUM, COL1A2).
- **Drop-seq depth.** About 300 genes per nucleus. Per-cell labels are unreliable there; the 10x stratum is the one to quote for them.
- **Cells lost to QC.** The deposit is after the authors' QC; the teams then dropped another 7.9–9.9% of sorted nuclei. Section 1.4 accounts for the second step; the first cannot be recovered.
- **Doublets.** The off-target nuclei of the sorted fraction look like ordinary nuclei of their class: relative to the neurons of the same library they carry 2- to 5-fold fewer counts, like the same class in the unsorted fraction (log2 ratios, custom curated: astrocytes −1.05 sorted against −1.38 unsorted; oligodendrocytes −1.86 against −1.98; precursors −1.38 against −1.24; microglia −2.29 against −2.30). A neuron–glia doublet would carry more counts than a neuron. Sorted astrocytes carry about 25% more counts than unsorted ones, and sorted glia have higher mitochondrial fractions (0.24% against 0.13%), consistent with some neuronal material in these barcodes; the status run tests this.
- **Interval coverage.** See section 6: the brief's Korn-Graubard interval under-covers by a few points with unequal donors.
- **clawbio** labels come from its combined object, not its final object (which did not exist when F1 harvested); F1 checked that the final step does not change them.

## 5. GSE327289: the authors' selection, not the sort

This deposit is the authors' computational selection of vascular and immune nuclei from a NeuN−/OLIG2− sort (spec 3.1). The test therefore asks whether the teams find nuclei outside that selection; it says nothing about the sort. There is no unsorted fraction, so there is no false-positive floor and no within-study ratio: detection rules 1 and 4 are not applied. Teams' labels only (Mrinal's decision); 37,265 nuclei, 71 donors.

**The target set needs one decision, fixed in advance**: the authors' perivascular macrophages (7,240) are on-target, microglia are not, and the SEA-AD taxonomy behind the custom team's labels has one "Microglia-PVM" subclass. The custom team calls 7,129 of the authors' PVMs microglia; fable5.1 splits them (3,498 other myeloid, 3,371 microglia). So the primary target set (microglia off-target) mostly measures that naming question. **The secondary set (microglia counted with the perivascular macrophages) is the meaningful one.**

| Labelling | Nuclei labelled (donors) | Outside the selection, microglia counted on-target, % (KG 95%) | Astrocytes | Oligodendrocytes | Neurons | Microglia counted off-target, % |
|---|---|---|---|---|---|---|
| Custom curated | 36,958 (71) | **1.72** (1.41–2.08) | 555 (67/71 donors) | 45 | 6 | 22.3 |
| Custom MapMyCells | 36,958 (71) | **2.35** (1.53–3.44) | 764 (59/71) | 69 | 24 | 21.7 |
| fable5.1 curated | 35,245 (71) | **3.98** (2.97–5.21) | 1,251 (69/71) | 222 | 7 | 14.0 |
| clawbio curated | 17,155 (23; AD and control only) | **2.75** (1.74–4.13); 5.98 on its own nuclei | 855 (23/23) | 121 | 50 | 3.7 |
| Teams' CellTypist PFC | 17,155–36,958 | 1.8–2.2 | 564–696 | 22–47 | 39–78 | 2.2–3.1 |
| Authors | 37,265 | 0 by construction; 2,515 "Unknown" (6.75%) | – | – | – | – |

Shares are of all 37,265 deposited nuclei except where marked.

- All four team labellings find **astrocytes** the authors left in their vascular selection: 1.5–3.4% of the deposit, in most donors. Neurons and oligodendrocytes, which the sort itself was meant to remove, are 0.02–0.13% and 0.1–0.6%.
- **The teams disagree on which nuclei are astrocytes.** The custom and fable5.1 curated labels call 425 and 876 of the authors' "Fibroblasts" astrocytes. clawbio (810 of 1,464 it labels) and the custom team's MapMyCells (726) find theirs mostly among the authors' "Unknown" nuclei. Pairwise, the share of one curated team's astrocytes that another also calls astrocyte ranges from 6% to 60%. The authors' "Unknown" cluster is heterogeneous by every labelling: astrocyte-like, mural, endothelial, myeloid and lymphoid nuclei.
- So the selection contains a few percent of nuclei outside its stated target, astrocytes above all. The number depends on the team (1.7–4.0%) and the nuclei behind it differ between teams. Intervals rest on 71 donors (clawbio 23).

## 6. How far to trust the intervals (simulation, no data)

`sim_intervals.py` (job 63971681; `results/sim/interval_coverage.tsv`), the simulation spec 6.6 asks for, with donor sizes like this fraction (lognormal, 15–46 donors) and true fractions 0.2–2%:

| Scenario | Korn-Graubard (brief) coverage | Bias-reduced KG coverage |
|---|---|---|
| Contamination spread evenly, 30–46 donors | 0.91–0.94 | 0.97 |
| Dispersed between donors | 0.86–0.93 | 0.93–0.98 |
| One donor carries half | 0.83–0.86 | 0.88–0.90 |
| A quarter of donors carry it | 0.98–0.99 | 1.00 |

The brief's interval, used for the headline, is a few points short of 95% with unequal donor sizes. The bias-reduced Satterthwaite version (printed beside it) is close to nominal, about a quarter wider. Neither protects against one donor carrying most of the contamination. The fixed 0.5 top-donor suppression rule caught only a third of those cases, so a second flag (‡, top donor above 25%) was added before any output was opened (THRESHOLDS section 13).

## 7. What was run, what was inferred, what was left out

**Run (NEMO jobs, all in the actions log):** smoke tests 63971629, 63971630; simulation 63971681; label analysis 63973191 (run 3; runs 1 and 2, 63971824 and 63973095, were superseded before their output was opened); status analysis 63973193 (full) and 63973286 (primary only); GSE327289 extras 63973235; tables 63973204; tidy extracts 63973255. Inputs: F1 table v2 (md5 ec285d08…), F2 labels (md5 d7278f61…), F7 evidence (sha256 33b268cb…).

**Inferred, not measured:** that the per-cell MapMyCells' vascular and lymphoid calls are false positives (from ratios near 1 and floors above the sorted share); that Azimuth's low share reflects the gene gaps (from its 16% in unsorted nuclei); that sorted off-target nuclei are mostly single nuclei (from counts, pending the status run); that donor D91's sort was weak (one donor, all labellings agree).

**Left out:**

- Rule 3's clustering and differential expression (only its marker-evidence part is run, in section 3).
- The detection limit by spike-in resampling (spec 6.6 item 3) and the synthetic-doublet and ambient artefacts (6.6 item 4).
- Unresolved nuclei were not clustered or described.
- No Rogan-Gladen correction (excluded by the spec).
- GSE327289 has no floor and no rules 1 and 4.
- New cell typing was not run for GSE327289 (by decision).

## Files

- `THRESHOLDS.md`: every rule, with when it was fixed.
- `tidy/` (see its README): the tables for the integrated report.
- `results/tables_labels.md`: every table, all labellings and strata.
- `results/labels_v3/`, `results/gse327289_extra/`, `results/sim/`: raw outputs.
- Scripts: `f3_stats.py` (intervals; `wilson`, `clopper_pearson`, `donor_design` copied from the celltype-concordance skill), `f3_io.py`, `f3_negative.py`, `f3_status.py`, `f3_tidy.py`, `f3_tables.py`, `f3_gse327289_extra.py`, `sim_intervals.py`, `make_synthetic.py`, `test_f3.py`; `actions_reasons_log.txt`.
