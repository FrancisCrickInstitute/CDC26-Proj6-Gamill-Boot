# Request: what the Pan-human Azimuth table was made from

- **The brief**: `docs/prompts/dispatched/1957-a13-label-to-class-tables.md` (hash in `../provenance.json`), with the orchestrator's follow-up of 2026-11-13 (deliver Azimuth first; give a Cell Ontology term for every label, for F4).
- **The vocabulary**: `package_files/inference_encoders.pkl`, copied byte for byte from the working installation on NEMO (`results/azimuth_panhuman/env/venv/lib/python3.12/site-packages/panhumanpy/_tools/v1/`). Its sha256 equals the one in that run's `env/model_info.json`. `extract_vocabulary.py` reads it without scikit-learn and writes `vocabulary_by_level.tsv`; the class counts per level (13, 91, 209, 313, 355, 374, 380, 382) equal `n_classes_per_level` in `model_info.json`.
- **The package's own Cell Ontology map** (`package_files/cell_ontology_map.csv`) and refinement tables (`panhuman_annotate_*.csv`, not used for classes: the spec rules out the refined columns), and the package source (`ANNotate.py`, `ANNotate_tools.py`) read to establish how level labels and `full_hierarchical_labels` are formed. All hashes equal `model_info.json`.
- **Cell Ontology 2026-06-08** `cl-basic.obo` (URL and sha256 in `../provenance.json`; not copied, 3.3 MB), read with the `celltype-ontology-mapper` skill's own parser.
- **Decisions**: the rules in `build_table.py` (one per subtree or label, each with its basis).
- **Cross-check only**: `code/nemo/azimuth_panhuman/combined/label_catalogue_by_level.csv`, used in the tests to confirm that every label the earlier run wrote is in the table. Its counts were not read.

Rebuild: `extract_vocabulary.py` (with `uv run --with numpy`), then `build_table.py` with the mapper worktree's Python (`-B`).
