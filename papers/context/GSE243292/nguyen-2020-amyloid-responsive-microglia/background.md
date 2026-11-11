# Background: Microglial responses to amyloid and tau pathology in human cortex by APOE and TREM2 genotype (single-nucleus RNA-seq)

Source: Nguyen et al. (2020), Acta Neuropathologica 140:477–493. DOI 10.1007/s00401-020-02200-3; published correction (2023) DOI 10.1007/s00401-023-02620-x. Methods withheld.

## 1. Question and hypotheses

Beta-amyloid deposition is a defining feature of Alzheimer's disease (AD), and the strongest common genetic risk factors for sporadic AD, *APOE* and *TREM2*, are tied to innate immunity and microglial function. Work in mice shows that both genes shape how microglia react to amyloid, but how genetic risk translates into cellular responses to amyloid deposition in human brain tissue was not well characterised.

The authors asked: how do microglia in the human frontal cortex respond to Alzheimer's disease neuropathologic change (amyloid with or without tau tangles), and does that response depend on *APOE* and *TREM2* risk genotype?

Hypotheses the authors set out with:

- Microglia in human cortex respond transcriptionally to AD neuropathologic change, and the form of that response may depend on the kind of pathology present in the tissue.
- *APOE* E4 and *TREM2* R47H, which in mouse models weaken the microglial reaction to amyloid plaques, are associated with an altered microglial response to pathology in human tissue.

Deliverables, in the authors' terms:

1. The major cell types of the cortex recovered from these samples, and how their relative abundance differs with pathology and genotype.
2. Whether the microglia comprise distinct transcriptional populations; for each population, the genes and biological processes that distinguish it and a biological interpretation of what it is.
3. How the relative abundance of each microglial population differs with pathology group (A−T−, A+T−, A+T+), with *APOE* genotype and with *TREM2* genotype.
4. How the microglial populations relate to one another as possible paths of activation away from the resting state, and how pathology and genotype sit along those paths.
5. Whether the microglial populations also differ in their patterns of gene–gene co-expression.
6. How genes at AD genetic risk loci are expressed across the microglial populations and across pathology groups.
7. For each microglial population, one or a few genes that would serve as practical immunohistochemical markers for follow-up in tissue sections.

## 2. Biological system

- Organism: human, post-mortem brain from the Center for Neurodegenerative Disease Research (CNDR) Brain Bank, University of Pennsylvania (Toledo et al. 2014).
- Tissue: frozen middle frontal neocortex (the Results describe it as dorsolateral prefrontal cortex). Whole tissue homogenate; nuclei were not sorted.
- Donors: 15 men, aged 54–88 years at death, post-mortem interval 4.5–36 h. Only male cases were sequenced because microglial responses in AD are reported to be sexually dimorphic (Sala Frigerio et al. 2019; Kodama et al. 2020; Mathys et al. 2019; Zhao et al. 2020).
- Pathology: each tissue block was scored for amyloid (A) and tau tangles (T) as an "AT" score, following the NIA-AA biological definition of AD (Jack et al. 2018): A−T− (no AD pathology), A+T− (amyloid without tangles in that block) and A+T+ (amyloid with tangles).
- Genotypes: *APOE* (E3/E3, E3/E4, E4/E4) and *TREM2* c.140G>A, p.Arg47His (R47H carrier or wild type).

Relevant known biology (from the paper's Introduction):

- AD neuropathology comprises extracellular beta-amyloid plaques and intracellular hyperphosphorylated tau aggregates, accompanied by innate immune activation, synaptic dysfunction and neuronal loss.
- Genome-wide association studies have identified more than 30 AD risk loci, many related to innate immunity and microglial function (Efthymiou and Goate 2017; Lambert et al. 2013; Kunkle et al. 2019).
- *TREM2* R47H carries roughly a threefold increased risk of AD. *APOE* E4 carries roughly a 3–4-fold risk with one copy and 10–12-fold with two (Guerreiro et al. 2012; Neu et al. 2017; Sims et al. 2017).
- TREM2 is a single-pass transmembrane receptor that signals to immune pathways; within the central nervous system its expression is highly specific to microglia. Microglia from *Trem2*-deficient mice show deficient phagocytosis and perturbed lipid metabolism (Kleinberger et al. 2014; Keren-Shaul et al. 2017).
- APOE is a lipid-transport glycoprotein. In the brain it is expressed mainly by astrocytes and, to a lesser extent, by microglia (Kim et al. 2009). Deleting *Apoe* in mice blocks the main microglial response to beta-amyloid (Ulrich et al. 2018; Sala Frigerio et al. 2019).

## 3. Experimental design

Fifteen cases were chosen to vary in pathology and genotype while being matched for age and sex. One tissue sample per donor; one library per sample. There are no technical replicates and no pooling or multiplexing of donors.

| Sample | AT score | *APOE* | *TREM2* R47H | Sex | Age | PMI (h) | Clinical diagnosis | Neuropathological diagnosis |
|---|---|---|---|---|---|---|---|---|
| 1 | A−T− | E3/E3 | No | M | 70 | 36 | Neurologically normal | Unremarkable adult brain |
| 2 | A−T− | E3/E3 | No | M | 59 | 17 | Neurologically normal | Primary age-related tauopathy |
| 3 | A+T− | E3/E3 | No | M | 84 | 23 | Neurologically normal | Low ADNC |
| 4 | A+T− | E3/E4 | No | M | 57 | 14 | Neurologically normal | Low ADNC, cerebrovascular disease |
| 5 | A+T− | E3/E4 | No | M | 88 | 17 | Possible Alzheimer's disease | Intermediate ADNC |
| 6 | A+T− | E3/E4 | No | M | 85 | 8 | Mild cognitive impairment | Intermediate ADNC |
| 7 | A+T− | E3/E4 | Yes | M | 78 | 18 | Frontotemporal dementia, NOS | High ADNC |
| 8 | A+T+ | E3/E3 | No | M | 85 | 16 | Probable Alzheimer's disease | High ADNC |
| 9 | A+T+ | E3/E3 | Yes | M | 82 | 9 | Possible Alzheimer's disease | High ADNC |
| 10 | A+T+ | E3/E4 | No | M | 86 | 6.5 | Probable Alzheimer's disease | High ADNC |
| 11 | A+T+ | E3/E4 | Yes | M | 60 | 12 | Primary progressive aphasia, logopenic variant | High ADNC |
| 12 | A+T+ | E3/E4 | No | M | 71 | 4.5 | Probable Alzheimer's disease | High ADNC |
| 13 | A+T+ | E3/E4 | No | M | 54 | 18 | Probable Alzheimer's disease | High ADNC |
| 14 | A+T+ | E4/E4 | No | M | 74 | 18 | Probable Alzheimer's disease | High ADNC |
| 15 | A+T+ | E4/E4 | Yes | M | 61 | 11 | Probable Alzheimer's disease | High ADNC |

ADNC, Alzheimer's disease neuropathologic change. The AT score describes the sequenced tissue block and can differ from the whole-brain neuropathological diagnosis (sample 7 is High ADNC overall but A+T− in the sampled block).

Group sizes: A−T− 2 donors; A+T− 5; A+T+ 8. *TREM2* wild type 11 (A−T− 2, A+T− 4, A+T+ 5); R47H carriers 4 (A+T− 1, A+T+ 3). *APOE* E3/E3 5; E3/E4 8; E4/E4 2.

Comparisons the design was built for: microglial state across the three pathology groups; between *APOE* genotypes; and between *TREM2* R47H carriers and wild type.

Collection dates, nuclei-preparation dates and sequencing-run assignments are not given. Each sample is its own library, so sample and library batch are the same thing.

The same brain bank supplied a wider autopsy cohort of 48 cases for immunohistochemistry (six of the sequenced donors are in it). That cohort was studied by histology only; it has no sequencing data and is not available to the analyst.

## 4. Sample preparation and sequencing

- Nuclei isolation: frozen tissue was dounce-homogenised in 0.25 M sucrose in TKM buffer (50 mM Tris-HCl pH 7.5, 25 mM KCl, 14 mM MgCl2, RNase inhibitor), 2 mL per 125 mg tissue. The homogenate was brought to 1.6 M sucrose, layered on a 1.8 M sucrose cushion and spun at 100,000 × g for 45 min at 4 °C in a swinging-bucket rotor. The myelin layer was removed, the pellet resuspended in PBS with RNase inhibitor, passed through a 40 µm strainer and counted on a haemocytometer.
- No antibody or flow-sorting enrichment: the nuclei are an unselected sample of all cortical cell types.
- Libraries: droplet-based single-nucleus RNA-seq on the 10x Genomics Chromium system "as per manufacturer's instructions". The kit and chemistry version are not stated. The number of nuclei loaded per lane is not stated.
- Sequencing: Illumina HiSeq 2500, at the Center for Applied Genomics Sequencing Core, Children's Hospital of Philadelphia. Read lengths and target depth are not stated.
- The profiles are shallow: sequencing depth per nucleus is low.

## 5. Data

Which of the paper's datasets are where:

| Dataset in the paper | Where it is | Available to the analyst |
|---|---|---|
| Single-nucleus RNA-seq of 15 donors (the study's own data) | GEO GSE243292 | Yes, this is the deposit handed over |
| Published single-nucleus data from multiple-sclerosis white matter (Jäkel et al. 2019), referred to in the paper | GEO GSE118257 (a different accession) | No, not part of the hand-over |
| Immunohistochemistry images and measurements from the 48-case autopsy cohort | Not public ("available upon request") | No |

The paper itself does not cite GSE243292 (its data statement says data are in the text, the supplement or available on request); the series was deposited later and is tied to this paper by the collection's index.

What GSE243292 contains (from inspection of the downloaded files; three gzip-compressed `.h5ad` objects):

1. An all-nuclei object: 122,606 nuclei × 26,423 genes, with raw integer UMI counts. No normalised matrix is supplied.
2. A microglia-only object, a subset of the first.
3. An astrocyte-only object, a subset of the first. It is not described in this paper.

Per-nucleus metadata in the objects: donor, A/T score, *APOE* genotype, *TREM2* genotype, and cell-type labels (major types in the all-nuclei object; subtype labels in the microglia and astrocyte objects). The exact column names were not recorded in the collection's notes; inspect the objects. Age, post-mortem interval and diagnoses are not in the objects and must be joined from the sample table in section 3 by donor.

State of the deposit, and rules for using it:

- The starting layer is the count matrix of the all-nuclei object. Raw reads are not part of the hand-over.
- The all-nuclei object holds only the nuclei and genes the authors kept after their own processing. Nuclei and genes they discarded are absent, so the deposit is smaller than what was captured.
- The cell-type labels, the microglial and astrocyte subtype labels, and the membership of the two subset objects are the authors' output. They are not to be used, either as input or as a check during the analysis. Work from the counts and the donor-level fields (donor, A/T score, *APOE*, *TREM2*) of the all-nuclei object.
- Whether the GEO record states a reference genome build and annotation release was not recorded in the collection's notes.

External public resources the deliverables touch that are not in the deposit: the NHGRI-EBI GWAS Catalog (Buniello et al. 2019) and the AD GWAS meta-analysis of Kunkle et al. (2019) list genes mapped to AD risk loci (deliverable 6); the Gene Ontology supplies biological-process annotation (deliverable 2). The analyst must obtain these independently.

## 6. Known structure and caveats in the data

- Every donor is a separate library, so donor-to-donor biological variation and library-to-library technical variation cannot be separated.
- Pathology and genotype are not balanced. Both A−T− donors are *APOE* E3/E3 and *TREM2* wild type. There is no R47H carrier without amyloid and only one R47H carrier in the A+T− group. Both E4/E4 donors are A+T+. Group sizes range from one to six donors once split by genotype within pathology.
- Age spans 34 years and post-mortem interval spans 4.5 to 36 h; neither is balanced across groups (the two youngest A+T+ donors are 54 and 60; one A−T− donor has the longest post-mortem interval).
- All donors are male, so nothing can be said about sex.
- Several donors have clinical or pathological diagnoses beyond AD (primary age-related tauopathy, cerebrovascular disease, frontotemporal dementia, primary progressive aphasia).
- The number of nuclei per donor varies several-fold.
- Microglia are a small minority of nuclei in unsorted cortex and are small cells with low RNA content, so their profiles are sparser than those of neurons. Neuronal nuclei carry several times more transcripts than glial nuclei.
- As in any droplet-based nuclear preparation, a fraction of droplets hold more than one nucleus, and RNA released from abundant cell types is present in the suspension.
- Sample numbering: a correction published in 2023 states that in the original supplementary quality-control figures and per-sample count tables the labels of samples 3 and 4, 9 and 13, and 11 and 14 had been transposed. The sample table above follows the corrected supplement. Whether the donor identifiers inside the deposited objects follow the same numbering was not checked; the per-nucleus A/T, *APOE* and *TREM2* fields in the deposit should be compared with the table before donors are joined by number.

## 7. Prior knowledge

Marker genes the authors treat as established for cortical cell types (the paper gives no citations for them):

| Cell type | Genes |
|---|---|
| Microglia | *TYROBP*, *CD68*, *CX3CR1* (*APOE* is expressed in microglia and astrocytes) |
| Excitatory neurons | *SLC17A7*, *GRIN1*, *GRIN2B* |
| Inhibitory neurons | *GAD1*, *GAD2* |
| Astrocytes | *GFAP*, *ALDH1L1*, *AQP4*, *SLC1A3*, *SLC1A2* |
| Oligodendrocytes | *MBP*, *MOG*, *OLIG1*, *OLIG2*, *SOX10* |
| Oligodendrocyte progenitor cells | *PDGFRA*, *VCAN* |
| Endothelial cells | *FLT1* |

Other prior knowledge:

- Resting ("homeostatic") microglia are conventionally marked by *CX3CR1*, *P2RY12* and *TMEM119*. Iba-1 (*AIF1*) and PU.1 (*SPI1*) are pan-microglial markers used in histology.
- Microglial heterogeneity has long been described at the morphological, immunohistochemical and functional level (del Rio-Hortega 1919; Sierra et al. 2019; Stratoulias et al. 2019).
- In mice, *Apoe* and *Trem2* have been shown to influence microglial phenotype and activation states (Ulrich et al. 2018; Zhao et al. 2018), and deleting *Apoe* blocks the main microglial response to beta-amyloid (Ulrich et al. 2018; Sala Frigerio et al. 2019).
- Earlier single-nucleus studies of human AD cortex exist (Mathys et al. 2019; Zhou et al. 2020).
- Reference resources: the NHGRI-EBI GWAS Catalog and the meta-analyses of Lambert et al. (2013) and Kunkle et al. (2019) for AD risk loci.
- Nuclear RNA is rich in unspliced pre-mRNA, so a large share of reads from nuclei fall in introns.

## 8. Reporting conventions

- Give compositions per donor as well as per group, because groups contain between one and six donors and donors contribute unequal numbers of nuclei.
- When a comparison of genotypes is reported, state which donors and which pathology groups enter each side.
- Name genes by HGNC symbol and state the reference group for every direction of change.
