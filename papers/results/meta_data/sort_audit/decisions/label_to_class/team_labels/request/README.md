# Request: what the team-label table was made from

- The orchestrator's follow-up of 2026-11-13 (point 3): map the custom team's `cell_type` and fable5.1's `cell_type_coarse`, `cell_type`, `cell_type_fine`, taking values from F1's `vocab_to_class.tsv`. The custom team's `cell_class` and `cell_state` were added because `cell_type` alone does not separate its microglia from its perivascular macrophages.
- F1's `results/sort_audit/fasttrack/harvest/vocab_to_class.tsv` (local copy `fasttrack/harvest/vocab_to_class.tsv`, sha256 380208bd…a975, written 12:53 UTC with READY at 12:56).
- `custom_actions_log_lines_330-362.txt`: lines 330-362 of `results/skills_custom/TIER1n2/actions_reasons_log.txt` (STEP 7, the team's label curation and its reasons).
- `fable_06c_cluster_label_map.csv` and `fable_06c_annotate_final.py`: from `results/fable5.1_skill/TIER1_TIER2/tables/` and `scripts/` (the team's cluster-to-label map with CL IDs, and the script that applies it). The map's cluster sizes were not used.
- The SEA-AD table (`../../seaad_mtg/label_to_class.tsv`) for the terms of MTG subclass names; Cell Ontology 2026-06-08.
