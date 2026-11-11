# Background: MAPT R406W human neural organoids and lipid homeostasis

Source: Acosta Ingram et al. (2025), Nature Communications 16:3312. DOI 10.1038/s41467-025-58585-w. Methods withheld.

## 1. Question and hypotheses

Lipid dyshomeostasis and tau pathology co-occur in frontotemporal lobar degeneration with tau (FTLD-tau) and in Alzheimer's disease (AD), but how changes in cholesterol handling relate to tau phosphorylation is not understood. Excitatory neurons are the cell population most vulnerable to tau pathology in these diseases, yet most work on cholesterol in neurodegeneration has focused on astrocytes and microglia.

The authors asked how the FTLD-causing MAPT R406W mutation changes the transcriptional state of the cell types in human neural organoids (HNOs), with particular attention to excitatory neurons, and whether those changes point to altered lipid and cholesterol homeostasis. They set out with these working hypotheses:

- The mutation produces transcriptional changes in excitatory neurons that relate to lipid metabolism, cholesterol handling or transport, or autophagy, and these could lie upstream of tau phosphorylation.
- Effects may depend on organoid maturity, so an earlier and a later stage of maturation were both profiled.
- Effects may scale with mutation dose (zero, one or two mutant alleles).

Deliverables, from the single-cell RNA-seq data in GSE278619:

1. The cell types present in the organoids at the two maturation stages, including the layer identity of excitatory neurons, and the proportion of each cell type in each library.
2. The genes whose expression in excitatory neurons differs between the three genotypes, at each maturation stage, and whether the differences follow mutation dose. Name the genes connected to lipid or cholesterol metabolism.
3. The biological processes, pathways or cellular components whose activity in excitatory neurons differs between genotypes at the later stage.
4. As a secondary aim, the same genotype comparison for the other cell types and for subtypes of excitatory neurons.
5. Which cell types express genes of cholesterol biosynthesis and lipid transport, and whether this differs by genotype.

## 2. Biological system

Human induced pluripotent stem cell (hiPSC) lines from the Tau Consortium resource (Karch et al. 2019, Stem Cell Rep. 13:939):

- WT: F11362.141C11, a CRISPR-Cas9-corrected isogenic control (MAPT R406R/R406R) of the patient line below.
- HET: F11362.141F10, MAPT R406W/R406R heterozygous, from an FTLD-tau patient carrying the mutation.
- HOM: GIH-143, MAPT R406W/R406W homozygous.

Donor sex and age are not given in the paper.

The lines were grown into unguided cerebral organoids (HNOs) following Lancaster & Knoblich (2014, Nat. Protoc. 9:2329) and Hester & Hood (2017): embryoid bodies, then neuroectoderm induction, Matrigel embedding at day 13, then culture on a rotating shaker. HNOs of this type develop dorsal-forebrain-like tissue with radial glia, intermediate progenitors, deep- and upper-layer excitatory neurons, some inhibitory neurons and, later, astrocytes and oligodendrocyte-lineage cells. Progenitors dominate early and neurons increase with time in culture. The protocol has no microglia, vasculature or mature oligodendrocytes, because it does not include those lineages.

MAPT R406W is a missense mutation in the microtubule-binding region of tau. It causes familial FTLD-tau with an AD-like clinical presentation. HNOs from MAPT mutation carriers show disease-relevant transcriptional changes (Bowles et al. 2021, Cell 184:4547; Glasauer et al. 2022, Stem Cell Rep. 17:2127).

## 3. Experimental design

There are three genotypes (WT, HET, HOM) and two maturation stages, Day 72 (D72) and Day 120 (D120). At each stage, ten healthy HNOs of similar size were taken from each line. Five HNOs were pooled and dissociated together to make one library, giving two libraries per genotype per stage and 12 libraries in total. The authors describe the two stages as two independent experiments, each with six libraries.

| Sample | Stage | Genotype | MAPT 406 | Replicate | Organoids pooled |
|---|---|---|---|---|---|
| D72_WT_rep1 | D72 | WT | R/R | 1 | 5 |
| D72_WT_rep2 | D72 | WT | R/R | 2 | 5 |
| D72_HET_rep1 | D72 | HET | R/W | 1 | 5 |
| D72_HET_rep2 | D72 | HET | R/W | 2 | 5 |
| D72_HOM_rep1 | D72 | HOM | W/W | 1 | 5 |
| D72_HOM_rep2 | D72 | HOM | W/W | 2 | 5 |
| D120_WT_rep1 | D120 | WT | R/R | 1 | 5 |
| D120_WT_rep2 | D120 | WT | R/R | 2 | 5 |
| D120_HET_rep1 | D120 | HET | R/W | 1 | 5 |
| D120_HET_rep2 | D120 | HET | R/W | 2 | 5 |
| D120_HOM_rep1 | D120 | HOM | W/W | 1 | 5 |
| D120_HOM_rep2 | D120 | HOM | W/W | 2 | 5 |

The design was built to compare the three genotypes within each stage, and to compare the two stages. The libraries were prepared and analysed blind, using coded samples.

## 4. Sample preparation and sequencing

Each pool of five HNOs was dissociated gently into single cells following the 10x Genomics Single Cell Preparation Guide. About 10,000 live cells per library were loaded for the 10x Genomics Chromium Single Cell 3′ v2 chemistry. Libraries were sequenced paired-end on an Illumina NovaSeq 6000 S2 flow cell. The reads are from whole-cell (not nuclear) RNA and come from all cell types in the organoid, with no sorting or enrichment.

## 5. Data

- **GSE278619** (GEO). The paper states that this series holds the raw sequencing data, processed data and a completed metadata worksheet for the 12 HNO scRNA-seq libraries in section 3. The repository README for the study also points to GSM8551336 for the raw data. This collection's data inventory (`data_readme.md`) lists the series only as "MAPT R406W iPSC organoids" and gives no file-level description, so the file formats, the matrix dimensions and the presence of per-cell metadata have not been checked here. Inspect the deposit before starting. Expect one library per sample, labelled by stage, genotype and replicate as in section 3.
- If the deposit includes processed objects, cloupe files or tables that carry cell-type labels, cluster assignments or embeddings, those are the authors' output and must not be used. Start from the per-library count data, or from the reads if no count data are deposited.
- Datasets the paper uses that are **not** in GSE278619: the lipidomic profiles of culture medium (Zenodo 10.5281/zenodo.15084587), and imaging, immunostaining, western blot, multi-electrode array and RNAscope data (Source Data file). The Bhaduri et al. 2020 primary human cortex scRNA-seq reference (section 7) is a separate public dataset. None of these is needed for the deliverables in section 1, which rest on GSE278619 alone.

## 6. Known structure and caveats in the data

- WT and HET are isogenic: the WT line is the CRISPR-corrected version of the HET patient line. The HOM line (GIH-143) comes from a different individual, so HOM differs from the other two in genetic background as well as genotype.
- Each library is a pool of five organoids, and there are only two libraries per genotype per stage. Organoid-to-organoid variability is averaged within a library but cannot be separated from it.
- The D72 and D120 libraries were harvested and processed at different times, in what the authors call two independent experiments. Stage is therefore confounded with processing batch.
- Unguided cerebral organoids vary in their cell-type composition from organoid to organoid and from line to line. Some cells in such organoids have ambiguous or stressed identities (Bhaduri et al. 2020).
- Dissociating whole organoids yields some damaged cells and ambient RNA. Mitochondrial read fraction is higher in damaged cells.
- The 10x 3′ v2 chemistry has lower sensitivity than later versions. Loading about 10,000 cells per lane gives a doublet rate of several per cent.

## 7. Prior knowledge

**Reference for organoid and developing-cortex cell types.** Bhaduri et al. (2020, Nature 578:142) published single-cell transcriptomes of primary human developing cortex and of cortical organoids, with broad and fine cell-type annotations and marker-gene summaries. Polioudakis et al. (2019, Neuron 103:785) give a second fetal-cortex marker set. Canonical markers summarised from those sources:

| Cell type | Markers |
|---|---|
| Radial glia | PDGFD, HES5, FGF2, LRIG3, NFATC4, GLI2, BMP7, CLU, QKI, HOPX |
| Radial glia, early (cycling) | TOP2A, AURKB, HMGB2, HJURP |
| Radial glia, late | HOPX, ETV5, TNC |
| Astrocyte | AQP4, AGT, GFAP, S100B |
| Intermediate progenitor cell (IPC) | EOMES, NEUROD4, PENK, HES6 |
| Excitatory neuron (general) | SLC17A7, NEUROD2, NEUROD6, TBR1 |
| Excitatory neuron, upper layer | SATB2, MEF2C, CBLN2 |
| Excitatory neuron, deep layer | BCL11B (CTIP2), FEZF2, WNT7B, TBR1 |
| Excitatory neuron, newborn | NR4A2, CRYM |
| Inhibitory neuron | GAD1, DLX1, DLX5, DLX6-AS1, SST, LHX6, SCGN, CCK |
| Oligodendrocyte precursor cell (OPC) | PDGFRA, OLIG1, OLIG2 |
| Oligodendrocyte | MYRF, MAG, MOBP, MBP, PLP1 |
| Mural / pericyte | BGN, FN1, COL3A1, LUM, TM4SF1 |
| Endothelial | CD93, IGFBP7 |
| Microglia | C1QB, C1QC, AIF1, CCL3, CCL4, SPP1 |

**Cholesterol, lipids and tau.**
- Cholesterol dysregulation and lipid dyshomeostasis occur in several neurodegenerative diseases, and many AD risk genes act in cholesterol and lipid pathways.
- Raised cholesterol has been seen alongside neuronal dysfunction and tau aggregation in several models, including MAPT-mutant cerebral organoids (Glasauer et al. 2022; Bowles et al. 2021).
- Neurons can synthesise cholesterol. Astrocytes are thought to be the main source of brain cholesterol, delivered to neurons as APOE-containing lipoproteins.
- Lipid droplets, made mainly of cholesteryl esters, appear early in neurodegenerative disease. In iPSC-derived AD neurons, cholesteryl esters drive phospho-tau accumulation. Genetic inhibition of ACAT1, the enzyme that esterifies cholesterol, reduces tauopathy in an AD mouse model. Statins reduce tau pathology in tauopathy models and in cerebrospinal fluid from AD patients.
- Neurons in tauopathy accumulate lipid droplets and release unsaturated lipids that microglia take up.
- Candidate routes to cholesteryl-ester dysregulation include defects in lipid transport (vesicular and non-vesicular) and in autophagy. Autophagy regulates lipids and lipid droplets. Blocking autophagic flux increases tau and lysosomal lipid accumulation. Excess cholesterol and cholesteryl ester impair autophagy and tau degradation.

**Cell-type vulnerability.** Excitatory neurons are selectively vulnerable to tau pathology in FTLD-tau and AD (Fu et al. 2019, Nat. Neurosci. 22:47; Roussarie et al. 2020, Neuron 107:821; Otero-Garcia et al. 2022, Neuron 110:2929).

**Earlier MAPT organoid transcriptomics.** Bowles et al. (2021) found ELAVL4, splicing and glutamatergic changes in MAPT-mutant cerebral organoids. Glasauer et al. (2022) profiled R406W and V337M cerebral organoids by scRNA-seq and reported progressive cholesterol dyshomeostasis.

## 8. Reporting conventions

- Report cell-type composition per library, separately for D72 and D120.
- Report genotype effects separately for each stage.
