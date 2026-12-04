# R1: which datasets were sorted, for what, and what the authors say is in them

Research report for the sort-audit spec. Written 2026-11-13 by the R1 research agent. The companion table, one row per series, is `R1-sorted-dataset-inventory.tsv` in this folder.

## What was read, and how

- **NEMO** (read 2026-11-13 over `ssh nemo`; `ls`, `cat`, `head`, `grep` and `zcat` on text files only; nothing written, no data object opened, no job submitted): `data/readme.md`, all 30 `data/<GSE>/background.md`, the `filelist.txt` of the sorted series, `data/GSE129308/GSE129308_Sequencing_metrics.csv.gz`, and under `results/skills_custom/TIER1/` the files `data_prep/GSE263468/{prepare_summary.json, sample_metadata_harmonised.csv, sample_metadata_orig.csv, author_labels_sidecar.csv.gz}`, `tables/00_metadata/cells_by_batch_x_sort.csv` and `tables/07b_final/cell_type_counts_by_sort_fraction.csv`. `data/readme.md` is byte-identical to `datasets_ranking.md` in the repository (same md5).
- **Repository** `FrancisCrickInstitute/CDC26-Proj6-Gamill-Boot`, branch `main`, read with `gh`: `datasets_ranking.md`, `papers/results/INDEX.md`, the context `background.md` of the sorted and nuclei-sorted series, `paper.md` for every study (Methods read in full for the sorted series; searched for FACS, FANS, flow cytometry, sorted, sorting, NeuN+/−, enrichment, depletion, MACS for the rest), `supplement.md`, `ground_truth.md` and `supp_files_index.md` where needed, and two supplementary workbooks (`papers_and_sup/GSE129308/…mmc2.xlsx`, `papers_and_sup/GSE268599/41593_2024_1791_MOESM3_ESM.xlsx`), parsed in memory.
- **GEO** records (public, fetched 2026-11-13 from ncbi.nlm.nih.gov) for the sample-level fields of the sorted series and for the two series without a paper.

Two tables below were computed, not quoted: the fraction-by-label table for GSE263468 and the per-fraction glia percentages for GSE129308. Each says so where it appears, with the file it came from.

Quotes are from the converted `paper.md` files. Superscript markup is flattened (`NeuN<sup>+</sup>` is written NeuN+), and where the conversion lost a minus sign (shown as `�` in the file) it is written −. Line numbers are those of `paper.md` on `main` on 2026-11-13.

No series was classed as sorted from its cell-type composition. Every "sorted" below rests on a sentence in the paper or in GEO.

## Summary

Thirty series are on NEMO under `data/`. Five were sorted or enriched for a cell population before sequencing. Three more passed nuclei through a sorter with a DNA dye only, which selects nuclei and no cell type. The rest describe no sort.

| Series | Sorted for | Method and marker | Where the sort is recorded | Unsorted control in the series | Deposit relative to the authors' cleaning | Cells | Donors |
|---|---|---|---|---|---|---|---|
| GSE263468 | Neurons (NeuN+), next to an "All nuclei" fraction | FANS, NeuN (MAB377), positive | Per cell: `SORT` = `NeuN` / `All Nuclei` (prepared object: `sort_fraction` = `NeuN+` / `All nuclei`) | Yes: 165,074 All nuclei (41 donors) against 259,454 NeuN+ (46 donors) | After | 424,528 | 46 |
| GSE129308 | Neuronal somas (MAP2+), split AT8+ / AT8−; one donor also NeuN+ nuclei | FACS, MAP2 (AB5622) and AT8 (MN1020), positive | Per sample: file name and GSM title suffix | One donor only (6b): 3,555 All nuclei, 7,125 NeuN+, 6,069 MAP2+ | Before | 140,085 | 16 |
| GSE146639 | Microglia | FACS, CD45+ CD11B+ (DAPI−, DRAQ5+), positive | Per sample: GEO `cell type: microglia`; paper | No | Before | 11,775 (Smart-seq2) plus two unfiltered 10x libraries | 14 single-cell (27 with bulk) |
| GSE268599 | NeuN−/OLIG2− nuclei ("astrocyte-enriched") | FANS, NeuN (1B7) and OLIG2 (211F1.1), negative | Paper and GEO protocol text only | No | Before | 1,230,371 | 32 |
| GSE327289 | NeuN−/OLIG2− nuclei, then only the nuclei the authors labelled vascular or immune | FANS as GSE268599, negative; then selection by annotation | Paper; GEO `cell type: brain vascular cells`; file name | No | After, and after cell-type selection | 37,265 | 71 |

Counts in each class (a series can be in more than one):

| Class | Number | Series |
|---|---|---|
| Usable for the negative test | 4 | GSE263468 (NeuN+ fraction), GSE129308, GSE146639, GSE268599 |
| Negative test only in a limited sense (tests the authors' selection, not the sort) | 1 | GSE327289 |
| Usable as the sorted side of the positive test | 4, plus 1 limited | GSE263468 and GSE129308 (neurons), GSE146639 (microglia), GSE268599 (astrocyte-enriched); GSE327289 (vascular, by annotation) |
| Usable in an unsorted pool | 17 | No caveat beyond the usual: GSE263468 (All nuclei fraction), GSE243292, GSE303823, GSE284141, GSE157827, GSE188545. With caveats: GSE272082, GSE147528, GSE138852, GSE287652, GSE308007, GSE293791, GSE175814, GSE186538, GSE295998, GSE288106, GSE202210 |
| Excluded from both tests | 9 | GSE220442 (spatial); GSE278619, GSE345792, GSE233567, GSE240153 (organoid); GSE299277, GSE244209 (bulk, cultured cells); GSE199762 (developmental, non-integer counts); GSE302285 (paediatric epilepsy surgery) |

The five sorted series, the 16 that are pool-only and the nine excluded add up to 30.

---

## Sorted series

### GSE263468: NeuN+ nuclei and "All nuclei" from the same samples (Dharshini et al. 2026)

**The sort.** Positive selection of neuronal nuclei by FANS on NeuN. Both fractions were sequenced and both are in the deposit.

- `paper.md` L52: "For each tissue sample, we collected two single-nucleus suspensions using FANS: one containing all nuclei and one enriched for neurons (NeuN+)."
- `paper.md` L365 (antibody): "NeuN primary antibody was added (mouse anti-NeuN monoclonal antibody, 1:1000, Millipore Sigma, MAB377)", followed by "goat-anti-mouse antibody (Alexa Fluor 647, 1:500) and a nuclear stain (Hoechst 34580; 2,5 μg/ml)".
- `paper.md` L367 (gate): "FANS gating was performed in the following order: FSC height vs. SSC height; SSC area vs. Hoechst fluorescence (bandpass filter 450/50); and Alexa Fluor 647 (bandpass filter 665/30) vs. Hoechst fluorescence. […] Alexa Fluor 647 was used to distinguish neuronal (NeuN+) from non-neuronal nuclei. […] Two populations, all nuclei (Hoechst+) and neuronal nuclei (Hoechst+/NeuN+), were collected." Sorters: "a BD FACSAria II or a Sony SH800".
- The "All nuclei" fraction went through the same sorter with the Hoechst gate only, so it is unselected for cell type but not unsorted in the instrument sense.

**Where it is recorded.**

- Per cell, in the deposited object: `data/GSE263468/background.md` lists obs column `SORT` with "All Nuclei 165,074; NeuN 259,454".
- Per cell, in the team's prepared object: `sort_fraction`, values `NeuN+` (259,454) and `All nuclei` (165,074) (`prepare_summary.json`, and confirmed by the orchestrator).
- Per sample: GEO characteristic `sort` (GSM8192919: "sort: NeuN"); paper Supplementary Data 1, sheet `snRNAseq`, column `FANS SORT`, values `NeuN` and `All Nuclei` (`supp_files_index.md` L56–59).

**Internal control.** Yes, and it is large. From `results/skills_custom/TIER1/data_prep/GSE263468/sample_metadata_harmonised.csv` (243 rows, summed here):

| | Libraries | Nuclei | Donors |
|---|---|---|---|
| NeuN+ | 128 | 259,454 | 46 |
| All nuclei | 115 | 165,074 | 41 |

- 41 of 46 donors have both fractions. Donors 33, 108, 111, 117 and 123 have NeuN+ only.
- 70 of 81 donor-by-region pairs have both (NeuN+ 227,410 nuclei, All nuclei 163,197). 82 of 99 donor-by-region-by-chemistry groups have both (219,188 and 154,983).
- By region: BA9 NeuN+ 179,802 (42 donors), All 108,228 (34); BA7 NeuN+ 41,810 (14), All 30,278 (15); BA17 NeuN+ 37,842 (23), All 26,568 (23).
- By chemistry: 10x v3 NeuN+ 142,824, All 87,526; 10x v2 NeuN+ 32,575, All 29,298; Drop-seq NeuN+ 84,055, All 48,250.
- Nuclei per library range from 57 to 11,522 (median 881).

**What the authors say the sorted fraction contains.** The paper gives no purity figure for the NeuN+ fraction and no composition by fraction. Its only statement is that the fraction is "enriched for neurons". The totals it prints are for both fractions together:

- `paper.md` L52: "The major cell types included 362,224 neurons (282,930 excitatory and 79,294 inhibitory), astrocytes (14,691), microglia (5071), oligodendrocyte precursor cells (OPCs; 5770), oligodendrocytes (36,589), and vascular cells (183)".

The deposit does carry the answer, in the authors' own per-cell labels. Table computed here by joining `author_labels_sidecar.csv.gz` (the team's copy of obs `Major_celltypes`) to `sort_fraction` through the sample suffix of each cell ID; all 424,528 cells matched, and the column totals equal the paper's:

| Authors' label (`Major_celltypes`) | NeuN+ | % of NeuN+ | All nuclei | % of All nuclei |
|---|---|---|---|---|
| Excitatory | 202,816 | 78.17 | 80,114 | 48.53 |
| Inhibitory | 54,418 | 20.97 | 24,876 | 15.07 |
| Astrocytes | 971 | 0.37 | 13,720 | 8.31 |
| Oligodendrocytes | 853 | 0.33 | 35,736 | 21.65 |
| Microglia | 222 | 0.09 | 4,849 | 2.94 |
| OPC | 150 | 0.06 | 5,620 | 3.40 |
| Vascular | 24 | 0.01 | 159 | 0.10 |
| **Neuronal** | **257,234** | **99.14** | **104,990** | **63.60** |
| **Non-neuronal** | **2,220** | **0.86** | **60,084** | **36.40** |

So by the authors' labels the NeuN+ fraction is 99.1% neuronal, with 2,220 non-neuronal nuclei that they kept and labelled; and the "All nuclei" fraction is itself 63.6% neuronal.

**Before or after cleaning.** After. `data/GSE263468/background.md`: "424,528 (post-QC…)". The paper's steps:

- `paper.md` L389: "Empty droplets were removed […] Further filtering was applied to exclude nuclei with fewer than 200 genes, leaving 549,074 nuclei."
- `paper.md` L391–393: "The identified doublets were labeled and retained during batch correction and data integration. Following clustering and dataset annotation, the majority of labeled doublets clustered together. These clusters, containing doublets, were excluded from further downstream analysis."
- `paper.md` L397: "300 genes were chosen as the final cutoff. […] Three small clusters containing doublets, totaling 17,442 nuclei, were excluded. […] only outlier nuclei with higher than 5% mitochondrial genes (1778 nuclei) were discarded, resulting in a total of 424,528 high-quality nuclei (362,224 neuronal and 62,304 non-neuronal)".

The authors did not remove non-neuronal nuclei from the NeuN+ fraction. What they did remove (low-gene nuclei and three doublet clusters) could have contained off-target nuclei, so blind typing of this deposit tests the sort and the authors' QC together.

**Practical facts.** Human; grey matter of BA9, BA7 and BA17; nuclei; Drop-seq (132,305 nuclei), 10x 3' v2 (61,873), 10x 3' v3 (230,350); one h5ad, 28.7 GB; 424,528 × 61,541; integer counts in `layers['counts']`; no cell calling needed; author labels `Major_celltypes` (7) and `author_annotation` (51); 46 donors, 243 libraries. The team's prepared object is 4.3 GB.

**Class.** Negative test: yes, on the NeuN+ fraction. Sorted side of the positive test: yes (neurons). Unsorted pool: the All nuclei fraction only.

**Blinding note.** A cell-typing step must not see:

- the accession, or the file names `GSE263468_processed_data.h5ad` and `GSE263468_prepared.h5ad`;
- obs `SORT` or `sort_fraction`;
- obs `Major_celltypes`, `author_annotation`, and the CELLxGENE fields `cell_type` and `cell_type_ontology_term_id`;
- sample identifiers (`sample`, `Unique.identifier`, the `C00xx` / `D00xx` codes) and the sample suffix inside cell IDs (`GSE263468:…-C0060`): the sort is constant within a library, and Supplementary Data 1 and GEO map every sample ID to its fraction;
- `X_umap`, `X_pca`, `X_pca_harmony` and the colour palettes in `uns`;
- the team files `sample_metadata_harmonised.csv`, `sample_metadata_orig.csv`, `author_labels_sidecar*.csv.gz`, `cells_by_batch_x_sort.csv`, `cell_type_counts_by_sort_fraction.csv` and `cell_type_fraction_by_sort_fraction.csv`.

**Pending, needs NEMO (a job, not a text file).** Confirm the table above directly from obs of `data/GSE263468/GSE263468_processed_data.h5ad` (`SORT` × `Major_celltypes`). Establish which 8 samples are shared with GSE129308 and GSE181715 (see "Overlaps").

**Disagreements between sources.**

- `datasets_ranking.md` says "about 80% of its nuclei are NeuN-sorted neurons" and the context `background.md` says "About 80 % of nuclei come from the NeuN-sorted fraction". The files say 61.1% of nuclei are in the NeuN fraction (259,454 of 424,528) and 85.3% are neurons by the authors' labels. GEO's own text is "~ 80% are neurons".
- The paper gives the number of profiled nuclei as 655,407 (L52, Fig. 1) and as 665,407 (L389).
- GEO lists 244 samples; the object has 243 sample IDs.

---

### GSE129308: MAP2+ neuronal somas, with and without tangles (Otero-Garcia et al. 2022)

**The sort.** Positive selection of neuronal cell bodies by FACS on the cytoplasmic marker MAP2, and within AD donors a split on the tau antibody AT8.

- `paper.md` L99: "Immunostaining and FACS using MAP2 and the AT8 antibody, which detects hyperphosphorylated tau aggregates, allowed us to isolate single NFT-bearing somas (MAP2+/AT8+; referred to as AT8+) and neighboring NFT-free somas (MAP2+/AT8−; referred to as AT8−) from the same homogenate."
- `paper.md` L1193 (antibodies): "mouse antiphospho-Tau [Ser202, Thr205] monoclonal antibody [AT8], 1:150, ThermoFisher Cat#MN1020; rabbit anti-MAP2 polyclonal antibody, 1:40, MilliporeSigma Cat#AB5622".
- `paper.md` L1203 (gate): "FSC height vs. SSC height; SSC area vs. FSC width; FSC area vs. FSC width; SSC area vs. SYTOX green fluorescence (bandpass filter 525/50); and Alexa 350 fluorescence (bandpass filter 450/50) vs. Alexa Fluor 647 fluorescence (bandpass filter 670/30). […] Alexa Fluor 647 was used to discriminate neurons with soma (MAP2+) from nonneuronal cells and naked neuronal nuclei (MAP2−)."
- `paper.md` Methods, "FACS of somas with and without NFTs": "Two populations from AD brains were collected: AT8+ (either positive or negative for MAP2) and MAP2+/A8− [sic] somas; a population of MAP2+ somas was collected from control brains. The yield per sample ranged from 1,600–37,000 somas for AT8+ and over 3 x 10^5 somas for MAP2+."
- The same wording is in the GEO extract protocol of the AD samples: "to collect two single-cell populations: AT8+ (either positive or negative for MAP2) and MAP2+/AT8-".

The sources disagree on the tangle-bearing gate: the Results call it MAP2+/AT8+, while the Methods and GEO say the AT8+ gate did not require MAP2.

**Fractions deposited.** 27 libraries. `data/GSE129308/background.md`: "140,085 barcodes across 27 filtered matrices (verified). Split: 16 AD MAP2/AT8 libraries = 63,296 (38,523 MAP2 + 24,773 AT8); donor 6b: 6b-MAP2 6,069, 6b-NeuN 7,125, 6b-All 3,555; 8 controls = 60,040."

The three extra libraries, which the context `background.md` and `ground_truth.md` left unexplained, are a three-way comparison from one AD donor. GEO extract protocol of GSM3704373–75: "Tissue from the prefrontal cortex (Brodmann area 9; BA9) of an AD Braak stage VI patient (case # 6) […] Immunostaining and FACS using the pan-neuronal markers NeuN or MAP2 was used to collect three populations: MAP2+, NeuN+, and All nuclei (NeuN+ and NeuN-)."

**Where it is recorded.** Per sample only. The sort gate is the suffix of each file name and GSM title: `GSM3704357_1-MAP2_…`, `GSM3704358_1-AT8_…`, `GSM3704374_6b-NeuN_…`, `GSM3704375_6b-All_…` (title `6b-All_Nuclei`), `GSM6261344_Control-1-MAP2_…` (`data/GSE129308/filelist.txt`). There is no per-cell metadata.

**Internal control.** One donor, one library per fraction: 6b All nuclei 3,555 barcodes, 6b NeuN+ 7,125, 6b MAP2+ 6,069. The four-donor pilot the paper describes (`supplement.md` L51: "Three populations (MAP2+ somas, NeuN+ nuclei, and all nuclei) were isolated by FACS") is not in this series.

**What the authors say the sorted fractions contain.**

- Table S2, sheet `Cell Counts` (`papers_and_sup/GSE129308/…mmc2.xlsx`), gives cells per cluster per library for the AD dataset after QC (63,110 cells). Row totals as printed; percentages computed here:

| Fraction | Cells | Astrocyte | Oligodendr. | OPC | Glia, % | Mixed (gray clusters) | Mixed, % |
|---|---|---|---|---|---|---|---|
| MAP2+ / AT8− (8 libraries) | 38,457 | 206 | 297 | 194 | 1.81 | 605 | 1.57 |
| AT8+ (8 libraries) | 24,653 | 356 | 221 | 24 | 2.44 | 582 | 2.36 |

- `paper.md` L1227: "We annotated 23 clusters corresponding to 13 excitatory neuron subtypes, 7 inhibitory neuron subtypes, and 3 glial cell types. Clusters containing cells with mixed identities and/or cell states (1.57%; gray colored) were removed from further analysis."
- `paper.md` L158, on the AT8+ data: "We annotated 8 excitatory and 2 inhibitory clusters (94% and 3.2% of total cells, respectively)".
- `supplement.md` L57, on the pilot: "glial cells derived almost exclusively from the All-nuclei dataset (9,491 cells including 5,220 oligodendrocytes, 757 OPCs, 2,333 astrocytes, 367 microglia cells and 814 endothelial cells)".
- No composition is published for the control MAP2+ libraries or for the three 6b libraries. Not found: read `paper.md`, `supplement.md`, `ground_truth.md` and the sheet list of all supplementary workbooks. `ground_truth.md` L405 records "fate of non-neuronal and mixed clusters = UNSPECIFIED" for the three-group dataset.

**Before or after cleaning.** Before. GEO data processing: "Alignment and filtering. Performed with Cellranger v3.0.1; cellranger count function, default parameters"; files are `filtered_feature_bc_matrix.h5`. The authors' own filter came later (`paper.md` L1227: "filtered out cells with < 250 genes or > 12,000 UMIs") and removed little: Table S2 has 38,457 MAP2+ and 24,653 AT8+ cells against 38,523 and 24,773 deposited barcodes. Glia and mixed clusters are still in the deposit.

**Practical facts.** Human; BA9 grey matter; single somas from frozen tissue (the transcripts are mostly nuclear; `paper.md` L97) plus two nuclei libraries; 10x 3' v2 or v3; 27 h5 files in a 337 MB tar; 140,085 × 33,694; integer counts; Cell Ranger cell-called; no labels; 16 donors (8 AD Braak VI, 8 control).

**Class.** Negative test: yes, and it is the cleanest case of a positive sort deposited before cleaning. Sorted side of the positive test: yes (neurons). Unsorted pool: no (a single 3,555-barcode library).

**Blinding note.** Hide the accession; the file names (the suffix is the sort gate) and GSM titles; `GSE129308_Sequencing_metrics.csv.gz` and `filelist.txt`, which list the sample names; and the GEO description ("polyA mRNA (nuclear-enriched)") and extract protocol. One property cannot be hidden: soma libraries carry more mitochondrial transcripts than nuclei libraries (`paper.md` L97: "1.49% versus 0.18% for NeuN").

**Pending, needs NEMO (a job).** Chemistry of each library (v2 or v3), which is an attribute inside each h5. Whether `6b-NeuN` and `6b-All` are the libraries that appear as samples C0019 and C0020 in GSE263468.

**Other disagreements.** GEO's "number of cells sequenced" for the eight controls sums to 61,890; the files hold 60,040. `data/GSE129308/background.md` attributes "63,110 control somas after QC" to GEO; in the paper 63,110 is the AD dataset and the controls are 57,534 (`paper.md` L89).

---

### GSE146639: CD45+ CD11B+ microglia (Alsema et al. 2020)

**The sort.** Positive selection of live microglia from mechanically dissociated acute post-mortem cortex.

- `paper.md` L68: "incubation with FITC antihuman CD45 (5 µg/ml, BioLegend, 304006) and PE antihuman CD11B (3.75 µg/ml, BioLegend, 301306). Prior to sorting, DAPI […] and eBioscience DRAQ5 […] were added. Single, viable microglia defined as DAPI−, DRAQ5+, CD45+, and CD11B+ were FACS sorted on a Beckman Coulter MoFlo XDP or Astrios. […] we applied a broader CD45+CD11B+ gate to collect microglia for scRNAseq and a narrower CD45+CD11B+ gate for bulk RNA sequencing".
- Before the sort, "myelin and other lipids were removed through two Percoll gradient centrifugation steps" (L68).

**Fractions deposited.** Sorted microglia only, in three forms: 162 barcoded Smart-seq2 pools, two 10x libraries, 25 bulk samples.

**Where it is recorded.** Per sample: GEO characteristics "cell type: microglia" and "sorter: Astrios" (GSM4403092; "sorter: NA" for the 10x sample GSM4403286). Not per cell. File names carry donor and group but not the cell type (`GSM4403286_10X_Donor2018-135_matrix.mtx.gz`, `GSM4403092_2018-018_CTR_11-1_S1_completeCounts.txt.gz`).

**Internal control.** None.

**What the authors say the sorted material contains.**

- `paper.md` L54: "We isolated and sequenced a pure population of microglia after CD11B+CD45+-based FACS sorting".
- `paper.md` L154, bulk: "A pure microglia population was obtained based on the expression of known microglia marker genes and the absence of expression of genes associated with other CNS cell types (Figure 1B)."
- `paper.md` L230, Smart-seq2: "The expression of cell type–specific markers across all clusters showed that all analyzed cells were microglia (ITGAX) without contamination of neurons (RBFOX3), oligodendrocytes (MOG), astrocytes (GFAP), circulating monocytes (CCR2), and erythrocytes (HBA1; Figure 3C)."
- The evidence is marker expression. There is no numeric purity, no acknowledged off-target cell, and no purity statement for the 10x data.

**Before or after cleaning.** Before. `data/GSE146639/background.md`: Smart-seq2 "11,775 cell-barcode columns across 162 pool files […] Pre-QC"; 10x "unfiltered raw matrices — 737,280 barcodes each". The paper analysed 9,764 Smart-seq2 cells (L140) and 2,881 and 3,079 10x cells (L142), after removing cells by library size, more than 3,000 genes ("considered doublets") and more than 10% mitochondrial transcripts.

**Practical facts.** Human; superior parietal lobe (single cell); whole cells; barcoded Smart-seq2 (3' UMI) and 10x 3' v2; 47 MB tar; Smart-seq2 11,775 cells × 36,226 genes (union), 10x about 3,300 and 3,800 barcodes with at least 100 UMI × 33,538; integer counts; the 10x matrices need cell calling; no labels; 14 donors for Smart-seq2, two of them also on 10x.

**Class.** Negative test: yes on the single-cell parts, with three caveats (whole cells, about 500 genes per cell, two platforms). Sorted side of the positive test: yes for microglia, but these are cells and any pool is nuclei. The bulk part is excluded.

**Blinding note.** Hide the accession, the series title, the GEO fields `cell type` and `sorter`, GSM titles, and the group tokens in file names (`CTR`, `AD`).

**Pending, needs NEMO (a job).** Cell numbers per 10x donor after cell calling.

---

### GSE268599: NeuN−/OLIG2− nuclei, "astrocyte-enriched" (Serrano-Pozo et al. 2024)

**The sort.** Negative selection. Neurons and oligodendrocytes are gated out; everything else is kept.

- `paper.md` L511: "To enrich astrocyte nuclei, we followed a strategy of depletion of neurons and oligodendrocytes. Nuclei were labeled with Alexa Fluor 647-conjugated mouse monoclonal anti-NeuN antibody (clone 1B7; Novus Biologicals, NBP1-92693AF647) and PE-conjugated mouse monoclonal anti-OLIG2 antibody (clone 211F1.1; EMD Millipore, MABN50A4). After washes, nuclei were stained with Sytox blue (Thermo Fisher Scientific) and sorted on a BD FACSAria Fusion. For each sample, we collected Sytox^pos NeuN^pos OLIG2^neg and Sytox^pos NeuN^neg OLIG2^neg."
- `paper.md` L515: "Separation of NeuN^pos OLIG2^neg and NeuN^neg OLIG2^neg into unique libraries allowed for an increased number of reads and detected genes in nonneuronal cells".

**Fractions deposited.** The series holds 146 libraries, one per donor-by-region sample. Neither GEO nor any file says which of the two fractions each library is: the GEO sample record repeats the protocol above and lists tissue, age, sex and donor. That they are the NeuN−/OLIG2− libraries is the team's inference (context `background.md`: "The number of libraries (146) matches the library table above, so these are the NeuN− OLIG2− (astrocyte-enriched) libraries"). It is consistent with the paper, whose Fig. 1b legend reads "UMAP visualization showing clustering of NEUN−/OLIG2− nuclei", and with the supplementary QC sheet, which has 146 rows and a `Number_of_astrocytes` column for each.

**Where it is recorded.** In the paper and the GEO protocol text only.

**Internal control.** None. The NeuN+ libraries made from the same samples are not in this series.

**What the authors say the sorted fraction contains.**

- `paper.md` L44: "we obtained a total of 628,943 astrocyte nuclei from five brain regions of 32 individuals […] Our strategy to enrich astrocyte nuclei was effective, as indicated by the low numbers of neuronal and oligodendroglial nuclei identified (Fig. 1b)."
- Fig. 1b names five populations: astrocytes, microglia, neurons, endothelial cells, oligodendrocytes. The text gives no count or proportion for any of them except astrocytes.
- Supplementary Table 1, sheet `Quality Control Data` (146 rows): `number_nuclei_sorted` ranges from 22,142 to 259,031 per sample; `Number_of_astrocytes` sums to 629,755, by region V1 133,875, V2 119,300, BA20 122,591, BA46 151,688, EC 102,301 (the abstract's figure is 628,943).
- `paper.md` L220, within the astrocytes: "Two small clusters had genes typically found in other cell types, specifically neurons (astNeu) and microglia (astMic), and were considered hybrids or doublets (although their estimated doublet score was very low)."

**Before or after cleaning.** Before. `data/GSE268599/background.md`: "1,230,371 barcodes summed over 146 filtered matrices […] Cell Ranger-called nuclei *before* the authors' QC". The authors' later steps, `paper.md` L545–547: "we removed cells with fewer than 200 genes, greater than 20,000 unique molecular identifiers (UMIs) and/or greater than 15% mitochondrial genes", then annotated cell types, then kept astrocyte "nuclei with <25,000 UMIs after gene filtering (to exclude multiplets) and >2,000 genes detected". About half of the deposited barcodes (629,755 of 1,230,371) end up as the authors' astrocytes.

**Practical facts.** Human; cortex of EC, BA20, BA46, V2 and V1, white matter dissected away; nuclei; 10x 3' v3; 146 MEX triplets in a 10.9 GB tar; 1,230,371 × 36,601; integer counts; Cell Ranger cell-called; no labels; 32 donors.

**Class.** Negative test: yes, but as a depletion test. There is no single target population whose purity can be scored. The testable claims are that neurons and oligodendrocytes are few, and that the remainder is astrocytes plus microglia and endothelial cells. Sorted side of the positive test: yes for astrocytes (enriched, not pure).

**Blinding note.** Hide the accession, the series title, the GEO protocol text, the supplementary QC sheet and the authors' portal. File names (`GSM…_6289-MW-0197_matrix.mtx.gz`) and GSM titles (`2021_BA46`) do not reveal the sort.

**Pending, needs NEMO (a job).** Which fraction each library is, from marker counts per library. Barcode overlap with GSE327289.

---

### GSE327289: vascular and immune nuclei selected from NeuN−/OLIG2− libraries (Estrella et al. 2026, preprint)

**The sort, and what happened after it.** The same depletion sort as GSE268599, by the same group. The deposit is not the sorted fraction: it is the subset of that fraction the authors labelled vascular or immune.

- `paper.md` L184: "adjacent sections were subjected to nuclei extraction, labeling with antibodies to NeuN and Olig2 and were sorted to obtain a fraction depleted of neurons and oligodendrocytes, as previously described".
- GEO series record: "vascular cells from the inferior temporal gyrus (BA20) of human donors were isolated by fluorescence-activated cell sorting (FACS) using NeuN and OLIG2 markers". GEO sample record: "To enrich non-neuronal nuclei, we followed a strategy of depletion of neurons and oligodendrocytes", with the same antibodies and sorter as GSE268599.
- `paper.md` L186: "Cell types were subsequently annotated using these markers, identifying endothelial cells, pericytes, smooth muscle cells, PVMs, fibroblasts, and immune cells. Endothelial cells were subset from the Seurat object containing all cell types".
- The deposited object is named `GSE327289_Vascular_Cells.rds`. The authors' code also loads a `Vascular_Astrocytes_Microglia.rds` that is not in the deposit (`ground_truth.md` L41, L304), so astrocytes and microglia existed upstream and were left out.

**Where it is recorded.** Paper; GEO "cell type: brain vascular cells" and titles such as "Vascular cells, Control, Donor 1, rep 1"; the file name. Per cell there is no sort column, because the whole deposit is one fraction; there are `MajorCellType` and `CellTypeFinalAll`.

**Internal control.** None.

**What the authors say it contains.** `paper.md` L271: "we were able to identify 37,265 vascular-associated cell nuclei including: endothelial cells, smooth muscle cells, pericytes, PVMs, fibroblasts, and peripheral immune cells". Fig. 1E counts (`ground_truth.md` L375): endothelial 10,653; PVM 7,240; immune 6,999; pericytes 5,161; fibroblasts 3,751; unknown 2,515; SMC 946. No purity figure for the sort.

**Before or after cleaning.** After, and after cell-type selection. `paper.md` L186: nuclei kept with "greater than 800 detected genes […] less than 6,000 detected genes […] less than 25,000 UMIs […] and less than 10% mitochondrial gene expression […] all mitochondrial genes were removed […] Doublets were identified and removed using the Python-based package Scrublet". `data/GSE327289/background.md`: MTX files have "a minimum of 1,040 UMI per cell (post-QC)".

**Practical facts.** Human; BA20; nuclei; 10x 3' v3; Seurat v5 rds (509 MB) plus a 273 MB tar whose control pairs are duplicated; 37,265 × 17,191; integer counts; author labels at two levels; 71 donors.

**Class.** Negative test: only in a limited sense. Blind typing of this deposit can check the authors' selection (do the 37,265 nuclei type as vascular and immune, and what is the 2,515 "Unknown"), not the sort. Sorted side of the positive test: limited, for vascular cells.

**Blinding note.** Hide the accession, the file name, the GEO `cell type` field and titles, obs `MajorCellType`, `CellTypeFinalAll` and `RNA_snn_res.*`, and the reductions. The gene set (17,191 symbols, no mitochondrial genes) cannot be hidden.

**Pending, needs NEMO (a job).** Barcode-level check against GSE268599 (see "Overlaps").

---

## Series sorted on a DNA dye only (no cell type selected)

These three used a sorter to collect intact single nuclei. They belong with the unsorted series for both tests, but the spec should not call them "unsorted" without this qualification.

| Series | What was gated | Quote |
|---|---|---|
| GSE138852 (Grubman 2019) | DAPI+ singlets | `paper.md` L337: "Nuclei enriched in NSB were stained with DAPI (1:1,000) […] for nuclei isolation using the Influx cell sorter […] Nuclei were defined as DAPI-positive singlets." L740 (reporting summary): "Samples were >99% pure post sorting." |
| GSE308007 (Huuki-Myers 2025) | Propidium-iodide+ whole singlet G0/G1 nuclei | `paper.md` L332: "Gating criteria were selected for whole, singlet nuclei (by forward/side scatter) and G0/G1 nuclei (by PI fluorescence). We sorted 14,000 nuclei based on PI+ fluorescence to include both neuronal and non-neuronal nuclei from each donor." |
| GSE287652 (Rodriguez-Rodriguez 2025) | DyeCycle Ruby singlets, for some samples only | `paper.md` L252, for C1–C3 and AD1–AD3: "Single nuclei were sorted based on DyeCycle Ruby signal". L254: "loading our samples without prior DyeCycle-Ruby-based singlet sorting for C4-C5-AD4-AD5". AD2 and AD3 were re-run with the 10x protocol; whether those runs were sorted is not stated. |

GSE287652's authors also sorted NeuN+/RBFOX1+ and NeuN+/RBFOX1− nuclei, but profiled them by bulk RNA-seq under GSE287651, which the team does not hold (`paper.md` L179, L266; context `background.md` L85).

## Unsorted series

"No sort described" means the paper's Methods were searched for the terms listed at the top and nothing relevant was found. The context `background.md` files state "no sorting or enrichment" for these studies; in most cases that is the benchmark writer's reading of the same absence, not a sentence from the authors.

| Series | Region | Evidence on sorting | Pool note |
|---|---|---|---|
| GSE243292 | DLPFC | No sort described | In the team's four-study pool; post-QC object |
| GSE303823 | PFC, grey and white | No sort described | In the team's pool; post-QC |
| GSE284141 | Frontal cortex | No sort described | In the team's pool; pre-QC matrix also deposited |
| GSE157827 | PFC | `lau…/paper.md` L175: "We also assessed the purity of the single-nucleus suspensions by flow cytometry; […] >95% DAPI+ nuclei in all samples". A check, not a sort | Pre-QC, Cell Ranger filtered |
| GSE188545 | MTG | No sort described; GEO sample type "total brain nuclei" (`data/GSE188545/background.md`) | Pre-QC |
| GSE272082 | PFC, EC, hippocampus | No sort described | Multiome chemistry |
| GSE147528 | EC, SFG | No sort described | Unfiltered droplets; needs cell calling |
| GSE293791 | Temporal cortex | No sort described | Unfiltered; 20,613-gene reference |
| GSE175814 | Unclear | No sort described | Four libraries |
| GSE186538 | Hippocampus, EC (human, macaque, pig) | No sort described for the single-nucleus data | Human part only; healthy donors |
| GSE295998 | Amygdala | GEO protocol: "dissected and dissociated to prepare nuclei suspensions as previously described (Limone, Mordes et al. 2024)". No sort mentioned; the cited protocol was not read; there is no paper | Parkinson's disease |
| GSE288106 | Frontal cortex | No sort described | FTLD-TDP |
| GSE202210 | PFC | No sort described | Parkinson's disease |

## Excluded series

| Series | Reason |
|---|---|
| GSE220442 | Visium spatial spots. (Chen 2025 re-uses it and adds mouse snRNA-seq, with a DAPI "FACS sorting to remove cell debris", `chen-2025…/paper.md` L86; that data is not in the series.) |
| GSE278619 | iPSC neural organoids |
| GSE345792 | iPSC cortical organoids. "Glia-enriched" refers to the culture medium (GEO growth protocol), not to a sort. No paper |
| GSE233567, GSE240153 | iPSC cerebral organoids, one sample each |
| GSE299277 | Bulk RNA-seq of iPSC neurons. The paper's post-mortem snRNA-seq is not in this series |
| GSE244209 | Bulk TPM of iPSC microglia |
| GSE199762 | Developmental tissue; counts are SoupX-corrected and not integers; its adult part re-uses three GSE186538 donors |
| GSE302285 | Paediatric neocortex from epilepsy surgery, no controls. It is unsorted, so it could join a pool if living paediatric cortex were wanted |

## Overlaps between series

1. **GSE263468 contains libraries published earlier.** `paper.md` L583: "Eight of 243 samples were included in previous studies (GSE129308 and GSE181715)." The paper does not say which. Donor 60 of GSE263468 (73 y, F, PMI 13 h, RIN 5.7, brain weight 1,300 g) has the same covariates as case 6 of GSE129308, and its two 10x v2 BA9 libraries are C0019 (NeuN, 4,398 nuclei after QC) and C0020 (All Nuclei, 2,534), against 7,125 and 3,555 pre-QC barcodes in GSE129308's `6b-NeuN` and `6b-All`. GSE181715 (not held by the team) has six samples; six plus two is eight. This identification is my inference from matching covariates and counts, and is not stated in any source.
2. **GSE327289 draws on GSE268599 libraries.** Of the 23 "AD Progression" libraries in GSE327289, 17 have the facility sample name of a BA20 library in GSE268599's supplementary QC sheet (for example H117 = `6289-MW-0069`, donor 29); H53, H65, H77, H85, H97 and H99 are not in that sheet. `data/GSE327289/background.md` shows barcodes of the form `AD_<bc>-1_6289-MW-0029`, the library naming GSE268599 uses, and the preprint says raw data "for a subset of samples have been previously deposited […] under PRJNA916657", GSE268599's BioProject. Matched on names only.
3. **GSE199762 re-uses three GSE186538 donors** (`data/GSE199762/background.md`).
4. **GSE233567 and GSE240153** are one paper.

## Uncertain, or not found

1. **GSE263468 has no author-stated purity.** The answer key for its NeuN+ fraction can only come from the deposited labels. The table above was built from the team's sidecar, not from the object itself.
2. **GSE268599: the fraction identity of the deposited libraries is inferred**, not recorded.
3. **GSE129308: the tangle-bearing gate.** MAP2+/AT8+ in the Results, AT8+ regardless of MAP2 in the Methods and GEO. If the Methods are right, non-neuronal cells with tau aggregates were eligible for the AT8+ fraction by design.
4. **GSE129308: composition of the control and 6b libraries is unpublished.**
5. **GSE146639: the purity claim is qualitative** and covers the Smart-seq2 data; the 10x data have none.
6. **GSE295998: sort status rests on a GEO protocol sentence** that defers to an unread protocol.
7. **GSE287652: sorting of the re-run samples AD2b and AD3b is not stated.**
8. **Both overlaps in the previous section are unconfirmed at barcode level.**
9. **Chemistry is unknown** for individual GSE129308 libraries (v2 or v3) and is not stated on GEO for GSE243292.
10. **A teammate's pipeline has already typed GSE263468 by fraction.** `results/skills_custom/TIER1/tables/07b_final/cell_type_counts_by_sort_fraction.csv` reports, after that pipeline's QC, 2,183 non-neuronal nuclei among 236,599 in the NeuN+ fraction (0.92%). It is not an author claim, and that pipeline carried `sort_fraction` in its metadata, so it is not blind in this project's sense. It is listed here because it must be kept from the cell-typing step, and because it agrees with the authors' labels.
