# Background: Single-nucleus transcriptomes of prefrontal cortex in Alzheimer's disease

Source: Lau et al. (2020), PNAS 117(41):25800–25809. DOI 10.1073/pnas.2008762117. Methods withheld.

## 1. Question and hypotheses

Alzheimer's disease (AD) affects many brain cell types. Synapses are impaired, blood–brain barrier protection is lost and neurotrophic support is lost. How each cell type responds at the molecular level, and how heterogeneous each type is, remains poorly understood. Earlier single-nucleus studies of AD cortex described dysregulated pathways in the most abundant cell types, mainly neurons and oligodendrocytes. Two gaps motivated this study:

1. Which molecular pathways are dysregulated in AD in the less abundant cell types, especially vascular endothelial cells?
2. Does a change in the make-up of subpopulations within a cell type account for that cell type's AD-associated transcriptional changes? If so, which subpopulations are involved?

The authors set out with the general hypothesis that AD-associated transcriptional changes are cell type-specific and come partly from shifts in cell subpopulations. They did not start with a specific direction of change for any cell type.

Deliverables, from the single-nucleus data in section 5:

- The major cell types present in human prefrontal cortex nuclei, each with marker genes, and the proportion of each per donor. Whether any cell type's proportion differs between AD and control donors.
- For each major cell type, the genes whose expression differs between AD and control donors, with direction and magnitude. How far these changes are shared across cell types or specific to one. The biological processes the changed genes point to in each cell type.
- For astrocytes, oligodendrocytes, microglia and endothelial cells: the transcriptionally distinct subpopulations within each type. Which of them, if any, carry the AD-associated expression changes of their parent type. Whether their share differs between AD and control. The genes and biological processes that set any such AD-associated subpopulations apart.

## 2. Biological system

- Organism: human (*Homo sapiens*), post-mortem brain.
- Tissue: prefrontal cortex (Brodmann areas 6, 8 and 9), fresh-frozen, from the South West Dementia Brain Bank (Bristol, UK).
- Condition: AD against neurologically normal controls (NC). The clinical diagnosis of AD followed DSM-5 criteria. Group assignment used neuropathological Braak tangle stage: AD at stage 4 or above, NC at stage 2 or below.
- Exclusions at selection: other neurodegenerative diseases, vascular disease, intoxication, infection, prion disease, inflammatory disease, structural brain disorders, metabolic or nutritional disease, trauma, delirium, genetic disorders (for example Down syndrome) and other systemic disease. Some donors nonetheless carry co-pathology (cerebral amyloid angiopathy, hippocampal sclerosis, temporal-lobe TDP-43 inclusions, small vessel disease, a putaminal microinfarct; see section 3).
- Ages 60–95 years. Both sexes.
- Known biology: AD is marked by extracellular amyloid-beta deposits, neurofibrillary tangles and neuroinflammation (Fu, Wang and Ip 2019, ACS Chem Neurosci 10:872). Astrocytes, microglia and the neurovascular unit all help maintain synapses and the blood–brain barrier (Zlokovic 2011, Nat Rev Neurosci 12:723; Zhao et al. 2015, Cell 163:1064; Liddelow et al. 2017, Nature 541:481).

## 3. Experimental design

Case–control design with one library per donor: 12 AD and 9 NC donors. The AD group has 8 men and 4 women and the NC group 6 men and 3 women. Donors were chosen for age and post-mortem delay and to balance sex. *APOE* genotype was not used for selection but was determined afterwards (TaqMan). The comparison built into the design is AD against NC.

| ID | Group | Age | Sex | PMD (h) | Neuropathological diagnosis | Age-related plaque score | Braak stage | *APOE* |
|---|---|---|---|---|---|---|---|---|
| AD1 | AD | 69 | M | 7.75 | AD definite | C | 6 | E3/E3 |
| AD2 | AD | 71 | M | 14.00 | AD definite, severe CAA | C | 6 | E4/E4 |
| AD4 | AD | 72 | F | 11.50 | AD definite, severe CAA, hippocampal sclerosis | C | 6 | E4/E4 |
| AD5 | AD | 85 | M | 58.00 | AD | not recorded | 4 | E3/E4 |
| AD6 | AD | 62 | M | 24.50 | AD | C | 6 | E3/E4 |
| AD8 | AD | 69 | M | 12.00 | AD moderately severe | C | 5 | E3/E4 |
| AD9 | AD | 60 | F | 18.75 | AD definite (severe) | C | 6 | E3/E3 |
| AD10 | AD | 95 | M | 27.00 | AD probable, moderate CAA, moderate small vessel disease | B | 4 | E3/E4 |
| AD13 | AD | 78 | F | 61.00 | AD definite | C | 6 | E2/E4 |
| AD19 | AD | 87 | F | 15.00 | AD probable (NIA-AA high likelihood); TDP-43 inclusions in temporal lobe | B | 4 | E3/E3 |
| AD20 | AD | 84 | M | 13.75 | Definite AD | C | 5 | E3/E4 |
| AD21 | AD | 63 | M | 21.25 | AD definite | C | 6 | E3/E3 |
| NC3 | NC | 93 | M | 34.50 | No significant abnormality apart from a microinfarct in the putamen | 0 | 2 | E2/E3 |
| NC7 | NC | 90 | M | 5.50 | Normal | 0 | 2 | E2/E3 |
| NC11 | NC | 87 | M | 24.00 | No AD or other significant neuropathological abnormality | 0 | 2 | E3/E3 |
| NC12 | NC | 85 | M | 30.50 | Control, no significant abnormality | A | 2 | E3/E3 |
| NC14 | NC | 74 | F | 39.50 | Control, no significant abnormality | 0 | 1 | E3/E3 |
| NC15 | NC | 79 | F | 48.00 | No significant neuropathological abnormality | 0 | 2 | E3/E3 |
| NC16 | NC | 89 | M | 54.50 | Control, moderate CAA | 0 | 2 | E3/E4 |
| NC17 | NC | 78 | M | 51.50 | Control, mild small vessel disease | 0 | 2 | E3/E3 |
| NC18 | NC | 94 | F | 29.50 | Control, moderate CAA | 0 | 2 | E3/E4 |

PMD: post-mortem delay. CAA: cerebral amyloid angiopathy. Mean age is 74.6 years for AD and 85.4 years for NC. The table is from the paper's Dataset S1. No processing dates or batch labels are reported.

## 4. Sample preparation and sequencing

- Nuclei were isolated from frozen tissue by Dounce homogenisation (25 strokes, loose pestle) in a sucrose–KCl–MgCl2–tricine buffer. The buffer contained dithiothreitol, spermine, spermidine, protease inhibitors, actinomycin (5 µg/mL), 0.32 % NP-40 and 0.04 % BSA, and all buffers carried RNase inhibitor. Nuclei were purified through an OptiPrep gradient (10,000 × g, 20 min, 4 °C), washed and resuspended in DMEM/F12 with 10 % FBS. The protocol followed Renthal et al. 2018 (Nat Neurosci 21:1670) with minor changes.
- Purity was checked by flow cytometry: more than 95 % DAPI-positive nuclei in every sample. No sorting or enrichment for any cell type was done, so the nuclei represent the whole tissue.
- Library: 10x Genomics Chromium Single Cell 3′ v3 (catalogue 1000078). 40 µL of nucleus suspension at 400 nuclei/µL was loaded per sample, so about 16,000 nuclei were targeted per donor. One donor per channel; no multiplexing.
- Library QC: Qubit and Fragment Analyzer.
- Sequencing: paired-end on an Illumina NovaSeq 6000 (by Novogene), at least 200 GB of raw data per library.
- Nuclear RNA includes a large share of unspliced pre-mRNA, so many reads fall in introns.

## 5. Data

- **GEO series GSE157827.** This is the only dataset you are given, and all deliverables in section 1 come from it. It holds 21 per-donor count matrices in 10x format (matrix, barcodes and features files), one per donor in section 3. They contain raw integer UMI counts and have already had cell calling applied: only barcodes the data generators' default cell-calling step classed as cell-associated are kept, with no further filtering. The 21 matrices together hold 179,392 barcodes and 33,538 genes. According to the data generators, reads were aligned to GRCh38 with a reference built to count pre-mRNA (introns included). Raw reads (FASTQ) are not part of what you are given.
- Per-sample metadata on GEO gives diagnosis (AD or control) only. Age, sex, PMD, Braak stage, plaque score and *APOE* genotype are in the table in section 3. GEO sample names are expected to follow the donor IDs in that table. Check this against the deposit before use.
- The deposit has no per-cell metadata, no cell-type labels and no cluster assignments.
- No external expression data (other human cohorts, mouse models, or gene lists from earlier single-nucleus AD studies) are provided, and none are part of the task.

## 6. Known structure and caveats in the data

- Each library is one donor, so donor and library are fully confounded. All libraries used the same chemistry and sequencing provider. No batch structure beyond donor is reported.
- PMD varies widely (5.5–61 h).
- The AD group is on average about 11 years younger than the NC group. Ages overlap only partly.
- The sexes are present in a similar ratio in both groups (2:1 men to women), but group sizes are small.
- Several donors carry co-pathology (section 3). Three NC donors have CAA or small vessel disease, and one AD donor has TDP-43 inclusions.
- About 16,000 nuclei were targeted per library. The number recovered per library is expected to vary.
- Nuclei from post-mortem tissue carry ambient RNA, and mitochondrial transcripts in nuclear preparations reflect contaminating cytoplasm or damaged nuclei.
- Endothelial cells, pericytes and microglia are minor populations in cortical nuclei, so per-donor counts of these cells are small. Earlier single-nucleus AD studies sampled few endothelial nuclei.
- Group assignment rests on Braak stage. Plaque score and clinical severity vary within the AD group.

## 7. Prior knowledge

- Human cortex single-nucleus profiles contain excitatory neurons, inhibitory neurons, astrocytes, oligodendrocytes, oligodendrocyte precursor cells, microglia and vascular cells (endothelial cells, pericytes). Canonical markers used in the field:
  - astrocytes: *AQP4*, *GFAP*, *ALDH1L1*
  - endothelial cells: *CLDN5*, *PECAM1*
  - excitatory neurons: *SLC17A7*, *CAMK2A*
  - inhibitory neurons: *GAD1*, *GAD2*
  - microglia: *CSF1R*, *P2RY12*, *CX3CR1*
  - oligodendrocytes: *MBP*, *PLP1*, *MOBP*
  - oligodendrocyte precursor cells: *PDGFRA*, *VCAN*

  Sources: Mathys et al. 2019, Nature 570:332; Grubman et al. 2019, Nat Neurosci 22:2087; Zhou et al. 2020, Nat Med 26:131.
- Jäkel et al. 2019 (Nature 566:543) give a human single-nucleus reference for oligodendrocyte-lineage and other glial cell types, with cell type-specific gene expression patterns.
- Habib et al. 2017 (Nat Methods 14:955) report typical numbers of genes and transcripts detected per nucleus in human post-mortem single-nucleus RNA-seq, as a quality benchmark.
- Earlier single-nucleus studies of AD cortex (Mathys 2019, prefrontal cortex; Grubman 2019, entorhinal cortex; Wang et al. 2020, Mol Neurodegener 15:38) found cell type-specific dysregulation, chiefly of synaptic pathways in neurons and of myelination in oligodendrocytes. They did not resolve endothelial changes or subpopulation contributions.
- Synaptic dysfunction is an early feature of AD (Snyder et al. 2005, Nat Neurosci 8:1051; Scheff et al. 2006, Neurobiol Aging 27:1372; Chen, Fu and Ip 2019, Pharmacol Ther 195:186). Glutamate-mediated excitotoxicity is implicated in AD neurodegeneration (Hynd et al. 2004, Neurochem Int 45:583).
- Glia support synapses: microglia through BDNF (Parkhurst et al. 2013, Cell 155:1596) and astrocytes through thrombospondins (Christopherson et al. 2005, Cell 120:421). Activated microglia induce neurotoxic reactive astrocytes (Liddelow et al. 2017).
- The neurovascular unit and blood–brain barrier are disrupted in AD (Zlokovic 2011; Zhao et al. 2015).
- Neuroinflammation is a hallmark of AD and a therapeutic target (Fu, Wang and Ip 2019).

## 8. Reporting conventions

- Report cell-type and subpopulation proportions per donor, summarised by group with a measure of spread.
- Report expression differences as AD relative to NC.
