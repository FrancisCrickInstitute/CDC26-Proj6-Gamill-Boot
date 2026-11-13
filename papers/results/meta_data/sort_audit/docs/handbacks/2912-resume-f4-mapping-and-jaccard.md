---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 2912
received: 2026-11-13T13:11Z
agent_session: ses_e2b47ca30ffe6FnaN1wuc9aEvo
state: completed
description: Resume F4 mapping and Jaccard
---
<subagent sessionID="ses_e2b47ca30ffe6FnaN1wuc9aEvo" state="completed" description="Resume F4 mapping and Jaccard">
The cell-by-cell mapping is finished for all 891,195 deposited cells, and every statistic below is computed from it. The core tables, one row per observation and ready to plot, are in `cdc26-sort-audit/fasttrack/concordance/` and in my NEMO folder, along with `REPORT.md`. The real run was job 63973157 (about 2.5 minutes); the tests pass on the Mac and on NEMO (16 of 16).

## Agreement with the authors' broad classes

Pooled Jaccard on cells both sides label in a class both use, with a 95% interval that leaves out one donor at a time. Teams first, then the best available label per cell, then ours.

| Labelling | GSE263468 (46 donors) | GSE243292 (15) | GSE303823 (20) | GSE284141 (16) | GSE327289 (71) | GSE138852 (6 libraries) |
|---|---|---|---|---|---|---|
| custom curated | 0.996 [0.995, 0.997] | 0.981 [0.977, 0.986] | 0.982 [0.973, 0.993] | 0.930 [0.879, 0.981] | 0.957 [0.948, 0.967] | 0.985 [0.969, 1.000] |
| custom MapMyCells, per cell | 0.941 [0.926, 0.957] | 0.881 [0.860, 0.902] | 0.821 [0.679, 0.967] | 0.847 [0.777, 0.916] | 0.993 [0.991, 0.995] | 0.955 [0.880, 1.000] |
| fable5.1 | 0.995 [0.994, 0.997] | 0.989 [0.984, 0.993] | 0.844 [0.706, 0.989] | 0.875 [0.812, 0.939] | 0.985 [0.981, 0.988] | 0.996 [0.985, 1.000] |
| clawbio | 0.995 [0.994, 0.996] | 0.987 [0.984, 0.991] | 0.990 (8 donors) | 0.887 [0.829, 0.945] | 0.999 (23 donors) | 0.987 [0.964, 1.000] |
| best available | 0.990 [0.988, 0.993] | 0.957 [0.951, 0.963] | 0.798 [0.632, 0.969] | 0.850 [0.787, 0.912] | 0.956 [0.946, 0.966] | 0.982 [0.966, 0.998] |
| Azimuth (ours) | 0.994 [0.993, 0.996] | 0.950 [0.941, 0.959] | 0.976 [0.966, 0.986] | 0.915 [0.884, 0.946] | none | none |
| F2 MapMyCells (ours) | 0.938 [0.923, 0.954] | none | none | none | none | none |

Kappa follows the same pattern; kappa, ARI and AMI are all in `summary_metrics_vs_authors.tsv`. Our two labellings are the only ones made without access to metadata. We have no labels of our own for the three Tier 2 studies, and GSE287652 can't be compared with its authors at all because its deposit gives cluster numbers only.

- **Which team agrees best:** on the same cells, the three curated teams can't be told apart on GSE263468 (differences of 0.0001 either way). On GSE243292 custom curated is ahead, but only by 0.001–0.002.
- **Curated against per-cell:** curated labels beat the custom team's per-cell MapMyCells by 0.045–0.072.
- **Does our blind labelling agree as well as the teams'?** On cortex, almost but not quite. Azimuth trails the curated teams by 0.002–0.003 on GSE263468 and 0.022–0.030 on GSE243292, on cells both place. It beats the teams' per-cell MapMyCells. F2's MapMyCells matches the custom team's run of the same method (difference 0.003).
- **On all deposited cells, Azimuth falls behind** (0.80 on GSE263468), because it leaves about one cell in five unplaced. A sensitivity check I fixed in advance shows the trade: giving those 125,974 cells Azimuth's own class raises all-cells agreement to 0.915 but lowers agreement on placed cells to 0.975.
- **Fraction and chemistry:** in GSE263468 the NeuN-sorted and unsorted fractions agree equally well. Chemistry matters: per-cell MapMyCells is 0.99 on 10x but 0.84–0.85 on Drop-seq, while curated labels barely move.

## Where the labels and the authors disagree most, and where the cells went

1. **GSE303823: striatal neurons.** About 11,000 cells the authors call "Inhibitory neuron" are striatal medium spiny neurons, which are inhibitory.
   - Azimuth calls them D1/D2/eccentric medium spiny neurons, keeping 92.5% of the authors' inhibitory neurons inhibitory (Jaccard 0.973).
   - The custom team puts 60% outside its vocabulary ("Neuron, unresolved (study-specific)").
   - fable5.1 calls 32% excitatory ("L2/3 IT") and puts another 24% outside its vocabulary.
   - MapMyCells, whose reference is cortical with no such type, calls 36% excitatory.
   - Taking a team's label first therefore makes the best available label worse here: it calls 48% of these cells excitatory.
2. **GSE327289: perivascular macrophages become microglia.** About 98% of the authors' 7,240 do so under the custom team's labels, and fable5.1 splits them 48/47. This is a limit of the SEA-AD vocabulary, which lumps microglia with these macrophages, not a labelling error. I report the 7,063 such cells separately so they can be read either way.
3. **GSE263468: vascular classes are discordant everywhere** (Jaccard 0.06–0.57), but the authors label only 22–133 cells per class. Per-cell MapMyCells also calls 600–800 of the authors' excitatory neurons vascular. These are more likely artefacts of this deposit's gene gaps and Drop-seq depth than real vascular cells; F3 shouldn't count them as contamination without marker evidence.
4. **GSE284141:** the authors' fibroblasts go to "mural" under custom curated, and 10–12% of their excitatory neurons go to oligodendrocyte under fable5.1 and clawbio.
5. **Azimuth leaves many cells unplaced:** 58% of the authors' OPCs in GSE243292 and 77% in GSE284141.

None of these disagreements comes from Cell Ontology ancestry: every source's labels were mapped to the twelve classes by meaning, so that count is zero.

## What I ran, what I inferred, what's left out

- **Ran:** the mapping, label-level transitions in both directions (every value, not just the top one), cell accounting, per-class Jaccard with both intervals and a verdict against 0.75, and the summary measures. All were run as Slurm jobs on NEMO, except one step: I reshaped the finished tables into the tidy files on the Mac (no new numbers).
- **Rules:** all rules were written down before any result. The interval code is the concordance skill's statistics module, copied unchanged; I did not edit that worktree.
- **One departure from the plan:** the leave-one-donor-out interval uses the skill's adjusted degrees of freedom rather than donors minus one, because that version is the one the skill's simulation checked. The donors-minus-one interval is in every table too.
- **F2's broad classes** follow F1's rule. Using F2's alternative rule instead would move 702 cells.
- **Inferred, not tested:** that the medium spiny neuron labels and the vascular calls on neurons reflect tissue and data quality rather than mistakes in my code.
- **Limits:** subtypes from different taxonomies have no crosswalk, so subtype-against-subtype pairs are marked `not_comparable`. At that level there are only the transition tables, no subtype Jaccard. GSE138852's intervals rest on 6 libraries of two donors each, so they have at most 5 degrees of freedom. clawbio covers only 8 of 20 donors in GSE303823 and 23 of 71 in GSE327289.
- **Left out:** bootstrap and permutation cross-checks. A dry run on F1's draft table failed and was superseded by the real run.
- **META_DATA.xlsx** was never touched, and I did not list the project root.

Files are in `cdc26-sort-audit/fasttrack/concordance/` (also in the NEMO folder `results/sort_audit/fasttrack/concordance/`); the mapping itself (29 MB) is on NEMO only:
- `REPORT.md`
- `cell_mapping.tsv.gz` and `cell_mapping_README.md`
- `cell_mapping_summary.tsv`
- `transitions_author_label.tsv` and `transitions_labelling_to_author.tsv`
- `per_class_jaccard_vs_authors.tsv`
- `summary_metrics_vs_authors.tsv`
- `actions_reasons_log.txt`
</subagent>
