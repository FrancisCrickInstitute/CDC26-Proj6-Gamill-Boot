# Background: Single-nucleus transcriptomics of the Parkinson's disease prefrontal cortex

Source: Zhu et al. (2024), Science Translational Medicine 16, eabo1997. DOI 10.1126/scitranslmed.abo1997. Methods withheld.

## 1. Question and hypotheses

Parkinson's disease (PD) is defined by loss of substantia nigra neurons and by intracellular α-synuclein aggregates (Lewy bodies and Lewy neurites), but in late-stage disease the pathology reaches the neocortex. The authors asked which cell populations of the prefrontal cortex are selectively vulnerable in late-stage PD, and what changes in each of them at the level of gene expression.

They set out with these open questions and hypotheses:

- PD pathogenesis may be mediated in part by inflammatory processes involving glial and immune cells. Whether such processes are present in the cortex in sporadic disease, and in which cells, was not known.
- The relative contributions of neuronal and glial populations to PD pathophysiology were not known. Bulk tissue studies of this region could not separate a change in a cell type's expression from a change in its abundance.
- Lewy pathology in the cortex varies between patients. The authors wanted to know whether the burden of pathology measured in each donor's tissue is related to gene expression in the neurons of the same tissue.
- Genes that cause familial PD may also be altered in sporadic PD. The authors wanted to know in which cell types these genes are expressed and whether their expression differs in disease.
- Neurons, glia and immune cells signal to each other through secreted and surface ligands and receptors. The authors wanted to know whether this signalling differs in the PD cortex.

Deliverables for this benchmark, all from the single-nucleus RNA data described in section 5 and the donor table in section 3:

1. The cell types present in the prefrontal cortex samples, and whether the relative abundance of any of them differs between PD and control donors.
2. The extent to which donor characteristics other than diagnosis (sex, age, post-mortem interval) account for differences between samples.
3. For each cell type, the genes and the biological processes that are changed in PD relative to controls, and how the response of neurons compares with that of glia.
4. Whether the donor-level Lewy pathology score is related to gene expression in excitatory and in inhibitory neurons, and which biological processes are positively and negatively associated with it.
5. The expression of familial PD genes (the PARK loci) and of *GBA* across cell types, whether it differs between PD and control, and whether in neurons it is related to the Lewy pathology score.
6. The ligand-receptor signalling between cell types that differs between PD and control brains, in particular between neurons, glia and immune cells.

The paper also relates the transcriptomic data to a proteomic dataset from the same donors, to genetic association data, to nascent-versus-mature transcript dynamics, and to published Alzheimer's disease datasets. Those parts need data that are not in the material provided here (section 5) and are not deliverables.

## 2. Biological system

- Organism: human, post-mortem.
- Tissue: prefrontal cortex, Brodmann area 9 (dorsolateral prefrontal cortex), fresh frozen and stored at −80 °C.
- Condition: idiopathic, late-stage Parkinson's disease, against non-diseased controls.
- Donors: 6 PD (3 female, 3 male; 72 to 96 years) and 6 controls (3 female, 3 male; 63 to 81 years). Disease duration in the PD group was 10 to 27 years where recorded.
- The prefrontal cortex is a projection area that shows Lewy bodies and Lewy neurites in late-stage PD (Braak et al. 2003, Neurobiol. Aging 24:197).
- Tissue came from the brain tissue biorepository at the Nathan Kline Institute and New York University Grossman School of Medicine. Donors were allocated to the PD or control group on the basis of clinical diagnosis and brain pathology.

## 3. Experimental design

Two groups, PD and healthy control (HC), six donors each, one tissue sample and one sequencing library per donor. The design was built for the comparison of PD with HC. The authors describe the groups as sex- and age-matched. Samples were paired, one PD with one control of the same sex and similar age, "for batches of experiments"; the paper does not say which samples formed each pair or give processing dates. Investigators were not blinded to diagnosis.

Donor table (from the paper's table of post-mortem cases). PMI is the post-mortem interval. The Lewy pathology score was measured by the authors on the same tissue block as was used for sequencing (see below the table).

| Donor | Case | Diagnosis | Sex | Age (y) | PMI (h) | Brain weight (g) | APOE | Race | Tau Braak stage | Disease duration (y) | Lewy pathology score |
|---|---|---|---|---|---|---|---|---|---|---|---|
| HC01 | hSDG07 | Control | F | 81 | 8 | 1025 | 3,3 | B | I | 0 | 0 |
| HC02 | hSDG13 | Control | F | 65 | 19 | 1207 | 3,3 | W | 0 | 0 | 0 |
| HC03 | hSDG101 | Control | F | 72 | 7 | 1406 | 2,3 | W | II | 0 | 0 |
| HC04 | hSDG10 | Control | M | 70 | 10.5 | 1388 | 3,3 | W | I | 0 | 0 |
| HC05 | hSDG30 | Control | M | 63 | 5 | 1360 | not given | B | I | 0 | 0 |
| HC06 | hSDG99 | Control | M | 69 | 11 | 1625 | 3,3 | W | II | 0 | 0 |
| PD01 | hSDG151 | Idiopathic PD | F | 81 | 8 | 1212 | 2,3 | W | I | 12 | 0.1 |
| PD02 | hSDG197 | Idiopathic PD | F | 72 | 6 | 1177 | 3,3 | W | I | 27 | 2.5 |
| PD03 | hSDG208 | Idiopathic PD | F | 77 | 7 | 1180 | 3,3 | W | I | 12 | 0.9 |
| PD04 | hSDG142 | Idiopathic PD | M | 79 | 5.5 | 1340 | 3,3 | W | I | 26 | 4.7 |
| PD05 | hSDG148 | Idiopathic PD | M | 96 | 6 | 1178 | 3,3 | W | II | 10 | 11.9 |
| PD06 | hSDG199 | Idiopathic PD | M | 86 | 13 | 1580 | 3,3 | W | III | not given | 6.8 |

Lewy pathology score. Slabs of the frozen prefrontal cortex that remained after sequencing were formalin-fixed, paraffin-embedded and stained for phospho-serine-129 α-synuclein. Scoring was done blind. The Lewy neurite score is the mean number of stained neurites in 10 consecutive high-power fields (400× magnification); the Lewy body score is the mean number of stained Lewy bodies counted in the same way. The combined score in the table is the Lewy neurite score plus ten times the Lewy body score. Controls had no pathology.

## 4. Sample preparation and sequencing

- Nuclei were isolated from 50 to 100 mg of fresh-frozen tissue by Dounce homogenisation in a 2 M sucrose buffer followed by ultracentrifugation through a sucrose cushion (24,000 rpm, 60 min, 4 °C). All steps were on ice or at 4 °C, with RNase inhibitor.
- No sorting, antibody selection or enrichment of any kind was applied: the libraries sample all nuclei of the tissue without selection for neurons or for immune cells.
- Nuclei were counted on a haemocytometer with Trypan Blue and resuspended at 500 to 1000 nuclei per microlitre for loading. The number of nuclei loaded per channel is not stated.
- Libraries: 10x Genomics Chromium Single Cell 3′ Reagent Kit, v3 chemistry, one channel per donor.
- Sequencing: Illumina NovaSeq 6000, S4 flow cell, about 300 million reads per sample, which the authors give as 50,000 to 100,000 reads per nucleus on average. Read lengths are not stated.
- Library preparation and sequencing were done at the Yale Center for Genome Analysis.

## 5. Data

Provided for this benchmark: the GEO series **GSE202210**.

- The series holds the single-nucleus RNA-seq data for the 12 donors in section 3 (6 PD, 6 control) as raw (integer, un-normalised) gene-by-nucleus UMI counts. The paper describes this layer as the "processed data of the gene expression matrix". The agent starts from these count matrices. The file format and layout are those of the deposit's own file listing.
- The counts were produced by the authors from the sequencing reads against the human GRCh38 reference, with reads from introns counted as well as reads from exons, as is usual for nuclear RNA.
- The deposit contains raw counts only: no normalised matrix, no per-nucleus metadata table and no processed object. It carries no cell-type labels or other per-nucleus annotations from the authors. Identify the donor and diagnosis of each sample from the GEO sample records and match them to the table in section 3, which holds the other donor covariates.
- The raw reads (FASTQ) are in the Sequence Read Archive under the same series. They are not part of the material provided.
- The paper's own supplementary tables (cell-type counts, gene lists and interaction tables) are the authors' results. They are not provided and must not be used.

Datasets the paper used that are **not** in GSE202210 and are not provided:

| Dataset | Where it sits | Status here |
|---|---|---|
| Label-free quantitative mass spectrometry of the same 12 tissues | ProteomeXchange/PRIDE PXD030142 | Not provided |
| PD genome-wide association summary statistics (NINDS Genome-Wide Genotyping in Parkinson's Disease) | dbGaP phs000089.v3.p2 | Not provided |
| Published Alzheimer's disease single-nucleus data, prefrontal cortex BA10, 24 AD and 24 controls (Mathys et al. 2019) | Published tables of that paper; no accession given in this paper | Not provided |
| Published Alzheimer's disease microglia data across brain regions (Sun et al. 2023) and PD substantia nigra dopamine neuron data (Kamath et al. 2022) | Published tables of those papers; no accession given in this paper | Not provided |
| Published Alzheimer's disease proteome, BA9, 10 AD and 10 controls (Ping et al. 2018) | Published data of that paper | Not provided |
| Tissue sections from separate validation cohorts (Banner Sun Health Research Institute, Yale Alzheimer's Disease Research Center), used for in situ hybridisation | Imaging only, not deposited | Not provided |

## 6. Known structure and caveats in the data

- The groups are small: six donors each.
- The groups are balanced for sex (3 F, 3 M each). They are not balanced for age: the PD donors are older on average (mean about 82 years, against 70 years for controls), and the oldest donor (96 years) is a PD case.
- Post-mortem interval ranges from 5 to 19 hours; the longest is in a control.
- Tau pathology is low in all donors (Braak 0 to III); the highest stage is in a PD donor. APOE genotype is 3,3 in most donors, 2,3 in two, and missing in one.
- Lewy pathology varies widely within the PD group, from almost none (0.1) to 11.9. All controls score zero, so the score is confounded with diagnosis when all 12 donors are considered together.
- Samples were processed in PD-control pairs, but the pair and batch membership of each sample is not reported.
- The data are from nuclei, not whole cells. Nuclear RNA is rich in unspliced transcripts, and transcripts that reside mainly in the cytoplasm are under-represented.
- Because nothing was enriched, rare populations of the cortex (for example vascular and immune cells) are expected to be represented by few nuclei, and the number of nuclei recovered may differ between donors.
- Each donor contributes one library, so donor and library are the same unit; nuclei from one donor are not independent observations.

## 7. Prior knowledge

Cell types of the adult human prefrontal cortex and marker genes the authors treated as established:

| Cell type | Marker |
|---|---|
| Neurons (all) | *GRIN1* |
| Excitatory neurons | *SLC17A7* |
| Inhibitory neurons | *GAD1* |
| Astrocytes | *AQP4* |
| Microglia | *ITGAM* |
| Oligodendrocytes | *MBP* |
| Oligodendrocyte precursor cells | *PDGFRA* |
| Endothelial cells | *CLDN5* |

- Neuroinflammatory pathways involving glial cells and the adaptive immune system have been proposed to contribute to PD and to Alzheimer's disease (Lindestam Arlehamn et al. 2019, Curr. Opin. Immunol. 59:115).
- Bulk transcriptomic study of the PD prefrontal cortex found that apparent expression signatures were driven by changes in cell composition, which argued for cell-type resolution (Nido et al. 2020, Acta Neuropathol. Commun. 8:55).
- Single-cell and single-nucleus methods had only begun to be applied to post-mortem PD brain tissue when the study was done (Ma and Lim 2021; Feleke et al. 2021, Acta Neuropathol. 142:449; Kamath et al. 2022, Nat. Neurosci. 25:588).
- Cortical Lewy pathology is largely restricted to excitatory neurons (Gómez-Tortosa et al. 2001, Acta Neuropathol. 101:36).
- Genes at the familial PD loci: *SNCA* (PARK1/4), *PRKN* (PARK2), *UCHL1* (PARK5), *PINK1* (PARK6), *PARK7* (DJ-1), *LRRK2* (PARK8), *ATP13A2* (PARK9), *GIGYF2* (PARK11), *HTRA2* (PARK13), *PLA2G6* (PARK14), *FBXO7* (PARK15), *VPS35* (PARK17), *EIF4G1* (PARK18), *DNAJC6* (PARK19), *SYNJ1* (PARK20), *DNAJC13* (PARK21), *CHCHD2* (PARK22), *VPS13C* (PARK23). *GBA* is an established PD risk gene.
- Genome-wide association meta-analyses have identified several dozen risk haplotypes for PD (Chang et al. 2017, Nat. Genet. 49:1511; Nalls et al. 2019, Lancet Neurol. 18:1091).
- Alzheimer's disease and PD are the two most common late-onset neurodegenerative disorders, and a single-nucleus study of the Alzheimer's disease prefrontal cortex exists for comparison (Mathys et al. 2019, Nature 570:332).

## 8. Reporting conventions

- Report cell-type abundance per donor as well as by diagnosis group.
- Give the direction of every change as PD relative to control.
- Use HGNC gene symbols.
