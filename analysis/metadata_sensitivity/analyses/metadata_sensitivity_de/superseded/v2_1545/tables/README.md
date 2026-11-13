# B2 tables, version 2 (15:45 UTC, 2026-11-13): final

These tables were written by `scripts/05_summarise.py` (version 2, after the independent review), `scripts/07_compare_batch.py` and `scripts/08_paired_composition_check.py`. Their source is the NEMO runs in `results/sort_audit/analyses/metadata_sensitivity_de/results/`. All are **final**; nothing is pending. Version 1 (the 14:50 interim tables, including the `*_unrestricted` ones) is in `../superseded/v1_interim_1450/`.

Every table is the primary analysis:

- GSE327289 is restricted to its shared sequencing batch: its 5 tauopathy-batch control libraries are left out, and no donor is lost.
- B1's 13:18 flag tables are used.
- ALL's library flags are tested by a paired within-donor test.
- The microglia class **excludes GSE327289**. Its microglia-class nuclei are perivascular macrophages and appear as their own class, `perivascular macrophage (GSE327289)`, in the excGSE263468 pool only.

| File | Pool | Runs merged |
|---|---|---|
| `verdicts_exc.tsv`, `interactions_exc.tsv`, `full_de_exc.tsv`, `subsets_exc.tsv`, `crosstabs_exc.tsv`, `headline_exc.md` | excGSE263468: 10 classes, plus PVM (GSE327289) | `exc3`; microglia from `exc3_mic_no327289`; PVM from `exc3_pvm_gse327289`; pseudo-study nulls `exc3_studynull`, `exc3_mic_no327289_studynull`; permutation files from each run's `null/` |
| `verdicts_all.tsv` … `headline_all.md` | ALL: 11 classes | `all3_A`, `all3_B`; microglia from `all3_mic_no327289`; pseudo-study nulls `all3_studynull`, `all3_mic_no327289_studynull` |
| `batch_restriction_effect.tsv` | both | Full fits, batch-restricted against unrestricted. The ALL rows lack glutamatergic neurons, oligodendrocytes and OPCs, whose unrestricted run was cancelled |
| `paired_composition_check_all.tsv` | ALL | Drop-seq share and depth of the paired GSE263468 units, by class, flag and condition. It is the basis for "not separable" on ALL chemistry and region |
| `flag_by_study_by_condition_donors.tsv` | both | Donors per flag level × study × condition |

## Columns of `verdicts_<pool>.tsv`, version 2

Version 2 changes the columns relative to the 14:05 and 14:50 versions.

**Renamed or replaced**

- `r_A`/`r_B` are now `r_full_A`/`r_full_B` (subset against full; description only).
- `p_A`/`p_B` are replaced by `p_size_*` and `p_study_*` (description only).
- `null_used` is gone.
- `int_perm_q95` is now `int_null_q95`, and `int_p_nsig` is now `int_p` (relabelling null for two-level flags, pseudo-study null for study rows).
- `r_AB_perm_q05` is now `r_AB_null_q05`.

**New**

- `p_r_AB`: criterion (a) of version 2.
- `int_null_mean`, `int_null_p_ge1`.
- `sam_fdr`: mean null count ÷ observed.
- `null_false_matters`: the chance of a false "matters" for that row, estimated from its own permutations.
- `int_method`, `paired_donors`.
- `reason`: why a row is not assessable or not separable.
- Study rows: `study_share_of_counts`, `other_studies_nsig`, `int_null` (says that the null was added after the first results).

**Unchanged**

`pool`, `class`, `flag`, `contrast`, `AD_A`, `C_A`, `AD_B`, `C_B`, `r_AB`, `int_nsig`, `int_pi1_ref`, `int_p_pi1`, `crit_a`, `crit_b`, `verdict`, `note`.

`full_de_<pool>.tsv` gains `largest_study` and `largest_study_share`: the largest study's share of the class's counts over AD and control units.

The verdict rule is in `../methods.md`, section 6b.
