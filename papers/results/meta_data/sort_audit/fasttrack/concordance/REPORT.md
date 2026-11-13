# F4: what each source called every cell, and how far the labellings agree

Agent F4 of the fast track, 2026-11-13. Run `real_r1`, NEMO job 63973157 (16 CPUs, 2 min 34 s, 2.4 GB peak), on F1's `harvest/cells.tsv.gz` (READY) and F2's `mmc_gse263468/labels.tsv.gz` (READY 12:06 UTC). NEMO folder `results/sort_audit/fasttrack/concordance/`; scripts in `code/` there and beside this file; tables in `runs/real_r1/` (locally `results/real_r1/`). Rules fixed in advance: `ANALYSIS_PLAN.md` (written 11:55 UTC, addenda 12:05 and 13:05, all before any result).

**The core output is the cell-by-cell mapping**, `cell_mapping.tsv.gz` (891,195 rows, one per deposited cell of the seven studies; `cell_mapping_README.md` beside it). For each cell it gives the authors' label (fine and major) and broad class, and for every other labelling its label, broad class, and relation to the authors' label (`same`, `finer`, `coarser`, `different`, `not_comparable`, `missing` with the reason), plus the best available label and which source supplied it. Everything below is computed from that file and nothing else: trajectories (`trajectories/`), cell accounting, transitions, Jaccard, kappa, ARI and AMI.

**Whose labels.** The teams' labels are primary (Mrinal's decision): custom curated and custom per-cell MapMyCells, fable5.1 curated, clawbio curated. They were made by pipelines that could see the sort column and the study, and the curated ones are smoothed over clusters. Ours, Pan-human Azimuth (four Tier 1 studies) and F2's MapMyCells (GSE263468), are the only labels made without access to metadata. Their main use here is filling the cells no team labels. **We have no labels of our own for the three Tier 2 studies** (GSE327289, GSE138852, GSE287652); there, the mapping is against the teams' labels only. **GSE287652 cannot be compared with its authors at all**: its deposit gives Seurat cluster numbers only.

## 1. Headline: agreement with the authors' broad classes

Pooled Jaccard (Σ|A∩B| / Σ|A∪B| over the classes both sides use) on the cells both label, with the delete-one-donor jackknife 95% interval (t on Satterthwaite df). Teams first, then the best available label, then ours.

| Labelling | GSE263468 (46 donors) | GSE243292 (15) | GSE303823 (20) | GSE284141 (16) | GSE327289 (71) | GSE138852 (6 libraries) |
|---|---|---|---|---|---|---|
| custom curated (team) | 0.996 [0.995, 0.997] | 0.981 [0.977, 0.986] | 0.982 [0.973, 0.993] | 0.930 [0.879, 0.981] | 0.957 [0.948, 0.967] | 0.985 [0.969, 1.000] |
| custom MapMyCells, per cell (team) | 0.941 [0.926, 0.957] | 0.881 [0.860, 0.902] | 0.821 [0.679, 0.967] | 0.847 [0.777, 0.916] | 0.993 [0.991, 0.995] | 0.955 [0.880, 1.000] |
| fable5.1 curated (team) | 0.995 [0.994, 0.997] | 0.989 [0.984, 0.993] | 0.844 [0.706, 0.989] | 0.875 [0.812, 0.939] | 0.985 [0.981, 0.988] | 0.996 [0.985, 1.000] |
| clawbio curated (team) | 0.995 [0.994, 0.996] | 0.987 [0.984, 0.991] | 0.990 [0.982, 0.997] (8 donors) | 0.887 [0.829, 0.945] | 0.999 [0.999, 1.000] (23 donors) | 0.987 [0.964, 1.000] |
| best available (teams first, ours for the rest) | 0.990 [0.988, 0.993] | 0.957 [0.951, 0.963] | 0.798 [0.632, 0.969] | 0.850 [0.787, 0.912] | 0.956 [0.946, 0.966] | 0.982 [0.966, 0.998] |
| Azimuth (ours, no metadata) | 0.994 [0.993, 0.996] | 0.950 [0.941, 0.959] | 0.976 [0.966, 0.986] | 0.915 [0.884, 0.946] | none | none |
| F2 MapMyCells (ours, no metadata) | 0.938 [0.923, 0.954] | none | none | none | none | none |

Cohen's kappa on the same cells, jackknife interval:

| Labelling | GSE263468 | GSE243292 | GSE303823 | GSE284141 | GSE327289 | GSE138852 |
|---|---|---|---|---|---|---|
| custom curated | 0.996 [0.995, 0.997] | 0.987 [0.984, 0.990] | 0.988 [0.981, 0.996] | 0.956 [0.921, 0.991] | 0.969 [0.962, 0.976] | 0.986 [0.969, 1.000] |
| custom MapMyCells | 0.943 [0.927, 0.961] | 0.914 [0.895, 0.932] | 0.869 [0.761, 0.986] | 0.898 [0.847, 0.950] | 0.995 [0.994, 0.996] | 0.956 [0.877, 1.000] |
| fable5.1 | 0.996 [0.994, 0.997] | 0.992 [0.989, 0.996] | 0.886 [0.782, 1.000] | 0.918 [0.872, 0.964] | 0.990 [0.987, 0.993] | 0.996 [0.986, 1.000] |
| clawbio | 0.995 [0.994, 0.997] | 0.991 [0.989, 0.994] | 0.993 [0.988, 0.998] | 0.926 [0.885, 0.969] | 1.000 [0.999, 1.000] | 0.987 [0.963, 1.000] |
| best available | 0.990 [0.988, 0.993] | 0.970 [0.966, 0.975] | 0.852 [0.725, 0.989] | 0.900 [0.855, 0.947] | 0.968 [0.961, 0.975] | 0.983 [0.967, 1.000] |
| Azimuth | 0.994 [0.992, 0.996] | 0.965 [0.958, 0.972] | 0.984 [0.977, 0.991] | 0.945 [0.925, 0.967] | none | none |
| F2 MapMyCells | 0.939 [0.922, 0.957] | none | none | none | none | none |

On **all deposited cells**, a cell either side did not place in a shared class counts against the pair. The pooled Jaccard then falls to 0.86–0.94 for the teams on GSE263468 and GSE243292, mostly through cells their QC removed, and to 0.62–0.82 on GSE303823. It falls to 0.40–0.47 on GSE284141, where half the deposit is not in the authors' own object, and to 0.80 for Azimuth on GSE263468, through its unplaced cells (section 4). The best available label has the widest coverage: 0.990 [0.988, 0.993] on all of GSE263468, 0.952 [0.946, 0.958] on GSE243292. Full tables, with Wilson intervals and AMI and ARI: `report_auto.md` sections 2 and 7, `summary_metrics.tsv`.

What the numbers mean:

- **The teams' curated labels agree with the authors almost perfectly on the cortical Tier 1 studies** (pooled J ≥ 0.98, kappa ≥ 0.99). They are cluster-smoothed and made with sight of the metadata, and agreement at broad-class level is the easy part.
- **Per-cell labels agree less than curated ones.** The custom team's MapMyCells is 0.82–0.94 on the Tier 1 studies; F2's MapMyCells, run blind and per cell, gives 0.938 on GSE263468, the same as the custom team's run of the same method. Most of the gap is Drop-seq (section 5).
- **Our blind Azimuth agrees nearly as well as the curated teams on the cells it places**: 0.994 on GSE263468, 0.976 on GSE303823. But it declines to place about one cell in five (section 4).

## 2. Which labelling agrees best with the authors

The intervals in section 1 share cells and donors, so labellings are compared pairwise on the same cells: those the authors and both labellings place in a class all three use. The interval is a paired jackknife for the difference (`contrasts_vs_authors.tsv`; `report_auto.md` section 3).

- **The three curated teams are indistinguishable on GSE263468**: custom − fable5.1 +0.0001 [−0.0001, 0.0002], custom − clawbio −0.0001 [−0.0004, 0.0001]. On GSE243292 custom is ahead by 0.001–0.002, a significant but negligible margin.
- **Curated beats per-cell MapMyCells everywhere it can be tested**: custom curated − custom MapMyCells +0.045 [0.032, 0.058] on GSE263468 and +0.072 [0.056, 0.088] on GSE243292.
- **Our blind Azimuth is slightly behind the curated teams on cortex.** On GSE263468, custom − Azimuth is +0.0023 [0.0015, 0.0031] and fable5.1 − Azimuth +0.0027 [0.0018, 0.0035]. On GSE243292, custom − Azimuth is +0.030 [0.022, 0.038] and fable5.1 − Azimuth +0.022 [0.014, 0.031]. Azimuth beats the per-cell MapMyCells on both: custom MapMyCells − Azimuth is −0.029 [−0.037, −0.020] and −0.045 [−0.060, −0.030].
- **F2's blind MapMyCells equals the custom team's MapMyCells** (+0.003 [0.002, 0.004] in the custom team's favour on GSE263468). It is behind the curated teams by about 0.05.
- **Answer to the question**: on cortical tissue our blind labelling agrees with the authors slightly less well than the teams' curated labels, by 0.2 to 3 points of Jaccard on the cells both place, and as well as or better than the teams' own per-cell labels. On all cells it is behind, because of its unplaced cells. On GSE303823, which contains striatum, it is the labelling that agrees best with the authors on inhibitory neurons: J 0.973 [0.955, 0.984] over a union of 18,250 cells. Compare custom curated 0.951 [0.880, 0.981], which excludes the 11,575 cells it left outside its vocabulary (union 7,491), clawbio 0.968 on 8 donors, fable5.1 0.56 and custom MapMyCells 0.62 (section 3).

## 3. Where the labels and the authors' disagree most, and where those cells went

Per class, both-labelled denominator. Full list with verdicts and intervals: `report_auto.md` sections 4–5, `per_class_jaccard.tsv`, `transitions.tsv`. Full label-level trajectories: `trajectories/trajectories_<study>.md`.

1. **GSE303823: about 11,000 of the authors' "Inhibitory neuron" cells are striatal medium spiny neurons, and the teams do not call them inhibitory.**
   - Of the authors' 19,215 inhibitory neurons, Azimuth calls 92.5% inhibitory: D2 MSN 5,600, D1 MSN 4,195 and eccentric MSN 1,049, plus cortical interneurons.
   - custom curated puts 60.2% (11,575) outside the vocabulary, as "Neuron, unresolved (study-specific)".
   - fable5.1 calls 31.9% excitatory (5,649 "L2/3 IT") and puts 24.1% outside the vocabulary ("Neuron FOXP2+/PDE10A+").
   - The custom team's MapMyCells, whose SEA-AD reference is cortical and has no MSN, calls 36.1% excitatory (L5/6 NP, L5 ET, L2/3 IT).
   - clawbio did not load 65% of these cells (DLB and PDD donors).
   - Consequences: J for inhibitory neurons is 0.56 [0.27, 0.81] for fable5.1 and 0.62 [0.40, 0.80] for custom MapMyCells. Both are inconclusive and wide, because the striatal tissue sits in 8 of the 20 donors. The best available label, which takes a team's label first, calls 47.6% of the authors' inhibitory neurons excitatory. Here the teams-first rule makes the mapping worse than our Azimuth alone.
2. **GSE327289: perivascular macrophages become microglia in every SEA-AD-based labelling.**
   - The authors' 7,240 PVM go 97.6% to microglia under custom MapMyCells (other myeloid J 0.42 [0.20, 0.68], discordant) and 98.5% under custom curated. Custom curated has no other-myeloid class at all, so its 7,632 cells (20%) are excluded as `class_not_shared`.
   - fable5.1 splits them 48% other myeloid and 47% microglia.
   - SEA-AD's "Microglia-PVM" subclass lumps the two, so this is a limit of the vocabulary, not a labelling error. It is reported separately for that reason: 7,063 cells (custom MapMyCells) and 3,371 (fable5.1) are counted as disagreement and can be read either way.
3. **GSE263468: the vascular classes are discordant for every labelling, on very few author cells.**
   - The authors label 28 endothelial, 133 pericyte and 22 VLMC nuclei. J is 0.06–0.46 for mural, 0.08–0.41 for endothelial and 0.08–0.57 for fibroblast across the sources: discordant for every labelling, except fable5.1's fibroblast (inconclusive) and the fibroblast values suppressed for custom curated and Azimuth.
   - The per-cell MapMyCells labels call several hundred of the authors' excitatory neurons vascular: custom MapMyCells 304 mural, 171 endothelial, 166 fibroblast; F2 429, 213, 155.
   - Read with care. These calls on neuronal nuclei are more likely an artefact of this deposit's gene gaps and shallow Drop-seq libraries than vascular cells. F3's negative test should not count them as contamination without marker support.
4. **GSE284141**: the authors' fibroblasts go to mural under custom curated (59%, J 0.007) and fable5.1 (26%). 10–12% of the authors' excitatory neurons are oligodendrocytes for fable5.1 and clawbio.
5. **Azimuth's OPC, microglia and vascular cells are often unplaced.**
   - Of the authors' OPCs, 57.6% (GSE243292) and 76.7% (GSE284141) are unplaced or outside the vocabulary for Azimuth, and 21% of GSE243292's microglia.
   - These cells leave the both-labelled comparison and count against Azimuth on all cells.

**Per-class verdicts** at the pre-set threshold 0.75 (Wilson interval on the effective sample size). C concordant, I inconclusive, D discordant; whole study, both labelled:

| Study | custom curated | custom MapMyCells | fable5.1 | clawbio | Azimuth | F2 MapMyCells |
|---|---|---|---|---|---|---|
| GSE263468 | C6 D2 (End, Mur) | C6 D3 (End, Mur, Fib) | C6 I1 D2 | C6 D3 | C6 D2 (End, Mur) | C5 I1 D3 |
| GSE243292 | C7 | C4 I3 (OPC, Mic, End) | C7 | C7 | C4 I3 (OPC, Mic, End) | |
| GSE303823 | C7 I1 | C3 I4 (Exc, Inh, Mic, End) | C4 I4 | C7 | C6 I1 | |
| GSE284141 | C6 I3 D1 (Fib) | C4 I4 D2 | C5 I4 D1 | C6 I3 D1 (End) | C8 I1 D1 (Lym) | |
| GSE327289 | C4 | C4 D1 (Mye) | C5 | C5 | | |
| GSE138852 | C3 I1 | C2 I2 | C2 I2 | C2 I2 | | |

A class one side never uses in that study is not compared. That is 1–8 classes per pair: for example, GSE243292's authors use seven classes, GSE138852's authors have no neuron classes (their "neuron" names neither type), and GSE327289's authors label only vascular and immune cells. Classes whose union is under 30 cells are suppressed: GSE263468's fibroblast for custom curated and Azimuth (unions of 23 and 16 cells), and GSE138852's endothelial for every team (24–27).

## 4. Sensitivity analysis fixed in advance: Azimuth's unplaced cells

125,974 Azimuth cells are unplaced (`Unassigned`, or a label path that is not one chain) but carry a class. The pre-set rule counts them as unresolved. Giving them their class instead (`sensitivity_az_unplaced_kept/`) changes Azimuth's pooled Jaccard as follows:

| Study | Both labelled: rule → kept | All cells: rule → kept |
|---|---|---|
| GSE263468 | 0.994 → 0.975 [0.970, 0.981] | 0.799 → 0.915 [0.902, 0.928] |
| GSE243292 | 0.950 → 0.906 [0.884, 0.926] | 0.765 → 0.873 [0.848, 0.898] |
| GSE303823 | 0.976 → 0.956 [0.938, 0.976] | 0.822 → 0.891 [0.837, 0.949] |
| GSE284141 | 0.915 → 0.776 [0.721, 0.830] | 0.355 → 0.378 [0.324, 0.430] |

The unplaced cells agree with the authors less often than the placed ones, so the rule trades coverage for accuracy, as intended. Either way, Azimuth's all-cells agreement stays below the curated teams'.

## 5. GSE263468 by fraction and chemistry

Pooled Jaccard, both labelled, jackknife interval (all nine subsets are in `summary_metrics.tsv`; donors: 46 sorted, 41 unsorted, 27 with 10x, 37 with Drop-seq):

| Labelling | NeuN-sorted | Unsorted | 10x | Drop-seq |
|---|---|---|---|---|
| custom curated | 0.997 [0.996, 0.998] | 0.994 [0.993, 0.996] | 0.998 [0.998, 0.999] | 0.990 [0.988, 0.992] |
| custom MapMyCells | 0.940 [0.924, 0.957] | 0.943 [0.927, 0.961] | 0.989 [0.986, 0.993] | 0.849 [0.832, 0.867] |
| fable5.1 | 0.996 [0.995, 0.997] | 0.994 [0.992, 0.996] | 0.999 [0.999, 0.999] | 0.987 [0.984, 0.990] |
| clawbio | 0.996 [0.995, 0.997] | 0.993 [0.991, 0.996] | 0.999 [0.998, 0.999] | 0.988 [0.985, 0.990] |
| best available | 0.991 [0.989, 0.993] | 0.989 [0.986, 0.992] | 0.995 [0.994, 0.996] | 0.980 [0.974, 0.985] |
| Azimuth | 0.996 [0.995, 0.997] | 0.991 [0.988, 0.994] | 0.998 [0.998, 0.999] | 0.984 [0.980, 0.988] |
| F2 MapMyCells | 0.937 [0.921, 0.954] | 0.940 [0.923, 0.957] | 0.986 [0.982, 0.990] | 0.840 [0.821, 0.860] |

The sorted and unsorted fractions agree equally well. **Chemistry is what matters**: per-cell MapMyCells drops from 0.99 on 10x to 0.84–0.85 on Drop-seq, and Azimuth's coverage drops (all-cells J 0.85 on 10x, 0.70 on Drop-seq). The curated labels hardly move, as cluster smoothing would predict.

## 6. Do the teams agree with each other?

From the mapping (`teams_agree`; four team labellings, custom counted twice), the cells where every team that labels the cell gives the same broad class:

| Study | All teams agree | Disagree | One team only | No team |
|---|---|---|---|---|
| GSE263468 | 90.3% | 2.9% | 2.9% | 4.0% |
| GSE243292 | 92.4% | 5.5% | 1.8% | 0.3% |
| GSE303823 | 87.5% | 6.3% | 6.0% | 0.2% |
| GSE284141 | 80.5% | 7.7% | 4.6% | 7.2% |
| GSE327289 | 76.7% | 22.4% | 0.7% | 0.2% |
| GSE138852 | 88.3% | 10.0% | 0.7% | 1.0% |
| GSE287652 | 77.9% | 12.6% | 8.0% | 1.4% |

Pairwise, the three curated teams agree at pooled J 0.98–0.999 on the Tier 1 cortical studies. Agreement with the custom per-cell MapMyCells is lower (0.79–0.98), and agreement is lowest on GSE327289 (0.71–0.87), where the vascular and immune subclasses are split differently (`report_auto.md` section 8).

## 7. Methods, and what departs from the brief

- **Statistics**: the `celltype-concordance` skill's module, copied unchanged (`celltype_concordance_stats.py`, sha256 5f40f8c6…, from commit 1480b17; the worktree was not edited). Per class: Wilson on the effective sample size (variance from donor residuals corrected for unequal donor sizes, Satterthwaite df, n_eff = donors when the variance is zero) is the primary interval; Clopper-Pearson, donor-unit, the jackknife (Satterthwaite df and D − 1) and the leave-one-donor-out range are given beside it. Summary measures use the delete-one-donor jackknife, all from donor × class × class count tables.
- **Checked**: 16 tests compare every count-table result with brute-force recomputation from the cells, including every leave-one-donor-out value, and with scikit-learn's kappa, ARI and AMI. 16 passed locally and in NEMO jobs 63971583, 63971657 and 63973156.
- **Departure**: the jackknife uses Satterthwaite df, not D − 1 as plan §4 says, because the skill's coverage simulation validated that version. The D − 1 interval is in every table (`jk_dm1_*`).
- **Pooled Jaccard on all cells** is Σ intersections / Σ unions. A cell neither side placed in a shared class enters no union; "Agreement, all cells" counts it as disagreement.
- **ARI and AMI** are given on the both-labelled cells only. A partition index cannot count an unlabelled cell as disagreement.
- **Relation in the mapping** is judged from the broad class and each label's resolution, without an ontology crosswalk. Two subtypes of one class from different taxonomies (for example "Ex1:[CUX2-SERPINE2-LAMP5]" against "L2/3 IT") are `not_comparable`. That is most GSE263468 neurons, so the trajectories, not the relation column, show how the taxonomies subdivide each other.
- **Cell Ontology hierarchy**: no number here uses ontology ancestry, so no disagreement comes from it. Every label is mapped to a broad class by meaning, and every PVALB label of every source is an inhibitory neuron. The vocabulary-structure cases reported separately instead are SEA-AD's microglia-PVM lumping (section 3, item 2) and generic "neuron" labels sent outside the vocabulary: custom "Neuron, unresolved (study-specific)", 11,680 cells; fable5.1 "Neuron FOXP2+/PDE10A+", 4,887 cells, which the team itself gave the CL term "neuron".
- **F2's broad classes** use F1's rule (0 cells differ from F2's own `mmc_broad`). F2's subclass-only alternative would move 702 cells: SMC 397, pericytes 176, monocytes 74, lymphocytes 55.
- **Best available label**: the order (custom curated, fable5.1, clawbio, custom MapMyCells, F2, Azimuth) was fixed before any result. Ours supplied 16,769 GSE263468 cells (F2), 5,396 GSE284141 cells and 300 GSE243292 cells (Azimuth). 8,178 cells, 7,478 of them in GSE284141, have no label from any source.

## 8. Caveats

- **Team labels are not blind** (sort column visible) and the curated ones are cluster-smoothed. Their near-perfect broad agreement with the authors says nothing about the sort.
- **GSE138852**: the unit is the library (2 donors each, 6 libraries), so intervals have at most 5 df and describe libraries, not donors. Variation between donors is partly averaged inside each library, so they understate donor variation. Several upper bounds are clipped at 1.
- **clawbio** loaded only AD and control donors of GSE303823 (8 of 20) and GSE327289 (23 of 71). Its values there describe those donors.
- **GSE284141**: 88,757 deposited cells are not in the authors' object, so every all-cells value there is low by construction.
- **GSE263468**: gene gaps (SNAP25, PLP1, AQP4, GFAP) and shallow Drop-seq; read by chemistry.
- **Verdict threshold**: 0.75 is Hennig's cluster-stability guideline (fpc `clusterboot` documentation, read for this work), not a threshold for agreement between annotations. The skill's simulation found the primary interval undercovers when J > 0.95 and disagreement sits in a few donors. The donor-unit interval is in the tables for those classes.
- **Broad-class mappings** are F1's provisional ones.

## 9. Not done

- No label-level agreement statistic (Jaccard by subtype). The authors' and the teams' subtypes come from different taxonomies with no crosswalk, so only the trajectories (counts and shares) are given at label level.
- No bootstrap cross-check and no permutation chance floor (both in the skill's design, not asked here).
- The dry run on F1's draft table (job 63971658) failed at once (`/usr/bin/time` absent in the container) and was superseded by the real run.

## Files (NEMO `results/sort_audit/fasttrack/concordance/`; the tidy tables also beside this file)

**Tidy, plot-ready tables** (one row per study × subset × labelling × class or metric; `labelling_kind` is `team`, `ours` or `best_available`; written by `f4_tidy.py` from the run's tables, nothing recomputed):

| File | One row per |
|---|---|
| `cell_mapping_summary.tsv` | study × labelling × relation × reason: cells and share of the study |
| `transitions_author_label.tsv` | study × authors' label × labelling × level (`fine`, `coarse`, `class`, `relation`) × that labelling's value: cells, share of the authors' label |
| `transitions_labelling_to_author.tsv` | the reverse: study × labelling × its label (or class) × authors' label (or class) |
| `per_class_jaccard_vs_authors.tsv` | study × subset × labelling × denominator × class: counts, J, Wilson and jackknife intervals (also Clopper-Pearson, donor-unit, leave-one-out range), verdicts |
| `summary_metrics_vs_authors.tsv` | study × subset × labelling × denominator × metric (agreement, pooled J, mean and cell-weighted J, kappa, ARI, AMI): estimate, jackknife and Wilson intervals |
| `summary_metrics_between_labellings.tsv` | the same for the teams against each other and ours against the teams |
| `contrasts_vs_authors.tsv` | paired differences between labellings in agreement with the authors |
| `cell_accounting_vs_authors.tsv` | study × subset × labelling × status: cells (the statuses sum to the deposit) |
| `sensitivity_azimuth_unplaced_kept_summary.tsv` | the Azimuth sensitivity analysis |

**Everything else:**

| File | What |
|---|---|
| `cell_mapping.tsv.gz`, `cell_mapping_README.md` | The cell-by-cell mapping and its column guide, counts and rules (also in `runs/real_r1/`) |
| `runs/real_r1/trajectories/` | For each authors' label, every source's labels and classes (full distributions), and the reverse; one `.md` and one `.tsv` per study |
| `runs/real_r1/per_study/<GSE>/` | Per-study `per_class_jaccard.tsv`, `summary_metrics.tsv`, `cell_accounting.tsv`, `transitions.tsv`, `contrasts_vs_authors.tsv` |
| `runs/real_r1/*.tsv` | The same tables for all studies; `source_coverage.tsv`, `label_patterns.tsv`, `run_info.json` |
| `runs/real_r1/report_auto.md` | Every table above, generated |
| `runs/real_r1/sensitivity_az_unplaced_kept/` | The Azimuth sensitivity analysis |
| `code/`, `actions_reasons_log.txt`, `logs/` | Scripts (`f4_cell_mapping.py`, `f4_trajectories.py`, `f4_concordance.py`, `f4_report.py`, tests, job scripts), the log, job logs |
