# Background: ABCA7 loss of function in human neurons

Source: von Maydell et al. (2025), Nature 647, 462–470. DOI 10.1038/s41586-025-09520-y. Methods withheld.

## 1. Question and hypotheses

Rare protein-truncating (premature-termination-codon) variants in *ABCA7* are among the strongest genetic risk factors for late-onset Alzheimer's disease (AD) after *APOE4*, with an odds ratio of about 2, and common *ABCA7* variants also raise risk moderately. How loss of ABCA7 function changes the state of brain cells, and of neurons in particular, is not known. Most earlier work used complete knockouts rather than the truncating variants that patients carry.

The study had two parts. First, the authors profiled post-mortem prefrontal cortex from carriers and non-carriers of rare *ABCA7* loss-of-function (LoF) variants by single-nucleus RNA-seq, to find cell-type-specific transcriptional correlates of the variants. That dataset is under controlled access and is **not** part of the data you are given (see section 5). Second, to test in a controlled, isogenic system whether *ABCA7* LoF causes changes in neuronal gene expression, they engineered two independent *ABCA7* LoF variants into one human iPS cell line, differentiated the lines into excitatory induced neurons (iNs), and profiled them by bulk mRNA-seq. Because lipid-metabolic changes were among the candidate mechanisms, they also treated one LoF line with CDP-choline, a precursor of phosphatidylcholine (PC) synthesis, to ask whether supplying it reverses the LoF-associated changes.

Hypotheses the iN experiment set out to test:
- *ABCA7* LoF in otherwise identical human neurons changes gene expression, and the two independent LoF alleles do so in a similar way.
- The affected processes include candidates from earlier work on ABCA7 and AD: phospholipid and broader lipid metabolism (including mitochondrial lipid metabolism), amyloid processing, inflammatory and cellular-stress responses, and synaptic function.
- Boosting PC synthesis with CDP-choline shifts the expression profile of LoF neurons back towards that of wild-type neurons.

Deliverables, from the data in section 5:
1. The genome-wide expression differences between each *ABCA7* LoF line (p.Tyr622\*, p.Glu50fs\*3) and wild-type iNs, in untreated (vehicle) cultures, with direction and significance per gene.
2. How consistent the two LoF variants are with each other, across the transcriptome.
3. The biological pathways and processes perturbed by each LoF variant, summarised into a small number of non-redundant biological themes, each with its member genes and pathways and an overall direction of change.
4. Whether the themes found for the two variants correspond to each other, with a measure of how much they overlap and whether that overlap exceeds chance.
5. The changes in genes encoding mitochondrial proteins in LoF versus wild-type iNs, and which mitochondrial functions they point to.
6. The expression effect of CDP-choline in p.Tyr622\* iNs (treated versus vehicle): its pathways and themes; whether, and how far, it opposes the p.Tyr622\*-versus-wild-type signature, globally, at the level of the themes from deliverable 3, and for mitochondrial genes.
7. Expression changes in genes for PC synthesis and remodelling and for choline transport, in the LoF and treatment comparisons.

## 2. Biological system

- Organism: *Homo sapiens*.
- Cells: iPS-cell-derived induced neurons, made by doxycycline-inducible overexpression of the transcription factor NGN2 (*NEUROG2*), which gives excitatory, cortical-like glutamatergic neurons within 2–4 weeks (Ho et al. 2016, *Methods*).
- Parental line: AG09173 (Coriell), from a 75-year-old woman, *APOE3/3*, previously used by the same laboratory (Lin et al. 2018, *Neuron*).
- Edited lines, both isogenic to AG09173 and both homozygous:
  - *ABCA7* p.Glu50fs\*3: a frameshift creating a premature stop codon in exon 3 (a new variant, not seen in patients).
  - *ABCA7* p.Tyr622\*: a nonsense variant in exon 15 that occurs in patients with AD (De Roeck et al. 2019).
  - Both are expected to produce severely truncated protein or to trigger nonsense-mediated decay of the transcript. Transcript-rescue mechanisms such as exon skipping have been described for *ABCA7* truncating variants and cannot be ruled out (De Roeck et al. 2017).
- Wild type (WT): the unedited parental line.
- Treatment: CDP-choline (cytidine 5′-diphosphocholine), 100 µM, added at day 14 and replenished at every medium change until day 28; vehicle is water (H2O).

## 3. Experimental design

Neurons from all lines were differentiated in parallel, matured for 28 days, and lysed one well per sample. CDP-choline or water was given over the last 14 days. Each sample is one culture well; the authors regard the wells as technical replicates of a single differentiation, not as independent biological replicates.

| Group | Line | Treatment (days 14–28) | Wells (samples) |
|---|---|---|---|
| WT | AG09173, unedited | H2O | 2 |
| p.Glu50fs\*3 | edited | H2O | 5 |
| p.Tyr622\* | edited | H2O | 5 |
| p.Tyr622\* + CDP-choline | edited | CDP-choline, 100 µM | 5 |

Total: 17 libraries. The comparisons the design was built for are: p.Tyr622\* versus WT (vehicle), p.Glu50fs\*3 versus WT (vehicle), and p.Tyr622\* with CDP-choline versus p.Tyr622\* with vehicle. WT and p.Glu50fs\*3 cells were not treated with CDP-choline.

## 4. Sample preparation and sequencing

- Total RNA was extracted with the RNeasy Mini Kit (Qiagen). RNA quality was checked on a Fragment Analyzer (Agilent), and only samples with an RNA quality number above 9.5 were used for libraries.
- Full-length cDNA was made with SMART-seq v4 (Takara Bio), and sequencing libraries with the Nextera XT DNA Library Preparation Kit (Illumina), so the libraries are unstranded and carry Nextera adapters.
- Sequencing: Element AVITI, paired-end 75 + 75 bp, dual 8-nt indexes, at the MIT BioMicro Center. The facility demultiplexed the reads.
- SMART-seq v4 primes reverse transcription from oligo(dT), so the libraries derive from polyadenylated RNA, as full-length cDNA.

## 5. Data

**Given to you: GEO GSE299277** (bulk mRNA-seq of iNs; public). It contains:
- Paired-end FASTQ files for each of the 17 libraries (files named `241121Tsa_<SeqID>_1_sequence.fastq` and `..._2_sequence.fastq`).
- One processed file, `counts.txt`: a tab-separated table of per-gene fragment counts for all 17 libraries, made by the authors. Each row is a gene of the GENCODE release 47 primary-assembly annotation on GRCh38.p14 (all gene biotypes; exon features aggregated per gene). The columns are `Geneid` (versioned Ensembl gene ID), `Chr`, `Start`, `End`, `Strand`, `Length`, `gene_name`, `gene_type` (GENCODE biotype, e.g. `protein_coding`), then one integer count column per library, headed by the library's SeqID.
- Per-sample metadata in the GEO sample records: title (line, treatment and replicate number, e.g. "p.Tyr622\* + CDP-choline (last 14 days) replicate 3"), cell line, genotype, treatment, time ("Day 28"), instrument, and a description naming the library's column in `counts.txt`.

Start from `counts.txt` unless you have reason to re-process the FASTQ files. The deposit has no differential-expression results and no other processed objects.

**Not given to you:**
- The post-mortem single-nucleus RNA-seq of prefrontal cortex (36 ROSMAP participants: 12 *ABCA7* LoF carriers and 24 matched non-carriers) is in the AD Knowledge Portal (Synapse syn53461705) under controlled access, with a redacted browsable version at the Broad Single Cell Portal (SCP3182). It is not in GSE299277. No deliverable in section 1 depends on it, and you cannot compare iN results with the post-mortem results.
- The post-mortem snRNA-seq of carriers and non-carriers of the common variant p.Ala1527Gly (Synapse syn52293417, controlled) is also absent.
- Lipidomics, metabolomics and imaging data are in Dryad (10.5061/dryad.zcrjdfnn5) and OSF; they are not sequencing data and are not provided.

## 6. Known structure and caveats in the data

- Only two WT wells were sequenced, against five wells for each other group, so the WT group is small.
- All 17 libraries come from one differentiation and one RNA-extraction batch. Wells are technical replicates, so between-well variation underestimates the variation between independent differentiations.
- The lines are isogenic: they share the parental genome except at the *ABCA7* edit. Clonal selection after editing can, however, introduce differences between lines that are unrelated to *ABCA7* itself, and with one clone per variant these cannot be separated from the variant's effect.
- The treatment comparison exists only within p.Tyr622\*.
- A second, smaller differentiation batch (wells pooled in pairs: p.Glu50fs\*3 and p.Tyr622\* with and without CDP-choline, no WT) was also sequenced but is not in the deposit.
- The libraries are unstranded (Nextera tagmentation of full-length cDNA).
- `counts.txt` includes genes of every biotype, including mitochondrially encoded genes and non-coding RNAs.

## 7. Prior knowledge

- **ABCA7**: an ATP-binding cassette transporter that moves phospholipids across membranes (floppase activity). It maintains membrane asymmetry and supports phospholipid efflux to apolipoproteins (Wang et al. 2003; Abe-Dohmae et al. 2004; Tomioka et al. 2017). PC and lysophosphatidylcholine (LPC) are among its proposed substrates.
- **Genetics of AD risk**: rare *ABCA7* premature-termination-codon variants (nonsense, frameshift, splice) presumably cause haploinsufficiency and raise AD risk about twofold (Steinberg et al. 2015; Holstege et al. 2022). The common missense p.Ala1527Gly (rs3752246) has an odds ratio of about 1.15 (Naj et al. 2011; Kunkle et al. 2019; Holstege et al. 2022).
- **Earlier functional work**: ABCA7 loss alters amyloid processing (Satoh et al. 2015). In mice, ABCA7 deficiency promotes amyloid deposition, impairs amyloid clearance and increases glial inflammatory responses (Kim et al. 2013; Fu et al. 2016; Aikawa et al. 2019). In human cells and tissue, disturbances of lipid metabolism have been proposed as the link between ABCA7 dysfunction and AD risk, including altered mitochondrial lipid metabolism in ABCA7-deficient neurons (Kawatani et al. 2023), plasma lipidome changes (Liu et al. 2021) and a review by Duchateau et al. (2024). Most of this work used complete knockouts rather than patient variants.
- **PC metabolism (textbook)**: PC is made de novo by the Kennedy (CDP-choline) pathway, from choline through phosphocholine and CDP-choline to PC, and its fatty-acyl chains are then remodelled (the Lands cycle). Cells take up choline through dedicated transporters.
- **Reference resources**: MitoCarta3.0 (Broad Institute) is an inventory of human genes encoding mitochondrial proteins, annotated with MitoPathways. Curated pathway collections for human genes include WikiPathways, Gene Ontology Biological Process, KEGG and Reactome, and dated versioned releases of each are distributed by gene-set library resources.

## 8. Reporting conventions

- Report each comparison as LoF relative to WT, and as CDP-choline relative to vehicle, so that a positive change means higher expression in the LoF line or with treatment.
- State the replicate unit (wells from one differentiation), and do not describe results as replicated across independent differentiations.
