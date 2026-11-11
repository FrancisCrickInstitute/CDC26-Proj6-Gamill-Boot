# Background: Spatial transcriptomics of the middle temporal gyrus in early Alzheimer's disease

Source: Chen S, Chang Y et al. (2022), Acta Neuropathologica Communications 10:188. DOI 10.1186/s40478-022-01494-6. Methods withheld.

## 1. Question and hypotheses

The human middle temporal gyrus (MTG) is affected early in Alzheimer's disease (AD), but the molecular basis of this regional vulnerability is poorly understood. Single-cell and single-nucleus studies of AD lose the position of each cell in the tissue. The authors asked what the spatially resolved transcriptome of the MTG looks like in early AD (Braak stages III–IV) compared with controls (Braak I–II), across the cortical layers and the underlying white matter (WM).

Hypotheses the authors set out with:

- The cortical layers and the WM of the human MTG each have a distinct gene expression profile that holds in both AD and control tissue.
- AD alters gene expression in the MTG, and some of these changes are specific to particular cortical layers or to the WM. Layers II, III and V of the temporal cortex are known to be particularly vulnerable to tau pathology.
- Genes that change in AD are organised into co-expressed groups with shared biological functions, and the co-expression between these groups changes in tissue that carries amyloid-beta (Aβ) plaques or pathological tau.
- Tissue directly overlying Aβ plaques or pathological tau has its own gene signatures, distinct from nearby tissue without pathology.

Deliverables, in the authors' terms, that can be attempted from the deposit in section 5:

1. The assignment of each tissue spot to a cortical layer (I to VI) or to the WM in each of the six sections, and the genes that mark each layer and the WM consistently across all six cases, AD and control alike.
2. The genes whose expression differs between AD and control MTG across the tissue as a whole, and the biological processes they represent.
3. For each cortical layer and the WM, the genes whose expression changes in AD, and which of these changes are confined to a single layer.
4. Groups of genes that are co-expressed across the tissue, the biological processes each group represents, which groups differ most between AD and control tissue, and the genes most representative of those groups.

Two further questions of the study need inputs that are not in the deposit (section 5): how each cell type is distributed across layers (needs a single-nucleus reference of the human MTG), and which genes and co-expression patterns are tied to spots overlying Aβ plaques or pathological tau (needs the pathology annotation of each spot). Attempt them only if the marker supplies those inputs.

## 2. Biological system

- Organism: human (Homo sapiens), post-mortem brain.
- Tissue: middle temporal gyrus, fresh-frozen blocks. Each section takes in grey matter (cortical layers I–VI) and the adjacent WM.
- Condition: AD at Braak stages III–IV (moderate tau pathology) against controls at Braak stages I–II (minimal tau pathology). Cases at Braak V–VI were left out on purpose, so that the study captures early-stage changes and not the later downstream changes of advanced disease.
- Sex: all male. Women were left out because of sex differences in AD pathology and because few tissue blocks with good RNA integrity were available.
- Ages: controls 58, 72 and 82 years; AD 86, 86 and 89 years.

Relevant known biology:

- AD is defined by extracellular Aβ plaques and intraneuronal neurofibrillary tangles of hyperphosphorylated tau. It is accompanied by gliosis (activated microglia, reactive astrocytes) and by WM degeneration that may stem from oligodendrocyte dysfunction (refs 2–6 of the paper: De Strooper & Karran 2016; DeTure & Dickson 2019; Butt et al. 2019; Nasrabady et al. 2018; Kenigsbuch et al. 2022).
- Tau pathology spreads in a stereotyped way from the medial temporal lobe to the neocortex (Braak & Braak 1991; Arnold et al. 1991). Aβ deposition follows its own phases (Thal et al. 2002). The MTG is affected early (Pasquini et al. 2019).
- Within the temporal cortex and entorhinal cortex, neurons in layers II, III and V are especially vulnerable to tau pathology in early AD (Braak & Braak 1985; Pearson et al. 1985; Gomez-Isla et al. 1996; Fu, Hardy & Duff 2018). Excitatory neurons are selectively vulnerable (Fu et al. 2018; Leng et al. 2021; Mathys et al. 2019).
- The laminar architecture of the cortex is tied to its function and to its vulnerability to pathology (Gomez-Isla et al. 1996; Garcia-Cabezas et al. 2019).

## 3. Experimental design

Six cases, one tissue section per case on the spatial platform. Three AD and three controls. The design was built for AD against control comparisons across the whole tissue and within each cortical layer and the WM. Within the AD cases, it was also built to compare tissue overlying pathology with nearby tissue without it.

| Case | Condition | Braak stage | Sex | RIN (TapeStation, this study) | RIN (Bioanalyzer, brain bank) | PMI (h) | Tissue spots | Mean reads per spot |
|---|---|---|---|---|---|---|---|---|
| CT-1 | Control | I–II | M | 7.7 | NA | 8.2 | 3,742 | 45,820 |
| CT-2 | Control | I–II | M | 6.0 | 9.4 | 4.6 | 4,225 | 43,186 |
| CT-3 | Control | I–II | M | 6.6 | 9.3 | 3.33 | 4,701 | 42,484 |
| AD-1 | AD | III–IV | M | 7.0 | 9.2 | 3.33 | 4,348 | 63,212 |
| AD-2 | AD | III–IV | M | 6.1 | 9.2 | 2.16 | 3,445 | 36,569 |
| AD-3 | AD | III–IV | M | 6.0 | NA | 12.6 | 4,832 | 33,660 |

Ages are 58, 72 and 82 for the controls and 86, 86 and 89 for the AD cases. The per-case age mapping, APOE genotype and the full neuropathology are in the paper's Table S1, which was not supplied with this benchmark. The tissue came from three brain banks: the Arizona Study of Aging and Neurodegenerative Disorders / Banner Sun Health Research Institute, the New York Brain Bank at Columbia University, and the Ohio State University Wexner Medical Center brain bank. Which case came from which bank is not stated.

For each case, five consecutive 10 µm sections were cut and numbered 1 to 5. Section 3, the middle one, went onto the spatial gene expression slide. Sections 1, 2, 4 and 5 were immunostained:

- Section 1: WFS1 (a layer II marker) and AT8 (phospho-tau Ser202/Thr205).
- Section 2: P2RY12 (microglia), GFAP (astrocytes) and AT8.
- Section 4: Olig2 (oligodendrocytes), Tau46 (total tau) and Aβ.
- Section 5: GAD1.

The sequenced section itself was stained with haematoxylin and eosin (H&E) and imaged.

## 4. Sample preparation and sequencing

- RNA quality was checked on 30 mg of tissue per block (TRIzol extraction, Agilent 2200 TapeStation).
- Platform: 10x Genomics Visium Spatial Gene Expression (Slide Kit 1000188, Reagent Kit 1000189; Library Construction Kit 1000196). Capture areas are 6.5 mm × 6.5 mm and hold about 5,000 barcoded spots. Each spot is 55 µm across, with spots 100 µm apart centre to centre, so a spot usually covers several cells.
- Permeabilisation time was set for each sample with the Visium Spatial Tissue Optimization kit. Sections were fixed in methanol and stained with H&E. A 20× tile image was taken on a Zeiss Axio Observer.
- Library chemistry: poly(dT) capture of polyadenylated transcripts, so the libraries are 3'-biased.
- Sequencing: libraries from four samples were pooled per NovaSeq 6000 SP v1.0 flow cell. Sequencing was paired-end on an Illumina NovaSeq 6000, at two sites: the Genomics Services Laboratory at Nationwide Children's Hospital and the AGCT core at Cedars-Sinai Cancer.
- All samples passed the vendor's QC for cDNA, the finished library and sequencing.

## 5. Data

**What is in GSE220442 (start here).**

- The paper's data statement says that GSE220442 holds the raw sequencing data and the unfiltered UMI count matrices for the six Visium sections. Unfiltered means the matrices include every barcoded capture spot, not only those under tissue.
- If the deposit states the reference genome and annotation its matrices were built against, treat that as a property of the data.
- The inspection notes for this collection (`data_readme.md`) say only that the series is Visium spatial data of AD MTG and not single-cell data. They do not itemise the files. So establish from the deposit itself: the formats, the number of spots and genes, which spots lie under tissue, and whether spot coordinates and the H&E image are included. Spatial position is needed for the layer deliverables in section 1.
- Start from the spot-by-gene count matrices. If the deposit holds a processed object carrying cluster, layer, region or cell-type assignments, those are the authors' output and are not to be used.

**What is not in GSE220442.**

- The immunofluorescence images of the adjacent sections.
- The authors' spot-level annotations: cortical layer or WM, spots overlying damaged tissue, and spots overlying Aβ plaques, AT8-positive tau, or both.
- Interactive viewer files. The paper places these, with other processed data, on the authors' own web portal (bmbls.bmi.osumc.edu/scread/stofad-2), not on GEO.
- Public reference and comparison datasets relevant to the question, which are held elsewhere:
  - The Allen Institute human MTG single-nucleus RNA-seq atlas (Hodge et al. 2019, celltypes.brain-map.org).
  - Visium data of human cortex from 10x Genomics public datasets and from Maynard et al. 2021 (dorsolateral prefrontal cortex).
  - Allen Human Brain Atlas in situ hybridisation.
  - A published in situ sequencing map of MTG cell types (Langseth et al. 2021).
  - Published AD gene lists from other studies (section 7).
- The RNAscope and immunostaining validation data. These are wet-lab measurements and are not sequencing data.

Only deliverables 1 to 4 in section 1 can be addressed from GSE220442 alone.

## 6. Known structure and caveats in the data

- There are six sections from six donors, three per condition, so the number of independent biological replicates is small. Spots from one section share a donor, a tissue block and a capture area.
- Each section is its own capture area. Libraries were sequenced in pools of four at two sequencing sites, and sequencing depth per spot ranges from about 34,000 to 63,000 reads. Technical differences between sections are therefore expected alongside biological ones.
- The cases differ in age: the AD cases are older (86–89) than the controls (58–82). They also differ in post-mortem interval (2–13 h) and RNA integrity (TapeStation RIN 6.0–7.7). These covariates are confounded with diagnosis.
- Section AD-2 does not contain layer I: it was not present in the sampled brain block. Sections differ in how much of each layer and of the WM they contain.
- Some spots overlie folded tissue or tissue loss.
- Layers II–VI are not separated by sharp transcriptional boundaries, and spot-level data mix cell types. Grey matter and WM differ strongly in cell composition.
- Pathology was stained on adjacent sections 10–20 µm away, not on the sequenced section. Any assignment of pathology to a spot therefore carries registration uncertainty.

## 7. Prior knowledge

**Cortical layer markers.** These are from Visium of the human dorsolateral prefrontal cortex (Maynard et al. 2021, Nat Neurosci 24:425), with mouse-style gene symbols as that source lists them:

| Layer | Markers |
|---|---|
| Layer I | Reln |
| Layer II | C1ql2, Rasgrf2, Cartpt, Wfs1 |
| Layer III | Cartpt, Mfge8, Prss12, Sv2c |
| Layer IV | Rorb, Pdyn, Chrna3, Kcnip2, Kcnip1, Cyp39a1 |
| Layer V | Pcp4, Htr2c, Vat1l, Etv1, Crim1, Nefh, Opn3, Oma1, Foxo1, S100a10, Lix1, Ldb2, Cntn6, Syt9 |
| Layer VI | Oprk1, Synpr, Anxa1, Pcdh17, Tle4, Syt6, Th, Foxp2, Lxn, Akr1c2, Akr1c3, Nr4a3, Sema3c, Syt10, Npy2r, Ppp1r1b |
| WM | MBP, MOBP |

**Histology.**

- GFAP-positive astrocytes are abundant in layer I (Oberheim et al. 2006, 2009; O'Leary et al. 2020).
- Olig2-positive oligodendrocytes mark the WM (Hofmann et al. 2017; De Rossi et al. 2016).
- WFS1 marks layer II (Maynard et al. 2021).
- Layer IV, the internal granular layer, has a denser distribution of nuclei between layer II and the WM.

**Reference atlases.**

- Human MTG cell types have been profiled by single-nucleus RNA-seq. Hodge et al. 2019, Nature 573:61, defines 75 subpopulations within seven broad classes: astrocytes, endothelial cells, excitatory neurons, inhibitory neurons, microglia, oligodendrocytes and oligodendrocyte precursor cells.
- Laminar gene expression in human neocortex has also been mapped by in situ hybridisation (Zeng et al. 2012).
- Cell-type positions in human MTG have been mapped by in situ sequencing (Langseth et al. 2021).

**Prior spatial and single-cell AD studies.**

- Spatial transcriptomics of AD mouse models has described a plaque-induced gene (PIG) network and an oligodendrocyte gene (OLIG) response (Chen et al. 2020, Cell 182:976). Spatial transcriptomics has also described regionally differentially expressed genes in AD mice (Navarro et al. 2020).
- Published AD gene lists exist from several sources:
  - Microarray and bulk RNA-seq of human cortex, including MTG: Brokaw et al. 2020; Piras et al. 2019; Zhang et al. 2013.
  - Single-nucleus RNA-seq: Mathys et al. 2019; Grubman et al. 2019; Leng et al. 2021.
  - Single-soma RNA-seq of tangle-bearing neurons: Otero-Garcia et al. 2022.
  - White-matter-associated microglia: Safaiyan et al. 2021.
  - Proteomic modules: Johnson et al. 2020.

**Known artefacts.**

- Visium spots are not single cells. RNA can diffuse between neighbouring spots.
- Post-mortem interval and RNA integrity affect transcript measurements.
- Human cortex carries lipofuscin autofluorescence. This matters for the imaging but not for the counts.

## 8. Reporting conventions

Nothing beyond the usual conventions for this kind of analysis applies.
