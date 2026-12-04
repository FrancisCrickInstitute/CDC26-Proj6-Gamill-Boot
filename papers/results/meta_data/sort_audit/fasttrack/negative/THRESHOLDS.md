# F3: rules and thresholds, fixed before any real data were read

Written 2026-11-13 at 11:47 UTC by agent F3, before `harvest/READY` existed and before any per-cell table, label file or result of this analysis had been opened. Any change made after a result was seen is recorded at the bottom of this file with both results.

Sources: spec sections 6.2, 6.5, 6.6 item 2, 6.7, 6.8 (`docs/spec/2026-11-13-sort-audit-design.md`); fast-track brief section 4 (`docs/plan/2026-11-13-fasttrack.md`); R2 (`docs/research/R2-negative-sort-methods.md`). Where a rule below is my own convention rather than one of theirs, it says so.

## Known in advance, not results

- The authors' own labels put 0.86% of the NeuN-sorted nuclei outside neurons (2,220 of 259,454; R1).
- Our Pan-human Azimuth run put 1.6% of the NeuN-sorted nuclei and 34.0% of the unsorted nuclei outside neurons (raw calls, spec 6.8).
- So it is known before this analysis that the raw Azimuth calls and the authors' labels pass the tenfold positive control. Not known: intervals, per-class split, floors, agreement between labellings, the other labellings.

## 1. Cells, classes, categories

- **Target set, GSE263468 NeuN-sorted fraction**: `excitatory_neuron`, `inhibitory_neuron`. **Off-target**: the other ten broad classes (`astrocyte`, `oligodendrocyte`, `oligodendrocyte_precursor`, `microglia`, `other_myeloid`, `lymphoid`, `endothelial`, `mural`, `fibroblast`, `ependymal`).
- **Target set, GSE327289** (spec 3.1): `endothelial`, `mural`, `fibroblast`, `other_myeloid`, `lymphoid`. **Off-target**: `excitatory_neuron`, `inhibitory_neuron`, `astrocyte`, `oligodendrocyte`, `oligodendrocyte_precursor`, `microglia`, `ependymal`. **Secondary target set** (my convention, fixed now): the same plus `microglia`, because the SEA-AD taxonomy has one `Microglia-PVM` subclass, so SEA-AD-based labels cannot separate perivascular macrophages (on-target) from microglia (off-target). Both are reported.
- Every cell of every labelling falls in exactly one **category**: one of the twelve classes; `outside_vocabulary`; `unplaced` (Azimuth only, below); `empty_label` (the cell is in the labelling's object but its class field is empty; expected to be zero, counted if not); `not_in_object` (the labelling's object does not contain the cell, e.g. removed by that team's QC). Only the ten (or seven) off-target classes count as off-target. `outside_vocabulary`, `unplaced`, `empty_label` and `not_in_object` are reported separately and never counted as on- or off-target.
- **Azimuth unplaced** (spec 6.2): `az_unplaced` is true, or `az_confidence` < 0.5. Primary. Variants reported beside it: no confidence threshold ("raw", the basis of the 1.6% known in advance), threshold 0.3, threshold 0.7 (spec 6.8).
- **MapMyCells labels** (custom team's `cus_mmc_*`, F2's `mmc_*`): no threshold. MapMyCells cannot abstain (spec 6.2). The median bootstrap probability of off-target calls is reported as description only.

## 2. Labellings

`az` (our Azimuth, `az_class`), `cus_mmc` (`cus_mmc_broad`), `cus` (`cus_class`), `fab` (`fab_class`), `cla` (`cla_class`, if the column is filled), `author` (`author_class`), `f2_mmc` (F2's `mmc_broad`, if F2's file is complete when this runs). Blind (no metadata used): `az`, `cus_mmc`, `f2_mmc`. Not blind and cluster-smoothed: `cus`, `fab`, `cla`. `author` is the authors' own.

## 3. Denominators and strata

- `all`: every deposited cell of the fraction.
- `final`: cells in the labelling team's final object (`cus` and `cus_mmc`: `cus_in_final`; `fab`: `fab_in_final`; `cla`: `cla_in_final`). Not defined for `az`, `f2_mmc`, `author`.
- `qc`: our quality filter (spec 6.2): `n_genes` ≥ 300 and `pct_mito` ≤ 5%. For GSE327289 (no mitochondrial genes in the matrix) `n_genes` ≥ 300 only.
- Headline: `all`. Strata for GSE263468: chemistry family `all`, `10x`, `dropseq`; each `chemistry` value as detail.

## 4. Intervals for a proportion (brief section 4; spec 6.5)

- Ratio estimator p = Σy_d / Σm_d over donors d = 1..D in the stratum. Variance v = D/(D−1) · Σ(y_d − p·m_d)² / (Σm_d)².
- **Korn-Graubard (primary)**: n* = p(1−p)/v; n*_df = n* · (t_{M−1}/t_{D−1})² with t the 0.975 quantiles and M = Σm_d; truncated at M. Clopper-Pearson with x = p·n*_df. **Wilson** on the same n*_df beside it.
- Secondary, taken from the `celltype-concordance` stats module: the bias-reduced donor variance with Satterthwaite degrees of freedom (Bell and McCaffrey 2002), Clopper-Pearson on its n_eff.
- **Zero observed**: no pooled interval. One-sided 95% donor-level bound 1 − 0.05^(1/D). The cell-level bound 1 − 0.05^(1/M) is shown, labelled as assuming even spread across donors.
- **Concentration** (my convention; spec 6.5 asks for a value from the simulation of 6.6, which has not been run): the pooled interval is **suppressed** when the top donor contributes more than **0.50** of the off-target cells. It is still computed and printed, marked suppressed. The top-donor share, the top-two share and the number of contributing donors are always reported.
- **Donor-level statements**, always given: per-donor fractions (median, minimum, maximum); number of donors with a share above **1%** and above **5%**, each with an exact Clopper-Pearson 95% interval on k/D; the leave-one-donor-out range of p.

## 5. Sorted against unsorted within donor (spec 6.5, 6.8)

- Donors with at least one cell in both fractions in the stratum and denominator. Per donor r_d = (x_s/n_s)/(x_u/n_u) for the off-target count x. When x_s or x_u is zero, 0.5 is added to both x_s and x_u for that donor (spec 6.5); denominators unchanged.
- Geometric mean ratio with a t interval on the mean of log r_d across donors (df = D − 1). Leave-one-donor-out range of the geometric mean beside it.
- Per class: only for classes with at least **30** cells in the sorted fraction in that stratum and denominator (spec 6.5).
- **Positive control** (spec 6.8), all off-target classes together: **passes** when the upper 95% limit of the ratio is below 0.1; **passes on the point estimate only** when the estimate is below 0.1 and the upper limit is not; **fails** otherwise.
- Sensitivity: the same restricted to paired units (donor × region × chemistry with both fractions), summed per donor over its paired units.

## 6. False-positive floor (spec 6.6 item 2)

- Unsorted nuclei of GSE263468 with `author_class` in the target set. Per donor, the share a labelling puts in each off-target class, and in all ten together. Floor = 95th percentile across donors (numpy linear interpolation) when D ≥ 20, the maximum when D < 20. Computed per labelling, denominator and stratum, with the same denominator as the sorted share it is compared with.
- Donors: every donor with at least one such nucleus (spec). Sensitivity: only donors with at least **200** such nuclei (my convention).
- For `author` the floor is zero by construction; it is printed but rule 1 is then uninformative.

## 7. Detection (spec 6.7), as far as the existing labels allow

- **Rule 1**: pooled sorted share of class k > floor_k (strict).
- **Rule 2**: at least **30** cells called class k; at least **50** before the share is quoted as a number.
- **Rule 3** (markers form a group): not run; needs expression.
- **Rule 4**: for labelling A and class k, more than **half** of A's class-k cells that another labelling B has labelled are called class k by B, for at least one B. Reported for every B, and separately for the blind pair (`az` against `cus_mmc` and `f2_mmc`). Skipped against a B whose vocabulary has no value mapped to class k (from `harvest/vocab_to_class.tsv`; if the column cannot be matched there, the classes B produces anywhere in the seven studies).
- **Call**: "detected, quantified" (rules 1, 2 at 50, 4); "detected, not quantified" (rules 1, 2 at 30, 4; fewer than 50); otherwise "not detected" with the failing rules named and the Korn-Graubard upper bound (or the zero-count donor bound). Never "absent". Qualified by "in k of D donors" (donors with at least one cell called class k).
- **Protocol-level claim**: Korn-Graubard lower limit > floor_k and the pooled interval not suppressed.

## 8. What off-target cells look like (count columns)

- For each cell, relative depth = log2(`n_counts` / median `n_counts` of the cells the same labelling calls neurons in the same library); the same for `n_genes`. Summarised (median, quartiles) for: class k in the sorted fraction; neurons in the sorted fraction; class k in the unsorted fraction (relative to unsorted libraries' neurons); neurons in the unsorted fraction. Raw medians of `n_counts`, `n_genes`, `pct_mito` beside them. Descriptive only, no test.

## 9. Agreement between labellings on off-target cells

- Sorted fraction, denominator `all`. For each ordered pair (A, B): of the cells A calls off-target and B has labelled (B's category not `not_in_object`), the share B calls off-target and the share B calls the same class, with Korn-Graubard intervals over donors. Cells A calls off-target that B has not labelled are counted beside it. The pair `az` and `cus_mmc` (and `az` with `f2_mmc`) gets its own line.
- Consensus candidates: cells called the same off-target class by both blind labellings; by at least two labellings of any kind; by every labelling that labelled the cell. Per class, with donors.

## 10. Per-cell statuses from F7's marker evidence (spec 6.4), added 2026-11-13 11:50 UTC

Added on Mrinal's instruction that F7 is computing per-cell marker evidence (`fasttrack/evidence/evidence.tsv.gz`). Written before that file existed and before any of it was read.

- **Statuses**, rules applied in order, first fit decides (spec 6.4): (1) the primary labelling's category is `unplaced`, `outside_vocabulary` or `empty_label` → **unresolved**; `not_in_object` → **unlabelled**, its own status, never merged into another; (2) class in the target set → **on-target**; (3) off-target call, off-target markers in range, on-target markers not above range → **confirmed** off-target single nucleus; (4) off-target call, off-target markers in range, on-target markers above range → **hybrid**; (5) off-target call, off-target markers below range, on-target markers present → **unsupported** call; (6) any other off-target call → **unresolved**.
- **Off-target markers in range**: the cell's marker fraction for the class it was called ≥ the **5th** percentile of that fraction among reference cells of that class.
- **On-target markers above range**: the largest of the cell's marker fractions for the target classes > the **95th** percentile of the same quantity among reference cells of the called class.
- **On-target markers present**: that largest target-class marker fraction ≥ the **5th** percentile of the same quantity among reference on-target cells.
- **Reference cells of a class**: unsorted nuclei that both blind classifiers place in that class (`az` under the primary unplaced rule, and `f2_mmc` if complete, else `cus_mmc`). **Primary reference**: the unsorted fraction of GSE263468, same `chemistry` value; when fewer than **50** reference cells of a class exist at that level, the chemistry family, then all chemistries of the fraction; the level used is recorded per class. **Second reference**: the unsorted studies (GSE243292, GSE303823, GSE284141, and GSE138852 and GSE287652 if they carry both labels), same rule; flagged as resting on another study, and flagged again where F7's README shows the pruned panel differs between studies.
- **GSE327289** has no internal control, so its statuses use the second reference only, and the primary labelling must be one that labels GSE327289 (Azimuth was not run on it).
- **Each labelling is taken as primary in turn** (spec 6.5). Flags beside the status, not changing it: the other blind classifier disagrees on broad class; an on-target cell carries off-target markers in range for some class (largest such class recorded).
- **Sensitivity**: quantiles at 1st/99th and 10th/90th (spec 6.4, 6.8).
- **Dataset purity** (spec 6.5): lower bound confirmed / all; upper bound (confirmed + hybrid + unresolved) / all; unsupported and unresolved also separately. Unlabelled cells counted beside, in neither bound.
- **Floor, status version** (spec 6.6 item 2 as written): among unsorted nuclei the authors labelled as neurons, per donor, the share the procedure ends up calling **confirmed** for each off-target class; 95th percentile across donors, as in section 6 above.
- **Detection, status version** (spec 6.7): rule 1 confirmed share > status floor; rule 2 confirmed count ≥ 30, ≥ 50 to quote; rule 4 the other blind classifier agrees on broad class for more than half of the confirmed cells; rule 3, **evidence part only** (my convention, since clustering and differential expression are not run): passes when (a) at least half of the labelling's class-k calls in the sorted fraction are confirmed or hybrid, and (b) the area under the ROC curve of the class-k marker fraction, class-k calls (any status) against on-target cells of the same stratum, is at least **0.90**.
- The doublet score is recorded and described (hybrid against confirmed against on-target), never used as a filter (spec 6.2).

## 11. Teams' labels lead (Mrinal's decision), added 2026-11-13 12:57 UTC

Added after the first real run of `f3_negative.py` (job 63971824, 12:05 UTC) had finished but **before any of its output was opened**. Nothing in sections 1 to 10 is changed.

- **Order of reporting.** For the NeuN-sorted fraction of GSE263468 the report leads with the teams' labellings, each separately: custom team curated (`cus`), custom team per-cell MapMyCells (`cus_mmc`), fable5.1 (`fab`), clawbio (`cla`); then where they agree; then our Azimuth (`az`) and F2's MapMyCells (`f2_mmc`), as the only labellings made without metadata and as the labels for the sorted nuclei a team's QC dropped. The authors' labels are a comparator. For GSE327289 only the teams' labellings (and the authors' as comparator); no new cell typing.
- **Where the teams agree.** Per off-target class k, sorted fraction: (a) `curated_all3`: `cus`, `fab` and `cla` all label the nucleus and all call it k; (b) `curated_ge2`: at least two of `cus`, `fab`, `cla` call it k; (c) `teams4_all_that_labelled`: of `cus`, `cus_mmc`, `fab`, `cla`, at least two label the nucleus and every one that does calls it k. Each with the Korn-Graubard interval over donors and "k of D donors", as in section 9.
- **Every sorted nucleus accounted for.** Composite labellings `<team>+f2` = the team's category where the nucleus is in its object, otherwise F2's MapMyCells category; and `<team>+az` = the same with our Azimuth (primary unplaced rule) filling in. For `cus`, `cus_mmc`, `fab`, `cla`. They go through every analysis of sections 4 to 7 on the `all` and `qc` denominators (`final` would equal the team's own). F2's MapMyCells is the primary filler because it labels every nucleus and cannot abstain; Azimuth is shown beside it. Rule 4 for a composite does not count agreement with its own two parts.
- **What the dropped nuclei are.** For each team (custom: `cus_in_final`; fable5.1; clawbio), the sorted nuclei absent from its object, labelled by `f2_mmc` and by `az`: number, share of the sorted fraction, composition and off-target share with Korn-Graubard intervals; the same among the nuclei it kept, beside it.

## 12. The teams' per-cell CellTypist labels, added 2026-11-13 13:02 UTC

F1's table version 2 (READY 12:56 UTC) adds the per-cell CellTypist labels each team stored (models `Adult_Human_MTG` and `Adult_Human_PrefrontalCortex`), with F1's broad class. Added here, still before any output of this analysis was opened, under Mrinal's "use the teams' labels wherever possible".

- Six labellings: `cus_ct_mtg`, `cus_ct_pfc`, `fab_ct_mtg`, `fab_ct_pfc`, `cla_ct_mtg`, `cla_ct_pfc` (`*_class` columns), present only for cells in that team's object (`*_in_final`). Per cell and made without metadata, but on each team's own normalisation and only after its QC.
- No confidence threshold (best-match labels; the confidence is not used).
- They are analysed as labellings in their own right (sections 4 to 7, 10). They are **not** added to the set of "other labellings" B used by rule 4 or by the agreement table for the other labellings, so every rule fixed in sections 1 to 11 keeps its meaning. Their own rule 4 is judged against the same B set as everyone else's (excluding their own team's labels).
- The MTG model has no pericyte, smooth-muscle or lymphocyte type (F1's README): its `mural` and `lymphoid` are empty by construction.
- The first two runs (jobs 63971824 on table version 1 and 63973095 on version 2) did not include these; their outputs are superseded and were not opened.

## 13. What the interval simulation changes, added 2026-11-13 13:08 UTC

The simulation of spec 6.6 (`sim_intervals.py`, job 63971681, no data; `out/sim/interval_coverage.tsv`) finished before any real output of this analysis was opened. It found: Korn-Graubard as the brief defines it covers 0.91–0.94 with evenly spread contamination over 30–46 donors of unequal size, 0.86–0.93 with dispersed contamination, and 0.83–0.88 when one donor carries half; the bias-reduced Satterthwaite version (column `kg_bm`) covers 0.96–0.98, 0.93–0.98 and 0.88–0.94 in the same cases, about a quarter wider. The 0.5 concentration rule fired in only 33–42% of replicates where one donor carried half the contamination.

- The **headline interval stays Korn-Graubard as the brief defines it**, so all four analysis agents report the same thing. The `kg_bm` interval is printed beside it and the report says it is the one closer to nominal.
- The **0.5 concentration rule stays** as the suppression rule. A second flag at **0.25** is added, for description only: where the top donor holds more than a quarter of a class's off-target nuclei, the report says the pooled interval may under-cover. My convention, motivated by the simulation; not tuned on data.

## Changes after results were seen

### 14. A13's label-to-class tables and the NeuN-gate rule for unspecified neurons (2026-11-13, about 13:25 UTC)

Instructed by Mrinal after the label results of run 3 (job 63973191) had been seen. Neither change is mine and neither was chosen by looking at a result; both results are kept: run 3 under F1's provisional mapping in `f1_provisional/`, the rerun under these rules as the current one.

- **Class tables.** `decisions/label_to_class/` (A13; `panhuman_azimuth`, `seaad_mtg`, `team_labels`), read by contract C8: the deepest label that maps to one of the twelve classes wins; `outside_vocabulary` at a deep level is not a veto, the reader moves up to the parent. Readers:
  - Azimuth: the levels of `az_path`, deepest first. Unplaced stays as in section 1 (from `az_unplaced` and confidence).
  - SEA-AD MapMyCells (custom team's and F2's): supertype first (`cus_mmc_supertype`, F2's `mmc_supertype`), then subclass, then class. `Micro-PVM_1` maps to `other_myeloid` (Mrinal's decision, as in A13's table).
  - Custom team curated: `cus_cell_state`, then `cus_cell_type`, then `cus_cell_class`.
  - fable5.1 curated: `fab_fine`, then `fab_type`, then `fab_coarse`.
  - Teams' CellTypist MTG labels: by the SEA-AD supertype table, since they are SEA-AD supertype names; the one name absent from the taxonomy (`VLMC_2`) keeps F1's class.
  - Not covered by A13, F1's class kept: clawbio, the teams' CellTypist PFC labels, and the authors' labels (A13 found no class differing from F1 for the authors).
- **Unspecified neurons are on-target in the NeuN-sorted fraction** (Mrinal's rule). A new category `neuron_unspecified`:
  - Which nuclei: a nucleus whose C8 class is `outside_vocabulary` but which is labelled as a neuron. For Azimuth, a placed path under `Neuron`; that includes `Neuron of retina`, which is counted and reported separately. For custom and fable5.1, a label carrying the term neuron (CL:0000540): custom's `Neuron, unresolved (study-specific)` and its states, and `Neuron (unresolved)`; fable5.1's `Neuron (unresolved)` and `Neuron FOXP2+/PDE10A+ (GSE303823-specific)`.
  - In GSE263468 it is on-target: in `on_target`, never in `off_target` or `not_placed`. In GSE327289 it is reported apart, in `not_placed`; it is neither on- nor off-target there.
  - The number of sorted nuclei the rule affects is reported per labelling.
- Rule 4's vocabularies come from the same tables. SEA-AD now reaches mural, fibroblast, lymphoid and other myeloid at supertype level.
