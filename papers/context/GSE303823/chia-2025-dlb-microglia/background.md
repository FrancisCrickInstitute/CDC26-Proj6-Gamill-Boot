# Background: Microglia across AD, DLB and PDD in human prefrontal cortex

Source: Chia et al. (2025), Genome Medicine 17:92. DOI 10.1186/s13073-025-01519-4. Methods withheld.

## 1. Question and hypotheses

The three commonest neurodegenerative dementias are Alzheimer's disease (AD) and the two forms of Lewy body dementia (LBD): dementia with Lewy bodies (DLB) and Parkinson's disease dementia (PDD). They share clinical, genetic and pathological features but are diagnosed as separate entities. The authors asked which cell-type-specific transcriptional changes in the prefrontal cortex are shared between these dementia subtypes and which distinguish them, and what role microglia, and in particular their receptor-mediated phagocytosis, play across the three diseases.

Hypotheses the authors set out with:

- The dementia subtypes, despite separate diagnoses, share cell-type-specific transcriptional changes, and the two Lewy body dementias (DLB and PDD) may resemble each other more than either resembles AD.
- Microglia, the resident phagocytes of the brain, are involved in all three diseases. Microglial clearance of debris, including myelin debris, is regulated by surface receptors, and the involvement of receptor-regulated myelin clearance in AD, DLB and PDD is unknown.
- Given its many ligands (amyloid-β, APOE, α-synuclein, heat shock proteins) and the shared pathology of the dementias, the scavenger receptor MSR1 might contribute to DLB and PDD, as well as AD, through microglial phagocytosis.

Deliverables, from the single-nucleus data in GEO series GSE303823 (section 5):

1. The major cell types of the prefrontal cortex in these donors, with the markers that define them, and the composition of each donor's sample by cell type. How composition differs between NCI, AD, DLB and PDD, and how the donors group by composition.
2. For each major cell type, the genes differentially expressed in each dementia subtype against NCI: their number by cell type and direction, the genes shared between subtypes and between cell types, and whether donors separate by disease group on these genes.
3. The biological processes over-represented among those genes, by cell type and subtype.
4. The transcriptional changes common to the Lewy body dementias (DLB and PDD together against NCI, with AD for reference), and those that distinguish DLB from PDD, by cell type.
5. Evidence in the transcriptome on the relationship between microglia and oligodendrocytes in each subtype against NCI: communication between the two, and any microglial state that bears on clearance of myelin. Which microglial receptor genes change with disease.
6. Optionally, the composition of excitatory and inhibitory neurons by cortical neuron subtype across the four groups.

## 2. Biological system

Human post-mortem prefrontal cortex (middle frontal gyrus; each sample contains both grey and white matter) from elderly donors (ages 73 to 92) with neuropathologically confirmed AD, DLB or PDD, and from age-matched donors without cognitive impairment (NCI).

- AD is characterised by extracellular amyloid-β (Aβ) plaques and tau neurofibrillary tangles. APOE ε4 is the main genetic risk factor for late-onset AD; APP, PSEN1 and PSEN2 mutations cause early-onset AD.
- DLB and PDD are both characterised by Lewy bodies and Lewy neurites, made of misfolded α-synuclein (α-Syn). They are distinguished clinically by the "one-year rule" on the relative onset of cognitive and motor symptoms. Some PDD and DLB patients also carry Aβ and tau pathology, and some AD patients carry Lewy bodies. Genetic risk for PDD overlaps that of Parkinson's disease (SNCA, APOE4, LRRK2); for DLB it includes SNCA, APOE4 and GBA. APOE4 is a shared risk factor and is more frequent in DLB than PDD.
- Microglia maintain CNS homeostasis by clearing damaged neurons, synapses and debris through receptors including Toll-like receptors, the TAM receptors (Tyro3, Axl, MerTK), CD14, scavenger receptors and TREM2. In AD, TREM2 activates a disease-associated microglial phenotype. TLR2, TLR4, CD36 and P2X7 mediate microglial responses to α-Syn in Parkinson's disease. Microglia engulf myelin debris through TREM2, MerTK and scavenger receptors, notably during developmental myelination and in multiple sclerosis.

## 3. Experimental design

Twenty donors from the Parkinson's UK Brain Bank (Imperial College London), one prefrontal cortex sample each, one single-nucleus library per donor. The design compares each dementia subtype against NCI, and the subtypes against each other. Group summaries (supplementary Tables S1 to S3):

| Group | Donors | Sex | Age at death, mean ± SD | Age at onset, mean ± SD |
|---|---|---|---|---|
| NCI | 4 | 2 F, 2 M | 86.25 ± 5.50 | – |
| AD | 4 | 3 F, 1 M | 82.50 ± 3.87 | 67.25 ± 9.6 |
| DLB | 6 | 3 F, 3 M | 77.50 ± 4.72 | 73.17 ± 3.96 |
| PDD | 6 | 3 F, 3 M | 79.50 ± 4.32 | 60.83 ± 7.06 |

Age at death did not differ significantly between the dementia groups and NCI (Table S2).

Per-donor neuropathology (Table S3):

| Donor | Group | Alzheimer-type staging | α-Syn pathology in brief |
|---|---|---|---|
| NCI_1 | NCI | Braak III; Thal 3; CERAD 1 | none |
| NCI_2 | NCI | Braak II; Thal 2; CERAD 1 | none |
| NCI_3 | NCI | Braak III; Thal 1; CERAD 1 | none |
| NCI_4 | NCI | Braak I; CERAD 1 | none |
| AD_1 | AD | Braak VI; Thal 4; CERAD 2 | none |
| AD_2 | AD | Braak VI; Thal 5; CERAD 2 | none |
| AD_3 | AD | Braak VI; Thal 5; CERAD 2 | none |
| AD_4 | AD | Braak VI; Thal 5; CERAD 2 | none |
| DLB_1 | DLB | isocortical grade II, entorhinal/hippocampal grade II | brainstem-predominant; none in superior frontal gyrus |
| DLB_2 | DLB | isocortical grade 1, hippocampal/entorhinal grade 3 | occasional cortical Lewy bodies |
| DLB_3 | DLB | not graded | limbic (transitional); neocortex variably affected |
| DLB_4 | DLB | Braak III | neocortical; numerous frontal Lewy bodies |
| DLB_5 | DLB | not graded; no Aβ | early neocortical; small numbers in superior frontal |
| DLB_7 | DLB | Braak V | neocortical; numerous in superior frontal gyrus |
| PDD_1 | PDD | entorhinal grade 3, isocortical grade 1 | brainstem-predominant |
| PDD_2 | PDD | entorhinal grade 2, isocortical grade 1 | brainstem-predominant |
| PDD_3 | PDD | entorhinal grade 1, isocortical grade 3 | brainstem-predominant; a few frontal Lewy bodies |
| PDD_4 | PDD | entorhinal grade 2, isocortical grade 1 | brainstem-predominant; Lewy bodies in lower frontal layers |
| PDD_5 | PDD | isocortical 0, entorhinal I; no Aβ | brainstem-predominant; a few frontal Lewy bodies |
| PDD_6 | PDD | Braak II | neocortical |

Per-donor sex and age are not given in the supplementary tables; per-nucleus sex is in the deposit (section 5).

## 4. Sample preparation and sequencing

- Frozen tissue was homogenised in a detergent lysis buffer with a glass Dounce homogeniser, filtered at 40 µm, washed in BSA buffer with RNase inhibitor and purified on an iodixanol (OptiPrep) density gradient, following Maitra et al. 2021 (Nat Protoc 16:2788) with modifications. Nuclei were counted after DAPI staining. No sorting or enrichment for any cell type was done, so the data represent all nuclei of the tissue, from grey and white matter.
- About 10,000 nuclei per sample were loaded on 10x Genomics Chromium Single Cell 3′ v3 chemistry.
- Libraries were sequenced on an Illumina HiSeq 4000 (NovogeneAIT Genomics, Singapore). Read lengths and depth are not stated.
- The paper states that all samples were processed in the same batch under the same protocol.

## 5. Data

**What is in GEO series GSE303823.** The single-nucleus RNA-seq data for all 20 donors (4 NCI, 4 AD, 6 DLB, 6 PDD). From inspection of the downloaded deposit, it contains:

- One processed single-cell object in R serialised form (`.rds`, Seurat object format written by version 4 of that package), about 14.6 GB.
- Dimensions: 87,470 nuclei × 33,538 genes. Unfiltered per-sample matrices and raw reads are not part of what you are given.
- Raw integer UMI counts are present. The object also holds a normalised layer computed by the authors.
- Per-nucleus metadata: sample (donor), diagnosis, sex, per-nucleus quality metrics, cluster assignments and a cell-type label column. Exact column names and the spelling of group labels were not recorded; check them on loading.

**Layer to start from.** Start from the raw counts and the sample, diagnosis and sex columns. The authors' normalised layer, any embeddings or graphs stored in the object, the cluster assignments and the cell-type labels are the authors' output and are not to be used, either as input or as a guide.

The deposit does not state, in the material available here, which reference genome and annotation the counts were made against; the gene count is the only clue.

**Not in GSE303823, and not part of this task.**

- A copy of the processed data is also on Zenodo (doi 10.5281/zenodo.11107597).
- Previously published human cortex single-nucleus datasets and differential-expression results exist (for example Lau et al. 2020, PNAS 117:25800, prefrontal cortex of AD and control donors, which sits under its own GEO accession). None of these is supplied.
- The paper also reports wet-lab experiments. They produce no sequencing data.

## 6. Known structure and caveats in the data

- Groups are small and unequal (4, 4, 6 and 6 donors). There is one library per donor, so donor and library effects cannot be separated.
- Sex is unbalanced in AD (3 F, 1 M). NCI donors are on average older than the dementia donors, though not significantly.
- Every sample contains both grey and white matter, in proportions that were not controlled. White matter is dominated by oligodendrocytes, so the oligodendrocyte fraction will vary with dissection as well as with disease.
- The number of nuclei recovered differs between donors, so some cell types may be sparsely represented in some donors.
- Donors within a diagnostic group are pathologically heterogeneous (section 3): some DLB and PDD cases carry substantial Alzheimer-type pathology, and several "brainstem-predominant" PDD cases have little α-Syn in frontal cortex.
- The supplementary tables name the six DLB donors DLB_1 to DLB_5 and DLB_7; the main text refers to a donor DLB_6. Check the sample names in the deposit.
- These are nuclei, not whole cells: mitochondrial transcripts indicate cytoplasmic carry-over, and droplets containing more than one nucleus occur at a rate that rises with the number loaded. Ambient RNA from abundant cell types (in this tissue, oligodendrocyte and neuronal transcripts) can contaminate other nuclei.
- The tissue is end-stage: composition will have changed, especially through neuronal loss.

## 7. Prior knowledge

**Cell types and canonical markers of human cortex** (as used across published single-nucleus studies of human cortex, e.g. Mathys et al. 2019, Nature 570:332; Lau et al. 2020, PNAS 117:25800):

| Cell type | Canonical markers |
|---|---|
| Neurons (all) | SYT1, SNAP25, RBFOX3 |
| Excitatory neurons | SLC17A7, SATB2, CAMK2A |
| Inhibitory neurons | GAD1, GAD2; subtypes marked by SST, PVALB, VIP, LAMP5 |
| Oligodendrocytes | PLP1, MBP, MOBP, MOG |
| Oligodendrocyte precursor cells | PDGFRA, VCAN |
| Astrocytes | AQP4, GFAP, SLC1A2 |
| Microglia | P2RY12, CSF1R, CX3CR1, PTPRC, CD74 |
| Endothelial cells | FLT1, CLDN5, PECAM1 |
| Pericytes | RGS5, PDGFRB |

**Reference resources that exist.** The BRAIN Initiative Cell Census Network (BICCN) and Allen Institute human cortex taxonomies define excitatory neurons by cortical layer and projection type and inhibitory neurons by subclass (SST, PVALB, VIP, LAMP5 and others). The DISCO database collects annotated single-cell reference data across human tissues.

**Microglial phagocytic receptors and MSR1.**

- MSR1 (macrophage scavenger receptor 1, class A) is expressed mainly in phagocytes: macrophages, microglia and monocytes. It binds soluble and fibrillar Aβ, APOE, α-Syn and heat shock proteins.
- MSR1 expression is raised in transgenic AD mice, and MSR1 helps microglia clear Aβ by phagocytosis, which reduces plaque load; sustained activation in this process can drive chronic neuroinflammation with nitric oxide and reactive oxygen species.
- In multiple sclerosis, MSR1 takes part in early myelin uptake by microglia, and MSR1 knockout attenuates demyelination in experimental autoimmune encephalomyelitis.
- Other microglial phagocytic receptors in neurodegeneration: TREM2 (disease-associated microglia in AD), TLR2, TLR4, CD36 and P2X7 (responses to α-Syn), MerTK and the TAM receptors, CD14.

**Microglia and myelin.** Microglia clear myelin debris during development and in demyelinating disease.

**Previous transcriptomic work.** Earlier bulk and single-nucleus studies compared individual dementias with controls, or two dementias with each other, in prefrontal, entorhinal and anterior cingulate cortex (e.g. Mathys et al. 2019; Lau et al. 2020; Rajkumar et al. 2020, Am J Geriatr Psychiatry 28:75; Feleke et al. 2021, Acta Neuropathol 142:449; Pietrzak et al. 2016, Biochem Biophys Res Commun 479:875). None profiled AD, DLB and PDD together.

## 8. Reporting conventions

- Cell-type composition should be reported per donor.
- With 4 to 6 donors per group, say for each differential-expression result whether nuclei or donors are the unit of replication.
