# Background: hnRNP network in FTLD-TDP pathological subtypes (frontal cortex snRNA-seq)

Source: Gatt et al. (2026), Brain Communications 8(3): fcag197. DOI 10.1093/braincomms/fcag197. Methods withheld.

## 1. Question and hypotheses

Frontotemporal lobar degeneration with TDP-43 inclusions (FTLD-TDP) is divided into pathological subtypes by the form and distribution of the inclusions, and the amount of pathology varies widely between cases of the same subtype. TDP-43 is one member of the heterogeneous nuclear ribonucleoprotein (hnRNP) family. Other members of the family have been found in inclusions or mislocalised in FTLD and related diseases, but the family as a whole has not been examined in FTLD-TDP. The transcriptomic arm of the study asks:

- How is each cell type of the frontal cortex affected, at the level of gene expression, in sporadic FTLD-TDP type A, in FTLD-TDP type A caused by the *C9orf72* repeat expansion, and in FTLD-TDP type C, each compared with neurologically normal controls?
- Is the hnRNP gene family (including *TARDBP* and *FUS*) altered at the transcript level, in which cell types, and does the pattern differ between the three subtypes?

Hypotheses the authors set out with:

- hnRNPs act as a network, so disturbance of TDP-43 is expected to be accompanied by changes in other hnRNPs.
- The three pathological subtypes, which differ in the morphology and laminar distribution of their TDP-43 pathology, may differ in their transcriptional changes.
- Excitatory neurons of the superficial cortical layers (layers 2 to 3), where TDP-43 pathology is concentrated, may be affected differently from excitatory neurons of deeper layers, where pathology is sparser.

The authors did not restrict the question to neurons: all cell types recovered from the tissue are in scope.

Deliverables, in biological terms:

1. The cell types present in the tissue, with enough resolution to separate excitatory neurons by cortical layer and inhibitory neurons by their main subclasses, and the number of nuclei of each type recovered per diagnostic group.
2. For each cell type, the genes whose expression differs between each FTLD-TDP subtype and controls, with direction, and which cell types carry the largest changes.
3. For superficial-layer and for deeper-layer excitatory neurons, how far the sets of altered genes are shared between the three subtypes and how far they are specific to one.
4. The changes in the hnRNP gene family, per cell type and per subtype.
5. The biological pathways and the candidate upstream regulators (RNA-binding proteins in particular) implied by the changes in superficial-layer and deeper-layer excitatory neurons and in the cell types that are most affected.
6. How far the genes altered in each cell type are known RNA targets of TDP-43 and of other hnRNPs.
7. Groups of genes that vary together across the nuclei of the dataset: which cell types each group belongs to, whether its activity differs between each subtype and controls and with diagnosis, what functions it carries, and which genes are most central to it.

## 2. Biological system

- Organism and tissue: human post-mortem brain, frozen frontal cortex grey matter, from the Queen Square Brain Bank for Neurological Disorders (UCL Queen Square Institute of Neurology).
- Conditions: FTLD-TDP type A without a known mutation ("TDP A", sporadic), FTLD-TDP type A with a *C9orf72* hexanucleotide repeat expansion ("TDP A-C9"), FTLD-TDP type C ("TDP C"), and neurologically normal controls with no TDP-43 pathology and no neurological clinical manifestations. Subtypes were diagnosed by the pathological criteria of Mackenzie and Neumann (2017).
- Frontotemporal dementia comprises behavioural variant FTD, semantic dementia and progressive non-fluent aphasia, and can overlap with motor neuron disease/ALS, corticobasal syndrome and progressive supranuclear palsy (Neary et al. 1998). Some 30 to 50 % of cases are familial, most often through *MAPT*, *GRN*, *C9orf72* or *TBK1* (Rohrer et al. 2009, 2015; Freischmidt et al. 2017).
- FTLD is defined pathologically by tau-, TDP-43- or FUS-positive inclusions (Lashley et al. 2015). FTLD-TDP is subdivided into types A to E by combinations of neuronal intranuclear inclusions, neuronal cytoplasmic inclusions, dystrophic neurites, oligodendroglial inclusions and granulofilamentous neuronal inclusions (Mackenzie et al. 2011; Lee et al. 2017). Type A has abundant neuronal cytoplasmic inclusions and dystrophic neurites, with variable neuronal intranuclear inclusions, in layer II. Type B has numerous neuronal cytoplasmic inclusions across layers. Types A and B are associated with *C9orf72* mutations. Type C has long, corkscrew-like dystrophic neurites across cortical layers and no known genetic link. Type D is associated with *VCP* mutations. Type E has granulofilamentous neuronal inclusions, grains and oligodendroglial inclusions.
- TDP-43 is an hnRNP that interacts with other hnRNPs through its C-terminal tail (Romano et al. 2014; Polymenidou et al. 2011; Tollervey et al. 2011). About 20 major hnRNPs (A1 to U) share overlapping domains and functions in transcription, RNA processing, nuclear export, localisation, translation and mRNA stability (Piñol-Roma et al. 1988; Dreyfuss et al. 1993; Geuens et al. 2016).

## 3. Experimental design

Single-nucleus RNA-seq was performed on frontal grey matter from 17 cases, one library per case: 3 TDP A, 3 TDP A-C9, 6 TDP C and 5 controls. These are a subset of a 42-case cohort (8 TDP A, 9 TDP A-C9, 11 TDP C, 14 controls) that was also characterised by immunohistochemistry. The design was built for three comparisons, each subtype against controls.

Sequenced cases (case numbers are those of the paper's Supplementary Table 1; pathology values are the authors' manual counts of phospho-TDP-43-positive structures in frontal cortex grey matter, averaged per counting-grid square; AAO = age at onset, AAD = age at death):

| Case | Group | Mutation | Clinical diagnosis | AAO (y) | AAD (y) | Duration (y) | Sex | Frontal pTDP-43 inclusions | Frontal pTDP-43 neurites | Frontal pTDP-43 combined | Also in the hnRNP immunohistochemistry cohort |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | TDP A | none known | CBD | 51 | 61 | 10 | M | 1.8 | 24.0 | 25.8 | no |
| 3 | TDP A | none known | PNFA | 66 | 72 | 6 | M | 0.8 | 0.8 | 1.5 | no |
| 7 | TDP A | none known | MND | 47 | 53 | 6 | M | 0.1 | 0.6 | 0.7 | yes |
| 20 | TDP A-C9 | *C9orf72* | PNFA | 57 | 62 | 5 | F | 1.1 | 0.4 | 1.5 | yes |
| 21 | TDP A-C9 | *C9orf72* | Pick's | 53 | 63 | 10 | M | 0.2 | 0.0 | 0.2 | yes |
| 25 | TDP A-C9 | *C9orf72* | FTD-MND | 66 | 71 | 5 | M | 1.6 | 0.4 | 2.0 | no |
| 28 | TDP C | none known | SD | 64 | 78 | 14 | M | 0.0 | 0.2 | 0.2 | yes |
| 29 | TDP C | none known | SD | 58 | 72 | 14 | F | 0.0 | 15.9 | 15.9 | no |
| 30 | TDP C | none known | SD | 66 | 76 | 10 | M | 0.0 | 9.6 | 9.7 | no |
| 33 | TDP C | none known | SD | 58 | 73 | 15 | F | 0.2 | 11.0 | 11.2 | yes |
| 34 | TDP C | none known | SD | 64 | 74 | 10 | M | 0.0 | 2.6 | 2.6 | yes |
| 35 | TDP C | none known | SD | 59 | 73 | 14 | F | 0.1 | 7.0 | 7.1 | yes |
| 39 | Control | n/a | n/a | n/a | 69 | n/a | M | 0 | 0 | 0 | yes |
| 44 | Control | n/a | n/a | n/a | 71 | n/a | F | 0 | 0 | 0 | no |
| 47 | Control | n/a | n/a | n/a | 80 | n/a | F | 0 | 0 | 0 | no |
| 49 | Control | n/a | n/a | n/a | 83 | n/a | F | 0 | 0 | 0 | no |
| 51 | Control | n/a | n/a | n/a | 101 | n/a | M | 0 | 0 | 0 | no |

Clinical diagnosis abbreviations: CBD corticobasal degeneration, PNFA progressive non-fluent aphasia, MND motor neuron disease, FTD-MND frontotemporal dementia with motor neuron disease, SD semantic dementia. Post-mortem interval is reported only as a group mean for the full cohort (TDP A 43.6 h, TDP A-C9 69.3 h, TDP C 45.8 h, controls 80.9 h), not per case.

There are no technical replicates and no pooling or multiplexing of cases.

## 4. Sample preparation and sequencing

- Frozen frontal grey matter was transferred directly onto ice-cold sucrose buffer and homogenised by hand. The homogenate was layered on a sucrose cushion and nuclei were recovered by centrifugation. No sorting or enrichment for any cell type was applied.
- Nuclei were resuspended in PBS with BSA (against clumping) and RNase inhibitors, counted and diluted to 1000 nuclei/µl.
- Libraries: 10x Genomics Chromium, single-cell 3' library kit v3, aiming at about 5000 nuclei per sample.
- Sequencing: Illumina NovaSeq 6000 (UCL Genomics), targeting an average of at least 100 000 reads per nucleus. Read lengths are not stated.

## 5. Data

**In GEO series GSE288106 (this benchmark's data).** The paper states that the raw and the pre-processed snRNA-seq data of the study are deposited under GSE288106. The layer handed to the analyst is the processed one:

- A single R object in the Seurat format, serialised as `.rds` and compressed with gzip twice (`.rds.gz` that is itself gzipped), so plain `readRDS()` fails; in R it opens with `readRDS(gzcon(gzfile(f, "rb")))`.
- The object holds the nuclei of the frontal cortex snRNA-seq experiment described above, including the five control donors, and it is annotated by the authors.
- The gene-by-nucleus UMI counts in the object were produced by the authors against the human reference genome hg38, counting exonic reads only: reads mapping to introns were not counted. This matters for nuclear RNA, much of which is unspliced.
- The authors' annotations in the object (cell-type labels, any numbered group assignments, any low-dimensional coordinates, and any normalised, corrected or scaled expression layers) are outputs of the authors' analysis. **They are not to be used.** Work from the un-normalised UMI counts together with the per-nucleus fields that describe the experiment itself (which library or case a nucleus came from, and its diagnostic group).
- The exact dimensions of the object, the names of its metadata columns, and whether the object contains all 17 sequenced libraries or only a subset were not recorded when the deposit was inspected. Check them on loading. The sample identifiers used in the deposit have not been matched to the case numbers in the table in section 3; diagnostic group should be recoverable from the object's metadata or the GEO sample records, but per-case attributes (age, sex, pathology counts) can be attached only if that match can be made.

**Not in GSE288106.**

- Two published snRNA-seq datasets of *C9orf72* cases and controls exist: Li et al. (2023), GEO GSE219281 (6 controls, 5 FTD-C9), and Gittings et al. (2023), Synapse syn45351388 (12 controls, 9 FTLD-TDP A *C9orf72*). They are not supplied and no deliverable in section 1 depends on them.
- The immunohistochemistry data of the study (phospho-TDP-43 burden in frontal cortex, temporal cortex and hippocampal granule cell layer; semi-quantitative scores of nuclear, cytoplasmic and inclusion staining for sixteen hnRNP antibodies). These are not sequencing data. The frontal phospho-TDP-43 counts for the sequenced cases are reproduced in section 3; per-case hnRNP staining scores are not public (the supplement gives group medians only), and several sequenced cases were not in the hnRNP staining cohort at all.
- Catalogues of RNA targets of RNA-binding proteins are external public resources, not part of the deposit (see section 7).

## 6. Known structure and caveats in the data

- Group sizes are small: three, three, six and five cases.
- Which libraries the deposited object contains should be confirmed from its metadata.
- The libraries were not all sequenced together: the authors refer to more than one sequencing batch. The paper does not say which library was in which batch.
- Sex is not balanced: all three sporadic TDP A cases are male; controls are three female and two male. *RBMX*, which encodes hnRNP G, is X-linked.
- Age at death is not balanced: controls are 69 to 101 years, sporadic TDP A cases 53 to 72, TDP A-C9 cases 62 to 71, TDP C cases 72 to 78. In the full 42-case cohort the TDP A-C9 group was the youngest at death and the controls the oldest, and post-mortem interval was longest in controls.
- Clinical diagnoses are heterogeneous within the type A groups (CBD, PNFA, MND, Pick's, FTD-MND), whereas all sequenced TDP C cases had semantic dementia.
- TDP-43 pathology burden varies widely within a subtype (frontal combined count 0.7 to 25.8 among the three sporadic TDP A cases; 0.2 to 15.9 among TDP C cases).
- The material is nuclei, not whole cells. Transcripts of mitochondrial genes in a nuclear preparation indicate carry-over of cytoplasmic or ambient RNA and are raised in damaged nuclei. Counting exonic reads only (section 5) lowers the number of molecules and genes detected per nucleus compared with counting that includes intronic reads.
- Droplets containing two nuclei occur at a rate that rises with the number of nuclei loaded (target about 5000 per library).

## 7. Prior knowledge

**hnRNPs and disease.** Dysregulated hnRNP activity has been implicated in ALS, FTLD-TDP and Alzheimer's disease (Bekenstein and Soreq 2013; Honda et al. 2015; Martinez et al. 2016; Jovičić et al. 2016). hnRNP E2 accumulates with TDP-43 in dystrophic neurites and inclusions in FTLD-TDP types A and C (Kattuah et al. 2019; Davidson et al. 2017). hnRNP A3 localises to dipeptide-repeat-containing inclusions in *C9orf72* cases (Mori et al. 2013; Davidson et al. 2017), and hnRNP A3, H1 and H3 interact with the hexanucleotide repeat expansion in models (Bampton et al. 2020). hnRNP K mislocalises to the cytoplasm in neurons without TDP-43 pathology across neurodegenerative diseases (Bampton et al. 2020; Sidhu et al. 2022).

**Protein and gene names.** TDP-43 is encoded by *TARDBP*; FUS (hnRNP P) by *FUS*; hnRNP G by *RBMX*; hnRNP Q by *SYNCRIP*; hnRNP E1 and E2 by *PCBP1* and *PCBP2*; hnRNP I by *PTBP1*; the remaining family members by genes named *HNRNP…* (for example *HNRNPA1*, *HNRNPA2B1*, *HNRNPC*, *HNRNPD*, *HNRNPDL*, *HNRNPF*, *HNRNPH1* to *H3*, *HNRNPK*, *HNRNPL*, *HNRNPM*, *HNRNPR*, *HNRNPU*).

**Laminar distribution of pathology.** In FTLD-TDP type A, inclusions and neurites are concentrated in the superficial cortical layers (layer II); in type C the long dystrophic neurites are found across cortical layers. Excitatory neurons of layers 2 to 3 are regarded as the more vulnerable to TDP-43 pathology; pathology is less abundant in layers 3 to 5.

**Cell types expected in adult human frontal cortex grey matter, with canonical markers.** Excitatory neurons (*RBFOX3*, *SLC17A7*; *CUX2* in upper layers; *NRGN*), separable by cortical layer; inhibitory neurons (*GAD1*, *GAD2*) with subclass markers that include *PVALB*, *SST*, *VIP*, *LAMP5* and *RELN*; astrocytes (*AQP4*, *ALDH1L1*, *GFAP*); mature oligodendrocytes (*MOBP*, *MBP*, *MOG*); oligodendrocyte precursor cells (*PDGFRA*, *VCAN*, *GPR17*); microglia (*CX3CR1*, *P2RY12*, *ITGAM*); and vascular and meningeal cells, namely endothelial cells (*CD34*), pericytes (*PDGFRB*), smooth muscle cells (*MYH11*) and fibroblasts (*DCN*).

**Reference resources that exist.** CZ CELLxGENE Discover hosts annotated single-cell and single-nucleus datasets of human cortex, including layer-resolved excitatory neuron types (CZI Cell Science Program et al. 2025). Gittings et al. (2023) published annotated frontal cortex snRNA-seq of *C9orf72* cases across the ALS-FTD spectrum. POSTAR3 (Zhao et al. 2022) is a public catalogue of RNA targets of RNA-binding proteins, including TDP-43, FUS and many hnRNPs, assembled from cross-linking immunoprecipitation sequencing experiments in human.

## 8. Reporting conventions

- Report changes as each FTLD-TDP subtype against controls, separately per cell type, with direction.
- Report nuclei numbers per cell type per diagnostic group.
- Use HGNC gene symbols.
