# B2 tables: state at 14:45 UTC, 2026-11-13

Written by `scripts/05_summarise.py` (verdicts and merged summaries) and `scripts/07_compare_batch.py` from the NEMO runs in `results/sort_audit/analyses/metadata_sensitivity_de/results/`.

**Primary** = GSE327289 restricted to its shared sequencing batch (five tauopathy-batch control libraries left out; no donor lost), with B1's 13:18 flag tables. **Unrestricted** (`*_unrestricted.*`) = the first runs, in which the five GSE327289 controls with two libraries had both summed. They are kept only to show what the restriction changed.

| File | Pool | State | Runs merged |
|---|---|---|---|
| `verdicts_exc.tsv`, `interactions_exc.tsv`, `full_de_exc.tsv`, `subsets_exc.tsv`, `crosstabs_exc.tsv`, `headline_exc.md` | excGSE263468 | **final** (10 classes; ependymal not testable) | `exc3` (job 63973892) + study null `exc3_studynull` (63974217) |
| `verdicts_all.tsv`, `interactions_all.tsv`, `full_de_all.tsv`, `subsets_all.tsv`, `crosstabs_all.tsv`, `headline_all.md` | ALL | **partial**: 8 classes final (GABAergic interneuron, astrocyte, microglial cell, endothelial cell, pericyte, fibroblast, T cell, smooth muscle cell); **glutamatergic neuron, oligodendrocyte and OPC pending** | `all3_B` (63973927, done) + `all3_A` (63973893, running; expected about 15:10 UTC) + study null `all3_studynull` (63974218) |
| `*_exc_unrestricted.*` | excGSE263468 | final (superseded by primary) | `exc2` + `exc_sex` + `exc_studynull` |
| `*_all_unrestricted.*` | ALL | partial, superseded; not to be used for results | `all2_A` (cancelled; 3 classes) + `all2_B` + `all_sex` + `all_lib_A/B` |
| `batch_restriction_effect.tsv` | both | exc final; ALL lacks the three pending classes | full fits, primary against unrestricted |
| `flag_by_study_by_condition_donors.tsv` | both | final | donors per flag level × study × condition (AD, Control) |

Column notes for `verdicts_<pool>.tsv`, compared with the version of `05_summarise.py` at 14:05 UTC:

- **New:** `paired_donors` (ALL library flags: AD/Control donors with both levels, used by the paired interaction test) and `int_null` ("pseudo-study" on study rows when the pseudo-study null exists).
- **Changed meaning on study rows:** `int_perm_q95` and `int_p_nsig` now hold the pseudo-study null (95th percentile and empirical P). They are empty where none could be drawn: the study is larger than the donors left outside it (GSE263468, GSE327289 in some classes).
- `null_used` says which null criterion (a) used: size-matched, or study-matched (within-donor swap) for ALL's library flags.
- `p_A`/`p_B` are the criterion-(a) P values; `p_size_*` and `p_study_*` give both nulls.
