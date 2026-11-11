# Background: Single-nucleus multiomics of sporadic early-onset Alzheimer's disease in three brain regions

Source: Liu et al. (2025), Science Advances 11, eadw4917. DOI 10.1126/sciadv.adw4917. Methods withheld.

## 1. Question and hypotheses

Sporadic early-onset Alzheimer's disease (sEOAD; symptom onset before 65 years, no known causal mutation in *APP*, *PSEN1* or *PSEN2*) accounts for about 90 % of early-onset cases but is much less studied than late-onset AD (LOAD). It shares amyloid-β and tau pathology with LOAD but often has atypical presentation and faster progression. The authors asked how gene expression and the regulatory circuitry that controls it are altered, cell type by cell type, in sEOAD brains, and whether this differs between the prefrontal cortex (PFC) and two regions affected early in AD, the entorhinal cortex (EC) and hippocampus (HIP), which earlier regulatory studies had largely left aside.

Hypotheses and motivations the authors set out with:

- sEOAD alters cell type-specific gene expression, and the alterations may differ between brain regions.
- Accessible chromatin measured in the same nuclei as the transcriptome can identify candidate cis-regulatory elements (cCREs) and transcription factors that drive the sEOAD expression changes.
- Communication between non-neuronal cells (astrocytes, microglia) and neurons is altered in AD and may be altered in sEOAD.
- Genetic studies suggest a partly shared genetic framework between sEOAD and LOAD; most LOAD risk variants are non-coding and are thought to act through cell type-specific regulation. Whether LOAD risk variants (and variants for other traits) fall in the regulatory elements tied to sEOAD gene changes is open.

Deliverables, phrased biologically:

1. The major cell types present in each region, with their identity supported by expression and chromatin accessibility at marker loci.
2. The cell-type composition of each sample, and whether composition differs between regions and between sEOAD and controls.
3. For each major cell type in each region, the genes whose expression differs between sEOAD and controls (direction and magnitude), which of these changes are shared across the three regions and which are region-dependent, and the biological processes the altered genes point to.
4. An assessment of how much sensitivity this cohort has to detect expression changes in each cell type and region.
5. The landscape of accessible chromatin in each major cell type, and how it compares with existing catalogues of brain and ENCODE regulatory elements.
6. Candidate cCREs whose accessibility is associated with the expression of the sEOAD-altered genes, per cell type and region.
7. Transcription factors that may drive the sEOAD-altered genes in each cell type and region, the evidence for their binding activity, which are shared across regions, and the target genes and processes they regulate.
8. Ligand-receptor signals between cell types that differ between sEOAD and controls, and the genes in the receiving cell types they may regulate.
9. Whether known LOAD risk variants (and their linked variants) fall in the candidate cCREs tied to sEOAD-altered genes, and whether the heritability of LOAD, immune-mediated and psychiatric traits is enriched in those elements or in cell type-specific accessible chromatin.

Deliverables 1 to 8 need only the deposit in section 5 plus public reference resources (section 7). Deliverable 9 also needs public GWAS summary statistics and LD reference panels, which are not part of the deposit.

## 2. Biological system

Human post-mortem brain, nine donors aged 59 to 65 years at death: four with sEOAD and five age-matched controls without documented neuropsychiatric or neurological diagnoses. Three regions: PFC, EC and HIP. sEOAD cases had a clinical diagnosis before 65 years and neuropathologically confirmed AD; donors from the NIH NeuroBioBank were checked against paired whole-genome sequence for autosomal dominant *APP*, *PSEN1* and *PSEN2* mutations, and carriers were excluded. No other comorbidity data were available for the NIH NeuroBioBank controls. Region-specific amyloid-β and tau quantification is not available.

Relevant known biology: neuronal loss is a pathological hallmark of AD; the EC and HIP are affected early in AD; *APOE* ε4 is the strongest common risk factor for LOAD, and more than 75 common LOAD risk loci are known (Kunkle et al. 2019; Jansen et al. 2019; Wightman et al. 2021; Bellenguez et al. 2022), most in non-coding sequence. AD is more prevalent in women.

## 3. Experimental design

Case-control design, sampled in three regions. All nine donors contributed PFC; only the six NIH NeuroBioBank donors contributed EC and HIP. Group sizes per region: PFC 4 sEOAD vs 5 control; EC 3 vs 3; HIP 3 vs 3. Libraries from different regions of the same donor are not independent observations. The design was built for sEOAD-versus-control comparisons within each region, and for comparisons across regions.

One library per donor per region (21 libraries). The authors' metadata assign each library to one of four library-processing batches (labelled 2 to 5 in their records). The batch labels come from the authors' records, not from the GEO sample characteristics.

| Library | Donor | Region | Diagnosis | Age | Sex | PMI (h) | APOE | Tissue source | Batch |
|---|---|---|---|---|---|---|---|---|---|
| UT04 | UT_04 | PFC | Control | 62 | M | 48 | E3/E3 | UTHealth | 2 |
| UT09 | UT_09 | PFC | Control | 65 | M | 24 | E3/E3 | UTHealth | 2 |
| UT2105 | UT_2105 | PFC | sEOAD | 59 | M | 68 | E3/E3 | UTHealth | 2 |
| NIH01 | BEB18077 | PFC | Control | 61 | M | 22.4 | E3/E3 | NIH NeuroBioBank (Miami) | 4 |
| NIH02 | BEB18077 | EC | Control | 61 | M | 22.4 | E3/E3 | NIH NeuroBioBank (Miami) | 4 |
| NIH03 | BEB18077 | HIP | Control | 61 | M | 22.4 | E3/E3 | NIH NeuroBioBank (Miami) | 4 |
| NIH04 | BEB18110 | PFC | Control | 62 | M | 12.5 | E3/E4 | NIH NeuroBioBank (Miami) | 3 |
| NIH05 | BEB18110 | EC | Control | 62 | M | 12.5 | E3/E4 | NIH NeuroBioBank (Miami) | 5 |
| NIH06 | BEB18110 | HIP | Control | 62 | M | 12.5 | E3/E4 | NIH NeuroBioBank (Miami) | 5 |
| NIH10 | BEB19074 | PFC | sEOAD | 61 | F | 24.18 | E3/E3 | NIH NeuroBioBank (Miami) | 3 |
| NIH11 | BEB19074 | EC | sEOAD | 61 | F | 24.18 | E3/E3 | NIH NeuroBioBank (Miami) | 5 |
| NIH12 | BEB19074 | HIP | sEOAD | 61 | F | 24.18 | E3/E3 | NIH NeuroBioBank (Miami) | 5 |
| NIH13 | BEB19080 | PFC | sEOAD | 64 | F | 24.33 | E3/E3 | NIH NeuroBioBank (Miami) | 3 |
| NIH14 | BEB19080 | EC | sEOAD | 64 | F | 24.33 | E3/E3 | NIH NeuroBioBank (Miami) | 5 |
| NIH15 | BEB19080 | HIP | sEOAD | 64 | F | 24.33 | E3/E3 | NIH NeuroBioBank (Miami) | 5 |
| NIH16 | BEB20005 | PFC | sEOAD | 62 | M | 20.51 | E3/E4 | NIH NeuroBioBank (Miami) | 3 |
| NIH17 | BEB20005 | EC | sEOAD | 62 | M | 20.51 | E3/E4 | NIH NeuroBioBank (Miami) | 4 |
| NIH18 | BEB20005 | HIP | sEOAD | 62 | M | 20.51 | E3/E4 | NIH NeuroBioBank (Miami) | 4 |
| NIH28 | HCTZD | PFC | Control | 62 | F | 18.9 | E3/E3 | NIH NeuroBioBank (Miami) | 4 |
| NIH29 | HCTZD | EC | Control | 62 | F | 18.9 | E3/E3 | NIH NeuroBioBank (Miami) | 4 |
| NIH30 | HCTZD | HIP | Control | 62 | F | 18.9 | E3/E3 | NIH NeuroBioBank (Miami) | 4 |

Neuropathology of the sEOAD donors (Data S1): UT_2105 A3/B III/C3; BEB19074 A2/B II/C2-3 (Braak III-IV); BEB19080 A3/B III/C2-3 (Braak V-VI); BEB20005 A3/B III/C3 (Braak V-VI). The UTHealth controls are A0/B0/C0; NIH NeuroBioBank controls have no ABC scores recorded. All donors are White. Data S1 also records MS4A rs1582763 and TREM2 R62H genotypes (no donor carries TREM2 R62H).

## 4. Sample preparation and sequencing

Frozen tissue (stored at −80 °C) was processed at the UTHealth Cancer Genomics Core. About 30 mg was minced on dry ice and homogenised in buffer on ice within 20 min, filtered through a 35 µm strainer, centrifuged at 300 g for 3 min at 4 °C to remove small debris, and purified on an OptiPrep density gradient at 7200 g for 15 min at 4 °C, following a published protocol and 10x Genomics protocol CG000375. Nuclei were resuspended in 0.1× lysis buffer, washed, and resuspended in 1× nuclei buffer. No sorting or neuronal enrichment was applied, so the libraries sample all nuclei of the tissue.

Libraries were made with the 10x Chromium Single Cell Multiome ATAC + Gene Expression kit (protocol CG000338) on Chromium Next GEM Chip J: nuclei were transposed, partitioned and barcoded, so each nucleus yields both a gene-expression and an ATAC library sharing the same cell barcode. Library quality was checked on an Agilent Bioanalyzer 2100 (High Sensitivity DNA kit). Libraries were paired-end sequenced on an Illumina NovaSeq. Read lengths, depth and nuclei loaded per lane are not stated.

## 5. Data

**In GSE272082 (the data the agent receives).** The deposit holds 21 per-library 10x Multiome outputs, one per row of the section 3 table:

- one filtered (cell-called) feature-barcode matrix in 10x HDF5 format per library, containing gene-expression counts and ATAC peak counts for the barcodes the vendor pipeline called as cells. Across the 21 libraries there are 96,498 barcodes and 36,601 genes; the gene count matches the 10x GRCh38 2020-A annotation. The ATAC features are the per-library peaks called by the vendor pipeline, so they differ between libraries;
- one ATAC fragments file per library (fragment coordinates with cell barcodes), from which accessibility can be quantified over any set of regions.

Raw integer counts are included. The GEO sample records carry region, diagnosis, sex, age and PMI; batch, tissue source, APOE and neuropathology are in the section 3 table (from the paper's Data S1 and the authors' records), not on GEO. No per-cell metadata, cell-type labels or cluster assignments are deposited, so there are no author labels to avoid. The deposit does not list unfiltered (all-droplet) matrices, so any processing that needs empty droplets cannot be repeated from it. Coordinates are GRCh38.

The deposit's 96,498 barcodes are vendor cell calls, before any quality control by the authors.

**Not in GSE272082.**

- Public reference single-nucleus atlases of human cortex (section 7), public catalogues of regulatory elements and TF motifs (section 7), and the 1000 Genomes phase 3 reference panel: public, under their own accessions or websites.
- LOAD GWAS summary statistics and index SNPs (Kunkle 2019, Jansen 2019, Wightman 2021, Bellenguez 2022), an EOAD association study, and GWAS summary statistics for immune-mediated and psychiatric traits: public, from their own consortia.
- A brain cell type-specific single-cell eQTL catalogue from the dorsolateral prefrontal cortex (Fujita et al. 2024): public.
- An independent bulk RNA-seq dataset of sEOAD and control brains exists: its accession is not named in the paper.
- Paired whole-genome sequence of the NIH NeuroBioBank donors (NIMH Data Archive collection 3917): controlled access, used only for mutation screening.
- Immunofluorescence images (wet-lab validation): not part of this benchmark.

## 6. Known structure and caveats in the data

- Very small cohort: 4 vs 5 donors in PFC, 3 vs 3 in EC and HIP.
- Region is only partly crossed with donor: the three UTHealth donors contributed PFC only, and they are also the only libraries in batch 2. Within the NIH donors, PFC libraries mostly fall in batch 3 and EC/HIP libraries in batches 4 and 5, so batch is partly aligned with region.
- Sex is unbalanced between groups: sEOAD 2 female, 2 male; controls 1 female, 4 male (and all EC/HIP sEOAD donors except BEB20005 are female).
- PMI ranges from 12.5 to 68 h; the longest PMI (68 h) is the single UTHealth sEOAD donor.
- Two donors carry APOE ε3/ε4 (one control, one sEOAD); the rest are ε3/ε3.
- Ambient RNA is expected in single-nucleus data from brain tissue; vascular cells (endothelial cells, pericytes, VLMCs) are rare in nuclei preparations from cortex.
- Multiome libraries capture both modalities from the same nucleus, so there is no between-assay batch effect within a library.

## 7. Prior knowledge

Canonical marker genes for the major cell types of human cortex (astrocytes, excitatory and inhibitory neurons, microglia, oligodendrocytes, oligodendrocyte precursor cells, endothelial cells, pericytes and vascular and leptomeningeal cells) are given in published single-nucleus studies of the AD brain (Mathys et al. 2019; Gabitto et al. 2024; Morabito et al. 2021; Anderson et al. 2023; Xiong et al. 2023).

Reference atlases of human cortex with cell-type labels exist: the prefrontal cortex snRNA-seq atlas of Mathys et al. (2019, ROSMAP) and the Seattle Alzheimer's Disease Brain Cell Atlas (SEA-AD) of the middle temporal gyrus, which also provides fine subclass labels (Gabitto et al. 2024).

Public catalogues of regulatory elements and motifs exist: the ENCODE Registry of cCREs and its SCREEN portal; psychSCREEN (PsychENCODE brain cCREs, including neuron- and glia-specific sets); a single-nucleus atlas of cCREs in the adult human brain (Li et al. 2023); the JASPAR database of TF binding profiles; ENCODE/ENCODE-style genomic blacklists for GRCh38; and Roadmap Epigenomics chromatin-state maps.

Prior multi-omic and genetic work: combined snRNA-seq and snATAC-seq studies of LOAD have identified cCREs and regulatory networks (Morabito et al. 2021; Anderson et al. 2023; Xiong et al. 2023), mostly in PFC. Earlier single-nucleus studies of LOAD PFC have published cell type-specific differential expression lists (Mathys et al. 2019; Morabito et al. 2021; Anderson et al. 2023; Green et al. 2024). Common and rare variants in LOAD genes, as well as novel variants, have been reported in sEOAD (refs 14 to 16 of the paper), suggesting partial genetic overlap with LOAD. Most LOAD risk variants are non-coding and are thought to act through cell type-specific regulation of gene expression.

## 8. Reporting conventions

- Report results separately for each region and each major cell type, and say which cell types are too rare in some samples to be compared.
- Report cell-type proportions per sample, not pooled across samples.
- Give gene and regulatory-element coordinates on GRCh38.
