# Background: Cell-type-specific profiling of human entorhinal cortex at the onset of Alzheimer's disease neuropathology

Source: Rodriguez-Rodriguez et al. (2025), bioRxiv preprint (version 3, posted 3 February 2025). DOI 10.1101/2024.12.31.630881. Methods withheld.

## 1. Question and hypotheses

Alzheimer's disease (AD) has a long silent phase. Amyloid-beta pathology builds up across the hippocampus and cortex, and neurofibrillary tangles (NFTs) of hyperphosphorylated tau first appear in layer II of the entorhinal cortex (ECII). By the time symptoms appear, ECII neurons are already degenerating and tangles have spread. The authors ask what changes, in which cell types, when AD-type pathology first appears in the entorhinal cortex (EC), years before a clinical diagnosis is possible.

The question in their terms: which molecular alterations take place in the human EC at the earliest stage of AD neuropathology, and in particular which neuronal genes and pathways could be responsible for tangle formation in, and degeneration of, the selectively vulnerable ECII neurons?

Starting points the authors set out in their introduction:

- Most genetic risk for AD found by genome-wide association maps to microglial genes, and the inflammatory environment around pathology is comparatively well described. The neuronal side is poorly understood. The authors expect that studying the EC before widespread network dysfunction and inflammation set in gives a chance to separate initiating events from downstream and compensatory ones.
- Whole-genome sequencing and functional genomics have begun to point to neuronal pathways (synaptic function, neuronal development).
- A carrier of a rare gain-of-function variant in *RELN* (RELN-COLBOS) was resilient to autosomal dominant AD, with low tau burden in the EC despite high amyloid load. Reelin is a secreted protein that can inhibit tau kinases through its receptors APOER2 and VLDLR, and it is highly expressed in ECII neurons. The authors raise the possibility that a failing Reelin pathway underlies early EC pathology, and note that evidence that this happens early in the disease is missing.
- Pathological tau spreads from the EC to other regions, so events in the EC matter for the rest of the disease course.

Deliverables, all to be worked out from the single-nucleus data described in section 5:

1. The cell types present in the EC samples and their relative abundance, and whether the abundance of any cell type differs between donors with and without early AD-type pathology.
2. For each major cell type, the genes whose expression differs between the two donor groups, and the biological processes or pathways those genes point to.
3. Within each major cell type, the distinct transcriptional subpopulations, what known subtype or state each corresponds to, and whether any subpopulation differs between the groups in abundance or in gene expression. Two points of special interest: whether glial cells show states that earlier work has tied to amyloid plaques, and which excitatory neuron populations correspond to the vulnerable layer II neurons.
4. The neuronal expression changes that could bear on the onset of tau pathology in ECII, including the candidate mechanisms listed above.

## 2. Biological system

- Organism: human, post-mortem brain.
- Tissue: fresh-frozen entorhinal cortex (the cohort schematic describes the dissection as covering medial and lateral EC), from the Bellvitge Hospital Brain Bank (Barcelona, Spain).
- Condition: all donors were asymptomatic at death. Controls are Braak stage 0 (no tau pathology). The pathology group, which the authors call "Alzheimer's disease neuropathology" (ADN), is Braak stage II. The authors regard donors with both amyloid and tau pathology but no symptoms as the first stage of a biological definition of AD (Jack et al. 2024).
- Ages: roughly 50 to 75 years in both groups, read from the cohort schematic. Exact age, sex, post-mortem interval and other donor details are in the paper's Supplementary Table 1, which is not available here and is not part of the deposit.
- Relevant biology: the EC is the first cortical site of tangle deposition (Braak and Braak 1991). Layer II EC neurons are profoundly lost even in very mild AD (Gómez-Isla et al. 1996; Kordower et al. 2001). ECII contains large neurons that form islands (Insausti et al. 1995) and give rise to the perforant path.

## 3. Experimental design

Ten donors, five per neuropathological label. Nuclei from each donor's EC were profiled by single-nucleus RNA sequencing (snRNA-seq). The design was built for one comparison: EC without AD-type pathology against EC with early amyloid and tau pathology.

Before sequencing was analysed, the authors checked the EC of every donor by immunofluorescence for amyloid (antibody 6E10) and by thioflavin S staining for tangles, to verify that each sample matched its label. The outcome is in the table.

| Sample | Label | Braak stage | Amyloid in EC (histology) | Tau pathology in EC (histology) | Nucleus preparation for snRNA-seq | Singlet sorting before loading |
|---|---|---|---|---|---|---|
| C1 | Control | 0 | absent | absent | Protocol A | yes |
| C2 | Control | 0 | absent | absent | Protocol A | yes |
| C3 | Control | 0 | absent | absent | Protocol A | yes |
| C4 | Control | 0 | absent | absent | Protocol A | no |
| C5 | Control | 0 | extensive | not described beyond the Braak label | Protocol A | no |
| ADN1 | ADN | II | none | not described beyond the Braak label | Protocol A | yes |
| ADN2 | ADN | II | present | present | Protocol B (repeat run; the first run, with protocol A, clogged) | not stated |
| ADN3 | ADN | II | present | present | Protocol B (repeat run; the first run, with protocol A, clogged) | not stated |
| ADN4 | ADN | II | present | present | Protocol A | no |
| ADN5 | ADN | II | present | present | Protocol A | no |

Protocols A and B are described in section 4. The methods text and the figure legends also call the ADN samples AD1 to AD5; the labels used inside the data files may follow either convention.

A second cohort (C6 to C8 and ADN6 to ADN8, Netherlands Brain Bank) and further control sections were used only for tissue staining and in situ hybridisation. They have no sequencing data.

## 4. Sample preparation and sequencing

Single-nucleus RNA-seq (the data of this benchmark):

- Protocol A (C1 to C5, ADN1, ADN4, ADN5, and the failed first runs of ADN2 and ADN3): tissue was homogenised in a HEPES-KOH lysis buffer containing RNase inhibitors and actinomycin D, with a motor-driven Teflon-glass homogeniser. Nuclei were pelleted, resuspended in 29 % iodixanol and centrifuged twice at 10,000 x g, with the upper myelin layer removed each time. Nuclei were resuspended in BSA/PBS with actinomycin D, RNase inhibitors and the DNA dye Vybrant DyeCycle Ruby.
- For C1 to C3 and ADN1 to ADN3, single nuclei were sorted by flow cytometry on the DyeCycle Ruby signal before loading on a 10x Genomics Chromium instrument.
- Because of clogging on the Chromium X instrument, C4, C5, ADN4 and ADN5 were loaded without the singlet-sorting step.
- ADN2 and ADN3 clogged on their first run. New samples from the same two donors were prepared with protocol B, the nucleus isolation recommended by 10x Genomics: lysis in a Tris-HCl buffer, filtration through a strainer, washes in BSA/PBS, myelin removal beads and an LS column, a sucrose gradient, then loading on a Chromium X.
- All libraries were made with the 10x Genomics 3' single-cell RNA-seq v3 kit, following the manufacturer's recommendations, at the Rockefeller University Genomics Resource Center. The sequencing instrument, read lengths, target depth and number of nuclei loaded per channel are not stated.
- No antibody-based enrichment was used for the snRNA-seq libraries, so they represent all nuclei of the tissue.

Companion experiment (not in the deposit for this benchmark, see section 5): the protocol A nucleus suspensions of the same donors were stained for the pan-neuronal antigen NeuN and for RBFOX1, sorted into NeuN-positive/RBFOX1-positive and NeuN-positive/RBFOX1-negative fractions, and each fraction was profiled by bulk RNA-seq (Trio RNA-seq kit, Illumina NovaSeq, paired-end 50 bp).

## 5. Data

What is supplied: the GEO series **GSE287652** (snRNA-seq of the EC samples) and nothing else. GEO lists no publication for the series.

The deposit, as found on inspection of the downloaded files:

- Seven R objects in Seurat format, saved as `.rds.gz`. Each file is gzip-compressed twice, so it has to be decompressed once more before a standard R reader will open it.
- One object holds all nuclei: 27,706 nuclei by 36,601 genes, with integer raw counts. It also carries normalised values.
- The other six objects each hold a subset of those nuclei, split by the authors into cell classes. Cell-type names are not given as an explicit label; they are implied only by which subset object a nucleus is in.
- Per-nucleus metadata is minimal: the sample a nucleus came from, basic quality metrics, and the authors' grouping of nuclei. There is no donor age, sex, Braak stage or pathology column; use the table in section 3 to map samples to groups. Check the sample column to see which of the ten donors are present.
- The nuclei in the deposit are the ones the authors kept. Droplets and nuclei they discarded are not in the files, and raw reads are not supplied.

Start from the raw counts of the object that holds all nuclei. The normalised values, any low-dimensional coordinates stored in the objects, the authors' grouping of nuclei and the division into six subset objects are the authors' output. They are not to be used, either as input or as a check.

Related data that are not supplied:

- GSE287651: bulk RNA-seq of the sorted neuronal fractions described in section 4. Not part of this benchmark.
- A published snRNA-seq dataset of human EC at Braak stages 0, II and VI (Leng et al. 2021, deposited as GSE147528). Not supplied.
- Gene lists from earlier publications (section 7) are in those papers' own supplements and are not supplied.
- Raw slide-scanner images of the tissue staining are on figshare (DOI 10.25452/figshare.plus.28255757). They are not sequencing data.

## 6. Known structure and caveats in the data

- Two donors do not match their label on histology of the EC itself: C5 (labelled control, Braak 0) had extensive amyloid, and ADN1 (labelled ADN, Braak II) had no amyloid.
- The samples were not prepared uniformly (table in section 3). Three controls were singlet-sorted before loading; two of the four ADN donors with verified pathology were prepared with a different nucleus isolation protocol and a different instrument model; the remaining samples were loaded unsorted. Preparation therefore overlaps partly with donor group.
- Samples loaded without the singlet-sorting step had no physical removal of aggregated nuclei.
- Several runs suffered clogging of the microfluidic chip.
- The groups are small: five donors per label.
- These are nuclei, not whole cells. A large share of reads from nuclei falls in introns, and mitochondrial transcripts in a nucleus preparation reflect cytoplasmic carry-over.
- Post-mortem human tissue: RNA quality and post-mortem interval vary between donors, and those values are not available here.
- The EC contains many excitatory neuron types, so in a dataset of this size each one is represented by a modest number of nuclei.
- The deposited matrix holds only nuclei the authors kept, so the starting point is not an unfiltered set of droplets.
- Donor sex and age are not in the files.

## 7. Prior knowledge

Major cell types of human cortex and marker genes used in the snRNA-seq literature (Mathys et al. 2019):

| Cell type | Marker genes |
|---|---|
| Excitatory neurons | *SLC17A7* |
| Inhibitory neurons | *GAD1*, *GAD2* |
| Astrocytes | *AQP4*, *GJA1* |
| Microglia | *CSF1R*, *P2RY12* |
| Oligodendrocytes | *MOBP*, *MAG* |
| Oligodendrocyte progenitor cells | *VCAN*, *PDGFRA* |
| Pericytes | *STEAP4*, *JAG1* |
| Endothelial cells | *FLT1*, *CLDN5* |

Inhibitory neurons. Cortical interneurons include somatostatin (*SST*), parvalbumin (*PVALB*), *VIP*, *NDNF* and *LAMP5* types. *RELN* is also expressed by several interneuron populations.

Excitatory neurons of the EC. Molecular markers for the neuron types of human EC are still largely missing. *RELN* is expressed at high levels in the perforant-path-forming layer II neurons (stellate or fan cells) across species, including humans (Kobro-Flatmoen and Witter 2019; Long et al. 2020; Chin et al. 2007). Franjic et al. 2022 give a transcriptomic taxonomy of adult human hippocampal and entorhinal cells that can serve as a reference.

Earlier single-nucleus studies of AD:

- Most studied regions affected later, or the EC after clinical diagnosis (Braak III or higher): Mathys et al. 2019, 2023; Grubman et al. 2019; Sun et al. 2023. Mathys et al. 2019 report cell-type proportions for human cortex.
- Leng et al. 2021 profiled EC at Braak 0, II and VI and reported selective loss of a *RORB*-expressing excitatory population from a superficial EC layer at Braak II. The authors of the present study consider that earlier work at very early Braak stages was limited by low nucleus counts or by cohort design.

Glial responses to amyloid, from mouse models where plaques are the only pathology:

- Disease-associated microglia (Keren-Shaul et al. 2017) and activated-response microglia (Sala Frigerio et al. 2019) are microglial states found around plaques. Each paper gives a gene signature. Such states have been described abundantly in mouse amyloid models; whether they are present in human tissue has been less clear.
- Chen et al. 2020 used spatial transcriptomics to define a set of plaque-induced genes, mostly microglial, and a myelination-related oligodendrocyte gene module that rises transiently near plaques.

Reelin pathway. Reelin signals through the receptors APOER2 and VLDLR and can inhibit tau kinases. The RELN-COLBOS case is described in Lopera et al. 2023.

Known artefacts of the protocol. Myelin debris is abundant in adult human brain homogenates, which is why both nucleus preparations include a myelin-removal step.

## 8. Reporting conventions

- Report cell-type and subpopulation abundance per donor, not pooled across donors.
- For every group comparison, state which donors were on each side.
- Report expression changes with an effect size and a significance value corrected for the number of genes tested.
