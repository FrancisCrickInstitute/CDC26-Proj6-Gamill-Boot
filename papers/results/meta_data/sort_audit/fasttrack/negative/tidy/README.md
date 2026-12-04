# F3 tidy tables (negative sort test, fast track)

**Current version: A13's label-to-class tables** (THRESHOLDS.md section 14), from `f3_negative.py --a13` (job 63973395) and `f3_status.py --primary-only --a13` (job 63973433), with F1 table v2 (md5 ec285d08…), F2 labels (md5 d7278f61…), F7 evidence (sha256 33b268cb…) and F6's RBFOX3 per cell. The earlier version on F1's provisional mapping is in `../f1_provisional/tidy/` and `../f1_provisional/tidy_with_status/`. Selection and renaming only. Rules: `../THRESHOLDS.md`. Shares are proportions (0–1), not percent. Category `neuron_unspecified` (a neuron of unknown type) is on-target in the NeuN-sorted fraction (Mrinal's rule) and counted in `on_target` there.

| File | One row per | What |
|---|---|---|
| `offtarget_share.tsv` | labelling × denominator × stratum | **Headline.** Off-target share of GSE263468's NeuN-sorted nuclei (all ten non-neuronal classes together), with Korn-Graubard (`kg_lo/hi`, primary), Wilson, and bias-reduced Korn-Graubard (`kg_bm_lo/hi`, closer to nominal in the simulation); donor statements; the unsorted share of the same labelling (`unsorted_*`); the within-donor sorted/unsorted ratio (`ratio`, `ratio_lo/hi`, t interval on the log) and the tenfold positive-control verdict; the same restricted to paired donor × region × chemistry units (`paired_*`) |
| `neun_sorted_composition.tsv` | labelling × denominator × stratum × class or category | Share of each of the twelve broad classes and of `outside_vocabulary`, `unplaced` (Azimuth only), `empty_label`, `not_in_object` (removed by that team's QC), plus aggregates `on_target`, `off_target`, `not_placed` |
| `ratio_by_class.tsv` | labelling × class × denominator × stratum × pairing | Within-donor ratio per off-target class (only classes with ≥ 30 sorted nuclei get a ratio) |
| `ratio_by_donor.tsv` | labelling × donor | Per donor: sorted and unsorted nuclei, off-target nuclei, shares, ratio (0.5 added to both counts when either is 0; `half_cell_added`). Denominator all, all chemistries |
| `detection_labels.tsv` | labelling × class × denominator × stratum | Detection rules 1 (above floor), 2 (≥ 30, ≥ 50), 4 (another labelling agrees), donors k/D, protocol-level claim, call. Rule 3 needs `status_detection.tsv` |
| `floor.tsv` | labelling × class × denominator × stratum × donor set | False-positive floor: 95th percentile across donors of the share of the authors' unsorted neurons the labelling calls each class |
| `gse327289_composition.tsv` | labelling × denominator × class or category | GSE327289; `off_target` = outside the authors' vascular/immune target set with microglia off-target; `off_target_secondary` = microglia counted as on-target (SEA-AD-based labels cannot separate microglia from perivascular macrophages) |
| `status_counts.tsv` | labelling × reference × quantiles × fraction × denominator × stratum × class × status | Per-cell statuses of spec 6.4 from F7's marker evidence (when the status job finishes) |
| `status_detection.tsv` | as above × class | Detection, status version (rules 1, 2, 3 evidence part, 4) |

Labellings (`labelling_kind` column): team curated `cus`, `fab`, `cla`; team per-cell MapMyCells `cus_mmc`; team per-cell CellTypist `*_ct_mtg`, `*_ct_pfc` (these fail the tenfold positive control: do not use them as measures of contamination); team labels with QC-dropped nuclei filled by F2's MapMyCells (`*+f2`) or by Azimuth (`*+az`); ours blind `az` (Azimuth, confidence ≥ 0.5; variants `az_raw`, `az_c0.3`, `az_c0.7`), `f2_mmc`; `author` (comparator). Denominators: `all` deposited nuclei; `final` = in that team's object; `qc` = ≥ 300 genes and ≤ 5% mitochondrial. Strata: `all`, `10x`, `dropseq`, `chem:10x_3p_v2`, `chem:10x_3p_v3`.


Added with A13:

| File | One row per | What |
|---|---|---|
| `rbfox3_by_status.tsv` | labelling × fraction × stratum × status × class | RBFOX3 (NeuN) detection against the per-cell statuses: share with ≥ 1 count (KG over donors), rate per 1,000 counts, expected share at 1,000 counts (Poisson), and the share expected if the nuclei carried RBFOX3 at the on-target neurons' rate at their own depth |
| `what_moved_f1_to_a13.tsv` | study × fraction × labelling × category | Nuclei and share under F1's provisional mapping and under A13's tables, and the difference (denominator all, all chemistries) |
| `status_sensitivity.tsv` | study × target set × labelling × reference × quantiles × stratum | Status shares (sorted fraction, denominator all) under the second reference and the 1/99, 10/90 quantiles, with differences from the primary configuration |
| `status_sensitivity_detection.tsv` | labelling × class × stratum × reference × quantiles | Detection call and protocol-level claim under each configuration, flagged where they differ from the primary |
| `status_full_vs_primary_check.tsv` | study × reference × quantiles | The full run's primary rows against the primary-only run (0 rows differ) |
