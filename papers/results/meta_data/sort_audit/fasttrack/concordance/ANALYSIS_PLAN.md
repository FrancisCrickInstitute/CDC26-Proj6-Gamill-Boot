# F4 concordance: analysis plan, fixed before any real data were read

Written 2026-11-13, 11:55 UTC, by agent F4, before `harvest/READY` existed and before any real label was read. Every threshold and rule below is fixed here. If one changes after a result is seen, `REPORT.md` says so and gives both results.

## Inputs

- `results/sort_audit/fasttrack/harvest/cells.tsv.gz` (F1), read with `keep_default_na=False`, all columns as strings.
- `results/sort_audit/fasttrack/mmc_gse263468/labels.tsv.gz` (F2), joined on `cell_key`, if it exists when the job runs.
- Nothing else. Broad classes are F1's (`*_class`, `cus_mmc_broad`, `mmc_broad`); this analysis does not remap labels.

## Labellings (sources)

| Source | Broad class column | In the source's object when |
|---|---|---|
| `authors` | `author_class` | always (an empty value is "no label") |
| `azimuth` (ours, blind, per cell) | `az_class` | `az_final` or `az_class` is non-empty |
| `custom_curated` | `cus_class` | `cus_in_final` is `true` |
| `custom_mmc` (per cell) | `cus_mmc_broad` | `cus_in_final` is `true` |
| `fable` | `fab_class` | `fab_in_final` is `true` |
| `clawbio` | `cla_class` | `cla_in_final` is `true` (skipped if the columns are absent or never true) |
| `f2_mmc` (ours, blind, per cell) | `mmc_broad` from F2's file | the cell is in F2's file |

Per cell and source, one **state**: one of the twelve broad classes; `outside_vocabulary`; `no_label` (in the object, empty class); `absent` (not in the object: removed by that source's QC or doublet step, or never loaded). Azimuth cells with `az_unplaced` = `true` are `outside_vocabulary` whatever `az_class` says (spec 6.4, rule 1). A class value that is none of the twelve and not `outside_vocabulary` is counted as `outside_vocabulary` and listed in `input_checks.tsv`.

A pair of sources covers a study when each labels at least one cell of it with one of the twelve classes. Every covering pair is analysed, in both directions for transition tables (A to B and B to A).

## Subsets

Every study as a whole. Where a study has more than one `fraction` value: each fraction. Where it has more than one `chemistry_family`: each family. Where it has both: each fraction-by-family cell. (In practice this applies to GSE263468 only.)

## Cell accounting

Every deposited cell of the subset gets exactly one status for a pair, by the first rule that fits:

1. both sides in a class of the shared set S (below): `compared`
2. both sides in one of the twelve classes but at least one class outside S: `class_not_shared`
3. absent from both: `absent_from_both`
4. absent from A: `absent_from_<A>`; 5. absent from B: `absent_from_<B>`
6. neither side has a class (each is `no_label` or `outside_vocabulary`): `unlabelled_by_both`
7. A `outside_vocabulary` / `no_label`: `outside_vocabulary_<A>` / `no_label_<A>`
8. the same for B

The statuses sum to the subset's deposited cells; the code asserts it. The full 15 x 15 state cross-tab is also written (it is the transition table).

## Classes both sides can express

For a study, E_X is the set of broad classes source X gives to at least one cell of the study (any fraction). The shared set is S = E_A ∩ E_B. Every per-class value and every summary is restricted to S. A class outside S gets a row with its counts, no value, and the note saying which side never uses it. Cells either side put in a class outside S are `class_not_shared`: excluded from the both-labelled denominator, counted as disagreement in the all-cells denominator.

## Two denominators

- `both_labelled`: cells with a class in S on both sides (status `compared`).
- `all_cells`: every deposited cell of the subset. For class k, A_k and B_k are taken over all cells; a cell one side did not place in a class of S is in the other side's set only. Overall agreement counts every cell not placed in the same class of S by both as disagreement, including cells neither side labelled. A cell neither side placed in S enters no class's union, so it does not enter any Jaccard value.

## Metrics

- **Per-class Jaccard** J_k = |A_k ∩ B_k| / |A_k ∪ B_k|, summed over donors (ratio estimator).
- **Suppression**: when |A_k ∪ B_k| < 30 cells in the subset, the value and its intervals are not reported (counts are). A class empty on both sides has no value.
- **Unweighted mean** over classes in S with a non-suppressed value; the class set is fixed from the full subset and kept in every jackknife replicate (a class whose union is empty in a replicate is skipped in that replicate).
- **Cell-weighted mean**: the same classes, weight (|A_k| + |B_k|) / 2. (A union weight would make it identical to the pooled value.)
- **Pooled Jaccard**: Σ_k |A_k ∩ B_k| / Σ_k |A_k ∪ B_k| over S. On `both_labelled` it equals a / (2 − a) for overall agreement a.
- **Overall agreement**, **Cohen's kappa** on both denominators (on `all_cells`, unlabelled cells take a "none" label on each side that never matches the other side's "none"). **ARI** and **AMI** (sklearn's arithmetic-mean AMI, as in the skill) on `both_labelled` only: a partition index has no way to count an unlabelled cell as disagreement except by inventing a singleton cluster.

## Intervals (the donor is the unit; `donor` as F1 defines it, the library where a library pools donors)

All statistics are computed from the donor x state(A) x state(B) count table, never by re-reading cells.

- **Per-class Jaccard, primary**: Wilson score interval on the effective sample size, from the `celltype-concordance` skill's `clustered_proportion` (variance of the ratio estimator from donor residuals, corrected for unequal donor sizes; Satterthwaite degrees of freedom; n_eff deflated by (z/t_df)², truncated at the cell count; n_eff = number of contributing donors when the variance estimate is zero). Beside it: Clopper-Pearson on the same n_eff, the donor-unit interval (Wilson on the number of donors), and the naive cell-level interval (for contrast only).
- **Per-class Jaccard, jackknife**: delete-one-donor pseudo-values, t quantile. Two versions: on the Satterthwaite df (as the skill does and as its simulation validated) and on D − 1 (as the fast-track plan section 4 states). The leave-one-donor-out range is given beside it.
- **Summary measures** (agreement, pooled, means, kappa, ARI, AMI): delete-one-donor jackknife on pseudo-values, t on the Satterthwaite df of donor sizes (and on D − 1), leave-one-donor-out range. For agreement and pooled Jaccard, the skill's Wilson interval on n_eff (transformed by a / (2 − a) for pooled) is given as well, because it is the one its coverage simulation supports.
- Donors with no cell in the relevant union are dropped and add no degrees of freedom. Fewer than two donors: no interval.
- Signed measures (kappa, ARI, AMI) are clipped to [−1, 1], the others to [0, 1].

## Verdict per class

Threshold **0.75**, from Hennig's guideline for the bootstrap Jaccard in cluster stability (fpc `clusterboot` documentation, read 2026-11-13: "a valid, stable cluster should yield a mean Jaccard similarity value of 0.75 or more"). It is a cluster-stability convention, not a published threshold for agreement between two annotations; none was found. Primary verdict on the primary (Wilson n_eff) interval: `concordant` if the lower bound ≥ 0.75, `discordant` if the upper bound < 0.75, else `inconclusive`; no interval: `inconclusive`. Reported beside it: the same verdict on the jackknife interval, and a secondary verdict at 0.85, Hennig's "highly stable". Where J > 0.95, the donor-unit interval is quoted too, because the skill's simulation found the primary interval undercovers there when disagreement sits in a few donors.

## Which labelling agrees best with the authors

For each study (and each GSE263468 fraction), each pair of non-author sources X and Y: on the cells that the authors, X and Y all place in a class of S3 = E_authors ∩ E_X ∩ E_Y (`common_cells`), and on all deposited cells (`all_cells`, same S3), the pooled Jaccard and kappa of X against the authors minus those of Y against the authors, with a delete-one-donor jackknife interval for the difference (same donors left out on both sides). The intervals of different pairs in the summary table are not independent, so differences are judged on this paired interval only.

## Caveats that are fixed in advance and printed with the results

- Team labels (custom, fable5.1, clawbio) were made by pipelines that could see the sort column, and curated labels are smoothed over clusters. Azimuth and the MapMyCells labels (`custom_mmc`, `f2_mmc`) used no metadata.
- fable5.1 removed doublets; clawbio loaded only AD and control donors of GSE303823 and GSE327289: those cells are `absent` for them.
- GSE138852: the unit is the library (two donors each), six of them, so at most 5 degrees of freedom.
- GSE284141's deposit precedes the authors' QC: cells the authors removed have no author label.
- GSE263468: gene gaps and shallow Drop-seq libraries; results are given by chemistry.
- Broad-class mappings are F1's provisional ones.

## Addendum, 12:05 UTC, before any result was computed

F1's draft table (`harvest/build1/`, header and `vocab_to_class.tsv` read; no label counts per pair looked at) has a column the plan did not list: `author_in_object`, `false` for GSE284141 cells that are in the deposit but not in the authors' own object. The authors' presence rule is therefore: `absent` where `author_in_object` is `false`, otherwise in the object. Nothing else changes. Facts from the same files that bear on the comparisons: GSE287652's authors give cluster numbers only (no class), so no pair with the authors exists for it; GSE138852's authors label neurons only as `neuron` (outside the vocabulary), so excitatory and inhibitory neurons are outside the shared set there.

## Addendum, 13:05 UTC: Mrinal's decisions, recorded before any real number was computed

1. **The cell-by-cell mapping is the core deliverable** (`cell_mapping.tsv.gz`, `f4_cell_mapping.py`, rules in `cell_mapping_README.md`). Every later table (trajectories, accounting, transitions, Jaccard, kappa, ARI, AMI) is computed from it and nothing else. The relation of each source's label to the authors' (`same`, `finer`, `coarser`, `different`, `not_comparable`, `missing`) is judged from the broad class and each label's resolution, not from an ontology crosswalk (the README gives the rule).
2. **The teams' labels are primary**: authors against custom curated, custom per-cell MapMyCells, fable5.1 and clawbio, each separately, and whether the teams agree with each other. Ours (Azimuth, F2's MapMyCells) are secondary: they fill the cells no team labels. The best-available label per cell (`mapped_*`) is taken from the first of custom curated, fable5.1, clawbio, custom MapMyCells, F2 MapMyCells, Azimuth that gives a class, and the file says which supplied it. It is compared with the authors as one extra labelling.
3. **Verdict threshold stays 0.75** (no other source was found).
4. **Disagreements that come only from the Cell Ontology hierarchy** count as disagreements and are reported separately. No comparison here uses ontology ancestry (F1 maps every label to a class by meaning; the fine-level relation uses names and resolution), so the count is zero by construction; the nearest case, fable5.1's GSE303823 "Neuron FOXP2+/PDE10A+" (sent outside the vocabulary because the team gave it the generic CL term "neuron"), is counted separately.
5. **F2's broad classes use F1's rule** (subclass, with the supertype deciding where it names another class: Pericyte and SMC → mural, Monocyte → other myeloid, Lymphocyte → lymphoid), taken from the classes F1 gave the custom team's identical SEA-AD labels. The number of cells F2's alternative (subclass-only) rule would move is reported.
6. Only F2's labels with `mmc_gse263468/READY` are used (READY written 12:06 UTC).
7. Never read, list, open or copy `META_DATA.xlsx` in the project root.
