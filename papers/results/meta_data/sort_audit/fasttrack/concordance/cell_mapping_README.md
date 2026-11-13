# `cell_mapping.tsv.gz`: what each source called every deposited cell

Written by `f4_cell_mapping.py` (agent F4, fast track) from `/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/harvest/cells.tsv.gz` and /nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/mmc_gse263468/labels.tsv.gz. 891,195 rows, one per cell of the seven deposits. Tab-separated, gzip, header row; read with `pd.read_csv(path, sep='\t', dtype=str, keep_default_na=False)`. Every other F4 table (trajectories, cell accounting, transitions, Jaccard, kappa, ARI, AMI) is computed from this file and nothing else.

**Broad classes**: A13's definitive tables (`decisions/label_to_class/{panhuman_azimuth,seaad_mtg,team_labels}/label_to_class.tsv`, `decisions/author_labels/author_labels.tsv`), read by contract C8: the deepest label that maps to one of the twelve classes wins, and a label mapped outside the vocabulary is not a veto (the reader moves up to its parent). Azimuth is read along its label path, MapMyCells (custom team and F2) through the supertype, custom curated through `cell_state`, then `cell_type`, then `cell_class`, fable5.1 through `cell_type_fine`, `cell_type`, `cell_type_coarse`. clawbio keeps F1's class (no A13 table). The authors keep F1's class (A13 found no class that differs; checked again here, see `a13.authors` under Provenance). `<source>_state_f1` gives each cell's state under F1's provisional classes (a class, or the reason in brackets).

## Whose labels

- **Authors**: the deposit's labels (`authors_label` fine, `authors_label_major` where the deposit has a second level), broad class from F1 (`harmonised_class` of the ontology mapping for Tier 1).
- **Ours, made without metadata**: Pan-human Azimuth (`azimuth_*`) for the four Tier 1 studies (GSE263468, GSE243292, GSE303823, GSE284141), every nucleus; F2's MapMyCells on the SEA-AD taxonomy (`f2_mmc_*`) for GSE263468, included.
- **For the three Tier 2 studies (GSE327289, GSE138852, GSE287652) we have no labels of our own**: their mapping is against the teams' labels only.
- **Teams'**, made by pipelines that could see the sort column and the study: custom team's per-cell MapMyCells (`custom_mmc_*`, per cell, no metadata used by the classifier itself), custom curated (`custom_curated_*`, per cluster), fable5.1 curated (`fable_*`), clawbio curated (`clawbio_*`).
- GSE287652's deposit gives the authors' Seurat cluster numbers only (`authors_label` is the number, no class), so every relation there is `not_comparable`.
- **Primary comparison: the authors against each team, separately.** Our labels are secondary; their main use is the cells no team labels (chiefly cells a team's QC dropped), so that every cell of a paper still gets a mapping.
- `mapped_source`, `mapped_label`, `mapped_class`, `mapped_relation`, `mapped_reason`: the best available label for the cell and **which source supplied it**: the first source in the order custom_curated, fable, clawbio, custom_mmc, f2_mmc, azimuth that gives the cell a class (fixed before any result was seen). `teams_agree`: whether the teams' labellings that gave the cell a class agree on it (`all_agree`, `disagree`, `one_team`, `no_team`; custom curated and custom MapMyCells count as two); `teams_n_labelled` how many did.
- F2's broad class is F1's rule (subclass, the supertype deciding where it names another class), the same rule as the custom team's MapMyCells column; see `f2_class_rule` under Provenance for the number of cells the alternative (subclass only) rule would move.

## Columns

| Column | Meaning |
|---|---|
| `cell_key`, `study`, `library`, `donor`, `region_group`, `chemistry`, `chemistry_family`, `fraction` | From F1's table. `donor` is the library where a library pools donors (GSE138852) |
| `authors_label`, `authors_label_major` | The authors' labels as deposited |
| `authors_class` | Broad class (one of twelve), empty when there is none |
| `authors_reason` | Empty when there is a class; otherwise `dropped_by_qc` (cell in the deposit but not in the authors' own object: GSE284141), `outside_vocabulary` (doublet, unknown, generic 'neuron'), `no_class` (a label that names no single class: cluster numbers, 'Vascular'), `no_label` |
| `authors_level` | `class` or `subtype` (rule below) |
| `<source>_label` | The source's finest label: Azimuth `final_level_labels`; MapMyCells supertype; custom `cell_type`; fable5.1 `cell_type_fine`; clawbio `fine_celltype` |
| `<source>_label_coarse` | The next level up: MapMyCells subclass; custom `cell_class`; fable5.1 `cell_type`; clawbio `major_celltype`; empty for Azimuth (its full path is `azimuth_path`) |
| `<source>_class` | Broad class, empty when the source gives none (then `<source>_reason` says why) |
| `<source>_level` | `class` or `subtype` |
| `<source>_relation` | `same`, `finer`, `coarser`, `different`, `not_comparable`, `missing` (below) |
| `<source>_reason` | For `missing`: `dropped_by_qc` (the source had the cell and its QC or doublet step removed it), `not_in_object` (the source never had it: Azimuth not run on Tier 2, F2 not run outside GSE263468, clawbio did not load the donor), `outside_vocabulary` (a QC label, doublet, unassigned or another organ's cell type), `unplaced` (Azimuth: `Unassigned` or a label path that is not one chain), `no_class`, `no_label`. For `not_comparable`: `authors_<their reason>`, or `both_subtypes_of_<class>_no_crosswalk`. For `same`: `both_class_level` when the names differ |
| `<source>_score` | Azimuth `final_level_confidence`; MapMyCells supertype bootstrap probability |
| `azimuth_class_if_placed`, `azimuth_path` | Azimuth's class before the `unplaced` rule; its full label path |

## How the relation is decided

Without an ontology crosswalk between vocabularies, the relation is judged from the broad class and the resolution of each label. In order:

1. The source has no class for the cell: `missing`, with the reason.
2. The authors have no class for the cell: `not_comparable`, reason `authors_<reason>`.
3. Different broad classes: `different`.
4. Same class and the same name after normalisation (case, punctuation, a plural s): `same`.
5. Same class, both labels at class level: `same` (reason `both_class_level`).
6. Same class, authors at class level, source a subtype: `finer`; the reverse: `coarser`.
7. Same class, both subtypes with different names: `not_comparable`, reason `both_subtypes_of_<class>_no_crosswalk` (whether, say, 'Ex1:[CUX2-SERPINE2-LAMP5]' is 'L2/3 IT' cannot be decided from the names; the trajectory tables show how the two subdivide each other).

A label is at **class level** when its normalised name is a name of its broad class (for example 'Ast', 'Astrocytes', 'OPC', 'Endothelial cell'), when it is an '..._unresolved' label, or when it is its source's only label for that class (in that study, for the authors). Otherwise it is a **subtype**. The last rule treats a label such as GSE284141's 'T cells', the authors' only lymphoid label, as class level, so a source's 'NK cell' would be called `finer` there although it is a sibling. `finer` and `coarser` are statements about resolution within a broad class, not about ontology.

Azimuth cells marked unplaced are `missing` (reason `unplaced`) whatever class their last label implies: rule fixed in advance (spec 6.4, rule 1). 126,881 such cells carried a class; `azimuth_class_if_placed` keeps it for a sensitivity analysis.

## Counts: relation to the authors' label, per study and source

| Study | Source | Cells | same | finer | coarser | different | not_comparable | missing |
|---|---|---|---|---|---|---|---|---|
| GSE138852 | custom_curated | 13,214 | 10,477 | 0 | 0 | 173 | 1,117 | 1,447 |
| GSE138852 | custom_mmc | 13,214 | 0 | 10,199 | 0 | 540 | 1,528 | 947 |
| GSE138852 | fable | 13,214 | 10,417 | 77 | 0 | 127 | 1,598 | 995 |
| GSE138852 | clawbio | 13,214 | 343 | 10,466 | 0 | 184 | 1,854 | 367 |
| GSE138852 | azimuth | 13,214 | 0 | 0 | 0 | 0 | 0 | 13,214 |
| GSE138852 | f2_mmc | 13,214 | 0 | 0 | 0 | 0 | 0 | 13,214 |
| GSE138852 | mapped | 13,214 | 10,930 | 41 | 0 | 198 | 1,911 | 134 |
| GSE243292 | custom_curated | 122,606 | 67,868 | 48,383 | 0 | 1,717 | 0 | 4,638 |
| GSE243292 | custom_mmc | 122,606 | 0 | 113,024 | 0 | 8,669 | 0 | 913 |
| GSE243292 | fable | 122,606 | 61,760 | 43,537 | 0 | 1,254 | 0 | 16,055 |
| GSE243292 | clawbio | 122,606 | 9,028 | 103,630 | 0 | 1,151 | 0 | 8,797 |
| GSE243292 | azimuth | 122,606 | 37,332 | 58,399 | 0 | 2,888 | 0 | 23,987 |
| GSE243292 | f2_mmc | 122,606 | 0 | 0 | 0 | 0 | 0 | 122,606 |
| GSE243292 | mapped | 122,606 | 68,501 | 50,766 | 0 | 3,281 | 0 | 58 |
| GSE263468 | custom_curated | 424,528 | 5,766 | 0 | 55,026 | 845 | 322,905 | 39,986 |
| GSE263468 | custom_mmc | 424,528 | 19 | 5,466 | 0 | 12,189 | 376,675 | 30,179 |
| GSE263468 | fable | 424,528 | 5,668 | 7 | 52,833 | 1,166 | 317,197 | 47,657 |
| GSE263468 | clawbio | 424,528 | 15 | 5,734 | 42,204 | 968 | 342,384 | 33,223 |
| GSE263468 | azimuth | 424,528 | 842 | 22 | 15,697 | 1,315 | 323,581 | 83,071 |
| GSE263468 | f2_mmc | 424,528 | 20 | 5,550 | 0 | 13,879 | 405,079 | 0 |
| GSE263468 | mapped | 424,528 | 5,816 | 13 | 56,463 | 2,137 | 360,099 | 0 |
| GSE284141 | custom_curated | 178,406 | 3,479 | 0 | 45,081 | 2,631 | 91,066 | 36,149 |
| GSE284141 | custom_mmc | 178,406 | 1,934 | 1,821 | 0 | 6,586 | 141,940 | 26,125 |
| GSE284141 | fable | 178,406 | 4,103 | 0 | 45,701 | 5,438 | 84,302 | 38,862 |
| GSE284141 | clawbio | 178,406 | 694 | 3,519 | 4,201 | 4,652 | 126,759 | 38,581 |
| GSE284141 | azimuth | 178,406 | 1,793 | 1,263 | 22,201 | 2,771 | 93,245 | 57,133 |
| GSE284141 | f2_mmc | 178,406 | 0 | 0 | 0 | 0 | 0 | 178,406 |
| GSE284141 | mapped | 178,406 | 4,640 | 183 | 50,646 | 7,115 | 108,345 | 7,477 |
| GSE287652 | custom_curated | 27,706 | 0 | 0 | 0 | 0 | 22,403 | 5,303 |
| GSE287652 | custom_mmc | 27,706 | 0 | 0 | 0 | 0 | 27,027 | 679 |
| GSE287652 | fable | 27,706 | 0 | 0 | 0 | 0 | 21,806 | 5,900 |
| GSE287652 | clawbio | 27,706 | 0 | 0 | 0 | 0 | 18,637 | 9,069 |
| GSE287652 | azimuth | 27,706 | 0 | 0 | 0 | 0 | 0 | 27,706 |
| GSE287652 | f2_mmc | 27,706 | 0 | 0 | 0 | 0 | 0 | 27,706 |
| GSE287652 | mapped | 27,706 | 0 | 0 | 0 | 0 | 27,312 | 394 |
| GSE303823 | custom_curated | 87,470 | 47,764 | 24,406 | 0 | 1,467 | 0 | 13,833 |
| GSE303823 | custom_mmc | 87,470 | 0 | 76,716 | 0 | 10,214 | 0 | 540 |
| GSE303823 | fable | 87,470 | 44,617 | 25,507 | 0 | 7,117 | 0 | 10,229 |
| GSE303823 | clawbio | 87,470 | 681 | 52,925 | 0 | 562 | 0 | 33,302 |
| GSE303823 | azimuth | 87,470 | 29,774 | 41,942 | 0 | 1,421 | 0 | 14,333 |
| GSE303823 | f2_mmc | 87,470 | 0 | 0 | 0 | 0 | 0 | 87,470 |
| GSE303823 | mapped | 87,470 | 49,156 | 27,704 | 0 | 10,577 | 0 | 33 |
| GSE327289 | custom_curated | 37,265 | 8,293 | 0 | 16,406 | 8,043 | 3,177 | 1,346 |
| GSE327289 | custom_mmc | 37,265 | 3,667 | 5,738 | 6,998 | 1,523 | 19,032 | 307 |
| GSE327289 | fable | 37,265 | 9,831 | 0 | 15,878 | 4,834 | 2,706 | 4,016 |
| GSE327289 | clawbio | 37,265 | 40 | 3,281 | 59 | 388 | 13,387 | 20,110 |
| GSE327289 | azimuth | 37,265 | 0 | 0 | 0 | 0 | 0 | 37,265 |
| GSE327289 | f2_mmc | 37,265 | 0 | 0 | 0 | 0 | 0 | 37,265 |
| GSE327289 | mapped | 37,265 | 8,374 | 2 | 17,314 | 8,205 | 3,289 | 81 |

## Best available label: which source supplied it, and whether the teams agree

| Study | Cells | Label supplied by | Teams on the broad class |
|---|---|---|---|
| GSE138852 | 13,214 | custom_curated 11,767; fable 1,095; clawbio 163; none 134; custom_mmc 55 | all_agree 11,656; disagree 1,328; no_team 134; one_team 96 |
| GSE243292 | 122,606 | custom_curated 117,968; custom_mmc 2,057; fable 1,196; clawbio 1,027; azimuth 300; none 58 | all_agree 113,211; disagree 6,791; one_team 2,246; no_team 358 |
| GSE263468 | 424,528 | custom_curated 384,542; fable 20,008; f2_mmc 16,769; clawbio 2,762; custom_mmc 447 | all_agree 383,399; no_team 16,769; disagree 12,258; one_team 12,102 |
| GSE284141 | 178,406 | custom_curated 142,257; fable 17,607; none 7,477; azimuth 5,397; custom_mmc 3,404; clawbio 2,264 | all_agree 143,489; disagree 13,908; no_team 12,874; one_team 8,135 |
| GSE287652 | 27,706 | custom_curated 22,403; fable 2,542; custom_mmc 2,132; none 394; clawbio 235 | all_agree 21,561; disagree 3,527; one_team 2,224; no_team 394 |
| GSE303823 | 87,470 | custom_curated 73,637; fable 8,458; custom_mmc 5,094; azimuth 150; clawbio 98; none 33 | all_agree 76,508; disagree 5,495; one_team 5,284; no_team 183 |
| GSE327289 | 37,265 | custom_curated 35,919; fable 1,095; clawbio 100; none 81; custom_mmc 70 | all_agree 26,385; disagree 10,539; one_team 260; no_team 81 |

## Reasons for `missing` and `not_comparable`

| Study | Source | Reasons |
|---|---|---|
| GSE138852 | custom_curated | authors_outside_vocabulary 1,117; dropped_by_qc 947; outside_vocabulary 500 |
| GSE138852 | custom_mmc | authors_outside_vocabulary 1,528; dropped_by_qc 947 |
| GSE138852 | fable | authors_outside_vocabulary 1,598; dropped_by_qc 797; outside_vocabulary 198 |
| GSE138852 | clawbio | authors_outside_vocabulary 1,854; dropped_by_qc 367 |
| GSE138852 | azimuth | not_in_object 13,214 |
| GSE138852 | f2_mmc | not_in_object 13,214 |
| GSE138852 | mapped | authors_outside_vocabulary 1,911; no_source_gives_a_class 134 |
| GSE243292 | custom_curated | outside_vocabulary 3,725; dropped_by_qc 913 |
| GSE243292 | custom_mmc | dropped_by_qc 913 |
| GSE243292 | fable | dropped_by_qc 14,253; outside_vocabulary 1,802 |
| GSE243292 | clawbio | dropped_by_qc 8,797 |
| GSE243292 | azimuth | unplaced 20,210; outside_vocabulary 3,777 |
| GSE243292 | f2_mmc | not_in_object 122,606 |
| GSE243292 | mapped | no_source_gives_a_class 58 |
| GSE263468 | custom_curated | both_subtypes_of_excitatory_neuron_no_crosswalk 250,325; both_subtypes_of_inhibitory_neuron_no_crosswalk 72,580; dropped_by_qc 30,179; outside_vocabulary 9,807 |
| GSE263468 | custom_mmc | both_subtypes_of_excitatory_neuron_no_crosswalk 249,742; both_subtypes_of_inhibitory_neuron_no_crosswalk 72,588; both_subtypes_of_oligodendrocyte_no_crosswalk 35,634; dropped_by_qc 30,179; both_subtypes_of_astrocyte_no_crosswalk 14,176; both_subtypes_of_microglia_no_crosswalk 4,535 |
| GSE263468 | fable | both_subtypes_of_excitatory_neuron_no_crosswalk 245,902; both_subtypes_of_inhibitory_neuron_no_crosswalk 70,500; dropped_by_qc 38,129; outside_vocabulary 9,528; both_subtypes_of_microglia_no_crosswalk 795 |
| GSE263468 | clawbio | both_subtypes_of_excitatory_neuron_no_crosswalk 224,583; both_subtypes_of_inhibitory_neuron_no_crosswalk 64,633; both_subtypes_of_oligodendrocyte_no_crosswalk 35,468; dropped_by_qc 33,223; both_subtypes_of_astrocyte_no_crosswalk 13,397; both_subtypes_of_microglia_no_crosswalk 4,303 |
| GSE263468 | azimuth | both_subtypes_of_excitatory_neuron_no_crosswalk 242,417; both_subtypes_of_inhibitory_neuron_no_crosswalk 70,827; unplaced 58,242; outside_vocabulary 24,829; both_subtypes_of_astrocyte_no_crosswalk 10,337 |
| GSE263468 | f2_mmc | both_subtypes_of_excitatory_neuron_no_crosswalk 271,251; both_subtypes_of_inhibitory_neuron_no_crosswalk 78,546; both_subtypes_of_oligodendrocyte_no_crosswalk 36,161; both_subtypes_of_astrocyte_no_crosswalk 14,317; both_subtypes_of_microglia_no_crosswalk 4,804 |
| GSE263468 | mapped | both_subtypes_of_excitatory_neuron_no_crosswalk 280,624; both_subtypes_of_inhibitory_neuron_no_crosswalk 78,993; both_subtypes_of_oligodendrocyte_no_crosswalk 381; both_subtypes_of_microglia_no_crosswalk 55; both_subtypes_of_astrocyte_no_crosswalk 46 |
| GSE284141 | custom_curated | authors_dropped_by_qc 69,298; dropped_by_qc 26,125; both_subtypes_of_excitatory_neuron_no_crosswalk 12,332; outside_vocabulary 10,024; both_subtypes_of_inhibitory_neuron_no_crosswalk 9,001; both_subtypes_of_mural_no_crosswalk 435 |
| GSE284141 | custom_mmc | authors_dropped_by_qc 76,599; dropped_by_qc 26,125; both_subtypes_of_oligodendrocyte_no_crosswalk 22,989; both_subtypes_of_excitatory_neuron_no_crosswalk 12,487; both_subtypes_of_inhibitory_neuron_no_crosswalk 9,068; both_subtypes_of_astrocyte_no_crosswalk 8,950; both_subtypes_of_microglia_no_crosswalk 5,832; both_subtypes_of_oligodendrocyte_precursor_no_crosswalk 4,647; both_subtypes_of_mural_no_crosswalk 1,368 |
| GSE284141 | fable | authors_dropped_by_qc 62,259; dropped_by_qc 31,163; both_subtypes_of_excitatory_neuron_no_crosswalk 11,333; both_subtypes_of_inhibitory_neuron_no_crosswalk 8,594; outside_vocabulary 7,699; both_subtypes_of_microglia_no_crosswalk 1,397; both_subtypes_of_mural_no_crosswalk 719 |
| GSE284141 | clawbio | authors_dropped_by_qc 61,893; dropped_by_qc 38,581; both_subtypes_of_oligodendrocyte_no_crosswalk 25,561; both_subtypes_of_excitatory_neuron_no_crosswalk 9,595; both_subtypes_of_astrocyte_no_crosswalk 8,905; both_subtypes_of_inhibitory_neuron_no_crosswalk 8,014; both_subtypes_of_oligodendrocyte_precursor_no_crosswalk 5,857; both_subtypes_of_microglia_no_crosswalk 5,713; both_subtypes_of_mural_no_crosswalk 1,221 |
| GSE284141 | azimuth | authors_dropped_by_qc 63,335; unplaced 39,659; outside_vocabulary 17,474; both_subtypes_of_excitatory_neuron_no_crosswalk 12,840; both_subtypes_of_inhibitory_neuron_no_crosswalk 8,690; both_subtypes_of_astrocyte_no_crosswalk 7,863; both_subtypes_of_mural_no_crosswalk 517 |
| GSE284141 | f2_mmc | not_in_object 178,406 |
| GSE284141 | mapped | authors_dropped_by_qc 83,759; both_subtypes_of_excitatory_neuron_no_crosswalk 14,384; both_subtypes_of_inhibitory_neuron_no_crosswalk 9,291; no_source_gives_a_class 7,477; both_subtypes_of_mural_no_crosswalk 806; both_subtypes_of_astrocyte_no_crosswalk 69; both_subtypes_of_oligodendrocyte_no_crosswalk 21; both_subtypes_of_microglia_no_crosswalk 11; both_subtypes_of_oligodendrocyte_precursor_no_crosswalk 4 |
| GSE287652 | custom_curated | authors_no_class 22,403; outside_vocabulary 4,624; dropped_by_qc 679 |
| GSE287652 | custom_mmc | authors_no_class 27,027; dropped_by_qc 679 |
| GSE287652 | fable | authors_no_class 21,806; dropped_by_qc 3,769; outside_vocabulary 2,131 |
| GSE287652 | clawbio | authors_no_class 18,637; dropped_by_qc 9,069 |
| GSE287652 | azimuth | not_in_object 27,706 |
| GSE287652 | f2_mmc | not_in_object 27,706 |
| GSE287652 | mapped | authors_no_class 27,312; no_source_gives_a_class 394 |
| GSE303823 | custom_curated | outside_vocabulary 13,293; dropped_by_qc 540 |
| GSE303823 | custom_mmc | dropped_by_qc 540 |
| GSE303823 | fable | outside_vocabulary 5,146; dropped_by_qc 5,083 |
| GSE303823 | clawbio | not_in_object 31,843; dropped_by_qc 1,459 |
| GSE303823 | azimuth | unplaced 8,770; outside_vocabulary 5,563 |
| GSE303823 | f2_mmc | not_in_object 87,470 |
| GSE303823 | mapped | no_source_gives_a_class 33 |
| GSE327289 | custom_curated | authors_outside_vocabulary 2,391; outside_vocabulary 1,039; both_subtypes_of_mural_no_crosswalk 786; dropped_by_qc 307 |
| GSE327289 | custom_mmc | both_subtypes_of_endothelial_no_crosswalk 10,566; both_subtypes_of_mural_no_crosswalk 6,065; authors_outside_vocabulary 2,401; dropped_by_qc 307 |
| GSE327289 | fable | dropped_by_qc 2,020; outside_vocabulary 1,996; both_subtypes_of_mural_no_crosswalk 1,453; authors_outside_vocabulary 1,253 |
| GSE327289 | clawbio | not_in_object 19,653; both_subtypes_of_endothelial_no_crosswalk 6,719; both_subtypes_of_lymphoid_no_crosswalk 3,292; both_subtypes_of_mural_no_crosswalk 1,912; authors_outside_vocabulary 1,464; dropped_by_qc 457 |
| GSE327289 | azimuth | not_in_object 37,265 |
| GSE327289 | f2_mmc | not_in_object 37,265 |
| GSE327289 | mapped | authors_outside_vocabulary 2,472; both_subtypes_of_mural_no_crosswalk 787; no_source_gives_a_class 81; both_subtypes_of_lymphoid_no_crosswalk 28; both_subtypes_of_endothelial_no_crosswalk 2 |

## The authors' side

| Study | Cells | Authors' status |
|---|---|---|
| GSE138852 | 13,214 | has a class 11,228; outside_vocabulary 1,986 |
| GSE243292 | 122,606 | has a class 122,606 |
| GSE263468 | 424,528 | has a class 424,528 |
| GSE284141 | 178,406 | has a class 89,649; dropped_by_qc 88,757 |
| GSE287652 | 27,706 | no_class 27,706 |
| GSE303823 | 87,470 | has a class 87,470 |
| GSE327289 | 37,265 | has a class 34,750; outside_vocabulary 2,515 |

## Provenance

```json
{
  "cells": "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/harvest/cells.tsv.gz",
  "n_cells": 891195,
  "f2": {
    "labels": "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/mmc_gse263468/labels.tsv.gz",
    "matched": 424528,
    "unmatched_f2_rows": 0
  },
  "f2_class_rule": {
    "rule": "F1's (as in harvest cus_mmc_broad: subclass, with the supertype deciding where it names another class)",
    "f2_pairs_not_seen_in_custom_kept_f2_class": 0,
    "cells_where_f1_rule_differs_from_f2_mmc_broad": 0,
    "cells_whose_class_changes_under_f2_subclass_only_rule": 702,
    "by_supertype": {
      "SMC-SEAAD": 397,
      "Pericyte_1": 106,
      "Monocyte": 74,
      "Pericyte_2-SEAAD": 70,
      "Lymphocyte": 55
    }
  },
  "classes": "a13",
  "a13": {
    "tables": {
      "label_to_class/panhuman_azimuth/label_to_class.tsv": "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/concordance/code/decisions/label_to_class/panhuman_azimuth/label_to_class.tsv",
      "label_to_class/seaad_mtg/label_to_class.tsv": "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/concordance/code/decisions/label_to_class/seaad_mtg/label_to_class.tsv",
      "label_to_class/team_labels/label_to_class.tsv": "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/concordance/code/decisions/label_to_class/team_labels/label_to_class.tsv",
      "author_labels/author_labels.tsv": "/nemo/project/proj-datachallenge/2026/proj6-gamill-boot/results/sort_audit/fasttrack/concordance/code/decisions/author_labels/author_labels.tsv"
    },
    "az_class": {
      "table": "azimuth",
      "levels": [
        "_az_l7",
        "_az_l6",
        "_az_l5",
        "_az_l4",
        "_az_l3",
        "_az_l2",
        "_az_l1"
      ],
      "cells_with_a_value_not_in_the_table": 0,
      "distinct_combinations_with_unknown": 0,
      "cells_class_differs_from_f1": 3964
    },
    "cus_mmc_broad": {
      "table": "seaad",
      "levels": [
        "cus_mmc_supertype",
        "cus_mmc_subclass",
        "cus_mmc_class"
      ],
      "cells_with_a_value_not_in_the_table": 0,
      "distinct_combinations_with_unknown": 0,
      "cells_class_differs_from_f1": 6702
    },
    "cus_class": {
      "table": "custom",
      "levels": [
        "cus_cell_state",
        "cus_cell_type",
        "cus_cell_class"
      ],
      "cells_with_a_value_not_in_the_table": 0,
      "distinct_combinations_with_unknown": 0,
      "cells_class_differs_from_f1": 154
    },
    "fab_class": {
      "table": "fable",
      "levels": [
        "fab_fine",
        "fab_type",
        "fab_coarse"
      ],
      "cells_with_a_value_not_in_the_table": 0,
      "distinct_combinations_with_unknown": 0,
      "cells_class_differs_from_f1": 0
    },
    "mmc_broad_f1rule": {
      "table": "seaad",
      "levels": [
        "mmc_supertype",
        "mmc_subclass",
        "mmc_class"
      ],
      "cells_with_a_value_not_in_the_table": 0,
      "distinct_combinations_with_unknown": 0,
      "cells_class_differs_from_f1": 212
    },
    "authors": {
      "kept": "F1's author_class",
      "cells_where_A13_C8_class_differs": 0
    }
  },
  "sources": {
    "custom_curated": {
      "kind": "team",
      "class_column": "cus_class",
      "label": "cus_cell_type",
      "label_coarse": "cus_cell_class",
      "presence": "cus_in_final",
      "n_with_class": 788493
    },
    "custom_mmc": {
      "kind": "team",
      "class_column": "cus_mmc_broad",
      "label": "cus_mmc_supertype",
      "label_coarse": "cus_mmc_subclass",
      "presence": "cus_in_final",
      "n_with_class": 831505
    },
    "fable": {
      "kind": "team",
      "class_column": "fab_class",
      "label": "fab_fine",
      "label_coarse": "fab_type",
      "presence": "fab_in_final",
      "n_with_class": 767481
    },
    "clawbio": {
      "kind": "team",
      "class_column": "cla_class",
      "label": "cla_fine",
      "label_coarse": "cla_major",
      "presence": "cla_in_final",
      "n_with_class": 747746
    },
    "azimuth": {
      "kind": "ours",
      "class_column": "az_class",
      "label": "az_final",
      "label_coarse": null,
      "presence": "azimuth",
      "n_with_class": 634486
    },
    "f2_mmc": {
      "kind": "ours",
      "class_column": "mmc_broad_f1rule",
      "label": "mmc_supertype",
      "label_coarse": "mmc_subclass",
      "presence": "f2",
      "n_with_class": 424528
    }
  },
  "analysis_state_changed_vs_f1": {
    "custom_curated": 154,
    "custom_mmc": 6702,
    "fable": 0,
    "azimuth": 3920,
    "f2_mmc": 212
  },
  "azimuth_unplaced_with_class": 126881,
  "mapped_order": [
    "custom_curated",
    "fable",
    "clawbio",
    "custom_mmc",
    "f2_mmc",
    "azimuth"
  ],
  "seconds": 38.0
}
```
