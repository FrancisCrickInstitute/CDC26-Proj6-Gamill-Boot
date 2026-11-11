# Background: Seeding-competent early tau multimers and cell type-specific transcription in human temporal cortex

Source: Feleke et al. (2025), Acta Neuropathologica 149:31. DOI 10.1007/s00401-025-02869-4. Methods withheld.

## 1. Question and hypotheses

Alzheimer's disease (AD) is staged neuropathologically by the spread of neurofibrillary tangles (NFTs) of hyperphosphorylated tau. The authors ask what happens in brain tissue before tangles form. Their laboratory's tau proximity ligation assay (tau-PLA) detects tau-tau interaction, that is small tau multimers, in tissue that conventional phospho-tau immunohistochemistry (AT8) still scores as negative. The open question, in their words, is whether the interactions between tau proteins at these early stages indicate the onset of the pathological changes that ultimately result in AD.

Hypotheses the authors set out with:

- Tau multimerisation is one of the earliest events of AD-type tau pathology and precedes the accumulation of hyperphosphorylated tau in tangles.
- Tissue that carries tau multimers but no significant tangle pathology already differs biologically from tissue with neither, so that molecular changes can be detected before tangles and before clinical disease.
- These early changes may differ by cell type.

Deliverables for the single-nucleus transcriptomic part of the study (the part the deposited data support):

1. The major cell types present in the temporal cortex samples, and how many nuclei of each type every donor and every pathology group contributes.
2. For each major cell type, the genes whose expression differs between each pair of the three pathology groups defined in section 3, with the direction of change.
3. Whether tissue with multimers but without tangles resembles tissue with tangles, or tissue with neither, in its cell type-specific expression changes; in particular how much of the change seen with tangles is already present with multimers alone.
4. The biological processes represented by the genes that change, by cell type, direction and comparison, and which processes are shared between comparisons.
5. Whether the genes that change, taken by cell type and direction, carry a disproportionate share of the common-variant heritability of AD, and whether genes at established AD risk loci are among them. This needs the public genetic resources listed in section 5.
6. Whether the transcriptional state of individual cell types shifts progressively along the ordered pathology categories (no tau pathology, then multimers only, then multimers plus tangles), and which genes change along that progression.

## 2. Biological system

- Organism and tissue: human post-mortem brain, temporal cortex (middle temporal gyrus), fresh frozen.
- Donors: 16 adults with no clinically manifest neurological disease, neurofibrillary Braak stages 0 to IV, ages 50 to 104 years, both sexes. Tissue came from the Multiple Sclerosis and Parkinson's Tissue Bank of Imperial College London and the Oxford Brain Bank.
- Pathology being studied: AD-type tau pathology. Tangles spread along a stereotyped anatomical route (Braak staging: transentorhinal and entorhinal cortex first, then hippocampus and temporal neocortex, then the remaining neocortex, occipital cortex last) (Braak et al. 2006; Alafuzoff et al. 2008). The temporal cortex sits about halfway along this route.
- In the authors' wider histological cohort of 67 cases spanning Braak 0 to VI, diffuse tau-PLA signal in the middle temporal cortex was present from Braak stage II, whereas AT8-positive perikaryal lesions in temporal cortices were only significant from Braak stage IV. This gap is why the middle temporal gyrus was chosen: it allows tissue with multimers but without tangles to be compared with tissue that has neither and with tissue that has both.
- Tau-PLA (Bengoa-Vergniory et al. 2021) labels complexes of two or more tau molecules in situ and does not label monomers. It gives two patterns: large perikaryal inclusions (mostly NFTs) and a diffuse cellular and neuropil signal made of small multimers.

## 3. Experimental design

Three groups, defined per donor from histology of the temporal cortex:

- Double-Negative (tau-PLA negative, AT8 negative), n = 6: no significant tau aggregates.
- Intermediate (tau-PLA positive, AT8 negative), n = 5: tau multimers present, minimal or no tangles.
- Double-Positive (tau-PLA positive, AT8 positive), n = 5: tau multimers and a substantial number of tangles.

A sample was called tau-PLA positive when it had more than 30 diffuse tau-PLA particles, and AT8 positive when it had more than 1 AT8 particle. Each limit is the upper bound of the 99 % confidence interval of that measure in the Braak 0 cases of the histological cohort.

One single-nucleus RNA-seq library was made per donor (16 libraries). The design supports the three pairwise group comparisons: Double-Negative against Intermediate, Double-Negative against Double-Positive, and Intermediate against Double-Positive. The same 16 cases were also used for tau seeding assays on brain homogenate (not part of the sequencing data).

Per-donor table (paper's Supplementary Table 1b). Particle counts are automated counts in temporal cortex sections; 4G8 is an amyloid-beta antibody. Genotypes at three SNPs were available for 13 donors; rs4420638 lies in the APOE/APOC1 region.

| Case | Group | Sex | Age at death | Braak stage | Thal phase | AT8 particles | 4G8 particles | Diffuse tau-PLA particles | rs4420638 | rs2373115 | rs1799724 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C041 | Double-Negative | M | 54 | I | 0 | 0 | 0 | 6 | – | – | – |
| C079 | Double-Negative | M | 74 | 0 | 0 | 0 | 0 | 15 | – | – | – |
| PDC1 | Double-Negative | M | 76 | 0 | 0 | 0 | 0 | 0 | A/A | G/G | C/C |
| PDC39 | Double-Negative | F | 50 | I | 0 | 0 | 0 | 0 | – | – | – |
| PDC5 | Double-Negative | M | 58 | 0 | 0 | 0 | 0 | 24 | A/A | G/G | C/C |
| C046 | Double-Negative | M | 75 | I | 0 | 1 | 0 | 24 | G/A | T/G | C/C |
| C087 | Intermediate | F | 94 | II | 0 | 1 | 0 | 2439 | A/A | G/G | C/C |
| PDC107 | Intermediate | F | 87 | II | 0 | 1 | 1 | 2252 | A/A | G/G | C/C |
| PDC84 | Intermediate | M | 83 | II | 0 | 1 | 0 | 1275 | A/A | T/G | T/C |
| PDC85 | Intermediate | F | 82 | II | 0 | 1 | 0 | 1250 | A/A | G/G | C/C |
| PDC7 | Intermediate | F | 104 | II | 0 | 1 | 5 | 2426 | G/A | G/G | C/C |
| C083 | Double-Positive | F | 87 | IV | 5 | 17 | 12 | 2719 | A/A | G/G | C/C |
| PDC110 | Double-Positive | F | 94 | III | 5 | 4 | 20 | 2705 | G/A | G/G | C/C |
| PDC68 | Double-Positive | F | 95 | IV | 2 | 14 | 11 | 2898 | G/A | G/G | C/C |
| PDC88 | Double-Positive | F | 96 | III | 3 | 11 | 19 | 2210 | G/A | G/G | C/C |
| PDC59 | Double-Positive | F | 83 | II | 0 | 6 | 0 | 1186 | A/A | G/G | C/C |

Case identifiers appear with and without a leading zero in the authors' own tables (C046 and C46, C041 and C41 are the same donors).

## 4. Sample preparation and sequencing

- Nuclei were isolated from frozen tissue by detergent lysis (Nuclei Pure prep lysis buffer, 12 min on ice), filtration through 70 µm and 40 µm filters, low-speed centrifugation and an iodixanol cushion (5000 g, 20 min, 4 °C), following Krishnaswami et al. (2016). Nuclei were counted with acridine orange. There was no sorting or enrichment, so the libraries sample all nuclei of the tissue block.
- Libraries: 10x Genomics Single Cell Next GEM chip with the Chromium Single Cell 3′ Library and Gel Bead v3 kit, targeting a minimum of 5000 nuclei per sample.
- Sequencing: Illumina NovaSeq 6000, paired end, at a minimum of 30,000 read pairs per nucleus. All 16 libraries were sequenced on a single flow cell. The 15 libraries for which the authors tabulate sequencing metrics have between about 227 and 269 million reads each (PDC5 is missing from that table).

## 5. Data

What you are given: GEO series GSE293791, and nothing else from the authors.

- Content: one droplet-level gene count matrix per donor (16 donors), in 10x Genomics output format. The matrices are unfiltered: they contain every barcode, with no separation of nucleus-containing droplets from empty ones. Counts are raw integer UMI counts.
- Size: no nucleus calling has been done, so the number of nuclei is not a property of the deposit.
- Features: the gene list is reduced, about 20,600 genes, which is fewer than a full GRCh38 gene annotation. According to the paper the reads were counted against the human GRCh38 genome with intronic as well as exonic reads included. Take the exact build and annotation from the deposit's own description.
- Not in the deposit: per-nucleus metadata, cell-type labels or processed objects of any kind. Only the raw count matrices ship, so there are no author labels to use or avoid; the paper's supplementary result tables are not part of what you are given.
- Sample metadata: the series groups the donors by the three tau categories. The per-donor covariates in section 3 come from the paper's supplement; match them to the GEO samples by case identifier.
- Raw reads: if public, they sit in the Sequence Read Archive under the series and are not part of what you are handed.

Other data in the paper and where they are:

| Dataset | In GSE293791? | Where |
|---|---|---|
| Single-nucleus RNA-seq of temporal cortex, 16 donors | Yes | This series |
| Histology (tau-PLA and a panel of tau antibodies) of 67 cases, Braak 0 to VI | No | Not sequencing data; summary in the paper's supplementary tables. Used only to define the groups in section 3 |
| Tau seeding assays (RT-QuIC, biosensor cells), immunodepletion, western blots, GFAP immunohistochemistry | No | Not deposited; wet-lab measurements |

Public resources outside the deposit that deliverable 5 needs (you may assume access to public genetic reference data of this kind):

- Genome-wide association summary statistics for AD, for example Jansen et al. (2019, Nat Genet 51:404) and Kunkle et al. (2019, Nat Genet 51:414). The latter is a meta-analysis of clinically diagnosed late-onset AD in 94,437 individuals that reports 25 risk loci.
- European-ancestry linkage disequilibrium reference panels distributed for heritability analyses.

## 6. Known structure and caveats in the data

- Group is a donor-level attribute, there are five or six donors per group, and each donor is one library. Donor and library are therefore the same unit.
- Sex is unevenly distributed across groups: Double-Negative 5 male and 1 female; Intermediate 1 male and 4 female; Double-Positive 5 female and no male. The authors state that samples were matched for demographic factors as far as possible but that sex proportions differ because of sample availability.
- Age differs between groups: Double-Negative donors were 50 to 76 years old at death (mean 64.5), Intermediate 82 to 104 (mean 90), Double-Positive 83 to 96 (mean 91). No Double-Negative donor is older than any tau-PLA-positive donor.
- Amyloid: all Double-Negative and Intermediate donors are Thal phase 0. Four of five Double-Positive donors have amyloid (Thal phase 2 to 5); the fifth (PDC59) is Thal phase 0 and Braak II.
- Post-mortem interval is not given for the 16 sequenced donors. In the 67-case histological cohort it ranges from 7 to 120 hours.
- All libraries were sequenced on one flow cell. Dates or batches of nuclei isolation and library preparation are not reported.
- The matrices are unfiltered droplets from nuclei prepared from frozen post-mortem tissue. Such preparations carry ambient RNA released during lysis, and the count of barcodes far exceeds the count of nuclei.
- Read depth per library is similar; depth per nucleus depends on how many nuclei each library captured and can vary between donors.
- Droplets containing more than one nucleus occur at a rate that rises with the number of nuclei loaded.
- In nuclear preparations, mitochondrial transcripts indicate cytoplasmic carry-over or damaged nuclei.

## 7. Prior knowledge

- AD is defined neuropathologically by amyloid-beta plaques and tangles of phosphorylated tau (DeTure and Dickson 2019). AT8 immunohistochemistry is the standard for diagnosis and staging of tau pathology (Braak et al. 2006; Alafuzoff et al. 2008).
- Tau oligomers, small soluble aggregates, are increasingly implicated. In vitro, oligomers but not monomers cause synapse loss, raise calcium levels and disturb neurotransmitter release (Usenovic et al. 2015). Injected into mice they cause more severe mitochondrial abnormalities and synaptic dysfunction than tangles do (Lagarde et al. 2022, as cited by the authors). In human brain they are found in regions without tangles and track cognitive decline.
- Tau self-interaction is thought to be among the earliest events. Soluble tau species as well as large insoluble aggregates can seed the misfolding of monomeric tau (Frost et al. 2009; Guo et al. 2016), and small soluble aggregates spread trans-synaptically (Colom-Cadena et al. 2023). Seed amplification assays detect tau seeding activity before the earliest AD stages, including in cognitively normal and young individuals (Kraus et al. 2019; Manca et al. 2023).
- Tau-PLA shows extensive multimerisation from early, pre-symptomatic Braak stages in medial temporal and hippocampal areas, before AT8, AT180 or MC1 immunohistochemistry detects pathology (Bengoa-Vergniory et al. 2021).
- Adult human neocortex contains excitatory and inhibitory neurons, astrocytes, oligodendrocytes, oligodendrocyte precursor cells, microglia and vascular cells. Marker gene lists for these brain cell types are published by the PsychENCODE consortium (Wang et al. 2018, Science 362(6420)).
- Common-variant genetic risk for AD has been mapped by large genome-wide association studies (Jansen et al. 2019; Kunkle et al. 2019).

## 8. Reporting conventions

- State, for each group comparison, which group is the reference, so that "up" and "down" are unambiguous.
- Report nuclei per cell type per donor as well as per group.
- Report gene-level results separately for each cell type and each of the three comparisons.
