# F8: does a check that uses no labels agree that the NeuN sort lost chandelier cells?

Agent F8 of the fast track, 2026-11-13, 13:14 to about 14:10 UTC. NEMO: `results/sort_audit/fasttrack/neighbourhood/`. Local copy: `/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/neighbourhood/`. Rules: `RULES.md` (fixed at 13:25 UTC, before any embedding existed; one amendment and two post hoc addenda, each written before what it governs was computed). Log: `actions_reasons_log.txt`.

Scope: GSE263468, 10x, the 26 paired donor × region units of F5 (21 donors), neurons only: 179,580 nuclei (123,649 NeuN-sorted, 55,931 unsorted), the same nuclei as F5 in every unit and fraction (checked by the job).

## 1. Verdict on chandelier cells: the label-free check agrees

| Analysis | Chandelier-dominated neighbourhoods (≥ 70% of cells) | Depleted (spatial FDR < 0.1) | Relative capture, median neighbourhood (95% donor jackknife) | Rule 35 verdict |
|---|---|---|---|---|
| **E1, own embedding, Harmony on donor, k = 100 (primary)** | 19 | 18 | **0.29 (0.23 to 0.38)**; plain estimate 0.37 | **agrees, beyond the margin** |
| E1, k = 50 (second size) | 34 | 30 | 0.39 (0.29 to 0.52) | agrees in direction |
| E2, custom team's embedding, k = 100 | 32 | 28 | 0.31 (0.23 to 0.43) | agrees, beyond the margin |
| E3, Harmony on unit, k = 100 | 20 | 20 | 0.35 (0.28 to 0.45) | agrees, beyond the margin |
| E4, counts capped at 1,000 per nucleus, k = 100 (post hoc, see 2) | 29 | 29 | 0.34 (0.26 to 0.45) | agrees, beyond the margin |
| F5, labels, paired (for comparison) | | | 0.34 (0.26 to 0.44) | depleted |

Relative capture is against the median neighbourhood, the label-free counterpart of F5's median subclass. Denominator: all neighbourhoods in which at least 5 donors have cells.

**By the rule fixed in advance (35), the label-free check agrees with F5's "depleted", beyond the twofold margin.** In plain terms:

- Chandelier cells occupy their own region of the embedding: 1,153 of the 1,159 nuclei in depleted Chandelier-dominated neighbourhoods carry the Chandelier label. The label marks a transcriptionally distinct population, not a scatter of mislabelled cells.
- That region is depleted in the sorted fraction in every embedding and at both neighbourhood sizes, at about a third of the median neighbourhood. This is the same size as F5's label-based estimate.
- **The depletion does not follow library depth.** Per unit, Chandelier capture is unrelated to how much deeper one library was than the other (Spearman 0.13, p = 0.54). It is depleted in 4 of the 5 units whose sorted library was the deeper one. The apparent losses in section 2 behave the opposite way.
- **Under the shuffle control the same summary sits at 1.** Fraction labels were shuffled within each unit (5 shuffles per analysis):
  - plain estimate: 0.90 to 1.12 (E1 and E4, 10 shuffles);
  - jackknife estimate: 0.73 to 1.61 over 30 shuffles;
  - no Chandelier neighbourhood was depleted in any shuffle.

**How far to trust the interval.** It is too narrow. In the shuffles, 8 of 30 jackknife intervals for this summary excluded 1, against about 1.5 expected (`labels/chandelier_summary_calibration.tsv`, `labels/shuffle_labels.tsv`). The delete-one-donor jackknife of a median over neighbourhoods jumps when a deletion changes which neighbourhood is the median. So read the effect as "about 0.3 to 0.4, far outside the null range of about 0.9 to 1.1", not as a calibrated 95% interval.

The spec 7.11 condition is therefore met: Chandelier is depleted in the paired comparison, and the label-free check agrees. Two limits remain. The neuron set and the 70% dominance rule use labels (section 6). The marker prediction of spec 7.8 is still pending.

## 2. No loss inside a "captured" subclass; what looked like one is library depth

Rule 36 flagged, in E1 at k = 100, 257 neighbourhoods inside "captured" subclasses that were depleted beyond the margin. They form 16 groups, spanning Vip, Pvalb/Sst, L2/3 IT, L4 IT, L5 IT, Lamp5/Sncg, L6b, L5/6 NP, L6 IT, L6 CT and Lamp5 Lhx6. By the rule's replication test (≥ 50% of their cells depleted again at k = 50 and in E2), **10 of 16 groups "replicated"**.

Written up as rules before computing (addenda 2 and 3), the follow-up shows these groups are an axis of counts per nucleus, not missing cells:

| Check | Result |
|---|---|
| What the group nuclei are (both fractions, against nuclei of the same subclass in no DA neighbourhood) | 1.3 to 4 times the counts and genes; lower mitochondrial share and doublet score; the same glial-marker and off-target-gene share; similar *RBFOX3* (`labels/describe_groups.tsv`) |
| Depth of the paired libraries | Within units, unsorted nuclei carry more counts at every quantile: median log2 ratio 0.29 at the 10th percentile, 0.43 at the 90th. Across units the ratio runs from −0.77 to +1.95 log2 (`labels/quantile_shift_unit_subclass.tsv`) |
| Group capture against that depth ratio, per unit | **Spearman −0.91** (26 units, p = 9e−11). In the 5 units whose sorted library is the deeper one, the groups are *enriched* in the sorted fraction (+0.04 to +0.57 log2) (`labels/loss_groups_by_unit_depth.tsv`) |
| E4: the same pipeline after thinning every nucleus to at most 1,000 counts (97% of nuclei thinned) | **0 candidate neighbourhoods at k = 100** (4 at k = 50). Only 23% of the former group cells lie in any depleted neighbourhood, against 13% of all cells. Chandelier stays: 29 of 29 depleted, 0.34 |

**Conclusion: no loss inside a captured subclass is supported.** The groups come from differing sequencing depth between the sorted and the unsorted library of each unit. Each library is one fraction, so this cannot be corrected without removing the contrast itself (spec 7.7). A real loss of the RNA-richest nuclei by the gate would not reverse in units where the sorted library is deeper; these groups do.

**What E4 can and cannot see.** It cannot see a sub-state that differs from the rest of its subclass only in total RNA content. Such a loss would be confounded with library depth in this design, and no analysis here separates the two.

### Sncg, Pax6, Vip and Sst

| Subclass | F5 (labels) | E1, median neighbourhood | E1, per-cell average | E4, median neighbourhood (95%) | Depleted / dominated neighbourhoods, E4 |
|---|---|---|---|---|---|
| Sst | 0.75 | 0.79 (0.64 to 0.99) | 0.78 | 0.75 (0.64 to 0.87) | 71 / 246 |
| Vip | 0.71 | 1.00 (0.86 to 1.17) | 0.88 | 0.85 (0.75 to 0.96) | 35 / 296 |
| Sncg | 0.68 | 0.99 (0.80 to 1.22) | 0.96 | 0.78 (0.61 to 0.99) | 4 / 49 |
| Pax6 | 0.70 | 0.82 (0.60 to 1.11) | 0.72 | 0.82 (0.65 to 1.02) | 3 / 13 |
| Pvalb | 0.95 | 1.22 (1.11 to 1.34) | 1.01 | 0.99 (0.93 to 1.05) | 4 / 386 |

**What the table says.**

- In E4, where depth no longer drives the embedding, all four subclasses fall below 1 and inside the twofold margin, which is F5's "modest shortfall".
- Sst matches F5 exactly.
- Sncg and Pax6 contain F5's value within their intervals.
- Vip's interval (0.75 to 0.96) lies just above F5's 0.71.
- In E1 the depth axis splits Vip and Sncg into depleted and enriched parts, so their median neighbourhood sits near 1. The same intervals widen with the jackknife caveat of section 1.

## 3. Diagnostics (read before any label)

| Diagnostic | E0 (PCA, no correction) | E1 | E2 | E3 | E4 (capped) |
|---|---|---|---|---|---|
| D1: fractions of one unit mix (median over 26 units; 1 = as if random) | 0.950 | **0.949** (min 0.72, D145 BA17) | 0.922 (min 0.68) | 0.948 | 0.981 |
| D1 verdict (≥ 0.75 "mixes") | | mixes | mixes | mixes | mixes |
| D2: donors mix (median over donors; 1 = fully mixed) | 7.5 | 2.5 | 9.8 (not corrected for donor) | 1.8 | 1.37 |
| D3: separates everywhere? (share DA at k = 100) | | no (0.26) | no (0.12) | no (0.28) | no (0.04) |
| Shuffle control, false DA neighbourhoods in 5 shuffles, k = 100 | | 0, 0, 0, 4, 1 of 5,558 | 12, 6, 13, 7, 5 | 0, 0, 2, 2, 0 | **0, 0, 0, 0, 0** |
| Shuffles: share of p < 0.05 | | 0.049 to 0.055 | 0.067 to 0.085 | 0.049 to 0.055 | 0.046 to 0.054 |
| Rule 32 (≥ 4 of 5 shuffles with no DA) | | fails | fails | fails | **passes** (k = 50 also passes) |

- **The embedding does not separate the fractions.** No embedding separates them overall. The units mixing worst are those whose two libraries differ most in depth (D145 BA17, D50 BA9, D112, D124). That is the axis section 2 traced.
- **Neighbourhood size.** In E1 the mean size is 105, 175, 342 and 506 cells at k = 30, 50, 100 and 150. The Milo rule of thumb (more than 5 × 52 samples = 260) chose k = 100, with k = 50 second.
- **The shuffle control.**
  - In E1 and E3 the test is calibrated on average, and a shuffle gives at most 4 false DA neighbourhoods out of about 5,500. By my own strict rule (32) that is still a fail, so DA counts from E1 to E3 are flagged and the verdicts above rest on effect sizes.
  - In E2 the test is anti-conservative: its uncorrected donor structure leaves 14 donors per neighbourhood instead of 20.
  - E4 passes.
- **Agreement between embeddings** (per-cell average relative capture, Spearman against E1 at k = 100):
  - E3: 0.93;
  - E1 at k = 50: 0.93;
  - E2: 0.55.
  - Jaccard index of the cells lying in depleted neighbourhoods, E1 against E2: 0.34. E2 agrees on Chandelier, Sst and Pax6 but not on the depth-driven groups. That fits section 2's reading.

## 4. What was run

Six jobs did the work, plus a structure check (00_inspect) and four report-table runs (04_report_tables). Every command, job ID and outcome is in `actions_reasons_log.txt`.

| Job | Step | Result |
|---|---|---|
| 63973321 | Environment (scanpy 1.12.5, harmonypy 2.1.0, scikit-learn 1.9.1; shared uv cache) | OK |
| 63973406 | Embeddings, first try | Failed: scanpy `seurat_v3` loess was singular. Amendment 1 changed to `seurat` flavour, before any embedding existed |
| 63973450 | `01_embed.py`: E0 to E3 | OK. 3,286 off-target-class genes and *RBFOX3* left out of gene selection; 3,000 variable genes; 30 PCs; Harmony |
| 63973451 | `02_milo.py`: diagnostics, neighbourhoods, tests, shuffles | OK |
| 63973553 | `03_labels.py`: labels, verdicts, loss groups | OK |
| 63973600 | `05_describe.py` (post hoc, addendum 2) | OK |
| 63973662 to 63973664 | E4: counts capped at 1,000, then `02` and `03` unchanged (addendum 3b) | OK |

**Method.** Milo-style throughout: exact k-nearest-neighbour graph; refined sampling (prop 0.05) as in miloR's code; a neighbourhood is the index cell plus its graph neighbours.

**The test.**
- Per neighbourhood, a Mantel–Haenszel pooled ratio over units of (share of sorted neurons) to (share of unsorted neurons). This compares fractions only within units and normalises by each unit's neuron totals.
- A delete-one-donor jackknife t-test over the donors with cells in the neighbourhood.
- Milo's spatial FDR (weighted Benjamini–Hochberg, graph-overlap weights), threshold 0.1.
- I used this instead of Milo's edgeR model because edgeR is not in the project container and the plan fixes donor-level jackknife inference.

**Sources I read.** Dann et al. 2022 (PMC7617075, results and methods); miloR's `makeNhoods.R`, `graphSpatialFDR.R`, `buildGraph.R` and vignette; MetricGate's page for the Mantel–Haenszel formula. Antonsson 2025 and Dann 2023 are cited only through R3.

**Testing.** The code was first tested on synthetic data with a planted Chandelier loss (0.33) and a hidden unlabelled sub-state (0.30). Both were recovered, and a deliberately ambient-separated version was caught by D1 and D3.

## 5. Inferred, not measured

- That the loss groups are library-depth artefacts. The evidence is strong (Spearman −0.91, sign reversal, disappearance in E4), but no library-level sequencing metrics were available to confirm it.
- That Chandelier's loss is caused by the gate, not by fragility of those nuclei during sorting. Either way the sort missed them; the mechanism is not shown.

## 6. Caveats

- **Not fully label-free.**
  - The neuron set uses the custom team's MapMyCells broad class.
  - Neighbourhoods are named by labels at the 70% dominance threshold.
  - The embedding itself and the tests use no labels.
- **The Chandelier interval** is a jackknife of a median and under-covers in shuffles (section 1).
- **Departures from the rules, with both results given.**
  - E4 and the depth checks were added after the loss groups appeared. Each was written into `RULES.md` before it was computed.
  - The shuffle rule failed for E1 to E3 and is reported as such.
- **E2 is not independent of E1 in method:**
  - it is also Harmony, though on a different batch variable, different genes and with cell-cycle regression;
  - no second integration method (for example scVI) was run.
- **What was left out:**
  - the 500-gene QC variant and the Drop-seq stratum;
  - the across-study half of spec 7.7 (mapping onto an embedding of unsorted studies);
  - the marker prediction (spec 7.8);
  - a doublet filter (none on either side, as in F5).
- **The reference and the comparator.** The SEA-AD reference behind the labels was built mostly from NeuN-sorted nuclei (spec 7.13). The comparator is GSE263468's own unsorted preparation, not tissue.

## 7. Files

| File | What |
|---|---|
| `RULES.md` | Every parameter and threshold, amendment 1, addenda 2 and 3 |
| `report_tables.md`, `fig_nhoods_by_subclass.png` | All tables; the neighbourhood plot by dominant subclass, E1 and E2 at k = 100 |
| `milo/diagnostics.json`, `mixing_units.tsv`, `donor_mixing.tsv` | D1 to D4 and shuffles, E0 to E3 |
| `milo_cap/` | The same for E4 |
| `labels/chandelier_verdict.tsv`, `subclass_summary.tsv`, `loss_groups.tsv`, `loss_group_labels.tsv`, `agreement.tsv`, `shuffle_labels.tsv`, `chandelier_summary_calibration.tsv` | Results by rule |
| `labels/describe_*.tsv`, `quantile_shift_unit_subclass.tsv`, `loss_groups_by_unit_depth.tsv`, `chandelier_by_unit_depth.tsv` | Post hoc depth checks |
| `labels_cap/` | E4 results |
| `emb/` (NEMO only for `embeddings.npz` and `cells.tsv.gz`) | Embeddings, excluded genes, variable genes, parameters |
| `scripts/`, `test/` | All code; the synthetic test |
