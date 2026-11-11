# Background: Single-nucleus transcriptomics of paediatric refractory epilepsy cortex in Colombia

Source: Diaz-Riaño et al. (2026), bioRxiv preprint. DOI 10.64898/2026.03.09.710691. Methods withheld.

## 1. Question and hypotheses

Drug-resistant (refractory) epilepsy (RE) is diagnosed when at least two appropriate antiseizure drug regimens fail to give sustained seizure freedom. For some of these patients the epileptogenic cortex is removed surgically, which makes fresh human cortex from living patients available for molecular study. The authors asked what the cellular and molecular landscape of resected epileptogenic neocortex looks like in paediatric RE patients from Colombia, which cell types show altered gene expression relative to cortex from people without epilepsy, and which biological functions those alterations point to. They also asked whether long-read sequencing of one patient's genome finds germline variants, in particular insertions and deletions, that coincide with genes whose expression is altered.

Hypotheses the authors set out with:
- Epilepsy disrupts cell-type-specific gene-expression programmes that maintain electrical signalling homeostasis in the neocortex.
- Strong dysregulation was expected in neurons (excitatory and inhibitory).
- Genes encoding ion channels, neurotransmitter receptors, transporters and drug efflux transporters, and inflammatory programmes, were candidate mechanisms (see section 7).
- Long accurate reads would expose structural variation relevant to genetic diagnosis that short reads miss.

Deliverables, phrased biologically:
1. The composition of each RE sample in terms of the major cortical cell classes (excitatory neurons, inhibitory neurons, astrocytes, microglia, oligodendrocytes, oligodendrocyte precursor cells), with the share of nuclei that do not belong to a brain cell class, and the balance of neurons to glia and of excitatory to inhibitory neurons per sample. (From GSE302285 alone.)
2. A comparison of that composition with non-epileptic control cortex. (Needs the public control datasets in section 5.)
3. For each of the six major cell classes, the genes whose expression differs between RE cortex and non-epileptic control cortex, with direction, and how far these genes are shared between cell classes or specific to one. Neurons and glia are compared against different control datasets (section 5). (Needs the public control datasets.)
4. The biological processes, cellular components, molecular functions and pathways represented among the genes raised and among the genes lowered in each cell class.
5. Which of those genes are already known to be associated with epilepsy, by category of the published epilepsy-gene list in section 7, and whether any such gene changes in opposite directions in different cell classes.
6. Optional, and only if the long-read genome reads are fetched from SRA (section 5): the germline single-nucleotide variants, small indels and larger insertions and deletions of patient P024, the variants of possible clinical relevance under the ACMG/AMP interpretation framework, and the variants that fall in genes from deliverable 3 or in known epilepsy genes.

## 2. Biological system

Human (*Homo sapiens*) neocortex resected surgically from paediatric patients with refractory epilepsy treated at Fundación Hospital Pediátrico La Misericordia (HOMI), Bogotá, Colombia. Tissue comes from the epileptogenic region defined clinically for each patient; regions were frontal, parietal, fronto-temporal and fronto-central. Patients with autoimmune disease, diabetes mellitus or cancer were not eligible for the cohort. One patient (P024) was 14 years old; ages and sexes of the other patients are in Supplementary Table S1, which was not supplied.

The human neocortex comprises many transcriptionally defined neuronal and non-neuronal types (Jorstad et al., 2023, Science 382:eadf6812; Siletti et al., 2023, Science 382:eadd7046). Gene-expression programmes in the cortex change through childhood and adolescence (Velmeshev et al., 2023, Science 382:eadf0834). About 30–40 % of epilepsies are considered genetic. Focal epilepsies, about 60 % of all epilepsies, have been linked to ion-channel genes (*KCNQ2*, *KCNQ3*, *SCN2A*), to *LGI1*, and to the GATOR1 complex genes (*DEPDC5*, *NPRL2*, *NPRL3*) that negatively regulate mTOR signalling (Perucca et al., 2020; Baldassari et al., 2019). Variants in GABA-A receptor subunits *GABRG2* and *GABRA1* are associated with generalised epilepsies (Hernandez et al., 2021; Perucca et al., 2020).

## 3. Experimental design

Six snRNA-seq samples from five RE patients, one nuclei library per sample. There are no non-epileptic controls in this study; the authors had no access to control brain tissue under the same conditions, and tissue from patients with non-refractory epilepsy is not resected. Comparisons with non-epileptic cortex therefore rely on public datasets (section 5). One patient (P024) also had whole-genome long-read sequencing from blood.

| Sample | Patient | Region resected | Sequencing batch | Notes |
|---|---|---|---|---|
| P010F | P010 | Frontal | 1 | Same patient as P010P |
| P010P | P010 | Parietal | 1 | Same patient as P010F |
| P018 | P018 | Frontal | 2 | |
| P020 | P020 | Fronto-temporal | 2 | |
| P024 | P024 | Frontal | 2 | 14 years old; long-read genome sequenced |
| P025 | P025 | Fronto-central | 2 | |

The region resected depended on each patient's epileptogenic focus and could not be chosen for the study.

## 4. Sample preparation and sequencing

Brain tissue was collected intraoperatively, placed on dry ice and stored at −80 °C. Nuclei were extracted from frozen tissue following the 10x Genomics Chromium Single Cell 3′ v3.1 Nuc-Seq protocol at the Princess Margaret Genomics Centre. About 7,000–7,500 nuclei per sample were captured on the 10x Chromium system, each sample with its own sample index. Libraries were sequenced on an Illumina NovaSeq X, at an average of about 150,000 reads per nucleus.

Sequencing was done in two batches. Batch 1 (P010F, P010P) reached sequencing saturation of 58.6 % and 61.4 %; batch 2 (P018, P020, P024, P025) was sequenced more deeply and reached 86.5 %, 91.3 %, 72.1 % and 89.9 %. Total reads per sample ranged from 267 million (P010F) to 1.43 billion (P020).

Long-read genome of P024: high-molecular-weight DNA from 500 µL of peripheral blood (Monarch HMW DNA Extraction Kit for Cells and Blood, NEB T3050S). Library preparation with the PacBio HiFi SMRTbell Prep Kit v3.0 with PippinHT size selection at the Arizona Genomics Institute; sequencing on the PacBio Revio with Revio SMRT Cells and Binding Kit v3, to a target depth of 30× with minimum read quality QV20.

## 5. Data

What the agent is given: the GEO supplementary files of **GSE302285** (refractory epilepsy cortex, the six samples above). According to the authors' data-availability statement the series holds count matrices in MTX format for the single-nucleus data, and FASTQ files are in SRA under BioProject PRJNA1291721 (BioSample SAMN49975736 is listed). Do not download the FASTQ files. The collection's own inspection of the deposit records it as paediatric epilepsy surgical neocortex with no controls. That inspection's per-series file description was not available to this benchmark, so file names, matrix dimensions, and whether the matrices are pre- or post-filtering have not been checked here; look at the files. One matrix per sample is expected, with gene symbols and cell barcodes. The paper states that the single-nucleus reads were quantified against the GRCh38-2020-A human reference; take this as a property of the deposit.

Datasets the deliverables need that are **not** in GSE302285 (public; not handed over with this benchmark; fetch them if your environment allows):

| Dataset | What it is | Used for deliverables | Notes |
|---|---|---|---|
| Pfisterer et al. (2020), *Nat Commun* 11:5038 | snRNA-seq of human temporal neocortex: nine samples from people without epilepsy (Biopsy, c_p1, c_p3, c_p4, GTS217_2, GTS219, GTS233, CTR215, CTR240) and eight from patients with temporal lobe epilepsy (TLE: ep_p1, ep_p2, ep_p3, HB26, HB52, HB53, HB56, HB65); ships with the original authors' neuronal annotations | 2, 3 (neurons) | The paper does not give an accession. The TLE samples are epileptic, not refractory-cohort, and not controls |
| Human Cell Atlas, supercluster of non-neuronal cells (SCNNC) collection of Jorstad et al. (2023), *Science* 382:eadf6812 | Non-neuronal nuclei from adult neocortex of five donors (H18.30.001, H18.30.002, H19.30.001, H19.30.002, H19.30.004), with the original authors' cell-type annotations and cortical area of origin | 2, 3 (glia) | Donors are adults without known neurological disorder |
| Human Protein Atlas single-cell type data (Karlsson et al., 2021, *Sci Adv* 7:eabh2169) | Expression profiles (nTPM) of human cell types across tissues, including brain cell types | Reference profiles for cell classes, if wanted | Public download |
| Zhang et al. (2024), *Seizure* 116:4–13 | Curated list of 2,944 epilepsy-associated genes in four categories (section 7) | 5 | From the article's supplement |
| Long-read genome of P024 | PacBio HiFi reads (SRA, PRJNA1291721) | 6 | Not in the GEO supplementary files; large |

The original annotations shipped with the external control datasets are those authors' labels for their own cells. The GSE302285 matrices are not expected to carry cell-type labels; if any file in the deposit carries per-cell types or cluster assignments from the present authors, those are the authors' output and are not to be used.

## 6. Known structure and caveats in the data

- Two sequencing batches with different depth and saturation (section 4); batch coincides with patient (batch 1 is patient P010 only).
- P010F and P010P come from the same patient and are not independent donors.
- Regions differ between samples (frontal, parietal, fronto-temporal, fronto-central), and region influences cell-type proportions in the neocortex.
- The control datasets were generated by other laboratories with other protocols and come from adults; the RE patients are children or adolescents. Dataset of origin is therefore fully confounded with disease status and with age group, and age-related expression differences in cortex are known (section 7).
- The glial control collection includes cells from several neocortical areas, among them primary visual cortex (occipital lobe); the RE samples come from frontal, parietal and temporal cortex.
- The neuronal control dataset is from temporal cortex.
- Nuclei from surgical resections can include non-neural cells (blood, vascular and immune cells from other tissues), and nuclear preparations carry ambient RNA and doublets at a rate that rises with the number of nuclei loaded.
- Sex of the patients and of most control donors is not given in the supplied material.

## 7. Prior knowledge

Cell classes expected in human neocortex, with canonical markers (field knowledge; e.g. Jorstad et al., 2023; Siletti et al., 2023):
- Excitatory (glutamatergic) neurons: *SLC17A7*, *SATB2*, *RBFOX3*.
- Inhibitory (GABAergic) neurons: *GAD1*, *GAD2*, *SLC32A1*; subclasses *PVALB*, *SST*, *VIP*, *LAMP5*.
- Astrocytes: *GFAP*, *AQP4*, *SLC1A2*, *SLC1A3*.
- Microglia: *CX3CR1*, *P2RY12*, *CSF1R*, *C3*.
- Oligodendrocytes: *MOG*, *MBP*, *PLP1*, *ST18*.
- Oligodendrocyte precursor cells: *PDGFRA*, *VCAN*, *OLIG2*.

Reference resources: the Human Protein Atlas single-cell type atlas gives expression profiles for human cell types across many tissues, including brain (Karlsson et al., 2021). The Allen/HCA human neocortex atlases (Jorstad et al., 2023; Siletti et al., 2023) define neocortical cell types.

Epilepsy-associated genes: Zhang et al. (2024) list 2,944 genes in four categories: (1) 167 genes associated with epilepsy as a primary or core symptom; (2) 363 genes linked to developmental disorders that include epilepsy; (3) 974 genes associated with other systemic abnormalities in which epilepsy is a symptom; (4) 1,440 genes linked to epileptic phenotypes not in OMIM but potentially related to epilepsy.

Earlier work on epilepsy and drug resistance (from the Introduction):
- Mechanisms proposed for antiseizure-drug resistance include altered structure or function of drug targets (voltage-gated ion channels, neurotransmitter receptors, transporters, metabolic enzymes of neurotransmitter release, uptake and metabolism), e.g. splice-site or missense *SCN1A* variants (Löscher et al., 2020), and raised expression of efflux transporters such as P-glycoprotein in resected tissue from drug-resistant patients (Tang et al., 2017).
- Single-cell studies of epileptic temporal cortex have found changes in GABA-A receptor subunit expression in pyramidal neurons, interneurons and glia (Jorstad et al., 2023; Lee et al., 2023), and epilepsy-associated neuronal subtypes and expression changes (Pfisterer et al., 2020).
- Epileptic lesions contain a pro-inflammatory microenvironment, with extensive microglial activation and infiltration of other pro-inflammatory immune cells (Kumar et al., 2022, *Nat Neurosci* 25:956–966).
- Cortical gene expression changes with postnatal development (Velmeshev et al., 2023), and individuals vary in cortical cell-type abundance and expression (Johansen et al., 2023, *Science* 382:eadf2359).

## 8. Reporting conventions

- Cell-class proportions should be reported per sample.
- For differential expression between conditions with few donors, report the replicate unit and the number of replicates per group, and report genes raised and lowered separately per cell class.
- Variant coordinates on GRCh38 with HGVS nomenclature against a named RefSeq transcript.
