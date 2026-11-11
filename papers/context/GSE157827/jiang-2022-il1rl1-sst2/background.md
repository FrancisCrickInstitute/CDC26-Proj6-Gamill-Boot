# Background: An IL1RL1 variant, soluble ST2 and microglia in Alzheimer's disease prefrontal cortex

Source: Jiang et al. (2022), Nature Aging 2, 616–634. DOI 10.1038/s43587-022-00241-9. Methods withheld.

This task covers only the part of the study that uses single-nucleus RNA-seq of post-mortem human prefrontal cortex (GEO GSE157827). The study's genetics, plasma and cerebrospinal-fluid protein measurements, imaging cohorts, tissue staining, cell-line and mouse work are context for the question and are not part of the task.

## 1. Question and hypotheses

Soluble ST2 (sST2) is the secreted isoform of the interleukin-33 (IL-33) receptor ST2. Both sST2 and the membrane-bound receptor (ST2L) are encoded by *IL1RL1*. sST2 has no transmembrane domain and acts as a decoy that binds IL-33 and dampens IL-33–ST2 signalling. The wider study asks whether sST2 contributes to Alzheimer's disease (AD), particularly in women and in carriers of *APOE*-ε4, and how it is regulated.

Earlier parts of the study, in other cohorts, singled out a common non-coding variant in *IL1RL1*, rs1921622 (G/A), as the main genetic determinant of circulating sST2 levels. They also pointed to female *APOE*-ε4 carriers as the group in which sST2 might matter for AD risk. Those parts are context only and give no expected result for this task.

Hypotheses that the brain single-nucleus data were used to test:

- In human prefrontal cortex, sST2 is made by a particular cell type, and the rs1921622 genotype affects how much of it that cell type makes.
- Because sST2 blocks IL-33–ST2 signalling, and that signalling promotes microglial responses to amyloid-β, a genotype that lowers sST2 should go with a different microglial transcriptional state. The subgroup of interest is *APOE*-ε4 carriers with AD, especially women.

Deliverables, all from the GSE157827 count matrices plus the sample table in section 3:

1. The major cell types present across the 21 donors, with the evidence used to identify them and the number of nuclei of each type.
2. Which cell type or types express *IL1RL1* in this tissue. The deposited matrices count *IL1RL1* as a single gene, so this is gene level, not isoform level (section 5).
3. What the deposited data can and cannot test about rs1921622. State which of the two hypotheses above can be addressed from GSE157827 and the sample table in section 3, which cannot, and why.
4. For the cell type or types that express *IL1RL1*: its expression level and the fraction of nuclei expressing it, and what the deposit can and cannot say about the sST2 and ST2L isoforms separately.
5. Among the eight *APOE*-ε4 carriers with AD: the microglia recovered from each donor, and how they stand on the homeostatic and activated microglial programmes described in section 7, including how much this varies between donors.

## 2. Biological system

- Organism: human (*Homo sapiens*).
- Tissue: post-mortem prefrontal cortex (Brodmann areas 6, 8 and 9), from frozen tissue, from the South West Dementia Brain Bank (Bristol). This is part of the UK Brain Banks Network (UKBBN) cohort.
- Conditions: AD (neuropathological Braak tangle stage ≥ 4 and a clinical diagnosis of AD by DSM-5 criteria) and normal controls (Braak stage ≤ 2). Donors with other neurodegenerative, vascular, inflammatory, metabolic, infectious, structural or genetic brain disorders were excluded.
- Ages: AD donors 60–95 years (mean 74.6), controls 74–94 years (mean 85.4).
- Sex: AD, 8 male and 4 female; controls, 6 male and 3 female.
- Relevant biology: *IL1RL1* produces sST2 and ST2L from alternative promoters. sST2 is transcribed from a promoter and first exon of its own and ends in a short exon of its own. ST2L uses a different first exon and a longer 3′ end that encodes the transmembrane and intracellular domains. Much of the gene body is shared by the two isoforms. rs1921622 lies in an intron of the ST2L transcript, downstream of the sST2-encoding region.

## 3. Experimental design

There are 21 donors (12 AD, 9 controls) and one library per donor. The design was built to compare AD with control. Donors were chosen for age and post-mortem delay (PMD) and to balance sex, not by *APOE* or rs1921622 genotype.

Sample table. Ages, sexes, PMDs, Braak stages and *APOE* genotypes come from the data generators' supplementary table (Lau et al. 2020, PNAS, Dataset S1).

Per-donor rs1921622 genotypes for these 21 donors are not published, are not in GEO and cannot be derived from the deposited data. The study genotyped a larger UKBBN cohort, but no published table links those genotypes to the donor IDs below.

| Donor | Condition | Age | Sex | PMD (h) | Braak | *APOE* |
|---|---|---|---|---|---|---|
| AD1 | AD | 69 | M | 7.75 | 6 | ε3/ε3 |
| AD2 | AD | 71 | M | 14.0 | 6 | ε4/ε4 |
| AD4 | AD | 72 | F | 11.5 | 6 | ε4/ε4 |
| AD5 | AD | 85 | M | 58.0 | 4 | ε3/ε4 |
| AD6 | AD | 62 | M | 24.5 | 6 | ε3/ε4 |
| AD8 | AD | 69 | M | 12.0 | 5 | ε3/ε4 |
| AD9 | AD | 60 | F | 18.75 | 6 | ε3/ε3 |
| AD10 | AD | 95 | M | 27.0 | 4 | ε3/ε4 |
| AD13 | AD | 78 | F | 61.0 | 6 | ε2/ε4 |
| AD19 | AD | 87 | F | 15.0 | 4 | ε3/ε3 |
| AD20 | AD | 84 | M | 13.75 | 5 | ε3/ε4 |
| AD21 | AD | 63 | M | 21.25 | 6 | ε3/ε3 |
| NC3 | Control | 93 | M | 34.5 | 2 | ε2/ε3 |
| NC7 | Control | 90 | M | 5.5 | 2 | ε2/ε3 |
| NC11 | Control | 87 | M | 24.0 | 2 | ε3/ε3 |
| NC12 | Control | 85 | M | 30.5 | 2 | ε3/ε3 |
| NC14 | Control | 74 | F | 39.5 | 1 | ε3/ε3 |
| NC15 | Control | 79 | F | 48.0 | 2 | ε3/ε3 |
| NC16 | Control | 89 | M | 54.5 | 2 | ε3/ε4 |
| NC17 | Control | 78 | M | 51.5 | 2 | ε3/ε3 |
| NC18 | Control | 94 | F | 29.5 | 2 | ε3/ε4 |

*APOE*-ε4 carriers with AD: AD2, AD4, AD5, AD6, AD8, AD10, AD13 and AD20, which is eight donors. Two of them are women (AD4 and AD13).

## 4. Sample preparation and sequencing

- Nuclei were isolated from frozen cortex by Dounce homogenisation in a sucrose and detergent buffer containing actinomycin, then purified on an iodixanol (OptiPrep) cushion. Purity was checked by flow cytometry (more than 95 % DAPI-positive). The suspension was diluted to 400 nuclei per µl with RNase inhibitor.
- No sorting or enrichment for any cell type, so all major cortical cell types are expected.
- Libraries: 10x Genomics Chromium Single Cell 3′ v3, one library per donor. The target was about 16,000 nuclei per library.
- Sequencing: paired-end on an Illumina NovaSeq 6000 (Novogene), with at least 200 GB of raw data per library.
- Single-nucleus libraries capture unspliced pre-mRNA as well as mature mRNA, so intronic reads are abundant.

## 5. Data

- GEO series GSE157827 (Lau et al. 2020 generated it; this paper reuses it). It holds 21 per-donor count matrices in 10x format (matrix, barcodes and features files). They contain raw integer counts and have already had cell calling applied (filtered barcodes). Across the 21 matrices there are 179,392 barcodes and 33,538 genes. The data generators made them by aligning to a GRCh38 reference built for pre-mRNA (introns counted). Raw reads are not part of what you are given.
- Per-sample metadata on GEO gives diagnosis (AD or control) only. Age, sex, PMD, Braak stage and *APOE* genotype are in the sample table in section 3. rs1921622 genotype is not in the deposit or the sample table. Sample names on GEO are expected to follow the donor IDs in that table (AD1 … NC18). Check this against the deposit before use.
- The deposit has no per-cell metadata, no cell-type labels and no cluster assignments.
- Isoforms: the deposited matrices count *IL1RL1* as one gene, so sST2 and ST2L transcripts cannot be told apart in them. Any statement about sST2 from these data is a statement about *IL1RL1* as a whole. Splitting the isoforms would need the raw reads, which are out of scope here.
- Not available, and not part of this task: per-donor rs1921622 genotypes for these 21 donors (not published, not in GEO, and not derivable from the count matrices); individual cerebrospinal-fluid or plasma sST2 levels for these donors; the study's genome-wide genotypes; the Hong Kong Chinese cohorts (not public); the European-descent case–control cohorts (dbGaP phs000168.v2.p2 and phs000372.v2.p1, and ADNI by application); GTEx tissue expression (dbGaP phs000424.v6.p1); the AIBL cohort (by application); plasma proteomic data from the INTERVAL and LonGenity cohorts (online database).

## 6. Known structure and caveats in the data

- Nuclei recovered per library vary widely, from a few hundred to about 16,000. The data generators reported that this variation did not track age, sex, PMD or pathology.
- PMD varies widely (5.5–61 h).
- The AD group is younger than the control group (mean 74.6 against 85.4 years).
- Each library is one donor, so donor and library are fully confounded. All libraries were made with the same chemistry.
- Only two of the eight *APOE*-ε4 carriers with AD are women.
- rs1921622 genotype is unknown for all 21 donors (section 3).
- Microglia make up only a few per cent of cortical nuclei, so per-donor microglial counts are small.
- Single-nucleus RNA-seq detects some microglial activation genes poorly compared with whole-cell methods (Thrupp et al. 2020, Cell Rep. 32, 108189).
- Single-nucleus data from post-mortem tissue carry ambient RNA, and mitochondrial and ribosomal transcripts in nuclear preparations come from contaminating cytoplasm and damaged nuclei.

## 7. Prior knowledge

- Cell types expected in adult human prefrontal cortex, with canonical markers:
  - excitatory neurons: *SLC17A7*, *SATB2*, *CAMK2A*
  - inhibitory neurons: *GAD1*, *GAD2*
  - astrocytes: *AQP4*, *GFAP*, *SLC1A2*
  - oligodendrocytes: *MBP*, *PLP1*, *MOBP*
  - oligodendrocyte progenitor cells: *PDGFRA*, *VCAN*, *PTPRZ1*
  - microglia: *CX3CR1*, *P2RY12*, *CSF1R*, *C3*, *PTPRC*
  - endothelial cells: *CLDN5*, *FLT1*
  - pericytes and other vascular cells: *PDGFRB*

  The data generators described the major cortical cell types in this dataset with *AQP4*, *CLDN5*, *CAMK2A*, *GAD1*, *C3* and *MBP* (Lau et al. 2020, PNAS 117, 25800).
- IL-33–ST2 biology:
  - ST2L is expressed by microglia in the brain (Yasuoka et al. 2011, Brain Res. 1385, 8).
  - In mouse models of amyloidosis, IL-33–ST2 signalling reduces amyloid-β accumulation by enhancing microglial chemotaxis toward plaques and amyloid-β clearance (Fu et al. 2016, PNAS 113, E2705; Lau et al. 2020, Cell Rep. 31, 107530).
  - sST2 binds IL-33 and inhibits this signalling.
  - Circulating sST2 is a biomarker of inflammatory and cardiac disease and is raised in the blood of people with mild cognitive impairment or AD (Saresella et al. 2020, J. Neuroinflammation 17, 174).
  - Variants in *IL1RL1* were associated with plasma sST2 in earlier pilot studies (Ho et al. 2013, J. Clin. Invest. 123, 4208; Sun et al. 2018, Nature 558, 73). They lie in a region of strong linkage disequilibrium.
- Microglial states in AD:
  - In mouse amyloid models and human AD, part of the microglial population moves from a homeostatic programme (*P2RY12*, *TMEM119*, *CX3CR1*) to an activated, disease-associated programme. That programme includes *APOE*, *TREM2*, *CD74*, *AXL*, *TYROBP*, *LPL* and *CST7*, and is involved in amyloid-β phagocytosis (Keren-Shaul et al. 2017, Cell 169, 1276; Mathys et al. 2019, Nature 570, 332; Zhou et al. 2020, Nat. Med. 26, 131; Frigerio et al. 2019, Cell Rep. 27, 1293).
  - *APOE*-ε4 affects how microglia cluster around and clear amyloid-β, and *APOE*-ε4 effects on AD risk and pathology differ by sex.
- The human GRCh38 *IL1RL1* locus is on chromosome 2 at about 102.31–102.35 Mb. The sST2-specific 3′ exon lies within the region that ST2L treats as intron.

## 8. Reporting conventions

- Report the number of donors and nuclei behind each comparison.
- Report how multiple testing across genes was handled.
