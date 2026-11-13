# A13 progress (label-to-class tables)

Updated as each part is finished. All records `status: proposed`.

| Part | Record | State | Time (UTC) |
|---|---|---|---|
| (a) Pan-human Azimuth | `decisions/label_to_class/panhuman_azimuth/label_to_class.tsv` | **done**: 447 labels + 8 `NA` rows, 58 tests pass | 2026-11-13 ~12:20 |
| (b) SEA-AD MTG taxonomy | `decisions/label_to_class/seaad_mtg/label_to_class.tsv` | **done**: 166 rows (3 classes, 24 subclasses, 139 supertypes), 24 tests pass | ~13:10 |
| (c) Authors' labels | `decisions/author_labels/author_labels.tsv` | **done**: 222 rows, 6 tests pass; no class differs from F1 | ~13:35 |
| (e) Team labels (custom, fable5.1) | `decisions/label_to_class/team_labels/label_to_class.tsv` | **done**: 160 rows, 21 tests pass. Done before (d) because the fast track uses it | ~13:50 |
| Differences from F1/F2 | `decisions/label_to_class/differences_from_fasttrack.tsv` | **done** for (a), (b), (c), (e) | ~13:50 |
| (d) Training-data check | `decisions/training_data/` | in progress | |

Readers:
- SEA-AD: read through the supertype (C8). Subclasses `VLMC` and `Microglia-PVM` map outside because they span classes.
- custom team: read through `cell_state` (C8). Its `cell_type` `Microglia-PVM` maps outside because it holds microglia and perivascular macrophages; F1's harvest lacks `cus_cell_state`.
