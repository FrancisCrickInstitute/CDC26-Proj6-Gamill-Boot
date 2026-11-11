<!-- source: 2026.03.09.710691v1.full.pdf; backend: pymupdf4llm; pages: all -->
# 2026.03.09.710691v1.full

bioRxiv preprint doi: https://doi.org/10.64898/2026.03.09.710691; this version posted March 12, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

1 

13 

14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 

33 34 

- 1 **Single Cell Transcriptomics of Refractory Epilepsy patients in** 2 **Colombia.** 

- 3 Jorge Diaz-Riaño<sup>1,3</sup> , Juan Pablo Carvajal-Dossman<sup>1</sup> , Laura Guio<sup>2</sup> , Daniel Mahecha<sup>1,3</sup> , Paula 4 Siaucho<sup>3</sup> , Jennifer Guzman-Porras<sup>2</sup> , Melissa Robles<sup>1</sup> , Lina Bejarano<sup>1</sup> , Paula Guzmán5 Sastoque<sup>4</sup> , Danilo Garcia-Orjuela<sup>3</sup> , Andres Naranjo<sup>2</sup> , Oscar Zorro<sup>2</sup> , Silvia Maradei<sup>3</sup> , Jorge 6 Duitama<sup>1,*</sup> 

- 7 1 Systems and Computing Engineering Department, Universidad de los Andes, Bogotá, 8 Colombia 

- 9 2 HOMI, Fundación Hospital Pediátrico La Misericordia, Bogotá, Colombia 

- 10 

- 11 

- 12 

- 3 Biotecnología y Genética SAS, Biotecgen, Bogotá, Colombia 

- 4 Department of Biomedical Engineering, Universidad de los Andes, Bogotá, Colombia 

- Corresponding author: ja.duitama@uniandes.edu.co 

# **ABSTRACT** 

16 Maintaining electrical signaling homeostasis in the human neocortex relies on cell-type specific 17 gene expression programs. However, when these programs are disrupted, the resulting 18 imbalances can contribute to the pathogenesis of neurological disorders like epilepsy. Genetic 19 factors are particularly implicated in a specific subtype of epilepsy known as refractory epilepsy 20 or drug-resistant epilepsy (RE/DRE). This study shows the main results of the analysis of single 21 cell transcriptomics for five pediatric RE patients in Colombia. A total of six samples obtained 22 through surgical resection were analyzed by single-nuclei RNA sequencing (snRNA-seq). The 23 genome of one patient was sequenced using high fidelity long-read sequencing. Functional 24 enrichment of differentially expressed genes (DEGs) revealed glia-driven dysregulation of 25 synaptic signaling, impaired glial–neuronal communication, and altered expression of genes 26 related to neurotransmitter transport and calcium signaling. Activation of taste receptors in 27 neurons was associated with neuroinflammatory processes. Structural variants were detected in 28 genes associated with alterations of expression in specific cell types. This new data resource 29 increases the diversity of information needed to develop new strategies for diagnosis of 30 refractory epilepsy. 

- 31 

Key words: Refractory epilepsy, single-cell RNA-Seq, PacBio Hifi, structural variation. 

32 

# **INTRODUCTION** 

35 The human neocortex is a highly complex structure composed of tens to hundreds of distinct 36 cell types, characterized by specific gene expression signatures (Jorstad et al., 2023). Gene 37 expression regulates the production, differentiation, migration, and maturation of neuronal and 38 glial cells. Disruptions in these genetic circuits can contribute to the pathogenesis of 39 neurological disorders, including epilepsy, autism, Alzheimer’s disease, and Parkinson’s 40 disease, among others (Velmeshev et al., 2023). Epilepsy is marked by recurrent episodes of 41 brief yet intense bursts of electrical activity in the brain, known as seizures. These seizures can 

1 

bioRxiv preprint doi: https://doi.org/10.64898/2026.03.09.710691; this version posted March 12, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

2 

42 be focal (partial), affecting a specific brain region, or generalized, involving widespread neural 43 networks and leading to significant behavioral changes (Milligan, 2021). 

- 44 The International League Against Epilepsy (ILAE) defines epilepsy based on three diagnostic 45 criteria: i) two or more unprovoked seizures occurring more than 24 hours apart, ii) one 46 unprovoked seizure with a high risk of recurrence (greater than 60% according to additional 47 studies) over the next 10 years, or iii) a diagnosis of an epilepsy syndrome even if seizures have 48 not occurred yet (Fisher et al., 2014). Epilepsy is a prevalent condition affecting individuals of 49 various age groups, particularly common before the age of 1 year and after the age of 50 (Kwan 50 & Brodie, 2010). In Colombia, epilepsy affects 11.3 individuals per 1,000, with an incidence rate 51 of 81.7 per 100,000 person-years, leading to an estimated loss of 5.25 disability-adjusted life 52 years per thousand person-years (Orozco-Hernández et al., 2023). 

- 53 Most epilepsy cases can be controlled with antiepileptic drugs (AEDs). However, medication 54 alone is insufficient to prevent seizures in nearly a third of cases (Lerche, 2020). According to 55 the International League Against Epilepsy (ILAE), epilepsy is diagnosed as drug-resistant (DRE) 56 or refractory epilepsy (RE), when at least two appropriate AED regimens (as monotherapies or 57 in combination), fail to achieve sustained seizure freedom (Kwan et al., 2010). In literature, 58 ‘medically refractory’, or ‘pharmacoresistant epilepsy’ are used to describe the same condition. 59 Several factors are associated with the risk of progression to DRE in patients with newly 60 diagnosed epilepsy, including epilepsy onset in infancy, intellectual disability, symptomatic 61 epilepsy, and abnormal neurological examinations. For some patients with RE, surgical 62 resection, which involves seizure focus removal or brain activity-regulating device implantation 63 (Guery & Rheims, 2021) may be considered. However, depending on factors such as the type 64 and location of the intervention, among others, surgical treatment can be successful in 65 approximately 40% to 80% of cases (Hsieh et al., 2023). 

66 Although epilepsy can be caused by structural brain abnormalities and metabolic disorders, 67 nearly 30-40% of epilepsy cases are considered genetic (Rastin et al., 2023). In these genetic 68 epilepsies, there is a reproducible association between a genetic variant and the epilepsy 69 phenotype (Scheffer et al., 2017). For instance, in genetic generalized epilepsies, which account 70 for 15-20% of all epilepsies, a missense mutation in GABRG2, encoding the γ-aminobutyric acid 71 (GABA A) receptor γ2 subunit, has been associated with childhood absence epilepsy 72 (Hernandez et al., 2021). Additionally, a pathogenic missense variant in another GABA A 73 receptor gene, GABRA1, encoding the α1 subunit, has been identified in myoclonic epilepsy 74 (Perucca et al., 2020). For focal epilepsies, which represent 60% of all epilepsy cases, recent 75 research reported significant genetic factors, particularly involving ion-channel genes (Perucca, 76 2018). Some examples include the voltage-gated potassium genes KCNQ2 and KCNQ3, linked 77 to self-limited familial neonatal epilepsy; the voltage-gated sodium-channel α2 subunit gene 78 SCN2A, associated with self-limited familial neonatal-infantile epilepsy; and the LGI1 gene, 79 which encodes a neuronal secreted protein and is connected to autosomal dominant epilepsy 80 with auditory features, among others (Perucca et al., 2020). Furthermore, genes encoding the 81 subunits of the GATOR1 complex (DEPDC5, NPRL2, and NPRL3), which act as negative 82 regulators of the mTOR signaling pathway, have been identified as having a significant role in 83 this category of epilepsy (Baldassari et al., 2019; Balestrini et al., 2016). The association 

2 

bioRxiv preprint doi: https://doi.org/10.64898/2026.03.09.710691; this version posted March 12, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

3 

- 84 between genetic factors and proposed mechanisms of AEDs resistance has been described, 85 and mainly includes alterations to the structure and/or functionality of brain targets of AEDs 86 (such as voltage-dependent ion channels, neurotransmitter receptors, and transporters or 87 metabolic enzymes involved in the release, uptake, and metabolism of neurotransmitters) 88 (Löscher et al., 2020). For instance, splice-site or missense variants of the SCN1A gene can 89 produce a reduced response in sodium channels, which provokes the blocking of AEDs through 90 phenotypic effects like protein truncation, splice-site or missense variants. Another example is 91 the inadequate penetration of antiepileptic drugs (AEDs) due to increased expression of efflux 92 transporters, such as P-glycoprotein (Pgp), which was specifically observed in tissues obtained 93 from resection surgery in DRE patients (Tang et al., 2017). This overexpression could reduce 94 the bioavailability of AEDs even before these drugs arrive at the Blood Brain Barrier (BBB). 

- 95 Advances in epilepsy research have been made in the past decade, particularly in the molecular 96 genetics of the disease. The understanding of _de novo_ mutations and the expression of genes 97 (including regulators as miRNAs) has provided new insights about epileptogenesis. Through the 98 use of single-cell RNA sequencing (scRNA-Seq) technology, researchers have identified distinct 99 patterns of GABA_A receptor subunit expression changes in neuronal populations (such as 

- 100 pyramidal neurons and interneurons) and glial cells in samples from temporal lobe in animal 101 models (Jorstad et al., 2023; Lee et al., 2023). Furthermore, a pro-inflammatory 102 microenvironment within the epileptic lesions with an extensive activation of microglia and the 103 infiltration of other proinflammatory immune cells were described by Kumar and collaborators 104 (Kumar et al., 2022) applying CITE-Seq, a variation of scRNA-Seq. 

105 This study aims to explore the cellular and molecular landscape of refractory epilepsy in 106 Colombian patients. Single-cell gene expression profiling was performed for six samples taken 107 from five different patients of refractory epilepsy. Differentially expressed genes (DEGs) were 108 identified between these samples and appropriate controls for both neuronal and glial cells. One 109 of the patients was also subject to long read whole genome sequencing to identify structural 110 variants that could be related to DEGs or to genes previously related to epilepsy. This 111 experiment allowed us to assess the power of long read sequencing to improve genetic 112 diagnosis for epilepsy patients. 

113 114 115 116 

# **RESULTS** 

# **Cell type profiling of patients with refractory epilepsy** 

117 Single-nuclei RNA sequencing data was obtained from six brain samples (termed P010F, 118 P010P, P018, P020, P024, and P025) belonging to five different patients **(Supplementary** 119 **Table S1)** . Samples were extracted from frontal (including fronto temporal, and frontocentral), 120 parietal and temporal regions of cortex. The sequencing yielded between 267 million (P010F) 121 and 1.43 billion (P020) reads per sample. After filtering cells with extreme gene counts, the 122 number of cells ranged from 4,043 (P018) to 7,281 (P024).  The mean reads per cell spanned 123 from 50,093 (P010F) to 257,152 (P025), while median UMI counts per cell ranged from 6,534 

3 

bioRxiv preprint doi: https://doi.org/10.64898/2026.03.09.710691; this version posted March 12, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

4 

124 (P025) to 9,434 (P024). Median genes per cell varied between 2,508 (P025) and 3,295 (P024) 125 **(Supplementary Table S2).** 

- 126 The differences in sequencing depth reflect the fact that the samples were processed in two 127 independent sequencing batches. After processing the first batch (P010F and P010P), we 128 observed relatively low sequencing saturation (58.6% and 61.4%, respectively). These 129 saturation values indicated that additional sequencing depth could improve UMI capture. Based 130 on this assessment, the second batch of samples (P018, P020, P024, P025) was sequenced at 131 higher depth. This decision improved sequencing saturation, reaching 86.5%, 91.3%, 72.1%, 132 and 89.9% for the respective samples. Although the median number of genes was not affected 133 by this decision, the distribution around this median value improved, especially for the samples 134 P020, P024 and P025 **(Supplementary Figure S1)** . 

135 Each cell was classified based on a correlation analysis between the gene expression profiles 136 (nTPM) of the Human Protein Atlas (HPA) reference and raw UMI counts for 19,217 common 137 protein coding genes **(Supplementary dataset 1)** . Cell types could be assigned reliably for 138 29,053 cells (83.5%) following this approach **(Figure 1)** . The dataset was predominantly 139 composed of Oligodendrocytes (27.5% of the total cells), followed by Excitatory Neurons 140 (19.1%) and Microglial Cells (15.1%). The remaining cell types were Astrocytes (14.8%), 141 followed by Inhibitory Neurons (12.5%), and Oligodendrocyte Precursor Cells (OPCs, 9.8%). 142 The remaining 334 cells were removed because they were classified as other non-brain cell 143 types **_._** 

144 

145 146 147 148 



<!-- Start of picture text -->
A. B.<br>| ga ee<br><!-- End of picture text -->

**Figure 1. Cell type composition of refractory epilepsy dataset. A.** stacked barplots per sample with origin regions for samples depicted on the bars. **B.** t-SNE of classified cell types in refractory epilepsy dataset. 

149 A detailed analysis revealed differences in the composition of glial and neuronal cells across 150 samples. Oligodendrocytes comprised ~27.1% of the total cells per sample; the percentage of 151 these cells within samples had a large variability, ranging from 4.5% (P018) to 63.51% (P025) 152 accounting for a standard deviation of 22.3%. Astrocytes and microglial cells showed more 153 consistent proportions across samples (~15.5% and ~15.3%, respectively), though astrocyte 154 counts were notably lower in P024 and P025. Oligodendrocyte precursor cells (OPCs) were the 155 most consistent glial category, representing ~9.9% per sample, with a low standard deviation of 

4 

bioRxiv preprint doi: https://doi.org/10.64898/2026.03.09.710691; this version posted March 12, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

5 

156 2.5%. Neuronal composition varied across samples, both in the ratio of inhibitory to excitatory 157 neurons and in the overall neuron-to-glia ratio. Excitatory neurons accounted for ~19.1% of total 158 cells per sample (SD = 7.9%), while inhibitory neurons represented ~11.96% (SD = 5.5%). The 159 neuron-to-glia ratio ranged from 0.19 in P020 to 0.84 in P010F **(Figure 1)** . 

- 160 **Differential expression in neuronal cells** 

161 To assess the impact of RE on different neuronal types, snRNA-seq data for 101,982 neuronal 162 cells from healthy and affected donors analyzed in the study on Temporal Lobe Epilepsy (TLE) 163 by Pfisterer et al. (2020) were compared with the expression patterns of the cells sequenced in 164 this study. Cell type reassignment was cross-referenced with the original classification to 165 establish a consistent set of excitatory and inhibitory neurons. These neuronal datasets were 166 obtained from nine samples of healthy donors: Biopsy (C1), c_p1 (C2), c_p3 (C4), c_p4 (C5), 167 GTS217_2 (C6), GTS219 (C7), GTS233 (C8), CTR215 (C9), and CTR240 (C10), all of which 168 were designated as _controls_ . An additional set of eight samples derived from patients affected 169 by temporal lobe epilepsy (TLE), ep_p1 (E1), ep_p2 (E2), ep_p3 (E3), HB26 (E4), HB52 (E6), 170 HB53 (E7), HB56 (E8), and HB65 (E9), comprised 22,464 excitatory and 16,976 inhibitory 171 neurons and were used for cross-validation of cell-type assignments. These samples were 172 obtained from an external published dataset and were designated as a reference TLE group 173 (“Non-RE”). This label was used to distinguish them from the refractory epilepsy cohort 174 generated in this study, but it does not imply a specific clinical classification. 

175 Classification consistency (referring to the agreement between (i) the original cell-type labels 176 provided in the external reference datasets and (ii) the cell-type labels assigned by our 177 correlation-based annotation method) ranged from 89.4% (c_p4) to 97% (GTS233) in control 178 samples and from 92.8% (HB53) to 97% (ep_p3) in Non RE samples, supporting the reliability 179 of the reference-based cell type assignment method. The average composition of excitatory and 180 inhibitory neurons was approximately 60% and 40%, respectively, across control, Non RE, and 181 RE datasets **(Figure 2A)** . However, the control group exhibited the highest variance in the 182 excitatory/inhibitory ratio, with values of 2.4, 0.6, 2.1, and 4.8 for Biopsy, c_p3, CTR240, and 183 GTS233 samples, respectively. In the RE dataset, P018 and P024 showed the most distinct 184 ratios. The RE dataset consisting of 9,108 neurons (5,509 excitatory and 3,599 inhibitory) was 185 compared to 35,530 excitatory and 19,545 inhibitory reference neurons. 

186 Comparison of pseudobulk gene expression values between control and RE neurons revealed a 187 total list 1,304 differentially expressed genes (DEGs), 1,015 were upregulated, and 289 were 188 downregulated in RE neurons **(Supplementary dataset 2)** .  Excitatory neurons exhibited more 189 DEGs (970 upregulated, 271 downregulated) than inhibitory neurons (776 upregulated, 163 190 downregulated) **(Supplementary Figure S2)** . A total of 731 upregulated and 145 191 downregulated genes were shared between both neuronal types, indicating that inhibitory 192 neurons expressed fewer type-specific genes (45 upregulated, 18 downregulated) compared to 193 excitatory neurons (239 upregulated, 126 downregulated). 194 

5 

bioRxiv preprint doi: https://doi.org/10.64898/2026.03.09.710691; this version posted March 12, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

6 

195 



<!-- Start of picture text -->
100 Control Non RE RE — :<br>. a a<br>7<br>050 .. “ aad Se catt=. %<br>ent<br>=<br>0.00<br>BOeeRES oe gegEEEEE GEER E<br>B . Category 1 Category 2 Category 3 Category 4<br>oox r a 350% oresr ome “~<br>eae esarx sss0% s6oe%<br>n= 167 2969 n=974 n= 1440<br>pasy Peraca4 | oy —_ es _—-<br>es = = Md = og ><br>nasere4 EE 81D = ages =<br>|STRADAY ‘MGD- = PCOHGAS: =><br>bteed| a ae = CHEEANAS =<br>Baer RRR oomeguiaed J orguted fl Unmaed<br><!-- End of picture text -->

196 **Figure 2. Neuronal dataset and expression.** Cell-type composition across samples including TLE dataset. **A.** (left) 197 Neuron-type composition for Control, Non refractory epilepsy, and refractory epilepsy datasets (right). **B.** Comparison 198 of expression for epilepsy-associated genes in neurons. Pie charts depict the percentage of 199 Upregulated/Downregulated genes matching against epilepsy-associated genes list (see methods section). 200 

201 Functional enrichment analysis using the Gene Ontology (GO) database identified a total of 23 202 significantly (adjusted p-value of a Fisher exact test ≤ 0.05) enriched categories 

6 

bioRxiv preprint doi: https://doi.org/10.64898/2026.03.09.710691; this version posted March 12, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

7 

203 **(Supplementary dataset 3)** . Among these, 17 categories (comprehending 12 biological 204 processes and 5 molecular functions) were associated with upregulated genes, while 6 205 categories (4 biological processes and 2 molecular functions) were enriched among 206 downregulated genes. Overall, a greater number of enriched categories were observed in 207 excitatory neurons (13 for upregulated and 4 for downregulated genes list) compared to 208 inhibitory neurons (4 upregulated and 2 downregulated). 

209 GO enrichment based on upregulated genes predominantly highlighted terms for excitatory 210 neurons related to cell–cell adhesion, particularly homophilic cell adhesion mediated by plasma 211 membrane adhesion molecules, including members of the protocadherin ( _Pcdh_ ) family. 212 Ontologies associated with sensory perception (such as taste receptor _Tas_ genes) were also 213 enriched. The latter terms were also supported by enrichment of KEGG pathways. Among 214 downregulated genes, metabolic pathways such as cellular glucuronidation and the uronic acid 215 metabolic process were enriched in excitatory neurons (supported by KEGG enrichment), while 216 terms related to oxidoreductase activity were recovered in inhibitory neurons **(Supplementary** 217 **Figure S3).** 

218 The DEGs identified in this analysis were compared to a list of 2,944 epilepsy-associated genes 219 compiled by Zhang and colleagues (Zhang et al., 2024). This list categorizes genes into four 220 groups: (1) 167 genes potentially associated with epilepsy as a primary or core symptom, (2) 221 363 genes linked to developmental disorders that include epilepsy, (3) 974 genes associated 222 with other systemic abnormalities where epilepsy is a symptom, and (4) 1440 genes linked to 223 epileptic phenotypes not included in the OMIM database but potentially related to epilepsy 224 **(Supplementary dataset 4)** . A total of 123 DEGs overlapped with epilepsy-associated genes, 225 distributed across four categories: 11 (~9%) in category 1, 15 (~12%) in category 2, 40 (~33%) 226 in category 3, and 57 (~46%) in category 4 (see methods section- snRNA-seq and data 227 analysis). All genes shared between excitatory and inhibitory neurons displayed consistent 228 expression patterns. A total of 29 genes were cell type–specific, with 5 unique to excitatory 229 neurons and 24 to inhibitory neurons. No genes exhibited opposite (i.e., inverse) differential 230 expression profiles between the two neuronal types **(Figure 2B).** 

231 **Differential expression in glial cells** 

232 The newly sequenced SCRNA data was also compared with public data from five donors 233 (H18.30.001, H18.30.002, H19.30.001, H19.30.002, and H19.30.004) available at the Human 234 Cell Atlas under the Supercluster of Non-Neuronal Cells (SCNNC) collection. These samples 235 include a total of 108,638 cells. After quality filtering, cell type assignment was performed using 236 the approach described in the methods section, and only cells assigned to a cell type consistent 237 with that annotated in the public dataset were retained for analysis. 

238 Classification consistency ranged from 80% for H18.30.002 to 99% for H19.30.004. The final 239 SCNNC dataset consisted of 91,918 cells where oligodendrocytes accounted for approximately 240 49% (SD=14.2), while astrocytes comprised ~27% (SD=8.1). Oligodendrocyte precursor cells 241 (OPCs) and microglial cells were the least represented, making up ~13.8% (SD = 4.8) and 242 ~9.9% (SD = 4.9) of the dataset, respectively **(Figure 3)** . 

7 

bioRxiv preprint doi: https://doi.org/10.64898/2026.03.09.710691; this version posted March 12, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

8 

243 



<!-- Start of picture text -->
A. Control RE<br>100 °<br>ad<br>050 | r<br>3 ra<br>all<br>025 ad na<br>2.00 .<br>8s 8 eee 28 SB<br>B . Category 1 Category 2 Category 8 Category4<br>10.18%, 06% “y 22% y 2.16% rN<br>e022% 614% 500% seas<br>n=167 = 363 2974 n= 1440<br>1 z 3 4<br>cers: — scr — poe | —a _—<br>a a! soe ee -_—<br>_ —— ssc — i —<br>won} umes = ronay —= cantwae =—=<br>woman =i i = og =<br>5 ssuancce: ic wine =<br>GB sese2. -_ nang - ‘svN2. = sucesat -—<br>= Say<br>a =| a aa<br>‘canna’ | coma - MAF =— “areas =<br>= cave |_| ss | i =<br>vee =! rune2A. = Ca Ce —<br>= a oe<br>cf — ci —<br>. |<br>5 6 8 w 5 oS 5 OCS er)<br>Log2FoldChange<br>[Eh Merce P Mecotatcte lf otgodensiooteslJ orc [ covrveguiated  Usreguated fi) nmatines<br><!-- End of picture text -->

244 **Figure 3. Glial composition and crossing with epilepsy-associated genes list.** Cell-type composition across 245 samples including the super cluster of non neuronal cells (SCNNC). **A.** (left) Glial cell-type composition for Control, 246 and refractory epilepsy datasets. (right) t-SNE by glial cell-type. **B.** Comparison of expression for epilepsy-associated 247 genes in glial cells. Pie charts depict the percentage of Upregulated/Downregulated genes matching against epilepsy248 associated genes list. For visualization purposes, only the top 60 genes per category (ranked by absolute log2 fold 249 change) were included in panel 4 (right). 

8 

bioRxiv preprint doi: https://doi.org/10.64898/2026.03.09.710691; this version posted March 12, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

9 

- 250 A total of 1,160 genes were identified as differentially expressed (DEGs) across the cell types, 251 where 602 were upregulated and 558 were downregulated **(Supplementary Figure S4,** 252 **Supplementary dataset 2)** . Almost half of the DEGs (488) were shared across cell types (177 253 upregulated and 311 downregulated). The highest number of type-specific DEGs was found in 254 Astrocytes (64 upregulated and 169 downregulated), and oligodendrocytes (53 upregulated and 255 77 downregulated). In microglial and opc cell types the numbers were similar (28, 32 256 upregulated, and 40, 25 downregulated respectively). 

- 257 A total of 217 GO categories were enriched across all differentially expressed genes (DEGs) in 258 glial cells, 206 associated with downregulated genes and 11 with upregulated genes 259 **(Supplementary dataset 3)** . The majority of downregulated-enriched terms were found in 260 astrocytes, including 65 biological processes, 46 cellular components, and 39 molecular 261 functions. DEGs in oligodendrocytes enriched 14 biological processes, 19 cellular components, 262 and 2 molecular functions. In microglial cells, 3 biological processes and 12 cellular components 263 were enriched, while oligodendrocyte precursor cells (OPCs) accounted for 6 enriched cellular 264 components. Most of the enriched terms were related to transporters, transmembrane ion flux 265 (including potassium, calcium, and sodium), neurotransmitter transport, and modulation of 266 synaptic signaling (particularly at glutamatergic and GABAergic synapses) with astrocytes and 267 oligodendrocytes contributing to the majority of these functions **(Figure 4, Supplementary** 268 **Figure S5).** 



<!-- Start of picture text -->
et KONA ATPIAS Konan<br>Renae KCNABL siceca,<br>NRAAL ATPL2A~ opt 2 KCNB2<br>SYNGR3- used synz suci7Ar ONTSLC9A2 suc12KsKCNG42KeNQL<br>. HRH3 POCR stassium ion transport: KeNG2<br>‘SLC29A1 potsssium oe KCNJ9 —4<br>.__SNPH WW aes potassiuition transmembrane transport HENL<br>SLC6A7 “neurotransmitter transport KCNMBE wunps or<br>CPLX1_-=TeurotransmitterReesecretionase-NETOL ft CDKSR2 seew<br><CBAIAPA : e»<br>NSCrexoz GFAP EPOx9 Ena Z Se ‘aleiuilonae  regulated exocytosis.rh svr3 . oe.3<br>ver SYTE AMIGOL SUNB ao<br>‘2RenfQe - UNCI3A 2<br>CHRML GRINEz regulation of trans-synapticare~ signaling:SNCG RAB3A calllar response to calcium ion bisdaaselTRPM2 ase<br>YWHAH-GaBRRa—" modulation of chemical synaptic transmission EONL as<br>cacnc3<br>RASGRFL ne NEFL®‘oxTR-PCDHS~CAMKV——— \ ap) USKCPNEGPING DMTN’Suns<br>Para sucadg \— \_ ACHE synapse organization sezor—__ASIC2 <FOS<br>‘CRH INA* _» ~CBLN2 LRP HPCA<br>NEFH ‘GABRA- HAPLNA~ Gagroe-<br>GABRAL cBLNa<br>c1Ql2 (CNTNS -<br>GABRE2 (pry Sree NE<br>GAPS agcapsa = NGEF<br><!-- End of picture text -->

**Figure 4. Functional Enrichment Glial Cells.** Gene Ontology (GO) enriched terms with p.adjust ≤ 0.05 for downregulated genes in glial cells. The figure depicts the biological processes alongside related genes. 

269 

- 270 Regarding upregulated genes, the GO terms enriched in astrocytes included 2 cellular 

- 271 components and 4 molecular functions. Oligodendrocytes and OPCs exhibited 2 and 3 enriched 

- 272 molecular functions, respectively, while no enriched terms were identified for microglial cells. 

- 273 Among the enriched molecular functions were taste receptor activity, primarily involving _Tas_ 

9 

bioRxiv preprint doi: https://doi.org/10.64898/2026.03.09.710691; this version posted March 12, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

10 

274 family genes; channel regulator activity, associated with _Slc_ and _Kcn_ gene families, both 275 specifically enriched in OPCs; and the haptoglobin–hemoglobin complex, related to _Hb_ family 276 genes and enriched in astrocytes. **(Supplementary Figure S5).** Significant KEGG pathways 277 related to human diseases (malaria-related signaling) and neuroactive ligand-receptor 278 interaction were enriched in astrocytes and oligodendrocytes for downregulated genes. In 279 oligodendrocytes, significant enrichment was observed for the taste transduction pathway 280 showing a fold enrichment of 4.94 and involved several _Tas_ family genes, reinforcing previous 281 functional associations observed in these glial cells. MsigDB Molecular signatures (MSig) 282 analysis highlighted TNF-alpha signaling via NF-κB and the Hallmark hedgehog signaling 283 pathway in astrocytes. 

284 A total of 154 DEGs from glial cells overlapped with previously reported epilepsy-associated 285 genes. Of these, 18 genes (12%) matched category 1, 14 (9%) matched category 2, 42 (27%) 286 matched category 3, and 80 (52%) matched category 4. Astrocytes and oligodendrocytes 287 exhibited the highest number of matches, with 108 and 91 genes respectively, while OPCs and 288 microglial cells showed fewer matches (75 and 66 genes, respectively). Similarly, the highest 289 numbers of cell-type-specific genes (i.e., genes not expressed in other glial types) were found in 290 astrocytes (32) and oligodendrocytes (20), followed by OPCs (13) and microglia (8). No inverse 291 patterns of differential expression were found between cell types **(Figure 3B).** 

# 292 **Genomic background of a refractory epilepsy patient.** 

293 High fidelity long read whole genome sequencing was performed for one of the patients, aiming 294 to obtain genomic information that could be related to refractory epilepsy.  A read mapping 295 approach followed by variant calling processes was performed to identify and genotype genomic 296 variants relative to the reference genome. A total of 3,537,724 single nucleotide variants (SNVs) 297 were identified. From these, 57.14% were genotyped as heterozygous. Consistent with the 298 overall organization of the human genome and with conservation of exonic regions, more than 299 80% of the biallelic SNVs were present in intergenic and intronic regions. Only 24,800 SNVs 300 were identified in protein coding exons, which accounts for an average of about one SNV per 301 protein coding gene. 

302 Following a two-tiered prioritization strategy for variant analysis based on the ACMG (American 303 College of Medical Genetics and Genomics) variant classification guidelines (Richards et al., 304 2015), we identified a heterozygous missense variant in _SPEN_ (NM_015001.3:c.3740G>T, 305 p.Ser1247Ile, **Supplementary Figure S6A** ). This SNV is absent from gnomAD, meeting the 306 PM2 (Pathogenic Moderate 2: absent or extremely rare in population databases) criterion. 307 Based on these criteria, the variant is classified as a variant of uncertain significance (VUS). 308 Although it has not been associated with any disease to date, truncating variants in SPEN have 309 been linked to a neurodevelopmental disorder characterized by developmental delay, 310 intellectual disability, and other brain anomalies, including seizures in some individuals (Radio et 311 al., 2021). Additionally, a heterozygous likely-pathogenic variant in _ACADS_ 312 (NM_000017.4:c.137G>A, p.Arg46Gln, **Supplementary Figure S6B** ) was detected in a carrier 313 state. This SNV results in an arginine-to-histidine substitution at codon 46 of the ACADS gene, 314 which encodes the short-chain acyl-CoA dehydrogenase (SCAD) enzyme. This enzyme is 315 crucial for mitochondrial fatty acid β-oxidation. The variant is rare in gnomAD, meeting the PM2 

10 

bioRxiv preprint doi: https://doi.org/10.64898/2026.03.09.710691; this version posted March 12, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

11 

- 316 criterion , with multiple in silico predictive tools indicating a deleterious effect, meeting criterion 317 PP3 (supporting evidence of pathogenicity: computational predictions consistent with a 318 damaging impact on the gene or gene product). Additionally, the variant is a novel missense 319 change at a residue where a different pathogenic missense change has been observed, fulfilling 320 criterion PM5 (moderate evidence of pathogenicity: new missense change at an amino acid 321 residue where another pathogenic missense change has been observed), and it has been 322 reported as likely pathogenic in ClinVar, satisfying criterion PP5 (supporting evidence of 323 pathogenicity: reputable source reports the variant as pathogenic). Based on these criteria, the 324 variant is classified as likely pathogenic. 

- 325 While the number and distribution of SNVs were consistent with previous works on human 326 genetics (1000 Genomes Project Consortium, 2015), the use of long reads allowed us to identify 327 a large and unbiased number of insertions and deletions relative to the reference genome. 328 Combining algorithms to identify point mutations and structural variants, a total of 233,302 329 deletions and 237,411 insertions were identified. In contrast with SNVs, the percentage of these 330 variants genotyped as heterozygous decreased to 23,63% for deletions and to 22,67% for 331 insertions. Taking into account the potential impact of indels in protein translation, 97.10% of the 332 indels were located in intergenic and intronic regions **.** The length distribution follows a power 333 law with 89% of the indels having lengths between one and ten base pairs, and less than one 334 thousand events spanning more than 1 Kbp **(Supplementary Figure S7A** ). The longest 335 variants included a homozygous deletion of 50,776 bp  in the centromeric region of 336 chromosome 16, and a heterozygous deletion of 21,744 bp in the centromeric region of 337 chromosome 11. 

338 Following the ACMG sequence variant interpretation guidelines, we identified a heterozygous 339 variant of uncertain significance (VUS) of potential clinical interest: a 24 base pairs in-frame 340 deletion in _GPRIN1_ (NM_052899.3:c.693_716del, p.Glu233_Lys240del) **(Supplementary** 341 **Figure S7B)** , resulting in the loss of eight amino acids (Glu233 to Lys240). It has a very low 342 frequency in gnomAD (PM2), and it leads to the removal of multiple amino acids, potentially 343 altering the function of the protein (PM4). Although this gene has not been associated with 344 epilepsy or related disorders in OMIM, it encodes a protein that modulates G protein-mediated 345 signal transduction at the cell membrane and within neuronal growth cones. GPRIN1 is involved 346 in axonal and dendritic growth, cytoskeletal reorganization, and synapse formation, thereby 347 regulating the architecture of the central nervous system (Nakata & Kozasa, 2005). This 348 suggests that GPRIN1 can play a role in the pathogenesis of refractory epilepsy. 

349 A total of 6,457 deletions affected 5,027 protein-coding genes **(Supplementary dataset 5)** . Of 350 these, 567 are reported as epilepsy-associated genes: 42 as direct causes (category 1), 66 351 linked to developmental disorders that include epilepsy (category 2), 166 associated with 352 conditions in which epilepsy is a symptom (category 3), and 293 currently under review as 353 candidate genes (category 4). Similarly, 7,439 exonic insertions were related with 5,419 genes, 354 including 625 epilepsy-associated genes: 32, 88, 195, and 310 for categories 1 to 4 355 respectively. 

356 

11 

bioRxiv preprint doi: https://doi.org/10.64898/2026.03.09.710691; this version posted March 12, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

12 

357 

358 



<!-- Start of picture text -->
A. chr7:102,588,059-102,592,393<br>rp<br>Sn 7 ee<br>ee<br>ie 5s So rs<br>SQ —noej = eee; Pity og j<br>- Fea : Cia 1 1o-t — ' ut 1 toate 1<br>eS SSSet<br>SSS 7 Ti<br>tom tt S53 tr<br>= ie rab i tet<br>oad i oe | 1b<br>: Sa os ee eae Oe a<br>10-49)<br>a an ‘cil ~ ~ = a<br>aee sO_—— Winn<br>oe<br>nasae<br>B.<br>a rad far J > |<br>aa anaAy g 1 6» 2><br>4S wes Ry —~<br>CEO Of Pl) ae la > a 4<br>= 5 OS ga , ao. 4 p<br>Qian) ~ SN Gods Oo, LS Eg)<br>Pe, ye) OS QA TG \- el wer PE<br>x, <5 S Siw $e eee<br>LU ey Cag OOS a<br>ay . ies<br>Bat TRIS SS<br>cases ie CPED<br><!-- End of picture text -->

359 **Figure 5. Structural variant associated with gene expression.** A) Visualization in the Integrated Genome Viewer 360 (IGV) showing a heterozygous deletion in the _RASA4_ gene (potentially associated with the RAS pathway). The tracks 361 at the bottom display the coverage of cDNA-mapped reads from excitatory and inhibitory neurons. B) The effect of a 362 heterozygous structural deletion was modeled using AlphaFold. The figure shows two views of the structural 363 alignment between the native protein (brown) and the altered protein with the deletion (blue). The faded region in the 364 native structure corresponds to the segment absent in the altered form. 

365 

366 A total of 501 deletion and 508 insertion events overlapped with 616 DEGs identified by the 367 analysis of scRNAseq data in at least one cell type (neuronal or glial). Only 90 of these DEGs 368 were previously associated with epilepsy. In particular, a 3,169 bp heterozygous deletion was 369 observed in the gene _RASA4_ (chr7:102,588,788–102,591,957), resulting in a complete loss of 370 the exon 17 **(Figure 5A)** . A prediction of tridimensional structure of the wild type and the 371 alternative protein alleles ( **Figure 5B** ) shows that, although the overall structure remains largely 372 conserved, the absence of the PH (Pleckstrin homology) domain induces a conformational 373 change. PH domains direct proteins to specific cellular locations and facilitate interactions with 

12 

bioRxiv preprint doi: https://doi.org/10.64898/2026.03.09.710691; this version posted March 12, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

13 

- 374 binding partners, playing an important role in signal transduction pathways. Consequently, this 375 alteration may impair normal protein function. When cross-referenced with cell-type–specific 376 expression profiles, the gene was significantly upregulated in neurons. Although a direct link 377 between this gene and epilepsy has not yet been established, _RASA4_ encodes a member of the 378 GAP1 family of GTPase-activating proteins that normally suppress the Ras/mitogen-activated 379 protein kinase (MAPK) pathway in response to calcium signaling. Disruption of this regulatory 380 function could alter downstream signaling dynamics in neurons, potentially shifting them toward 381 a hyperexcitable state (Koh et al., 2018). The expression of _RASA4_ was validated through RT382 qPCR in a resection taken from an independent patient (Supplementary file 1). 

- 383 Another interesting variant is a 293 bp heterozygous insertion in the 3’ UTR of the gene _HCN1_ 384 (chr5:45,257,947–45,258,240), for which significant downregulation was observed in astrocytes. 385 The expression of this gene was also validated through RT-qPCR (Supplementary file 1). In 386 addition, 217 deletions and 464 insertions ranging from 1–100 bp in length affected genes 387 previously related to epilepsy. For example, two variants exceeding 50 bp (a documented limit 388 for short read sequencing) are a heterozygous deletion in the gene _KCNG2_ (chr18:79,826,424 389 to 79,826,490) and a heterozygous deletion in the gene _KSR2_ (chr12:117,465,752 to 390 117,465,808). In both cases, the genes were significantly downregulated in astrocytes. 

# 391 

- 392 **DISCUSSION** 

- 393 Epilepsy is a complex disease caused by a wide range of genetic and environmental factors. 394 This work presents the main results of an exploratory study in which genomic and transcriptomic 395 approaches were combined to obtain genetic and functional information on patients suffering 396 from refractory epilepsy in Colombia. To the best of our knowledge, this is the first study 397 providing expression information at single cell level from brain tissue in Latin America. Given the 398 limited number of individuals that could be included in the study, the differential expression 399 analysis was conducted taking as controls publicly available scRNA-seq datasets of “non 400 disease” brain samples (autopsies of deceased individuals without known neurological 401 disorders). We acknowledge that this experimental setting is far from ideal. However, even 402 setting aside the economic constraints to generate snRNA-seq data in Colombia, it is still an 403 open debate which samples should be used as controls to analyze expression data from 404 samples with different neurological pathologies. Despite the limitations of the experimental 405 design, the analysis revealed genes linked to expected functions such as synapses and 406 signaling. 

- 407 Although we initially expected a strong dysregulation affecting neuronal cells, the analysis 408 revealed that glial cells had more clear alterations of synaptic transmission, compared to 409 neurons. The observed downregulation of genes such as _BAIAP3_ , _GAD2_ , _GABRA1_ , and 410 _GABRG2_ suggests a compromised ability to modulate synaptic function, sustain inhibitory 411 signaling, and maintain neuroimmune balance. We hypothesize that glial cells actively 412 participate in the promotion and maintenance of cortical hyperexcitability in refractory epilepsy 413 (RE). Rather than being passive responders, glial cells are proposed to contribute to the 414 convergence of multiple pathogenic mechanisms and to enable the emergence of alternative 415 signaling routes that together sustain an epileptogenic environment, diminishing the 

13 

bioRxiv preprint doi: https://doi.org/10.64898/2026.03.09.710691; this version posted March 12, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

14 

- 416 effectiveness of conventional antiepileptic treatments. This hypothesis is supported by the 417 recently introduced concept of "somatic microglial junctions", which refers to specialized contact 418 points between microglial cells and neuronal soma (Cserép et al., 2020). These junctions are 419 thought to enable microglia to monitor neuronal status via exocytosed signals, allowing for rapid 420 immune and metabolic responses. Downregulation of _BAIAP3_ , a gene implicated in vesicle 421 docking and exocytosis, may disrupt this form of communication, hindering microglial capacity to 422 detect neuronal distress or adjust to synaptic demands (Shen et al., 2023). These findings also 423 align with growing evidence that glial cells not only provide structural and metabolic support to 424 neurons but also engage in bidirectional communication that shapes the synaptic function and 425 the dynamics of neuronal circuits (Shen et al., 2023). The contribution of glial cells to synaptic 426 physiology is well-documented, particularly through processes such as neurotransmitter 427 clearance and synaptic modulation. Astrocytes and oligodendrocytes participate in the process 428 to remove glutamate and GABA from the synaptic cleft, regulating synaptic strength and 429 preventing excitotoxicity (Bedner & Steinhäuser, 2023). In epileptic conditions, the 430 downregulation of transporters involved in this function leads to prolonged excitatory signaling 431 and reduced inhibitory tone, thereby increasing seizure susceptibility (Weston & Tzingounis, 432 2024). For instance, aberrant calcium signaling in astrocytes, and the consistent downregulation 433 of a broad set of genes (including _BAIAP3_ , _CPLX1_ , _CRH_ , _GABRA1_ , _GABRR1_ , _GRIN1_ , _RAB3A_ , 434 _SYT7_ , and _VGF_ ) can disrupt gliotransmitter release and metabolic support to neurons, further 435 contributing to network instability and excitatory-inhibitory imbalance (Sumadewi et al., 2024), 436 and potential impairments in axonal support and modulation of neurotransmission efficacy 437 (Fields, 2015; Saab and Nave, 2017). The observed transcriptional changes may reflect a 438 failure in microglial-neuronal communication, resulting in insufficient restraint of excitatory 439 circuits. This could contribute to the persistence of seizure activity in refractory epilepsy by 440 allowing unchecked excitability and impaired neuroimmune regulation. Future experiments can 441 include immunohistochemistry or immunofluorescence to assess if glial alterations are related to 442 refractory epilepsy. 

- 443 One of the most interesting findings was the enrichment of upregulated taste receptors, 444 particularly _TAS2R_ genes ( _TAS2R10, TAS2R13, TAS2R14, TAS2R30, TAS2R31, TAS2R4,_ 445 _TAS2R43, TAS2R46, TAS2R50,_ and _TAS2R9_ ), in excitatory neurons. Although typically 446 associated with chemosensory cells, _TAS2Rs_ may have non-canonical roles in neurons 447 (especially under pathological conditions such as epilepsy). Emerging evidence suggests that 448 their abnormal activation can trigger neuroinflammatory responses, driven by increased 449 production of proinflammatory mediators such as (cytokines and interleukins) and oxidative 450 stress molecules (Welcome & Mastorakis, 2021). The expression of the gene _TAS2R14_ was 451 validated through RT-qPCR in a resection taken from an independent patient (Supplementary 452 file 1). Although the metabolic pathways related to this neuroinflammatory response were not 453 enriched in the analysis, genes such as _NLRP7_ and _TNFSF12_ showed a significant 454 upregulation in excitatory neurons. The relationship between neuroinflammatory response and 455 these genes have been reported recently (Wang et al., 2024). Future work can include 456 secondary validation of these and other genes to assess if there is a causal or consequential 457 relationship between these functions and refractory epilepsy. 

14 

bioRxiv preprint doi: https://doi.org/10.64898/2026.03.09.710691; this version posted March 12, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

15 

458 We acknowledge that using public data as controls is prone to possible biases in the differential 459 expression analysis caused by variables such as donor age, surgical methodology, and tissue 460 origin. Age-related effects were considered when interpreting differential gene expression 461 results. Steyn et al. (2024) identified several excitatory neuron genes that are expressed at 462 higher levels in the pediatric cortex compared to adults. Three of these genes _(SOX11, TENM1_ , 463 and _MYO16_ ) were also upregulated in excitatory neurons in our dataset, indicating that a subset 464 of the neuronal differential expression observed here may reflect developmental differences 465 rather than disease-specific effects. In contrast, none of the non-neuronal age-associated genes 466 reported by Steyn _et al._ were detected among the glial DEGs identified in this study. Additional 467 age-associated genes reported in the literature, including _TNFRSF25_ and _PIK3R3_ , also showed 468 differential expression in specific cell types in our dataset, further supporting the need to 469 interpret neuronal findings in the context of developmental stage. Although formal age-matched 470 controls were not available, the absence of age-associated signatures in glial DEGs and the 471 convergence of glial pathways across patients suggest that the observed glial dysregulation is 472 not solely attributable to developmental stage. 

- 473 The region of the brain that was sampled during the surgery can be a main factor affecting the 474 proportion of cells for each type. This variable completely depends on the epileptogenic focus 475 for each patient and hence it can not be determined or controlled by the goals of the study. 476 Taking this into account, the analysis pipeline considers possible batch effects confounding the 477 analysis of the expression data. The relative composition of neuronal and glial cell types was 478 similar across correspondent datasets. The main difference was observed in microglial cells, 479 which were about 10% more abundant in the RE dataset for all the patients, compared to the 480 control datasets. This could be explained by a more active immune response in brain regions 481 affected by epilepsy and it is consistent with a neuroinflammatory cellular environment (Kumar 482 et al., 2022; Johansen et al., 2023). However, the differential expression analysis of microglial 483 cells did not reveal upregulation of genes such as cytokines or interleukins. Other possible 484 explanations could be related to the natural genetic differences in human cortical cell 485 composition (Johansen et al., 2023) or age-related aspects of cortical development (Velmeshev 486 et al., 2023). Despite these differences, the unsupervised clustering of cells combining RE 487 samples and controls grouped cells by cell type and not by study **(Supplementary Figure S8)** . 488 This outcome was encouraging as a quality check for the sequencing, cell assignment and gene 489 quantification processes. Another caveat of the experimental design proposed to identify DEGs 490 can not distinguish between genes affected only by refractory epilepsy and genes affected by 491 general epilepsy. This issue is particularly challenging because patients with non-refractory 492 epilepsy are not subjected to surgery and hence it is ethically impossible to obtain brain tissue 493 for these patients under the same conditions in which we obtained samples for patients with 494 refractory epilepsy. 

495 This study also includes a nearly complete genomic profiling for one of the patients, using a long 496 read DNA sequencing protocol. The use of accurate long reads enables an unbiased discovery 497 and genotyping of insertions and deletions in range lengths up to 20 Kbp. We acknowledge that 498 genomic data for only one patient is clearly insufficient to identify a novel genetic element 499 related to epilepsy. Rather than aiming at novel gene discovery, the long-read sequencing 500 analysis was designed to evaluate the added diagnostic and interpretative value of structural 501 variant detection in a clinical epilepsy context. Although the ACMG guides provide sufficient 

15 

bioRxiv preprint doi: https://doi.org/10.64898/2026.03.09.710691; this version posted March 12, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

16 

- 502 information to classify the SNVs found in the genotyped individual, they are insufficient to 503 perform a systematic analysis of the thousands of large insertions and deletions that are usually 504 discovered using long read technologies. For that reason we highlighted structural variants 505 according to their potential impact in relation with their size and their intersection with previously 506 known genes or with DEGs identified in this study. 

- 507 The analysis clearly characterized the variant (NM_052899.3:c.693_716del, 508 p.Glu233_Lys240del). Although there is currently no clinical evidence linking this specific variant 509 to any particular disease, G protein-coupled receptors have been associated with seizure 510 generation and the development of epilepsy (Yu et al., 2019). Other interesting variants include 511 missense SNVs in the genes _SPEN_ and _ACADS_ . Moreover, a large heterozygous deletion 512 affected one of the exons of the _RASA4_ gene. Recent insights suggest that even subtle, 513 somatic changes in genes within the RAS pathway might influence neuronal networks in ways 514 that promote epileptogenic activity (Sran & Bedrosian, 2023). These observations support the 515 idea that genetic alterations affecting components of the RAS/MAPK pathway, such as _RASA4_ 516 could contribute to the imbalance of signaling processes underlying seizure susceptibility. In 517 addition, the insertion affecting the _HCN1_ gene, which showed reduced expression in 518 astrocytes, is consistent with previous studies reporting that _HCN1_ downregulation is associated 519 with increased neuronal hyperexcitability in epilepsy (Bleakley & Reid, 2024). Up until now, the 520 relationship between genetic variation and gene expression has been examined primarily in 521 neurons. However, the observed differential expression in astrocytes could suggest the 522 presence of additional regulatory mechanisms that may modulate _HCN1_ expression and 523 function beyond neuronal contexts, potentially contributing to altered network excitability and 524 increased seizure susceptibility. 

525 Overall, the results obtained in this study should be interpreted as an exploratory, hypothesis526 generating analysis rather than as a definitive identification of drug-resistant epilepsy–specific 527 molecular signatures. In particular, the genomic analysis is exploratory taking into account that 528 we do not have information at the population level to determine the allele frequencies of the 529 variant alleles in patients with refractory epilepsy and non refractory epilepsy. Even as a genetic 530 diagnosis experiment it should be treated cautiously, because there is still a lag in guidelines to 531 perform genetic diagnosis of structural variants. However, the results suggest that accurate long 532 reads can quickly become a viable alternative to perform genetic diagnosis, taking into account 533 the amount of information of structural variation that can be obtained from these data and the 534 possible causative roles of structural variants for epilepsy and other complex diseases. 

- 535 

# 536 **METHODS** 

# 537 **Patient selection and sequencing** 

538 Blood and tissue samples were collected from a cohort of patients receiving treatment from the 539 Epilepsy Surgery, Neurosurgery, Neurology, and/or Genetics departments at Fundación 540 Hospital de la Misericordia (HOMI) in Bogotá. Patients diagnosed with refractory epilepsy, per 541 ILAE criteria, who were selected for neurosurgery procedure by the pediatric epilepsy team at 542 HOMI were included. Patients with autoimmune diseases, diabetes mellitus, and cancer were 

16 

bioRxiv preprint doi: https://doi.org/10.64898/2026.03.09.710691; this version posted March 12, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

17 

543 excluded. The project was approved by the research ethics committee at HOMI, as evidenced 544 by the minute 49 − 21 of the meeting held on June 1st of 2021. The samples were obtained as 545 part of the prescribed examination procedure for the patient and following all applicable 546 guidelines and regulations. Legal representatives of the patient signed an informed consent for 547 research purposes and data were anonymized to avoid identification of the patients from the 548 data. All ethical regulations relevant to human research participants were followed. 

549 Peripheral blood for a 14 years old donor (P024), diagnosed with drug-resistant epilepsy was 550 collected via standard venipuncture and stored at -80°C. High Molecular Weight (HMW) DNA 551 extraction was performed using the Monarch HMW DNA Extraction Kit for Cells and Blood (NEB 552 #T3050S), following the instructions of the manufacturer. 500 µL of pretreated blood from 553 sample P024 was used, and DNA was eluted in 80 µL of the elution buffer. The sample was 554 incubated overnight at room temperature for homogenization. For snRNA-seq, six samples 555 corresponding to five different patients were removed and processed as independent samples. 556 The defined epileptogenic regions for selected patients were focal and temporal, including 557 frontotemporal and frontocentral regions in one case **(Table S1)** . Brain tissue samples from 558 epileptogenic regions were collected intraoperatively, immediately placed on dry ice, and stored 559 at −80 °C until further processing. Samples were processed at the Princess Margaret Genomic 560 Centre. Nuclei were extracted from frozen tissue following the 10x Genomics Chromium 3’ v3.1 561 Nuc-Seq protocol (10x Genomics Chromium Single Cell 3’ Reagent Kits v3.1 User Guide). 562 Approximately 7,000–7,500 nuclei per sample were captured using the 10x Chromium system, 563 and libraries were generated using unique sample index barcodes according to the 564 manufacturer’s instructions. Libraries were sequenced following standard 10x Genomics 565 recommendations on an Illumina NovaSeq X platform, achieving an average sequencing depth 566 of ~150,000 reads per nucleus. FASTQ files were generated following standard quality control 567 and processing pipelines. 

# 568 **SnRNA-seq and data analysis.** 

569 _Preprocessing:_ Mapping and feature counting were performed using STARsolo v2.7.11a 570 (Kaminow et al., 2021)  against the GRCh38-2020-A human reference genome. Data was 571 analyzed with Seurat v5.0.1 (Hao et al., 2024). Cells with mitochondrial content >5% and those 572 with <100 or >10,000 expressed genes were excluded. Doublets were identified and removed 573 through scDblFinder v3.15 package (Germain et al., 2021). 

574 Cells were classified into neuronal (inhibitory/GABAergic or excitatory/glutamatergic), non575 neuronal (astrocytes, microglia, oligodendrocyte precursor cells, and oligodendrocytes), or non– 576 brain-related cell types. For each nucleus, Pearson correlations were computed between its raw 577 UMI counts (19,217 coding genes) and the normalized expression profiles (nTPM) of the 578 Human Protein Atlas (HPA) reference dataset (Karlson et al., 2021; Siletti et al., 2023). The cell 579 type associated with the highest correlation value was assigned as the initial biological 580 classification. This correlation-based approach was Implemented as described by Robles et al. 581 (2024). The cell type assignment was also validated looking at the expression patterns for 582 canonical marker genes associated with each cell type **(Supplementary figure S9)** . 

17 

bioRxiv preprint doi: https://doi.org/10.64898/2026.03.09.710691; this version posted March 12, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

18 

- 583 Control cells were obtained reanalyzing two publicly available datasets including glial and 584 neuronal cells respectively. In the case of glial cells, controls were recovered from the 585 supercluster of non-neuronal cells (SCNNC) dataset published in the Human Cell Atlas (Jorstad 586 et al., 2023). For neuronal cells, a public dataset was analyzed containing samples from both 587 healthy cortex biopsies (Pfisterer et al., 2020) and brain resections from patients with Temporal 588 Lobe Epilepsy (TLE). As a validation of the previously mentioned process to assign cell types, 589 the original annotations of SCNNC and TLE cells were compared with a reclassification 590 performed using the same correlation process against expression profiles from the Human 591 Protein Atlas (HPA). Only consistently classified cells were retained for further analysis. 592 Consistency was measured as the proportion of cells for which this predicted label matched the 593 original annotation in the reference dataset. To enhance dataset homogeneity, 16,315 cells 594 originating from the primary visual cortex in the SCNNC collection were excluded, as this region 595 is located in the occipital lobe, whereas the RE cells sequenced in this study were taken from 596 the frontal and temporal lobes. For the TLE dataset, only control cells were included for the 597 expression analysis. T-SNE visualizations by patient and by group were performed to assess 598 possible sample or group batch effects **(Supplementary figure S10).** 

- 599 A pseudobulking strategy was used to identify differentially expressed genes (DEGs) across 600 annotated cell types. The expression values from the same cell type were aggregated by 601 sample (considered as replicates) summing gene-specific UMI counts across all cells assigned 602 to each type. This procedure was repeated independently for astrocytes, microglial cells, 603 oligodendrocyte precursor cells (OPC), and Oligodendrocytes. Only genes with non-missing 604 data across all samples were retained. A principal component analysis was used to evaluate 605 potential batch effects **(Supplementary Figures S8)** . For neuronal pseudobulk profiles, batch 606 effects were corrected using the ComBat-Seq method (Zhang et al., 2020). Differential 607 expression analysis was performed through the DeSeq2 algorithm (Love et al., 2014) using an 608 experimental design including the group (batch) and cell type. A shrinkage estimation of log2 609 fold changes was applied to reduce overestimation for genes with low counts. 

- 610 The Gene Set Enrichment Analysis was conducted using GO (Thomas et al., 2022), KEGG 611 (Kanehisa et al., 2025), and MSigDB (Liberzon et al., 2015) to identify over- and under612 represented gene sets that may reveal mechanisms underlying the epileptic phenotype. The 613 complete analysis workflow, including quality control, cell type annotation, pseudobulk 614 construction, and downstream analyses, is fully documented and available at the following 615 GitHub repository: https://github.com/jidiaz/scRNASeq-RefractoryEpilepsy_Colombia. 

- 616 

# 617 **Genomic variation analysis** 

- 618 Library Preparation and PacBio HiFi Sequencing Library preparation for PacBio HiFi 619 Sequencing was performed at the Arizona Genomics Institute using the HiFi SMRTbell Prep Kit 620 v3.0 with size selection on the PippinHT system. Sequencing was performed on the PacBio 621 Revio platform using Revio SMRT Cells and Binding Kit v3, achieving a minimum Quality Value 622 (QV) of 20 and a targeted depth of 30X. 

18 

bioRxiv preprint doi: https://doi.org/10.64898/2026.03.09.710691; this version posted March 12, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

19 

623 Reads were mapped to the GRCh38 human reference genome using Minimap2 (Li, 2018). 624 SNVs were identified with DeepVariant (Poplin et. al., 2018), and SVs with NGSEP v4.3.1 625 (Gaitán & Duitama, 2024). Variants were annotated using Clinvar v20240917, dbnsfp v4.7a, 626 1kG, GnomAD v4.1, and RefGene, as implemented in Annovar (Wang et al., 2010) and 627 Ensembl VEP (McLaren et al., 2016). To prioritize SNVs and indels potentially associated with 628 the clinical presentation of the patient, a two-tiered variant filtering strategy based on the ACMG 629 guidelines (Richards et al., 2015) was implemented. Initially, a genotype-driven approach was 630 applied by selecting variants meeting the aforementioned quality criteria and fulfilling at least 631 one of the following conditions: i) previous classification as Pathogenic or Likely Pathogenic in 632 ClinVar, ii) CADD _Phred_ score greater than 20, or iii) AlphaMissense prediction as Pathogenic 633 or Likely pathogenic. These candidate variants were further assessed using the ACMG 634 guidelines. 

635 The ACMG guidelines provide a variant classification framework based on weighted sources of 636 evidence for pathogenicity or benignity. Evidence criteria are grouped in codes based on 637 strength, and include PM (Pathogenic Moderate) and PP (Pathogenic Supporting), among 638 others. For example, PM2 refers to variants that are absent or extremely rare in large population 639 databases, supporting a pathogenic role. PP3 indicates  that multiple in silico prediction tools 640 consistently support a deleterious effect on the gene function. PM5 is used when a novel 641 missense change occurs at an amino acid residue where a different missense variant has 642 already been established as pathogenic. PP5 denotes variants already reported as pathogenic 643 by a reputable source. A full list of criteria and combination rules is provided in Richards et al., 644 2015. 

- 645 Additionally, a phenotype-driven filtering approach was employed  retaining variants with the 646 aforementioned quality criteria and located in genes associated with “epilepsy” and “seizure” in 647 the phenotype annotations. Variants were excluded if their allele frequency in gnomAD 648 exceeded 3% or if they were already classified as Benign or Likely Benign in ClinVar. Missense, 649 splice site, and indel variants were evaluated according to the ACMG criteria. For non-coding 650 variants (i.e. intronic, 3’UTR, 5’UTR, upstream and synonymous) additional filters were applied, 651 retaining variants with CADD phred scores greater than 15 (or not available) and gnomAD allele 652 frequencies less than 1%. Finally, variants were screened against a Comprehensive Epilepsy 653 Panel (1,057 genes). The prioritized variants were then assessed using the ACMG criteria 654 (Richards, 2015). The pathogenicity of SNVs (filtered by QUAL > 40) and CNVs was assessed 655 according to their respective ACMG/AMP guidelines (Richards et al., 2015; Riggs et al., 2020). 656 CNV (Deletions and duplications) scoring was automated using _ClassifyCNV_ (Gurbich et al., 657 2020), followed by an analysis of epilepsy-associated genes affected by the identified variations. 658 For other structural variants (SVs), an in-house workflow was developed, incorporating 659 annotation and evaluating potential phenotypic effects. 

660 Counts of exonic variants, classified as homozygous or heterozygous and as synonymous or 661 nonsynonymous, were obtained for each gene. These exonic variants were compared against 662 DEG lists to identify relationships between genomic changes and potential effects on expression 663 that could explain the phenotypic expression of RE.  Structural predictions for interesting 

19 

bioRxiv preprint doi: https://doi.org/10.64898/2026.03.09.710691; this version posted March 12, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

20 

664 variations were generated using the AlphaFold Server for both the full-length protein and the 665 resulting isoform expressing the variant. The predicted models were aligned using the TM-align 666 algorithm on the RCSB PDB web server. 

# 667 **Statistics and Reproducibility** 

668 The six samples collected from brain resections of five different patients were treated as 669 replicates for differential expression analysis. The eight controls for neurons and five controls for 670 glial cells were also treated as replicates. Separate differential expression analyses were 671 performed for neurons and glial cells. Pseudobulk counts were obtained for each cell type 672 adding individual cell counts according to the cell type assignment. The DeSeq2 R package was 673 used to perform differential expression analysis (Love et al., 2014). This package implements a 674 generalized linear model to determine for each gene the estimated change of expression that 675 can be attributed to each condition, after considering confounding factors such as sequencing 676 depth and overdispersion for low counts. DeSeq2 implements a Wald test to calculate the p- 677 value of the null hypothesis of no change in gene expression. It also implements the Benjamini– 678 Hochberg procedure to perform correction for multiple testing. Genes were classified as 679 differentially expressed if they showed an absolute log2 fold change greater than 1 and a 680 corrected p-value (padj) less than 0.01. The data displayed in the figures is available at the 681 **Supplementary dataset 6** . 

# 682 

# 683 

# **DATA AVAILABILITY** 

684 Raw data, including FASTQ files for single-cell RNA sequencing and genome sequencing, as 685 well as matrix count files in MTX format for single-cell data, have been deposited in the NCBI 686 Gene Expression Omnibus (GEO) under accession number GSE302285 and in the Sequence 687 Read Archive (SRA) under BioProject ID PRJNA1291721 and BioSample accession 688 SAMN49975736. The experiments also reanalyzed publicly available data from various 689 repositories. Specific databases, accession IDs for each dataset, and reference genomes are 690 detailed in the Materials and Methods section. 

# 691 

# 692 

# **CODE AVAILABILITY** 

693 The Python script implementing the cell-type classification is available with the distribution of 694 scRANGE (Robles et al., 2024, <u>https://github.com/mvrobles/scRANGE). All bioinformatic</u> 695 analyses were performed using publicly available, open-source software. The scripts used are 696 available in the GitHub repository at <u>https://github.com/jidiaz/scRNASeq-</u> 697 <u>RefractoryEpilepsy_Colombia.</u> 

698 

699 

# **ACKNOWLEDGEMENTS** 

700 This work was supported by the research fund of the Colombian Ministry of Science, “Conv. 701 para Proyectos CTEI en Salud en Medicina Personalizada e Investigación Traslacional. Mod 2,” 

20 

bioRxiv preprint doi: https://doi.org/10.64898/2026.03.09.710691; this version posted March 12, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

21 

719 Baldassari, S., Picard, F., Verbeek, N. E., van Kempen, M., Brilstra, E. H., Lesca, G., _et al_ . The landscape 720 of epilepsy-related GATOR1 variants. Genetics in Medicine, 21(2), 398-408 (2019). 721 <u>https://doi.org/10.1038/s41436-018-0060-2-018-0060-2018-0060-2-0060-20060-2-22</u> 722 723 Balestrini, S., Milh, M., Castiglioni, C., Lüthy, K., Finelli, M. J., Verstreken, P., _et al_ . TBC1D24 genotype– 724 phenotype correlation: epilepsies and other neurologic features. Neurology, 87(1), 77-85 (2016). 725 <u>https://doi.org/10.1212/WNL.000000000000280</u> 726 727 Bleakley, L. E., & Reid, C. A. HCN1 epilepsy: From genetics and mechanisms to precision therapies. 728 Journal of Neurochemistry, 168(12), 3891-3910 (2024). <u>https://doi.org/10.1111/jnc.15928</u> 729 730 Bedner, P., & Steinhäuser, C. Role of impaired astrocyte gap junction coupling in epileptogenesis. Cells, 731 12(12), 1669 (2023). <u>https://doi.org/10.3390/cells12121669</u> 732 733 Boileau, C., Deforges, S., Peret, A., Scavarda, D., Bartolomei, F., Giles, A., _et al_ . GluK2 Is a Target for 734 Gene Therapy in Drug‐Resistant Temporal Lobe Epilepsy. Annals of Neurology, 94(4), 745-761 (2023). 735 <u>https://doi.org/0.1002/ana.26723</u> 736 737 Brooks-Kayal, A. R., Shumate, M. D., Jin, H., Rikhter, T. Y., & Coulter, D. A. Selective changes in single 738 cell GABAA receptor subunit expression and function in temporal lobe epilepsy. Nature medicine, 4(10), 739 1166-1172 (1998). <u>https://doi.org/10.1038/2661</u> 740 741 Chen, S., Zhou, Y., Chen, Y., & Gu, J. fastp: An ultra-fast all-in-one FASTQ preprocessor. Bioinformatics, 742 34(17), i884–i890 (2018). <u>https://doi.org/10.1093/bioinformatics/bty560</u> 743 744 Chen, Y., & Wang, X. miRDB: An online database for prediction of functional microRNA targets. Nucleic 745 Acids Research, 48(D1), D127–D131 (2020). <u>https://doi.org/10.1093/nar/gkz757</u> 746 

702 through grant contract No. 897-2021, awarded to J.D. The authors also acknowledge the 703 support of the IT Services Department and ExaCore—IT Core Facility of the Vice Presidency for 704 Research & Creation at Universidad de los Andes, for providing HPC resources that have 705 contributed to the research results reported in this paper. 

# 706 

707 

# **AUTHOR CONTRIBUTIONS** 

708 

709 710 

711 

712 

713 

- J.D., S.M and A.N conceived the study, procured funding and coordinated the project. O.Z., L.G., P.S., J.G.-P. and D.G.-O. collected the samples. P.S., J.D.-R, P.G.S. and S.M. performed lab work for DNA sequencing and for validation of gene expression through RT-qPCR. J.D.-R., J.P.C.-D., D.M., M.R., L.B. and J.D. performed bioinformatic analysis. J.D., S.M, L.G. and A.N. provided scientific guidance and interpretation of the results. J.D.-R, D.M., and J.D. drafted the manuscript. All authors reviewed and approved the latest version of the manuscript. 

714 

715 

# **COMPETING INTERESTS** 

716 

The authors declare no competing interest. 

717 

718 

# **REFERENCES** 

Baldassari, S., Picard, F., Verbeek, N. E., van Kempen, M., Brilstra, E. H., Lesca, G., _et al_ . The landscape of epilepsy-related GATOR1 variants. Genetics in Medicine, 21(2), 398-408 (2019). <u>https://doi.org/10.1038/s41436-018-0060-2-018-0060-2018-0060-2-0060-20060-2-22</u> 

Balestrini, S., Milh, M., Castiglioni, C., Lüthy, K., Finelli, M. J., Verstreken, P., _et al_ . TBC1D24 genotype– phenotype correlation: epilepsies and other neurologic features. Neurology, 87(1), 77-85 (2016). <u>https://doi.org/10.1212/WNL.000000000000280</u> 

Bleakley, L. E., & Reid, C. A. HCN1 epilepsy: From genetics and mechanisms to precision therapies. Journal of Neurochemistry, 168(12), 3891-3910 (2024). <u>https://doi.org/10.1111/jnc.15928</u> 

Bedner, P., & Steinhäuser, C. Role of impaired astrocyte gap junction coupling in epileptogenesis. Cells, 12(12), 1669 (2023). <u>https://doi.org/10.3390/cells12121669</u> 

Boileau, C., Deforges, S., Peret, A., Scavarda, D., Bartolomei, F., Giles, A., _et al_ . GluK2 Is a Target for Gene Therapy in Drug‐Resistant Temporal Lobe Epilepsy. Annals of Neurology, 94(4), 745-761 (2023). <u>https://doi.org/0.1002/ana.26723</u> 

Brooks-Kayal, A. R., Shumate, M. D., Jin, H., Rikhter, T. Y., & Coulter, D. A. Selective changes in single cell GABAA receptor subunit expression and function in temporal lobe epilepsy. Nature medicine, 4(10), 1166-1172 (1998). <u>https://doi.org/10.1038/2661</u> 

21 

22 

747 Cheng, H., Jarvis, E.D., Fedrigo, O. et al. Haplotype-resolved assembly of diploid genomes without 748 parental data. Nat Biotechnol 40, 1332–1335 (2022). <u>https://doi.org/10.1038/s41587-022-01261-x</u> 749 750 Cifuentes-Diaz, C., Canali, G., Garcia, M., Druart, M., Manett, T., Savariradjane, M., _et al_ . (2023). 751 Differential impacts of Cntnap2 heterozygosity and Cntnap2 null homozygosity on axon and myelinated 752 fiber development in mouse. Frontiers in Neuroscience, 17, 1100121 (2020). 753 <u>https://doi.org/10.3389/fnins.2023.1100121</u> 754 755 Cserép, C., Pósfai, B., Lénárt, N., Fekete, R., László, Z. I., Lele, Z.,et al. Microglia monitor and protect 756 neuronal function through specialized somatic purinergic junctions. Science, 367(6477), 528-537 (2020). 757 <u>https://doi.org/10.1126/science.aax6752</u> 758 759 Cutillo, G., Bonacchi, R., Cecchetti, G., Bellini, A., Vabanesi, M., Zambon, A., _et al_ . Interstitial 6q deletion 760 in a patient presenting with drug-resistant epilepsy and Prader-Willi like phenotype: An electroclinical 761 description with literature review. Seizure: European Journal of Epilepsy, 109, 45-49 (2023). 762 <u>https://doi.org/10.1016/j.seizure.2023.05.01</u> 763 764 Fisher, R. S., Acevedo, C., Arzimanoglou, A., Bogacz, A., Cross, J. H., Elger, C. E., _et al_ . ILAE Official 765 Report: A practical clinical definition of epilepsy. Epilepsia, 55(4), 475–482 (2014). 766 <u>https://doi.org/10.1111/epi.12550</u> 767 768 Formenti, G., Abueg, L., Brajuka, A., Brajuka, N., Gallardo-Alba, C., Giani, A., et al. Gfastats: conversion, 769 evaluation and manipulation of genome sequences using assembly graphs. Bioinformatics, 38(17), 4214770 4216 (2022). <u>https://doi.org/10.1093/bioinformatics/btac460</u> 771 772 Friedländer, M. R., Mackowiak, S. D., Li, N., Chen, W., & Rajewsky, N. miRDeep2 accurately identifies 773 known and hundreds of novel microRNA genes in seven animal clades. Nucleic Acids Research, 40(1), 774 37–52 (2012). <u>https://doi.org/10.1093/nar/gkr688</u> 775 776 Gaitán, N., & Duitama, J. A graph clustering algorithm for detection and genotyping of structural variants 777 from long reads. GigaScience, 13, giad112 (2024). <u>https://doi.org/10.1093/gigascience/giad112</u> 778 779 Germain, P. L., Lun, A., Meixide, C. G., Macnair, W., & Robinson, M. D. Doublet identification in single780 cell sequencing data using scDblFinder. F1000Research, 10 (2021). 781 <u>https://doi.org/10.12688/f1000research.73600.2</u> 782 783 Hao, Y., Stuart, T., Kowalski, M. H., Choudhary, S., Hoffman, P., Hartman, A., _et al_ . Dictionary learning 784 for integrative, multimodal and scalable single-cell analysis. Nature biotechnology, 42(2), 293-304 (2024). 785 <u>https://doi.org/10.1038/s41587-023-01767-y-023-01767-y023-01767-y-01767-y01767-y-yy</u> 786 787 Hernandez, C. C., Tian, X., Hu, N., Shen, W., Catron, M. A., Yang, Y., et al. Dravet syndrome-associated 788 mutations in GABRA1, GABRB2 and GABRG2 define the genetic landscape of defects of GABAA 789 receptors. Brain communications, 3(2), fcab033 (2021). <u>https://doi.org/10.1093/braincomms/fcac156</u> 790 791 Hsieh, J. K., Pucci, F. G., Sundar, S. J., Kondylis, E., Sharma, A., Sheikh, S. R., et al. Beyond seizure 792 freedom: Dissecting long‐term seizure control after surgical resection for drug‐resistant epilepsy. 793 Epilepsia, 64(1), 103-113 (2023). <u>https://doi.org/10.1111/epi.17445</u> 794 795 Hodge, R. D., Bakken, T. E., Miller, J. A., Smith, K. A., Barkan, E. R., Graybuck, L. T., _et al_ . Conserved 796 cell types with divergent features in human versus mouse cortex. Nature, 573(7772), 61-68 (2019). 797 <u>https://doi.org/10.1038/s41586-019-1506-7-019-1506-7019-1506-7-1506-71506-7-77</u> 798 799 Huang, N., & Li, H. compleasm: a faster and more accurate reimplementation of BUSCO. Bioinformatics, 800 39(10), btad595 (2023). <u>https://doi.org/10.1093/bioinformatics/btad595</u> 801 

bioRxiv preprint doi: https://doi.org/10.64898/2026.03.09.710691; this version posted March 12, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

Cifuentes-Diaz, C., Canali, G., Garcia, M., Druart, M., Manett, T., Savariradjane, M., _et al_ . (2023). Differential impacts of Cntnap2 heterozygosity and Cntnap2 null homozygosity on axon and myelinated fiber development in mouse. Frontiers in Neuroscience, 17, 1100121 (2020). <u>https://doi.org/10.3389/fnins.2023.1100121</u> 

Cutillo, G., Bonacchi, R., Cecchetti, G., Bellini, A., Vabanesi, M., Zambon, A., _et al_ . Interstitial 6q deletion in a patient presenting with drug-resistant epilepsy and Prader-Willi like phenotype: An electroclinical description with literature review. Seizure: European Journal of Epilepsy, 109, 45-49 (2023). <u>https://doi.org/10.1016/j.seizure.2023.05.01</u> 

Fisher, R. S., Acevedo, C., Arzimanoglou, A., Bogacz, A., Cross, J. H., Elger, C. E., _et al_ . ILAE Official Report: A practical clinical definition of epilepsy. Epilepsia, 55(4), 475–482 (2014). <u>https://doi.org/10.1111/epi.12550</u> 

Hao, Y., Stuart, T., Kowalski, M. H., Choudhary, S., Hoffman, P., Hartman, A., _et al_ . Dictionary learning for integrative, multimodal and scalable single-cell analysis. Nature biotechnology, 42(2), 293-304 (2024). <u>https://doi.org/10.1038/s41587-023-01767-y-023-01767-y023-01767-y-01767-y01767-y-yy</u> 

Hodge, R. D., Bakken, T. E., Miller, J. A., Smith, K. A., Barkan, E. R., Graybuck, L. T., _et al_ . Conserved cell types with divergent features in human versus mouse cortex. Nature, 573(7772), 61-68 (2019). <u>https://doi.org/10.1038/s41586-019-1506-7-019-1506-7019-1506-7-1506-71506-7-77</u> 

22 

bioRxiv preprint doi: https://doi.org/10.64898/2026.03.09.710691; this version posted March 12, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

23 

805 Johansen, N., Somasundaram, S., Travaglini, K. J., Yanny, A. M., Shumyatcher, M., Casper, T., _et al_ 806 Interindividual variation in human cortical cell type abundance and expression. Science, 382(6667), 807 eadf2359 (2023). 808 <u>https://doi.org/10.1126/science.adf2359</u> 809 810 Jorstad, N. L., Close, J., Johansen, N., Yanny, A. M., Barkan, E. R., Travaglini, K. J., _et al_ . Transcriptomic 811 cytoarchitecture reveals principles of human neocortex organization. Science, 382(6667), eadf6812 812 (2023). <u>https://doi.org/10.1126/science.adf6812</u> 813 814 Kaminow, B., Yunusov, D., & Dobin, A. STARsolo: accurate, fast and versatile mapping/quantification of 815 single-cell and single-nucleus RNA-seq data. Biorxiv, 2021-05 (2021). 816 <u>https://doi.org/10.1101/2021.05.05.442755</u> 817 818 Kanehisa, M., Furumichi, M., Sato, Y., Matsuura, Y., & Ishiguro-Watanabe, M. KEGG: biological systems 819 database as a model of the real world. Nucleic Acids Research, 53(D1), D672-D677 (2025). 820 <u>https://doi.org/10.1093/nar/gkae909</u> 821 822 Karlsson, M., Zhang, C., Méar, L., Zhong, W., Digre, A., Katona, B., _et al_ . A single–cell type 823 transcriptomics map of human tissues. Science advances, 7(31), eabh2169 (2021). 824 <u>https://doi.org/10.1126/sciadv.abh2169</u> 825 826 Koh, H.Y., Kim, S.H., Jang, J. _et al. BRAF_ somatic mutation contributes to intrinsic epileptogenicity in 827 pediatric brain tumors. _Nat Med_ **24** , 1662–1668 (2018). <u>https://doi.org/10.1038/s41591-018-0172-x</u> 828 Kuleshov, M. V., Jones, M. R., Rouillard, A. D., Fernandez, N. F., Duan, Q., Wang, Z., _et al_ . Enrichr: a 829 comprehensive gene set enrichment analysis web server 2016 update. Nucleic acids research, 44(W1), 830 W90-W97 (2016). <u>https://doi.org/10.1093/nar/gkw377</u> 831 832 Kumar, P., Lim, A., Hazirah, S. N., Chua, C. J. H., Ngoh, A., Poh, S. L., et al. Single-cell transcriptomics 833 and surface epitope detection in human brain epileptic lesions identifies pro-inflammatory signaling. 834 Nature Neuroscience, 25(7), 956-966 (2022). <u>https://doi.org/10.1038/s41593-022-01095-5</u> 835 836 Kwan, P., Arzimanoglou, A., Berg, A. T., Brodie, M. J., Allen Hauser, W., Mathern, G., _et al_ . Definition of 837 drug resistant epilepsy: consensus proposal by the ad hoc Task Force of the ILAE Commission on 838 Therapeutic Strategies. Epilepsia 51(6), 1069-1077 (2010). <u>https://doi.org/10.1111/j.1528-</u> 839 <u>1167.2009.02397.x</u> 840 841 Lamar, T., Vanoye, C. G., Calhoun, J., Wong, J. C., Dutton, S. B., Jorge, B. S., _et al_ . SCN3A deficiency 842 associated with increased seizure susceptibility. Neurobiology of disease, 102, 38-48 (2017). 843 <u>https://doi.org/10.1016/j.nbd.2017.02.006</u> 844 845 Langmead, B., & Salzberg, S. L. Fast gapped-read alignment with Bowtie 2. Nature Methods, 9(4), 357– 846 359 (2012). <u>https://doi.org/10.1038/nmeth.1923</u> 847 848 Langmead, B., Trapnell, C., Pop, M., & Salzberg, S. L. Ultrafast and memory-efficient alignment of short 849 DNA sequences to the human genome. Genome Biology, 10(3), R25 (2009). https://doi.org/10.1186/gb850 <u>2009-10-3-r25</u> 851 852 Lee, B. R., Dalley, R., Miller, J. A., Chartrand, T., Close, J., Mann, R., _et al_ . Signature morphoelectric 853 properties of diverse GABAergic interneurons in the human neocortex. Science, 382(6667), eadf6484 854 (2023). <u>https://doi.org/10.1126/science.adf6484</u> 855 

# 802 Jin, S., Plikus, M. V., & Nie, Q. CellChat for systematic analysis of cell–cell communication from single803 cell transcriptomics. Nature Protocols, 1-40 (2024). <u>https://doi.org/10.1038/s41596-024-01045-4</u> 804 

Jorstad, N. L., Close, J., Johansen, N., Yanny, A. M., Barkan, E. R., Travaglini, K. J., _et al_ . Transcriptomic cytoarchitecture reveals principles of human neocortex organization. Science, 382(6667), eadf6812 (2023). <u>https://doi.org/10.1126/science.adf6812</u> 

23 

24 

856 Lerche, H. Drug-resistant epilepsy—time to target mechanisms. Nature Reviews Neurology, 16(11), 595857 596 (2020). <u>https://doi.org/10.1038/s41582-020-00419-y</u> 858 859 Li, H. New strategies to improve minimap2 alignment accuracy. Bioinformatics, 37:4572-4574 (2021). 860 <u>https://doi:10.1093/bioinformatics/btab705</u> 861 862 Liberzon A, Birger C, Thorvaldsdóttir H, Ghandi M, Mesirov JP, Tamayo P. The Molecular Signatures 863 Database (MSigDB) hallmark gene set collection. Cell Syst. 1(6), 417-425. (2015). 864 <u>https://doi.org/10.1016/j.cels.2015.12.004</u> 865 866 Löscher, W., Potschka, H., Sisodiya, S. M., & Vezzani, A. Drug resistance in epilepsy: clinical impact, 867 potential mechanisms, and new innovative treatment options. Pharmacological reviews, 72(3), 606-638 868 (2020). <u>https://doi.org/10.1124/pr.120.019539</u> 869 870 Love MI, Huber W, Anders S. Moderated estimation of fold change and dispersion for RNA-seq data with 871 DESeq2. Genome Biology 15, 550 (2014). <u>https://doi:10.1186/s13059-014-0550-8.</u> 872 873 Mahmud, M., Wade, C., Jawad, S., Hadi, Z., Otoul, C., Kaminski, R. M., _et al_ . Translocator protein PET 874 imaging in temporal lobe epilepsy: A reliable test-retest study using asymmetry index. Frontiers in 875 Neuroimaging, 2, 1142463 (2023). <u>https://doi.org/10.3389/fnimg.2023.1142463</u> 876 877 McLaren, W., Gil, L., Hunt, S. E., Riat, H. S., Ritchie, G. R., Thormann, A., _et al_ . The Ensembl Variant 878 Effect Predictor. Genome biology, 17(1), 122 (2016). <u>https://doi.org/10.1186/s13059-016-0974-4-016-0974-4016-0974-4-0974-40974-4-44</u> 879 880 Milligan, T. A. Epilepsy: A Clinical Overview. The American Journal of Medicine, 134(7), 840–847 (2021). 881 <u>https://doi.org/10.1016/j.amjmed.2021.01.038</u> 882 883 Naito, E., Indo, Y., & Tanaka, K. Identification of two variant short chain acyl-coenzyme A dehydrogenase 884 alleles, each containing a different point mutation in a patient with short chain acyl-coenzyme A 885 dehydrogenase deficiency. The Journal of clinical investigation, 85(5), 1575–1582 (1990). 886 <u>https://doi.org/10.1172/JCI114607</u> 887 888 Nakata, H., & Kozasa, T. Functional characterization of Galphao signaling through G protein-regulated 889 inducer of neurite outgrowth 1. Molecular pharmacology, 67(3), 695–702 (2005). 890 <u>https://doi.org/10.1124/mol.104.003913</u> 891 892 Orozco-Hernández, J. P., Marín-Medina, D. S., Valencia-Vásquez, A., Quintero-Moreno, J. F., Carmona893 Villada, H., & Lizcano, A. Predictors of adverse effects to antiseizure drugs in adult patients with epilepsy 894 from Colombia: A case–control study. Epilepsy & Behavior, 146, 109383 (2023). 895 <u>https://doi.org/10.1016/j.yebeh.2023.109383</u> 896 897 Perucca, P. Genetics of focal epilepsies: what do we know and where are we heading?. Epilepsy 898 currents, 18(6), 356-362 (2018). <u>https://doi.org/10.5698/1535-7597.18.6.356</u> 899 900 Pasquini, G., Arias, J. E. R., Schäfer, P., & Busskamp, V. Automated methods for cell type annotation on 901 scRNA-seq data. Computational and Structural Biotechnology Journal, 19, 961-969  (2021). 902 <u>https://doi.org/10.1016/j.csbj.2021.01.015</u> 903 904 Perucca, P., Bahlo, M., & Berkovic, S. F. The genetics of epilepsy. Annual review of genomics and 905 human genetics, 21(1), 205-230  (2020). <u>https://doi.org/10.1146/annurev-genom-120219-074937</u> 906 907 Pfisterer, U., Petukhov, V., Demharter, S., Meichsner, J., Thompson, J. J., Batiuk, M. Y., _et al_ 908 Identification of epilepsy-associated neuronal subtypes and gene expression underlying epileptogenesis. 909 Nature communications, 11(1), 5038 (2020). https://doi.org/10.1038/s41467-020-18752-7 | 910 

bioRxiv preprint doi: https://doi.org/10.64898/2026.03.09.710691; this version posted March 12, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

Liberzon A, Birger C, Thorvaldsdóttir H, Ghandi M, Mesirov JP, Tamayo P. The Molecular Signatures Database (MSigDB) hallmark gene set collection. Cell Syst. 1(6), 417-425. (2015). <u>https://doi.org/10.1016/j.cels.2015.12.004</u> 

Mahmud, M., Wade, C., Jawad, S., Hadi, Z., Otoul, C., Kaminski, R. M., _et al_ . Translocator protein PET imaging in temporal lobe epilepsy: A reliable test-retest study using asymmetry index. Frontiers in Neuroimaging, 2, 1142463 (2023). <u>https://doi.org/10.3389/fnimg.2023.1142463</u> 

McLaren, W., Gil, L., Hunt, S. E., Riat, H. S., Ritchie, G. R., Thormann, A., _et al_ . The Ensembl Variant Effect Predictor. Genome biology, 17(1), 122 (2016). <u>https://doi.org/10.1186/s13059-016-0974-4-016-0974-4016-0974-4-0974-40974-4-44</u> 

Nakata, H., & Kozasa, T. Functional characterization of Galphao signaling through G protein-regulated inducer of neurite outgrowth 1. Molecular pharmacology, 67(3), 695–702 (2005). <u>https://doi.org/10.1124/mol.104.003913</u> 

Pfisterer, U., Petukhov, V., Demharter, S., Meichsner, J., Thompson, J. J., Batiuk, M. Y., _et al_ Identification of epilepsy-associated neuronal subtypes and gene expression underlying epileptogenesis. Nature communications, 11(1), 5038 (2020). https://doi.org/10.1038/s41467-020-18752-7 | 

24 

25 

916 episignature of X chromosomes in females. American journal of human genetics, 108(3), 502–516 (2021). 917 <u>https://doi.org/10.1016/j.ajhg.2021.01.015</u> 918 919 Ranallo-Benavidez, T.R., Jaron, K.S. & Schatz, M.C. GenomeScope 2.0 and Smudgeplot for reference920 free profiling of polyploid genomes. Nat Commun 11, 1432 (2020). https://doi.org/10.1038/s41467-020921 <u>14998-3</u> 922 923 Rastin, C., Schenkel, L. C., & Sadikovic, B. Complexity in genetic epilepsies: a comprehensive review. 924 International Journal of Molecular Sciences, 24(19), 14606 (2023). https://doi.org/10.3390/ijms241914606 925 926 Rhie A, Walenz BP, Koren S, Phillippy AM. Merqury: reference-free quality, completeness, and phasing 927 assessment for genome assemblies. Genome Biology 21, 245 (2020). https://doi.org/10.1186/s13059928 <u>020-02134-9</u> 929 930 Richards, S., Aziz, N., Bale, S., Bick, D., Das, S., Gastier-Foster, J., _et al_ . Standards and guidelines for 931 the interpretation of sequence variants: A joint consensus recommendation of the American College of 932 Medical Genetics and Genomics and the Association for Molecular Pathology. Genetics in Medicine, 933 17(5), 405–424 (2015). <u>https://doi.org/10.1038/gim.2015.30</u> 934 935 Riggs, E. R., Andersen, E. F., Cherry, A. M., Kantarci, S., Kearney, H., Patel, A., _et al_ . Technical 936 standards for the interpretation and reporting of constitutional copy-number variants: A joint consensus 937 recommendation of the American College of Medical Genetics and Genomics (ACMG) and the Clinical 938 Genome Resource (ClinGen). Genetics in Medicine, 22(2), 245–257 (2020). 939 <u>https://doi.org/10.1038/s41436-019-0686-8-019-0686-8019-0686-8-0686-80686-8-88</u> 940 941 Robles, M., Díaz-Riaño, J., Forigua, C., Ojeda, S., Guio, L., Siaucho, P., _et al_ . New algorithms for 942 unsupervised cell clustering from scRNA-seq data. _bioRxiv_ (2024). 943 <u>https://doi.org/10.1101/2024.11.22.624768</u> 944 945 Rosch, R., Burrows, D. R., Jones, L. B., Peters, C. H., Ruben, P., & Samarut, É. Functional genomics of 946 epilepsy and associated neurodevelopmental disorders using simple animal models: from genes, 947 molecules to brain networks. Frontiers in cellular neuroscience, 13, 556 (2019). 948 <u>https://doi.org/10.3389/fncel.2019.00556</u> 949 950 Scheffer, I. E., Berkovic, S., Capovilla, G., Connolly, M. B., French, J., Guilhoto, L., _et al_ . ILAE 951 classification of the epilepsies: Position paper of the ILAE Commission for Classification and Terminology. 952 Epilepsia, 58(4), 512-521 (2017). <u>https://doi.org/10.1111/epi.13709</u> 953 954 Shen, W., Pristov, J. B., Nobili, P., & Nikolić, L. Can glial cells save neurons in epilepsy?. Neural 955 Regeneration Research, 18(7), 1417-1422 (2023). <u>https://doi.org/10.4103/1673-5374.360281</u> 956 957 Siletti, K., Hodge, R., Mossi Albiach, A., Lee, K. W., Ding, S. L., Hu, L., Transcriptomic diversity of cell 958 types across the adult human brain. Science, 382(6667), eadd7046 (2023). 959 <u>https://doi.org/10.1126/science.add7046</u> 960 961 Sim, S. B., Corpuz, R. L., Simmonds, T. J., & Geib, S. M. HiFiAdapterFilt, a memory efficient read 962 processing pipeline, prevents occurrence of adapter sequence in PacBio HiFi reads and their negative 963 impacts on genome assembly. BMC genomics, 23(1), 157 (2022).  https://doi.org/10.1186/s12864-022964 <u>08375-1</u> 965 

bioRxiv preprint doi: https://doi.org/10.64898/2026.03.09.710691; this version posted March 12, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

911 Poplin, R., Chang, PC., Alexander, D. et al. A universal SNP and small-indel variant caller using deep 912 neural networks. Nat Biotechnol 36, 983–987 (2018). <u>https://doi.org/10.1038/nbt.4235</u> 

912 913 

914 

Radio, F. C., Pang, K., Ciolfi, A., Levy, M. A., Hernández-García, A., _et al_ . SPEN haploinsufficiency causes a neurodevelopmental disorder overlapping proximal 1p36 deletion syndrome with an episignature of X chromosomes in females. American journal of human genetics, 108(3), 502–516 (2021). <u>https://doi.org/10.1016/j.ajhg.2021.01.015</u> 

915 

Richards, S., Aziz, N., Bale, S., Bick, D., Das, S., Gastier-Foster, J., _et al_ . Standards and guidelines for the interpretation of sequence variants: A joint consensus recommendation of the American College of Medical Genetics and Genomics and the Association for Molecular Pathology. Genetics in Medicine, 17(5), 405–424 (2015). <u>https://doi.org/10.1038/gim.2015.30</u> 

Riggs, E. R., Andersen, E. F., Cherry, A. M., Kantarci, S., Kearney, H., Patel, A., _et al_ . Technical standards for the interpretation and reporting of constitutional copy-number variants: A joint consensus recommendation of the American College of Medical Genetics and Genomics (ACMG) and the Clinical Genome Resource (ClinGen). Genetics in Medicine, 22(2), 245–257 (2020). <u>https://doi.org/10.1038/s41436-019-0686-8-019-0686-8019-0686-8-0686-80686-8-88</u> 

Rosch, R., Burrows, D. R., Jones, L. B., Peters, C. H., Ruben, P., & Samarut, É. Functional genomics of epilepsy and associated neurodevelopmental disorders using simple animal models: from genes, molecules to brain networks. Frontiers in cellular neuroscience, 13, 556 (2019). <u>https://doi.org/10.3389/fncel.2019.00556</u> 

25 

bioRxiv preprint doi: https://doi.org/10.64898/2026.03.09.710691; this version posted March 12, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

26 

966 Sourbron, J., Jansen, K., Mei, D., Hammer, T. B., Møller, R. S., Gold, N. B., _et al_ . SLC7A3: In Silico 967 Prediction of a Potential New Cause of Childhood Epilepsy. Neuropediatrics, 53(01), 046-051 (2022). 968 <u>https://doi.org/10.1055/s-0041-1739133</u> 969 970 Sran, S., & Bedrosian, T. A. RAS pathway: the new frontier of brain mosaicism in epilepsy. Neurobiology 971 of Disease, 180, 106074 (2023). https://doi.org/10.1016/j.nbd.2023.106074 972 973 Steyn, C., Mishi, R., Fillmore, S., Verhoog, M. B., More, J., Rohlwink, U. K., et al. A temporal cortex cell 974 atlas highlights gene expression dynamics during human brain maturation. _Nature Genetics_ , _56_ (12), 975 2718-2730 (2024). https://doi.org/10.1038/s41588-024-01990-6  https://doi.org/10.1038/s41588-024-01990-6 -024-01990-6 024-01990-6 -01990-6 01990-6 -6 6 976 977 Sumadewi, K. T., de Liyis, B. G., Linawati, N. M., Widyadharma, I. P. E., & Astawa, I. N. M. Astrocyte 978 dysregulation as an epileptogenic factor: a systematic review. The Egyptian Journal of Neurology, 979 Psychiatry and Neurosurgery, 60(1), 69 (2024). https://doi.org/10.1186/s41983-024-00843-7 980 981 Tang, F., Hartz, A. M., & Bauer, B. Drug-resistant epilepsy: multiple hypotheses, few answers. Frontiers in 982 neurology, 8, 301 (2017). <u>https://doi.org/10.3389/fneur.2017.00301</u> 983 984 Tasic, B., Yao, Z., Graybuck, L. T., Smith, K. A., Nguyen, T. N., Bertagnolli, D., _et al_ . Shared and distinct 985 transcriptomic cell types across neocortical areas. Nature, 563(7729), 72-78 (2018). 986 <u>https://doi.org/10.1038/s41586-018-0654-5</u> 987 988 Tarailo‐Graovac, M., & Chen, N. Using RepeatMasker to identify repetitive elements in genomic 989 sequences. Current protocols in bioinformatics, 25(1), 4-10 (2009). 990 <u>https://doi.org/10.1002/0471250953.bi0410s25</u> 991 992 Thomas, P. D., Ebert, D., Muruganujan, A., Mushayahama, T., Albou, L. P., & Mi, H. PANTHER: Making 993 genome‐scale phylogenetics accessible to all. Protein Science, 31(1), 8-22 (2022). 994 <u>https://doi.org/10.1002/pro.4218</u> 995 996 Velmeshev, D., Perez, Y., Yan, Z., Valencia, J. E., Castaneda-Castellanos, D. R., Wang, L., _et al_ . Single997 cell analysis of prenatal and postnatal human cortical development. Science, 382(6667), eadf0834 998 (2023). <u>https://doi.org/10.1126/science.adf0834</u> 999 1000 Vlachos, I. S., Zagganas, K., Paraskevopoulou, M. D., Georgakilas, G., Karagkouni, D., Vergoulis, T., _et_ 1001 _al_ . DIANA-miRPath v3.0: Deciphering microRNA function with experimental support. Nucleic Acids 1002 Research, 43(W1), W460–W466 (2015). <u>https://doi.org/10.1093/nar/gkv403</u> 1003 1004 Wang K, Li M, Hakonarson H. ANNOVAR: Functional annotation of genetic variants from next-generation 1005 sequencing data Nucleic Acids Research, 38, e164 (2010) <u>https://doi.org/10.1093/nar/gkq603</u> 1006 1007 Wang X, Xiong W, Li M, Wu L, Zhang Y, Zhu C, _et al_ . Role of inflammatory cytokine in mediating the 1008 effect of plasma lipidome on epilepsy: a mediation Mendelian randomization study. Front. Neurol. 1009 15:1388920 (2024). <u>https://doi.org/10.3389/fneur.2024.1388920</u> 1010 1011 Welcome, M. O., & Mastorakis, N. E. The taste of neuroinflammation: Molecular mechanisms linking taste 1012 sensing to neuroinflammatory responses. Pharmacological Research, 167, 105557 (2021). 1013 <u>https://doi.org/10.1016/j.phrs.2021.105557</u> 1014 1015 Weston, M. C., & Tzingounis, A. V. 45 potassium channels in genetic epilepsy: A functional perspective. 1016 In Jasper's Basic Mechanisms of the Epilepsies (Oxford Academic) 921–952 1017 (2024). <u>https://doi.org/10.1093/med/9780197549469.003.0045</u> 1018 

Steyn, C., Mishi, R., Fillmore, S., Verhoog, M. B., More, J., Rohlwink, U. K., et al. A temporal cortex cell atlas highlights gene expression dynamics during human brain maturation. _Nature Genetics_ , _56_ (12), 2718-2730 (2024). https://doi.org/10.1038/s41588-024-01990-6  https://doi.org/10.1038/s41588-024-01990-6 -024-01990-6 024-01990-6 -01990-6 01990-6 -6 6 

Vlachos, I. S., Zagganas, K., Paraskevopoulou, M. D., Georgakilas, G., Karagkouni, D., Vergoulis, T., _et al_ . DIANA-miRPath v3.0: Deciphering microRNA function with experimental support. Nucleic Acids Research, 43(W1), W460–W466 (2015). <u>https://doi.org/10.1093/nar/gkv403</u> 

26 

bioRxiv preprint doi: https://doi.org/10.64898/2026.03.09.710691; this version posted March 12, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

27 

- 1019 Yu, Y., Nguyen, D. T., & Jiang, J. G protein-coupled receptors in acquired epilepsy: Druggability and 1020 translatability. Progress in neurobiology, 183, 101682 (2019). 1021 <u>https://doi.org/10.1016/j.pneurobio.2019.101682</u> 1022 1023 Zhang, S., Li, X., Lin, J., Lin, Q., & Wong, K. C. Review of single-cell RNA-seq data clustering for cell-type 1024 identification and characterization. Rna, 29(5), 517-530 (2023). <u>https://doi.org/10.1261/rna.078965.121</u> 1025 1026 Zhang, M. W., Liang, X. Y., Wang, J., Gao, L. D., Liao, H. J., He, Y. H., _et al_ . Epilepsy-associated genes: 1027 an update. Seizure: European Journal of Epilepsy, 116, 4-13 (2024). 1028 <u>https://doi.org/10.1016/j.seizure.2023.09.021</u> 1029 1030 Zhao, W., Johnston, K.G., Ren, H. et al. Inferring neuron-neuron communications from single-cell 1031 transcriptomics through NeuronChat. Nat Commun 14, 1128 (2023). https://doi.org/10.1038/s41467-0231032 <u>36800-w</u> 1033 1034 1000 Genomes Project Consortium. A global reference for human genetic variation. Nature, 526(7571), 1035 68 (2015). <u>https://doi.org/10.1038/nature15393</u> 

27 


