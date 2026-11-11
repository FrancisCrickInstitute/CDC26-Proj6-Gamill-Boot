# Background: Single-nucleus atlas of entorhinal cortex in Alzheimer's disease

Source: Grubman et al. (2019), Nature Neuroscience 22, 2087–2097. DOI 10.1038/s41593-019-0539-4. Methods withheld.

## 1. Question and hypotheses

Little is known about how individual brain cell types contribute to Alzheimer's disease (AD). Bulk-tissue transcriptomes of late-onset AD brains point to a gain of connectivity among microglial genes and a loss among neuronal genes (Zhang et al. 2013), but bulk tissue cannot say whether such changes reflect altered expression within a cell type or a shift in how many cells of each type are present, for example through microglial expansion (Füger et al. 2017) or neuronal loss (Whitehouse et al. 1982). Genome-wide association studies (GWAS) have found many AD susceptibility loci, yet the cell types in which the implicated genes act are largely unknown.

The authors set out to describe gene expression in single nuclei from the entorhinal cortex of people with AD and of controls, and asked:

- Which genes and biological functions differ between AD and control within each major brain cell type, and which of those differences are shared across cell types?
- Is there heterogeneity within each cell type, and do nuclei from AD and control brains occupy the same or different transcriptional states?
- In which cell types, and in which states within them, are genes implicated by AD GWAS expressed and altered?
- Which transcription factors are predicted to drive the change from the states seen in control brains to the states seen in AD brains, and are GWAS genes among the genes those factors control?

The hypotheses they started from were that gene regulatory networks drive specific transcriptional changes in different cell types in AD, and that AD GWAS genes take part in cell-type-specific transcription factor networks that move cells from a healthy to a diseased state.

Deliverables. Those in the first list can be attempted with the deposit described in section 5 alone. Those in the second list also need an external public resource that section 5 describes and that is not part of the deposit.

From the deposit alone:

1. The major brain cell types present, the number of nuclei of each, and the genes that distinguish each type, including genes not already in established marker sets.
2. For each cell type, the genes and the functional categories that differ between AD and control, and which changes are specific to one cell type or shared by several.
3. The distinct transcriptional states within each cell type, their make-up by disease status, and the genes and functions that characterise each.
4. For each cell type, the transcription factors predicted to drive the change from control-associated to AD-associated states.

Needing an external resource (section 5):

5. The cell-type specificity of AD GWAS genes, how those genes change in AD within the states of each cell type, and which of them sit downstream of the transcription factors in deliverable 4 (needs the GWAS gene list).
6. How the cell-type-level AD changes compare with a published single-nucleus study of AD prefrontal cortex and with published bulk-tissue AD expression studies; how the neuronal and astrocytic states relate to published neuronal subtypes and astrocyte populations (needs the published gene lists and reference data).

## 2. Biological system

- Organism: human, post-mortem brain tissue from the Victorian Brain Bank (Australia).
- Tissue: entorhinal cortex, a region affected early in AD (de Toledo-Morrell et al. 2000).
- Condition: Alzheimer's disease versus non-diseased controls. Donors were allocated to the disease or control group on overall amyloid and tau pathology; the AD donors also had a clinical history of dementia.
- Donors in the final dataset: six AD and six controls, described by the authors as sex- and age-matched, mean age 77.6 years (range 67.3–91), with APOE genotypes E3/E3, E3/E4, E4/E4 and E2/E4.
- AD donors are Braak stage VI with numerous diffuse and neuritic amyloid-β plaques; controls have no plaques or occasional diffuse cortical plaque.
- Cholinergic neurons are known to be especially vulnerable in AD (Whitehouse et al. 1982).

## 3. Experimental design

Two groups, AD and control. Each sequencing library holds nuclei from two donors of the same group, pooled before capture. The two donors in a library were chosen at random within the group. No sample barcoding (hashing) was used and no donor genotypes are available.

Eight libraries were made (four AD, four control; sixteen donors). Six libraries (three AD, three control; twelve donors) form the dataset; the other two are not part of it (see section 6).

The design supports one main comparison, AD versus control, within each cell type. Disease status is a property of the library: every nucleus in a library has the same status.

Sample table (Supplementary Table 1 of the paper). "Donor 1" and "donor 2" are the brain bank's order within a library; the data do not say which nuclei belong to which donor. PMI is the post-mortem interval as tabulated (hours presumed; the table gives no unit).

| Library | Donor | Group | Age (y) | Sex | PMI | APOE | Braak | Amyloid-β plaque | In dataset |
|---|---|---|---|---|---|---|---|---|---|
| AD1_AD2 | 1 | AD | 91 | M | 8 | not available | VI | not tabulated | yes |
| AD1_AD2 | 2 | AD | 83.8 | M | 10 | E3/E4 | VI | numerous diffuse and neuritic | yes |
| AD3_AD4 | 1 | AD | 67.8 | F | 21 | not available | VI | numerous diffuse and neuritic | yes |
| AD3_AD4 | 2 | AD | 83 | F | 34 | E3/E3 | VI | numerous diffuse and neuritic | yes |
| AD5_AD6 | 1 | AD | 73 | M | 9.5 | E4/E4 | VI | numerous diffuse and neuritic | yes |
| AD5_AD6 | 2 | AD | 74.6 | M | 30 | E3/E4 | VI | numerous diffuse and neuritic | yes |
| AD7_AD8 | 1 | AD | 89.4 | M | 13 | E4/E4 | VI | numerous diffuse and neuritic | no |
| AD7_AD8 | 2 | AD | 83.8 | M | 14 | E3/E4 | V | numerous diffuse and neuritic | no |
| Ct1_Ct2 | 1 | Control | 67.3 | F | 24 | E3/E3 | – | occasional diffuse plaque in cortex | yes |
| Ct1_Ct2 | 2 | Control | 82.7 | F | 28.5 | E3/E3 | – | none | yes |
| Ct3_Ct4 | 1 | Control | 72.6 | M | 42.5 | E3/E3 | – | none | yes |
| Ct3_Ct4 | 2 | Control | 75.6 | M | 46 | E3/E4 | – | none | yes |
| Ct5_Ct6 | 1 | Control | 77.5 | M | 53.5 | E3/E3 | – | none | yes |
| Ct5_Ct6 | 2 | Control | 82.7 | M | 27 | E2/E4 | – | none | yes |
| Ct7_Ct8 | 1 | Control | 90.8 | M | 32.5 | E2/E3 | – | none | no |
| Ct7_Ct8 | 2 | Control | 84.7 | M | 39.5 | E3/E3 | – | occasional diffuse plaque in cortex | no |

There is no technical replication, and the authors state that experimental replication was not attempted. Sample size was not set by a power calculation. Data collection and analysis were not blind to group.

## 4. Sample preparation and sequencing

- Nuclei, not whole cells, were profiled. Tissue was homogenised with a glass dounce in ice-cold Nuclei EZ Prep buffer (Sigma NUC101), following Habib et al. (2017), incubated on ice for 5 min, pelleted (500 g, 5 min, 4 °C), washed, and resuspended in a suspension buffer of PBS, 1 % BSA and 0.2 U/µl RNase inhibitor at 10^6 nuclei per 400 µl, then passed through a 40 µm strainer.
- Nuclei were stained with DAPI (1:1,000) and sorted on a BD Influx (70 µm nozzle, 21–22 p.s.i.). The gate was forward and side scatter, singlets, then DAPI-positive events; DAPI-positive singlets were taken as nuclei. No cell-type enrichment or depletion was applied, so all nucleated cell types of the tissue can be present. Sorted samples were reported as more than 99 % pure.
- Sorted nuclei were counted twice and loaded on a 10x Genomics Chromium. The number of nuclei loaded per library is not reported.
- Libraries: Chromium Single Cell 3′ Library & Gel Bead Kit v2 (PN-120237), 18 cDNA pre-amplification cycles. The chemistry is 3′-biased, so transcript isoforms cannot be resolved.
- Sequencing: all libraries on one high-output lane of an Illumina NextSeq 500. Read lengths and target depth per nucleus are not reported. Sequencing saturation was high, 83.2 % to 97.4 % across libraries, which indicates shallow, near-exhausted libraries.

## 5. Data

What the paper used, and where each part is:

| Dataset | Where | Handed to the analyst |
|---|---|---|
| Single-nucleus RNA-seq of entorhinal cortex, six libraries, twelve donors | GEO GSE138852 | Yes |
| AD GWAS gene lists: NHGRI-EBI GWAS Catalog (Buniello et al. 2019), traits "Alzheimer's disease" (EFO-0000249), "Alzheimer's disease biomarker measurements" (EFO-0006514), "late-onset Alzheimer's disease" (EFO-1001870) and "Alzheimer's disease neuropathologic change" (EFO-0006801) | Public catalogue, not in GSE138852 | No |
| Per-cell-type AD differential expression tables from a single-nucleus study of prefrontal cortex, 24 donors with and 24 without AD pathology (Mathys et al. 2019, their Supplementary Table 2) | Publication supplement, not in GSE138852 | No |
| Single-nucleus expression of 3,042 human cortical neurons in 16 subtypes, 8 excitatory and 8 inhibitory (Lake et al. 2016) | Public, not in GSE138852 | No |
| Marker gene sets of five astrocyte populations (John Lin et al. 2017) and of pan-reactive, A1 and A2 reactive astrocytes (Liddelow et al. 2017) | Publication supplements, not in GSE138852 | No |
| Bulk microarray AD gene lists from laser-captured hippocampus (Blalock et al. 2011) and neocortex (Tan et al. 2010) | Publications, not in GSE138852 | No |

Every dataset the authors generated themselves is in GSE138852; nothing they generated is withheld. The other rows are published resources from other groups.

The GSE138852 deposit, as inspected after download:

- A dense comma-separated table of raw integer counts, 13,214 nuclei by 10,850 genes. No normalised matrix is included.
- A comma-separated per-nucleus covariate table giving the disease group (AD or control), the authors' cell-type label, and the authors' label for a finer grouping within each cell type.
- The count table is not the full output of read processing. It has already been restricted by the authors to the nuclei and the genes they kept, so the nuclei they rejected and the genes they dropped are absent and cannot be recovered from the deposit. The gene set is roughly a third of an annotated human gene catalogue.
- The deposit as inspected lists no per-nucleus donor identity. Disease group is given per nucleus; the two donors pooled in each library are not separated.
- The deposit as handed over consists of these processed tables only. Raw reads and alignments are not part of it.

The starting layer for the analyst is therefore the count table. The cell-type labels and the within-type group labels in the covariate table are the authors' analysis output. They are not to be used as input, as a reference for annotating nuclei, or to tune any choice; only the disease group may be used. The same applies to the authors' web application at adsn.ddnetbio.com, which serves their processed results.

## 6. Known structure and caveats in the data

- Disease status is completely confounded with library: three libraries are all AD, three are all control, and no library contains both. Any library-level technical effect is inseparable from disease on these data alone.
- Each library mixes two donors. Donor identity is not labelled in the deposit, so donor-to-donor variation cannot be separated from the tables provided. A droplet that captured nuclei from both donors of a library is a doublet that expression data alone do not flag.
- Sex is uneven. Both donors of AD3_AD4 and both donors of Ct1_Ct2 are female; the donors of the other four libraries are male. Sex is therefore constant within a library and can be read from the library where the library of a nucleus is known.
- Post-mortem interval differs between groups: 8 to 34 for the AD donors in the dataset and 24 to 53.5 for the controls. Post-mortem interval is known to change the abundance of a defined set of transcripts in human cerebral cortex (Zhu et al. 2017).
- Age spans 67.3 to 91 years. The two oldest AD donors share library AD1_AD2, and the authors note that this library has lower gene detection per nucleus than the others.
- Two libraries, AD7_AD8 and Ct7_Ct8, were sequenced but are not in the dataset or the deposit.
- These are nuclear transcriptomes at low depth. Most captured RNA is nuclear and partly unspliced, per-nucleus gene detection is low, and lowly expressed genes drop out frequently.
- Group sizes are small (six donors per group in three libraries per group), and the authors state that larger cohorts are needed to measure the effect of inter-individual variation and of factors such as age.

## 7. Prior knowledge

Cell types of the tissue and their markers:

- Six major lineages are expected in adult human cortex: neurons, astrocytes, oligodendrocytes, oligodendrocyte progenitor cells (OPCs), microglia and endothelial cells.
- Curated marker gene sets for these six lineages, drawn from independent human and mouse single-cell datasets including Zeisel et al. (2015) and Darmanis et al. (2015), were published by McKenzie et al. (2018, Sci. Rep. 8, 8868).
- Human cortical neurons have been divided into 16 subtypes, eight excitatory (Ex1–8, with cortical layer preferences) and eight inhibitory (In1–8, including VIP, NDNF, CCK, PVALB and SST classes) by single-nucleus sequencing of six cortical regions (Lake et al. 2016).
- Five astrocyte populations with distinct marker sets have been described in adult brain (John Lin et al. 2017). Reactive astrocytes have been divided into A1 and A2 profiles with pan-reactive, A1-specific and A2-specific gene sets, defined in mouse (Liddelow et al. 2017).

Alzheimer's disease:

- GWAS susceptibility loci for AD are enriched in genes of endocytic and microglial pathways (Huang et al. 2017; Lambert et al. 2013). Rare-variant and exome studies also point to microglial innate immunity (Sims et al. 2017; Bis et al. 2018).
- Bulk transcriptomes of late-onset AD brain show altered gene network structure, with gain of microglial and loss of neuronal gene connectivity (Zhang et al. 2013).
- A single-nucleus study of prefrontal cortex from 48 ROSMAP participants (Mathys et al. 2019) reported AD-associated expression changes per cell type. It classified donors by pathology alone, sampled a different region and used a larger cohort than the present study.
- Single-cell transcriptomes of the developing human prefrontal cortex are available (Zhong et al. 2018).

Other resources that exist:

- A curated catalogue of human transcription factors (Lambert et al. 2018).
- A list of genes whose expression in cerebral cortex is associated with post-mortem interval (Zhu et al. 2017).
- Public collections of gene sets for pathways and Gene Ontology terms.

Known artefacts of the protocol: nuclear preparations under-represent cytoplasmic transcripts; droplet capture produces doublets at a rate that rises with loading; 3′ tag counting cannot separate isoforms.

## 8. Reporting conventions

- State the direction of every expression difference as AD relative to control.
- Report the number of nuclei per cell type, and per library within each cell type, alongside any composition statement, because libraries need not contribute equal numbers of nuclei.
- Where a state within a cell type is described as AD-associated or control-associated, give the proportion of its nuclei from each group.
