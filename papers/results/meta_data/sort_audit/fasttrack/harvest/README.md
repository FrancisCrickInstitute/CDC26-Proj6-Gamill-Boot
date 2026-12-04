# F1 harvest: every existing cell-type label, one row per deposited cell

Written by agent F1 of the fast track (`docs/plan/2026-11-13-fasttrack.md`, section 3), 2026-11-13.
NEMO folder: `results/sort_audit/fasttrack/harvest/`. Scripts: `scripts/` there, and
`/Users/mj/Documents/Opencode/cdc26-sort-audit/fasttrack/harvest/` on the Mac.

**Status: complete.** The table holds every column of plan section 3, including `n_counts`, `n_genes`,
`pct_mito` and the fable5.1 and clawbio columns. Nothing is still to come from F1. F2's own MapMyCells labels
for GSE263468 are a separate file (`mmc_gse263468/labels.tsv.gz`), as the plan says.

Versions (see `READY`):

- **1** (READY 12:02 UTC): the 41 contract columns plus 4 extras; 45 columns.
- **2** (current): the same 45 columns, unchanged cell for cell, plus 20 more at the end: the finest labels
  each source has (`author_subcluster`, `cus_cell_state`) and the per-cell CellTypist labels the three teams
  had already stored, with confidence and broad class. 65 columns. Added so that every cell carries every
  label already made for it, at the level each source gives it.

## The table

`cells.tsv.gz`: 891,195 rows (every cell of the seven deposits as loaded by the custom team's per-study
prepared objects), 65 columns, tab-separated, header row. Read with
`pd.read_csv(path, sep="\t", dtype=str, keep_default_na=False)`. Booleans are `true` and `false`. Empty means
"none" or "not in that object". The first 41 columns are the contract of plan section 3, in its order; extras
follow. The build reads the written file back this way and checks it is identical to what it meant to write.

Every label is kept exactly as its source gives it, at every level the source has, beside its broad class:
the authors' fine and major labels (and GSE138852's subclusters), the custom team's class, type and state, its
MapMyCells class/subclass/supertype, fable5.1's three levels and ontology ID, clawbio's major and fine, the
CellTypist labels of each team, and Azimuth's deepest label and full path.

### Join key

`cell_key` = `<accession>:<barcode as deposited>`, where the barcode is the custom team's `orig_barcode` column
of the per-study prepared object (`results/skills_custom/TIER1n2/data_prep/<GSE>/<GSE>_prepared.h5ad`). The
build checks that every prepared obs name is exactly `<GSE>_<orig_barcode>` (true for all 891,195) and that the
keys are unique. Each source's own ID was turned into this key by removing its study prefix and its separator:

| Source | Object read (obs only, h5py) | Its cell ID | Key built as |
|---|---|---|---|
| Deposit (base) | the seven prepared objects above | `GSE263468_<barcode>` | `study:orig_barcode` |
| Authors | `data_prep/<GSE>/author_labels_sidecar_NOT_USED.csv.gz` | `GSE263468_<barcode>` | strip `<GSE>_` |
| Custom | `skills_custom/TIER1n2/final/TIER1n2_annotated.h5ad` | `GSE263468_<barcode>`, plus `orig_barcode` | `study:orig_barcode` (obs name checked against it: 0 differ) |
| fable5.1 | `fable5.1_skill/TIER1_TIER2/objects/06_annotated.h5ad` | `GSE284141:<barcode>` | strip `<study>:` (0 IDs without the prefix) |
| clawbio | `clawbio_skill/TIER1_TIER2/data/ATLAS/08_combined_counts.h5ad` | `GSE263468:<barcode>` | strip `<dataset>:` (0 without it) |
| Azimuth (ours) | `azimuth_panhuman/<GSE>/<GSE>_panhuman_azimuth_labels.csv.gz` | `GSE263468:<barcode>` | as is |

### Match counts (`match_counts.tsv`)

Every row of every source joined. No source has a cell that is not in the deposit, and no source has a
duplicate key, so a key mismatch is excluded for every source and study: where a team's object is smaller than
the deposit, the difference is exactly the deposit cells that are absent from the object.

| Source | Study | Deposit | In source | Matched | Source rows not matched | Deposit cells not in source |
|---|---|---:|---:|---:|---:|---:|
| authors | all seven | 891,195 | 891,195 | 891,195 | 0 | 0 |
| azimuth | GSE263468 / GSE243292 / GSE303823 / GSE284141 | 813,010 | 813,010 | 813,010 | 0 | 0 |
| custom | GSE263468 | 424,528 | 394,349 | 394,349 | 0 | 30,179 |
| custom | GSE243292 | 122,606 | 121,693 | 121,693 | 0 | 913 |
| custom | GSE303823 | 87,470 | 86,930 | 86,930 | 0 | 540 |
| custom | GSE284141 | 178,406 | 152,281 | 152,281 | 0 | 26,125 |
| custom | GSE327289 | 37,265 | 36,958 | 36,958 | 0 | 307 |
| custom | GSE138852 | 13,214 | 12,267 | 12,267 | 0 | 947 |
| custom | GSE287652 | 27,706 | 27,027 | 27,027 | 0 | 679 |
| fable | GSE263468 | 424,528 | 386,399 | 386,399 | 0 | 38,129 |
| fable | GSE243292 | 122,606 | 108,353 | 108,353 | 0 | 14,253 |
| fable | GSE303823 | 87,470 | 82,387 | 82,387 | 0 | 5,083 |
| fable | GSE284141 | 178,406 | 147,243 | 147,243 | 0 | 31,163 |
| fable | GSE327289 | 37,265 | 35,245 | 35,245 | 0 | 2,020 |
| fable | GSE138852 | 13,214 | 12,417 | 12,417 | 0 | 797 |
| fable | GSE287652 | 27,706 | 23,937 | 23,937 | 0 | 3,769 |
| clawbio | GSE263468 | 424,528 | 391,305 | 391,305 | 0 | 33,223 |
| clawbio | GSE243292 | 122,606 | 113,809 | 113,809 | 0 | 8,797 |
| clawbio | GSE303823 | 87,470 | 54,168 | 54,168 | 0 | 33,302 |
| clawbio | GSE284141 | 178,406 | 139,825 | 139,825 | 0 | 38,581 |
| clawbio | GSE327289 | 37,265 | 17,155 | 17,155 | 0 | 20,110 |
| clawbio | GSE138852 | 13,214 | 12,847 | 12,847 | 0 | 367 |
| clawbio | GSE287652 | 27,706 | 18,637 | 18,637 | 0 | 9,069 |

Team totals: custom 831,505, fable5.1 795,981, clawbio 747,746, equal to the sizes of their objects.

**Who the absent cells are** (`dropped_cells_profile.tsv`, from our counts; medians absent vs present):

- custom, the stated rule applied to our counts (column `frac_fail_custom_stated_rule`: under the gene or
  count floor, over 5% mitochondrial on the 13 protein-coding genes, or above its library's 99.5th percentile of
  counts or genes): **100% of the absent cells fail it, and 0% of the kept cells, in six of the seven studies.**
  In GSE263468, 68.5% of the 30,179 absent fail it and 0% of the kept. The rest is the mitochondrial cap: the team
  counted every `MT-` gene, which is stricter than our 13. On the 13 genes, 17,548 GSE263468 nuclei are over
  5%, all of them absent; the clawbio `TIER1` log reports the same 17,548 on 13 genes and 27,112 on all 37
  `MT-` genes; that difference of 9,564 is consistent with the 9,502 absent nuclei our rule does not explain
  (not checked cell by cell).
  In detail, the team's QC (at least 300 genes and 500 counts, at most 5% mitochondrial counted on all `MT-`
  genes, below the per-sample 99.5th percentile; 200 genes and 400 counts for GSE138852): (at least 300 genes and 500 counts, at most 5% mitochondrial counted on all `MT-`
  genes, below the per-sample 99.5th percentile; 200 genes and 400 counts for GSE138852):
  GSE263468: 58% of the 30,179 absent nuclei are above 5% mitochondrial even on the 13 protein-coding genes
  (none of the kept ones are). GSE284141: 79% of the 26,125 absent have under 500 counts (0% of kept).
  GSE243292, GSE303823 and GSE327289: the absent nuclei are the high-count tail (median counts 8,391, 37,900
  and 17,476 against 1,232, 4,465 and 3,724 kept), which the per-sample 99.5th-percentile cap removes.
  GSE138852: 82% of absent have under 500 counts. GSE287652: 67% of absent have under 300 genes.
- clawbio, which loads only AD and control donors of GSE303823 and GSE327289: the absent nuclei of GSE303823
  are all 21,664 DLB and all 10,179 PDD nuclei plus 1,459 AD or control nuclei (QC); of GSE327289 all 14,333 PSP,
  3,008 PiD and 2,312 CBD nuclei plus 457 AD or control nuclei. Its other losses are its QC (5 MADs per sample,
  at most 5% mitochondrial, doublets removed). It removes a third of GSE287652 (9,069 of 27,706), spread over
  all four diagnoses.
- fable5.1: per-sample MAD outliers and scDblFinder doublets, removed. Its absent nuclei are not
  concentrated in low counts (they are partly doublets, which have more counts).

## Columns, and the rules behind them

All rules below were written into `01_build_table.py` before the table was built; none was changed after
looking at a result.

| Column | Rule |
|---|---|
| `study` | accession |
| `library` | prepared object `sample_id` (`<GSE>_<sample>`): the deposit's sample or library, prefixed so that it is unique across studies. Each of the 386 libraries holds a single `fraction` (checked) |
| `donor` | prepared `donor_id` (prefixed). GSE138852 pools two donors per library, so its donor is the library (6 "donors") |
| `region` | prepared `region`, as recorded |
| `region_group` | `Prefrontal cortex (BA9)`, `Prefrontal cortex (DLPFC)`, `Prefrontal cortex`, `Frontal cortex` → `frontal`; `Precuneus (BA7)` → `parietal`; `Primary visual cortex (BA17)` → `occipital`; `Inferior temporal gyrus (BA20)` → `temporal`; `Entorhinal cortex` → `entorhinal` (spec 7.3) |
| `chemistry`, `chemistry_family` | prepared `chemistry` (`10x_3p_v3`, `10x_3p_v2`, `10x_3p_unknown`, `dropseq`); family `dropseq` for `dropseq`, else `10x` |
| `fraction` | From the prepared object and the study, never from a merged object: GSE263468 `NeuN+ (FANS)` → `neun_sorted` (259,454), `All nuclei` → `unsorted` (165,074); GSE327289 → `depletion_sorted` (37,265); every other study → `unsorted`, including GSE287652, whose DNA-dye-only sort selects no cell type, and GSE138852 (DAPI singlets) |
| `pathology_group` | Braak stage where the donor table has one (GSE263468, GSE287652, GSE327289): 0–II `low`, III–IV `intermediate`, V–VI `high`. GSE243292, the AT score: A−T− `low`, A+T− `intermediate`, A+T+ `high`. Studies with a clinical diagnosis only (GSE138852, GSE284141, GSE303823): control `low`, AD (including DSAD and EOAD) `high`, assumed. Empty for GSE303823 DLB and PDD donors (31,843 cells) and GSE327289 donors without a Braak stage (11,241). `pathology_basis` says which rule applied, so the assumed groups can be left out. Identical to the custom team's `ad_path_stage` for every cell (`pathology_crosscheck.tsv`) |
| `n_counts`, `n_genes`, `pct_mito` | From the raw counts in the prepared objects, streamed in row chunks (`02_counts.py`; jobs 63971500, 63971501). `pct_mito` = 100 × counts on the 13 protein-coding mitochondrial genes / `n_counts`. GSE327289's matrix has none of the 13, so its `pct_mito` is empty (not 0). GSE138852's matrix has 11 of the 13 (`MT-ATP8` and `MT-ND4L` absent). Medians equal those in each prepared object's `prepare_summary.json` |
| `author_label`, `author_label_major`, `author_class` | Below |
| `cus_*` | custom team's `cell_class`, `cell_type` (curated per cluster); `mmc_class`, `mmc_subclass`, `mmc_supertype` and two `_prob` columns (MapMyCells, SEA-AD, per cell) |
| `fab_*` | fable5.1 `cell_type_coarse`, `cell_type`, `cell_type_fine`, `cell_type_ontology_id` (curated per cluster) |
| `cla_*` | clawbio `major_celltype`, `fine_celltype` (curated per cluster; fine is a CellTypist PFC label or `<major>_unresolved`) |
| `az_final`, `az_path`, `az_confidence` | Azimuth `final_level_labels`, `full_hierarchical_labels`, `final_level_confidence` (per cell, no metadata used) |
| `az_unplaced` | `true` when the final or level-1 label is `Unassigned`, `label_status` is `model_unassigned`, or `full_consistent_hierarchy` is not `True`. Empty for the three Tier 2 studies (not run) |
| `diagnosis` | prepared `diagnosis` (harmonised by the custom team) |
| `pathology_basis` | which rule gave `pathology_group` |
| `author_in_object` | GSE284141: `false` for the 88,757 barcodes that are not in the authors' own object (the deposit is the Cell Ranger matrix before their QC); `true` elsewhere |
| `author_cluster` | the authors' Seurat cluster number, for the two studies whose deposit has numbers only (GSE284141, GSE287652) |
| `author_subcluster` | GSE138852 only: the authors' `oupSample.subclustID` (43 codes such as `o3`, `a5`, `m2`), finer than `author_label` |
| `cus_cell_state` | custom team's `cell_state` (37 values), its finest curated label, with notes such as "(low depth)" |
| `{cus,fab,cla}_ct_mtg`, `_conf`, `_class` | each team's per-cell CellTypist label with model `Adult_Human_MTG` (SEA-AD supertype names), its confidence (4 decimals) and broad class. Columns read: custom `celltypist_Adult_Human_MTG_label`/`_conf`; fable5.1 `ct_Adult_Human_MTG`/`_conf`; clawbio `ct_mtg_label`/`ct_mtg_conf` |
| `{cus,fab,cla}_ct_pfc`, `_conf`, `_class` | the same for model `Adult_Human_PrefrontalCortex`. Columns read: custom `celltypist_Adult_Human_PrefrontalCortex_label`/`_conf`; fable5.1 `ct_Adult_Human_PrefrontalCortex`/`_conf`; clawbio `ct_pfc_label`/`ct_pfc_conf` |

The CellTypist labels are per cell and use no metadata, but they exist only for cells that passed each team's
QC, and each team ran them on its own normalisation. The custom team's majority-voted versions (`*_mv`), its
pre-curation `cell_type_auto`, and the teams' coarse roll-ups of CellTypist labels were not harvested (all
derived from labels that are here). Their broad classes: MTG labels by the SEA-AD supertype rule below; PFC
labels by their first word (`L<n>…` excitatory, `InN` inhibitory, `Astro`, `Oligo`, `OPC`, `COP` (committed
oligodendrocyte precursor) `oligodendrocyte_precursor`, `Micro` microglia, `Macro` and `Myeloid`
`other_myeloid`, `Endo`, `PC` and `SMC` mural, `VLMC` fibroblast, `T` and `B` lymphoid, `RB` (red blood cell)
`outside_vocabulary`). The `Adult_Human_MTG` model has no pericyte, smooth muscle or lymphocyte type, so in
the `*_ct_mtg_class` columns those cells fall under VLMC (`fibroblast`) or Micro-PVM (`microglia`), and no
cell is `mural` or `lymphoid`: a property of the model, not of the cells.

### Authors' labels

| Study | `author_label` | `author_label_major` |
|---|---|---|
| GSE263468 | `author_annotation` (51 values) | `Major_celltypes` (7) |
| GSE243292 | `final_celltype` (7) | same |
| GSE303823 | `cell.type` (8) | same |
| GSE284141 | cluster name (38), recovered from the cluster number: see below | the name's major class (11) |
| GSE327289 | `CellTypeFinalAll` (12) | `MajorCellType` (7) |
| GSE138852 | `oupSample.cellType` (8) | same |
| GSE287652 | `seurat_clusters` (34 numbers); the deposit names no cell types | empty |

**GSE284141 cluster names.** The deposit holds Seurat cluster numbers 0–37. `cell_types_top4.tsv` (repository
branch `cell-type-ontology-mapping`) lists the 38 cluster names with their cell counts per diagnosis group (HA,
EOAD, DSAD, from the paper's Supplementary Information 2). Every one of the 38 clusters matches exactly one name
on all three counts (`gse284141_cluster_names.tsv`); cluster numbers follow cluster size.

**Cross-check against `config/ingest/author_label_values.tsv`** (written by another agent from the same
sidecars, provisional): all 307 (accession, column, value) counts agree with ours. The column it marks
`is_author_label` is the one we use as `author_label` for the five studies where it marks one. It marks none for
GSE284141 and GSE287652; we use the recovered cluster names for GSE284141 and the cluster numbers for GSE287652.
**Cross-check against fable5.1's `author_cell_type`** on the cells in its object: equal to our `author_label`
or `author_label_major` in 100% of cells for each of the five studies where fable carries one.

## Broad classes (provisional)

The twelve: `excitatory_neuron`, `inhibitory_neuron`, `astrocyte`, `oligodendrocyte`,
`oligodendrocyte_precursor`, `microglia`, `other_myeloid`, `lymphoid`, `endothelial`, `mural`, `fibroblast`,
`ependymal`; plus `outside_vocabulary`. Every value of every vocabulary is in `vocab_to_class.tsv` (`source`,
`column`, `value`, `n_cells`, `broad_class`, `basis`), 4,969 rows, none unmapped. The code is `vocab.py`.
Mapped from what the label means. A label naming a parent of several classes (Azimuth "Neuron", "Glial cell";
the authors' "Vascular"; GSE327289's "Immune") has an empty `broad_class` in the vocabulary table, and the
cell's class comes from another level of the same labelling. QC labels, doublets, "unassigned", "Unknown",
and labels of cell types from other organs map to `outside_vocabulary`.

| Class column | Taken from |
|---|---|
| `author_class` | the finer authors' label where it names a class, else the major label. Tier 1: `harmonised_class` of `cell_types_top4_with_cl.tsv` (GSE263468's "Vascular" is "brain vascular cell" there, so its fine labels decide: Pericytes `mural`, Endothelial `endothelial`, VLMC `fibroblast`). Empty for GSE287652 (numbers only) and for GSE284141 cells outside the authors' object |
| `cus_class` | `cus_cell_type` |
| `cus_mmc_broad` | the deepest SEA-AD level that names a class: the subclass, except that the supertype decides inside the subclasses that lump classes (VLMC: `Pericyte_*` and `SMC*` → `mural`, `VLMC_*` → `fibroblast`; Microglia-PVM: `Lymphocyte` → `lymphoid` (7,722 cells), `Monocyte` → `other_myeloid` (619), `Micro-PVM_*` → `microglia`) |
| `fab_class` | `fab_fine` (agrees with the class of `fab_coarse` in every cell) |
| `cla_class` | `cla_major` |
| `az_class` | the deepest of `level_1` … `level_8` whose label names a class or is outside the vocabulary; `outside_vocabulary` if none does. Level 3 "Oligodendrocyte" holds OPCs, which are split off at level 4 ("Oligodendrocyte progenitor cell"), so a cell that stops at level 3 "Oligodendrocyte" is `oligodendrocyte`. "Microglia" exists only at level 5 under "Tissue resident macrophage"; a cell that stops at "Macrophage" or "Tissue resident macrophage" is `other_myeloid` (literal reading, ambiguous). `vocab_to_class.tsv` rows with column `level path -> az_class` give the class of every one of the 3,302 distinct paths |

Judgements a reader may want to revisit:

- **Generic neurons** have no class among the twelve: Azimuth "Miscellaneous neuron" / "Splatter neuron"
  (about 19,000 cells) and paths that stop at "Neuron" or "Neuron of brain" (about 6,000), the custom team's
  "Neuron, unresolved (study-specific)" (11,680), fable5.1's "Neuron FOXP2+/PDE10A+ (GSE303823-specific)" and
  "Neuron (unresolved)" (4,887) and GSE138852's authors' "neuron" (656) are all `outside_vocabulary`.
- **Azimuth other-organ labels** (eye, retina, kidney, blood, epithelia ...) are `outside_vocabulary` even
  under a parent that names a class (for example "Aerocyte" under "Capillary EC", "Hofbauer cell" under
  "Tissue resident macrophage"). Azimuth has no ependymal label. In all, 50,637 of 813,010 Azimuth cells (6.2%)
  are `outside_vocabulary`, mostly "Miscellaneous neuron" and the eye labels.
- **Microglia with perivascular macrophages.** The custom team's "Microglia-PVM" and the SEA-AD
  `Micro-PVM_*` supertypes are `microglia`; fable5.1's "Microglia (PVM-like, CD163+/F13A1+)" (4,826) is
  `microglia` because the team named it microglia. fable5.1's "Perivascular macrophage", clawbio's "PVM" and
  GSE327289's authors' "PVM" are `other_myeloid`.
- **VLMC** is `fibroblast` (the team's evaluation README asks the same question).
- The custom team's "Ependymal-like" (1,169) is `ependymal`, by its name; its own note says MapMyCells put it
  nearest to astrocytes.

## Sources, and their state

- **custom** (`skills_custom/TIER1n2`): complete since 12 Nov 22:12 (its log). 831,505 of 891,195 cells.
- **fable5.1** (`fable5.1_skill/TIER1_TIER2`): complete since 12 Nov 22:15. 795,981 cells, doublets removed.
- **clawbio** (`clawbio_skill/TIER1_TIER2`): the seven-study final object `data/final/TIER1_TIER2_annotated.h5ad`
  **did not exist** at 11:55 UTC (job 63966502 still running, 63966503 that writes it still pending). We used
  `data/ATLAS/08_combined_counts.h5ad` (747,746 cells, written 13 Nov 00:21 by job 63961048), which carries
  `major_celltype` and `fine_celltype` as finalised per dataset at its step 07 (log entries of 01:12 UTC). Its
  step 09, which writes the final object, reads `major_celltype` for evaluation and adds an atlas clustering and
  embedding; it does not reassign `major_celltype` or `fine_celltype` (checked in `scripts/09_atlas_eval_final.py`).
  So `cla_in_final` means "in the clawbio combined object", and the labels are the ones the final object will
  carry. It holds only AD and control donors of GSE303823 and GSE327289.
- **Azimuth** (ours): complete, all 813,010 nuclei of the four Tier 1 studies.
- **Authors**: the custom team's held-out sidecars for all seven studies; `cell_types_top4.tsv` and
  `cell_types_top4_with_cl.tsv` from branch `cell-type-ontology-mapping` (copies in `scripts/ref/`).

## What every user of these labels must state

- The teams' labels (`cus_cell_*`, `fab_*`, `cla_*`) were made by pipelines that could see the sort column,
  and they are curated per cluster (smoothed). The per-cell MapMyCells labels (`cus_mmc_*`) and our Azimuth
  labels (`az_*`) use no metadata, so the sort cannot have influenced them. The `cus_mmc_*` labels exist only
  for cells that passed the custom team's QC.
- GSE263468's matrix has gene-specific gaps (SNAP25, PLP1, AQP4 and others), and its Drop-seq libraries are
  shallow (median 1,643 genes overall; Azimuth confidence much lower for Drop-seq).
- Teams' QC removed 7–54% of a study's cells; use the `*_in_final` flags for the second denominator.
- `pathology_group` for GSE138852, GSE284141 and GSE303823 is assumed from clinical diagnosis
  (`pathology_basis`).
- GSE138852: donors are libraries of two pooled donors; no donor-level interval is possible.

## Files

| File | What |
|---|---|
| `cells.tsv.gz` | the table |
| `vocab_to_class.tsv` | every label value, its count and broad class, and the basis |
| `match_counts.tsv`, `unmatched_examples.tsv` | the join, per source and study (the second is empty: nothing failed to join) |
| `dropped_cells_profile.tsv` | counts, genes and mitochondrial fraction of cells absent from each team object, against those present; clawbio rows also by diagnosis |
| `fraction_crosscheck.tsv` | our `fraction` against each team's sort field: consistent in every cell of every team object |
| `pathology_crosscheck.tsv` | our `pathology_group` against the custom team's `ad_path_stage` |
| `author_crosscheck_ingest.tsv`, `author_crosscheck_fable.tsv` | the two authors' label cross-checks |
| `gse284141_cluster_names.tsv` | cluster number → name, with the counts that match |
| `counts/<GSE>_counts.tsv.gz`, `counts/<GSE>_counts.json` | the per-study count columns and their checks |
| `build_summary.json` | the build's checks, class counts per column and its log |
| `actions_reasons_log.txt` | every step, command and job |
| `build1/`, `build2/`, `build3/` | the builds as written by each job: version 1, a failed-check version 2 (not installed), version 2 (installed) |
| `READY` | written last, with the time; rewritten whenever the table changes |
