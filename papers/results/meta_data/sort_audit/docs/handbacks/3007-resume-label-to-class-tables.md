---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 3007
received: 2026-11-13T13:15Z
agent_session: ses_e2b44a489ffeddaE4Nl9yEyUU6
state: completed
description: Resume label-to-class tables
---
<subagent sessionID="ses_e2b44a489ffeddaE4Nl9yEyUU6" state="completed" description="Resume label-to-class tables">
All five records are done and marked `status: proposed`. They are in order (a), (b), (c), (e), (d): I did the team labels before the training-data check because the fast track reads them and the training check is not urgent for it. The tables come from vocabularies and definitions only; no classifier output or count was used to decide anything. 109 tests pass.

## Training data

| | 263468 | 243292 | 303823 | 284141 | 327289 | 138852 | 287652 |
|---|---|---|---|---|---|---|---|
| Pan-human Azimuth | no* | no* | no* | no* | no* | **possible** | no* |
| SEA-AD reference | no | no | no | no | no | no | no |

\* Inferred from dates. Every study except GSE138852 was deposited on GEO after both sources of the Azimuth training corpus (the CELLxGENE Census release of 2023-05-15 and DISCO's brain atlas of 2022-08). None appears in the training repository.

- **GSE138852 (Grubman 2019)** has been public since 2019. It cannot have come through CELLxGENE: none of its 406 public collections carries the paper's DOI. Whether DISCO's brain atlas includes it is not established. It is unsorted material, so this does not touch the negative test.
- **SEA-AD:** each study's paper names its tissue source, and none is the cohort SEA-AD drew its donors from. I did not open the reference file's cell list.
- **Agreement inflated without being training data:**
  - The Census brain pool behind Azimuth's training data contains SEA-AD's middle temporal gyrus cells, so the two classifiers are not independent.
  - GSE263468's authors aligned their clusters with SEA-AD.
  - Both teams' labels are built on Allen MTG references.

## Judgement calls that could have gone the other way

1. **General labels map to `outside_vocabulary`.** These are Azimuth `Neuron`, `Neuron of brain`, `Glial cell of brain`, `Myeloid cell`, `Macrophage` and `Tissue resident macrophage`, and SEA-AD subclasses `VLMC` and `Microglia-PVM`. A neuron whose path stops at `Neuron` becomes unresolved, not on-target, under a NeuN gate.
2. **Azimuth level-3 `Oligodendrocyte` maps to oligodendrocyte.** Precursors are classed by their deeper label first, and mature oligodendrocytes have no deeper label.
3. **Perivascular macrophages:**
   - SEA-AD `Micro-PVM_1` maps to other myeloid: a published description calls it F13A1+, a perivascular-macrophage marker, but the HuBMAP brain table calls it microglia.
   - Azimuth `LYVE1 macrophage` and `M1 macrophage` map to other myeloid.
   - The other `Micro-PVM_*` supertypes stay microglia, so any perivascular macrophages SEA-AD put there count as microglia. SEA-AD cannot separate the two, which weakens second-classifier agreement for GSE327289.
4. **The rare types inside SEA-AD's mixed groups take their own class:** pericytes and smooth muscle are mural, monocytes other myeloid, lymphocytes lymphoid. This agrees with F2.
5. **Medium spiny neurons are inhibitory neurons** (the class is anchored on GABAergic neuron). Neurons that the teams left unresolved stay outside, though their markers (FOXP2/PDE10A) suggest striatal medium spiny neurons.
6. **Other-tissue labels map to outside**, but under the reading rule (contract C8) that is not a veto: `Endocardial cell` still gives endothelial through its parent `Endothelial cell`.
7. **No SEA-AD or Azimuth label is ependymal.** SEA-AD has mural, fibroblast, lymphoid and other myeloid only as supertypes, never as subclasses.

## Where my mapping differs from F1 and F2

| Source | Value | Provisional → mine |
|---|---|---|
| F1 and F2 | SEA-AD `Micro-PVM_1` | microglia → **other_myeloid** |
| F1 | SEA-AD subclass `Microglia-PVM` | microglia → **outside** |
| F1 | SEA-AD subclass `VLMC` | fibroblast → **outside** |
| F1 | Azimuth `Myeloid cell`, `Macrophage`, `Tissue resident macrophage`, `Cycling macrophage`, `DIAPH3+ macrophage` | other_myeloid → **outside** |
| F1 | Azimuth `Lymphatic EC`, four fetal EC labels, `Myofibroblast`, `Agonist T cell` | class → **outside** as labels; cells still get endothelial, fibroblast or lymphoid through the parent |
| F1 | Azimuth paths `Endothelial cell\|Endocardial cell`, `Fibroblast\|Adipose ITLN1 fibroblast`, the B-cell precursor path and two thymic T-cell paths | outside → **endothelial / fibroblast / lymphoid** |
| F1 | custom `cell_type` `Microglia-PVM` | microglia → **outside** |
| F1 | custom `cell_state` `Perivascular macrophage (F13A1/COLEC12…)` | microglia → **other_myeloid** |
| F1 | fable5.1 `Microglia (PVM-like, CD163+/F13A1+)` in `cell_type` and `cell_type_fine` | microglia → **outside**; the cell still comes out microglia from fable's coarse label |
| F1 | authors' labels | none differ |

451 other Azimuth path values differ. None is a single chain of the model's tree, so those cells are flagged unplaced (unresolved) whichever table is used. The full list is in `decisions/label_to_class/differences_summary.md` and the `.tsv` beside it.

**One thing the analysis agents must change:** F1's harvest takes the custom team's class from `cell_type` alone and has no `cus_cell_state` column. With my table every custom microglial cell would become outside. Either add `cell_state` to the harvest, or treat `Microglia-PVM` as microglia and say the team's perivascular macrophages are inside it. Likewise, F1's SEA-AD class must be read from the supertype, not the subclass.

## For other packages

- Every row carries a Cell Ontology term (release 2026-06-08) that stands for the label itself, plus an SSSOM predicate column (`cl_predicate`), so F4 can tell same, subtype or different. `relatedMatch` is used once, for SEA-AD `VLMC`: read it as neither equivalent nor broader.
- C8 names the table `label_to_class.tsv` and C16 names it `decision.tsv`. I wrote both, byte-identical; the orchestrator should settle which name stands.
- For A02: compute `unplaced` from the package's `full_consistent_hierarchy`. Its combined per-level labels can hide an inconsistent set of predictions.
- The authors' table rests on A14's provisional strings. A test fails if the checked file adds strings.
- GSE284141's cluster numbers are mapped through F1's number-to-name recovery from the paper's supplementary counts.

## Unfinished

- GSE138852's inclusion in DISCO's brain atlas is not checked.
- GSE138852's 43 subcluster codes are not mapped (not its author-label column).
- A03's SEA-AD vocabulary file still does not exist. I used the reference file's own taxonomy, as F2 extracted it, and checked it equals the Allen Institute's published table; it needs reconciling when A03's file appears.

## Questions for Mrinal

1. Should `Micro-PVM_1` stay other myeloid, or go to `outside_vocabulary`?
2. Should other-tissue labels veto a cell's class? That would need a contract change.
3. For a NeuN gate, should a neuron with no transmitter label count as on-target?

## Ran and paths

- Tests: `/Users/mj/Documents/ClawBio-worktrees/celltype-ontology-mapper/.venv/bin/python -B -m pytest -q -p no:cacheprovider decisions/label_to_class/tests` gives 109 passed, 0 failed. Deliberately breaking three mappings made 3, 4 and 1 test cases fail.
- Everything is under `/Users/mj/Documents/Opencode/cdc26-sort-audit/decisions/`. Progress is in `decisions/label_to_class/STATUS.md`. Each record has `DECISION.md`, `request/`, `response/` and `provenance.json`; all hashes were re-checked after the final edits.
- `cdc26-sort-audit` is untracked in the parent repository, so there are no commit hashes.
- On NEMO I only listed and read small files; I submitted no jobs and wrote nothing. I did not touch `META_DATA.xlsx` or `analyses/`, and the mapper worktree is unchanged.
</subagent>
