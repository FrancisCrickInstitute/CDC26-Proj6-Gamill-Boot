# Background: Postnatal neuronal recruitment to the human entorhinal cortex

Source: Nascimento et al. (2024), Nature 626, 1056–1065. DOI 10.1038/s41586-023-06981-x. Methods withheld.

## 1. Question and hypotheses

The entorhinal cortex (EC) of the human temporal lobe is a hub between the neocortex and the hippocampus. It continues to mature during childhood, and immature-neuron markers (doublecortin, DCX; polysialylated NCAM, PSA-NCAM) have been reported in the postnatal human EC. Neurogenesis and neuronal migration into the EC are, however, widely assumed to be complete by birth. The authors asked whether the EC continues to receive young neurons after birth and, if it does, what those neurons are, where they come from and what they become.

Histology in the same study had shown, in infants, a dense region of chains of DCX+ PSA-NCAM+ cells extending from the wall of the temporal lobe lateral ventricle towards the EC (the "EC stream"). The single-nucleus RNA-seq (snRNA-seq) part of the study set out to establish, from transcriptomes:

- The cellular composition of the microdissected EC stream region in an infant, including whether its immature neurons are excitatory (pallial) or inhibitory (subpallial), and, for inhibitory ones, whether they carry the transcriptional signature of medial (MGE) or caudal (CGE) ganglionic eminence origin.
- Whether local progenitors in the stream region (radial glia) give rise to the immature neurons found there, and which lineages they appear to feed.
- How the inhibitory interneurons of the temporal lobe mature from germinal-zone precursors at mid-gestation, through immature states, to the adult interneuron subtypes of the EC; and where along these maturation routes the cells of the EC stream sit.
- Which adult interneuron subtype the stream cells are most likely to become, and, within that subtype, whether they resemble the population of the superficial or of the deep cortical layers.
- Gene programmes that change along interneuron maturation and with donor age.

Deliverables, phrased biologically:

1. For the EC stream sample: the cell types present; the proportion of immature neurons that are inhibitory versus excitatory; among immature inhibitory neurons, the proportion with a CGE-like versus MGE-like signature.
2. For the stream sample: whether radial glia connect transcriptionally to neuronal and/or glial lineages, and the genes marking those routes.
3. For all inhibitory interneurons across ages and regions: the distinct immature and mature interneuron identities present; how mature identities relate to the established adult interneuron taxonomy; the maturation routes from immature precursors to each adult class; and how cells of each sample origin are distributed along those routes.
4. Which maturation routes and identities the EC stream cells occupy.
5. Within the adult subtype the stream cells feed, the genes distinguishing superficial-layer from deep-layer cells, and which of these the stream cells resemble.
6. Groups of co-expressed genes that change during interneuron maturation, and how they relate to maturation stage and donor age.

## 2. Biological system

Human (Homo sapiens) brain tissue, temporal lobe. Regions sampled:

- Ganglionic eminences at 23 gestational weeks (GW): MGE, lateral ganglionic eminence (LGE) and CGE, the subpallial germinal zones that generate forebrain inhibitory interneurons.
- EC at 23 GW (embryonic EC).
- The EC stream region of an infant aged about two weeks: tissue between the medial wall of the temporal lobe lateral ventricle, the hippocampus and the EC, microdissected under a microscope.
- Postnatal EC from donors aged 14 days to 27 years.
- Adult EC from donors aged 50–79 years, from a previously published dataset (Franjic et al., Neuron 2022), re-processed by the authors of this study.

Relevant biology: cortical inhibitory interneurons are born in the subpallium (MGE, CGE, and to a lesser extent other subpallial sources) and migrate tangentially into the cortex, whereas excitatory neurons are generated locally from pallial radial glia via intermediate progenitors. In the human brain the CGE contributes a larger share of cortical interneurons than in rodents. Neuronal chains migrating in the rostral migratory stream are a known precedent for postnatal tangential migration in the human forebrain (Sanai et al., Nature 2011), and young neurons migrate into the infant frontal lobe (Paredes et al., Science 2016). The EC is one of the first cortical regions affected in Alzheimer's disease.

Sex of each donor is recorded in the per-cell metadata (see section 5).

## 3. Experimental design

snRNA-seq was performed on snap-frozen post-mortem tissue (University of Maryland Brain Bank, NIH NeuroBioBank, UCSF). The design is a descriptive developmental series, not a case–control comparison. Most ages are represented by a single donor, so there is little or no biological replication within an age, and the EC stream region was sequenced from a single infant. The `donor` column in the per-cell metadata gives the donor of each nucleus.

Samples, by the names used in the deposit (ages and regions are carried per cell in the metadata; the case list with full donor details is Supplementary Table 1 of the paper, which is not supplied):

| Sample name(s) | Region | Age | Library type |
|---|---|---|---|
| CGE, MGE, LGE | Ganglionic eminence germinal zones | 23 GW | Single-donor library each |
| dEC | Embryonic EC | 23 GW | Single-donor library |
| EC_Stream | EC stream region | 14 days | Single-donor library |
| H71, H31, H37 | Postnatal EC | within 14 days – 27 years | Single-donor libraries |
| H48, H39, H46, H29, H33 (each as -g1 and -g2) | Postnatal EC | within 14 days – 27 years | Five donors pooled together, nuclei from the pool loaded into two wells; each donor's nuclei from each well are deposited separately |
| hsb231, hsb237, hsb628 | Adult EC | 50, 51 and 79 years (one donor each) | From Franjic et al. 2022 (GEO GSE186538) |

Donor ages represented: 23 GW, 14 d, 33 d, 54 d, 2 y, 3 y, 13 y, 27 y, 50 y, 51 y, 79 y. The deposit groups them as Fetal (23 GW), Infant (14–54 d), Toddler (2–3 y), Teen (13 y) and Adult (27–79 y).

Comparisons the design supports: the EC stream sample against EC and germinal-zone samples; immature versus mature interneurons along developmental age; subpopulations of a given interneuron subtype across donors.

## 4. Sample preparation and sequencing

- Regions were microdissected from 50-µm cryosections under an ophthalmology microscope. Only tissue with RNA integrity number above 7 was used (mean 7.78).
- Nuclei were isolated by Dounce homogenisation in a detergent lysis buffer and ultracentrifugation through a 1.8 M sucrose cushion, so the data are single-nucleus transcriptomes (nuclear and intronic reads predominate; cytoplasmic transcripts are under-represented).
- Non-multiplexed libraries: 16,500 nuclei loaded per 10x Chromium chip G well, aiming at about 10,000 nuclei recovered per sample.
- Multiplexed run: five nuclei suspensions, each labelled with its own 10x CellPlex cell-multiplexing oligo, pooled at 2,000 nuclei/µl, with a target capture of 30,000 nuclei per well in two wells. Donor identity of each nucleus in the multiplexed run was assigned by the authors before deposit (section 5).
- Chemistry: Chromium Next GEM Single Cell 3′ v3.1 (gene expression, and CellPlex barcode libraries for the multiplexed run). Sequencing on an Illumina NovaSeq 6000.
- Protocols: protocols.io doi 10.17504/protocols.io.kqdg369keg25/v2 (multiplexed) and 10.17504/protocols.io.j8nlkk9ydl5r/v2 (non-multiplexed).
- The three adult samples from Franjic et al. 2022 were generated in that study; the present authors re-processed their reads in the same way as their own.

## 5. Data

What the agent is given: the GEO series GSE199762 only.

- Raw reads for the newly generated data are under controlled access (dbGaP phs003509.v1.p1) and are not available. Raw reads for the three adult samples are in GEO GSE186538 but are not part of what is supplied.
- GSE199762 holds one set of files per sample (per GSM): `<GSM>_<sample>_barcodes.tsv.gz`, `<GSM>_<sample>_genes.tsv.gz`, `<GSM>_<sample>_counts.mtx.gz` (Matrix Market, genes × nuclei) and `<GSM>_<sample>_metadata.csv.gz` (one row per nucleus). Gene identifiers are gene symbols. The 18 newly generated sample-level matrices are listed in section 3.
- A series-level archive, `GSE199762_samples_from_GSE186538.tar.gz` (about 0.7 GB), holds the same four files for the three adult samples hsb231, hsb237 and hsb628, re-processed by the authors.
- State of the matrices, as deposited: reads were aligned by the authors to a human GRCh38 (2020-A-based) reference; values are ambient-RNA-corrected and therefore non-integer; the matrices contain only the nuclei the authors retained after their own quality control and removal of doublets and, for the multiplexed run, after genetic demultiplexing. Together the 21 matrices hold roughly 125,000 nuclei. Barcode-level raw droplet matrices are not deposited, so quality filtering cannot be redone from scratch.
- Per-nucleus metadata columns include: `sample` (library/sample name), `donor`, `region` (Germinal Zone, Embryonic EC, Migratory Stream, Postnatal EC), `age` and `age_group` (section 3), `sex`, `percent.mt` (mitochondrial read fraction) and `nuclear_fraction` (fraction of reads from intronic, unspliced RNA). The deposit also carries columns that are the authors' own analysis output: the major cell-type label (`all.exp_type`), highlighting flags for EC stream and embryonic EC cells, and possibly further annotation columns. **These label and cluster columns are the authors' results and must not be used**; cell identities must be derived from expression. The `sample`, `donor`, `region`, `age`, `age_group`, `sex`, `percent.mt` and `nuclear_fraction` columns may be used.
- Processed objects for the study are also browsable on CELLxGENE; they are not part of what is supplied and carry the authors' annotations.

Public reference data relevant to the questions in section 1 (not part of GSE199762, but openly downloadable): the Allen Institute single-nucleus RNA-seq taxonomy of the adult human middle temporal gyrus (MTG), with donor and subclass/cluster annotations for GABAergic interneurons (released with Gabitto et al., bioRxiv 2023, doi 10.1101/2023.05.08.539485); and the MERFISH dataset of adult human MTG and superior temporal gyrus with a 4,000-gene panel, in which cell populations are annotated together with their laminar position (Fang et al., Science 2022; Dryad doi 10.5061/dryad.x3ffbg7mw).

## 6. Known structure and caveats in the data

- Mostly one donor per age; region and age are almost completely confounded with donor and library. The EC stream sample is a single library from a single infant.
- The four 23-GW samples (three germinal zones and the embryonic EC) are fetal tissue of the same gestational age, dissected by region; the `donor` column states whether they share a donor.
- The five multiplexed postnatal donors were captured together in two wells; each donor therefore appears as two deposited matrices (-g1, -g2) that share a donor but differ by well.
- The three adult samples were generated in a different study, laboratory and time, and were sequenced separately: a strong batch difference from the other samples is expected.
- The newly generated samples were captured with two strategies (single-donor wells and a multiplexed pool), which differ in nuclei loaded and in how donors were assigned.
- The counts are ambient-corrected and non-integer.
- Brain snRNA-seq is prone to ambient neuronal RNA contaminating glial nuclei (Caglayan et al., Neuron 2022); nuclear fraction helps distinguish intact nuclei from damaged ones or cytoplasmic debris (Muskovic & Powell, Genome Biol 2021).
- Sex-chromosome genes (for example XIST and Y-linked genes) vary with donor sex, which is not balanced across ages.

## 7. Prior knowledge

Marker genes:

- Immature neurons: DCX; SOX4 and SOX11 in young neurons; PSA-NCAM at protein level.
- Proliferating cells: TOP2A, MKI67.
- GABAergic interneurons: DLX2 (Anderson et al., Science 1997), GAD2. Excitatory cortical neurons: TBR1 (Hevner et al., Neuron 2001), SLC17A6, SLC17A7. Intermediate (excitatory) progenitors: EOMES.
- Interneuron origin: NR2F2 (COUPTFII), PROX1 and SP8 are enriched in CGE-derived interneurons; LHX6 and NKX2-1 mark MGE-derived interneurons.
- Radial glia: SOX2, VIM, HOPX, TNC (Bhaduri et al., Nature 2021). Astrocytes: GFAP, SLC1A3, AQP4.
- Oligodendrocyte lineage: OLIG2, SOX10 (precursors), EGFR, PDGFRA; MBP, MOG (mature oligodendrocytes).
- Ependymal cells: FOXJ1. Vascular cells: PECAM1, CLDN5, PDGFRB. Microglia: ADAM28, P2RY12, CX3CR1.
- Adult cortical interneuron classes (Allen Institute human MTG taxonomy): CGE-derived VIP, SNCG, PAX6 and LAMP5 subclasses; MGE-derived PVALB, chandelier, SST, SST CHODL and LAMP5 LHX6 subclasses. Calretinin (CALB2) is co-expressed by many VIP cells; RELN, NPY and KIT mark further CGE populations.
- Adult EC and hippocampal cell taxonomy, including the samples re-used here: Franjic et al., Neuron 2022.
- Postnatal human hippocampal neurogenesis declines sharply in childhood (Sorrells et al., Nature 2018); DCX+ cells persist in human cortex layer II and amygdala from infancy (Li et al., Mol Neurobiol 2023).

## 8. Reporting conventions

- Proportions of neuronal classes in the stream sample should be stated with their denominators (all immature neurons; all immature inhibitory neurons).
- With mostly a single donor per age, statements about age are descriptive.
