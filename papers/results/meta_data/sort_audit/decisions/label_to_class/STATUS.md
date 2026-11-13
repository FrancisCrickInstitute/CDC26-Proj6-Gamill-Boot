# A13 progress (label-to-class tables)

Updated as each part is finished. All records `status: proposed`.

| Part | Record | State | Time (UTC) |
|---|---|---|---|
| (a) Pan-human Azimuth | `decisions/label_to_class/panhuman_azimuth/label_to_class.tsv` | **done**: 447 labels + 8 `NA` rows, 58 tests pass | 2026-11-13 ~12:20 |
| (b) SEA-AD MTG taxonomy | `decisions/label_to_class/seaad_mtg/label_to_class.tsv` | **done**: 166 rows (3 classes, 24 subclasses, 139 supertypes), 24 tests pass | 2026-11-13 ~13:10 |
| Differences from F1/F2 for (a) and (b) | `decisions/label_to_class/differences_from_fasttrack.tsv` | **done** (regenerated as later parts finish) | 2026-11-13 ~13:10 |
| (c) Authors' labels | `decisions/author_labels/` | in progress | |
| (d) Training-data check | `decisions/training_data/` | waiting | |
| (e) Team labels | `decisions/label_to_class/team_labels/` | waiting (F1's `vocab_to_class.tsv` is present) | |

Readers: always read SEA-AD through the supertype (C8). The subclasses `VLMC` and `Microglia-PVM` map to `outside_vocabulary` because they span classes.
