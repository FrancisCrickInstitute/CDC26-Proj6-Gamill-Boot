---
status: proposed
decision: label_to_class / panhuman_azimuth
contract: C8 (label_to_class.tsv; decision.tsv is an identical copy for C16)
made_by: A13 agent (Claude Opus 5.5, OpenCode), 2026-11-13
accepted_by:
accepted_parts:
  - "Call 1, neuron labels only: stay outside_vocabulary, plus the NeuN-gate reading rule below (Mrinal Joshi, 2026-11-13)"
  - "Call 6: other-tissue labels do not veto; the parent decides (Mrinal Joshi, 2026-11-13)"
---

Status: the record as a whole stays **proposed**; the two parts listed above are **accepted**.

# Pan-human Azimuth labels → the twelve broad classes

**What.** Every label of panhumanpy 1.0.0, model v1, at every one of its eight levels (447 distinct names; 13, 91, 209, 313, 355, 374, 380 and 382 classes per level including terminal paths) is given a broad class or `outside_vocabulary`, a Cell Ontology term (release 2026-06-08) that stands for the label itself, an SSSOM predicate and a written basis. The vocabulary was read from the package's own label encoders (`request/package_files/inference_encoders.pkl`, checksum equal to the run's `model_info.json`), not from any dataset. No label counts were used.

**Result.** 172 labels map to a class and 275 to `outside_vocabulary` (241 from other organs or stages, 21 general, 10 with no class among the twelve, 3 not cell types); 8 more rows map the package's `NA` placeholder at each level. **No Azimuth label maps to `ependymal`**: the model has no ependymal or choroid plexus type (its "Multiciliated cell" is lung epithelium). Every one of the other eleven classes has labels.

**How a cell is read (C8).** Deepest label first; the first that maps to a class wins. So `outside_vocabulary` on a deep label is not a veto: an other-organ leaf under a class-mapped parent takes the parent's class (`Endothelial cell|Endocardial cell` → endothelial). Cells end outside the vocabulary only when no label on their path maps, for example retinal neurons, epithelia, osteoclasts, or a path that stops at `Neuron`. 50 synthetic paths in `../tests/test_panhuman_azimuth.py` show the intended class for each case below.

## Judgement calls that could have gone the other way

1. **General labels go outside**: `Neuron`, `Neuron of brain`, `Glial cell`, `Glial cell of brain`, `Immune cell`, `Myeloid cell`, `Macrophage`, `Tissue resident macrophage`, `Cycling macrophage`, `Cycling myeloid cell`, `Miscellaneous neuron`. A cell whose path stops at one of these is unresolved. **Neuron labels: accepted** by Mrinal Joshi on 2026-11-13. They stay outside, and a reading rule for NeuN gates counts them as on-target; see "Reading rules for sort gates" below. The options offered were on-target, or not on-target (unresolved, in the upper bound). The glial and myeloid labels in this call remain proposed.
2. **`Oligodendrocyte` (level 3) maps to oligodendrocyte**, although it is the parent of `Oligodendrocyte progenitor cell`. A precursor is classed by its own deeper label first. A path that ends at `Oligodendrocyte` means every deeper head chose "stop here", and there is no deeper label for a mature oligodendrocyte, so mapping it outside would leave every mature oligodendrocyte unclassed.
3. **`Macrophage` goes outside, `Microglia` is microglia.** Microglia have their own label two levels deeper; a path that stops at Macrophage was not placed. **`LYVE1 macrophage` → other_myeloid** (term: border associated macrophage) because LYVE1 marks perivascular/border macrophages and not microglia; **`M1 macrophage` → other_myeloid** because CL defines it as an elicited macrophage recruited into tissue. Both could be argued to be outside; reactive microglia mislabelled M1 would then be counted as other myeloid. This matters for GSE327289, where perivascular macrophages are on target and microglia are not.
4. **Medium spiny neurons → inhibitory_neuron.** The class is anchored on GABAergic neuron (CL:0000617), not interneuron, so striatal GABAergic projection neurons are in it. The model's D1/D2 names look swapped (handback 1357); the class is the same.
5. **Neurons of other brain regions keep their class** (amygdala, thalamic, hippocampal excitatory; cerebellar and midbrain-derived inhibitory) because the transmitter is in the name or the CL definition. Rhombic-lip, splatter and mammillary-body neurons go outside: nothing fixes their transmitter.
6. **Where the line for other tissues is drawn.** *No veto: accepted* by Mrinal Joshi on 2026-11-13. The options offered were: (a) C8 as written, where an other-tissue label maps outside and the parent decides the cell's class; or (b) a veto value that sends the whole cell to unresolved, which would need a contract change. He chose (a); C8 is unchanged. Where the line itself is drawn remains proposed. A label is outside when its name or CL definition ties it to an organ, compartment or stage that adult cortex cannot contain: retina, gut, organ epithelia, heart (endocardium), dura (lymphatic endothelium), bone marrow and thymus (haematopoietic and B/T precursors, thymocytes), lymph-node follicles (germinal-centre B, Tfh), placenta, lung, bone, fetal-only types. Multi-tissue lineages that live in brain vessels, meninges and blood (endothelium, pericytes, smooth muscle, fibroblasts, monocytes, granulocytes, dendritic cells, lymphocytes) keep their class unless the name names an organ (`Adipose ITLN1 fibroblast`). Marker-named fibroblast subtypes map to fibroblast; their organ of origin is not in the package, so it was not guessed.
7. **`Perivascular cell` (level 1) → mural.** In this model its only children are pericytes, vascular smooth muscle and cycling perivascular cells. The package's term (CL:4033054) is broader and includes perivascular macrophages, so the row uses mural cell (CL:0008034).
8. **Dendritic cells, including pDC, → other_myeloid**, on the class definition (myeloid cells other than microglia); CL asserts no is_a link to myeloid leukocyte and pDC lineage is debated. Erythroid and megakaryocyte labels are outside (no class).
9. **Myofibroblast and Mesenchymal stromal cell are outside** (each spans fibroblast and mural by its CL definition); their parent `Fibroblast` still gives fibroblast.

## Reading rules for sort gates

**NeuN gate (negative sort test): accepted** by Mrinal Joshi on 2026-11-13. A placed cell counts as on-target if:
- its C8 class is excitatory or inhibitory neuron; or
- its class is `outside_vocabulary` and its path contains a label with `neuron_no_transmitter = true`. Those labels are `Neuron`, `Neuron of brain`, `Miscellaneous neuron`, `Lower rhombic lip-derived neuron`, `Upper rhombic lip-derived neuron`, `Splatter neuron` and `Mammillary body neuron`.

This is a reading rule, not a class mapping: these labels stay `outside_vocabulary`. Unplaced cells are unresolved before this rule applies.

Because the parent decides (call 6), a retinal-neuron path such as `Neuron|Neuron of retina|Amacrine cell` also counts as on-target, through `Neuron`. The rule is coded as `neun_gate_on_target` in `../common.py` and tested in `../tests/test_records.py`.

## Cell Ontology terms (for F4)

`cl_id` stands for the label, never broader than the label's class. Where the package gave plain `neuron` to an excitatory or inhibitory subtype, the row uses glutamatergic neuron or GABAergic neuron (`broadMatch`), or a specific term where one exists (`PVALB inhibitory neuron` → pvalb GABAergic interneuron). The package's CL `fibrous` and `protoplasmic astrocyte` terms are layer-restricted in CL and are replaced by astrocyte. The package's own term and match are kept in `package_cl_id` and `package_cl_match`; its `narrowMatch` is SSSOM `broadMatch` and is translated in `cl_predicate`.

## For readers

Look up `(level, label)` with `level` = `level_1` … `level_8` (the C4 column) and `label` = the last segment at that level (as in the run's `level_k_labels`). Each name occurs at one level only. `parent_label` and `path` let a reader check that a cell's levels form one chain of the model's tree. `unplaced` should come from the package's `full_consistent_hierarchy`: its combined labels can hide an inconsistent set of head predictions (package docstring of `comb_label`, example 2).

Files: `request/` (package files with checksums, extraction and build scripts, vocabulary), `response/` (build and test output), `provenance.json`.
