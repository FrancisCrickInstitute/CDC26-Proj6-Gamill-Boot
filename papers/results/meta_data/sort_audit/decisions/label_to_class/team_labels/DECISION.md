---
status: proposed
decision: label_to_class / team_labels (custom, fable5.1)
contract: C8 layout (label_to_class.tsv; decision.tsv identical); classifier = team_custom or team_fable5.1
made_by: A13 agent (Claude Opus 5.5, OpenCode), 2026-11-13
accepted_by:
accepted_parts:
  - "Call 3: unresolved neurons stay outside_vocabulary, plus the NeuN-gate reading rule below (Mrinal Joshi, 2026-11-13)"
---

Status: the record as a whole stays **proposed**; call 3 is **accepted**.

# The two teams' curated labels → broad class and Cell Ontology term

**What.** Every curated label of the two teams whose seven-study objects the fast track uses, as a C8 table with the team's three columns as levels: **custom** `cell_class` (level_1, 7) > `cell_type` (level_2, 27) > `cell_state` (level_3, 37); **fable5.1** `cell_type_coarse` (level_1, 17) > `cell_type` (level_2, 26) > `cell_type_fine` (level_3, 46). 160 rows; `column` names the team's column, `team_cl_id` gives fable5.1's own CL ID where it has one (its `cell_type_ontology_id` is set per coarse class).

**Vocabularies.** custom: every value present in its object, from F1's `harvest/vocab_to_class.tsv`; definitions from the team's curation log (STEP 7, copied in `request/`). fable5.1: read from its annotation script (`request/fable_06c_annotate_final.py`), so the 18 MTG subclass names it can write are all covered, including the five that F1 did not see. Neuronal subclass names take the terms of the SEA-AD table. No counts were used.

**Read it with C8.** Most specific column first. Labels that span classes map outside, so the class comes from the next column: this matters in two places below.

## Judgement calls, and where this differs from F1

1. **custom `Microglia-PVM` (cell_type) → outside** (term: central nervous system macrophage): the team gives this one name to its microglia cluster and to its perivascular-macrophage cluster (F13A1, COLEC12). Its `cell_state` separates them: `Microglia` → microglia, `Perivascular macrophage (F13A1/COLEC12; 100% GSE327289)` → **other_myeloid** (F1: microglia). Read the custom labels through `cell_state` (C8). F1's harvest version 2 carries it as `cus_cell_state` (column 47).
2. **fable5.1 `Microglia (PVM-like, CD163+/F13A1+)` → outside** at cell_type and fine level (term: central nervous system macrophage): named microglia but defined by perivascular-macrophage markers, and kept apart from the team's own `Perivascular macrophage` subclusters. Under C8 the cell takes its coarse label's class, microglia, so the class result equals F1's.
3. **Neurons the teams left unresolved stay outside** (custom `Neuron, unresolved (study-specific)` and its two states; fable5.1 `Neuron FOXP2+/PDE10A+ (GSE303823-specific)`; term neuron). FOXP2 and PDE10A are medium-spiny-neuron markers, so these are probably GABAergic striatal neurons, but neither team said so. **Accepted** by Mrinal Joshi on 2026-11-13. They stay outside, and they count as on-target for a NeuN gate (below). The options offered were on-target, or not on-target (unresolved).
4. **custom `Ependymal-like` → ependymal** (choroid plexus epithelial cell is_a ependymal cell in CL, so the team's ependymal/choroid marker programme is ependymal either way). The team notes it is GFAP/FABP7-high and that MapMyCells put it nearest astrocyte; `outside_vocabulary` is the cautious alternative.
5. **Smooth muscle → mural via vascular smooth muscle (CL:0000359)**; T/NK mixtures → lymphocyte; doublet, mixed, ambient and QC labels → outside (not cell types). These agree with F1.

Differences from F1 in class: items 1 and 2 only (four values); all listed in `../differences_from_fasttrack.tsv`.

## Reading rules for sort gates

**NeuN gate (negative sort test): accepted** by Mrinal Joshi on 2026-11-13. A cell counts as on-target if:
- its C8 class is excitatory or inhibitory neuron; or
- its class is `outside_vocabulary` and one of its labels has `neuron_no_transmitter = true`. For custom these are `Neuron (unresolved)`, `Neuron, unresolved (study-specific)` and its two GSE303823 states; for fable5.1, `Neuron (unresolved)` and `Neuron FOXP2+/PDE10A+ (GSE303823-specific)`.

The class stays `outside_vocabulary`; this is a reading rule, not a mapping. Doublet and QC labels never count. The rule is coded as `neun_gate_on_target` in `../common.py` and tested in `../tests/test_records.py`.
