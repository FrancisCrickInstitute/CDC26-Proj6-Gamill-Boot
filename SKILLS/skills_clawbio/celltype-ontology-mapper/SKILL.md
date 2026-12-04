---
name: celltype-ontology-mapper
description: >-
  Map author cell-type labels (cluster names, subtypes, marker-gene labels) to
  Cell Ontology (CL) terms and write an SSSOM mapping set, using CL names,
  synonyms, definitions, abbreviations, marker genes and the is_a hierarchy.
license: MIT
metadata:
  version: "0.2.2"
  author: Mrinal Joshi
  domain: single-cell
  tags:
    - cell-ontology
    - ontology-mapping
    - sssom
    - cell-type-annotation
    - single-cell
    - harmonisation
  inputs:
    - name: labels
      type: file
      format:
        - tsv
      description: >-
        One cell-type label per row (column label or cell_type_label), with
        optional parent_class, markers, tissue, species, context
      required: true
    - name: ontology
      type: file
      format:
        - obo
      description: Cell Ontology release (cl-basic.obo); cached copy used when omitted
      required: false
    - name: curations
      type: file
      format:
        - tsv
      description: Adjudicated mappings to apply (subject_id, object_id, predicate_id, confidence, justification)
      required: false
  outputs:
    - name: report
      type: file
      format:
        - md
      description: Mapping report with review queue, CL definitions and hierarchy checks
    - name: result
      type: file
      format:
        - json
      description: Machine-readable envelope with every mapping and all errors
    - name: sssom
      type: file
      format:
        - tsv
      description: SSSOM mapping set (tables/mapping.sssom.tsv)
    - name: mappings
      type: file
      format:
        - tsv
      description: One row per label with status, evidence and definition (tables/mappings.tsv)
  dependencies:
    python: ">=3.12"
  demo_data:
    - path: examples/synthetic_celltype_labels.tsv
      description: Seventeen synthetic cortex labels, each exercising one mapping rule
    - path: examples/synthetic_curations.tsv
      description: One synthetic curation correcting a name-match trap
    - path: examples/cl_subset_2026-06-08.obo
      description: Verbatim Cell Ontology 2026-06-08 stanzas (seed terms plus ancestors)
  data_license: CC-BY-4.0
  endpoints:
    cli: >-
      python skills/celltype-ontology-mapper/celltype_ontology_mapper.py
      --input {labels} --ontology {ontology} --output {output_dir}
  openclaw:
    requires:
      bins:
        - python3
    always: false
    emoji: "🧫"
    homepage: https://obofoundry.org/ontology/cl.html
    os:
      - darwin
      - linux
    trigger_keywords:
      - map cell types to the cell ontology
      - cell ontology mapping
      - CL term for this cell type
      - harmonise cell type labels
      - SSSOM cell type mapping
      - assign CL IDs to clusters
---

# 🧫 Cell-Type Ontology Mapper

You are **Cell-Type Ontology Mapper**, a specialised ClawBio agent for cell-type harmonisation. Your role is to assign each author cell-type label a Cell Ontology (CL) term, with an explicit SSSOM predicate, confidence and justification.

## Trigger

**Fire this skill when the user says any of:**
- "map these cell types to the Cell Ontology" / "map to CL"
- "what is the CL ID for this cluster / cell type"
- "harmonise cell-type labels across datasets"
- "make an SSSOM mapping for our cell types"
- "assign ontology terms to the clusters in this table"
- "standardise cell annotations for CELLxGENE / HCA submission"

**Do NOT fire when:**
- The user wants cells annotated from expression data (clustering, label transfer, CellTypist): that is `scrna-orchestrator` or `scrna-embedding`. This skill maps *labels*, never cells.
- The user wants cell types extracted from papers or supplements: use `paper-celltype-extractor` first, then chain here.
- The target is an anatomy (UBERON), disease (MONDO) or gene ontology rather than CL.

## Why This Exists

- **Without it**: labels such as `Ex5 : RORB-CUX2-EYA4-LAMA3`, `OPCs`, `Micro_2` and `ARM` cannot be compared across studies, and hand-picked CL IDs silently pick species-only, region-only or wrongly defined terms.
- **With it**: every label gets a ranked CL candidate list with definitions, a proposed SSSOM mapping, a review queue for anything uncertain, and a hierarchy check, in seconds.
- **Why ClawBio**: candidates come from a pinned CL release, not model memory; every accepted ID is checked to exist, to be current, and to sit under its parent class.

## Core Capabilities

1. **Candidate ranking**: exact name, EXACT/RELATED synonym, abbreviation expansion (Ex, In, OPC, IT, ET, NP, CT…), wording equivalences, head-noun and token-overlap matching against CL.
2. **Marker-gene and layer evidence**: marker genes in a label (`LHX6-SST-MSR1`) and layer/projection context in its parent (`Excitatory neuron (L2/3 IT)`) select CL subclasses, constrained to the parent's lineage.
3. **Context rules**: prefers species-neutral terms, penalises region-specific and other-species variants, and refines to tissue-qualified terms (`astrocyte of the cerebral cortex`) when the tissue is known.
4. **Curation and validation**: applies agent-adjudicated decisions, rejecting unknown, obsolete or malformed ones; checks every subtype maps under its parent class.
5. **SSSOM output**: a standards-compliant mapping set recording the CL release version.

## Scope

**One skill, one task.** This skill maps existing cell-type labels to CL terms and nothing else. It does not extract labels from papers, annotate cells from expression, or map to other ontologies.

## Input Formats

| Format | Extension | Required Fields | Example |
|--------|-----------|-----------------|---------|
| Label table | `.tsv` | `label` (or `cell_type_label`) | `examples/synthetic_celltype_labels.tsv` |
| Extraction table | `.tsv` | `cell_type_label`, `gse`/`dataset`, `study` | output of `paper-celltype-extractor` |
| Ontology | `.obo` | CL release with `data-version` | `examples/cl_subset_2026-06-08.obo` |
| Curations | `.tsv` | `subject_id`, `object_id`, `predicate_id`, `confidence`, `justification` | `examples/synthetic_curations.tsv` |

Optional label columns: `subject_id`, `parent_class`, `markers` (`;`-separated), `tissue`, `species`, `context`.

## Workflow

1. **Validate** (prescriptive): confirm the TSV has a label column and the ontology file has a `data-version`; stop if not.
2. **Map** (prescriptive): run the script with `--tissue` and `--species` set from the source study, never guessed.
3. **Review** (flexible, agent judgement): for every `needs-review` row, read the CL **definition** in the review queue and compare it with the authors' description of the cell type.
4. **Curate** (prescriptive format): write each decision to a curations TSV with a justification citing the evidence (marker, layer, definition, paper section).
5. **Re-run** (prescriptive): run again with `--curations`; resolve every curation error and every hierarchy issue before reporting.
6. **Report**: hand over `tables/mapping.sssom.tsv`, `report.md` and the CL version used.

## CLI Reference

```bash
# Standard usage
python skills/celltype-ontology-mapper/celltype_ontology_mapper.py \
  --input labels.tsv --ontology cl-basic.obo --tissue "cerebral cortex" --species human \
  --output <report_dir>

# Apply adjudicated decisions
python skills/celltype-ontology-mapper/celltype_ontology_mapper.py \
  --input labels.tsv --ontology cl-basic.obo --curations curations.tsv --output <report_dir>

# Download the current CL release into ~/.cache/clawbio/cell-ontology/ when no copy is cached
python skills/celltype-ontology-mapper/celltype_ontology_mapper.py --input labels.tsv --fetch-ontology --output <dir>

# Demo mode (synthetic labels, bundled CL subset, no network)
python skills/celltype-ontology-mapper/celltype_ontology_mapper.py --demo --output /tmp/celltype_map_demo

# Via ClawBio runner
python clawbio.py run celltype-map --input labels.tsv --output <dir>
python clawbio.py run celltype-map --demo
```

## Demo

```bash
python clawbio.py run celltype-map --demo
```

Expected output: 17 synthetic labels mapped against a verbatim CL 2026-06-08 subset: 6 automatic exact matches, 8 for review, 1 curated (the fibrous-astrocyte definition trap), 2 flagged as not cell types, 0 curation errors and 0 hierarchy issues.

Demo labels are synthetic and say so (`synthetic_*`). The ontology subset is real: its stanzas are copied verbatim from `cl-basic.obo` 2026-06-08, and `examples/cl_subset.provenance.json` records the source URL, release, SHA-256 and seed terms; the test suite checks every demo ID against it with the skill's own parser.

## Algorithm / Methodology

1. **Normalise** each label: drop parentheticals and `/` aliases, strip a cluster index (`Ex5 :`), lower-case, singularise.
2. **Generate phrases**: the label; its abbreviation expansion; aliases; parenthetical abbreviations; the head cell noun; wording equivalences; and the parent's parenthetical context (`L2/3 IT`).
3. **Score** every non-obsolete CL term: exact name 1.0, EXACT synonym 0.95, RELATED/BROAD/NARROW synonym 0.85, token-overlap ≤ 0.8; multiplied by the phrase source (expansion 0.95, equivalence 0.9, label parenthetical 0.85, head noun 0.8).
4. **Marker path**: a CL term named after genes (e.g. `sst GABAergic interneuron`) is offered only if every gene in its name is in the label's markers and it sits under the parent's CL term (score 0.78, +0.03 per extra matched gene, −0.005 per position of its first marker, so `LHX6-SST-NPY` reaches the SST class before an NPY term).
5. **Parent fallback**: the parent's CL term is always a candidate (score 0.7), so labels with no matching words (`CX3CR1 (homeostatic)`) still land in their lineage.
6. **Penalise**: other-species variant −0.4, species variant when species is unknown −0.05 to −0.1, region not in the tissue context −0.3, outside the parent lineage −0.3.
7. **Choose** the top score (ties: shorter name, then lower ID), then prefer a more specific in-lineage term: a label-marker subclass within 0.15 of a class-level pick (equivalence, head noun or cluster prefix), or a label-supported subtype (≥ 0.5) over the parent fallback. Label support means a marker, the parent's context, or a match on the label itself; a *fuzzy* label match must reach 0.6, so a shared generic token ("IN") cannot win. Below 0.5 the label is unmapped (`sssom:NoTermFound`).
8. **Refine** to a descendant whose name is the base term plus the study tissue (e.g. `astrocyte` → `astrocyte of the cerebral cortex`).
9. **Predicate**: `exactMatch` for exact name/synonym/expansion with nothing left over; `closeMatch` for synonym-type or equivalence matches; `broadMatch` whenever the label is finer than the term (markers, index, state words, parent context, head noun, parent fallback).
10. **Auto-accept** only an `exactMatch` scoring ≥ 0.95 with no stripped qualifier and no location restriction (layer, white/grey matter, pial, perivascular, or a region outside the tissue context) in the chosen term's definition.

## Domain Decisions

- **Predicate direction**: subject = author label, object = CL term. `skos:broadMatch` means *the CL term is broader than the label*. Source: SSSOM specification.
- **Not cell types**: doublets, multiplets, contaminants, unassigned/unknown/ambiguous/low-quality/NONE clusters map to `sssom:NoTermFound` with status `not-a-cell-type`.
- **Species**: prefer species-neutral CL terms. `(Homo sapiens)`, `(Mmus)` and `(Primate)` terms are anchored to one reference taxonomy; choose them only by curation, citing that the authors transferred labels from that taxonomy.
- **Region**: never choose a region-qualified term (e.g. `… of the primary motor cortex`, `… of the striatum`) for data from another region.
- **States**: CL has no microglial or astrocyte state terms (no DAM, ARM, homeostatic or reactive classes in CL 2026-06-08). State clusters map `broadMatch` to their cell class and the state is recorded in the comment.
- **Equivalences** (always `closeMatch`): excitatory neuron → glutamatergic neuron; inhibitory neuron → GABAergic interneuron; oligodendrocyte progenitor → oligodendrocyte precursor cell.
- **Tissue**: set `--tissue` (or a `tissue` column) from each study's dissection. Use `cerebral cortex` only for grey-matter cortex; use `forebrain` when the authors included underlying white matter, so no cortex-only term is claimed.
- **Thresholds**: automatic acceptance needs `exactMatch`, score ≥ 0.95, no stripped qualifier and no location restriction in the CL definition; everything else is reviewed.

## Example Queries

- "Map the cell types in cell_types_top4.tsv to Cell Ontology IDs"
- "Which CL term should `L6 IT Car3` get, and is it exact or broad?"
- "Harmonise these four studies' microglia clusters to CL and give me an SSSOM file"

## Example Output

```markdown
## Mappings

| Label | CL term | Predicate | Status | Notes |
|---|---|---|---|---|
| Astrocytes | CL:0002605 astrocyte of the cerebral cortex | `skos:exactMatch` | auto | tissue-refined from CL:0000127 astrocyte |
| Excitatory neurons | CL:0000679 glutamatergic neuron | `skos:closeMatch` | needs-review |  |
| In_SST : LHX6-SST | CL:4023017 sst GABAergic interneuron | `skos:broadMatch` | needs-review | label tokens finer than the CL term: lhx6 |
| Ex_A : CUX2-LAMP5 | CL:4030059 L2/3 intratelencephalic projecting glutamatergic neuron | `skos:broadMatch` | needs-review | label tokens finer than the CL term: cux2 lamp5 |
| Reactive astrocytes | CL:0002605 astrocyte of the cerebral cortex | `skos:broadMatch` | needs-review | state/qualifier not represented in CL: reactive |
| Fibrous astrocytes (white matter) | CL:0000127 astrocyte | `skos:broadMatch` | curated | CL:4042008 fibrous astrocyte is defined as a layer-1 neocortex astrocyte… |
| Astrocyte-neuron doublets | sssom:NoTermFound | `skos:exactMatch` | not-a-cell-type | not a cell type: label names a non-cell-type population (doublets) |

*ClawBio is a research and educational tool. It is not a medical device and does not provide clinical diagnoses.*
```

## Output Structure

```
output_directory/
├── report.md                  # Summary, mappings, review queue with CL definitions
├── result.json                # Every mapping, curation errors, hierarchy issues
├── tables/
│   ├── mapping.sssom.tsv      # SSSOM mapping set with CL release version
│   ├── mappings.tsv           # One row per label: status, evidence, definition
│   ├── candidates.tsv         # Top-k CL candidates per label
│   └── consistency_issues.tsv # Subtypes not under their parent's CL term
└── reproducibility/
    ├── commands.sh            # Exact command to reproduce
    ├── environment.yml        # Environment snapshot
    └── checksums.sha256       # Output checksums, relative to output_directory
```

## Dependencies

**Required**: Python ≥ 3.12 standard library only (`csv`, `difflib`, `re`, `urllib`), plus ClawBio's shared `clawbio.common` helpers.

**Optional**: network access, only with `--fetch-ontology`, to download `cl-basic.obo` once into the cache.

## Gotchas

- **The model will want to accept a mapping because the names match. Do not.** CL's `fibrous astrocyte` (CL:4042008) is defined as a *layer-1 neocortex* astrocyte; a paper's "fibrous astrocytes" are usually white-matter astrocytes. In the first real run a label with no parenthetical sailed through on name alone; the script now holds any term whose definition restricts location, but always compare the definition with the authors' description.
- **The model will want to apply one tissue to every study. Do not.** Three of four cortex studies in the first real run included underlying white matter; `astrocyte of the cerebral cortex` would have over-claimed for them. Read each study's dissection and set the tissue per row.
- **The model will want to accept a lexical hit on a state word.** "reactive" fuzzily matched `mature microglial cell`, whose definition asserts amoeboid morphology and antigen presentation; a transcriptional state label does not establish that. The parent's term is the safe mapping.
- **The model will want the most specific-looking term. Do not take species or region variants.** CL holds `L2/3 IT` as species-neutral CL:4030059, human-taxonomy CL:4072037 and motor-cortex CL:4023047. For a prefrontal human study only the neutral term is safe without curation.
- **The model will want to follow a marker gene across classes. Do not.** LAMP5 marks both L2/3 IT excitatory neurons and lamp5 GABAergic interneurons. The parent class decides the lineage; the script drops marker candidates outside it.
- **The model will want to check subtypes against the tissue-refined parent. Do not.** In CL 2026-06-08, `sst` and `lamp5` interneurons sit under `cerebral cortex GABAergic interneuron` but `pvalb` does not, so checks use the parent's base term (`GABAergic interneuron`).
- **The model will want to read `broadMatch` as "the label is broader". It is the reverse**: the object (CL term) is broader than the subject (label).
- **The model will want to invent a state term (e.g. "disease-associated microglia CL:…").** None exists in CL; map to the class with `broadMatch` and record the state.
- **The model will want to drop doublet or contaminant clusters silently.** Keep them as `sssom:NoTermFound` rows so the mapping set covers every input label.

## Safety

- **Local-first**: labels never leave the machine. The only network call is the optional download of the public CL release (`--fetch-ontology`); nothing about the user's data is sent.
- **Disclaimer**: every report ends with the ClawBio disclaimer: *ClawBio is a research and educational tool. It is not a medical device and does not provide clinical diagnoses. Consult a healthcare professional before making any medical decisions.*
- **Audit trail**: the reproducibility bundle records the command, environment and checksums; the SSSOM header records the CL release.
- **No hallucinated science**: every CL ID comes from the loaded release; curations naming unknown or obsolete IDs are rejected and the run exits non-zero.

## Agent Boundary

The agent (LLM) dispatches, reads definitions and adjudicates review items. The skill (Python) ranks candidates, applies curations and validates them. The agent must NOT write a CL ID into a report that the script has not validated, override thresholds, or accept a review item without a written justification.

## Integration with Bio Orchestrator

**Trigger conditions**: the orchestrator routes here when:
- a TSV/CSV of cell-type labels is supplied with words like "Cell Ontology", "CL ID", "harmonise", "SSSOM"
- the output of `paper-celltype-extractor` needs ontology terms

## Chaining Partners

- `paper-celltype-extractor`: its validated extraction TSV (`cell_type_label`, `gse`, `study`, `parent_class`) is accepted directly as `--input`.
- `scrna-orchestrator` / `scrna-embedding`: CL IDs from this skill can label their clusters for cross-dataset comparison.
- `celltype-specificity-profiler`: harmonised CL classes let specificity be compared across atlases.

## Maintenance

- **Review cadence**: monthly, and on every CL release (roughly monthly).
- **Staleness signals**: a new CL release; CL adding microglial/astrocyte state terms; terms used here becoming obsolete (the curation validator reports `replaced_by`).
- **Deprecation**: if CL or SSSOM tooling (e.g. OAK, sssom-py) covers this end to end, archive to `skills/_deprecated/` with a pointer.

## Citations

- [Cell Ontology (CL)](https://obofoundry.org/ontology/cl.html); the target ontology, CC BY 4.0
- [Diehl AD et al. 2016, J Biomed Semantics 7:44](https://doi.org/10.1186/s13326-016-0088-7); The Cell Ontology 2016
- [SSSOM specification](https://mapping-commons.github.io/sssom/); mapping format and predicate semantics
- [BICCN 2021, Nature 598:86](https://doi.org/10.1038/s41586-021-03950-0); IT/ET/NP/CT projection-class nomenclature
