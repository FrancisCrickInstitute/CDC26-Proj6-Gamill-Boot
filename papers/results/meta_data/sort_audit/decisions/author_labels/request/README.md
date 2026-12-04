# Request: what the authors' label table was made from

- **The brief**: `docs/prompts/dispatched/1957-a13-label-to-class-tables.md` (hash in `../provenance.json`) and the orchestrator's follow-ups of 2026-11-13 (A14's values now exist; give a Cell Ontology term for every label, for F4).
- `author_label_values_A14_provisional.tsv`: copy of `config/ingest/author_label_values.tsv` (A14, provisional; see `config/ingest/README.md`). Its counts were not used.
- `cell_types_top4_with_cl.tsv`, `curations.tsv`, `tissue_context.tsv`: PR #8 (`papers/results/meta_data/cell_types/ontology/` on branch `cell-type-ontology-mapping`, commit in `pr8_branch_sha.txt`).
- `gse284141_cluster_names_from_F1.tsv`: F1's recovery of GSE284141 cluster number → published name (`results/sort_audit/fasttrack/harvest/gse284141_cluster_names.tsv` on NEMO).
- Paper definitions for the Tier 2 studies: `papers/results/<GSE>/<slug>/ground_truth.md` on the repository's `main` (GSE327289 estrella-2026-cerebrovascular steps 12–14; GSE138852 grubman-2019-entorhinal-atlas step 7; GSE287652 rodriguez-rodriguez-2025-entorhinal-onset steps 6–7).
- `mapper_crosscheck_input.tsv`: the 30 strings PR #8 did not cover, given to the mapper skill (output in `../response/mapper_crosscheck/`).
- Cell Ontology 2026-06-08 (URL and sha256 in `../provenance.json`).
