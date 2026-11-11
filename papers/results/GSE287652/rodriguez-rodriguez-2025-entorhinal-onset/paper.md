<!-- source: 2024.12.31.630881v3.full.pdf; backend: pymupdf4llm; pages: all -->
# 2024.12.31.630881v3.full

bioRxiv preprint doi: https://doi.org/10.1101/2024.12.31.630881; this version posted February 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

Rodriguez-Rodriguez et al., 29 January 2025 – preprint copy - BioRxiv 

# **<mark>Cell-type specific profiling of human entorhinal cortex at the onset of Alzheimer’s disease neuropathology</mark>** 

Patricia Rodriguez-Rodriguez<sup>1#*</sup> , Wei Wang<sup>2</sup> , Christina Tsagkogianni<sup>1</sup> , Irena Feng<sup>3</sup> , Ana Morello-Megias<sup>3</sup> , Kaahini Jain<sup>3</sup> , Vilma Alanko<sup>1</sup> , Han-Ali Kahvecioglu<sup>3</sup> , Elyas Mohammadi<sup>1</sup> , Xiaofei Li<sup>1</sup> , Marc Flajolet<sup>4</sup> , Anna Sandebring-Matton<sup>1</sup> , Silvia Maioli<sup>1</sup> , Noemi Vidal<sup>5</sup> , Ana Milosevic<sup>6</sup> , Jean-Pierre Roussarie<sup>3#*</sup> . 

1 Department of Neurobiology Care Sciences and Society, Karolinska Institute. Stockholm, Sweden. 

2 Bioinformatics Resource Center, The Rockefeller University. New York, NY, USA. 

3 Boston University Chobanian & Avedisian School of Medicine. Boston, MA, USA. 

4 Jillion Therapeutics Inc., New York, NY, USA. 

5 Pathology department. Biobank HUB-ICO-IDIBELL, University Hospital of Bellvitge. Barcelona, Spain. 

6 Laboratory of Developmental Genetics, The Rockefeller University. New York, NY, USA. 

> # These authors contributed equally to this work. 

- Correspondence to: <u>jproussa@bu.edu, patricia.rodriguez.rodriguez@ki.se</u> 

## **Abstract** 

<mark>Neurons located in layer II of the entorhinal cortex (ECII) are the primary site of pathological tau accumulation and neurodegeneration at preclinical stages of Alzheimer’s disease (AD).  Exploring the alterations that underlie the early degeneration of these cells is essential to develop therapies that curb the disease before symptom onset. Here we performed cell-type specific profiling of human EC at the onset of AD neuropathology.  We identify an early response to amyloid pathology by microglia and oligodendrocytes.  Importantly, we provide the first insight into neuronal alterations that coincide with incipient tau pathology: the signaling pathway for Reelin, recently shown to be a major AD resilience gene is dysregulated in ECII neurons, while the secreted synaptic organizer molecules NPTX2 and CBLN4, emerging AD biomarkers, are downregulated in surrounding neurons. By uncovering the complex multicellular landscape of EC at these early AD stages, this study paves the way for detailed characterization of the mechanisms governing NFT formation and opens long-needed novel therapeutic avenues.</mark> 

**Keywords:** Alzheimer’s disease, preclinical, selective vulnerability, human postmortem brain tissue, entorhinal, snRNAseq. **Abbreviations:** AD = Alzheimer’s Disease; ADN = AD neuropathology; CGE = caudal ganglionic eminence; CSF = cerebrospinal fluid; DAM = disease associated microglia; DEGs = differentially expressed genes; DGE = differential gene expression; EC = entorhinal cortex; ECII = entorhinal cortex layer II; FANS= fluorescence activated nuclei sorting; GWAS = genome wide association study; ISH= in-situ hybridization; MGE = medial ganglionic eminence; NFTs = Neurofibrillary tangles; PFC = prefrontal cortex; PET = positron emission tomography. 

## **Introduction** 

Alzheimer’s disease (AD) is characterized by a long preclinical phase, in which pathological alterations silently build up for years before the first symptoms appear. During these presymptomatic stages, amyloid beta (Ab) pathology accumulates across the hippocampus and cortex, while neurofibrillary tangles (NFTs) of hyperphosphorylated tau protein first appear in the layer II of the entorhinal cortex (EC)<sup>1-3</sup> . Patients start to experience symptoms once neurodegeneration in the EC is already advanced and NFTs have spread to other brain regions<sup>4</sup> . 

While major progress has been made to decipher the neuroinflammatory environment that accompanies neuronal pathologies, little is known about the neuronal genes and pathways that are responsible for NFT buildup in specific neurons and for their degeneration. One reason for this knowledge gap is that genome-wide association studies 

(GWAS) have mostly identified microglial genes until now, although whole genome sequencing studies<sup>5-7</sup> and functional genomics strategies to analyze GWAS data<sup>8</sup> are starting to reveal neuronal disease-associated pathways. For instance, a recent study reported that an individual with a rare gain of function mutation in the _RELN_ gene (RELN COLBOS),  that encodes the protein Reelin, was resilient to autosomal dominant AD, showing low tau burden in the EC despite high amyloid load, and a 25 year-delay in cognitive impairment from the expected onset<sup>9</sup> . Interestingly, Reelin, a secreted protein that can inhibit tau kinases via its receptors APOER2 and VLDLR, is highly enriched in ECII neurons. While a failing Reelin pathway could therefore underlie early EC pathology, evidence that this is indeed an early event in AD pathogenesis is still missing. 

Uncovering the alterations that take place in the EC at the earliest stages of AD is essential to design treatment strategies that can curb 

1 

bioRxiv preprint doi: https://doi.org/10.1101/2024.12.31.630881; this version posted February 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

Rodriguez-Rodriguez et al., 29 January 2025 – preprint copy - BioRxiv 

clinical disease onset and progression, as therapeutic efforts might be of limited efficacy if they are implemented after a significant number of these neurons have died. Furthermore, toxic tau fibrils have been shown to spread from the EC to other regions where they can act as a template for new fibril formation<sup>10</sup> . The selective vulnerability of ECII also offers a unique opportunity to parse out some of the earliest molecular events in AD pathogenesis, before broader network dysfunction and inflammation perturb virtually every cell in the area and downstream pathological and compensatory mechanisms challenge the identification of pathways that initiate neurodegeneration. 

Single-nucleus RNA-sequencing (snRNAseq) is a powerful tool for deciphering the molecular underpinnings of complex multicellular diseases like AD but capturing disease onset is challenging. NFT formation and degeneration of ECII neurons peak before AD symptoms become apparent<sup>4, 11, 12</sup> . The optimal time point to evidence changes responsible for disease onset is therefore years before a clinical diagnosis is even possible, during Braak stages I or II of NFT deposition. Difficulties in obtaining _postmortem_ EC tissue at very early Braak stages has led to the study of other regions that get affected at later stages, or of the EC after a clinical diagnosis (Braak stage III or higher)<sup>13-18</sup> . A couple of recent single-nucleus RNA-sequencing (snRNAseq) studies included the EC from individuals at very early Braak stages<sup>19, 20</sup> . Unfortunately, either due to relatively low nuclei counts or to an inadequate cohort design to test incipient preclinical pathology, they fell short of revealing molecular pathways that could be responsible for neuronal pathology. 

In the current study, we perform an in-depth analysis of the molecular changes taking place in the human EC at the earliest stages of AD neuropathology deposition by combining snRNAseq and fluorescence-activated nucleus sorting-sequencing (FANS-seq) for deeper profiling of neuronal populations. We compare a cohort of postmortem EC tissue from individuals devoid of any histopathological mark of AD with individuals asymptomatic at death but with both amyloid and tau pathology. This group, which would have most likely progressed into AD, represents the first stage of a biological definition of AD<sup>21</sup> . Accompanying a prototypical disease-associated microglia phenotype likely triggered by amyloid accumulation, we find neuronal downregulation of AD biomarkers NPTX2 and CBLN4. More remarkably, we provide compelling evidence for Reelin signaling dysregulation in ECII neurons, indicating that this pathway plays a pivotal role in the disease onset. 

## **Results** 

### **Sample cohort, brain region selection and cell-type diversity identification.** 

The earliest events that take place in the EC during the AD continuum happen before an individual meets clinical AD diagnostic criteria. Identifying these events thus requires the use of _postmortem_ tissue from asymptomatic individuals with AD neuropathological hallmarks in the EC. We thus obtained _postmortem_ EC samples with either a Braak II histopathological classification that we will refer to as 

Alzheimer’s disease neuropathology (ADN1-ADN5) or with no tau pathology (C1-C5) ( **Supplementary Table 1** ). We first investigated the presence of AD pathology within the EC to verify that the selected samples met our categorization criteria (absence vs. presence of AD-type neuropathology in C vs. ADN samples). Immunofluorescence staining for amyloid (6E10) and thioflavin S in the EC confirmed the absence of amyloid and tau pathology in C1-C4 and the presence of both amyloid and tau pathology in ADN2-ADN5. On the other hand, C5 and ADN1 were excluded from our comparative analysis because C5 showed extensive amyloid pathology while ADN1 had none ( **Extended Data Fig. 1** ). For an in-depth characterization of the different cell types of the human EC we performed single-nuclei RNA-seq (snRNA-seq) in nuclei isolated from fresh frozen EC brain tissue from C1-C5 and ADN1ADN5. These same nuclei suspensions were also stained for neuron markers and subjected to fluorescence-activated nucleus sorting (FANS) followed by bulk RNA-seq for population-level profiling ( **Fig. 1a** ). 

After filtering out low-quality nuclei (methods), we obtained expression profiles from a total of 27,706 nuclei ( **Fig. 1b** ). As observed in **Fig. 1c** nuclei from all samples integrated well. Clustering of these nuclei identified 8 major brain cell types based on the expression profile of literature-based cell-type specific markers<sup>15</sup> : 39% excitatory neurons ( _SLC17A7_ ), 28% mature oligodendrocytes ( _MOBP, MAG_ ), 10% inhibitory neurons ( _GAD1, GAD2_ ), 9.4% astrocytes ( _AQP4, GJA1_ ), 5.3% microglia ( _CSF1R, P2RY12_ ), 4.6% oligodendrocyte progenitor cells (OPCs; _VCAN_ , _PDGFRA_ ), 1.8% pericytes ( _STEAP4, JAG1_ ) and 1.2% endothelial cells ( _FLT1, CLDN5_ ). The percentages of each of these cell types within the total cell population are similar to previously reported snRNA-seq data from the human cortex<sup>15</sup> , indicating that our dataset accurately captures all major cortical cell types ( **Fig. 1b and 1d** ). 

We first determined if the abundance of any cell type is already affected at the onset of AD neuropathology in the EC. To do so, we ran scCODA, a method that identifies compositional changes across groups (C1-C4 vs. ADN2-ADN5) for each cell type relative to the total cell population<sup>22</sup> . In agreement with a previous study<sup>19</sup> , we did not observe statistically significant differences in the abundance of any general cell type ( **Fig. 1e and 1f** ). We next performed pseudobulk differential gene expression (DGE) analysis for each cell-type and an indepth analysis of the abundance and gene expression changes in their subpopulations ( **Supplementary Data 1** ). 

### **Early microglia and oligodendrocyte reactivity to amyloid pathology and potential alterations in the glymphatic system.** 

We started our analysis by exploring the changes undergone by glial cells in the snRNA-seq data. Pseudobulk differential gene expression (DGE) followed by pathway analysis showed that, in general, glial populations are characterized by alterations in pathways related to cell stress, including changes in phagosome formation in microglia ( _P_ = 6.2 x10<sup>-3</sup> ); ubiquitination ( _P_ = 7.8 x 10<sup>-5</sup> ), aggrephagy ( _P_ = 7.9 x 10<sup>-4</sup> ) and heat shock stress response in astrocytes ( _P_ = 5.1 x 10<sup>-5</sup> ); OPCs and 

2 

bioRxiv preprint doi: https://doi.org/10.1101/2024.12.31.630881; this version posted February 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

Rodriguez-Rodriguez et al., 29 January 2025 – preprint copy - BioRxiv 



<!-- Start of picture text -->
a<br>ata© ©  Ga©  dada@ @ ssccctontmecizcFresh frozentissue Tissue“and nucerhomogenizationsomeon Nuclei“RNAsesorting ©")«(il @ Neun Nererasents" n<br>oaaaed Wa ww, f :<br>i" n le} / Single-nuclei oe<br>« ra) 7: b j ve TNAseg SeCxAd<br>b c<br>Tota nucle: 27,708 ores « conrnot © aw<br>ei pas<br>1.8% Oligodendrocytes :<br>B 28% fg<br>eee % Bee<br>omy Z a Poe Pe a Ted<br>Eneerie oe a “e =<br>ayo .<br>4 f=}seu Microglia 2<br>5 es" “ Oy<br>=<br>UMAP_1 Fy wars<br>d e ° % ‘wo<br>ww Bo? oo oe et il”. peo a So ms<br>Heesss 8s acrestores SSseas Se<br>ee 3 Miata =<br>ee . Oligodendrocytes:<br>ea eeee °° A Percent. . Expressedom PercyPs<br>e e @ 50<br>i? 3: fetes aks<br>P| ° ° Ho 3%en f<br>s 8 ee 5 Average Expression 804 CONTROL MBADN<br>|i8 se ry : I 21 2go<br>i eo e ° -<br>Slee S<br>33i. ee$3, 8k ¥& 21, Sa o@<br>§5528589995ze8SzSgosgeecshQs HESBSFasggesye 4595 gei& . #&avA° aer oe<br><!-- End of picture text -->

**_Fig. 1: Sample cohort, experimental outline and cell type diversity identification. a)_** _Schematic representation of the sample cohort and experimental approach. UMAP of the 27, 706 nuclei kept after quality control colored by b) cell-types identified (with their relative abundance) and c) by experimental group control and ADN samples._ **_d)_** _Dot plot of the expression profiles of the different cell-type signature genes._ **_e)_** _Relative contribution of the different samples to a certain cell-type population._ **_f)_** _Relative abundance of a certain cell-type population in each sample._ 

oligodendrocytes also showed alterations in heat shock stress response ( _P_ = 1.7 x 10<sup>-3</sup> and _P_ = 7.1 x 10<sup>-4</sup> , respectively) ( **Extended Data Fig. 2a-d and Supplementary Data 2** ). 

Studies in mice where only plaque pathology is present allow to isolate plaque-responsive gene expression programs. For instance, Chen et al. identified a set of plaque-induced genes (“PIGs”) in microglia 

and a myelination-related gene module (“OLIG” module) that was transiently going up in the vicinity of plaques<sup>23</sup> . To explore the possibility that changes in microglia and oligodendrocytes in early ADN are a direct response to plaques, we tested the overlap between the modules from Chen et al. and genes differentially expressed in ADN in microglia and oligodendrocytes. Excitingly, genes upregulated in ADN microglia and oligodendrocytes were enriched in genes from PIGs and OLIG module 

3 

bioRxiv preprint doi: https://doi.org/10.1101/2024.12.31.630881; this version posted February 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

Rodriguez-Rodriguez et al., 29 January 2025 – preprint copy - BioRxiv 

respectively (Wilcoxon rank sum test, _P_ = 0.0041 and < 2.2 x 10<sup>-16</sup> respectively), suggesting that amyloid plaques cause their upregulation ( **Extended Data Fig. 2e** ). Interestingly, one of the plaque-induced oligodendrocyte genes is _BIN1_ (log2FC = 0.5, _Padj_ = 2.3 x 10<sup>-03</sup> ), the second most significant genetic risk locus for late-onset AD after _APOE_<sup>_24_</sup> _._ 

We then subclustered the different glial subpopulations to characterize their alterations. We did not observe any changes in cell abundance for the different OPC (OPC_s0 – OPC_s3) and 

oligodendrocyte subpopulations (Oligo_s0 – Oligo_s7) ( **Extended Data Fig. 3a-b** ). Among all the different subtypes of glial cells, one microglia subcluster, Micro_s1, was significantly more abundant in ADN samples than in controls ( **Fig. 2a-b** ). Since marker genes for this microglia subtype included genes characteristic of disease-associated microglia (DAM) (e.g. _TYROBP, APOE, CLEC7A, CTSZ or CD63)_ ( **Supplementary Data 1** ), we tested if this cluster was significantly enriched in DAM signatures in mice. We found a significant enrichment of mouse DAM<sup>25</sup> or “activated-response microglia”<sup>26</sup> genes (Wilcoxon rank sum test _P_ < 2.2 x 10<sup>-16</sup> for both gene sets) ( **Fig. 2c** ). This cluster 

**_Fig. 2: Alterations in microglia and astrocyte populations at the onset of AD neuropathology. a)_** _UMAP of the different microglia subpopulations and dot plot of the expression profiles of prototypical microglia states signature genes._ **_b)_** _Upper panel: relative contribution of the different samples to a certain subpopulation; lower panel: abundance of a certain cell subtype in each sample. The asterisk represents significance in the abundance of a cell subtype by scCODA._ **_c)_** _Venn diagram of the overlap between genes enriched in Micro_s1 and DAM and ARM signature genes from 2 different studies in the mouse brain._ **_d)_** _Venn diagram showing the overlap between genes enriched in Micro_s1 and a DAM gene signature described in human AD (M3 in Sun et al.)._ **_e)_** _Venn diagram of the overlap between genes enriched in Micro_s1 and plaque-induced genes (PIGs) identified in the mouse._ **_f)_** _UMAP of the different astrocyte subpopulations and dot plot of the expression profiles of prototypical astrocyte subtypes signature genes._ **_g)_** _Upper panel: relative contribution of the different samples to a certain subpopulation; lower panel: abundance of a certain cell subtype in each sample._ **_h)_** _Volcano plot of the differentially expressed genes between control and ADN in Astro_s2._ 

4 

bioRxiv preprint doi: https://doi.org/10.1101/2024.12.31.630881; this version posted February 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

Rodriguez-Rodriguez et al., 29 January 2025 – preprint copy - BioRxiv 

also significantly overlaps with a human microglia subtype previously described in _postmortem_ prefrontal cortex (PFC)<sup>14</sup> (MG3, Wilcoxon rank sum test _P_ < 2.2 x 10<sup>-16</sup> ) ( **Fig. 2d** ). To explore if amyloid plaques could trigger the Micro_s1 population, we turned again to genes identified by Chen et al. as Aβ-induced genes. These PIGs, mostly microglial, were significantly enriched exclusively in Micro_s1 (Wilcoxon rank sum test _P_ = 1.2 x 10<sup>-9</sup> ) ( **Fig. 2e** ), suggesting that this cluster represents microglial cells responding to amyloid accumulation. 

While we did not find statistically significant changes in the abundance of astrocyte subpopulations with scCODA, Astro_s3, enriched in reactive astrocyte markers ( _GFAP, CD44_ and _TNC)_ ( **Fig. 2f** ), showed a trend towards increased abundance in ADN samples ( **Fig. 2g** ). Interestingly, however, of all astrocyte subclusters, Astro_s2, characterized by higher expression of homeostatic genes (e.g. _SLC1A2_ , _NRXN1_ and _GPC5)_ ( **Fig. 2h** ), showed the highest number of differentially expressed genes (DEGs) by pseudobulk DGE analysis ( **Supplementary Data 1** ). The top upregulated gene in this subgroup of astrocytes was _AQP4_ (log2FC = 1.23, _Padj_ = 3.67 x 10<sup>-07</sup> ) ( **Fig. 2e** ). _AQP4_ codes for the water channel aquaporin 4, essential for brain waste clearance through the glymphatic system<sup>27-29</sup> . This therefore suggests that changes in the function of the glymphatic system could be an early event in AD neuropathology within the EC. 

### **Parvalbumin and Vip interneurons dysfunction.** 

Analysis of the DEGs in inhibitory neurons by pseudobulk DGE analysis between ADN and control samples revealed alterations in several pathways associated with intercellular communication, including integrin cell surface interactions ( _P_ = 6.5 x 10<sup>-4</sup> ), tight and gap junction signaling (both pval = 0.013) and eNOS signaling ( _P_ = 7.9 x 10<sup>-7</sup> ) ( **Fig. 3a** ) ( **Supplementary Data 2** ). _FBN2_ was one of the top upregulated genes in these cells (log2FC = 1.3, _Padj_ = 1.5 x 10<sup>-5</sup> ). Notably, a very recent GWAS study based on whole genome sequencing data identified a new common variant (rs147450666) proximal to the _FBN2_ locus that is protective against AD<sup>30</sup> . These cells also showed a significant downregulation of _RELN_ (log2FC = -0.66, _P_ = 3.5 x 10<sup>-2</sup> ), _SPRY4-AS1_ (log2FC = -1.5, _Padj_ = 2.7 x 10<sup>-3</sup> ) and _FGF1_ (log2FC = -0.9, _Padj_ = 1.1 x 10<sup>-2</sup> ) ( **Fig. 3a and Supplementary Data 1** ). _FGF1_ and _SPRY4-AS1_ (also known as _LOC101926941_ ) belong to the same genomic locus, which suggests a general downregulation of the whole locus. Interestingly, a single nucleotide polymorphism (SNP) in _SPRY4-AS1_ , rs3850579, showed a suggestive association with AD in a GWAS of neuropathologyverified cases ( _P_ = 7.1 x 10<sup>-6</sup> )<sup>31</sup> . 

Clustering of inhibitory neurons revealed 9 subclusters (Inh_s0 – Inh_s8) that represented all the major types of inhibitory neuron subpopulations ( **Fig. 3b** ). Analysis of the PFC at more advanced disease stages reported loss of SST and RELN-LAMP5 interneurons<sup>13</sup> , and a recent study in this same region on individuals with low amyloid burden found decreased levels in NDNF-PROX1 interneurons<sup>32</sup> . In agreement with the study by Leng et al<sup>19</sup> , we did not observe differences in the abundance of any interneuron subpopulation at this early stage of neuropathology deposition ( **Fig. 3c** ). On the other hand, pseudobulk DGE 

analysis showed major alterations in the transcriptional profiles of VIP (Inh_s0) and parvalbumin (PV, Inh_s1) interneurons ( **Fig. 3d and Supplementary Data1** ). Genes from the Speedy/RINGO family ( _SPDYE2_ , _SPDYE3 –_ located in a genome-wide significant AD locus<sup>33</sup> - and _SPDYE21P_ ) and regulators of cyclin-dependent kinases were commonly downregulated in both interneuron subtypes ( **Fig. 3e** ). Other gene expression changes were subtype-specific, like _ENC1_ upregulation in VIP interneurons (log2FC = 1.31, _Padj_ = 2.6 x 10<sup>-3</sup> ), an autophagy modulator that has been suggested to play a role in cognitive resilience in the presence of ageing-related neuropathologies<sup>34</sup> . _FGF1_ was downregulated in PV interneurons (log2FC = -1.97, _Padj_ = 3.3 x 10<sup>-4</sup> ). Together these results suggest the presence of early abnormalities in inhibitory neurons, in particular PV and VIP inhibitory neurons. 

### **Excitatory neuron subpopulations in the human entorhinal cortex and their alterations at early AD** 

### **neuropathology.** 

Pseudobulk DGE and pathway analysis of EC excitatory neurons showed alterations in CREB ( _P_ = 0.003), nNOS ( _P_ =0.03) and HIFa ( _P_ = 0.028) signaling ( **Fig. 4a and Supplementary Data 2** ). Changes in these pathways are suggestive of early alterations in neuronal excitability that can accompany tau accumulation<sup>35</sup> . Interestingly, _RELN_ was highly downregulated in these cells (log2FC = -2.88, _Padj_ = 4.2 x 10<sup>-</sup> 4) ( **Fig. 4a and Supplementary Data 1** ). 

The large diversity of excitatory neuron subpopulations can result in overall modest numbers of nuclei for each of them, making it difficult to accurately identify cell subtypes. To overcome this limitation, we integrated excitatory neurons from a previously published dataset on the human EC at very early Braak stages (Leng et al.<sup>19</sup> ; Braak 0 or II, 3 and 4 samples respectively) with our excitatory neurons ( **Fig. 4b** ). As observed in **Extended Data Fig. 4a** , samples from both datasets integrated well. 

This approach allowed us to identify a total of 15 excitatory neuron subpopulations (Exc_s0 – Exc_s14) ( **Fig. 4b** ). Although molecular markers are still missing for the various neuron subtypes of human EC, _RELN_ is known to be expressed at high levels in perforant path-forming layer II neurons (stellate/fan) across species, including humans<sup>36-38</sup> , in addition to several inhibitory neuron subpopulations<sup>36-38</sup> . Among our excitatory neuron populations, Exc_s4 and Exc_s12 were significantly enriched in _RELN_ ( **Supplementary Data 1** ) _._ These clusters might therefore constitute vulnerable layer II neurons. Besides _RELN_ , Exc_s4 was also enriched in _CALB1_ , a marker for pyramidal neurons from layer II/III in non-human primates and mouse<sup>39, 40</sup> , and in _BMPR1B,_ previously suggested to be enriched in layer II neurons<sup>41</sup> . Exc_s12, on the other hand, was enriched in _GPC5_ . To validate the identity of these populations, we performed in situ hybridization (ISH) on formalin-fixed, paraffin-embedded sections from the human EC of control cases (C9C10). As shown in **Fig. 4c,** neurons stained for both _RELN_ and _GPC5_ were large neurons of polygonal shape in layer II, displaying dark hematoxylin counterstain and forming islands<sup>42</sup> , consistently reported as 

5 

bioRxiv preprint doi: https://doi.org/10.1101/2024.12.31.630881; this version posted February 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

Rodriguez-Rodriguez et al., 29 January 2025 – preprint copy - BioRxiv 



<!-- Start of picture text -->
a<br>Inhibitory neurons Down Up bo (ovale)<br>"9 Te oe<br>es ON 10.0 eNOS signaling<br>ata a? .A ae 75 , . Integri‘Tight junctioncell surfacesig n alinginteractions<br>2<br>os : 2 50 FENG Gaplunition signet<br>1 25 Acetylcholine receptor signaling<br>Py 8 SPRYAIAS1 “SNX31 ap junction signaling<br>“ 0.0 |Fatty acid beta-oxidation<br>@ & 5.0 -25 00 25 50<br>Logp fold change<br>b c oO 50 100<br>Inhibitory neuron subtypes Si. oe eo Inn _s0- 4<br>6 ecooe ° ey mcs<br>a cs ee ;: inhnhs EE—_——_eS 00<br>s Inh_s4- mm ANS<br>1] ° or tnh_s6: aim<br>ha oe @ 100 Inh_s7-<br>is rs aSeap face ms<br>SEESE0 32553 score. mw<br>Og ot ae a iad S2csa9 =<br>‘ 40:<br>se § 30. fy<br>7mes ahcd |<br>owes a 10 f 6<br>x °. G ge 3<br>CC a ee ee ee ee a<br>d e<br>Inh_sO VIP Inh_s1 PV Inh_so VIP Inh_s1 PV<br>6 10.0 TMEM232<br>“o4 % 75 = 18 (2114<br>$ SPRY4-AS1 | $ 5.0 {SP ONES, FGF “ : spoyes<br>Je SPOR abnci +35 si 3 . SPDYE21P<br>0 SPDY' 0.0 SpHVe Jet SPRY4-AS1BCL2L14<br>25 0.0 25 6-4 20 2 4 BEM<br>Loge fold change Loge fold change<br>total = 154 variables total = 251 variables<br><!-- End of picture text -->

**_Fig. 3: Alterations in inhibitory neuron populations at the onset of AD neuropathology. a_** _) UMAP of the inhibitory neuron populations in the general clustering, volcano plot showing the differentially expressed genes between control and ADN in inhibitory neurons and dysregulated pathways in these cells._ **_b)_** _UMAP of the different inhibitory neuron subpopulations and dot plot of the expression profiles for signature genes of prototypical subtypes._ **_c)_** _Upper panel: relative contribution of the different samples to a certain subpopulation; lower panel: abundance of a certain cell subtype in each sample._ **_d)_** _Volcano plots of the differentially expressed genes in VIP and PV interneurons between control and ADN._ **_e)_** _Venn diagram showing the overlap between differentially expressed genes in VIP and PV interneurons._ 

early sites of NFT deposition. Cells stained for _RELN_ and _BMPR1B_ tended to have pyramidal shape and to be located in layer III, consistent with their expression of _CALB1_<sup>_37_</sup> ( **Fig. 4d).** 

We did not find a significant difference in cell abundance for any of the excitatory neuron subpopulations, including layer II neurons ( **Extended Data Fig. 4b)** . Leng et al. described a significant loss of a _RORB_ -enriched population of neurons from a superficial layer of the EC at Braak II. In our integrated data, we indeed found a decrease in _RORB_ enriched Exc_s5 and Exc_s6 nuclei at Braak II vs 0 in the Leng et al. 

dataset, while our Braak 0 and II samples showed similar abundance of these populations ( **Extended Data Fig. 4c** ). To investigate the location of _RORB_ -expressing neurons in our human EC sections, we performed duplex ISH for _RELN_ and _RORB_ and did not find significant colocalization between the two markers. _RORB_ -expressing neurons were mostly layer V pyramidal neurons ( **Extended Data Fig. 4d)** . 

Pseudobulk DGE analysis between C1-C4 and ADN2-ADN5 for the different excitatory neuron subpopulations did not find significant DEGs for most subpopulations, likely because of their low abundance. 

6 

bioRxiv preprint doi: https://doi.org/10.1101/2024.12.31.630881; this version posted February 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

Rodriguez-Rodriguez et al., 29 January 2025 – preprint copy - BioRxiv 

### **Transcriptional changes in EC neurons at the onset of AD neuropathology.** 

To further understand molecular changes in EC neurons, we took advantage of the deeper molecular profiling allowed by fluorescence-activated nucleus sorting-sequencing (FANS-seq). NeuN is a nuclear antigen present in all neurons. Another nuclear antigen, RBFOX1 (Fox-1 homolog A), is enriched in inhibitory neurons derived from the medial ganglionic eminence (MGE), such as SST and PV interneurons, but relatively impoverished in most interneurons originating from the caudal ganglionic eminence (CGE)<sup>43</sup> , offering a way 

to gain in cell-type resolution by sorting nuclei based on RBFOX1 and NeuN levels. Indeed, our snRNAseq data showed higher _RBFOX1_ expression in Inh_s1 (PV), Inh_s3 (SST) and Inh_s8 (PV-CA8). Inh_s5 (LAMP5-NRG1) and Inh_s6 (LAMP5-CA13) were also characterized by high _RBFOX1_ expression levels ( **Extended Data Fig. 5b** ). Little is known about RBFOX1 levels across different excitatory neuron types. RBFOX1 immunostaining on EC sections showed a range of nuclear RBFOX1 across EC layers: low nuclear RBFOX1 in layer III excitatory neurons, high levels in layer V excitatory neurons and intermediate levels in layer II RELN+ excitatory neurons ( **Extended Data Fig. 5c** ). We thus sorted neuron nuclei (C1-C4 and ADN2-ADN5) using the pan-neuronal 



<!-- Start of picture text -->
a<br>Excitatory neurons~ r1084| 9 40g1 (pvalue)2 3<br>‘ 40.0 CREB signaling<br>ak 4 a? a 75 ¥4 [Circadian rhythm signaling<br>z 6 S 59] REP Meats GAP junction signaling<br>2 ’ 5 > xa NOS signaling<br>ce 1 2.5 4RELI ° HIF 1alpha signaling<br>w? 00" Da 0D 25 JGtycosaminoglycan metabolism<br>° & Log» fold change<br>b<br>Excitatory neurons<br>nue) tain)<br>‘eet + Leng et al. Nat Neuro 2021 subtypes<br>Total: 12924 rue 14 2<br>REA es ee 10 soe: . °<br>8 BRan or a,"a 3z ohn sft as 04<br>JdPOMoeMos% ales e Se © 50<br>Loe ee eee 3 fie OS<br>ase PP Beant ne a cae 1 . @ 100<br>3 “Sa oF zaggeseoess<br>3 ee 2 23863223985<br>OMAP4<br>c d<br>RELN GPC5 Layer RELNBMPR1B Layer<br>a al oe) ea at] re)<br>:<br>: a ey 4 ieee § ‘<br>\ 0 pete Set AS f \ ba | “<br>—_— Fo apengee tray —_ is i * s<br><!-- End of picture text -->

**_Fig. 4: Gene expression changes in excitatory neurons and subpopulation characterization. a)_** _UMAP of the excitatory neuron populations in the general clustering, volcano plot showing the differentially expressed genes between control and ADN in excitatory neurons and dysregulated pathways in these cells._ **_b)_** _UMAP of the different excitatory neuron subpopulations in the integration of our dataset with Leng et al. and dot plot of the expression profiles of layer-specific subtype markers._ **_c)_** _In-situ hybridization images of RELN (green) and GPC5 (red) in the human EC. Scale bar 2 mm (a), 250_ µ _m (b) and 20_ µ _m (c-e)._ **_d)_** _In-situ hybridization images of RELN (blue) and BMPR1B (red) in the human EC. Scale bar 2 mm (a), 250_ µ _m (b) and 20_ µ _m (c-f). In situ hybridization are counterstained with hematoxylin._ 

7 

bioRxiv preprint doi: https://doi.org/10.1101/2024.12.31.630881; this version posted February 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

Rodriguez-Rodriguez et al., 29 January 2025 – preprint copy - BioRxiv 

marker NeuN and separated them based on RBFOX1 levels into neurons positive for both NeuN and RBFOX1 (NeuN<sup>+</sup> /RBFOX1<sup>+</sup> ), i.e. layer V excitatory and MGE-derived interneurons; or NeuN positive and RBFOX1 negative neurons (NeuN<sup>+</sup> /RBFOX1<sup>-</sup> ), i.e. layer III excitatory and CGE-derived interneurons ( **Extended Data Fig. 5a** ) and performed bulk RNA-seq in the 2 populations. 

As expected, _LHX6_ and _SP9_ , transcription factors necessary for the specification of MGE-derived interneurons<sup>44-48</sup> , were enriched in NeuN<sup>+</sup> /RBFOX1<sup>+</sup> nuclei (log2FC = 3.24, _Padj_ = 2.3 x 10<sup>-12</sup> and log2FC = 1.70, _Padj_ = 0.031 respectively). _SST_ and _PVALB_ were also among the top enriched genes in this population (log2FC = 3.07, _Padj_ = 3.2 x 10<sup>-3</sup> and log2FC = 2.94, _Padj_ = 1.6 x 10<sup>-4</sup> , respectively). On the other hand, the NeuN<sup>+</sup> /RBFOX1<sup>-</sup> population was enriched for _SP8_ (log2FC = 2.08, _Padj_ = 0.015) and _NR2F2_ (log2FC = 1.79, _Padj_ = 1.1 x 10<sup>-4</sup> ), transcription factors necessary for CGE interneuron specification<sup>49-51</sup> ( **Extended Data Fig. 5b and Supplementary Data 3** ). However, these cells were not enriched in prototypical markers of interneurons derived from the CGE, like _VIP_ or _NDNF_ , indicating that RBFOX1 might be impoverished only in some subsets of these populations. Instead, we found an enrichment in markers of more specific subsets of CGE-derived interneurons like _CHRNA7_ (log2FC = -2.0, _Padj_ = 4.8 x 10<sup>-15</sup> ), a marker for a subset of NDNF-positive neurons from layer I<sup>52</sup> and _CALB2_ (log2FC = -2.10, _Padj_ = 2.0 x 10<sup>-4</sup> ), a marker for a subset of VIP-positive interneurons<sup>49</sup> ( **Extended Data Fig. 5b** ). Regarding excitatory neurons, in agreement with nuclear RBFOX1 levels, layer V neurons were enriched in the NeuN<sup>+</sup> /RBFOX1<sup>+</sup> and layer II/III neurons in the NeuN<sup>+</sup> /RBFOX1<sup>-</sup> population. Layer II RELN+ excitatory neurons seemed to be distributed within both populations ( **Extended Data Figs. 5d-e** ). 

The NeuN<sup>+</sup> /RBFOX1<sup>-</sup> population showed 10 DEGs in ADN compared to control ( **Supplementary Data 3** ). Strikingly, the only two downregulated genes, _NPTX2_ (log2FC = -1.79, _Padj_ = 0.0011) and _CBLN4_ (log2FC = -2.34, _Padj_ = 0.037), are important regulators of the excitation/inhibition (E/I) balance by promoting the maturation of synapses<sup>53</sup> , and two prominent early downregulated AD biomarkers<sup>54, 55</sup> ( **Fig. 5a** ). Our data suggests that this decrease occurs transcriptionally in a subset of EC neurons. To identify the neuron type responsible for this effect we investigated the expression of _NPTX2_ and different markers of CGE-derived interneurons – _HTR3A_ , _VIP_ and _PAX6_ – in control EC by ISH, and found very little co-expression ( **Extended Data Fig. 5f** ). The bulk of _NPTX2_ signal was instead found in cells with pyramidal morphology and larger nuclei. Interestingly, according to our snRNAseq data, _NPTX2_ is enriched in two subpopulations of excitatory neurons: Exc_s0 and Exc_s9, both sorted in the NeuN<sup>+</sup> /RBFOX1<sup>-</sup> fraction and enriched in _LAMP5_ ( **Extended Data Fig. 5d** ). Using multiplexed ISH, we indeed found that 60.8% of _LAMP5_ positive layer II/III neurons also expressed _NPTX2_ ( **Extended Data Fig. 5f and 5g** ). We also observed _NPTX2_ in layer V ( **Extended Data Fig. 5g** ), but, as mentioned before, these neurons are not enriched in the NeuN<sup>+</sup> /RBFOX1<sup>-</sup> fraction and thus cannot be responsible for its downregulation. Interestingly, _CBLN4_ is also enriched in Exc_s9 neurons in our snRNAseq dataset (log2FC = 1.44, _Padj_ = 0.0089). Indeed, we also find it to be enriched in _LAMP5_ positive layer II/III neurons by ISH (62 % of all _LAMP5_ positive 

neurons), with expression in _LAMP5_ negative layer II neurons as well ( **Extended Data Fig. 5g** ). While different neuron populations could independently downregulate _NPTX2_ and _CBLN4_ , it is noteworthy that are co-expressed in 42% of _LAMP5_ positive layer II/III pyramidal neurons ( **Fig. 5b and Extended Data Fig. 5f** ). This neuron population could therefore be uniquely affected in early ADN and downregulate both genes. 

DGE analysis between control and early AD neuropathology in the NeuN<sup>+</sup> /RBFOX1<sup>+</sup> population showed a total of 32 DEGs ( **Supplementary Data 3** ). The top downregulated gene was _FGF1_ , which corroborated the decrease seen in the PV interneurons by snRNAseq. Strikingly, of the few DEGs, _LRP8_ , encoding ApoER2, a receptor for both the main AD genetic susceptibility factor APOE and for Reelin, was significantly downregulated in ADN brains (log2FC = -1.19, _Padj_ = 8.5 x 10<sup>-3</sup> ). This was accompanied by a nominally significant downregulation of both _RELN_ (log2FC = -2.42, _P_ = 9.5 x 10<sup>-3</sup> ) and _DAB1_ (log2FC = -0.54, _P_ = 1.5 x 10<sup>-2</sup> ), the main transducer of the Reelin signaling pathway ( **Fig. 5c** ). Interestingly, a previous GWAS study in APOEe4 homozygous carriers identified a significant association of the _DAB1_ locus with AD onset<sup>56</sup> . To explore potential alterations in Reelin signaling, we performed immunofluorescence staining for Reelin and Dab1 in fresh-frozen tissue sections from a different sample cohort (C6C8 and ADN6-ADN8, **Supplementary Table 1** ). Dab1 was only detectable in a fraction of Reelin positive ECII neurons, potentially owing to its degradation upon Reelin receptors activation<sup>57, 58</sup> . In cells where Dab1 was detectable, it could either be found in the cytoplasm or in the nucleus, confirming previous reports of the nuclear-cytoplasmic shuttling of the protein<sup>59, 60</sup> . Within ECII Reelin-positive cells, a higher percentage of cells showed positive Dab1 signal in control samples than in ADN, as shown in **Fig. 5d** . Interestingly, when present, Dab1 was preferentially located in the nucleus in control conditions and in the cytoplasm in ADN samples. It is likely that cytoplasmic Dab1 is found in cells with inactive Reelin signaling, suggesting impaired signaling in ADN. 

Among the 7 upregulated genes in NeuN<sup>+</sup> /RBFOX1<sup>+</sup> neurons, _SNX31_ was the most significantly changed (log2FC = 2.33, _Padj_ = 4.72 x 10<sup>-4</sup> ) ( **Fig. 5c** ) **.** _SNX31_ was also among the top upregulated genes in the pseudobulk DGE analysis of both inhibitory (log2FC = 1.89, _Padj_ = 9.3 x 10<sup>-4</sup> ) and excitatory neurons (log2FC = 2.25, _Padj_ = 2.6 x 10<sup>-5</sup> ) ( **Fig. 3a and 4a** ). Interestingly, _SNX31_ was previously shown to be upregulated in neurons in ApoER2 KO mice and strongly downregulated when rescuing these neurons with ApoER2 intracellular domain (ICD), suggesting an ApoER2-ICD-mediated repression of its transcription<sup>61</sup> . To further explore the association between Reelin signaling and _SNX31_ expression we explored a publicly available dataset of microarray gene expression analysis in WT and Knock-out (KO) mice for _Vldlr_ , _ApoER2_ , double _Vldlr/ApoER2_ KO, _Dab1_ and _Reln_ (Dillon et al., Neuron 2017, Gene expression omnibus accession GSE94896)<sup>62</sup> . Excitingly, their results showed a clear upregulation of _Snx31_ in all the models with impaired Reelin signaling ( _Dab1_ KO, _Reln_ KO and double _Vldlr/ApoER2_ KO) ( **Fig. 5e** ). 

8 

bioRxiv preprint doi: https://doi.org/10.1101/2024.12.31.630881; this version posted February 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

Rodriguez-Rodriguez et al., 29 January 2025 – preprint copy - BioRxiv 

The precise role of the FERM-domain containing sorting nexin encoded by _SNX31_ is unknown. However, its closest paralogue, SNX17 (39% amino acid sequence homology, also containing a FERM domain) was identified by a yeast two-hybrid screen as a binding partner of the ApoER2 intracellular domain and demonstrated to activate Reelin signaling by promoting ApoER2 recycling<sup>63, 64</sup> . SNX31 might thus also 

be a regulator of the Reelin signaling pathway through similar mechanisms. To investigate this possibility, we tested the interaction between SNX31 and the cytoplasmic domain of ApoER2, using a yeast 1-by-1 test – a targeted version of the yeast two-hybrid method used to identify the direct interaction between SNX17 and APOER2<sup>64</sup> . We found a direct interaction between the cytoplasmic domain of ApoER2 and 



<!-- Start of picture text -->
a b c<br>NeuN+/RBFOX1- NeuN+/RBFOX1+<br>6 6 FGF1<br>og* . a F<br>NPTX2 © e4 ont<br>4 2 oa. 3] SPRYI tape kat3<br>CBLNg<br>0 iN ' 0 4RELN=PnoG *DABI3<br>25 0.0 25 5.0 5.0 -25 00 25 50<br>Log, fold change Loge fold change<br>d<br>REELIN DAPI % ECII Reelin cells. se how<br>Nucleus g 7 yg ae<br>ga a<br>CNT x one gH .<br>2<br>ae °.s Bees<br>a n #@ pba Bs3 .<br>ADN None 3 t fl me<br>» % 2,<br>« a<br>— vf & &<br>ef<br>"<br>g bteo LRELN GPCSSNX31]<br>rj$ 100 aPF 2.3.4, ApoeR2VidirDabtKOKO KO<br>§ 5. Vidk/ApoER?<br>323 7sol &RenKo KO Eoe éa> Fae Py>“<br>3@os.<br>0<br>Reel 69. Reein sig<br>g h<br>Bait: pB27 (Neg.CNT) Bait: APOER2 (Query Reelin regulated NeuN+/RBFOX1+<br>a Sane fo<br>eis Cis’ (1318 | 7) 25 ) soSe r veer<br>== = \ TRIB?<br>Prey: SNX3t eK IFRS XS eh<br>His + - + -<br><!-- End of picture text -->

**_Fig. 5: Early alterations in Reelin signaling in EC neurons. a)_** _Volcano plot of the differentially expressed genes in the NeuN_<sup>_+_</sup> _/RBFOX1_<sup>_-_</sup> _population._ **_b)_** _ISH images showing the spatial localization of LAMP5+/NPTX2+/CBLN4+ cells in the human EC. Scale bar 2 mm (a) and 800_ µ _m (b)._ **_c)_** _Volcano plot of the differentially expressed genes in the NeuN_<sup>_+_</sup> _/RBFOX1_<sup>_+_</sup> _population._ **_d)_** _Confocal microscopy images of Reelin (green) and Dab1 (pink) in the EC of control (CNT) and ADN samples.  The bars and the column graph represent the subcellular localization of Dab1 in % of total Reelin positive cells quantified. Nuclei were stained with DAPI (blue). Scale bar 50_ µ _m._ **_e)_** _Snx31 expression levels in different mouse models either can have functional reelin signaling (WT, Vldlr KO and ApoER2 KO, green bar) or that have deficient reelin signaling (Vldlr/ApoER2 KO, Dab1 KO and Reln KO, grey). Re-analysis of GEO dataset GSE94896._ **_f)_** _ISH images of RELN, GPC5 and SNX31 localization in the human EC. Scale bar 20_ µ _m._ **_g)_** _Yeast one-by-one solid grow test for SNX27 and SNX31 binding to the intracellular domain of APOER2_ **_. h)_** _Venn diagram showing the overlap between Reelin regulated genes and differentially expressed genes in NeuN_<sup>_+_</sup> _/RBFOX1_<sup>_+_</sup> _neurons._ 

9 

bioRxiv preprint doi: https://doi.org/10.1101/2024.12.31.630881; this version posted February 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

Rodriguez-Rodriguez et al., 29 January 2025 – preprint copy - BioRxiv 

SNX31 (likely via the NPxY motif) but not SNX27, another FERMdomain containing sorting nexin ( **Fig. 5g** ), suggesting that, like SNX17, SNX31 could regulate Reelin signaling. SNX31 is expressed at very low levels in control conditions, but we could detect its expression at Braak stage II in RELN+ GPC5+ ECII neurons using ISH ( **Fig. 5f** ), suggesting that ECII neurons might indeed use SNX31 as a mechanism to compensate for decreased Reelin signaling. 

One of the outcomes of a functional Reelin pathway is ApoER2 ICD-mediated transcription. Impaired Reelin signaling would thus cause dysregulation of ApoER2 transcriptional target genes. Indeed, we compared our DGE data with a published set of Reelin/ApoER2 regulated genes<sup>65</sup> and found that genes transcriptionally induced by Reelin were significantly downregulated in ADN samples in both neuronal subfractions (Wilcoxon rank sum test _P_ = 1.04 x 10<sup>-4</sup> in NeuN<sup>+</sup> /RBFOX1<sup>+</sup> and 1.31 x 10<sup>-5</sup> in NeuN<sup>+</sup> /RBFOX1<sup>-</sup> neurons) ( **Fig. 5h** ). Altogether, our data suggest a robust dysregulation of the Reelin signaling pathway in the EC, both in vulnerable layer II neurons and in neighboring neurons ( **Extended Data Fig. 6** ). 

## **Discussion** 

In the current study we sought to capture the transcriptional events associated with incipient NFT formation during the silent phase of AD, this is, when NFT pathology is still largely confined to the EC. To do so, we analyzed postmortem EC from cases with either no tau (Braak 0) or amyloid pathology in the EC or with both amyloid and early tau pathology (Braak II). 

A unique aspect of this study is the combination of FANS-seq and snRNAseq to identify alterations in neuron subpopulations. Differential gene expression analysis from snRNAseq data notoriously suffers from gene expression variability and high dropout rate. On the other hand, while the cell type resolution of FANS-seq is often limited by the availability of appropriate nuclear markers, it provides deep sequencing, detection of lower expressed genes and yields robust differential expression analyses between groups<sup>66</sup> . This approach allowed us to identify a significant decrease in _LRP8,_ not found by snRNAseq, in one of our neuronal fractions. This, together with nominally significant decreases in _DAB1_ and _RELN_ in these same neurons and with a significant downregulation of _RELN_ in the pseudobulk DGE analysis of both excitatory and inhibitory neurons, prompted us to explore possible alterations in Reelin signaling. Strikingly, immunofluorescence analysis confirmed impaired Reelin signaling in ECII neurons: Dab1was detectable in a greater fraction of ECII neurons in control than ADN samples and, when detectable, was preferentially nuclear in control vs. cytoplasmic in ADN. It is likely that Dab1 is transported to the nucleus by piggybacking on the ApoER2 ICD, which is cleaved upon Reelin binding and shuttles to the nucleus to regulate gene transcription. In the nucleus, Dab1 has been shown to enhance ApoER2 ICD mediated transcription<sup>67</sup> . The nuclear absence of Dab1 in ADN would result in the downregulation of Reelin transcriptional targets, which we indeed observed in both sorted neuron populations. Additional evidence of a 

waning Reelin signaling comes from the upregulation of _SNX31_ , which is repressed by Reelin/ApoER2 ICD signaling, and we further show is an interaction partner of the ApoER2 ICD. Like its paralogue SNX17, it could therefore regulate ApoER2 recycling to the cell surface<sup>63</sup> . This would make it an important negative feedback modulator of Reelin signaling and, together with its recent association with AD in a genetic study in individuals of African ancestry<sup>68</sup> , a compelling therapeutic target to counteract these early pathological changes. 

According to our data, a few non-mutually exclusive mechanisms could contribute to Reelin signaling alterations: 1) they could be due to reduced Reelin synthesis or secretion by _RELN_ - expressing neurons in the EC. While this is supported by our pseudobulk DGE analysis and by previous studies<sup>38</sup> , we still detect enrichment for Reelin in ECII neurons by immunofluorescence in ADN samples comparable to controls. Nevertheless, we cannot rule out a loss of Reelin in subsets of ECII neurons; 2) heparan sulfate proteoglycans might be different in ADN. They stabilize Reelin in the extracellular matrix<sup>69</sup> , and their increased interaction with the _RELN_ COLBOS variant might be responsible for its protective effect<sup>9</sup> . It is noteworthy that _GPC5_ , which codes for a heparan sulfate proteoglycan highly enriched in ECII neurons, showed a nominally significant downregulation in our sorted neurons (log2FC = -2.48, _P_ = 0.013). 3) Reelin receptor levels or function might be decreased. This is supported by the significant downregulation of _LRP8_ and the suggestive decrease in _DAB1_ expression in our dataset. Evidence for this downregulation was also found in a previous study at later disease stages<sup>70</sup> . Furthermore, Reelin shares its receptors VLDR and ApoER2 with apolipoprotein E (ApoE), the main genetic risk for lateonset AD. Both proteins compete for receptor binding<sup>71</sup> , and ApoE modulates the recycling of ApoER2 to the cell surface<sup>72</sup> . DAM microglia, which showed higher abundance in our ADN samples, likely in the vicinity of plaques, strongly upregulate _APOE_ , which is also a prototypical DAM marker<sup>25, 26</sup> . The ApoE-enriched microenvironment around plaques might thus affect Reelin signaling in nearby neurons through changes in ApoER2 cell surface availability. 

Impairment in Reelin signaling could have consequences on neighboring neurons and might be the cause of the downregulation of _NPTX2_ , a transcriptional target of Reelin<sup>67</sup> in one of our sorted neuron populations. Decreased NPTX2 protein level in CSF is a very consistent feature of early AD stages<sup>73, 74</sup> and correlates with cognitive decline, being a more sensitive CSF biomarker than tau or p-tau<sup>75</sup> . Furthermore, CBLN4 has also been found to be the top downregulated protein in CSF in tau positive vs. tau negative amyloid positive patients<sup>76</sup> . A parsimonious explanation for _NPTX2_ and _CBLN4_ downregulation in the NeuN<sup>+</sup> /RBFOX1<sup>-</sup> population would be that a common neuron type particularly affected in early ADN downregulates both. We found coexpression of these genes in an RBFOX1<sup>-</sup> pyramidal neuron population in layer II/III mainly located in the lateral edge of the EC, area 35a, known to be the first to present NFTs<sup>77</sup> .  Dysregulation of these genes could have extensive consequences on the excitation/inhibition balance of the region. 

10 

bioRxiv preprint doi: https://doi.org/10.1101/2024.12.31.630881; this version posted February 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

Rodriguez-Rodriguez et al., 29 January 2025 – preprint copy - BioRxiv 

Interestingly, we also observed extensive gene expression changes in PV and VIP interneurons in ADN compared to control, including a downregulation of _FGF1_ in PV interneurons that we also found in one of our sorted neuron populations. PV interneurons are in close contact with layer II excitatory neurons in the lateral and medial entorhinal cortex, where they play an essential role in feedback inhibition<sup>78, 79</sup> . Furthermore, they have been previously reported to undergo morphological alterations in the ECII at early AD stages<sup>80</sup> . These results indicate that alterations in the function of PV interneurons may contribute to widespread alterations in the excitation/inhibition balance of the superficial layers of the EC. 

We also evidenced transcriptional alterations in glial cells. By comparing genes induced in ADN in oligodendrocytes and markers enriched in the Micro_s1 microglia subpopulation with previous sets of amyloid-plaque-induced genes, we found that these cells are responding to the presence of amyloid plaques in their vicinity. Even though the DAM microglia subtype, which significantly overlaps with our Micro_s1, has been abundantly described in mouse models of amyloid pathology, they have not been clearly observed in human AD. The use of previous-generation sequencing reagents by Leng et al.<sup>19</sup> , Mathys et al.<sup>15</sup> and Grubman et al.<sup>18</sup> possibly precluded accurate capture of microglial transcriptomes. However, in a more recent study in the PFC, the microglia cluster most similar to ours and enriched in mouse DAM markers, MG3, was not more abundant in AD<sup>20</sup> . Whether this microglia population is specific to the EC or to early disease stages when microglia cells are purely responding to amyloid pathology will need to be explored in greater detail. One of the ADN-induced genes in oligodendrocytes also found to be upregulated by amyloid plaques is _BIN1_ , located in one of the major genetic risk loci for AD. _BIN1_ was linked to decreased EC thickness in AD patients<sup>81</sup> , as well as with higher tau-PET burden in cognitively normal individuals<sup>82</sup> . This early upregulation in _BIN1_ may therefore contribute to AD pathology at early stages. 

By focusing on the earliest pathology in the most vulnerable region to AD, this study provides critical insights into one of the field’s most enigmatic question, i.e. what causes the early degeneration of specific neuron subpopulations? Indeed, the main pathway that we find to be impaired in ECII neurons is also one of their most salient characteristics, since they are among the rare excitatory neurons that express high levels of _RELN_ in the adult brain. We hypothesize that, for reasons that remain to be understood, the normal function of ECII neurons puts them at risk of forming pathological tau lesions, unless they are protected by the strong anti-tau phosphorylation and neuroprotective effects of Reelin. The notion that Reelin signaling is a gatekeeper for the initiation of tau pathology in the EC is further reinforced by the protective _RELN_ COLBOS mutation and by a previous study showing that ApoER2 could be enriched in regions that develop tau pathology early in the disease continuum, including the EC<sup>70</sup> . Alternatively, ECII neurons might be highly dependent on Reelin signaling for other reasons than mere protection against tau hyperphosphorylation. Regardless, in the context of ADN, decreased Reelin signaling in ECII neurons would activate the kinase GSK3β<sup>83</sup> , involved in tau phosphorylation, while also causing regional excitation/inhibition imbalance through changes in 

neighboring neurons. Further research is needed to elucidate how various AD risk factors affect this axis and the interplay between Reelin and ApoE in the EC. However, our demonstration that the pathway is involved in the time and place where tau pathology originates reveals an unprecedented therapeutic opportunity to halt the disease before irreversible damage occurs in key memory-forming regions. 

## **Methods** 

### **Postmortem human brain samples** 

A total of 5 control (C1-C5, Braak 0) and 5 early AD neuropathology (ADN1-ADN5, Braak II) fresh frozen EC brain tissue samples were provided by the Bellvitge Hospital Brain Bank (Barcelona, Spain). Additionally, paraffin-embedded sections were taken from the immediately adjacent posterior (caudal) region of these same samples. For immunofluorescence and RNAscope validation of early pathological alterations and layer II-specific excitatory neuron identification, we further obtained fresh frozen tissue slides from the hippocampal formation, including the EC, of 3 control (C6-C8, Braak 0) and 3 early AD neuropathology (ADN6-ADN8, Braak I-II) from The Netherlands Brain Bank (Netherlands). Sample information is detailed in **Supplementary Table 1** . 

### **Single-nuclei isolation from postmortem frozen brain tissue** 

Nuclei from C1-C3 and AD1-AD3 were isolated using the following protocol: Tissue was placed into a glass homogenizer containing 4 ml of cold lysis buffer (20 mM HEPES-KOH, 5 mM MgCl2, 150 mM KCl, 0.5 mM DTT, protease inhibitors, 0.2 U/ml RNAsin, 0.1 U/ml SUPERase-In and 5 µg/ml actinomycin D) and homogenized using a motor-driven Teflon-glass homogenizer (900 rpm). Homogenates were then transferred to non-stick microcentrifuge tubes and pelleted by centrifugation (1200 x g, 10minutes, 4°C). Pelleted nuclei were resuspended in 2 ml of 29% iodixanol at 4°C and centrifuged 2 times at 10,000 xg for 10 min. Between each centrifugation the upper layer formed, composed of myelin, was removed using a tissue paper coated pipette tip. After the last centrifugation, the layer corresponding to the nuclei was transferred to a new tube and nuclei were pelleted by centrifugation (10,000 x g, 10 min at 4°C). Nuclei were then resuspended in 100 µl of resuspension buffer (1% RNAse free BSA in PBS supplemented with 5µg/ml actinomycin D, SUPERase-In, RNAsin and 10 µM Vybrant DyeCycle Ruby (#V10273, ThermoFisher) stain). Single nuclei were sorted based on DyeCycle Ruby signal and submitted for sequencing in a Chromium 10x genomics setup at the Rockefeller University genomics resource center. 

Because of clogging problems in the Chromium X, we had to slightly modify our protocol by loading our samples without prior DyeCycle-Ruby-based singlet sorting for C4-C5-AD4-AD5. As we had encountered problems with 2 clogged samples (AD2 and AD3), we run new samples from these same 2 individuals but performing nucleus isolation following the 10x recommended protocol (of note, the initial nucleus preparation was used for FANS-seq so that all samples 

11 

bioRxiv preprint doi: https://doi.org/10.1101/2024.12.31.630881; this version posted February 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

Rodriguez-Rodriguez et al., 29 January 2025 – preprint copy - BioRxiv 

underwent the same preparation for that part of our study). Briefly, tissue was lysed into a glass homogenizer containing 2 ml of cold lysis buffer (10 nM Tris-HCl, 3 mM MgCl2, 10 mM NaCl, 0.5 mM DTT, protease inhibitors, 0.2 U/ml RNAsin, 0.1 U/ml SUPERase-In and 5 µg/ml actinomycin D). They were then run through a MACS SmartStrainer into a new tube and pelleted by centrifugation (500 xg, 5 min, 4°C). Pelleted nuclei were washed twice in Nuclei Wash Buffer (1% BSA in PBS supplemented with RNAsin and SUPERase-In) and incubated for 15 min with Myelin Removal Beads. Nuclei were once more washed in nuclei wash buffer and run through an LS column. Nuclei were then separated in a sucrose gradient, pelleted and resuspended in nuclei wash buffer prior to being sequenced in a Chromium X setup. All single-nucleus RNAseq libraries were constructed using the 10X 3’ single-cell RNA-seq v3 kit following the manufacturer’s recommendations. 

### **Nuclei labeling and sorting** 

Isolated nuclei were stained following a protocol adapted from Xu, et al. _Elife_ 2018<sup>66</sup> . Briefly, they were incubated for 20 min at 4°C in staining buffer (1% RNAse free BSA in PBS), supplemented with RNAse inhibitors (40U/ml RNAsin, #N2515, Promega and 20U/ml Superasin, #AM2696, ThermoFisher). The antibodies used were NeuNAlexa405 (1:3,000, #NBP1-92693AF405, Novus Biologicals) and RBFOX1-Alexa594 (1:5,000, #862706, Biolegend), respectively. Nuclei were then washed with 500 µl of staining buffer and spined down at 2000 xg, 5 min. Nuclei were finally resuspended in 100 µl of resuspension buffer (1% RNAse free BSA in PBS supplemented with 5µg/ml actinomycin D, Superasin, RNAsin and 10 µM Vybrant DyeCycle Ruby (#V10273, ThermoFisher) stain) and sorted with a FACSAria cell sorter with an 85 µm nozzle. The gating strategy for sorting is depicted in **Extended Data Fig. 5A** . Briefly we first selected single nuclei based on DyeCycle Ruby staining and then we sorted NeuN<sup>+</sup> /RBFOX1<sup>+</sup> and NeuN<sup>+</sup> /RBFOX1<sup>-</sup> neuronal populations. 

### **RNA-sequencing** 

Pooled sorted nuclei for each neuron subpopulation were lysed in the lysis buffer provided by the RNeasy Plus Micro RNA extraction kit (#74034, Qiagen) - completing sorted nuclei up to 350 µl of RLT buffer supplemented with b-mercaptoethanol. RNA extraction was performed according to the manufacturer’s instructions, including column-based genomic DNA elimination, eluting RNA purification columns with 20 µl of RNAse free water. The volume of the RNA samples was then reduced to 5 µl using a SpeedVac concentrator at maximum speed. Library preparation was then performed with the entirety of this RNA sample, using the Trio RNA-seq kit (Tecan). The number of PCR cycles used for the amplification of the libraries was optimized using qPCR with Eva-Green as recommended in the kit. The obtained libraries were then sequenced with an Illumina NovaSeq sequencer with an SP flowcell, 50 base pairs, paired-end, at the Genomics Resource Center of The Rockefeller University. 

### **Differential gene expression analysis from sorted nuclei** 

After sequencing, adapter and low-quality bases were trimmed from the raw sequencing files in FASTQ format by fastp<sup>84</sup> . Reads were then aligned to the hg38 reference genome with STAR version 2.7.1a<sup>85</sup> . The Reads Per Kilobase of transcript per Million mapped reads (RPKM) for all genes in each sample were calculated with the R package edgeR<sup>86</sup> . To analyze differential gene expression between samples, DESeq2<sup>87</sup> was used, applying the standard comparison mode between two experimental groups. Enrichment of different gene sets among differentially expressed genes was tested using a Wilcoxon rank-sum test on the rank-ordered log2FC or p-values. For testing enrichment of the gene sets from Chen et al or Telese et al, 1-to-1 human orthologs were first obtained for the mouse genes using the orthogene package. 

### **Single-nucleus RNA sequencing data analysis** 

Raw sequencing reads in FASTQ format were processed using Cell Ranger (v5.0.0) for alignment to the hg38 genome and generation of gene expression matrices. Seurat (v4.0.3) in R was used for downstream analysis<sup>88</sup> . Doublets were removed using Scrublet<sup>89</sup> .  In addition, nuclei with more than 2.5% mitochondrial RNA content, with less than 200 or more than 7,500 genes, or with UMI counts in the top 1% of all neurons were excluded. The remaining nuclei were integrated using Single Cell Transformation (SCT) within Seurat. Unsupervised clustering and identification of marker genes were performed on the integrated Seurat object. Specific cell types were manually annotated based on marker gene expression patterns. Cells belonging to individual cell types were extracted, generating separate Seurat objects for each type. Subclustering and marker gene identification were then performed on each individual cell type object within Seurat. Finally, pseudobulk analysis was conducted on each cell type object. Gene expression matrices were aggregated by sample and cluster, and differential expression analysis was performed using DESeq2<sup>87</sup> . 

### **Cell abundance statistical analysis** 

Statistical analysis of the differences in cell abundance for the different cell subpopulations identified with snRNA-seq was performed using scCODA, using all cell types as reference, and searching for clusters credible in more than half of time at an FDR < 0.05<sup>22</sup> . 

### **In-situ hybridization** 

_Chromogenic ISH:_ In-situ hybridization was performed on formalin-fixed paraffin-embedded tissue sections using the RNAscope 2.5 HD Duplex chromogenic assay (ACDBio) following the manufacturer’s instructions.  Briefly sections obtained from the NIH NeuroBioBank were baked for 1 hour at 60C. Sections were then deparaffinized, dehydrated in 100% ethanol and air-dried. Before hybridization, endogenous peroxidase activity was quenched by treating the sections for 10 minutes with hydrogen peroxide at room temperature. Sections were then boiled for 20 minutes in ACD target retrieval buffer. Last, they were incubated in ACD Protease Plus for 30 minutes at 40C. The hybridization of the C1 (RORB, ref 446061 or RELN, ref 413051) and C2 (GPC5 ref 521731-C2, BMPR1B, ref 468031-C2 or RELN, ref 413051-C2) probes, and detection was performed as recommended by the manufacturer except for the incubation times for Amp5, Amp6, Amp9 

12 

bioRxiv preprint doi: https://doi.org/10.1101/2024.12.31.630881; this version posted February 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

Rodriguez-Rodriguez et al., 29 January 2025 – preprint copy - BioRxiv 

and Amp10 which were respectively 1 hour, 30 minutes, 1 hour and 30 minutes. Sections were counterstained with Gill’s hematoxylin 1, rinsed very quickly with tap water (the bluing step was omitted to preserve the green staining) and dried at 60C before being mounted in VectaMount mounting medium (ACD). 

_Multiplexed fluorescent ISH:_ For fluorescent ISH on human sections, we used the RNAscope multiplex fluorescent v2 kit, after photobleaching the sections to quench lipofuscin autofluorescence. For that purpose, we used the protocol described in Otero-Garcia et al., Neuron, 2022. Briefly, fresh frozen sections from C6-C8 were immersed in room temperature 10% buffered neutral formalin promptly after having been taken out of the – 80C freezer. They were fixed for 1 hour, washed twice in 1X PBS, dehydrated in increasing concentrations of ethanol and air-dried. They were then placed in photobleaching buffer (1X PBS with 0.1 mM Sodium Citrate pH = 7.2) for 72 hours at 4C under a 1,000 W full-spectrum LED lamp (around 3.5 inches away from the lamp), inside of a grow tent lined with high reflective mylar. Photobleaching buffer was replenished every day to compensate for evaporation. After photobleaching, the slides were dehydrated in 100% ethanol and air dried. Endogenous peroxidases were then quenched with hydrogen peroxide at room temperature, digested with protease IV for 30 minutes at room temperature, and then hybridize with the probe mixture as described in the multiplex fluorescent v2 kit. The probes were detected with either Opal 520, 570, 690 or 780. 

### **Yeast direct 1-by-1 interaction assay** 

The direct 1-by-1 interaction assay was performed by Hybrigenics Services SAS, Evry, France (http://www.hybrigenicsservices.com). 

The coding sequence of the APOER2 intracellular domain (NM_017522, Arg645 to Pro700) was cloned in frame with the LexA DNA binding domain (DBD) into pB27 as a C-terminal fusion to LexA (LexA-bait fusion). pB27 derives from the original pBTM116 vector<sup>90</sup> . The coding sequences of SNX17 (NM_014748.4), SNX27 (NM_001330723.2) and SNX31 (NM_152628.4) were cloned in frame with the Gal4 Activation Domain (AD) into plasmid pP7 (AD-prey fusion), derived from the original pGADGH<sup>91</sup> . 

Bait and prey constructs were transformed into yeast haploid cells L40deltaGal4 (mata) and YHGX13 (Y187 ade2-101::loxP-kanMXloxP, matα), respectively. The diploid yeast cells were generated by mating the two yeast strains<sup>92</sup> . These assays utilized the HIS3 reporter gene to monitor growth in histidine-deficient conditions. As negative controls, the bait plasmid was tested with empty prey vector (pP7) and all prey plasmids were tested with the empty bait vector (pB27). The interaction between SMAD and SMURF is used as positive control<sup>93</sup> . 

All bait and prey combinations were tested for 1-by-1 interactions using three independent yeast clones on DO-2 and DO-3 selective media. The auxotrophy for tryptophan and leucine in DO-2 and DO-3 served as selective pressure for the maintenance of bait and prey plasmids. Clones maintained on DO-2 were then streaked onto DO-3 to assess direct 1-by-1 interactions. Only yeast clones exhibiting a bait/prey interaction were able to grow on DO-3. 

### **Immunofluorescence** 

Fresh frozen sections from the human hippocampal formation, including the EC cortex were post-fixed for 10 minutes in 4% PFA. They were then permeabilized in 0.1% Triton X-100, 2% normal goat or donkey serum in PBS for 30 min at room temperature. They were then stained with primary antibodies prepared in the same permeabilization buffer over night at 4°C. Primary antibodies were 6E10 (1:500, #803001, Biolegend), Reelin (1:50, #PA5-47537, Invitrogen), Dab1 (1:250, #LSB9240, LSBio) and RBFOX1-Alexa594 (1:250, #862706, Biolegend). The day after samples were washed in PBS and incubated with secondary antibodies for 1h at room temperature. The secondary antibodies used were Goat anti-mouse IgG (H+L) Cross-adsorbed Alexa fluor 546 (1:500, #A-11003, ThermoFisher), Goat anti-rabbit IgG (H+L) Crossadsorbed Alexa fluor 647 (1:500, #A-21245, ThermoFisher), Donkey anti-goat IgG (H+L) Cross-adsorbed Alexa fluor 488 (1:500, #A-11055, ThermoFisher), Donkey anti-rabbit IgG (H+L) Cross-adsorbed Alexa fluor 647 (1:500, #A32795, ThermoFisher) and  Donkey anti-mouse IgG (H+L) Cross-adsorbed Alexa fluor 546 (1:500, #A10036, ThermoFisher). NFTs were stained with 1% Thioflavin S for 10 minutes at room temperature. After washing with PBS autofluorescence was quenched with Eliminator reagent (#2160, Millipore Sigma) following the manufacturer’s instructions and mounted with ProLong Gold Antifade Reagent (#P36980, ThermoFisher). 

### **Image acquisition and analysis** 

Immunofluorescence images were acquired in the Axio Scan Z1 automated slide scanner system (ZEISS) using the 20x objective. Brightfield whole-slide scans of chromogenic in-situ hybridization samples were acquired using a Vectra Polaris slide scanner (Akoya) using a 40x objective, and multiplexed fluorescent ISH with the 20x objective fluorescent slides were then unmixed using PhenoImager HT. Image analysis was performed with the QuPath software. 

### **Western Blotting analysis** 

Western blot analysis was performed on the supernatants obtained after tissue homogenization and centrifugation for nuclei isolation, that were further lysed with RIPA buffer supplemented with protease (#A32965, ThermoFisher), and phosphatase (#4906837001, PhoSTOP, Merck) inhibitors. Samples where then subjected to sodium dodecyl sulphate (SDS) polyacrylamide gel electrophoresis and transferred to a nitrocellulose membrane. Membranes were blocked in Intercept (TBS) blocking buffer (#927-60001, Li-Cor) 1h at room temperature and blotted with the primary antibodies overnight at 4 °C (mouse anti ApoE4 -4E4, #8941, Cell Signaling Technologies, 1:1,000), and goat anti-ApoE -AB947 (EMD Millipore, 1: 2,000). Membranes were then incubated with a Donkey anti-mouse IRDye 800CW and a Donkey anti-goat 680RD secondary antibodies (Li-cor, 1:10,000) for 1h at room temperature. Membranes were then stripped with NewBlot IR stripping buffer, blocked and blotted again with a mouse anti-actin primary antibody (NB600-501, Novus, 1:10,000) followed by a Donkey anti-mouse IRDye 800CW. Signal detection was performed with a Odyssey CLx scanning system (Li-Cor). Band intensity quantification was performed with the ImageStudio Lite software. 

13 

bioRxiv preprint doi: https://doi.org/10.1101/2024.12.31.630881; this version posted February 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

Rodriguez-Rodriguez et al., 29 January 2025 – preprint copy - BioRxiv 

## **Acknowledgements** 

We thank C. Zhao, C. Lai and the Rockefeller University genomics resource center for the sequencing, T. Carroll and the Rockefeller University Bioinformatics Resource Center for their help with data analysis, S. Mazel, S. Semova, S. Han, S. Shalaby and the Rockefeller University Flow Cytometry Resource Center for nucleus sorting, A. O’Connell and H. Gertje and the Boston University Integrated Biomedical Imaging Services for their help with slide scan (with a shared equipment funded by NIH SIG grant S10OD030269 to N. Crossland), NIH NeuroBioBank (Harvard Brain Bank) for the human FFPE sections and the NBB (Netherlands Brain Bank) and Idibell biobanks for the freshfrozen tissue samples, Dr. Eneritz Agirre for her support with snRNAseq data analysis. 

This work was supported by the European Union’s Horizon 2020 research and innovation program under the Marie SklodowskaCurie grant agreement No 799638 (to P.R-R.); the Fisher Center for Alzheimer’s Disease Research (to J.P.R., P.R-R. and M.F.); Cure Alzheimer’s Fund (to J.P.R.); Alzheimerfonden (to P.R-R.); the Karolinska Institute fund for Doctoral education (KID) (to P.R-R.); Margaretha af Ugglas foundation (to S.M. and P.R-R.); The private initiative “Innovative ways to fight Alzheimer’s disease- Leif Lundblad family and others” (to P.R-R. and S.M.); Petrus and Augusta Hedlunds foundation (to P.R-R.); Gamla Tjänarinnor foundation (to P.R-R.,S.M. and C.T.); Gun and Bertil Stohnes foundation (to P.R-R., S.M. and C.T.); the National Institute on aging of the NIH (awards RF1 AG047779 and R21 AG085464) (to J.P.R.); Alzheimer’s Association (AARGD-22932597) (to J.P.R.) and  grants from the National Center for Advancing Translational Sciences (NCATS, National Institutes of Health (NIH) Clinical and Translational Science Award) #UL1TR001866 (CTSA) program and BU-CTSI #1UL1TR001430 (to J.P.R.).  Its contents are solely the responsibility of the authors and do not necessarily represent the official views of the NIH. 

## **Author contribution** 

Authors contribution is assigned following CRediT (Contributor Roles Taxonomy) guidelines. Conceptualization and methodology, J.P.R. and P.R-R.; Formal Analysis, W.W., J.P.R. and P.RR.; Investigation, P.R-R., C.T., I.F., A.M-M., K.J., V.A., H.A.K., E.M., X.L., A.M., and J.P.R.; Resources, N.V., S.M., P.R-R. and J.P.R.; Writing-Original Draft, J.P.R. and P.R-R.; Writing-Review & Editing, A.S-M., S.M., M.F., and A.M.; Visualization, P.R-R., W.W. and J.P.R.; Funding Acquisition, P.R-R and J.P.R. 

## **Declaration of interest** 

Dr. Marc Flajolet is the CEO and founder of Jillion Therapeutics. Other authors have no financial interests to disclose. 

## **Data availability** 

The raw and processed snRNA-seq data is available at the gene expression omnibus (GEO) under accession code GSE287652 and RNA- 

seq data for sorted neuron nuclei is available under accession code GSE287651.  Full raw slide-scanner images for immunofluorescence and in situ hybridization are available at Figshare https://doi.org/10.25452/figshare.plus.28255757. 

## **Extended data figures** 

**Extended Data Fig. 1. Sample cohort and pathology validation. a)** Immunofluorescence images of amyloid beta pathology (6E10, pink) and NFT (thioflavin S, green) in tissue sections from the different samples used for snRNAseq and FANS analysis. **b)** Western blot of ApoE4 (green) and total ApoE (red) in these same samples. Actin is used as loading control. 

**Extended Data Fig. 2. Gene expression differences between control and ADN in different glia cells. a)** Volcano plot showing the differentially expressed genes between control and ADN in microglia and dysregulated pathways in these cells. **b)** Volcano plot showing the differentially expressed genes between control and ADN in astrocytes and dysregulated pathways in these cells. **c)** Volcano plot showing the differentially expressed genes between control and ADN in OPC and dysregulated pathways in these cells. **d)** Volcano plot showing the differentially expressed genes between control and ADN in oligodendrocytes and dysregulated pathways in these cells. **e)** Venn diagram of the overlap between differentially expressed genes in oligodendrocytes in ADN and plaque-induced genes (OLIGs) identified in the mouse. 

**Extended Data Fig. 3. OPC and oligodendrocyte subpopulations and their abundance in control and ADN.  a)** UMAP of the different OPC subpopulations and dot plot of the expression profiles for signature genes of prototypical subtypes. **b)** Upper panel: relative contribution of the different samples to a certain OPC subpopulation; lower panel: abundance of a certain OPC subtype in each sample. **c)** UMAP of the different oligodendrocyte subpopulations and dot plot of the expression profiles of prototypical subtypes signature genes. **d)** Upper panel: relative contribution of the different samples to a certain oligodendrocyte subpopulation; lower panel: abundance of a certain oligodendrocyte subtype in each sample. 

**Extended Data Fig. 4. No differences in the abundance of different excitatory neuron subpopulations in early ADN. a)** UMAP of the integration of our dataset (blue) with Leng et al. (green) and the integration between control (blue) and ADN samples (red). **b)** Right panel: relative contribution of the different samples to a certain excitatory neuron subpopulation; right panel: abundance of a certain excitatory neuron subtype in each sample. **c)** Relative abundance of the RORB<sup>+</sup> excitatory neuron subpopulation in our dataset and in Leng et al. **d)** Insitu hybridization images of _RELN_ (red) and _RORB_ (green) in the human EC. Scale bar 2 mm (a), 250 µm (b) and 20 µm (c-f). 

**Extended Data Fig. 5. Gating strategy and neuron subpopulations sorted by FANS. a)** Gating strategy used for FANS of the different neuronal populations. **b** ) Heatmap of the differentially expressed genes 

14 

bioRxiv preprint doi: https://doi.org/10.1101/2024.12.31.630881; this version posted February 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

Rodriguez-Rodriguez et al., 29 January 2025 – preprint copy - BioRxiv 

between NeuN<sup>+</sup> /RBFOX1<sup>-</sup> and NeuN<sup>+</sup> /RBFOX1<sup>+</sup> subpopulations and violin plots of their expression in the different inhibitory neuron subpopulations from snRNAseq. **c)** a. RBFOX1 signal intensity map of the different EC layers and RBFOX1fluorescence intensity quantifications per nucleus for each EC layers I-III and V-VI. b. RBFOX1 levels in Reelin positive neurons in the ECII. Scale bar 20 µm. **d)** Violin plots of _RBFOX1_ and _LAMP5_ expression in the different excitatory neuron subpopulations from snRNAseq. **e)** Wilcoxon test results for the enrichment of genes from the different excitatory neuron subpopulations in pvalue significant DEGs between the NeuN<sup>+</sup> /RBFOX1<sup>-</sup> and NeuN<sup>+</sup> /RBFOX1<sup>+</sup> (grey values) and for the enrichment of genes from the different excitatory neuron subpopulation based on Log2FC DEGs between NeuN<sup>+</sup> /RBFOX1<sup>-</sup> and NeuN<sup>+</sup> /RBFOX1<sup>+</sup> (blue and green values). **f)** ISH images of _PAX6_ , _VIP_ , _HTR3A, CBLN4_ , _LAMP5_ and _NPTX2_ localization in the human EC. Scale bar 20 µm. **g)** ISH images showing the spatial localization of _LAMP5_ +, _NPTX2_ +, _LAMP5+/NPTX2+, CBLN4_ + and _LAMP5+/CBLN4_ + cells in the human EC. Scale bar 250 µm. 

**Extended Data Fig. 6. Schematic representation of the molecular events taking place at early stages of AD neuropathology in the EC.** Under normal conditions, Reelin binds with ApoER2, signaling through its downstream effector Dab1. Our data indicate that Dab1 can shuttle between cytoplasm and nucleus, which possibly occurs through its interactions with the ApoER2 ICD, regulating transcription. During early stages of AD neuropathology, Reelin signaling is impaired and its effector Dab1, when present, localized in the cytosol in ECII neurons. This is accompanied by the upregulation of SNX31, an interactor of the ApoER2 ICD that might affect its recycling to the cell membrane. At the same time, the presence of amyloid plaques triggers the response of surrounding microglia. DAM microglia upregulate ApoE, which could further alter ApoER2 receptor availability at the cell surface. Concomitantly, pyramidal neurons in layers II/III of EC, downregulate NPTX2 and CBLN4, both essential regulator of the excitation inhibition balance of the region. This might be an effect of Reelin signaling impairment in neighboring stellate cells (NPTX2 is a Reelin transcriptional target). *Genes in loci or with mutations associated with resilience or increased AD risk by genetic studies. This image was generated with the help of Biorender. 

## **References** 

1. Braak, H. & Braak, E. Neuropathological stageing of Alzheimer-related changes. _Acta Neuropathol_ **82** , 239-259 (1991). 

2. Schöll, M. _, et al._ PET Imaging of Tau Deposition in the Aging Human Brain. _Neuron_ **89** , 971-982 (2016). 

3. Vogel, J.W. _, et al._ Four distinct trajectories of tau deposition identified in Alzheimer's disease. _Nat Med_ **27** , 871-881 (2021). 

4. Gómez-Isla, T. _, et al._ Profound loss of layer II entorhinal 

cortex neurons occurs in very mild Alzheimer's disease. _J Neurosci_ **16** , 4491-4500 (1996). 

5. Prokopenko, D. _, et al._ Whole-genome sequencing reveals new Alzheimer's disease-associated rare variants in loci related to synaptic function and neuronal development. _Alzheimers Dement_ **17** , 1509-1527 (2021). 

6. Ming, C. _, et al._ Whole genome sequencing-based copy number variations reveal novel pathways and targets in Alzheimer's disease. _Alzheimers Dement_ **18** , 1846-1867 (2022). 

7. Khani, M., Gibbons, E., Bras, J. & Guerreiro, R. Correction: Challenge accepted: Uncovering the role of rare genetic variants in Alzheimer's disease. _Mol Neurodegener_ **17** , 70 (2022). 8. Lai, Q., Dannenfelser, R., Roussarie, J.P. & Yao, V. Disentangling associations between complex traits and cell types with. _bioRxiv_ (2024). 9. Lopera, F. _, et al._ Resilience to autosomal dominant Alzheimer's disease in a Reelin-COLBOS heterozygous man. _Nat Med_ **29** , 1243-1252 (2023). 

10. Kaufman, S.K., Del Tredici, K., Thomas, T.L., Braak, H. & Diamond, M.I. Tau seeding activity begins in the transentorhinal/entorhinal regions and anticipates phospho-tau pathology in Alzheimer's disease and PART. _Acta Neuropathol_ **136** , 5767 (2018). 

11. Kordower, J.H. _, et al._ Loss and atrophy of layer II entorhinal cortex neurons in elderly people with mild cognitive impairment. _Ann Neurol_ **49** , 202-213 (2001). 

12. Pennanen, C. _, et al._ Hippocampus and entorhinal cortex in mild cognitive impairment and early AD. _Neurobiol Aging_ **25** , 303-310 (2004). 13. Mathys, H. _, et al._ Single-cell atlas reveals correlates of high cognitive function, dementia, and resilience to Alzheimer's disease pathology. _Cell_ **186** , 4365-4385.e4327 (2023). 

14. Sun, N. _, et al._ Human microglial state dynamics in 

Alzheimer's disease progression. _Cell_ **186** , 4386-4403.e4329 (2023). 15. Mathys, H. _, et al._ Single-cell transcriptomic analysis of Alzheimer's disease. _Nature_ **570** , 332-337 (2019). 

16. Xiong, X. _, et al._ Epigenomic dissection of Alzheimer's disease pinpoints causal variants and reveals epigenome erosion. _Cell_ **186** , 4422-4437.e4421 (2023). 

17. Sun, N. _, et al._ Single-nucleus multiregion transcriptomic analysis of brain vasculature in Alzheimer's disease. _Nat Neurosci_ **26** , 970-982 (2023). 

18. Grubman, A. _, et al._ A single-cell atlas of entorhinal cortex from individuals with Alzheimer's disease reveals cell-type-specific gene expression regulation. _Nat Neurosci_ **22** , 2087-2097 (2019). 

19. Leng, K. _, et al._ Molecular characterization of selectively vulnerable neurons in Alzheimer's disease. _Nat Neurosci_ **24** , 276-287 (2021). 

20. Mathys, H. _, et al._ Single-cell multiregion dissection of Alzheimer's disease. _Nature_ **632** , 858-868 (2024). 

21. Jack, C.R. _, et al._ Revised criteria for diagnosis and staging of Alzheimer's disease: Alzheimer's Association Workgroup. _Alzheimers Dement_ **20** , 5143-5169 (2024). 

22. Büttner, M., Ostner, J., Müller, C.L., Theis, F.J. & Schubert, B. scCODA is a Bayesian model for compositional single-cell data analysis. _Nat Commun_ **12** , 6876 (2021). 23. (!!! INVALID CITATION !!! 23). 

24. Kunkle, B.W. _, et al._ Genetic meta-analysis of diagnosed Alzheimer's disease identifies new risk loci and implicates Aβ, tau, immunity and lipid processing. _Nat Genet_ **51** , 414-430 (2019). 

25. Keren-Shaul, H. _, et al._ A Unique Microglia Type Associated with Restricting Development of Alzheimer's Disease. _Cell_ **169** , 12761290.e1217 (2017). 

26. Sala Frigerio, C. _, et al._ The Major Risk Factors for Alzheimer's Disease: Age, Sex, and Genes Modulate the Microglia Response to Aβ Plaques. _Cell Rep_ **27** , 1293-1306.e1296 (2019). 

15 

bioRxiv preprint doi: https://doi.org/10.1101/2024.12.31.630881; this version posted February 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

Rodriguez-Rodriguez et al., 29 January 2025 – preprint copy - BioRxiv 

27. Harrison, I.F. _, et al._ Impaired glymphatic function and clearance of tau in an Alzheimer's disease model. _Brain_ **143** , 2576-2593 (2020). 

28. Xu, Z. _, et al._ Deletion of aquaporin-4 in APP/PS1 mice exacerbates brain Aβ accumulation and memory deficits. _Mol Neurodegener_ **10** , 58 (2015). 

29. Jiang-Xie, L.F. _, et al._ Neuronal dynamics direct cerebrospinal fluid perfusion and brain clearance. _Nature_ **627** , 157-164 (2024). 

30. Willett, J.D.S. _, et al._ Identification of 16 novel Alzheimer's disease susceptibility loci using multi-ancestry meta-analyses of clinical Alzheimer's disease and AD-by-proxy cases from four whole genome sequencing datasets. _medRxiv_ (2024). 

31. Beecham, G.W. _, et al._ Genome-wide association metaanalysis of neuropathologic features of Alzheimer's disease and related dementias. _PLoS Genet_ **10** , e1004606 (2014). 

32. Gazestani, V. _, et al._ Early Alzheimer's disease pathology in human cortex involves transient cell states. _Cell_ **186** , 4438-4453.e4423 (2023). 

33. Bellenguez, C. _, et al._ New insights into the genetic etiology of Alzheimer's disease and related dementias. _Nat Genet_ **54** , 412-436 (2022). 

34. White, C.C. _, et al._ Identification of genes associated with dissociation of cognitive performance and neuropathological burden: Multistep analysis of genetic, epigenetic, and transcriptional data. _PLoS Med_ **14** , e1002287 (2017). 

35. Rodriguez-Rodriguez, P. _, et al._ A cell autonomous regulator of neuronal excitability modulates tau in Alzheimer's disease vulnerable neurons. _Brain_ **147** , 2384-2399 (2024). 

36. Long, J.M., Perez, E.J., Roberts, J.A., Roberts, M.T. & Rapp, P.R. Reelin in the Years: decline in the number of reelin immunoreactive neurons in layer II of the entorhinal cortex in aged monkeys with memory impairment. _Neurobiol Aging_ **87** , 132-137 (2020). 

37. Kobro-Flatmoen, A. & Witter, M.P. Neuronal chemoarchitecture of the entorhinal cortex: A comparative review. _Eur J Neurosci_ **50** , 3627-3662 (2019). 

38. Chin, J. _, et al._ Reelin depletion in the entorhinal cortex of human amyloid precursor protein transgenic mice and humans with Alzheimer's disease. _J Neurosci_ **27** , 2727-2733 (2007). 

39. Ohara, S. _, et al._ Entorhinal Layer II Calbindin-Expressing Neurons Originate Widespread Telencephalic and Intrinsic Projections. _Front Syst Neurosci_ **13** , 54 (2019). 

40. Ohara, S. _, et al._ Laminar Organization of the Entorhinal Cortex in Macaque Monkeys Based on Cell-Type-Specific Markers and Connectivity. _Front Neural Circuits_ **15** , 790116 (2021). 

41. Franjic, D. _, et al._ Transcriptomic taxonomy and neurogenic trajectories of adult human, macaque, and pig hippocampal and entorhinal cells. _Neuron_ **110** , 452-469.e414 (2022). 

42. Insausti, R., Tuñón, T., Sobreviela, T., Insausti, A.M. & Gonzalo, L.M. The human entorhinal cortex: a cytoarchitectonic analysis. _J Comp Neurol_ **355** , 171-198 (1995). 

43. Wamsley, B. _, et al._ Rbfox1 Mediates Cell-type-Specific Splicing in Cortical Interneurons. _Neuron_ **100** , 846-859.e847 (2018). 44. Liu, Z. _, et al._ Sp9 Regulates Medial Ganglionic EminenceDerived Cortical Interneuron Development. _Cereb Cortex_ **29** , 26532667 (2019). 

45. Alifragis, P., Liapi, A. & Parnavelas, J.G. Lhx6 regulates the migration of cortical interneurons from the ventral telencephalon but does not specify their GABA phenotype. _J Neurosci_ **24** , 5643-5648 (2004). 

46. Liodis, P. _, et al._ Lhx6 activity is required for the normal migration and specification of cortical interneuron subtypes. _J Neurosci_ **27** , 3078-3089 (2007). 47. Zhao, Y. _, et al._ Distinct molecular pathways for development of telencephalic interneuron subtypes revealed through analysis of Lhx6 mutants. _J Comp Neurol_ **510** , 79-99 (2008). 

48. Neves, G. _, et al._ The LIM homeodomain protein Lhx6 regulates maturation of interneurons and network excitability in the mammalian cortex. _Cereb Cortex_ **23** , 1811-1823 (2013). 49. Miyoshi, G. _, et al._ Prox1 Regulates the Subtype-Specific Development of Caudal Ganglionic Eminence-Derived GABAergic Cortical Interneurons. _J Neurosci_ **35** , 12869-12889 (2015). 50. Kanatani, S., Yozu, M., Tabata, H. & Nakajima, K. COUPTFII is preferentially expressed in the caudal ganglionic eminence and is involved in the caudal migratory stream. _J Neurosci_ **28** , 13582-13591 (2008). 

51. Ma, T. _, et al._ A subpopulation of dorsal lateral/caudal ganglionic eminence-derived neocortical interneurons expresses the transcription factor Sp8. _Cereb Cortex_ **22** , 2120-2130 (2012). 52. Schuman, B. _, et al._ Four Unique Interneuron Populations Reside in Neocortical Layer 1. _J Neurosci_ **39** , 125-139 (2019). 53. Spiegel, I. Experience-regulated molecular mechanisms in cortical GABAergic interneurons: from cellular functions to control over circuit plasticity. _Curr Opin Neurobiol_ **67** , 145-154 (2021). 54. Oh, H.S.-H. _, et al._ Synapse protein signatures in cerebrospinal fluid and plasma predict cognitive maintenance versus decline in Alzheimer’s disease. _bioRxiv_ , 2024.2007.2022.604680 (2024). 55. Shen, Y. _, et al._ Systematic proteomics in Autosomal dominant Alzheimer's disease reveals decades-early changes of CSF proteins in neuronal death, and immune pathways. _medRxiv_ (2024). 56. Bracher-Smith, M. _, et al._ Whole genome analysis in APOE4 homozygotes identifies the DAB1-RELN pathway in Alzheimer's disease pathogenesis. _Neurobiol Aging_ **119** , 67-76 (2022). 57. Arnaud, L., Ballif, B.A. & Cooper, J.A. Regulation of protein tyrosine kinase signaling by substrate degradation during brain development. _Mol Cell Biol_ **23** , 9293-9302 (2003). 

58. Bock, H.H., Jossin, Y., May, P., Bergner, O. & Herz, J. Apolipoprotein E receptors are required for reelin-induced proteasomal degradation of the neuronal adaptor protein Disabled-1. _J Biol Chem_ **279** , 33471-33479 (2004). 

59. Honda, T. & Nakajima, K. Proper Level of Cytosolic Disabled-1, Which Is Regulated by Dual Nuclear Translocation Pathways, Is Important for Cortical Neuronal Migration. _Cereb Cortex_ **26** , 3219-3236 (2016). 

60. Honda, T. & Nakajima, K. Mouse Disabled1 (DAB1) is a nucleocytoplasmic shuttling protein. _J Biol Chem_ **281** , 38951-38965 (2006). 61. Wasser, C.R. _, et al._ Regulation of the hippocampal translatome by Apoer2-ICD release. _Mol Neurodegener_ **18** , 62 (2023). 62. Dillon, G.M. _, et al._ CLASP2 Links Reelin to the Cytoskeleton during Neocortical Development. _Neuron_ **93** , 1344-1358.e1345 (2017). 63. Ghai, R. _, et al._ Phox homology band 4.1/ezrin/radixin/moesin-like proteins function as molecular scaffolds that interact with cargo receptors and Ras GTPases. _Proc Natl Acad Sci U S A_ **108** , 7763-7768 (2011). 64. Stockinger, W. _, et al._ The PX-domain protein SNX17 interacts with members of the LDL receptor family and modulates endocytosis of the LDL receptor. _EMBO J_ **21** , 4259-4267 (2002). 65. (!!! INVALID CITATION !!! 56). 66. Xu, X. _, et al._ Species and cell-type properties of classically defined human and rodent neurons and glia. _Elife_ **7** (2018). 

16 

bioRxiv preprint doi: https://doi.org/10.1101/2024.12.31.630881; this version posted February 3, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

Rodriguez-Rodriguez et al., 29 January 2025 – preprint copy - BioRxiv 

67. Telese, F. _, et al._ LRP8-Reelin-Regulated Neuronal Enhancer Signature Underlying Learning and Memory Formation. _Neuron_ **86** , 696-710 (2015). 

68. Ray, N.R. _, et al._ Extended genome-wide association study employing the African genome resources panel identifies novel susceptibility loci for Alzheimer's disease in individuals of African ancestry. _Alzheimers Dement_ **20** , 5247-5261 (2024). 

69. Di Donato, V. _, et al._ An Attractive Reelin Gradient Establishes Synaptic Lamination in the Vertebrate Visual System. _Neuron_ **97** , 1049-1062.e1046 (2018). 

70. Ramsden, C.E. _, et al._ ApoER2-Dab1 disruption as the origin of pTau-associated neurodegeneration in sporadic Alzheimer's disease. _Acta Neuropathol Commun_ **11** , 197 (2023). 

71. D'Arcangelo, G. _, et al._ Reelin is a ligand for lipoprotein receptors. _Neuron_ **24** , 471-479 (1999). 

72. Chen, Y., Durakoglugil, M.S., Xian, X. & Herz, J. ApoE4 reduces glutamate receptor function and synaptic plasticity by selectively impairing ApoE receptor recycling. _Proc Natl Acad Sci U S A_ **107** , 12011-12016 (2010). 

73. Libiger, O. _, et al._ Longitudinal CSF proteomics identifies NPTX2 as a prognostic biomarker of Alzheimer's disease. _Alzheimers Dement_ **17** , 1976-1987 (2021). 

86. McCarthy, D.J., Chen, Y. & Smyth, G.K. Differential expression analysis of multifactor RNA-Seq experiments with respect to biological variation. _Nucleic Acids Res_ **40** , 4288-4297 (2012). 

87. Love, M.I., Huber, W. & Anders, S. Moderated estimation of fold change and dispersion for RNA-seq data with DESeq2. _Genome Biol_ **15** , 550 (2014). 

88. Hao, Y. _, et al._ Integrated analysis of multimodal single-cell data. _Cell_ **184** , 3573-3587.e3529 (2021). 

89. Wolock, S.L., Lopez, R. & Klein, A.M. Scrublet: Computational Identification of Cell Doublets in Single-Cell Transcriptomic Data. _Cell Syst_ **8** , 281-291.e289 (2019). 

90. Vojtek, A.B. & Hollenberg, S.M. Ras-Raf interaction: twohybrid analysis. _Methods Enzymol_ **255** , 331-342 (1995). 91. Bartel, P., Chien, C.T., Sternglanz, R. & Fields, S. Elimination of false positives that arise in using the two-hybrid system. _Biotechniques_ **14** , 920-924 (1993). 

92. Fromont-Racine, M., Rain, J.C. & Legrain, P. Toward a functional analysis of the yeast genome through exhaustive two-hybrid screens. _Nat Genet_ **16** , 277-282 (1997). 

93. Colland, F. _, et al._ Functional proteomics mapping of a human signaling pathway. _Genome Res_ **14** , 1324-1332 (2004). 

74. Johnson, E.C.B. _, et al._ Cerebrospinal fluid proteomics define the natural history of autosomal dominant Alzheimer's disease. _Nat Med_ **29** , 1979-1988 (2023). 

75. Xiao, M.F. _, et al._ NPTX2 and cognitive dysfunction in Alzheimer's Disease. _Elife_ **6** (2017). 

76. Pichet Binette, A. _, et al._ Proteomic changes in Alzheimer's disease associated with progressive Aβ plaque and tau tangle pathologies. _Nat Neurosci_ (2024). 

77. Llamas-Rodríguez, J. _, et al._ Entorhinal Subfield Vulnerability to Neurofibrillary Tangles in Aging and the Preclinical Stage of Alzheimer's Disease. _J Alzheimers Dis_ **87** , 1379-1399 (2022). 

78. Wouterlood, F.G., Härtig, W., Brückner, G. & Witter, M.P. Parvalbumin-immunoreactive neurons in the entorhinal cortex of the rat: localization, morphology, connectivity and ultrastructure. _J Neurocytol_ **24** , 135-153 (1995). 

79. Miao, C., Cao, Q., Moser, M.B. & Moser, E.I. Parvalbumin and Somatostatin Interneurons Control Different Space-Coding Networks in the Medial Entorhinal Cortex. _Cell_ **171** , 507-521.e517 (2017). 

80. Mikkonen, M., Alafuzoff, I., Tapiola, T., Soininen, H. & Miettinen, R. Subfield- and layer-specific changes in parvalbumin, calretinin and calbindin-D28K immunoreactivity in the entorhinal cortex in Alzheimer's disease. _Neuroscience_ **92** , 515-532 (1999). 

81. Biffi, A. _, et al._ Genetic variation and neuroimaging measures in Alzheimer disease. _Arch Neurol_ **67** , 677-685 (2010). 

82. Franzmeier, N., Rubinski, A., Neitzel, J., Ewers, M. & (ADNI), A.s.D.N.I. The BIN1 rs744373 SNP is associated with increased tau-PET levels and impaired memory. _Nat Commun_ **10** , 1766 (2019). 83. Beffert, U. _, et al._ Reelin-mediated signaling locally regulates protein kinase B/Akt and glycogen synthase kinase 3beta. _J Biol Chem_ **277** , 49958-49964 (2002). 

84. Chen, S., Zhou, Y., Chen, Y. & Gu, J. fastp: an ultra-fast allin-one FASTQ preprocessor. _Bioinformatics_ **34** , i884-i890 (2018). 85. Dobin, A. _, et al._ STAR: ultrafast universal RNA-seq aligner. _Bioinformatics_ **29** , 15-21 (2013). 

17 


