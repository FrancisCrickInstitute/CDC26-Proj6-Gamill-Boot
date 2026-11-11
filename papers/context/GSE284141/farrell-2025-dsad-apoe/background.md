# Background: Apolipoprotein E in Down syndrome–Alzheimer's disease frontal cortex (single-nucleus transcriptome)

Source: Farrell et al. (2025), Acta Neuropathologica 149:49. DOI 10.1007/s00401-025-02889-0. Methods withheld.

## 1. Question and hypotheses

Trisomy of chromosome 21 (Hsa21), the cause of Down syndrome (DS), is the commonest genetic cause of Alzheimer's disease (AD). The authors ask how the extra copy of Hsa21 changes the molecular make-up of the brain in the context of AD, and how AD in people with DS (DSAD) differs from AD in the general population.

Hypotheses the authors set out with:

- Trisomy 21 alters the brain proteome, as well as the transcriptome, of people with DSAD, and the result differs from the AD-associated profile seen in euploid people.
- Genes encoded on Hsa21 are expected to be raised in DSAD because of the dosage imbalance, but a raised transcript does not always give a raised protein.

The study has two matched arms on the same 16 donors: a bulk label-free proteomic comparison of frontal cortex, and a single-nucleus RNA-sequencing experiment. The proteomic arm was done first and is not part of the data you are given; its findings are summarised in section 7 as the starting point. The single-nucleus experiment was undertaken "to determine which cell types may contribute to the identified changes in protein abundance in DSAD". That is the task here.

Deliverables, all from the single-nucleus data described in section 5:

1. The cell populations present in the frontal cortex samples, and how many nuclei each donor contributes to each.
2. For each cell population, the genes whose expression differs between DSAD and early-onset AD (EOAD), between DSAD and healthy ageing (HA), and between EOAD and HA; and which populations carry the greatest burden of transcriptional change.
3. For chromosome 21 genes (those whose proteins were raised in the proteomic arm, those detected there without change, and other commonly studied Hsa21 genes): in which cell populations expression is altered in DSAD relative to each euploid group, and whether the same genes differ between EOAD and HA.
4. For the proteins encoded outside Hsa21 that were changed in DSAD against both euploid groups (section 7): which cell populations show a corresponding change in transcript, and in particular which cell populations could be the source of the change in apolipoprotein E.
5. For the cell populations singled out under deliverable 4, the biological pathways that differ between case types, and a view on whether those differences are attributable to trisomy 21 or to AD pathology in general.

## 2. Biological system

- Organism: human, post-mortem brain.
- Tissue: frozen frontal cortex, Brodmann area 10. The authors tried to source grey matter, but because of the limits of dissection white matter may also be present.
- Case types: DSAD (Down syndrome with AD pathology), EOAD (early-onset AD without DS, of unknown genetic cause), and HA (healthy ageing, euploid, Braak stage 0).
- Ages at death 45–67 years; both sexes.

Known biology of the system (from the paper's Introduction):

- Hsa21 carries about 221 protein-coding genes (Ensembl release 109). By age 40 most people with DS have amyloid-β plaques and neurofibrillary tangles; by 55 more than half have clinical dementia.
- DSAD is in part caused by three copies of the amyloid precursor protein gene (APP) on Hsa21, which raises production of amyloid-β and other APP products. Preclinical models show that Hsa21 genes other than APP also modify aspects of DSAD.
- DSAD shares many features with AD in the general population but differs in some: faster development of tau pathology relative to amyloid-β, changes in neuroimmune biology, and more seizures.
- The EOAD cases were chosen to match the age at death of the DSAD cases. They are not from a known autosomal-dominant kindred, and APP, PSEN1 and PSEN2 have not been sequenced, so a de novo causal mutation or a high polygenic risk cannot be excluded.

## 3. Experimental design

Sixteen donors (the paper's "discovery cohort"), all from the Newcastle Brain Tissue Resource: 8 DSAD, 4 EOAD, 4 HA. Cases were matched as far as possible for age at death, sex, Braak stage and APOE genotype. One frontal cortex sample per donor; the paper describes no technical replicates and no pooling or multiplexing of donors.

| Case | Group | Sex | Age at death (y) | Age at AD onset (y) | Post-mortem interval (h) | APOE genotype | Braak stage / pathology diagnosis | CERAD | RIN |
|---|---|---|---|---|---|---|---|---|---|
| HA1 | HA | M | 46 | n/a | 24 | 33 | 0 | – | not available |
| HA2 | HA | M | 53 | n/a | 19 | 34 | 0 | – | 7.4 |
| HA3 | HA | F | 59 | n/a | 19 | 33 | 0 | – | 6.0 |
| HA4 | HA | M | 47 | n/a | 29 | 33 | 0 | – | 3.9 |
| DSAD1 | DSAD | F | 45 | 44 | 9 | 33 | Down syndrome with AD pathology | – | 6.0 |
| DSAD2 | DSAD | F | 48 | – | 24 | 33 | AD with severe plaque and tangle pathology | – | 3.9 |
| DSAD3 | DSAD | F | 58 | 52 | 48 | 34 | Down syndrome with severe AD | – | 3.8 |
| DSAD4 | DSAD | M | 53 | – | 84 | 33 | Down syndrome with AD pathology | 3 | 6.9 |
| DSAD5 | DSAD | M | 67 | 66 | 4 | 23 | VI | 3 | 6.3 |
| DSAD6 | DSAD | F | 60 | 57 | 13 | 34 | VI | 3 | 6.5 |
| DSAD7 | DSAD | M | 63 | 60 | 40 | 33 | VI | 3 | not available |
| DSAD8 | DSAD | M | 55 | – | 77 | 33 | VI | 3 | 5.8 |
| EOAD1 | EOAD | F | 67 | 57 | 47 | 33 | VI | – | 4.6 |
| EOAD2 | EOAD | M | 59 | 55 | 44 | 33 | VI | 3 | 3.5 |
| EOAD3 | EOAD | F | 63 | 51 | 11 | 34 | VI | 3 | 2.3 |
| EOAD4 | EOAD | F | 58 | 50 | 70 | 33 | VI | 3 | 4.8 |

"–" means not available. RIN is the RNA integrity number of bulk RNA extracted from frontal cortex of the same case (Agilent TapeStation; 0 fully degraded, 10 intact). Four DSAD cases had too little material for full Braak staging but had neuropathology reports of severe AD pathology.

Comparisons the design was built for:

- DSAD against EOAD: the effect of trisomy 21 on top of AD.
- DSAD against HA, and EOAD against HA: changes that accompany AD in each setting; what the two share points to AD in general.

The deposit's per-nucleus metadata also carries a batch identifier. The paper does not say how samples were assigned to batches.

## 4. Sample preparation and sequencing

- Nuclei were isolated from frozen frontal cortex. Tissue was placed directly on ice-cold sucrose buffer and homogenised by hand; the homogenate was layered on a sucrose cushion and nuclei were recovered by centrifugation, resuspended in PBS with BSA and RNase inhibitors, counted, and diluted to 1,000 nuclei/µl.
- No sorting or enrichment: all nuclei recovered from the tissue were carried forward.
- Libraries: 10x Genomics Chromium, Single Cell 3' library kit v3, aiming for about 5,000 nuclei per sample.
- Sequencing: Illumina NovaSeq 6000 (UCL Genomics), to an average of at least 100,000 reads per nucleus.

## 5. Data

**What is in GEO series GSE284141.** Only the single-nucleus RNA-seq experiment on the 16 discovery-cohort donors. From inspection of the downloaded deposit (collection notes), it contains:

- A processed single-cell object in R serialised form (Seurat object format, written by version 4 of that package), supplied as `.rds.gz`. The file is gzip-compressed twice, so it must be decompressed through a gzip connection before it can be read as an R object.
- A matrix-market (`mtx`) export of counts alongside it.
- Dimensions: 89,649 nuclei × 33,738 genes.
- Raw integer UMI counts are present. The object also holds a normalised layer computed by the authors.
- Per-nucleus metadata: donor, diagnosis (DSAD, EOAD, HA), sex, age, post-mortem delay and batch. Exact column names were not available when this file was written; check them on loading.
- A per-nucleus grouping column produced by the authors' own analysis, with numeric labels and no cell-type names.

**Layer to start from.** Start from the raw counts and the donor-level metadata. The deposited nuclei are the set the authors retained after their own filtering; unfiltered per-sample matrices and raw reads are not described as part of the deposit, so earlier processing cannot be redone. The authors' normalised values, any embeddings stored in the object, and the grouping column are the authors' output and are not to be used, either as input or as a guide.

The deposit does not state, in the material available here, which reference genome and annotation the counts were made against.

**Not in GSE284141.**

- The label-free mass-spectrometry proteomic data for the same donors are in PRIDE under PXD058779. They are not needed for the deliverables; their relevant findings are given in section 7.
- The paper also re-examined a previously published single-nucleus dataset of DSAD and control brain (Miyoshi et al. 2024, Nat Genet, doi 10.1038/s41588-024-01961-x). This paper gives no accession for it and it is not part of this task.
- Two validation cohorts (South West Dementia Brain Bank; UC Irvine ADRC and NIH NeuroBioBank) were studied by western blot, immunoassay, RT-qPCR and immunohistochemistry only. They have no sequencing data.

## 6. Known structure and caveats in the data

- Group sizes are unequal (8 DSAD, 4 EOAD, 4 HA) and sex is not balanced across groups: HA is 3 male and 1 female, EOAD is 1 male and 3 female, DSAD is 4 and 4.
- The paper reports no difference between the three groups in age at death or post-mortem interval, but post-mortem interval ranges from 4 to 84 hours.
- RNA integrity is variable in this tissue. Across the discovery and validation cohorts it was lowest in EOAD (mean RIN 3.4, against 5.1 in DSAD and 5.3 in HA).
- White matter may be present in some dissections to different degrees.
- The number of nuclei in the deposit differs considerably between donors, so a given cell type may not be well represented in every donor.
- There is one library per donor, so donor, any library-level technical effect, and (within a group) biological variation are not separable. A batch identifier exists in the metadata.
- These are nuclei, not whole cells: transcripts of mitochondrial genes in a nuclear preparation indicate cytoplasmic carry-over, and droplets holding more than one nucleus occur at a rate that rises with the number loaded.
- The tissue is end-stage: cell composition will have changed, particularly through neuronal loss, and the earliest disease changes cannot be seen.
- Case EOAD4 was left out of the proteomic arm because of poor chromatography, but is included in the single-nucleus experiment.

## 7. Prior knowledge

**Findings of the companion proteomic arm (given; these motivated the single-nucleus experiment).** Label-free mass spectrometry of the same frontal cortex samples (4 HA, 8 DSAD, 3 EOAD) identified 2,855 proteins, 23 of them encoded on Hsa21, and 241 that differed between case types.

- Hsa21-encoded proteins raised in DSAD against HA and/or EOAD: PDXK, CSTB, SYNJ1, APP, S100B, CBR1, PFKL.
- Hsa21-encoded proteins detected at similar abundance in all three groups: CCT8, USP16.
- Proteins encoded on other chromosomes that were raised in DSAD against both EOAD and HA: APOE, LRP1, ATOX1, EIF4E. Lowered in DSAD against both: UQCRB, STX1B.

**Earlier work on DS brain.**

- Earlier transcriptomic studies of DS brain reported a changed ratio of inhibitory to excitatory neurons and altered microglial states (Palmer et al. 2021, PNAS 118:e2114326118; Miyoshi et al. 2024, Nat Genet). They did not settle how DSAD compares with AD in the general population.
- Neuroimmune biology is altered in DS (Wilcock et al. 2015, Neurobiol Aging 36:2468; Martini et al. 2020, Alzheimers Dement DADM 12:e12113).
- Homeostatic regulation means that a raised transcript does not always raise the corresponding protein (Carlyle et al. 2017, Nat Neurosci 20:1787; Schwanhäusser et al. 2011, Nature 473:337; Rastogi et al. 2024, Neuron 112:2503).

**Cell types of human cortex and their canonical markers.** The Human Protein Atlas single-cell-type map (Karlsson et al. 2021, Sci Adv 7:eabh2169) and the wider literature give markers for the cell types expected in cortical tissue with its vasculature and meninges:

| Cell type | Markers |
|---|---|
| Neurons (all) | RBFOX3 |
| Excitatory neurons | SATB2, SLC17A7, CUX2, NRGN |
| Inhibitory neurons | GAD1, GAD2; subclasses marked by VIP, SST, PVALB, LAMP5 (RELN) |
| Oligodendrocytes | MOBP, MBP, MOG |
| Oligodendrocyte precursor cells | PDGFRA, VCAN, GPR17 |
| Astrocytes | AQP4, ALDH1L1, GFAP |
| Microglia | CX3CR1, P2RY12, ITGAM, AIF1, TYROBP |
| Endothelial cells | CD34 |
| Pericytes | PDGFRB |
| Smooth muscle cells | MYH11 |
| Fibroblasts | DCN |

## 8. Reporting conventions

- Report differences separately for each of the three pairwise comparisons (DSAD against EOAD, DSAD against HA, EOAD against HA), with the direction given as the first group relative to the second.
- Tabulate the number of nuclei per donor in each cell population, so that a reader can judge how well each population is sampled in each group.
