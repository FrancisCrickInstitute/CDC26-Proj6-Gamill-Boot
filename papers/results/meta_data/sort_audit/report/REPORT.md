# The sort audit, fast track: integrated report

For Mrinal Joshi (Crick Data Challenge 2026, Project 6). Written by the report agent from the result tables of the fast-track analyses, 2026-11-13. Every analysis has now reported; no section is pending.

**State of this version**

| Analysis | Folder (local copy; NEMO `results/sort_audit/fasttrack/<same>/`) | State in this version | Used in |
|---|---|---|---|
| F1 harvest of every existing label | `fasttrack/harvest/` | Done | 2 |
| F2 per-cell MapMyCells for GSE263468 | `fasttrack/mmc_gse263468/` | Done | 2, 3, 4, 5 |
| F4 cell-by-cell mapping, Jaccard, kappa, ARI, AMI | `fasttrack/concordance/` | Done, on A13's class tables (run `real_r2_a13`) | 3 |
| F3 negative sort test | `fasttrack/negative/` | Done, on A13's class tables, with the two status sensitivity analyses (job 63973544) | 1, 4 |
| F5 positive sort test | `fasttrack/positive/` | Done; positive control rechecked on A13's class tables | 5 |
| F6 expression profiles and RBFOX3 | `fasttrack/profiles/` | Done | 5 |
| F7 per-cell marker evidence | `fasttrack/evidence/` | Done | 4, 6 |
| F8 label-free neighbourhood check | `fasttrack/neighbourhood/` | Done (four embeddings, one added post hoc to remove library depth) | 1, 5.7, 6 |
| A13 label-to-class tables | `decisions/label_to_class/`, `decisions/author_labels/`, `decisions/training_data/` | Done (status "proposed", three points decided by Mrinal); used by F3, F4, F5 (control) and F6 | 2.4, 3, 4, 5 |

Every number below names the file it comes from. "Interval" means a 95% interval unless stated otherwise.

## 1. Summary

GSE263468 is the study with both NeuN-sorted and unsorted nuclei from the same donors, so it carries both sort tests. Four headline numbers: **0.995**, **0.7% to 0.8%**, **0.34** (confirmed without labels at 0.29), **5.5-fold**.

**The cell-by-cell mapping** (F4, on A13's class tables). **The teams' labels match the papers.** On the nuclei both sides place in one of twelve broad classes, all three teams' curated labels agree with GSE263468's authors at a pooled Jaccard of **0.995 to 0.996** (custom 0.996 [0.995, 0.997], fable5.1 0.995 [0.994, 0.997], clawbio 0.995 [0.994, 0.996]; 46 donors), and at 0.981 to 0.989 on GSE243292. Across all six studies whose authors name classes the range is 0.844 to 0.999; the lowest values are fable5.1 on GSE303823 (0.844 [0.706, 0.989], which contains striatum) and fable5.1 and clawbio on GSE284141 (0.875 and 0.887). Our blind Pan-human Azimuth agrees nearly as well on the nuclei it places (GSE263468: 0.994 [0.993, 0.996]) but leaves 82,044 of GSE263468's 424,528 nuclei (19%) unplaced or outside the twelve classes, so on all deposited nuclei it reaches 0.799 [0.776, 0.823]. Per-cell MapMyCells labels agree less (GSE263468: 0.941 [0.926, 0.957]; 0.989 on 10x nuclei and 0.849 on Drop-seq). Four places disagree for reasons that are mostly vocabulary or tissue, not labelling error: GSE303823's striatal medium spiny neurons, GSE327289's perivascular macrophages, GSE263468's very small vascular classes, and GSE284141's fibroblasts. A13's class tables changed one of them: read through the SEA-AD supertype, the custom team's per-cell MapMyCells now agrees with the authors on GSE327289's perivascular macrophages (other-myeloid Jaccard 0.42 → 0.990 [0.984, 0.994]).

**The negative sort test** (does GSE263468's NeuN-sorted fraction contain non-neurons?; F3). **The sorted fraction is clean, but not pure.** By each of the three teams' curated labellings, **0.70% to 0.82% of the 259,454 NeuN-sorted nuclei are not neurons** (1,822 to 2,140 nuclei; Korn-Graubard 95% intervals over 46 donors from 0.47% to 1.16%), mostly astrocytes and oligodendrocytes; the authors' own labels say 0.86%. Within donor the sort cut the non-neuronal share to 0.016 to 0.018 of the unsorted share (about 60-fold depletion, upper limit at most 0.024; 41 donors). Marker evidence per nucleus reconciles the labellings: whichever is primary, **0.58% to 0.72% of the sorted nuclei are confirmed non-neuronal single nuclei**, and 0.06% to 0.17% are hybrids. The per-cell MapMyCells labels' extra calls (they find 1.46% to 1.68%) are mostly unconfirmed, and **carry RBFOX3 at nearly the neuronal rate (39% with any count): they are misclassified neurons. The confirmed non-neuronal nuclei are RBFOX3-negative** (4.4% with any count, against 73% of sorted neurons). One donor, D91, is a weak sort (8% to 9% non-neuronal, only about sevenfold depletion). The teams' CellTypist labels fail the tenfold check and are not used. **The marker statuses hold under other settings**: with the 1st/99th or 10th/90th marker quantiles, or with the unsorted studies as reference (which confirms about 15% fewer, as the spec expected), 0.40% to 0.78% of the sorted nuclei are confirmed non-neuronal by every team labelling, and the off-target shares, ratios and tenfold check, which do not use the statuses, are unchanged (4.6).

**The positive sort test** (did the sort capture every kind of neuron evenly?; F5, GSE263468, NeuN-sorted against unsorted nuclei of the same 21 donors, 26 donor-region units, 10x).

- The test works: oligodendrocytes, their precursors, microglia and astrocytes come out 156-, 62-, 55- and 37-fold depleted relative to neurons (A13 class tables), every upper interval limit beyond the tenfold pass line.
- **Chandelier cells were captured at 0.34 of the rate of the median subclass** (t interval 0.26 to 0.44; jackknife 0.25 to 0.46; 599 sorted and 625 unsorted nuclei): verdict *depleted*, beyond the twofold margin. F2's run of the same classifier gives 0.35.
- **The label-free check confirms it (F8): chandelier cells were missed by the sort.** In an embedding of both fractions built without labels, the neighbourhoods chandelier cells dominate were captured at **0.29** of the median neighbourhood in the primary analysis, and at 0.31 to 0.39 in four other analyses, against about 0.9 to 1.1 when the fraction labels are shuffled; the effect is about 0.3 to 0.4, and F8's intervals run too narrow to quote as exact 95% intervals. It does not follow library depth. F8 finds no loss inside any other subclass once library depth is removed: the 257 apparently depleted neighbourhoods in its first embedding were a sequencing-depth artefact. Section 5.7.
- Sncg, Pax6, Vip and Sst interneurons were captured at 0.68 to 0.75: below even capture but within the twofold margin. All nine excitatory subclasses were captured at 0.98 to 1.13.
- Comparing the sorted fraction with three unsorted studies instead of its own unsorted fraction finds chandelier cells too, but also flags four other subclasses whose deviation is a study effect, not a sort effect (1 true, 4 false calls).
- **NeuN transcript (RBFOX3, F6).** It is neuronal: glia sit a median 17- to 20-fold below neurons. **Chandelier cells have by far the lowest RBFOX3 of the 18 neuronal subclasses, about 5.5-fold below the average subclass** (−2.45 log2), the one neuronal subclass in the non-neuronal range, and the sorted chandelier nuclei carry about twice the transcript of unsorted ones (donor-paired log2 +0.89 [0.43, 1.36], higher in 14 of 15 donors), consistent with a gate that keeps the NeuN-higher part of a NeuN-low population. But across all 17 subclasses, RBFOX3 does not significantly predict capture (prespecified Spearman 0.35, one-sided permutation p = 0.083; 0.22 without chandelier cells); Pvalb is low in RBFOX3 but captured at 0.95.
- **Expression profiles (F6)**: every subclass's sorted profile matches its unsorted counterpart at the ceiling; the sort leaves no gene-level mark within the study, and the across-study failures are study differences.

**Now settled.** Whether the chandelier loss is a loss *caused by the sort*: spec 7.11 allows "missed by the sort" only when a check that uses no labels agrees, and F8's does (section 5.7). Two caveats remain: F8's neuron set and the naming of its neighbourhoods still use labels, and its intervals run narrow. Whether the gate excluded these nuclei or they broke during sorting is not shown.

**Not yet settled.** (1) The capture shortfall in high-pathology donors is a direction (chandelier about 0.24 there), not a finding: no difference between pathology groups survives correction. (2) RBFOX3 is transcript, not the NeuN protein the gate saw, so the 5.5-fold figure predicts what the gate saw rather than measuring it. (3) A loss of nuclei that differ from the rest of their subclass only in total RNA content cannot be told apart from library depth in this design (section 6).

## 2. Data and labels

### 2.1 The seven studies

| Study | What was sorted | Deposited nuclei | Donors | Region (as recorded) | Chemistry | Authors' labels in the deposit |
|---|---|---:|---:|---|---|---|
| GSE263468 | **NeuN-positive nuclei** (128 libraries) beside **unsorted** nuclei (115 libraries) from the same donors, through the same sorter | 259,454 sorted; 165,074 unsorted | 46 (41 with unsorted nuclei) | frontal (BA9), parietal (BA7), occipital (BA17) | 10x v2, 10x v3, Drop-seq | 51 subtypes (`author_annotation`) in 7 major types |
| GSE327289 | **Depletion** (NeuN−, OLIG2−), then the authors kept only nuclei they had labelled vascular or immune | 37,265 | 71 | not used here | not used here | 12 types (`CellTypeFinalAll`) in 7 major types |
| GSE243292 | unsorted | 122,606 | 15 | frontal | 10x (version not recorded) | 7 types |
| GSE303823 | unsorted (the tissue includes striatum) | 87,470 | 20 | frontal | 10x v3 | 8 types |
| GSE284141 | unsorted; the deposit is before the authors' QC | 178,406 (89,649 in the authors' object) | 16 | frontal | 10x v3 | 38 cluster numbers, named from the paper |
| GSE138852 | unsorted (DNA-dye singlets) | 13,214 | 6 libraries of 2 pooled donors | entorhinal | 10x v2 | 8 types |
| GSE287652 | unsorted (DNA dye for some samples) | 27,706 | 10 | entorhinal | 10x v3 | 34 cluster numbers, **no names** |

Sources: F1 `harvest/README.md` (counts, fractions, label columns, GSE284141's cluster names); library-level region and chemistry from F1's table as listed in F6 `work/libraries.tsv`; donors from F4 `summary_metrics_*.tsv`; what was sorted from the spec (section 3) and R1. GSE287652's authors give cluster numbers only, so it cannot be compared with its authors at all.

### 2.2 Which labellings exist for which nuclei

| Labelling | Who | Level | Per cell or per cluster | Saw the sort column? | Nuclei covered |
|---|---|---|---|---|---|
| Authors | the papers | their own types | per cluster | yes (they designed the sort) | all, except GSE284141 (half not in their object) and GSE287652 (numbers only) |
| Custom team, curated (`cell_type`) | teammates | 27 types, SEA-AD subclass names | per cluster | **yes** | 831,505 of 891,195 (after its QC) |
| Custom team, MapMyCells | teammates | SEA-AD class, subclass, supertype | **per cell**, classifier used no metadata | pipeline could; classifier did not | same 831,505 |
| fable5.1, curated | teammates | 17 coarse, 46 fine | per cluster | **yes** | 795,981 (after its QC and doublet removal) |
| clawbio, curated | teammates | major and fine | per cluster | **yes** | 747,746 (AD and control donors only in GSE303823 and GSE327289) |
| **Ours:** Pan-human Azimuth | us | 8-level hierarchy | **per cell, no metadata** | no | every nucleus of the four Tier 1 studies (813,010) |
| **Ours:** MapMyCells (F2) | us | SEA-AD class, subclass, supertype | **per cell, no metadata** | no | every nucleus of GSE263468 (424,528) |

The teams' labels are the primary comparison wherever they exist (Mrinal's decision). Ours are secondary, and they are the only ones made without access to metadata. Figure 1 shows the coverage.

![Figure 1](figures/fig1_overview.png)

*Figure 1. Which labellings exist for which nuclei. Rows: the seven studies, with GSE263468 split into its NeuN-sorted and unsorted fractions (coloured bar: the fraction). Columns: the authors, the four team labellings (made by pipelines that could see the sort column), and our two (made without metadata). Number and shade: the share of deposited nuclei the labelling places in one of the twelve broad classes. The rest were removed by that team's quality control, labelled outside the twelve classes (QC labels, doublets, generic "neuron"), or, for Azimuth, left unplaced. Hatched: not run. Source: F4 `source_coverage.tsv` (whole studies) and `cell_accounting_vs_authors.tsv` (GSE263468 by fraction), run on A13's class tables.*

The two GSE263468 rows differ for Azimuth (86% placed in the sorted fraction, 72% in the unsorted): it leaves more glia than neurons unplaced (F4 section 3, item 5).

### 2.3 Nuclei lost to each team's quality control

Nuclei of the deposit that are absent from each team's final object (F1 `match_counts.tsv`; every team nucleus joined to a deposit nucleus, so each shortfall is exactly the nuclei the team removed):

| Study | Deposit | Custom: removed (share) | fable5.1: removed (share) | clawbio: removed (share) |
|---|---:|---:|---:|---:|
| GSE263468 | 424,528 | 30,179 (7.1%) | 38,129 (9.0%) | 33,223 (7.8%) |
| GSE243292 | 122,606 | 913 (0.7%) | 14,253 (11.6%) | 8,797 (7.2%) |
| GSE303823 | 87,470 | 540 (0.6%) | 5,083 (5.8%) | 33,302 (38.1%)¹ |
| GSE284141 | 178,406 | 26,125 (14.6%) | 31,163 (17.5%) | 38,581 (21.6%) |
| GSE327289 | 37,265 | 307 (0.8%) | 2,020 (5.4%) | 20,110 (54.0%)¹ |
| GSE138852 | 13,214 | 947 (7.2%) | 797 (6.0%) | 367 (2.8%) |
| GSE287652 | 27,706 | 679 (2.5%) | 3,769 (13.6%) | 9,069 (32.7%) |

¹ clawbio loaded only AD and control donors: all 21,664 DLB and 10,179 PDD nuclei of GSE303823 and all 14,333 PSP, 3,008 PiD and 2,312 CBD nuclei of GSE327289 are absent for that reason, not by QC.

Who the removed nuclei are (F1 `dropped_cells_profile.tsv`): for the custom team, the team's stated rule applied to our own counts explains 100% of the removed nuclei and 0% of the kept ones in six studies; in GSE263468 it explains 68.5%, and the rest is consistent with the team counting all 37 mitochondrial genes rather than the 13 protein-coding ones (not checked nucleus by nucleus). In GSE263468, 58% of the custom team's removed nuclei are above 5% mitochondrial reads even on the 13 genes. fable5.1 removed per-sample outliers and doublets. In the NeuN-sorted fraction of GSE263468 the custom team kept 238,902 of 259,454 nuclei (F4 `cell_accounting_vs_authors.tsv`). Our F2 and Azimuth labels cover the removed nuclei, which is their main use in the mapping.

### 2.4 How each vocabulary was mapped to the twelve broad classes

Every comparison here is made on twelve broad classes: excitatory neuron, inhibitory neuron, astrocyte, oligodendrocyte, oligodendrocyte precursor, microglia, other myeloid, lymphoid, endothelial, mural, fibroblast (VLMC included), ependymal; plus "outside the vocabulary" for QC labels, doublets, generic labels and labels of other organs.

- **What each section used.** Sections 3 (F4) and 4 (F3) use A13's definitive tables below. Section 5 (F5) used F1's provisional mappings (`fasttrack/harvest/vocab_to_class.tsv`, every value of every vocabulary, 4,969 rows) only to define the neuronal target set and the glial classes of its positive control, and reran the control on A13's tables: only microglia moved, and no neuronal estimate changed (5.1). F6's class-level RBFOX3 table reads A13's tables.
- **The definitive tables (A13)**, status "proposed", in `decisions/`: Pan-human Azimuth (447 labels at eight levels), SEA-AD MTG taxonomy (166 rows), the authors' labels (222 rows; no class differs from F1), and the custom and fable5.1 teams' labels (160 rows). They are read deepest label first, and the first label that maps to a class wins (`decisions/label_to_class/STATUS.md`). Where they differ from F1 (`decisions/label_to_class/differences_summary.md`): microglia and perivascular macrophages (SEA-AD `Micro-PVM_1`, the custom team's perivascular-macrophage state, fable5.1's "PVM-like" microglia) and generic Azimuth myeloid labels (`Macrophage`, `Tissue resident macrophage`, `Myeloid cell`, now outside the vocabulary instead of other myeloid).
- **Mrinal's three decisions:** (1) SEA-AD `Micro-PVM_1` maps to other myeloid; (2) a label from another tissue does not veto: the parent label decides the class; (3) neurons with no transmitter label (Azimuth "Miscellaneous neuron", paths stopping at "Neuron", the teams' "Neuron, unresolved") count as on-target for the NeuN gate in the negative test, but stay outside the twelve classes for Jaccard.
- **Training data** (`decisions/training_data/decision.tsv`). No study tested here is in the SEA-AD reference (each paper names another brain bank). For Pan-human Azimuth, six studies were deposited after its training sources were assembled and none appears in its training repository; GSE138852 is a *possible* exception (public since 2019, its inclusion through DISCO's brain atlas was not established). Azimuth was not run on GSE138852, so this affects nothing reported here.
- **The two classifiers are not independent.** Pan-human Azimuth's brain training pool (CELLxGENE Census) contains SEA-AD's middle temporal gyrus cells, and both teams' curated labels rest on Allen middle temporal gyrus references too. GSE263468's authors aligned their clusters with SEA-AD. Agreement between Azimuth and MapMyCells, or between our labels and the teams', is therefore weaker evidence than agreement between independent methods (A13 `training_data/DECISION.md`).

## 3. The cell-by-cell mapping

F4's run `real_r2_a13` (NEMO job 63973402), on A13's definitive class tables with Mrinal's three decisions (`fasttrack/concordance/REPORT.md`, section 0). The earlier run on F1's provisional classes is kept in `fasttrack/concordance/f1_provisional/`.

**What moved with A13's tables** (`diff_vs_f1_provisional.tsv`, `diff_summary_vs_f1_provisional.tsv`, `class_changes.tsv`). Cells changed class only for microglia, perivascular macrophages and generic macrophage labels: 6,702 for the custom team's MapMyCells (SEA-AD `Micro-PVM_1` now other myeloid; 5,773 of them in GSE327289), 2,011 for Azimuth (mostly paths stopping at a generic macrophage or myeloid label, now outside the twelve classes), 212 for F2 and 154 for the custom team's curated labels; none for fable5.1, clawbio or the authors. Every headline Jaccard and kappa is unchanged at three decimals except on GSE327289 (custom curated 0.957 → 0.954; custom MapMyCells 0.993 → 0.994), and three per-class verdicts changed, all for GSE327289's other myeloid class. **The perivascular macrophages are the one finding that moved**: read through the SEA-AD supertype, the custom team's per-cell MapMyCells now calls 79.3% (5,738) of the authors' 7,240 perivascular macrophages other myeloid, and its other-myeloid Jaccard rises from 0.42 [0.20, 0.68], discordant, to 0.990 [0.984, 0.994], concordant. The custom team's curated labels still call most of them microglia (154 in its perivascular-macrophage state), and fable5.1 is unchanged (48.3%). On the all-nuclei denominator the custom curated GSE327289 value falls (0.850 → 0.688) because other myeloid has become a class both sides use, so its microglia calls on the authors' perivascular macrophages now count against it; this is bookkeeping under the fixed rule, not worse labelling (F4 section 0).

### 3.1 What the mapping is

F4's core output is `cell_mapping.tsv.gz` on NEMO (891,195 rows, one per deposited nucleus of the seven studies; column guide `fasttrack/concordance/cell_mapping_README.md`). For each nucleus it gives the authors' label and class and, for each other labelling, its label, its class and its relation to the authors' label: *same*, *finer*, *coarser*, *different*, *not comparable* (both are subtypes from different taxonomies with no crosswalk, which is most GSE263468 neurons) or *missing* (with the reason: removed by QC, outside the vocabulary, unplaced, not loaded). It also gives a best available label (the first of custom curated, fable5.1, clawbio, custom MapMyCells, F2, Azimuth that gives a class; order fixed in advance) and whether the teams agree. Every other table in this section is computed from that file.

### 3.2 Where each paper's populations went

Figures 2a to 2d show, for each Tier 1 study, every authors' label against the custom team's curated label, as row shares. Figure 2e follows GSE263468's broad classes into each of the six labellings.

![Figure 2a](figures/fig2a_mapping_heatmap_GSE263468.png)

*Figure 2a. GSE263468: where each of the authors' 51 populations went in the custom team's curated labels. Each row is an authors' label (number of nuclei in brackets) and sums to 1 across the columns, including nuclei the team removed in QC and nuclei it labelled outside the twelve classes; numbers are shown for shares of at least 0.10. Colour strips: broad class of the row (right) and of the column (top). The authors' and the team's subtypes come from different taxonomies, so a row spread over two columns means the taxonomies cut differently, not necessarily disagreement. Source: F4 `transitions_author_label.tsv` (level `fine`), F1 `vocab_to_class.tsv` for the column classes.*

![Figure 2b](figures/fig2b_mapping_heatmap_GSE243292.png)

*Figure 2b. GSE243292: the authors' seven types against the custom team's curated labels, row shares. Read as Figure 2a. Source: as Figure 2a.*

![Figure 2c](figures/fig2c_mapping_heatmap_GSE303823.png)

*Figure 2c. GSE303823: the authors' eight types against the custom team's curated labels, row shares. 60% of the authors' inhibitory neurons fall outside the twelve classes: the team labelled them "Neuron, unresolved (study-specific)"; they are striatal medium spiny neurons (section 3.4.1). Source: as Figure 2a.*

![Figure 2d](figures/fig2d_mapping_heatmap_GSE284141.png)

*Figure 2d. GSE284141: the authors' 38 named clusters against the custom team's curated labels, row shares. The top row holds the 88,757 deposited nuclei that are not in the authors' own object (the deposit is from before the authors' QC). Source: as Figure 2a.*

![Figure 2e](figures/fig2e_alluvial_GSE263468.png)

*Figure 2e. GSE263468, all 424,528 nuclei: the authors' broad class (left bar of each panel) to each labelling's broad class (right bar). Pale ribbons join the same class; solid ribbons go to a different class or to no class (removed by the team's QC, outside the twelve classes, or unplaced by Azimuth). Bar heights are proportional to nuclei, so classes under about 1% (microglia and the vascular classes, 183 nuclei in all) are thin. Source: F4 `transitions_author_label.tsv` (level `class`), summed over the authors' labels of each class.*

What the figures show:

- **GSE263468.** Each of the authors' subtypes goes mainly to one curated subclass (most rows 0.77 to 0.99 in a single column). Exceptions: Ex5 splits between L2/3 IT (0.62), outside the twelve classes (0.11) and removed by QC (0.16); 74% of Ex15 (1,120 nuclei) is outside the twelve classes; In5 splits Sst 0.71 and Pvalb 0.21. The authors' 133 pericytes are the least consistently placed population (0.29 pericyte, 0.23 removed by QC). In Figure 2e, the curated labels lose nuclei mainly to QC (7.1 to 9.0%); Azimuth leaves 13.7% unplaced and puts 5.6% outside the twelve classes, mostly from the authors' oligodendrocytes and neurons; the per-cell MapMyCells labels move a few percent of excitatory neurons to the inhibitory class.
- **GSE303823**: the authors' inhibitory neurons go 60% outside the twelve classes in the custom team's labels (section 3.4.1).
- **GSE284141**: half the deposit is not in the authors' object (top row of Figure 2d), so every all-nuclei value there is low by construction.

### 3.3 Agreement with the authors: summary measures

Pooled Jaccard (the sum over classes of nuclei in both, divided by the sum of nuclei in either), Cohen's kappa, adjusted Rand index (ARI) and adjusted mutual information (AMI), on the nuclei both sides place in a class both use ("both labelled"), with delete-one-donor jackknife intervals. GSE287652 is absent (no author classes). Source: F4 `summary_metrics_vs_authors.tsv` (subset `all`).

**Pooled Jaccard, both labelled**

| Labelling | GSE263468 (46 donors) | GSE243292 (15) | GSE303823 (20) | GSE284141 (16) | GSE327289 (71) | GSE138852 (6 libraries) |
|---|---|---|---|---|---|---|
| Custom curated (team) | 0.996 [0.995, 0.997] | 0.981 [0.977, 0.986] | 0.982 [0.973, 0.993] | 0.930 [0.879, 0.981] | 0.954 [0.944, 0.965] | 0.985 [0.969, 1.000] |
| Custom MapMyCells, per cell (team) | 0.941 [0.926, 0.957] | 0.881 [0.860, 0.902] | 0.820 [0.679, 0.967] | 0.847 [0.777, 0.916] | 0.994 [0.993, 0.996] | 0.955 [0.880, 1.000] |
| fable5.1 curated (team) | 0.995 [0.994, 0.997] | 0.989 [0.984, 0.993] | 0.844 [0.706, 0.989] | 0.875 [0.812, 0.939] | 0.985 [0.981, 0.988] | 0.996 [0.985, 1.000] |
| clawbio curated (team) | 0.995 [0.994, 0.996] | 0.987 [0.984, 0.991] | 0.990 [0.982, 0.997] (8 donors) | 0.887 [0.829, 0.945] | 0.999 [0.999, 1.000] (23 donors) | 0.987 [0.964, 1.000] |
| Best available | 0.990 [0.988, 0.993] | 0.957 [0.951, 0.963] | 0.798 [0.632, 0.969] | 0.850 [0.787, 0.912] | 0.956 [0.946, 0.966] | 0.982 [0.966, 0.998] |
| Ours: Azimuth | 0.994 [0.993, 0.996] | 0.950 [0.941, 0.959] | 0.976 [0.966, 0.986] | 0.914 [0.884, 0.945] | not run | not run |
| Ours: MapMyCells (F2) | 0.938 [0.923, 0.954] | not run | not run | not run | not run | not run |

**Pooled Jaccard, all deposited nuclei** (a nucleus either side does not place counts against the pair)

| Labelling | GSE263468 | GSE243292 | GSE303823 | GSE284141 | GSE327289 | GSE138852 |
|---|---|---|---|---|---|---|
| Custom curated (team) | 0.902 [0.867, 0.938] | 0.940 [0.933, 0.946] | 0.819 [0.673, 0.975] | 0.435 [0.381, 0.488] | 0.688 [0.659, 0.717] | 0.882 [0.724, 1.000] |
| Custom MapMyCells, per cell (team) | 0.876 [0.840, 0.913] | 0.868 [0.848, 0.888] | 0.801 [0.658, 0.948] | 0.401 [0.333, 0.466] | 0.908 [0.895, 0.921] | 0.834 [0.593, 1.000] |
| fable5.1 curated (team) | 0.883 [0.868, 0.898] | 0.855 [0.838, 0.871] | 0.746 [0.588, 0.911] | 0.458 [0.385, 0.528] | 0.763 [0.726, 0.800] | 0.853 [0.689, 1.000] |
| clawbio curated (team) | 0.917 [0.885, 0.950] | 0.914 [0.902, 0.924] | 0.619 [0.343, 0.918] | 0.469 [0.411, 0.526] | 0.434 [0.300, 0.574] | 0.883 [0.740, 1.000] |
| Best available | 0.990 [0.988, 0.993] | 0.952 [0.946, 0.958] | 0.791 [0.624, 0.962] | 0.444 [0.375, 0.510] | 0.715 [0.687, 0.744] | 0.877 [0.714, 1.000] |
| Ours: Azimuth | 0.799 [0.776, 0.823] | 0.765 [0.729, 0.800] | 0.822 [0.760, 0.888] | 0.355 [0.311, 0.397] | not run | not run |
| Ours: MapMyCells (F2) | 0.937 [0.922, 0.954] | not run | not run | not run | not run | not run |

**Kappa, ARI and AMI, both labelled** (ARI and AMI are not defined when unlabelled nuclei count as disagreement, so they are given on this denominator only)

| Labelling | Measure | GSE263468 | GSE243292 | GSE303823 | GSE284141 | GSE327289 | GSE138852 |
|---|---|---|---|---|---|---|---|
| Custom curated | kappa | 0.996 [0.995, 0.997] | 0.987 [0.984, 0.990] | 0.988 [0.981, 0.996] | 0.956 [0.921, 0.991] | 0.967 [0.960, 0.975] | 0.986 [0.969, 1.000] |
|  | ARI | 0.994 [0.993, 0.996] | 0.979 [0.973, 0.985] | 0.983 [0.973, 0.996] | 0.921 [0.836, 1.000] | 0.954 [0.941, 0.966] | 0.979 [0.954, 1.000] |
|  | AMI | 0.985 [0.981, 0.989] | 0.958 [0.949, 0.967] | 0.971 [0.959, 0.985] | 0.921 [0.873, 0.963] | 0.930 [0.918, 0.943] | 0.958 [0.913, 1.000] |
| Custom MapMyCells | kappa | 0.943 [0.927, 0.961] | 0.914 [0.895, 0.932] | 0.869 [0.760, 0.986] | 0.898 [0.847, 0.950] | 0.996 [0.995, 0.997] | 0.956 [0.876, 1.000] |
|  | ARI | 0.912 [0.888, 0.937] | 0.859 [0.829, 0.887] | 0.816 [0.658, 0.973] | 0.827 [0.735, 0.916] | 0.993 [0.991, 0.995] | 0.940 [0.833, 1.000] |
|  | AMI | 0.870 [0.840, 0.902] | 0.799 [0.766, 0.832] | 0.839 [0.760, 0.914] | 0.800 [0.727, 0.866] | 0.986 [0.983, 0.989] | 0.880 [0.699, 1.000] |
| fable5.1 curated | kappa | 0.996 [0.994, 0.997] | 0.992 [0.989, 0.996] | 0.886 [0.782, 1.000] | 0.918 [0.872, 0.964] | 0.990 [0.987, 0.993] | 0.996 [0.986, 1.000] |
|  | ARI | 0.993 [0.991, 0.996] | 0.987 [0.981, 0.992] | 0.860 [0.721, 0.994] | 0.849 [0.758, 0.936] | 0.987 [0.983, 0.991] | 0.994 [0.978, 1.000] |
|  | AMI | 0.984 [0.980, 0.989] | 0.975 [0.965, 0.984] | 0.889 [0.831, 0.940] | 0.862 [0.806, 0.914] | 0.976 [0.970, 0.981] | 0.988 [0.951, 1.000] |
| clawbio curated | kappa | 0.995 [0.994, 0.997] | 0.991 [0.989, 0.994] | 0.993 [0.988, 0.998] | 0.926 [0.885, 0.969] | 1.000 [0.999, 1.000] | 0.987 [0.963, 1.000] |
|  | ARI | 0.993 [0.991, 0.995] | 0.986 [0.982, 0.990] | 0.990 [0.980, 1.000] | 0.872 [0.783, 0.957] | 0.999 [0.998, 1.000] | 0.979 [0.942, 1.000] |
|  | AMI | 0.983 [0.978, 0.988] | 0.971 [0.963, 0.978] | 0.981 [0.970, 0.992] | 0.882 [0.834, 0.925] | 0.998 [0.997, 1.000] | 0.959 [0.890, 1.000] |
| Ours: Azimuth | kappa | 0.994 [0.992, 0.996] | 0.965 [0.958, 0.972] | 0.984 [0.977, 0.991] | 0.945 [0.924, 0.967] | not run | not run |
|  | ARI | 0.992 [0.989, 0.995] | 0.948 [0.940, 0.957] | 0.974 [0.963, 0.986] | 0.904 [0.857, 0.949] | not run | not run |
|  | AMI | 0.978 [0.971, 0.984] | 0.907 [0.892, 0.921] | 0.956 [0.941, 0.973] | 0.880 [0.840, 0.914] | not run | not run |
| Ours: MapMyCells (F2) | kappa | 0.939 [0.922, 0.957] |  |  |  |  |  |
|  | ARI | 0.907 [0.882, 0.932] |  |  |  |  |  |
|  | AMI | 0.861 [0.831, 0.894] |  |  |  |  |  |

What these say (F4 `REPORT.md` sections 1 and 2; pairwise contrasts in `contrasts_vs_authors.tsv`):

- **The teams' curated labels agree with the authors almost perfectly on the cortical studies.** That is expected: they are smoothed over clusters, made with sight of the metadata, and broad-class agreement is the easy part. The three curated teams are indistinguishable on GSE263468 (custom − fable5.1 +0.0001 [−0.0001, 0.0002]).
- **Per-cell labels agree less than curated ones** (custom curated − custom MapMyCells +0.045 [0.032, 0.058] on GSE263468). F2's blind MapMyCells equals the custom team's MapMyCells (difference +0.003 [0.002, 0.004]).
- **Our blind Azimuth is slightly behind the curated teams on the nuclei it places** (custom − Azimuth +0.0023 [0.0015, 0.0031] on GSE263468, +0.030 [0.022, 0.038] on GSE243292) and ahead of the per-cell MapMyCells labels. On all nuclei it is behind, because of its unplaced nuclei (3.6).
- **Cell-level agreement cannot see the sort.** None of these numbers depends on the fraction (3.5).

### 3.4 Per-class Jaccard, and the four disagreements

![Figure 3](figures/fig3_jaccard_forest.png)

*Figure 3. Per-class Jaccard index between the authors' broad class and each labelling, per study, on the nuclei both place ("both labelled"), whole study. Marker: the estimate; thick bar: Wilson interval on the design-adjusted effective sample size (F4's primary interval); thin line: delete-one-donor jackknife interval. Filled circle: concordant (Wilson interval above 0.75); open circle: inconclusive (interval spans 0.75); cross: discordant (interval below 0.75). Dashed line: the 0.75 threshold fixed in advance (Hennig's cluster-stability guideline, not a threshold made for annotation agreement). Classes the authors do not use in a study are not compared; classes whose union is under 30 nuclei are suppressed and not drawn (GSE263468's fibroblast for custom curated and Azimuth; GSE138852's endothelial). The skill's simulation found the primary interval under-covers when J > 0.95 and the disagreement sits in a few donors; the donor-unit interval is in the table for those classes. Source: F4 `per_class_jaccard_vs_authors.tsv`.*

Per-class verdicts (C concordant, I inconclusive, D discordant; F4 `REPORT.md` section 3):

| Study | Custom curated | Custom MapMyCells | fable5.1 | clawbio | Azimuth | F2 MapMyCells |
|---|---|---|---|---|---|---|
| GSE263468 | C6 D2 (End, Mur) | C6 D3 (End, Mur, Fib) | C6 I1 D2 | C6 D3 | C6 D2 (End, Mur) | C5 I1 D3 |
| GSE243292 | C7 | C4 I3 (OPC, Mic, End) | C7 | C7 | C4 I3 (OPC, Mic, End) | |
| GSE303823 | C7 I1 | C3 I4 (Exc, Inh, Mic, End) | C4 I4 | C7 | C6 I1 | |
| GSE284141 | C6 I3 D1 (Fib) | C4 I4 D2 | C5 I4 D1 | C6 I3 D1 (End) | C8 I1 D1 (Lym) | |
| GSE327289 | C4 I1 (Mye; was not comparable) | C5 (Mye now concordant; was D) | C5 | C5 | | |
| GSE138852 | C3 I1 | C2 I2 | C2 I2 | C2 I2 | | |

The disagreements, and why (F4 `REPORT.md` section 3):

1. **GSE303823: striatal medium spiny neurons.** About 11,000 of the authors' 19,215 inhibitory neurons are medium spiny neurons from striatal tissue in 8 of the 20 donors. Azimuth calls 92.5% of the authors' inhibitory neurons inhibitory (D2 MSN 5,600, D1 MSN 4,195, eccentric MSN 1,049, plus cortical interneurons). The custom team put 60.2% (11,575) outside the vocabulary as "Neuron, unresolved (study-specific)"; fable5.1 called 31.9% excitatory and put 24.1% outside; the custom team's MapMyCells, whose cortical reference has no medium spiny neuron, called 36.1% excitatory. Inhibitory-neuron J is 0.56 [0.27, 0.81] for fable5.1 and 0.62 [0.40, 0.80] for custom MapMyCells, against 0.973 [0.955, 0.984] for Azimuth (union 18,250). Here the teams-first rule makes the best available label worse than our Azimuth alone.
2. **GSE327289: perivascular macrophages.** With A13's tables (SEA-AD read through the supertype, `Micro-PVM_1` = other myeloid; the custom team read through its `cell_state`), the authors' 7,240 perivascular macrophages are other myeloid for 79.3% under custom MapMyCells (5,738; J 0.990 [0.984, 0.994], concordant), 48.3% under fable5.1 (3,498; the rest microglia; J 0.988, concordant on the nuclei both place) and 2.1% under custom curated (154; 6,975 microglia; J 0.774 [0.570, 0.898], inconclusive). Under F1's provisional classes the custom team's two labellings put 98% of them in microglia. The custom curated microglia calls remain a disagreement that can be read either way: the team's cell type "Microglia-PVM" names both, and only its finest level separates them.
3. **GSE263468: the vascular classes**, on very few author nuclei (28 endothelial, 133 pericytes, 22 VLMC). J is 0.06 to 0.46 for mural, 0.08 to 0.41 for endothelial and 0.08 to 0.57 for fibroblast across labellings. The per-cell MapMyCells labels call several hundred of the authors' excitatory neurons vascular (custom MapMyCells 304 mural, 171 endothelial, 166 fibroblast; F2 429, 213, 155). F4 judges these calls on neuronal nuclei more likely an artefact of the deposit's gene gaps and shallow Drop-seq libraries than vascular cells, and asks that the negative test not count them as contamination without marker support.
4. **GSE284141: the authors' fibroblasts go to mural** under custom curated (59%, J 0.007) and fable5.1 (26%); and fable5.1 and clawbio call 10 to 12% of the authors' excitatory neurons oligodendrocytes.

Also: Azimuth leaves many oligodendrocyte precursors, microglia and vascular nuclei unplaced (57.6% of the authors' precursors in GSE243292, 76.7% in GSE284141; 25% of GSE243292's microglia, 21% before A13 sent Azimuth's generic macrophage labels outside the twelve classes), which removes them from the both-labelled comparison and counts against Azimuth on all nuclei.

### 3.5 GSE263468 by fraction and chemistry

Pooled Jaccard, both labelled, jackknife interval (F4 `summary_metrics_vs_authors.tsv`; donors: 46 sorted, 41 unsorted, 27 with 10x, 37 with Drop-seq):

| Labelling | NeuN-sorted | Unsorted | 10x | Drop-seq |
|---|---|---|---|---|
| Custom curated | 0.997 [0.996, 0.998] | 0.994 [0.993, 0.996] | 0.998 [0.998, 0.999] | 0.990 [0.988, 0.992] |
| Custom MapMyCells | 0.940 [0.924, 0.957] | 0.943 [0.927, 0.961] | 0.989 [0.986, 0.993] | 0.849 [0.832, 0.867] |
| fable5.1 curated | 0.996 [0.995, 0.997] | 0.994 [0.992, 0.996] | 0.999 [0.999, 0.999] | 0.987 [0.984, 0.990] |
| clawbio curated | 0.996 [0.995, 0.997] | 0.993 [0.991, 0.996] | 0.999 [0.998, 0.999] | 0.988 [0.985, 0.990] |
| Best available | 0.991 [0.989, 0.993] | 0.989 [0.986, 0.992] | 0.995 [0.994, 0.996] | 0.980 [0.974, 0.985] |
| Ours: Azimuth | 0.996 [0.995, 0.997] | 0.991 [0.988, 0.994] | 0.998 [0.998, 0.999] | 0.984 [0.980, 0.988] |
| Ours: MapMyCells (F2) | 0.937 [0.921, 0.954] | 0.940 [0.923, 0.958] | 0.986 [0.982, 0.990] | 0.840 [0.821, 0.860] |

The two fractions agree equally well. **Chemistry is what matters**: per-cell MapMyCells drops from 0.99 on 10x to 0.84 to 0.85 on Drop-seq, and Azimuth's coverage drops (all-nuclei J 0.85 on 10x, 0.70 on Drop-seq, F4 `REPORT.md` section 5). The curated labels hardly move, as smoothing over clusters would predict.

### 3.6 Do the teams agree with each other, and Azimuth's unplaced nuclei

Share of nuclei on which every team that labels the nucleus gives the same broad class (F4 `REPORT.md` section 6; custom curated and custom MapMyCells counted as two): GSE263468 90.3%, GSE243292 92.3%, GSE303823 87.5%, GSE284141 80.4%, GSE327289 70.8% (76.7% before A13: the custom team's two labellings now split the perivascular macrophages), GSE138852 88.2%, GSE287652 77.8%. Pairwise, the three curated teams agree at pooled J 0.98 to 0.999 on the Tier 1 cortical studies (`summary_metrics_between_labellings.tsv`).

Sensitivity analysis fixed in advance (`sensitivity_azimuth_unplaced_kept_summary.tsv`): 126,881 Azimuth nuclei are unplaced but carry a class. Giving them their class lowers Azimuth's both-labelled J (GSE263468 0.994 → 0.975 [0.970, 0.980]; GSE284141 0.914 → 0.769) and raises its all-nuclei J (GSE263468 0.799 → 0.915 [0.902, 0.928]). The unplaced nuclei agree with the authors less often than the placed ones, so the rule trades coverage for accuracy, as intended.

## 4. The negative sort test

F3 (`fasttrack/negative/REPORT.md`; rules fixed in advance in `THRESHOLDS.md`), on A13's class tables with Mrinal's rule that a neuron of unknown type is on-target for the NeuN gate. Numbers are from F3's tidy tables (`fasttrack/negative/tidy/`, index in its `README.md`) unless stated. The earlier run on F1's provisional classes is kept in `fasttrack/negative/f1_provisional/`; for the NeuN-sorted fraction almost nothing moved (4.8).

The per-cell marker statuses were also run against a second reference set and at two other marker-quantile settings (F3 job 63973544). They leave every headline below unchanged (4.6).

**Question.** Does GSE263468's NeuN-sorted fraction contain nuclei that are not neurons, how many, and how sure can we be? Off-target means any of the ten non-neuronal broad classes. Nuclei a labelling leaves outside the twelve classes, Azimuth's unplaced nuclei, and nuclei absent from a team's object are counted separately and are neither on- nor off-target. Denominator: every deposited nucleus (259,454, 46 donors). Intervals: Korn-Graubard on the design-adjusted effective sample size over donors (primary), Wilson on the same; the ratio's interval is a t interval over the 41 donors with both fractions.

![Figure 4](figures/fig4_negative_test.png)

*Figure 4. The negative sort test, GSE263468's NeuN-sorted fraction, on A13's class tables. (a) The share of the 259,454 sorted nuclei each labelling places in each non-neuronal class, stacked; beside each bar, the total and the nuclei the labelling does not place (removed by that team's QC, outside the twelve classes, or unplaced by Azimuth). (b) The off-target share (all ten non-neuronal classes together) with its 95% Korn-Graubard interval over donors (thick) and the Wilson interval on the same effective sample size (thin), for all chemistries (black), 10x (blue) and Drop-seq (orange); the "+ F2" rows fill the nuclei each team's QC removed with our F2 MapMyCells labels; dotted line: the authors' own share. (c) Within-donor ratio of the sorted to the unsorted off-target share, one grey point per donor (41 donors with both fractions; donor D91 circled red), with the geometric mean and its 95% t interval (black, value at right); dashed line: the tenfold positive-control line. (d) Per-cell marker statuses of the off-target calls, each labelling taken as primary in turn: confirmed single nuclei (blue, with the 95% Korn-Graubard interval as a line), hybrids (orange) and unsupported calls (red), as % of the sorted nuclei. (e) RBFOX3 (NeuN) by status: share of nuclei with any RBFOX3 count (bar, 95% Korn-Graubard interval), and the share expected if they carried RBFOX3 at the sorted neurons' rate at their own sequencing depth (black tick). Sources: F3 tidy/offtarget_share.tsv, neun_sorted_composition.tsv, ratio_by_donor.tsv, status_counts.tsv, rbfox3_by_status.tsv.*

### 4.1 Headline: how much of the sorted fraction is not neurons

| Labelling | Off-target nuclei | Off-target % (Korn-Graubard 95%) [Wilson] | Donors above 1% / above 5% | Sorted-to-unsorted ratio within donor (95% t; 41 donors) | Tenfold control |
|---|---:|---|---|---|---|
| **Custom team, curated** | 2,140 | **0.82** (0.57 to 1.16) [0.59 to 1.16] | 8 / 1 of 46 | **0.018** (0.014 to 0.024) | passes |
| **fable5.1, curated** | 1,822 | **0.70** (0.47 to 1.01) [0.49 to 1.01] | 5 / 1 of 46 | **0.016** (0.012 to 0.020) | passes |
| **clawbio, curated** | 1,844 | **0.71** (0.47 to 1.03) [0.49 to 1.03] | 5 / 1 of 46 | **0.016** (0.013 to 0.021) | passes |
| All three curated teams agree on the class | 1,784 | 0.69 (0.46 to 1.00) [0.47 to 1.00]; 42 of 46 donors | | | |
| Custom curated + F2 for its QC-removed nuclei | 2,360 | 0.91 (0.64 to 1.25) [0.66 to 1.25] | 10 / 1 of 46 | 0.021 (0.016 to 0.027) | passes |
| fable5.1 + F2 for its QC-removed nuclei | 2,420 | 0.93 (0.66 to 1.27) [0.68 to 1.27] | 9 / 1 of 46 | 0.022 (0.017 to 0.027) | passes |
| clawbio + F2 for its QC-removed nuclei | 2,444 | 0.94 (0.67 to 1.28) [0.69 to 1.28] | 9 / 1 of 46 | 0.023 (0.018 to 0.028) | passes |
| Custom team, MapMyCells per cell | 3,788 | 1.46 (1.13 to 1.85) [1.15 to 1.85] | 32 / 1 of 46 | 0.055 (0.042 to 0.071) | passes |
| The teams' CellTypist labels, per cell (6 labellings) | 8,175 to 22,929 | 3.2 to 3.9 (MTG model), 8.5 to 8.8 (PFC model) | | 0.12 to 0.14 (MTG), 0.24 to 0.25 (PFC) | **fails**: not usable as a measure |
| Ours: Azimuth (confidence ≥ 0.5) | 1,071 | 0.41 (0.27 to 0.61) [0.28 to 0.61] | 2 / 0 of 46 | 0.021 (0.016 to 0.027) | passes |
| Ours: MapMyCells (F2) | 4,369 | 1.68 (1.33 to 2.10) [1.35 to 2.10] | 34 / 1 of 46 | 0.062 (0.048 to 0.081) | passes |
| Both of our blind labellings agree on the class | 1,058 | 0.41 (0.26 to 0.61) [0.27 to 0.61]; 39 of 46 donors | | | |
| Authors (comparator) | 2,220 | 0.86 (0.59 to 1.20) [0.61 to 1.20] | 8 / 1 of 46 | 0.019 (0.014 to 0.024) | passes |

Sources: `tidy/offtarget_share.tsv`; agreement rows from F3 `results/a13/labels/consensus.tsv` (sets `curated_all3`, `blind_az_and_f2_mmc`; copied to `report/data/f3/consensus_a13.tsv`); the CellTypist row from F3 `REPORT.md` section 1. The teams' QC removed 20,552 (custom, 7.9%), 25,754 (fable5.1, 9.9%) and 23,298 (clawbio, 9.0%) of the sorted nuclei; Azimuth left 46,192 (17.8%) unplaced.

What the numbers mean:

- **The off-target share** is the fraction of every nucleus deposited as NeuN-sorted that a labelling puts in a non-neuronal class. Its interval is about the protocol: what another donor's sort would let through.
- **The ratio** is the sort's depletion within each donor (sorted share divided by the same donor's unsorted share, geometric mean over donors). A labelling's own sensitivity cancels in it, so it is the most robust number here: 0.016 to 0.018 by the curated labels means the sort kept about 1 in 60 non-neuronal nuclei, relative to neurons.
- **The teams' curated labels and the authors agree closely** (0.70% to 0.86%), and on 97.8% to 98.6% of each other's off-target nuclei (F3 `REPORT.md` section 2). They are cluster-smoothed and made with the sort column visible, so this is consistency, not independent confirmation; the marker evidence in 4.5 does not depend on it.
- **The per-cell MapMyCells labels find about twice as much** (1.46% custom, 1.68% F2). 95.3% to 96.0% of the curated off-target nuclei are called the same class by them, but only 51% to 54% of theirs are off-target in the curated labels: their excess is within their own false-positive floor (they call up to 1.3% of the authors' unsorted *neurons* astrocytes in the worst 5% of donors, mostly in Drop-seq; `tidy/floor.tsv`), and the marker evidence shows it is mostly misclassified neurons (4.5).
- **The teams' per-cell CellTypist labels fail the tenfold control** (ratio 0.12 to 0.25): they call 3% to 9% of sorted nuclei non-neuronal, mostly within their own false-positive range. They are in F3's tables but not used as a measure.
- **Our Azimuth undercounts glia in this dataset**: it calls only 15.3% of the unsorted nuclei non-neuronal where the other labellings say 35% to 37%, because of GSE263468's gene gaps (F3 section 4). Its 0.41% is a lower bound; its ratio (0.021) is unaffected. The 1,058 nuclei on which both blind labellings agree (649 astrocytes, 248 oligodendrocytes, 107 microglia, 14 precursors, 15 vascular) are candidates that no sort-aware step touched; Azimuth limits them, so this is a floor.

### 4.2 Which classes

NeuN-sorted fraction, all chemistries; nuclei: % of 259,454, with the Korn-Graubard 95% interval for the curated labellings (`tidy/neun_sorted_composition.tsv`).

| Class | Custom curated | fable5.1 | clawbio | Custom MapMyCells | Azimuth | F2 MapMyCells | Authors |
|---|---|---|---|---|---|---|---|
| Astrocyte | 960: 0.370 (0.249 to 0.529) | 865: 0.333 (0.216 to 0.491) | 870: 0.335 (0.217 to 0.495) | 1,392: 0.537 | 659: 0.254 | 1,521: 0.586 | 971: 0.374 |
| Oligodendrocyte | 813: 0.313 (0.172 to 0.525) | 658: 0.254 (0.130 to 0.446)‡ | 664: 0.256 (0.131 to 0.450)‡ | 1,055: 0.407 | 249: 0.096‡ | 1,077: 0.415 | 853: 0.329 |
| Oligodendrocyte precursor | 150: 0.058 (0.046 to 0.071) | 123: 0.047 (0.037 to 0.060) | 138: 0.053 (0.042 to 0.066) | 603: 0.232 | 16: 0.006‡ | 845: 0.326 | 150: 0.058 |
| Microglia | 193: 0.074 (0.041 to 0.124) | 148: 0.057 (0.032 to 0.095) | 156: 0.060 (0.034 to 0.098) | 187: 0.072 | 118: 0.045 | 232: 0.089 | 222: 0.086 |
| Other myeloid | 0 | 7: 0.003‡ | 0 | 33: 0.013 | 7: 0.003‡ | 69: 0.027 | 0 |
| Lymphoid | 0 | 0 | 0 | 46: 0.018 | 4: 0.002 | 23: 0.009 | 0 |
| Endothelial | 12: 0.005 | 12: 0.005 | 10: 0.004 | 139: 0.054 | 10: 0.004‡ | 171: 0.066 | 7: 0.003‡ |
| Mural | 12: 0.005 | 7: 0.003 | 2: 0.001‡ | 210: 0.081 | 6: 0.002‡ | 311: 0.120 | 17: 0.007 |
| Fibroblast | 0 | 0 | 4: 0.002 | 123: 0.047 | 2: 0.001‡ | 120: 0.046 | 0 |
| Ependymal | 0 | 2: 0.001‡ | 0 | 0 (no such label) | 0 (no such label) | 0 (no such label) | 0 |
| *Not counted:* neuron, no transmitter (on-target by rule) | 30: 0.012 | 101: 0.039 | 0 | 0 | 2,843: 1.096 | 0 | 0 |
| *Not counted:* outside the twelve classes | 6,602: 2.545 | 6,149: 2.370 | 0 | 0 | 120: 0.046 | 0 | 0 |
| *Not counted:* Azimuth unplaced | | | | | 46,192: 17.803 | | |

‡ The top donor holds 25% to 50% of these nuclei, so the interval may under-cover. A class with zero nuclei has a donor-level upper bound of 6.3% of sorts (1 − 0.05^(1/46)). The teams' "outside the twelve classes" nuclei are QC, doublet, mixed and low-quality labels (A13's team table). The per-cell MapMyCells' vascular, lymphoid and other-myeloid calls are not contamination: their within-donor ratio is 0.6 to 0.8 (sorted about as often as unsorted, as a classifier's false-positive rate would be), none clears its floor, and markers confirm almost none of them (4.5).

### 4.3 By chemistry

| Labelling | Off-target %, 10x (25 donors, 175,399 nuclei) | Off-target %, Drop-seq (37 donors, 84,055 nuclei) | Ratio, 10x | Ratio, Drop-seq | Unsorted non-neuronal share, 10x / Drop-seq (%) |
|---|---|---|---|---|---|
| Custom curated | 0.98 (0.59 to 1.52) | 0.51 (0.35 to 0.71) | 0.020 (0.014 to 0.028), passes | 0.017 (0.013 to 0.023), passes | 40.8 / 23.4 |
| fable5.1 curated | 0.82 (0.48 to 1.31) | 0.45 (0.29 to 0.66) | 0.018 (0.013 to 0.024), passes | 0.015 (0.011 to 0.021), passes | 40.2 / 22.9 |
| clawbio curated | 0.83 (0.49 to 1.33) | 0.46 (0.29 to 0.68) | 0.017 (0.013 to 0.024), passes | 0.016 (0.012 to 0.022), passes | 40.9 / 22.8 |
| Custom MapMyCells | 1.09 (0.70 to 1.63) | 2.23 (1.96 to 2.52) | 0.025 (0.018 to 0.033), passes | 0.099 (0.080 to 0.124), passes on the point estimate only | 40.9 / 24.0 |
| Ours: Azimuth | 0.52 (0.30 to 0.83) | 0.19 (0.14 to 0.26) | 0.024 (0.016 to 0.035), passes | 0.022 (0.015 to 0.031), passes | 18.1 / 8.6 |
| Ours: F2 MapMyCells | 1.20 (0.79 to 1.73) | 2.70 (2.37 to 3.06) | 0.028 (0.021 to 0.037), passes | 0.116 (0.095 to 0.143), **fails** | 41.8 / 24.7 |
| Authors | 1.03 (0.63 to 1.58) | 0.50 (0.34 to 0.71) | 0.021 (0.015 to 0.030), passes | 0.017 (0.012 to 0.023), passes | 41.6 / 23.7 |

The curated labels find about twice the off-target share in 10x as in Drop-seq libraries, but the unsorted Drop-seq libraries are also less glial (about 23% against 41%), so the depletion ratio is the same in both chemistries. The per-cell MapMyCells labels go the other way: at about 300 genes per nucleus their Drop-seq off-target calls are mostly their own false positives, and F2's Drop-seq ratio fails the tenfold line. **The 10x stratum is the one to quote for per-cell labels.**

### 4.4 Donors, and the nuclei the teams' QC removed

- **The contamination is spread over donors.** The top donor holds 15% to 17% of each curated labelling's off-target nuclei (top two 23% to 25%), so no pooled interval is suppressed. Leave-one-donor-out ranges: custom 0.71% to 0.85%, fable5.1 0.60% to 0.72%, clawbio 0.60% to 0.73%. Per-donor shares by the curated labels: median 0.41% to 0.50%; 5 to 8 of 46 donors above 1%; 1 above 5% (F3 section 1.3).
- **Donor D91 is a weak sort in one donor.** Of its 3,681 sorted nuclei, 299 to 317 (8.1% to 8.6%) are non-neuronal by the curated labels and 326 (8.9%) by the authors', against 59% to 64% of its 2,511 unsorted nuclei: a ratio of 0.13 to 0.14, only about sevenfold depletion against about sixtyfold overall (`tidy/ratio_by_donor.tsv`). Every labelling agrees; one donor cannot say why.
- **QC removal** (F3 section 1.4): the custom team's QC (mostly a mitochondrial cap) did not remove non-neuronal nuclei preferentially (off-target among its removed sorted nuclei by F2: 1.07% [0.64, 1.68], against 1.74% among those kept); fable5.1's and clawbio's QC (outliers and doublets) removed them about 1.5 times as often as neurons (2.32% and 2.58% against 1.61% and 1.60%). That is why filling the removed nuclei with F2's labels raises fable5.1 and clawbio more (0.70% → 0.93%, 0.71% → 0.94%) than custom (0.82% → 0.91%). The deposit itself is after the authors' QC (17,442 nuclei in three doublet clusters, plus low-gene and high-mitochondrial nuclei, removed), so every number here is a lower bound on what the sort let through.

### 4.5 Marker evidence per nucleus, and RBFOX3: the labellings reconciled

F3 classed every off-target call by F7's per-nucleus marker fractions (spec 6.4), against reference nuclei of the unsorted GSE263468 fraction that both blind classifiers place in the same class, matched by chemistry; marker quantiles 5th and 95th (job 63973433). **Confirmed**: the called class's markers in the range of real cells of that class, and neuronal markers no higher than real glia of that class carry. **Hybrid**: off-target markers in range but neuronal markers above that range (a doublet, or a glial nucleus with neuronal material). **Unsupported**: off-target markers below range while neuronal markers are present (a classifier false positive). **Unresolved**: not placed, or no rule fits. Each labelling is primary in turn (`tidy/status_counts.tsv`).

| Labelling (primary) | On-target % | **Confirmed off-target single nuclei**: n, % (KG 95%) | Hybrid % | Unsupported % | Unresolved % | Not in object % | Purity bounds % (lower to upper) |
|---|---|---|---|---|---|---|---|
| Custom curated | 88.71 | **1,716: 0.661** (0.436 to 0.962) | 0.074 | 0.037 | 2.597 | 7.92 | 0.661 to 3.333 |
| fable5.1 curated | 87.00 | **1,498: 0.577** (0.367 to 0.863) | 0.060 | 0.029 | 2.405 | 9.93 | 0.577 to 3.043 |
| clawbio curated | 90.31 | **1,508: 0.581** (0.368 to 0.873) | 0.062 | 0.032 | 0.035 | 8.98 | 0.581 to 0.678 |
| Custom curated + F2 for QC-removed | 96.55 | 1,771: 0.683 (0.453 to 0.987) | 0.088 | 0.080 | 2.603 | 0 | 0.683 to 3.374 |
| fable5.1 + F2 | 96.70 | 1,773: 0.683 (0.453 to 0.988) | 0.091 | 0.094 | 2.434 | 0 | 0.683 to 3.208 |
| clawbio + F2 | 99.06 | 1,774: 0.684 (0.453 to 0.990) | 0.094 | 0.099 | 0.064 | 0 | 0.684 to 0.843 |
| Custom MapMyCells | 90.62 | **1,767: 0.681** (0.454 to 0.982) | 0.133 | **0.531** | 0.115 | 7.92 | 0.681 to 0.929 |
| Ours: Azimuth | 81.74 | 914: 0.352 (0.218 to 0.539) | 0.033 | 0.008 | 17.870 | 0 | 0.352 to 18.255 |
| Ours: F2 MapMyCells | 98.32 | **1,866: 0.719** (0.488 to 1.021) | 0.170 | **0.675** | 0.119 | 0 | 0.719 to 1.009 |
| Authors | 99.14 | 1,764: 0.680 (0.450 to 0.985) | 0.084 | 0.036 | 0.056 | 0 | 0.680 to 0.820 |

Confirmed nuclei by class (same file): astrocytes 739 to 812, oligodendrocytes 525 to 648, microglia 119 to 169, precursors 102 to 123 for every labelling that sees glia here; Azimuth 576, 213, 91 and 16. The purity upper bound is wide for custom, fable5.1 and Azimuth because their QC, doublet, generic and unplaced labels count as unresolved.

- **Marker evidence reconciles the labellings.** Whichever labelling is primary, **0.58% to 0.72% of the sorted nuclei are confirmed non-neuronal single nuclei** (1,498 to 1,866; Azimuth, which cannot see glia well here, 0.35%), and another **0.06% to 0.17% are hybrids**. The per-cell MapMyCells labels' extra calls are mostly **unsupported** (0.53% and 0.68% of sorted nuclei), and their vascular calls almost all are; their confirmed counts equal the teams'.
- **Detection, status version** (`tidy/status_detection.tsv`; F3 section 3): astrocytes (0.28% to 0.31% confirmed by the teams, in 37 to 38 of 46 donors) and microglia (0.046% to 0.057%) are detected with a protocol-level claim, pooled and in both chemistries for astrocytes. Oligodendrocytes (0.20% to 0.25%, 38 of 46 donors) pass every rule except agreement with Azimuth, the second classifier fixed in advance for team labels, which agrees on only 33% to 38% of them because it leaves most unplaced in this dataset; per-cell MapMyCells agrees on 96%. **Oligodendrocyte precursors rest on a three-gene marker panel** (VCAN, PCDH15, LHFPL3; PDGFRA pruned), and PCDH15 and LHFPL3 are detected in 22% and 14% of all nuclei, far more than the 1% to 3% that are precursors, so precursor confirmation is weak: a precursor that fails to confirm may still be one. With the custom labels precursors also fall below their floor (0.047% against 0.065%).

**RBFOX3 (NeuN) in the sorted nuclei** (`tidy/rbfox3_by_status.tsv`, F6's per-nucleus RBFOX3 counts joined to F3's statuses; statuses by the custom curated labels unless stated):

| NeuN-sorted nuclei | n | With any RBFOX3 count (KG 95%) | RBFOX3 per 1,000 counts | Expected with any count if they carried RBFOX3 like the sorted neurons, at their own depth |
|---|---:|---|---|---|
| On-target (neurons) | 230,160 | 73.2% (67.7 to 78.3) | 0.674 | |
| **Confirmed off-target** | 1,716 | **4.4%** (3.1 to 6.1) | 0.024 | 66.0% |
| Hybrid | 193 | 9.3% (5.6 to 14.5) | 0.131 | 56.2% |
| **Unsupported (F2 MapMyCells as primary)** | 1,752 | **39.4%** (35.3 to 43.7) | 0.583 | 52.3% |
| *Unsorted, confirmed glia (reference)* | 50,940 | 2.7% (2.3 to 3.2) | 0.014 | 63.0% |

- **The confirmed non-neuronal nuclei are RBFOX3-negative**: 4.4% carry any count, against 73% of the sorted neurons, although 66% would at their own depth if they carried RBFOX3 like neurons. They carry somewhat more than unsorted glia (0.024 against 0.014 per 1,000 counts), about 1/30 of the neuronal rate, consistent with a little neuronal ambient RNA. So they passed the NeuN gate without NeuN mRNA: gate impurity, not NeuN-positive glia (mRNA, not protein).
- **The unsupported MapMyCells calls carry RBFOX3 at nearly the neuronal rate** (39%; 0.58 against 0.67 per 1,000 counts): **they are misclassified neurons**. This confirms the status rules independently of the markers they use.
- **Hybrids are intermediate** (9%), as doublets or glia carrying neuronal material would be. Together with the count depths (the sorted off-target nuclei carry 2- to 5-fold fewer counts than the neurons of their library, like the same class in the unsorted fraction; a neuron-glia doublet would carry more) and the small hybrid share, doublets explain little of the off-target signal (F3 section 4).
- This is the class-level picture of 5.8 seen nucleus by nucleus: RBFOX3 transcript separates neurons from glia, and the glia that got through the gate do not carry it.

### 4.6 Sensitivity analyses: the statuses under other references and quantiles

F3 `REPORT.md` section 3.2; job 63973544 (completed, exit 0, no warnings; F3 `actions_reasons_log.txt`), summarised by F3 in `tidy/status_sensitivity.tsv` and `tidy/status_sensitivity_detection.tsv`. The per-cell statuses of 4.5 were rerun against a second reference set, the unsorted nuclei of GSE243292, GSE303823, GSE284141, GSE138852 and GSE287652 that both metadata-free classifiers place in the same class, and with the marker quantiles at the 1st/99th and the 10th/90th percentiles beside the primary 5th/95th (spec 6.4, 6.8): six settings in all. The run's primary setting reproduces the earlier primary-only run exactly (0 of 24,780 rows differ; `tidy/status_full_vs_primary_check.tsv`).

**The headlines are unaffected.** The off-target shares, the within-donor ratios and the tenfold check (4.1 to 4.3) do not use the marker statuses, so none of them moves. Only the confirmed, hybrid and unsupported shares and the detection calls do.

Confirmed off-target single nuclei, % of all 259,454 NeuN-sorted nuclei, all chemistries, each labelling primary in turn (`tidy/status_sensitivity.tsv`):

| Labelling (primary) | Own unsorted, 1/99 | **Own unsorted, 5/95 (primary)** | Own unsorted, 10/90 | Unsorted studies, 1/99 | Unsorted studies, 5/95 | Unsorted studies, 10/90 |
|---|---|---|---|---|---|---|
| Custom curated | 0.78 | **0.66** | 0.57 | 0.72 | 0.57 | 0.46 |
| fable5.1 curated | 0.67 | **0.58** | 0.50 | 0.63 | 0.49 | 0.40 |
| clawbio curated | 0.67 | **0.58** | 0.50 | 0.63 | 0.50 | 0.40 |
| Custom MapMyCells | 0.94 | **0.68** | 0.58 | 0.80 | 0.60 | 0.46 |
| Ours: F2 MapMyCells | 1.05 | **0.72** | 0.60 | 0.86 | 0.63 | 0.47 |
| Ours: Azimuth | 0.40 | **0.35** | 0.30 | 0.38 | 0.32 | 0.27 |
| Authors | not run | **0.68** | not run | not run | 0.59 | not run |

"Own unsorted" is the primary reference: GSE263468's unsorted nuclei, matched by chemistry. The 1/99 setting widens the range a real glial nucleus may fall in and confirms more; 10/90 narrows it and confirms fewer. Intervals and nucleus counts for every cell of the table are in the appendix.

- **By the teams' labels, the confirmed non-neuronal share is 0.67% to 0.78% at 1/99, 0.58% to 0.66% at 5/95 and 0.50% to 0.57% at 10/90.**
- **Against the unsorted studies as reference, about 15% fewer are confirmed** (teams 0.49% to 0.57% at 5/95; 1,280 to 1,481 nuclei against 1,498 to 1,716). F3's reading: the other studies' glia carry less neuronal ambient RNA than glia of the same preparation, so more of the sorted glia count as hybrids or unsupported against them. This is why the spec (6.4) prefers the dataset's own unsorted nuclei as reference.
- **Across all six settings the confirmed share is 0.40% to 0.78% for every team labelling.** Hybrids stay at or below 0.12% and unsupported calls at or below 0.08% for the teams in every setting; the per-cell MapMyCells labels' unsupported share stays at 0.36% to 0.72%, so 4.5's reading of their extra calls holds.
- **Detection calls: 14 change in at least one setting** (`tidy/status_sensitivity_detection.tsv`; all 14 are listed in the appendix):
  - **Astrocytes keep their protocol-level claim, pooled and in 10x, by every team labelling in all six settings.** They drop out only in Drop-seq at the strictest setting (unsorted-studies reference, 10/90), where they fail the marker rule for custom, fable5.1, clawbio and Azimuth: 63 to 76 confirmed nuclei remain by the teams' labels, where the primary had 132 to 160.
  - **Microglia stay detected by the teams in every setting, and lose the protocol-level claim only with the unsorted-studies reference at 1/99** (pooled for all three teams; in 10x for fable5.1 and clawbio). The custom MapMyCells labels, which do not detect microglia in the primary setting, do in three others.
  - **Oligodendrocytes and precursors: no change for the teams**; they stay undetected as in 4.5. Azimuth loses its own oligodendrocyte detection at the unsorted-studies reference with 10/90.
- **GSE327289** (4.7), where only the unsorted-studies reference exists: **nuclei confirmed by markers outside the authors' selection are 0.02% to 0.64%** by the teams' curated labels and the custom MapMyCells (0.21% to 0.64% at 1/99, 0.05% to 0.29% at 5/95, 0.02% to 0.15% at 10/90; microglia counted on-target), against 1.7% to 4.0% by labels alone.

### 4.7 GSE327289: the authors' selection, not the sort

GSE327289's deposit is the authors' computational selection of vascular and immune nuclei from a NeuN−/OLIG2− sort, so the test asks whether the teams find nuclei outside that selection; **it says nothing about the sort**. There is no unsorted fraction, so no false-positive floor, no ratio, and no detection rules 1 and 4; statuses use reference nuclei from the unsorted studies (flagged as resting on other studies). Teams' labels only (no new cell typing, by decision); 37,265 nuclei, 71 donors (clawbio: 23 donors, AD and control only). The authors' perivascular macrophages are on-target and microglia are not, but SEA-AD-based labels cannot fully separate the two, so microglia are reported both ways, fixed in advance; **the set with microglia counted alongside the perivascular macrophages is the meaningful one**.

| Labelling | Outside the selection, microglia counted on-target, % of 37,265 (KG 95%) | Astrocytes (donors) | Oligodendrocytes | Confirmed by markers, % (KG 95%) | Microglia counted off-target, % |
|---|---|---|---|---|---|
| Custom curated | **1.72** (1.41 to 2.08) | 555 (67 of 71) | 45 | 0.05 (0.03 to 0.08) | 21.9 |
| Custom MapMyCells | **2.35** (1.53 to 3.44) | 764 (59 of 71) | 69 | 0.28 (0.13 to 0.54) | 6.2 |
| fable5.1 curated | **3.98** (2.97 to 5.21) | 1,251 (69 of 71) | 222 | 0.14 (0.02 to 0.46) | 14.0 |
| clawbio curated | **2.75** (1.74 to 4.13) | 855 (23 of 23) | 121 | 0.29 (0.13 to 0.57) | 3.6 |

Sources: `tidy/gse327289_composition.tsv` (categories `off_target_secondary`, `astrocyte`, `oligodendrocyte`, `off_target`); the confirmed column from F3 `REPORT.md` section 5. Under A13's tables the custom MapMyCells "microglia off-target" share fell from 21.7% to 6.2% (most of the authors' perivascular macrophages are now other myeloid; 3.4); the microglia-on-target column did not change.

- **1.7% to 4.0% fall outside the selection, by team**, astrocytes above all (1.5% to 3.4% of the deposit, in most donors); neurons and oligodendrocytes, which the sort itself was meant to remove, are 0.02% to 0.13% and 0.1% to 0.6% (F3 section 5).
- **The teams disagree on which nuclei these are.** The custom and fable5.1 curated labels find their astrocytes among the authors' "Fibroblasts" (425 and 876), clawbio and the custom MapMyCells mostly among the authors' 2,515 "Unknown" nuclei; the share of one curated team's astrocytes that another also calls astrocyte ranges from 6% to 60%. Markers confirm few of them (16 to 106 confirmed astrocyte calls; most of the rest are hybrids or unsupported), so fewer than 0.3% of the deposit are marker-confirmed single nuclei outside the selection.

### 4.8 What moved with A13's tables, and caveats specific to the negative test

- **What moved** (`tidy/what_moved_f1_to_a13.tsv`; F3 section 7): every team curated off-target count, and the authors', is unchanged. **Mrinal's rule that a neuron of unknown type counts as on-target moved 2,843 Azimuth, 101 fable5.1 and 30 custom sorted nuclei** from "outside the twelve classes" to on-target; it changes no off-target count. `Micro-PVM_1` moved 18 (custom MapMyCells) and 30 (F2) sorted nuclei from microglia to other myeloid; 41 Azimuth nuclei stopping at a generic macrophage label moved from other myeloid to outside, taking Azimuth's off-target share from 0.43% to 0.41% and the blind-agreement set from 1,099 to 1,058.
- **Retinal-neuron labels count as on-target.** By Mrinal's decision the parent label decides, so an Azimuth path such as `Neuron|Neuron of retina|Amacrine cell` counts as a neuron under the NeuN gate. This touches only Azimuth: at most 522 of the 259,454 sorted nuclei (0.20%) and 661 of the 165,074 unsorted nuclei carry such a final label, 907 of the 1,183 in Drop-seq libraries (`code/nemo/azimuth_panhuman/combined/label_mix_by_design_group_all_studies.csv`).
- **The Korn-Graubard interval covers 86% to 94%, not 95%**, under unequal donor sizes in F3's simulation (job 63971681): 0.91 to 0.94 with evenly spread contamination over 30 to 46 donors, 0.86 to 0.93 when dispersed, 0.83 to 0.86 when one donor carries half. The bias-reduced version printed beside it in F3's tables (`kg_bm_*`) covers 0.97, 0.93 to 0.98 and 0.88 to 0.90, about a quarter wider. Neither protects against one donor carrying most of the contamination; the fixed top-donor suppression rule (0.5) caught only a third of those cases, so a second flag (‡, 0.25) was added before any output was opened.
- **Teams' labels are not blind and are smoothed**; scattered off-target nuclei inside neuronal clusters vanish under cluster-majority labels. The marker-confirmed counts (4.5) do not depend on that.
- **RBFOX3 is mRNA; the gate is NeuN protein.** The comparison with neurons at the same depth is what makes 4.5's RBFOX3 result interpretable.
- **Left out by F3**: rule 3's clustering and differential expression (only its marker part is run), the detection limit by spike-in resampling and the synthetic-doublet and ambient artefacts of spec 6.6, and any description of the unresolved nuclei.

## 5. The positive sort test

F5 (`fasttrack/positive/REPORT.md`; rules fixed in advance in `RULES.md`). Question: did the NeuN sort of GSE263468 capture every kind of neuron evenly? Design: within each donor × region × chemistry unit, the composition of neurons in the sorted fraction against the unsorted fraction of the same donor, by subclass. The estimate is a **relative capture**: how well a subclass was captured compared with the abundance-weighted median subclass. 1 means as well as the median; 0.5 means half as well. A loss shared by every subclass is invisible to this design. Labels: the custom team's per-cell MapMyCells subclasses (SEA-AD), nuclei with at least 300 genes; checked with F2's labels and the two curated labellings. Verdicts use a twofold margin, Benjamini-Hochberg at q = 0.05, and require the t and jackknife intervals to agree.

![Figure 5](figures/fig5_positive_test.png)

*Figure 5. The positive sort test, GSE263468. (a) Positive control: depletion of each glial class relative to neurons, sorted against unsorted, 10x (filled) and Drop-seq (open), 95% t interval over donors; orange tick: the same with F2's labels. Dashed line: the tenfold pass line, which applies to the four upper classes; the rare classes below the grey line have about one nucleus per unsorted library, so the half-count added before logs dominates them. (b) Relative capture of each neuronal subclass, 10x (21 donors, 26 units); sorted / unsorted nuclei in brackets; thick bar: 95% t interval; thin line: 95% jackknife; orange tick: F2's labels; dashed line: the twofold margin. L2/3 IT is the abundance-weighted median and is 1 by definition. Sst Chodl is not assessable (median 4 unsorted nuclei per donor; the rule needs 5). (c) The pool comparison (frontal × 10x): the NeuN-sorted fraction against three unsorted studies (red), GSE263468's own unsorted fraction against the same three (grey diamond), the placebo range (each unsorted study against the other two; grey band), and the paired estimate from (b) in log2 (blue triangle; all regions, 10x). Where the red and grey points sit together, the deviation belongs to the study, not the sort. Sst Chodl, not assessable in the paired design, is not drawn in (c); its pool numbers are in section 5.5. (d) Relative capture of six interneuron subclasses by pathology group (10x; 7 low, 6 intermediate, 8 high-pathology donors), 95% t interval; right: BH-adjusted q for high against low. Sources: F5 `tables/a13/{cus,f2}/g300/paired/positive_control.tsv` (A13 class tables), `headline_paired_subclass.tsv`, `known_answer_frontal_10x_subclass_vs_paired_10x.tsv`, `pathology_subclass_10x.tsv`, all at ≥ 300 genes.*

### 5.1 Positive control: passed

In the 10x stratum (26 paired units, 21 donors), against neurons, on A13's class tables (F5 `REPORT.md` section 9; `tables/a13/cus/g300/paired/positive_control.tsv`):

| Class | Share of nuclei, sorted / unsorted | Depletion relative to neurons | 95% interval | Tenfold line |
|---|---|---|---|---|
| Oligodendrocyte | 0.50% / 27.9% | 156-fold | 109 to 221 | passed |
| Oligodendrocyte precursor | 0.11% / 3.9% | 62-fold | 48 to 80 | passed |
| Microglia | 0.12% / 3.4% | 55-fold | 29 to 105 | passed |
| Astrocyte | 0.57% / 9.2% | 37-fold | 22 to 60 | passed |

It also passes at 500 genes and with F2's labels (152-, 59-, 52- and 36-fold), fable5.1's and clawbio's. **A13's tables moved only microglia** (custom labels 54 → 55-fold, F2's 51 → 52), because SEA-AD's `Micro-PVM_1` now counts as other myeloid; F5's earlier reading already took the class from the supertype inside SEA-AD's mixed subclasses, so nothing else changed (`tables/a13/positive_control_f1_vs_a13.tsv`). **No neuronal estimate, interval or count changed** in any of the 54 paired neuronal tables (`tables/a13/neuronal_unchanged_check.tsv`).

**The Drop-seq stratum fails its own control**: oligodendrocyte precursors are depleted only 7.5-fold (5.8 to 9.6) with the custom team's labels and 5.7-fold (4.6 to 7.0) with F2's, and astrocytes 12-fold (9.3 to 16) with F2's. At about 300 genes per nucleus the classifier calls some neurons precursors. Drop-seq microglia pass (20-fold with the custom labels, lower limit 14; 17-fold with F2's, lower limit 12.5). Drop-seq results are therefore a description, not a test.

### 5.2 Paired comparison: relative capture per subclass (primary)

10x, 26 paired units, 21 donors (F5 `headline_paired_subclass.tsv`, source `cus`, QC `g300`, stratum `10x`):

| Subclass | Unsorted share of neurons | Nuclei, sorted / unsorted | Relative capture | 95% t interval | 95% jackknife | Verdict | Absolute capture at most |
|---|---|---|---|---|---|---|---|
| **Chandelier** | 1.1% | 599 / 625 | **0.34** | 0.26 to 0.44 | 0.25 to 0.46 | **depleted** | 0.30 |
| Sncg | 1.2% | 1,316 / 661 | 0.68 | 0.53 to 0.88 | 0.50 to 0.92 | captured | 0.60 |
| Pax6 | 0.6% | 671 / 346 | 0.70 | 0.55 to 0.88 | 0.54 to 0.91 | captured | 0.62 |
| Vip | 6.6% | 6,528 / 3,490 | 0.71 | 0.63 to 0.81 | 0.60 to 0.84 | captured | 0.63 |
| Sst | 5.0% | 5,124 / 3,013 | 0.75 | 0.66 to 0.86 | 0.64 to 0.89 | captured | 0.67 |
| Lamp5 | 3.0% | 3,525 / 1,650 | 0.91 | 0.82 to 1.00 | 0.82 to 1.01 | captured | 0.81 |
| Pvalb | 7.2% | 9,158 / 4,259 | 0.95 | 0.88 to 1.02 | 0.87 to 1.03 | captured | 0.84 |
| L6b | 3.1% | 3,979 / 1,684 | 0.98 | 0.91 to 1.06 | 0.90 to 1.07 | captured | 0.87 |
| Lamp5 Lhx6 | 1.3% | 1,621 / 717 | 0.99 | 0.88 to 1.11 | 0.88 to 1.11 | captured | 0.88 |
| L2/3 IT | 34.1% | 42,577 / 18,934 | 1.00 (reference) | 0.94 to 1.07 | (reference) | captured | 0.89 |
| L5 IT | 10.1% | 13,497 / 5,833 | 1.01 | 0.95 to 1.08 | 0.96 to 1.07 | captured | 0.90 |
| L5 ET | 0.3% | 499 / 195 | 1.04 | 0.74 to 1.48 | 0.73 to 1.48 | captured | 0.93 |
| L4 IT | 14.2% | 17,570 / 7,701 | 1.05 | 0.97 to 1.14 | 1.00 to 1.11 | captured | 0.93 |
| L6 CT | 3.1% | 4,124 / 1,695 | 1.07 | 0.97 to 1.18 | 0.98 to 1.16 | captured | 0.95 |
| L6 IT | 5.6% | 7,998 / 3,153 | 1.09 | 1.01 to 1.18 | 1.01 to 1.18 | captured | 0.97 |
| L6 IT Car3 | 1.7% | 2,336 / 960 | 1.12 | 0.97 to 1.29 | 0.97 to 1.29 | captured | 1.00 |
| L5/6 NP | 1.6% | 2,354 / 931 | 1.13 | 0.97 to 1.31 | 0.99 to 1.28 | captured | 1.00 |
| Sst Chodl | 0.2% | 173 / 84 | | | | not assessable | |

How to read it. *Captured* means the interval lies above one half; *depleted* means it lies below one half. *Absolute capture at most* is the most of a subclass the sort can have kept if the best-captured subclass was kept entirely; it overstates loss, because the largest of many noisy estimates runs high.

- **Chandelier cells were captured at about a third of the rate of the median subclass.** At supertype level the loss sits in Chandelier_1 (0.23 [0.17, 0.33], depleted); Chandelier_2 is 0.62, inconclusive.
- **Sncg, Pax6, Vip and Sst were captured at 0.68 to 0.75**: each clearly below even capture (BH q ≤ 0.017) but within the twofold margin. Inhibitory neurons as a whole: 0.79 [0.75, 0.82].
- **Every excitatory subclass was captured evenly**, 0.98 to 1.13.
- **Robustness** (F5 section 2): no verdict changes under three other summary references, at 500 genes, or with a subclass-probability cut of 0.5 (one exception: Sncg's two intervals disagree at 500 genes). Frontal units alone (15 donors): chandelier 0.34 [0.26, 0.45]. With each subclass in turn as the single reference, chandelier stays depleted against 10 of 16 references and becomes inconclusive (0.30 to 0.50) against the five other under-captured interneurons and the noisy L5 ET.
- **Classifier confidence** does not differ between fractions for any subclass (mean bootstrap probability within ±0.012); chandelier 0.997 sorted, 0.996 unsorted.

### 5.3 The same with other labellings

10x, 21 donors, 26 units, 95% t intervals (F5 `REPORT.md` section 2; `headline_paired_subclass.tsv`):

| Subclass | Custom MapMyCells (primary) | F2 MapMyCells, every nucleus | fable5.1 fine | clawbio fine |
|---|---|---|---|---|
| Chandelier | **0.34 (0.26 to 0.44) depleted** | **0.35 (0.27 to 0.45) depleted** | no such label | no such label |
| Pvalb | 0.95 (0.88 to 1.02) | 0.95 (0.89 to 1.01) | 0.85 (0.79 to 0.90) | 0.87 (0.82 to 0.92) |
| Vip | 0.71 (0.63 to 0.81) | 0.72 (0.63 to 0.82) | 0.69 (0.58 to 0.82) | 0.70 (0.61 to 0.81) |
| Sst | 0.75 (0.66 to 0.86) | 0.76 (0.67 to 0.87) | 0.76 (0.67 to 0.86) | 0.74 (0.65 to 0.85) |
| Sncg | 0.68 (0.53 to 0.88) | 0.70 (0.55 to 0.89) | no such label | 0.65 (0.51 to 0.83), estimators disagree (InN ADARB2) |
| Lamp5 | 0.91 (0.82 to 1.00) | 0.91 (0.82 to 1.00) | 0.89 (0.84 to 0.95) | 0.89 (0.81 to 0.99) |
| Excitatory subclasses | 0.98 to 1.13 | 0.99 to 1.15 | 1.03 to 1.11 (L5/6 NP 1.53) | 1.00 to 1.15 |

- **F2 repeats the primary result in every subclass**, on every nucleus including the 7% the custom team's QC removed. It is not an independent check: same tool, same reference, and 99.5% of the custom team's chandelier calls are chandelier in F2's labels too.
- **The curated labellings have no chandelier label; they fold chandelier cells into Pvalb** (fable5.1 80% of sorted and 92% of unsorted custom-chandelier nuclei; clawbio 83% and 92%). Folding a subclass at 0.34 into one at 0.95 in the unsorted proportions 1.1 : 7.2 predicts 0.87 for the merged group; fable5.1 measures 0.85 and clawbio 0.87. Consistent with the chandelier loss, but they cannot confirm it by name.

### 5.4 Drop-seq, the null, and which subclasses are present

- **Drop-seq** (54 units, 32 donors; description only, its control failed): chandelier 0.60 [0.49, 0.74], inconclusive; Pax6 0.74, Vip 0.78, Sst 0.84; every other subclass 0.86 to 1.13. Same direction as 10x, weaker; the strata differ for chandelier (BH q = 0.014), so they are not combined. Label error at about 300 genes per nucleus would attenuate a real depletion (inferred, not shown).
- **The null** (two unsorted libraries of one unit against each other): no 10x unit has two unsorted libraries, so the primary stratum has no null. In 18 Drop-seq units (15 donors) every subclass lies between 0.77 and 1.21 and no interval excludes 1; chandelier 0.90 [0.65, 1.25].
- **Presence** (each donor thinned to 1,000 neurons, 100 draws; F5 `presence_subclass_10x.tsv`): coverage 0.93 (jackknife 0.89 to 0.97), Jaccard index of the two subclass lists 0.92 (0.88 to 0.95). The one subclass found on the unsorted side only is chandelier (present in 100% of unsorted draws, 20% of sorted). Read this as "below the presence threshold after thinning", not "missing": 599 sorted nuclei carry the label.

### 5.5 Against the pool, and why the pool alone misleads

Matched design: frontal × 10x; controls GSE243292 (15 donors), GSE284141 (16) and GSE303823 (16); treated: GSE263468's NeuN-sorted frontal 10x nuclei (20 donors); GSE263468's own unsorted fraction (17 donors) shown beside and withheld from the controls. With three controls the smallest attainable rank p-value is 0.25, so no significance is claimed (F5 section 4; `known_answer_frontal_10x_subclass_vs_paired_10x.tsv`).

| Subclass | Sorted vs unsorted studies, log2 (95% donor interval) | GSE263468's own unsorted, same contrast | Placebo range | Paired estimate, log2 | Reading |
|---|---|---|---|---|---|
| Sst Chodl | −1.81 (−2.60 to −1.02) | −1.07 | −0.80 to 1.35 | not assessable | study effect (F5) |
| **Chandelier** | **−1.59 (−2.05 to −1.13)** | **−0.05** | −0.51 to 0.25 | **−1.57** | **sort effect** |
| L5 ET | −1.40 (−2.24 to −0.56) | −1.46 | −0.75 to 1.04 | +0.06 | study effect (F5) |
| Pax6 | −1.35 (−1.76 to −0.94) | −0.95 | −0.33 to 0.29 | −0.52 | study effect (F5) |
| Sncg | −1.19 (−1.74 to −0.63) | −0.72 | −1.01 to 0.95 | −0.56 | study effect (F5) |

- **Chandelier's flag reflects the sort**: the sorted fraction sits 1.59 log2 below the unsorted studies while the study's own unsorted fraction sits at −0.05, so the gap is the gate's; it matches the paired estimate (−1.57).
- **The other four flags reflect the study**: GSE263468's own unsorted fraction deviates the same way.
- **Known-answer score**: the pool calls 5 subclasses lower beyond the margin; the paired design calls 1 depleted: 1 true positive, 4 false positives, no misses. Pool deviations correlate with the paired estimates at Pearson 0.64 (Spearman 0.47) over 17 subclasses.
- **Why**: study effects are about three times the gate effects. The median absolute deviation of GSE263468's unsorted fraction from the pool (a pure study effect) is 0.42 log2, the median placebo deviation 0.42, and the median absolute gate effect in the paired comparison 0.13. Within GSE263468, the unpaired contrast correlates 0.99 with the paired one: what misleads is the difference between studies, not the lack of pairing.
- **For other NeuN-sorted datasets**: against three unsorted studies, a pool comparison would have found this study's one real loss and reported four false ones, and nothing in that design alone separates them. The internal control is what tells them apart.

### 5.6 By pathology group (an estimate, not a test)

10x; 7 low, 6 intermediate, 8 high-pathology donors; log2 relative capture, 95% t interval (F5 `pathology_subclass_10x.tsv`):

| Subclass | Low | Intermediate | High | High minus low (BH q) |
|---|---|---|---|---|
| Chandelier | −1.35 (−1.80 to −0.89) | −1.18 (−2.37 to 0.00) | −2.06 (−2.68 to −1.44) | −0.65 (−1.35 to 0.05), q 0.33 |
| Vip | −0.37 (−0.66 to −0.07) | −0.17 (−0.38 to 0.04) | −0.83 (−1.22 to −0.44) | −0.40 (−0.85 to 0.04), q 0.33 |
| Sncg | −0.29 (−0.58 to 0.00) | −0.17 (−0.53 to 0.20) | −1.08 (−2.05 to −0.12) | −0.73 (−1.71 to 0.24), q 0.41 |
| Pax6 | −0.31 (−0.87 to 0.24) | 0.00 (−0.39 to 0.40) | −1.08 (−1.77 to −0.40) | −0.71 (−1.51 to 0.09), q 0.33 |
| Sst | −0.52 (−0.91 to −0.13) | −0.19 (−0.64 to 0.27) | −0.47 (−0.85 to −0.09) | 0.11 (−0.38 to 0.60), q 0.77 |
| Pvalb | −0.13 (−0.29 to 0.03) | 0.03 (−0.06 to 0.11) | −0.10 (−0.38 to 0.17) | 0.09 (−0.20 to 0.39), q 0.73 |

Chandelier, Vip, Sncg and Pax6 are captured less in high-pathology donors (chandelier about 2^−2.06 = 0.24 there), in the same direction with all four labellings. No difference survives correction (the only one that does is L5 IT, +0.25, q 0.043, towards better capture). This matches the reported fall of NeuN staining with pathology (Gabitto 2024, via R3), which is an inference. If real, interneuron loss in high-pathology donors would be overstated in NeuN-sorted data.

### 5.7 The label-free check

F8 (`fasttrack/neighbourhood/REPORT.md`; every parameter fixed in its `RULES.md` before any embedding existed, with one amendment and two post hoc addenda, each written before what it governs was computed). Every result above rests on labels, which inherit labelling error and cannot see a loss inside a subclass. By spec 7.11, "missed by the sort" may be said only when a check that uses no labels agrees.

**What F8 did.** It took the same 179,580 10x neurons as F5 (123,649 sorted, 55,931 unsorted; 26 paired units, 21 donors; counts equal to F5's in every unit and fraction) and embedded both fractions together without labels: 3,000 variable genes, with the 3,286 marker genes of the off-target classes and RBFOX3 left out; 30 principal components; Harmony on donor, not on library. It then built Milo-style neighbourhoods (k = 100 primary, k = 50 second), tested each for sorted against unsorted abundance within unit (a Mantel–Haenszel ratio over units, delete-one-donor jackknife, spatial FDR below 0.1), ran five shuffles of the fraction labels within unit, and only then named neighbourhoods by their cells' labels: a subclass "dominates" a neighbourhood if it holds at least 70% of its cells. Relative capture is that of the median neighbourhood a subclass dominates, against the median neighbourhood overall: the label-free counterpart of F5's median subclass. Four embeddings: E1 its own (primary); E2 the custom team's Harmony embedding; E3 Harmony on unit instead of donor; E4, added post hoc, E1's pipeline after thinning every nucleus to at most 1,000 counts. Read before any label: the two fractions of a unit mix in every embedding (median mixing score 0.949 in E1, where 1 is random; F8 `milo/diagnostics.json`).

![Figure 8](figures/fig8_neighbourhood.png)

*Figure 8. The label-free neighbourhood check (F8), GSE263468, 10x, 26 paired units, 21 donors. (a) Chandelier cells. Black: F5's label-based relative capture (diamond; bar the 95% t interval, line the jackknife). Red: F8's relative capture of the median chandelier-dominated neighbourhood in each embedding and neighbourhood size, with its delete-one-donor jackknife interval, which runs too narrow (see text); filled where F8's rule 35 says "agrees, beyond the margin", open where it says "agrees in direction" or "does not agree". The asterisk marks E2 at k = 50: its estimate is 0.27, but only 17 of its 37 chandelier-dominated neighbourhoods pass the spatial FDR, short of the rule's half. Grey ticks: the same summary in each of five shuffles of the fraction labels within unit. Dashed: the twofold margin; dotted: even capture. (b) Per unit, how much deeper the unsorted library is than the sorted one (log2 ratio of counts per nucleus; shaded: the five units whose sorted library is deeper) against the log2 capture of the nuclei in E1's 16 "loss groups" pooled (blue) and of chandelier nuclei by label (red, area by nuclei). Dashed: the twofold margin. (c) Relative capture per subclass: F5 (labels; black, 95% t interval), F8's E1 (orange) and E4, counts capped at 1,000 (blue), median dominated neighbourhood with jackknife interval, k = 100. Neighbourhoods named by the custom team's per-cell MapMyCells labels. Sources: F8 labels/chandelier_verdict.tsv, labels_cap/chandelier_verdict.tsv, labels/shuffle_labels.tsv, labels_cap/shuffle_labels.tsv, labels/loss_groups_by_unit_depth.tsv, labels/chandelier_by_unit_depth.tsv, labels/subclass_summary.tsv, labels_cap/subclass_summary.tsv; F5 headline_paired_subclass.tsv.*

**Chandelier cells: the label-free check agrees, so they were missed by the sort.** (F8 `labels/chandelier_verdict.tsv`, `labels_cap/chandelier_verdict.tsv`; F5 `headline_paired_subclass.tsv`.)

| Analysis | Chandelier-dominated neighbourhoods | Depleted (spatial FDR < 0.1) | Relative capture, median neighbourhood (jackknife) | F8 rule 35 |
|---|---|---|---|---|
| **E1, own embedding, Harmony on donor, k = 100 (primary)** | 19 | 18 | **0.29 (0.23 to 0.38)** | **agrees, beyond the margin** |
| E1, k = 50 (second size) | 34 | 30 | 0.39 (0.29 to 0.52) | agrees in direction |
| E2, custom team's embedding, k = 100 | 32 | 28 | 0.31 (0.23 to 0.43) | agrees, beyond the margin |
| E3, Harmony on unit, k = 100 | 20 | 20 | 0.35 (0.28 to 0.45) | agrees, beyond the margin |
| E4, counts capped at 1,000, k = 100 (post hoc) | 29 | 29 | 0.34 (0.26 to 0.45) | agrees, beyond the margin |
| F5, labels, paired (for comparison) | | | 0.34 (t interval 0.26 to 0.44) | depleted |

- **Spec 7.11's condition is met.** F8's rule 35, fixed in advance, asks that E1 at k = 100 agree and that E1 at k = 50 and E2 at k = 100 each agree at least in direction; all three do, the primary beyond the twofold margin. The four other analyses give 0.31 to 0.39. Of the eight in Figure 8a, two agree only in direction (E1 and E4 at k = 50: 0.39 and 0.47), and one, E2 at k = 50, "does not agree" by the rule's count of significant neighbourhoods although its estimate is 0.27 (0.18 to 0.42); E2's test is anti-conservative (F8 section 3).
- **Chandelier cells are a population of their own, not a scatter of mislabelled cells**: 1,153 of the 1,159 nuclei in E1's depleted chandelier-dominated neighbourhoods carry the chandelier label (F8 `REPORT.md` section 1).
- **The depletion does not follow library depth.** Per unit, chandelier capture is unrelated to how much deeper one library was than the other (Spearman 0.13, p = 0.54, 26 units), and chandelier cells are depleted in 4 of the 5 units whose sorted library is the deeper one (F8 `labels/chandelier_by_unit_depth.tsv`; Spearman from F8's `actions_reasons_log.txt`; Figure 8b, red).
- **Under the shuffle control the same summary sits near 1**: 0.90 to 1.12 for the plain estimate (E1 and E4, 10 shuffles; F8 `labels/chandelier_summary_calibration.tsv`), 0.73 to 1.61 for the jackknife estimate (30 shuffles of E1 to E3; `labels/shuffle_labels.tsv`), and no chandelier neighbourhood depleted in any shuffle.
- **The intervals run too narrow.** In the shuffles, 8 of 30 jackknife intervals for this summary exclude 1, against about 1.5 expected: a delete-one-donor jackknife of a median over neighbourhoods jumps when a deletion changes which neighbourhood is the median (F8 `labels/chandelier_summary_calibration.tsv`, `labels/shuffle_labels.tsv`). So read the result as **chandelier capture of about 0.3 to 0.4, against a null of about 0.9 to 1.1**, not as an exact 95% interval.

**No loss inside any other subclass once library depth is removed.**

- In E1 at k = 100, 257 neighbourhoods inside subclasses F5 called "captured" were depleted beyond the margin. They form 16 groups spanning Vip, Pvalb/Sst, L2/3 IT, L4 IT, L5 IT, Lamp5/Sncg, L6b, L5/6 NP, L6 IT, L6 CT and Lamp5 Lhx6, and 10 of the 16 "replicate" by F8's rule 36 (F8 `labels/loss_groups.tsv`).
- **They are an axis of counts per nucleus, not missing cells.** Their nuclei carry 1.3 to 4 times the counts and genes of nuclei of the same subclass elsewhere, in both fractions, with the same glial-marker share and similar RBFOX3 (F8 `labels/describe_groups.tsv`). Within units, unsorted nuclei typically carry more counts at every quantile (median log2 ratio over units 0.29 at the 10th percentile, 0.43 at the 90th; F8 `labels/quantile_shift_unit_subclass.tsv`). Per unit, the groups' capture falls as the unsorted library gets deeper relative to the sorted one (Spearman −0.91, 26 units, p = 9e−11), and **reverses in the five units whose sorted library is deeper, where the groups are enriched in the sorted fraction** (+0.04 to +0.57 log2; F8 `labels/loss_groups_by_unit_depth.tsv`; Figure 8b, blue). A real loss of the RNA-richest nuclei at the gate would not reverse with library depth.
- **E4 removes the depth axis**: after thinning 97% of nuclei to at most 1,000 counts, F8 finds **no candidate neighbourhood at k = 100** (4 at k = 50), and only 23% of the former group nuclei lie in any depleted neighbourhood, against 13% of all nuclei. Chandelier cells stay depleted (29 of 29 neighbourhoods, 0.34). E4 is also the one embedding that passes F8's shuffle rule: no falsely depleted or enriched neighbourhood in any of five shuffles (F8 `milo_cap/diagnostics.json`; `REPORT.md` section 2).
- What E4 cannot see is a sub-state that differs from the rest of its subclass only in total RNA content: in this design such a loss is confounded with library depth (section 6).

**Sncg, Pax6, Vip and Sst reappear, with depth removed, as a modest shortfall** (median dominated neighbourhood, jackknife interval, k = 100; F8 `labels/subclass_summary.tsv`, `labels_cap/subclass_summary.tsv`; F5 `headline_paired_subclass.tsv`; Figure 8c):

| Subclass | F5, labels (t interval) | F8 E1, own embedding | F8 E4, counts capped | E4 neighbourhoods depleted / dominated |
|---|---|---|---|---|
| Sst | 0.75 (0.66 to 0.86) | 0.79 (0.64 to 0.99) | 0.75 (0.64 to 0.87) | 71 / 246 |
| Vip | 0.71 (0.63 to 0.81) | 1.00 (0.86 to 1.17) | 0.85 (0.75 to 0.96) | 35 / 296 |
| Sncg | 0.68 (0.53 to 0.88) | 0.99 (0.80 to 1.22) | 0.78 (0.61 to 0.99) | 4 / 49 |
| Pax6 | 0.70 (0.55 to 0.88) | 0.82 (0.60 to 1.11) | 0.82 (0.65 to 1.02) | 3 / 13 |
| Pvalb | 0.95 (0.88 to 1.02) | 1.22 (1.11 to 1.34) | 0.99 (0.93 to 1.05) | 4 / 386 |

- In E4 all four fall at 0.75 to 0.85: below 1, inside the twofold margin, as in F5. Sst matches F5; Sncg's and Pax6's intervals contain F5's value; Vip's (0.75 to 0.96) lies just above F5's 0.71. In E1 the depth axis splits Vip and Sncg into depleted and enriched parts, so their median neighbourhood sits near 1.
- The other subclasses in E4: every excitatory subclass 0.98 to 1.22, Pvalb 0.99, Lamp5 0.96. Lamp5 Lhx6 comes out at 0.80 (0.69 to 0.93), against 0.99 in F5 and 1.09 in E1: within the margin, and not flagged by F8.

**Does NeuN predict the loss? (spec 7.8).** F8's report lists the marker prediction as not done; F6 did it (section 5.8). Across the 17 assessable subclasses, RBFOX3 does not significantly predict capture (Spearman 0.35, one-sided permutation p = 0.083; F6 `rbfox3_vs_capture.tsv`), but chandelier cells, the one subclass the sort missed, have the lowest RBFOX3 of the 18 neuronal subclasses, about 5.5-fold below the average subclass (F6 `rbfox3_by_subtype.tsv`). RBFOX3 is transcript, not the NeuN protein the gate saw.

**Limits** (F8 `REPORT.md` sections 5 and 6).

- **Not fully label-free.** The neuron set is the custom team's MapMyCells broad class, and neighbourhoods are named by labels at the 70% threshold; only the embedding and the tests use no labels.
- **The intervals are narrow**, as above; F8's shuffle rule (at least 4 of 5 shuffles with no significant neighbourhood) fails for E1 to E3, so their counts of significant neighbourhoods are flagged and the verdicts rest on effect sizes.
- **Mechanism.** Whether the gate excluded chandelier nuclei or they were lost to fragility during sorting is not shown; either way the sort missed them. The comparator is GSE263468's own unsorted preparation, not tissue.
- **Not done**: the across-study half of spec 7.7 (mapping onto an embedding of unsorted studies), the 500-gene QC variant, Drop-seq, a doublet filter, and a second integration method (E2 is also Harmony).

### 5.8 NeuN and the cell types: RBFOX3 (the gene that encodes NeuN) across classes and subclasses

F6 (`fasttrack/profiles/REPORT.md`, section 5). Mrinal's question: how does NeuN relate to neurons and to the other cell types? The gate selects on NeuN protein; what can be measured here is its transcript, RBFOX3. **Transcript is not protein**: the one study that measured both in the same nuclei found them inversely related (Chung 2021, via spec 7.8 and R3 4.5), so everything below is a prediction about types, not a measurement of what the sorter saw. RBFOX3 passes both of F6's detection floors in every study, including GSE263468 (669 CPM in its unsorted neurons against 255 to 462 elsewhere), so it is not one of GSE263468's under-counted genes.

![Figure 6a](figures/fig6a_rbfox3_by_class.png)

*Figure 6a. RBFOX3 transcript by broad class in unsorted nuclei. Left: the share of nuclei with any RBFOX3 count when each nucleus is thinned to a common depth of 1,000 counts (log scale). Right: the class's pooled RBFOX3 (CPM) as a fold below all neurons of the same study (log scale; dotted line: equal to all neurons). One open marker per 10x source with at least 30 nuclei of the class (GSE263468's unsorted fraction, GSE243292, GSE303823, GSE284141, GSE138852, GSE287652), bar: the median. Classes from the custom team's curated `cell_state`, read through A13's tables. The chandelier subclass (shaded row; four frontal studies) is placed among the classes for comparison; its fold below all neurons is not tabulated by F6 for subclasses. Sources: F6 rbfox3_by_class.tsv, rbfox3_by_subtype.tsv.*

**RBFOX3 transcript is neuronal** (F6 `rbfox3_by_class.tsv`; medians over the 10x sources, custom team's labels):

| Class | Nuclei | Fold below all neurons (pooled CPM) | Nuclei with any RBFOX3 at 1,000 counts |
|---|---:|---|---|
| Excitatory neurons | 148,835 | 0.93 (above the neuronal mean) | 27% (22% to 47%) |
| Inhibitory neurons | 55,965 | 1.5 | 22% (15% to 32%) |
| *Chandelier cells (a neuronal subclass)* | | *about 7 (4 to 12)* | *5%* |
| Endothelial | 4,741 | 5.9 (3.6 to 24) | 3.5% (1.6% to 12%) |
| Mural | 4,018 | 10 (2.5 to 263) | 2.4% (0% to 11%) |
| Microglia | 21,355 | 11 (3.4 to 34) | 3.1% (1.4% to 6.7%) |
| Astrocytes | 49,686 | 17 (9.7 to 47) | 1.7% (0.7% to 2.6%) |
| Oligodendrocytes | 164,934 | 18 (9.6 to 46) | 1.5% (0.8% to 2.4%) |
| Oligodendrocyte precursors | 24,699 | 20 (6.4 to 68) | 1.2% (0.6% to 3.6%) |

Values and ranges as tabulated in F6 `REPORT.md` section 5.3 from `rbfox3_by_class.tsv` (range over sources in brackets).

- **Glia sit a median 17- to 20-fold below neurons**, and 1% to 3% of glial nuclei show any RBFOX3 count at 1,000 counts, against 22% to 27% of neurons. Microglia and vascular cells sit 6- to 11-fold below. SEA-AD's per-cell labels give the same picture (glia 10- to 16-fold below, vascular and myeloid 6- to 9-fold).
- **No non-neuronal class carries RBFOX3 often enough to suggest a NeuN-positive population.** The low, non-zero glial values are what ambient neuronal RNA in an unsorted suspension would give (F6's reading).
- **Chandelier cells are the one neuronal subclass in the non-neuronal range.** Their detection at 1,000 counts (5%) lies between microglia and endothelial cells and below every other neuronal subclass (Pvalb 17%).

**By neuronal subclass** (unsorted nuclei only, four frontal 10x studies; F6 `rbfox3_by_subtype.tsv`). The score is the median over the four studies of log2(CPM + 1), centred on each study's mean over neuronal subclasses. **The ranking rule predates F5's result**: F6's code was written at 11:59 UTC and its ranking rule at 13:00:20 UTC, before F5's capture result existed (13:01:20 UTC), and F6 first opened an F5 output at about 13:35 UTC (F6 section 5.1).

| Rank (of 18) | Subclass | RBFOX3 score (range over 4 studies) | Nuclei with any RBFOX3 at 1,000 counts (range) | Relative capture (F5, 10x) |
|---|---|---|---|---|
| 18 | **Chandelier** | **−2.45 (−3.29 to −1.76)**, about 5.5-fold below the average subclass | 3.8% to 6.0% | **0.34**, depleted |
| 17 | Pvalb | −0.77 (−1.04 to −0.43) | 11.6% to 20.8% | 0.95, captured |
| 16 | Sst Chodl | −0.72 (−0.80 to −0.38) | | not assessable |
| 15 | Vip | −0.30 (−0.38 to −0.17) | | 0.71, captured |
| 13 | Sst | −0.22 (−0.31 to −0.05) | | 0.75, captured |
| 11 | Pax6 | −0.11 (−0.40 to 0.04) | | 0.70, captured |
| 9 | Sncg | +0.33 (−0.07 to 0.59) | | 0.68, captured |
| 8 | L2/3 IT | +0.43 (0.39 to 0.53) | 25.2% to 46.6% | 1.00 (reference) |

The per-study subclass values correlate at Spearman 0.85 to 0.93 between every pair of studies (`tables/rbfox3_rank_consistency.tsv`).

![Figure 6b](figures/fig6b_rbfox3_vs_capture.png)

*Figure 6b. The gate's marker beside the capture. Each point is a SEA-AD neuronal subclass. x: F6's RBFOX3 score in unsorted nuclei (log2 CPM centred on the mean neuronal subclass; median over four frontal 10x unsorted studies, horizontal bar the range). y: F5's log2 relative capture by the NeuN sort (10x, paired, 21 donors), vertical bar the 95% t interval. Shaded band: within twofold of even capture; dashed line: F5's twofold margin. Filled: depleted by F5's rule. Sst Chodl has no capture estimate and is not drawn. Box: F6's prespecified rank test. Caveat: RBFOX3 transcript is not NeuN protein (Chung 2021 found them inversely related in the same nuclei). Sources: F6 rbfox3_by_subtype.tsv, rbfox3_vs_capture_by_subclass.tsv, rbfox3_vs_capture.tsv.*

**The prespecified test: does RBFOX3 predict capture?** (spec 7.8; F6 `rbfox3_vs_capture.tsv`, `rbfox3_vs_capture_by_subclass.tsv`). Rank correlation across subclasses between the RBFOX3 score and F5's log2 relative capture, predicted positive. The permutation test over subclasses tests the hypothesis itself; the joint donor bootstrap and the jackknife over GSE263468's 23 donors show how much the estimate moves with the donors sampled.

| Subclasses | Spearman | One-sided permutation p | Donor bootstrap 95% | Jackknife 95% | Leave one subclass out |
|---|---|---|---|---|---|
| **All 17 assessable** | **0.35** | **0.083** | 0.24 to 0.57 | 0.04 to 0.67 | 0.22 to 0.51 |
| Without chandelier (16) | 0.22 | 0.20 | 0.08 to 0.48 | −0.16 to 0.60 | 0.11 to 0.40 |
| Interneurons (8) | 0.38 | 0.18 | 0.26 to 0.71 | 0.08 to 0.69 | 0.07 to 0.64 |
| Interneurons without chandelier (7) | 0.07 | 0.45 | −0.11 to 0.57 | −0.39 to 0.53 | −0.37 to 0.43 |
| Excitatory (9) | −0.25 | 0.75 | −0.63 to 0.27 | −1.32 to 0.82 | −0.38 to 0.07 |
| All 17, score built without GSE263468 (no shared donors) | 0.39 | 0.060 | 0.24 to 0.58 | 0.15 to 0.63 | 0.27 to 0.56 |

- **The prespecified test is positive in direction but does not reach significance**: Spearman 0.35 over 17 subclasses, one-sided p = 0.083. A rank correlation this size arises by chance about one time in twelve.
- **Chandelier cells carry it.** Without them the rank association is 0.22 (p = 0.20), and within interneurons it vanishes (0.07). That is also why the Pearson correlation, which rewards one extreme point, is strong (0.79, p = 0.007; not the prespecified statistic).
- **Pvalb is the exception that keeps the ranking from explaining capture**: second-lowest in RBFOX3 (score −0.77), captured at 0.95. The modest shortfall of Sncg, Pax6, Vip and Sst (0.68 to 0.75) is not explained by this transcript either (Sncg ranks 9th).
- **Status for other datasets** (F6, per spec 7.8): the marker counts as validated only if it predicts capture here, and on the prespecified test it does not. For other NeuN-sorted datasets it is supporting evidence at most, for the one extreme subclass. "RBFOX3 transcript about 5-fold below the neuronal mean" as a flag for loss is a hypothesis with one supporting case.

![Figure 6c](figures/fig6c_rbfox3_sorted_vs_unsorted.png)

*Figure 6c. Within a type, does the sort keep RBFOX3-higher nuclei? GSE263468, 26 paired 10x units: for each SEA-AD neuronal subclass (red: inhibitory, blue: excitatory) and each glial class with at least 10 paired donors, the donor-paired mean log2 ratio of RBFOX3 (CPM) in NeuN-sorted against unsorted nuclei, with its 95% t interval; right: donors in which the sorted nuclei were higher, of donors with at least 10 nuclei of the group in both fractions. Source: F6 rbfox3_sorted_vs_unsorted.tsv.*

**NeuN-sorted against unsorted nuclei of the same type** (F6 `rbfox3_sorted_vs_unsorted.tsv`; description, not interpretation):

- **Sorted chandelier nuclei carry about twice the RBFOX3 transcript of unsorted ones**: pooled 117 against 57 CPM, detection at 1,000 counts 10.1% against 5.3%, donor-paired mean log2 ratio **+0.89 (95% 0.43 to 1.36), higher in 14 of 15 donors**. No other subclass shifts by more than +0.17 (Sst; Vip +0.13 [0.05, 0.22]; Pvalb +0.01). This is consistent with a gate that keeps the NeuN-higher part of a NeuN-low population, and it means the sorted chandelier cells are not a random sample of chandelier cells. It is a transcript, not the protein the gate saw (F6's inference, not tested).
- **Glia in the NeuN-sorted fraction look like glia carrying neuronal ambient RNA, not like neurons or doublets.** Pooled, sorted glia carry about twice the RBFOX3 of unsorted glia (1.7% to 3.8% against 1.0% to 1.5% detection at 1,000 counts), but paired over donors the difference is not consistent (astrocytes −0.44 [−1.55, 0.67], 18 donors; oligodendrocytes −1.34 [−2.95, 0.27], 12 donors), and they remain 14- to 35-fold below neurons. Two small exceptions look partly neuronal: the 140 nuclei that SEA-AD MapMyCells calls precursors in the sorted fraction (12% detection), and about 50 sorted nuclei called vascular. This is consistent with F3's count-based reading (4.4) and with the Drop-seq precursor misclassification F5 found; F3's per-cell statuses, joined to F6's per-nucleus RBFOX3, test it nucleus by nucleus (4.5).

### 5.9 Expression profiles of sorted against unsorted neurons

F6 (`fasttrack/profiles/REPORT.md`, sections 2 to 4; rules fixed in advance in `config/f6_config.json`). Question: does each subclass label mean the same thing in sorted and in unsorted nuclei, and does a subclass's expression profile shift by more than unsorted studies differ among themselves? This is not evidence that the sort was complete: a sort that lost part of every subclass evenly would leave every profile matching. A match means F5's composition result compares like with like.

Method in brief: pseudobulk profiles per subclass, thinned to a common depth of 100,000 counts (20 times), centred Spearman correlation on discriminating genes chosen only from unsorted studies not taking part in the comparison; the floor is the similarity to the nearest *different* subclass between unsorted studies, the ceiling the similarity of two random halves of one fraction's donors; delete-one-donor jackknife intervals.

![Figure 7](figures/fig7_profiles.png)

*Figure 7. Expression profiles of NeuN-sorted against unsorted neurons, subclass by subclass. (a) Within GSE263468 (10x, 26 paired units, 21 donors): similarity of each subclass's sorted profile to its unsorted counterpart (point, 95% delete-one-donor jackknife interval; red inhibitory, blue excitatory), with the floor (grey tick: similarity to the nearest different subclass between unsorted studies) and the ceiling (black tick: two halves of one fraction's donors). (b) Across studies: Δρ, the similarity of sorted GSE263468 neurons to each other frontal 10x study minus that of GSE263468's own unsorted neurons to the same study; red crosses mark comparisons whose verdict is "does not match" (L5 ET has no Δρ: too few unsorted BA9 nuclei). Source: F6 verdicts_by_subtype.tsv (analysis main, primary).*

- **Every label means the same thing on both sides of the sort.** Within GSE263468, all 18 neuronal subclasses in NeuN-sorted nuclei are the reciprocal best match of the same subclass in unsorted nuclei of the same 21 donors, and their similarity sits at the ceiling (positions 0.98 to 1.05 on a floor-to-ceiling scale). No subclass is "matches with a shift". The same holds in Drop-seq (18 of 18) and at ≥ 500 genes.
- **The sort leaves no gene-level mark within the study.** Across 16 subclasses only 3 genes differ between sorted and unsorted nuclei of the same donors by more than unsorted studies differ (1 in chandelier, 2 in Pax6); the same rule flags 1 to 34 genes between random halves of one fraction. The many flags in L5 ET and Sst Chodl (45 to 166 nuclei a side) are fewer than that null gives them. As whole categories, sorted neurons carry slightly more neuronal-ambient (+0.12 log2) and mitochondrial and ribosomal (+0.14) transcript, and no less glial transcript (F6 section 4).
- **Across studies, the failures are study differences, not sort effects.** Against three other frontal studies, sorted GSE263468 neurons are as similar to each study as its own unsorted neurons are (Δρ −0.02 to +0.04 for every subclass). Five subclass-by-study pairs do not match (L5/6 NP, Sncg and Sst against GSE303823; L5 ET against GSE243292, GSE303823 and GSE284141), and they fail identically for the unsorted fraction: GSE303823 contains non-cortical tissue, and L5 ET is not identifiable between unsorted studies either (best match of itself in 2 of 6 directed pairs). Most gene flags across studies (78% to 80%) are differences that GSE263468's unsorted nuclei share.
- **Caveats** (F6 section 7): the labels are the custom team's per-cell MapMyCells subclasses, existing only for nuclei that passed its QC; SEA-AD was built mostly from NeuN-sorted nuclei, so a type the gate loses is thin in the reference too; 891 genes fail the tenfold detection floor in GSE263468 and are excluded everywhere; F6's jackknife replicates use depth-scaled, not thinned, profiles (a stated departure from plan section 4); no synaptic-gene list was available, so non-nuclear ambient is annotated only for mitochondrial and ribosomal genes. Not done: MetaNeighbor and proportionality measures, and a check against F2's labels.

## 6. What these results do and do not show

**The teams' labels are not blind.** The custom, fable5.1 and clawbio pipelines could see the sort column, and their curated labels are smoothed over clusters. Their near-perfect broad-class agreement with the authors (section 3) says nothing about the sort, and a curated label cannot reveal a few off-target nuclei inside a neuronal cluster. Only the per-cell MapMyCells labels (the custom team's and F2's) and our Azimuth labels were made without metadata. The positive test's primary labels are per cell and blind at the classifier; the curated labels serve as checks.

**The blind labellings are not independent of each other.** F2 is the same tool and reference as the custom team's MapMyCells (99.5% of chandelier calls shared). Pan-human Azimuth's training pool contains SEA-AD middle temporal gyrus cells, and GSE263468's authors aligned their clusters with SEA-AD (A13 `training_data/DECISION.md`). SEA-AD itself was built mostly from NeuN-sorted nuclei, so a type a neuronal gate loses is thin in the reference too (spec 7.13). Agreement between these labellings is weaker evidence than agreement between independent methods.

**Cells lost to quality control.** Teams removed 0.6% to 21.6% of a study's nuclei by QC (and up to 54% where clawbio did not load some diagnoses; Table 2.3). Every all-nuclei number counts them as disagreement; every both-labelled number leaves them out. F2 and Azimuth label them. In F5, the custom team's labels exist for 157,350 of 175,399 sorted and 108,618 of 116,824 unsorted 10x nuclei; F2's labels, which cover every nucleus, give the same result. fable5.1's object lacks 19% of the sorted nuclei MapMyCells calls chandelier, against 7% of the unsorted ones (F5).

**The gene gaps in GSE263468.** The authors' count matrix is missing most of the signal of a subset of genes (SNAP25, PLP1, AQP4, CLDN5 and about 3% of the genes Azimuth commonly relies on), because the unspliced part of their spliced-plus-unspliced counts is empty for those genes (Azimuth run README; spec 4.4). F7's pruning rule removed AQP4, PLP1, PDGFRA, CLDN5, ACTA2 and five more from GSE263468's marker panels. Their effect on subclass calls was not measured. F4 attributes several hundred vascular calls on authors' excitatory neurons to these gaps and Drop-seq depth (section 3.4, item 3).

**Drop-seq depth.** GSE263468's Drop-seq libraries hold about 300 genes per nucleus. Per-cell MapMyCells agreement with the authors falls from 0.99 (10x) to 0.84 to 0.85 (Drop-seq); Azimuth's median confidence is 0.77 against 0.97 to 0.99 on 10x; the positive control fails for precursors in Drop-seq. Drop-seq results are description only.

**Region and tissue.** The SEA-AD reference is middle temporal gyrus; GSE263468 is BA9, BA7 and BA17, so area-specific neurons map to the nearest temporal type (F2). GSE303823 contains striatum. GSE284141's deposit is from before its authors' QC.

**What the positive test measures.** Relative capture, not absolute: a loss shared by every subclass is invisible. The unsorted comparator also went through a sorter on a DNA dye and through nuclear isolation and QC, so capture is relative to that preparation, not to tissue. Whether each paired unit is one suspension and one sorting session was not checked against the sample sheet (the paper says each tissue sample went through one FANS run that collected both fractions; Track B note in `COORDINATION.md`).

**Library depth is confounded with the sort in this design.** Each paired unit has one sorted and one unsorted library, so any difference in sequencing depth between the two is also a difference between fractions, and it cannot be corrected without removing the contrast itself (spec 7.7). Within units, unsorted nuclei typically carry more counts at every quantile (median log2 ratio over units 0.29 at the 10th percentile, 0.43 at the 90th), but the ratio runs from −0.77 to +1.95 log2 across units, and in five units the sorted library is the deeper one (F8 `labels/quantile_shift_unit_subclass.tsv`). In F8's first embedding this produced 257 apparently depleted neighbourhoods inside captured subclasses, which tracked the depth ratio per unit (Spearman −0.91) and disappeared once every nucleus was capped at 1,000 counts (section 5.7). Chandelier capture, by contrast, is unrelated to the depth ratio (Spearman 0.13, p = 0.54; F8 `labels/chandelier_by_unit_depth.tsv`). But a real loss of nuclei that differ from the rest of their subclass only in total RNA content would look exactly like a depth artefact, and no analysis here can separate the two. No library-level sequencing metrics were available to confirm the depth reading directly (F8 `REPORT.md` section 5).

**The label-free check is not wholly label-free, and its intervals are narrow.** F8's neuron set is the custom team's MapMyCells broad class, and its neighbourhoods are named by the labels of at least 70% of their cells; only the embedding and the abundance tests use no labels. Its delete-one-donor jackknife of a median over neighbourhoods under-covers: in shuffled data 8 of 30 intervals excluded 1, against about 1.5 expected. Chandelier capture is therefore stated as about 0.3 to 0.4 against a shuffle null of about 0.9 to 1.1, not as an exact interval. F8's shuffle rule failed for three of its four embeddings (at k = 100, up to 4 falsely significant neighbourhoods per shuffle out of about 5,500 in E1 and E3, up to 13 in E2; F8 `milo/diagnostics.json`), so its verdicts rest on effect sizes, not on counts of significant neighbourhoods. Its second embedding (E2) also uses Harmony, so no second integration method was tried (F8 `REPORT.md` sections 1, 3 and 6).

**What was left out.**

- *The mixed model* (crumblr, variancePartition, lme4): not in the project container (job 63971452) and nothing was installed. F5 applied its "both estimators agree" rule to the t and jackknife intervals instead.
- *The calibrations of spec 7.12* (detectable depletion, prediction-interval coverage for the pool, label stability when 10x is thinned to Drop-seq depth): not run, so the pool's margin is twofold by default and carries no significance.
- *A pool comparison for Drop-seq*: impossible, no unsorted Drop-seq study besides GSE263468's own fraction.
- *New cell typing outside GSE263468*: none (Mrinal's decision), so the pool comparison uses the custom team's labels only, and the Tier 2 studies are mapped against the teams' labels only.
- *A subtype-level Jaccard across taxonomies*: not computed; the authors' and the teams' subtypes come from different taxonomies with no crosswalk, so only the transition tables are given at subtype level (F4).
- *F4's bootstrap cross-check and permutation chance floor*: in the skill's design, not run here.
- *F8's across-study half of spec 7.7* (mapping the sorted fraction onto an embedding of unsorted studies), and F8 on Drop-seq, at 500 genes and with a doublet filter: not run.

**Caveats each analysis raised, not covered above.**

- F4's jackknife uses Satterthwaite degrees of freedom (validated by the concordance skill's simulation), not D − 1 as the plan says; the D − 1 interval is in every table (`jk_dm1_*`). Section 7.1.
- The 0.75 verdict line is Hennig's cluster-stability guideline, not a threshold for annotation agreement. The primary interval under-covers for classes above 0.95 when the disagreement sits in a few donors (concordance-skill simulation: 6 of 90 typical scenarios below range, all at J = 0.99 with ICC 0.1).
- GSE138852's unit is the library (two donors each, six libraries): its intervals describe libraries, have at most 5 degrees of freedom, and several upper bounds are clipped at 1. Azimuth may have seen GSE138852 in training (not established); Azimuth was not run on it.
- Pathology groups for GSE138852, GSE284141 and GSE303823 are assumed from clinical diagnosis (F1 `pathology_basis`).
- F2's independence check: splitting GSE263468 into two files changes no more labels than changing the random seed (0.2% at class, 0.8% at subclass, 1.8% at supertype; 5,000 nuclei, cell-level Wilson intervals; F2 `REPORT.md`).
- F7's Scrublet doublet score is weak exactly where it matters (in a NeuN-sorted library almost every simulated doublet is neuron with neuron) and must never be used as a filter; its share flagged ranges from 0.08% to 4.4% between studies, set by Scrublet's per-library threshold.
- clawbio's labels come from its combined object (its seven-study final object did not exist when F1 harvested); F1 checked that the final step does not reassign them.
- The definitive label-to-class tables (A13) have status "proposed"; they await Mrinal's acceptance beyond the three points he decided.

## 7. Methods in brief and provenance

### 7.1 Statistics (fast-track plan, section 4)

The donor is the unit of replication in every interval; nuclei from one donor are not independent.

- **A proportion** (an off-target share, a class's share): ratio estimator over donors, variance from donor-level residuals, effective sample size n_eff = p(1 − p)/variance, deflated for the design degrees of freedom (donors − 1) as Korn and Graubard define it and truncated at the nucleus count. Reported with the Korn-Graubard interval (Clopper-Pearson on n_eff) and the Wilson interval on the same n_eff. With zero observed, the donor-level bound 1 − 0.05^(1/D).
- **Any other statistic** (per-class Jaccard, kappa, ARI, AMI, relative capture, a correlation): delete-one-donor jackknife, pseudo-values θ_i = Dθ − (D − 1)θ_(−i), standard error from their variance, 95% interval with the t quantile, and the leave-one-donor-out range beside it. **Departure (F4):** the jackknife degrees of freedom are Satterthwaite's, not D − 1, because the concordance skill's coverage simulation validated that version; the D − 1 interval is printed beside it. F5 uses D − 1.
- **Per-class Jaccard** J = |A ∩ B| / |A ∪ B| on the same nuclei: Wilson interval on the design-adjusted n_eff (variance corrected for unequal donor sizes, Satterthwaite df) as primary, and the jackknife interval. A class empty on both sides has no value. Verdict at 0.75. The skill's simulation (2,000 replicates per scenario; merge job 63970278): the corrected Wilson interval was within Bradley's range (0.925 to 0.975) in 79 of 90 typical scenarios, under it in 6 and over in 5; the jackknife in 72 and under in 18; the donor bootstrap under-covered (11 of 90 within).
- **Two denominators** for anything that depends on which nuclei are kept: every deposited nucleus, and nuclei in the relevant team's final object (or both labelled, for the mapping).
- **By chemistry** for GSE263468: 10x and Drop-seq separately (F5 does not combine them; F4 gives both and together).
- **F5's relative capture**: per donor, the mean over its units of the difference in centred log-ratio (sorted minus unsorted, 0.5 added to every count), mean over donors, minus the abundance-weighted median over subclasses; 95% t interval over donors (df D − 1) and delete-one-donor jackknife; BH at q = 0.05 on the test against a relative capture of 1/2; verdict only where both intervals agree.
- **No tuning to the answer.** Each analysis fixed its rules before reading the data it affects: F3 `THRESHOLDS.md`, F4 `ANALYSIS_PLAN.md`, F5 `RULES.md`, F7 `PANELS_AND_RULES.md`, F6 `REPORT_thresholds.md`, F8 `RULES.md`. None reports a change after seeing a result, except F8: one amendment (the variable-gene method, after a numerical failure and before any embedding existed) and two post hoc addenda (the description of the loss groups, the depth checks and E4), each written into its `RULES.md` before what it governs was computed and reported beside the prespecified result.
- **F8's neighbourhood test**: per neighbourhood, a Mantel–Haenszel pooled ratio over units of the sorted to the unsorted share of neurons; a delete-one-donor jackknife t test over the donors with cells in it; Milo's spatial FDR (weighted Benjamini–Hochberg), threshold 0.1. Used instead of Milo's edgeR model, which is not in the project container (F8 `REPORT.md` section 4).

### 7.2 Tools and versions

| Tool | Version | Used by |
|---|---|---|
| Pan-human Azimuth (`panhumanpy`) | 1.0.0, model v1 | our Azimuth labels (`code/nemo/azimuth_panhuman/README.md`) |
| Allen MapMyCells (`cell_type_mapper`) | 1.7.5, git `5c49988`; SEA-AD MTG `precomputed_stats.20231120.sea_ad.MTG.h5` (md5 `60ee2e7e…`) | F2 (the custom team ran the same reference file) |
| `celltype-concordance` statistics module | `celltype_concordance_stats.py`, sha256 `5f40f8c6…`, commit `1480b17` (copied unchanged) | F4 |
| Scrublet (scanpy implementation) | scanpy 1.12.5, anndata 0.13.4, h5py 3.16.0 | F7 |
| Project container | R-4.6.0 launcher (`env/`), Python 3.12.3 | all NEMO jobs |
| scanpy, harmonypy, scikit-learn | 1.12.5, 2.1.0, 1.9.1 (in F8's own environment, job 63973321) | F8 |
| Figures | matplotlib 3.11.2, pandas 3.1.1, numpy 2.5.4, run with uv 0.12.0 | this report |

### 7.3 NEMO jobs (Slurm IDs; each analysis's `actions_reasons_log.txt` has the command and outcome of each)

| Analysis | Jobs |
|---|---|
| Pan-human Azimuth | 63930771; 63967094 (failed), 63967178, 63967179 (failed), 63967281 (pilot), 63967922–63967926, 63968465, 63968572, 63968625, 63968668 and 63968669 (cancelled), 63968680 |
| `celltype-concordance` validation | 63970488 (tests: 129 + 54 passed), 63970278 (simulation merge), 63970489 (smoke test on GSE263468) |
| F1 harvest | 63971381 (inspect), 63971500, 63971501 (counts), 63971584 (version 1), 63971750 (version 2, failed its check, not installed), 63972913 (version 2), 63972938 (comparison) |
| F2 MapMyCells | 63971513 (precheck), 63971510 (NeuN-sorted), 63971511 (unsorted), 63971512 (independence), 63971586 (assembly, failed), 63971642 (assembly), 63971711 (cross-check) |
| F4 mapping and concordance | 63971583, 63971657, 63973156 (tests), 63971658 (dry run, failed), 63973157 (run `real_r1`, F1 classes), 63973402 (run `real_r2_a13`, A13 classes: the one reported), 63973452 (microglia readings) |
| F5 positive test | 63971452, 63971680, 63971712, 63972993, 63972994, 63973093; 63973534 (rerun on A13's class tables) |
| F7 marker evidence | 63971690, 63971738–63971741, 63973101, 63973102, 63973148, 63973168 |
| F3 negative test | 63971629, 63971630 (smoke tests), 63971681 (interval simulation), 63973191 and 63973286 (labels and statuses, F1 classes, kept as provisional), 63973395 (labels, A13), 63973433 (statuses with per-cell output, A13), 63973235 and 63973397 (GSE327289), 63973438 (RBFOX3 by status), 63973442 (what moved), tidy and tables 63973204, 63973255, 63973332–63973333, 63973398, 63973434, 63973439–63973440; superseded 63971824, 63973095, 63973193, 63973253, 63973396; 63973544 (status sensitivities: second reference set, 1/99 and 10/90 quantiles; completed, summarised on the Mac by `f3_sensitivity.py` with no further job) |
| F6 profiles and RBFOX3 | 63971431 (inspection), 63971722–63971727 (first pseudobulk pass), 63973082 (pass with F1's labels), 63973083, 63973263, 63973319 (analyses), 63973277, 63973320 (summaries), 63973378 (per-nucleus RBFOX3), 63973401 (RBFOX3 tables and the F5 comparison); 63973256 cancelled before output |
| F8 neighbourhood | 63973321 (environment), 63973324 (input structure; 63973322 cancelled before it ran), 63973406 (embeddings, failed: singular loess, fixed by amendment 1; its chained 63973407 never ran and was cancelled), 63973450 (embeddings E0 to E3), 63973451 (neighbourhoods, tests, shuffles), 63973553 (labels and verdicts), 63973554 (tables), 63973600 (post hoc description of the loss groups), 63973662 to 63973664 (E4: capped embedding, neighbourhoods, labels), 63973666, 63973800 and 63973801 (tables; 63973801 wrote its tables, then failed at a figure that needs E2, harmless) |

### 7.4 Where the scripts are

Every analysis keeps its scripts in its local folder `fasttrack/<folder>/` (copied to NEMO before running) and in `code/` or `scripts/` beside its NEMO results; the Azimuth run's scripts are in `code/nemo/azimuth_panhuman/`. This report's figure scripts are in `report/figures/scripts/` and read only `report/data/`; how to rebuild is in `report/README.md`.
