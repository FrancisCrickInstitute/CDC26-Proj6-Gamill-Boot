<!-- source: 2023.02.18.23286037v1.full.pdf; backend: pymupdf4llm; pages: all -->
# 2023.02.18.23286037v1.full

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

**Single-cell transcriptomic atlas of Alzheimer’s disease middle temporal gyrus reveals region, cell type and sex specificity of gene expression with novel genetic risk for MERTK in female** 

Le Zhang<sup>1,2,</sup> *, Chuan Hua He<sup>1</sup> , Sarah Coffey<sup>1</sup> , Dominic Yin<sup>1,4</sup> , I-Uen Hsu<sup>2</sup> , Chang Su<sup>5</sup> , Yixuan Ye<sup>5</sup> , Chi Zhang<sup>5</sup> , Joshua Spurrier<sup>1,2,3</sup> , LaShae Nicholson<sup>1,2,3</sup> , Carla V. Rothlin<sup>6,7</sup> , Sourav Ghosh<sup>1,7</sup> , Pallavi P. Gopal<sup>3,8</sup> , David A. Hafler<sup>1,6</sup> , Hongyu Zhao<sup>5</sup> , Stephen M. Strittmatter<sup>1,2,3,</sup> * 

1Department of Neurology, Yale University School of Medicine, New Haven, CT, USA 

2Department of Neuroscience, Yale University School of Medicine, New Haven, CT, USA 

3Cellular Neuroscience, Neurodegeneration and Repair Program, Yale University School of Medicine, New Haven, CT, USA 

4Department of Molecular, Cellular, and Developmental Biology, Yale University, New Haven, CT, USA 

5Department of Biostatistics, Yale University School of Public Health, New Haven, CT, USA 

6Department of Immunobiology, Yale University School of Medicine, New Haven, CT, USA 

7Department of Pharmacology, Yale University School of Medicine, New Haven, CT, USA 

8Department of Pathology, Yale University School of Medicine, New Haven, CT, USA 

*Correspondence e-mail: <u>le.zhang@yale.edu, stephen.strittmatter@yale.edu</u> 

1 

**NOTE: This preprint reports new research that has not been certified by peer review and should not be used to guide clinical practice.** 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

# **Abstract** 

<mark>Alzheimer’s disease, the most common age-related neurodegenerative disease, is closely associated with both amyloid-ß plaque and neuroinflammation. Two thirds of Alzheimer’s disease patients are females and they have a higher disease risk. Moreover, women with Alzheimer’s disease have more extensive brain histological changes than men</mark> along with more severe cognitive symptoms and neurodegeneration. To identify how sex difference induces structural brain changes, we performed unbiased massively parallel single nucleus RNA sequencing on Alzheimer’s disease and control brains focusing on the middle temporal gyrus, a brain region strongly affected by the disease but not previously studied with these methods. We identified a subpopulation of selectively vulnerable layer 2/3 excitatory neurons that that were RORB-negative and CDH9-expressing. This vulnerability differs from that reported for other brain regions, but there was no detectable difference between male and female patterns in middle temporal gyrus samples. Diseaseassociated, but sex-independent, reactive astrocyte signatures were also present. In clear contrast, the microglia signatures of diseased brains differed between males and females. Combining single cell transcriptomic data with results from genome-wide association studies (GWAS), we identified _MERTK_ genetic variation as a risk factor for Alzheimer’s disease selectively in females. Taken together, our single cell dataset revealed a unique cellular-level view of sex-specific transcriptional changes in Alzheimer’s disease, illuminating GWAS identification of sex-specific Alzheimer’s risk genes. These data serve as a rich resource for interrogation of the molecular and cellular basis of Alzheimer’s disease. 

2 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

# **Introduction** 

Alzheimer’s disease (AD), the most common age-related neurodegenerative disease, is <mark>characterized by progressive cognitive decline and dementia. It remains a major unmet medical need with no disease-modifying therapy in clinical practice today</mark><sup>1,2</sup> <mark>. T</mark> wo thirds of AD patients are females, and women have a higher risk of developing AD<sup>3,4</sup> . Women with AD are reported to have more extensive brain histological changes, more severe cognitive symptoms, and more severe neurodegeneration than men with AD<sup>5-9</sup> . However, some studies suggest more rapid progression to death in men<sup>10</sup> , emphasizing our lack of knowledge regarding the differential effect of AD on female and male brains. Thus, research on sex differences in AD is essential to the development of effective interventions and sex-focused therapies. Although sex differences in the risk of AD, vulnerability to genetic load and severity of AD pathology burden have been established<sup>5,11,12</sup> , the underlying mechanisms and molecular pathways that are differentially mediated in female and male AD brains remain poorly understood. 

Previous studies have explored certain aspects of genetic variation on sex differences in AD. Apolipoprotein E ( _APOE_ ) has been shown to have a differential impact on age-at-onset between males and females<sup>13,14</sup> . Women who have an _APOE4_ allele are more likely to develop AD than are male carriers. This begs the question of whether other known or novel AD risk factors have sex-differential roles in this genetically complex disease. Recent studies suggest that sex differences in genetic risk go well beyond _APOE4_<sup>11,15-17</sup> . Using sex-based Alzheimer’s Disease Genetic Consortium (ADGC) genome-wide association study (GWAS) data and calculation of polygenic hazard scores and polygenic risk scores, it is predicted that effect sizes for _BIN1_ , _MS4A6A_ , _DNAJA2_ , and _FERMT2_ were higher in women, while _FAM193B_ , _C2orf47_ , and _TYW5_ variants appeared stronger in men<sup>17</sup> . Using Sex-Specific Family-Based Association Analysis of 

3 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

Whole-Genome Sequence Data, novel loci ( _GRID1_ , _RIOK3_ , _MCPH1_ , _ZBTB7C_ ) were identified showing sex-specific association with AD risk<sup>16</sup> . 

It is now clear that inflammation in the central nervous system is an age-dependent process that is associated with impaired memory, cognition, and other brain functions<sup>18-23</sup> , and is a crucial mediator of neurodegenerative diseases<sup>18,19,22</sup> . The important role of neuroinflammation in AD is supported by findings that genes for immune receptors, including _TREM2_ , _CR1_ and _CD33_ are associated with AD pathology<sup>24,25</sup> . Misfolded and aggregated proteins bind to pattern recognition receptors on microglia and astroglia, triggering an innate immune response characterized by the release of inflammatory mediators that contribute to disease progression and severity<sup>23,26</sup> . Although the importance of myeloid populations in the central nervous system in both health and disease has been increasingly recognized<sup>27-31</sup> , the contribution of brain myeloid cells, microglia in particular<sup>29,32</sup> , to AD-associated neuronal injury remains incomplete. Single cell genomic technologies enable unbiased characterization of cell types and states, transitions from normal to disease, and response to therapies<sup>33-35</sup> . Characterizing the neuroinflammatory networks will be crucial for guiding the development of therapeutic avenues targeting inflammation in AD. Recent research on microglia development identified a microglia-specific gene expression program in mice that was used to create a microglia developmental index. When compared to microglial expression profiles of healthy and AD brain human datasets, differences between males and females<sup>36</sup> were revealed, suggesting that male microglia are more developmentally mature than female microglia in adult brain. Thus, it is of interest to further explore sex-specific manners of microglia in neuroinflammation and AD. 

To define the impact of sex differences on AD risk and neuroinflammation, as well as obtain an accurate and unbiased assessment of sex-specific and cell-type-specific changes 

4 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

associated with AD, we transcriptionally profiled AD brains and age- and sex-matched controls at the single cell level, focusing on the middle temporal gyrus, a brain region strongly affected by AD. We thoroughly characterized our single cell dataset of AD middle temporal gyrus, revealed reactive astrocyte signatures, and identified a subpopulation of excitatory neurons that are selectively vulnerable in Alzheimer’s disease in this brain region. Moreover, this single cell brain atlas of AD brain middle temporal gyrus revealed sex-specific changes in microglia and ADassociated female-specific gene sets. Combining single cell and GWAS data, we analyzed these gene sets and identified _MERTK_ as a novel genetic risk factor specific to AD female brains. Taken together, our novel single cell dataset of middle temporal gyrus revealed a unique cellular-level view of sex-specific transcriptional changes in AD, providing a novel tool for analyzing single cell hints using GWAS to identify sex-specific AD risk genes. 

# **Results** 

# **Single nucleus transcriptomic profiling of human AD brain middle temporal gyrus.** 

To understand the cellular heterogeneity and disease-associated cellular changes in the human AD brain, we performed unbiased massively parallel single nucleus RNA sequencing with postmortem frozen human brain tissues of middle temporal gyrus, a brain cortical region strongly affected by AD. We isolated brain nuclei using sucrose gradient ultracentrifugation, generated single nucleus libraries with 10x Chromium platform (10x Genomics), and sequenced on NovaSeq6000 S4 sequencer (Illumina), from 18 age- and sex-matched individuals with and without AD (Fig. 1a). We integrated our single cell data of human brain middle temporal gyrus from 9 individuals with AD (Braak Stage V/VI) and 9 healthy controls (Braak Stage 0-I/II) by single cell analysis using Seurat<sup>37</sup> (Supplementary Table 1). After quality control filtering, we 

5 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

profiled and analyzed 104,082 high-quality single nucleus transcriptomes, with 2,153 median genes and 4,460 median UMIs per cell (Supplementary Table 1). We clustered all the cells jointly across the 18 donors that include 8 females and 10 males, and identified and annotated the major cell types of the human brain by interrogating the expression patterns of known gene markers, including neurons ( _GRIN1_ ), excitatory neurons (ExN, _SLC17A7_ ), inhibitory neurons (InN, _GAD1_ ), astrocytes (Astro, _AQP4_ ), microglia (MG, _CSF1R_ ), oligodendrocytes (Oligo, _MBP_ ), oligodendrocyte precursor cells (OPC, _PDGFRA_ ), and endothelial cells (Endo, _CLDN5_ ) (Fig. 1b, c, Supplementary Fig. 1). We next identified the top marker genes of each major brain cell type, including _ST18_ , _PLP1_ and MBP for oligodendrocytes, _SLC17A7_ , _LDB2_ and _CLSTN2_ for excitatory neurons, _GAD1_ , _GRIP1_ and _SYNPR_ for inhibitory neurons, _GFAP_ , _RYR3_ and _AQP4_ for astrocytes, _SPP1_ , _RUNX1_ and _DOCK8_ for microglia, and _PDGFRA_ , _VCAN_ and _XYLT1_ for oligodendrocyte precursor cells, which show unique and enriched expression in each cell type (Fig. 1d). 

We performed differential gene expression analysis for each brain cell type between AD and health controls and identified 3,015 significantly differentially expressed genes across all brain cell types that are either upregulated or downregulated in AD brains (Figure 1e, Supplementary Table 2, log2 fold change > 0.25, p value adjusted < 0.01). We validated our single nucleus transcriptomic dataset using the targeted gene expression method, RNAscope _in situ_ hybridization on an additional cohort of AD and control brain sections of middle temporal gyrus, focusing on several differentially expressed genes that were identified by single nucleus RNA sequencing, including _AQP4, TREM2, CHRM3_ and _HS3ST4_ (Supplementary Fig. 2a). We quantified the RNAscope signals at the single RNA molecule level between AD and controls using QuPath (Supplementary Fig. 2b-c), which confirmed differential regulation of these select genes in AD brains compared to controls. We further performed functional analysis for the differentially 

6 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

expressed genes in each major neuronal and glial cell type, such as excitatory neurons, inhibitory neurons, astrocytes and microglia, for the changes in canonical signaling pathways in AD brains compared to healthy controls using Ingenuity Pathway Analysis (IPA) (Fig. 1f, Supplementary Table 3). Interestingly, there were many shared signaling pathways that were affected by the disease across neuronal and glial cell types, including synaptogenesis signaling and synaptic long term depression pathways, which is consistent with the key feature of synapse loss and dysfunction in AD. Neuroinflammation signaling pathway also was altered in both neuronal and glial cell types, consistent with a major role of neuroinflammation in AD pathogenesis. A number of unique pathways were changed in a certain brain cell type in AD, for example, Fcg R-mediated phagocytosis was elevated in AD microglia, which may function as a protective role in the neurodegenerative disease<sup>38,39</sup> . 

# **Selective vulnerability of excitatory neuron subpopulations in AD middle temporal gyrus.** 

Next, we focused on the neuronal changes in AD brain middle temporal gyrus and unbiasedly re-clustered all neurons into neuronal subpopulations with seven subclusters of excitatory neurons (ExN1, ExN2, …, ExN7) and six subclusters of inhibitory neurons (InN1, InN2, …, InN6) (Figure 2a). We identified a reduction of neurons specifically in excitatory neurons in AD brains, while the cell subtype proportion was similar in inhibitory neuron subpopulations between AD and control brains, which suggests that most selectively vulnerable neurons in AD are excitatory neurons in the brain region of middle temporal gyrus (Fig. 2b, c). Within excitatory neurons, the most significant decline of cell composition and relative abundance in AD was in the subpopulations of ExN1 and ExN6, which showed a severe loss of neurons in AD brains compared to healthy controls in those two subpopulations (Fig. 2c). A similar pattern 

7 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

was observed for male and female samples (Supplementary Fig. 3). We further analyzed the neuronal subpopulations by assessing the top marker genes of each neuronal cluster from either excitatory neurons or inhibitory neurons as shown in the heatmap plot (Fig. 2d, Supplementary Table 4). 

Based on their transcriptional profiles, three major excitatory neuronal subpopulations of ExN1, ExN3 and ExN2 were unbiasedly clustered together in UMAP space and formed a lineage continuum pattern, suggesting a spectrum of cell lineage influencing susceptibility to AD across these major subclusters of excitatory neurons. We subsetted and re-clustered the excitatory neurons (Fig. 2e), performed cellular linage and pseudotime inference using Slingshot<sup>40</sup> on ExN1, ExN2 and ExN3, which presented a smooth curve as a trajectory for the simulation of the disease lineage from healthy control to AD, and then calculated the differential expression genes along this disease trajectory using TradeSeq<sup>41</sup> (Fig. 2f, Supplementary Table 5). Along the disease progression trajectory, a set of genes, such as _TSHZ2_ , _DCC_ and _TOX_ , were upregulated from control to AD, while other genes, such as diacylglycerol kinase _DGKB_ for neurite spine formation, were downregulated in the AD excitatory neurons, which may contribute to impaired neuronal function and cognitive decline (Fig. 2g). 

A recent study reported that RORB-expressing excitatory neuron subpopulations were selectively vulnerable in AD specifically in the entorhinal cortex, though this pattern was not detected in either superior frontal cortex or prefrontal cortex<sup>42,43</sup> . We further assessed our single cell atlas of middle temporal gyrus, and surprisingly, we identified that the most vulnerable excitatory neurons in AD, such as ExN1 and ExN6 (Fig. 2c), in this distinct brain region are RORB-negative and CDH9-expressing cells (Fig. 2h). Notably, RORB-expressing excitatory neuronal subpopulations of ExN2-ExN5 are abundant in the middle temporal gyrus of AD brains. 

8 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

This demonstrates that RORB-expressing excitatory neurons are affected differently in distinct brain regions during AD pathogenesis. We next performed marker gene alignment for the top marker genes of the most vulnerable excitatory neuron subpopulation ExN1 to an established human middle temporal gyrus brain cell atlas by the Allen Brain Institute, which was generated by Smart-seq2 full length cDNA single cell sequencing. In the middle temporal gyrus, the highly vulnerable RORB-negative and CDH9-expressing excitatory neurons in AD are mostly in the cortical layers 2 and 3 (Fig. 2i). 

# **Pan reactivation of astrocytes in AD brain middle temporal gyrus.** 

To investigate the role of astrocytes in AD brains, we subsetted and re-clustered astrocytes into 10 subpopulations of AS0, AS1, …, AS9 (Fig. 3a-b), which did not show a notable change in the cell type proportion of astrocytes between AD and healthy controls (Fig. 3c). Neuroinflammation may induce two different types of reactive astrocytes termed as A1 and A2, which were previously identified in mice, whereas A1 astrocytes are neuroinflammatory and A2 are proliferative and anti-inflammatory<sup>44</sup> . We investigated whether those reactive astrocytes are induced in AD using _C3_ as the A1 marker gene and _S100A10_ as the A2 marker gene. We found that both A1 and A2 astrocytes are highly induced in human AD brain middle temporal gyrus (Fig. 3d), across most of the astrocytes subclusters, with a dramatic increase in the subclusters of AS2, AS3 and AS4 (Fig. 3e). This indicates the presence of both harmful A1 astrocytes and the potentially protective A2 astrocytes in AD pathogenesis. Since reactive astrocytes may be induced by central nervous system disease, including neurogenerative diseases such as AD, we further explored the features of astrocytes in the AD brain middle temporal gyrus using 12 known pan reactive markers and transcripts<sup>44</sup> for their differential expression analysis (Fig. 3f). We identified 

9 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

a robust induction of reactive astrocytes in AD brain middle temporal gyrus with all 12 marker genes being significantly upregulated in AD compared to healthy controls. These findings show a pan reactivation of astrocytes induced by AD without obvious sex-specific variation (Supplementary Fig. 4). 

# **AD-associated and female-specific cellular subpopulations and gene sets in microglia.** 

Based on the cellular composition, we observed a specific increase of microglia population in AD brains compared to healthy controls, while there is no change in the percentage of neuronal and other glial cell populations (Fig. 4c). We subsetted and analyzed microglia in the middle temporal gyrus through re-clustering at a finer resolution into 10 subpopulations and identified AD-associated female-specific microglia subclusters of MG0, MG4 and MG7 (Fig. 4a-b, d-e). The marker gene sets of these subclusters provided sex-specific transcriptional features of ADassociated and female-specific microglia subpopulations (Supplementary Table 6). The top marker genes of MG4 showed AD- and female-specific upregulation, such as _CD163_ , _TPRG1_ and _MYO1E_ . Interestingly, although the complement genes of _C1QA_ and _C1QC_ showed higher expression in male microglia than in female healthy controls, their expression was increased to a substantially greater degree in only AD female microglia, revealing a female-specific change in AD pathogenesis (Fig. 4f). 

We also compared our microglia dataset from middle temporal gyrus with the microglia from the recently published and first human AD brain prefrontal cortex single cell dataset<sup>45</sup> . We reanalyzed the prefrontal cortex microglia data, and identified four subclusters of Mic0, Mic1, Mic2 and Mic3, of which Mic1 is AD- and female-specific cluster as reported previously<sup>45</sup> (Fig. 4g). To define the correlation of sex-specific microglial features between these two cortical brain 

10 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

regions, we used gene set enrichment analysis (GSEA) to compare AD-associated and femalespecific marker gene sets in both middle temporal gyrus and prefrontal cortex microglia, as well as their subclusters. Strikingly, the AD-associated and female-specific middle temporal gyrus microglia subcluster marker gene set significantly overlapped with that from a prefrontal cortex microglia subcluster (Fig. 4h), which revealed common gene expression features of microglial subpopulation in these two brain regions, indicating that overrepresentation of AD-associated and female-specific microglia subpopulation is robust across multiple brain regions. We also compared both the observed microglia cell proportions in the reported single cell AD prefrontal cortex<sup>45</sup> data across different sample groups, and inferred microglia cell proportions through deconvoluting bulk RNA-seq data through CIBERSORTx<sup>46</sup> , and observed the same directional changes with statistically significant results (data not shown). 

# **Identification of novel female-specific AD risk gene** **_MERTK_ from GWAS data.** 

To extend our assessment of AD-associated and female-specific microglial gene sets, we leveraged GWAS data from the Alzheimer's Disease Genetics Consortium (ADGC) to identify candidate sex-biased and sex-specific AD risk genes in the female AD and microglial specific gene sets that were revealed by single nucleus transcriptomic analysis. We used ADGC data to conduct both overall and sex-specific GWAS analysis using BOLT-LMM. The ADGC dataset was generated from 25,772 participants (Ncase = 13,271), of which 10,468 were male (Ncase = 5,441) and 15304 were female (Ncase = 7,830). We included age and the first 10 genetic principal components as covariates. With the sex-specific GWAS summary statistics, we analyzed three AD-associated and female-specific gene sets (MG0, MG4 and MG7) from microglia using MAGMA<sup>47</sup> , which is a tool for generalized gene-set analysis of GWAS data. We calculated the 

11 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

associations of top marker genes in MG0/MG4/MG7 with AD among the males, females, and the overall population, and identified a set of known AD risk genes of _APOE, APOC1_ and _MS4A4A_ family in all populations that includes both male and female individuals, which confirms the ability of our pipeline with integrated transcriptomic and genomic tools for identifying AD risk genes in GWAS data (Fig. 5a-b, Supplementary Fig. 5a). Remarkably, we identified the AD risk gene _MERTK_ specifically in the female AD population, but not in the entire population nor in the male population after adjusting for multiple comparisons across these marker gene sets (Fig. 5a-b). 

We generated LocusZoom plots for _MERTK_ as a novel AD risk gene in both female and male GWAS data for direct visual comparison, which revealed several SNPs with r<sup>2</sup> > 0.8 in the locus of _MERTK_ in only the female population and not the males, including rs4264571(Supplementary Fig. 3b). To define the potentially involved human tissues, we then conducted tissue-specific gene-level association between _MERTK_ and AD using UTMOST<sup>48</sup> v8, which showed that the associations were significant in females not in males in most of the tissues including brain sub-tissues specifically (Supplementary Fig. 3c). 

We next conducted an expression quantitative trait loci (eQTL) analysis to further explore the role of _MERTK_ in terms of AD risk. We extracted _MERTK_ significant eQTLs across all tissues from the GTEx v8 database and tested the correlation between these eQTLs’ effects (logOR from AD GWAS) on AD and their effects (normalized effect size, NES from GTEx) on _MERTK_ ’s expression in either females or males (Fig. 5c-d). We found that in most tissues, these two sets of effect sizes are positively correlated, which suggests from the genetic perspective, higher _MERTK_ expression corresponds to a higher risk of AD. Notably, in brain tissues, higher _MERTK_ expression corelates with higher AD risk specifically in females not males (Fig. 5e-f), which indicates that _MERTK_ may play a risk role in the development of AD pathogenesis specifically in females. 

12 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

# **Discussion** 

Combining single cell transcriptomics and GWAS data, we analyzed AD brains and sexspecific gene sets, which are unique in microglia, and identified a novel AD genetic risk gene _MERTK_ specifically in females. This provides a novel tool for analyzing single cell hints using GWAS data for revealing sex-specific transcriptional changes and identifying sex-specific risk genes in disease. Both TAM receptor tyrosine kinases Mertk ( _MERTK_ ) and Axl ( _AXL_ ) are regulators of microglial physiology<sup>49</sup> and have been linked to AD<sup>50</sup> , but their roles in the disease may need further investigation. It has been suggested that Axl has a protective role in regulating neuroinflammation and underlying AD, by the longitudinal study of elevated Axl in CSF<sup>51</sup> . Also, in a recent study, higher levels of ApoE and soluble TAM receptors Axl and Tyro3 were detectable even before the onset of cognitive impairment and could serve as reliable indicators of the subsequent development of AD<sup>52</sup> . Intriguingly, our study revealed an upregulation of _AXL_ at the transcriptional level in microglia specifically in AD male patients (Supplementary Fig. 6), in contrast to the elevated _MERTK_ level in AD females (Fig. 5, Supplementary Fig. 6), which indicates the distinct roles of _AXL_ and _MERTK_ in regulating neuroinflammation and AD, whereas _AXL_ may be protective and expressed more in males, and _MERTK_ might be harmful and more in females, resulting sex differences in AD. 

Neuroinflammation induced A1 type reactive astrocytes were found abundant in human neurodegenerative diseases, including AD<sup>44,53</sup> . Our data is consistent with previous observation of A1 astrocytes in AD and further showed the increase of A2 reactive astrocytes in the postmortem brains of patients with AD, which may be protective. This indicates the disease progression is complicated with the involvement of both types of reactive astrocytes for neurotoxic A1 and 

13 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

protective A2 astrocytes. Potential blockade of A1 astrocyte conversion was shown to be neuroprotective in models of Parkinson’s disease<sup>54</sup> . It may be helpful to target the reactive astrocytes and further explore the role and application of blocking A1 astrocytes and/or promoting A2 astrocytes in AD. 

Selective neuronal vulnerability is a fundamental feature of AD and has been characterized in different brain regions of postmortem AD brains, such as entorhinal cortex, prefrontal cortex and superior frontal gyrus, with diverse findings of the most vulnerable neurons<sup>42,43</sup> . Here we provide the molecular signature of another brain region of middle temporal gyrus that is strongly affected by AD, as well as the selectively vulnerable neurons in this brain region, which are RORBnegative and CDH9-expressing excitatory neurons, different from other brain regions. Our findings demonstrate the brain region specificity of AD pathogenesis and emphasize the importance of potential treatment in targeting certain neuronal populations with a cautious consideration of specific brain regions and disease progression stages. 

# **Methods** 

**Human brain tissue samples.** The autopsy brain specimens were collected and dissected at Alzheimer’s Disease Research Center (ADRC) at Yale University in New Haven, CT. The samples are fresh frozen brain tissues with post-mortem intervals of less than 24 hours in most of the cases (average 12 hours). Exclusion criteria for tissue specimens included prolonged agonal state, and other confounding medical conditions. Each sample includes a de-identified full autopsy report of neuropathology evaluation and neuro/AD diagnosis based on recommendations of the National Institute on Aging-Alzheimer Association (NIA-AA)<sup>55</sup> , including stains with antibodies to a- 

14 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

synuclein, Aβ and Tau as well as CERAD and Braak staging. A detailed description of the age and 

sex of the donors, histopathology and clinical diagnosis is listed in Supplementary Table 1. 

**Brain nuclei isolation.** Nuclei were isolated from post-mortem fresh frozen human brain tissues of middle temporal gyrus. Frozen tissue (50 to 100 mg) was homogenized in 15 ml of ice-cold nuclei homogenization buffer [2 M sucrose, 10 mM Hepes (pH 7.9), 25 mM KCl, 1 mM EDTA (pH 8.0), 10% glycerol, and ribonuclease (RNase) inhibitors freshly added (80 U/ml)] with Dounce tissue grinder (10 strokes with loose pestle and 10 strokes with tight pestle). The homogenate was transferred into an ultracentrifuge tube on top of 10 ml of fresh nuclei homogenization buffer and centrifuged at 25,000 rpm for 60 min at 4°C on ultracentrifuge. The supernatant was removed, and the pellet was resuspended in 1 ml of nuclei resuspension buffer [15 mM Hepes (pH 7.4), 15 mM NaCl, 60 mM KCl, 2 mM MgCl2, 3 mM CaCl2, and RNase inhibitors freshly added (80 U/ml)] and counted on a hemocytometer. The nuclei were centrifuged at 800g for 10 min at 4°C and resuspended at a concentration of 700 to 1200 nuclei/ul for 10x Genomics Chromium loading. 

**10x single nucleus library construction and sequencing.** The single nucleus libraries were prepared by the Chromium Single Cell 3′ Reagent Kit v3 chemistry according to the manufacturer’s instructions (10x Genomics) and sequenced using Illumina NovaSeq6000 S4 sequencer, with minimum 300M reads per sample. 

**Data processing.** For single nucleus RNA sequencing of brain middle temporal gyrus, a custom pre-mRNA human genome reference was generated GRCh38 that included pre-mRNA sequences, 

15 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

and sequencing data were aligned to this GRCh38–pre-mRNA reference to map both unspliced pre-mRNA and mature mRNA using CellRanger version 3.1.0. 

**Single cell data analysis** . We used Seurat<sup>37</sup> for single cell data QC, cell clustering, brain cell type annotation (Supplementary Figure 1a), and differential gene expression. Data from different individuals was integrated using _FindIntegrationAnchors_ and _IntegrateData_ functions. For visualization, the dimensionality of the dataset was reduced by the Uniform Manifold Approximation and Projection (UMAP) based on Principal Component Analysis (PCA). Gene signaling pathway analysis was performed using Ingenuity Pathway Analysis (IPA, QIAGEN). Disease lineage and pseudotime inference for single cell transcriptomics were performed using Slingshot<sup>40</sup> . Trajectory-based differential expression analysis for single cell dataset were performed using using TradeSeq<sup>41</sup> . 

**GWAS analysis.** MAGMA was used for both gene and gene-set analysis, where the gene analysis is based on a multiple regression model and has been shown to provide robust statistical performance. UTMOST was used for transcriptome-wide association analysis (TWAS), which provides both single-tissue results and cross-tissue results. There are three steps in UTMOST: 1) Gene expression imputation models were firstly trained using GTEx v8 data, where expression levels were normalized and adjusted for possible confounding factors as described in the eQTL analysis in GTEx v8 project; 2) next, the trained cross-tissue gene expression imputation weights were combined with the GWAS summary statistics to identify disease-associated genes in each single tissue; and finally, association test statistics from tissues were combined using the Generalized Berk–Jones test for each gene. Significant disease-associated genes across all tissues 

16 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

and in each single tissue were identified after Bonferroni multiple-testing correction. During our analyses, we mainly used the single-tissue results from UTMOST to prioritize the tissues for AD association. 

**RNA** **_in situ_ hybridization, imaging, and quantification.** To validate gene expression differences identified by snRNA-seq, RNA _in situ_ hybridization was performed using the RNAscope Multiplex Fluorescent v2 Assay (Advanced Cell Diagnostics, Inc., Newark, CA, USA). Human brain tissue from the middle temporal gyrus was flash-frozen at an average post-mortem interval of 12 hours and stored at -80°C. Prior to performing the assay, frozen tissue was embedded in OCT and sectioned at 10µm using a cryostat Leica CM3050S. RNA _in situ_ hybridization was performed according to the manufacturer’s protocol. Briefly, fresh frozen sections were fixed in 10% NBF for 1 hour at room temperature, then sequentially dehydrated in 50% EtOH, 70% EtOH, 100% EtOH, and 100% EtOH for 5 minutes each at room temperature. Tissue sections were pretreated with hydrogen peroxide and protease to block endogenous peroxidase activity and optimally permeabilize the sections. Target probes, such as _AQP4, TREM2, CHRM3_ and _HS3ST4_ , were hybridized to tissue sections, signals were amplified, and fluorescent dyes were applied. Positive control probes for human POLR2S, PPIB, UBC, and HPRT-1 and a negative control probe for _Bacillus subtilis_ DapB were used to ensure detection of target RNAs and a lack of non-specific probe binding. All tissue sections were counterstained with DAPI. TrueBlack lipofuscin autofluorescence quencher was used to remove autofluorescent signals. Images were captured using a Leica SP8 motorized staging confocal microscope with a 20x lens (Leica #506517), while confocal imaging settings were kept constant between healthy controls and AD. RNA expression was quantified using QuPath, by detecting the cells using DAPI channel, identifying and 

17 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

measuring probe channel signals, and calculating estimated spot count per cell for the entire cryosection. RNA expression in human brain sections from AD patients was compared to that in healthy control human brains in approximately 10,000 nuclei from each tissue section, and statistical significance was determined using Student’s t-test. 

# **Data availability.** 

All postmortem brain single nucleus RNA sequencing data is available through the National Center of Biotechnology Information’s Gene Expression Omnibus (GEO) at the accession number GSE188545, including raw sequencing data of fastq files and processed data of gene expression matrix. Additional data related to this paper may be requested from the authors. Code for Seurat, Slingshot, TradeSeq, MAGMA, and UTMOST is available at github.com. Additional code is available upon request. 

# **Author contributions** 

L.Z. and S.M.S. conceptualized the study. L.Z. C.H.H., S.C., I.H. and D.Y. performed experiments including nuclei isolation, 10x snRNA-seq, single cell data analysis, pathway analysis, RNAscope and imaging. J.S. and L.N. prepared tissues blocs for molecular studies. P.G. was responsible for pathological diagnosis and curation. C.S., Y.Y., and H.Z. performed bioinformatic and GWAS analyses. C.R. and S.G. contributed to assessment of TAM family proteins.  L.Z. and S.M.S. wrote the manuscript with input from all authors. 

# **Acknowledgements** 

18 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

This work was supported by research funding from NIH NIA R56AG074015 (L.Z., H.Z., C.R., S.G. and S.M.S.), NIA P30AG066508 (L.Z. and S.M.S.), NIA R01AG034924 (S.M.S.), NIA R01AG066165 (S.M.S.), NIA RF1AG070926 (S.M.S.), NIDA DP2DA056169 (L.Z.) and Women’s Health Research Center at Yale (L.Z. and S.M.S.). L.Z. and D.A.H also receive research support from joint efforts of the Michael J. Fox Foundation for Parkinson’s Research (MJFF) and the Aligning Science Across Parkinson’s (ASAP) initiative (ASAP-000529). We thank Philip Coish for reading manuscript and Yale Center for Genome Analysis for 10x Genomics library preparation and Illumina sequencing. 

# **Competing interests** 

The authors declare no competing interests. 

# **Ethics statement** 

All tissue was obtained from pre-existing autopsy tissue without personal identifying information and deemed exempt from human subjects regulation. 

# **References** 

- 1 Long, J. M. & Holtzman, D. M. Alzheimer Disease: An Update on Pathobiology and Treatment Strategies. _Cell_ **179** , 312-339 (2019). <u>https://doi.org:10.1016/j.cell.2019.09.001</u> 

- 2 van Dyck, C. H. _et al._ Lecanemab in Early Alzheimer's Disease. _N Engl J Med_ **388** , 9-21 (2023). https://doi.org:10.1056/NEJMoa2212948 

- 3 Mielke, M. M., Vemuri, P. & Rocca, W. A. Clinical epidemiology of Alzheimer's disease: assessing sex and gender differences. _Clin Epidemiol_ **6** , 37-48 (2014). <u>https://doi.org:10.2147/CLEP.S37929</u> 

- 4 Gao, S., Hendrie, H. C. & Hall, K. S. The relationships between age, sex, and the incidence of dementia and Alzheimer disease - A meta-analysis. _Arch Gen Psychiat_ **55** , 809-815 (1998). https://doi.org:DOI 10.1001/archpsyc.55.9.809 

19 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

- 5 Barnes, L. L. _et al._ Sex differences in the clinical manifestations of Alzheimer disease pathology. _Arch Gen Psychiat_ **62** , 685-691 (2005). <u>https://doi.org:DOI</u> 10.1001/archpsyc.62.6.685 

- 6 Sinforiani, E. _et al._ Impact of Gender Differences on the Outcome of Alzheimer's Disease. _Dement Geriatr Cogn_ **30** , 147-154 (2010). https://doi.org:10.1159/000318842 

- 7 Aguero-Torres, H., Fratiglioni, L., Guo, Z. C., Viitanen, M. & Winblad, B. Prognostic factors in very old demented adults: A seven-year follow-up from a population-based survey in Stockholm. _J Am Geriatr Soc_ **46** , 444-452 (1998). <u>https://doi.org:DOI 10.1111/j.1532-</u> 5415.1998.tb02464.x 

- 8 Tschanz, J. T. _et al._ Progression of Cognitive, Functional, and Neuropsychiatric Symptom Domains in a Population Cohort With Alzheimer Dementia: The Cache County Dementia Progression Study. _Am J Geriat Psychiat_ **19** , 532-542 (2011). <u>https://doi.org:10.1097/JGP.0b013e3181faec23</u> 

- 9 Ardekani, B. A., Convit, A. & Bachman, A. H. Analysis of the MIRIAD Data Shows Sex Differences in Hippocampal Atrophy Progression. _J Alzheimers Dis_ **50** , 847-857 (2016). <u>https://doi.org:10.3233/JAD-150780</u> 

- 10 Davis, E. J. _et al._ A second X chromosome contributes to resilience in a mouse model of Alzheimer's disease. _Sci Transl Med_ **12** , eaaz5677 (2020). <u>https://doi.org:10.1126/scitranslmed.aaz5677</u> 

- 11 Hohman, T. J. _et al._ Sex-Specific Association of Apolipoprotein E With Cerebrospinal Fluid Levels of Tau. _JAMA Neurol_ **75** , 989-998 (2018). <u>https://doi.org:10.1001/jamaneurol.2018.0821</u> 

- 12 Mazure, C. M. & Swendsen, J. Sex differences in Alzheimer's disease and other dementias. _Lancet Neurol_ **15** , 451-452 (2016). <u>https://doi.org:Doi</u> 10.1016/S1474-4422(16)00067-3 

- 13 Altmann, A., Tian, L., Henderson, V. W., Greicius, M. D. & Initi, A. s. D. N. Sex Modifies the APOE-Related Risk of Developing Alzheimer Disease. _Ann Neurol_ **75** , 563-573 (2014). <u>https://doi.org:10.1002/ana.24135</u> 

- 14 Farrer, L. A. _et al._ Effects of age, sex, and ethnicity on the association between apolipoprotein E genotype and Alzheimer disease. A meta-analysis. APOE and Alzheimer Disease Meta Analysis Consortium. _JAMA_ **278** , 1349-1356 (1997). 

- 15 Deming, Y. _et al._ Sex-specific genetic predictors of Alzheimer's disease biomarkers. _Acta Neuropathol_ **136** , 857-872 (2018). https://doi.org:10.1007/s00401-018-1881-4 

- 16 Prokopenko, D. _et al._ Identification of Novel Alzheimer's Disease Loci Using Sex-Specific Family-Based Association Analysis of Whole-Genome Sequence Data. _Sci Rep-Uk_ **10** , 5029 (2020). https://doi.org:ARTN 5029 

- 10.1038/s41598-020-61883-6 

- 17 Fan, C. C. _et al._ Sex-dependent autosomal effects on clinical progression of Alzheimer's disease. _Brain_ **143** , 2272-2280 (2020). https://doi.org:10.1093/brain/awaa164 

- 18 Bales, K. R., Du, Y., Holtzman, D., Cordell, B. & Paul, S. M. Neuroinflammation and Alzheimer's disease: critical roles for cytokine/Abeta-induced glial activation, NF-kappaB, and apolipoprotein E. _Neurobiol Aging_ **21** , 427-432; discussion 451-423 (2000). <u>https://doi.org:10.1016/s0197-4580(00)00143-3</u> 

- 19 Heneka, M. T. _et al._ Neuroinflammation in Alzheimer's disease. _Lancet Neurol_ **14** , 388-405 (2015). https://doi.org:Doi 10.1016/S1474-4422(15)70016-5 

20 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

- 20 Kumar, A. Editorial: Neuroinflammation and Cognition. _Front Aging Neurosci_ **10** , 413 (2018). https://doi.org:ARTN 413 

- 10.3389/fnagi.2018.00413 

- 21 Chandra, A. _et al._ Applications of amyloid, tau, and neuroinflammation PET imaging to Alzheimer's disease and mild cognitive impairment. _Hum Brain Mapp_ **40** , 5424-5442 (2019). https://doi.org:10.1002/hbm.24782 

- 22 Han, F. _et al._ Neuroinflammation and Myelin Status in Alzheimer's Disease, Parkinson's Disease, and Normal Aging Brains: A Small Sample Study. _Parkinsons Dis-Us_ **2019** , 7975407 (2019). <u>https://doi.org:Artn</u> 7975407 

- 10.1155/2019/7975407 

- 23 Wang, H. _et al._ Neuroinflammation in Alzheimer's Disease: Microglia, Molecular Participants and Therapeutic Choices. _Curr Alzheimer Res_ **16** , 659-674 (2019). <u>https://doi.org:10.2174/1567205016666190503151648</u> 

- 24 Chan, G. _et al._ CD33 modulates TREM2: convergence of Alzheimer loci. _Nat Neurosci_ **18** , 1556-1558 (2015). https://doi.org:10.1038/nn.4126 

- 25 Carmona, S. _et al._ The role of TREM2 in Alzheimer's disease and other neurodegenerative disorders. _Lancet Neurol_ **17** , 721-730 (2018). <u>https://doi.org:10.1016/S14744422(18)30232-1</u> 

- 26 Sweeney, P. _et al._ Protein misfolding in neurodegenerative diseases: implications and strategies. _Transl Neurodegener_ **6** , 6 (2017). <u>https://doi.org:ARTN</u> 6 

- 10.1186/s40035-017-0077-5 

- 27 Quintana, F. J. Myeloid cells in the central nervous system: So similar, yet so different. _Sci Immunol_ **4** (2019). https://doi.org:ARTN eaaw2841 

- 10.1126/sciimmunol.aaw2841 

- 28 Mrdjen, D. _et al._ High-Dimensional Single-Cell Mapping of Central Nervous System Immune Cells Reveals Distinct Myeloid Subsets in Health, Aging, and Disease. _Immunity_ **48** , 599 (2018). <u>https://doi.org:10.1016/j.immuni.2018.02.014</u> 

- 29 Herz, J., Filiano, A. J., Smith, A., Yogev, N. & Kipnis, J. Myeloid Cells in the Central Nervous System. _Immunity_ **46** , 943-956 (2017). <u>https://doi.org:10.1016/j.immuni.2017.06.007</u> 

- 30 Melero-Jerez, C., Ortega, M. C., Moline-Velazquez, V. & Clemente, D. Myeloid derived suppressor cells in inflammatory conditions of the central nervous system. _Bba-Mol Basis Dis_ **1862** , 368-380 (2016). <u>https://doi.org:10.1016/j.bbadis.2015.10.015</u> 

- 31 Sevenich, L. Brain-Resident Microglia and Blood-Borne Macrophages Orchestrate Central Nervous System Inflammation in Neurodegenerative Disorders and Brain Cancer. _Front Immunol_ **9** , 697 (2018). https://doi.org:ARTN 697 

- 10.3389/fimmu.2018.00697 

- 32 Hanisch, U. K. Microglia as a source and target of cytokines. _Glia_ **40** , 140-155 (2002). <u>https://doi.org:10.1002/glia.10161</u> 

- 33 Stuart, T. _et al._ Comprehensive integration of single cell data. _BioRxiv_ (2018). <u>https://doi.org:10.1101/460147</u> 

- 34 Macosko, E. Z. _et al._ Highly Parallel Genome-wide Expression Profiling of Individual Cells Using Nanoliter Droplets. _Cell_ **161** , 1202-1214 (2015). <u>https://doi.org:10.1016/j.cell.2015.05.002</u> 

21 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

- 35 Habib, N. _et al._ Div-Seq: Single-nucleus RNA-Seq reveals dynamics of rare adult newborn neurons. _Science_ **353** , 925-928 (2016). <u>https://doi.org:10.1126/science.aad7038</u> 

- 36 Hanamsagar, R. _et al._ Generation of a microglial developmental index in mice and in humans reveals a sex difference in maturation and immune reactivity. _Glia_ **65** , 1504-1520 (2017). https://doi.org:10.1002/glia.23176 

- 37 Stuart, T. _et al._ Comprehensive Integration of Single-Cell Data. _Cell_ **177** , 1888-1902 e1821 (2019). https://doi.org:10.1016/j.cell.2019.05.031 

- 38 Gabande-Rodriguez, E., Keane, L. & Capasso, M. Microglial phagocytosis in aging and Alzheimer's disease. _J Neurosci Res_ **98** , 284-298 (2020). <u>https://doi.org:10.1002/jnr.24419</u> 

- 39 Hansen, D. V., Hanson, J. E. & Sheng, M. Microglia in Alzheimer's disease. _J Cell Biol_ **217** , 459-472 (2018). <u>https://doi.org:10.1083/jcb.201709069</u> 

- 40 Street, K. _et al._ Slingshot: cell lineage and pseudotime inference for single-cell transcriptomics. _BMC Genomics_ **19** , 477 (2018). <u>https://doi.org:10.1186/s12864-0184772-0</u> 

- 41 Van den Berge, K. _et al._ Trajectory-based differential expression analysis for single-cell sequencing data. _Nat Commun_ **11** , 1201 (2020). <u>https://doi.org:10.1038/s41467-02014766-3</u> 

- 42 Leng, K. _et al._ Molecular characterization of selectively vulnerable neurons in Alzheimer's disease. _Nat Neurosci_ **24** , 276-287 (2021). https://doi.org:10.1038/s41593-020-00764-7 

- 43 Mathys, H. _et al._ Single-cell transcriptomic analysis of Alzheimer's disease. _Nature_ **570** , 332-337 (2019). <u>https://doi.org:10.1038/s41586-019-1195-2</u> 

- 44 Liddelow, S. A. _et al._ Neurotoxic reactive astrocytes are induced by activated microglia. _Nature_ **541** , 481-487 (2017). https://doi.org:10.1038/nature21029 

- 45 Mathys, H. _et al._ Single-cell transcriptomic analysis of Alzheimer’s disease. _Nature_ **570** , 332-337 (2019). <u>https://doi.org:10.1038/s41586-019-1195-2</u> 

- 46 Newman, A. M. _et al._ Determining cell type abundance and expression from bulk tissues with digital cytometry. _Nat Biotechnol_ **37** , 773–782 (2019). <u>https://doi.org:10.1038/s41587-019-0114-2</u> 

- 47 Tang, H., de Leeuw, C. A., Mooij, J. M., Heskes, T. & Posthuma, D. MAGMA: Generalized Gene-Set Analysis of GWAS Data. _PLOS Computational Biology_ **11** , e1004219 (2015). <u>https://doi.org:10.1371/journal.pcbi.1004219</u> 

- 48 Hu, Y. _et al._ A statistical framework for cross-tissue transcriptome-wide association analysis. _Nat Genet_ **51** , 568-576 (2019). https://doi.org:10.1038/s41588-019-0345-7 

- 49 Fourgeaud, L. _et al._ TAM receptors regulate multiple features of microglial physiology. _Nature_ **532** , 240-244 (2016). https://doi.org:10.1038/nature17630 

- 50 Huang, Y. _et al._ Microglia use TAM receptors to detect and engulf amyloid beta plaques. _Nat Immunol_ **22** , 586-594 (2021). <u>https://doi.org:10.1038/s41590-021-00913-5</u> 

- 51 Mattsson, N. _et al._ CSF protein biomarkers predicting longitudinal reduction of CSF betaamyloid42 in cognitively healthy elders. _Transl Psychiatry_ **3** , e293 (2013). <u>https://doi.org:10.1038/tp.2013.69</u> 

- 52 Brosseron, F. _et al._ Soluble TAM receptors sAXL and sTyro3 predict structural and functional protection in Alzheimer's disease. _Neuron_ **110** , 1009-1022 e1004 (2022). <u>https://doi.org:10.1016/j.neuron.2021.12.016</u> 

22 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

- 53 Brandebura, A. N., Paumier, A., Onur, T. S. & Allen, N. J. Astrocyte contribution to dysfunction, risk and progression in neurodegenerative disorders. _Nat Rev Neurosci_ **24** , 23-39 (2023). https://doi.org:10.1038/s41583-022-00641-1 

- 54 Yun, S. P. _et al._ Block of A1 astrocyte conversion by microglia is neuroprotective in models of Parkinson's disease. _Nat Med_ **24** , 931-938 (2018). <u>https://doi.org:10.1038/s41591-0180051-5</u> 

- 55 Montine, T. J. _et al._ National Institute on Aging-Alzheimer's Association guidelines for the neuropathologic assessment of Alzheimer's disease: a practical approach. _Acta Neuropathol_ **123** , 1-11 (2012). https://doi.org:10.1007/s00401-011-0910-3 

23 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 



<!-- Start of picture text -->
a b c<br>Middle9 AD Temporal Gyrusvs 9 Hc ‘Nucleioo Isolation | an an<br>B—-Biat miate&<br>x $5 Eni.nda > Sewe  &5 oP.aoeOf<br>10x i ibrary P , - se<br>Single of Library Prep FNQ 2<br>lumina Senco r Undef ~ “s 40<br>Single Cell Data Analysis UMAP_1 UMAP_1<br>8S = S So fe©<br>SSSs ‘Ss wv nostic<br>SLcu ; ExN 185200<br>s 8 AstroInN 19487 101500<br>.B HN (101 OligoMG 341385 404329<br>ib opc 162 127<br>f ExN Pathways —_—_-log(p-value) InN Pathways -log(p-value)<br>0123456 0123 45<br>Oxidative Phosphorylation sms Synaptogenesis Signaling ————<br>Synaptogenesis Signaling —__ Glutamate Receptor pignaling —_<br>Mitochondrial DysfunctionaS ———= Protein CoupledReceptor ————=<br>G AxonalProteinSirtuinstein GuidaSignalingSignaliSignaling n gce SignalingbyPathway Tubby = ——= === SpermineSynapticNeurcinfamnmatonGPCR-Mediated andLongMediated SpermidineTerm Depression Sighaing,IntegrationIntegrationDegrad —— ===——===<br>CardiacG-Protein Hypertrophy Coupled Receptor Signaling ====== ProteinVORIRXRKinase A ActivationSignaling == =<br>Astro Pathways — -log(p-value) MG Pathways —_—_-log(p-value)<br>Amyotrophimmyotrophi c LateralLateral ScleTOSiSSclerosis® ” , 02468 1012<br>Glutamate Receptor Signalinga Synapt Lono teres Boneaicg ———<br>Neuropathic Fain Signaling eee Opioid Signaling Pathway ——=<br>Synaptic Long Term Potentiation =m nopicis Signaling Cathway<br>Synaptogenesis Signaling —————= Unfolded protein response —=—_——<br>Cardiaca  Hypertrophynel SignalingSignaling aetna=== Fey R-mediated"Aldosterone PhagoytiosS Signaling _—_—<br>CREB Signaling in Neuron =—— ores Soneere eng ————<br>Neuroinflammation Signaling ————= B Signaling in Neurons<br>‘Axonal Guidance Signaling ————= Re tagosome Formation ===<br><!-- End of picture text -->

# **Fig. 1 Single nucleus transcriptomic analysis of human brain middle temporal gyrus reveals** 

**cell-type-specific changes in AD. a** Schematic workflow of the sample number, brain region and experimental design. **b-c** UMAP plotting of human brain nuclei (n = 104,082 nuclei), colored by ( **b** ) major brain cell types: excitatory (ExN) and inhibitory (InN) neurons, oligodendrocytes (Oligo), astrocytes (Astro), microglia (MG), oligodendrocyte precursor cells (OPC), Endothelial 

24 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

cells (Endo) and undefined cells (Undef), and ( **c** ) disease diagnosis of either Alzheimer’s disease (AD) or healthy controls (HC). **d** Heatmap of top three marker genes in each brain cell type. **e** Differentially expressed genes (DEGs) counts of either upregulated (Up) or downregulated (Down) genes between AD brains and controls for each brain cell type (log2 fold change > 0.25, FDR corrected P-value adjusted < 0.01). **f** Ingenuity Pathway Analysis (IPA) of differentially expressed genes between AD and controls for neuronal (ExN and InN) or glial (Astro and MG) cell types (Top 10 pathways of each cell type were shown; red ink: shared pathways between neuronal and glial cell types; purple ink: unique pathway in microglia). 

25 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 



<!-- Start of picture text -->
@ | Neuron b | Neuron - © 100%<br>Bbs ‘yc6 Qe.: Ee<br>~, stays e—4 “A- 80%%<br>a | \ loNG A Y Vy a _A<br>\ EXN: oe — “1 x « ~ie _ 40%<br>5 2 > ; > € ee 0% B VPM OOM NS VOM OO<br>mAD ®HC<br>UMAP_1 v S © eA UMAP_1<br>SS S Go LO,<br>ee pe — snestilpemet a a |<br>. bea Ti x *3 : Lie<br>a : : foe MN a 65 & eg Bie]<br>Ca " . Pe ET = “ Hy ee eee<br>© Excitatory Neuron f Disease lineage pseudotimeinference > gu. B TOX<br>BP eee: y 4 2<br>ExN2 SD EXNSC en ee lo a<br>%, sa, he al<br>a! ; <4 Tox - a<br>3] om wa. oon >ENT %3 esWC — OGKB — -<br>“4 e AD oo NS<br>y © e HC DGKB oo<br>UMAP_1 UMAP_1 UMAP_1 Pseudotime<br>h i ExN1 Top Marker Genes<br>g RORB ott TOL aT<br>4 "ux2<br>53 EPHAS<br>gcan entWANTAT wah i<br>0 — senpInes Daly (faa ay is halniaila il<br>z45sg CDHS oo5gee78 ¢a 7ae=o£ §6g Gee)aotee5 2 geeg& spec=<br>ga 3 & 5 $s & gee e@ § 4<br>51 3 8 8 # § 9 $82 8 Sei 5<br>Fo $2 2 5 § 2 sie 9 Gite Se<br>Ss 2928 i 3 rr ee<br>FFF FSF SoS qa 3a & 8 Bag § aie 3<br>O09 19 268 abs<br>log10(CPM+ 1)<br><!-- End of picture text -->

**Fig. 2 Single cell analysis of neurons reveals selective vulnerability of excitatory neuron subpopulations in human AD brain middle temporal gyrus. a-b** UMAP plotting of human 

26 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

brain neuronal nuclei (n = 43,197 neurons from 18 individuals with and without AD), colored by neuronal cell subtypes ( **a** ), such as excitatory neurons (ExN) and inhibitory neurons (InN), or disease diagnosis of either AD or controls (HC) ( **b** ). **c** Neuronal cell type composition between AD brains or healthy controls. **d** Heatmap of top three marker genes in each excitatory or inhibitory neuronal cell subpopulation in human brain middle temporal gyrus. **e** UMAP plotting of human brain excitatory neurons, colored by disease diagnosis of either AD or controls. **f** UMAP plotting of human brain excitatory neuronal subpopulations ExN1, ExN2 and ExN3, with colors from dark blue to light yellow showing the disease lineage pseudotime inference along the simulation trajectory. **g** Differential expression of significantly altered genes along the disease trajectory (left panels) and their expression levels along the pseudotime (right panels). **h** Violin plotting of the expression of _RORB_ and _CDH9_ in the subpopulations of excitatory neurons in the middle temporal gyrus. **i** The alignment of highly vulnerable excitatory neuronal subpopulation ExN1 using its top marker genes to Allen Brain single cell atlas of middle temporal gyrus, grouped by brain cortical layers and clusters. 

27 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 



<!-- Start of picture text -->
@ | astrocytes b Astrocytes em c 95 ns.<br>ASB. AST~ « . e HC e HC<br>“,<= .ase”%: aso~e 4ss aaaaer “, = 5aD 24 °. ’ vy AD<br>5 esSh 5 8 10 :<br>REE a & + ital<br>ee 0<br>UMAP_1 UMAP_1 Astrocytes<br>d f<br>HC AD<br>1 marker - GFAP r )<br>N<br>3 SI N, i<br>& & vim e<br>==<br>55<br>ASPG<br>UMAP_1 UMAP_1 cp .<br>2 Average Expression<br>A2 marker g oe<br>S100A10 a! SE OSMR e 00<br>< = ae 2 -04<br>5 5 g CD44 @ percent Expressed<br>8<br>g© 20<br>UMAP_1 3 cxcL10 @ 4%<br>UMAP_1 2 r ) 60<br>e & HSPB1 r)<br>388 BBBBS<br>>E2282> > > > >888> BD r ) 80<br>re)+ Sne . ‘Average Expression; TIMP1 .<br>8 6 i2 S1PR3 .<br>2 eee: °,<br>Percent Expressed STEAP4<br>e 4<br>imme) @s<br>=|t Or LON2<br>8-l|ao|< °@e- @« Ho AD<br><!-- End of picture text -->

**Fig. 3 Single cell analysis of astrocytes reveals pan reactivation in human AD brain middle temporal gyrus. a-b** UMAP plotting of human brain astrocytes (n = 9,000 astrocytes from 18 individuals with and without AD), colored by astrocyte subpopulations (AS0 - AS9) ( **a** ), or disease diagnosis of either AD or controls (HC) ( **b** ). **c** The percentage of astrocytes in all brain cells in each individual of AD or HC. ns, no significant difference. **d** UMAP plotting of the expression levels of A1 astrocytes marker gene _C3_ or A2 astrocytes marker gene _S100A10_ in AD and HC. **e** 

28 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

Dot plotting of the expression levels of A1 astrocytes marker gene _C3_ or A2 astrocytes marker gene _S100A10_ in each astrocyte subpopulation between AD and HC. **f** Dot plotting of the expression levels of pan reactive astrocytes marker genes as listed between AD and HC. 

29 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 



<!-- Start of picture text -->
@ | Microglia b | Microglia c *<br>woz mica MGB MGS % yo HC<br>: ver) . © a0<br>0 “ ‘@ 10<br>& 1 MG4 MGS Pa 1 gD> ad<br>= eo = 5 s.<br>5 3 @Bee<br>MG2 \yc1 | ew a<br>e HC 0<br>d UMAP_1 UMAP_1 Microglia<br>Microglia © 0% 10% 20% 30% 40% 50% 60% 70% 80% 90% 100%<br>* MC<br>Py (MG12 a<br>G4<br>g j MG3<br>° MGS<br>as<br>©. Fee MCT<br>© AD Male Cl  ————<br>© HCFemaleHC_Male —MIGQ ———=<br>UMAP 1 ™AD_Female "AD Male =HC Female =HC_Male<br>f 7 Q Mathysetal. PFC Microgia  — _MicO__Mict__Mic2__" " Mic3 *<br>copies) @ e@ Average gy “ bo<br>Expression q! Mig awest<br>TPRG1 ° e Too1.0 =5 ceeMict Se: —‘<br>vote1 @ e 1.0 =tae2 - UMAP_1 MGS— actIn &“8<br>Percent - =<br>cra) @ Expressed | 6 ap Female . 2<br>Oto a!Me© ADHC MateFemale ve)Exe res= s“<br>ciacy @ @o Serene ee SS<br>F SF £ & ad ge oo<br>Ss ew L : © sou<br>Cg SF wr UMAP_1 s<br>ew x MTG Top Marker Gene Expression in PFC.<br><!-- End of picture text -->

**Fig. 4 Single cell analysis reveals AD-associated and female-specific microglial subpopulations and gene sets in human AD brain middle temporal gyrus. a-d** UMAP plotting of human brain microglia (n = 7,874 microglia from 18 individuals with and without AD) in the middle temporal gyrus, colored by microglial subpopulations (MG0 - MG9) ( **a** ), or disease diagnosis of either AD or controls (HC) ( **b** ), or sex and disease diagnosis ( **d** ). **c** The percentage of microglia in all brain cells in each individual of AD or HC. * p-value = 0.0391, wilcoxon test. **e** Microglial cell subtype composition between four groups of AD female (red), AD male (green), healthy control female (blue), and healthy control male (purple) brains. **f** Dot plotting of the 

30 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

expression levels of AD-associated and female-specific marker genes as listed between healthy control males, AD males, healthy control females, and AD females. **g** UMAP plotting of human brain microglia (n = 7,874 microglia from 18 individuals with and without AD) in the prefrontal cortex single cell dataset from Mathys et al., colored by microglial subpopulations (mic0 – mic3, upper panel), or sex and disease diagnosis (lower panel). **h** Gene set enrichment analysis (GSEA) for the comparison of AD-associated and female-specific microglial marker gene sets in the middle temporal gyrus (MTG) and prefrontal cortex (PFC). AD-associated and female-specific MTG microglial subcluster gene set of MG4 is correlated with AD-associated and female-specific PFC subcluser Mic3. 

31 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 



<!-- Start of picture text -->
a MAGMA Analysis of MG4 Top Marker genes b MAGMA Analysis of MG7 Top Marker genes<br>All 20 All<br>30 15<br>20 10<br>AM i i 0 SReeeeeeeeeeee<br>Female 20 Female<br>30 18<br>© 20 &<br>s 3”<br>0 ee 0 a a<br>Male 20 Male<br>30 7<br>20 10<br>0 ee 0 a | Aa —=e-<br>weesxrs 78esuu Wee PH OCWANNR<br>SEGeSSzPEITSszSs 222OUSSRRSSOT HOrOTOHORD<br>ESE TRC ERS Sa NS EOS<br>SGgsl REE oS“ SSEt es SR RUDS OR SR SE OR SEO* BR H TOSS<br>ae) e~o as 2a SSs= Ogres = Oo g sabs<br>Cc.Bis5 eQTL Analysis. of& MERTK Tissue @ ~§gts— eQTLAnalysisigof MERTK<br>840a we so 2%' 3Apotery 82 ParcoasNeve 5£10] ween2gcS<br>&Wi 0.0} -Saae-e coeeewto S6 Cos"Gn SSSmal esi & Tissue<br>=5-05) IA ge GE |: eeateow 2 Se D= 00} ee,H39.:G© |1 | ©* Brainothers<br>B OFS $y oe 5-08 FS eee<br>8-103 . “ve 3© thertong 2° TreUma 2-10)3 . ele’<br>e-15 H' 53 NinaMsdeSatvay Gland ®* WhoisVagina Blood 2-15i i<br>Bg 50 -25 00 25 50 & 80 25 00 25 50<br>d SNP's effect on AD in female f SNP's effect on AD in female<br>5 §<br>32145 Zs Tissue 315 =<br>£10 . se © Newe 2 —<br>3 © Artery ‘© Pancreas, 3 3<br>Fi S hotenal Gland © Ovaty 510 ate<br>x os} . ° ban © Prutary xs] ° :<br>&th= 0.0} - ~~~: - See): : Breast*8 CellsCoon ©©© SmatProstateSkin  ntestne &“4WE 0.0 foneEnBe nnneno-d Tissue6 Brain°<br>5-05 < e. © Esophagus © Spleen = ss £. © Others<br>g 1.0) 5 %° rs ©2 Liverkeney Siew© Thyroid 35-05 ee% e<br>$ a © Lung © Uterus: $1 i) 4<br>p45 Hy: 53 Nn:Mae Savary Gland ®® WholeVagina lod 253 i:<br>Z -50 -25 00 25 50 G 50 -25 00 25 50<br>6 SNPS effect on AD in male ‘SNP's effect on AD in male<br><!-- End of picture text -->

**Fig. 5 Integrated single cell and GWAS analysis identified novel female-specific AD risk gene** **_MERTK_ . a-b** Associations between AD and female-specific microglial subcluster MG4 ( **a** ) or MG7 ( **b** ) marker gene sets using MAGMA analysis based on ADGC GWAS dataset. The lower 

32 

medRxiv preprint doi: https://doi.org/10.1101/2023.02.18.23286037; this version posted February 23, 2023. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. All rights reserved. No reuse allowed without permission. 

dashed line represents a p-value of 0.05 and the upper dashed line indicates a p-value threshold after Bonferroni correction (0.05 divided by the number of genes in the corresponding cluster). Top panel: all population with both male and female; middle panel: female only; bottom panel: male only, in the ADGC dataset. **c-d** _MERTK_ eQTL analysis in all tissues in female ( **c** ) or male ( **d** ), where each point indicates one SNP in a specific tissue, the x-axis is the SNP’s effect (logOR from GWAS) on AD in female ( **c** ) or male ( **d** ), and the y-axis is the SNP’s effect (NES from GTEx) on the expression level of _MERTK_ in the specific tissue (points in the same vertical line are usually the same SNP in different tissues). **e-f** MERTK eQTL analysis in brain tissue (red circles) compared to all the other tissues (gray circles) in female ( **e** ) or male ( **f** ), where each point indicates one SNP in a specific brain sub-tissue, the x-axis is the SNP’s effect (logOR from GWAS) on AD in female ( **e** ) or male ( **f** ), and the y-axis is the SNP’s effect (NES from GTEx) on the expression level of _MERTK_ . 

33 


