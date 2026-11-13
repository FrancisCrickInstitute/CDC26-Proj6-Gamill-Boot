# A13 progress (label-to-class tables)

All records `status: proposed`. Finished 2026-11-13, about 14:05 UTC.

| Part | Record | State |
|---|---|---|
| (a) Pan-human Azimuth | `decisions/label_to_class/panhuman_azimuth/label_to_class.tsv` | **done**: 447 labels + 8 `NA` rows; 58 tests pass |
| (b) SEA-AD MTG taxonomy | `decisions/label_to_class/seaad_mtg/label_to_class.tsv` | **done**: 166 rows; 24 tests pass |
| (c) Authors' labels | `decisions/author_labels/author_labels.tsv` | **done**: 222 rows; 6 tests pass; no class differs from F1 |
| (e) Team labels (custom, fable5.1) | `decisions/label_to_class/team_labels/label_to_class.tsv` | **done**: 160 rows; 21 tests pass (done before (d) because the fast track reads it) |
| (d) Training-data check | `decisions/training_data/decision.tsv` | **done**: 14 rows |
| Differences from F1 and F2 | `decisions/label_to_class/differences_summary.md` (+ `.tsv`) | **done** |

Tests: `<mapper venv python> -B -m pytest -q -p no:cacheprovider decisions/label_to_class/tests` (109 pass).

Readers:
- C8: the deepest label that maps to one of the twelve wins. `outside_vocabulary` on a deep label is not a veto; the reader moves to the parent.
- SEA-AD: read through the supertype. Subclasses `VLMC` and `Microglia-PVM` map outside because they span classes.
- custom team: read through `cell_state`. Its `cell_type` `Microglia-PVM` maps outside because it holds microglia and perivascular macrophages. F1's harvest lacks `cus_cell_state`.
- `cl_id` stands for the label (for F4), with `cl_predicate` in SSSOM terms (`broadMatch`: the CL term is broader than the label; `relatedMatch`: do not read as equivalent or broader).
