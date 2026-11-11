<!-- source: 2025.11.20.689483v1.full.pdf; backend: pymupdf4llm; pages: all -->
# 2025.11.20.689483v1.full

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

# Title 

_APOE_ E4 Alzheimer’s Risk Converges on an Oligodendrocyte Subtype in the Human Entorhinal Cortex 

# Authors 

Louise A. Huuki-Myers<sup>1,2,3</sup> , Heena R. Divecha<sup>1,4</sup> , Svitlana V. Bach<sup>1,5</sup> , Madeline R. Valentine<sup>1</sup> , Nicholas J. Eagles<sup>1</sup> , Bernard Mulvey<sup>1</sup> , Rahul A. Bharadwaj<sup>1</sup> , Ruth Zhang<sup>1</sup> , James R. Evans<sup>6,7</sup> , Melissa Grant-Peters<sup>2,3</sup> , Ryan A. Miller<sup>1</sup> , Joel E. Kleinman<sup>1,5</sup> , Shizhong Han<sup>1,5,8</sup> , Thomas M. Hyde<sup>1,5,9</sup> , Stephanie C. Page<sup>1,5</sup> , Daniel R. Weinberger<sup>1,4,5,8,9</sup> , Keri Martinowich<sup>1,4,5,8,10</sup> , Mina Ryten<sup>2,3</sup> , Kristen R. Maynard<sup>1,4,5,+</sup> , Leonardo Collado-Torres<sup>1,11,12,+</sup> 

# Affiliations 

   1. Lieber Institute for Brain Development, Johns Hopkins Medical Campus, Baltimore, MD, 21205, USA 2. UK Dementia Research Institute at The University of Cambridge, Cambridge, CB2 0AH, UK 3. Department of Clinical Neurosciences, School of Clinical Medicine, The University of Cambridge, Cambridge, CB2 0QQ, UK 

   4. The Solomon H. Snyder Department of Neuroscience, Johns Hopkins School of Medicine, Baltimore, MD, 21205, USA 

   5. Department of Psychiatry and Behavioral Sciences, Johns Hopkins School of Medicine, Baltimore, MD, 21205, USA 

   6. The Francis Crick Institute, 1 Midland Road, London, NW1 1AT, UK 

   7. Department of Clinical and Movement Neurosciences, UCL Queen Square Institute of Neurology, WC1N 3BG, UK 

   8. McKusick-Nathans Department of Genetic Medicine, Johns Hopkins School of Medicine, Baltimore, MD, 21205, USA 

   9. Department of Neurology, Johns Hopkins School of Medicine, Baltimore, MD, 21205, USA 

   10. Johns Hopkins Kavli Neuroscience Discovery Institute, Baltimore, MD, 21218, USA 

   11. Department of Biostatistics, Johns Hopkins Bloomberg School of Public Health, Baltimore, MD, 21205, USA 

   12. Center for Computational Biology, Johns Hopkins University, Baltimore, MD, 21205, USA 

- + co-corresponding authors 

## **Correspondence** 

Kristen R. Maynard <u>kristen.maynard@libd.org</u> 

Leonardo Collado-Torres <u>lcolladotor@gmail.com</u> 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

# Lay Summary 

Alzheimer's disease (AD) is a neurodegenerative disorder that accounts for 60-80% dementia cases. Apolipoprotein E ( _APOE)_ genotype is the strongest genetic risk factor for AD, and the entorhinal cortex (ERC) is a brain region implicated in its earliest progression. Our study investigated how _APOE_ genotype impacts gene expression in the ERC. We identified genotype-dependent effects on oligodendrocytes with different transcriptional profiles related to maturation that may help explain how _APOE_ genotype mediates its effects on AD risk. 

# Abstract 

The entorhinal cortex (ERC) is implicated in early progression of Alzheimer’s disease (AD). Here we investigated the impact of established biological risk factors for AD, including _APOE_ genotype (E2 versus E4 alleles), sex, and ancestry, on gene expression in the human ERC. We generated paired spatially-resolved transcriptomics (SRT) and single-nucleus RNA sequencing data (snRNA-seq) in postmortem human ERC tissue from middle aged brain donors with no history of AD. _APOE_ -dependent changes in gene expression predominantly mapped to a transcriptionally-defined oligodendrocyte subtype, which varied substantially with ancestry, and suggested differences in oligodendrocyte differentiation and myelination. Integration of SRT and snRNA-seq data identified a common gene expression signature associated with _APOE_ genotype, which we localized to the same oligodendrocyte subtype and a white matter spatial domain. This suggests that AD risk in ERC may be associated with disrupted oligodendrocyte function, potentially contributing to future neurodegeneration. 

## **Keywords** 

Alzheimer’s disease, spatially-resolved transcriptomics, APOE, postmortem human brain, single-nucleus RNA-sequencing, entorhinal cortex 

# 1 | Introduction 

Alzheimer's disease (AD) is a neurodegenerative disorder that accounts for 60-80% of dementia cases, constituting a major health challenge<sup>1</sup> . AD is characterized by accumulation of extracellular amyloid-beta (Aß) plaques and hyperphosphorylated tau (pTau) neurofibrillary tangles, which are associated with inflammation, neuronal death, and brain atrophy<sup>1,2</sup> . Since neuronal loss becomes rapid and largely irreversible once substantial AD pathology has accumulated, current therapeutic strategies emphasize identifying biomarkers and drug targets at the earliest stages of disease, before widespread neurodegeneration occurs. The recent approval of the first disease-modifying treatments that act on underlying pathology<sup>3</sup> further underscores the critical importance of early detection and intervention in AD, as these treatments are only approved for individuals in early AD stages. 

There are several documented epidemiological factors that impact risk for developing AD. Americans of African ancestry (AA) are more likely to develop AD than Americans of European ancestry (EA), even when controlling for environmental factors<sup>4</sup> . Females are at overall higher risk of developing AD, but the effect of sex on risk is modified by both age and ancestry<sup>5,6</sup> . However, the strongest genetic risk factor for AD is allelic variation at the Apolipoprotein E ( _APOE)_ locus, with _APOE_ E4 increasing risk and _APOE_ E2 reducing risk<sup>7</sup> . _APOE_ E4 is associated with higher levels of amyloid beta deposition and pTau pathology, while _APOE_ E2 delays pathology<sup>7</sup> . Importantly, ancestry also interacts with the effects of _APOE_ allelic risk. For instance, E2 and E4 alleles are more common in AA compared to EA populations, but the protective and risk effects are stronger in EA<sup>4</sup> . Additionally _APOE_ E4 is a major risk factor for treatment adverse effects known as amyloid-related 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

imaging abnormalities (ARIA)<sup>8</sup> . Understanding the impacts of _APOE_ genotype, sex and ancestry on biological processes in the human brain prior to disease onset could be key to developing preventive AD treatments. 

AD pathology progressively appears in brain regions in a specific order, with the entorhinal cortex (ERC) being one of the first cortical regions impacted in AD<sup>9,10</sup> . Part of the periallocortex, the ERC serves as the interface between the hippocampus and neocortex, playing a critical role in integrating positional and temporal information for episodic memory formation<sup>11–13</sup> . The anatomical and cytoarchitectural organization of the human ERC is important to understanding the early stages of AD. Molecular characterization of AD pathology in ERC has identified pTau tangles in Layer 2 ERC neurons and revealed AD-associated changes in white matter<sup>9,14,15</sup> . 

AD is also associated with dysfunction of several specific cell types<sup>7,16</sup> , including various glial populations. Astrocytes are linked to increased lipid metabolism and brain cholesterol synthesis<sup>16</sup> . Oligodendrocytes are linked to disease via observations of decreased myelination in AD patients and in iPSC models of APOE4 Oligos<sup>16,17</sup> . Microglia mount an inflammatory response in AD characterized by increased expression of triggering receptor expressed on myeloid cells 2 ( _TREM2_ ), which has been hypothesized to trigger the phagocytosis of amyloid beta plaques with supporting evidence from a _Trem2_ knockout mice study<sup>16</sup> . Single-nucleus RNA-seq (snRNA-seq) studies in postmortem human prefrontal and entorhinal cortex demonstrate that many AD-related gene expression changes are cell type-specific, with oligodendrocytes showing many transcriptional differences<sup>18, 19</sup> . Studies have also identified changes in cell states in AD, specifically microglia activation and disease-associated astrocytes and oligodendrocytes<sup>20,21</sup> . 

Given that specific cell types and cortical layers have been implicated in AD, it is critical to understand the laminar organization of ERC cell type populations in the context of AD risk factors. To investigate spatially-localized cell type vulnerability related to AD risk, we generated paired snRNA-seq and spatially-resolved transcriptomics (SRT) data in postmortem human ERC tissue from middle aged brain donors with no clinical signs of AD. Donors were stratified across _APOE_ genotype (E2+ versus E4+ carriers), ancestry (AA versus EA), and sex. We have targeted the cellular and molecular landscape of risk to identify factors that might be targeted before the emergence of clinical illness. We characterized human ERC spatial domains and cell types, focusing on subpopulations of glial cell types. We identified differentially expressed genes (DEGs) between E2+ and E4+ carriers, with most identified in a specific oligodendrocyte subcluster showing a transcriptional signature consistent with a more immature, non-myelinating state. We also found ancestry-specific DEGs between E2+ and E4+ carriers, which mostly did not overlap, hinting at ancestry-specific mechanisms of _APOE_ risk contribution to AD. 

# 2 | Results 

## **2.1 | Evaluating** **_APOE_ risk in a diverse population** 

This study was designed to evaluate gene expression changes across cell types and spatial domains mediated by biological risk factors for AD, including allelic variation at the _APOE_ locus, ancestry and sex. We generated paired spatially-resolved transcriptomics (SRT) and snRNA-seq data in postmortem human entorhinal cortex (ERC) tissue from adult brain donors with no clinical signs of AD ( **Figure 1A, Table S1** ). The final analyzed cohort included 30 donors with diverse risk of AD, including reduced risk in E2+ _APOE_ carriers (n=14) and increased risk in E4+ _APOE_ carriers (n=16, **Figure 1A, Table S1** )<sup>7,22,23</sup> . _APOE_ allele carrier groups contained both hetero- and homozygote _APOE_ genotypes across 21 male and 9 female donors ( **Fig S1A-B** ). Age at time of death for the cohort ranged from 30 to 68 years old ( **Fig S1C** ). Ancestry modifies the effect of _APOE_ genotype, and accordingly, our cohort included 14 African ancestry (AA) and 16 European ancestry (EA) donors across _APOE_ E2+ and E4+ genotypes<sup>4</sup> ( **Figure 1A, Fig S11B** ). Ancestry was reported by legal 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

next-of-kin and confirmed by death records, and DNA genotyping data was used to match predicted ancestry ( **Fig S1D** , **Methods: Ancestry inference** ). All donors had no clinical AD diagnosis and evidence of only minimal to no AD-associated pathology ( **Fig S1E-F** ). 

## **2.2 | Human ERC contains both laminar and non-laminar spatial domains** 

To characterize the topography of gene expression in the ERC, we generated SRT data using the Visium spatial gene expression platform (10x Genomics) on a single tissue section from each donor ( **Table S2** ). Following quality control, we obtained a median of 3,964 high-quality spots per sample and a total of 122,742 spots across donors. While ERC samples showed some variation in orientation, patterns of transcriptional activity and expression of layer-associated marker genes confirmed that each tissue section included white matter (WM) and layered gray matter (GM, **Fig S2** , **Fig S3A-C** ). Following batch correction using _harmony_<sup>_24_</sup> ( **Fig S4** , **Fig S5** ), we performed spatially aware clustering with _BayesSpace_<sup>_25_</sup> and identified transcriptionally distinct spatial domains (SpDs), with _k_ =9 being the optimal number of SpDs ( **Figure 1B** , **Fig S3D** , **Fig S6** ). We observed the expected number of reads, detected genes and mitochondrial rate across SpDs indicating that clustering was not driven by technical factors, but rather accurately represented the organization of gene expression across the ERC architecture ( **Fig S7** ). 

To annotate SpDs, we leveraged anatomical landmarks and data driven marker genes ( **Fig S8** , **Table S3** ). We characterized the 9 SpDs using our previously developed spatial registration framework<sup>26–28</sup> by integrating our ERC SRT data with SRT data from the human dorsolateral prefrontal cortex (DLPFC)<sup>28</sup> , and to an ERC snRNA-seq<sup>29</sup> . We also evaluated expression of established human and mouse cortical layer marker genes<sup>27,30,31</sup> , including ERC-specific gene sets in rodents<sup>32,33</sup> . Spatial domains were named with the following syntax: _L_ ~SpkDd where _L_ was the layer annotation associated to domain _d_ at clustering resolution _k_ . Vasc~Sp9D8 was the outermost layer and had high expression of blood-associated genes ( _HBA1_ , _HBA2_ , _HBB_ , **Fig S8** ), suggesting that this SpD represented a vasculature meninges layer. Vasc~Sp9D8 also showed high correlation with the vascular SpD in human DLPFC, and vascular cell types from Franjic et al. ( **Figure 1D, Fig S9** ). The next most superficial SpD, L1~Sp9D5, had high expression of _AQP4_ , a known marker of astrocytes enriched in L1 in ERC and other cortical regions ( **Fig S8** , **Figure 1D, Fig S9** ). L1~Sp9D5 also showed the highest expression of _APOE_ , consistent with the well-recognized high expression of _APOE_ in astrocytes<sup>34</sup> ( **Figure 1C, Fig S10A** ). Middle SpDs, including L2.3~Sp9D1, LD~Sp9D2, and Inhib~Sp9D9, showed less discrete laminar organization. While L2.3~Sp9D1 mapped to L2/3 in DLPFC ( **Figure 1D** ), a key structural difference between ERC and DLPFC is a low cell density L4 or “laminar desicans” (LD) in ERC. LD~Sp9D2 was the most abundant SpD ( **Fig S11A** ), and given its position between the GM layers, enrichment in low nuclei spots ( **Fig S7D** ), and weak association with ERC cell types ( **Fig S9** ), we annotated this SpD as the laminar desicans. Consistent with the notion that lamination of the ERC is less well-defined than that of neocortical regions<sup>35</sup> , ERC SpDs representing L2-4 did not specifically register with histological layers of DLPFC ( **Figure 1D** ). In contrast to superficial ERC layers, deeper layers annotated as L5~Sp9D3 and L6~Sp9D4 were more continuously laminar. L5~Sp9D3 showed high expression of _PCP4_ , a classic L5 marker in human cortex<sup>27,30,31</sup> ( **Fig S8** , **Figure 1D** ), as well as _ETV1,_ a L5a marker in rodent ERC<sup>32</sup> . We did not see strong evidence for L5 sublayers at this clustering resolution ( **Fig S12** ). L6~Sp9D4 was located between L5~Sp9D3 and WM, and registered with DLPFC L6 ( **Figure 1D** ). Registration to ERC Layer annotated neurons from Franjic et al. supported L2, L5, and L6 identities ( **Fig S9** ). Finally, we identified an inhibitory neuron SpD (Inhib~Sp9D9) with high expression of _GAD1_ and _GAD2_ , and registration to ERC inhibitory neurons, interspersed throughout the middle GM layers ( **Fig S8** , **Fig S9** ). 

Beyond GM domains, we identified two WM domains. We annotated a more superficial WM U-fiber layer (WM.uf~Sp9D7) aligned with known fiber tracts in ERC<sup>36</sup> and defined by low transcriptional activity ( **Fig S7A** ). We also defined a deeper WM layer (WM~Sp9D6) with relatively higher expression of canonical WM marker 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

genes, such as _MOBP_ ( **Fig S8** ). WM.uf~Sp9D7 in ERC spatially registered to the two WM SpDs in the DLPFC, while WM~Sp9D6 in ERC matched the superficial DLPFC WM domain, suggesting unique WM organization in the ERC ( **Figure 1D** ). Compared to mouse ERC<sup>33</sup> , human ERC contained more SpDs and substantially different gene expression in L3 and L5 ( **Fig S13** ). Having characterized SpDs in ERC, we next examined differences between SpD frequency across _APOE_ carrier groups to rule out changes in laminar organization related to AD risk. While all SpDs were represented in all donors, we observed different SpD frequencies across tissue sections, likely due to dissection variation ( **Fig S11A** ). However, differential proportion analysis with _crumblr_<sup>_37_</sup> , which utilizes centered log ratios (CLR, a transformation of proportion values) to test for composition differences, did not show significant differences in SpD composition by _APOE_ carrier status ( **Fig S14B-D** , **Fig S3** , **Table S4** ). These data represent the first molecular atlas of the human ERC and define transcriptionally discrete SpDs for downstream differential expression analyses. 

## **2.3 | Identification of fine resolution ERC single cell clusters and integration with SRT data** 

To define molecular profiles for ERC cell type populations, we generated snRNA-seq data for each donor (Chromium, 10x Genomics, **Figure 1A, Table S5** ). After quality control and batch correction, we performed two rounds of clustering to 1) identify clusters driven by low quality and 2) identify cell type clusters resulting in the characterization of 122,004 high quality nuclei ( **Fig S15** - **Fig S25** ). Based on literature-derived and data-driven marker gene expression<sup>19,38</sup> , cells were categorized into 38 fine subclusters across 8 broad cell types: astrocytes (subclusters: Astro.1-5), macrophages (Macro), microglia (Micro.1-5), oligodendrocytes (Oligo.1-5), oligodendrocyte precursor cells (OPC.1-5), vascular cells (pericytes (Vasc.PC), endothelial (Vasc.Endo), and vascular leptomeningeal cells (Vasc.VLMC)), plus excitatory (Excit) and inhibitory (Inhib) neurons with 8 and 7 sub-clusters, respectively ( **Figure 2A-B** , **Fig S26** , **Fig S27** , **Fig S28** ). Inhibitory neuron subclusters were annotated based on expression of specific inhibitory marker genes ( _SST_ , _VIP_ , _LAMP5_ , **Fig S27** , **Fig S29A** )<sup>30</sup> and cluster registration<sup>26–28</sup> against previously published DLPFC and ERC datasets<sup>29,39</sup> ( **Fig S30** ). We identified data-driven _MeanRatio_<sup>_40_</sup> marker genes for the fine subclusters to generate molecular profiles for these ERC cell type subclusters ( **Fig S28** , **Table S6** ). 

Spatial registration<sup>26–28</sup> between ERC snRNA-seq fine subclusters and ERC SRT SpDs revealed cellular organization within ERC cytoarchitecture ( **Figure 2D** ). This allowed for refined annotation of excitatory neuron subclusters based on their laminar organization, including two populations (Excit.L2_5.1 and Excit.L2_5.2) that mapped to both L2.3~Sp9D1 and L5~Sp9D3 ( **Figure 2D** ). Compared to ERC SpDs, all snRNA-seq inhibitory neuron subclusters correlated strongly with Inhib~Sp9D9 as expected. Vascular snRNA-seq subclusters mapped to the vascular SpD (Vasc~Sp9D8), astrocyte fine subclusters mapped to L1~Sp9D5, and all snRNA-seq oligodendrocyte subpopulations mapped to WM~Sp9D6 ( **Figure 2D** ). Macrophage and microglia subclusters had weak matches to Vasc~Sp9D8, and likewise for OPC subclusters to L1~Sp9D5 ( **Figure 2D** ). Integration of SRT and snRNA-seq data through spot deconvolution with _RCTD_<sup>_41_</sup> further confirmed SRT and cell type annotations, such as increased Astro proportions in L1~Sp9D5 ( **Fig S32** , **Table S7** ). 

Next, we examined _APOE_ and other known AD risk genes across all subclusters to evaluate the cellular landscape of AD risk. As expected, _APOE_ expression was highest in astrocytes, specifically Astro.1 ( **Figure 2C** , **Fig S10** ), although other cell types, including microglia, macrophage, and pericytes expressed _APOE_ at lower levels. While AD-associated cell states have been identified in several glia cell types<sup>20</sup> , none of our Astro, Micro, and Oligo subclusters showed high expression of genes linked to disease-associated cell type states such as _SERPINA3_ , _IL33_ , and _IL1B_ ( **Fig S29B-D** ). As donors in our cohort did not have AD-related pathology, this provided evidence that these previously reported disease-associated cell type states are not intrinsic to genetic risk for AD ( **Fig S29B-D** ). 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

To investigate whether _APOE_ carrier status, sex, and age influenced snRNA-seq cell type proportions, we examined subcluster composition across these demographic groups. While Astro and Oligo were the most abundant ERC cell types ( **Fig S26A** ), all 38 subclusters were detected in at least 19 donors, and 26 (68%) were detected in all donors. Subcluster composition varied across individual donors ( **Fig S26C** ), but no clusters were specific to one _APOE_ carrier group ( **Fig S26B** ). Next, we performed differential proportion analysis with _crumblr_<sup>_37_</sup> , over _APOE_ carrier status, sex, and age ( **Fig S33** , **Fig S34** , **Table S8** , **Methods: Differential proportion analysis** ). _APOE_ E4+ carriers showed a decrease in frequency in Oligo.1 and Oligo.2 compared to E2+ carriers ( **Fig S33** ). In female donors, Oligo.5 and Oligo.3 subclusters had significantly increased frequency compared to males ( **Fig S34** ). Age-associated proportion differences were identified in Oligo.5, with no significant interaction with _APOE_ carrier groups ( **Fig S34** ). Overall, Oligo frequency was the most variable over _APOE_ carrier status, sex, and age, suggesting changes in ERC cell composition could be a factor in AD risk with implications for early changes in AD. 

## **2.4 |** **_APOE_ carrier status influences gene expression in spatially-defined white matter and vascular domains** 

To understand the impact of _APOE_ carrier status on spatial gene expression in the ERC, we performed differential gene expression analyses of SRT data followed by Gene Ontology (GO) overrepresentation analysis in E4+ versus E2+ carriers adjusting for ancestry and sex ( **Fig S35** , **Fig S36, Table S9** ). The highest number of differentially expressed genes (DEGs, FDR < 0.05, 22 upregulated and 8 downregulated) was localized to Vasc~Sp9D8, which contained Astro, Oligo, and Vasc cells based on spot deconvolution analyses ( **Fig S32** ). These DEGs included downregulation of _CNTN2_ and _MAL_ , genes implicated in oligodendrocyte differentiation ( **Fig S36D** , **Figure 3G** ). In line with findings that WM may be most susceptible to early AD-related pathology,<sup>15,42</sup> the U-fiber WM SpD (WM.uf~Sp9D7) had the second most DEGs ( **Figure 3A-C** ). Specific to WM.uf~Sp9D7, we observed upregulation of the _MAPT_ paralogue _MAP2_ which has known functions in modulating tau pathology ( **Figure 3D** )<sup>43</sup> . Notably, _MAPT_ is an AD risk gene encoding the microtubule-associated protein tau<sup>44</sup> . Myelination and axon ensheathment GO terms were common in downregulated genes across WM.uf~Sp9D7, Vasc~Sp9D8, and L6~Sp9D4 ( **Figure 3G, Fig S36A-B, Table S10** ). 

While most DEGs were unique to one SpD, we identified several shared DEGs across multiple SpDs, several of which were linked to AD ( **Figure 3D** ). For example, _NPTX2_ , a gene involved in memory and learning, was significantly upregulated in both Vasc~Sp9D8 and L5~Sp9D3 ( **Figure 3D** ). _KLK6_ , a gene linked to dipeptidase activity and oligodendrocyte differentiation ( **Fig S36** ), was downregulated in E4+ in WM.uf~Sp9D7 and Vasc~Sp9D8, ( **Figure 3D-E** ). KLK6 is a serine protease expressed primarily by oligodendrocytes and is downregulated in the temporal cortex and hippocampus of AD patients<sup>45,46</sup> . Notably, KLK6 has been proposed as a biomarker for AD given that AD patients have higher KLK6 levels in cerebrospinal fluid<sup>47</sup> . Other genes related to dipeptidase activity ( _CAPN3_ , _FOLH1_ , _CNDP1_ ) were also downregulated in Vasc~Sp9D8 ( **Figure 3D, Fig S36A** ). Taken together, we observed distinct gene expression changes between E2+ and E4+ carriers across SpDs, implicating different biological processes across ERC layers. 

To directly investigate how ancestry and sex modify _APOE_ risk, we identified ancestry-specific and sex-specific DEGs across E2+ and E4+ carriers. For ancestry-specific analyses, we identified 15 DEGs in WM.uf~Sp9D7 for AA, while EA donors only had 2 downregulated DEGs (1 in each WM SpD, **Fig S37A** ). In WM~Sp9D6, _PEX14_ downregulation was observed in EA, but not AA donors ( **Figure 3A+F, Fig S37D, Methods: Differential expression analysis** ). _PEX14_ encodes a protein marker for peroxisomes, organelles involved in lipid homeostasis. Downregulation of _PEX14_ is consistent with peroxisome density decreases in the ERC as AD pathology increases<sup>48</sup> . Ancestry-specific E4+ downregulation of _PEX14_ suggests reduction of peroxisomes may be more pronounced in E4+ EA individuals. We next examined risk difference between males and females, and in total identified 91 male DEGs in WM.uf~Sp9D7, and 1 female DEG, _PAX6_ , in WM~Sp9D6 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

( **Fig S38A+D+G** ). The larger number of DEGs in males was likely influenced by the uneven representation of sexes across the cohort (21/30 male; 70%). Similar to the overall DEG results ( **Table S10** ), genes downregulated in male WM~Sp9D6, such as _MAL_ , _KLK6_ , and _CD9,_ were associated with myelination. In summary, we found that _APOE_ carrier status has the largest impact on gene expression in WM and vasculature SpDs with differences across ancestry and sex. 

## **2.5 |** **_APOE_ E4+ is associated with altered transcription in oligodendrocytes** 

AD causes diverse changes across cell types<sup>7,16</sup> . Given the limited cell type resolution of SRT data, we next leveraged our paired snRNA-seq data to perform differential expression followed by GO overrepresentation analysis between _APOE_ carrier groups. We compared E2+ vs. E4+ carriers at both broad cell type and fine subcluster resolution. At broad resolution, Oligo had the most DEGs, followed by Astro, Excit and Inhib neurons ( **Figure 4A-B** , **Fig S39** , **Table S11** ). We observed very few DEGs in other broad cell types, including microglia. DEGs were often cell type-specific, although some genes, such as _NPTXR,_ were upregulated in multiple cell types (i.e. Astro, Oligo, and Excit ( **Figure 4C** )) in E4+ compared to E2+ carriers. Genes upregulated in Astro in E4+ carriers, such as _NETO1_ and _PLPPR4,_ were associated with synaptic membrane GO terms ( **Table S12** , **Figure 4C** ). In Oligo, upregulated genes in E4+ carriers, such as _ANXA1,_ were associated with extracellular matrix and external encapsulating structure ( **Figure 4B** , **Fig S40A+C** ). We also observed upregulation of calcium channel genes in E4+ Oligo ( **Fig S40B+D** ). Likewise, _CD69_ had the largest fold change between E4+ and E2+ Oligos ( **Figure 4F** ). 

Similar to SRT data, we also examined ancestry- and sex-specific DEGs by cell type across _APOE_ E2+ and E4+ carriers. Ancestry-specific analysis identified 98 DEGs in Astro in AA donors ( **Figure 4A** , **Fig S37B** ), with _JUP_ upregulated in E4+ carriers with a large difference between EA and AA donors ( **Figure 4, Fig S37H** ). _RIPK2_ was uniquely downregulated in Vasc of EA donors compared to AA donors ( **Figure 4F).** Sex-specific DEGs were detected mostly in males (948 DEGs), with the majority observed in Oligo and Excit. Only 2 DEGs were detected in females ( **Fig S38B+E+H** , **Methods: Differential expression analysis** ), likely due to reduced sample size. In summary, DE analysis at the broad cell type level was consistent with DE analysis in SRT data, with most DEGs identified in glia-enriched SpDs (WM.uf~Sp9D7 and Vasc~Sp9D8) and Oligos. 

## **2.6 | Fine resolution snRNA-seq DEGs concentrated in an oligodendrocyte subcluster** 

Given that broad cell types contain a diversity of highly heterogeneous subtypes, we next investigated differential gene expression in our fine resolution snRNA-seq subclusters between _APOE_ E2+ and E4+ carriers. The majority of DEGs were found in oligodendrocyte subcluster Oligo.3 ( **Figure 5A, Fig S41** , **Table S13** , 679 upregulated and 343 downregulated genes, FDR<0.05). Downregulated genes in Oligo.3 were implicated in myelination and oligodendrocyte differentiation, such as _PLP1_ , _MAG_ , _MAL_ , _MBP_ , _SOX10_ , and _OPALIN_ ( **Figure 5B** , **Fig S42A** , **Table S14** ). The gene encoding tau, _MAPT_ , is expressed in oligodendrocytes and has a significant developmental role in oligodendrocyte maturation and myelin synthesis<sup>49</sup> . _MAPT_ was downregulated in Oligo.3 ( **Table S13** ), suggesting a link between AD risk and impaired oligodendrocyte differentiation. Upregulated Oligo.3 DEGs included _FOS_ , _TLR2_ , _STAT1_ , and _STAT4_ , which are all involved in response to calcium ion ( **Figure 5B, Fig S42B, Table S13** ). _TLR2_ , _STAT1_ , and _STAT4_ are also associated with inflammation, and may suggest an interferon response<sup>50</sup> . Specifically, _TLR2_ promotes a pro-inflammatory feed forward loop that causes secondary inflammation in AD pathogenesis<sup>51</sup> . This suggests that in E4+ carriers, Oligo.3 may exist in an immune-reactive state. Oligo.3 cells also had significant upregulation of _LRRK2_ , a gene implicated in Parkinson’s disease (PD)<sup>52</sup> , which is of interest given commonalities between PD and AD<sup>53</sup> . OPCs showed the highest _LRRK2_ expression (viewable through our _iSEE_ -powered app<sup>54</sup> ), which is consistent with reports showing _LRRK2_ knockdown affects OPC to oligodendrocyte maturation<sup>55</sup> . 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

Next, we examined DEGs in other subclusters, with both Astro.3 downregulated and Micro.4 upregulated in E4+ DEGs presenting common GO overrepresented terms with Oligo.3 DEGs down and upregulated in E4+, respectively ( **Fig S44** ). Astrocyte subcluster Astro.3 shared many downregulated DEGs with Oligo.3 ( **Figure 5C** , **Table S13** ), and also showed GO overrepresentation hits for myelination terms ( **Figure 5D+E, Fig S42A** ). Notably, _OPALIN_ was the most significant downregulated gene in Astro.3 ( **Figure 5E** ). Generally, oligodendrocytes express very low levels of _APOE_ , therefore, the _APOE_ effect in the Oligo.3 subcluster may be due to effects in cell type in which _APOE_ is more highly expressed, such as astrocytes ( **Figure 2** )<sup>7</sup> . Communication between two or more cell types could lead to coordinated responses in gene expression, which could lead to common sets of DEGs<sup>56–58</sup> . For instance, DEGs downregulated in Inhib in E4+ carriers included _PLP1_ and _OPALIN_ , which were also downregulated DEGs in Oligo.3 ( **Figure 4B+D** , **Fig S42A** ). 

To better characterize cellular interactions between Oligo.3 and other fine resolution ERC subclusters, we performed cell to cell communication (CCC) analysis with _LIANA+_<sup>_59_</sup> to identify recurrently used ligand-receptor (LR) pairs between a specific pair of subclusters (LR pairs observed in at least 20 donors). Unsurprisingly, communication among neuronal subclusters accounted for the most LR pairs in commonly observed interactions ( **Fig S43A, Table S16** ). Oligo.3 was either the source (n=115) or the target (n=111) for many recurrent LR interactions. Oligo.3 cells frequently communicated with several neuronal populations including Excit.L2, while also communicating with itself ( **Fig S43B** ). Common LR interaction genes and subcluster DEGs only overlapped in Oligo.3, involving 11 LR interactions communicating between Oligo.3 and OPC, Oligo, or neuronal subclusters ( **Fig S43C)** . DEG-involved L-R interactions were most spatially likely in gray matter domains ( **Fig S43D** ). Overall, altered gene expression in Oligo.3 may impact communication with linked cell types across ERC and within specific local microenvironments. 

Identification of Oligo.3 as the primary subcluster implicated in _APOE_ E4+ risk prompted further investigation into the molecular identity of all 5 Oligo subclusters. Trajectory analysis revealed that Oligo.3 was most closely related to oligodendrocyte precursor cells (OPC), suggesting Oligo.3 represented a more immature cell state compared with Oligo.1 and Oligo.2, the most mature Oligo subclusters ( **Figure 5D** , **Fig S29, Methods: Oligodendrocyte subcluster trajectory analysis** ). Analysis of marker genes within Oligo subclusters revealed that Oligo.1 and Oligo.2 highly express marker genes associated with mature myelinating Oligos, such as _OPALIN_ and _MOG_ ( **Figure 5E** , **Fig S29D** ). Top Oligo.3 enrichment marker genes, including _LINGO2, GPM6A_ , and _KCNJ3_ , were implicated in neuronal communication. Many Oligo.3 marker genes were shared with OPC.5, supporting the close relationship between these subclusters identified by trajectory analysis ( **Figure 5D-E** ). Following Oligo.3 in the trajectory analysis, Oligo.4 also showed marker genes involved in neuronal communication and had higher expression of myelination genes, although lower than that of Oligo.1 and Oligo.2 ( **Figure 5E** , **Fig S29D-E** ). In comparison to other Oligo subclusters, Oligo.5 had higher expression of vascular-associated genes, such as _ARHGEF3_ , suggesting this population may represent perivascular oligodendrocytes<sup>20</sup> ( **Figure 5E)** . Overall, trajectory and marker gene analyses support the identification of Oligo.3 as a non-myelinating oligodendrocyte population. Taken together with differential expression analyses, our data support a model in which large differences in transcription in Oligo.3 between E2+ and E4+ carriers could distinguish different cell states associated with AD risk. In E2+ carriers, Oligo.3 could be primed to differentiate into mature myelinating oligodendrocyte populations, while in E4+ carriers, Oligo.3 may be in an inflammatory state with reduced maturation into myelinating oligodendrocytes ( **Figure 5F** ). 

Next, we evaluated the impact of ancestry and sex on Oligo.3 gene expression across E2+ and E4+ carriers. Both AA and EA donors showed ancestry-specific DEGs associated with _APOE_ carrier status in Oligo.3 ( **Fig S37B** ), with some genes regulated in opposite directions ( **Fig S37E+H** ). Oligo.3 upregulated genes in E4+ AA donors were associated with modulation of chemical synaptic transmission, neurotransmitter transport and secretion, and calcium ion transport. On the other hand, upregulated genes in E4+ EA donors were associated with muscle tissue development and extracellular matrix organization ( **Fig S45** ). In particular, Oligo.3 showed 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

upregulation in E4+ EA donors of _SORBS1_ , _ADRA1B_ , and _ATP1A2,_ genes implicated in the cellular component GO term caveola. Caveolae are bulb-shaped pits in the plasma membrane implicated in active intracellular signal transduction supporting cell survival signaling<sup>60</sup> , and they have been previously proposed as a target for AD treatment<sup>61</sup> . In terms of sex, Oligo.3 sex-specific DEGs were only detected in males (1,830 DEGs, **Fig S38C** ). This may reflect oligodendrocyte transcriptional changes associated with AD observed only in males<sup>18,62</sup> , but interpretation is limited by the lower number of female donors in our study. Some Oligo.3 DEGs in males, such as _PRKCH_ and _ITPA3_ ( **Fig S38F+I** ), showed expression changes trending in an opposite direction from that of females, suggesting diverging sex-specific changes associated with _APOE_ carrier status. In summary, _APOE_ E4+ carriers show differential gene expression in a specific non-myelinating oligodendrocyte subtype suggesting a differentiating state in E2+ donors compared to an immune reactive state in E4+ donors, with individual DEGs and their functions showing differences across donors with EA and AA ancestries. 

## **2.7 | Detection of oligodendrocyte risk signatures in AD** 

Previous snRNA-seq studies in AD donors report differential expression in oligodendrocytes<sup>17,19</sup> . To determine whether AD risk signatures overlap with DEGs associated with AD diagnosis, we compared our data to two publicly available postmortem human snRNA-seq datasets including AD donors–one in the ERC (Grubman et al.)<sup>19</sup> and one in the prefrontal cortex (Blanchard et al.)<sup>17</sup> . First, we performed gene set enrichment analysis between our fine resolution subcluster DEGs and cell type DEGs from Grubman et al., which included 6 AD donors and 6 controls, across a range of _APOE_ genotypes<sup>19</sup> ( **Table S15** ). We observed significant overlap (FDR < 0.05) between downregulated Oligo DEGs in AD donors and downregulated Oligo.3 DEGs in _APOE_ E4+ carriers, including a shared decrease in _PLP1_ and _OPALIN_ . However, there was no enrichment between upregulated Oligo DEGs in AD donors and upregulated Oligo.3 DEGs in _APOE_ E4+ carriers ( **Fig S46A** , **Table S15** ). There was significant enrichment between Grubman et al. downregulated genes in Oligo and AA downregulated genes in Oligo.3 ( **Fig S47A** ). Grubman et al. also examined DEGs between AD and control donors in six Oligo subclusters<sup>19</sup> . Our Oligo.3 subcluster had the highest correlation with their Oligo o4 subcluster, which was present in both AD and control donors ( **Fig S46B** )<sup>19</sup> . Oligo o4 showed upregulation of genes enriched in synapse organization, calcium signaling, and metal ion transport<sup>19</sup> , similar to GO terms identified for upregulated Oligo.3 DEGs in E4+ carriers ( **Figure 5E** ). 

Next we compared our snRNA-seq DEGs to cell type DEGs from Blanchard et al., which analyzed gene expression differences between E3/E3 against E3/E4 and E4/E4 Oligos in the prefrontal cortex (PFC) of 20 AD and 12 control donors<sup>17</sup> . We found significant enrichment between our Oligo.3 downregulated DEGs in E4+ carriers and their AD downregulated Oligo genes in E3/E4 vs. E3/E3 carriers, again including _OPALIN_ and _PLP1_ ( **Fig S46C, Table S15** ). We also observed opposite significant enrichment between Oligo.3 E4+ upregulated DEGs and several sets of DEGs identified by Blanchard et al.: downregulated Oligo DEGs identified in E3/E4 vs. E3/E3 in donors with no AD, DEGs from E4+ vs. E3/E3 in all donors, and induced pluripotent stem cells (iPSC)-derived E4/E4 vs. E3/E3 Oligos ( **Fig S46C** ). Ancestry-specific Oligo.3 AA DEGs also showed opposite significant enrichment ( **Fig S47** ). Congruently, Oligo.3 E4+ upregulated DEGs were enriched with upregulated DEGs in iPSC-derived Oligos<sup>17</sup> ( **Fig S46C** ). Blanchard et al. highlighted that genes involved in cholesterol homeostasis were upregulated in Oligos between _APOE_ genotypes, while myelination-related genes were downregulated<sup>17</sup> . In contrast, we did not see differential expression of cholesterol-related genes in Oligo.3, but we did replicate downregulation of myelination-related genes ( _PLP1_ , _MAG_ , _PLLP_ , and _OPALIN_ , **Fig S46D** ). While not significant, the same trend was observed in ancestry-specific DEGs ( **Fig S47C** ). 

Together, our study in _APOE_ E4+ carriers and two previously published studies in AD donors consistently show downregulation of oligodendrocyte differentiation and myelination genes, such as _PLP1_ and _OPALIN_ , and their 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

corresponding GO terms<sup>17,19</sup> . While myelination and oligodendrocyte differentiation have been previously implicated in AD pathogenesis<sup>17</sup> , we link these processes to changes in a specific oligodendrocyte population in _APOE_ E4+ carriers of middle age with no clinical signs of AD. 

## **2.8 | Association between** **_APOE_ carriers and AD pathology linked to Oligo.3** 

To identify common gene expression signatures between SRT and snRNA-seq data, we used a Multi-Omics Factor Analysis (MOFA) framework to define coordinated gene expression patterns<sup>63–65</sup> , or MOFA factors, across the datasets. Each MOFA factor assigns contribution weights to expressed genes independently for each input gene expression view (either a SRT SpD or a snRNA-seq subcluster)<sup>63–65</sup> , thus summarizing coordinated expression across spatially-defined local cell communities and cell types. MOFA factors are then compressed into a latent space such that each donor has one score for each MOFA factor<sup>63–65</sup> . The donor-level MOFA factor scores can then be tested for statistical association with donor-level covariates<sup>65</sup> . The gene-level MOFA factor weights provide information about the contribution from each gene to the MOFA factor within each SRT SpD or snRNA-seq subcluster. The genes with the highest and lowest gene-level MOFA factor weights provide a signature pattern for the factor, and these signature genes provide a biological functional interpretation for the factor. Overall, MOFA factors link coordinated expression patterns to jointly explain differences between donors. We calculated 7 MOFA factors from both snRNA-seq subclusters and SRT SPDs, then tested for factor associations with _APOE_ carrier status (E2+ or E4+), ancestry, age, sex. We also considered several measures of AD pathology, including Braak stage and CERAD score, since MOFA examines factor weights on a per donor basis ( **Figure 6A** , **Table S17** , **Methods: Multicellular factor analysis** ). We note that only eighteen donors had available Braak staging as middle age donors with no clinical AD symptoms are not routinely screened for AD pathology. To overcome this limitation, we performed immunostaining for pTau in adjacent ERC tissue sections from each donor ( **Fig S1E** ). Overall levels of pathology increased with age, but did not separate by _APOE_ carrier status ( **Fig S1F** ). 

We identified that MOFA factor 3 donor-level scores were associated with _APOE_ carrier status and pTau pathology ( **Figure 6A** ). Factor 3 explained a high percent of gene expression variance in WM~Sp9D6 in SRT data and Oligo.3, Oligo.4, Oligo.5 (Oligo.3-5), and Excit.L5.2 in snRNA-seq data ( **Figure 6A** ). Higher factor 3 scores were nominally associated with E4+ vs. E2+ (p = 0.014, FDR = 0.095, **Figure 6B** ) and female vs. male donors (p = 0.056, FDR = 0.395, **Figure 6B** ). Surprisingly, MOFA factor 3 donor-level scores also had a significant negative association (FDR< 0.05) with pTau scores in adjacent ERC tissue sections ( **Figure 6B** ), indicating that genes implicated in this coordinated gene expression pattern were associated with both AD risk and pTau levels. A combined category of _APOE_ carrier status and pTau detection showed highest factor 3 donor-level scores for E4+ and no detection of pTau ( **Figure 6C** ). 

To biologically interpret MOFA factor 3, we next examined its signature genes in WM~Sp9D6 and Oligo.3-5 ( **Figure 6D-E** ). The top five MOFA factor 3 signature genes that had high gene-level weights in WM~Sp9D6 or Oligo.3-5 ( **Figure 6D** ) overlapped with upregulated E4+ DEGs in Oligo.3 ( **Figure 6E** ), although not all these genes were Oligo.3 upregulated E4+ DEGs, or WM~Sp9D6 or Oligo.4-5 upregulated E4+ DEGs. Likewise, the top five MOFA factor 3 signature genes with the lowest gene-level weights had lower expression in E4+ in Oligo.3-5 and WM~Sp9D6, with only three of these genes being E4+ downregulated DEGs in Oligo.3 ( **Figure 6D-E** ). MOFA factor 3 composed a coordinated expression pattern in Oligo.3-5 in the spatially defined WM~Sp9D6 cell community, and this coordinated expression pattern explained differences between _APOE_ carriers and observed pTau pathology in ERC. The MOFA framework identified signature genes that supported the independent DEG analysis results in Oligo.3. At the same time, MOFA identified additional genes contributing to _APOE_ risk changes in other Oligo subclusters and WM~Sp9D6, such as _SYNPO, HES5_ , and _MGAT5B_ ( **Figure 6D** ). These genes were not expressed in Oligo.3-5, but were expressed in WM~Sp9D6 ( **Figure 6D** ), and have been previously implicated in AD and oligodendrocyte maturation<sup>66–71</sup> .The MOFA 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

framework thus independently supported DGE results, while also recovering complementary smaller expression changes missed by DGE analyses. In summary, MOFA provided further evidence for non-myelinating oligodendrocytes (Oligo.3-5 subclusters, **Figure 5** ) as vulnerable in _APOE_ E4+ carriers and identified additional genes previously implicated in AD in these cell types and associated WM. 

# 3 | Discussion 

Here we characterized the spatio-molecular landscape of epidemiological AD risk factors ( _APOE_ carrier status, ancestry, and sex) at cellular resolution in the neurotypical human ERC by generating paired SRT and snRNA-seq data from middle age donors. Our study focuses on the molecular biology of risk prior to pathology associated with clinical dementia. We annotated nine spatial domains (SpDs) and 38 cellular subclusters in the SRT and snRNA-seq data, respectively. The organization of SpDs reflected the structure of the periallocortex, highlighting reduced laminar organization compared to neocortical structures such as the DLPFC<sup>35</sup> . Unique ERC SpDs included LD~Sp9D2, with decreased cellular density, and WM.uf~Sp9D7, a fibertrack WM region. In the paired snRNA-seq data, we defined glial subclusters including five oligodendrocytes subclusters that map to different stages of oligodendrocyte maturation. This data provides a resource for understanding the spatio-molecular organization of the human ERC, and is explorable through interactive web application: SRT data via _spatialLIBD_<sup>_26_</sup> and snRNA-seq data through _iSEE_<sup>_54_</sup> . Analysis of _APOE_ -dependent risk revealed the most transcriptomic differences in glia-enriched SpDs (WM.uf~Sp9D7 and Vasc~Sp9D8) and a non-myelinating oligodendrocyte sub-cluster (Oligo.3), including ancestry-specific changes. 

SRT facilitated localization of _APOE_ -dependent changes across the spatial topography of the ERC. We found the highest number of _APOE_ -dependent DEGs in vasculature and WM domains (Vasc~Sp9D8, and WM.uf~Sp9D7). These data provide evidence that transcriptomic changes may occur early on in WM in individuals with high AD risk, which is consistent with changes in WM preceding accumulation of plaques and tangles in animal models<sup>15</sup> . Changes in Vasc~Sp9D8 could reflect _APOE_ E4+ dysfunction in the blood brain barrier, which has been noted in pre-clinical AD<sup>72</sup> . Downregulated DEGs in WM and vasculature in _APOE_ E4+ carriers were also enriched for myelination-related GO terms, which may reflect early changes leading to reduced or altered myelination, which has been observed in the WM of AD patients, particularly in the ERC<sup>15</sup> . _NPTX2_ upregulation in Vasc~Sp9D8 and L5~Sp9D3 is counter to findings of _NPTX2_ downregulation in AD<sup>73</sup> , but this discrepancy could reflect evolving changes or compensation as a factor of risk, early pathology, and more advanced AD. SRT studies in human ERC tissue from AD donors could clarify how disease progression impacts these changes. Differential expression of both _NPTX2_ and its receiver _NPTXR_ in different SpDs and cell types could be evidence of dysregulation of ligand-receptor pairs. 

While SRT data highlighted transcriptomic changes associated with vasculature in _APOE_ E4+ carriers, we did not detect many DEGs associated with vasculature by snRNA-seq ( **Fig S41** ). This discrepancy is likely due to insufficient power (~53 vascular cells/donor, **Fig S26A** )<sup>74</sup> . Previous imaging studies found that neurofibrillary tangles were concentrated in L2 during AD progression, and AD mouse models highlighted L2 neuron vulnerability<sup>9,14</sup> . We did not observe DEGs in L2.3~Sp9D1 and only 7 total DEGs in excitatory L2 subclusters ( **Fig S41** ). Among other neuronal SpDs, a limited number of DEGs (21 total) were identified in Inhib~Sp9D9, L5~Sp9D3, and L6~Sp9D4 ( **Figure 3A** ), suggesting that _APOE_ risk has a limited effect in ERC GM layers. For neuronal cell types, we detected moderate signal at the broad cell type level ( **Figure 4A** ), which only resulted in a few DEGs at the fine subcluster resolution ( **Fig S41** ), likely due to the small number of cells per donor for these subclusters ( **Fig S26A** )<sup>74</sup> and the potentially limited _APOE_ impact on ERC neurons. Differences between snRNA-seq and SRT results likely reflect the fact that snRNA-seq measures only nuclear transcripts, while SRT measures both cytosolic and neuropil transcripts. Our paired dataset provides a more comprehensive assessment of gene expression changes across spatial compartments and fine resolution subclusters. 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

Fine cell type subclusters provided a high resolution view of cellular diversity in the ERC, allowing for detection of _APOE_ associated changes in Oligo.3. Multiple findings pointed to an association between _APOE_ E4+ carriers and impaired oligodendrocyte differentiation, which supports a recent hypothesis that a vulnerable pre-myelinating oligodendrocyte contributes to AD<sup>20</sup> . Gene expression in Oligo.3 suggests that this sub-cluster is non-myelinating, combined with trajectory analysis this could suggest a pre-myelinating identity, although further work is needed to profile oligodendrocyte maturation process in the human ERC. Our DGE analyses support the hypothesis that maturation is stalled in E4+ Oligo.3 , which could explain the reduced proportions of myelinating Oligo.1 and Oligo.2 observed in E4+ donors through cell type frequency analyses. Corresponding increases in OPC.5 could also be linked to this disruption, perhaps from increased OPC recruitment in response to inadequate numbers of myelinating oligocytes ( **Fig S33B-E** ). Reduction of myelinating Oligo populations could disrupt myelination, which may be related to the first signs of neurodegeneration and/or AD pathogenesis<sup>75</sup> . Our cell type frequency changes in E4+ carriers are in line with observations of increased frequency of OPCs in an AD mouse model and decreased Oligos in postmortem AD patients<sup>76</sup> , although AD-associated frequency changes in oligodendrocytes are inconsistent across the literature<sup>15,77</sup> . Although _crumblr_ attempts to control for confounding factors<sup>37</sup> , cell type frequency analyses in snRNA-seq data can be biased, and validation with alternative assays would provide further support for these observations. Furthermore, while our data suggests alteration of oligodendrocyte maturation, we cannot exclude the possibility that Oligo.3 cells mediate risk via direct interactions with neurons and glia independent of a role in myelination. 

Since expression of _APOE_ in Oligo.3 is low, the mechanism by which _APOE_ allelic variation impacts this cell type is likely indirect. High expression of _APOE_ in Astros and observations that _APOE_ E4+ disrupts lipid transport and oligodendrocyte differentiation via Astro-Oligo signaling suggests the involvement of astrocytes<sup>78,79</sup> . Supporting the potential of astrocytes mediating this mechanism, DEGs in Astro.3 pointed to disruption of similar biological processes as in Oligo.3. Follow up work in cellular models will be necessary to elucidate the causal origin of _APOE_ genotype affecting Oligo.3 gene expression. For example, impaired signaling between Astro-Oligo could be directly investigated in human iPSC-derived co-cultures derived from E2+ and E4+ donors<sup>17</sup> . 

A unique aspect of our study design was assessing the impact of ancestry and sex on gene expression associated with _APOE_ carrier status. We found large numbers of ancestry and sex-specific differences in Oligo.3 DEGs, suggesting that these factors could modulate the observed disruption in Oligo biology. Due to limitations in the number of female donors in our cohort, larger studies with more females will be needed to confirm sex-specific transcriptional changes. However, previous studies have reported male specific changes in Oligos from AD donors<sup>18,62</sup> , providing evidence for sex-specific differences associated with illness state that may also be related to risk. We also found profound effects of ancestry on Oligo.3 gene expression across _APOE_ carrier status. Given the comparable number of AA and EA donors, we were well powered to detect these findings. GO overrepresentation analysis of ancestry-specific Oligo.3 DEGs highlighted different functional pathways. For instance, only EA donors had E4+ upregulated genes involved in extracellular matrix organization, which is likely linked to the association of _APOE_ E4+ with blood-brain barrier (BBB) dysfunction that predicts cognitive decline<sup>72</sup> . Moreover, _APOE_ E4+ and amyloid beta have been found to modify microstructural abnormalities associated with BBB breakdown in the ERC in a predominantly EA cohort<sup>80</sup> . Our study provides the first evidence that there are interactions between ancestry and _APOE_ risk in cell types and SpDs of the ERC that may contribute to the reduced risk effect of _APOE_ E4+ in AA compared with EA<sup>4</sup> . Future studies should aim to replicate these findings in the ERC or other brain regions in a larger donor cohort carefully controlled for sex, ancestry, and _APOE_ carrier status. 

When comparing gene expression changes associated with AD risk in ERC to previously published snRNA-seq datasets in other brain regions from patients with AD, we encountered both commonalities, such 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

as E4+ downregulated oligodendrocyte DEGs, and contrasting findings, such as Oligo.3 E4+ upregulated genes enriched in downregulated DEG sets from other cell types<sup>17,19</sup> . Discrepancies could be due to differences in 1) statistical methods, 2) demographics between donors, 3) brain region (e.g. PFC vs. ERC), 4) sample size, and 5) presence of AD pathology. Specifically regarding statistical methods used, previous AD DGE results were computed using effective cell-level gene marker finding methods<sup>17,81</sup> , instead of pseudobulk DGE methods that allow adjusting for sample-level covariates<sup>74</sup> , batch effects<sup>37</sup> , cell type heteroscedasticity<sup>82</sup> , high frequency of zeros in expression data<sup>83</sup> , or identify differential detection<sup>84</sup> . An analysis of previously published snRNA-seq AD datasets<sup>17–19,38</sup> combining a common oligodendrocyte subcluster annotation with the latest sc/snRNA-seq DGE statistical methods could be useful to validate differences in oligodendrocytes across brain regions, AD risk in additional neurotypical donors, and changes due to the presence of AD. 

Using cell-to-cell communication (CCC) analysis, we identified ligand-receptor (LR) pairs involving DEGs associated with _APOE_ carrier status. However, we only observed LR pairs involving DEGs in Oligo.3, potentially due to the larger number of DEGs in this subcluster ( **Fig S43C** ). Overall, Oligo.3 was implicated as both a source and target across different LR pairs (115 vs 111), and frequently communicated with Excit.L2 and other neuronal subclusters along with itself ( **Fig S43B** ). Some Oligo.3 LR pairs involving DEGs could be involved in communication cascades leading to further changes in Oligo.3 between _APOE_ carrier groups. While we had hypothesized that CCC results might link _APOE-_ expressing astrocytes to Oligos and show overlap with Oligo.3 DEGs, no such genes were identified. Further research will be needed to determine whether _APOE_ allele changes originate in Oligo.3, or if Oligo.3 is the most susceptible to alterations in cell to cell communication from other _APOE_ -expressing cell types. 

Multi-Omics Factor Analysis (MOFA)<sup>63–65</sup> identified factor 3, which represented a coordinated expression pattern between non-myelinating Oligos (Oligo.3-5) and WM~Sp9D6. Interestingly, pTau detection in the ERC had a strong negative association with MOFA factor 3. On the other hand, MOFA factor 3 supported a positive association between _APOE_ risk and E4+ upregulated gene expression changes in Oligo.3-5 (snRNA-seq) and WM (SRT), while additionally implicating genes not found through DGE. MOFA identified genes associated with AD risk only expressed in WM~Sp9D6 that were not detected in Oligo.3-5, including: _SYNPO,_ which was recently linked to AD genome wide association study using UK Biobank data<sup>66</sup> _; HES5_ , which is important for neural stem cell homeostasis<sup>67–69</sup> and was identified as a DEG in 1-month-old mice from a triple transgenic mouse model of AD; and _MGAT5B_ whose deficiency decreases astrocyte activation and increases oligodendrocyte maturation in demyelinating mouse brain model<sup>70,71</sup> . MOFA also detected _CPNE4_ , an upregulated E4+ DEG expressed in both WM~Sp9D6 and Oligo.3. _CPNE4_ has a copy number variant associated with AD and is a hippocampus CA3 AD DEG<sup>85,86</sup> . These findings suggest that transcriptomic differences in Oligo.3 and other non-myelinating oligodendrocytes may precede the onset of AD pathology in high risk individuals, and further transcriptional differences occur at the onset of pTau deposition. Supporting this interpretation, Blanchard et al.<sup>17</sup> showed greater downregulation of myelination genes in donors without AD pathology relative to positive AD pathology. Our work provides important justification for future studies to investigate this relationship using iPSC-derived co-cultures of cortical neurons and oligodendrocytes<sup>17</sup> , as well as assembloid models to interrogate oligodendrocyte function<sup>87</sup> in the context of AD risk and resilience. 

While this study was primarily focused on understanding _APOE_ E4+ risk and E2+ resilience in the context of AD, it is important to note that _APOE_ E4+ has also been associated with increased risk of cognitive decline in Parkinson’s disease (PD)<sup>88,89</sup> . Interestingly, we found upregulation of the PD-associated gene _LRRK2_ in Oligo.3<sup>52</sup> , highlighting this oligodendrocyte subcluster as potentially also relevant for PD. _LRRK2_ has varied roles across tissues and cell types, including cytoskeletal function, membrane trafficking, subcellular localization and ability to phosphorylate members of the family of Rab-GTPases<sup>90</sup> . In the brain, _LRRK2_ is most highly expressed in OPCs<sup>91</sup> , although the literature exploring _LRRK2_ expression in the human brain is scarce. _LRRK2_ expression has been associated with oligodendrocyte differentiation, with evidence that _LRRK2_ 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

knockdown prevents differentiation and subsequent oligodendrocyte maturation<sup>55,92</sup> . Pre-myelinating oligodendrocytes have also been recently linked to PD genetic risk<sup>93</sup> , supporting a potential broader role for Oligo.3 in neurodegenerative diseases. Our results suggest that oligodendrocyte differentiation could be a key process by which _APOE_ E4+ and _LRRK2_ interact with potential impact on both PD and AD. 

In the current study, we examined molecular changes in the ERC, a brain region involved in the first stages of AD<sup>9,10</sup> . However, AD pathogenesis involves multiple brain regions<sup>94</sup> . For example, norepinephrine (NE) neurons in the locus coeruleus (LC) send neuronal projections to the ERC forming a unidirectional LC-ERC circuit that is an initial site of degeneration in AD<sup>95</sup> . The molecular changes that contribute to AD progression and disrupted functional connectivity in the LC-ERC circuit are not understood. The MOFA framework allows integrating data from different assays performed on the same set of donors, even if not all genes are expressed in the different input gene expression views<sup>65</sup> . This makes the MOFA framework ideal for integrating gene expression data from different brain regions that almost by definition, do not express the same sets of genes. 

In conclusion, we used integrated SRT and snRNA-seq approaches to define the cellular and molecular anatomical organization of the human ERC in a unique cohort of donors stratified by _APOE_ carrier status, sex, and ancestry. We found that transcriptional changes associated with increased AD risk converged on a non-myelinating oligodendrocyte population, with differences in dysregulation between African and European ancestry. Our findings suggest that AD risk in the ERC may be associated with disrupted oligodendrocyte function and changes in myelination, potentially contributing to future neurodegeneration. 

# Funding 

This project was supported by a Carol and Gene Ludwig Award for Neurodegeneration Research (DRW) and the Lieber Institute for Brain Development (LIBD). 

# Acknowledgements 

We thank Amy Deep-Soboslay and James Tooke for their work in sample curation and clinical characterization at LIBD. We thank Geo Pertea for maintaining and imputing the LIBD DNA genotype data. We gratefully acknowledge use of the facilities at the Joint High Performance Computing Exchange (JHPCE) in the Department of Biostatistics, Johns Hopkins Bloomberg School of Public Health that have contributed to the research results reported within this paper. We thank Alison M. Goate (Mount Sinai), Brady J. Maher (LIBD), and Alejandra I. Romero-Morales (LIBD) for constructive feedback on the manuscript preparation. We thank the physicians and staff at the brain donation sites and the generosity of donor families for supporting our research efforts. We thank Hao Zhang and Joseph Margolick from the Flow Cytometry Cell Sorting Core Facility at Bloomberg School of Public Health, Johns Hopkins University (JHU) for doing FACS sorting. The FACS sorting facility was supported by 1S10OD016315-01,1S10RR13777001, and in part by CFAR: 5P30AI094189-04. We thank the Johns Hopkins University Single Cell and Transcriptomics Sequencing Core for single nucleus RNA and SRT sequencing. Finally, we thank the families of Connie and Stephen Lieber and Milton and Tamar Maltz for their generous support of this work. 

# Author Contributions Statement 

Conceptualization: LAHM, DRW, KM, MR, KRM, LCT Data curation: LAHM, HRD, RAM, SH, LCT 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

Formal analysis: LAHM, HRD, NJE Funding acquisition: DRW Investigation: HRD, SVB, MRV, RAB, RZ, SCP, KRM Methodology: SCP, KRM Project administration: KM, KRM, LCT Resources: JEK, TMH, DRW Software: LAHM, NJE, BM Supervision: DRW, KM, MR, KRM, LCT Validation: HRD, RZ Visualization: LAHM, HRD Writing – original draft: LAHM, HRD, SVB, MRV, NJE, RZ, JRE, MGP, SH, SCP, KRM, LCT Writing – review & editing: LAHM, JRE, MGP, SCP, DRW, KM, MR, KRM, LCT 

## **Competing interests** 

The authors declare that they have no competing interests. 

# Data Availability 

Raw data generated as a part of this study have been deposited on the Gene Expression Omnibus (GEO) with accession numbers GSE307990 and GSE308007. We also created two web applications to help explore this data and can be found on <u>https://research.libd.org/LFF_spatial_ERC/#interactive-websites. Processed data</u> files (R objects) used to make the interactive apps (they only have `logcounts` ) can be found on <u>https://research.libd.org/globus/</u> under the heading `jhpce#LFF_ERC` . R objects with both the `counts` and `logcounts` can be downloaded through the `fetch_data()` function from _spatialLIBD_ v1.23.1 or newer<sup>26</sup> . 

# Code Availability 

All source code for this project is available at <u>https://github.com/LieberInstitute/LFF_spatial_ERC</u><sup>96</sup> under the MIT License and permanently archived on Zenodo<sup>96</sup> . The GitHub repository includes log files with specific software versions used for each analysis<sup>96</sup> . 

# Materials and Methods 

## **Tissue** 

<u>Post-mortem human tissue samples</u> 

Postmortem human brain tissue from control donors of European or African ancestry with allelic variation at the _APOE_ locus (E2/E2, E2/E3, E3/E4, and E4/E4) were obtained at the time of autopsy following informed consent from legal next-of-kin, through the Maryland Department of Health IRB protocol #12–24 and the County of Santa Clara Medical Examiner-Coroner Office in San Jose, CA, under the WCG protocol #20111080. Additional samples were consented through the National Institute of Mental Health Intramural Research Program under NIH protocol #90-M-0142, and were acquired by LIBD via material transfer agreement. Using a standardized strategy, all donors were subjected to clinical characterization and diagnosis. Macroscopic and microscopic neuropathological examinations were performed, and subjects with evidence of significant neuropathology were excluded. Additional details regarding tissue acquisition, processing, dissection, clinical characterization, diagnoses, neuropathological examination, RNA extraction and quality control (QC) measures 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

have been previously published<sup>97</sup> . Demographic information for all 31 donors initially dissected is listed in **Table S1** , **Fig S1** . Sex expression quality control later led us to drop 1 sample recorded as an _APOE_ E3/E4 AA male, which was actually an E3/E4 AA female whose age at time of death was 17 years, and thus the sample could not be included in other analyses downstream of clustering ( **Fig S25, Methods: Donor demographics check** ). African Ancestry donors in this study are of sub-Saharan African Ancestry. Each tissue block was dissected from frozen coronal slabs at the level of the amygdala or the hippocampus. Using a hand-held dental drill, tissue blocks of approximately 1 X 1.5 mm were dissected across the collateral sulcus. Tissue blocks were stored in sealed cryogenic bags at -80°C until cryosectioning. 

## <u>Tissue processing and anatomical validation</u> 

To anatomically validate the inclusion of ERC in tissue blocks, we performed multiplexed single-molecule fluorescence in situ hybridization (smFISH) on cryosections. Briefly, 10 μm thick sections were cut on a Leica Biosystems cryostat and mounted onto glass slides. Molecular signatures for distinct ERC cortical layers were probed to distinguish ERC from adjacent cortical regions. Specifically, we targeted three layer-selective markers — _RELN_ (layer 1), _FREM3_ (layer 3), and _TRABD2A_ (layer 5) as well as _MBP_ to delineate white matter. smFISH was performed using the RNAScope platform<sup>98</sup> , following the manufacturer’s instructions for the Fluorescent Multiplex Kit v2 and the 4-plex Ancillary Kit (catalog nos. 323100, 323120, Advanced Cell Diagnostics). Tissue sections were fixed in 10% neutral buffered formalin (catalog no. HT501128, Sigma-Aldrich) for 30 min at room temperature, followed by sequential dehydration in 50%, 70%, and twice in 100% ethanol. Sections were then pretreated with hydrogen peroxide for 10 min and incubated with Protease IV for 30 min at room temperature. RNAScope probes were applied as follows: _RELN_ (Cat No. 413051-C2), _FREM3_ (Cat No. 829021-C4), _TRABD2A_ (Cat No. 532881-C1), and _MBP_ (Cat No. 411051-C3), all from Advanced Cell Diagnostics. Probe hybridization was performed according to manufacturer protocols. After hybridization, tissue sections were stored overnight in a 4X saline-sodium citrate buffer (catalog no. 10128-690, VWR). Signal amplification was carried out (AMP 1-3), followed by labeling with Opal Dyes 570, 620, 690 and 520 (catalog nos. FP1488001KT, FP1495001KT, FP1497001KT, FP1487001KT, Akoya Biosciences; all at 1:500 dilution). Sections were counterstained with DAPI (4′,6-diamidino-2-phenylindole) for 20 seconds to visualize nuclei, and cover slipped using Fluoromount-G mounting medium (catalog no. 0100-01, Southern Biotechnology). Slides were stored and protected from light for at least 24 hours prior to imaging. Imaging was performed on a Nikon AXR confocal microscope with NIS-Elements software, using a Nikon APO Lambda D 20x/0.80 or APO LAmbda S 40X/1.25 objective for high-resolution analysis. For anatomical quality control, whole-slide imaging was performed in a single plane using a Nikon Plan APO Lambda D 2X/0.1 objective. 

## <u>pTau immunostaining</u> 

Additional 10 μm sections were cryosectioned to detect the presence of phosphorylated tau (pTau) accumulation in the ERC. RNAScope in situ hybridization combined with immunofluorescence (RNAScope-IF) staining was performed targeting pTau (n=1 tissue section per donor). Prior to fixation, 10% Neutral Buffered Formalin solution (NBF, Cat no. HT501128, Sigma-Aldrich) was chilled for 1 hour at 4℃. Slides were incubated in the prechilled 10% NBF for 15 min at 4℃. After fixation, tissue sections were processed according to the manufacturer’s protocol using the RNAScope Fluorescent Multiplex Kit V2 (Cat no. 323110, ACD). Samples underwent a graded ethanol dehydration series (50%, 70% and twice in 100% ethanol) at room temperature (RT). Following the dehydration step, a hydrophobic barrier was applied using a barrier pen (Cat. no. H-4000, Vector Laboratories) to ensure that all subsequent regents fully covered the tissue sections. The samples were then pretreated with hydrogen peroxide for 10 min at RT. Next, samples were incubated overnight at 4℃ with primary antibody mouse anti-p-Tau (Ser202/Thr205)-AT8 (Cat no. MN1020B, Invitrogen) diluted 1:20 in antibody diluent. After incubation, slides were washed and post-fixed in 10% NBF for 30 mins at RT, followed by protease treatment for 30 min at RT to optimize probe accessibility. Sections were then incubated with a mixture of two RNAScope probes: _MBP_ (Cat no. 411051, Advanced Cell Diagnostics, Hayward, California) and 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

_SNAP25_ (Cat no. 518851-C3, Advanced Cell Diagnostics) for 2 hours at 40℃ in a humidified chamber. Following hybridization, samples were washed five times with RNAScope wash buffer at RT. Signal amplification was performed using the RNAScope AMP 1-3 reagents, followed by fluorescence probe labeling with Opal Dye 520 (Cat. no. FP1487001K, Akoya Biosciences) and Opal dye 690 (Cat. no. FP1498001K, Akoya Biosciences). After probe labeling, samples were incubated with secondary antibody Donkey anti-mouse IgG-Alexa 555 (Cat no. A31570, Invitrogen) at a 1:500 dilution for 40 min at RT in the dark. 

Following secondary antibody incubation, samples were counterstained with DAPI and mounted using Flouromount-G (Cat no. 01001-01, Southern Biotech), then stored in the dark overnight to dry before imaging. Slides were imaged using a Nikon AXR confocal microscope system with NIS-Elements imaging software vAR6.10.01, utilizing a Nikon APO lambda D 20x/0.8 objective and/or a Nikon APO lambda S 40x/1.25 objective. All lambda stacks were acquired using identical imaging settings and laser power. For the 20x objective, tile images were captured to encompass cortical layers L1 through white matter (WM). After image acquisition, all 31 samples were accessed for the pTau signal. Samples were considered pTau-positive if three or more discrete pTau signals were identified per section by visual inspection by two independent experimenters blinded to sample ID. Of the total 31 samples, 9 were classified as pTau-positive, and 22 as pTau-negative according to this criterion **Table S1** . 

## <u>Visium H&E data generation</u> 

Tissue sections (10 μm thick) were prepared in a cryostat and mounted directly onto Visium Gene Expression Slides (10x Genomics). One section from each donor was placed within a single Visium capture area with experimenter blinded to sample ID, resulting in a total of 31 samples. Sample composition within an individual slide was organized across demographic variables ( _APOE_ genotype, sex, ancestry) to mitigate bias to the extent possible ( **Table S2** ). Sections were fixed in methanol and stained with Hematoxylin and Eosin (H&E) following the manufacturer’s protocol (User Guide CG000160 Rev C). H&E stained slides were imaged on a Leica CS2 equipped with a 20x objective and 2x doubler, prior to downstream molecular processing to facilitate subsequent tissue alignment. After imaging, tissue sections were processed using the Visium Spatial Gene Expression protocol (User Guide CG000239 Rev D). Briefly, tissue was permeabilized (optimized at 18 mins based on empirical testing with a representative sample), enabling release of mRNA for subsequent reverse transcription. Synthesized cDNA was then enzymatically removed from the slide and used to construct spatial transcriptomic libraries according to the manufacturer’s instructions. Libraries underwent quality control assessment and were sequenced on the Illumina Novaseq 6000 platform at the Johns Hopkins Single Cell Transcriptomics Core, following the manufacturer’s specifications, with a minimum sequencing depth of 60,000 reads per spot. 

## <u>Ancestry inference</u> 

Genotype calling was performed using several Illumina BeadChip DNA microarrays. Using _Plink_ v1.9<sup>99</sup> we excluded variants with a minor allele frequency (MAF) less than 0.5%, a missingness rate of 5% or more, and a Hardy-Weinberg equilibrium (HWE) p<1x10-5. Genotype phasing and imputation were performed using the NHLBI NIH TOPMed imputation service with the GRCh38 TOPMed reference panel<sup>100</sup> . We finally filtered the imputed genotype data to keep only variants having MAF > 0.01. 

We inferred local and global ancestry in our study samples using _FLARE_ (Fast Local Ancestry Estimation)<sup>101</sup> , which extends the Li and Stephens haplotype copying model within a hidden Markov framework<sup>102</sup> . Study sample genotypes were first phased and missing genotypes were imputed with _Beagle_<sup>_103_</sup> . We used three reference populations from the 1000 Genomes Project<sup>104</sup> : YRI (African), CHB (East Asian), and CEU (European) ( **Fig S1D)** . _FLARE_ was run separately for each chromosome using the phased study genotypes, 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

phased reference haplotypes, a GRCh38 genetic map, a minimum minor allele frequency threshold of 0.01 in the reference VCF ( `min-maf=0.01` ), and other default parameters. 

## <u>Donor demographics check</u> 

After clustering and annotation of the snRNA-seq and Visium data types, it was discovered that one of the included donors (Br1289) was incompatible with the study design ( **Fig S25** ). This identified expression of female sex-specific genes on donor Br1289 who is a male donor ( **Fig S25** ). Upon further verification, a typo in the case donor selection table was discovered: it is actually Br1285. As this donor (Br1285) had an age of 17 years at time of death which is outside the age range used for this study ( **Table S1** , **Fig S1** ), it was dropped from further downstream analyses. The data from Br1285 is still valid and could be used for other purposes outside the _APOE_ carrier analyses described in this manuscript. For example, Br1285’s data (labeled as Br1289 in tables, figures, and files) is still useful for SpD or snRNA-seq cell type identification. 

## **Visium** 

## <u>Visium raw data processing</u> 

Sample slide images were first processed using _VistoSeg_<sup>_105_</sup> . _VistoSeg_ was used to divide the Visium sample slides into individual capture areas using the `VistoSeg::splitSlide()` function. This function takes one large image from the entire slide and separates them into individual capture areas, each capture area on the slide, labeled as A1, B1, C1 and D1. These individual capture area images were used as one of the inputs for _SpaceRanger_<sup>_106_</sup> . 

Individual capture area images from _VistoSeg_ were spatially aligned to Visium Slide capture areas using the _Loupe Browser_ (version 7.0.1, 10x Genomics). This alignment enabled precise correspondence between histological features and individual capture spots on the slide. 

The Visium FASTQ and image data were pre-processed with the 10x _SpaceRanger_ pipeline v2.1.0<sup>106</sup> , using human reference genome GRCh38 and 2020-A annotation. Out of 154,752 total spots, 122,742 were in-tissue, with a median 3,989 spots a sample (min=2,396, max=4,880). Counts were detected for 32,006 genes. In-tissue spots have a median of 3,327 UMIs, and a median of 1,573 detected genes ( **Table S2** ). 

## <u>Visium data processing and quality control</u> 

Quality control metrics were calculated with _spatialLIBD_ v1.17.0<sup>26</sup> `add_qc_metrics()` . For quality control manual annotation was used to identify 143 spots on tissue pieces separate from the main tissue section, and small tails of tissue on the edges of the sections. In tandem, `localOutliers()` from _SpotSweeper_ v0.99.5<sup>107</sup> was applied to identify local outliers in three quality control metrics: low library size, low detected gene count, and high rate of mitochondrial gene expression. The 403 spots (0.3%) that were local outliers in one or more metrics were discarded. In total 544 spots were dropped during quality control, leaving 122,202 total in-tissue spots with a median of 3,964 per sample (min=2,367, max = 4,869). H&E images, total number of UMIs, and known marker genes were visualized with spotplots to verify the data quality ( **Fig S3A-C** ). 

## <u>Visium spatial clustering</u> 

## **Feature selection** 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

Spatially variable genes were identified for each sample with _nnSVG_ v1.8.0<sup>108</sup> . A set of 1,454 genes that passed `filter_genes()` in 5 or more samples, and had an average rank of < 1,500, was selected as the spatially variable genes (SVGs) for this dataset. 

A set of layer marker genes from spatial domains, associated with cortical layers was accessed with spatialLIBD `fetch_data(type = "spatialDLPFC_Visium_modeling_results"),` selecting the top 100 enrichment genes for each spatial domain<sup>28</sup> . 441 of these genes had already been detected as SVGs. The union of these two gene sets, n = 1,765 genes, was selected for dimension reduction and clustering. 

## **Dimension reduction** 

Principal component analysis was run using the union set of SVG and layer markers, with _scater_ v1.30.1<sup>109</sup> `.` Batch correction was performed with _harmony_ v 1.2.0<sup>24</sup> , using `RunHarmony(group.by.vars = sample_id)` on the PCs. Visual inspection of the _harmony-_ corrected PCs showed a reduction of batch effects by Visium slide or sample effects ( **Fig S4** , **Fig S5** ). 

## **Clustering** 

Visium spots were clustered into spatial domains (SpD) using _BayesSpace_ v1.11.0, a spatially aware clustering method<sup>25</sup> , using the function `spatialCluster(nrep = 20000)` on a range of _k_ (equivalent to _q_ for _BayesSpace_ notation _)_ values from 2 to 28 in increments of 1. The optimal value _k_ =9 was determined from the maximum negative log likelihood values predicted by `qTune()` from _BayesSpace_ ( **Figure 1B, Fig S6** ). The total number of spots for each Sp9D and their proportion across each donor was checked to ensure that all Sp9Ds were present in all samples ( **Fig S11** ). 

## <u>Visium spatial domain annotation & analysis</u> 

_MeanRatio_ marker genes were found for each SpD using `get_mean_ratio()` from _DeconvoBuddies_ v0.99.10<sup>40</sup> ( **Fig S8** , **Table S3** ). 

Gene expression modeling was run on the Sp9Ds using `registration_wrapper()` from _spatialLIBD_ v1.21.3, which pseudobulks the data by sample and SpD then runs anova, pairwise, and enrichment modeling<sup>26,27</sup> . 

To compare the ERC SpDs, the modeling results were compared to other Visium datasets from the human brain with cortical layer annotations<sup>28</sup> . Specifically from _k_ =9 _BayesSpace_<sup>_25_</sup> spatial clustering that most closely reflected the classic cortical layers (Sp9D in DLPFC, **Figure 1D** ). SpDs were also compared to Franjic et al. fine subcluster populations subset to ERC ( **Fig S9** )<sup>29</sup> . 

## <u>AD risk gene set</u> 

We visualized expression of 23 _ClinVar_ genes in the snRNA-seq and Visium data ( **Fig S10** )<sup>110</sup> . <u>https://platform.opentargets.org/disease/MONDO_0004975/associations</u> Alzheimer’s disease-associated gene list was downloaded on May 21, 2025. 

## <u>Visium nuclei segmentation</u> 

To quantify the number of nuclei per spot, first `spaceranger segment` from _SpaceRanger_ v4.0.1<sup>106</sup> was run on each Visium sample’s H&E image to produce nuclear segmentations in `.geojson` format. Reading in spot coordinates from `spaceranger count` and nuclear segmentations for each Visium sample, a custom _Python_ workflow we developed was used to quantify nuclear counts within each Visium spot<sup>96</sup> . In particular, spots and 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

nuclear segmentations were imported as `GeoDataFrame` s using _GeoPandas_ v1.0.1<sup>111</sup> , and a spatial join using `geopandas.sjoin(predicate = 'within')` was performed to ultimately calculate the number of nuclei fully within each Visium spot ( **Fig S7D** ). 

## **Single-nucleus RNA-seq** 

## <u>snRNA-seq data collection and sequencing</u> 

Using 100μm cryosections collected from each donor, we conducted single-nucleus RNA-sequencing (snRNA-seq) using 10x Genomics Chromium Single Cell Gene Expression v3.1 technology. Approximately 70-100 mg of tissue was collected from each donor, placed in a pre-chilled 2 mL microcentrifuge tube (Eppendorf Protein LoBind Tube, Cat #22431102), and stored at -80°C until the time of experiment. To isolate nuclei, cryosections from each donor were combined with chilled Nuclei EZ Lysis Buffer (MilliporeSigma #NUC101) into a glass dounce. Sections were homogenized using 10-20 strokes with both loose and tight-fit pre-chilled pestles. Homogenates were filtered through 70 μm mesh strainers and centrifuged at 500g for 5 minutes at 4°C using a benchtop centrifuge. Nuclei pellets were resuspended in fresh EZ lysis buffer, centrifuged again, and resuspended in wash/resuspension buffer (1x PBS, 1% BSA, 0.2U/μL RNase Inhibitor). Final nuclei were washed in wash/resuspension buffer and centrifuged a total of 3 times. All nuclei were labeled with propidium iodide (PI) at 1:500 in wash/resuspension buffer and subsequently filtered through a 35 μm cell strainer. We performed fluorescent activated nuclear sorting (FANS) using a MoFlo Legacy Cell Sorter at the Johns Hopkins School of Public Health Cell Sorting Core Facility. Gating criteria were selected for whole, singlet nuclei (by forward/side scatter) and G0/G1 nuclei (by PI fluorescence). We sorted 14,000 nuclei based on PI+ fluorescence to include both neuronal and non-neuronal nuclei from each donor. This resulted in a final _n_ =31 for snRNA-seq (1 PI+ sample for all 31 donors) with a total of 14,000 sorted nuclei per donor. We expected to retain approximately 2 out of 3 nuclei, resulting in a target of about 9,000 nuclei per donor. Samples were collected over multiple rounds, each containing 1-4 donors per round. All samples were sorted into reverse transcription reagents from the 10x Genomics Chromium Next GEM Single Cell 3’ v3.1 (dual-index) kit (without enzyme). Reverse transcription enzyme and water were added to bring the reaction to full volume. cDNA synthesis and subsequent library generation was performed according to the manufacturer’s instructions (CG000315, revision E, 10x Genomics). Samples were sequenced on an Illumina Novaseq 6000 at the Johns Hopkins University Single Cell and Transcriptomics Sequencing Core to a minimum depth of 50,000 reads per nucleus. 

## <u>snRNA-seq data processing and droplet quality control</u> 

Sequenced chromium data was processed with _CellRanger_ v7.2.0<sup>112</sup> , using human reference genome GRCh38 and the 2020-A annotation. Samples were sequenced to a median depth of 525,073,680 reads, with a median of 5,369 median unique molecular indices (UMIs) per nucleus, and a median of 2,452 median genes per nucleus. A total of 38,480,710 droplets (min: 581,462, max: 1,732,806) were sequenced. 

Empty droplets were identified with _DropletUtils_ v1.22.0 `emptyDrops(niters = 30000)` lower bound on UMI determined for each sample by the “knee point" calculated by _DropletUtils_ `barcodeRanks()` plus 100, value ranging from 206 to 984 UMI<sup>113</sup> . A manual knee of 200 was set for 6 samples based on the UMI rank curve ( **Table S5** ). A total of 160,743 non-empty droplets were identified, with a median 5,222 nuclei per sample (min=2,169, max=7,847, **Fig S15A** ). 

Doublets were identified with _scDblFinder_ v1.16.0 `scDblFinder()`<sup>`114`</sup> . A total of 10,820 doublets were detected and dropped (6.7% of non-empty droplets), leaving 149,923 single-nuclei droplets ( **Fig S15A** ). 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

To further quality control the remaining nuclei, we evaluated three quality metrics: high percent mitochondrial reads, low total counts per nuclei ( `sum_umi` ), and low number of detected genes. An adaptive 3 median absolute deviation (MAD) cutoff for each sample was applied with `isOutlier()` from _scuttle_ v1.12.0<sup>109</sup> , any nuclei that are outliers in one or more metrics were excluded ( **Fig S16** ). A total of 140,119 nuclei passed droplet quality control checks (93.4% of single-nuclei droplets), median 4,589 nuclei per donor; min=1,811, max = 6,946 ( **Fig S15** ). 

## <u>snRNA-seq preliminary clustering and annotation</u> 

Reduced dimensions were calculated with generalized linear models principal component analysis (GLM-PCA)<sup>115</sup> . The top 2,000 deviant genes were selected with `devianceFeatureSelection()` from _scry_ v1.14.0<sup>116</sup> . Principal components (PCs) were calculated with _scry_ `nullResiduals()` and _scater_ v1.30.1 `runPCA(ncomponents = 100)`<sup>`109`</sup> . 

Batch correction was performed with _harmony_ v 1.2.1<sup>24</sup> , using `RunHarmony(group.by.vars = sample_id)` on the GLM PCs. Visual inspection of the _harmony-_ corrected PCs showed a reduction of batch and donor effects ( **Fig S17** ). 

The nuclei were then clustered using _scran_ v1.30.2 `buildSNNGraph(k=10)` and _igraph_ v2.1.4 `clusterwalktrap()` yielding 44 preliminary clusters<sup>117,118</sup> . Cell type annotations were automatically identified with _ScType_ ’s `sctype_score()` utilizing the provided brain marker gene database<sup>119</sup> ( **Fig S18** ). 

Clusters were assessed for quality by evaluating if the median value was over the cell class-specific (neuron or non-neuron) cutoff defined by the median + 3 * MAD cutoffs for sum UMI, detected genes, and percent mitochondria expression, or median `scDblFinder.score` > 0.5. The resulting cluster quality metric cutoffs were: 

- Sum UMI: non-neuron > 1,340.94, neuron > 5,592.43 

- Detected genes: non-neuron > 1,217.95, neuron > 4,174.27 

- Percent mitochondria: non-neuron < 0.4, neuron < 0.53 

Out of 44 clusters, 29 passed all quality metric cutoffs, retaining 125,771 nuclei ( **Fig S19** ). 

## <u>snRNA-seq secondary optimal clustering and annotation</u> 

After dropping low quality clusters, normalized counts were recomputed with _scran_ v1.34.0 `quickCluster()` and `computeSumFactors()` , then _scuttle_ v1.34.0 `logNormCounts()`<sup>`117`</sup> for computing log-normalized expression values ( `logcounts` ). 

Reduced dimensions were recalculated using the GLM-PCA process described for the preliminary clusters<sup>115</sup> . Similarly, batch correction was repeated on the updated PCs using _harmony_<sup>_24_</sup> . 

An optimal clustering was determined by testing values of _k_ nearest neighbors from 10 to 30 in _scran_ `buildSNNGraph()` and then clustered with _igraph_ `clusterwalktrap()`<sup>`117,118`</sup> ( **Fig S20** ) . Clustering was evaluated by an elbow point in the number of clusters and the maximum mean silhouette score _bluster_ v1.16.0 `approxSilhouette()` on _harmony_ corrected PC s<sup>120</sup> . _k_ =13 was selected as the optimal optimal clustering with max mean silhouette score 0.049 resulting in 23 clusters ( **Fig S20** ). Clusters were annotated by _ScType_<sup>_119_</sup> , and clusters were again evaluated for quality as described for the preliminary clusters, dropping one Oligo cluster, retaining 125,683 nuclei ( **Fig S21** ). 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

<u>snRNA-seq non-neuronal subclustering and annotation</u> 

Nuclei identified as non-neuronal cell types (98,669 nuclei from Astro, Micro, Oligo, OPC, and Endo cell types) were subclustered to identify more fine grained subclusters. The nuclei from each cell type were subset, then clustered using scran `buildSNNGraph(k=10)` and `clusterwalktrap()` similarly to the preliminary clustering<sup>117,118</sup> . Again clusters failing the quality cutoffs were dropped, resulting in 94,990 non-neuronal and a total of 122,004 nuclei with a median of 3,949 nuclei per sample (min=1,517, max=6,288, **Fig S23** , **Fig S24** , **Fig S26** ). 

Marker gene expression expression confirmed the clusters’s broad cell type identities ( **Fig S27** )<sup>19</sup> . Gene expression modeling was run on subclusters using `registration_wrapper()` from _spatialLIBD_ v1.21.3<sup>26,27</sup> . Single-cell registration with _spatialLIBD_<sup>_26–28_</sup> to external datasets Franjic et al. fine subcluster populations subset to ERC, and PsyENCODE DLPFC cell types<sup>29,39</sup> supported both the broad cell type and fine subcluster annotations ( **Fig S30** ). _MeanRatio_ marker genes were found for cell subclusters using `get_mean_ratio()` from _DeconvoBuddies_ v0.99.10<sup>40</sup> ( **Fig S28** , **Table S6** ). 

## <u>Differential proportion analysis</u> 

Differential proportion analysis was performed for SpDs in Visium data, and fine subclusters in snRNA-seq data. 

The proportions of each cluster were compared using the differential proportion analysis tools from _crumblr_ v1.0.0<sup>37</sup> . Count frequencies were transformed to centered log ratio values (CLR) by _crumblr_ . Variance partition was completed with `fitExtractVarPartModel()` from _variancePartition_ v1.38.1<sup>121</sup> . 

For Visium differential SpD proportions were tested with `dream(~ APOE_carrier + Sex + Anc_Afr + Age + Visium_slide)`<sup>`122`</sup> implemente d in _variancePartition_<sup>_121_</sup> , fi tting `coef = "APOE_carrierE4+"` ( **Fig S14** , **Table S4** ). Covariate effects ( `Sex` , `Anc_Afr` , `Age` , `Visium_slide` ) were removed using `cleaningY()` from _jaffelab_ v0.99.34<sup>123</sup> ( **Fig S14** ). 

For snRNA-seq differential cell cluster proportions were tested with `dream(~ APOE_carrier + Sex + Anc_Afr + Age + exp_round` )<sup>121,122</sup> , fitting `coef = "APOE_carrierE4+"` ( **Fig S33** , **Table S8** ). From the previous model formula, covariate effects were removed using `cleaningY()` from _jaffelab_ v0.99.34<sup>123</sup> protecting `APOE_carrier` ( **Fig S33** ), `APOE_carrier` and `Sex` ( **Fig S34C-E** ), or `APOE_carrier` and `Age` ( **Fig S34H** ). 

## <u>Differential expression analysis</u> 

Differential expression (DE) on carrier status (E2+ vs. E4+) was run by “cluster” on pseudobulked data on Visium SpDs, and snRNA-seq broad cell types and fine resolution subclusters. Data was pseudobulked with _spatialLIBD_ v1.21.5 `registration_pseudobulk(filter_expr = FALSE)`<sup>`26`</sup> , which has a `min_ncells = 10` default filter that that removes pseudobulked samples with less than 10 spots for SpDs and cells for snRNA-seq. Clusters with less than two pseudobulked samples for either carrier status were excluded from DE analyses. 

By cluster, genes were normalized and filtered for low expression by _edgeR_ v4.6.2 `calcNormFactors()` and `filterByExpr.DGEList()` , respectively<sup>124,125</sup> . 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

The _APOE_ “carrier” model formula “ `~0 + APOE_syn + Sex + Age + Anc_Afr + pseudo_expr_chrM_ratio` ” was fit with `voomLmFit(block, adaptive.span = TRUE, sample.weights = TRUE)` from _edgeR_<sup>_125_</sup> , using `exp_round` as a blocking variable in snRNA-seq and `Visium_slide` in Visium data. Contrast matrices were created and fit with `makeContrast()` , `eBayes()` , and `topTable()` from _limma_ v3.64.1<sup>126</sup> ( **Figure 3** , **Fig S35** , **Figure 4** , **Fig S39** , **Fig S41** , **Figure 5C-D, Table S9** , **Table S11** , **Table S13** ). 

Ancestry-specific analysis were fit with model formula “ `~0 + carrier_Anc + Sex + Age + pseudo_expr_chrM_ratio` ”, where `carrier_Anc` is a variable combining _APOE_ carrier status and ancestry reported by legal next-of-kin and confirmed by death records ( **Fig S37** ). 

Sex-specific analysis excluded genes from the X and Y chromosome, also did not consider ancestry as we had a low number of donors for females. Here we fit model formula “ `~0 + carrier_Sex + Sex + Age + pseudo_expr_chrM_ratio` ”, where `carrier_Sex` is a variable combining _APOE_ carrier status and sex ( **Fig S38** ). 

## <u>Gene ontology overrepresentation analysis</u> 

Gene ontology overrepresentation analysis was run with `compareCluster()` _clusterProfiler_ v4.16.0<sup>127</sup> . Dot plots were created with `dotplot()` ( **Figure 3G** , **Fig S36A-B** , **Fig S40A-B** , **Fig S41** , **Figure 4D** , **Figure 5E** ). Parent GO terms were found with `calculateSimMatrix()` and `reduceSimMatrix()` _rrvgo_ v1.20.0<sup>128</sup> ( **Fig S36C-D** , **Fig S42** , **Table S10** , **Table S12** , **Table S14** ). 

## <u>Oligodendrocyte subcluster trajectory analysis</u> 

Oligo and OPC subcluster trajectory was predicted from PCs calculated on the snRNA-seq dataset, subset to just OPC and Oligo nuclei. Centroids were found with `aggregateAcrossCells()` from _scuttle_ v1.18.0<sup>109</sup> . Minimum spanning tree was calculated with `createClusterMST()` , coordinates supplied with `reportEdges()` , and pseudotime calculated with `mapCellsToEdges()` from _TSCAN_ v1.46.0<sup>129</sup> ( **Figure 5A, Fig S29E** ). 

## <u>DEG enrichment analysis with external datasets</u> 

DEG enrichment analyses were performed using `fisher.test(alt = "greater")` for the 2 by 2 tables comparing a reference and a target gene set ( **Fig S46** , **Fig S47** , **Table S15** ), similar to how 

`gene_set_enrichment()` and `gene_set_enrichment_plot()` _spatialLIBD_<sup>_26_</sup> are used for comparing enriched SpD marker gene sets against user-specified gene sets. However, this case was more complex as each comparison involved cluster-specific differential expression results. 

## **Integrative analyses** 

## <u>Spot deconvolution</u> 

The spot deconvolution method _RCTD_<sup>_41_</sup> was used to integrate the Visium and snRNA-seq by identifying the proportions of cells in each Visium spot. For each sample we ran _RCTD_ as implemented in _spacexr_ v1.0.0 with `createRctd(UMI_min = 2)` and `runRctd(rctd_mode = "multi", max_multi_types = 5)` in order to match the median number of nuclei intersecting with a spot ( **Methods: Visium nuclei segmentation** ), 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

with either the broad or the fine resolution snRNA-seq data as the input. The broad resolution results confirmed the spatial registration results ( **Figure 2** , **Table S7** ). The fine resolution results were unreliable as only one subcluster per non-neuronal cell type was commonly detected, despite _RCTD_ currently being frequently benchmarked as the most accurate spot deconvolution method<sup>130,131</sup> ( **Figure 2B** ). This is likely due to the difficulty in detecting differences between highly similar subclusters ( **Fig S29** ). 

## <u>Multicellular factor analysis</u> 

Multicellular factor analysis (MOFA) was performed with _MOFAcellulaR_ v0.0.0.9<sup>65</sup> , as described in the vignette <u>https://saezlab.github.io/MOFAcellulaR/articles/get-started.html#fitting-a-mofa-model. The pseudobulked</u> Visium and snRNA-seq data was combined into a “mofa” object with `create_init_exp()` . A MOFA model was fit with `prepare_mofa()` and `run_mofa()` using default options except for `spikeslab_weights = FALSE` and `num_factors = 7` . Association with sample covariates was computed with 

`get_associations()` . The MOFA heatmap plot was created with `plot_MOFA_hmap()` ( **Figure 6A, Table S17** ). To assess significance of factor-demographic variable associations, `get_associations()` uses a linear model for continuous demographic variables and performs ANOVA for categorical variables. The associated p-value is Benjamini-Hochberg-corrected (FDR), with each factor constituting a test. 

## <u>Cell-cell communication</u> 

To quantify ligand-receptor (LR) interactions by sample and cell type pair, _LIANA+_ v1.5.1<sup>59</sup> was first run using the snRNA-seq data as input. Specifically, `mt.rank_aggregate.by_sample()` was used with default arguments except `use_raw=True` , grouping by fine subcluster. To identify dataset-wide interactions of interest, ligand-receptor pairs for a given source and target subcluster were retained when their `magnitude_rank` was commonly observed, defined as significant ( `magnitude_rank` < 0.05) in at least 20 of 30 samples ( **Fig S43A-C, Table S16** ). We performed a similar analysis at the broad cell type level, although no DEGs overlapped commonly observed LR interactions at broad cell type resolution. 

To spatially validate ligand-receptor interactions, spatial connectivities were next computed in the Visium data for each sample using `ut.spatial_neighbors()` , with the exception of `set_diag=True` and using a sample-specific bandwidth precisely encompassing immediate-neighboring spots. Then, `mt.bivariate(global_name='morans', n_perms=1000, add_categories=True, use_raw=False)` was invoked for each sample. This produced a spatially aware score (bivariate score) at the spot level of the tendency of ligand and receptor to be locally co-expressed. The mean of this bivariate score was calculated for each LR interaction by SpD to assess domain-level co-expression ( **Fig S43D, Table S16** ). 

## **Software** 

Analyses were performed using R versions 4.3 to 4.5<sup>132</sup> with Bioconductor versions 3.18 to 3.21<sup>133</sup> . Heatmaps were created with _ComplexHeatmap_ v2.22.0-2.24.1<sup>134</sup> . Other visualizations were made using _ggplot2_ v3.5.1 and v3.5.2<sup>135</sup> . Interactive web applications were made using _spatialLIBD_ v1.21.5<sup>26</sup> and _iSEE_ v2.20.0<sup>54</sup> , and are both hosted on LIBD’s Posit Connect server with links listed at <u>https://research.libd.org/LFF_spatial_ERC/.</u> 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

# Figures 



<!-- Start of picture text -->
A APOEDiverse Riskgenotypes  on AD& Ancestry across snRNA-seq posulet eas<br>V<br>n=30 4<br>neurotypical ae ae ®<br>donors ‘APOE._carrier<br>Fes > eeUz oN tissue"  blocks a SRT fers DomainsSpatial<br>Entorhinala 1 | a) PILIAs |a| SN a<br>Cortex N ve ae<br>B ens aosats exe e9<br>ta] ? i<br>AA | one<br>Lee ap sti<br>be : —<br>weet ; Pew, Stoo<br>“| Bis Basset fai! oy pene<br>£ te a . —<br>presi Y|<br>E2+ E4+<br>C we DLPFC spatial domains<br>D au ene<br>s-soes<br>gr<br>: : i230<br>Boo. é por<br>bos a tesa A<br>“ g s-sooe<br>oo<br>“ nt sor<br>poe<br>bs ae TETETTET<br><!-- End of picture text -->

**Figure 1 Experimental design and annotation of entorhinal cortex (ERC) spatial domains (SpDs). A.** 

Schematic depicting cohort composition (n=30 donors) stratified across _APOE_ genotype, sex and ancestry as well as experimental design for generation of single nucleus RNA-seq (snRNA-seq) and spatially-resolved transcriptomics (SRT) data from postmortem human ERC tissue. Created in BioRender. Lab, M. (2025) <u>https://BioRender.com/6dkstuj</u> **B.** Representative SRT tissue sections showing _BayesSpace_ clusters at _k_ =9 from donors with different _APOE_ genotypes (E2+ versus E4+) and ancestries (African, AA and European, EA). **C.** Violin plot of _APOE_ log-normalized expression ( `logcounts` ) across SpDs. **D.** _spatialLIBD_ spatial registration heatmap<sup>26–28</sup> of ERC SpDs compared to reference SpDs in the DLPFC<sup>28</sup> . Summarizes pairwise correlation analysis between enrichment t-statistics from each dataset, high correlation (green) suggests similar patterns of gene expression. High confidence matches (cor > 0.5, merge ratio = 0.1) are marked with an “X” Related to **Figure 2** , **Fig S1-Fig S14** , **Fig S43** , **Table S1-Table S3** . 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 



<!-- Start of picture text -->
A B [a SH<br>5 —<br>20 is.<br>‘nn<br>y in<br>¥f a Ini.<br>4 ExcitLs 6<br>a 10 Tee SPORES “nae t<br>2c aeaan aeee.or Fo rosea oe tea ettncitlante—8.4<br>5 Ce Rae on ‘i ip Exot:<br>E ? ‘et ‘“ wel<br>fa]a ° 4 (im “ ernON aeeee= oe weeser.<br>w ' 73 ; % Moos<br>FA- +Sy‘ = ¥* *Bt4 > vecvase.PC@-——> |<br>par _ otge.1@-<br>.<br>ala 5 ee #5 :*. tanatae:<br>ae :<br>i om<br>a<br>_~ atros<br>Astro.<br>-20<br>orcae-<br>-20 -10 0 10 20 ores oreseg— |<br>TSNE Dimension 1<br>Cc Vi |Astro.1Astro.2<br>inhibinhib.inhib. Sst [roe Atos0,<br>Inhib.LampS_Lhx6.Ini.Inhib.PaxéPvab :: MacroMacro,Peedfasts<br>Chandelier<br>Inhib. : Micro’3<br>ExcitLsb c: MicroMicro.5-4<br>excit..6_cT Micros<br>Excit.L5_6.NP : ret<br>: onc<br>xc<br>betiavase ea Sts4 es<br>Vase.PC.<br>B2 vine OigesVase Endo aa<br>Oligo.5<br>Q sucene vasePC<br>3 Oligo.4 Excit.L2<br>3v Oligo.3 ExcitExcit 2 25.25.1<br>S Oligo.1oO Excit 5.1<br>5o OlePcs: ExcitExcit.L5_6_NP-5.2<br>aa Exo tgCT<br>=xcit.<br>OPC.2:<br>t 7<br>orc. inhibPvalb<br>Micros Ini Vip<br>Micro.a Inhib. Chandelier<br>we Inhib Sst<br>Micro.2 =<br>Micro 8s £8 5 g§$ 8 8 8 8 8g ge<br>Macro 8 § 8 8 &§ 86 8 8 6 eee<br>sesAstro.3 BB ee ; : ge8 28 fewa<br>Astro.2 B53 g z a<br>| ERC Spatial: Domains, For 2ae |<br><!-- End of picture text -->

**Figure 2 Identification and annotation of fine resolution ERC subclusters in the snRNA-seq data. A** . _t_ -distributed stochastic neighbor embedding (tSNE) plot of 122k nuclei across 38 fine resolution subclusters. **B.** Hierarchical clustering ( `method = "ward.D2"` ) of fine resolution subclusters. **C.** Violin plot of _APOE_ log-normalized expression ( `logcounts` ) across fine subclusters. **D.** _spatialLIBD_ spatial registration heatmap<sup>26–28</sup> showing the correlation between enrichment _t_ -statistics for the ERC SpDs and snRNA-seq subclusters. Inset shows SRT spotplot of SpDs for Br5517 ( **Figure 1B** ). High confidence matches (cor > 0.5, merge ratio = 0.1) are marked with an “X” low confidence matches are marked with “*”. Cluster colors in all panels match. Related to **Figure 1** , **Fig S15** - **Fig S29** , **Fig S43** , **Table S5** . 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 



<!-- Start of picture text -->
A 0GE- Visium B _ vasc~Spo9D08 C WM.ut~Sposp07<br>10eater iv 64 conn +}<br>to0. 6 leeee | . 6 ~eoe<br>S carer AA ee es ~<br>2 Sees B ot ae Bl fash LL |. rorcons<br>20 8 oa +<br>=SSSSae=: | “4 :<br>se gs Fs FX FS FS F S SF Re ~ ‘<br>PS fs A. os Of & ° , 0<br>er SF FS VF Se S 3 7 3 H 2 a 0 7<br>D cluster log(FC) log(FC)<br>a omen:8°<br>o . 2) vase~spo0008 Gene<br>a \23-Sp09001L1~Spo9D05 = e e<br>oa Lp~sposp02 : tearingarmenory! — @<br>Inhib~spog000 7 ‘perm.¢99 recognition e<br>: : * Ls-sposDes =? rnyetn assy e . aan<br>| —— EEC WW.ut-spo9007 a ee 7<br>i g 3 g paid : 3 : g 5 en 2 3 5 = 8 g wn-sp09006 “ensheathement of newrons e e e coe<br>Es FoR <o001: = tate onan ° Bu<br>mac clot homes ° Os<br>E Vasc~Sp09D08 WM.uf~Sp09D07 FF Wi-Spo9D06 central eras sytem nye ° °<br>a |__| e e<br>. | . | Hs onsen 7<br>de - ge |. d, 7 ce “sng eet e<br>Pool Bool a, re<br>& ‘a g co) i Og<br>a i a a -; 3; ¢ ¢@<br>a a a a (DE_class_chaster<br><!-- End of picture text -->

**Figure 3** **_APOE_ carrier status interacts with ancestry to impact gene expression in distinct SpDs. A.** Number of differentially expressed genes (DEGs, FDR<0.05) identified with differential gene expression (DGE) analysis, either up or downregulated in _APOE_ E4+ carriers relative to E2+ carriers for the full dataset (carrier) as well as for ancestry-specific analyses (carrier_AA, carrier_EA). **B-C.** Volcano plots for carrier DE analysis for Vasc~Sp9D8 ( **B** ) and WM.uf~Sp9D7 ( **C** ) genes with FDR<0.05 or absolute log2 fold change (logFC) > 1 are indicated with point color. **D.** logFC heatmap for up to top 5 DEGs in each SpD. **E.** Log-normalized gene expression boxplots with model adjustment covariates removed ( _cleanY_ )<sup>123</sup> for _KLK6,_ comparing E2+ and E4+ carriers in Vasc~Sp9D8 and WM.uf~Sp9D7. **F.** _cleanY_ expression boxplot of _PEX14_ in WM.uf~Sp9D7 comparing E2+ and E4+ carriers over ancestry groups. **E** and **F** show the FDR-adjusted p-value and logFC comparing E2+ and E4+. **G.** _clusterProfiler_<sup>_127_</sup> dot plot of top biological process (BP) gene ontology (GO) terms for the E4+ versus E2+ DEGs. Related to **Fig S35** , **Fig S37** , **Fig S38** , **Table S9** , **Table S10** . 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 



<!-- Start of picture text -->
A 20 -snross Bo Aso Oligo Excit inhib<br>s* der, EL) ae) a ate<br>“TAF EE ITS Cys “GS Caen ee)<br>Cc eer logiFC) : logiFC)eetog(Fo) 7 cottalootFC)<br>. ‘Macro porta git aoe exten<br>Wie ape Sentara<br>a . : | . Oligohel | iy moanraatof chomealwyattare<br>| | i zz vase IB aa .<br>mB = C- = oe . oy: i xcino atermenos ert "o<br>gagi’ bres cebsbege fh oeeaas en =<br>- . FOR<005: * a prtrctmipt| ge<br>FOR<ODt: “+ tmnpatindcmc<br>E a of sinus atorpt amanserenarsony OnQ °<br>Oligoeeig Vaseae Astro: _chaparcemecnmrnn colacor-<npardertonanproton re ee<br>- -<br>. erect<br>f5 e“legpg10.0; ss) | G,. |_===eanrieenaeese open<br>s : aan § =| ca 5, = f<br>: gr i bs ! sift i<br>Pookg |Biy s0 piai : rely:<br>dey Co gow James) 8°<br>mort ras ~ eee) Fae fess<br><!-- End of picture text -->

**Figure 4** **_APOE_ carrier status impacts cell type gene expression predominantly in oligodendrocytes. A.** Bar plot of number of FDR<0.05 DE genes, either up or downregulated in _APOE_ E4+ carriers relative to E2+ carriers for the full dataset analysis (carrier) and ancestry-specific analyses (carrier_AA, carrier_EA). **B.** Volcano plot for carrier DE analysis for astrocytes (Astro), oligodendrocytes (Oligo), excitatory (Excit), and inhibitory (Inhib) neurons. Genes with FDR<0.05 or absolute logFC > 1 are indicated with point color. **C.** logFC heatmap for up to top 5 DEGs per broad cell type across all broad cell types. **D.** _clusterProfiler_<sup>_127_</sup> dot plot of top biological process (BP) gene ontology (GO) terms for carrier model Visium DEGs. Gene ratio is the number of genes in each gene set annotated in a term (y-axis) over the total in the respective gene set. p.adjust is the FDR-adjusted p-value. **E-F.** _cleanY_ gene expression boxplots for _C1QL3_ in Oligo ( **E** ) and _RIPK2_ in Vasc and _JUP_ in Astro over carrier and ancestry ( **F** ). _E_ and _F_ show the FDR-adjusted p-value and logFC comparing the two _APOE_ carrier groups. Related to **Fig S37** , **Fig S38** , **Fig S39** , **Table S11** , **Table S12** . 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 



<!-- Start of picture text -->
A Oligo.3 B<br>ro GO Enrichment: BP<br>“ rmyetination<br>6 ae ensheathment<br>axon ensheathment Paadjust<br>arias Cg” of neurons<br>ove”, Ma wees) od «oe ‘substantia nigra development: 002<br>= fre Scope "8 g 2 Sts ove<br>3, Ben BEE DE_class “ dowlopment om<br>alto % tS + abs(logFC)>1 ‘oligodendrocyte ctferentiaton —<br>S= aae Lape“Beas: * both ‘modulation of°  chemicalome transmission Qu<br>e -* ogee regulation of trans-synaptic signaling O v2<br>2 - we “aAiea:—Ee * * FDR<0.05< regulationof metal in transport Oos<br>2) 2a ae’. ‘ogulationof monatomic ion transport<br>0 ihe<br>25°60 1 2 3 DE_ class. cluster<br>C Astro.3 log(FC) D 204 at<br>see loo:<br>»s oT. 10+ orcsJ \.<br>s Ate. . DE _class Oligo<br>oS eet j. eg ‘Se<br>> Pes bias 3-2. P *  abs(logFC)>1 ee Parcs<br>a [see are of - s = Bas...<br>ey < ae + FDR< 0.05 OP a a a<br>ay ce . si<br>7<br>° -10 TSNE Dimensioniy 1 10<br>2 a oO 1 2<br>E log(FC) F<br>Et oes Ft<br>om<br>[ore oligo_enrich_marker<br>bo oe8— t @|a fenceasca108 Oilgosotgo2 stoa iHi; \ 4‘Broa<br>° ° @ © | trisARHGEFS oigos CorrectOligo — ibn \ OligoReduced<br>° TS022D8__ Scaled Expression signal Oe) "signal<br>3$9908 8 ; ; § BintLAMAKcTD! 2 PALINmaturationiPPL ~» D\¢ Nonryetinting iH  oO. mr}. v “-tmaturation<br>>Oo$© > ©30a +4©Qee8©Q@ ©$a© |KcNS|aPMeakeno o41 Differentiatingifferentiatingstate j! i H ReactiveImmunestatemn Fas,STATI, reeSTAT<br>338 QQ | rascrrs normal H reduced<br>@ co) fe} ‘ZDHHC14 maturation int i fmaturation into<br>6 $8 8. © | McGavLuncoe09 myelinating Oligo! H Z /nyelinating Oligo<br>age St @<br>S858 tine Percent of Cells 5<br>° se) OPALIN V4 }<br>o 8 EMC10 O 50% a= Z<br>O 2 Q Q | coisa? OC 75%<br>“2 O4 4 << ©¢  | cress MyelinatingOligo.1+2 Oligo<br>28 & & &$ &<br>86 5 5 8 5<br><!-- End of picture text -->

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

**Figure 5 Fine subcluster differential expression shows interruption of Oligo maturation. A.** Volcano plots of Oligo.3, genes with FDR<0.05 or absolute logFC > 1 are color highlighted. **B.** _clusterProfiler_<sup>_127_</sup> dotplot of gene ontology (GO) term enrichment for Oligo.3 and Astro.3. C. Volcano plot of Astro.3 (similar to _A_ ) **.** tSNE plot of OPC and Oligo subclusters with trajectory analysis ( **Methods: Oligodendrocyte subcluster trajectory analysis** ). **B.** Centered and scaled log-normalized gene expression _scDotPlot_<sup>_136_</sup> of Oligo subcluster marker genes. **F.** Proposed model for oligodendrocyte subcluster classification and maturation trajectory in _APOE_ E2+ and E4+ carriers. OPC.5 is the transcriptionally closest OPC subcluster to Oligo.3, which may receive oligo maturation signals from Astro.3 in the _APOE_ E2+ carrier background. In E2+, Oligo.3 is in a differentiating state and can mature into myelinating oligodendrocytes (Oligo.1 and 2). In an _APOE_ E4+ carrier background, Oligo.3 may have reduced maturation signals and appears in an immune-reactive state leading to altered maturation into myelinating oligodendrocytes. Created in BioRender <u>https://BioRender.com/1gocr2n. Related to</u> **Fig S29** , **Fig S37** , **Fig S38** , **Fig S41** , **Fig S43** , **Fig S46** , **Fig S47** , **Table S13** , **Table S14** . 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 



<!-- Start of picture text -->
A BR [oesare| [any] [se] OC T<br>Astro.1Astro.3|Astro.5|Astro.2Astro.4 20 CSE TED| |—_ THELIETT ESTEE] 10<br>ExcitL2 2<br>Excit.L2_5.1 a<br>= ExcitL2 5.2 z# 2 Sex<br>= Ext Ls. 5 Bos<br>ExctLs 2 Bos = oF<br>Excit.L6_CTx 55 a<br>|Excit.L6b bul 3 ™M<br>Inhib_Spo@D09 5 & ,<br>= Inhib.Chandetier ces 00<br>Inhib.Lamps_ Lis & .<br>| = Inhib. sstPvalb 0.0 le<br>inhib.Vip fa]<br>L23_Sposd01L1_Spo9D0s “os “<br>|L5_Spo9D03- © r © +<br>Le_SposDo4 os ae pe<br>poet »<br>| | Lezepoape2Micro. fectorscoree 2 e+ es samples.ot th 7” oeAPOE Carrier& ¢+ Tau<br>= ve; «6 OU D E<br>heros10, 4“1 o ers cage<br>(Oligo.Otg0.1 re pratue° [CABLESSAT a: CABLES!rips<br>go. 3 os Sloane i Scans<br>Ogos ‘apoE carvier fl2 ADGAL> tors<br>oigo.t peor. ts Nest . AOGR<br>|Oligo.5- Be 1 ore . PTPRG:<br>OPC. ar 05 ‘GRIKi cg aie<br>|OPC.2 inceatry oO KCNQS = KCNQS<br>= orca | EN SLO24AS. a Scosaas<br>oPc.4Seed naemee eerSNTGI SNTG1ares<br>= Vasc_Spogdos gj”? Mim BB LoLRADs feature CRTAPLDLRADS — log(Fo)<br>Vexane "fl co rae<br>= Vase.WM_spoadosVLMC “2 | = oe,Genes 0 a. Gener7 9°,<br>WMutSposD07 _ oan fe cones<br>APOEzcart carer ee SYNPO ative,oan wlght MATSSyNPO tee wight.<br>ltaupathyAncestry au = AC000068.2 raise FACon90692:BUNS<br>Sex = conte, Mme . cone<br>Age RNASE! view HHATLNKXG2 vow<br>ALS BSS seuenor Bieeto<br>CERAD | | eed Uincoizes (owes<br>ireJ Garotixbtooon1.1NOPeIS. — BlineSpioo0emosctts2 OARD1Acton.Rapeio” bss]wn-Spoob08<br>|| DPYSLS:ENPPO = DPYSLSexe<br>| Tocato TSearo<br>é Put Pust<br>fi: FStbrary7 Wisefeo<br>= = Fou : Fou<br>|iy a Sri st18<br>= ee > 7 ak | TRIMS9 . |TRIMS9<br>PPiPPaaa satse<br>ag BREGER BERGER<br>eerebere) ses g gs ses g gs<br>& oea iyHy<br><!-- End of picture text -->

**Figure 6 Common gene expression signature across oligodendrocytes and white matter associated with** **_APOE_ carrier status and tau pathology. A.** Multi-Omics Factor Analysis (MOFA) _MOFAcelullaR_<sup>_65_</sup> heatmap. Input gene expression views (SRT SpDs and snRNA-seq subclusters) are shown in the top orange section rows, with colors representing the gene expression variance explained (R<sup>2</sup> ) in each input gene expression view by the donor-level MOFA factor scores (columns). The purple heatmap in the middle shows the p-values for the association between donor-level MOFA factor scores and donor-level covariates (rows). The bottom heatmap shows all 30 donors (rows) and their MOFA factor scores annotated with donor-level covariates. **B.** Boxplot of MOFA factor 3 donor-level scores over _APOE_ carrier status and presence of pTau pathology in ERC ( **Methods: pTau immunostaining** ), and sex. **C.** Boxplot of MOFA factor 3 donor-level scores over _APOE_ carrier status combined with presence of pTau pathology (t-, tau negative; t+, tau positive). **D.** Heatmap of MOFA factor 3 gene-level weights for top 5 signature genes for MOFA factor 3 across select snRNA-seq clusters or SRT SpDs (gene expression `view` ) where this MOFA factor explains a high percent of the gene expression variance. A negative factor gene-level weight indicates a negative association of the gene with the factor score. Annotation bars show views where the gene has a top gene-level weight for MOFA factor 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

3 ( `view` annotation), and whether factor 3 has a positive gene-level weight in this view ( `positive_weight` annotation). **E** . Heatmap of _APOE_ carrier differential expression logFC for the top MOFA factor 3 signature genes shown in **D** . Annotation bars are the same as **D** with stars denoting DEGs between E2+ and E4+ carriers. Related to **Table S17** . 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

# Supplementary Tables 

**Table S1 Donor demographics.** Demographics of donors included in the study, including pathology information. Related to **Figure 1** , **Fig S1** . 

**Table S2 SRT sample information** . Sample information for SRT dataset including data generation metrics. Related to **Figure 1** . 

**Table S3 SpD marker genes.** SRT SpD marker gene statistics from enrichment and _MeanRatio_ analysis. The statistics were computed with `get_mean_ratio()` from _DeconvoBuddies_ and `registration_wrapper()` from _spatialLIBD_ ; see package documentation for the definition of the variable names. Related to **Figure 1** . 

**Table S4 SRT SpD differential proportions.** Differential proportion statistics for SpDs from _crumblr_ analysis computed with `treeTest()` . Related to **Fig S14** . 

**Table S5 snRNA-seq sample information.** Sample information for snRNA-seq dataset including data generation metrics. Related to **Figure 2** . 

**Table S6 Cell type subcluster marker genes.** snRNA-seq cell type marker genes from _MeanRatio_ and enrichment analysis. The statistics were computed with `get_mean_ratio()` from _DeconvoBuddies_ and `registration_wrapper()` from _spatialLIBD_ ; see package documentation for the definition of the variable names. Related to **Figure 2** , **Fig S28** . 

**Table S7 Spot deconvolution results.** Spot deconvolution estimates from `runRctd()` by _RCTD_ at the broad cell type resolution. Related to **Fig S29** . 

**Table S8 snRNA-seq cell type differential proportions.** Differential proportion statistics for cell types from _crumblr_ analysis computed with `treeTest()` . Related to **Fig S33** , **Fig S34** . 

**Table S9 SRT differential expression results.** Differential expression statistics for SpDs for overall _APOE_ carrier (E2+ vs. E4+), ancestry, and sex specific _APOE_ carrier DGE analysis. The statistics were computed with `voomLmFit()` from _edgeR_ ; see its documentation for the definition of the variable names. Related to **Figure 3** . 

**Table S10 SRT GO overrepresentation analysis.** SRT SpD GO results for overall _APOE_ carrier (E2+ vs. E4+) DEGs, and ancestry and sex specific _APOE_ carrier DGE analysis. The statistics were computed with `compareCluster()` from _clusterProfiler_ ; see its documentation for the definition of the variable names. Related to **Figure 3** . 

**Table S11 snRNA-seq broad cell type differential expression results.** Differential expression statistics for broad cell types for overall _APOE_ carrier (E2+ vs. E4+), ancestry, and sex specific _APOE_ carrier DGE analysis. The statistics were computed with `voomLmFit()` from _edgeR_ ; see its documentation for the definition of the variable names. Related to **Figure 4** . 

**Table S12 snRNA-seq broad cell type GO overrepresentation analysis.** snRNA-seq broad cell type GO results for overall DEGs _APOE_ carrier (E2+ vs. E4+), and ancestry and sex specific _APOE_ carrier DGE 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

analysis. The statistics were computed with `compareCluster()` from _clusterProfiler_ ; see its documentation for the definition of the variable names. Related to **Figure 4** . 

**Table S13 snRNA-seq subcluster differential expression results.** Differential expression statistics for fine subclusters for overall _APOE_ carrier (E2+ vs. E4+), ancestry, and sex specific _APOE_ carrier DGE analysis. The statistics were computed with `voomLmFit()` from _edgeR_ ; see its documentation for the definition of the variable names. Related to **Figure 5** . 

**Table S14 snRNA-seq subcluster GO overrepresentation analysis.** snRNA-seq cell subcluster GO results for overall _APOE_ carrier (E2+ vs. E4+) DEGs, and ancestry and sex specific _APOE_ carrier DGE analysis. The statistics were computed with `compareCluster()` from _clusterProfiler_ ; see its documentation for the definition of the variable names. Related to **Figure 5** . 

**Table S15 External dataset DEG enrichment results.** Gene set enrichment analysis statistics of DE gene sets against Grubman and Blanchard differential expression datasets<sup>17,19</sup> . These statistics were computed with `fisher.test()` from base R. Related to **Fig S46** , **Fig S47** . 

**Table S16 Cell to cell communication results summary.** CCC summary data, including counts of commonly observed LR pairs by source and target, statistics for LR source-target interactions involving a DEG including mean bivariate score. See _Methods: Cell-cell communication_ for summary methods. Related to **Fig S43** . 

**Table S17 MOFA results.** MOFA statistics including gene expression variance explained (R<sup>2</sup> ) for SpD and subcluster views, covariate p-values, and donor factor scores. The statistics were computed with `run_mofa()` from _MOFA2_ ; see its documentation for the definition of the variable names. Related to **Figure 6** . 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

# References 

1. Alzheimer’s Association. 2025 Alzheimer’s Disease Facts and Figures. _Alzheimers Dementia_ **21** , (2025). 

2. Morgan, S. L. _et al._ Most pathways can be related to the pathogenesis of alzheimer’s disease. _Front. Aging Neurosci._ **14** , 846902 (2022). 

3. Belder, C. R. S., Schott, J. M. & Fox, N. C. Preparing for disease-modifying therapies in Alzheimer’s disease. _Lancet Neurol._ **22** , 782–783 (2023). 

4. Logue, M. W., Dasgupta, S. & Farrer, L. A. Genetics of alzheimer’s disease in the african american population. _J. Clin. Med._ **12** , (2023). 

5. Walters, S. _et al._ Associations of sex, race, and apolipoprotein E alleles with multiple domains of cognition among older adults. _JAMA Neurol._ **80** , 929–939 (2023). 

6. Neu, S. C. _et al._ Apolipoprotein E Genotype and Sex Risk Factors for Alzheimer Disease: A Meta-analysis. _JAMA Neurol._ **74** , 1178–1189 (2017). 

7. Raulin, A.-C. _et al._ ApoE in Alzheimer’s disease: pathophysiology and therapeutic strategies. _Mol. Neurodegener._ **17** , 72 (2022). 

8. Foley, K. E. & Wilcock, D. M. Three major effects of APOEε4 on Aβ immunotherapy induced ARIA. _Front. Aging Neurosci._ **16** , 1412006 (2024). 

9. Igarashi, K. M. Entorhinal cortex dysfunction in Alzheimer’s disease. _Trends Neurosci._ **46** , 124–136 (2023). 

10. Braak, H., Thal, D. R., Ghebremedhin, E. & Del Tredici, K. Stages of the pathologic process in Alzheimer disease: age categories from 1 to 100 years. _J. Neuropathol. Exp. Neurol._ **70** , 960–969 (2011). 

11. Insausti, R., Tuñón, T., Sobreviela, T., Insausti, A. M. & Gonzalo, L. M. The human entorhinal cortex: a cytoarchitectonic analysis. _J. Comp. Neurol._ **355** , 171–198 (1995). 

12. Amaral, D. G., Scharfman, H. E. & Lavenex, P. The dentate gyrus: fundamental neuroanatomical organization (dentate gyrus for dummies). _Prog. Brain Res._ **163** , 3–22 (2007). 

13. Strange, B. A., Witter, M. P., Lein, E. S. & Moser, E. I. Functional organization of the hippocampal longitudinal axis. _Nat. Rev. Neurosci._ **15** , 655–669 (2014). 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

14. Braak, H. & Braak, E. The human entorhinal cortex: normal morphology and lamina-specific pathology in various diseases. _Neurosci. Res._ **15** , 6–31 (1992). 

15. Nasrabady, S. E., Rizvi, B., Goldman, J. E. & Brickman, A. M. White matter changes in Alzheimer’s disease: a focus on myelin and oligodendrocytes. _Acta Neuropathol. Commun._ **6** , 22 (2018). 

16. De Strooper, B. & Karran, E. The cellular phase of alzheimer’s disease. _Cell_ **164** , 603–615 (2016). 

17. Blanchard, J. W. _et al._ APOE4 impairs myelination via cholesterol dysregulation in oligodendrocytes. _Nature_ **611** , 769–779 (2022). 

18. Mathys, H. _et al._ Single-cell transcriptomic analysis of Alzheimer’s disease. _Nature_ **570** , 332–337 (2019). 

19. Grubman, A. _et al._ A single-cell atlas of entorhinal cortex from individuals with Alzheimer’s disease reveals cell-type-specific gene expression regulation. _Nat. Neurosci._ **22** , 2087–2097 (2019). 

20. Kedia, S. & Simons, M. Oligodendrocytes in Alzheimer’s disease pathophysiology. _Nat. Neurosci._ **28** , 446–456 (2025). 

21. Gao, C., Jiang, J., Tan, Y. & Chen, S. Microglia in neurodegenerative diseases: mechanism and potential therapeutic targets. _Signal Transduct. Target. Ther._ **8** , 359 (2023). 

22. Corder, E. H. _et al._ Protective effect of apolipoprotein E type 2 allele for late onset Alzheimer disease. _Nat. Genet._ **7** , 180–184 (1994). 

23. Corder, E. H. _et al._ Gene dose of apolipoprotein E type 4 allele and the risk of Alzheimer’s disease in late onset families. _Science_ **261** , 921–923 (1993). 

24. Korsunsky, I. _et al._ Fast, sensitive and accurate integration of single-cell data with Harmony. _Nat. Methods_ **16** , 1289–1296 (2019). 

25. Zhao, E. _et al._ Spatial transcriptomics at subspot resolution with BayesSpace. _Nat. Biotechnol._ **39** , 1375–1384 (2021). 

26. Pardo, B. _et al._ spatialLIBD: an R/Bioconductor package to visualize spatially-resolved transcriptomics data. _BMC Genomics_ **23** , 434 (2022). 

27. Maynard, K. R. _et al._ Transcriptome-scale spatial gene expression in the human dorsolateral prefrontal cortex. _Nat. Neurosci._ **24** , 425–436 (2021). 

28. Huuki-Myers, L. A. _et al._ A data-driven single-cell and spatial transcriptomic map of the human prefrontal cortex. _Science_ **384** , eadh1938 (2024). 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

29. Franjic, D. _et al._ Transcriptomic taxonomy and neurogenic trajectories of adult human, macaque, and pig hippocampal and entorhinal cells. _Neuron_ **110** , 452-469.e14 (2022). 

30. Molyneaux, B. J., Arlotta, P., Menezes, J. R. L. & Macklis, J. D. Neuronal subtype specification in the cerebral cortex. _Nat. Rev. Neurosci._ **8** , 427–437 (2007). 

31. Zeng, H. _et al._ Large-scale cellular-resolution gene profiling in human neocortex reveals species-specific molecular signatures. _Cell_ **149** , 483–496 (2012). 

32. Gerlei, K. Z., Brown, C. M., Sürmeli, G. & Nolan, M. F. Deep entorhinal cortex: from circuit organization to spatial cognition and memory. _Trends Neurosci._ **44** , 876–887 (2021). 

33. Ramsden, H. L., Sürmeli, G., McDonagh, S. G. & Nolan, M. F. Laminar and dorsoventral molecular organization of the medial entorhinal cortex revealed by large-scale anatomical analysis of gene expression. _PLoS Comput. Biol._ **11** , e1004032 (2015). 

34. Blumenfeld, J., Yip, O., Kim, M. J. & Huang, Y. Cell type-specific roles of APOE4 in Alzheimer disease. _Nat. Rev. Neurosci._ **25** , 91–110 (2024). 

35. Kobro-Flatmoen, A. _et al._ Re-emphasizing early Alzheimer’s disease pathology starting in select entorhinal neurons, with a special focus on mitophagy. _Ageing Res. Rev._ **67** , 101307 (2021). 

36. Zeineh, M. M. _et al._ Direct visualization and mapping of the spatial course of fiber tracts at microscopic resolution in the human hippocampus. _Cereb. Cortex_ **27** , 1779–1794 (2017). 

37. Hoffman, G. E. & Roussos, P. Fast, flexible analysis of differences in cellular composition with crumblr. _BioRxiv_ (2025) doi:10.1101/2025.01.29.635498. 

38. Davila-Velderrain, J. _et al._ Single-cell anatomical analysis of human hippocampus and entorhinal cortex uncovers early-stage molecular pathology in Alzheimer’s disease. _BioRxiv_ (2021) doi:10.1101/2021.07.01.450715. 

39. (PEC), P. C. PyschENCODE Consortium (PEC) Capstone II Cross-study Harmonized Data. _Synapse_ (2023) doi:10.7303/syn51111084.1. 

40. Huuki-Myers, L. A. _et al._ Benchmark of cellular deconvolution methods using a multi-assay dataset from postmortem human prefrontal cortex. _Genome Biol._ **26** , 88 (2025). 

41. Cable, D. M. _et al._ Robust decomposition of cell type mixtures in spatial transcriptomics. _Nat. Biotechnol._ **40** , 517–526 (2022). 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

42. Collins-Praino, L. E. _et al._ Soluble amyloid beta levels are elevated in the white matter of Alzheimer’s patients, independent of cortical plaque severity. _Acta Neuropathol. Commun._ **2** , 83 (2014). 

43. Holden, M. R., Krzesinski, B. J., Weismiller, H. A., Shady, J. R. & Margittai, M. MAP2 caps tau fibrils and inhibits aggregation. _J. Biol. Chem._ **299** , 104891 (2023). 

44. Chong, F. P., Ng, K. Y., Koh, R. Y. & Chye, S. M. Tau proteins and tauopathies in alzheimer’s disease. _Cell. Mol. Neurobiol._ **38** , 965–980 (2018). 

45. Mella, C., Figueroa, C. D., Otth, C. & Ehrenfeld, P. Involvement of Kallikrein-Related Peptidases in Nervous System Disorders. _Front. Cell. Neurosci._ **14** , 166 (2020). 

46. Boumali, R. _et al._ Kallikrein-related peptidase’s significance in Alzheimer’s disease pathogenesis: A comprehensive survey. _Biochimie_ **226** , 77–90 (2024). 

47. Goldhardt, O. _et al._ Kallikrein-related peptidases 6 and 10 are elevated in cerebrospinal fluid of patients with Alzheimer’s disease and associated with CSF-TAU and FDG-PET. _Transl. Neurodegener._ **8** , 25 (2019). 

48. Semikasev, E., Ahlemeyer, B., Acker, T., Schänzer, A. & Baumgart-Vogt, E. Rise and fall of peroxisomes during Alzheimer´s disease: a pilot study in human brains. _Acta Neuropathol. Commun._ **11** , 80 (2023). 

49. Majumder, M. & Dutta, D. Oligodendrocyte Dysfunction in Tauopathy: A Less Explored Area in Tau-Mediated Neurodegeneration. _Cells_ **13** , (2024). 

50. Hu, X., Li, J., Fu, M., Zhao, X. & Wang, W. The JAK/STAT signaling pathway: from bench to clinic. _Signal Transduct. Target. Ther._ **6** , 402 (2021). 

51. Dallas, M. L. & Widera, D. TLR2 and TLR4-mediated inflammation in Alzheimer’s disease: self-defense or sabotage? _Neural Regen. Res._ **16** , 1552–1553 (2021). 

52. Healy, D. G. _et al._ Phenotype, genotype, and worldwide genetic penetrance of LRRK2-associated Parkinson’s disease: a case-control study. _Lancet Neurol._ **7** , 583–590 (2008). 

53. Xie, A., Gao, J., Xu, L. & Meng, D. Shared mechanisms of neurodegeneration in Alzheimer’s disease and Parkinson’s disease. _Biomed Res. Int._ **2014** , 648740 (2014). 

54. Rue-Albrecht, K., Marini, F., Soneson, C. & Lun, A. T. L. iSEE: Interactive SummarizedExperiment Explorer. [version 1; peer review: 3 approved]. _F1000Res._ **7** , 741 (2018). 

55. Filippini, A. _et al._ Leucine-Rich Repeat Kinase-2 Controls the Differentiation and Maturation of 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

Oligodendrocytes in Mice and Zebrafish. _Biomolecules_ **14** , (2024). 

56. Armingol, E., Officer, A., Harismendy, O. & Lewis, N. E. Deciphering cell-cell interactions and communication from gene expression. _Nat. Rev. Genet._ **22** , 71–88 (2021). 

57. Cesaro, G., Baruzzo, G., Tussardi, G. & Di Camillo, B. Differential cellular communication inference framework for large-scale single-cell RNA-sequencing data. _NAR Genom. Bioinform._ **7** , lqaf084 (2025). 

58. Browaeys, R. _et al._ MultiNicheNet: a flexible framework for differential cell-cell communication analysis from multi-sample multi-condition single-cell transcriptomics data. _BioRxiv_ (2023) doi:10.1101/2023.06.13.544751. 

59. Dimitrov, D. _et al._ LIANA+ provides an all-in-one framework for cell-cell communication inference. _Nat. Cell Biol._ **26** , 1613–1622 (2024). 

60. Badaut, J., Blochet, C., Obenaus, A. & Hirt, L. Physiological and pathological roles of caveolins in the central nervous system. _Trends Neurosci._ **47** , 651–664 (2024). 

61. Nakashima, M., Suga, N., Fukumoto, A., Yoshikawa, S. & Matsuda, S. Caveolae with serotonin and NMDA receptors as promising targets for the treatment of Alzheimer’s disease. _Int. J. Physiol. Pathophysiol. Pharmacol._ **16** , 96–110 (2024). 

62. Kato, D. Impact of sex differences in oligodendrocytes and their progenitor cells on the pathophysiology of neuropsychiatric disorders. _J. Nippon Med. Sch._ **92** , 226–233 (2025). 

63. Argelaguet, R. _et al._ Multi-Omics Factor Analysis-a framework for unsupervised integration of multi-omics data sets. _Mol. Syst. Biol._ **14** , e8124 (2018). 

64. Argelaguet, R. _et al._ MOFA+: a statistical framework for comprehensive integration of multi-modal single-cell data. _Genome Biol._ **21** , 111 (2020). 

65. Ramirez Flores, R. O., Lanzer, J. D., Dimitrov, D., Velten, B. & Saez-Rodriguez, J. Multicellular factor analysis of single-cell data for a tissue-centric understanding of disease. _eLife_ **12** , (2023). 

66. Ghose, U. _et al._ Genome-wide association neural networks identify genes linked to family history of Alzheimer’s disease. _Brief. Bioinformatics_ **26** , (2024). 

67. Liu, Y. _et al._ Early postnatal defects in neurogenesis in the 3xTg mouse model of Alzheimer’s disease. _Cell Death Dis._ **14** , 138 (2023). 

68. Bjornson, C. R. R. _et al._ Notch signaling is necessary to maintain quiescence in adult muscle stem cells. 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

_Stem Cells_ **30** , 232–242 (2012). 

69. Jalali, A. _et al._ HeyL promotes neuronal differentiation of neural progenitor cells. _J. Neurosci. Res._ **89** , 299–309 (2011). 

70. Kanekiyo, K. _et al._ Loss of branched O-mannosyl glycans in astrocytes accelerates remyelination. _J. Neurosci._ **33** , 10037–10047 (2013). 

71. Rebelo, A. L., Chevalier, M. T., Russo, L. & Pandit, A. Role and therapeutic implications of protein glycosylation in neuroinflammation. _Trends Mol. Med._ **28** , 270–289 (2022). 

72. Montagne, A. _et al._ APOE4 leads to blood-brain barrier dysfunction predicting cognitive decline. _Nature_ **581** , 71–76 (2020). 

73. Xiao, M.-F. _et al._ NPTX2 and cognitive dysfunction in Alzheimer’s Disease. _eLife_ **6** , (2017). 

74. Crowell, H. L. _et al._ muscat detects subpopulation-specific state transitions from multi-sample 

   - multi-condition single-cell transcriptomics data. _Nat. Commun._ **11** , 6077 (2020). 

75. Papuć, E. & Rejdak, K. The role of myelin damage in Alzheimer’s disease pathology. _Arch. Med. Sci._ **16** , 345–351 (2020). 

76. Behrendt, G. _et al._ Dynamic changes in myelin aberrations and oligodendrocyte generation in chronic amyloidosis in mice and men. _Glia_ **61** , 273–286 (2013). 

77. Rajani, R. M. _et al._ Selective suppression of oligodendrocyte-derived amyloid beta rescues neuronal dysfunction in Alzheimer’s disease. _PLoS Biol._ **22** , e3002727 (2024). 

78. Mok, K. K.-S. _et al._ Apolipoprotein E ε4 disrupts oligodendrocyte differentiation by interfering with astrocyte-derived lipid transport. _J. Neurochem._ **165** , 55–75 (2023). 

79. Camargo, N. _et al._ Oligodendroglial myelination requires astrocyte-derived lipids. _PLoS Biol._ **15** , e1002605 (2017). 

80. Reas, E. T. _et al._ APOE 𝜀 4-related blood-brain barrier breakdown is associated with microstructural 

   - abnormalities. _Alzheimers Dement_ **20** , 8615–8624 (2024). 

81. Pullin, J. M. & McCarthy, D. J. A comparison of marker gene selection methods for single-cell RNA sequencing data. _Genome Biol._ **25** , 56 (2024). 

82. You, Y. _et al._ Modeling group heteroscedasticity in single-cell RNA-seq pseudo-bulk data. _Genome Biol._ **24** , 107 (2023). 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

83. Baldoni, P. L., Chen, L., Li, M., Chen, Y. & Smyth, G. K. Dividing out quantification uncertainty enables assessment of differential transcript usage with diffSplice. _BioRxiv_ (2025) 

doi:10.1101/2025.04.07.647659. 

84. Gilis, J. _et al._ Differential detection workflows for multi-sample single-cell RNA-seq data. _BioRxiv_ (2023) doi:10.1101/2023.12.17.572043. 

85. Sekine, M. & Makino, T. Inference of causative genes for alzheimer’s disease due to dosage imbalance. _Mol. Biol. Evol._ **34** , 2396–2407 (2017). 

86. Miller, J. A., Woltjer, R. L., Goodenbour, J. M., Horvath, S. & Geschwind, D. H. Genes and pathways underlying regional and cell type changes in Alzheimer’s disease. _Genome Med._ **5** , 48 (2013). 

87. Meyer-Acosta, K. K. _et al._ APOE4 impacts cortical neurodevelopment and alters network formation in human brain organoids. _Stem Cell Reports_ **20** , 102537 (2025). 

88. Szwedo, A. A. _et al._ GBA and APOE Impact Cognitive Decline in Parkinson’s Disease: A 10-Year Population-Based Study. _Mov. Disord._ **37** , 1016–1027 (2022). 

89. Rosal, A. E., Martin, S. L. & Strafella, A. P. The role of Apolipoprotein E4 on cognitive impairment in Parkinson’s disease and Parkinsonisms. _Front. Neurosci._ **19** , 1515374 (2025). 

90. Taymans, J.-M. _et al._ Perspective on the current state of the LRRK2 field. _npj Parkinsons Disease_ **9** , 104 (2023). 

91. Langston, R. G. _et al._ Association of a common genetic variant with Parkinson’s disease is mediated by microglia. _Sci. Transl. Med._ **14** , eabp8869 (2022). 

92. Dehestani, M. _et al._ Single-cell transcriptomic changes in oligodendroglial lineage cells derived from Parkinson’s disease patient-iPSCs with LRRK2-G2019S mutation. _BioRxiv_ (2024) doi:10.1101/2024.07.01.601392. 

93. Volpato, V. _et al._ A deep cellular atlas of the human ventral substantia nigra in Parkinson’s identifies a genetic and molecular overlap with Type 2 Diabetes. _medRxiv_ (2025) doi:10.1101/2025.05.28.25328401. 

94. DeTure, M. A. & Dickson, D. W. The neuropathological diagnosis of Alzheimer’s disease. _Mol. Neurodegener._ **14** , 32 (2019). 

95. Bueichekú, E. _et al._ Spatiotemporal patterns of locus coeruleus integrity predict cortical tau and cognition. _Nat. Aging_ **4** , 625–637 (2024). 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

96. Huuki-Myers, L. A., Eagles, N. J., Divecha, H. R., Miller, R. A. & Collado-Torres, L. LieberInstitute/LFF_spatial_ERC: preprint-v1.0.0. _Zenodo_ (2025) doi:10.5281/zenodo.17108407. 

97. Lipska, B. K. _et al._ Critical factors in gene expression in postmortem human brain: Focus on studies in schizophrenia. _Biol. Psychiatry_ **60** , 650–658 (2006). 

98. Wang, F. _et al._ RNAscope: a novel in situ RNA analysis platform for formalin-fixed, paraffin-embedded tissues. _J. Mol. Diagn._ **14** , 22–29 (2012). 

99. Chang, C. C. _et al._ Second-generation PLINK: rising to the challenge of larger and richer datasets. _Gigascience_ **4** , s13742–015–0047–8 (2015). 

100. Taliun, D. _et al._ Sequencing of 53,831 diverse genomes from the NHLBI TOPMed Program. _Nature_ **590** , 290–299 (2021). 

101. Browning, S. R., Waples, R. K. & Browning, B. L. Fast, accurate local ancestry inference with FLARE. _Am. J. Hum. Genet._ **110** , 326–335 (2023). 

102. Li, N. & Stephens, M. Modeling linkage disequilibrium and identifying recombination hotspots using single-nucleotide polymorphism data. _Genetics_ **165** , 2213–2233 (2003). 

103. Browning, B. L. & Browning, S. R. Genotype Imputation with Millions of Reference Samples. _Am. J. Hum. Genet._ **98** , 116–126 (2016). 

104. 1000 Genomes Project Consortium _et al._ A global reference for human genetic variation. _Nature_ **526** , 68–74 (2015). 

105. Tippani, M. _et al._ VistoSeg: Processing utilities for high-resolution images for spatially resolved transcriptomics data. _Biol. Imaging_ **3** , e23 (2023). 

106. 10x Genomics. spaceranger count, 10x Genomics. 

https://support.10xgenomics.com/spatial-gene-expression/software/pipelines/latest/using/count. 

107. Totty, M., Hicks, S. C. & Guo, B. SpotSweeper: spatially aware quality control for spatial transcriptomics. _Nat. Methods_ **22** , 1520–1530 (2025). 

108. Weber, L. M., Saha, A., Datta, A., Hansen, K. D. & Hicks, S. C. nnSVG for the scalable identification of spatially variable genes using nearest-neighbor Gaussian processes. _Nat. Commun._ **14** , 4059 (2023). 

109. McCarthy, D. J., Campbell, K. R., Lun, A. T. L. & Wills, Q. F. Scater: pre-processing, quality control, normalization and visualization of single-cell RNA-seq data in R. _Bioinformatics_ **33** , 1179–1186 (2017). 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

110. Targets associated with Alzheimer disease | Open Targets Platform. 

   - https://platform.opentargets.org/disease/MONDO_0004975/associations. 

111. Van den Bossche, J. GeoPandas: Easy, fast and scalable geospatial analysis in Python. _Zenodo_ (2022) doi:10.5281/zenodo.7320002. 

112. 10x Genomics. cellranger count, 10x Genomics. 

   - https://support.10xgenomics.com/single-cell-gene-expression/software/pipelines/latest/using/count. 

113. Lun, A. T. L. _et al._ EmptyDrops: distinguishing cells from empty droplets in droplet-based single-cell RNA sequencing data. _Genome Biol._ **20** , 63 (2019). 

114. Germain, P.-L., Lun, A., Garcia Meixide, C., Macnair, W. & Robinson, M. D. Doublet identification in single-cell sequencing data using scDblFinder. _F1000Res._ **10** , 979 (2021). 

115. Townes, F. W., Hicks, S. C., Aryee, M. J. & Irizarry, R. A. Feature selection and dimension reduction for single-cell RNA-Seq based on a multinomial model. _Genome Biol._ **20** , 295 (2019). 

116. Street, K., Townes, F. W., Risso, D. & Hicks, S. scry: Small-Count Analysis Methods for High-Dimensional Data. _Bioconductor_ (2020) doi:10.18129/b9.bioc.scry. 

117. Lun, A. T. L., McCarthy, D. J. & Marioni, J. C. A step-by-step workflow for low-level analysis of single-cell RNA-seq data with Bioconductor. [version 2; peer review: 3 approved, 2 approved with reservations]. _F1000Res._ **5** , 2122 (2016). 

118. Csardi, G., & Nepusz, T. (2006). The Igraph Software Package for Complex Network Research. InterJournal, Complex Systems, 1695, 1-9.  - References - Scientific Research Publishing. https://scirp.org/reference/referencespapers.aspx?referenceid=2637714. 

119. Ianevski, A., Giri, A. K. & Aittokallio, T. Fully-automated and ultra-fast cell-type identification using specific marker combinations from single-cell transcriptomic data. _Nat. Commun._ **13** , 1246 (2022). 

120. Lun, A. bluster: Clustering Algorithms for Bioconductor. R package version 1.8.0. _Bioconductor_ (2022) doi:10.18129/b9.bioc.bluster. 

121. Hoffman, G. E. & Schadt, E. E. variancePartition: interpreting drivers of variation in complex gene expression studies. _BMC Bioinformatics_ **17** , 483 (2016). 

122. Hoffman, G. E. & Roussos, P. Dream: powerful differential expression analysis for repeated measures designs. _Bioinformatics_ **37** , 192–201 (2021). 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

123. Collado-Torres, L., Jaffe, A. E. & Burke, E. E. _jaffelab: Commonly used functions by the Jaffe lab_ . (GitHub, 2024). 

124. Robinson, M. D., McCarthy, D. J. & Smyth, G. K. edgeR: a Bioconductor package for differential expression analysis of digital gene expression data. _Bioinformatics_ **26** , 139–140 (2010). 

125. Chen, Y., Chen, L., Lun, A. T. L., Baldoni, P. L. & Smyth, G. K. edgeR v4: powerful differential analysis of sequencing data with expanded functionality and improved support for small counts and larger datasets. _Nucleic Acids Res._ **53** , (2025). 

126. Ritchie, M. E. _et al._ limma powers differential expression analyses for RNA-sequencing and microarray studies. _Nucleic Acids Res._ **43** , e47 (2015). 

127. Wu, T. _et al._ clusterProfiler 4.0: A universal enrichment tool for interpreting omics data. _Innovation (Camb)_ **2** , 100141 (2021). 

128. Sayols, S. rrvgo: a Bioconductor package for interpreting lists of Gene Ontology terms. _MicroPubl. Biol._ **2023** , (2023). 

129. Zhicheng Ji, H. J. TSCAN. _Bioconductor_ (2017) doi:10.18129/b9.bioc.tscan. 

130. Gaspard-Boulinc, L. C., Gortana, L., Walter, T., Barillot, E. & Cavalli, F. M. G. Cell-type deconvolution methods for spatial transcriptomics. _Nat. Rev. Genet._ (2025) doi:10.1038/s41576-025-00845-y. 

131. Thompson, J. R. _et al._ An integrated single-nucleus and spatial transcriptomics atlas reveals the molecular landscape of the human hippocampus. _Nat. Neurosci._ **28** , 1990–2004 (2025). 

132. Team, R. C. _R: A Language and Environment for Statistical Computing_ . (CRAN, 2025). 

133. Huber, W. _et al._ Orchestrating high-throughput genomic analysis with Bioconductor. _Nat. Methods_ **12** , 115–121 (2015). 

134. Gu, Z., Eils, R. & Schlesner, M. Complex heatmaps reveal patterns and correlations in multidimensional genomic data. _Bioinformatics_ **32** , 2847–2849 (2016). 

135. Wickham, H. _ggplot2: Elegant Graphics for Data Analysis (Use R!)_ . 276 (Springer, 2016). 

136. Benjamin I Laufer, B. A. F. scDotPlot. _Bioconductor_ (2024) doi:10.18129/b9.bioc.scdotplot. 

137. Guo, B., Huuki-Myers, L. A., Grant-Peters, M., Collado-Torres, L. & Hicks, S. C. escheR: unified multi-dimensional visualizations with Gestalt principles. _Bioinformatics Advances_ **3** , vbad179 (2023). 

138. Bright, A., Akay, L. A., Blanchard, J. & Tsai, L.-H. Emerging connections between myelin and Alzheimer’s 

bioRxiv preprint doi: https://doi.org/10.1101/2025.11.20.689483; this version posted November 20, 2025. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license. 

disease. _Nat. Cell Biol._ **27** , 1049–1051 (2025). 

139. He, L. _et al._ NEBULA is a fast negative binomial mixed model for differential or co-expression analysis of 

large-scale multi-subject single-cell data. _Commun. Biol._ **4** , 629 (2021). 


