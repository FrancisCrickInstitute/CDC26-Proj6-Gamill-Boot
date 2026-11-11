# Background: Single-nucleus RNA-seq of early-stage Alzheimer's disease and control human brain

Source: Soreq L, Bird H, Mohamed W, Hardy J (2023), PLoS ONE 18(2): e0277630. DOI 10.1371/journal.pone.0277630. Methods withheld.

## 1. Question and hypotheses

Which brain cell types change their gene expression in early Alzheimer's disease (AD), and how? The authors set out to detect expression changes in cell-type-specific genes in nuclei from AD brains compared with age- and sex-matched control brains, in the manner of earlier single-cell work on human microglia (Olah et al. 2020).

Hypotheses the authors started from:
- Glial cells, and microglia and astrocytes in particular, carry a large share of the transcriptional impact of AD, as suggested by the largely glia-restricted expression of AD genome-wide association signals and by earlier single-cell studies of the human brain.
- AD is governed by diverse transcriptional regulatory networks (suggested by bulk expression profiling), and these may differ between cell populations.
- The relative abundance of glial populations may differ between AD and control brain.

Deliverables, phrased biologically:
1. The neuronal, glial, immune and vascular cell populations present in the four samples, each with a cell-type identity supported by marker genes.
2. The relative abundance of each population in AD and in control samples, and whether any population differs in frequency between the two.
3. For each population, the genes whose expression differs between AD and control, with direction and fold change, and the number of such genes per population; which populations are most and least affected.
4. Genes changed in common across several glial populations versus changes specific to one population.
5. The biological processes and pathways over-represented among the genes that go up and among those that go down in AD.
6. The transcription factors that plausibly regulate the AD-associated expression changes, and whether they are shared across populations or specific to one.

## 2. Biological system

Human (Homo sapiens), post-mortem brain tissue from the brain bank of the University of Edinburgh (UK brain bank network). Two donors with sporadic AD at an early neuropathological stage (Braak stage I–II per the paper; III–IV per the GEO sample records, see section 3) and two neurologically normal control donors, all male, aged roughly 60–80 years. The AD donors also carry cerebrovascular pathology (intracerebral haemorrhage, cerebral amyloid angiopathy, small-vessel disease, lacunar infarcts); no other neurodegenerative condition (for example prion disease or other tauopathy) was found in them. The controls were free of neurodegenerative brain markers. APOE genotype, CERAD neuritic plaque score and Thal amyloid phase were not measured for any donor.

Relevant known biology:
- AD is characterised by amyloid-β plaques and tau neurofibrillary tangles. Rare mutations in APP, PSEN1, PSEN2, ADAM10 and ADAM17 drive amyloid-β accumulation.
- Many AD risk variants identified by GWAS have largely glia-restricted expression (Hernandez et al. 2012), pointing to microglia and astrocytes.
- Disease genes mediate cross-talk between microglia and other brain cells, for example TREM2 with membrane phospholipids and apolipoprotein E, and CD33 with sialic acid. TREM2-mediated microglial activation has been proposed to break the link between amyloid and tau (Hardy & Salih 2021).
- Microglial identity depends on signals from the central nervous system; their loss drives microglia towards an activated state. Microglia regulate neurogenesis and synaptic function; their replacement in aged mice reverses cognitive, synaptic and neuronal deficits (Elmore et al. 2018).
- About a third of putative AD risk genes lack adequate mouse orthologues (Mancuso et al. 2019), which motivates work in human tissue.
- Ageing of the human brain is accompanied by broad shifts in glial regional gene expression identity and changes in neuronal and oligodendrocyte proportions (Soreq et al. 2017).
- Disease-associated astrocyte programmes have been described in AD and in ageing (Habib et al. 2020).

## 3. Experimental design

Case-control design: 2 AD and 2 control donors, one tissue sample per donor, one library per sample. The comparison the design was built for is AD versus control within each cell type. There is no replication beyond the two donors per group, and all donors are male.

Donor table (from the supplementary case tables S1/S2 and the Methods; see section 6 for inconsistencies in the paper):

| Donor (brain bank case) | Group | Sex | Age (supplementary table) | Braak stage | Other neuropathology | PMI (h, as given in Methods) |
|---|---|---|---|---|---|---|
| SD037/13 (BBN_19604) | AD | Male | 72 | I | Cerebral amyloid angiopathy, intracerebral haemorrhage, vascular disease, lacunar infarcts | 52 (as given) |
| SD043/13 | AD | Male | 67 | II | Intracerebral haemorrhage, vascular disease, lacunar infarcts; small-vessel disease and large-vessel atherosclerosis | not given |
| SD034/15 (BBN001.26308) | Control | Male | 69 | — | No significant abnormalities | 49 |
| SD042/14 (BBN_24219) | Control | Male | 63 | — | No significant abnormalities | 76 |

Sample table (one library per sample), from the GEO sample records of GSE175814 (read 2026-11-11). Titles, tissue and stage fields are quoted as deposited; the source field is "Brain" for all four.

| GEO sample | Library (file prefix) | GEO title | Group | GEO tissue field | GEO stage field |
|---|---|---|---|---|---|
| GSM5348374 | A1 | A1_AD Braak stage III/IV | AD | BA41/42, BA 6/8, anterior hippocampal cortex | Braak stage III-IV |
| GSM5348375 | A2 | A2_control brain | Control | Brain tissue | none given |
| GSM5348376 | A3 | A3_AD Braak stage III/IV | AD | BA41/42, BA 6/8, anterior hippocampal cortex | Braak stage III-IV |
| GSM5348377 | A4 | A4_control | Control | Brain tissue | none given |

The paper numbers the same libraries sample 1 to 4 (A1–A4). GEO gives no donor identifiers, sex or age, and does not say which brain-bank case in the donor table above is which library. Two points where GEO and the paper disagree:
- Braak stage: GEO gives Braak III–IV for both AD libraries; the paper's text and its supplementary case tables give Braak I and II.
- Region: GEO lists three regions (BA41/42, BA6/8 and anterior hippocampal cortex) for the AD libraries and only "Brain tissue" for the controls. The paper names the anterior hippocampus in one place and the frontal cortex in another (section 6). The GEO records do not say whether each AD library comes from one of these regions or from several.

## 4. Sample preparation and sequencing

- Tissue: fresh-frozen post-mortem brain blocks.
- Nuclei isolation: single nuclei were isolated from the frozen tissue following published protocols (reviewed in Kulkarni et al. 2019). No sorting or enrichment for any cell type is described, so the data should contain all major nuclear populations of the region.
- Libraries: 10x Genomics Chromium instrument with the Single Cell 3' Reagent Kit v3.1, one library per sample, made according to the manufacturer's recommendations at the UCL Genomics core.
- Sequencing: paired-end on an Illumina NovaSeq 6000 (S1 flow cell).
- Sequencing quality as reported: over 1.6 billion clusters on the flow cell, 97 % of bases ≥ Q30, but only 68 % of reads passing filter and an overall output lower than optimal. The fraction of reads mapping to the genome was 63–81 %.
- Reported read counts per library: 1,718,425; 12,372,392; 13,206,940; 3,351,685 (libraries 1–4). These are low depths per nucleus for some libraries.

## 5. Data

- Accession: GEO GSE175814 (study-level accession for this paper). This deposit contains the only data from this paper that are public.
- What the agent is given: the GEO supplementary files of GSE175814. On inspection these hold per-sample single-nucleus count matrices for four samples, 28,769 barcodes in total. The paper gives the barcode counts per sample as 6,223, 6,262, 5,332 and 10,952 and the number of features as 33,538 per sample (Ensembl gene annotation on the human GRCh38 genome, with intronic as well as exonic reads counted, as appropriate for nuclei). The inspection did not record whether the stored values are integer counts; check this on loading.
- Files: one set of three files per sample, named by GEO sample and library, e.g. GSM5348374_A1_barcodes, GSM5348374_A1_features and GSM5348374_A1_matrix; likewise GSM5348375_A2_*, GSM5348376_A3_* and GSM5348377_A4_*.
- Metadata: there is no per-cell metadata table and there are no cell-type labels or cluster assignments in the deposit. Sample-level information is in the GEO sample records and is reproduced in the sample table in section 3: A1 and A3 are AD, A2 and A4 are controls. The records carry no donor identifiers, sex or age.
- Raw reads: FASTQ files were deposited to GEO/SRA under the same series. They are not provided to the agent; start from the count matrices.
- Datasets that are not in GSE175814: the paper also discusses two other public datasets, a single-cell atlas of the ageing mouse brain (GSE129788, BioProject PRJNA532831; Ximerakis et al. 2019) and a human prefrontal cortex AD single-nucleus dataset (GSE157827; Lau et al. 2020). Neither is part of this deposit or of the deliverables in section 1. The paper says the authors also profiled BA41/42, BA6/8 and anterior hippocampal cortex from these donors but left those data out of the manuscript; the GEO tissue field for the AD libraries names the same three regions (section 3), and no other libraries are in GSE175814.

## 6. Known structure and caveats in the data

- Very small cohort: two donors per group, one library per donor. Donor, library and diagnosis are fully confounded within each group, so any group difference is also a difference between two pairs of libraries.
- Brain region is stated inconsistently in the paper. The Methods and the donor tables give the anterior hippocampus (hippocampal cortex); the Results and Conclusions describe the samples as frontal cortex. The supplementary tables show that the brain bank holds hippocampal, BA6/8 frontal, BA41/42 temporal and BA17 occipital blocks for these donors. The GEO records add a third version: BA41/42, BA6/8 and anterior hippocampal cortex for the AD libraries and unspecified "Brain tissue" for the controls, so AD and control libraries may not come from the same region. Treat the region as uncertain and let the cell-type composition inform it.
- Donor ages are stated inconsistently: the Methods give AD 69 and 63 and controls 63 and 74 in one place, and ages 52 and 77 for the AD donors in another; the supplementary tables give the values in the table in section 3. All donors are male in every version.
- The paper's own text is inconsistent on library number and diagnosis (one passage lists samples 1, 3 and 4 as AD, which would give three AD libraries in a 2 + 2 design). The GEO sample records in section 3 give A1 and A3 as AD and A2 and A4 as controls.
- Braak stage is stated inconsistently: Braak I and II in the paper and its case tables, Braak III–IV in the GEO records for both AD libraries.
- Library quality differs: read depth varies by nearly eightfold between libraries (1.7 to 13.2 million reads), and reads-passing-filter and mapping rates were below optimal. Low-depth libraries yield fewer genes per nucleus and may separate from the others for technical reasons.
- Nuclei from post-mortem frozen tissue: expect ambient RNA in droplets, some damaged nuclei, and intronic reads making up a large share of the signal. Doublets occur at a rate that rises with the number of nuclei loaded per lane.
- AD donors carry cerebrovascular pathology that controls do not, so vascular-cell and glial changes may reflect vascular disease as well as AD.
- Post-mortem intervals are long (about 49–76 h where stated) and differ between donors.

## 7. Prior knowledge

Cell types expected in human cortex and hippocampus, with commonly used markers:
- Excitatory neurons: SLC17A7, SATB2 (Mathys et al. 2019).
- Inhibitory neurons: GAD1, GAD2, with subclasses marked by SST, PVALB, VIP and LAMP5.
- Astrocytes: GFAP, AQP4, SLC1A2 (Habib et al. 2020).
- Oligodendrocytes: PLP1, MBP, MOBP (Mathys et al. 2019).
- Oligodendrocyte precursor cells (polydendrocytes): PDGFRA, VCAN, OLIG2.
- Microglia: P2RY12, TMEM119, CX3CR1, CSF1R (Elmore et al. 2018; Olah et al. 2020).
- Endothelial cells: CLDN5, FLT1.
- Pericytes and other mural cells: PDGFRB, RGS5.

Reference data: single-nucleus atlases of human AD prefrontal cortex (Mathys et al. 2019; Lau et al. 2020) and of the ageing mouse brain (Ximerakis et al. 2019) exist and describe the major cell types and their markers.

Known effects from earlier work: AD-associated microglial subsets in human brain (Olah et al. 2020); disease-associated astrocytes in AD and ageing (Habib et al. 2020); broad glial expression shifts with brain ageing (Soreq et al. 2017).

## 8. Reporting conventions

- With two donors per group, report cell-type frequencies per sample as well as per group, and state the unit (nuclei or donors) on which any statistical comparison is made.
- Report differential expression per cell population, with fold change and multiple-testing-corrected significance, and give the number of genes changed in each direction for each population.
