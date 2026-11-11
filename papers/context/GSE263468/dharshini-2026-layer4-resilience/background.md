# Background: Molecular signatures of resilience in neocortical layer 4 neurons in Alzheimer's disease

Source: Dharshini et al. (2026), Nature Communications 17:2223. DOI 10.1038/s41467-026-68920-4. Methods withheld.

## 1. Question and hypotheses

Selective neuronal vulnerability is a hallmark of Alzheimer's disease (AD): some neuronal types are lost early, while others, living in similar surroundings, persist even at end stage. Much less is known about the resilient types than the vulnerable ones. The authors asked which neocortical neuronal populations are preserved as AD pathology advances, and what molecular programmes distinguish them from populations that are lost.

The study uses the anatomical progression of AD through the neocortex. Tau tangles and neurodegeneration begin in association cortices and reach primary sensory cortices only at the last stage. The design therefore compares two early-affected association regions (prefrontal cortex, Brodmann area 9; precuneus, BA7) with a late-affected primary region (primary visual cortex, BA17), in donors spanning the full range of pathology. Layer 4 (L4, the internal granular layer) is much thicker in primary sensory cortex than in association cortex, and in BA17 it carries amyloid plaques but little tangle pathology even at Braak stage VI. It has therefore long been regarded as a resilient layer.

Hypotheses the authors set out with:

- Excitatory neurons of L4 are relatively resilient to AD, and this holds across neocortical regions, not only in BA17.
- Because the disease reaches BA17 later than BA9, gene-expression changes in BA17 at late stages should resemble those seen in BA9 at early stages.

Deliverables, all from the single-nucleus data in GSE263468:

1. The major cell types of the three regions, and a fine-grained taxonomy of excitatory and inhibitory neuronal subtypes that can be recognised consistently in all three regions, each characterised by a small set of marker genes and assigned to a cortical layer.
2. Differences in subtype abundance between association and primary visual cortex.
3. The excitatory subtypes of L4 and the genes that mark them, including how they differ between BA9 and BA17.
4. How the relative abundance of each neuronal subtype changes with pathology group, separately in BA9 and in BA17; which subtypes are preserved and which are lost.
5. Gene-expression changes within each excitatory subtype at early and at late stages of pathology progression, in BA9 and in BA17.
6. Which of those changes are shared across regions and stages, and the biological processes they represent.
7. The genes, gene co-expression programmes and pathways that distinguish L4 excitatory populations from a prototypically vulnerable layer 2/3 population, and one or more candidate resilience genes for experimental follow-up.

Glial cell states are characterised as a secondary deliverable.

## 2. Biological system

Human post-mortem neocortex, adult and aged donors (age 52 to 111). Tissue is grey matter from three regions: dorsolateral prefrontal cortex (BA9), precuneus (BA7) and primary visual (striate) cortex (BA17).

Relevant biology:

- The neocortex has six layers, but their relative thickness varies between areas. L4 is expanded in primary sensory areas, while L2/3 and L5 are relatively larger in association cortex. L4 occupies about 38 % of the cortical ribbon in BA17 and about 8.6 % in BA9 (refs 13–19 of the paper). In BA17 L4 contains the stria (line) of Gennari, a band of myelinated fibres.
- L4 neurons are small granular neurons, the main postsynaptic targets of thalamic sensory nuclei, projecting locally or to nearby cortex.
- AD tangle pathology spreads from association to primary cortices (Braak staging); BA17 is affected only at Braak VI. L4 has a lower tangle burden than other layers but does carry amyloid plaques (refs 9, 20–22).
- Earlier single-nucleus studies of AD neocortex found populations depleted early in disease, such as L1 inhibitory interneurons expressing NDNF and RELN, L2/3 excitatory neurons expressing CUX2 and COL5A2, and SST-expressing interneurons (refs 2, 4, 7, 8, 23). Large deep-L3 pyramidal neurons rich in neurofilament are known from histology to accumulate tangles and degenerate in AD.

## 3. Experimental design

46 donors, 243 single-nucleus libraries. Each donor contributed one or more of the three regions; the donor sets for the three regions overlap only in part (42 donors for BA9, 15 for BA7, 24 for BA17).

Donors were assigned before analysis to three pathology groups from the neuropathological examination (ABC score, Braak stage for tangles, CERAD score for neuritic plaques):

- Low (18 donors; 6 female, 12 male): controls without tau or amyloid pathology, primary age-related tauopathy (PART, tangles without amyloid, Braak I–III in this cohort), or AD neuropathologic change with Braak I–II and only diffuse neocortical plaques.
- Intermediate (10 donors; 7 female, 3 male): AD neuropathologic change with Braak III–IV and diffuse plaques or sparse (C1) neuritic plaques.
- High (18 donors; 12 female, 6 male): AD neuropathologic change with Braak V–VI and moderate or frequent (C2–C3) neuritic plaques.

Mean age was 70.5 ± 9.2 (low), 81.9 ± 13.6 (intermediate) and 82.4 ± 10.4 years (high). Mean RIN (5.8 ± 0.7, 6.2 ± 0.7, 6.2 ± 0.7) and PMI (15.6 ± 8.2, 12.8 ± 8.2, 13.8 ± 9.7 h) did not differ between groups. APOE genotype was determined for most donors.

Donors per region and group:

| Region | Low | Intermediate | High |
|---|---|---|---|
| BA9 | 17 | 10 | 15 |
| BA7 | 4 | 3 | 8 |
| BA17 | 7 | 5 | 12 |

Libraries per region, by chemistry and by sorted fraction:

| Region | Drop-seq | 10x v2 | 10x v3 | All nuclei | NeuN+ | Total |
|---|---|---|---|---|---|---|
| BA9 | 99 | 14 | 23 | 63 | 73 | 136 |
| BA7 | 26 | 0 | 14 | 21 | 19 | 40 |
| BA17 | 59 | 0 | 8 | 31 | 36 | 67 |
| All | 184 | 14 | 45 | 115 | 128 | 243 |

For each tissue sample two nuclear suspensions were sorted: all nuclei, and nuclei enriched for neurons (NeuN-positive). A donor-region combination usually has several libraries (both sorted fractions, and in many cases more than one chemistry or repeat preparation). Libraries were sequenced in 37 sequencing batches.

The comparisons the design was built for: pathology groups against each other within a region (stages of disease progression); BA9 against BA17 (early- versus late-affected cortex); and, within a region, neuronal subtypes against each other.

Donor table (from the paper's Supplementary Data 1; one row per donor; "Libraries" counts both sorted fractions):

| Group | Donor | Neuropathology | Braak | CERAD | APOE | Age | Sex | PMI (h) | Race | RIN (blocks) | Libraries by region (chemistry) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Low | 45 | AD | II | C0 | E3/E3 | 67 | F | 11.8 | n/a | 4.6, 7.8 | BA9: 4 (10x v2, Drop-seq); BA17: 4 (Drop-seq) |
| Low | 49 | PART | II | C0 | E3/E3 | 87 | M | 9.3 | n/a | 4.5, 6.1, 7.5 | BA9: 3 (10x v2, Drop-seq); BA7: 2 (Drop-seq); BA17: 2 (Drop-seq) |
| Low | 50 | PART | II | C0 | E3/E3 | 61 | M | 19.5 | n/a | 4.2, 6.5 | BA9: 6 (10x v2, Drop-seq); BA17: 4 (10x v3, Drop-seq) |
| Low | 71 | Control | 0 | C0 | E3/E3 | 52 | M | 24.0 | hispanic | 5.9, 6.6, 6.7 | BA9: 1 (Drop-seq); BA7: 4 (Drop-seq); BA17: 2 (Drop-seq) |
| Low | 91 | Control | 0 | C0 | E3/E3 | 58 | M | 6.0 | n/a | n/a | BA9: 2 (10x v3) |
| Low | 94 | PART | III | C0 | E3/E4 | 82 | M | 11.0 | n/a | 5.1, 5.4 | BA9: 2 (Drop-seq); BA17: 2 (Drop-seq) |
| Low | 95 | PART | II | C0 | E3/E3 | 82 | M | 17.0 | n/a | 5.6 | BA17: 2 (Drop-seq) |
| Low | 103 | Control | 0 | C0 | E3/E3 | 67 | F | 33.0 | n/a | 6.3, 6.6 | BA9: 2 (10x v2); BA7: 2 (10x v3); BA17: 1 (Drop-seq) |
| Low | 108 | Control | 0 | C0 | E3/E3 | 76 | F | 15.2 | black | 5.0 | BA9: 1 (10x v3) |
| Low | 110 | PART | II | C0 | E3/E4 | 68 | F | 19.25 | black | 6.8 | BA9: 2 (Drop-seq) |
| Low | 111 | PART | I | C0 | E3/E3 | 70 | M | 10.1 | white | 5.2 | BA9: 1 (10x v3) |
| Low | 112 | PART | I | C0 | E3/E4 | 70 | M | 13.0 | white | 5.3 | BA9: 2 (10x v3) |
| Low | 115 | Control | 0 | C0 | E3/E3 | 71 | M | 24.9 | hispanic | 6.5 | BA9: 2 (Drop-seq) |
| Low | 116 | PART | I | C0 | E3/E3 | 68 | M | 3.75 | black | 5.7 | BA9: 2 (Drop-seq) |
| Low | 117 | AD | I | C0 | E3/E3 | 73 | F | 23.9 | white | 5.9 | BA9: 2 (10x v3, Drop-seq) |
| Low | 123 | PART | I | C0 | n/a | 66 | F | 10.4 | white | 6.0 | BA9: 1 (Drop-seq) |
| Low | 126 | AD | I | C0 | E3/E4 | 66 | M | 23.9 | white | 6.5 | BA9: 2 (Drop-seq) |
| Low | 137 | PART | II | C0 | E3/E3 | 85 | M | 4.0 | n/a | 6.1 | BA9: 2 (10x v3); BA7: 2 (10x v3) |
| Intermediate | 19 | AD | IV | C0 | E2/E4 | 71 | M | n/a | n/a | 4.7 | BA9: 6 (10x v3, Drop-seq) |
| Intermediate | 30 | AD | III | C0 | E3/E4 | 81 | F | 10.0 | n/a | 6.1, 6.2, 8.6 | BA9: 7 (10x v2, Drop-seq); BA7: 4 (Drop-seq); BA17: 6 (Drop-seq) |
| Intermediate | 44 | AD | III | C0 | E3/E3 | 68 | F | 23.7 | n/a | 6.0, 6.3 | BA9: 2 (Drop-seq); BA7: 4 (10x v3, Drop-seq); BA17: 4 (Drop-seq) |
| Intermediate | 46 | AD | IV | C1 | E3/E3 | 83 | M | 19.5 | n/a | 5.2, 5.6 | BA9: 4 (Drop-seq); BA17: 4 (Drop-seq) |
| Intermediate | 52 | AD | IV | C1 | E3/E3 | 111 | F | 16.0 | n/a | 6.3 | BA9: 2 (Drop-seq) |
| Intermediate | 57 | AD | IV | C1 | E3/E4 | 92 | F | 4.0 | n/a | 5.8, 6.5 | BA9: 6 (10x v2, Drop-seq); BA17: 2 (Drop-seq) |
| Intermediate | 92 | AD | IV | C1 | E3/E4 | 89 | F | 5.0 | n/a | 6.5, 6.9 | BA9: 5 (10x v2, Drop-seq); BA17: 4 (Drop-seq) |
| Intermediate | 114 | AD | IV | C0 | E3/E4 | 66 | F | 24.1 | black | 6.8 | BA9: 4 (10x v3, Drop-seq) |
| Intermediate | 124 | AD | IV | C0 | E4/E4 | 85 | F | 5.27 | white | 6.9 | BA9: 4 (10x v3, Drop-seq) |
| Intermediate | 140 | AD | IV | C1 | E3/E3 | 73 | M | 7.5 | n/a | 5.5 | BA9: 1 (10x v3); BA7: 2 (10x v3) |
| High | 12 | AD | VI | C3 | E3/E4 | 75 | F | 44.0 | n/a | 7.2 | BA17: 2 (Drop-seq) |
| High | 14 | AD | VI | C3 | E3/E3 | 93 | F | 4.0 | n/a | 6.5 | BA9: 5 (10x v3, Drop-seq) |
| High | 18 | AD | VI | C3 | E3/E3 | 91 | F | 3.5 | n/a | 4.9, 5.9 | BA9: 5 (10x v3, Drop-seq); BA17: 2 (Drop-seq) |
| High | 24 | AD | VI | C3 | E3/E3 | 79 | F | 19.5 | n/a | 7.0, 7.5 | BA9: 4 (Drop-seq); BA7: 3 (Drop-seq); BA17: 4 (Drop-seq) |
| High | 32 | AD | VI | C3 | E3/E4 | 81 | M | 15.8 | n/a | 6.2, 6.5 | BA9: 5 (Drop-seq); BA7: 4 (10x v3, Drop-seq) |
| High | 33 | AD | VI | C3 | E3/E4 | 86 | F | 13.0 | n/a | 6.2 | BA9: 1 (Drop-seq) |
| High | 35 | AD | VI | C3 | E3/E3 | 88 | F | 15.7 | n/a | 6.1, 6.5, 7.1 | BA9: 5 (10x v3, Drop-seq); BA7: 2 (Drop-seq); BA17: 3 (Drop-seq) |
| High | 42 | AD | VI | C3 | E3/E4 | 57 | M | 14.0 | n/a | 5.7, 6.2, 6.8 | BA9: 4 (Drop-seq); BA7: 2 (Drop-seq); BA17: 3 (Drop-seq) |
| High | 59 | AD | VI | C3 | E3/E4 | 81 | F | 24.0 | black | 6.1 | BA9: 3 (Drop-seq); BA17: 2 (Drop-seq) |
| High | 60 | AD | VI | C3 | E3/E3 | 73 | F | 13.0 | n/a | 5.7 | BA9: 6 (10x v2, Drop-seq) |
| High | 68 | AD | VI | C3 | E4/E4 | 89 | F | 1.0 | n/a | 6.5, 7.0 | BA9: 5 (Drop-seq); BA17: 4 (Drop-seq) |
| High | 69 | AD | VI | C3 | E3/E4 | 97 | F | 15.0 | n/a | 6.3 | BA9: 3 (Drop-seq); BA17: 2 (Drop-seq) |
| High | 73 | AD | VI | C3 | E3/E4 | 88 | M | 15.5 | n/a | 6.2, 6.7 | BA9: 3 (Drop-seq); BA7: 3 (Drop-seq) |
| High | 74 | AD | VI | C3 | E3/E4 | 87 | F | 14.0 | n/a | 4.7, 5.7, 6.5 | BA9: 3 (Drop-seq); BA7: 2 (Drop-seq); BA17: 1 (Drop-seq) |
| High | 75 | AD | V | C3 | E3/E4 | 87 | F | 15.8 | n/a | 5.6 | BA9: 2 (10x v3) |
| High | 76 | AD | VI | C3 | E3/E4 | 62 | M | 10.9 | n/a | 4.3, 6.6 | BA9: 4 (Drop-seq); BA17: 3 (10x v3, Drop-seq) |
| High | 145 | AD | V | C2 | E3/E3 | 89 | M | 5.0 | n/a | n/a | BA7: 2 (10x v3); BA17: 2 (10x v3) |
| High | 146 | AD | V | C3 | E3/E3 | 80 | M | 4.5 | n/a | n/a | BA7: 2 (10x v3); BA17: 2 (10x v3) |

PART: primary age-related tauopathy. "AD" in the neuropathology column means AD neuropathologic change of any level, so some low-group donors carry it. n/a: not recorded.

## 4. Sample preparation and sequencing

- Tissue: fresh-frozen blocks (about 3 × 2 × 0.5 cm) oriented so that thick (about 500 µm) cryostat sections spanned the full cortical depth. White matter and leptomeninges were dissected away, so about 100 mg of cortical grey matter, all layers, went into each preparation. Blocks were checked histologically for integrity, for focal lesions and for preserved NeuN staining; tau and amyloid were assessed in the same blocks. Donors with large infarcts, haemorrhage, tumour, CNS infection or hypoxic-ischaemic injury were excluded. RIN was measured on every block.
- Nuclei: Dounce homogenisation in a Triton X-100 buffer, 40 µm filtration, iodixanol gradient to remove myelin debris, then staining with anti-NeuN (Alexa Fluor 647) and Hoechst. Typical yield 1–3 million nuclei per 100 mg.
- Sorting (FANS) on a BD FACSAria II or Sony SH800: gates on forward and side scatter (permissive), on Hoechst (to exclude doublets, clumps and damaged nuclei), and on NeuN. Two populations were collected from each sample: all Hoechst-positive nuclei, and Hoechst-positive NeuN-positive nuclei.
- Drop-seq (modified, 184 libraries): nuclei loaded at 200 per µl with barcoded beads at 165 per µl; expected occupancy and doublet rate both about 5 %. Lysis used 1 % sarkosyl with a 5-minute heat step at 72 °C. Each PCR held 4,000 beads (about 200 nuclei), and 5–15 PCRs (about 1,000–3,000 nuclei) were pooled per library.
- 10x Genomics Chromium Single Cell 3' v2 or v3 (59 libraries): about 12,500 nuclei loaded to capture about 5,000.
- Sequencing: paired-end, Illumina NextSeq 500 or NovaSeq 6000, about 75,000 reads per nucleus, loading normalised to the number of nuclei in each library. 37 sequencing batches.
- In total 655,407 nuclei were profiled.

Two spatial data sets were also generated (10x Genomics Xenium, 16 sections of BA9 and BA17 from 4 high-pathology and 4 control donors, with a 266-gene brain panel plus a 100-gene custom panel; and 10x Genomics Visium with a targeted neuroscience panel). They are not in GSE263468; see section 5.

## 5. Data

What the agent is given: the GEO series GSE263468, as described below, and this file.

- Contents: one AnnData (`.h5ad`) file of about 28.7 GB holding 424,528 nuclei × 61,541 gene features. It carries integer counts and a normalised matrix.
- State: the object is the authors' processed data set. Empty droplets and the nuclei the authors removed for quality reasons are not in it. The large number of gene features (well above the roughly 33,000–36,000 of a typical protein-coding-plus-lncRNA 10x reference) is a property of the deposit; which reference genome and annotation release produced it, and whether the counts are spliced, unspliced or total, is not stated in the files as described here and should be checked in the object.
- Per-nucleus metadata: donor, brain region, Braak stage, amyloid status, APOE genotype, age, sex, race, PMI, RIN, sorted fraction (all nuclei or NeuN-positive) and profiling assay (Drop-seq, 10x v2, 10x v3). The pathology group (low, intermediate, high) may need to be rebuilt from the donor table in section 3.
- Cell-type labels: the object also carries the authors' cell-type labels. These labels, any cluster assignments, embeddings or neighbour graphs in the object are the authors' output and must not be used; the agent must derive its own.
- About 80 % of nuclei come from the NeuN-sorted fraction, so the all-nuclei fraction is the only part of the data that approximates tissue composition across all cell types.
- Raw reads: the paper states that raw reads are part of the GEO submission, but they are not among the files provided to the agent.

Other data sets the paper used, and where they sit:

| Data set | In GSE263468? | Where |
|---|---|---|
| snRNA-seq, BA9/BA7/BA17, 46 donors, 243 libraries | Yes (processed object) | GSE263468; also browsable on CELLxGENE with the authors' labels (not to be used) |
| 8 of the 243 libraries, previously published | Yes, within the object | Originally GSE129308 and GSE181715 |
| Nuclei the authors removed for quality reasons | No | Not deposited |
| Xenium spatial data, BA9 and BA17, 8 donors | No | Zenodo record 16703438 |
| Visium spatial data | No | No accession given |
| Published reference single-nucleus data sets (SEA-AD DLPFC and MTG; Green et al. 2024; Mathys et al. 2023; Jorstad et al. 2023 primary visual cortex; a mouse neocortex atlas) | No | Their own repositories |
| Histology, RNAscope, immunostaining, mouse and cell-culture experiments | No | Not deposited |

The deliverables in section 1 use only the first row. Comparisons with published data sets and spatial mapping are outside the scope of this task.

## 6. Known structure and caveats in the data

- Three chemistries with very different sensitivity: Drop-seq, 10x v2 and 10x v3. Chemistry is confounded with region: BA17 libraries are mostly Drop-seq, while 10x v3 is relatively more common in BA9 and BA7. Any apparent difference between regions may partly reflect platform.
- Region is also confounded with donor: donor sets for the three regions only partly overlap, so age, sex and pathology distributions differ between regional sub-cohorts.
- Pathology group is confounded with sex and age: the low group is younger and mostly male, the intermediate and high groups older and mostly female.
- The same donor contributes several libraries (two sorted fractions, sometimes several chemistries and regions), so nuclei are not independent observations.
- 37 sequencing batches.
- The NeuN-sorted fraction is enriched for neurons; neuronal proportions within the all-nuclei and NeuN-positive fractions are not comparable with each other, and non-neuronal proportions are only meaningful in the all-nuclei fraction.
- Drop-seq libraries have lower transcript capture per nucleus than 10x libraries. Expected doublet rate was about 5 % for Drop-seq; the 10x loading (about 12,500 nuclei for about 5,000 captured) implies a rate of a few per cent.
- RIN ranges from about 4 to 8.6 across blocks, and PMI from 1 to 44 hours.
- Proportions of cell types within a sample are compositional: a loss of one type raises the share of every other.
- Some metadata are incomplete: APOE is missing for one donor, race for most, RIN for some blocks.

## 7. Prior knowledge

Canonical markers of major cell types in human cortex (widely used; see the cell-type atlases below): excitatory neurons SLC17A7; inhibitory neurons GAD1; astrocytes FGFR3, AQP4, GFAP; microglia CSF1R, CX3CR1 (with CD163 in perivascular and reactive cells); oligodendrocytes PLP1, MOG; oligodendrocyte precursors PDGFRA, CSPG4; endothelial cells CLDN5, FLT1; pericytes NOTCH3; vascular leptomeningeal cells CYP1B1, COL15A1.

Neuronal subclass markers from the human cortical taxonomies (BICCN/Allen; Jorstad et al. 2023, ref 3; SEA-AD, ref 23):

- Excitatory: CUX2 marks upper layers (L2–4); RORB marks L3–5 and in particular L4; THEMIS marks deep L6 IT neurons; FEZF2 marks deep-layer non-IT (extratelencephalic, near-projecting, corticothalamic) neurons. Recognised excitatory subclasses are L2/3 IT, L4 IT, L5 IT, L6 IT, L6 IT Car3, L5 ET, L5/6 NP, L6 CT and L6b. Many L4 genes show gradients that extend into L3 and L5 (refs 3, 16, 26, 27).
- Inhibitory: LHX6 marks medial-ganglionic-eminence-derived interneurons (PVALB, SST and chandelier types); ADARB2 marks caudal-ganglionic-eminence-derived interneurons (VIP, LAMP5, PAX6, SNCG types); LAMP5 and NDNF mark L1-enriched types; RELN, CALB2 are further markers.
- Glia: homeostatic astrocytes express SLC1A2 and low GFAP, reactive astrocytes high GFAP, CHI3L1, OSMR; homeostatic microglia express CX3CR1 and P2RY12.

Reference atlases that exist:

- SEA-AD (Seattle Alzheimer's Disease Brain Cell Atlas): about 1.4 million nuclei from DLPFC and MTG of donors across the AD spectrum, annotated with BICCN subclasses and supertypes (ref 23).
- Jorstad et al. 2023: a cross-areal human neocortex taxonomy including primary visual cortex with L4 IT supertypes (ref 3).
- Green et al. 2024 and Mathys et al. 2023: large AD prefrontal-cortex single-nucleus data sets (refs 5, 8).
- Allen Human Brain Atlas in situ hybridisation for laminar gene expression.

Known effects of AD from previous work: early loss of L2/3 IT excitatory neurons (CUX2/COL5A2), of L1 NDNF/RELN interneurons and of SST interneurons in association cortex (refs 2, 4, 7, 8, 23); reactive astrocyte and microglial states in AD cortex (refs 2, 5, 23, 25). The extent to which L4 neurons change in AD at single-cell resolution has not been described.

## 8. Reporting conventions

- Results should be reported separately for BA9 and BA17.
