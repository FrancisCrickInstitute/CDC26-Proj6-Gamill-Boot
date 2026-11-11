# Background: Molecular signatures underlying neurofibrillary tangle susceptibility in Alzheimer's disease

Source: Otero-Garcia et al. (2022), Neuron 110, 2929-2948. DOI 10.1016/j.neuron.2022.06.021. Methods withheld.

## 1. Question and hypotheses

Alzheimer's disease (AD) pathology is defined by amyloid-beta plaques and by intracellular aggregates of hyperphosphorylated tau, the neurofibrillary tangles (NFTs). Tangles track cognitive decline, regional atrophy and neuronal and synaptic loss, so they have largely been viewed as pathogenic. Whether tau aggregation is toxic or protective for the neuron that carries it (a main driver of neurodegeneration, or part of a homeostatic response to cellular injury) is unresolved. The molecular signatures that distinguish aggregation-prone from aggregation-resistant cell states are unknown, because profiling of isolated nuclei cannot tell a neuron with a cytoplasmic aggregate from one without.

The authors developed a way to isolate single neuronal cell bodies (somas) with and without tangles from the same piece of frozen human cortex and to profile their transcriptomes one soma at a time. Their questions were:

- Which neuronal subtypes of the prefrontal cortex form tangles in end-stage AD, and how much more often than other subtypes?
- Within a given neuronal subtype, what distinguishes the transcriptome of a tangle-bearing neuron from that of a neighbouring tangle-free neuron of the same donor? Which of these differences are common to all susceptible subtypes and which are particular to one subtype?
- Are the neuronal subtypes that are prone to tangles also the ones that are lost in AD? The reasoning set out by the authors: the prefrontal cortex shows atrophy and neuronal loss at Braak stage VI; if tangles were a primary driver of toxicity and death, the subtypes that most often carry them should be relatively depleted in AD cortex compared with control cortex.
- Which transcriptional changes are specific to tangle-bearing neurons, and which are found in AD neurons whether or not they carry a tangle?

Hypotheses and expectations stated before the analysis: tangle formation is selective for particular neuronal populations (earlier histology points to excitatory projection neurons rather than GABAergic interneurons); candidate processes linked to tau by earlier work include axonal transport and microtubule-related pathways, synaptic function, the cellular stress response including the heat-shock response, autophagy and neuroinflammation.

Deliverables, all from the data described in section 5:

1. The neuronal populations present among sorted somas from AD prefrontal cortex and from control prefrontal cortex, named by their marker genes and, where possible, their cortical layer.
2. For each neuronal population in AD cortex, its relative propensity to carry tangles: the share of tangle-bearing somas, and an estimate of the proportion of that population's neurons that carry a tangle in tissue.
3. For each population with enough tangle-bearing somas, the genes whose expression differs between tangle-bearing and tangle-free somas; which of those genes are shared across populations and which are population-specific; and the biological processes they represent.
4. Whether the neuronal composition of AD cortex differs from that of control cortex, population by population, read as relative susceptibility to death, and how that relates to the propensity to carry tangles.
5. A three-group comparison (control neurons, AD tangle-free neurons, AD tangle-bearing neurons) within each population that separates changes associated with tangles from changes associated with AD irrespective of tangles, at the level of genes and of biological processes.

## 2. Biological system

- Organism: human, post-mortem.
- Tissue: grey matter of the dorsolateral prefrontal cortex, Brodmann area 9 (BA9), fresh-frozen. White matter and leptomeninges were dissected away. Each sample was cut to give an equal representation of all cortical layers.
- Condition: AD donors died with dementia and had a neuropathological diagnosis of Alzheimer's disease neuropathological change, Braak stage VI and NIA-AA ABC score A3B3C3 (Braak and Braak, 1991; Hyman et al., 2012). No neocortical Lewy body pathology was present. Control donors were cognitively normal, Braak stage 0 to II.
- Cells profiled: neuronal somas. Tangle-bearing somas were identified with the AT8 antibody (phospho-tau Ser202/Thr205), which labels both pretangles and mature tangles. Neuronal somas were identified with an antibody to the cytoplasmic and dendritic protein MAP2.
- Known biology: in neocortex, plaques build up years before cognitive deficits; tangles appear later and progress in parallel with cognitive decline (Braak and Del Tredici, 2015; Nelson et al., 2012). Regions and neurons known to be susceptible to tau pathology include hippocampal CA1, entorhinal cortex layer 2 and neocortical layer 2-3 and layer 5 pyramidal neurons (Hof et al., 1990; Gomez-Isla et al., 1996; Bussiere et al., 2003a). Excitatory projection neurons are more susceptible than GABAergic inhibitory neurons (Hof et al., 1991, 1993; Saiz-Sanchez et al., 2015; Fu et al., 2019). BA9 shows atrophy and neuronal loss at Braak stage VI (Bussiere et al., 2003b).

## 3. Experimental design

Three groups of sorted somas from 16 donors:

- AD, tangle-bearing (AT8-positive): 8 donors.
- AD, tangle-free (MAP2-positive, AT8-negative): the same 8 donors. The two fractions of a donor were sorted from the same homogenate in the same session, so the design is paired within donor.
- Control (MAP2-positive): 8 cognitively normal donors.

The design was built for three comparisons: tangle-bearing against tangle-free somas within AD donors (paired); AD against control donors (unpaired); and the three groups against one another.

Donor table (from the paper's Table S1; all samples BA9):

| Donor | Group | Age | Sex | PMI (h) | RIN | Brain weight (g) | NIA-AA score | Braak stage | Other pathology |
|---|---|---|---|---|---|---|---|---|---|
| 1 | AD | 93 | F | 4 | 6.5 | 1,150 | A3B3C3 | VI | cerebrovascular disease |
| 2 | AD | 79 | F | 19.5 | 7.0 | 1,270 | A3B3C3 | VI | none |
| 3 | AD | 81 | M | 16 | 6.5 | 1,360 | A3B3C3 | VI | none |
| 4 | AD | 57 | M | 14 | 6.8 | 1,160 | A3B3C3 | VI | none |
| 5 | AD | 81 | F | 24 | 6.1 | 960 | A3B3C3 | VI | none |
| 6 | AD | 73 | F | 13 | 5.7 | 1,300 | A3B3C3 | VI | none |
| 7 | AD | 89 | F | 1 | 6.5 | 1,130 | A3B3C3 | VI | cerebrovascular disease |
| 8 | AD | 62 | M | 11 | 6.6 | 1,250 | A3B3C3 | VI | none |
| 9 | Control | 61 | M | 19.5 | 6.5 | 1,480 | A0B1C0 | II | none |
| 10 | Control | 67 | F | 11.8 | 7.8 | 970 | A1B1C0 | II | none |
| 11 | Control | 87 | M | 9.3 | 7.5 | 1,040 | A0B1C0 | II | none |
| 12 | Control | 67 | F | 33 | 6.6 | 1,160 | A0B0C0 | 0 | none |
| 13 | Control | 72 | M | 16.4 | 6.4 | N/A | A0B1C0 | I | none |
| 14 | Control | 66 | M | 11.2 | 7.1 | N/A | A0B1C0 | I | none |
| 15 | Control | 68 | F | 19.2 | 6.8 | N/A | A0B1C0 | II | none |
| 16 | Control | 71 | M | 24.9 | 6.5 | N/A | A0B0C0 | 0 | none |

Donors 4, 6 and 8 had early-onset dementia. Donors 1 and 7 had cerebrovascular disease (atherosclerosis, arteriosclerosis, rare remote lacunar infarcts); the sampled cortex was checked histologically to be free of infarcts. Each AD donor contributed one tangle-bearing and one tangle-free sorted fraction; each control donor contributed one MAP2-positive fraction.

## 4. Sample preparation and sequencing

- Dissociation: about 200 mg of cortex per experiment, chopped and homogenised mechanically in a Potter-Elvehjem tissue grinder with a wide pestle-to-tube clearance (0.1-0.15 mm), without enzymes and without detergent, so that cell bodies rather than bare nuclei are released. Homogenates were passed through a 100-micrometre cell strainer and cleaned on an iodixanol density gradient. Good preparations were a suspension of single somas and naked nuclei; somas with a reasonably preserved cell body made up 20-50% of events.
- Staining: AT8 (tau aggregates), MAP2 (neuronal cytoplasm) and a nucleic-acid dye (SYTOX green).
- Sorting: gates were set, in order, on scatter (permissive, discarding the smallest and largest particles), on the nucleic-acid dye (single nucleated events, excluding clumps and anucleate fragments), then on MAP2 against AT8. From AD brains two populations were collected: AT8-positive events, whether MAP2-positive or MAP2-negative, and MAP2-positive AT8-negative somas. From control brains MAP2-positive somas were collected. MAP2-negative events (non-neuronal cells and naked neuronal nuclei) were otherwise excluded. Yield per sample was 1,600 to 37,000 events for the AT8-positive fraction and over 300,000 for the MAP2-positive fraction. Sorting was done on a BD FACSAria II at one site or a Sony SH800S at another; the paper does not say which samples were sorted where.
- Antibody choice: AT8-sorted events overlapped by about 82% with events positive for T22 (oligomeric tau, enriched in pretangles) and by about 89% with events positive for PHF1 (phospho-Ser396, enriched in mature and ghost tangles).
- Library preparation: 10x Genomics Chromium Single Cell 3' assay, v2 or v3 chemistry. The paper does not tabulate which library used which chemistry. Between 1,400 and 11,000 somas were loaded per channel, aiming at up to about 5,000 captured cells per sample at an expected capture efficiency of about 40%.
- Sequencing: paired-end on an Illumina NovaSeq 6000, to about 72,000 reads per cell (sequencing saturation about 85%). All libraries from the AD donors were pooled and sequenced together in a single run.
- Histology on the same tissue blocks (immunostaining for phospho-tau and NeuN, 8 AD donors): tangles were present in 6.3% +/- 1.15% of all neurons. By layer: layers 2-3, 8.94% +/- 1.52%; layer 4, 1.75% +/- 1.03%; layer 5, 8.86% +/- 1.56%; layer 6, 3.03% +/- 0.96% (mean +/- SD).

## 5. Data

What the agent is given: the GEO series GSE129308, and nothing else.

- Contents: 27 files, one per sequencing library, each a 10x Genomics HDF5 feature-barcode matrix of unique-molecule counts. Human genes, 33,694 gene features per matrix. Together the matrices hold 140,085 barcodes (about 5,200 per library on average).
- State: integer counts. The barcode totals indicate that each matrix is already restricted to the barcodes called as cell-containing by the vendor's standard processing. Nothing further has been done to them: no quality control, no normalised values, no per-cell metadata, no low-dimensional coordinates and no cell-type labels are deposited. The starting layer is therefore the per-library count matrices.
- Sample-level metadata on GEO: age, sex, post-mortem interval, RIN, Braak stage and ABC score for each library; the sample titles identify donor and sorted fraction. The donor table in section 3 gives the same variables from the paper.
- The paper's design accounts for 24 libraries (8 AD tangle-bearing, 8 AD tangle-free, 8 control). The deposit holds 27. Which donor and sorted fraction each library belongs to, and what the three additional libraries are, must be read from the GEO sample records; this was not established when this file was written.
- Raw reads are not among the files provided. The reference genome and gene annotation used to produce the matrices are not stated in the files described here beyond the number of gene features.

Other datasets the paper used, and where they sit:

| Dataset | In GSE129308? | Where |
|---|---|---|
| AD tangle-bearing and tangle-free somas, BA9, 8 donors | Yes | GSE129308 |
| Control MAP2-positive somas, BA9, 8 donors | Yes | GSE129308 |
| Pilot comparison of sorted somas (MAP2), sorted neuronal nuclei (NeuN) and unsorted nuclei from BA9 of 4 healthy donors | Not established; treat as not provided | The nuclei libraries are not known to be in GSE129308 |
| Published AD prefrontal-cortex single-nucleus dataset, 48 donors (Mathys et al., 2019) | No | Synapse syn18485175, controlled access |
| Published AD entorhinal and superior-frontal single-nucleus dataset (Leng et al., 2021) | No | CELLxGENE collection of Leng et al.; GEO GSE147528 |
| Other external bulk-tissue and regulatory-genomics resources | No | External resources, some licensed |
| Histology and western blots | No | Not deposited; the tangle densities from histology are given in section 4 |

The deliverables in section 1 use only the first two rows. The authors' comparison of soma and nucleus preparations and their work with the published datasets and other external resources rely on data outside GSE129308 and are outside the scope of this task.

The authors also host an interactive, annotated version of their data on a public browser. It carries the authors' cell-type labels and is their output; it must not be consulted or used.

## 6. Known structure and caveats in the data

- Sorting enriches tangle-bearing somas. The ratio of tangle-bearing to tangle-free somas in the sequencing data is set by the sort and by how many cells were loaded, not by the prevalence of tangles in tissue. The prevalence in tissue, from histology on the same blocks, is in section 4.
- The number of sorted tangle-bearing somas differed more than twenty-fold between donors (1,600 to 37,000), so library sizes in cells are unequal between donors and between the two fractions of a donor.
- The AT8-positive gate did not require MAP2. The tangle-bearing fraction can therefore contain non-neuronal events carrying tau and events without a preserved neuronal cell body. The MAP2-positive gate is expected to remove most, not all, non-neuronal cells; some glia are expected in every fraction.
- Tissue was frozen. Freezing and thawing disrupt cell membranes, so soma preparations retain mainly nuclear transcripts with a variable remnant of cytoplasm. Fifty to eighty per cent of a neuron's transcripts are estimated to be cytoplasmic (Bakken et al., 2018; Grindberg et al., 2013). Variable cytoplasmic content may bias transcript quantification and cell recovery.
- Two library chemistries (v2 and v3) are present across the libraries.
- All AD libraries were sequenced together in one run. The paper does not say how the control libraries were sequenced relative to the AD libraries, so disease status may be confounded with processing batch.
- Sorting was done on two instruments at two sites.
- Sex is not balanced between groups: AD, 5 female and 3 male; control, 3 female and 5 male.
- Age, post-mortem interval and RIN by group (mean +/- SD): age 76.9 +/- 12.4 years (AD) and 69.9 +/- 7.7 (control); post-mortem interval 12.8 +/- 7.6 h and 18.2 +/- 7.9 h; RIN 6.5 +/- 0.4 and 6.9 +/- 0.5. RIN ranged from 5.7 to 7.8, post-mortem interval from 1 to 33 h.
- Three AD donors had early-onset dementia and two had cerebrovascular disease (section 3).
- Control donors are not free of tau: six of eight are Braak stage I or II, and one has a low amyloid score (A1).
- The tangle-bearing and tangle-free fractions of one donor share genetics, sex, age, comorbidities, medication and agonal state; AD and control donors do not.

## 7. Prior knowledge

Cell types and markers of human neocortex, as established by earlier single-nucleus studies (Lake et al., 2016; Hodge et al., 2019; Mathys et al., 2019):

- Excitatory (glutamatergic) neurons express SLC17A7; inhibitory (GABAergic) neurons express GAD1 and GAD2.
- Excitatory neurons fall into populations with laminar identities, told apart by marker genes described in the reference taxonomies (Hodge et al., 2019).
- Inhibitory neurons fall into two major classes by developmental origin: medial ganglionic eminence-derived (LHX6-expressing; PVALB and SST types) and caudal ganglionic eminence-derived (ADARB2-expressing; LAMP5 and VIP types) (Hodge et al., 2019).
- Non-neuronal cells of cortex (astrocytes, oligodendrocytes, oligodendrocyte precursors, microglia, endothelial cells) have well-established markers in the same references.
- Reference taxonomies exist for human cortex: the Allen Institute middle-temporal-gyrus taxonomy (Hodge et al., 2019) and the AD prefrontal-cortex dataset of Mathys et al. (2019). Neither is provided here.

Single-nucleus and whole-cell profiling:

- Nuclear and whole-cell transcriptomes are highly concordant for cell-type identification (Bakken et al., 2018; Grindberg et al., 2013; Lake et al., 2017). Nuclear preparations carry a high fraction of intronic reads (Bakken et al., 2018).
- Single-nucleus profiling of frozen AD brain has reported shared and cell-type-specific expression changes, sex-biased responses and candidate drivers of progression (Del-Aguila et al., 2019; Grubman et al., 2019; Mathys et al., 2019; Leng et al., 2021).
- Laser-capture microdissection has profiled individual tangle-bearing cells at low throughput (Dunckley et al., 2006; Tagliafierro et al., 2016).

Tau pathology:

- Hyperphosphorylated tau appears to contribute to neurodegeneration by disrupting axonal transport and synaptic function, by affecting the cellular stress response and by promoting neuroinflammation (Busche et al., 2019; Malpetti et al., 2020; Sherman et al., 2016; Zhou et al., 2017). Pathological tau may spread through synapses (Franzmeier et al., 2019; Gibbons et al., 2019; Vogel et al., 2020).
- Whether tau aggregation is toxic or protective remains unclear (Ittner et al., 2016; Kuchibhotla et al., 2014; Lewis and Dickson, 2016; Wang and Mandelkow, 2016).
- Bulk expression and network studies suggested vulnerability of microtubule-related pathways (Roussarie et al., 2020), the heat-shock response and autophagy (Fu et al., 2019).
- Regional neuronal loss in AD is early and substantial in entorhinal cortex and hippocampal CA1 (Gomez-Isla et al., 1996); in BA9, atrophy and neuronal loss are reported at Braak stage VI (Bussiere et al., 2003b).

## 8. Reporting conventions

- Proportions of neuronal populations are reported with the denominator stated.
- The tangle-bearing and tangle-free fractions come from the same donors; AD and control somas come from different donors.
- Gene-level comparisons are reported within a neuronal population, with the number of somas in each group.
- Populations are named by their marker genes, so that they can be matched to those of other studies.
