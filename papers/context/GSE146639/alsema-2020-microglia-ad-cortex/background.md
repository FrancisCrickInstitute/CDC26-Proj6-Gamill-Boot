# Background: Microglia from Alzheimer's disease donors and non-demented elderly in acute human post-mortem cortex

Source: Alsema et al. (2020), Frontiers in Molecular Neuroscience 13:134. DOI 10.3389/fnmol.2020.00134. Methods withheld.

## 1. Question and hypotheses

The authors asked whether microglia acutely isolated from the post-mortem cortex of donors with end-stage Alzheimer's disease (AD) differ transcriptionally from microglia of non-demented elderly donors, both as a bulk population and as individual cells. They also set out to describe the effects of donor sex and of brain region on the microglial transcriptome.

Hypotheses they set out with:

- Microglia from AD donors differ in gene expression from microglia of non-demented donors, whether or not those non-demented donors carry amyloid or tau pathology.
- The genes that define disease-associated microglia in amyloid mouse models are altered in microglia from human AD cortex.
- AD-associated expression changes may be confined to a small subpopulation of microglia close to amyloid plaques. Such a change would be diluted in the average profile of a bulk sample and should be easier to see in individual cells.
- Different microglial subpopulations, such as plaque-associated and homeostatic microglia, are present in the AD brain, and profiling a larger number of microglia from the same donor would allow relatively small subpopulations to be found.

Deliverables, in the authors' terms:

1. Whether the sorted cells are microglia, free of other brain and blood cell types, in the bulk samples and among the single cells.
2. For the bulk samples: what the main sources of variation between samples are, and how they relate to donor, donor group, sex, brain region and age.
3. For the bulk samples: which genes differ in expression between male and female donors; between the parietal and the frontal region of the same donor; between AD and control donors without pathology; and between AD and control donors with pathology.
4. Whether the genes of the mouse disease-associated microglia signature differ between donor groups in the bulk samples.
5. For the plate-based single-cell data from 14 donors: which transcriptionally distinct subpopulations of microglia exist, which genes and biological functions characterise each, how the cells of each donor and each donor group are distributed over them, and whether any subpopulation is specific to, or enriched in, AD donors.
6. Whether any of those subpopulations shows raised or lowered expression of published neurodegeneration-associated microglia gene signatures (section 7).
7. For the two donors profiled at higher cell number with the droplet-based platform (one AD, one with mild cognitive impairment): which subpopulations are present among a donor's microglia, which genes characterise them, and whether any resembles the disease-associated signatures.

## 2. Biological system

- Organism: human, post-mortem. Donors aged 55 to 103 years, both sexes.
- Tissue: neocortex, two regions: superior parietal lobe (LPS) and superior frontal gyrus (GFS). Autopsies were performed on average within 6 hours of death, and the tissue was processed fresh (not frozen).
- Cell type: microglia, the tissue-resident macrophages of the central nervous system, purified by flow cytometry (section 4).
- Condition: sporadic AD at end stage, compared with non-demented elderly donors. AD is characterised by extracellular deposits of amyloid-beta and intraneuronal neurofibrillary tangles of hyperphosphorylated tau in the neocortex (Hyman and Trojanowski, 1997).
- Donor groups, assigned from the brain bank's clinical diagnostic report together with the authors' immunohistochemistry for amyloid-beta and hyperphosphorylated tau on tissue from the same donors:
  - CTR: no dementia, no amyloid-beta plaques and no hyperphosphorylated tau.
  - CTR+: no dementia, amyloid-beta plaques and/or hyperphosphorylated tau present.
  - AD: dementia with an AD diagnosis, amyloid-beta plaques and/or hyperphosphorylated tau present.
  - MCI: one donor with mild cognitive impairment, with amyloid-beta and hyperphosphorylated tau present.
  The split of non-demented donors into CTR and CTR+ was made so that the CTR group would be free of undiagnosed AD.

## 3. Experimental design

Twenty-seven donors in total (25 from the Netherlands Brain Bank, NBB; two from the NeuroBiobank of the Institute Born-Bunge, NBB-IBB): CTR n = 6, CTR+ n = 9, AD n = 11, MCI n = 1. Three datasets were generated:

- **Bulk RNA-seq** of sorted microglia: 25 samples (13 LPS, 12 GFS) from 17 donors (CTR 3, CTR+ 7, AD 7). Eight donors contributed both regions.
- **Plate-based single-cell RNA-seq** (barcoded Smart-seq2, "bc-Smart-seq2") of sorted microglia from the LPS of 14 donors (CTR 4, CTR+ 5, MCI 1, AD 4).
- **Droplet-based single-cell RNA-seq** (10x Genomics Chromium) of sorted microglia from the LPS of two of those 14 donors: 2018-135 (AD) and 2019-010 (MCI).

Four donors (2018-018, 2018-021, 2018-064, 2018-090) are in both the bulk and the single-cell cohort.

The design was built for these comparisons: male against female donors; LPS against GFS within the same donor; AD against CTR and AD against CTR+; and, among single cells, the composition and state of microglia across donor groups.

Bulk samples (from the paper's Supplementary Table S1; all tissue was dissociated mechanically; all donors are from the NBB). The sample label is the form the paper uses in its own tables.

| Sample label | Donor | Group | Region | Sex | Age (y) | Post-mortem delay (h:min) | pH | RIN | Braak stage | Braak Lewy-body stage |
|---|---|---|---|---|---|---|---|---|---|---|
| 2016-038-GFS-F-CTR+ | 2016-038 | CTR+ | GFS | F | 85 | 7:05 | 6.52 | 6.8 | 3 | not given |
| 2016-046-LPS-F-CTR+ | 2016-046 | CTR+ | LPS | F | 92 | 6:51 | 6.6 | 5.7 | 2 | 3 |
| 2016-080-LPS-M-CTR+ | 2016-080 | CTR+ | LPS | M | 83 | 5:05 | 7.12 | 8.7 | 2 | 2 |
| 2016-080-GFS-M-CTR+ | 2016-080 | CTR+ | GFS | M | 83 | 5:05 | 7.12 | 9.2 | 2 | 2 |
| 2016-105-LPS-M-AD | 2016-105 | AD | LPS | M | 68 | 9:15 | 6.32 | 8.4 | 5 | 0 |
| 2016-105-GFS-M-AD | 2016-105 | AD | GFS | M | 68 | 9:15 | 6.32 | 8.7 | 5 | 0 |
| 2017-005-LPS-F-CTR | 2017-005 | CTR | LPS | F | 60 | 5:30 | 7.07 | 9.7 | 0 | not given |
| 2017-005-GFS-F-CTR | 2017-005 | CTR | GFS | F | 60 | 5:30 | 7.07 | 9.7 | 0 | not given |
| 2017-024-LPS-M-AD | 2017-024 | AD | LPS | M | 59 | 6:30 | 6.88 | 9.5 | 5 | 5 |
| 2017-024-GFS-M-AD | 2017-024 | AD | GFS | M | 59 | 6:30 | 6.88 | 9.5 | 5 | 5 |
| 2017-039-LPS-M-AD | 2017-039 | AD | LPS | M | 88 | 8:35 | 6.59 | 7.1 | 5 | not given |
| 2017-039-GFS-M-AD | 2017-039 | AD | GFS | M | 88 | 8:35 | 6.59 | 9.1 | 5 | not given |
| 2017-078-LPS-F-CTR+ | 2017-078 | CTR+ | LPS | F | 88 | 10:00 | 6.66 | 8.3 | 4 | not given |
| 2017-078-GFS-F-CTR+ | 2017-078 | CTR+ | GFS | F | 88 | 10:00 | 6.66 | 7.9 | 4 | not given |
| 2017-098-LPS-M-AD | 2017-098 | AD | LPS | M | 82 | 7:30 | not available | 7.7 | 5 | not given |
| 2017-102-GFS-F-AD | 2017-102 | AD | GFS | F | 98 | 6:05 | 6.92 | 9.9 | 5 | 0 |
| 2017-124-LPS-F-CTR | 2017-124 | CTR | LPS | F | 55 | 7:30 | not available | 8.5 | 1 | 0 |
| 2018-018-LPS-F-CTR | 2018-018 | CTR | LPS | F | 82 | 5:30 | 6.63 | 8.5 | 2 | not given |
| 2018-018-GFS-F-CTR | 2018-018 | CTR | GFS | F | 82 | 5:30 | 6.63 | 8.6 | 2 | not given |
| 2018-021-LPS-M-CTR+ | 2018-021 | CTR+ | LPS | M | 92 | 8:50 | 6.89 | 9.5 | not available | not given |
| 2018-021-GFS-M-CTR+ | 2018-021 | CTR+ | GFS | M | 92 | 8:50 | 6.89 | 9.5 | not available | not given |
| 2018-014-GFS-M-AD | 2018-014 | AD | GFS | M | 89 | 5:55 | 6.63 | 9.5 | 4 | not given |
| 2018-034-GFS-M-AD | 2018-034 | AD | GFS | M | 78 | 6:35 | 6.61 | 5.1 | 6 | not given |
| 2018-064-LPS-F-CTR+ | 2018-064 | CTR+ | LPS | F | 103 | 9:50 | 8.3 | 9.4 | not available | not given |
| 2018-090-LPS-M-CTR+ | 2018-090 | CTR+ | LPS | M | 97 | 5:10 | 6.65 | 6.6 | not available | not given |

Supplementary Table S1 also records cause of death, a free-text autopsy report and medication in the last three months for some donors.

Single-cell donors (from Supplementary Table S2; all tissue is LPS):

| Donor | Group | Sex | Age (y) | Post-mortem delay (h:min) | pH | Brain bank | Platform |
|---|---|---|---|---|---|---|---|
| 2018-018 | CTR | F | 82 | 5:30 | 6.48 | NBB | bc-Smart-seq2 |
| 2018-112 | CTR | F | 95 | 4:21 | 6.59 | NBB | bc-Smart-seq2 |
| 2019-042 | CTR | M | 82 | 6:30 | 6.53 | NBB | bc-Smart-seq2 |
| iB6408-BA7 | CTR | M | 76 | not available | not available | NBB-IBB | bc-Smart-seq2 |
| 2018-021 | CTR+ | M | 92 | 8:50 | 6.89 | NBB | bc-Smart-seq2 |
| 2018-064 | CTR+ | F | 103 | 9:50 | 8.3 | NBB | bc-Smart-seq2 |
| 2018-090 | CTR+ | M | 97 | 5:10 | 6.65 | NBB | bc-Smart-seq2 |
| 2018-105 | CTR+ | M | 86 | 6:45 | 6.39 | NBB | bc-Smart-seq2 |
| 2018-120 | CTR+ | M | 72 | 6:55 | 6.81 | NBB | bc-Smart-seq2 |
| 2019-010 | MCI | F | 77 | not available | not available | NBB | bc-Smart-seq2 and 10x |
| 2018-135 | AD | F | 81 | 4:05 | 6.46 | NBB | bc-Smart-seq2 and 10x |
| 2019-030 | AD | M | 77 | 4:26 | 6.63 | NBB | bc-Smart-seq2 |
| 2019-032 | AD | M | 92 | 5:50 | 6.35 | NBB | bc-Smart-seq2 |
| iB6399-BA7 | AD | F | 88 | not available | not available | NBB-IBB | bc-Smart-seq2 |

Supplementary Table S2 writes most post-mortem delays as hours.minutes (for example "8.5" for the donor listed as 08:50 in Table S1); they are converted here. The pH of donor 2018-018 is 6.63 in Table S1 and 6.48 in Table S2. Donor 2018-135 had a high amyloid-beta burden and modest hyperphosphorylated tau in the LPS; donor 2019-010 had moderate amyloid-beta pathology and high levels of hyperphosphorylated tau deposits.

Technical grouping of the libraries:

- Bulk: the libraries were combined at equal molar input into two sequencing pools (the paper says 13 samples each, although it reports 25 samples). Which sample went into which pool is not given.
- bc-Smart-seq2: single cells were sorted into 384-well plates. The cDNA of 84 cells was multiplexed into one pool; each pool received one of 12 pool-specific Nextera indices; pools from 10 different donors (840 cells in total) were combined into one "superpool" per sequencing run. The cells of each donor were deliberately spread over several sequencing runs.
- 10x: one library per donor.

## 4. Sample preparation and sequencing

- Dissociation: mechanical, with a glass Dounce homogeniser, on ice throughout, with centrifugation at 4 °C; no enzymatic digestion. The homogenate was passed through 300 µm and 106 µm sieves, and myelin and lipids were cleared by two Percoll gradient steps (protocol of Galatro et al., 2017a,b, with minor modifications).
- Sorting: cells were Fc-blocked and stained with FITC anti-human CD45 and PE anti-human CD11B; DAPI and DRAQ5 were added before sorting. Single, viable microglia were defined as DAPI-negative, DRAQ5-positive, CD45-positive and CD11B-positive and sorted on a Beckman Coulter MoFlo XDP or Astrios. Because subpopulations of microglia might differ slightly in CD45 and CD11B levels, a broader CD45+CD11B+ gate was used for the single-cell experiments and a narrower one for the bulk samples.
- Bulk libraries: microglia were sorted into RNAlater and lysed in RLT Plus buffer; total RNA was extracted with the RNeasy Plus Micro kit; RIN values ranged from 5.1 to 9.9. Poly(A)+ RNA was selected with NEXTflex Poly(A) beads and libraries were made with the NEXTflex Rapid Directional qRNA-Seq kit (BIOO Scientific), a stranded kit that attaches 9-base molecular labels to the fragments so that PCR duplicates can be recognised. Sequencing: Illumina NextSeq 500, 75 bp paired-end, 5 % PhiX. Samples have a median of about 32 million reads.
- bc-Smart-seq2 libraries: 15,792 single microglia were sorted into lysis buffer with a barcoded oligo-dT primer and stored at -80 °C for at most one month. The protocol is Smart-seq2 (Picelli et al., 2014) modified to give 3' rather than full-length libraries (Uniken Venema et al., 2019): the oligo-dT primer carries a cell-specific barcode and a unique molecular identifier (UMI); reverse transcription uses a barcoded template-switching oligo; 25 cycles of cDNA amplification; pooling of 84 cells; tagmentation and indexing with Nextera XT. Sequencing: Illumina NextSeq 500 with a custom read 1 primer, 7 % PhiX, on average 26 million reads per pool, about 350,000 raw reads per cell.
- 10x libraries: about 25,000 microglia were sorted from each of the two samples and processed immediately with the Chromium Single Cell 3' Reagent Kit v2. Sequencing: Illumina NextSeq 500, on average about 42,500 raw reads per cell. The number of cells loaded on the chip is not stated beyond the number sorted.

## 5. Data

All three of the paper's own datasets are deposited under one GEO series, **GSE146639**: the bulk RNA-seq of sorted microglia, the bc-Smart-seq2 single-cell data and the 10x single-cell data. No dataset of the paper sits under another accession, and none is withheld. The published gene lists the authors drew on from other studies (section 7) are not part of the deposit.

What the deposit contains, as established by inspecting the downloaded GEO supplementary files:

- Count-level data for all three datasets; no processed analysis objects.
- bc-Smart-seq2: UMI counts for about 11,800 cells, before any selection of cells on quality.
- 10x: unfiltered droplet matrices for the two donors, that is, every barcode, with cell-containing droplets not yet separated from empty ones.
- Bulk: gene-level expression for the sorted-microglia samples. The paper's own tables identify bulk genes by Ensembl gene ID and samples by labels of the form `donor-region-sex-group` (section 3).
- No per-cell metadata table and no cell-type or subpopulation labels ship with the deposit. The donor of a cell, where recoverable, has to be taken from the deposit's sample records and its file or column naming; donor group, sex, age and the other donor-level variables are in the tables of section 3.

The counts were produced by the authors from reads mapped to the human GRCh38 genome with Ensembl gene annotation. Raw reads are linked from the series through SRA but are not among the supplied files.

The analysis is to start from these count-level files. Nothing in the deposit is known to carry the authors' cell labels or groupings of cells; if any file turns out to carry such assignments, they are the authors' output and are not to be used.

## 6. Known structure and caveats in the data

- Group sizes are small and unequal. The bulk CTR group has three donors (two with a GFS sample, three with an LPS sample). By region the bulk samples are: GFS CTR 2, CTR+ 4, AD 6; LPS CTR 3, CTR+ 6, AD 4.
- Sex and age are not balanced over groups. In the bulk cohort all three CTR donors are female and six of the seven AD donors are male; CTR donors are 55 to 82 years old, CTR+ donors 83 to 103 and AD donors 59 to 98.
- Only eight of the 17 bulk donors have both regions; the other nine contribute one region each.
- RNA integrity of the bulk samples varies (RIN 5.1 to 9.9), as do post-mortem delay (about 4 to 10 hours), tissue pH, cause of death, comorbidity and medication.
- Braak stage is missing for several CTR+ donors; where given, CTR+ donors range from stage 2 to 4 and AD donors from 4 to 6.
- The sorting gate was narrower for the bulk samples than for the single cells.
- The single-cell data are from the LPS only.
- bc-Smart-seq2 cells of one donor are spread over several pools, pool indices and sequencing runs (section 3).
- The two single-cell platforms differ greatly in depth per cell: about 350,000 raw reads per cell for bc-Smart-seq2, against about 42,500 raw reads per cell for 10x.
- The 10x data are one donor per diagnosis with no replicate, so donor and diagnosis cannot be separated there.

## 7. Prior knowledge

AD genetics and microglia:

- Genes associated with susceptibility to sporadic AD are preferentially expressed in microglia, including APOE, CR1, CD33, INPP5D, PLCG2, MS4A6A and TREM2 (Ulrich et al., 2014; Sarlus and Heneka, 2017). AD SNP heritability is enriched in microglial enhancers (Nott et al., 2019).
- In AD mouse models microglia surround amyloid-beta plaques, interact with insoluble amyloid-beta and change their transcription (Kamphuis et al., 2016; Keren-Shaul et al., 2017; Krasemann et al., 2017; Yin et al., 2017). The functional changes of microglia in AD appear to be diverse (Friedman et al., 2018).

Microglial states described in mouse models:

- A neurodegeneration-associated phenotype (Krasemann et al., 2017), associated with plaques and triggered by phagocytosis of apoptotic neurons: increased Spp1, Itgax, Axl, Lilrb4, Clec7a, Ccl2, Csf1 and Apoe; decreased P2ry12, Tmem119, Olfml3, Csf1r, Rhob, Cx3cr1, Tgfb1, Mef2a, Mafb and Sall1.
- Disease-associated microglia, DAM (Keren-Shaul et al., 2017), found around plaques in 5xFAD mice, arising in two stages: a Trem2-independent stage with increased Tyrobp, Apoe and B2m and decreased homeostatic genes, then a Trem2-dependent stage with induction of lipid-metabolism and phagocytosis genes (Trem2, Spp1, Itgax, Axl, Lilrb4, Clec7a, Cst7, Ctsl, Lpl, Cd9, Csf1, Ccl6, Cd68 and more; the paper prints "Cts7" for Cst7). That study's supplementary material gives the full comparison of the DAM population with homeostatic microglia.
- Activated response microglia, which overlap with DAM, and a separate population of interferon response microglia, in AppNL-G-F mice (Sala Frigerio et al., 2019).

Human studies:

- Olah et al. (2018) profiled acutely isolated single human microglia from donors with varied neuropathology and described 23 subpopulations, five of which showed raised expression of DAM signature genes; the donors were too diverse to tie the changes to AD.
- Mathys et al. (2019) profiled single nuclei from the prefrontal cortex of 48 donors with and without AD pathology, including about 2,400 microglia (about 50 per donor) and published marker genes for the microglial subpopulations they describe.
- Friedman et al. (2018) compared myeloid expression profiles from AD tissue and several neurodegeneration mouse models and published gene modules of myeloid activation, among them a "neurodegeneration-related" module.

Cell-type reference profiles and markers:

- Published expression profiles of relevant cell types: adult human cortical microglia (Galatro et al., 2017a), cell types of the developing human prefrontal cortex (Zhong et al., 2018) and nuclei of the human central nervous system (Lake et al., 2016).
- Canonical markers of cell types that could contaminate a microglia preparation: RBFOX3 (neurons), MOG (oligodendrocytes), GFAP (astrocytes), CCR2 (circulating monocytes), HBA1 (erythrocytes). Homeostatic microglia genes include P2RY12, TMEM119, CX3CR1, CSF1R, OLFML3 and SALL1.

The full gene lists of Keren-Shaul et al. (2017), Friedman et al. (2018) and Mathys et al. (2019) are in those papers' supplementary material and are not in the deposit. Mouse gene symbols above are as printed in the paper; human orthologues are needed to use them here.

## 8. Reporting conventions

- State the number of samples or donors in each group for every comparison, because the groups are small and differ by region.
- Report the distribution of cells over subpopulations per donor, not pooled over donors.
- Report gene-level differences with an effect size and a significance value adjusted for the number of genes tested.
