---
status: proposed
decision: label_to_class / seaad_mtg
contract: C8 (label_to_class.tsv; decision.tsv is an identical copy for C16)
made_by: A13 agent (Claude Opus 5.5, OpenCode), 2026-11-13
accepted_by:
accepted_parts:
  - "Call 2: Micro-PVM_1 -> other_myeloid (Mrinal Joshi, 2026-11-13)"
---

Status: the record as a whole stays **proposed**; call 2 is **accepted**.

# SEA-AD MTG taxonomy (MapMyCells) → the twelve broad classes

**What.** Every label of the SEA-AD middle temporal gyrus taxonomy (CCN20230505) at class, subclass and supertype level (3 + 24 + 139 = 166 rows) gets a broad class or `outside_vocabulary`, a Cell Ontology term (2026-06-08) standing for the label, an SSSOM predicate and a basis. `classifier` = `mapmycells_seaad_mtg`; `level` = `level_1` (class), `level_2` (subclass), `level_3` (supertype), with `level_name` and the taxonomy `node_id` beside it.

**Vocabulary.** Read from the reference file itself, `precomputed_stats.20231120.sea_ad.MTG.h5` (md5 60ee2e7e19b34d40ff91841777b34c9d), by agent F2's precheck job (63971513) into `request/taxonomy_sea_ad_mtg.tsv`, and checked here against the Allen Institute's published supertype table (`request/published_supertype_page.html`): the 139 class/subclass/supertype paths are identical. A03's `seaad_vocabulary.tsv` does not exist yet; reconcile when it does. No dataset labels or counts were used.

**How a cell is read (C8).** Supertype first. Every one of the 139 supertypes maps to a class, so every MapMyCells call gets a class from its supertype. Two subclasses and one class map outside because they span classes; they matter only to a reader that skips the supertype. F1's `cus_mmc_broad` already reads the supertype inside these two subclasses (F1 harvest README). 24 synthetic paths in `../tests/test_seaad_mtg.py`.

## What the taxonomy has no label for (spec 6.7, rule 4)

- **ependymal**: no label at any level.
- **mural, fibroblast, lymphoid, other myeloid**: no subclass of their own. They exist only as supertypes inside two mixed subclasses: `VLMC` holds VLMC_1 (fibroblast) and Pericyte_1, Pericyte_2-SEAAD, SMC-SEAAD (mural); `Microglia-PVM` holds the Micro-PVM supertypes (microglia), Monocyte (other myeloid) and Lymphocyte (lymphoid). So rule 4 can be applied at supertype level for these classes, never at subclass level.
- **perivascular macrophages are not separated from microglia**, except possibly as Micro-PVM_1 (call 2 below). For GSE327289, where perivascular macrophages are on target and microglia are not, SEA-AD agreement on that distinction is weak evidence.

## Judgement calls that could have gone the other way

1. **The rare types inside VLMC and Microglia-PVM take their own class** (pericytes and smooth muscle → mural; VLMC_1 → fibroblast; Monocyte → other_myeloid; Lymphocyte → lymphoid), from their definitions. This agrees with F2 and with F1's per-cell rule; F1's vocabulary rows for the two subclasses alone say fibroblast and microglia. The subclasses `VLMC` and `Microglia-PVM` are therefore general and map outside (term for VLMC marked `relatedMatch`; for Microglia-PVM, leukocyte).
2. **Micro-PVM_1 → other_myeloid** (term: perivascular macrophage, closeMatch). A published analysis of this taxonomy describes Micro-PVM_1 as the rare F13A1+ state (Genome Biology 2025, doi:10.1186/s13059-025-03638-y), and F13A1 with CD163 and MRC1 marks perivascular macrophages, not microglia. Against it: the HuBMAP ASCT+B brain table maps Micro-PVM_1 to microglial cell. Both F1 and F2 call it microglia. **Accepted** by Mrinal Joshi on 2026-11-13. The options offered were `other_myeloid` (proposed) or `outside_vocabulary` (cautious); he kept `other_myeloid`.
3. **The other Micro-PVM supertypes → microglia**, including the SEA-AD disease-associated (Micro-PVM_3-SEAAD) and antigen-presenting (Micro-PVM_4-SEAAD) states; any perivascular macrophage the taxonomy put in them is counted as microglia.
4. **Neuronal subclasses use the species-neutral BICCN CL terms** (e.g. L2/3 IT → CL:4030059, Chandelier → pvalb chandelier GABAergic interneuron), not the `(Homo sapiens)` taxonomy variants, so authors' labels mapped to the neutral terms (PR #8) compare directly. Supertypes take their subclass's term with `broadMatch`.
5. **`Astrocyte` uses astrocyte (CL:0000127)**, not astrocyte of the cerebral cortex: SEA-AD MTG dissections are not stated to exclude white matter, and the subclass covers both.

Files: `request/` (taxonomy, F2's precheck record, the published table, build script), `response/` (build and test output), `provenance.json`.
