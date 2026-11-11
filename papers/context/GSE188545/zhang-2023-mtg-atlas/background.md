# Background: Single-nucleus atlas of Alzheimer's disease middle temporal gyrus

Source: Zhang L. et al. (2023), medRxiv preprint. DOI 10.1101/2023.02.18.23286037. Methods withheld.

## 1. Question and hypotheses

The study asks how Alzheimer's disease (AD) changes the cellular make-up and the gene expression of each cell type in the human middle temporal gyrus, a neocortical region strongly affected by AD that had not previously been profiled at single-nucleus resolution, and whether those changes differ between women and men.

Hypotheses and motivations the authors set out with:
- Two thirds of AD patients are women, women have a higher risk of AD, and women with AD have more extensive histological change, more severe cognitive symptoms and more severe neurodegeneration than men; the cellular and molecular basis of this sex difference is unknown.
- Neuronal loss in AD is selective, and the populations reported to be most vulnerable differ between cortical regions; the vulnerable populations in the middle temporal gyrus are not known.
- Neuroinflammation, carried by microglia and astrocytes, contributes to AD; microglia may respond differently in female and male brains.
- Any sex-specific cellular programmes in the tissue might point to genes whose genetic association with AD differs between women and men.

Deliverables, all to be derived from the data described in section 5:
1. The major cell types of the middle temporal gyrus in these donors and the proportion of each per donor, compared between AD and control donors.
2. For each major cell type, the genes whose expression differs between AD and control, and the biological pathways those genes point to.
3. The neuronal subpopulations (excitatory and inhibitory) present, which of them, if any, change in abundance with AD, and the molecular identity of any that do, including how they relate to the RORB-expressing excitatory neurons previously reported as vulnerable in the entorhinal cortex.
4. The genes whose expression changes progressively as excitatory neurons move from a control-like to an AD-like state.
5. Whether astrocytes in AD show reactive states (the neurotoxic "A1", the protective "A2" and the pan-reactive programmes described in section 7), and whether that differs by sex.
6. The microglial subpopulations present, whether any of them are associated with AD and whether that association differs by sex, the marker genes that define them, and the expression of selected genes across the four groups formed by sex and diagnosis.
7. For each of the above, whether the AD-associated change differs between female and male donors.

The study also related its findings to sex-stratified genome-wide association data and to a published prefrontal cortex dataset; neither external dataset is provided here, so that part is not a deliverable.

## 2. Biological system

Human post-mortem brain, middle temporal gyrus (neocortex, temporal lobe), from donors with neuropathologically confirmed AD and from controls without AD-level pathology. Fresh-frozen tissue from the Yale Alzheimer's Disease Research Center. Donors aged between their 40s and 90s; both sexes. AD diagnosis and staging followed the National Institute on Aging–Alzheimer's Association guidelines (Montine et al., Acta Neuropathol 2012), with immunostaining for α-synuclein, amyloid-β and tau, CERAD scoring and Braak staging.

The middle temporal gyrus is a six-layered neocortex containing glutamatergic excitatory projection neurons arranged by layer, GABAergic inhibitory interneurons of several developmental classes, astrocytes, oligodendrocytes, oligodendrocyte precursor cells, microglia and vascular cells.

## 3. Experimental design

Case-control design: 18 donors, 9 with AD (described in the text as Braak stage V/VI) and 9 controls (Braak 0–I/II in the text), matched for age and sex as far as the tissue bank allowed; 8 women and 10 men. One single-nucleus library per donor. The design was built to compare AD with control overall, and AD with control within each sex.

Donor table for the paper's 18 donors (from the paper's Supplementary Table 1; ages given in five-year bands; PMI = post-mortem interval in hours; CAA = cerebral amyloid angiopathy; ND = not determined). These are the donors the authors analysed; only 12 libraries are deposited, and the table cannot be linked to them (see section 5):

| Donor | Group | Sex | Age | PMI | Neuropathological diagnosis | Braak | CERAD | CAA | TDP-43 (hippocampal) |
|---|---|---|---|---|---|---|---|---|---|
| HCF1 | Control | F | 81-85 | 23 | No significant neuropathology | II/III | C0 | Neg | Neg |
| HCF2 | Control | F | 71-75 | 14 | Multifocal demyelination, spinal cord | ND | C0 | Neg | Neg |
| HCF3 | Control | F | 56-60 | 12 | No significant neuropathology | ND | C0 | Neg | Neg |
| HCF4 | Control | F | 61-65 | 26 | Cerebrovascular disease | 0 | C0 | Neg | Neg |
| ADF1 | AD | F | 56-60 | 11 | AD, CAA | IV+ | C2 | CAA+ | Pos |
| ADF2 | AD | F | 51-55 | 3 | AD, Lewy pathology (limbic, brainstem) | IV+ | C2 | Neg | Neg |
| ADF3 | AD | F | 81-85 | 5 | AD, CAA (mild), cerebrovascular disease | VI | C3 | Focal | Pos |
| ADF4 | AD | F | 86-90 | 9 | AD, CAA, cerebrovascular disease, multiple vascular brain injury | V/VI | C3 | CAA+ | Pos |
| HCM1 | Control | M | 41-45 | 12 | Pituitary microadenomas (MEN1 syndrome) | ND | C0 | Neg | Neg |
| HCM2 | Control | M | 46-50 | 12 | Cerebrovascular disease | III | C0 | Neg | Neg |
| HCM3 | Control | M | 76-80 | 16 | Cerebrovascular disease | 0 | C0 | Neg | Neg |
| HCM4 | Control | M | 41-45 | 16 | Cerebrovascular disease, focal vascular brain injury | 0 | C0 | Neg | Neg |
| HCM5 | Control | M | 66-70 | 35 | No significant neuropathology | 0 | C0 | Neg | Neg |
| ADM1 | AD | M | 61-65 | 6 | AD, CAA (mild) | VI | C3 | Focal | Neg |
| ADM2 | AD | M | 81-85 | 7 | AD, CAA (mild), cerebrovascular disease | IV | C3 | Focal | Neg |
| ADM3 | AD | M | 71-75 | 13 | AD, CAA (mild) | V/VI | C3 | Focal | Pos |
| ADM4 | AD | M | 71-75 | 6 | AD, CAA (mild), cerebrovascular disease | V/VI | C3 | Focal | ND |
| ADM5 | AD | M | 81-85 | 5 | AD, CAA | V/VI | C3 | CAA+ | Pos |

The table lists 18 donors: 9 AD (4 F, 5 M) and 9 controls (4 F, 5 M), matching the text. The Braak stages in the table do not all match the ranges given in the text (several AD donors are listed at IV or IV+, and two controls at II/III or III).

## 4. Sample preparation and sequencing

- Tissue: 50–100 mg of fresh-frozen middle temporal gyrus per donor; post-mortem interval under 24 h in most cases (mean about 12 h).
- Nuclei isolation: Dounce homogenisation in a sucrose-based buffer with RNase inhibitors, then sucrose-cushion ultracentrifugation (25,000 rpm, 60 min, 4 °C); pellet resuspended, counted on a haemocytometer and adjusted to 700–1,200 nuclei/µl for loading. No sorting or enrichment step: all nuclei types are represented in proportion to what survives isolation.
- Libraries: 10x Genomics Chromium Single Cell 3′ Reagent Kit v3, one library per donor.
- Sequencing: Illumina NovaSeq 6000, S4 flow cell, at least 300 million reads per sample.
- Because these are nuclei, a large share of reads come from unspliced pre-mRNA (intronic sequence).

## 5. Data

GEO series GSE188545 (linked to this preprint). The authors state that the series holds the raw FASTQ files and processed gene-expression matrices for the post-mortem brain single-nucleus data.

What the agent receives from GSE188545, as established by inspection of the downloaded supplementary files:
- 12 per-sample 10x-format count matrices (matrix, barcodes, features), one per library, 6 AD and 6 control.
- In total 81,975 nuclei (barcodes) × 33,538 genes, integer UMI counts.
- No normalised matrix, no per-nucleus metadata table, and no cell-type labels or cluster assignments ship with the deposit.

GEO sample records (GEO GSE188545 sample records, read 2026-11-11). Every sample carries the same characteristics ("sample type: total brain nuclei", "tissue: middle temporal gyrus", "state: postmortem") and the description "single nucleus RNA sequencing". Each sample's files are named `<GSM>_<title>_barcodes`, `<GSM>_<title>_genes` and `<GSM>_<title>_matrix`. Group below is read from the AD or HC prefix of the sample title (HC = healthy control):

| GSM | Sample title | Group |
|---|---|---|
| GSM5685287 | AD02MTG | AD |
| GSM5685288 | AD12MTG | AD |
| GSM5685289 | AD30MTG | AD |
| GSM5685290 | AD04MTG | AD |
| GSM5685291 | AD16MTG | AD |
| GSM5685292 | AD17MTG | AD |
| GSM5685293 | HC14MTG | Control |
| GSM5685294 | HC19MTG | Control |
| GSM5685295 | HC35MTG | Control |
| GSM5685296 | HC03MTG | Control |
| GSM5685297 | HC07MTG | Control |
| GSM5685298 | HC37MTG | Control |

- Diagnosis comes only from the sample title. GEO records no sex, age, PMI, Braak stage, neuropathology or donor identifier for any sample.
- The numbering in the GEO titles (AD02, HC14, ...) is not the numbering of the paper's donors (HCF1, ADM1, ...), and nothing on GEO or in the paper links the two. The 12 libraries therefore cannot be matched to rows of the section 3 table, and the sex, age and neuropathology of each deposited library are not known from any record.

Which of the paper's datasets are in GSE188545:
- The single-nucleus data from the middle temporal gyrus are in GSE188545, but only for 12 of the 18 donors the paper analysed (6 AD, 6 control). Six of the paper's donors (3 AD, 3 control) are not deposited, and which six is not known.
- The published prefrontal cortex single-nucleus dataset the authors compared against (Mathys et al., Nature 2019) is held by the AMP-AD Knowledge Portal (Synapse), not in GSE188545, and is not provided.
- The genome-wide association data (Alzheimer's Disease Genetics Consortium, about 25,800 participants) are controlled-access and not provided.
- The GTEx v8 expression and eQTL resources and the Allen Institute human middle temporal gyrus atlas are public resources outside GSE188545 and are not provided.
- The in situ hybridisation validation cohort is imaging data and is not deposited.

## 6. Known structure and caveats in the data

- Only 12 of the 18 donors are in the deposit, so donor-level numbers (nuclei per type, proportions) will not match a count over all 18.
- Sex is not recorded in the deposit. The section 3 table gives each paper donor's sex but cannot be linked to the GEO samples, and the sex balance of the 12 deposited libraries is not known.
- Inspection of the deposited matrices shows one AD library with markedly lower genes and UMIs detected per nucleus than the other eleven. This is a property of the deposit; which paper donor that library comes from is not known.
- Libraries were prepared and sequenced per donor, so donor and library are confounded; any library-level technical variation is also donor-level variation.
- Donor ages range from the early 40s to the late 80s; several controls are much younger than most AD donors (four controls are under 51).
- Post-mortem interval ranges from 3 to 35 h and tends to be shorter in AD donors than in controls.
- Many donors carry co-pathology: cerebral amyloid angiopathy in all AD donors, cerebrovascular disease in AD and control donors, Lewy pathology in one AD donor, hippocampal TDP-43 in several AD donors.
- Nuclei suspensions from frozen brain carry ambient RNA released from lysed nuclei and cytoplasm, and droplet encapsulation produces some multiplets in proportion to loading.

## 7. Prior knowledge

Canonical markers of the major cell types of human cortex, as the field uses them (see for example Lake et al., Science 2016; Hodge et al., Nature 2019):
- Neurons: GRIN1, SNAP25, RBFOX3
- Excitatory neurons: SLC17A7, SATB2
- Inhibitory neurons: GAD1, GAD2
- Astrocytes: AQP4, GFAP, SLC1A2
- Microglia: CSF1R, P2RY12, CX3CR1
- Oligodendrocytes: MBP, PLP1, MOBP
- Oligodendrocyte precursor cells: PDGFRA, VCAN
- Endothelial cells: CLDN5, FLT1

Layer and subclass markers of human neocortical neurons, and a reference: the Allen Institute's human middle temporal gyrus single-nucleus atlas (Hodge et al., Nature 2019), generated with full-length (SMART-seq) sequencing, assigns excitatory and inhibitory neuron types to cortical layers and gives their marker genes. RORB marks excitatory neurons of layer 4 and adjacent layers; CUX2 marks upper-layer (2/3) excitatory neurons; inhibitory classes are marked by PVALB, SST, VIP, LAMP5 and ADARB2.

Selective neuronal vulnerability: in the entorhinal cortex, RORB-expressing excitatory neuron subpopulations are selectively depleted early in AD (Leng et al., Nat Neurosci 2021); this pattern was not detected in superior frontal gyrus or prefrontal cortex (Leng et al. 2021; Mathys et al., Nature 2019). Vulnerable populations therefore appear to differ by region.

Reactive astrocytes (Liddelow et al., Nature 2017): neuroinflammation induces two reactive astrocyte states first described in mouse: "A1", neuroinflammatory and neurotoxic, marked by complement C3; and "A2", proliferative and anti-inflammatory, marked by S100A10. A set of pan-reactive transcripts is induced in both states, including LCN2, STEAP4, S1PR3, TIMP1, HSPB1, CXCL10, CD44, OSMR, CP, SERPINA3, ASPG, VIM and GFAP.

Microglia and neuroinflammation: immune-receptor genes including TREM2, CR1 and CD33 are AD risk genes (reviewed in Chan et al., Nat Neurosci 2015; Carmona et al., Lancet Neurol 2018). Misfolded proteins engage pattern-recognition receptors on microglia and astrocytes and trigger an innate immune response. A microglial developmental index derived in mouse, applied to human healthy and AD datasets, suggested that male microglia are more developmentally mature than female microglia (Hanamsagar et al., Glia 2017).

Sex and AD genetics: APOE4 confers greater risk in women than in men (Farrer et al., JAMA 1997; Altmann et al., Ann Neurol 2014). Sex-stratified analyses have suggested larger effect sizes in women for BIN1, MS4A6A, DNAJA2 and FERMT2 and in men for FAM193B, C2orf47 and TYW5 (Fan et al., Brain 2020), and sex-specific loci GRID1, RIOK3, MCPH1 and ZBTB7C from family-based whole-genome data (Prokopenko et al., Sci Rep 2020).

In single-nucleus data from human cortex, neuronal nuclei carry more transcripts per nucleus than glial nuclei; microglia and endothelial cells are typically a few per cent of nuclei.

## 8. Reporting conventions

- Cell-type proportions should be reported per donor.
- Report findings for female and male donors separately wherever a sex-dependent claim is made, with the number of donors in each group.
