<!-- source: s00401-025-02889-0.pdf; backend: pymupdf4llm; pages: all -->
# s00401-025-02889-0

Acta Neuropathologica          (2025) 149:49 https://doi.org/10.1007/s00401-025-02889-0 

**ORIGINAL PAPER** 



# **Apolipoprotein E abundance is elevated in the brains of individuals with Down syndrome–Alzheimer’s disease** 

**Clíona Farrell**<sup>**1,2**</sup> **· Yazead Buhidma**<sup>**2**</sup> **· Paige Mumford**<sup>**1,2**</sup> **· Wendy E. Heywood**<sup>**3**</sup> **· Jenny Hällqvist**<sup>**3**</sup> **· Lisi Flores‑Aguilar**<sup>**4**</sup> **· Elizabeth J. Andrews**<sup>**4**</sup> **· Negin Rahimzadah**<sup>**5,6,7**</sup> **· Orjona Stella Taso**<sup>**1,2**</sup> **· Eric Doran**<sup>**9**</sup> **· Vivek Swarup**<sup>**6,7,8**</sup> **· Elizabeth Head**<sup>**4**</sup> **· Tammaryn Lashley**<sup>**2**</sup> **· Kevin Mills**<sup>**3**</sup> **· Christina E. Toomey**<sup>**2,10**</sup> **· Frances K. Wiseman**<sup>**1,2**</sup> 

Received: 19 February 2025 / Revised: 25 April 2025 / Accepted: 1 May 2025 © The Author(s) 2025 

#### **Abstract** 

Trisomy of chromosome 21, the cause of Down syndrome (DS), is the most commonly occurring genetic cause of Alzheimer’s disease (AD). Here, we compare the frontal cortex proteome of people with Down syndrome–Alzheimer’s disease (DSAD) to demographically matched cases of early onset AD and healthy ageing controls. We find dysregulation of the proteome, beyond proteins encoded by chromosome 21, including an increase in the abundance of the key AD-associated protein, APOE, in people with DSAD compared to matched cases of AD. To understand the cell types that may contribute to changes in protein abundance, we undertook a matched single-nuclei RNA-sequencing study, which demonstrated that _APOE_ expression was elevated in subtypes of astrocytes, endothelial cells, and pericytes in DSAD. We further investigate how trisomy 21 may cause increased APOE. Increased abundance of APOE may impact the development of, or response to, AD pathology in the brain of people with DSAD, altering disease mechanisms with clinical implications. Overall, these data highlight that trisomy 21 alters both the transcriptome and proteome of people with DS in the context of AD, and that these differences should be considered when selecting therapeutic strategies for this vulnerable group of individuals who have high risk of early onset dementia. 

**Keywords** Trisomy 21 · APOE · Amyloid precursor protein · Mass spectrometry · Neuropathology · Frontal cortex 

|**Abbreviat**|**ions**|DSAD|Alzheimer’s disease in individuals with Down|
|---|---|---|---|
|AD|Alzheimer’s disease||syndrome|
|APOE|Apolipoprotein E|EOAD|Early onset Alzheimer’s disease|
|APP|Amyloid precursor protein|FDR|False discovery rate|
|APP-CTF|Amyloid precursor protein C-terminal|HA|Healthy ageing individuals|
||fragment|Hsa21|Human chromosome 21|
|DS|Down syndrome|LOAD|Late-onset Alzheimer’s disease|
|||PFA|Paraformaldehyde|



* Christina E. Toomey 

- christina.toomey@ucl.ac.uk 

* Frances K. Wiseman 

   - f.wiseman@ucl.ac.uk 

- 1 UK Dementia Research Institute at University College London, London, UK 

- 2 Queen Square Institute of Neurology, University College London, London, UK 

- 3 UCL Great Ormond Street Institute of Child Heath, University College London, London, UK 

- 4 Department of Pathology and Laboratory Medicine, University of California, Irvine, CA, USA 

- 5 Mathematical, Computational, and Systems Biology (MCSB) Program, University of California, Irvine, Irvine, CA, USA 

- 6 Institute for Memory Impairments and Neurological Disorders (MIND), University of California, Irvine, Irvine, CA, USA 

- 7 Center for Complex Biological Systems (CCBS), University of California Irvine, Irvine, CA, USA 

- 8 Department of Neurobiology and Behaviour, University of California, Irvine, CA, USA 

- 9 Department of Pediatrics, School of Medicine, University of California, Irvine, Orange, CA, USA 

- 10 The Francis Crick Institute, London, UK 



Vol.:(0123456789) 

49 Page 2 of 33 

Acta Neuropathologica          (2025) 149:49 

PMI Post-mortem interval SEM Standard error of the mean 

## **Introduction** 

Down syndrome (DS) is a common genetic condition caused by an extra copy of human chromosome 21 (Hsa21) (trisomy 21), which contains approximately 221 protein-coding genes (Ensembl release 109–Feb 2023). In the UK, there are approximately 47,000 individuals with DS. By age 40 years, most individuals with DS will have developed Alzheimer’s disease (AD) pathology, characterised by the accumulation of amyloid-β plaques and neurofibrillary tau tangles (NFT) within the brain [17, 69]. By the age of 55 years, more than half of people with DS will have developed clinical dementia, caused by AD, and by age 70 years, virtually all individuals with DS will have AD-dementia [28, 33, 41, 47]. Down syndrome–Alzheimer’s disease (DSAD) is the most commonly occurring single genetic cause of AD, and is in part a result of triplication of the amyloid precursor protein gene ( _APP_ ) on Hsa21, which results in the increased production of the amyloid-β peptide and other _APP_ gene products [12, 54]. DSAD shares many features of AD in the general population, but the additional copy of Hsa21 alters cellular and molecular processes, resulting in differences in some aspects of the disease. These include a faster development of tau pathology in relation to amyloid-β [72], changes to neuroimmune biology [46, 51, 67], and increased incidence of seizures [2]. These differences in AD development occur, because trisomy 21 results in an imbalance of Hsa21 gene products, leading to a modification of cell state and function; but how specific Hsa21-encoded genes cause these changes is not currently known. Evidence in preclinical models demonstrates that genes other than _APP_ being in three copies modify aspects of DSAD, such as cognition and amyloid-β load [1, 50, 70], but more work is required to understand how the molecular processes of AD are altered by trisomy 21 in the brain of people with DS. 

Recent transcriptomic studies have begun to address this by systematically interrogating how the extra copy of Hsa21 alters transcript expression within the brain of people with DS, demonstrating changes in the inhibitory-to-excitatory neuronal ratio, and microglial cell states [49, 51]. These studies have not fully addressed how transcriptomic signatures in the brain of people with DSAD compare to AD in the general population, leaving the effects of trisomy 21 and AD on molecular processes still to be disentangled. Moreover, the functional effects of gene dosage imbalance are often mediated at the protein level. Homeostatic processes can regulate the abundance of proteins, such that the raised level of a transcript does not always increase the abundance of the corresponding protein [8, 56, 59]. Whether the brain 

proteome of people with DSAD is also altered alongside the transcriptome has not yet been studied. 

We hypothesised that as well as the transcriptome, trisomy 21 alters the proteome of the brain of people with DSAD, and that it differs compared to the AD-associated proteome from the general population. To address this, in this study, we conducted a matched proteomic and singlenuclei transcriptomic study comparing cases of DSAD with age and demographically matched cases of early onset AD (EOAD) and healthy ageing (HA) euploid individuals. 

## **Materials and methods** 

### **Human post‑mortem tissue ethics statement** 

Use of human post-mortem brain tissue in this study was carried out in accordance with the Human Tissue Act (2004). Samples were received from both Newcastle Brain Tissue Resource (NBTR), Newcastle University, UK; South West Dementia Brain Bank (SWDBB), University of Bristol, UK; Alzheimer’s Disease Research Centre, University of California, Irvine (ADRC-UCI), USA; and National Institute for Health (NIH) NeuroBioBank, USA. This study was approved by the respective research ethics committees. Samples were selected with advice from each brain bank on sample availability for matching age at death, sex, Braak and Braak stage, and _APOE_ genotype across case types. All samples were de-identified and provided by the brain banks with full research consent. 

### **Case demographics** 

In this study, we compared frontal cortex [Brodmann area (BA) 10] of individuals who had DS (DSAD), EOAD (without DS), and healthy ageing euploid individuals (HA). An effort was made to source grey matter, but because of technical limitations of dissection, white matter may also have been included. EOAD cases of unknown genetic cause were chosen to match age at death of individuals with DSAD, to remove age discrepancy as a confounding factor when comparing the AD-associated proteome or transcriptome. It is not known if there is a genetic cause of AD in these individuals as sequencing has not been carried out to detect mutations in _APP_ , _PSEN1_ , or _PSEN2_ . Although these individuals are not part of a family kindred of autosomal dominant AD, it is possible that they have a de novo mutation that is disease-causing. Alternatively, these individuals may have a high polygenic risk score for AD. For this study, these EOAD cases were described as having unknown genetic cause. All cases were matched as far as possible for age at death, sex, Braak and Braak stage, and _APOE_ genotype. 

Page 3 of 33 49 

Acta Neuropathologica          (2025) 149:49 

### **Discovery cohort** 

A discovery cohort of eight DSAD cases, four HA controls, and four EOAD cases was sourced from NBTR (Table 1). No significant difference in age or post-mortem interval (PMI) was found between the three case types. The HA group had one female case and three male cases, the DSAD group had four male and four female cases, and the EOAD group had three female cases and one male case. If not available from NBTR, _APOE_ genotypes were determined by PCR and Hhal restriction digestion and are reported in Table 1. All four HA cases were Braak and Braak NFT stage 0. Four DSAD cases were Braak and Braak NFT stage VI, and four cases did not have sufficient material available for complete Braak and Braak staging but had neuropathological examination reports of severe AD pathology, as defined by the presence and severity of amyloid-β plaques and NFT. All four EOAD cases were Braak and Braak NFT stage VI. 

### **Validation cohort A** 

A validation cohort of DSAD, HA controls, and EOAD cases (ten cases per group) was sourced from SWDBB (Table 2). This group size was determined by power calculation from experimentally observed effect size and standard deviation 

for raised APOE abundance observed by mass spectrometry in the discovery cohort (power 80%, α = 0.05). Each group had four male and six female cases. Age at death was significantly higher in HA cases compared to both DSAD and EOAD groups. Braak and Braak NFT stage and _APOE_ genotype for all cases are reported in Table 2. 

### **Validation cohort B** 

To address if APOE abundance was altered in DSAD compared to other types of AD, such as late-onset AD (LOAD), and to understand if APOE abundance is altered in young individuals who have DS without AD, a validation cohort of cases of DSAD, late-onset AD (LOAD) ( _n_ = 10 per group), Down syndrome without AD (DS), and age-matched young controls (YC) ( _n_ = 6 per group) were sourced from ADRCUCI and NIH NeuroBioBank (Table 3). Group sizes for the DSAD and LOAD groups were determined by power calculation from experimentally observed effect size and standard deviation for raised APOE abundance by western blot in validation cohort A (power 80%, α = 0.05). Frontal cortex samples from individuals below 30 years of age were sourced from NIH Neurobiobank for the DS and YC groups. The DSAD and LOAD groups each had five male and five female cases. The DS and YC groups each had five male and one 

**Table 1** Case demographics for discovery proteomics cohort 

|Case type and ID|Braak and Braak stage/pathology diagnosis|CERAD<br>score|_APOE_<br>geno-<br>type|Sex|Age at<br>AD onset<br>(years)|Age at<br>death<br>(years)|Post-mortem<br>interval<br>(hours)|
|---|---|---|---|---|---|---|---|
|HA1|0|–|33|M|N/A|46|24|
|HA2|0|–|34|M|N/A|53|19|
|HA3|0|–|33|F|N/A|59|19|
|HA4|0|–|33|M|N/A|47|29|
|DSAD1|Down syndrome with Alzheimer’s disease pathology|–|33|F|44|45|9|
|DSAD2|Alzheimer's disease with severe plaque and tangle<br>pathology|–|33|F|–|48|24|
|DSAD3|Down syndrome with severe Alzheimer’s disease|–|34|F|52|58|48|
|DSAD4|Down syndrome with Alzheimer’s disease pathology|3|33|M|–|53|84|
|DSAD5|VI|3|23|M|66|67|4|
|DSAD6|VI|3|34|F|57|60|13|
|DSAD7|VI|3|33|M|60|63|40|
|DSAD8|VI|3|33|M|–|55|77|
|EOAD1|VI|–|33|F|57|67|47|
|EOAD2|VI|3|33|M|55|59|44|
|EOAD3|VI|3|34|F|51|63|11|
|EOAD4|VI|3|33|F|50|58|70|



Cases ( _n_ = 4 HA, _n_ = 8 DSAD, _n_ = 4 EOAD) were selected from Newcastle Brain Tissue Resource and matched where possible for age at death, sex, Braak and Braak stage, and _APOE_ genotype. No significant difference in age at death [Univariate ANOVA, _F_ (2,13) = 2.640, _p_ = 0.109] or PMI [Univariate ANOVA, _F_ (2,13) = 0.698, _p_ = 0.515] was found between case types _HA_ healthy ageing, _DSAD_ Down syndrome–Alzheimer’s disease, _EOAD_ early onset Alzheimer’s disease, _APOE_ Apolipoprotein E, _N/A_ not applicable, ‘ _-_ ‘ data not available 

49 Page 4 of 33 

Acta Neuropathologica          (2025) 149:49 

**Table 2** Case demographics for the validation cohort A 

|Case type|Braak and<br>Braak stage|_CERAD_<br>_Score_|_APOE_<br>genotype|Sex|Age at AD<br>onset (years)|Age at death<br>(years)|Post-mortem<br>interval<br>(hours)|
|---|---|---|---|---|---|---|---|
|HA5|0|–|33|M|N/A|64|16|
|HA6|II|–|33|M|N/A|69|66|
|HA7|0|–|33|F|N/A|72|24|
|HA8|0|0|23|F|N/A|68|38.75|
|HA9|II|1|43|F|N/A|73|50|
|HA10|I|0|33|F|N/A|74|39.5|
|HA11|0|0|33|M|N/A|74|57.5|
|HA12|II|1|24|F|N/A|74|27.5|
|HA13|II|0|33|F|N/A|70|33.25|
|HA14|0|0|23|M|N/A|51|68.25|
|DSAD9|VI|–|34|M|–|62|24|
|DSAD10|V|–|33|M|–|62|51|
|DSAD11|VI|–|23|F|–|63|51|
|DSAD12|VI|–|34|F|–|50|43|
|DSAD13|VI|–|33|F|–|64|48|
|DSAD14|V|–|33|M|–|64|16|
|DSAD15|VI|–|33|F|–|59|24|
|DSAD16|VI|–|34|F|–|67|17|
|DSAD17|IV|–|24|F|–|48|79|
|DSAD18|IV|3|32|M|–|71|77.75|
|EOAD5|VI|–|33|M|61|63|43|
|EOAD6|VI|–|33|F|–|54|24|
|EOAD7|VI|–|34|F|60|68|87|
|EOAD8|VI|–|33|M|57|65|90|
|EOAD9|VI|–|33|F|51|65|22|
|EOAD10|VI|–|34|F|43|47|54|
|EOAD11|VI|3|32|F|52|60|5|
|EOAD12|VI|3|34|M|59|62|24.5|
|EOAD13|VI|3|24|F|50|57|63|
|EOAD14|VI|3|33|M|58|63|21.25|



Cases ( _n_ = 10 HA, _n_ = 10 DSAD, _n_ = 10 EOAD) were sourced from the South West Dementia Brain Bank (SWDBB). A significant difference in age at death [Univariate ANOVA, _F_ (2,27) = 4.848, _p_ = 0.016] was identified between healthy ageing control (HA) and DSAD (Bonferroni correction, _p_ = 0.046), and HA and EOAD (Bonferroni correction, _p_ = 0.029) cases. No significant difference in PMI [Univariate ANOVA, _F_ (2,27) = 0.008, _p_ = 0.992] was found between case types _HA_ healthy ageing, _DSAD_ Down syndrome–Alzheimer’s disease, _EOAD_ early onset Alzheimer’s disease, _APOE_ Apolipoprotein E, _N/A_ not applicable, ‘- ‘ data not available 

female case. Age at death was significantly different between the groups, with YC and DS groups being significantly younger than both DSAD and LOAD groups, and DSAD also being significantly younger than LOAD (Table 3). All DSAD and LOAD cases were Braak and Braak NFT stage VI, but no Braak and Braak NFT staging was available for YC or DS groups. _APOE_ genotype was not available for YC or DS groups, and is reported in Table 3 for DSAD and LOAD cases. A larger cohort of posterior cingulate samples from cases of DS ( _n_ = 10) and matched YC ( _n_ = 10) were received from NIH NeuroBioBank (Supplementary 

Table 1). These DS and YC groups each had eight male and two female cases. 

### **APOE genotyping** 

DNA was extracted from 20 to 50 mg of frozen human postmortem brain material from cases with unknown _APOE_ status and positive control samples using the DNeasy Blood and Tissue kit (Qiagen, 69504) according to the manufacturer’s instructions. Briefly, in an MSC Class I hood, chipped tissue was cut into small pieces using a scalpel and mixed 

Page 5 of 33 49 

Acta Neuropathologica          (2025) 149:49 

**Table 3** Case demographics for validation cohort B 

|Case type and ID|Braak and<br>Braak stage|CERAD<br>score|_APOE_<br>genotype|Sex|Age at AD<br>onset (years)|Age at<br>death<br>(years)|Post-mortem<br>interval<br>(hours)|
|---|---|---|---|---|---|---|---|
|DSAD_19|VI|3|33|F|39|45|2.7|
|DSAD_20|VI|3|24|F|49|52|4.37|
|DSAD_21|VI|3|33|F|50|56|4.08|
|DSAD_22|VI|3|33|F|55|57|5.28|
|DSAD_23|VI|3|34|F|62|66|2.83|
|DSAD_24|VI|3|23|M|40|46|6.37|
|DSAD_25|VI|3|22|M|42|50|4.08|
|DSAD_26|VI|3|33|M|48|55|4.5|
|DSAD_27|VI|3|34|M|50|58|3.42|
|DSAD_28|VI|3|34|M|56|66|4.08|
|LOAD_1|VI|3|33|F|53.44|66|7.33|
|LOAD_2|VI|3|33|F|64.79|73|4.65|
|LOAD_3|VI|3|34|F|61.45|82|4.58|
|LOAD_4|VI|3|33|F|74.45|89|4.08|
|LOAD_5|VI|3|34|M|56.51|68|4.83|
|LOAD_6|VI|3|34|M|64.96|74|24.5|
|LOAD_7|VI|3|34|M|68.88|81|5.58|
|LOAD_8|VI|3|33|M|72.73|90|4.17|
|LOAD_9|VI|3|34|M|76.24|96|3.67|
|LOAD_10|VI|3|42|F|84.31|91|3.58|
|pT21|III|0|23|M|N/A|72|6|
|YC_1|–|–|–|M|N/A|1.21|19|
|YC_2|–|–|–|M|N/A|1.72|25|
|YC_3|–|–|–|F|N/A|2|24|
|YC_4|–|–|–|M|N/A|22|14|
|YC_5|–|–|–|M|N/A|22.81|12|
|YC_6|–|–|–|M|N/A|24|10|
|DS_1|–|–|–|F|N/A|1|28|
|DS_2|–|–|–|M|N/A|1.97|12|
|DS_3|–|–|–|M|N/A|2|17|
|DS_4|–|–|–|M|N/A|23|15|
|DS_5|–|–|–|M|N/A|24|24|
|DS_6|–|–|–|M|N/A|28|26|



Cases ( _n_ = 10 DSAD, _n_ = 10 LOAD, _n_ = 1 pT21, _n_ = 6 YC, _n_ = 6 DS) were sourced from ADRC-UCI and NIH NeuroBioBank (USA). A significant difference in age at death [Univariate ANOVA, _F_ (3,28) = 82.657, _p_ < 0.001] was identified between DSAD and LOAD (Bonferroni correction, _p_ < 0.001), and DSAD and DS (Bonferroni correction, _p_ < 0.001) cases. No significant difference was found between YC and DS cases. A significant difference in PMI [Univariate ANOVA, _F_ (3,28) = 16.683, _p_ < 0.001] was identified between DS cases compared to either DSAD or LOAD cases (Bonferroni correction _p_ < 0.001), and YC cases compared to either DSAD or LOAD (Bonferroni corrections _p_ = 0.003) _YC_ Young control, _DS_ Down syndrome, _DSAD_ Down syndrome–Alzheimer’s disease, _LOAD_ late-onset Alzheimer’s disease, _APOE_ Apolipoprotein E, _N/A_ not applicable, ‘– ‘ data not available 

with Buffer ATL and proteinase K and incubated at 56 ℃ , with vortexing, until tissue was completely lysed. Lysed tissue was mixed with Buffer AL and 100% ethanol and ran through a DNA extraction column. The column was sequentially washed with buffers AW1 and AW2. DNA was eluted in buffer AE. A PCR reaction was carried out on eluted DNA using the HotStarTaq DNA Polymerase kit (Qiagen, 203203) 

and primers for _APOE_ , forward: TCG GCC GCA GGG CGC TGA TGG, reverse: CTC GCG GGC CCC GGC CCC GGC CTG GTA. An initial heat activation step was carried out on all samples at 95 ℃ for 15 min, followed by 18 cycles of denaturation at 95 ℃ for 30 s, annealing at 70 ℃ for 1 min, extension at 72 ℃ for 1 min, and 22 cycles of denaturation at 95 ℃ for 15 s, annealing at 55 °C for 1 min, extension at 72 ℃ 

49 Page 6 of 33 

Acta Neuropathologica          (2025) 149:49 

for 1 min, and a final incubation at 72 ℃ for 10 min. PCR product was digested using restriction enzyme HhaI (New England Biolabs, R0139S) at 37 ℃ for 2 h 30 min, followed by 68 ℃ for 20 min. Digested PCR product of unknown and positive control samples, and O’RangeRuler 10 bp DNA Ladder (Thermo Fisher, SN1313), were loaded onto a 5% agarose gel (3% MetaPhor agarose (Lonza, 50,181) and 2% UltraPure Agarose (Thermo Fisher, 16500500)), ran for 2 h at 135 V, and imaged on a Gel-Doc XR + Gel Documentation System (Bio-Rad). For all samples, bands were detected at 127, 18 and 16 bp. For an _APOE_ ε2 allele, additional bands were detected at 91 and 85 bp. For an _APOE_ ε3 allele, additional bands were detected at 91, 48, and 38 bp. For an _APOE_ ε4 allele, additional bands were detected at 72, 48, and 38 bp. 

### **Proteomic mass spectrometry sample preparation** 

Frozen tissue from discovery cohort cases (Table 1) was homogenised in 50 mM Ambic buffer with 2% ASB14 using Precellys 24 homogenizer (Bertin Instruments, P002391-P24T0-A.0) in CK-14 tubes with a 6,500-speed cycle of 2 times 20 s with a 5 s rest period between. Protein concentration (mg/mL) was determined using a spectrophotometer and 0.3 mg protein per sample was used. Samples were spun at 8500×g for 10 min at 4 ℃ . Supernatant was precipitated in ice-cold acetone and the pellet mixed with ice-cold acetone by vortexing to remove metabolites followed by centrifugation at 8500×g for 10 min at 4 ℃ . The pellets were air-dried before being resuspended in 70% formic acid, by shaking overnight at 4 ℃ . The pellets were then dried by speed-vac for 3 h, reconstituted in 100 mM Tris (pH 7.8) with 6 M urea, 1% ASB-14 by shaking for 1 h, and then reduced by the addition of dithioerythritol (Sigma, 646563) with shaking for 1 h, before the addition of iodoacetamide (Sigma, I1145) with shaking for 30 min. To digest the proteins into peptides, Trypsin/LysC Mix, Mass spec grade enzyme (Promega, V5073) in trypsin buffer was used, at 37 °C overnight. Samples were fractionated on Isolute C18 columns (Biotage, 220-0010-A). Columns were washed with 100% acetonitrile (ACN) and primed with 20 mM  NH4OH. Pellet and supernatant fractions were pooled for each sample and loaded onto the columns, and adhered proteins were washed with 20 mM  NH4OH and eluted with increasing concentrations of ACN (7.4%, 14%, 20.4%, 60%) generating four fractions. ACN was removed by speed vacuum for 6 h and pellets were stored at − 20 ℃ . 

### **Quantitative label‑free mass spectrometry and analysis** 

Label-free proteomics analysis was performed as previously described [9]. Briefly, fractionated peptides were 

reconstituted with 5% ACN 0.1% TFA. 0.3 µg of peptides was injected onto a NanoAquity and separated by reversephase chromatography over a 60 min gradient. Peptides were detected using a SYNAPT G2-Si High-Definition mass spectrometer. Case EOAD4 was excluded from discovery analysis due to poor chromatographic separation of peptides; however, it was included in all subsequent studies. All raw data were loaded into Progenesis QI for proteomics software and processed with the following settings: low-energy threshold intensity was 200 counts, and elevated energy threshold was 20 counts; elution start set to 10 min and elution finish set to 50 min, and manual alignment was used. Peptides were identified using the UniProt Human Reference Proteome database 2022, search parameters were as follows: trypsin digest reagent; max 3 missed cleavages; max protein mass 800 kDa, post-translational modifications Carbamidomethyl C, oxidation M. Tolerance parameters had a false-discovery rate less than 4%. Ion matching requirements were set as follows: 2 or more fragments/peptides, 3 or more fragments/proteins, and 1 or more peptides/protein. Proteins with < 2 unique peptides were excluded. Proteins identified within Progenesis were ranked by significance from ANOVA (unadjusted _p_ < 0.05). An independent univariate ANOVA was carried out on raw mass spectrometry data for all proteins with an unadjusted _p_ value < 0.05 (Supplementary Information 1). To control for multiple comparisons, post hoc pairwise comparisons with Bonferroni correction (for three comparisons) were made for all proteins with a main effect of case type. Proteins for which one (or more) pairwise comparison reached significance with Bonferroni correction were ranked by fold-change, and a 1.25-fold-change cut off for both up- and downregulated proteins was applied to examine alterations between DSAD, EOAD and HA controls. Ingenuity Pathway Analysis (IPA) (Qiagen) was used to carry out canonical pathway analysis on the three comparisons to determine the altered biological processes and functions that the differential protein abundances represented. A _p_ < 0.05 cutoff for Bonferroni-adjusted p values was applied within the software. The mass spectrometry proteomics data have been deposited to the ProteomeXchange Consortium via the PRIDE [52] partner repository with the dataset identifier PXD058779 and https:// doi. org/ 10. 6019/ PXD05 8779. 

### **Single‑nuclei RNA‑sequencing** 

Nuclei were isolated from frozen frontal cortex from discovery cohort cases (Table 1). Tissue was transferred directly onto ice-cold sucrose buffer and homogenised by hand. The homogenate was layered on top of a sucrose cushion and nuclei were recovered after centrifugation. Nuclei were resuspended in PBS containing BSA (to prevent clumping) and RNase inhibitors, counted, and diluted to 1,000 nuclei/ μl. Sequencing libraries were prepared using the “single 

Page 7 of 33 49 

Acta Neuropathologica          (2025) 149:49 

cell 3’ library kit v3” with the Chromium instrument (10X Genomics) aiming to obtain libraries for ~ 5,000 independent nuclei per sample. Libraries were sequenced on an Illumina NovaSeq6000 instrument (UCL Genomics), to an average of at least 100,000 reads/nucleus. 

Raw sequencing data were processed through the software CellRanger (10X Genomics) to assign each transcript read to its respective nucleus, and we performed alignment to the transcriptome, counting reads, and processing of the unique molecular identifier tag to reduce PCR bias [73]. The resulting gene count table was analysed using the Seurat package (version 5) [24]. Quality control was performed to remove low-quality cells based on the number of detected genes and unique molecular identifiers (UMIs). Cells with an unusually high number of UMIs, suggesting potential doublet events, were also excluded using scDblFinder [18]. Using SCTransform, transcript expression data were normalised to adjust for differences in sequencing depth between cells and scaled to correct for cell-to-cell variation in total UMI count [22]. Data were also normalised to remove confounding sources of variation such as mitochondrial mapping percentage, post-mortem delay, age of death, and batch number. 

Principal component analysis (PCA) was performed on the scaled data to reduce the dimensionality of the dataset. The top principal components explaining the most significant variance in the data were retained for downstream analysis. The PCA-generated principal components were used for clustering cells using the graph-based Louvain algorithm implemented in Seurat. Cluster annotation was performed to identify putative cell types based on known marker genes. Marker genes for various cell types were obtained from the literature and publicly available databases [35]. Cell types were annotated by comparing the expression pattern of marker genes within each cluster. 

The snRNAseq data were visualised using a Uniform Manifold Approximation and Projection (UMAP) to view the cell clusters in two dimensions. Dot plots were generated to visualise the expression patterns of marker genes and differentially expressed genes (DEG) in each cell type. DEG analysis was performed to identify genes that were significantly differentially expressed between identified cell clusters. This analysis was carried out using the “FindMarkers” function in Seurat, employing Wilcoxon rank-sum analyses. Any clusters with less than four nuclei were omitted from DEG analysis. All statistical analyses were performed using R (version 4.2.1) and relevant packages, as specified in the text. Statistical significance was defined as a false-discovery rate of < 0.05. IPA (Qiagen) was used to carry out canonical pathway analysis to understand the altered biological processes and functions that the differentially expressed genes represented. The data discussed in this publication have been deposited in NCBI's Gene Expression Omnibus [14] 

and are accessible through GEO Series accession number GSE284141. 

Data from the published snRNAseq dataset [49] were re-analysed to examine the expression of key target genes between DSAD and healthy control cases used in that study. The data were downloaded, and Scanpy toolkit in Python was used for log transformation and normalising the raw data. Violin plots were used to visualise the expression of Hsa21 and non-Hsa21-associated genes in DSAD versus healthy control samples. Mann–Whitney U non-parametric test was employed to determine the statistical significance of the observed differences. 

### **RNA preparation, RNA integrity assay, and quantitative PCR** 

RNA was extracted using the Monarch Total RNA Miniprep Kit (NEB, T2010) according to the manufacturer’s instructions using Proteinase K digestion at 55 ℃ for 5 min. Genomic DNA was removed by gDNA column, prior to application to an RNA Purification Column for on-column DNase treatment (DNase I for 15 min at room temperature), prior to washing and elution in RNase-free water. RNA Integrity number (RIN) was measured using an RNA ScreenTape Assay on the Agilent 4200 TapeStation system (Agilent, G2991AA) using RNA buffer (Agilent, 5067–5577) (Supplementary Table 2). cDNA was produced using the SuperScript™ First-Strand Synthesis System for RT-qPCR kit (Thermo Fisher, 11904–018) according to the manufacturer’s instructions. Samples were incubated at 65 ℃ for 5 min with 10 mM dNTP mix and Random hexamers, prior to the addition of 10X RT Buffer, 25 mM MgCl2, 0.1 M DTT and RNaseOUT and SuperScript™ II RT enzyme, for the production of cDNA; room temperature for 10 min, 42 ℃ for 50 min, 70 ℃ for 15 min. RNA was then digested with RNase H at 37 ℃ for 20 min. Taqman RT-qPCR system was used to perform RT-qPCR, using TaqMan™ Multiplex Master Mix (Thermo Fisher, 4461881), _ACTB_ TaqMan Assay (Reported dye: VIC) (Hs0302943_g1), _GAPDH_ TaqMan Assay (Reporter dye: JUN) (Thermo Fisher, 4486527), and _APOE_ TaqMan Assay (Hs00171168_m1, Reporter dye: FAM). Samples were run on fast mode on a Quantstudio 3 Real-time PCR system (Thermo Fisher, A28137), to generate a cycle threshold (Ct) for the housekeeping genes and genes of interest. An average of the triplicate Ct values per sample was used. Relative transcript expression was calculated using the  2<sup>–ΔΔCt</sup> method. 

### **Western blot** 

50–100 mg of frozen tissue was homogenised in 500 µL T-PER Tissue Protein Extraction Reagent (Thermo Fisher, 

49 Page 8 of 33 

Acta Neuropathologica          (2025) 149:49 

78510) with PhosSTOP phosphatase inhibitor (Roche, 04906837001) and cOmplete Protease Inhibitor Cocktail (Roche, 04693116001), using a Tissue Ruptor with disposable probes (Qiagen, 990890). The lysate was centrifuged at 10,000×g for 30 min at 4 ℃ . Supernatant was aliquoted and stored at − 70 ℃ . Total protein concentration was calculated using Protein Assay Dye Reagent (Bio-Rad, 5000006) in triplicate and read at 595 nm using a microplate reader (Tecan Spark, ZT2973521S), or by Pierce BCA Protein Assay kit (Thermo-Fisher, 23225). 1 µg/µL of protein from each sample was prepared in NuPAGE™ LDS Sample Buffer (4X) (Thermo Fisher, NP0007), and NuPAGE™ Sample Reducing Agent (10X) (Thermo Fisher, NP0004) denaturing at 95 ℃ for 5 min. Linearity of signal was experimentally determined. 5–15 µg protein was loaded per lane of 26-well NuPAGE™ 4–12%, Bis–Tris, 1.0 mm, Midi Protein Gels (Thermo Fisher, WG1403BOX) or to a 26-well, 18-well, or 12 + 2-well, 4–12% Criterion XT Bis–Tris Protein Gel (Bio-Rad, 3450125) with Chameleon Duo Pre-stained Protein Ladder (Licor Bio, 928–60000). Sample loading order was randomised. Gels were run in 1X NuPAGE™ MES SDS Running Buffer (Thermo Fisher, NP0002) at 100 V, 400 mA and 120 Watts for 120–180 min. Proteins were transferred to PVDF membranes using the Trans-Blot Turbo Midi 0.2 µm PVDF Transfer Packs (Bio-Rad, 1704157) in the Transblot Turbo Transfer System (Bio-Rad, 1704150) at 25 V and 2.5 Amp for 7–20 min. Membranes were stained for total protein using the Revert 700 Total Protein Quantification kit (Licor Bio, 926–11016). After total protein quantitation and washing, membranes were blocked for 1 h in  Intercept<sup>®</sup> Blocking Buffer (Licor Bio, 927–70001) and incubated in primary antibodies [APOE (Calbiochem, 178,479), APOE (Sigma, SAB2701949), APP (Y188, abcam, Ab220793), S100B (Abcam, Ab41548), Tau (Dako, A0024), and AT8 (Thermo Fisher, MN1020)] diluted in blocking buffer overnight at 4 ℃ . Followed by incubation with secondary antibody  [IRDye<sup>®</sup> 680RD Goat anti-Mouse IgG Secondary Antibody (Licor Bio, 926–68070),  IRDye<sup>®</sup> 800CW Goat anti-Rabbit IgG Secondary Antibody (Licor Bio, 926–32211) or  IRDye<sup>®</sup> 800CW Donkey anti-Goat igG Secondary Antibody (Licor Bio, 926–32214) diluted in blocking buffer for 1 h at room temperature in the dark with rocking, prior to imaging using the  Odyssey<sup>®</sup> CLx Imaging system (Licor Bio)]. For re-probing, membranes were stripped for 20 min with rocking using Restore™ Western Blot Stripping Buffer (Thermo Fisher, 21059), blocked for 1 h, and re-incubated with antibody. Empirica Studio v3.2 (Licor Bio) was used to quantify protein bands and normalise to total protein in the same lane. All samples were normalised against the 

average HA or YC control value within a blot. A minimum of two technical replicates per sample were then averaged. 

### **Protein fractionation and amyloid‑β quantification** 

Fractionation was carried out as previously described [61]. Total brain sample was weighed prior to homogenisation in three volumes of TBS (50 mM TBS-HCL (Fisher Scientific, 10776834), pH8) containing PhosSTOP phosphatase and cOmplete Protease Inhibitor Cocktails, with a Tissue Ruptor and disposable probes. Samples were then balanced prior to centrifugation at 186,000×g in an Optima Max-XP Benchtop Ultracentrifuge (Beckman Coulter, 393315) fitted with a fixed-angle rotor TLA-55 (Beckman Coulter, 366725) for 30 min at 4 ℃ . The supernatant is the TBS fraction and was aliquoted, snap frozen, and stored at − 70 ℃ (soluble fraction). The pellet was resuspended in three volumes of original tissue weight in ice-cold Triton-X-100 buffer (1% Triton-X-100 (Sigma, X100-5ML) in TBS, pH8) containing protease and phosphatase inhibitors, balanced, and centrifuged at 186,000×g for 30 min at 4 ℃ . Resulting Triton supernatant was aliquoted, snap frozen, and stored at − 70 ℃ (membrane-associated fraction). The pellet was resuspended in three volumes of Guanidine-HCl buffer [5 M guanidineHCl (Thermo Fisher, 24110) in TBS, pH 8] containing protease and phosphatase inhibitors, incubated overnight with shaking at 4 ℃ , aliquoted, and stored at − 70 ℃ (plaqueassociated/aggregated fraction). 

Amyloid-β38, 40 and 42 isoforms were quantified in fractionated protein samples using the MSD V-PLEX Aβ Peptide Panel 1 (6E10) Kit (MesoScale Discovery, K15200E-2). The Tris and Triton fractions were diluted 1:4, and the Guanidine fraction was diluted 1:10,000 in kit provided Diluent 35. Analyte binding was quantified by an SULFOTAG conjugated anti-Aβ 6E10 detection antibody, using an MSD SECTOR S 600 plate reader. Discovery Workbench 4.0 software was used to analyse plate data based on the standard curve. Analyte concentration (pg/mL) was normalised to tissue weight per buffer volume homogenised in to give a final concentration (pg/mg) which was used for statistical analysis. 

### **Immunohistochemistry and immunofluorescence** 

8 µm paraffin-embedded sections mounted on SuperFrost slides were received from NBTR and SWDBB. Sections were baked at 60 ℃ overnight followed by de-waxing in xylene and rehydration in a series of ethanol washes at 100%, 90%, and 70%. Endogenous peroxidase activity was blocked in a 10 min incubation of methanol and 2% hydrogen peroxide solution. Antigen retrieval was carried out with 98% formic acid for 10 min (for APOE staining only), followed by boiling in citrate solution (0.225 mg/mL citric 

Page 9 of 33 49 

Acta Neuropathologica          (2025) 149:49 

acid + 2.9 mg/mL trisodium citrate) for 10 min. Sections were blocked in 10% milk solution for 1 h and incubated with primary antibody solution (goat anti-APOE, Calbiochem, 178,479; 1:500) for 1 h at room temperature, or mouse anti-APP MAB348-100 clone 22C11, 1:200, and rat anti-GFAP 13–0300 clone 2.2B10, 1:400) overnight at 4 ℃ ). Sections previously incubated with anti-APOE antibody were washed with TBS-T then incubated with biotinylated secondary antibody (donkey anti-goat, Vector Laboratories; 1:200) for 30 min, followed by washing with TBS-T and incubation with Vectastain Elite ABC Kit solution (Vector Laboratories). These slides were washed with TBS-T and developed using ImmPact DAB Substrate Kit solution (Vector Laboratories), and imaged at × 40 magnification on an Olympus VS120 digital slide scanner **.** Sections previously incubated with anti-APP and anti-GFAP antibodies were washed with PBS-T and incubated with Alexa-fluorophore-conjugated secondary antibodies (Donkey anti-mouse 568 and Donkey anti-rat 647; 1:500) for 60 min at room temperature. These sections were washed and then incubated with 0.1% Sudan Black solution for 10 min at room temperature. They were differentiated with 30% ethanol before being washed with PBS-T. DAPI (1:1000) was applied to sections for 15 min followed by a final set of washes. Sections were coverslipped with VectaShield Plus Antifade mounting media and cured overnight. Slides were imaged on a Cairn Spinning disc confocal microscope at ×40 magnification. 

### **Experimental design and statistical analysis** 

Individual post-mortem brain donor was used as the unit of replication. Unique identification numbers were assigned to all samples to ensure the study remained blind and for technical randomisation during data acquisition and analysis. Statistical analysis was carried out using SPSS Statistics 29 (IBM) for ANOVA and Prism 10 (GraphPad) for correlation analysis. When ANOVA was used for analysis, sex and case type (HA, EOAD, or DSAD) were used as variables, and age at death and post-mortem interval (PMI) as covariates. We also repeated our analysis including _APOE_ genotype as a variable for the analysis of APOE abundance by western blot and mass spectrometry, but note that this is exploratory as we had a low number of cases, particularly of _APOE_ ɛ2ɛ3 and ɛ2ɛ4 alleles, in this case series. Graphs were plotted using Prism 10 (GraphPad), data were presented as mean ± standard error of the mean (SEM), and _p_ values < 0.05 were considered to be statistically significant. A summary of samples that were used for each experiment is found in Supplementary Table 3. 

## **Results** 

### **Label‑free proteomic comparison of DSAD, EOAD, and healthy ageing identifies proteins that have changed abundance resultant from trisomy 21** 

To understand how an extra copy of Hsa21 changes the abundance of proteins within the brain in the context of AD, we quantified the abundance of proteins by label-free mass spectrometry of the frozen frontal cortex (BA10) in individuals with DSAD, EOAD, and HA controls. We identified 2855 proteins with 2 or more unique peptides in the study; we observed that 241 proteins were significantly different between case types (Supplementary Information 1; Tables 4, 5, 6, Fig. 1). 

In this study, we primarily aimed to identify proteins that had altered abundance due to trisomy 21. Thus, we first focused on Hsa21-encoded proteins within the dataset which we hypothesised would have increased abundance due to the dosage imbalance caused by the extra copy of Hsa21. We identified 23 Hsa21-encoded proteins (Supplementary Information 1) and found that 7 of these were significantly increased in DSAD cases compared with either HA or cases of EOAD (Table 4). These findings were consistent with previous reports of increased abundance of APP (amyloid precursor protein), S100B (S100 calcium-binding protein B), and SYNJ1 (synaptojanin-1) in the frontal cortex and CSTB (cystatin-B) in the temporal cortex of people with DSAD [45, 58, 71]. Our finding of raised PDXK (pyridoxal kinase), contrasts with a previous report that the protein was not elevated in the brains of individuals with DS at ~ 19 week gestation [62], but is consistent with a recent proteomics report [43]. Raised abundance of CBR1 (carbonyl reductase 1) and PFKL (6-phosphofructokinase) in the brain of individuals with DSAD has recently been reported [43]. We notably detected multiple Hsa21-encoded proteins, such as CCT8 and USP16, in the frontal cortex with similar abundance in all three case types (CCT8 HA x ̄ = 62,003, DSAD x ̄ = 64,142, EOAD x ̄ = 62,610, and USP16 HA x ̄ = 868, DSAD x ̄ = 873, EOAD x ̄ = 844) (Supplementary Information 1). Thus, an additional copy of a Hsa21 gene due to trisomy does not always result in an elevation of protein abundance. 

To identify proteins encoded by genes on other chromosomes with altered abundance in DSAD compared to EOAD or HA controls, we examined all significantly changed proteins (Supplementary Information 1) that were altered ± 1.25-fold. This identified 71 upregulated proteins that were not encoded by Hsa21 (Table 5, Fig. 1a–d). Notably, we identified that APOE (apolipoprotein E), encoded on chromosome 19, was upregulated in DSAD compared 

49 Page 10 of 33 

Acta Neuropathologica          (2025) 149:49 

**<mark>Table 4</mark>** <mark>Signif</mark> i <mark>cantly increased chromosome 21 encoded proteins in DSAD frontal cortex</mark> 

||||**Adj**<br>**(**|**usted p-va**<br>**Bonferroni**|**lue**<br>**)**|**F**|**old chang**|**e**|
|---|---|---|---|---|---|---|---|---|
|**Protein name**|**Gene**<br>**name**|**Progenesis**<br>**Case type**<br>**ANOVA (p)**|**DSAD**<br>**versus**<br>**HA**|**DSAD**<br>**versus**<br>**EOAD**|**EOAD**<br>**versus**<br>**HA**|**DSAD**<br>**versus**<br>**HA**|**DSAD**<br>**versus**<br>**EOAD**|**EOAD**<br>**versus**<br>**HA**|
|Pyridoxal kinase|_PDXK_|8.78E-07|<0.000<br>1|<0.000<br>1|>0.999<br>9|1.54|1.61|-1.04|
|Cystatin B|_CSTB_|0.0007416|0.0274|0.0796|>0.999<br>9|1.87|1.72|1.09|
|Synaptojanin-1|_SYNJ1_|0.0031671|0.0373|0.0101|>0.999<br>9|1.2|1.3|-1.08|
|Amyloid precursor<br>protein|_APP_|0.0035328|0.0179|>0.999<br>9|0.1972|1.84|1.12|1.64|
|Protein S100-B|_S100B_|0.0070407|0.0137|0.2301|0.9148|1.83|1.39|1.32|
|Carbonyl reductase<br>[NADPH]1|_CBR1_|0.0107494|0.0214|0.4705|0.6994|1.76|1.29|1.37|
|Phosphofructokinase<br>liver type|_PFKL_|0.0120288|0.0668|0.0108|0.8841|1.36|1.67|-1.23|



_HA_ healthy ageing, _DSAD_ Down syndrome–Alzheimer’s disease, _EOAD_ early onset Alzheimer’s disease, Discovery cohort, _n_ = 4 HA, _n_ = 8 DSAD, _n_ = 3 EOAD Significantly altered Hsa21-encoded proteins between case types (ANOVA and post hoc pairwise with Bonferroni correction _p_ < 0.05), which have increased abundance (> 1.25-fold) in DSAD frontal cortex compared with either HA or EAOD matched controls. Magenta represents upregulated proteins, green represents downregulated proteins, and greater intensity of colour indicates a greater degree of change 

to both EOAD and HA controls (Table 5, Fig. 1a, b). APOE is a lipoprotein involved in the transport of cholesterol and phospholipids between cells, and allelic variation in the _APOE_ gene is a strong genetic risk factor for AD [16, 44]. We identified 64 unique peptides that mapped to APOE, and 16 of these were significantly elevated in DSAD cases, suggesting that upregulation of the proteins’ abundance in the frontal cortex is caused by trisomy of Hsa21 (Supplementary Information 1). Similarly, we also identified that LRP1 (Prolow-density lipoprotein receptor-related protein 1), ATOX1 (Copper transport protein ATOX1), and EIF4E (Eukaryotic translation initiation factor 4E) were elevated in DSAD compared with both HA and EOAD controls, indicating that their upregulation is likely to be driven by trisomy 21. 

We also identified 67 proteins encoded by chromosomes other than Hsa21 that were downregulated in DSAD compared to EOAD or HA controls (Table 6). This included UQCRB (Cytochrome b-c1 complex subunit 7), and STX1B (Syntaxin-1B) that were downregulated in the brains of individuals with DSAD compared with both EOAD and HA groups (Table 6, Fig. 1). Our analysis found 5 proteins that were commonly upregulated, and 13 proteins that were commonly downregulated, in DSAD compared with HA, and EOAD compared with HA, suggesting that these 

proteins were dysregulated due to similar mechanisms of AD (Fig. 1d, e). 

To further understand these data, IPA was used to identify altered canonical pathways when comparing DSAD with HA, DSAD with EOAD, and EOAD with HA. Considerable overlap in the pathways altered was observed when comparing DSAD with HA, and EOAD with HA, including upregulation of both neutrophil degranulation and mitochondrial dysfunction, and a downregulation of oxidative phosphorylation (Supplementary Fig. 1). This highlights mechanistic overlaps between AD in people who have DS and individuals in the general population. 

### **The transcriptome is altered in the frontal cortex of individuals with DSAD compared with EOAD and HA in a range of cell types** 

To determine which cell types may contribute to the identified changes in protein abundance in DSAD, we undertook a snRNAseq study in the same cases which underwent proteomic analysis (discovery cohort, Table 1). We sequenced the transcriptome of nuclei gathered from the 16 cases. After quality control preprocessing, we recovered a total of 89,649 nuclei across all samples of which we identified a total of 38 molecularly unique clusters (Fig. 2a). Less than 5000 nuclei 

Page 11 of 33 49 

Acta Neuropathologica          (2025) 149:49 

**Table 5** Significantly increased non-chromosome 21 encoded proteins in DSAD frontal cortex 

||**G**|**Progen**<br>**esis**<br>**C**|**Adju**<br>**(B**|**sted p-v**<br>**onferro**|**alue**<br>**ni)**|**Fol**|**d-Chan**|**ge**|
|---|---|---|---|---|---|---|---|---|
|**Protein name**|**ene**<br>**name**|**ase**<br>**type**<br>**ANOVA**<br>**(p)**|**DSA**<br>**D**<br>**versu**<br>**s HA**|**DSA**<br>**D**<br>**versu**<br>**s**<br>**EOA**<br>**D**|**EOA**<br>**D**<br>**versu**<br>**s HA**|**DSA**<br>**D**<br>**vers**<br>**us**<br>**HA**|**DSA**<br>**D**<br>**vers**<br>**us**<br>**EOA**<br>**D**|**EOA**<br>**D**<br>**vers**<br>**us**<br>**HA**|
|Lupus La protein|_SSB_|6.12E-<br>05|0.005<br>5|0.750<br>1|0.166<br>8|3.60|1.32|2.73|
|NACHT_ LRR and<br>PYD domains-<br>containing protein 8|_NLRP8_|2.43E-<br>04|0.596<br>4|0.004<br>9|0.085<br>3|1.22|2.50|-2.05|
|Apolipoprotein E|_APOE_|0.00035<br>3|0.001<br>7|0.010<br>9|>0.99<br>99|2.13|1.83|1.16|
|Pleiotrophin|_PTN_|0.00042<br>8|0.015<br>3|0.113<br>4|>0.99<br>99|3.70|2.22|1.66|
|Neural Wiskott-<br>Aldrich syndrome<br>protein|_WASL_|0.00059<br>5|0.005<br>8|0.088<br>3|>0.99<br>99|3.01|1.86|1.62|
|40S ribosomal<br>protein S10|_RPS10_|0.00070<br>779|>0.99<br>99|0.000<br>8|0.007<br>4|1.04|1.29|-1.25|
|Dynein light chain<br>roadblock-type 1|_DYNLR_<br>_B1_|0.00074<br>309|0.751<br>9|0.001<br>3|0.019<br>7|1.07|1.38|-1.29|
|Nuclear distribution<br>protein nudE|_NDE1_|0.00107<br>|0.009|0.973|0.197||||
|<br>homolog 1||3|8|7|8|3.63|1.29|2.81|
|Transcriptional<br>activator protein Pur-<br>beta|_PURB_|0.00127<br>234|0.078<br>4|0.020<br>3|0.001|-1.37|2.13|-2.93|
|Microtubule-<br>associated protein<br>tau|_MAPT_|0.00158<br>654|0.016<br>7|>0.99<br>99|0.085<br>7|2.84|1.05|2.69|
|Actin-binding LIM<br>protein 1|_ABLIM_<br>_1_|0.00186<br>984|>0.99<br>99|0.003<br>6|0.004<br>7|-1.05|2.34|-2.46|
|Adenylyl cyclase-<br>associatedprotein 1|_CAP1_|0.00196<br>4|0.005<br>1|0.053|>0.99<br>99|1.35|1.25|1.09|
|G-protein-signaling<br>modulator 1|_GPSM1_|0.00210<br>727|0.576<br>3|0.025<br>3|0.006<br>4|-1.15|1.61|-1.85|
|Heat shock protein||0.00218|0.038|0.770|0.015||||
|<br>beta-1|_HSPB1_|366|3|9|9|1.92|-1.22|2.34|
|Collagen alpha-|_COL25_|0.00228|0.006|0.275|0.485||||
|1(XXV)chain|_A1_|1|5|3|7|1.71|1.28|1.34|
|Baculoviral IAP<br>repeat-containing<br>protein 6|_BIRC6_|0.00234<br>938|0.725<br>2|0.022<br>4|0.007<br>1|-1.10|1.42|-1.57|
|<br>EdhiliA3|_SH3GL_|0.00310|0.205|0.005|0.230||||
|nopn-|_3_|835|2|3|2|1.12|1.31|-1.17|
|Kinesin-like protein|_KIF20A_|0.00355|>0.99|0.013|0.025||||
|KIF20A||41|99|5|4|-1.01|2.18|-2.20|
|Proteasome subunit||000389|0012|>099|0016||||
|<br>alpha type-2|_PSMA2_|.<br>86|.<br>8|.<br>99|.<br>9|1.26|-1.04|1.30|



49 Page 12 of 33 

Acta Neuropathologica          (2025) 149:49 

##### **Table 5** (continued) 

|Prolow-density<br>lipoprotein receptor-<br>related protein 1|_LRP1_|0.00393<br>839|0.018<br>8|0.007<br>7|>0.99<br>99|1.21|1.29|-1.06|
|---|---|---|---|---|---|---|---|---|
|BRO1 domain-|||||||||
|<br>containing protein|_BROX_|0.00398<br>|0.037|>0.99|0.115||||
|<br>BROX||335|2|99|1|3.55|1.01|3.51|
|Enolase-|_ENOP_|0.00406||0.005|0.178||||
|phosphatase E1|_H1_|696|0.303|7|1|1.09|1.27|-1.16|
|Guanine nucleotide<br>exchange factor<br>DBS|_MCF2L_|0.00415<br>188|0.013<br>3|0.307<br>6|0.002<br>7|-1.38|1.27|-1.76|
|Adaptin ear-binding<br>coat-associated<br>protein 1|_NECAP_<br>_1_|0.00457<br>562|>0.99<br>99|0.012<br>6|0.038<br>2|1.03|1.73|-1.68|
|Gamma-<br>aminobutyric acid|_GABBR_|0.00461|||||||
|<br>type B receptor<br>subunit 1|_1_|753|0.320<br>5|0.030<br>7|0.004<br>5|-1.14|1.35|-1.54|
|Copper transport<br>protein ATOX1|_ATOX1_|0.00523|0.012<br>6|0.031<br>4|>0.99<br>99|1.36|1.34|1.02|
|Clusterin|_CLU_|0.00541<br>844|0.036<br>4|>0.99<br>99|0.092<br>1|1.81|-1.02|1.84|
|Plastin-1|_PLS1_|0.00558<br>564|0.012<br>8|>0.99<br>99|0.054<br>5|1.52|1.01|1.50|
|Ankyrin repeat and|||||||||
|<br>sterile alpha motif|_ANKS1_|0.00559|||||||
|domain-containing|_B_|041|0.011|>0.99|0.053||||
|<br>protein 1B|||1|99|7|1.37|1.01|1.35|
|Polypyrimidine tract-<br>binding protein 2|_PTBP2_|0.00621<br>011|>0.99<br>99|0.022<br>7|0.021<br>7|-1.06|1.75|-1.85|
|Cytoplasmic FMR1-<br>interacting protein 2|_CYFIP2_|0.00673<br>372|>0.99<br>99|0.011<br>2|0.036<br>4|1.02|1.29|-1.27|
|Sodium channel<br>protein type 1|_SCN1A_|0.00681<br>|>0.99|0.006|0.009||||
|<br>subunit alpha||675|99|4|8|-1.02|1.50|-1.54|
|Oxysterol-binding<br>protein-related|_OSBPL_<br>|0.00763<br>|0.339|0.003|0.092||||
|<br>protein 2|_2_|413|8|1|8|1.17|1.67|-1.43|
|Serine/threonine-<br>protein kinase ATR|_ATR_|0.00805|0.619|0.016<br>3|0.233<br>8|1.29|2.75|-2.12|
|26S proteasome<br>non-ATPase|_PSMD1_<br>|0.00840<br>|0.204|0.023|0.739||||
|regulatory subunit 14|_4_|853|5|4|4|1.16|1.31|-1.13|
|Synaptic vesicle<br>membrane protein<br>VAT-1 homolog|_VAT1_|0.00842<br>91|0.011<br>3|0.248<br>1|0.766<br>6|1.35|1.18|1.15|
|Coronin-1B|_CORO_<br>_1B_|0.00941<br>744|0.755<br>2|0.001<br>6|0.023<br>4|1.14|2.06|-1.81|
|Bifunctional epoxide||0.01011|0.015|0.223|>0.99||||
|<br>hydrolase 2<br>|_EPHX2_|2|3|1|99|1.67|1.34|1.25|
|1-<br>phosphatidylinositol<br>4_5-bisphosphate<br>phosphodiesterase|_PLCB2_|0.01056<br>253|>0.99|0.012|0.008||||
|<br>beta-2|||99|6|1|-1.08|1.59|-1.71|
|Microtubule-||001058|>099|0023|0154||||
|associatedprotein 4|_MAP4_|.<br>463|.<br>99|.<br>2|.<br>9|1.13|1.91|-1.69|



Page 13 of 33 49 

Acta Neuropathologica          (2025) 149:49 

**Table 5** (continued) 

|Short coiled-coil<br>protein|_SCOC_|0.01060<br>2|>0.99<br>99|0.030<br>2|0.245|1.26|3.38|-2.67|
|---|---|---|---|---|---|---|---|---|
|5'(3')-||001380|||||||
|deoxyribonucleotidas<br>e cytosolic type<br>|_NT5C_|.<br>6|0.020<br>7|0.262<br>3|>0.99<br>99|1.52|1.27|1.19|
|UTP--glucose-1-<br>phosphate|_UGP2_|0.01392<br>|0.026|0.144|>0.99||||
|<br>uridylyltransferase||817|4|8|99|1.30|1.22|1.07|
|Exosome complex<br>|_EXOSC_<br>|0.01438<br>|>0.99||0.063||||
|component RRP4|_2_|316|99|0.027|9|1.01|1.33|-1.31|
|Alpha-protein kinase|_ALPK1_|0.01462|0.020|0.589|0.553||||
|1||606|2|2|6|1.34|1.13|1.18|
|Coiled-coil domain-|_CCDC4_|0.01465|0.022|>0.99|0.104||||
|containing protein 47|_7_|508|1|99|5|1.27|1.02|1.25|
|DENN domain-<br>containing protein 2A|_DENN_<br>_D2A_|0.01515<br>609|>0.99<br>99|0.024|0.136<br>6|1.11|1.88|-1.69|
|Receptor-type<br>tyrosine-protein<br>phosphatase epsilon|_PTPRE_|0.01622<br>89|0.029<br>7|>0.99<br>99|0.137|1.27|1.02|1.24|
|Disabled homolog 2-<br>interacting protein|_DAB2I_<br>_P_|0.01648<br>063|>0.99<br>99|0.009<br>3|0.032|1.03|1.55|-1.51|
|Glutathione S-|_GSTT1_|0.01653|0.030|0.935|0.476||||
|transferase theta-1||819|7|3|6|1.52|1.15|1.32|
|Eukaryotic<br>translation initiation<br>factor 4E|_EIF4E_|0.01736<br>7|0.019<br>5|0.015<br>1|>0.99<br>99|2.31|2.88|-1.25|
|OTU domain-|_OTUD7_|001764|0.569|0.027|0.388||||
|containing protein 7B|_B_|.|1|9|3|1.38|3.15|-2.28|
|E3 ubiquitin-protein<br>ligase UBR4<br>|_UBR4_|0.01779<br>49|0.032|>0.99<br>99|0.061<br>1|1.59|-1.04|1.65|
|Inositol-<br>trisphosphate 3-<br>kinaseA|_ITPKA_|0.01793<br>344|>0.99<br>99|0.011<br>4|0.061<br>4|1.06|1.51|-1.43|
|Microtubule-<br>associated protein<br>RP/EB family<br>member 1|_MAPR_<br>_E1_|0.02059<br>803|0.191<br>2|0.049<br>1|>0.99<br>99|1.18|1.30|-1.10|
|ATP-dependent RNA<br>helicase DDX18|_DDX18_|0.02128<br>132|0.039<br>1|>0.99<br>99|0.165<br>6|1.48|1.03|1.44|
|Ezrin|_EZR_|0.02266<br>892|0.032<br>1|0.734<br>1|0.619<br>8|1.26|1.10|1.14|
|Ubiquitin carboxyl-<br>terminal hydrolase<br>CYLD|_CYLD_|0.02277<br>045|>0.99<br>99|0.046<br>4|0.046<br>6|-1.03|1.37|-1.42|
|Germ cell-less|_GMCL1_|0.02349|0.437|0.040|0.635||||
|protein-like 1||4|4|3|3|1.38|2.34|-1.69|
|DCC-interacting<br>|_APPL1_|0.02442<br>|0.037|0.283|>0.99||||
|protein 13-alpha||567|4|1|99|1.34|1.21|1.11|
|5'-nucleotidase|||||||||
|domain-containin|_NT5DC_|0.02532|0426|0035|0585||||
|g<br>protein 3|_3_|758|.<br>6|.<br>2|.<br>2|1.20|1.53|-1.28|
|||0.02546|0.037|>0.99|0.399||||
|Epoxide hydrolase 1|_EPHX1_|631|4|99|8|1.38|1.10|1.26|
|Core histone macro-|_H2AFY_|0.02556|>0.99|0.048|0.206||||
|H2A.1||47|99|6|9|1.11|2.07|-1.86|
|Splicing factor 45|_RBM17_|0.02719<br>224|>0.99<br>99|0.033<br>6|0.065<br>6|1.00|1.58|-1.58|



49 Page 14 of 33 

Acta Neuropathologica          (2025) 149:49 

**Table 5** (continued) 

|Nephrocystin-3|_NPHP3_|0.03012<br>14|0.044<br>1|>0.99<br>99|0.218<br>4|1.93|1.07|1.80|
|---|---|---|---|---|---|---|---|---|
|4-<br>trimethylaminobutyra<br>ldehyde<br>dehydrogenase|_ALDH9_<br>_A1_|0.03222<br>634|0.044<br>4|>0.99<br>99|0.194|1.40|1.03|1.36|
|Rap guanine<br>nucleotide exchange<br>factor5|_RAPGE_<br>_F5_|0.03310<br>747|>0.99<br>99|0.048<br>2|0.101<br>6|1.02|1.74|-1.71|
|Protein canopy<br>homolog2|_CNPY2_|0.03330<br>722|>0.99<br>99|0.027<br>3|0.035<br>7|-1.03|1.50|-1.54|
|Inositol<br>polyphosphate 5-<br>phosphatase OCRL-<br>1|_OCRL_|0.03781<br>095|0.265|0.049|>0.99<br>99|1.14|1.26|-1.10|
|Protein CASP|_CUX1_|0.03950<br>569|0.038<br>2|0.709<br>1|0.715<br>8|1.49|1.18|1.26|
|Ubiquitin carboxyl-<br>terminal hydrolase<br>24|_USP24_|0.04455<br>977|>0.99<br>99|0.043<br>6|0.171<br>4|1.04|1.33|-1.28|



_HA_ healthy ageing, _DSAD_ Down syndrome–Alzheimer’s disease, _EOAD_ early onset Alzheimer’s disease. Discovery cohort, _n_ = 4 HA, _n_ = 8 DSAD, _n_ = 3 EOAD Significantly altered proteins, not encoded by Hsa21, between case types (ANOVA and post hoc pairwise with Bonferroni correction _p_ < 0.05), which have increased abundance (> 1.25-fold) in DSAD frontal cortex compared with either HA or EOAD matched controls. Magenta represents upregulated proteins, green represents downregulated proteins, and greater intensity of colour indicates greater degree of change 

were obtained from four cases; two DSAD cases (DSAD6, DSAD8) and two EOAD cases (EOAD2, EOAD3), but we have included these cases in our analysis to maintain a balanced sample size (Fig. 2b, Supplementary Information 2). RNA integrity was not found to correlate with the number of nuclei recovered (Pearson’s _R_ = 0.2255 _p_ = 0.4382) (Supplementary Table 2). We noted that for multiple cell types, less than 10 nuclei were recovered from some cases; thus, any identified differential expression should be treated as preliminary and requires independent validation (Fig. 2a, b, Supplementary Information 2). 

Of the 38 clusters, we identified all the main neural cell types (Fig. 2c–k). This included eight excitatory neuronal clusters, four distinct inhibitory neuronal clusters ( _VIP_ , _SST_ , _PVALB_ , and _LAMP5_ ), as well as glial cells; 13 oligodendrocyte, two microglial, four astrocytic, and two oligodendrocyte precursor cell (OPCs) clusters. We also collected nuclei expressing endothelial cell, T cell, fibroblast, and pericyte markers. Differential transcript expression identified increased transcriptomic variability in the astrocytic and excitatory neuron clusters of DSAD when compared to EOAD and HA groups, with fewer but significant changes in transcript expression seen in microglia, isolated oligodendrocytes, and OPCs clusters (Fig. 2l). 

We found increased expression of the Hsa21 genes that also had elevated protein levels in our proteomic study, as well as other Hsa21 genes that we did not identify by mass spectrometry in our proteomic analysis, in DSAD cases compared with euploid controls (Fig. 2m, n). We observed an 

elevation of Hsa21 transcript expression in a range of cell types in DSAD cases compared to HA or EOAD controls. Consistent with a previous report, we found elevated expression of _APP_ in many cell types in the frontal cortex (Fig. 2m, n) [51]. Re-analysis of a previously published snRNAseq dataset, also showed the significant upregulation in _APP_ expression in astrocytes and microglia in DSAD compared to healthy controls [41]. Using immunofluorescence costaining, we found evidence of APP staining within GFAP positive cells in HA, DSAD, and EOAD cases, suggesting that APP protein can be produced in astrocytes (Supplementary Fig. 2), consistent with a recent report in trisomy 21 iPSC-derived astrocytes that showed upregulation of APP [64]. Together, these data highlight that further research on the effect of elevation of this key AD protein in the development of DSAD in cells other than neurons is warranted. 

Of the Hsa21 proteins we identified to have increased abundance in our proteomic study, _CSTB_ was found to have elevated expression in subtypes of astrocytes, and _PDKX_ was raised in a broad range of cell types (Fig. 2m, n). _SYNJ1_ had increased expression in multiple excitatory and inhibitory neuronal populations, as well as populations of oligodendrocyte precursor cells (OPCs). _CBR1_ expression was found to be elevated by trisomy of Hsa21 in a subtype of astrocytes and excitatory neurons (Fig. 2m, n). _S100B_ had increased expression in astrocytes and OPCs, and _PFKL_ in a subtype of astrocytes, OPCs, and excitatory neurons (Fig. 2m, n). Although CCT8 and USP16 were not observed to have changed abundance at the protein 

Page 15 of 33 49 

Acta Neuropathologica          (2025) 149:49 

**Table 6** Significantly decreased non-chromosome 21 encoded proteins in DSAD frontal cortex 

|**Protein**|**Gene**|**Progene**<br>**sis Case**<br>|**Adju**<br>**(B**|**sted p-v**<br>**onferron**|**alue**<br>**i)**|**Fo**|**ld-Chan**<br>|**ge**<br>|
|---|---|---|---|---|---|---|---|---|
|**name**|**name**|**type**<br>**ANOVA**<br>**(p)**|**DSAD**<br>**versu**<br>**s HA**|**DSAD**<br>**versu**<br>**s**<br>**EOAD**|**EOAD**<br>**versu**<br>**s HA**|**DSA**<br>**D**<br>**vers**<br>**us**<br>**HA**|**DSA**<br>**D**<br>**vers**<br>**us**<br>**EOA**<br>**D**|**EOA**<br>**D**<br>**vers**<br>**us**<br>**HA**|
|Phenylalanin<br>e--tRNA<br>ligase alpha<br>subunit|_FARSA_|0.000294<br>73|0.001<br>4|0.146<br>2|0.000<br>3|-1.28|1.16|-1.49|
|Profilin-2|_PFN2_|0.000766<br>63|0.029<br>2|0.001<br>2|0.272<br>2|-1.21|-1.37|1.13|
|Programmed<br>cell death<br>protein5|_PDCD5_|0.000895<br>15|0.428<br>9|0.002<br>3|0.058<br>2|-1.20|-1.61|1.35|
|60S<br>ribosomal<br>protein L12|_RPL12_|0.001586<br>57|>0.99<br>99|0.001<br>5|0.008<br>4|-1.05|-1.46|1.40|
|Keratin_ type<br>II cytoskeletal<br>1b|_KRT77_|0.00164|0.386<br>7|0.001<br>4|0.038<br>9|-1.35|-2.14|1.58|
|Heat shock<br>protein HSP<br>90-beta|_HSP90AB_<br>_1_|0.001675<br>37|>0.99<br>99|0.001<br>4|0.001<br>4|1.11|-1.77|1.95|
|Kinesin-like<br>protein<br>KIF20B|_KIF20B_|0.002076|0.184<br>8|0.010<br>5|0.436<br>9|-1.40|-1.79|1.27|
|Cytochrome<br>b-c1 complex<br>subunit 7|_UQCRB_|0.002157|0.001<br>5|0.047<br>8|0.644<br>5|-1.40|-1.26|-1.11|
|Tyrosine-<br>protein<br>phosphatase<br>non-receptor<br>type<br>substrate 1|_SIRPA_|0.002416<br>61|0.001<br>3|>0.99<br>99|0.008<br>6|-1.31|-1.01|-1.30|
|Type I inositol<br>3_4-<br>bisphosphate<br>4-<br>|_INPP4A_|0.002799|0.606<br>4|0.002<br>5|0.045|-1.25|-1.89|1.52|
|phosphatase|||||||||
|Rabphilin-3A|_RPH3A_|0.003155<br>28|0.005|>0.99<br>99|0.007<br>7|-1.37|1.07|-1.46|
|Acyl-CoA-<br>binding<br>protein|_DBI_|0.003473<br>46|0.125<br>1|0.207<br>2|0.011|1.39|-1.27|1.77|
|Striatin|_STRN_|0.003558<br>1|>0.99<br>99|0.005<br>1|0.008<br>6|1.02|-1.37|1.39|
|Centrosomal<br>protein of 290<br>kDa|_CEP290_|0.005022<br>26|>0.99<br>99|0.004<br>3|0.021<br>4|-1.04|-1.34|1.29|
|Aldehyde<br>Dehydrogena<br>se 1 Family<br>Member A1|_ALDH1A1_|0.006048|0.010<br>5|0.056|>0.99<br>99|-1.31|-1.26|-1.04|
|Membrane<br>protein MLC1|_MLC1_|0.006322<br>83|>0.99<br>99|0.049<br>8|0.022<br>7|1.31|-1.78|2.33|



49 Page 16 of 33 

Acta Neuropathologica          (2025) 149:49 

##### **Table 6** (continued) 

|Very long-<br>chain specific<br>acyl-CoA<br>dehydrogena<br>se_<br>mitochondrial|_ACADVL_|0.006385<br>11|0.504<br>1|0.005<br>2|0.104<br>8|-1.13|-1.40|1.24|
|---|---|---|---|---|---|---|---|---|
|MAP kinase-<br>activated<br>protein kinase<br>3|_MAPKAP_<br>_K3_|0.007990<br>36|>0.99<br>99|0.008<br>7|0.010<br>4|1.05|-1.49|1.56|
|Mediator of<br>RNA<br>polymerase II<br>transcription<br>subunit24|_MED24_|0.009267<br>37|0.019<br>5|0.693<br>1|0.008<br>2|-1.42|1.22|-1.73|
|Synaptosoma<br>l-associated<br>protein 25|_SNAP25_|0.009383<br>56|0.006<br>3|>0.99<br>99|0.129<br>7|-1.29|-1.08|-1.19|
|Syntaxin-1B|_STX1B_|0.010062|0.024<br>7|0.029<br>6|>0.99<br>99|-1.28|-1.30|1.02|
|Plasma<br>membrane<br>calcium-<br>transporting<br>|_ATP2B2_|0.010369<br>59|0.006<br>7|>0.99<br>99|0.064<br>8|-1.36|-1.05|-1.29|
|ATPase 2|||||||||
|Putative heat<br>shock protein<br>HSP 90-beta-<br>3|_HSP90AB_<br>_3P_|0.011111<br>28|>0.99<br>99|0.020<br>4|0.009<br>2|1.20|-1.60|1.92|
|Dematin|_DMTN_|0.011153<br>35|0.008<br>7|>0.99<br>99|0.094<br>4|-1.29|-1.05|-1.22|
|Cytochrome c<br>oxidase<br>subunit 4<br>isoform 1_<br>|_COX4I1_|0.011360<br>74|0.286<br>4|0.008<br>2|0.253|-1.20|-1.45|1.21|
|mitochondrial|||||||||
|ESF1<br>homolog|_ESF1_|0.012203|0.018<br>8|0.576<br>9|0.538<br>3|-1.57|-1.26|-1.24|
|Programmed<br>cell death<br>protein 10|_PDCD10_|0.01242|0.126<br>2|0.031<br>7|>0.99<br>99|-1.45|-1.66|1.15|
|Microtubule-<br>associated|_MAP1LC3_<br>_A_|0.013133<br>58|0.320<br>1|0.010<br>1|0.275<br>4|-1.16|-1.38|1.19|
|proteins<br>1A/1B light<br>chain 3A|||||||||
|Probable<br>JmjC domain-<br>containing<br>histone<br>demethylation<br>protein 2C|_JMJD1C_|0.013340<br>18|>0.99<br>99|0.017<br>4|0.107<br>3|-1.08|-1.39|1.29|
|<br>Synaptic<br>vesicle 2-<br>related<br>protein|_SVOP_|0.013371<br>9|>0.99<br>99|0.024|0.157<br>8|-1.14|-1.61|1.41|
|Syntaxin-1A|_STX1A_|0.013597<br>42|0.019<br>6|>0.99<br>99|0.013|-1.27|1.10|-1.40|
|Torsin-3A|_TOR3A_|0.013997|0.080<br>4|0.043<br>8|>0.99<br>99|-1.37|-1.47|1.07|



Page 17 of 33 49 

Acta Neuropathologica          (2025) 149:49 

**Table 6** (continued) 

|Isobutyryl-<br>CoA<br>dehydrogena<br>se_<br>mitochondrial|_ACAD8_|0.014902<br>54|0.013<br>5|>0.99<br>99|0.027<br>3|-1.64|1.08|-1.77|
|---|---|---|---|---|---|---|---|---|
|Dedicator of<br>cytokinesis<br>protein 7|_DOCK7_|0.016767<br>41|>0.99<br>99|0.014<br>7|0.012|1.07|-1.42|1.52|
|TBC1 domain<br>family<br>member 22A|_TBC1D22_<br>_A_|0.017230<br>7|0.042<br>6|>0.99<br>99|0.062<br>9|-1.59|1.10|-1.75|
|CaM kinase-<br>like vesicle-<br>associated<br>protein|_CAMKV_|0.019373<br>63|>0.99<br>99|0.030<br>2|0.065<br>7|-1.01|-1.35|1.33|
|Lysosome<br>membrane<br>protein 2|_SCARB2_|0.019965<br>23|0.013<br>6|>0.99<br>99|0.055<br>6|-1.30|-1.01|-1.29|
|PRA1 family<br>protein 3|_ARL6IP5_|0.020267<br>86|0.865<br>9|0.043<br>6|0.381<br>3|-1.20|-1.58|1.31|
|Synaptotagmi<br>n-17|_SYT17_|0.020512|0.067<br>2|0.024<br>5|>0.99<br>99|-1.46|-1.62|1.11|
|NK-tumor<br>recognition<br>protein|_NKTR_|0.02079|0.287<br>3|0.028<br>2|0.666<br>6|-1.26|-1.49|1.18|
|Vascular<br>endothelial<br>growth factor<br>receptor 1|_FLT1_|0.020816|0.426<br>3|0.018<br>1|0.351<br>5|-1.37|-1.86|1.36|
|Mitochondrial<br>glutamate<br>carrier 2|_SLC25A1_<br>_8_|0.022037<br>8|>0.99<br>99|0.012<br>2|0.092<br>4|-1.10|-1.43|1.31|
|Cytochrome<br>b-c1 complex<br>subunit 1_<br>mitochondrial<br>|_UQCRC1_|0.022324<br>77|0.012<br>2|0.205<br>6|0.925<br>2|-1.33|-1.21|-1.10|
|Sodium<br>channel<br>protein type 2<br>subunit alpha|_SCN2A_|0.022781<br>71|>0.99<br>99|0.032<br>1|0.198<br>8|-1.09|-1.39|1.27|
|Major prion<br>protein<br>|_PRNP_|0.023159<br>8|0.200<br>7|0.027<br>3|0.832<br>3|-1.23|-1.39|1.13|
|DCC-|||||||||
|interacting<br>protein 13-<br>beta|_APPL2_|0.023178<br>35|>0.99<br>99|0.035<br>7|0.200<br>9|-1.20|-1.87|1.55|
|Copine-8|_CPNE8_|0.024143<br>41|0.554<br>8|0.036<br>9|0.492<br>6|-1.14|-1.32|1.16|
|DNA primase<br>smallsubunit|_PRIM1_|0.024239<br>5|0.594<br>4|0.038<br>4|0.479<br>9|-1.17|-1.40|1.20|
|Glycogen<br>synthase<br>kinase-3 beta|_GSK3B_|0.024807<br>05|>0.99<br>99|0.040<br>1|0.109<br>4|-1.06|-1.73|1.63|
|Centriolin|_CNTRL_|0.025642<br>48|0.013<br>9|0.652<br>9|0.387<br>8|-1.44|-1.18|-1.22|
|Rap guanine<br>nucleotide<br>exchange<br>factor 4|_RAPGEF_<br>_4_|0.026845<br>4|>0.99<br>99|0.032<br>5|0.105<br>2|-1.05|-1.41|1.35|



49 Page 18 of 33 

Acta Neuropathologica          (2025) 149:49 

**Table 6** (continued) 

|SLIT-ROBO<br>Rho GTPase-<br>activating<br>protein 2<br>|_SRGAP2_|0.027811<br>67<br>|>0.99<br>99<br>|0.020<br>2<br>|0.134<br>6<br>|-1.10|-1.42|1.30|
|---|---|---|---|---|---|---|---|---|
|Catenin<br>alpha-2|_CTNNA2_|0.028530<br>37|>0.99<br>99|0.044<br>3|0.061<br>8|1.02|-1.36|1.39|
|Palmitoyl-<br>protein<br>thioesterase<br>1|_PPT1_|0.030839<br>69|>0.99<br>99|0.034<br>2|0.031<br>5|1.07|-1.43|1.53|
|Fibroblast<br>growth factor<br>12|_FGF12_|0.031532<br>25|>0.99<br>99|0.029<br>2|0.026<br>4|1.07|-1.47|1.58|
|Cytochrome c<br>oxidase<br>subunit 2|_MT-CO2_|0.031641<br>87|0.024<br>9|0.618<br>5|0.609<br>9|-1.38|-1.18|-1.17|
|Tubulin<br>alpha-4A<br>chain|_TUBA4A_|0.031835<br>86|0.013<br>7|>0.99<br>99|0.077<br>9|-1.36|-1.03|-1.32|
|Biorientation<br>of<br>chromosome<br>s in cell<br>division<br>protein 1-like<br>1|_BOD1L1_|0.032271<br>77|0.995<br>9|0.010<br>1|0.004<br>9|1.38|-2.10|2.89|
|ELKS/Rab6-<br>interacting/C<br>AST family<br>member 1|_ERC1_|0.033436<br>23|>0.99<br>99|0.047<br>2|0.104<br>2|-1.02|-1.46|1.43|
|Cathepsin B|_CTSB_|0.033732<br>14|>0.99<br>99|0.033<br>7|0.142<br>4|-1.06|-1.34|1.27|
|Guanine<br>deaminase|_GDA_|0.034529<br>9|0.846<br>3|0.042<br>1|0.014<br>5|1.16|-1.39|1.61|
|Neurocalcin-<br>delta|_NCALD_|0.034991<br>13|0.031<br>8|>0.99<br>99|0.027<br>3|-1.32|1.10|-1.45|
|Heterogeneo<br>us nuclear<br>ribonucleopro<br>teinQ|_SYNCRIP_|0.036920<br>96|>0.99<br>99|0.031<br>7|0.241<br>1|-1.09|-1.30|1.20|
|Cytochrome<br>b-c1 complex<br>subunit 6_<br>mitochondrial|_UQCRH_|0.038237<br>47|>0.99<br>99|0.039<br>7|0.174<br>9|-1.34|-2.83|2.11|
|Periplakin|_PPL_|0.042237<br>29|>0.99<br>99|0.047<br>7|0.050<br>2|1.08|-1.62|1.74|
|Beta-<br>synuclein|_SNCB_|0.043451<br>38|>0.99<br>99|0.037|0.174<br>1|-1.06|-1.32|1.24|
|Antithrombin-<br>III|_SERPINC_<br>_1_|0.047911|0.377<br>4|0.029<br>6|0.565<br>7|-1.38|-1.78|1.29|



_HA_ healthy ageing, _DSAD_ Down syndrome–Alzheimer’s disease, _EOAD_ early onset Alzheimer’s disease. Discovery cohort, _n_ = 4 HA, _n_ = 8 DSAD, _n_ = 3 EOAD Significantly altered proteins, not encoded by Hsa21, between case types (ANOVA and post hoc pairwise with Bonferroni correction _p_ < 0.05), which have decreased abundance (> 1.25-fold) in DSAD frontal cortex compared with either HA or EOAD matched controls. Magenta represents upregulated proteins, green represents downregulated proteins, and greater intensity of colour indicates a greater degree of change 

level (Supplementary Information 1), expressions of these Hsa21 genes were elevated in several cell types in the cases of DSAD, demonstrating that altered transcript abundance does not always result in changes to protein levels due to 

endogenous regulatory mechanisms (Fig. 2m, n). These data are consistent with a previous report comparing bulk proteomics and bulk RNAseq in brain samples from young individuals with DS compared with euploid-matched controls, 

Page 19 of 33 49 

Acta Neuropathologica          (2025) 149:49 



<!-- Start of picture text -->
a DSAD vHA b DSAD v EOAD c EOAD v HA<br>6g @ueranges | j Pon 5 Queene Lf ePoa 6 @untames |<br>@rrcreaser i H @vcieases H @ recreates i H<br>2 H H 3 H i s i<br>3 i i id S S rasa SP<br>FyhmeSS Ned tees Ob8 wepyePF Fre ryob Tasyma “ie Ne Poa<br>i « bypiel pre emo FE Pata EF TAM ee ger<br>o ‘f ee 0 ao o-° ames r .<br>2 aA oO 1 2 3 2 oO 2 2 a) 2 4<br>Fold Change (Logs) Fold Change (Loge) Fold Change (Loga)<br>d Upregulated e Downregulated<br>@DsadvHA<br>sad vEOAD<br>@EOAD VHA<br><!-- End of picture text -->

**Fig. 1** Up- and downregulated proteins between DSAD, EOAD, and HA control frontal cortex by label-free proteomics. Volcano plots show  Log2(Fold-change) between case types, **a** DSAD compared with HA control, **b** DSAD compared with EOAD, and **c** EOAD compared with HA control, plotted against −  Log10(ANOVA _p_ ), using foldchange threshold of ± 0.5 and a significance threshold of 1.5, created 

using VolcaNoseR [19]. The top 10 dysregulated proteins are labelled on each plot. Venn diagrams, created in BioVenn [30], demonstrate the common **d** upregulated and **e** downregulated proteins across the three comparisons of DSAD v HA, DSAD v EOAD, and EOAD v HA. Discovery cohort _n_ = 4 HA, _n_ = 8 DSAD, _n_ = 3 EOAD 

which also reported a discordance between transcript and protein levels [56]. Moreover, the protein products of some genes that were significantly increased in expression in DSAD in a broad range of cell types, such as _NCAM2_ and _SON_ , were not identified in our mass spectrometry, showing discordance between snRNAseq and proteomic results. This may be affected by the sensitivity and depth of coverage of these experiments, and further validation is required to study targets not identified within these studies. A few Hsa21 genes have significantly altered expression between EOAD and HA in both the proteomic and transcriptomic datasets, showing the specific effect of three copies of Hsa21 on the expression of genes on this chromosome (Supplementary Fig. 3, Table 4). 

To understand the cell types that may be contributing to the observed wider dysregulation of the proteome we observed in DSAD, we similarly analysed the cell types in which non-Hsa21 proteins had altered transcript expression (Fig. 2o–q). For this study, we focused on proteins we found to be commonly up- or downregulated in DSAD compared to both EOAD and HA groups. This analysis identified that _APOE_ expression was upregulated in endothelial ( _CD34_ expressing, Fig. 2j), pericytic ( _PDGFRB_ expressing, 

Fig. 2f), and astrocytic ( _AQP4, ALDH1L_ or _GFAP_ expressing, Fig. 2h) nuclei in DSAD compared to EOAD, and in a second subtype of astrocytes in DSAD compared to HA (Fig. 2n). In support of these data, re-analysis of a previously published snRNAseq dataset showed the upregulated expression of _APOE_ in astrocytes in DSAD compared to healthy controls [49]. Thus, these cells may be the source of the increased abundance of the protein we observed in the frontal cortex of individuals who had DSAD. Moreover, we observed a decrease in the expression of _APOE_ in a subtype of microglia ( _CX3CR1, ITGAM, AIF1_ , or _P2RY12_ expressing, Fig. 2i) when comparing DSAD and EOAD. 

To further understand cellular changes that may contribute to elevated _APOE_ transcript in DSAD, we used IPA to identify pathways that differed between case types. We focused this analysis on the cell types in which we had observed increased _APOE_ expression. In astrocyte cluster 2, we found many common pathways changed in both the DSAD with HA, and DSAD with EOAD comparisons. In contrast, we observed little overlap in perturbed pathways between the DSAD with HA, and EOAD with HA comparisons. This indicates that the changes in this astrocyte subtype are likely to be driven by trisomy 21 rather than being 

49 Page 20 of 33 

Acta Neuropathologica          (2025) 149:49 



<!-- Start of picture text -->
a Oligodendrocytes b P EZ<br>—s . gem,<br>Fecwaas . = Fs 33 $f<br>c _— d ‘um e ‘aos f ome a) sg: ° °° i:<br>9 _ h aon i now j co Es ga: y<br>y ils i i a pei Bec itia<br>To ™ a.<br>viteey e re ee ee DSAD v HA<br>on ggw<br>Betseed oe: =:SFGCGP TTTTTT TateDSAD vEOADp ped edeteteaeest<br>ven.3- e eee os ee eee <i<br>os! E FPG P PETE PPP i dag peer eee<br>= 3 stg 2" EOAD VHA eg gees<br>= 3s Sits : EEE ULELLPEPLGGa ep peeteeeet eggs.<br>LPPOPOLBELO ICR G OIE<br>n_DSAD vEOAD o _DSADVHA p_DSADVEOAD — q__ EOQADVHA<br>mice. . ° oe e mn] non2] @ a<br>ven . oe ° . ms: mon a<br>“mle So. ° ook see ~ = =<br>IP PREERERELEOMIELE = =e =<br>Geneexpressionchange _Significance Log, Fold Change ee FSF ee & oF oe eS OS<br>© Donets eaten 508<br>3 Opoouaed TREE 308<br>@os<br><!-- End of picture text -->

Page 21 of 33 49 

Acta Neuropathologica          (2025) 149:49 

- **Fig. 2** Single-nuclei RNA-sequencing demonstrates differential expression of chromosome 21 genes in a broad range of cell types, and upregulation of _APOE_ in astrocytes, endothelial cells, and pericytes, in DSAD compared with EOAD and HA controls. **a** Annotated UMAP demonstrates nuclei clusters identified. **b** UMAP demonstrates the identified nuclei by case type. **c** – **j** UMAP demonstrates the molecular identity of each cluster; neurons ( _RBFOX3_ ), excitatory neurons ( _SATB2_ ), inhibitory neurons ( _GAD2_ ), pericytes ( _PDGFRB_ ), oligodendrocytes ( _MOBP_ ), astrocytes ( _ALDH1L1_ ), microglia ( _TYROBP_ ), and endothelial cells ( _CD34_ ). This is further elaborated on in **k** with a dot plot showing multiple cellular markers used to identify cell clusters. **l** The total number of differentially expressed genes (DEGs) detected across nuclei clusters (magenta = upregulated, gree _n_ = downregulated). **m** , **n** Hsa21-encoded genes identified in the proteomics dataset, and other commonly investigated Hsa21 genes, are significantly upregulated across multiple cell types in DSAD compared to EOAD and HA, respectively. **o** – **q** Non-Hsa21 genes which were significantly different between DSAD and both HA and EOAD case types in the proteomic study are represented in dot plots. **o** , **q** _APOE_ is significantly upregulated in astrocytes in DSAD compared to HA, and in astrocytes, endothelial cells and pericytes in DSAD compared to EOAD. Discovery cohort _n_ = 4 HA, _n_ = 8 DSAD, _n_ = 4 EOAD 

a result of general AD pathology (Supplementary Fig. 4). Upregulated pathways included phagosome formation, serotonin receptor signalling, and protein ubiquitination pathways (Supplementary Fig. 4). In the endothelial cell cluster, IPA of DSAD compared with HA and DSAD compared with EOAD indicated an upregulation in synaptogenesis signalling and mitochondrial dysfunction pathways in both comparisons (Supplementary Fig. 5). In endothelial cells, we also observed some overlap between upregulated pathways between the DSAD with HA and the EOAD with HA comparisons. This indicates that the changes in endothelial cells we observed may be in part the result of AD pathology. In the pericyte cell cluster, fewer pathways have enough enriched transcripts to predict the direction of change in the DSAD with HA and EOAD with HA comparisons, limiting the interpretation of these data (Supplementary Fig. 6). Overall, this analysis indicates that trisomy of chromosome 21 may alter the biology of a subtype of astrocytes in the context of AD pathology, and both AD pathology and trisomy of chromosome 21 may affect the biology of endothelial cells. 

### **APOE abundance is increased in DSAD compared to AD in the frontal cortex** 

Our proteomic and transcriptomic study indicated that trisomy 21 leads to raised APOE abundance in the brains of people with DSAD. APOE has a known key role in ADrelated processes including amyloid-β clearance and aggregation, the immune response to pathology, tau pathology development, and the maintenance of cerebrovascular homeostasis [44]. The isoform variation of the protein is associated with an increased risk of developing AD in the general 

population [11, 16, 44]. Moreover, very limited data show that this protein has a different abundance in DSAD. Thus, we focused on validating our observed APOE omics changes to provide new insight into DSAD. 

Our initial data indicated that trisomy 21 may cause an increase in APOE protein in individuals with DSAD compared to individuals who are not trisomic for Hsa21. To validate this hypothesis, we quantified APOE abundance in two larger case series of human post-mortem samples, including both our discovery cohort (Table 1) and validation cohort A (Table 2), by western blot using two different anti-APOE antibodies which bind to epitopes in different parts of the APOE protein sequence (Polyclonal Goat, Calbiochem, 178479; Polyclonal Rabbit anti-APOE, C-terminus epitope, Sigma, SAB2701946). Consistent with our proteomic result, our western blot analysis using both antibodies showed that APOE abundance was significantly higher in DSAD compared to EOAD (Fig. 3a, b, e, f). To determine if a difference in the abundance of _APOE_ transcript was observed between these cases in total tissue, we undertook RT-qPCR on total RNA isolated from the frontal cortex in discovery and validation cohort A samples. Using this method, we found that _APOE_ transcript was higher in DSAD and HA controls compared with EOAD (Fig. 3 i). To further understand the variability in _APOE_ transcript we observed, we measured the RIN of the RNA samples (Supplementary Table 2). RIN was variable but was not affected by age, sex or PMI. RIN was affected by case type [univariate ANOVA, _F_ (2,35) = 8.967, _p_ < 0.001], such that EOAD had the lowest mean RIN at 3.4, with DSAD and HA samples having mean RIN of 5.1 and 5.3, respectively. RIN was also affected by Braak and Braak NFT stage [univariate ANOVA, _F_ (1,35) = 5.453, _p_ = 0.025]. 

In our initial study, we compared DSAD with agematched cases of EOAD from the general population, to control for the young age of onset that occurs in DSAD, and the known effects of ageing on the proteome [4]. These cases of euploid EOAD may not be typical of AD more broadly, and the young age of onset of disease may be the result of genetic or environmental risk factors. To address this limitation, we wanted to determine if the observed increased in APOE in DSAD compared to EOAD was also true for other types of AD, such as LOAD, which have a significantly later age of disease onset. We therefore expanded our study to examine if APOE abundance was altered in further samples from individuals who had DSAD compared with LOAD samples [Validation cohort B, Table 3, DSAD ( _n_ = 10) and LOAD ( _n_ = 10)]. These cases were not matched for age because of the different age of onset of these two forms of AD. Moreover, we also wanted to understand if increased APOE was caused by trisomy 21 alone, or due to an interaction of trisomy 21 and AD. Thus, we also expand our study to examine APOE abundance in samples from young individuals with DS, prior to AD onset compared 

49 Page 22 of 33 

Acta Neuropathologica          (2025) 149:49 



<!-- Start of picture text -->
a b c d<br>kDa 2S EERBSEVOSO HH BE OLOBSESZO 22% 28 B08 95 B25 Bo2dO<br>@Orarara FUOO soe 6ertartaoaqorta APOE >OO >OO>O APOE > = OO O> OO>O APOE<br>34 Sewwmennwwme. (CalbiCabo SentEeSeen sigma MUMRPSNARGNE(CalbiCPS Se - eeewreweee - soma)<br>a<br>90, TTP ELLL Revert iil ae Revert SUé Bebeeeee Reet | BRRERRBEE: DEE Revert<br>HAM3008 Rae 3 OT  =Protein HH7 = BF Protein= Bd7 ROR  =Protein Hil= Protein<br>+ - eens Ake ene Seueeuee<br>suguugueeaea PeSeeeneee 5 ; Eeancee 5<br>18° = cease ehene Sane onee<br>e f * g * ke Of ** i<br>34 — 2? : 2] 23? 4 x<br>3 3 ~3 3 . * s§ —_<br>34oes : =e2 z2se ° =eFe _— 3237° —*<br>ge . De ge Be . 5 bd H<br>ge7]- Se], ge fe v7 $= 4<br>Qs , . ws, este oo ws, 3 a<br>weit is - £e w A af pe 2 *<br>os sa »- Of ao are ty<br>gs g we ZS g 8 .<br><§ § <3 $ 2<br>“0 “0 “0. ~ 0 =0<br>j FePyof FPweGf | L FPPP39 om L P39PP 39 oPev<br>3 4 z6: : z 3 z 3. 100000- :<br>~3 3 ~3 . 3 = :<br>Fe . 2 z2 2 8 80000:<br>E's 3 ae E's se < 2°<br>gE8a o2 . ot£58E* . aS5geE2 ale. otgE?58 on° 3$2 60000:<br>ae . ~£ . ae 2 7s £40000:<br>os . 5 WS). Os, es ws, wm<br>ae 98 A ae 98 i<br>we2i4.22 alie ag<8 . an we2S ag<3 9= 70000<br>23 I! a IFIP 23, g, ;<br>PPCPah a> ab eePoa ee SEMELa> ah a> ob PERPEL49h 05> a,b eg> a> a<br>CR OK Ka CR OK Ks CCK Ca Perrier FX<br>we es ee es EPP Ps PP Ces ex osye<br><!-- End of picture text -->

**Fig. 3** APOE abundance is increased in DSAD compared to matched cases of EOAD at protein and transcript level, independent of _APOE_ genotype. **a** – **d** Representative western blots for APOE (Calbiochem, 178,479), APOE C-terminal (Sigma, SAB2701946), and Revert 700 total protein stain (Licor bio, 926–11,016) in frontal cortex samples from **a** , **b** discovery and validation cohort A ( _n_ = 14 HA, _n_ = 18 DSAD, _n_ = 14 EOAD), and **c** , **d** validation cohort B ( _n_ = 6 YC, _n_ = 6 DS, _n_ = 10 DSAD, _n_ = 10 LOAD). **e** Case type significantly alters APOE abundance (Calbiochem) [Univariate ANOVA _F_ (2,43) = 4.381, _p_ = 0.019], with APOE abundance significantly higher in DSAD than EOAD (post hoc comparison with Bonferroni _p_ = 0.015). **f** Case type significantly alters APOE abundance (Sigma) [Univariate ANOVA _F_ (2,43) = 4.696, _p_ = 0.014], with APOE abundance significantly higher in DSAD than EOAD (post hoc comparison with Bonferroni _p_ = 0.012). No effect of sex, age at death, or PMI was found for either antibody in the discovery and validation A cohorts. **g** Case type significantly alters APOE abundance (Calbiochem), in validation cohort B [Univariate ANOVA, _F_ (3,28) = 5.541, _p_ = 0.004], with APOE abundance significantly higher in DSAD than YC (post hoc correction with Bonferroni, _p_ = 0.033) and in DSAD than LOAD ( _p_ = 0.005). No effect of sex, age at death, or PMI was found. **h** Case type significantly alters APOE abundance (Sigma), in validation cohort B [Univariate ANOVA, _F_ (3,28) = 6.099, _p_ = 0.003], with APOE being significantly higher in DS than LOAD (post hoc 

comparison with Bonferroni, _p_ = 0.002), and in DSAD than LOAD ( _p_ = 0.040). A significant interaction of age at death and case type was identified ( _F_ (1,22) = 6.169, _p_ = 0.021), but no effect of sex or PMI were identified. **i** In qPCR from bulk frontal cortex tissue homogenate, case type alters _APOE_ expression [Univariate ANOVA _F_ (2,38) = 5.373, _p_ = 0.009], with higher _APOE_ expression in HA and DSAD than EOAD (post hoc comparison with Bonferroni _p_ = 0.004 and _p_ = 0.033 respectively). APOE abundance by _APOE_ genotype as detected by western blot ( **j** , **l)** APOE (Calbiochem) ( **k** , **m** ), and APOE (Sigma), and by **n** mass spectrometry. **l** , **m** _APOE_ genotype only available for DSAD and LOAD groups, so only these cases included in analysis. _APOE_ genotype had no effect on APOE abundance by western blot ( **j** ) (Calbiochem) in discovery and validation cohort A [Univariate ANOVA, _F_ (3,42) = 0.333, _p_ = 0.802], **k** (Sigma) in discovery and validation cohort A [Univariate ANOVA, F(3,42) = 0.624, _p_ = 0.604], **l** (Calbiochem) in validation cohort B [Univariate ANOVA, _F_ (5,26) = 1.142, _p_ = 0.364], **m** (Sigma) in validation cohort B (Univariate ANOVA, _F_ (5,26) = 1.488, _p_ = 0.228), **n** or by mass spectrometry [Univariate ANOVA _F_ (2,12) = 0.055, _p_ = 0.947]. **e** , **f** , **i** , **j** , **k** Discovery and validation cohort A, _n_ = 14 HA, _n_ = 18 DSAD, _n_ = 14 EOAD; **g** , **h** , **l** , **m** validation cohort B, _n_ = 6 YC, _n_ = 6 DS, _n_ = 10 DSAD, _n_ = 10 LOAD, (n) discovery cohort, _n_ = 4 HA, _n_ = 10 DSAD, _n_ = 4 EOAD. Data expressed as mean ± SEM, * _p_ < 0.05, ** _p_ < 0.01 

Page 23 of 33 49 

Acta Neuropathologica          (2025) 149:49 

with age-matched euploid samples [Validation cohort B, Table 3, DS ( _n_ = 6) and age-matched controls (YC) ( _n_ = 6)]. 

We found that APOE abundance is significantly higher in DSAD than LOAD (Fig. 3c, d, g, h), supporting our initial findings that APOE is increased in DSAD compared to AD without DS. Moreover, we show that APOE abundance is significantly higher in DSAD than in YC (Calbiochem antibody only) (Fig. 3g). Whether APOE is increased in the brains of young individuals with DS, before the onset of AD, is still unclear. No significant changes between DS and YC were detected using either antibody (Fig. 3g, h). However, we show that APOE abundance is higher in DS than in LOAD (Sigma antibody only), with values comparable to the DSAD group (Fig. 3h). Overall, we are underpowered for our frontal cortex YC and DS cases in this study, due to the low number of samples to which we had access. To address this limitation, we measured APOE abundance in posterior cingulate cortex samples of YC and DS cases ( _n_ = 11 per group) (Supplementary Table 1). No significant difference in APOE abundance was identified between YC and DS cases using either antibody, but we find a significant effect of age at death, and a negative correlation between age at death and APOE abundance in these samples (Supplementary Fig. 7a–f). Whether an increase in APOE abundance is specific to DSAD cases or is only a region-specific phenotype in the frontal cortex requires further investigation. 

We also had the opportunity to measure APOE abundance in the frontal cortex from an individual who had partial trisomy without the _APP_ gene region [12]. As only one case of partial trisomy 21 was included, conclusions on APOE abundance in this individual cannot be made; however, APOE abundance in this sample was comparable to DS and DSAD (Supplementary Fig. 8). 

To understand the spatial pattern of APOE in each of the case types, immunohistochemistry was carried out for APOE. As previously reported [39], APOE staining resembles the pattern of amyloid-β plaque pathology in DSAD and EOAD cases, with minimal staining in HA cases (Supplementary Fig. 9). We also found that in DSAD cases, APOE also stains leptomeningeal and parenchymal vessel structures, which may reflect antibody binding to the amyloid found in the vessels due to CAA, which has a high occurrence in DSAD [25, 26, 36, 40], or staining of vascular cells. 

### **Differences in APOE abundance between DSAD and EOAD are not the result of technical outliers** 

For western blots carried out on the discovery and validation A cohorts of HA, DSAD, and EOAD samples, three cases had significantly lower total protein abundance than other cases. This resulted in three technical outliers (as measured by the ROUT method _Q_ = 1%) for these western blots, two in the DSAD group, and one in the HA group, with 

higher abundances than other samples. To understand the effect of these technical outliers on our overall results, we repeated the statistical analysis removing the three cases. When removed from univariate ANOVA analysis, we continued to see a significant effect of case type on APOE abundance (Calbiochem) [Univariate ANOVA, _F_ (2,40) = 5.005, _p_ = 0.011)] with DSAD being significantly higher than EOAD (post hoc correction with Bonferroni, _p_ = 0.010). A significant interaction of case type and sex was found ( _F_ (2,21) = 4.992, _p_ = 0.017), but no effect of age at death, _APOE_ genotype or PMI was found. We also continue to see a significant effect of case type on APOE abundance (Sigma) [Univariate ANOVA, _F_ (2, 43) = 15.386, _p_ < 0.001] with APOE being significantly higher in DSAD than EOAD (post hoc correction with Bonferroni, _p_ < 0.001), and APOE being significantly lower in EOAD than HA (post hoc correction with Bonferroni, _p_ = 0.011). A significant effect of PMI was identified ( _F_ (1,21) = 4.708, _p_ = 0.042). No effect of sex, age at death, or _APOE_ genotype were identified. Thus, differences in protein abundance between cases did not alter our finding that APOE abundance is elevated in DSAD compared to matched cases of EOAD. 

### **APOE abundance and** **_APOE_ genotype** 

_APOE_ genotype is known to influence AD risk, and our study contained a range of _APOE_ genotypes. Thus, we examined the effect of _APOE_ genotype on APOE abundance. No effect of _APOE_ genotype was identified by western blot using either APOE antibody across cohorts, or by mass spectrometry proteomics (Fig. 3j–n). However, our proteomic study was underpowered to make pairwise comparisons between all _APOE_ genotypes (Fig. 3n), as we only had one _APOE ε_ 2 _ε_ 3 case, ten _APOE ε_ 3 _ε_ 3 cases, and four _APOE ε_ 3 _ε_ 4 cases; thus, further investigation is necessary to interpret the effect of _APOE_ genotype on APOE abundance as detected by mass spectrometry. In our western blot study of validation cohort B, we did not have _APOE_ genotype data on YC or DS cases, and so, only DSAD and LOAD cases were included in the analysis. In these groups, only one _APOE ε_ 2 _ε_ 2, one _APOE ε_ 2 _ε_ 3, and two _APOE ε_ 2 _ε_ 4 cases were included, and so, we were underpowered to assess the effects of these genotypes on APOE abundance (Fig. 3l, m). However, the data we have indicate that the observed increase in APOE abundance in DSAD may not relate to _APOE_ genotype. 

### **APOE abundance correlates with the abundance of APP, APP‑CTFs, and amyloid‑β, in the frontal cortex of DSAD and EOAD cases** 

We hypothesised that the increased abundance of APOE in the frontal cortex of individuals with DSAD was due to having an additional copy of a gene or genes on Hsa21. To 

49 Page 24 of 33 

Acta Neuropathologica          (2025) 149:49 

**<mark>Table 7</mark>** <mark>Correlation of the abundance of chromosome 21 encoded proteins and APOE in cases of HA, DSAD, and EOAD frontal cortex</mark> 

|**Hsa21**|**All C**|**ases**|**Euploid**|**Cases only**|p|Colour|
|---|---|---|---|---|---|---|
|<br>**Protein**|**p**|**R**|**p**|**R**|<0.0001<br><0.001||
|APP|0.0011|0.7556|0.0169|0.8442|<0.01||
|PDXK|0.0001|0.8261|0.8431|-0.09284|<0.05||
|S100B|0.0042|0.6922|0.0362|0.7859|<.1||
|CSTB|0.0058|0.6743|0.5109|0.3016|> .1||
|SYNJ1|0.0097|0.6432|0.2054|-0.5454|||
|PFKL|0.0916|0.451|0.025|-0.8166|||
|CBR1|0.0753|0.4725|0.1854|0.5659|||



Correlation analysis (Pearson’s R and _p_ value) within the proteomic dataset between the abundance of APOE and all significantly altered Hsa21encoded proteins in all cases (left) and only euploid (HA and EOAD) cases (right). APOE significantly positively correlates with APP and S100B, in both correlations. Red colour indicates a significant change and blue indicates no significant change; intensity of colour indicates a lower p value. Discovery cohort, _n_ = 4 HA, _n_ = 8 DSAD, _n_ = 3 EOAD 

identify which Hsa21-encoded proteins might contribute to this, we undertook correlation analysis of APOE and Hsa21encoded proteins within our proteomic dataset. When all cases were included, APOE abundance significantly correlates with the abundances of APP, PDXK, S100B, CSTB, and SYNJ1 (Table 7). To determine if the DSAD cases were driving the correlations we observed between these Hsa21 candidates and APOE abundance, we analysed only EOAD and HA cases (euploid cases), excluding the DSAD cases. In this sub-analysis, only the correlation between APOE and APP (Slope = 2.984, Pearson’s _R_ = 0.8442, _F_ (1,5) = 12.41, _p_ = 0.0169), and APOE and S100B (Slope = 8.939, Pearson’s _R_ = 0.7859, _F_ (1,5) = 8.077, _p_ = 0.0362) replicated (Table 7). Thus, we took these two proteins forward as lead Hsa21 candidates to investigate their role in increased APOE in DSAD compared with EOAD. 

We hypothesised that raised APOE in individuals with DSAD is the result of raised abundance of APP or/and S100B. We tested this by western blot and correlation analysis of APP and S100B with APOE abundance in our discovery cohort and validation cohort A samples. Consistent with our proteomic analysis and a previous report [58], we found that APP abundance was increased in the DSAD frontal cortex (Fig. 4d, e). In contrast, we did not find a significant increase in S100B abundance in the frontal cortex of DSAD cases (Fig. 4a, b). Consistent with our proteomic data correlation analysis (Table 7), we found a significant positive correlation between APOE abundance and full-length APP. We also found that _APP_ had increased expression in the same cell types as _APOE_ in our snRNAseq transcriptomic study (Fig. 3m, n). However, in contrast to our proteomic 

data, by western blot, we found a significant negative correlation between APOE and S100B abundance (Fig. 4c, h). 

Full-length APP is processed into several fragments within the brain, including C-terminal fragments α (APPCTF-α) and β (APP-CTF-β), amyloid-β40 and amyloid-β42 which accumulate in plaques in AD and DSAD. Therefore, we determined whether there was a relationship between these APP cleavage products and APOE abundance in our case series. For this analysis, we excluded the three technical outliers, for which samples had low total protein abundance. We first quantified the abundance of APP-CTF-α and APPCTF-β by western blot and observed that both fragments had increased abundance in the frontal cortex of individuals who had DSAD, compared to both matched cases of EOAD (Fig. 4d, f, g). APP-CTF-α was also found to be elevated in DSAD compared with HA (Fig. 4f). This is likely the result of the additional copy of _APP_ in individuals with DS and is consistent with a previous report [58]. We found that the abundance of full-length APP, APP-CTF-α, and APPCTF-β, positively correlated with the abundance of APOE in the frontal cortex in cases of DSAD and EOAD (Fig. 4h–j). We also found these positive correlations with APOE (Sigma) by western blot (Supplementary Table 4). In validation cohort B, consisting of cases of DSAD and LOAD, we did not replicate the correlation between full-length APP and APOE abundance in the frontal cortex (Fig. 4k). However, a positive correlation between full-length APP and APOE abundance in the young posterior cingulate cortex samples of YC and DS cases was observed (Supplementary Fig. 7 g). 

Previous studies have shown that APOE is sequestered in amyloid-β plaques within the brain, including in individuals with DSAD [3, 13], similar to what we have observed 

Page 25 of 33 49 

Acta Neuropathologica          (2025) 149:49 

(Supplementary Fig. 9). Thus, we determined if the abundance of APOE correlated with the abundance of aggregated amyloid-β in our case series. To quantify the abundance of aggregated amyloid-β in our samples, we biochemically fractionated total protein into soluble, membrane-associated and plaque-associated/aggregated protein fractions. Consistent with the diagnosis of AD in the EOAD and DSAD cases, we found that the abundance of amyloid-β42 was raised in all three fractions in these case types compared with HA controls (Fig. 4l, n, p). Moreover, we found that in the soluble and membrane-associated fractions, the abundance of amyloid-β42 was higher in DSAD than in EOAD cases (Fig. 4l, n). We also found that the abundance of amyloid-β40 was increased in soluble and membrane-associated fractions isolated from cases of DSAD compared with both HA controls and cases of EOAD (Fig. 4m, o), likely caused by the increased production of this fragment due to trisomy 21. We found the insoluble aggregated amyloid-β40 was elevated in DSAD compared to EOAD but did not differ significantly between DSAD and HA cases, due to few HA cases having above threshold values for insoluble amyloid-β, and thus not being included in our statistical analysis, because they were below the limit of detection (Fig. 4q). We found that amyloid-β40, in the soluble, membrane-associated, and aggregated fractions, significantly positively correlates with APOE abundance (Fig. 4s, u, w). However, no correlation between amyloid-β42 and APOE abundance was found in any fraction (Fig. 4r, t, v). These data indicate that APOE abundance is higher in DSAD than in EOAD and LOAD. Moreover, we find evidence that the abundance of APP and its processing products correlate with APOE abundance in our DSAD and EOAD case series. 

### **Increased APOE correlates with total tau abundance, but not phosphorylated tau** 

We hypothesised that increased APOE may contribute to the recently reported accelerated development of tau pathology in individuals with DSAD compared to AD in the general population [72]. To investigate this, we correlated the abundance of APOE with total and phosphorylated AT8 tau abundance in our case series. We did not find any significant changes in total tau or AT8 abundances in DSAD and EOAD compared to HA controls (Fig. 5a, b, d, e), perhaps due to the limited sensitivity of western blotting for this purpose. We found a positive correlation between APOE abundance and total tau (Fig. 5c). No relationship between APOE and pathological AT8 abundance was found in our case series (Fig. 5c, f), but note that all our cases were end-stage AD, so a possible role of elevated APOE earlier in the AD development cannot be ruled out. 

## **Discussion** 

Here, we present evidence that trisomy 21 results in changes to the proteome and transcriptome in the frontal cortex of people with DSAD compared to demographically matched cases of AD from the general population. Identified changes between DSAD and EOAD represent the effect of trisomy 21 on the AD-associated proteome and transcriptome. These changes include not only the upregulation of transcripts and proteins encoded on Hsa21, such as _APP/_ APP, but a wider dysregulation of the transcriptome and proteome beyond Hsa21, as exemplified by the increase in _APOE/_ APOE abundance in DSAD. Moreover, we demonstrated that APOE is also raised in DSAD compared to LOAD in an independent cohort of DSAD frontal cortex samples, indicating that this is a generalizable result. Together, our data indicate that differences in the abundance of a subset of proteins occur in DSAD compared with EOAD in the general population, but that common pathways are disrupted in both forms of disease. Understanding the underlying biological causes of these similarities and differences is important to develop effective and safe treatments for DSAD, which is a common cause of early onset dementia. 

The cause of increased APOE in DSAD is not clear; however, our snRNAseq data indicate that this change may result from the action of an additional copy of a gene(s) on Hsa21 in astrocytes, pericytes, and/or endothelial cells. Here, we also observed that the abundance of APOE correlates with the abundance of full-length APP, and its processing products APP-CTFs, and amyloid-β40 in cases of EOAD and DSAD. Consistent with previous reports [49, 51], we observe that _APP_ transcription is elevated in many cell types in the brains of people with DSAD, including cell types in which we find _APOE_ expression is also raised. A previous report has indicated that raised APOE leads to an increase in _APP_ transcript expression in preclinical models via an effect on the transcription factor AP1 [29]. Importantly here, we know that raised APP abundance in our DSAD cases is driven by the additional copy of _APP_ on Hsa21, as indicated by both human-genetics studies and preclinical modelling [12, 54, 58]. Therefore, the potential relationship between these two proteins in our study likely reflects the effect of increased gene dosage of _APP_ on APOE in DS rather than an effect of APOE on APP. 

We also found a correlation between all forms of amyloid-β40 (soluble, membrane-associated and plaqueassociated) and APOE abundance in EOAD and  DSAD. In a recent proteomic report comparing the plaque and non-plaque-associated proteome of DSAD, EOAD, and LOAD cases, an 8-fold enrichment of APOE was observed in DSAD, and a 5.9-fold enrichment of APOE in EOAD was observed [43]. Consistent with the known sequestration 

49 Page 26 of 33 Acta Neuropathologica          (2025) 149:49 



<!-- Start of picture text -->
a 222 232 2 b ce<br>koa 4 49 $$E9 6288 6 : 28 . R=-0.5074 @ua<br>90 rT Titi c =0.0005 @ psap<br>a 3 20 ee<br>70 bea : Xe @ EOAD<br>so Revert 53 a 15 °<br>Total a3 8 ee<br>30 Protein aso].ge : . B104 6 geewR<br>sf ° ee<br>151 —————itvd nn; S108 a2 0. .F 0.0-0500 05 .10 148 20<br>FS of<br>go 9999 9 ve APOE<br>Oe 8<br>Full-length<br>98 es Baastae ea eg sem ee ee FuFull-tengt 4 He 107 kee os +<br>g : © 5 —_<br>°0 8, : § 08 S04 :<br>7 BRO1 ed aeeeae £3 . 23 £3 .<br>50+ ai . ot £2 06: . S803, . ,<br>Revert gett. Bs Ba a 8°<br>Total ge SEow 2 2 E o2<br>30 PEM RRBE BEE EE Protein as S504] . 38° .<br>Beceeaeeceee ae, ge 2 :<br>Seeseeas secs 4 wh, 5 02 iss OOM<br>15 Boece - z<br>toe ae renee ter<br>- 0 0.0: 0.0:<br>4 .Smaemeraper CEP Fg go Fg x9 Foa<br>CTF-a $8 $8 $8<br>h i j k<br>47) R=0.4806 10 7)R=0.3695 } 05> p-0.3408 2.59 R=0,2073 @HA<br>3 p=0.0011 ° . 08 p=0.0148 ° A. =0.0253 . p=0.2549 DsAD<br>° °. . 20 . @ psaD<br>2 e° ¥ 06 2 03 ..e. 2415 °, @ LOAD<br>‘ e<br>ira o . . otee 0.2: ene Z 1.0: se .<br>vee Bee 024 6 Trae gee o4 Kiteoy $ 0.5 . ¢<br>o 0.0 0.0 0.0<br>00 05 10 15 20 00 05 10 15 20 00 08 10 18 20 0 1 2 3<br>APOE APOE APOE APOE<br>| a m n KK ° p * q<br>5 oe a a 20 coud soy ** ** 200009 xxx 150000<br>£ ° E 6 E15} — = oo = 100) * ¢ £<br>2, 2 Es : z Es . B 100000: .<br>d of J 40 . J 10 5 40: EF 100] - “3 3°<br>B24? 3 : 3 3 2 2 2<br>3 °, 3 3 3 - 2 3 50000: .<br>z 4 : é 20: A 0.5- t 2 20- E 5000- 2 2<br>< < eo < < < <<br>.<br>0 0 0.0- 0 0 0<br>FP ge FP ge FP oe FP ge FP ge FP ge<br>oS eS vs eS eo eS<br>r s t u Vv w<br>& *TR=0.1468 1007) =0.4312 $7 )R-0.2877 Ze pReoaoes S70 Ro. 148g gt R=0. 3668<br>4-|p=0.3599 F 0-49=0.0109 % — |p=0.0952 % 50-|p=0.0066 0.3555 0.0157<br>gaps g oP 5104” 2 gee Ziso0fP oe BP<br>é33 — 60: . °c e . . 2 60: 6= . «  &= e0000<br>¢ ta Z ¥ 10 Pa . S000 ° "+ §<br>32 a 2B 40: 3 « F “3 40: or,<br>En ae So : se ce 2 os 3 “es<br>00005 101520 °0005101520 3Foo~ 00051015s— 20°$Fo0005101520. E °0005 .10 15 20 =é 60.0 05510 15 20<br>APOE APOE APOE APOE APOE APOE<br><!-- End of picture text -->

Page 27 of 33 49 

Acta Neuropathologica          (2025) 149:49 

◂ **Fig. 4** The abundance of APOE correlates with full-length APP, APP C-terminal fragments, and amyloid-β40 in frontal cortex. **a** Representative western blot for S100B (Abcam, ab41548) and Revert 700 total protein stain (Licor bio, 926–11,016) in frontal cortex samples from the discovery cohort and validation cohort A. **b** Relative S100B abundance does not significantly differ between case types [Univariate ANOVA, _F_ (2,38) = 2.188, _p_ = 0.126]. **c** S100B abundance negatively correlates with APOE abundance [Slope =  − 0.8321, Pearson’s _R_ =  − 0.5074, _F_ (1,41) = 14.21, _p_ = 0.0005]. **d** Representative western blot for APP (Abcam, Y188) showing bands representing full-length APP (FL-APP), APP-C-terminal fragment-α (CTF-α), APP-C-terminal fragment-β (CTF-β), and Revert 700 total protein stain (Licor bio, 926–11,016) in frontal cortex samples from the discovery cohort and validation cohort A. **e** FL-APP abundance is significantly different between case types [Univariate ANOVA, _F_ (2,38) = 7.155, _p_ = 0.002], being elevated in DSAD compared to EOAD (post hoc correction with Bonferroni, _p_ < 0.0001), and tending to be elevated in DSAD compared to HA ( _p_ = 0.081). **f** CTF-α abundance differed between case types [Univariate ANOVA, _F_ (2,38) = 7.025, _p_ = 0.003] with elevated abundance in DSAD compared with EOAD (post hoc correction with Bonferroni, _p_ = 0.001) and DSAD compared with HA ( _p_ = 0.038). **g** CTF-β abundance differed between case types [Univariate ANOVA, _F_ (2,38) = 5.493, _p_ = 0.008] with elevated expression in DSAD compared with EOAD (post hoc correction with Bonferroni, _p_ = 0.003) and tending to be elevated in DSAD compared to HA ( _p_ = 0.087). **h** Correlation of FL-APP with APOE (Calbiochem) western blot abundance showed a significant positive correlation [Slope = 1.358, Pearson’s _R_ = 0.4806, _F_ (1,41) = 12.32, _p_ = 0.0011]. **i** Correlation of CTF-α with APOE (Calbiochem) western blot abundance showed a significant positive correlation [Slope = 0.2049, Pearson’s _R_ = 0.3695, _F_ (1,41) = 6.482, _p_ = 0.0148]. **j** Correlation of CTF-β with APOE (Calbiochem) western blot abundance showed a significant positive correlation [Slope = 0.1040, Pearson’s _R_ = 0.3408, _F_ (1,41) = 5.388, _p_ = 0.0253]. **k** Correlation of FL-APP with APOE (Calbiochem) abundance in validation cohort B did not show a significant relationship [Slope = 0.2387, Pearson’s _R_ = 0.2073, _F_ (1,30) = 1.347, _p_ = 0.2549], _n_ = 6 YC, _n_ = 6 DS, _n_ = 10 DSAD, _n_ = 10 LOAD. MSD amyloid-β multiplex assay was used to quantify the abundance of **l** – **q** amyloid-β42 and amyloid-β40 in (l, m) soluble (Tris-buffered saline), **n** , **o** membrane-associated 

of APOE within amyloid-β plaques [39], which we also observe in this study, the differences in amyloid-β plaques in DSAD that affect the sequestration of APOE may contribute to the differences in APOE abundance we observe. However, a previous report found no significant difference in the abundance of APOE in amyloid-β plaques in the hippocampus and surrounding entorhinal/temporal cortex, from cases of DSAD and EOAD [13]. 

We also found a negative correlation between APOE and S100B, as detected by western blot, in DSAD and EOAD frontal cortex. This suggests that elevated levels of APOE in DSAD are unlikely to be the direct result of the additional copy of _S100B_ encoded on Hsa21. S100B is principally expressed in a subset of astrocytes in the adult brain and is upregulated in AD and DSAD [21, 42, 57, 65], particularly in brain regions with high neuritic plaque load, such as the frontal cortex. S100B is a calcium-binding signalling protein 

(1% Triton-X100), and **p** , **q** insoluble aggregated (5 M guanidine hydrochloride) fractions of frontal cortex from cases of HA, DSAD, and EOAD (discovery cohort and validation cohort A). **l** Soluble amyloid-β42 abundance differed between case types [Univariate ANOVA, _F_ (2,38) = 41.312, _p_ < 0.0001], with significantly elevated levels in DSAD (post hoc correction with Bonferroni _p_ < 0.001) and EOAD ( _p_ < 0.001) than HA, and higher levels in DSAD than EOAD ( _p_ < 0.001). **n** Membrane-associated amyloid-β42 abundance differed between case types [Univariate ANOVA, _F_ (2,38) = 45.256, _p_ < 0.0001], with significantly elevated levels in DSAD (post hoc correction with Bonferroni, _p_ < 0.001) and EOAD ( _p_ < 0.001) than HA, and higher levels in DSAD than EOAD ( _p_ < 0.001). **p** Insoluble aggregated amyloid-β42 abundance differed between case types [Univariate ANOVA, _F_ (2,38) = 11.322, _p_ < 0.0001], with significantly elevated levels in DSAD (post hoc correction with Bonferroni, _p_ < 0.001) and EOAD ( _p_ = 0.016) than HA, and no difference between DSAD and EOAD ( _p_ = 0.281). **m** Soluble amyloid-β40 abundance differed between case types [Univariate ANOVA, _F_ (2,38) = 7.215, _p_ = 0.002], with significantly elevated levels in DSAD than HA (post hoc correction with Bonferroni, _p_ = 0.003), and EOAD ( _p_ = 0.004). **o** Membrane-associated amyloid-β40 abundance differed between case types [Univariate ANOVA, _F_ (2,38) = 5.960, _p_ = 0.006], with significantly elevated levels in DSAD than HA (post hoc correction with Bonferroni, _p_ = 0.006), and EOAD ( _p_ = 0.007). **q** Insoluble aggregated amyloid-β40 abundance differed between case types [Univariate ANOVA, _F_ (2,29) = 3.339, _p_ = 0.050], with significantly elevated levels in DSAD than EOAD (post hoc correction with Bonferroni, _p_ = 0.021). **r** , **t** , **v** No significant correlation was found between APOE (Calbiochem) abundance by western blot and amyloid-β42 in soluble or insoluble frontal cortex protein fractions. A significant positive correlation was identified between APOE (Calbiochem) abundance by western blot and amyloid-β40 in the **s** soluble [Slope = 20.83, Pearson’s _R_ = 0.3664, _F_ (1,41) = 6.359, _p_ = 0.0157], **u** membraneassociated [Slope = 19.09, Pearson’s _R_ = 0.4083, _F_ (1,41) = 8.205, _p_ = 0.0066] and **w** insoluble aggregated [Slope = 27,840, Pearson’s _R_ = 0.4312, _F_ (1,32) = 7.307, _p_ = 0.0109] frontal cortex fractions. **a** – **j** , **l** – **w** Discovery and validation cohort A; _n_ = 14 HA, _n_ = 18 DSAD, _n_ = 14 EOAD. **k** Validation cohort B; _n_ = 6 YC, _n_ = 6 DS, _n_ = 10 DSAD, _n_ = 10 LOAD. Data expressed as mean ± SEM, * _p_ < 0.05, ** _p_ < 0.01, *** _p_ < 0.001, **** _p_ < 0.0001 

that has an important role in neurodevelopment and brain damage response [27, 48]. Further work is needed to understand the mechanistic cause of increased APOE in DSAD brain, including identifying the Hsa21 causal gene(s) and the cell type(s) responsible for the elevated levels of the proteins. 

APOE is a lipid-transport protein that provides cholesterol and other lipids to neurons and glia to maintain cellular homeostasis in the brain [44]. In the context of AD, _APOE_ has been shown to be upregulated in response to pathology in microglia undergoing a damage-associated immune response [38]. However, in contrast to this literature, we see the downregulation of APOE in microglia in DSAD compared to EOAD. Instead, our transcriptomic data indicate that the identified increase in APOE in DSAD compared to AD may result from the elevated expression of _APOE_ in endothelial cells, pericytes, and subtypes of astrocytes in 

49 Page 28 of 33 

Acta Neuropathologica          (2025) 149:49 



<!-- Start of picture text -->
= 222222 2<br>kDa 34928 222385 $3<br>b c<br>62 Tau = 8 6<br>49 2 R= 0.3139<br>5 5 p=0.0404<br>£3 . 4<br>23 : 3<br>ae @a4 a e<br>90 sé . 2 e<br>70 1 = 2 . Fo e ¢ e<br>Revert & 2 : Cecet®<br>50 Total had . e.°<br>t Protein g if °<br>30 Fo 0 0 e<br>15 FL 9 00 05 10 15 20<br>" & APOE<br>d a aa00 a00aQ e f<br>kDa O& DWUoOTTouo$35 <<555 §<br>ed r ri .<br>62 sj en1 + & 250 607 2p == 0.030610.8455<br>1 hn . ee<br>0 ae : 2o<br>-~ ct 2o 40<br>. a2 150 ©<br>a2 2<br>90 ge <<br>70 a & § 100<br>Reet 2 20<br>50 evel e eo.<br>Total -_>» - aap<br>Protein ~ e e<br>30 0 0 2-*<br>45 we x A 00 #O5F 10 15 2.0<br>= wv ¢ APOE<br><!-- End of picture text -->

**Fig. 5** Total tau protein, but not AT8, correlates with APOE abundance. The abundance of **a** , **b** total tau (lane quantified), and **d** , **e** AT8 phosphorylated tau was quantified in frontal cortex by western blot and correlated **c** , **f** with the abundance of APOE to determine if there was a relationship between these proteins in the discovery cohort and validation cohort A. Representative western blot for **a** total Tau (Dako A0024), **d** phospho-tau AT8 (Thermo Fisher, MN1020) and Revert 700 total protein stain (Licor bio, 926–11,016) in frontal cortex samples from the discovery cohort and validation cohort A. **b** No 

significant effect of case type was found on tau total abundance (Univariate ANOVA, _F_ (2,38) = 0.867, _p_ = 0.428). **c** A correlation between APOE and total tau abundance was observed [Slope = 0.9412, Pearson’s _R_ = 0.3139, _F_ (1,41) = 4.480, _p_ = 0.0404]. **d** No significant effect of case type was found on AT8 abundance [Univariate ANOVA, _F_ (2,38) = 1.741, _p_ = 0.189]. **f** No correlation between APOE and AT8 abundance was observed [Slope = 1.165, Pearson’s _R_ = 0.03061, _F_ (1,41) = 0.03844, _p_ = 0.8455]. **b** , **c** , **e** , **f** _n_ = 14 HA, _n_ = 18 DSAD, _n_ = 14 EOAD. Data expressed as mean ± SEM 

the frontal cortex of people who had DSAD compared with individuals from the general population who had EOAD. These cell types make up the neurovascular unit and the blood–brain barrier. Blood–brain barrier breakdown has been demonstrated to occur in AD in the general population [63], but whether the blood–brain barrier is disrupted in DS or DSAD is currently unknown. People with DSAD have a significant burden of cerebral amyloid angiopathy (CAA), with more severe CAA found than in sporadic AD [25, 40]. How CAA affects the integrity of the blood–brain 

barrier is still not known. It is thought that CAA severity may be related to the incidence of amyloid-related imaging abnormalities in individuals treated with anti-amyloid-β immunotherapies, but more research is needed to understand the mechanisms through which this may occur [23]. Whether _APOE_ in this study is upregulated in cells of the neurovascular unit in response to vascular changes or injury, or via a cell endogenous mechanism due to trisomy 21, is unclear. Future research should investigate the role of APOE in neurovascular cell types in the context of DS. 

Page 29 of 33 49 

Acta Neuropathologica          (2025) 149:49 

In this study, we found no consistent evidence of a relationship between _APOE_ genotype and APOE abundance in the frontal cortex. However, our study size is small and a larger study of further cases with greater representation of _ε_ 2 and _ε_ 4 _APOE_ alleles is required to verify this finding. Notably, recent work has indicated that in DSAD, the effect of _APOEε_ 4 genotype on the age of onset of clinical features of disease and AD biomarkers is significant, but relatively modest compared with the effect of the genotype in LOAD, and may be limited to females [5, 20, 32]. Neuropathological evidence indicates that _APOEε4_ results in higher amyloid-β deposition in people with DSAD [31]. However, recent PET imaging studies found no evidence that _APOEε4_ influences amyloid-β load in individuals with DSAD [6]. 

Recent natural history studies comparing the development of AD in the general population and DSAD have highlighted evidence of accelerated AD progression in people who have DSAD. This includes a more rapid development of tau spread as measured by positron emission tomography and plasma phospho-tau217 [60, 68, 72], and enhanced rates of cortical thinning [37], after normalising for amyloid-β accumulation. These data indicate that differences in biology between DSAD and AD in the general population mediate disease progression. One study has highlighted that plasma GFAP (produced by astrocytes), raised in response to amyloid-β accumulation in the brain, may contribute to the more rapid development of tau pathology [7]. Here, we undertook exploratory correlation analysis to investigate if raised APOE abundance in DSAD was related to tau or phosphorylated tau abundance. Further research exploring the link between astrocytic APOE and disease progression in DSAD is warranted; given these data and recent preclinical work highlighting the importance of astrocytic APOE in disease development [55]. 

Overall, our observed changes to the proteome resultant from trisomy 21 may have implications for the development and treatment of AD in people with DS. The raised levels of APOE are consistent with a growing body of data indicating that the neuroimmune system differs in people with DS [15, 34, 46, 51, 53, 66, 67]. Our transcriptomic data indicate that differences in cell types of the neurovascular unit may contribute to altered biology in DSAD. As neuroimmune interactions are proposed to underlie the transition from pathology to disease in AD in the general population [10], understanding these differences is important to facilitate the safe and effective treatment of AD in individuals who have DS. 

### **Study limitations** 

Here, we compare end-stage AD from individuals who had or did not have trisomy 21 to investigate how the additional copy of the Hsa21 may impact disease. In these tissues, 

substantial changes will have occurred, including changes to the abundance of cell types particularly as a result of neuronal loss. This may confound the bulk analysis of protein abundance presented here. Moreover, changes that occur during the earliest phases of disease will not be observed in our study, and thus, the correlative relationships we observe here may not reflect all mechanisms important to disease development. Furthermore, here, we use a bulk-proteomic approach, including a mix of cell types, and neuropathological amyloid-β plaques and neurofibrillary tau tangles. The cellular and neuropathological differences between case types and individual samples may confound the results presented. 

In this study, we focused on matching between cases for demographic factors of Braak and Braak stage, age at death, sex, and _APOE_ genotype; thus, we compared DSAD with cases of EOAD with unknown genetic cause for the majority of our experiments. The underlying cause of disease development in these two case types likely differs. DSAD is the result of the overproduction of APP and resultant increased abundance of amyloid-β40 and amyloid-β42. Whereas our data indicate that the EOAD cases studied here have unchanged APP and amyloid-β40 abundance, but elevated amyloid-β42 abundance compared to HA controls. AD in these cases is likely driven by a change in APP processing, rather than overproduction of APP. This different aetiology of disease may impact on the results of this study, independently of the effect of trisomy 21. To address this limitation, we validated our principal finding of raised abundance in DSAD compared to EOAD in an independent cohort of DSAD cases compared with LOAD, in which disease is proposed to be principally the result of impaired clearance of amyloid-β. However, as LOAD cases were not included in our omics experiments or our initial validation studies, we were not able to make comparisons between EOAD and LOAD. Thus, further comparative studies including cases of all types of AD are required to understand how the findings in this report relate to differences between EOAD and LOAD in euploid individuals. 

The proteomic method used here identified 2855 proteins, including 23 encoded by Hsa21, representing only around 10–15% of the human proteome, and thus, because of this technical limitation, many differences in protein abundance are likely to not be observed within this dataset. Thus, in addition to the correlative relationship between APP and APOE we observe in our dataset, other genes on Hsa21 may also contribute to altered APOE abundance. Our snRNAseq transcriptomic study analysed the transcriptome of 89,649 nuclei from 16 cases, but nuclei recovery was less than 5000 for two of the four cases of EOAD, and two of the eight cases of DSAD in our dataset. In addition, we did not recover high numbers of nuclei for all cell types for all cases, which may bias the observed differentially expressed 

49 Page 30 of 33 

Acta Neuropathologica          (2025) 149:49 

genes. In our proteomic dataset, to minimise our risk of type II error, we use Bonferroni corrected pairwise comparisons for proteins observed to have a main effect of case type in our ANOVA, rather than the False Discovery Rate (FDR) q value. This approach elevates the risk of type I error in our proteomic study compared with a more conservative FDR analytical approach. Therefore, experimental validations of the changes in protein abundance reported, as we did here for our APOE finding, are warranted. 

In this study, we used two independent APOE antibodies to validate our finding of increased APOE abundance in DSAD. The binding sequence of the Calbiochem antibody is proprietary, and the Sigma antibody binds within the C-terminus of the APOE protein. In our western blots on validation cohort B, we see varying results between these antibodies, with the Calbiochem antibody showing no difference between DS and LOAD samples, but the Sigma antibody showing that DS cases have a significantly higher abundance of APOE than LOAD. Validation cohort B has a relatively small sample size in the YC and DS groups, which may contribute to this difference and further data are required to determine if APOE abundance differs between case types. 

Despite these limitations, we have robustly identified alterations to the important AD-associated protein APOE in the brains of individuals with DSAD compared to individuals from the general population with AD. Our datasets open new hypotheses whereby future work can understand the biological and clinical implications of altered APOE in DSAD. Moreover, these newly generated datasets will serve as a hypothesis-generating tool for other key questions in the field. 

## **Conclusion** 

In conclusion, using label-free mass spectrometry proteomics and snRNAseq transcriptomics, we have identified the dysregulation of Hsa21 and non-Hsa21 genes and proteins in the brain of people with DSAD compared to age-matched individuals with AD or healthy ageing. Our study design allowed us to identify unique trisomy 21-driven changes, including the upregulation of APOE in the brains of people with DSAD compared with euploid individuals with EOAD or LOAD. Our data indicate that increased APOE may be driven by cells of the neurovascular unit: astrocytes, endothelial cells, and pericytes. Moreover, we observe a correlation between _APP_ gene products and APOE in DSAD and EOAD. The consequences of elevated APOE in DSAD remain unclear, but this will be critical to understanding DSAD disease mechanisms. Our data provide new insight into DSAD biology and expose some differences from AD in the general population. It will be important to consider the 

similarities and differences that occur in DSAD compared with AD in the general population when considering therapeutic interventions for AD-dementia in people with DS. 

**Supplementary Information** The online version contains supplementary material available at https:// doi. org/ 10. 1007/ s00401- 025- 02889-0. 

**Acknowledgements** The authors would like to thank the Newcastle Tissue and Brain Resource (NBTR), their donors, and donor’s families for providing brain tissue for this study. We would like to thank the South West Dementia Brain Bank (SWDBB), their donors and donor’s families for donating brain tissue for this study. Tissue for this study was provided with support from the BDR programme, jointly funded by Alzheimer's Research UK and Alzheimer's Society, and BRACE. The authors would like to thank Carlo Sala Frigerio (University College London) for his contribution to the study design and technical assistance with the single-nuclei RNA-sequencing experiment. The authors would like to thank Tara Spires-Jones (University of Edinburgh) and Selina Wray (University College London) for their invaluable technical advice for our validation studies. The authors would like to thank Amanda Heslegrave (University College London) for the use of equipment for this study. The authors acknowledge generous funding provided by The Charlotte and Yule Bogue Research Fellowships in Honour of Sir Charles Lovatt Evans and A.J. Clark, through the University College London Friends and Alumni Association, Inc. (UCLFAA). This work is supported by the NIHR GOSH BRC. The views expressed are those of the author(s) and not necessarily those of the NHS, the NIHR or the Department of Health. The authors are grateful to the participants for their gift of brain donation. For the purpose of Open Access, the authors have applied a CC BY public copyright licence to any Author Accepted Manuscript version arising from this submission. 

**Author contributions** F.K.W applied for ethical permission for research. F.K.W., C.F., C.E.T., E.H., and K.M. conceptualised and designed the study. Material preparation and data collection were carried out by C.F., W.W.H., J.H., P.M., O.S.T., L.F.A., E.A., E. D., N.R., V.S., and C.E.T. Data analysis was carried out by C.F. and Y.B. The first draft of the manuscript was written by F.K.W and C.F., and all authors commented on versions of the manuscript. All authors read and approved the final manuscript. 

**Funding** F.K.W., is supported by the UK Dementia Research Institute (UKDRI-1014 and UKDRI-1211) through UK DRI Ltd, principally funded by the UK Medical Research Council. F.K.W is also supported by an Alzheimer’s Research UK Senior Research Fellowship (ARUKSRF2018A-001 and ARUK-SRFEXT2022-001). C.F. was funded by an Alzheimer’s Society Ph.D. studentship awarded to F.K.W (ASPhD-19a-007). This work was also supported by the Rosetrees Trust (MB2020\100003) awarded to F.K.W., an Alzheimer’s Research UK Network pump priming grant awarded to C.F., and a UCL Bouge Fellowship awarded to C.F. The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript. Tissue for this study was provided with support from the Brains for Dementia Research (BDR) programme, jointly funded by Alzheimer’s Society UK and Alzheimer’s Society. The SWDBB is further supported by BRACE (Bristol Research into Alzheimer’s and Care of the Elderly). E.H., E.D., and L.F.A. had funding support from NIH/ NIA U19AG068054 and P30AG066519. L.F.A. was also supported by the Alzheimer’s Association (23AARFD-1022715) and the Jerome Lejeune Foundation (JLF-5694682). 

**Availability of data and materials** The datasets generated during the current study are available from the corresponding author on reasonable request. The mass spectrometry proteomics data have been deposited to the ProteomeXchange Consortium via the PRIDE [49] partner 

Page 31 of 33 49 

Acta Neuropathologica          (2025) 149:49 

repository with the dataset identifier PXD058779 and https:// doi. org/ 10. 6019/ PXD05 8779. The data discussed in this publication have been deposited in NCBI’s Gene Expression Omnibus [13] and are accessible through GEO Series accession number GSE284141. 

### **Declarations** 

**Conflict of interest** The authors declare that they have no competing interests. F.K.W. has undertaken for fee consultancy for Alnylam Pharmaceuticals. 

**Ethical approval** Human tissue: The use of human tissues in this study was in accordance with the UK Human Tissue Act (2004). Samples for the discovery cohort and validation cohort A were supplied, anonymized by the Newcastle Brain and Tissue Resource (NBTR), Newcastle University, Newcastle, UK and the South West Dementia Brain Bank (SWDBB), Bristol University, UK, and had full research consent (REC 19/NE/0008) and (REC 18/SW/0029). This work was carried out under NBTR and SWDBB’s NHS REC Research Tissue Bank ethical approval. Validation cohort B, studied at UCI, were obtained through IRB approved protocols and consent. 

##### **Consent to publication** Not applicable. 

**Open Access** This article is licensed under a Creative Commons Attribution 4.0 International License, which permits use, sharing, adaptation, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons licence, and indicate if changes were made. The images or other third party material in this article are included in the article’s Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included in the article’s Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a copy of this licence, visit http://creativecommons.org/licenses/by/4.0/. 

## **References** 

1. Alić I, Goh PA, Murray A, Portelius E, Gkanatsiou E, Gough G et al (2021) Patient-specific Alzheimer-like pathology in trisomy 21 cerebral organoids reveals BACE2 as a gene dose-sensitive AD suppressor in human brain. Mol Psychiatry 26:5766–5788. https:// doi. org/ 10. 1038/ s41380- 020- 0806-5 

2. Altuna M, Giménez S, Fortea J (2021) Epilepsy in Down syndrome: a highly prevalent comorbidity. J Clin Med 10:2776. https:// doi. org/ 10. 3390/ jcm10 132776 

3. Arai Y, Mizuguchi M, Ikeda K, Takashima S (1995) Developmental changes of apolipoprotein E immunoreactivity in Down syndrome brains. Dev Brain Res 87:228–232. https:// doi. org/ 10. 1016/ 0165- 3806(95) 00066-M 

4. Argentieri MA, Xiao S, Bennett D, Winchester L, Nevado-Holgado AJ, Ghose U et al (2024) Proteomic aging clock predicts mortality and risk of common age-related diseases in diverse populations. Nat Med 30:2450–2460. https:// doi. org/ 10. 1038/ s41591- 024- 03164-7 

5. Bejanin A, Iulita MF, Vilaplana E, Carmona-Iragui M, Benejam B, Videla L et al (2021) Association of apolipoprotein E ɛ4 allele with clinical and multimodal biomarker changes of Alzheimer disease in adults with Down syndrome. JAMA Neurol 78:937–947. https:// doi. org/ 10. 1001/ jaman eurol. 2021. 1893 

6. Boerwinkle AH, Gordon BA, Wisch J, Flores S, Henson RL, Butt OH et al (2023) Comparison of amyloid burden in individuals with Down syndrome versus autosomal dominant Alzheimer’s disease: a cross-sectional study. Lancet Neurol 22:55–65. https:// doi. org/ 10. 1016/ S1474- 4422(22) 00408-2 

7. Boerwinkle AH, Wisch JK, Handen BL, Head E, Mapstone M, Raf **i** MS et al (2025) The mediating role of plasma glial fibrillary acidic protein in amyloid and tau pathology in Down’s syndrome. Alzheimers Dement 21:e14359. https:// doi. org/ 10. 1002/ alz. 14359 

8. Carlyle BC, Kitchen RR, Kanyo JE, Voss EZ, Pletikos M, Sousa AMM et al (2017) A multiregional proteomic survey of the postnatal human brain. Nat Neurosci 20:1787–1795. https:// doi. org/ 10. 1038/ s41593- 017- 0011-2 

9. Coats CJ, Heywood WE, Virasami A, Ashrafi N, Syrris P, Dos Remedios C et al (2018) Proteomic analysis of the myocardium in hypertrophic obstructive cardiomyopathy. Circ Genomic Precis Med 11:e001974. https:// doi. org/ 10. 1161/ CIRCG EN. 117. 001974 

10. De Strooper B, Karran E (2016) The cellular phase of Alzheimer’s disease. Cell 164:603–615. https:// doi. org/ 10. 1016/j. cell. 2015. 12. 056 

11. Deb S, Braganza J, Norton N, Williams H, Kehoe PG, Williams J et al (2000) APOE epsilon 4 influences the manifestation of Alzheimer’s disease in adults with Down’s syndrome. Br J Psychiatry J Ment Sci 176:468–472. https:// doi. org/ 10. 1192/ bjp. 176.5. 468 

12. Doran E, Keator D, Head E, Phelan MJ, Kim R, Totoiu M et al (2017) Down syndrome, partial trisomy 21, and absence of Alzheimer’s disease: the role of APP. J Alzheimers Dis 56:459–470. https:// doi. org/ 10. 3233/ JAD- 160836 

13. Drummond E, Kavanagh T, Pires G, Marta-Ariza M, Kanshin E, Nayak S et al (2022) The amyloid plaque proteome in early onset Alzheimer’s disease and Down syndrome. Acta Neuropathol Commun 10:53. https:// doi. org/ 10. 1186/ s40478- 022- 01356-1 

14. Edgar R, Domrachev M, Lash AE (2002) Gene expression omnibus: NCBI gene expression and hybridization array data repository. Nucleic Acids Res 30:207–210. https:// doi. org/ 10. 1093/ nar/ 30.1. 207 

15. Flores-Aguilar L, Iulita MF, Kovecses O, Torres MD, Levi SM, Zhang Y et al (2020) Evolution of neuroinflammation across the lifespan of individuals with Down syndrome. Brain J Neurol 143:3653–3671. https:// doi. org/ 10. 1093/ brain/ awaa3 26 

16. Fortea J, Pegueroles J, Alcolea D, Belbin O, Dols-Icardo O, Vaqué-Alcázar L et al (2024) APOE4 homozygosity represents a distinct genetic form of Alzheimer’s disease. Nat Med 30:1284– 1291. https:// doi. org/ 10. 1038/ s41591- 024- 02931-w **i** 

17. Fortea J, Zaman SH, Hartley S, Raf **i** MS, Head E, CarmonaIragui M (2021) Alzheimer’s disease associated with Down syndrome: a genetic form of dementia. Lancet Neurol 20:930–942. https:// doi. org/ 10. 1016/ S1474- 4422(21) 00245-3 

18. Germain P-L, Lun A, Garcia Meixide C, Macnair W, Robinson MD (2022) Doublet identification in single-cell sequencing data using scDblFinder. F1000Research. 10:979. https:// doi. org/ 10. 12688/ f1000 resea rch. 73600.2 

19. Goedhart J, Luijsterburg MS (2020) VolcaNoseR is a web app for creating, exploring, labeling and sharing volcano plots. Sci Rep 10:20560. https:// doi. org/ 10. 1038/ s41598- 020- 76603-3 

20. Gorijala P, Aslam MM, Dang L-HT, Xicota L, Fernandez MV, Sung YJ et al (2024) Alzheimer’s polygenic risk scores are associated with cognitive phenotypes in Down syndrome. Alzheimers Dement J Alzheimers Assoc 20:1038–1049. https:// doi. org/ 10. 1002/ alz. 13506 

21. Griffin WS, Stanley LC, Ling C, White L, MacLeod V, Perrot LJ et al (1989) Brain interleukin 1 and S-100 immunoreactivity are elevated in Down syndrome and Alzheimer disease. Proc Natl Acad Sci 86:7611–7615. https:// doi. org/ 10. 1073/ pnas. 86. 19. 7611 

49 Page 32 of 33 

Acta Neuropathologica          (2025) 149:49 

22. Hafemeister C, Satija R (2019) Normalization and variance stabilization of single-cell RNA-seq data using regularized negative binomial regression. Genome Biol 20:296. https:// doi. org/ 10. 1186/ s13059- 019- 1874-1 

23. Hampel H, Elhage A, Cho M, Apostolova LG, Nicoll JAR, Atri A (2023) Amyloid-related imaging abnormalities (ARIA): radiological, biological and clinical characteristics. Brain 146:4414–4424. https:// doi. org/ 10. 1093/ brain/ awad1 88 

24. Hao Y, Stuart T, Kowalski MH, Choudhary S, Hoffman P, Hartman A et al (2024) Dictionary learning for integrative, multimodal and scalable single-cell analysis. Nat Biotechnol 42:293–304. https:// doi. org/ 10. 1038/ s41587- 023- 01767-y 

25. Head E, Phelan MJ, Doran E, Kim RC, Poon WW, Schmitt FA et al (2017) Cerebrovascular pathology in Down syndrome and Alzheimer disease. Acta Neuropathol Commun 5:93. https:// doi. org/ 10. 1186/ s40478- 017- 0499-4 

26. Helman AM, Siever M, McCarty KL, Lott IT, Doran E, Abner EL et al (2019) Microbleeds and cerebral amyloid angiopathy in the brains of people with Down Syndrome with Alzheimer’s disease. J Alzheimers Dis 67:103–112. https:// doi. org/ 10. 3233/ JAD- 180589 

27. Hernández-Ortega K, Canul-Euan AA, Solis-Paredes JM, BorboaOlivares H, Reyes-Muñoz E, Estrada-Gutierrez G et al (2024) S100B actions on glial and neuronal cells in the developing brain: an overview. Front Neurosci. https:// doi. org/ 10. 3389/ fnins. 2024. 14255 25 

28. Hithersay R, Startin CM, Hamburg S, Mok KY, Hardy J, Fisher EMC et al (2019) Association of dementia with mortality among adults with down syndrome older than 35 years. JAMA Neurol 76:152–160. https:// doi. org/ 10. 1001/ jaman eurol. 2018. 3616 

29. Huang Y-WA, Zhou B, Wernig M, Südhof TC (2017) ApoE2, ApoE3, and ApoE4 differentially stimulate APP transcription and Aβ secretion. Cell 168:427-441.e21. https:// doi. org/ 10. 1016/j. cell. 2016. 12. 044 

30. Hulsen T, de Vlieg J, Alkema W (2008) BioVenn—a web application for the comparison and visualization of biological lists using area-proportional Venn diagrams. BMC Genomics 9:488. https:// doi. org/ 10. 1186/ 1471- 2164-9- 488 

31. Hyman BT, West HL, Rebeck GW, Buldyrev SV, Mantegna RN, Ukleja M et al (1995) Quantitative analysis of senile plaques in Alzheimer disease: observation of log-normal size distribution and molecular epidemiology of differences associated with apolipoprotein E genotype and trisomy 21 (Down syndrome). Proc Natl Acad Sci U S A 92:3586–3590. https:// doi. org/ 10. 1073/ pnas. 92.8. 3586 

32. Iulita MF, Bejanin A, Vilaplana E, Carmona-Iragui M, Benejam B, Videla L et al (2023) Association of biological sex with clinical outcomes and biomarkers of Alzheimer’s disease in adults with Down syndrome. Brain Commun 5:fcad074. https:// doi. org/ 10. 1093/ brain comms/ fcad0 74 

33. Iulita MF, Garzón Chavez D, Klitgaard Christensen M, Valle Tamayo N, Plana-Ripoll O, Rasmussen SA et al (2022) Association of Alzheimer disease with life expectancy in people with Down syndrome. JAMA Netw Open 5:e2212910. https:// doi. org/ 10. 1001/ jaman etwor kopen. 2022. 12910 

34. Iulita MF, Ower A, Barone C, Pentz R, Gubert P, Romano C et al (2016) An inflammatory and trophic disconnect biomarker profile revealed in Down syndrome plasma: relation to cognitive decline and longitudinal evaluation. Alzheimers Dement 12:1132–1148. https:// doi. org/ 10. 1016/j. jalz. 2016. 05. 001 

35. Karlsson M, Zhang C, Méar L, Zhong W, Digre A, Katona B et al (2021) A single–cell type transcriptomics map of human tissues. Sci Adv 7:eabh2169. https:// doi. org/ 10. 1126/ sciadv. abh21 69 

36. Kasri A, Camporesi E, Gkanatsiou E, Boluda S, Brinkmalm G, Stimmer L et al (2024) Amyloid-β peptide signature associated with cerebral amyloid angiopathy in familial Alzheimer’s disease 

with APPdup and Down syndrome. Acta Neuropathol (Berl) 148:8. https:// doi. org/ 10. 1007/ s00401- 024- 02756-4 

37. Kennedy JT, Wisch JK, Dincer A, Roman J, Gordon BA, Handen B et al (2025) Decoding brain structure to stage Alzheimer’s disease pathology in Down syndrome. Alzheimers Dement. https:// doi. org/ 10. 1002/ alz. 14519 

38. Keren-Shaul H, Spinrad A, Weiner A, Matcovitch-Natan O, DvirSzternfeld R, Ulland TK et al (2017) A unique microglia type associated with restricting development of Alzheimer’s disease. Cell 169:1276-1290.e17. https:// doi. org/ 10. 1016/j. cell. 2017. 05. 018 

39. Lemere CA, Blusztajn JK, Yamaguchi H, Wisniewski T, Saido TC, Selkoe DJ (1996) Sequence of deposition of heterogeneous amyloid β-peptides and APO E in Down syndrome: implications for initial events in amyloid plaque formation. Neurobiol Dis 3:16–32. https:// doi. org/ 10. 1006/ nbdi. 1996. 0003 

40. Mann DMA, Davidson YS, Robinson AC, Allen N, Hashimoto T, Richardson A et al (2018) Patterns and severity of vascular amyloid in Alzheimer’s disease associated with duplications and missense mutations in APP gene, Down syndrome and sporadic Alzheimer’s disease. Acta Neuropathol (Berl) 136:569–587. https:// doi. org/ 10. 1007/ s00401- 018- 1866-3 

41. Margallo-Lana ML, Moore PB, Kay DWK, Perry RH, Reid BE, Berney TP et al (2007) Fifteen-year follow-up of 92 hospitalized adults with Down’s syndrome: incidence of cognitive decline, its relationship to age and neuropathology. J Intellect Disabil Res 51:463–477. https:// doi. org/ 10. 1111/j. 1365- 2788. 2006. 00902.x 

42. Marshak DR, Pesce SA, Stanley LC, Griffin WST (1992) Increased S100β neurotrophic activity in Alzheimer’s disease temporal lobe. Neurobiol Aging 13:1–7. https:// doi. org/ 10. 1016/ 0197- 4580(92) 90002-F 

43. Martá-Ariza M, Leitner DF, Kanshin E, Suazo J, Giusti Pedrosa A, Thierry M et al (2025) Comparison of the amyloid plaque proteome in Down syndrome, early onset Alzheimer’s disease, and late-onset Alzheimer’s disease. Acta Neuropathol (Berl) 149:9. https:// doi. org/ 10. 1007/ s00401- 025- 02844-z 

44. Martens YA, Zhao N, Liu C-C, Kanekiyo T, Yang AJ, Goate AM et al (2022) ApoE cascade hypothesis in the pathogenesis of Alzheimer’s disease and related dementias. Neuron 110:1304–1317. https:// doi. org/ 10. 1016/j. neuron. 2022. 03. 004 

45. Martin SB, Dowling ALS, Lianekhammy J, Lott IT, Doran E, Murphy MP et al (2014) Synaptophysin and synaptojanin-1 in down syndrome are differentially affected by Alzheimer’s disease. J Alzheimers Dis 42:767–775. https:// doi. org/ 10. 3233/ JAD- 140795 

46. Martini AC, Helman AM, McCarty KL, Lott IT, Doran E, Schmitt FA et al (2020) Distribution of microglial phenotypes as a function of age and Alzheimer’s disease neuropathology in the brains of people with Down syndrome. Alzheimers Dement Diagn Assess Dis Monit 12:e12113. https:// doi. org/ 10. 1002/ dad2. 12113 

47. McCarron M, McCallion P, Reilly E, Dunne P, Carroll R, Mulryan N (2017) A prospective 20-year longitudinal follow-up of dementia in persons with Down syndrome. J Intellect Disabil Res 61:843–852. https:// doi. org/ 10. 1111/ jir. 12390 

48. Michetti F, D’Ambrosi N, Toesca A, Puglisi MA, Serrano A, Marchese E et al (2019) The S100B story: from biomarker to active factor in neural injury. J Neurochem 148:168–187. https:// doi. org/ 10. 1111/ jnc. 14574 

49. Miyoshi E, Morabito S, Henningfield CM, Das S, Rahimzadeh N, Shabestari SK et al (2024) Spatial and single-nucleus transcriptomic analysis of genetic and sporadic forms of Alzheimer’s disease. Nat Genet. https:// doi. org/ 10. 1038/ s41588- 024- 01961-x 

50. Mumford P, Tosh J, Anderle S, Wikberg EG, Lau G, Noy S et al (2022) Genetic mapping of APP and amyloid-β biology modulation by trisomy 21. J Neurosci 42:6453–6468. https:// doi. org/ 10. 1523/ JNEUR OSCI. 0521- 22. 2022 

Page 33 of 33 49 

Acta Neuropathologica          (2025) 149:49 

51. Palmer CR, Liu CS, Romanow WJ, Lee M-H, Chun J (2021) Altered cell and RNA isoform diversity in aging Down syndrome brains. Proc Natl Acad Sci 118:e2114326118. https:// doi. org/ 10. 1073/ pnas. 21143 26118 

52. Perez-Riverol Y, Bandla C, Kundu DJ, Kamatchinathan S, Bai J, Hewapathirana S et al (2024) The PRIDE database at 20 years: 2025 update. Nucleic Acids Res gkae. https:// doi. org/ 10. 1093/ nar/ gkae1 011 

53. Pinto B, Morelli G, Rastogi M, Savardi A, Fumagalli A, Petretto A et al (2020) Rescuing over-activated microglia restores cognitive performance in Juvenile animals of the Dp(16) mouse model of Down syndrome. Neuron. https:// doi. org/ 10. 1016/j. neuron. 2020. 09. 010 

54. Prasher VP, Farrer MJ, Kessling AM, Fisher EMC, West RJ, Barber PC et al (1998) Molecular mapping of alzheimer-type dementia in Down’s syndrome. Ann Neurol 43:380–383. https:// doi. org/ 10. 1002/ ana. 41043 0316 

55. Preman P, Moechars D, Fertan E, Wolfs L, Serneels L, Shah D et al (2024) APOE from astrocytes restores Alzheimer’s Aβ-pathology and DAM-like responses in APOE deficient microglia. EMBO Mol Med 16:3113–3141. https:// doi. org/ 10. 1038/ s44321- 024- 00162-7 

56. Rastogi M, Bartolucci M, Nanni M, Aloisio M, Vozzi D, Petretto A et al (2024) Integrative multi-omic analysis reveals conserved cell-projection deficits in human Down syndrome brains. Neuron 112:2503-2523.e10. https:// doi. org/ 10. 1016/j. neuron. 2024. 05. 002 

57. Royston  et al (1999) Overexpression of S100β in Down’s syndrome: correlation with patient age and with β-amyloid deposition. Neuropathol Appl Neurobiol 25:387–393. https:// doi. org/ 10. 1046/j. 1365- 2990. 1999. 00196.x 

58. Sawa M, Overk C, Becker A, Derse D, Albay R, Weldy K et al (2022) Impact of increased APP gene dose in Down syndrome and the Dp16 mouse model. Alzheimers Dement 18:1203–1234. https:// doi. org/ 10. 1002/ alz. 12463 

59. Schwanhäusser B, Busse D, Li N, Dittmar G, Schuchhardt J, Wolf J et al (2011) Global quantification of mammalian gene expression control. Nature 473:337–342. https:// doi. org/ 10. 1038/ natur e10098 

60. Schworer EK, Zammit MD, Wang J, Handen BL, Betthauser T, Laymon CM et al (2024) Timeline to symptomatic Alzheimer’s disease in people with Down syndrome as assessed by amyloidPET and tau-PET: a longitudinal cohort study. Lancet Neurol 23:1214–1224. https:// doi. org/ 10. 1016/ S1474- 4422(24) 00426-5 

61. Shankar GM, Leissring MA, Adame A, Sun X, Spooner E, Masliah E et al (2009) Biochemical and immunohistochemical analysis of an Alzheimer’s disease mouse model reveals the presence of multiple cerebral Abeta assembly forms throughout life. Neurobiol Dis 36:293–302. https:// doi. org/ 10. 1016/j. nbd. 2009. 07. 021 

62. Shin J-H, Gulesserian T, Weitzdoerfer R, Fountoulakis M, Lubec G (2004) Derangement of Hypothetical proteins in fetal Down’s syndrome brain. Neurochem Res 29:1307–1316. https:// doi. org/ 10. 1023/B: NERE. 00000 23617. 49590. 19 

disorders. Nat Rev Neurol 14:133–150. https:// doi. org/ 10. 1038/ nrneu rol. 2017. 188 

64. Thirumalai S, Livesey FJ, Patani R, Hung C (2025) APP antisense oligonucleotides are effective in rescuing mitochondrial phenotypes in human iPSC-derived trisomy 21 astrocytes. Alzheimers Dement 21:e14560. https:// doi. org/ 10. 1002/ alz. 14560 

65. Van Eldik LJ, Griffin WS (1994) S100 beta expression in Alzheimer’s disease: relation to neuropathology in brain regions. Biochim Biophys Acta 1223:398–403. https:// doi. org/ 10. 1016/ 0167- 4889(94) 90101-5 

66. Waugh KA, Minter R, Baxter J, Chi C, Galbraith MD, Tuttle KD et al (2023) Triplication of the interferon receptor locus contributes to hallmarks of Down syndrome in a mouse model. Nat Genet 55:1034–1047. https:// doi. org/ 10. 1038/ s41588- 023- 01399-7 

67. Wilcock DM, Hurban J, Helman AM, Sudduth TL, McCarty KL, Beckett TL et al (2015) Down syndrome individuals with Alzheimer’s disease have a distinct neuroinflammatory phenotype compared to sporadic Alzheimer’s disease. Neurobiol Aging 36:2468–2474. https:// doi. org/ 10. 1016/j. neuro biola ging. 2015. 05. 016 

68. Wisch JK, McKay NS, Boerwinkle AH, Kennedy J, Flores S, Handen BL et al (2024) Comparison of tau spread in people with Down syndrome versus autosomal-dominant Alzheimer’s disease: a cross-sectional study. Lancet Neurol 23:500–510. https:// doi. org/ 10. 1016/ S1474- 4422(24) 00084-X 

69. Wiseman FK, Al-Janabi T, Hardy J, Karmiloff-Smith A, Nizetic D, Tybulewicz VLJ et al (2015) A genetic cause of Alzheimer disease: mechanistic insights from Down syndrome. Nat Rev Neurosci 16:564–574. https:// doi. org/ 10. 1038/ nrn39 83 

70. Wiseman FK, Pulford LJ, Barkus C, Liao F, Portelius E, Webb R et al (2018) Trisomy of human chromosome 21 enhances amyloid-β deposition independently of an extra copy of APP. Brain 141:2457–2474. https:// doi. org/ 10. 1093/ brain/ awy159 

71. Wu Y, Mumford P, Noy S, Cleverley K, Mrzyglod A, Luo D et al (2023) Cathepsin B abundance, activity and microglial localisation in Alzheimer’s disease-Down syndrome and early onset Alzheimer’s disease; the role of elevated cystatin B. Acta Neuropathol Commun 11:132. https:// doi. org/ 10. 1186/ s40478- 023- 01632-8 

72. Zammit MD, Betthauser TJ, McVea AK, Laymon CM, Tudorascu DL, Johnson SC et al (2024) Characterizing the emergence of amyloid and tau burden in Down syndrome. Alzheimers Dement 20:388–398. https:// doi. org/ 10. 1002/ alz. 13444 

73. (2019) Chromium Single Cell V(D)J Reagent Kits with Feature Barcoding technology for Cell Surface Protein. Document Number CG000186 Rev A. https:// assets. ctfas sets. net/ an68i m79xi ti/ qK5OD 1Pkuk yaGak aui8yC/ 665db 7617e c8de1 3b40f 8c84b 25e93 66/ CG000 186_ Chrom iumSi ngleC ellV_D_ J_ Reage ntKit_ Featu reBar codin gtech nology_ RevA. pdf 

**Publisher's Note** Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations. 

63. Sweeney MD, Sagare AP, Zlokovic BV (2018) Blood–brain barrier breakdown in Alzheimer disease and other neurodegenerative 


