# Background: VPS10P domain receptor expression in human cerebral organoids

Source: Febbraro et al. (2023), Frontiers in Cell and Developmental Biology 11:1229584. DOI 10.3389/fcell.2023.1229584. Methods withheld.

## 1. Question and hypotheses

VPS10P domain receptors (SORLA, sortilin, SORCS1, SORCS2 and SORCS3) are intracellular sorting receptors whose genes are risk factors for psychiatric and neurodegenerative disease, including Alzheimer's disease and frontotemporal dementia. Most of what is known about where and when they are expressed in the brain comes from mouse models, and human and rodent receptor biology differ. The authors therefore asked whether human iPSC-derived cerebral organoids are a usable model for these receptors, and set out to describe the temporal and cell-type pattern of expression of each receptor gene as organoids develop and mature.

The authors state no formal hypotheses. Their working expectations were:

- that all five receptor genes would be expressed in cerebral organoids, because public expression databases report all of them in human cerebral cortex;
- that the individual receptors would differ from one another in when they are expressed during development and in which neural cell types, and that such differences could help to explain their different disease associations.

The single-cell RNA sequencing part of the study, which is the part this task covers, was done "to explore the cell-type specific expression of VPS10P domain receptors in cerebral organoids" at an early and a late stage of differentiation.

Deliverables that can be produced from the series you are given (the day-100 organoid, GSE233567):

1. The cell populations present in a mature (day-100) cerebral organoid, each with a biological identity (which are progenitors, which are neurons and of what kind, which are glial or other non-neuronal cells), and the evidence for each identity.
2. For each of the five receptor genes (SORL1, SORT1, SORCS1, SORCS2, SORCS3), which of those cell populations carry its transcripts at day 100 and at what relative level.
3. A statement, for each receptor, of how broad or how restricted its expression is across cell types in the mature organoid.

Deliverables that additionally need the day-21 series (GSE240153, a separate accession; see section 5):

4. How the cellular composition of the organoid differs between day 21 and day 100.
5. How the abundance and cell-type distribution of each receptor's transcripts differ between the early and the mature organoid.

## 2. Biological system

- Organism: human. All material derives from one induced pluripotent stem cell line, HMGUi001 (HMGUi001-A; BioSample SAMEA5696688), reprogrammed from fibroblasts of a Caucasian female donor. The line is wild type; no patient lines, gene edits or treatments are involved. The authors note that reliance on a single line is a caveat of the study.
- Model: unguided cerebral organoids, generated with a commercial cerebral organoid kit (StemCell Technologies 08570) by a protocol adapted from Lancaster et al. (2013, Nature 501:373) and Giandomenico et al. (2021, Nat. Protoc. 16:579). Timeline: seeding at day −1, embryoid-body formation from day 0, neural induction from day 5, expansion from day 7, transfer into Matrigel droplets and maturation on an orbital shaker from day 10, culture for up to 100 days.
- Stages: day 21 stands for early organoid development (onset of neurogenesis); day 100 stands for the mature organoid.
- The gene family: SORL1 encodes SORLA; SORT1 encodes sortilin; SORCS1, SORCS2 and SORCS3 encode the sortilin-related receptors CNS expressed 1 to 3. All are type-1 transmembrane receptors that sort cargo between the cell surface, endosomes and the trans-Golgi network (Hermey 2009, Cell. Mol. Life Sci. 66:2677; Malik and Willnow 2020, Trends Neurosci. 43:870).

## 3. Experimental design

Single-cell RNA sequencing was done at two time points, one library per time point, with no replicate libraries. Each library is a pool of several organoids.

| Sample | GEO series | Organoid age | Organoids pooled | Line | Libraries |
|---|---|---|---|---|---|
| Early organoid | GSE240153 | day 21 | 9 | HMGUi001 | 1 |
| Mature organoid | GSE233567 | day 100 | 5 | HMGUi001 | 1 |

The design was built for a descriptive comparison: which cell types are present at each stage, and in which of them each receptor gene is expressed. Day 21 was chosen as the early time point on the basis of the authors' bulk qRT-PCR time course of receptor transcripts (days 0, 7, 14, 21, 28, 60 and 100); day 100 was the latest stage they cultured.

The paper also contains wet-lab experiments on the same organoid cultures (qRT-PCR of lineage markers and receptor genes over the time course, western blots of membrane and soluble protein fractions, immunoprecipitation, and immunofluorescence with cell-type and organelle markers). These are not sequencing data, are not deposited, and are outside this task.

## 4. Sample preparation and sequencing

- Day 21 dissociation: nine organoids were washed in PBS and dissociated in TrypLE Express at 37 °C with repeated gentle pipetting; the reaction was stopped with medium, the suspension was passed through a 40 µm cell strainer, pelleted and washed once in PBS with 0.04 % BSA. Viability at the end was about 98 %.
- Day 100 dissociation: five organoids were cut in half with a needle and washed to remove dead cells from the core, cut into fragments, and dissociated in TrypLE Express at 37 °C in three rounds of 5 min, collecting released single cells after each round and discarding remaining fragments. Once passed through a 40 µm cell strainer, the suspension was typically 50 to 60 % viable; three rounds of pelleting and washing in PBS with 0.04 % BSA raised it to about 80 %. The authors describe this as a protocol they developed because mature organoids are large and have a necrotic core.
- No sorting or enrichment was applied; the libraries are of whole dissociated organoids (single cells, not nuclei).
- Library preparation: Chromium Next GEM Single Cell 3ʹ Reagent Kits v3.1 (Dual Index), Next GEM Chip G (10x Genomics). Suspensions were at 1,000 cells/µL; 8,000 cells were loaded per sample, with a targeted recovery of 5,000 cells.
- Sequencing: Illumina NovaSeq 6000, SP 100-cycle flow cell, about 400 million read pairs per sample. Sequencing was a service of the Department of Molecular Medicine (MOMA), Aarhus University Hospital; primary data processing was done by a commercial NGS service provider.

## 5. Data

Which of the paper's datasets are where:

- **GSE233567 (the series you are given)**: the day-100 organoid library, one sample. The collection's inspection note records this series only as "wild-type cerebral organoid, day 100, 1 sample"; it does not record the file format, the matrix dimensions, whether the counts are raw, or whether per-cell metadata accompany them. Establish from the files themselves which layer you are starting from (raw reads, a count matrix, or a processed object) and, for a count matrix, whether empty droplets have already been excluded.
- **GSE240153 (not part of what you are given)**: the day-21 organoid library from the same paper, one sample, deposited under its own accession. Deliverables 4 and 5 in section 1 cannot be produced without it.
- **Not public**: the qRT-PCR, western blot and imaging data ("available on reasonable request from the authors"). None is needed for the deliverables.

If any file in the deposit carries per-cell annotations beyond the counts themselves, those are the authors' output: do not use them, and work from the counts.

Sample-level metadata amount to the time point alone: one library, one line, one age. There are no donor, sex, batch or treatment variables to model within GSE233567.

## 6. Known structure and caveats in the data

- One library per time point. Organoid age is therefore completely confounded with library, with dissociation protocol (the two stages were dissociated differently, section 4) and with any difference in sequencing run. There is no replication from which to estimate variability between organoid batches.
- Each library pools several organoids (nine at day 21, five at day 100) that cannot be told apart; organoid-to-organoid variability is not resolvable.
- Cell quality differs between the stages. The day-21 suspension was about 98 % viable. The day-100 suspension came from tissue with a necrotic core, was 50 to 60 % viable once strained and about 80 % viable at loading after repeated washes, so a larger share of damaged or dying cells and of free RNA from lysed cells is to be expected in the day-100 library.
- 8,000 cells were loaded per sample on a 10x Chromium v3.1 chip; some droplets will contain more than one cell at the rate expected for that loading.
- Cerebral organoids of this kind are neuroectodermal and inherently lack microglia, so the organoid cannot report on receptor expression in that cell type.
- All data come from a single iPSC line from one female donor.

## 7. Prior knowledge

Disease genetics and known expression of the receptors (from the paper's Introduction):

- SORCS1, SORCS2 and SORCS3 are risk genes for bipolar disorder, attention deficit hyperactivity disorder, autism and schizophrenia (Baum et al. 2008; Christoforou et al. 2011; Lionel et al. 2011; Alemany et al. 2015). SORL1 and SORT1 are genetically associated with Alzheimer's disease (Rogaeva et al. 2007; Lambert et al. 2013; Bellenguez et al. 2022) and frontotemporal dementia (Carrasquillo et al. 2010).
- Immunohistology of adult human brain has shown SORLA and sortilin in neurons of frontal cortex and hippocampus (Scherzer et al. 2004; Offe et al. 2006; Xu et al. 2019) and SORCS2 in cortical neurons and astrocytes (Malik et al. 2020).
- SORL1 is expressed in human microglia (Nott et al. 2019), with relatively little expression in mouse microglia (Gosselin et al. 2017; Hansen et al. 2018).
- Public databases report expression of all five receptor genes in human cerebral cortex (Human Protein Atlas) and in mouse brain (Mouse Genome Informatics).
- Receptor biology differs between human and rodent in several documented respects, which is the reason for wanting a human model (Malik and Willnow 2020; Salasova et al. 2022).

Lineage and cell-type marker genes:

| Identity | Markers |
|---|---|
| Pluripotent stem cells | NANOG, POU5F1 (OCT4) |
| Early telencephalic neural progenitors | PAX6, SOX2, NES (nestin) |
| Forebrain | FOXG1 |
| Proliferating cells | MKI67 (KI67) |
| Cortical neurogenesis (intermediate progenitors) | EOMES (TBR2) |
| Pan-neuronal | TUBB3 (β-tubulin III), MAP2 |
| Glutamatergic neurons | SLC17A6 (VGLUT2) |
| Deep-layer cortical neurons (layers V and VI) | BCL11B (CTIP2), TBR1 |
| Synapses | SYP (pre-synaptic), DLG4 (PSD95, post-synaptic) |
| Neuroepithelial / glial | S100B |
| Astrocytes | GFAP |
| Oligodendrocyte lineage | OLIG2 |

Reference single-cell resources for human cortical development and for cerebral organoids exist and are cited by the authors: Camp et al. (2015, PNAS 112:15672; cerebral organoids compared with fetal neocortex), Eze et al. (2021, Nat. Neurosci. 24:584; early human brain development), Fleck et al. (2021, Cell Stem Cell 28:1148; cerebral organoids) and Ziffra et al. (2021, Nature 598:205; human cortical development).

Expected course of organoid differentiation, as known from the protocol literature: loss of pluripotency markers and induction of early telencephalic and forebrain genes, followed by neuronal and then glial differentiation in the order seen in the developing brain (Lancaster et al. 2013; Giandomenico et al. 2021).

## 8. Reporting conventions

- Use HGNC gene symbols and keep gene and protein names apart: SORL1 is the gene for SORLA, SORT1 the gene for sortilin.
- Report receptor expression for all five genes, whatever their level, per cell population and per organoid age.
- With one library per age, state plainly that differences between ages are descriptive and unreplicated.
