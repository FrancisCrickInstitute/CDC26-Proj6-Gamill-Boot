# Cell Ontology mapping of the top 4 datasets' cell types

Every cell type in [`../cell_types_top4.tsv`](../cell_types_top4.tsv) (141 labels, five studies) mapped to the [Cell Ontology (CL)](https://obofoundry.org/ontology/cl.html), release **`cl/releases/2026-06-08`** (`cl-basic.obo`), as an [SSSOM](https://mapping-commons.github.io/sssom/) mapping set.

Mapped with the `celltype-ontology-mapper` skill (ClawBio, v0.2.1; re-running with v0.2.2 gives identical output). The skill is in [`SKILLS/skills_clawbio/`](../../../../../SKILLS/skills_clawbio/README_celltype_skills.md). Every label was either accepted automatically on an exact, unrestricted match or adjudicated by hand with a written justification. Nothing was left unreviewed.

## Files

| File | What it is |
|---|---|
| [`cell_types_top4_with_cl.tsv`](cell_types_top4_with_cl.tsv) | **Start here.** The extraction table plus `cl_id`, `cl_label`, `mapping_predicate`, `mapping_confidence`, `mapping_status` and `harmonised_class` |
| [`cell_types_top4.cl.sssom.tsv`](cell_types_top4.cl.sssom.tsv) | The SSSOM mapping set (standard format, CL version in the header) |
| [`cl_mappings_detail.tsv`](cl_mappings_detail.tsv) | One row per label with match evidence, parent-class term and the CL definition |
| [`cl_candidates.tsv`](cl_candidates.tsv) | Top 5 CL candidates considered for each label, with scores and definitions |
| [`curations.tsv`](curations.tsv) | The 118 adjudicated decisions and their justifications |
| [`tissue_context.tsv`](tissue_context.tsv) | Tissue assigned to each study, with the quoted dissection evidence |
| [`mapping_report.md`](mapping_report.md) | The mapper's report |
| `mapping_input.tsv`, `build_curations.py`, `merge_cl_columns.py` | Inputs and scripts to reproduce (see below) |

## Summary

| Outcome | Labels |
|---|---|
| Accepted automatically (exact name, no qualifier, no location restriction in the CL definition) | 17 |
| Adjudicated with a justification | 118 |
| Not a cell type (doublets, contaminants, unannotated) → `sssom:NoTermFound` | 6 |
| Left for review | **0** |
| Curation errors / subtypes outside their parent's CL lineage | **0 / 0** |

| Predicate | Labels | Meaning |
|---|---|---|
| `skos:exactMatch` | 33 | The label and the CL term denote the same class |
| `skos:closeMatch` | 12 | Near-equivalent, defined differently (e.g. *excitatory* vs *glutamatergic*) |
| `skos:broadMatch` | 90 | **The CL term is broader than the label** (subclusters, states, marker-defined types) |

The 135 mapped labels use 33 distinct CL terms.

### Harmonised classes across studies

`harmonised_class` places every label at one comparable level, using the CL `is_a` hierarchy.

| Harmonised class | GSE263468 | GSE243292 | GSE303823 | GSE284141 |
|---|---|---|---|---|
| glutamatergic neuron | 19 | 1 | 7 | 9 |
| GABAergic interneuron | 20 | 1 | 5 | 5 |
| oligodendrocyte | 3 | 1 | 1 | 14 |
| microglial cell | 5 | 5 | 2 | 3 |
| astrocyte | 5 | 3 | 1 | 5 |
| oligodendrocyte precursor cell | 1 | 1 | 1 | 3 |
| endothelial cell | – | 1 | 1 | 2 |
| pericyte, smooth muscle cell, fibroblast, T cell | – | – | – | 2 each |
| brain vascular cell | 1 | – | – | – |
| ependymal cell | – | – | 1 | – |
| *(not a cell type)* | – | 6 | – | – |

Counts are labels, not cells. GSE243292 includes the four Dai et al. 2023 astrocyte subpopulations.

## How the mapping was decided

**Tissue was set per study from its own methods** ([`tissue_context.tsv`](tissue_context.tsv)). Only GSE263468 dissected away the white matter ("~100 mg of cortical gray matter"), so it alone uses `cerebral cortex` and gets cortex-qualified terms such as `astrocyte of the cerebral cortex`. The other three included underlying white matter (Nguyen/Dai, Chia) or say it may have been included (Farrell), so they use `forebrain`, giving `astrocyte of the forebrain`, `endothelial cell` and `GABAergic interneuron` rather than cortex-only terms.

**Species-neutral terms throughout.** CL also holds human-taxonomy `(Homo sapiens)`, mouse `(Mmus)` and primary-motor-cortex variants of the BICCN types; none was used.

**Subtypes follow the authors' own assignments.** GSE263468's excitatory clusters map to the BICCN subclass the authors gave each one (Fig. 2c), e.g. `Ex5 : RORB-CUX2-EYA4-LAMA3` → `L4 intratelencephalic projecting glutamatergic neuron`. Interneuron clusters map through the subclass marker in the authors' hierarchical name (`LHX6-SST-NPY` → `sst GABAergic interneuron`).

**States map to their class.** CL 2026-06-08 has no microglial or astrocyte state terms (no DAM, ARM, homeostatic or reactive class), so state clusters are `broadMatch` to their cell class.

### Decisions that override a lexical match

| Label | Mapped to | Instead of | Why |
|---|---|---|---|
| fibrous astrocytes (Dai 2023) | `CL:0012000` astrocyte of the forebrain, broad | `CL:4042008` fibrous astrocyte | CL defines *fibrous astrocyte* as a **layer-1 neocortex** cell; Dai's cluster is mostly white-matter astrocytes. Same name, different cell. |
| Vascular (GSE263468) | `CL:4023072` brain vascular cell, close | `CL:0005022` vascular lymphangioblast | Authors pooled endothelial cells, pericytes and VLMCs. |
| SV2C IN (GSE303823) | `CL:0011005` GABAergic interneuron, broad | VIP GABAergic interneuron | CL has no SV2C class; the lexical hit shared only the token "IN". |
| L2/3, L4, L4/5 EN (GSE303823) | the BICCN L2/3, L4, L4/5 IT terms, close | glutamatergic neuron | Subclusters were annotated against BICCN, where those are the only excitatory subclasses at those layers. Close because only the layer is named. |
| L5/6 EN, L6 EN (GSE303823) | `CL:0000679` glutamatergic neuron, broad | — | Several BICCN projection classes sit in L5/6 and L6; the label does not say which. |
| L5/6-CC EN (GSE303823) | `CL:4023008` intratelencephalic-projecting cortical neuron, broad | — | CC (cortico-cortical) neurons are intratelencephalic. |
| OPALIN (myelinating) | `CL:4072003` mature myelinating oligodendrocyte, broad | oligodendrocyte | The authors call the state "myelinating"; the CL definition is a myelinating mature oligodendrocyte. |

Every other decision, with its evidence, is in [`curations.tsv`](curations.tsv).

## Reading the predicates

Subject = the authors' label; object = the CL term. **`skos:broadMatch` means the CL term is the broader of the two.** So `Ex5 : RORB-CUX2-EYA4-LAMA3` *broadMatch* `L4 IT neuron` says the cluster is a kind of L4 IT neuron, not the reverse.

## Limitations

- This maps **labels**, not cells. It inherits every limitation of the authors' annotation, including the donor-dominated GSE284141 oligodendrocyte clusters.
- 90 of 135 mappings are `broadMatch`: CL is coarser than these studies' subclusters and has no state terms. That is a property of CL, not a failure to find a match.
- The `closeMatch` mappings for GSE303823's layer-named subclusters rest on the BICCN nomenclature the authors cite, not on a mapping they published.

## Reproduce

Requires a ClawBio checkout with the `celltype-ontology-mapper` skill installed (see [`SKILLS/skills_clawbio/README_celltype_skills.md`](../../../../../SKILLS/skills_clawbio/README_celltype_skills.md); Python ≥ 3.12, standard library only) and the CL 2026-06-08 `cl-basic.obo`.

```bash
# 1. Map with per-study tissue (mapping_input.tsv = cell_types_top4.tsv + tissue_context.tsv columns)
python skills/celltype-ontology-mapper/celltype_ontology_mapper.py \
  --input mapping_input.tsv --ontology cl-basic.obo --output run/

# 2. Generate the adjudicated decisions from that run (stops if any review item is unhandled)
python build_curations.py run/tables/mappings.tsv curations.tsv

# 3. Apply them; must finish with 0 curation errors and 0 hierarchy issues
python skills/celltype-ontology-mapper/celltype_ontology_mapper.py \
  --input mapping_input.tsv --ontology cl-basic.obo --curations curations.tsv --output final/

# 4. Add the CL columns and harmonised class to the extraction table
python merge_cl_columns.py cl-basic.obo final/tables/mappings.tsv ../cell_types_top4.tsv cell_types_top4_with_cl.tsv
```
