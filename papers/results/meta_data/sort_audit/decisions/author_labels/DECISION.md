---
status: proposed
decision: author_labels / all seven Tier 1 and Tier 2 studies
table: author_labels.tsv (decision.tsv is an identical copy for C16)
made_by: A13 agent (Claude Opus 5.5, OpenCode), 2026-11-13
accepted_by:
---

# The authors' deposited label strings → broad class and Cell Ontology term

**What.** Every value of the one authors' label column per study (`is_author_label` in A14's provisional `author_label_values.tsv`; 86 strings over five studies), plus the secondary columns analysis agents use: GSE263468 `Major_celltypes`, GSE327289 `MajorCellType`, GSE284141's 38 published cluster names, its 11 major classes and its cluster numbers 0–37 (through the names), and GSE287652's 34 cluster numbers. 222 rows. Columns: `accession`, `author_label`, `broad_class`, `cl_id`, `cl_label`, `basis`, then `column`, `is_author_label`, `cl_predicate`, `reason`.

**How.** The Tier 1 strings reuse PR #8's curated CL terms (made with `celltype-ontology-mapper` 0.2.1, CL 2026-06-08, branch commit in `request/pr8_branch_sha.txt`), matched by hand from the deposit string to the paper label. The Tier 2 strings were decided from the papers' own definitions (ground truth files on GitHub) with every CL ID checked by the skill's parser; the skill was also run on them as a cross-check, and every departure from its proposal is explained in `response/mapper_crosscheck_review.md`. The broad class follows from the CL term through the class anchors, checked by script; no classifier output was read. Against F1's provisional author mapping: **no class differs**.

## Judgement calls that could have gone the other way

1. **Generic "Inhibitory" labels get GABAergic neuron (CL:0000617)**, not PR #8's GABAergic interneuron: the labels do not say interneuron, and GSE303823 contains striatum, whose GABAergic projection neurons are not interneurons. With the interneuron term F4 would read our medium-spiny-neuron calls as unrelated to the authors' inhibitory neurons.
2. **`Microglia-Reactive-CD163` (GSE263468) stays microglia**, as the authors label it and as PR #8 mapped it, though CD163 is a perivascular-macrophage marker. It may hold perivascular macrophages.
3. **General labels go outside**: GSE263468 `Vascular` (endothelial, pericytes and VLMC pooled; term brain vascular cell), GSE327289 `Immune` (leukocyte), GSE138852 `neuron` (one neuron type for excitatory and inhibitory; term neuron, so F4 can still see our neuron subtypes are subtypes of it). Not cell types: GSE327289 `Unknown`, GSE138852 `unID` and `doublet` (the paper's "hybrid" cells).
4. **GSE284141's cluster numbers are mapped through their published names.** The deposit holds only numbers 0–37; F1 recovered which number is which name by matching the per-diagnosis counts in the paper's Supplementary Information 2 (all 38 exact). If that recovery is wrong, the numbers' rows are wrong; the name rows are not affected. Cells not in the authors' object (empty string) are outside.
5. **GSE287652's cluster numbers are outside**: the paper names eight major types but publishes no cluster-to-type table (readable only approximately from its Fig. 1b). GSE138852's 43 subcluster codes were not mapped (not its author-label column).
6. **Smooth muscle is vascular smooth muscle (CL:0000359)** in GSE327289 and GSE284141, not PR #8's generic smooth muscle cell, because these are vascular preparations and the class mural is defined that way; CL does not link either term to mural cell, so the class rests on spec 6.2.
7. **Tissue-qualified terms follow PR #8**: GSE263468 (grey matter only) gets astrocyte and endothelial cell *of the cerebral cortex*; GSE243292, GSE303823, GSE284141 (white matter included) astrocyte *of the forebrain*; GSE138852 and GSE327289 unqualified terms.

**Provisional input.** The strings come from A14's provisional file (built from a teammate's sidecars, not yet checked against the deposits). If the checked file adds or changes strings, `test_every_author_label_value_is_mapped` fails and the table must be extended. One deposit string has a typo kept verbatim (`Ex14:|FEZF2-HTR2C]`), and the deposit numbers In10 and In11 the other way round from the paper's labels; the CL term follows the marker path.
