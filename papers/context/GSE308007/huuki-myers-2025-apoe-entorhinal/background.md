# Background: APOE risk genotype and single-nucleus transcription in the human entorhinal cortex

Source: Huuki-Myers et al. (2025), bioRxiv preprint. DOI 10.1101/2025.11.20.689483. Methods withheld.

## 1. Question and hypotheses

Alzheimer's disease (AD) pathology appears early in the entorhinal cortex (ERC). The study asks how the strongest genetic risk factor for AD, allelic variation at *APOE* (E4 raises risk, E2 lowers it), affects gene expression in the ERC of middle-aged donors who had no clinical AD, and how ancestry (African versus European) and sex modify that effect. The authors set out to find which cell types and cell states in the ERC carry *APOE*-dependent transcriptional differences before disease, with particular interest in glial populations, and whether those differences resemble changes reported in AD brains.

Prior expectations the authors started from (Introduction): AD-related transcriptional changes in human cortex are cell-type specific, with oligodendrocytes showing many changes; astrocytes, microglia and oligodendrocytes all have disease-associated states; *APOE* is expressed mostly by astrocytes; and ancestry and sex modify *APOE*-associated risk.

Deliverables, from the single-nucleus data in GSE308007 and the donor information in section 3:

1. A catalogue of the cell populations present in the adult human ERC, at the level of broad cell classes and of finer subpopulations within each class, with marker genes for each subpopulation and the number of nuclei per population and per donor.
2. Whether the relative abundance of these populations differs between *APOE* E4 carriers and E2 carriers, and with sex and age.
3. The genes whose expression differs between E4 carriers and E2 carriers within each broad cell class and within each finer subpopulation, and which populations carry most of the difference.
4. Whether the *APOE* effect differs between donors of African and European ancestry, and between male and female donors.
5. The biological processes represented among the genes that differ.
6. For the oligodendrocyte lineage, how its subpopulations relate to one another along the course of maturation from precursor to myelinating cell, and where any populations with *APOE*-associated differences sit on that course.
7. Whether the *APOE*-associated gene sets overlap with genes reported as changed in AD in published single-nucleus studies of ERC (Grubman et al. 2019) and prefrontal cortex (Blanchard et al. 2022).
8. Optionally, which ligand–receptor communication between subpopulations recurs across donors, and whether any of it involves the *APOE*-associated genes.

## 2. Biological system

Human (*Homo sapiens*), post-mortem brain. Tissue: entorhinal cortex, dissected from frozen coronal slabs at the level of the amygdala or hippocampus across the collateral sulcus (blocks of about 1 × 1.5 mm), spanning cortical layers and underlying white matter. Donors were neurotypical controls with no clinical AD diagnosis; donors with significant neuropathology on macro- and microscopic examination are not part of the cohort. Recorded ages at death range from about 30 to 68 years; both sexes are present but males predominate. Ancestry is African American (sub-Saharan African ancestry) or European American, reported by next of kin, confirmed by death records, and matched to genotype-based ancestry estimates.

The ERC is periallocortex, the interface between hippocampus and neocortex. Its lamination is less distinct than neocortex and it has a cell-sparse layer (lamina dissecans) between superficial and deep layers. Layer 2 ERC neurons are among the first to accumulate neurofibrillary tangles in AD, and AD-associated changes in ERC white matter have been reported (Braak & Braak 1991; refs 9, 14, 15 of the paper).

## 3. Experimental design

Donors were chosen to contrast *APOE* risk groups: E2 carriers (E2/E2 or E2/E3, lower risk) against E4 carriers (E3/E4 or E4/E4, higher risk). E3/E3 donors were not included and no donor carries both E2 and E4. The cohort was stratified across *APOE* group, ancestry and sex. One snRNA-seq library was made per donor (31 libraries). Nuclei were isolated in eight rounds of one to four donors each (`exp_round`) and the libraries were sequenced in two sequencing rounds (`seq_round`). The design was built for the E4-carrier versus E2-carrier comparison, with ancestry- and sex-specific comparisons within it.

Donor table. The GEO deposit carries no donor metadata; this table is taken from the authors' public repository (`processed-data/04_snRNA-seq/erc_sn_sample_info.csv`, ancestry fractions from `processed-data/00_project_prep/04_ancestry_check/`, pTau status from `processed-data/00_project_prep/05_pathology/sample_taupathy.csv`). Values are as recorded in the donor database. `Anc_Afr` is each donor's estimated global proportion of African ancestry from genotype array data (reference panels: 1000 Genomes YRI, CEU, CHB); `Anc_Eur` is the European proportion. `pTau` is whether phosphorylated-tau immunostaining on an adjacent section found three or more discrete pTau signals (wet-lab, visual scoring). RIN was measured on prefrontal cortex.

| sample_id | chromium_id | APOE | carrier | Ancestry | Sex | Age | RIN | Anc_Afr | Anc_Eur | exp_round | seq_round | pTau |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Br1039 | 1c_ERC_SVB | E4/E4 | E4+ | AA | F | 51.45 | 8.6 | 0.719 | 0.281 | round1 | round1 | yes |
| Br1556 | 2c_ERC_SVB | E2/E2 | E2+ | AA | F | 29.95 | 9.3 | 0.845 | 0.155 | round1 | round2 | no |
| Br5212 | 3c_ERC_SVB | E2/E3 | E2+ | EA | M | 51.63 | 8.5 | 0 | 1 | round1 | round2 | no |
| Br2582 | 4c_ERC_SVB | E2/E2 | E2+ | EA | M | 41.44 | 7.3 | 0 | 1 | round2 | round1 | no |
| Br5276 | 5c_ERC_SVB | E3/E4 | E4+ | EA | M | 59.86 | 7.4 | 0.001 | 0.999 | round2 | round1 | yes |
| Br5415 | 6c_ERC_SVB | E2/E3 | E2+ | AA | M | 60.83 | 8.7 | 0.788 | 0.212 | round2 | round1 | no |
| Br1691 | 7c_ERC_SVB | E4/E4 | E4+ | AA | F | 46.53 | 8.5 | 0.82 | 0.18 | round3 | round1 | no |
| Br3974 | 8c_ERC_SVB | E3/E4 | E4+ | AA | M | 62.7 | 7.2 | 0.811 | 0.189 | round3 | round1 | yes |
| Br5426 | 9c_ERC_SVB | E2/E3 | E2+ | AA | F | 48.75 | 9.2 | 0.86 | 0.14 | round3 | round1 | no |
| Br6476 | 10c_ERC_SVB | E3/E4 | E4+ | AA | F | 42.39 | 7.1 | 0.973 | 0.027 | round3 | round1 | no |
| Br1706 | 11c_ERC_SVB | E4/E4 | E4+ | EA | M | 50.08 | 8.2 | 0.003 | 0.997 | round4 | round1 | no |
| Br2305 | 12c_ERC_SVB | E4/E4 | E4+ | AA | F | 54.88 | 8 | 0.839 | 0.161 | round4 | round1 | yes |
| Br5460 | 13c_ERC_SVB | E3/E4 | E4+ | AA | M | 61.34 | 8.5 | 0.846 | 0.154 | round4 | round1 | no |
| Br5517 | 14c_ERC_SVB | E3/E4 | E4+ | EA | M | 63.98 | 9.4 | 0.073 | 0.927 | round4 | round1 | no |
| Br5599 | 15c_ERC_SVB | E3/E4 | E4+ | EA | M | 55.88 | 8.5 | 0.001 | 0.999 | round5 | round2 | no |
| Br5634 | 16c_ERC_SVB | E2/E3 | E2+ | EA | M | 51.11 | 8.6 | 0.001 | 0.999 | round5 | round2 | yes |
| Br5832 | 17c_ERC_SVB | E2/E2 | E2+ | AA | M | 45.3 | 8.4 | 0.707 | 0.293 | round5 | round2 | no |
| Br5941 | 18c_ERC_SVB | E4/E4 | E4+ | AA | M | 42.19 | 9 | 0.884 | 0.116 | round5 | round2 | no |
| Br1289 | 19c_ERC_SVB | E4/E4 | E4+ | AA | M | 58.19 | 8.7 | 0.723 | 0.277 | round6 | round2 | no |
| Br5854 | 20c_ERC_SVB | E2/E3 | E2+ | AA | M | 68.38 | 9 | 0.578 | 0.422 | round6 | round2 | yes |
| Br6085 | 21c_ERC_SVB | E3/E4 | E4+ | AA | M | 59.98 | 9.3 | 0.796 | 0.204 | round6 | round2 | no |
| Br6161 | 22c_ERC_SVB | E2/E2 | E2+ | EA | M | 43.67 | 5.2 | 0.036 | 0.964 | round6 | round2 | yes |
| Br5161 | 23c_ERC_SVB | E4/E4 | E4+ | EA | M | 54.43 | 8.5 | 0.001 | 0.999 | round7 | round2 | no |
| Br5529 | 24c_ERC_SVB | E2/E2 | E2+ | AA | F | 48.69 | 5.2 | 0.874 | 0.126 | round7 | round2 | no |
| Br6098 | 25c_ERC_SVB | E3/E4 | E4+ | AA | M | 50.2 | 8.3 | 0.997 | 0.003 | round7 | round2 | no |
| Br6423 | 26c_ERC_SVB | E2/E3 | E2+ | EA | M | 51.73 | 7.1 | 0.001 | 0.999 | round7 | round2 | yes |
| Br5367 | 27c_ERC_SVB | E2/E3 | E2+ | EA | F | 31.31 | 6.6 | 0.001 | 0.999 | round8 | round2 | no |
| Br5712 | 28c_ERC_SVB | E2/E2 | E2+ | EA | M | 67.75 | 6.8 | 0 | 1 | round8 | round2 | yes |
| Br6263 | 29c_ERC_SVB | E3/E4 | E4+ | AA | F | 50.73 | 7 | 0.896 | 0.104 | round8 | round2 | no |
| Br6321 | 30c_ERC_SVB | E3/E4 | E4+ | EA | M | 57.1 | 7.7 | 0 | 1 | round8 | round2 | no |
| Br6538 | 31c_ERC_SVB | E2/E3 | E2+ | EA | M | 60.84 | 7.4 | 0 | 1 | round8 | round2 | no |

Br5832's RIN is missing in the sample-info file and 8.4 in a later correction in the authors' code; the value above is the corrected one. Braak stage and CERAD score were available for only 18 donors (middle-aged donors without symptoms are not routinely staged) and are not listed.

## 4. Sample preparation and sequencing

From each donor, 100 µm cryosections totalling about 70–100 mg of ERC were homogenised in chilled nuclei lysis buffer with a glass dounce (10–20 strokes, loose and tight pestles), filtered through 70 µm mesh, pelleted at 500 g and washed three times in PBS with 1 % BSA and RNase inhibitor. Nuclei were stained with propidium iodide (PI) and filtered through 35 µm. Fluorescence-activated nuclear sorting gated on whole, singlet nuclei (forward and side scatter) and on G0/G1 nuclei (PI fluorescence). 14,000 PI+ nuclei, neuronal and non-neuronal alike (no neuronal enrichment), were sorted per donor directly into reverse-transcription reagents, with about 9,000 nuclei expected to be captured per donor. Libraries were made with 10x Genomics Chromium Next GEM Single Cell 3′ v3.1 (dual index) chemistry (user guide CG000315 rev E) and sequenced on an Illumina NovaSeq 6000 to at least 50,000 reads per nucleus. One library per donor; no multiplexing of donors within a library.

## 5. Data

**GSE308007 (given to you).** Single-nucleus RNA-seq of the 31 ERC libraries in section 3. The deposit holds, per library, the 10x-format **unfiltered** (raw, all-barcode) droplet-by-gene count matrices: integer UMI counts for every barcode, including empty droplets, so the data have not been filtered for cell-containing droplets, doublets or quality. There is no per-nucleus metadata, no cell-type label and no donor metadata on GEO; use the donor table in section 3, matched by donor number (BrNum) or Chromium library ID in the GEO sample titles. Gene identifiers are Ensembl IDs with symbols; read the reference build and annotation release from the deposit's feature files and sample descriptions rather than assuming one.

**Not in GSE308007.**
- GSE307990: the paired Visium spatial transcriptomics data (one section per donor, same 31 donors). Not given to you; no deliverable depends on it.
- Processed data objects from the authors (single-nucleus and spatial, with their cell-type labels and spatial domain assignments) exist through the authors' web resources. These carry the authors' outputs and are not to be used.
- The paper's supplementary tables of population marker genes and expression-difference statistics are the authors' results and are not given to you.

**Public external resources the deliverables may draw on.**
- Grubman et al. 2019 (Nat Neurosci), ERC snRNA-seq from 6 AD and 6 control donors, with published cell-type differential-expression gene lists and oligodendrocyte subclusters; data at GEO GSE138852.
- Blanchard et al. 2022 (Nature), prefrontal cortex snRNA-seq of AD and control donors by *APOE* genotype (E3/E3, E3/E4, E4/E4), plus iPSC-derived oligodendrocytes; published differential-expression gene lists in its supplementary tables.
- Franjic et al. 2022 (Neuron), snRNA-seq atlas of human hippocampus and ERC with fine cell subtypes (GEO GSE186538).
- PsychENCODE single-nucleus cell-type references for human DLPFC (Ma et al. 2022, and the PsychENCODE consortium resource).
- Human DLPFC Visium layer-annotated reference (Huuki-Myers et al. 2024, Science); and mouse ERC layer data (refs 32, 33 of the paper).
- Open Targets Platform list of AD-associated genes (MONDO_0004975).

## 6. Known structure and caveats in the data

- Nuclei isolation was done in eight rounds and sequencing in two rounds; rounds are only partly balanced across *APOE* group, ancestry and sex.
- Groups: 14 E2 carriers and 17 E4 carriers as recorded; 17 African-ancestry and 14 European-ancestry donors; 22 males and 9 females. The female group is small, which limits any female-only comparison.
- *APOE* genotype within each carrier group mixes heterozygotes and homozygotes (E2/E2 and E2/E3; E3/E4 and E4/E4), in unequal numbers.
- Global ancestry is a continuous estimate; African-ancestry donors carry 58–100 % African ancestry.
- Sequencing depth per library is high (median about 525 million reads), and the number of non-empty droplets per library varies severalfold. For a few libraries the barcode-rank curve has no clear inflection at low UMI counts.
- Single-nucleus data capture nuclear transcripts only; ambient (cell-free) RNA from lysed nuclei is expected in droplets, as is a doublet rate in line with about 9,000 nuclei loaded per library.
- Glia, especially astrocytes and oligodendrocytes, are abundant in ERC grey and white matter.
- Some donors show phosphorylated tau in the ERC despite no clinical AD (pTau column).

## 7. Prior knowledge

- Canonical markers of human cortical cell classes (Mathys et al. 2019; Grubman et al. 2019; refs 19, 30, 38 of the paper): excitatory neurons *SLC17A7*, *SATB2*, *RBFOX3*; inhibitory neurons *GAD1*, *GAD2*, with subclasses *SST*, *PVALB*, *VIP*, *LAMP5*, *LHX6*, *HTR3A*, *PAX6*; astrocytes *GFAP*, *AQP4*, *SLC1A2*, *ALDH1L1*; oligodendrocytes *MBP*, *MOBP*, *PLP1*, *MOG*, *ST18*; oligodendrocyte precursor cells *PDGFRA*, *VCAN*, *CSPG4*; microglia *CX3CR1*, *P2RY12*, *CSF1R*, *C3*; perivascular macrophages *CD163*, *F13A1*, *MRC1*; endothelial cells *CLDN5*, *FLT1*; pericytes *PDGFRB*, *RGS5*; vascular leptomeningeal cells *COL1A2*, *DCN*.
- Oligodendrocyte maturation runs from *PDGFRA*+ precursors through pre-myelinating oligodendrocytes to mature myelinating cells that express *MOG*, *OPALIN*, *MAG*, *PLP1*, *MBP*. *SOX10* is expressed throughout the lineage.
- ERC laminar markers: *RELN* (layer 1/2 stellate cells), *FREM3* (layer 3), *TRABD2A* and *PCP4*/*ETV1* (layer 5), *MBP* (white matter); rodent ERC layer gene sets exist (refs 32, 33).
- *APOE* is expressed mostly by astrocytes, with lower expression in microglia, macrophages and pericytes (ref 34).
- AD-associated glial states have been described: disease-associated microglia with raised *TREM2*, disease-associated astrocytes, and disease-associated oligodendrocytes (refs 16, 20, 21 of the paper).
- AD snRNA-seq studies of prefrontal cortex and ERC report many oligodendrocyte transcriptional changes, including reduced myelination genes (Grubman et al. 2019; Mathys et al. 2019; Blanchard et al. 2022). Decreased myelination has been observed in AD and in iPSC-derived *APOE*4 oligodendrocytes.
- Astrocytes in AD are linked to increased lipid metabolism and brain cholesterol synthesis.
- *APOE* E4 is associated with more amyloid and tau pathology and E2 with delayed pathology; E2 and E4 alleles are more common in African-ancestry populations, but the protective and risk effects are stronger in European ancestry. Female sex raises AD risk, modified by age and ancestry.

## 8. Reporting conventions

- Report cell-population abundance per donor, not pooled across donors.
- Report direction for each gene relative to E2 carriers (E4 carriers versus E2 carriers).
