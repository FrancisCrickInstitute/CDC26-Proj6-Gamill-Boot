<!-- source: s13073-025-01519-4.pdf; backend: pymupdf4llm; pages: all -->
# s13073-025-01519-4

Chia _et al. Genome Medicine  (2025) 17:92_ https://doi.org/10.1186/s13073-025-01519-4 

Genome Medicine 

## **RESEARCH** 

**Open Access** 

# Single-nucleus transcriptomics reveals a distinct microglial state and increased MSR1mediated phagocytosis as common features across dementia subtypes 

Sook-Yoong Chia<sup>1†</sup> , Mengwei Li<sup>5†</sup> , Zhihong Li<sup>1,4†</sup> , Haitao Tu<sup>1</sup> , Jolene Wei Ling Lee<sup>1</sup> , Lifeng Qiu<sup>1</sup> , Jingjing Ling<sup>6</sup> , Richard Reynolds<sup>7,8</sup> , Salvatore Albani<sup>9,10</sup> , Eng-King Tan<sup>2,3,4</sup> , Adeline Su Lyn Ng<sup>2,4,8</sup> , Jinmiao Chen<sup>5,11,12*</sup> and Li Zeng<sup>1,4,8*</sup> 

### **Abstract** 

**Background** Alzheimer’s disease (AD), dementia with Lewy bodies (DLB), and Parkinson’s disease dementia (PDD) collectively represent the majority of dementia cases worldwide. While these subtypes share clinical, genetic, and pathological features, their transcriptomic similarities and differences remain poorly understood. 

**Methods** We applied single-nucleus RNA-sequencing (snRNA-seq) to prefrontal cortex samples from individuals with non-cognitive impairment control (NCI), and dementia subtypes (AD, DLB, and PDD) to investigate cell typespecific gene expression patterns and pathways underlying pathological similarities and differences across dementia subtypes. SnRNA-seq findings were validated through RNAscope, immunohistochemistry, and additional biochemical analyses in human tissues and cellular models. 

**Results** SnRNA-seq analysis revealed elevated microglial proportions across all dementia subtypes compared to NCI. Further analysis of cell type-specific transcriptomes identified overlapping differentially expressed genes (DEGs) between microglia and oligodendrocytes across all dementia subtypes. While AD showed molecular similarities to NCI, PDD and DLB were clustered more closely together, sharing a greater number of DEGs and related pathways, predominantly associated with microglia. Investigation of interactions between microglia and oligodendrocytes revealed a distinct microglial state in all dementia subtypes. _MSR1_ , a gene encoding a scavenger receptor, was upregulated in microglia across all dementia subtypes, along with its associated gene _HSPA1A_ in oligodendrocytes. RNAscope supported the potential interaction between microglia and oligodendrocytes, where these cells were in closer proximity to each other in human cortical tissues of PDD compared to NCI. _MSR1_ expression was significantly increased in cortical primary microglia from PD mice compared with non-transgenic (NTg) mice. Additionally, the expression of myelin-associated genes ( _MBP_ , _MOBP_ , and _PLP1_ ) was significantly upregulated in PD microglia 

†Sook-Yoong Chia, Mengwei Li and Zhihong Li contributed equally to this work. 

> *Correspondence: Jinmiao Chen chen_jinmiao@bii.a-star.edu.sg Li Zeng Li_Zeng@nni.com.sg Full list of author information is available at the end of the article 



> © The Author(s) 2025, corrected publication 2025. **Open Access** This article is licensed under a Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License, which permits any non-commercial use, sharing, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons licence, and indicate if you modified the licensed material. You do not have permission under this licence to share adapted material derived from this article or parts of it. The images or other third party material in this article are included in the article’s Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included in the article’s Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a copy of this licence, visit http:// creat iveco mmons. org/ licen ses/ by- nc- nd/4. 0/. 

Chia _et al. Genome Medicine  (2025) 17:92_ 

Page 2 of 22 

compared to NTg, supporting the presence of the distinct microglia. Furthermore, MSR1-positive microglia colocalised with MBP in cortical tissue of PDD patients, suggesting a functional role of MSR1 in myelin debris clearance. Overexpression of _MSR1_ in microglial cells enhanced their phagocytic activity toward myelin, and reciprocally, myelin treatment upregulated MSR1 protein levels, indicating enhanced MSR1-mediated myelin phagocytosis. **Conclusions** Our findings provide novel insights into the cell type-specific role of microglial _MSR1_ in AD, DLB, and PDD, linking its increased phagocytic capacity to myelin defects as a common feature of neurodegenerative dementias. 

**Keywords** Alzheimer’s disease, Parkinson’s disease dementia, Dementia with Lewy bodies, Single-nucleus RNAsequencing, Microglia, Macrophage scavenger receptor 1 ( _MSR1_ ), Myelin, Phagocytosis 

### **Background** 

Dementia is a condition characterised by a significant decline in cognitive abilities, impairing a person’s ability to perform daily tasks, work, or engage in social activities compared to their previous level of functioning. According to a World Health Organization (WHO) report in 2022, approximately 55.2 million people were living with dementia worldwide. Currently, dementia ranks as the seventh most common cause of death and poses a significant burden in terms of disability and dependency among the elderly population. Alzheimer’s disease (AD) is the most prevalent form of neurodegenerative dementia, followed by Lewy body dementia (LBD), which encompasses both dementia with Lewy bodies (DLB) and Parkinson’s disease dementia (PDD) [1]. 

AD is pathologically characterised by the widespread presence of amyloid beta (Aβ) plaques and tau neurofibrillary tangles [2, 3]. Genetic risk factors for AD include apolipoprotein E ( _APOE_ ), with the ε4 allele being the main genetic risk factor for late-onset AD [4]. Mutations in amyloid precursor protein ( _APP_ ), presenilin 1 ( _PSEN1_ ), and presenilin 2 ( _PSEN2_ ) are associated with early-onset AD [5]. Both PDD and DLB are associated with Lewy body pathology, characterised by the accumulation of misfolded alpha-synuclein (α-Syn) in the presence of Lewy bodies (LBs) and Lewy neurites (LNs) [6, 7]. Some patients with PDD and DLB exhibit varying degrees of amyloid plaque and tau tangle pathology, while some AD patients may also present with LBs [7, 8]. Clinically, PDD and DLB share core diagnostic features, but they can be distinguished by the “one-year rule”, which pertains to the relative temporal onset of cognitive versus motor symptoms [9]. Genetic risk factors for PDD overlap with those of Parkinson’s disease, such as mutations in alpha-synuclein ( _SNCA_ ) [10], _APOE4_ [11, 12], and leucine-rich repeat kinase 2 ( _LRRK2_ ) [13]. For DLB, genetic risk factors include mutations in _SNCA_ [14], _APOE4_ [15], and glucocerebrosidase ( _GBA_ ) [16]. _APOE4_ is a common genetic risk shared across dementia subtypes, being the strongest known risk factor for AD and occurring at a higher frequency in DLB than in PDD [17]. 

Despite shared features across these dementia subtypes, differences in the extent of co-pathology, genetic risk variants, and the progression of pathological hallmarks contribute to the distinct diagnoses of AD, PDD, and DLB. These overlapping features complicate the understanding of their underlying pathophysiology, necessitating further research to elucidate their similarities and differences. 

Microglia, as the resident immune cells in the central nervous system (CNS), are pivotal in maintaining CNS homeostasis and neuronal circuitry integrity through the clearance of damaged or unnecessary neurons, synapses, and cell debris [18, 19]. Microglia exhibit a pronounced phagocytic capacity underpinned by a diverse array of receptors, including Toll-like receptors (TLRs), Tyro3/ Axl/MerTK (TAM) receptors, CD14, scavenger receptors, and triggering receptor expressed on myeloid cells 2 (TREM2) [20–22]. In AD, TREM2 is a well-characterised receptor expressed on microglia, which activates a disease-associated microglia phenotype that limits the propagation of Aβ and tau via a phagocytic mechanism [23, 24]. Moreover, microglial receptors such as TLR2, TLR4, CD36, and P2X7 have been implicated in mediating microglial activation in response to α-Syn, thereby boosting α-Syn clearance through enhanced microglial phagocytosis in PD [25–28]. Microglia are also recognised for their ability to engulf myelin debris, a process regulated by multiple receptors, such as TREM2, Mer tyrosine kinase (MerTK), and scavenger receptors [29]. A growing number of studies have highlighted the role of microglia in myelin phagocytosis during developmental myelination and in multiple sclerosis [30, 31]. However, the involvement of microglia in receptor-regulated myelin clearance in AD, DLB, and PDD remains unclear. 

Macrophage scavenger receptor 1 (MSR1) belongs to the scavenger receptor family and is implicated in various pathophysiological processes, including atherosclerosis, AD, neuroinflammation, and cancer [32]. It is primarily expressed in phagocytes such as macrophages, microglia, and monocytes [33, 34]. MSR1 can bind to various ligands such as soluble and fibrillar Aβ [35, 36], APOE [37], α-Syn [38], and heat 

Chia _et al. Genome Medicine  (2025) 17:92_ 

Page 3 of 22 

shock proteins [39, 40]. Numerous studies have demonstrated elevated _MSR1_ expression in transgenic AD mice [41, 42] and its role in facilitating Aβ clearance through microglial phagocytosis, which is beneficial in reducing the accumulation of Aβ plaques [43]. However, sustained activation of microglia during this process can lead to chronic neuroinflammation, characterised by the production of nitric oxide and reactive oxygen species, ultimately posing detrimental effects on neuronal health [35, 36]. Research on the role of MSR1 in myelin phagocytosis has predominantly focused on MS pathology, showing the involvement of MSR1 in the early uptake of myelin by microglia and attenuated demyelination after _MSR1_ knockout in the experimental autoimmune encephalomyelitis model [45]. The exact function of microglial MSR1 in myelin phagocytosis within AD remains unclear. Moreover, given the multi-ligand nature of MSR1 and the shared pathological features in dementia, it is hypothesised that MSR1 might contribute to DLB and PDD by mediating microglial phagocytosis. 

To elucidate the differences and similarities among various types of dementia, we applied single-nucleus RNA-sequencing (snRNA-seq) to compare transcriptomes obtained from the postmortem prefrontal cortex of patients diagnosed with AD, as well as from the two primary subtypes of LBD: PDD and DLB. Our analysis revealed a dynamic interaction between microglia and oligodendrocytes, leading to the identification of a distinct microglial state, characterised by a high number of myelin transcripts. To enhance the robustness of our findings, we performed a comparative analysis between our dataset and previously published data, which yielded consistent results. Next, we demonstrated that _MSR1_ was one of the most significantly upregulated DEGs in microglial clusters across all dementia subtypes. We further experimentally validated its expression changes in cortical tissues from both human and mouse models of PD. Furthermore, we identified evidence of cell interactions between microglia and oligodendrocytes through transcriptomics, as well as colocalisation of MSR1-positive microglia with myelin proteins in the cortex of PDD patients. In parallel, microglia isolated from PD mouse models exhibited increased expression of both _MSR1_ and myelin-related transcripts. Lastly, overexpression of microglial _MSR1_ promoted myelin uptake, and exposure to myelin debris induced a subsequent elevation in microglial MSR1 level. Overall, our study sheds light on the intricate interplay between microglia and oligodendrocytes, offering valuable insights into the role of _MSR1_ in mediating myelin phagocytosis in dementia. 

### **Methods** 

#### **Postmortem human prefrontal cortical tissues** 

Postmortem human brain samples were obtained from the Parkinson’s UK Brain Bank, Division of Neuroscience, Imperial College London, as previously described [46]. Postmortem prefrontal cortical tissues from 6 individuals with DLB (three males and three females), 6 individuals with PDD (three males and three females), 4 individuals with AD (one male and three females), and 4 age-matched healthy non-cognitive impairment controls (NCI, two males and two females), whose ages ranged from 73 to 92, were analysed by snRNA-seq. The complete sample metadata is provided in Additional file 1: Table S1. The human prefrontal cortex samples included both white matter and grey matter from the middle frontal gyrus region. All tissues were obtained via a prospective donor scheme with fully informed written consent, and their collection was approved by the UK Human Tissue Authority (Approval Number 18/WA/0238). All methods and protocols used in this study were performed in accordance with institutional and relevant ethical guidelines and regulations. The cause of death, clinical diagnosis, and pathological features of each patient were carefully examined by clinicians and pathologists. The neuropathological diagnoses of the cases, including Braak stage, Thal score, CERAD score, Lewy body stage, and co-pathology, are provided in Additional file 1:Table S3. This study was also approved by the Institutional Review Board of the National Neuroscience Institute of Singapore. 

#### **Animals** 

Mutation in the _LRRK2-G2019S_ variant is a known risk factor for Parkinson’s disease. Mice harbouring transgenes encoding the human mutant _LRRK2-G2019S_ were utilised in accordance with our previously published papers [47–49]. Mice hemizygous for the C57BL/6J bacterial artificial chromosome (BAC) _LRRK2-G2019S_ transgene were obtained from The Jackson Laboratory (#012467). In this model, the kinase is driven by the human _LRRK2_ promoter/enhancer regions on the BAC transgene. Animal care and experimental procedures were conducted in accordance with institutional guidelines and were approved by the Institutional Animal Care and Use Committee Animal Use Protocol (IACUC AUP #19,113 and #25,006) of NTU-LKCMedicine. The 15–17-month-old PD mice and age-matched non-transgenic (NTg) mice used in this study were littermates to ensure genetic consistency across groups. The mice were housed in a pathogen-free facility under a 12-h light/dark cycle with ad libitum access to food and water. 

Chia _et al. Genome Medicine  (2025) 17:92_ 

Page 4 of 22 

#### **Nuclei isolation from frozen human postmortem brain tissues** 

Nuclei were isolated from frozen postmortem tissues as previously described with modifications [44]. The tissues were homogenised in chilled lysis buffer (10 mM Tris, 10 mM NaCl, 3 mM  MgCl2, 0.05% NP40) using a glass Dounce homogeniser, with 10 loose pestle strokes, followed by 5 tight pestle strokes. The homogenates were filtered through a 40-μm strainer and centrifuged for 5 min at 500 × _g_ , 4 °C to pellet the nuclear fraction. The pellet was then resuspended in 10 ml of wash buffer (5% BSA, 40 units/ml Protector RNase inhibitor in 0.5 × PBS) and centrifuged for 5 min at 500 × _g_ , 4 °C. The pellet was then resuspended in 1 ml wash buffer, mixed with an equal volume of 50% OptiPrep solution, and layered on top of 2 ml of 29% OptiPrep solution. The nuclei were separated by centrifugation at 1000 × _g_ for 30 min at 4 °C. The nuclear pellet was washed three times with wash buffer (2% BSA, 40 units/ml Protector RNase inhibitor in 0.5 × PBS) and subsequently resuspended in 500 μl wash buffer to yield a clean singlenucleus suspension. For quantification, the collected nuclei were stained with DAPI and counted with Countess II Automated Cell Counter (Life Technologies). 

#### **SnRNA‑seq library preparation** 

An estimated 10,000 human nuclei were processed using the Chromium Single Cell 3 ′ v3 Gene Expression Reagent Kits, following the manufacturer’s instructions (10 × Genomics). The generated snRNA-seq libraries were sequenced using an Illumina HiSeq 4000 at NovogeneAIT Genomics Singapore Pte Ltd. 

#### **SnRNA‑seq data processing** 

Preprocessing, including debarcoding and unique molecular identifier (UMI) counting, was performed with Cell Ranger version 3.1.0 (10 × Genomics). For each sample, the UMI count file was read by Seurat (version 4.1.0) in R and then subjected to sample-wise quality control. Quality control included assessing the feature number, UMI number, and mitochondrial gene percentage. Potential doublets were identified and removed using the “scDblFinder” and “DoubletFinder” packages [107]. A total of 2000 variable features in the RNA assay of each sample were identified using the “vst” method in the Seurat package. Data integration was performed using the scVI method with 5000 common feature genes across all samples [108]. The 50 latent dimensions output by scVI were utilised for Uniform Manifold Approximation and Projection (UMAP) analysis, followed by clustering. For downstream analysis, the data were normalised using either 

“log normalisation” or “sctransform”, depending on the specific analysis being performed. 

#### **Cell type annotation** 

The cell types of each cluster were predicted using the CELLiD method, which is available within the DISCO database. In essence, the average gene expression profile of each cluster was compared with reference data in the DISCO database, and the most analogous cell type was assigned as the predicted cell type. Differentially expressed genes (DEGs) for each cluster were determined using the’FindAllMarkers’function within the Seurat package. Manual cell type annotation was performed based on the results of the automated annotation and the identified DEGs serving as marker genes. 

#### **Identification of phenotype‑related DEGs** 

To identify phenotype-related DEGs, such as AD-specific DEGs in microglia, we evaluated two different approaches: 

- Method 1: The"FindAllMarkers"function from the Seurat package was used with the MAST method for DEG identification between disease and control groups within specific cell types. MAST accounts for the fraction of genes expressed and allows the inclusion of covariates. In our analysis, sex and sample were included as covariates to mitigate the influence of nuclei correlation within samples. DEGs were considered significant if they had an adjusted _p_ -value (BH method) < 0.01. 

- Method 2: Pseudo-bulk data were generated for each cell type in each sample, and DESeq2 was used to identify phenotype-specific DEGs. Sex was included as a covariate in the model, and default parameters were used. Due to the limited sample size, we applied a soft threshold for DEG filtering, using a _p_ -value < 0.05. 

We compared the results of the two methods and observed substantial overlap between the identified DEGs (Additional file 2:Fig. S4). However, due to the limited sample size, DESeq2 identified significantly fewer DEGs compared to MAST. For downstream analysis, we included all DEGs identified by DESeq2 and any DEGs identified by MAST with an absolute logFC greater than 1 to ensure robustness. 

#### **GO and KEGG pathway enrichment** 

Gene set enrichment analyses were performed by the “enrichGO” and “enrichKEGG” functions provided by the “ClusterProfiler” R package using DEG lists. For “enrichKEGG”, gene symbols were first converted to 

Chia _et al. Genome Medicine  (2025) 17:92_ 

Page 5 of 22 

Entrez IDs using the “bitr” function provided by ClusterProfiler. The enrichment results were visualised through either the"treeplot"or"dotplot"functions in the"enrichplot"R package. 

#### **Gene set scoring** 

In certain analyses, including identification of cell types and signalling pathways, we calculated scores for specific gene sets using the"AddModuleScore"function within the Seurat package, using default parameters. 

#### **Cell–cell interactions** 

CellChat was used to identify cell-to-cell interactions in our dataset. Microglia and oligodendrocytes were divided based on disease types (NCI, AD, DLB, or PDD) and were analysed separately. The quantity of interactions and the cumulative weights assigned to these interactions were used for visualisation. 

#### **Plasmid construction** 

The human _MSR1_ plasmid was generously provided by Associate Professor Wang Penghua’s laboratory [45]. To generate a GFP-expressing construct, the human _MSR1_ gene was amplified by PCR and then inserted into the pEGFP-N1 vector (Promega). A 98-bp HA-P2A DNA sequence was amplified by overlapping PCR and inserted into the BamHI and AgeI sites between _MSR1_ and EGFP, which was in frame with the HA-P2A coding sequence. The obtained pEGFP-N1- _MSR1_ -HAP2A-EGFP plasmid expresses the _MSR1_ ::HAP2A::EGFP cassette, which will be cleaved into the _MSR1_ :HA and EGFP proteins at the self-cleaving 2 A peptide. The expression of _MSR1_ is not influenced by the cellular localisation of EGFP in the cells. The sequence of the resulting plasmid was confirmed by Sanger sequencing. 

#### **Myelin isolation** 

Myelin was isolated from adult mouse brains using a sucrose gradient as previously described [50]. The mice were euthanized by carbon dioxide  (CO2). Mouse brain tissues were homogenised with a glass Dounce homogeniser, with 5 strokes of the loose pestle and 5 strokes of the tight pestle in cold TrisCl buffer (20 mM TrisCl, 2 mM  Na2EDTA, 1 mM dithiothreitol, protease inhibitors, pH 7.4), and resuspended in 0.32 M Tris-buffered sucrose. The brain homogenate in 0.32 M sucrose was then layered on top of a 0.83 M sucrose gradient in an ultracentrifugation tube and ultracentrifuged for 30 min at 75,000 × _g_ , 4 °C. The interface between 0.32 M and 0.83 M layers (myelin) was collected, subjected to osmotic shock (TrisCl buffer) twice, and centrifuged for 10 min at 12,000 × _g_ , 4 °C. The obtained crude myelin pellet was resuspended in 0.30 M sucrose solution, layered on top of 

a 0.83 M sucrose gradient in an ultracentrifugation tube and ultracentrifuged for 30 min at 75,000 × _g_ , 4 °C. The interface between the 0.32 M and 0.83 M layers (purified myelin) was collected, and its concentration was measured using the RC-DC Protein Assay (Bio-Rad). The purified myelin was frozen at − 80 °C until further processing. Before use, myelin was labelled with pHrodo (Thermo Fisher). 

#### **Treatment with human Aβ peptide, human α‑Syn preformed fibril (Pff), and myelin protein** 

Human microglial HMC3 cells were maintained in DMEM/F12 medium supplemented with 10% FBS, 1% GlutaMAX and 1% penicillin/streptomycin under standard culture conditions (95% relative humidity with 5% CO2 at 37 °C). The cells were treated with (1) 10 μM Aβ (Anaspec), (2) 10 μg/ml α-Syn Pff (StressMarq), (3) a combination of 5 μM Aβ and 5 μg/ml α-Syn Pff, and (4) 20 μg/ml myelin protein for 24 h. Following incubation, the cells were harvested for further analysis. 

#### **In vitro phagocytosis assay** 

The human microglial HMC3 cells were transfected with the _MSR1_ plasmid or an empty vector using the Lipofectamine LTX Kit (Thermo Fisher) for 48 h, followed by treatment with 20 μg of pHrodo-labelled myelin for 6 h. After incubation, the cells were imaged using a confocal microscope. 

#### **Isolation of primary murine microglia** 

Adult male _LRRK2-G2019S_ PD mice (15–17 months old) and age-matched NTg mice were used for primary microglia isolation following an established protocol [51] with modifications. The mice were anaesthetised via intraperitoneal (i.p.) injection of a ketamine/xylazine and transcardially perfused with ice-cold PBS. Whole brains were harvested, and cortical tissues were dissected, finely minced and digested in 5 ml of Collagenase A (2 mg/ml, Sigma) at 37 °C for 15 min. The tissues were dissociated by pipetting up and down 20 times with a 5-ml serological pipette, and this step was repeated three times. The homogenates were then filtered through a 70-μm cell strainer to remove clumps. Debris was removed using a debris removal solution (Miltenyi Biotec) followed by treatment with a red blood cell removal solution (Miltenyi Biotec). Microglia were then isolated through magnetic sorting using _CD11b_ microbeads (Miltenyi Biotec). 

The isolated CD11b-positive microglia were cultured in adult glial medium supplemented with macrophage colony-stimulating factor (MCSF; 100 ng/ml; Peprotech) and granulocyte–macrophage colony-stimulating factor (GM-CSF; 50 ng/ml; Peprotech) for 5 days. On day 5, the microglia were fixed and subjected to immunostaining 

Chia _et al. Genome Medicine  (2025) 17:92_ 

Page 6 of 22 

with antibodies against microglial markers (CD11b, IBA1, CD68, and TMEM119) as well as neuronal markers (NeuN and MAP2) to assess the purity of the isolated microglia. 

#### **RNAscope multiplex in situ hybridisation** 

The RNAscope assay was used to simultaneously detect the expression of human _ITGAM_ , _PTPRC_ , _MBP_ , and _PLP1_ in FFPE sections of cortical tissues. The RNAscope probes used included Hs- _ITGAM_ , Hs- _PTPRC_ -C2, Hs- _PLP1_ -C3, and Hs- _MBP_ -C4, along with the RNAscope 4-Plex Negative Probe, all obtained from Advanced Cell Diagnostics (ACD). TSA Vivid fluorophores 520, 570, and 650 (ACD) and Opal 620 (Akoya Biosciences) were used for probe signal detection. DAPI was used to stain nuclei. Sample pretreatment, probe hybridisation, and signal amplification were carried out according to the manufacturer’s protocol (Multiplex Fluorescent Reagent v2 Kit, ACD). Slides were mounted with ProLong<sup>™</sup> Gold Antifade Mountant (Invitrogen). Fluorescent signals were captured using a Vectra slide scanner. 

#### **RT‑qPCR** 

Total RNA was extracted from cells using an RNeasy Mini Kit (Qiagen) and reverse-transcribed with an iScript<sup>™</sup> cDNA Synthesis Kit (Bio-Rad). The generated cDNA was subjected to RT-qPCR using All-in-One<sup>™</sup> qPCR Mix (GeneCopoeia). _β-actin_ was used as a reference gene for mRNA expression normalisation. The relative expression of each gene was calculated using the  2<sup>−ΔΔCT</sup> method relative to _β-actin_ expression. The primers used for RT-qPCR are listed in Additional file 1: Table S4. 

#### **Western blotting** 

Proteins were extracted from cells using RIPA lysis buffer supplemented with a protease inhibitor cocktail and a phosphatase inhibitor cocktail (MedChemExpress). Protein concentrations were measured using an RC DC<sup>™</sup> Protein Assay Kit II (Bio-Rad). A total of 20 μg of protein lysates was separated by SDS-PAGE and then transferred to polyvinylidene fluoride (PVDF) membranes (0.45 μm pore size, Millipore). The membranes were blocked with 5% milk in Tris-buffered saline with Tween 20 (TBST) for 1 h at room temperature and incubated with a 1:1000 dilution of primary antibodies (rabbit anti-MSR1, Invitrogen; mouse anti-β-actin, Santa Cruz) overnight at 4 °C on a rotating shaker. The membranes were then washed with TBST, followed by incubation with horseradish peroxidase (HRP)-conjugated secondary antibody (1:3000, Cell Signalling Technology). The protein bands were visualised using the Pierce<sup>™</sup> ECL Western Blotting Substrate (Thermo Fisher) and imaged with the Bio-Rad ChemiDoc 

Imaging System. Band intensities were quantified using ImageJ software. 

#### **Immunohistochemistry** 

Slides of NCI and PDD cortical brain tissue sections were deparaffinised at 60 °C, followed by incubation in xylene (100%, twice) and a 1:1 mixture of xylene and isopropanol (once) for 10 min each. The slides were rehydrated in a descending ethanol series. This was followed by incubation in acidic antigen retrieval solution (pH 6.0) for 5 min and boiling for 10 min. The samples were cooled for 20 min and washed in distilled water for 1 min before subsequent permeabilisation in 0.1% Triton X-100 in PBS. Next, slides were incubated overnight at 4 °C with a 1:200 dilutions of primary antibodies (rabbit anti-MSR1, Invitrogen; rat anti-MBP, Merck Millipore; mouse antiIBA1, Invitrogen; mouse anti-TMEM119, Cell Signalling Technology; mouse anti-CD11b, Bio-Rad; mouse anti-CD68, Bio-Rad; mouse anti-NeuN, Merck Millipore; chicken anti-MAP2, Novus Biologicals). After three washes with 1 × PBS, the samples were incubated with secondary antibodies (1:400, Alexa Fluor 488/555/647 goat anti-rabbit/mouse/rat/chicken, Invitrogen) for 2 h at room temperature. DAPI (Sigma) was used to counterstain the nuclei. Finally, the slides were washed, dried, and mounted using Hydromount Aqueous Nonfluorescing Mounting Medium (National Diagnostics), followed by imaging using a confocal microscope (FV3000 Olympus) at × 40 magnification. 

#### **Statistical analyses** 

For each experiment, at least three independent measurements were conducted. All statistical analyses were performed using GraphPad Prism 8 software. Data are presented as mean ± SEM for all statistical analyses. For two-group comparisons, Student’s _t_ test was used. For multiple group comparisons under one experimental condition, one-way ANOVA with Tukey’s post hoc test was used to compare the differences between groups. For multiple group comparisons under two experimental conditions, two-way ANOVA with Tukey’s post hoc test was used. The statistical significance levels were set at * _p_ < 0.05, ** _p_ < 0.01, and *** _p_ < 0.001. 

### **Results** 

#### **SnRNA‑seq transcriptomics revealed transcriptional profiles in AD, DLB, and PDD** 

To explore the disease-related cellular and molecular profiles associated with the dementia subtypes (AD, DLB, and PDD), we conducted single-nucleus RNAsequencing (snRNA-seq) on postmortem prefrontal cortex tissue samples from 20 individuals obtained from Parkinson’s UK Brain Bank using the 10 × Genomics 

Chia _et al. Genome Medicine  (2025) 17:92_ 

Page 7 of 22 



<!-- Start of picture text -->
a<br>Prefrontal cortex Nuclei 10x snRNA-seq Data Analysis Experimental<br>— Oe<br>4NCI Suspension *°| € oate a Validation<br>6PDD ey = sa 38<br>b Cell type c<br>pend Ependymal<br>10 eeMiter Endothelialpendym: oo eo (%) Exp.+ 25<br>icroal © 50<br>:<br>% Microglia ee 3%<br>a cay Astrocyte eo 00<br>a! is iron We<br>ZH» EC Oligo eo Ave. Exp.<br>a a 2.0<br>ne _ orc eo 18<br>Ce MY, Boia 08<br>a G Oo! IntNeuronj@ @e@ 25<br>—at “See/ ExtNeuron@e@<br>es TronasksQroy orocerecOEONNTOere eeeox cae33<br>=o 5 0 5 10 BSR9g Ar2  bZ0CB8NCESoe" Bks“BO<br>UMAP_1 3 ge<br>fe] &<br>d e Microglia<br>ae<br>eS<br>Group oe Group oo] © 0.057<br>OligoExt.NeuronIntNeuron 0.6. | ADDLBNel 3 ;| : :<br>Astrocyte PDD B 0.06<br>EpendyEC 04 t<br>Microgliope’ 0.03 Ed:<br>SS ee sll al al aol 02 eA<br>eaese5cqggggagaaag i :<br>z2<zz2z2<fafahaaa 0 NCI AD DLB PDD<br><!-- End of picture text -->

**Fig. 1** SnRNA-seq revealed an increase in microglial proportion in AD, DLB, and PDD. **a** Schematic diagram of experimental design. **b** Unbiased UMAP projection of 90,733 single nuclei, showing 8 major cell clusters. Each dot represents a single nucleus, colour-coded by cell type. **c** Dot plot showing the expression of specific marker genes for the 8 cell clusters. Dot size reflects the percentage of cells expressing each gene within the cluster, while colour represents average log-normalised gene expression. Marker genes were ordered to highlight the differences between cell types. **d** Unsupervised hierarchical clustering of samples (nuclei number > 200) based on cell type proportions. **e** Box plots showing microglial composition among NCI, AD, DLB and PDD groups 

platform (Fig. 1a). Our study cohorts comprised 4 individuals with AD, 6 with DLB, 6 with PDD, and 4 agematched NCI. There were no significant age differences among the dementia subtypes and NCI (Additional file 1:Table S2). Following quality filtering and doublet removal, 87,470 high-quality nuclei were retained and integrated. Unsupervised clustering and marker gene 

identification revealed 8 major cell types (Fig. 1b,c): excitatory neurons expressed _SYT1_ and _CBLN2_ (20%), inhibitory neurons expressed _SYT1_ and _GRIP1_ (22%), oligodendrocytes expressed _ST18_ (37%), oligodendrocyte precursor cells expressed _PCDH15_ (OPCs, 4%), astrocytes expressed _SLC1A2_ (10%), microglia expressed _DOCK8_ (4%), endothelial cells expressed 

Chia _et al. Genome Medicine  (2025) 17:92_ 

Page 8 of 22 

_FLT1_ (1%), and ependymal cells expressed _CFAP54_ (1%) (Additional file 2: Fig.S1). 

Subsequently, we assessed changes in cell type composition across the dementia subtypes. For each sample, we calculated the percentage of each cell type, with all samples processed in the same batch and underwent the same protocols to ensure comparability. The results showed varying percentages of cell clusters associated with NCI, AD, DLB, and PDD (Additional file 2: Fig. S2). Unsupervised hierarchical clustering of samples (nuclei number > 200) based on cell type proportions revealed two major patterns (Fig. 1d). NCI and AD exhibited similar cellular compositions, suggesting that AD-related cellular alterations may be more subtle or cell type-specific in the prefrontal cortex. In contrast, PDD and DLB clustered more closely together, indicating a greater overlap in their cellular composition, which is consistent with their shared pathological and clinical features, such as α-Syn aggregation and neurodegenerative changes in the basal ganglia and cortex. 

A detailed examination of cell type proportions across disease groups (Additional file 2: Fig. S3a) revealed distinct alterations in specific cell populations. Notably, microglial proportions were elevated across all dementia subtypes compared to NCI, reinforcing the role of microglia in neurodegeneration (Fig. 1e). This observation aligns with previous findings suggesting that microglial activation contributes to neuroinflammation and disease progression in neurodegenerative disorders. Additionally, excitatory neurons were reduced across all three dementia subtypes, with the most pronounced decrease observed in DLB, whereas inhibitory neurons were more abundant in DLB and PDD. Other cell types exhibited relatively minor changes in proportion. These findings highlight the distinct cellular landscape associated with each dementia subtype and provide insights into diseasespecific alterations in brain cell populations. 

In addition, we performed a more refined annotation of neuronal cells using the BICCN atlas along with additional reference datasets. This analysis identified 10 

neuronal subclusters: four inhibitory neuron subclusters (VIP IN, SV2C IN, PVALB IN, and SST IN) and six excitatory neuron subclusters (L2/3 EN, L4 EN, L4/5 EN, L5/6 EN, L5/6-CC EN, and L6 EN). We subsequently examined the composition of these subclusters across different dementia subtypes (Additional file 2: Fig. S3h–r). NCI and AD displayed similar overall neuronal compositions, whereas PDD and DLB cases were more similar to each other. Specifically, NCI and AD exhibited a higher proportion of lower-layer excitatory neurons. Among inhibitory neurons, SST IN and SV2C IN were specifically enriched in PDD and DLB, suggesting subcluster-specific vulnerabilities in these dementia subtypes. 

#### **SnRNA‑seq revealed greater transcriptomic similarities between DLB and PDD** 

We next performed differential expression analysis for each cell type, comparing each dementia subtype with NCI. To ensure the robustness and reliability of the identified DEGs, we applied two different DEG identification methods and implemented stringent filtering criteria, as described in the “Methods” section. This approach minimised potential false positives and ensured that only high-confidence DEGs were retained for further analysis. The number of identified DEGs varied across the dementia subtypes, with 48 DEGs detected in AD, the majority of which (37 DEGs, 77%) were associated with astrocytes and oligodendrocytes (Additional file 2: Fig. S4-5). In contrast, DLB and PDD exhibited substantially higher numbers of DEGs, with 684 and 478 DEGs, respectively, the majority of which were identified in inhibitory neurons (Fig. 2a,b). Next, we investigated the top 50 most frequently occurring DEGs among all comparisons to identify shared dysregulated genes and pathways associated with dementia. Twenty seven of the top 50 DEGs exhibited consistent fold change directions. For example, _HSPA1A_ , a gene from the heat shock protein family, consistently showed higher expression in PDD and DLB, likely reflecting the stressful environment inherent in dementia. In contrast, the remaining 23 common 

(See figure on next page.) 

**Fig. 2** Cell type-specific transcriptomic profiling demonstrated shared DEGs between microglia and oligodendrocytes across dementia subtypes. **a** Heatmap and bar plot displaying the number of upregulated (right panel) and downregulated (left panel) DEGs  (log2 FC > 1, FDR < 0.01) across the eight major cell types in AD, DLB, and PDD. The colour intensity within each cell type represents the abundance of DEGs identified in that specific cell type when comparing dementia subtypes to NCI. **b** Venn diagrams illustrating the overlap of DEGs shared among the three dementia subtypes compared to NCI, as well as the unique DEGs specific to each subtype. **c** Heatmap showing the  log2 FC of the most significantly upregulated (red) or downregulated (blue) DEGs shared across the three dementia subtypes for each cell type. **d** Heatmaps showing hierarchical clustering of samples based on the expression of DEGs across selected cell types when comparing AD, DLB, or PDD to NCI. Each column represents a DEG identified in a specific cell type, and each row corresponds to a sample. Only cell types with significant DEGs are shown. The clustering highlights the separation between disease and control samples based on cell type-specific transcriptional changes. Cell type annotations are indicated by the colour bar below each heatmap. **e** Clustering of shared pathway enrichments using the DEGs identified from each cell type in DLB and PDD through Gene Ontology (GO) term analysis 

Chia _et al. Genome Medicine  (2025) 17:92_ 

Page 9 of 22 



<!-- Start of picture text -->
a os b c i} =<br>s° we100 AD DLB a U a . "| oe<br>: 7 a: BOS =e Oligo<br>EC oO L \ | — ee<br>E .<br>X.Neuron wt —_ =—<br>Int.NInt.Neuron — ore<br>Microglia Negative<br>ee : "°<br>Sia<br>onPC i60 PDD Sit I Shige<br>3839; ag298g@aQa0 a 0 PeeZe SSE G00 eeReaoge.  oe. °i<br>. a ee * ne a*<br>d ‘AD vs NCI DLB vs NCI PDD vs NCI<br>pa,be ee<br>| NCL2 I 1 Con type Sahih<br>(4Pium| DN |Hise.oi cen type sit a“|ih i| mifoue.«DLB_1ce btCl,il NdAAi] Ieee:1<br>Ly oe | Wy es a dk<br>esHess | — atAg A iy SE! H dig M e rse Lp TaluePe<br>0 wi wes " er<br>ee ie ; No u?la aTun neti4 8<br>hth<br>~ Me_<br>[Mexneuron fi ntNeuron morc wo a von . “<br>e<br>8 ry 8 = Forebrain development = : « Risers<br>e @ = Regulation of neurogenesis, jevelopment<br>- ' Oe com<br>e @ = Regs onogeness<br>[eae cg on<br>2 ic growth Gene ratio<br>aa TEa fo)<br>x ashe oseSe Q os<br>: easeaebaie aaa_ Reale hare 2te<br>fers faites*<br>= Homophilic cellclotadhesion een<br>=<br>5 ‘q Sane te ascenily<br>og °ge eee= Regulation<br>io<br>8 7 Syyapse assembiy ° " “<br>8, . Regulation ofof lipid synapselocalisaticorganisatic ba<br>e r Bolan ling faneport ‘0<br>i Es<br>sepO3  esa:+ secretes  ERE aaa ponponetr<br>S'S See<br>3 aecree<br>© Oe 00: oe cia "<br>q aces  angmembrane wanspor<br>i = Nast tsp<br>ete om my<br>F eee ener eae pein<br>Poor<br>|: - Bbbere-recate aap<br>et rear aetar<br>a 9 Ee ms<br>g28hae8<br>22782278<br>DLB PDD<br><!-- End of picture text -->

**Fig. 2** (See legend on previous page.) 

Chia _et al. Genome Medicine  (2025) 17:92_ 

Page 10 of 22 

DEGs demonstrated divergent fold change directions across different dementia subtypes or cell types, suggesting their multifaceted roles in disease pathology (Fig. 2c). Interestingly, we discovered significant overlapping DEGs between the microglial and oligodendrocyte clusters, suggesting a conserved functional crosstalk between the two cell types in dementia (Fig. 2c). Additionally, a comparison of AD-associated DEGs with two previous studies [52, 53] revealed a 65% overlap (Additional file 2: Fig. S6 and Additional file 1: Table S10), supporting the reproducibility and relevance of our findings. 

Clustering based on phenotype-related DEGs in each dementia subtype highlighted the segregation of disease groups according to their transcriptional profiles, demonstrating the accuracy and stability of the identified DEGs. This consistent clustering supports the robustness of our differential expression analysis in distinguishing dementia subtypes. However, we also observed some heterogeneity among individual samples. Notably, one DLB sample (DLB_6) exhibited a distinct oligodendrocyte signature, suggesting potential variability in oligodendrocyte-associated pathology within the DLB group. Similarly, one PDD sample (PDD_6) clustered more closely with the NCI group, indicating individual variation that may reflect differences in disease progression, molecular profile, or underlying pathology (Fig. 2d). These findings emphasise the complexity of dementiarelated transcriptional changes and suggest that further investigation into inter-individual variability may provide deeper insights into disease mechanisms. 

To better understand the functional implications of these transcriptional changes, we performed Gene Ontology (GO) enrichment analysis on DEGs across various cell types in PDD and DLB (Fig. 2e). Given that AD had only 48 DEGs, which is insufficient for robust analysis, it was excluded from this analysis. The analysis identified five main categories of enriched biological processes: neuronal development and growth, synaptic plasticity and cognition, synapse and cell adhesion, protein and lipid homeostasis, and cellular signalling and transport, highlighting key neurobiological pathways affected in PDD and DLB (Fig. 2e). When comparing astrocytes between PDD and DLB, we found that DLB astrocytes were enriched in fewer terms across these five categories, whereas PDD astrocytes were primarily enriched in protein homeostasis and cellular signalling and transport. For inhibitory neurons, both PDD and DLB were similarly enriched in terms related to neuronal development, cognition, synapse assembly and organisation, and regulation of membrane potential. For microglia, both DLB and PDD showed enrichment in synapse organisation, learning or memory, synaptic transmission, axonogenesis, and neuron projection development. Notably, 

DLB microglia were exceptionally enriched in pathways related to lipid localisation and transport, as well as receptor-mediated endocytosis, indicating disrupted lipid metabolism that may impair microglial functions such as migration, phagocytosis (e.g., myelin debris clearance), and intercellular communication within the CNS. Interestingly, the negative regulation of macrophagederived foam cell differentiation was enriched in DLB oligodendrocytes but not in PDD. This suggests a dynamic interaction between oligodendrocytes and microglia in DLB, where oligodendrocytes may help control excessive inflammation by limiting foam cell formation, while microglia actively respond by clearing debris and maintaining lipid balance. 

The substantial overlap in DEGs between DLB and PDD, reflecting their shared pathological features such as α-Syn aggregation, synaptic dysfunction, and neuroinflammation, prompted us to conduct two additional analyses to better understand their molecular commonalities and distinctions. First, we grouped DLB and PDD together under the classification of Lewy body dementia (LBD) and compared LBD with AD and NCI to identify common transcriptional changes associated with Lewy body pathology. Second, we compared DLB and PDD, enabling the identification of disease-specific DEGs that distinguish these two dementia subtypes. 

The comparison between NCI, AD, and LBD (consisting of DLB and PDD) identified 460 DEGs, with the majority associated with inhibitory neurons, suggesting a role for altered inhibitory signalling in LBD (Fig. 3a). Interestingly, clustering based on these DEGs unexpectedly grouped AD with NCI, rather than distinguishing AD from the dementia subtypes. This finding suggests that the transcriptional landscape of AD shares certain similarities with NCI at the molecular level. In contrast, the transcriptional profile of LBD significantly differs from AD, indicating that the molecular mechanisms driving LBD are distinct from those of AD. This reflects differences in the underlying neuropathological processes between LBD and AD. 

The comparison between DLB and PDD identified 294 DEGs, with the majority being associated with microglia (162 DEGs, 55%), highlighting microglia as a key contributor to their pathophysiological distinctions (Fig. 3b). Pathway analysis (Fig. 3c) identified key processes, including synapse organisation, regulation of neuron projection development, and cell–cell adhesion via plasma membrane adhesion molecules, pointing to microglial involvement in synaptic maintenance and neuronal connectivity as a distinguishing factor between these two diseases. Furthermore, pathways related to ion transmembrane transport, regulation of membrane potential, and metal ion transport were significantly enriched, 

Chia _et al. Genome Medicine  (2025) 17:92_ 

Page 11 of 22 



<!-- Start of picture text -->
a Comparison between NCI, AD, and LBD (POD/DLB)<br>fe |i<br>il ay 1 im i t Celltype 4 Cell type<br>a) DB 6 [Bj extneuron<br>| aotDissI 2 Int.Neuronorc<br>1 u 1 POEs.Dib pee oie.Astoorte<br>| PORmes _p | MirogaEndothelial<br>I PoD-3 "<br>vil | pup Hh epenaymat<br>java i<br>1m " poo.eNetz -«<br>no<br>a Ab3<br>| al N els.ort<br>A523<br>Nera<br>b Comparison between PDD and DLB<br>hacaraanPASTRY lsSey=i len e e Shiite,fi iMira[io<br>1 n a Cetltype py ceutype<br>I POD_3 I: } Ext.Neuron<br>wa 0183oe 2 | opeinneuon<br>N osea 1 Stoo<br>vi<br>Winn usu u eS Me<br>| ‘am LBS 7 ps Endothelial<br>a SR 2 Mlependyma<br>Mi u fmm beePoo. ie<br>i 108 Poot<br>neva<br>Tet a) na Poo le-s<br>c<br>Regulation oon transmembrane Pathwaytransport] (microglia)<br>8 nepse orgenisaton +}<br>Regulation<br>of ation vansmembrane tanspaety|)<br>Cel junction asset<br>Soleo<br>Regulation ofnaibneuron projectionaclesa development engolalos +f)<br>Regulation<br>of metal on transport]<br>Potash on trnamembrane tanaport<br>Regulation<br>of membrane potent]<br>rr<br>~egip-valie)<br><!-- End of picture text -->

**Fig. 3** Transcriptional profiling revealed shared and distinct transcriptional signatures in DLB and PDD. **a** Heatmap illustrating transcriptional changes among NCI, AD, and LBD (consisting of DLB and PDD). **b** Heatmap comparing transcriptional changes between DLB and PDD **. c** Pathway enrichment analysis of microglial DEGs in PDD and DLB 

suggesting differences in microglia-mediated ion homeostasis and neuroimmune signalling in DLB compared to PDD. 

#### **Identification of a distinct state of microglia across dementia subtypes** 

Neurodegenerative diseases are characterised by progressive cognitive decline, accumulation of pathological protein aggregates, and neuroinflammation. A growing body of evidence highlights the interplay between microglia and oligodendrocytes in these diseases, particularly 

in relation to myelin integrity, neuroinflammation, and synaptic dysfunction [54–56]. Upon re-clustering all microglia and oligodendrocytes, we identified a distinct state of microglia characterised by the simultaneous expression of microglial markers ( _P2RY12_ , _PTPRC_ , _APOE_ , and _CD74_ ) and oligodendrocyte markers ( _PLP1_ , _MBP_ , and _ST18_ ) (Fig. 4a–c, Additional file 2: Fig. S7a– b). The distinct microglia was more enriched in AD, DLB, and PDD than in NCI, with a notably higher proportion in DLB (Fig. 4d). Furthermore, similar results were obtained when analysing data from a previously 

Chia _et al. Genome Medicine  (2025) 17:92_ 

Page 12 of 22 

published snRNA-seq study using the same parameters [59] (Additional file 2: Fig. S8). 

Subsequently, we conducted cell-to-cell interaction analysis to examine the potential interactions between microglia and oligodendrocytes across various dementia subtypes. Our findings revealed an increase in both the predicted number of interaction pairs and the interaction strength in all dementia subtypes compared to NCI, suggesting a potential enhancement of microglial–oligodendroglial communication in dementia (Fig. 4e,f). To validate the interaction between microglia and oligodendrocytes, we conducted RNAscope multiplex in situ hybridisation on human cortical tissues from PDD and NCI, using microglial markers ( _ITGAM_ and _PTPRC_ ), oligodendrocyte markers ( _MBP_ and _PLP1_ ), and negative control probes (Additional file 2: Fig.S9), to assess the spatial relationship between the two cell types. As shown in Fig. 5, in both the NCI and PDD, proximal distribution between microglia (indicated by the colocalisation of _ITGAM_ and _PTPRC_ , circled in dotted lines) and oligodendrocytes (indicated by colocalisation of _MBP_ and _PLP1_ , circled in solid lines) was observed in several regions of both white matter (WM) and grey matter (GM). Notably, this distribution pattern was more frequent and appeared to occur at closer proximity in PDD compared to NCI, suggesting an elevation of potential interactions between these two cell types in dementia. 

To further explore this issue, we identified DEGs between microglia in dementia subtypes and those in NCI and conducted an enrichment analysis. Our analysis revealed that these upregulated DEGs were enriched in five main groups: cell differentiation, migration and localisation; synapse development and maturation; lipid metabolism and transport; and synapse plasticity and cognitive function; and antigen processing and presentation (Fig. 4g). Notably, macrophage scavenger receptor 1 ( _MSR1_ ) stood out as one of the most significantly upregulated DEGs in microglia across different dementia subtypes. Compared to NCI, _MSR1_ was highly expressed in microglia from AD, with a more pronounced increase observed in microglia from DLB and PDD (Fig. 4h). In addition, we detected elevated expression of heat shock 

70 kDa protein 1 A ( _HSPA1A_ ), encoding an interacting protein of MSR1, in oligodendrocytes from all three dementia subtypes (Fig. 4i, Additional file 2: Fig. S7c–d, reinforcing a potential functional correlation between microglia and oligodendrocytes. This observation further supports the findings on microglial–oligodendroglial interactions in dementia and suggests the involvement of microglial _MSR1_ in these processes. 

#### **Microglial MSR1 contributes to myelin phagocytosis in dementia** 

To validate the putative changes in _MSR1_ expression, we assessed its levels in cortical tissues from postmortem human brains and _LRRK2-G2019S_ PD mice. Our findings revealed a significant upregulation of _MSR1_ expression in human AD, DLB, and PDD compared to NCI (Fig. 6a). Furthermore, both protein levels and mRNA expression of _MSR1_ were found to be significantly elevated in PD mice compared to NTg (Fig. 6b, e). To confirm that _MSR1_ expression was specifically upregulated in microglia, pure primary microglia (Additional file 2: Fig. S10) were isolated from mouse cortices for gene expression analysis. Consistently, _MSR1_ mRNA expression was significantly higher in cortical microglia from PD mice compared to NTg mice (Fig. 6c). Concomitantly, the expression of myelin-associated genes, including _MBP_ (a marker for oligodendrocyte differentiation and myelination), _MOBP_ (a marker for structural maintenance of the myelin sheath), and _PLP1_ (a major protein constituent of CNS myelin), was significantly upregulated in cortical microglia from PD mice (Fig. 6c), indicating myelin enrichment in microglia during PD pathology. Given MSR1’s established role in myelin phagocytosis in MS pathology [45], we postulated that the enriched myelin transcripts in the distinct microglia may be derived from phagocytosed RNA remnants within myelin debris [54–56], implicating that myelin loss could be a shared pathological feature in dementia. Supporting this, RT-qPCR analysis of myelin-associated markers showed a significant decrease in the expression of _MOBP_ , _MAG_ (a marker for longterm axon survival and glial–axon interaction), and _MBP_ across AD, DLB, and PDD compared to NCI (Fig. 6d). 

(See figure on next page.) 

**Fig. 4** A distinct microglial state was enriched across dementia subtypes. **a** UMAP projection illustrating the re-clustered microglial and oligodendrocyte populations. The microglial cluster is highlighted in red, the oligodendrocyte cluster in orange, and the distinct microglia in blue. **b** Diffusion maps and density plots based on the signature scores per cell for microglial and oligodendrocyte clusters. **c** Violin plots showing the expression of oligodendrocyte markers (orange), microglial markers (red), and co-expressed markers indicative of distinct microglia (blue). **d** Box plot quantifying the percentage of the distinct microglia across dementia subtypes. **e** , **f** Bar plots demonstrating the count and weight of interactions between microglial and oligodendrocyte clusters across dementia subtypes. **g** Pathway analysis of upregulated DEGs in DLB microglia compared to NCI microglia. **h** Violin plot showing significantly elevated _MSR1_ expression in microglia from individuals with AD, DLB, and PDD compared to those from NCI. **i** Violin plots displaying increased _HSPA1A_ expression in oligodendrocytes from AD, DLB, and PDD compared to those from NCI 

Chia _et al. Genome Medicine  (2025) 17:92_ 

Page 13 of 22 



<!-- Start of picture text -->
a Cell type b c<br>5.0 ost, 2103 10- TEMEM BiMicroglia [ll Oligo<br>2EES. e Oligo go PLPt MBP ST18<br>Bae Microglia o- ge 5 6<br>25) ea: 2 al §4 4<br>5°) See 5 ‘ARS. 34 ° °<br>5 Ree ae f B04" 3. eure as.<br>25) eh a Ea wer. _ P2RY12 PTPRC = APOE — CD74<br>oNae é&: EO. ahenedi Ss " B423 ‘3 4 :3<br>8 ont 3<br>50 0 . 8 2 2 2 2<br>5 6 5 70 oo 0s «1S BT 1 '<br>UMAP_1 Microglia Density “ o: 0. 0: 0.<br>d e f<br>0.03 : 10.0 &s<br>5 3<br>90.02 B75 B 04<br>i = =8 50 zS<br>= 3 £<br>Zoo : - E55 02<br>: : 0.0 0.0<br>0.00 eee FF ‘J<br>NCI AD DIB. PDD NcI AD DLB PDD Nel AD DLB PDD<br>g Potassium ion transmembrane transport h<br>Regulation of erythrocyte differentiation MSR1<br>Positive regulation of cell projection organisation *<br>Regulation of neuron projection development Sa<br>‘Ameboidal-type cell migration 2 x<br>Blood vessel endothelial cell migration e¢4<br>Olfactory bulb interneuron differentiation No. of genes £3<br>Maintenance of location in cell 02 3<br>Maintenance of location +a 8»<br>‘® Postsynaptic membrane assembly 3 6 5<br>S e nd  development @®@ Postsynapticsignal release membrane organisation 8 O112<br>matuaatioy @ Synapse maturation FOR go<br>Synapse organisation 0.025 NCI AD DLB PDD<br>Plasma lipoprotein particle clearance 0.020<br>Receptor-mediated endocytosis 0.015 +<br>Regulation of lipid transport 0.010 ' HSPA1A<br>@ Regulation of  lipidsynaptic localisationplasticity 0.005 Seae<br>@ Long-term synaptic potentiation =<br>@ Cognition<br>co Regulation of trans-synaptic signaling Be4<br>Modulation of chemical synaptic transmission cs<br>Positive regulation of synaptic transmission S8<br>@ APP of peptide antigen via MHC class I! Be?<br>oneeal(APP)4  ©@ APPAPP of of exogenous peptide or polysaccharide peptide antigen antigen via MHC via class MHCII class II wea2 9<br>@ APP of exogenous peptide antigen Nel AD DLB PDD<br>@ APP of exogenous antigen<br><!-- End of picture text -->

**Fig. 4** (See legend on previous page.) 

Similarly, reduced expression of _MOBP_ , _MOG_ (a differentiation marker for oligodendrocyte maturation), and _MBP_ was observed in PD mice compared to NTg mice (Fig. 6f). Together, these findings support our hypothesis 

regarding the perturbation of myelination in dementia pathology. 

Collectively, these findings led us to hypothesise that the distinct microglia may constitute a population of 

Chia _et al. Genome Medicine  (2025) 17:92_ 

Page 14 of 22 



<!-- Start of picture text -->
[| ee<br>2 {0% i » » »<br>- © oe Reg le<br>; : [ felelelelele<br>ae<br>Pe ey [ee] lele]o|<br>a* ‘i Pt ie eo) i) [ey<br>} : =e<br><!-- End of picture text -->

**Fig. 5** RNAscope supported potential interactions between microglia and oligodendrocytes in PDD. Representative RNAscope images showing the expression of microglial markers ( _PTPRC_ , green; _ITGAM_ , red), oligodendrocyte markers ( _MBP_ , cyan; _PLP1_ , grey), and nuclei (DAPI, blue) in the white matter and grey matter of human cortical tissues from NCI and PDD cases. _ITGAM_ colocalised with _PTPRC_ , and _PLP1_ colocalised with _MBP_ . Higher-magnification images illustrate that microglia (nuclei circled with dotted lines) and oligodendrocytes (nuclei circled with solid lines) were in closer proximity, suggesting potential interactions. Dashed lines in the overview panels indicate the boundary between white matter (W) and grey matter (G). Scale bars: left panel, 50 μm; right panel, 20 μm 

microglia actively involved in myelin phagocytosis, a process potentially driven by MSR1 in dementia pathogenesis. To experimentally test this hypothesis, we first examined the spatial relationship between MSR1-positive microglia and myelin in cortical brain tissues. We performed immunostaining using antibodies against IBA1, MBP, and MSR1 on cortical brain tissues from 

NCI and PDD patients. As shown in Fig. 7a, MSR1-positive microglia were observed to intermingle and/or colocalise with MBP in both the WM and GM of the PDD cortex, while in NCI samples, MSR1-positive microglia were in closer proximity to myelin but did not overlap. These observations suggest that MSR1-positive microglia more actively phagocytose myelin debris in the WM and 

Chia _et al. Genome Medicine  (2025) 17:92_ 

Page 15 of 22 



<!-- Start of picture text -->
a MSR1 b c<br><3%? Eid manaNig _PD__ip,PD 5.0" Mice cortical microglia ee<br>§= 3.0 7<br>3555 Err B actin [se ee wr] 42 38 ee PD<br>aeBE 20 c 25) —+*__* ee5 ae OR<br>Ze 215 $20<br>ZS 1.0 68$ 1.0 v4<br>4* z° os = 1.0 _ _<br>00 = 00 0.9<br>Nel AD DLB PDD NTg PD MSR1 MBP MOBP PLP1<br>d Myelin-associated genes bd wer f Myelin-associated genes<br>x's ee * es MENCI 6.0 * 15) eee te *<br>cf Ira Ve ee «GAD — —_ —<br>58 ae — ke DLB 5s § mNTg<br>gs 10 mPoD B40 B10 pp<br>88 a S<br>s 3 5<br>$208 $20 Sos:<br>as z z<br>as e E<br>*<br>00 0.0 0.0<br>MOBP MAG MBP NTg PD MOBP =MOG ~~ MBP<br><!-- End of picture text -->

**Fig. 6** Elevated expression of _MSR1_ and myelin-associated genes in microglia revealed myelin dysregulation in dementia. **a** _MSR1_ mRNA expression in postmortem prefrontal cortex from 20 individuals with NCI, AD, DLB, and PDD. **b** Representative western blot and quantification of MSR1 protein levels in cortical tissues from _LRRK2-G2019S_ PD mice and non-transgenic (NTg) mice. **c** mRNA expression of _MSR1_ , _MBP_ , _MOBP_ , and _PLP1_ in CD11b-positive primary microglia isolated from PD and NTg mice. **d** mRNA expression of _MOBP_ , _MAG_ , and _MBP_ in postmortem prefrontal cortex from NCI, AD, DLB, and PDD individuals. **e** , **f** mRNA expression of _MSR1_ , _MOBP_ , _MOG_ , and _MBP_ in cortical tissues from PD and NTg mice. Data are presented as mean ± SEM, 3 mice per group, aged 15–17 months. * _p_ < 0.05, ** _p_ < 0.01, and *** _p_ < 0.001 by Student’s _t_ test for two-group comparisons or one-way ANOVA with Tukey’s post hoc test for multiple comparisons 

GM of PDD compared to NCI. The myelin debris, likely derived from degenerated myelin sheaths or oligodendrocyte dysfunction, may accumulate over time during the ageing and pathological processes, thereby triggering microglial activation [31]. To further evaluate the functional role of MSR1 in myelin phagocytosis, we employed MSR1-overexpressing microglia as a model to mimic the phagocytic behaviour of the distinct microglia. We transfected human microglial HMC3 cells to overexpress _MSR1_ and exposed them to purified myelin isolated from mouse brains. After 6 h of exposure to pHrodo-labelled myelin, internalised myelin proteins were detected in both control and _MSR1_ -overexpressing cells (Fig. 7b). A trend toward increased myelin uptake was observed in the _MSR1_ -overexpressing cells compared to controls (Fig. 7c), suggesting that MSR1 may promote myelin phagocytosis in microglia. Notably, as a highly sensitive pattern recognition receptor, microglial MSR1 has been implicated in recognising various extracellular brain components such as Aβ, α-Syn Pff, and myelin, thereby stimulating clearance processes [79, 87–89]. Here, we exposed HMC3 microglia to these components to identify the potential pathological triggers responsible for inducing MSR1 upregulation. A significant increase in MSR1 protein levels was observed specifically in response 

to myelin exposure (Fig. 7d), suggesting a myelin-specific phagocytic mechanism, whereby myelin stimulation enhances microglial capacity to clear myelin debris. 

### **Discussion** 

In this study, we conducted snRNA-seq using postmortem prefrontal cortex samples obtained from individuals with NCI, AD, DLB, and PDD. Our analysis revealed a substantial overlap in DEGs and pathways between DLB and PDD across various cell types. Further analysis led to the identification of a distinct microglial state, originating from the dynamic interaction between microglia and oligodendrocytes. This unique cluster was pervasively present across dementia subtypes compared to NCI, with the most pronounced presence observed in DLB. Our investigation highlighted _MSR1_ , which encodes a class A macrophage scavenger receptor, as one of the most significantly upregulated DEGs within microglia across all dementia subtypes compared to NCI. Furthermore, we consistently observed increased expression of _HSPA1A_ , encoding an MSR1-interacting protein, in oligodendrocytes across all dementia subtypes compared to NCI. We validated the snRNA-seq findings using RNAscope, immunohistochemistry, and other biochemical analyses in human tissues and cellular models. This study provides 

Chia _et al. Genome Medicine  (2025) 17:92_ 

Page 16 of 22 



<!-- Start of picture text -->
a NCI PDD<br>RR a Se QoS IBAT<br>dy te Spa SEIN<br>Deeg tS ik re<br>1 | eet sees een ion See<br>3 | Repeat atau 53 a taatee cs a got gt!<br>RUM, Bees cae af - eg BEN = cs oy<br>Bs.eeSeatZa %,_ *gtee eaeCRs he i ¢fay cewis<br>tteDatSos RecNoe en PRES pstare andik=PEA<br>ONT geee se eee<br>Bic PL ab ae ed L207<br>2 Fey ted a eS fond eee - il ge<br>SE Fae) at is peewee [ait Liab<br>b [cp _[_meiMyeli n _][_weweMerge _] & d Ctrl _AB_ _Pff_AB*Pff Myelin yo,<br>g8 0.06 =0.067 sr SS SSeS eee<br>i Ps 008<br>8 ze 0.04. =<br>1o} 23 b-25 clad<br>Ss ao<br>3s 2220<br>~ > so 2B 15.<br>wee = y E % 002 og<br>= | ae 2). Q oe Ba 1.0.<br>& r 2 3 a 5 05.<br>= ae ek. = 0.00. 0.0.<br>200um100ym5 ai CMei a)es is)se e£ Ss &S ywSF<br><!-- End of picture text -->

**Fig. 7** Microglial MSR1 contributes to myelin phagocytosis in dementia 

evidence for the function of microglial MSR1 in myelin phagocytosis and is the first to reveal that microglial _MSR1_ participates not only in the pathogenic processes of AD but also in other Lewy body diseases such as DLB and PDD. 

To date, several studies have examined gene expression profiles in cortical tissues of individuals with neurodegenerative diseases such as AD, DLB, and PDD at the single-cell level. Previous transcriptomic studies have predominantly focused on comparing individual diseases with NCI or two different types of dementia in various cortical regions, including the prefrontal cortex, 

entorhinal cortex, and anterior cingulate cortex, using bulk-seq and/or snRNA-seq approaches [57–61]. Our study represents a pioneering effort in collectively profiling these dementia subtypes, revealing 854 cell type–specific DEGs across dementia subtypes (Fig. 2a). Notably, the similar differential transcriptional profiles observed between DLB and PDD across various cell types may contribute to their shared neuropathological and clinical characteristics, such as motor symptoms resulting from Lewy body aggregation. Beyond the diverse transcriptional responses of different cell types to pathological processes, this phenomenon may also stem from shared 

Chia _et al. Genome Medicine  (2025) 17:92_ 

Page 17 of 22 

mechanisms among dementia subtypes, particularly involving dysregulation of microglia and oligodendrocytes. Upon deeper examination, potential interactions between microglia and oligodendrocytes were uncovered through reclustering of these cell types (Fig. 4e,f). This was further supported by RNAscope, which showed that microglia and oligodendrocytes were in closer proximity in PDD compared to NCI. These findings imply the involvement of microglial–oligodendroglial crosstalk both functionally and spatially in the pathophysiology of dementia. Notably, the importance of this interplay has been increasingly recognised in the pathogenesis of various neurodegenerative disorders, especially in the context of demyelinating diseases [62, 63, 99, 100]. Within this dynamic interaction, microglia play a dual role in regulating oligodendrocytes. These cells secrete a plethora of cytokines and growth factors that can either damage oligodendrocytes or promote their repair and regeneration, thereby influencing myelin formation and maintenance during development and disease progression. In response, injury or dysfunction of oligodendrocytes triggers the release of immune mediators that recruit and activate microglia to phagocytose damaged cells and debris. Complement-activated oligodendrocytes, along with activated microglia, have been detected in the cortical WM of patients with AD and PD [64–66]. These cellular interactions likely contribute to broader structural changes observed in neurodegeneration. WM degeneration in AD is characterised by the expansion of oligodendrocyte lineage cells and free radical injury to myelin and axons [67]. Emerging evidence indicates that both ageing brains and those with AD show WM deterioration accompanied by increased microglial activation, with volume loss and neuroinflammation more pronounced in WM than in GM [68]. Furthermore, although much research has focused on WM, it is notable that its damage correlates with GM atrophy [69]. While increased microglial activation is associated with relatively preserved GM in patients with mild cognitive impairment [70], it coincides with GM atrophy in AD [71]. Similarly, PDD patients exhibit greater GM atrophy than PD patients, suggesting that GM volume loss is predictive of cognitive decline in PD [72]. However, the implications of GM alterations in Lewy body pathology (i.e., PDD and DLB) remain poorly understood. Building on these observations, our findings provide novel insights into microglial–oligodendroglial interplay in LBD, advancing our understanding of both WM and GM pathology across dementia subtypes. 

In the CNS, myelin functions as a multilayered membrane protective sheath that encases axons and is crucial for sustaining axonal structural integrity and survival while facilitating nerve impulse propagation [73]. Myelin 

is synthesised by mature oligodendrocytes, which extend processes to wrap around nerve fibres and form compact myelin layers under the regulatory influence of microglia, astrocytes, and OPCs [74]. Its significance in axonal function has been implicated in various neurological diseases, including AD, MS, PD, Huntington’s disease, and amyotrophic lateral sclerosis. Myelin loss has been detected in individuals with mild cognitive impairment, AD, and vascular dementia [75], as well as in ageing. Recent studies have linked reduced myelin content to accelerated cognitive decline, prompting further investigation into its significance in dementia subtypes [76–78]. As a crucial step in microglial–oligodendroglial communication, myelin phagocytosis by microglia occurs at sites of myelin damage and plays a critical role in effectively restoring myelin integrity by clearing toxic myelin debris and supporting oligodendrocyte function [101, 102]. 

In our study, the newly identified microglia state may represent a specialised activated state of microglia tasked with engulfing degenerated or damaged myelin or oligodendrocytes (Fig. 4a–b). This was corroborated by our validation results, demonstrating myelin-related defects in AD, DLB, and PDD patients (Fig. 6d), as well as in PD mice (Fig. 6f), suggesting a potential association with the shared cognitive symptoms across these dementia subtypes. The identification of this distinct microglia state is supported by evidence from 5XFAD mice, which exhibit loss of function of the myelin architectural proteins _CNP_ and _PLP_ , leading to demyelination [56]. Additionally, it was demonstrated that compromised myelin integrity could contribute to amyloid deposition by engaging more microglia in myelin phagocytosis, thereby diverting their attention from Aβ plaques [56]. Our findings not only provide further evidence of its existence in the context of AD patients but also extend this feature to PDD and DLB, indicating myelin dysfunction and its potential influence on toxic protein deposition in LBD pathology. However, we should note that excessive or inappropriate uptake of intact myelin may lead to pro-inflammatory polarisation and demyelination, as observed in multiple sclerosis [79]. Moreover, the phagocytic capacity of microglia may become overwhelmed by myelin debris, resulting in reduced efficiency and responsiveness to subsequent insults [103, 104]. Therefore, it is crucial to comprehend the cellular and molecular intricacies of these interactions, which may exert both neuroprotective and detrimental effects during damage and repair processes. 

A higher number of distinct microglia in DLB compared to AD and PDD may reflect distinct cellular and pathophysiological mechanisms, potentially driven by the co-occurrence of AD and PD pathologies. The synergistic effect of α-Syn, p-Tau, and amyloid beta (Aβ) pathologies creates a destructive feed-forward loop that accelerates 

Chia _et al. Genome Medicine  (2025) 17:92_ 

Page 18 of 22 

neurodegeneration [80, 81], resulting in a more rapid and severe progression compared to AD or PD pathology alone. Furthermore, the co-occurrence of these protein aggregates has been shown to trigger both innate and adaptive immune responses, leading to microglia activation in DLB and AD [82, 83]. The aggregation of Aβ into neuritic plaques has also been shown to induce myelin lipid loss and myelin degeneration [84]. More severe neurodegeneration, heightened immune responses, and increased microglial activity could contribute to myelin and axonal damage [85]. This could explain the elevated presence of distinct microglia in DLB, where the need for myelin clearance is more pronounced. Additionally, pathways related to lipid localisation and transport, as well as receptor-mediated endocytosis, were enriched in DLB but not PDD microglia (Fig. 2e), indicating disturbed lipid metabolism in DLB microglia. This disruption adversely affects myelin homeostasis and impairs remyelination [86]. Inefficient clearance or the accumulation of lipid-rich debris could result in an increase in the distinct microglia as the microglia attempt to clear the accumulating myelin debris. 

Interestingly, upon investigation of DEGs in the microglial cluster, we discovered a significant upregulation of _MSR1_ across all dementia subtypes (Fig. 4h). MSR1, predominantly expressed by microglia in the CNS, serves as a primary phagocytic receptor for the clearance of Aβ in AD [87, 88], as well as myelin debris in multiple sclerosis (MS) [79] and spinal cord injury (SCI) [89]. Moreover, emerging independent studies have reported increased _MSR1_ expression in microglia and reduced myelin content in AD [78, 87, 90], which is consistent with our observations in PDD patients and PD mice compared to controls (Fig. 6). The reduced expression of myelin transcripts may result from neuronal loss and the subsequent decline in myelination demand in degenerating tissues. Another possible explanation for the decrease in myelin transcripts could be oligodendrocyte dysregulation and impaired axon–glial junctions [91]. In mouse models with loss-of-function mutations in myelin genes such as _Cnp_ [91] and _Plp1_ [92], altered oligodendrocyte gene expression was observed even before the onset of neurodegeneration. However, the role of MSR1-mediated myelin phagocytosis in dementia subtypes, particularly in DLB and PDD, remains poorly understood. Our findings contribute to filling this knowledge gap and revealed that MSR1-positive microglia actively phagocytose myelin debris in both WM and GM of PDD cortex compared to NCI (Fig. 7a). Additionally, the positive regulation of microglial _MSR1_ in phagocytic activity toward myelin in vitro (Fig. 7b,c) further supports this finding. Notably, in an AD mouse model coupled with myelin damage, a large cluster of microglia was observed to prioritise the 

clearance of myelin debris over Aβ plaque [56]. However, how myelin dysfunction impacts microglial selective clearance of myelin, Aβ, and α-Syn deposits in dementia remains largely unexplored. We revealed distinct microglial response patterns to myelin, as evidenced by an elevated protein level of MSR1 (Fig. 7d), highlighting the context-dependent nature of microglial activation. These observations further underscore the specific role of myelin in modulating MSR1 function, implicating it as an upstream factor in dementia pathogenesis. The upregulation of _MSR1_ caused by exposure to myelin debris might lead to a subsequent increase in phagocytic capacity toward myelin. This myelin–MSR1 positive feedback loop may underlie a shift in microglial phagocytic priority away from Aβ plaques. Further experiments are required to verify whether the distinct microglia is part of a response to myelin dysfunction or if they serve as drivers of myelin loss by impairing oligodendrocyte function. Collectively, these novel findings suggest that myelin deficiency may represent a pathological hallmark of DLB and PDD, potentially attributable to microglial MSR1-mediated myelin phagocytosis. 

Another intriguing discovery is the upregulation of _MSR1_ -associated genes in oligodendrocytes. HSPA1A, an isoform of HSP70, has been noted for its role in regulating MSR1 functions such as internalisation, cell-surface expression, and signal transduction in atherosclerosis [106]. _HSPA1A_ upregulation has been reported in multiple brain regions, including the prefrontal cortex of AD patients, suggesting its potential as a biomarker linked to cognitive decline [58, 93–96]. Additionally, there is evidence of its extracellular release functioning as an endogenous ligand for pattern recognition receptors in other diseases [105]. The elevated expression of _HSPA1A_ in oligodendrocyte clusters suggests a potential cooperative interaction with microglia (Fig. 4i), further reinforcing the occurrence of their crosstalk in dementia patients. Elucidating how this crosstalk influences ubiquitination and deubiquitination may help decipher the mechanisms underlying toxic protein degradation, thereby aiding in the development of novel therapeutics targeting protein misfolding in dementia. 

### **Conclusions** 

In summary, we profiled the transcriptomic landscapes of postmortem prefrontal cortex tissues from individuals with dementia subtypes, including AD, DLB, and PDD. Our study highlights microglial–oligodendroglial interactions, the presence of a unique microglial state and increased microglial MSR1-mediated myelin phagocytosis across dementia subtypes. Future investigations are warranted to elucidate the functional role of the distinct microglia in demyelination in dementia. 

Chia _et al. Genome Medicine  (2025) 17:92_ 

Page 19 of 22 

##### **Abbreviations** 

|Aβ|Amyloid beta|
|---|---|
|AD|Alzheimer’s disease|
|APOE|Apolipoprotein E|
|α-Syn|Alpha-synuclein|
|MAG|Myelin-associated glycoprotein|
|MBP|Myelin basic protein|
|MOBP|Myelin-associated oligodendrocyte basic protein|
|MOG|Myelin oligodendrocyte glycoprotein|
|CNS|Central nervous system<br>f|
|DEGs|Differentially expressed genes|
|DLB|Dementia with Lewy bodies|
|GBA|Glucosidase Beta Acid|
|GM|Grey matter|
|HSPA1A|Heat shock 70 kDa protein 1A|
|LBD|Lewy body dementia|
|LRRK2|Leucine-rich repeat kinase 2|
|LNs|Lewy neurites|
|MSR1|Macrophage scavenger receptor|
|NCI|Noncognitive impairment|
|NTg|Non-transgenic|
|PDD<br>f|Parkinson’s disease dementia<br>i|
|Pff|Preformed fibrils|
|PLP1|Proteolipid protein 1|
|RT-qPCR|Reverse transcription-quantitative polymerase chain reaction|
|UMAP|Uniform manifold approximation and projection|
|SNCA|Synuclein Alpha|
|SnRNA-seq|Single-nucleus RNA sequencing|
|WM|White matter|



### **Supplementary Information** 

The online version contains supplementary material available at https:// doi. org/ 10. 1186/ s13073- 025- 01519-4. 

Additional file 1. Additional file 2. 

##### **Acknowledgements** 

We thank Desmond Tung Wai Hon for the technical guidance on the Vectra slide scanner. 

#### **Declarations** 

##### **Ethics approval and consent to participate** 

Our study was approved by the SingHealth Institutional Review Board Committee (CIRB Ref# 2013/656/1 and #2025–0095) for the use of postmortem tissues and was conformed to the principles of the Declaration of Helsinki. Informed written consent was approved by the UK Human Tissue Authority (#18/WA/0238). All experimental procedures and animal care were approved by the Institutional Animal Care and Use Committee Animal Use Protocol (IACUC AUP #19113 and #25006) of NTU-LKCMedicine Animal Research Facility. All experiments were carried out in accordance with the approved guidelines and regulations. 

##### **Consent for publication** 

Not applicable. 

##### **Competing interests** 

The authors declare that they have no competing interests. 

##### **Author details** 

1 Neural Stem Cell Research Lab, Research Department, National Neuroscience Institute, Singapore 308433, Singapore.<sup>2</sup> Department of Neurology, National Neuroscience Institute, Singapore 308433, Singapore.<sup>3</sup> Research Department, National Neuroscience Institute, Singapore General Hospital Campus, Singapore 169856, Singapore.<sup>4</sup> Neuroscience and Behavioral Disorders Program, Duke-NUS Medical School, Singapore 169857, Singapore.<sup>5</sup> Bioinformatics Institute, Agency for Science, Technology and Research, Singapore 138673, Singapore.<sup>6</sup> Singapore Immunology Network, Agency for Science, Technology and Research, Singapore 138673, Singapore.<sup>7</sup> Department of Brain Sciences, Faculty of Medicine, Imperial College London, London SW7 2AZ, UK.<sup>8</sup> Lee Kong Chian School of Medicine, Nanyang Technological University, Singapore 308232, Singapore.<sup>9</sup> Duke-NUS Medical School, Singapore 169857, Singapore.<sup>10</sup> Translational Immunology Institute, SingHealth Duke-NUS Academic Medical Centre, Singapore 169856, Singapore.<sup>11</sup> Center for Computational Biology, Duke-NUS Medical School, Singapore, Singapore 169857, Singapore. 12 Immunology Translational Research Program, Department of Microbiology and Immunology, Yong Loo Lin School of Medicine, National University of Singapore, Singapore, Singapore. 

Received: 20 June 2024   Accepted: 29 July 2025 Published: 18 August 2025 

##### **Authors’ contributions** 

ZL and CJ conceived and supervised the entire study. CSY conducted experiments, interpreted the data, and wrote the manuscript. LM performed the computational analyses of the snRNA-seq data and edited the manuscript. LZ carried out the validation experiments, analysed the data, and edited the manuscript. HT assisted with plasmid generation, improved the layout of figures, and provided valuable advice for the manuscript. JLWL optimised single nuclei isolation from postmortem tissues, and prepared snRNA-seq library. QL isolated mouse primary microglia. LJ assisted with data analysis. RR provided materials and technical expertise. SA provided slide scanner for RNAscope. QL, ASN, and EKT contributed to the critical revision of the manuscript. All the authors have read and approved the final manuscript. 

##### **Funding** 

This research was supported by a National Medical Research Council Open Fund-Large Collaborative Grant (LCG002–SPARK II, NMRC/OFLCG/002/2018), a Clinician Scientist Individual Research Grant (MOH-CIRG21nov-0001, CIRG19may0052), Open Fund-Individual Research Grant (OFIRG23jul-0075), MOHSTaR19nov-0002, A*STAR PEC21-H22P0M0003, Duke-NUS, and SingHealth AMC core funding, as well as the Singapore Ministry of Health’s NMRC under its Centre Grant Program (MOH-000988). 

##### **Data availability** 

The processed snRNA-seq data can be downloaded from Zenodo (https:// zenodo. org/ recor ds/ 11107 597) [97]. The codes for reproducing can be found at https:// github. com/ Jinmi aoChe nLab/ NNI_ paper [98].The raw data is available at the NCBI GEO under the accession number GSE303823 [109]. 

##### **References** 

1. Boström F, Jönsson L, Minthon L, Londos E. Patients with Lewy body dementia use more resources than those with Alzheimer’s disease. Int J Geriatr Psychiatry. 2007;22(8):713–9. https:// doi. org/ 10. 1002/ gps. 1738. 

2. Stelzmann RA, Norman Schnitzlein H, Reed Murtagh F. An English translation of Alzheimer’s 1907 paper, “über eine eigenartige erkankung der hirnrinde.” Clin Anat. 1995;8(6):429–31. https:// doi. org/ 10. 1002/ ca. 98008 0612. 

3. Hardy JA, Higgins GA. Alzheimer’s disease: the amyloid cascade hypothesis. Science. 1992;256(5054):184–5. https:// doi. org/ 10. 1126/ scien ce. 15660 67. 

4. Farrer LA, Cupples LA, Haines JL, Hyman B, Kukull WA, Mayeux R, et al. Effects of age, sex, and ethnicity on the association between apolipoprotein E genotype and Alzheimer disease. A meta-analysis. APOE and Alzheimer Disease Meta Analysis Consortium. JAMA. 1997;278(16):1349–56 PMID: 9343467. 

5. Campion D, Dumanchin C, Hannequin D, Dubois B, Belliard S, Puel M, et al. Early-onset autosomal dominant Alzheimer disease: prevalence, genetic heterogeneity, and mutation spectrum. Am J Hum Genet. 1999;65(3):664–70. https:// doi. org/ 10. 1086/ 302553. 

6. Goedert M, Spillantini MG, Del Tredici K, Braak H. 100 years of Lewy pathology. Nat Rev Neurol. 2013;9(1):13–24. https:// doi. org/ 10. 1038/ nrneu rol. 2012. 242. 

7. McKeith IG, Boeve BF, Dickson DW, Halliday G, Taylor J-P, Weintraub D, et al. Diagnosis and management of dementia with Lewy 

Chia _et al. Genome Medicine  (2025) 17:92_ 

Page 20 of 22 

bodies: fourth consensus report of the DLB consortium. Neurology. 2017;89(1):88–100. https:// doi. org/ 10. 1212/ WNL. 00000 00000 004058. 

8. Hamilton RL. Lewy bodies in Alzheimer’s disease: a neuropathological review of 145 cases using α-synuclein immunohistochemistry. Brain Pathol. 2000;10(3):378–84. https:// doi. org/ 10. 1111/j. 1750- 3639. 2000. tb002 69.x. 

9. McKeith IG, Galasko D, Kosaka K, Perry EK, Dickson DW, Hansen LA, et al. Consensus guidelines for the clinical and pathologic diagnosis of dementia with Lewy bodies (DLB): report of the consortium on DLB international workshop. Neurology. 1996;47(5):1113–24. https:// doi. org/ 10. 1212/ WNL. 47.5. 1113. 

10. Chartier-Harlin M-C, Kachergus J, Roumier C, Mouroux V, Douay X, Lincoln S, et al. Α-synuclein locus duplication as a cause of familial Parkinson’s disease. Lancet. 2004;364(9440):1167–9. https:// doi. org/ 10. 1016/ S0140- 6736(04) 17103-1. 

11. Wakabayashi K, Kakita A, Hayashi S, Okuizumi K, Onodera O, Tanaka H, et al. Apolipoprotein E ε4 allele and progression of cortical Lewy body pathology in Parkinson’s disease. Acta Neuropathol (Berl). 1998;95(5):450–4. https:// doi. org/ 10. 1007/ s0040 10050 824. 

12. Huang X, Chen P, Kaufer DI, Tröster AI, Poole C. Apolipoprotein E and dementia in Parkinson disease: a meta-analysis. Arch Neurol. 2006;63(2): 189. https:// doi. org/ 10. 1001/ archn eur. 63.2. 189. 

13. The Italian Parkinson Genetics Network, Di Fonzo A, Tassorelli C, De Mari M, Chien HF, Ferreira J, et al. Comprehensive analysis of the LRRK2 gene in sixty families with Parkinson’s disease. Eur J Hum Genet. 2006;14(3):322–31. https:// doi. org/ 10. 1038/ sj. ejhg. 52015 39. 

14. Guerreiro R, Ross OA, Kun-Rodrigues C, Hernandez DG, Orme T, Eicher JD, et al. Investigating the genetic architecture of dementia with Lewy bodies: a two-stage genome-wide association study. Lancet Neurol. 2018;17(1):64–74. https:// doi. org/ 10. 1016/ S1474- 4422(17) 30400-3. 

15. Pickering-Brown S, Mann DMA, Bourke J, Roberts D, Balderson D, Burns A, et al. Apolipoprotein E4 and Alzheimer’s disease pathology in Lewy body disease and in other β-amyloid-forming diseases. Lancet. 1994;343(8906):1155. https:// doi. org/ 10. 1016/ S0140- 6736(94) 90257-7. 

16. Nalls MA, Duran R, Lopez G, Kurzawa-Akanbi M, McKeith IG, Chinnery PF, et al. A multicenter study of glucocerebrosidase mutations in dementia with Lewy bodies. JAMA Neurol. 2013;70(6):727. https:// doi. org/ 10. 1001/ jaman eurol. 2013. 1925. 

17. Tsuang D, Leverenz JB, Lopez OL, Hamilton RL, Bennett DA, Schneider JA, et al. _APOE_ ϵ 4 increases risk for dementia in pure synucleinopathies. JAMA Neurol. 2013;70(2):223. https:// doi. org/ 10. 1001/ jaman eurol. 2013. 600. 

18. Marı́n-Teva JL, Dusart I, Colin C, Gervais A, Van Rooijen N, Mallat M. Microglia promote the death of developing Purkinje cells. Neuron. 2004;41(4):535–47. https:// doi. org/ 10. 1016/ S0896- 6273(04) 00069-8. 

19. Paolicelli RC, Bolasco G, Pagani F, Maggi L, Scianni M, Panzanelli P, et al. Synaptic pruning by microglia is necessary for normal brain development. Science. 2011;333(6048):1456–8. https:// doi. org/ 10. 1126/ scien ce. 12025 29. 

20. Fourgeaud L, Través PG, Tufail Y, Leal-Bailey H, Lew ED, Burrola PG, et al. TAM receptors regulate multiple features of microglial physiology. Nature. 2016;532(7598):240–4. https:// doi. org/ 10. 1038/ natur e17630. 

21. Venezia S, Refolo V, Polissidis A, Stefanis L, Wenning GK, Stefanova N. Toll-like receptor 4 stimulation with monophosphoryl lipid A ameliorates motor deficits and nigral neurodegeneration triggered by extraneuronal α-synucleinopathy. Mol Neurodegener. 2017;12(1): 52. https:// doi. org/ 10. 1186/ s13024- 017- 0195-7. 

22. Han J, Wang M, Ren M, Lou H. Contributions of triggering-receptorexpressed-on-myeloid-cells-2 to neurological diseases. Int J Neurosci. 2017;127(4):368–75. https:// doi. org/ 10. 1080/ 00207 454. 2016. 12640 72. 

23. Keren-Shaul H, Spinrad A, Weiner A, Matcovitch-Natan O, Dvir-Szternfeld R, Ulland TK, et al. A unique microglia type associated with restricting development of Alzheimer’s disease. Cell. 2017;169(7):1276–1290. e17. https:// doi. org/ 10. 1016/j. cell. 2017. 05. 018. 

24. Gao C, Jiang J, Tan Y, Chen S. Microglia in neurodegenerative diseases: mechanism and potential therapeutic targets. Signal Transduct Target Ther. 2023;8(1):359. https:// doi. org/ 10. 1038/ s41392- 023- 01588-0. 

25. Su X, Federoff HJ, Maguire-Zeiss KA. Mutant α-synuclein overexpression mediates early proinflammatory activity. Neurotox Res. 2009;16(3):238– 54. https:// doi. org/ 10. 1007/ s12640- 009- 9053-x. 

26. Fellner L, Irschick R, Schanda K, Reindl M, Klimaschewski L, Poewe W, et al. Toll-like receptor 4 is required for α-synuclein dependent activation of microglia and astroglia. Glia. 2013;61(3):349–60. https:// doi. org/ 10. 1002/ glia. 22437. 

27. Kim C, Ho DH, Suk JE, You S, Michael S, Kang J, et al. Neuron-released oligomeric α-synuclein is an endogenous agonist of TLR2 for paracrine activation of microglia. Nat Commun. 2013;4(1):1562. https:// doi. org/ 10. 1038/ ncomm s2534. 

28. Crabbé M, Van Der Perren A, Bollaerts I, Kounelis S, Baekelandt V, Bormans G, et al. Increased P2X7 receptor binding is associated with neuroinflammation in acute but not chronic rodent models for Parkinson’s disease. Front Neurosci. 2019;13: 799. https:// doi. org/ 10. 3389/ fnins. 2019. 00799. 

29. Healy LM, Perron G, Won S-Y, Michell-Robinson MA, Rezk A, Ludwin SK, et al. MerTK is a functional regulator of myelin phagocytosis by human myeloid cells. J Immunol. 2016;196(8):3375–84. https:// doi. org/ 10. 4049/ jimmu nol. 15025 62. 

30. Prineas JW, Kwon EE, Cho E, Sharer LR, Barnett MH, Oleszak EL, et al. Immunopathology of secondary-progressive multiple sclerosis. Ann Neurol. 2001;50(5):646–57. https:// doi. org/ 10. 1002/ ana. 1255. 

31. Safaiyan S, Besson-Girard S, Kaya T, Cantuti-Castelvetri L, Liu L, Ji H, et al. White matter aging drives microglial diversity. Neuron. 2021;109(7):1100–1117.e10. https:// doi. org/ 10. 1016/j. neuron. 2021. 01. 027. 

32. Gudgeon J, Marín-Rubio JL, Trost M. The role of macrophage scavenger receptor 1 (MSR1) in inflammatory disorders and cancer. Front Immunol. 2022;13: 1012002. https:// doi. org/ 10. 3389/ fimmu. 2022. 10120 02. 

33. Goldstein JL, Ho YK, Basu SK, Brown MS. Binding site on macrophages that mediates uptake and degradation of acetylated low density lipoprotein, producing massive cholesterol deposition. Proc Natl Acad Sci. 1979;76(1):333–7. https:// doi. org/ 10. 1073/ pnas. 76.1. 333. 

34. Brown MS, Goldstein JL, Krieger M, Ho YK, Anderson RG. Reversible accumulation of cholesteryl esters in macrophages incubated with acetylated lipoproteins. J Cell Biol. 1979;82(3):597–613. https:// doi. org/ 10. 1083/ jcb. 82.3. 597. 

35. Wilkinson K, El Khoury J. Microglial scavenger receptors and their roles in the pathogenesis of Alzheimer’s disease. Int J Alzheimers Dis. 2012;2012:1–10. https:// doi. org/ 10. 1155/ 2012/ 489456. 

36. Huang F-L, Shiao Y-J, Hou S-J, Yang C-N, Chen Y-J, Lin C-H, et al. Cysteine-rich domain of scavenger receptor AI modulates the efficacy of surface targeting and mediates oligomeric Aβ internalization. J Biomed Sci. 2013;20(1): 54. https:// doi. org/ 10. 1186/ 1423- 0127- 20- 54. 

37. Neyen C, Plüddemann A, Roversi P, Thomas B, Cai L, Van Der Westhuyzen DR, et al. Macrophage scavenger receptor A mediates adhesion to Apolipoproteins A-I and E. Biochemistry. 2009;48(50):11858–71. https:// doi. org/ 10. 1021/ bi901 3769. 

38. Bennett NK, Chmielowski R, Abdelhamid DS, Faig JJ, Francis N, Baum J, et al. Polymer brain-nanotherapeutics for multipronged inhibition of microglial α-synuclein aggregation, activation, and neurotoxicity. Biomaterials. 2016;111:179–89. https:// doi. org/ 10. 1016/j. bioma teria ls. 2016. 10. 001. 

39. Facciponte JG, Wang X, Subjeck JR. Hsp110 and Grp170, members of the Hsp70 superfamily, bind to scavenger receptor-A and scavenger receptor expressed by endothelial cells-I. Eur J Immunol. 2007;37(8):2268–79. https:// doi. org/ 10. 1002/ eji. 20073 7127. 

40. Rayner K, Chen Y-X, McNulty M, Simard T, Zhao X, Wells DJ, et al. Extracellular release of the atheroprotective heat shock protein 27 is mediated by estrogen and competitively inhibits acLDL binding to scavenger receptor-A. Circ Res. 2008;103(2):133–41. https:// doi. org/ 10. 1161/ CIRCR ESAHA. 108. 172155. 

41. Bornemann KD, Wiederhold K-H, Pauli C, Ermini F, Stalder M, Schnell L, et al. Aβ-induced inflammatory processes in microglia cells of APP23 transgenic mice. Am J Pathol. 2001;158(1):63–73. https:// doi. org/ 10. 1016/ S0002- 9440(10) 63945-4. 

42. Chung H, Brazil MI, Irizarry MC, Hyman BT, Maxfield FR. Uptake of fibrillar β-amyloid by microglia isolated from MSR-A (type I and type II) knockout mice. NeuroReport. 2001;12(6):1151–4. https:// doi. org/ 10. 1097/ 00001 756- 20010 5080- 00020. 

43. Udan MLD, Ajit D, Crouse NR, Nichols MR. Toll-like receptors 2 and 4 mediate Aβ(1–42) activation of the innate immune response in a 

Chia _et al. Genome Medicine  (2025) 17:92_ 

Page 21 of 22 

human monocytic cell line. J Neurochem. 2008;104(2):524–33. https:// doi. org/ 10. 1111/j. 1471- 4159. 2007. 05001.x. 

44. Maitra M, Nagy C, Chawla A, Wang YC, Nascimento C, Suderman M, et al. Extraction of nuclei from archived postmortem tissues for singlenucleus sequencing applications. Nat Protoc. 2021;16(6):2788–801. https:// doi. org/ 10. 1038/ s41596- 021- 00514-4. 

45. Yang D, Lin T, Li C, Harrison AG, Geng T, Wang P. A critical role for MSR1 in vesicular stomatitis virus infection of the central nervous system. iScience. 2021;24(6): 102678. https:// doi. org/ 10. 1016/j. isci. 2021. 102678. 

46. Tu H, Zhang ZW, Qiu L, Lin Y, Jiang M, Chia SY, et al. Increased expression of pathological markers in Parkinson’s disease dementia post-mortem brains compared to dementia with Lewy bodies. BMC Neurosci. 2022;23(1):3. https:// doi. org/ 10. 1186/ s12868- 021- 00687-4. 

47. Oosterveld LP, Allen JC, Ng EYL, Seah S-H, Tay K-Y, Au W-L, et al. Greater motor progression in patients with Parkinson disease who carry _LRRK2_ risk variants. Neurology. 2015;85(12):1039–42. https:// doi. org/ 10. 1212/ WNL. 00000 00000 001953. 

48. Chen Z-C, Zhang W, Chua L-L, Chai C, Li R, Lin L, et al. Phosphorylation of amyloid precursor protein by mutant LRRK2 promotes AICD activity and neurotoxicity in Parkinson’s disease. Sci Signal. 2017;10(488): eaam6790. https:// doi. org/ 10. 1126/ scisi gnal. aam67 90. 

49. Zhang Z-W, Tu H, Jiang M, Vanan S, Chia SY, Jang S-E, et al. The APP intracellular domain promotes _LRRK2_ expression to enable feed-forward neurodegenerative mechanisms in Parkinson’s disease. Sci Signal. 2022;15(748): eabk3411. https:// doi. org/ 10. 1126/ scisi gnal. abk34 11. 

50. Larocca JN, Norton WT. Isolation of myelin. Curr Protoc Cell Biol. 2006;33(1). https:// doi. org/ 10. 1002/ 04711 43030. cb032 5s33. Cited 8 May 2024. 

51. Bordt EA, Block CL, Petrozziello T, Sadri-Vakili G, Smith CJ, Edlow AG, et al. Isolation of microglia from mouse or human tissue. STAR Protoc. 2020;1(1):100035. https:// doi. org/ 10. 1016/j. xpro. 2020. 100035. 

52. Wang Q, Antone J, Alsop E, Reiman R, Funk C, Bendl J, et al. Single cell transcriptomes and multiscale networks from persons with and without Alzheimer’s disease. Nat Commun. 2024;15(1): 5815. https:// doi. org/ 10. 1038/ s41467- 024- 49790-0. 

53. Wang C, Acosta D, McNutt M, Bian J, Ma A, Fu H, et al. A single-cell and spatial RNA-seq database for Alzheimer’s disease (ssREAD). Nat Commun. 2024;15(1): 4710. https:// doi. org/ 10. 1038/ s41467- 024- 49133-z. 

54. Schirmer L, Velmeshev D, Holmqvist S, Kaufmann M, Werneburg S, Jung D, et al. Neuronal vulnerability and multilineage diversity in multiple sclerosis. Nature. 2019;573(7772):75–82. https:// doi. org/ 10. 1038/ s41586- 019- 1404-z. 

55. Li Q, Cheng Z, Zhou L, Darmanis S, Neff NF, Okamoto J, et al. Developmental heterogeneity of microglia and brain myeloid cells revealed by deep single-cell RNA sequencing. Neuron. 2019;101(2):207–223.e10. https:// doi. org/ 10. 1016/j. neuron. 2018. 12. 006. 

56. Depp C, Sun T, Sasmita AO, Spieth L, Berghoff SA, Nazarenko T, et al. Myelin dysfunction drives amyloid-β deposition in models of Alzheimer’s disease. Nature. 2023;618(7964):349–57. https:// doi. org/ 10. 1038/ s41586- 023- 06120-6. 

57. Pietrzak M, Papp A, Curtis A, Handelman SK, Kataki M, Scharre DW, et al. Gene expression profiling of brain samples from patients with Lewy body dementia. Biochem Biophys Res Commun. 2016;479(4):875–80. https:// doi. org/ 10. 1016/j. bbrc. 2016. 09. 114. 

58. Mathys H, Davila-Velderrain J, Peng Z, Gao F, Mohammadi S, Young JZ, et al. Single-cell transcriptomic analysis of Alzheimer’s disease. Nature. 2019;570(7761):332–7. https:// doi. org/ 10. 1038/ s41586- 019- 1195-2. 

59. Lau SF, Cao H, Fu AKY, Ip NY. Single-nucleus transcriptome analysis reveals dysregulation of angiogenic endothelial cells and neuroprotective glia in Alzheimer’s disease. Proc Natl Acad Sci. 2020;117(41):25800– 9. https:// doi. org/ 10. 1073/ pnas. 20087 62117. 

60. Rajkumar AP, Bidkhori G, Shoaie S, Clarke E, Morrin H, Hye A, et al. Postmortem cortical transcriptomics of Lewy body dementia reveal mitochondrial dysfunction and lack of neuroinflammation. Am J Geriatr Psychiatry. 2020;28(1):75–86. https:// doi. org/ 10. 1016/j. jagp. 2019. 06. 007. 

61. Feleke R, Reynolds RH, Smith AM, Tilley B, Taliun SAG, Hardy J, et al. Cross-platform transcriptional profiling identifies common and distinct molecular pathologies in Lewy body diseases. Acta Neuropathol (Berl). 2021;142(3):449–74. https:// doi. org/ 10. 1007/ s00401- 021- 02343-x. 

62. Domingues HS, Portugal CC, Socodato R, Relvas JB. Oligodendrocyte, astrocyte, and microglia crosstalk in myelin development, damage, and 

repair. Front Cell Dev Biol. 2016;4. https:// doi. org/ 10. 3389/ fcell. 2016. 00071. Cited 24 Apr 2024. 

63. Hu X, Geng P, Zhao X, Wang Q, Liu C, Guo C, et al. The NG2-glia is a potential target to maintain the integrity of neurovascular unit after acute ischemic stroke. Neurobiol Dis. 2023;180: 106076. https:// doi. org/ 10. 1016/j. nbd. 2023. 106076. 

64. Yamada T, Akiyama H, McGeer PL. Complement-activated oligodendroglia: a new pathogenic entity identified by immunostaining with antibodies to human complement proteins C3d and C4d. Neurosci Lett. 1990;112(2–3):161–6. https:// doi. org/ 10. 1016/ 0304- 3940(90) 90196-G. 

65. Dal Bianco A, Bradl M, Frischer J, Kutzelnigg A, Jellinger K, Lassmann H. Multiple sclerosis and Alzheimer’s disease. Ann Neurol. 2008;63(2):174– 83. https:// doi. org/ 10. 1002/ ana. 21240. 

66. Matute C, Ransom BR. Roles of white matter in central nervous system pathophysiologies. ASN Neuro. 2012;4(2): AN20110060. https:// doi. org/ 10. 1042/ AN201 10060. 

67. Back SA, Kroenke CD, Sherman LS, Lawrence G, Gong X, Taber EN, et al. White matter lesions defined by diffusion tensor imaging in older adults. Ann Neurol. 2011;70(3):465–76. https:// doi. org/ 10. 1002/ ana. 22484. 

68. Salat DH, Kaye JA, Janowsky JS. Prefrontal gray and white matter volumes in healthy aging and Alzheimer disease. Arch Neurol. 1999;56(3): 338. https:// doi. org/ 10. 1001/ archn eur. 56.3. 338. 

69. Agosta F, Pievani M, Sala S, Geroldi C, Galluzzi S, Frisoni GB, et al. White matter damage in Alzheimer disease and its relationship to gray matter atrophy. Radiology. 2011;258(3):853–63. https:// doi. org/ 10. 1148/ radiol. 10101 284. 

70. Femminella GD, Dani M, Wood M, Fan Z, Calsolaro V, Atkinson R, et al. Microglial activation in early Alzheimer trajectory is associated with higher gray matter volume. Neurology. 2019. https:// doi. org/ 10. 1212/ WNL. 00000 00000 007133. 

71. Nicastro N, Malpetti M, Mak E, Williams GB, Bevan-Jones WR, Carter SF, et al. Gray matter changes related to microglial activation in Alzheimer’s disease. Neurobiol Aging. 2020;94:236–42. https:// doi. org/ 10. 1016/j. neuro biola ging. 2020. 06. 010. 

72. Schulz J, Pagano G, Fernández Bonfante JA, Wilson H, Politis M. Nucleus basalis of Meynert degeneration precedes and predicts cognitive impairment in Parkinson’s disease. Brain. 2018;141(5):1501–16. https:// doi. org/ 10. 1093/ brain/ awy072. 

73. Hanig J, Negi G. Myelin: structure, function, pathology, and targeted therapeutics. In: Handbook of developmental neurotoxicology. Elsevier; 2018. p. 33–52. https:// doi. org/ 10. 1016/ B978-0- 12- 809405- 1. 00004-3. Cited 24 Apr 2024. 

74. Sams EC. Oligodendrocytes in the aging brain. Neuronal Signal. 2021;5(3):NS20210008. https:// doi. org/ 10. 1042/ NS202 10008. 

75. Bouhrara M, Reiter DA, Bergeron CM, Zukley LM, Ferrucci L, Resnick SM, et al. Evidence of demyelination in mild cognitive impairment and dementia using a direct and specific magnetic resonance imaging measure of myelin content. Alzheimers Dement. 2018;14(8):998–1004. https:// doi. org/ 10. 1016/j. jalz. 2018. 03. 007. 

76. Marner L, Nyengaard JR, Tang Y, Pakkenberg B. Marked loss of myelinated nerve fibers in the human brain with age. J Comp Neurol. 2003;462(2):144–52. https:// doi. org/ 10. 1002/ cne. 10714. 

77. Bartzokis G. Age-related myelin breakdown: a developmental model of cognitive decline and Alzheimer’s disease. Neurobiol Aging. 2004;25(1):5–18. https:// doi. org/ 10. 1016/j. neuro biola ging. 2003. 03. 001. 

78. Gong Z, Bilgel M, Kiely M, Triebswetter C, Ferrucci L, Resnick SM, et al. Lower myelin content is associated with more rapid cognitive decline among cognitively unimpaired individuals. Alzheimers Dement. 2023;19(7):3098–107. https:// doi. org/ 10. 1002/ alz. 12968. 

79. Berglund R, Guerreiro-Cacais AO, Adzemovic MZ, Zeitelhofer M, Lund H, Ewing E, et al. Microglial autophagy–associated phagocytosis is essential for recovery from neuroinflammation. Sci Immunol. 2020;5(52): eabb5077. https:// doi. org/ 10. 1126/ sciim munol. abb50 77. 

80. Marsh SE, Blurton-Jones M. Examining the mechanisms that link β-amyloid and α-synuclein pathologies. Alzheimers Res Ther. 2012;4(2):11. https:// doi. org/ 10. 1186/ alzrt 109. 

81. Moussaud S, Jones DR, Moussaud-Lamodière EL, Delenclos M, Ross OA, McLean PJ. Alpha-synuclein and tau: teammates in neurodegeneration? Mol Neurodegener. 2014;9(1): 43. https:// doi. org/ 10. 1186/ 1750- 1326-9- 43. 

Chia _et al. Genome Medicine  (2025) 17:92_ 

Page 22 of 22 

82. Togo T, Akiyama H, Iseki E, Kondo H, Ikeda K, Kato M, et al. Occurrence of T cells in the brain of Alzheimer’s disease and other neurological diseases. J Neuroimmunol. 2002;124(1–2):83–92. https:// doi. org/ 10. 1016/ S0165- 5728(01) 00496-9. 

83. Amin J, Holmes C, Dorey RB, Tommasino E, Casal YR, Williams DM, et al. Neuroinflammation in dementia with Lewy bodies: a human postmortem study. Transl Psychiatry. 2020;10(1): 267. https:// doi. org/ 10. 1038/ s41398- 020- 00954-8. 

84. Kaya I, Jennische E, Lange S, Tarik Baykal A, Malmberg P, Fletcher JS. Brain region-specific amyloid plaque-associated myelin lipid loss, APOE deposition and disruption of the myelin sheath in familial Alzheimer’s disease mice. J Neurochem. 2020;154(1):84–98. https:// doi. org/ 10. 1111/ jnc. 14999. 

85. Qin J, Ma Z, Chen X, Shu S. Microglia activation in central nervous system disorders: a review of recent mechanistic investigations and development efforts. Front Neurol. 2023;14: 1103416. https:// doi. org/ 10. 3389/ fneur. 2023. 11034 16. 

86. Barnes-Vélez JA, Aksoy Yasar FB, Hu J. Myelin lipid metabolism and its role in myelination and myelin maintenance. Innovation (Camb). 2023;4(1): 100360. https:// doi. org/ 10. 1016/j. xinn. 2022. 100360. 

87. Christie RH, Freeman M, Hyman BT. Expression of the macrophage scavenger receptor, a multifunctional lipoprotein receptor, in microglia associated with senile plaques in Alzheimer’s disease. Am J Pathol. 1996;148(2):399–403 PMID: 8579103. 

88. Khoury JE, Hickman SE, Thomas CA, Cao L, Silverstein SC, Loike JD. Scavenger receptor-mediated adhesion of microglia to β-amyloid fibrils. Nature. 1996;382(6593):716–9. https:// doi. org/ 10. 1038/ 38271 6a0. 

89. Kong F-Q, Zhao S-J, Sun P, Liu H, Jie J, Xu T, et al. Macrophage MSR1 promotes the formation of foamy macrophage and neuronal apoptosis after spinal cord injury. J Neuroinflammation. 2020;17(1): 62. https:// doi. org/ 10. 1186/ s12974- 020- 01735-2. 

90. for the PREVENT-AD research group, Miron J, Picard C, Labonté A, Auld D, Poirier J. MSR1 and NEP are correlated with Alzheimer’s disease amyloid pathology and apolipoprotein alterations. J Alzheimers Dis. 2022;86(1):283–96. https:// doi. org/ 10. 3233/ JAD- 215410. 

91. Edgar JM, McLaughlin M, Werner HB, McCulloch MC, Barrie JA, Brown A, et al. Early ultrastructural defects of axons and axon–glia junctions in mice lacking expression of _Cnp1_ . Glia. 2009;57(16):1815–24. https:// doi. org/ 10. 1002/ glia. 20893. 

92. Edgar JM, McLaughlin M, Yool D, Zhang S-C, Fowler JH, Montague P, et al. Oligodendroglial modulation of fast axonal transport in a mouse model of hereditary spastic paraplegia. J Cell Biol. 2004;166(1):121–31. https:// doi. org/ 10. 1083/ jcb. 20031 2012. 

93. Chi L-M, Wang X, Nan G-X. In silico analyses for molecular genetic mechanism and candidate genes in patients with Alzheimer’s disease. Acta Neurol Belg. 2016;116(4):543–7. https:// doi. org/ 10. 1007/ s13760- 016- 0613-6. 

94. Muraoka S, Jedrychowski MP, Yanamandra K, Ikezu S, Gygi SP, Ikezu T. Proteomic profiling of extracellular vesicles derived from cerebrospinal fluid of Alzheimer’s disease patients: a pilot study. Cells. 2020;9(9): 1959. https:// doi. org/ 10. 3390/ cells 90919 59. 

system. Summ Immunol. 2014;141(3):302-313. https:// doi. org/ 10. 1111/ imm. 2014. 141. issue-3. https:// doi. org/ 10. 1111/ imm. 12163. 

100. Rahimian R, Perlman K, Canonne C, Mechawar N. Targeting microglia–oligodendrocyte crosstalk in neurodegenerative and psychiatric disorders. Drug Discov Today. 2022;27(9):2562-73. https:// doi. org/ 10. 1016/j. drudis. 2022. 06. 015. 

101. McNamara N, Munro D, Bestard-Cuche N, Uyeda A, Bogie JF, Hoffmann A, Holloway R, Molina-Gonzalez I, Askew K, Mitchell S, Mungall W, et al. Microglia regulate central nervous system myelin growth and integrity. Abstr Nat. 2023;613(7942):120-9. https:// doi. org/ 10. 1038/ s41586- 022- 05534-y. 

102. Santos EN, Fields RD. Regulation of myelination by microglia. Sci Adv. 2021;7(50). https:// doi. org/ 10. 1126/ sciadv. abk11 31. 

103. Hammel G, Zivkovic S, Ayazi M, Ren Y. Consequences and mechanisms of myelin debris uptake and processing by cells in the central nervous system. Cellular Immunology. 2022;380:104591. https:// doi. org/ 10. 1016/j. celli mm. 2022. 104591. 

104. Safaiyan S, Kannaiyan N, Snaidero N, Brioschi S, Biber K, Yona S, Edinger AL, Jung S, Rossner MJ, Simons M. Age-related myelin degradation burdens the clearance function of microglia during aging. Nature Neuroscience. 2016;19(8)995-8. https:// doi. org/ 10. 1038/ nn. 4325. 

105. Wu FH, Yuan Y, Li D, Liao SJ, Yan B, Wei JJ, Zhou YH, Zhu JH, Zhang GM, Feng ZH. Extracellular HSPA1A promotes the growth of hepatocarcinoma by augmenting tumor cell proliferation and apoptosis-resistance. Cancer Letters. 2012;317(2):157-164. https:// doi. org/ 10. 1016/j. canlet. 2011. 11. 020. 

106. Nakamura T, Hinagata JI, Tanaka T, Imanishi T, Wada Y, Kodama T, Doi T. HSP90 HSP70 and GAPDH Directly Interact with the Cytoplasmic Domain of Macrophage Scavenger Receptors. Biochemical and Biophysical Research Communications. 2002;290(2):858-64. https:// doi. org/ 10. 1006/ bbrc. 2001. 6271. 

107. Germain PL, Lun A, Meixide CG, Macnair W, Robinson MD. (2021) Doublet identification in single-cell sequencing data using scDblFinder. F1000Research. 2021;10:979. https:// doi. org/ 10. 12688/ f1000 resea rch. https:// doi. org/ 10. 12688/ f1000 resea rch. 73600.2. 

108. Jinmiao Chen, Mengwei Li, Xiaomeng Zhang et al. FastIntegration: a fast and high-capacity version of Seurat Integration for large-scale integration of single-cell data, PREPRINT (Version 1) available at Research Square. 2022. https:// doi. org/ 10. 21203/ rs.3. rs- 16437 94/ v1. 

109. Chia SY, Li M, Li Z, Tu H, Lee JWL, Qiu L, Ling J, Reynolds R, Albani S, Tan EK, Ng ASL, Chen J, Li Z. Single-nucleus transcriptomics reveals a distinct microglial state and increased MSR1-mediated phagocytosis as common features across dementia subtypes, NCBI GEO, GSE303823 (2025). 

### **Publisher’s Note** 

Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations. 

95. Dong Y, Li T, Ma Z, Zhou C, Wang X, Li J. HSPA1A, HSPA2, and HSPA8 are potential molecular biomarkers for prognosis among HSP70 family in Alzheimer’s disease. Dis Markers. 2022;2022:1–16. https:// doi. org/ 10. 1155/ 2022/ 94803 98. 

96. Chen Y, Li Z, Ge X, Lv H, Geng Z. Identification of novel hub genes for Alzheimer’s disease associated with the hippocampus using WGCNA and differential gene analysis. Front Neurosci. 2024;18: 1359631. https:// doi. org/ 10. 3389/ fnins. 2024. 13596 31. 

97. Chia SY, Li M, Li Z, Tu H, Lee JWL, Qiu L, Ling J, Reynolds R, Albani S, Tan EK, Ng ASL, Chen J, Zeng L. Single-nucleus transcriptomics reveals a distinct microglial state and increased MSR1-mediated phagocytosis as common features across dementia subtypes. Zenodo; 2024. https:// doi. org/ 10. 5281/ zenodo. 11107 597. 

98. Chia SY, Li M, Li Z, Tu H, Lee JWL, Qiu L, Ling J, Reynolds R, Albani S, Tan EK, Ng ASL, Chen J, Zeng L. Single-nucleus transcriptomics reveals a distinct microglial state and increased MSR1-mediated phagocytosis as common features across dementia subtypes. Github; 2025. 

99. Peferoen L, Kipp M, van der Valk P, van Noort JM, Amor S. Oligodendrocyte‐microglia cross‐talk in the central nervous 


