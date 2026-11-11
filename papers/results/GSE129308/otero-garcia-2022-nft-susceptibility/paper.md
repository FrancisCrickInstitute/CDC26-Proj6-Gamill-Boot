<!-- source: 1-s2.0-S0896627322006006-main.pdf; backend: pymupdf4llm; pages: all -->
<!-- hand patches (benchmark authoring, 2026-11-10): in the STAR Methods and figure legends, the replacement character standing for "~" in the three model formulae (betareg, glmmTMB, linear mixed model) was restored to "~", and "R" standing for the "≥" sign before percentages (R 25%, R 20%, R 10%, R20%) was restored to "≥". Other replacement characters (minus signs in AT8−, en dashes in ranges, degree signs, "~" before approximate numbers) are left as converted. -->
# 1-s2.0-S0896627322006006-main

NeuroResource 

###### Molecular signatures underlying neurofibrillary tangle susceptibility in Alzheimer’s disease 

###### Highlights 

- d Method for profiling cells with cytoplasmic protein aggregates from the human brain 

- d Comparison of �120K NFT-bearing and NFT-free transcriptomes from AD and controls 

- d Ranked list of 227 synaptic genes associated with NFTs in human prefrontal cortex 

###### Authors 

Marcos Otero-Garcia, Sameehan U. Mahajani, Debia Wakhloo, ..., Riki Kawaguchi, Vivek Swarup, Inma Cobos 

###### Correspondence 

icobos@stanford.edu 

- d Uncoupling of susceptibility to NFT formation and neuronal death 

In brief 

Using a new method for profiling single, tangle-bearing neurons from postmortem brain tissue, Otero-Garcia et al. quantify the susceptibility of 20 neocortical subtypes to tangle formation, define signatures of NFT susceptibility, and distinguish molecular changes specifically associated with NFTs from those broadly identified in Alzheimer’s disease. 



Otero-Garcia et al., 2022, Neuron 110, 2929–2948 September 21, 2022 ª 2022 Elsevier Inc. https://doi.org/10.1016/j.neuron.2022.06.021 

**ll** 

**ll** 

###### NeuroResource 

###### Molecular signatures underlying neurofibrillary tangle susceptibility in Alzheimer’s disease 

Marcos Otero-Garcia,<sup>1</sup> Sameehan U. Mahajani,<sup>1</sup> Debia Wakhloo,<sup>1</sup> Weijing Tang,<sup>1</sup> Yue-Qiang Xue,<sup>1</sup> Samuel Morabito,<sup>4,5</sup> Jie Pan,<sup>1</sup> Jane Oberhauser,<sup>1</sup> Angela E. Madira,<sup>1</sup> Tamara Shakouri,<sup>2</sup> Yongning Deng,<sup>2,3</sup> Thomas Allison,<sup>6</sup> Zihuai He,<sup>7</sup> William E. Lowry,<sup>8</sup> Riki Kawaguchi,<sup>9</sup> Vivek Swarup,<sup>5,10</sup> and Inma Cobos<sup>1,11,</sup> * 

1Department of Pathology, Stanford University School of Medicine, Stanford, CA 94305, USA 

2Department of Pathology, University of California, Los Angeles, CA 90095, USA 

3Department of Neurology, First Affiliated Hospital of Xi’an Jiaotong University, Xi’an, Shaanxi, China 

4Mathematical, Computational and Systems Biology Program, University of California, Irvine, CA 92697, USA 

5Institute for Memory Impairments and Neurological Disorders, University of California, Irvine, CA 92697, USA 

6Department of Biological Chemistry, University of California, Los Angeles, CA 90095, USA 

7Department Neurology and Neurological Sciences and Quantitative Sciences Unit, Department of Medicine, Stanford University, Stanford, CA 94305, USA 

8Department of Molecular Cell and Developmental Biology, Broad Center for Regenerative Medicine and Molecular Biology Institute, University of California, Los Angeles, CA 90095, USA 

9Department of Psychiatry and Semel Institute for Neuroscience and Human Behavior, University of California, Los Angeles, CA 90095, USA 10Department of Neurobiology and Behavior, University of California, Irvine, CA 92697, USA 11Lead contact 

*Correspondence: icobos@stanford.edu https://doi.org/10.1016/j.neuron.2022.06.021 

###### SUMMARY 

Tau aggregation in neurofibrillary tangles (NFTs) is closely associated with neurodegeneration and cognitive decline in Alzheimer’s disease (AD). However, the molecular signatures that distinguish between aggregation-prone and aggregation-resistant cell states are unknown. We developed methods for the highthroughput isolation and transcriptome profiling of single somas with NFTs from the human AD brain, quantified the susceptibility of 20 neocortical subtypes for NFT formation and death, and identified both shared and cell-type-specific signatures. NFT-bearing neurons shared a marked upregulation of synaptic transmission-related genes, including a core set of 63 genes enriched for synaptic vesicle cycling. Oxidative phosphorylation and mitochondrial dysfunction were highly cell-type dependent. Apoptosis was only modestly enriched, and the susceptibilities of NFT-bearing and NFT-free neurons for death were highly similar. Our analysis suggests that NFTs represent cell-type-specific responses to stress and synaptic dysfunction. We provide a resource for biomarker discovery and the investigation of tau-dependent and tau-independent mechanisms of neurodegeneration. 

###### INTRODUCTION 

Alzheimer’s disease (AD) pathology is defined by amyloid-b (Ab) plaques and intracellular hyperphosphorylated tau aggregates in neurofibrillary tangles (NFTs) (Braak and Braak, 1991; Hyman et al., 2012; Serrano-Pozo et al., 2011). In neocortex, plaque buildup begins years before the onset of cognitive deficits, whereas NFTs appear later and progress in parallel with cognitive decline (Braak and Del Tredici, 2015; Nelson et al., 2012). Due to the association of tau pathology with regional brain atrophy and neuronal and synaptic loss, NFTs have largely been viewed as pathogenic (Ballatore et al., 2007; Jack et al., 2010; Nelson et al., 2012; Terry et al., 1991). Hyperphosphorylated tau appears to contribute to neurodegeneration by disrupting 

axonal transport and synaptic function, affecting the cellular stress response, and promoting neuroinflammation (Busche et al., 2019; Malpetti et al., 2020; Sherman et al., 2016; Zhou et al., 2017). Pathological tau may also contribute to disease progression by spreading toxic species through synapses (Franzmeier et al., 2019; Gibbons et al., 2019; Vogel et al., 2020). However, whether tau aggregation is toxic or protective—a main driver of neurodegeneration or part of a homeostatic response to cellular injury—remains unclear (Ittner et al., 2016; Kuchibhotla et al., 2014; Lewis and Dickson, 2016; Wang and Mandelkow, 2016). 

Previousstudieshaveidentified brain regionsand neuronalsubtypes susceptible to tau pathology in AD, including hippocampal CA1, entorhinal cortex layer 2, and neocortical layer 2–3 and 5 



Neuron 110, 2929–2948, September 21, 2022 ª 2022 Elsevier Inc. 2929 

**ll** 

###### NeuroResource 

pyramidal neurons (Bussie` re et al., 2003a; Go´ mez-Isla et al., 1996; Hofetal.,1990).Immunohistochemistry(IHC)and insitu hybridization (ISH) studies have demonstrated the susceptibility of excitatory projection versus GABAergic inhibitory neurons (Fu et al., 2019; Hof et al., 1991, 1993; Saiz-Sanchez et al., 2015). Bulk RNA-seq and network-based analysis suggested vulnerability of certain pathways to tau, including microtubule-related pathways (Roussarie et al., 2020), the heat-shock response, and autophagy (Fu et al., 2019). Despite these advances, the heterogeneity of cellular and transcriptional responses associated with tau pathology in human AD has not been resolved. 

Transcriptome profiling of single cells or nuclei (snRNA-seq) can resolve cellular heterogeneity and predict pathological cellular states (Darmanis et al., 2015; Habib et al., 2017; Hodge et al., 2019; Lake et al., 2016). Studies comparing nuclear gene expression with whole cells have shown a high degree of concordance (Bakken et al., 2018; Grindberg et al., 2013; Lake et al., 2017). snRNA-seq has been successfully applied to frozen human AD brains, revealing shared and cell-type-specific gene expression changes, sex-biased transcriptional responses, and potential drivers of disease progression (Del-Aguila et al., 2019; Grubman et al., 2019; Leng et al., 2021; Mathys et al., 2019). However, nuclear profiling cannot distinguish between cells with and without cytoplasmic aggregates, like NFTs. Laser-capture microdissection allows the profiling of individual NFT-bearing cells (Dunckley et al., 2006; Tagliafierro et al., 2016) but is low throughput and may present sampling bias. Profiling whole cells from fresh brain tissue is feasible (Darmanis et al., 2015) but presents low yield biased toward glial cell recovery. The difficulty of obtaining fresh tissue from unique clinical samples and diseases managed non-surgically, such as neurodegenerative dementias, represent another limitation. 

We developed a fluorescence-activated cell sorting (FACS)based method for the high-throughput isolation of somas with NFTs and profiled 63,110 somas with or without NFTs from the prefrontal cortex of Braak VI AD donors and 57,534 somas from age-matched controls. This method allowed us to quantify the susceptibility of 20 cortical neuronal subtypes for NFT formation and death, to characterize molecular signatures of NFT susceptibility within and across subtypes, and to distinguish molecular changes associated with NFTs from those commonly altered in AD. By comparing NFT-bearing and neighboring NFT-free somas, we obtained unbiased, precise identification of the neuronal subtypes exhibiting aggregates. NFT-bearing neurons shared a marked upregulation of genes related to synaptic transmission, particularly the synaptic vesicle cycle. We provide a ranked list of 227 synaptic genes associated with NFTs, including a core set of 63 genes shared across neuronal subtypes. Genes encoding neurodegeneration biomarkers neurofilament light-chain protein (NEFL), synaptosomal-associated protein 25 (SNAP25), and synaptotagmin-1 (SYT1) sat within the top 25, highlighting the value of our datasets for discovery. By comparing the transcriptomes of non-AD and AD (NFTbearing and NFT-free) somas, we distinguished between susceptibility for NFT formation and cell death. Our analysis reveals a modest association between NFTs and death and suggests that NFT-bearing neurons may represent a cellular response to stress and synaptic dysfunction. 

###### RESULTS 

###### Isolation and transcriptome profiling of single somas with NFTs 

Since the standard methods for profiling nuclei from human brain (Habib et al., 2017; Krishnaswami et al., 2016; Lake et al., 2016) cannotdistinguish between cellswithand withoutcytoplasmicaggregates, wedeveloped procedures for the high-throughput isolation and profiling of NFT-bearing somas (Figures 1A–1D and 1F). First, we optimized the isolation of cells with well-preserved somas. We microdissected gray matter from prefrontal cortex (BA9), brainstem, and basal ganglia and applied gentle mechanical dissociation without detergents or enzymatic digestion. Using a tissue grinder with a wider clearance between the pestle and tube than those typically used for nuclei facilitated the dissociation of larger somas (Figure 1A). We then performed sucrose-iodixanol gradient centrifugation with adjusted parameters for density barrier composition, centrifugal force, and time to eliminate debris and obtain an enriched soma fraction. Microscopic examination showed neurons with well-preserved somas, including pyramidal cell bodies with proximal dendrites (Figure 1B). 

To compare single-soma and single-nucleus profiling, we used pan-neuronal markers MAP2 (cytoplasmic) and NeuN (nuclear) to sort single somas or nuclei by FACS and analyze the transcriptomes of 74,283 cells from the BA9 of four healthy donors (Figure S1A). MAP2<sup>+</sup> cells had modest increases in the median number of genes per cell (2,210 versus 2,086 for NeuN) and higher mitochondrial gene content (1.49% versus 0.18% for NeuN) (Figure S1B), indicating efficient profiling of nuclear transcripts using both methods and limited cytoplasmic transcripts from MAP2<sup>+</sup> cells. This outcome is expected in frozen tissues whose cell membranes have been disrupted and most cytoplasmic transcripts lost. To assess whether single-soma isolation was biased toward the recovery of specific neuronal subtypes, we compared the relative percentages of 20 subtypes derived from soma or nuclear homogenates. Both methods yielded highly similar cell compositions, except for an increased recovery of two rarer excitatory subtypes by soma isolation (Ex3: 3.02% ± 0.30% versus 1.36% ± 0.13% for nuclei; Ex5: 2.83% ± 0.16% versus 2.05% ± 0.11% for nuclei; Figure S1F). Thus, the ability to discriminate between neuronal subtypes remained highly similar using both methods (Figures S1C–S1G). 

Next, we applied our method to NFT-bearing somas from AD donors. Immunostaining and FACS using MAP2 and the AT8 antibody, which detects hyperphosphorylated tau aggregates, allowed us to isolate single NFT-bearing somas (MAP2<sup>+</sup> /AT8<sup>+</sup> ; referred to as AT8<sup>+</sup> ) and neighboring NFT-free somas (MAP2<sup>+</sup> / AT8<sup>�</sup> ; referred to as AT8<sup>�</sup> ) from the same homogenate. As in IHC and immunoblotting, AT8 labeled pretangles and mature tangles in fresh somas (Moloney et al., 2021; Wesseling et al., 2020; Figure 1D). It overlapped with populations sorted by FACS using T22, an antibody against oligomeric tau enriched in pretangles, and PHF1, which is enriched in mature and ghost tangles (�82% and 89% overlap, respectively; Figure S2). Our method could also isolate glial cells with tau aggregates, as shown by FACS of the MAP2<sup>�</sup> /AT8<sup>+</sup> population from donors with progressive supranuclear palsy (PSP), a primary tauopathy with both neuronal and glial aggregates (Figure 1E). 

2930 Neuron 110, 2929–2948, September 21, 2022 

### NeuroResource Neuron 

## **ll** © Ce ress <mark>-_</mark> 



<!-- Start of picture text -->
A M e chan i c a l Gr a dien t immunostaining B Neocortex Pons Pallidum<br>issociation _centrifugation aX 2am . om =<br><> is -<h cot as Ce<br>i Bee 8b. oe?<br>:<br>l stin as ty: FACS ~ aa - . P.i . °.,eé<br>is Le | O88 4 ce = 2 e<br>Potter-Elvehjem grinder MAP2 ~ aeas a aels “"@5 ad<br>No enzymes fs um um @ 50um<br>No detergents Sytox Green as 2 a a<br>C Target Pop. ‘Sytox Green (singlets)<br>Sr] eee a gz<br>ar Yeinglets. ey 3 Q1 : MAP 2- ;AT8+(glia wi th aggregates)<br>a. a g5 ri2 Q2Q3 :: MAPMAP22 +;- AT8; AT* (glia(NFT8- -b& nakedearing nuclei)neurons)<br>i < Q4 : MAP2+;AT8- (NFT -f ree neurons)<br>ai ior) a4<br>FSC - H Sylox Green (FITC) MAP2 (AF 647)<br>D Neocortex from Alzheimer’s Disease E Pons from Progressive Supranuclear Palsy<br>N eu e? 1AT8 ‘ AT8<br>glia with tau<br>_— aggregates -<br>2 : e « z ie °<br>z Ao e *¥ oy = r P : 7<br>- “a<br>MAP2 (AF 647) ¢ 50um MAP2 (AF 647) p o 50um<br>F Fresh frozen tissue processing Singl e- soma Singl e- soma Clustering, annotation, DGE, &<br>isolation & FACS transcriptomics _functional enrichment analysis<br>Brak aD a = Selective cell<br>vi: aa) dP> celltype1 —_celltype2 vulnerability  t o<br>Lo y. rN a nN tau aggregation<br>4 rN SY saa<br>A NFT -b eari jolecular<br>+ ta earns cell ype 8 signature s o f NFT<br>++ NeuropathologyRNA quality (RIN) iP a a4 = rer susceptibility<br>+ withTissueMicrodissectionequal qualityrepresentation(Nissl,ofcortical NeuN,ofribbonlayersISH) NFTs4| a i6a5 qi)<4Ms escetype K_celltype4 § Cellvs- t , sy pharede-specifi i f i c<br>NFT -f ree expression changes,<br><!-- End of picture text -->

Figure 1. Isolation of single somas with pathological tau aggregates 

(A) Experimental approach to single-soma isolation. 

(B) Representative single-cell suspensions displaying neuronal somas (arrows) and naked nuclei (arrowheads). 

(C) Representative FACS plots of pallidum-derived somas from a PSP donor. Gating using MAP2 and AT8 allows the collection of glial cells with tau aggregates (Q1; MAP2<sup>�</sup> /AT8<sup>+</sup> ), neuronal somas with tau aggregates (Q2; MAP2<sup>+</sup> /AT8<sup>+</sup> ), and neuronal somas without aggregates (Q4; MAP2<sup>+</sup> /AT8<sup>�</sup> ). (D) FACS plot and sorted AT8<sup>+</sup> /MAP2<sup>+</sup> neurons displaying mature tangles (band or flamed shaped; arrowheads) and early perikaryal fibrils (arrow) from AD neocortex. 

(E) FACS plot and sorted MAP2<sup>�</sup> /AT8<sup>+</sup> glia displaying oligodendrocytes with coiled bodies from a PSP donor. 

(F) Overview of strategy for single-soma transcriptomics of NFT-bearing and NFT-free neurons from AD brain. See also Figures S1 and S2. 

Neuron 110, 2929–2948, September 21, 2022 2931 



<!-- Start of picture text -->
ll<br>| @ Ce >ress<br><!-- End of picture text -->

##### Neuron NeuroResource 



<!-- Start of picture text -->
A NFT- —f ree (38,465 somas) NFT -b earing (24,660 somas)<br>Braak1  VI1  AD, BA9 B Inhibitory _,--7gae SXcatOTY @@exaicuxe/coLsA2)(LExy(cuxotaues) (22- .94 )) C ionz-=-n.__e a Exc it atROY<br>‘% neurons246 with 810%  NFTS PYMoy ge ERETeREZaOS @@ Exa(RORBMME)atsinons/GnanGr) L e) (4 5 ) lig. (ee+ fadeBB aiaa<br>: ‘ a v . Be} B excinonsrcramer(u3)y J ge oe<br>2 AL. fLint iyDRONES 2888SBT @  E x T{RORB/PGPA (L5) | SE ae ca \<br>\ e erezramcpaRoB0s)(5) Fores ne, a<br>b i a wa, t \‘niNineeaeAisVeeee esiseePS,SEM2tie\  @EQetancmenm@@ extsyrezr2/seUasD)E x i0(rHews)t1(THEMISINTNG2)(5n8as) (Leo)(L6) pACAG{Soaresetic cahEeate2 exagtree a1<br>2, \ so eid Int (LHX6/PVALB) pon Ey 4]<br>& \, gene SEER. Mee e @ n2(LHx6/PVALB-Chandelier) Cn, alan<br>2a 6 \SS SINTrae EGpeneE Se Polig.OP C @© Insr4(LHxe/ssT)ins LHxeranare2) NSSe a:San nea mie<br>7 SEL op a strocyte Ing(ADARB2/LAMPS) \I ni +» Inhibitory<br>5 cal @ In7(ADARBz/CALB2)<br>8 @ va te median UMIs: 2,062 e v a median UMIs: 2,440<br>; —_— Sew n O 2 8 sey<br>i wm Layers 23 yi See | o o n<br>6 m™ LayerS C ea * 6 -A TBY © 500<br>: to ed Haa s Y 4 i ‘ » H e er | Le<br>200 pte um @ oa Te 12345678Donor ID @ e ar 12345678Donor ID<br>NFT _f ree & NFT -b earing integrated (multiCCA)<br>D E Inhibitory, --ThB7 Excitatory F Excitatory Inhibitory<br>. Fr peaatranes e@ age a<br>a S Sa EE ae, 3 @ e 8 *<br>oan {is es Exsi5 @ e 5 @e@ce wee<br>env4cea eyx} ee PiBOWeeie ae. &x6el58 @@ @ee ee arseraryctap00 4@mzl@ eeYoe@- -e oiwis?Pet e<br>e+ u e n' w (ling(ig eeeom| eae ® oo $f a mee see. 1° ge<br>ar e a ‘ WO eee<br>Ss oAAima eT e s@@ S igeAa TE!areA Ningi4/ACioeExtaeLe O nm} k2oeBPA@ Cgl a POABd aighKohé SC pheryhak en eoSSP BALM CNL e20<br>7A @o a te @ 7-e aA T 8"e \ BattSLMoeLe a strocytePOPC % ATS* cals in dataset %A TS p r ed*  ci ctedells<br>I intissue<br>wo 92<br>G H<br>™ ATe™ e we= Inhibitorcom H 40% 6O% 80% 100% — 1.9<br>aa 1 oss In2 Et (2 3 )a " 17<br>pool | Ing? 52 (2 4 ) 10 . 5<br>| In5 9° ExT<br>Boos oie og BH oext3. 4 eres sekTg Ex6 | BA53 (4  (4 - -5 5) ) pg 3 8 . 2 6<br>Boose | Lawes fe Dee ie EX4I5 2 Ex6 (L5) 52<br>Bo) ee | E Sea:5 bylaa<br>ee Exit (Le) P 1 0<br>g os are ei, ote pe<br>e n | | ee. en ee es. On 5% 10% 18% 20% 25% 0% 25% 40%<br>; Me Ee oB ee__s_____= Ingia ee eee 3 Ind jg aS<br>e ~ fon, Ext y = he 05<br>Donor1D il2345078i i i i i i Exitos; VO.ee 28<br><!-- End of picture text -->

Figure 2. Census of neuronal subtypes exhibiting NFTs in AD 

(A) Quantification of NFT density in tissues used for transcriptomics. NFTs were abundant in layers 2–3 (8.94% ± 1.52%) and 5 (8.86% ± 1.56%) and sparse in layers 4 (1.75% ± 1.03%) and 6 (3.03% ± 0.96%). Data are represented as mean ± SD. (B and C) Clustering of NFT-free and NFT-bearing somas separately. t-SNE plots illustrate the annotated cell types. Gray clusters represent mixed populations. Violin plots show the distribution of UMI counts per cell in each sample. (D–F) Clustering of NFT-free and NFT-bearing combined datasets after multiCCA (63,110 somas after QC). One color in (D) per sample. Unsupervised clustering 

(E) identified the same neuronal subtypes as in (B). Dot plots (F) depict the expression of marker genes (x axis) within Ex and In clusters (y axis). 

(legend continued on next page) 

2932 Neuron 110, 2929–2948, September 21, 2022 

**ll** 

###### NeuroResource 

###### Census of neuronal subtypes exhibiting NFTs in the prefrontal cortex of human AD brain 

To determine the cellular specificity of NFTs, we profiled AT8<sup>+</sup> and AT8<sup>�</sup> somas from the BA9 of eight Braak VI AD donors (Table S1). NFTs were present in 6.3% ± 1.15% of all neurons in histological sections from the same tissue blocks used for transcriptomics (Figure 2A). We analyzed 24,660 AT8<sup>+</sup> and 38,465 AT8<sup>�</sup> single transcriptomes. The median numbers of genes and unique molecular identifiers (UMIs) per soma were �18% higher in AT8<sup>+</sup> (1,481 and 2,440, respectively) than in AT8<sup>�</sup> somas (1,248 and 2,062; paired t test; p = 0.01 and p = 0.02, respectively; Figures 2B and 2C). The increase in UMIs and genes in AT8<sup>+</sup> somas may have resulted from differences in cell composition (i.e., higher transcript abundance in larger cells) and/or transcriptional upregulation. 

Unsupervised clustering of the NFT-free (AT8<sup>�</sup> ) dataset identified a cell composition concordant with published datasets from control and AD nuclei (Hodge et al., 2019; Mathys et al., 2019; Figures 2B and S1D). Using conservative parameters, we annotated 17 clusters including 11 expressing the pan-excitatory marker SLC17A7 and 6 expressing the pan-inhibitory marker GAD1 (‘‘Ex’’ and ‘‘In’’ clusters; Figure S1D). Excitatory subtypes included layers 2–4 CUX2 (superficial LAMP5/SERPINE [Ex1] and deeper COL5A2 cells [Ex2]), layers 4/5 RORB (RORB/ PLCH1/MME/GAL, RORB/GABGR1, RORB/RPRM, and RORB/ PCP4 [Ex3, Ex4/5, Ex6, and Ex7]), layer 5b PCP4/ROBO3 (Ex8), layers 5/6 NFIA/THEMIS (Ex10), layer 6 THEMIS/NR4A2/ NTNG2 (Ex11) and FEZF2/SYT6 (Ex12), and deeper layer 6b FEZF2/SEMA3D/CTGF (Ex13) cells. Inhibitory subtypes included two major classes with developmental origins in the medial (LHX6) and caudal (ADARB2) ganglionic eminences (MGE and CGE). LHX6 cells consisted of PVALB and somatostatin (SST) subtypes. A distinct PVALB cluster characterized by high expression of GAD1, low expression of GAD2, and expression of SCUBE3 defined putative chandelier cells (Hodge et al., 2019). ADARB2 cells included LAMP5/KIT cells (split into two clusters by expression of CXCL14) and a highly heterogeneous VIP/ CALB2 cluster. The proportion of inhibitory cells was 26.6%. Thus, all major neuronal subtypes were identified in BA9 from Braak VI AD patients, despite neuronal loss in this region throughout disease progression (Bussie` re et al., 2003b; Frisoni et al., 2010; Serrano-Pozo et al., 2011). 

Unsupervised clustering of the NFT-bearing (AT8<sup>+</sup> ) dataset using the same pipeline showed clusters corresponding to cell types and technical covariates. Multiple canonical correlation analysis (multiCCA) (Butler et al., 2018) enhanced cell identitybased clustering and removed clusters originating from individual samples. We annotated 8 excitatory and 2 inhibitory clusters (94% and 3.2% of total cells, respectively) (Figure 2C). The excitatory clusters were less distinct, likely resulting from cell state variation associated with tau pathology. Some excitatory sub- 

types were not identified, likely due to the small number of cells in those subtypes. 

To obtain a census of neuronal subtypes exhibiting NFTs, we integrated the AT8<sup>+</sup> and AT8<sup>�</sup> datasets using multiCCA (Figures 2D–2F). We annotated the same 17 neuronal subtypes as in the AT8<sup>�</sup> dataset (Figures 2E and 2F). Clustering was not driven by particular samples, as all eight donors contributed cells evenly (Figure 2G). The results were consistent across clustering algorithms and robust to clustering parameter variation (Figure S3). We counted the number of AT8<sup>+</sup> and AT8<sup>�</sup> somas within each cluster (Figures 2H and 2I; Table S2) and normalized the cell counts to NFT density by tissue section (Figure 2A). The proportion of AT8<sup>+</sup> neurons ranged from 1.0% to 11.7% for excitatory and 0.5%–6.8% for inhibitory subtypes (Figure 2I). The subtypes with the highest NFT proportion were layers 2–4 CUX2 (Ex1 and Ex2; 11.7% and 10.5%, respectively) and layer 5 RORB/PCP4 (Ex7; 10.6%). Notably, layer 5 was heterogeneous and contained highly susceptible (Ex7) and less susceptible (RORB/GABGR1 [Ex4/5] and RORB/RPRM [Ex6]; 3.6% and 5.2%, respectively) subtypes (Figures 2I, 3B, and 3D). Layer 6 was largely spared, although a deep layer 6b subpopulation showed intermediate proportions of NFTs (Ex11; 5.6%). Most inhibitory neurons were spared (overall 1.9%), except for chandelier cells (In2; 6.8%) (Figure 2I). 

To validate markers for susceptible neuronal subtypes, we used histological sections from the same tissue blocks (Figure 3). Combined IHC for AT8 and ISH for SLC17A7 and GAD1 showed proportions of NFTs in excitatory (11.59% ± 3.7%) and inhibitory neurons (0.95% ± 0.41%) similar to those in our transcriptome analysis (Figures 3A and 3F). Layer 2–3 neurons expressing CUX2 and either LAMP5 (Ex1) or COL5A2 (Ex2) showed high NFT proportions (10.64% ± 4.2%; Figures 3C and 3F). Layer 5 neurons expressing PCP4, including RORB/PCP4 (Ex7) and layer 5b PCP4/ROBO3 (Ex8) neurons, were susceptible (12.24% ± 4.2% and 5.70% ± 2.53%, respectively; Figures 3D and 3F). The layer 6 NR4A2/NTNG2 (Ex11) subtype was largely spared (0.5% ± 0.3%; Figures 3E and 3F). NFT proportions obtained by histology were consistent with those in our transcriptome analysis (Figures 2I and 3F), except for the PCP4/ROBO3 cluster (9.6% versus 5.7%), likely due to the low number of ROBO3 transcripts detected by RNAscope ISH. Thus, various subpopulations of excitatory and inhibitory neurons demonstrate markedly different susceptibilities to NFT formation. This specificity can be resolved via single-soma transcriptomics. 

###### Signatures of NFT susceptibility within and across excitatory neuronal subtypes 

To define shared and cell-type-specific molecular signatures of NFT susceptibility, we performed a two-step differential gene expression (DGE) analysis, first between NFT-bearing and NFTfreeneuronswithineachsubtypeandthencomparingdifferentially 

> (G) Bar plots illustrating the fraction of somas derived from each donor per cluster (normalized to sample size). 

> (H) t-SNE plot highlighting the relative contributions of AT8<sup>�</sup> and AT8<sup>+</sup> somas to each cluster. 

> (I) Bar plots showing the percentages of AT8<sup>�</sup> and AT8<sup>+</sup> somas per cluster. Data are represented as mean ± SEM. The column adjacent to the bar plots shows the predicted percentages of AT8<sup>+</sup> neurons in histological sections for each subtype (percentage of AT8<sup>+</sup> somas per cluster normalized to total somas obtained in clustering analysis divided by percentage of NFT-bearing neurons obtained in histological sections from the same donor in A). See also Figures S3 and S4 and Table S2. 

Neuron 110, 2929–2948, September 21, 2022 2933 



<!-- Start of picture text -->
ll<br>i ° Ce °ress<br><!-- End of picture text -->

##### Neuron NeuroResource 



<!-- Start of picture text -->
A B<br>E Nisst ATB NeuN sic77a7____ExcitatorySLCITAT/ATS, vs.  GADI/ATSInhibitory a ere vert, es @ ATEse RISSOISISISISOFOSoe.> ne oFaoes><br>a x a Layers 23 oe<br>i s oe, : ‘ | cousaz<br><!-- End of picture text -->



<!-- Start of picture text -->
><br>1 oH<br>aR<br>—<br><!-- End of picture text -->



<!-- Start of picture text -->
-<br>cial<br>kee Zaye,<br><!-- End of picture text -->



<!-- Start of picture text -->
* =<br>*<br><!-- End of picture text -->



<!-- Start of picture text -->
4<br><!-- End of picture text -->



<!-- Start of picture text -->
ry<br><!-- End of picture text -->



<!-- Start of picture text -->
~ine<br><!-- End of picture text -->



<!-- Start of picture text -->
C<br><!-- End of picture text -->



<!-- Start of picture text -->
= CUX2/LAMP5_ CUX2/COL5A2<br>t Exit x2 gn<br><!-- End of picture text -->



<!-- Start of picture text -->
4<br><!-- End of picture text -->



<!-- Start of picture text -->
Weyer!<br>gn<br>Fy Z<br><!-- End of picture text -->



<!-- Start of picture text -->
cuxe<br>ey<br><!-- End of picture text -->



<!-- Start of picture text -->
SERPINE2<br>.<br>a><br><!-- End of picture text -->



<!-- Start of picture text -->
3<br>a<br><!-- End of picture text -->



<!-- Start of picture text -->
‘<br>“3<br>“3<br><!-- End of picture text -->



<!-- Start of picture text -->
’<br><!-- End of picture text -->



<!-- Start of picture text -->
wb | | @<br><!-- End of picture text -->





<!-- Start of picture text -->
” Layer 3<br>A<br>la<br>er<br><!-- End of picture text -->



<!-- Start of picture text -->
py<br>é<br><!-- End of picture text -->



<!-- Start of picture text -->
~ e<br><!-- End of picture text -->



<!-- Start of picture text -->
eae<br><!-- End of picture text -->



<!-- Start of picture text -->
Ex2<br>eo.<br><!-- End of picture text -->









<!-- Start of picture text -->
D<br><!-- End of picture text -->



<!-- Start of picture text -->
Layer 5 susceptibility<br>Rorsala pucHt GAL RORB/GAL___RORB/GABRG1__RORE/RPRM E __-________bayerGresistance__<br>ey. (aES otNES Ex3 hye<5 Ex4l5][ i Ex6 | NRAAZ 5 ExttNR4A2/NTNG2ye<br>a2 oom Made. | Ee peared. me ) : Pf og Oe<br>GABRG1 RPRM Popa RORB/PCP4 _ PCP4/ROBO3 PCPA/ATS. SNine2 6 esaoNOINTNGZI TNC TS<br>aN eea ae) ExT) | Ex8 ‘ 3<br>be . Ba Tm 200m<br>RoB03 Trac : ae < oom ATS colocalization<br>ay \ POPA/ROBOSATS F arsed<br>ee ee ‘ aNy cook s<br>oy eS : ‘ ** > o CX.<br>" - PCr,<br>i LS PCP4/ROBO3 Sm<br>a ‘200 bane 20um NR4A2/NTNG2 &<br><!-- End of picture text -->

Figure 3. Histological validation of vulnerable excitatory neuronal subtypes 

(A) Nissl, AT8 and NeuN IHC, and SLC17A7 ISH provide anatomical reference. Double fluorescent AT8 IHC (blue) and ISH (white) stains illustrate susceptibility of excitatory (SLC17A7) and resistance of inhibitory (GAD1) neurons. Arrowheads point to neurons with NFTs. (B) t-SNE and violin plots highlight marker genes for excitatory neuronal subtypes and their laminar distribution. 

(C) Susceptibility of layers 2–3 CUX2 (Ex1 and Ex2) neurons. Feature plots illustrate gradient-like expression of SERPINE2/LAMP5 and COL5A2 within the CUX2 cluster. Double chromogenic ISH illustrates two subpopulations with preferential distributions in superficial (CUX2/LAMP5<sup>+</sup> ; Ex1) or deep (CUX2/COL5A2<sup>+</sup> ; Ex2) layers 2–3. Arrows point to double-positive cells. Double fluorescent AT8 IHC and CUX2 ISH illustrate CUX2<sup>+</sup> neurons with NFTs. (D) Susceptibility of layer 5 RORB/PCP4 (Ex7) and layer 5b PCP4/ROBO3 (Ex8). Feature plots illustrate a heterogeneous RORB population comprised of RORB/ PLCH1/GAL (Ex3), RORB/GABRG1 (Ex4/5), RORB/RPRM (Ex6), and RORB/PCP4 (Ex7) clusters, and a RORB<sup>�</sup> , PCP4/ROBO3/HTR2C cluster (Ex8). Double chromogenic ISH for RORB and either GAL, GABRG1, RPRM, or PCP4 confirmed distinct neuronal populations within layers 4–5. Double chromogenic ISH for PCP4 and ROBO3 illustrates small PCP4/ROBO3<sup>+</sup> neuronal bodies in layer 5b (arrows). Fluorescent staining for AT8 and either PCP4 or PCP4 and ROBO3 illustrates neurons with NFTs. 

(E) Resistance of layer 6 NR4A2/NTNG2 (Ex11). Double chromogenic and triple fluorescent staining illustrate AT8<sup>�</sup> , NR4A2/NTNG2<sup>+</sup> neurons. (F) Bar plot showing the frequency of NFTs in cells expressing SLC17A7 (11.59% ± 3.7%), GAD1 (0.95% ± 0.41%), CUX2 (10.64% ± 4.2%), PCP4 (12.24% ± 4.2%), PCP4/ROBO3 (5.70% ± 2.53%), and NR4A2/NTNG2 (0.5% ± 0.3%). Error bars indicate SD. 

2934 Neuron 110, 2929–2948, September 21, 2022 

##### Neuron NeuroResource 

# **ll** © Ce ress <mark>i</mark> 



<!-- Start of picture text -->
A B<br>Up - vs . downregulation Ext Ex2 Ex3 Ex7 Exo<br>MlU preg. (sewy ve) nour bascial atest<br>soo Imi Do wrre. eagil<br>EEE LERRES a ® ae ° Ae<br>logFC<br>C Shared vs . cel l- type - specific D m ae<br>im pyc tg ges<br>RS loge Ld >fPP PRNP S 5 ao oyb a! ean Sis Pa ft ta<br>fu /CANX rer oS # rs oe sss<br>ri [NCA SIS SESEER ESESESEESL 8 8<br>Sana ©<br>— enor Be =" aa ]<br>i ENC A ee f oe gee oe<br>i oyna =|. 2<br>i Acre Meee O U“<br>“4 PAM SPF PSEFE PFE SEES CPE EE<br>Ju4 HS6ST3sa,<br>mdi ee eyta E REST G A BPA<br>a METS (Shared: Ex1, Ex2, Ex3, Ex7, Ex10) (Cell-type-specific: Ex3)<br>i — Ate e008: aregrey_tegre<br>u 44} = StaveScar @poscio 3 SM poor por<br>See poore a Crocr<br>4 | AasATP1B1 news Yuet YMEILTSH 9gcKAPs congaINCENP gues PoKSBY sein<br>== \ [eae na pni nn, SSO me EET / low 28"<br>UA \mar Oe og<br>— SWPHOSPHE ag,We’ REST wt arn iN, THSeerePES$e Suara *<br>i§if IN eecrggjurnemg eCaediggegeotSe ater”ne™ gO eeeacocn abe phe<br>| MP geeras catig as on geet Fe as on<br>y enn 3 uct 2<br>| nae<br>Ex3 Ex10 Ex2 Ex1 Ex7 Fer”one© cone Ye enuepLoos<br>i ee “ .<br><!-- End of picture text -->

Figure 4. Transcriptomic signatures of tau pathology within and across neuronal subtypes 

(A) Total numbers of upregulated and downregulated genes between neurons with and without NFTs. 

(B) Volcano plots of DE genes for five excitatory subtypes with high NFT proportions. Dots represent genes (green, upregulated; magenta, downregulated). Dashed lines indicate significance thresholds (log-fold change < 0.1 or > 0.1; adjusted p value < 0.05; for genes detected in ≥20% of cells in at least one condition; MAST test). Top 10 DE genes are displayed. 

(C) Heatmap and hierarchical clustering of DE genes highlighting shared and cell-type-specific upregulated and downregulated genes. Input lists of genes were truncated to match the cell type with the smallest number of DE genes. The genes listed include shared DE genes with the highest log-fold change values. (D) Box plots showing median expression values of HSP90AA1, APP, PRNP, and the epigenetic repressor MPHOSPH8 in neurons with and without NFTs in each cluster. *p < 0.05 (MAST test); n.s., not significant. 

(E) REST and GABPA transcriptional regulatory networks (color code: cyan, genes coregulated and coexpressed based on our single-cell data and/or ROSMAP datasets; red, genes coregulated, coexpressed, and differentially expressed in neurons with NFTs). See also Figure S5 and Tables S2 and S3. 

expressed (DE) genes across subtypes. Using the model-based analysis of single-cell transcriptomics (MAST) generalized linear model (Finak et al., 2015) for DGE analysis within each subtype, we identified 692–978 DE genes in clusters with high cell numbers and NFT proportions (Ex1, Ex2, Ex3, Ex7, and Ex10) and 55–186 DE genes in the smaller clusters (Figures 4A and 4B; Table S2) (MAST test; adjusted p value < 0.05; log-fold change > 0.1; detection in ≥20% of cells). Most DE genes were upregulated in NFT- 

bearing neurons (�66%–84% upregulated in Ex1, Ex2, Ex7, and Ex10), except inclusterEx3(�39% upregulated). Thiswidespread transcriptional upregulation is consistent with previous work showing an association between hyperphosphorylated tau and chromatinremodeling(Frostetal.,2014; Kleinetal.,2019).Overall, NFT-associated transcriptomic changes were robust to the subsampling of a subset of donors, as assessed by the rank-rank hypergeometric overlap (RRHO) test (Figure S4). 

Neuron 110, 2929–2948, September 21, 2022 2935 

**ll** 

NeuroResource 

We then performed hierarchical clustering of DE genes across neuronal subtypes to identify cell-type-specific and shared changes (Figure 4C). We focused on five excitatory clusters with the highest cell numbers and NFT proportions (Ex1, Ex2, Ex3, Ex7, and Ex10) to avoid underestimating the extent of shared changes. Although many gene expression changes were subtype specific, this approach distinguished 124 DE genes (102 upregulated; 22 downregulated) altered across all five clusters and 163 genes upregulated in all clusters except Ex3 (Figure 4C). Upregulated genes with the highest fold changes included genes encoding synaptic proteins (i.e., CALM1, ATP1B1, GRIN2B, CDK5R1, SYT4, CANX, and RTN4) and cytoskeletal proteins and microtubule dynamics regulators (i.e., ACTG1, TUBB2A, PLPPR4, MAP1A, ENC1, and STMN2). Other commonly upregulated genes included the immediate early gene JUN, the integrated stress response transcription factor (TF) ATF4, the gene encoding the heat-shock protein and chaperone Hsp90 (HSP90AA1), the gene encoding the lysosomal protein prosaposin (PSAP), and the iron homeostasisassociated genes FTL and FTH1 (Figure 4C). Notably, APP, which encodes Ab precursor protein, was upregulated in neurons with NFTs in most clusters but not in Ex3. Similar changes were observed for the prion protein-coding gene (PRNP; Figure 4D), whose product acts as a receptor for soluble Ab oligomers (Laure´ n et al., 2009). 

To investigate the gene-regulatory networks underlying shared and cell-type-specific responses associated with tau, we performed TF-binding site enrichment analysis and generated TF regulatory networks integrating neuronal-specific ENCODE ChIP-seq data and consensus coexpression networks in AD (Mostafavi et al., 2018). Among the TF networks shared across neuronal subtypes was REST, a key regulator of neuronal differentiation and excitability previously implicated in aging and AD (Lu et al., 2014; Zullo et al., 2019). Cluster Ex3 had a unique set of TF networks including GABPA, a TF involved in nuclear regulation of mitochondrial function (Figures 4E and S5; Table S3; Yang et al., 2014). Together, our DGE and gene-regulatory network analyses identified shared and cell-type-specific molecular signatures associated with tau pathology across neuronal subtypes. 

###### Shared versus cell-type-specific pathways associated with tau pathology 

To visualize shared and cell-type-specific pathways associated with NFTs, we used functional enrichment analysis (Reimand et al., 2019; Figure 5A). First, we generated a ranked list of statistically significant gene ontology (GO) terms enriched in NFTbearing neurons for each cell type using g:Profiler (Figure 5B). Then, we integrated results from five highly susceptible clusters (Ex1, Ex2, Ex3, Ex7, and Ex10) into a single network using Cytoscape with EnrichmentMap. The resulting enrichment map illustrates the pathways enriched in NFT neurons that were celltype-specific or shared across subtypes (Figure 5C) and delineates the gene set associated with each dysregulated pathway (Table S4). The shared pathways with the highest enrichment scores were related to synaptic transmission (Figure 5C; Table S4). Other commonly enriched pathways included calcium homeostasis, microtubule polymerization, axonal remodeling, 

dendritic spine remodeling, microtubule-based transport, and intracellular protein transport. In contrast, glucose metabolism and oxidative phosphorylation were cell-type dependent and particularly enriched in Ex3. Notably, neuronal cell death and apoptosis pathways were shared across cell types but representedonlymodestly,withbothpro-andanti-apoptoticregulators represented. Genes in this category included FAIM2 and MIF (downregulated) and ATF4, BAD, BNIP3, and HIF1A (upregulated). A smaller set of genes involved in mitochondrial membrane permeability transition was upregulated, including BAD, BNIP3, HSPA1A, and genes encoding 14-3-3 phospho-serine/phosphothreonine binding proteins (YWHAE, YWHAH, YWHAG, YWHAZ, and YWHAB) (Figure 5C; Table S4). Collectively, our analysis identified shared and cell-type-specific pathways associated with tau pathology and highlighted the enrichment of synaptic transmission pathways in neurons with NFTs across subtypes. 

###### Dysregulation of synaptic transmission pathways in neurons with NFTs 

To further characterize synaptic transmission pathways in NFTbearing neurons, we used SynGO, a reference for synaptic gene annotations and ontologies (Koopmans et al., 2019). We identified significant enrichment in 24 cellular component and 37 biological process terms (Table S5). By cellular location, the postsynaptic density membrane, presynaptic membrane, and presynaptic active zone were overrepresented. Top-level overrepresented terms included synapse organization, process in the presynapse, and process in the postsynapse, whereas metabolism and transport were underrepresented (Figures 6A and S6). The highest enrichment scores corresponded with the synaptic vesicle cycle (Figures 6A and 6B). The central role of synaptic vesicle cycle dysregulation in AD pathogenesis has also been suggested by previous omics and cellular studies (Canchi et al., 2019; de Wilde et al., 2016; Zhou et al., 2017). 

A total of 227 DE genes in NFT-bearing neurons mapped to SynGO-annotated genes (Table S5). The vast majority were upregulated (�89%–95% in Ex1, Ex2, Ex6, and Ex7), except in Ex3 (�60% downregulated). In total, 17 genes were dysregulated in all 5 clusters, and 46 were dysregulated in 4 of 5 clusters (MAST test; adjusted p value < 0.05; log-fold change > 0.1; detection in ≥20% of cells) (Figures 6C and S6). Of these 227 genes, 15 are AD risk factors (GRIN2B, NRXN3, CTNND2, NRN1, NCS1, CDH13, PTK2B, BCL11A, SHANK2, NRGN, FARP1, VCP, CAMK4, SYNGAP1, and SYNJ1) (Kunkle et al., 2019). Notably, among the commonly upregulated were three genes for biomarkers of neurodegeneration and cognitive decline in AD: NEFL, SNAP25, and SYT1 (Brinkmalm et al., 2014; Davidsson et al., 1996; Mattsson et al., 2017; Figures 6B and S6; Table S5). Other upregulated genes related to the synaptic vesicle cycle included STY4 and STY11, SV2B, and BSN. Several ion channel and membrane potential regulators were commonly upregulated in NFT neurons, including genes for NMDA glutamate receptor subunits (GRIN2B and GRIN2A), GABAA receptor subunits (GABRA1 and GABRG2), Na<sup>+</sup> /K<sup>+</sup> -ATPase subunits (ATP1A3 and ATP2B2), and voltage-gated sodium channel Nav1.6 (SCN8A). Other commonly upregulated genes included NTRK2, encoding neurotrophic receptor tyrosine kinase 2 (TrkB), and NRXN3. No genes were downregulated in all 5 clusters, and only 2 genes 

2936 Neuron 110, 2929–2948, September 21, 2022 

##### Neuron NeuroResource 



<!-- Start of picture text -->
ll<br>@ Ce ress i<br><!-- End of picture text -->



<!-- Start of picture text -->
A<br>ext Ba, 53 ex exto<br>BA dA ba dA bo<br>DE genesNZ DE genes.NZ -—«DEgenes.NZ «(DE genesNZ «DE genes,“s @ MAST (Differential gene expression)<br>GO gene‘i -s et GO gehe+ -s et GO geni e- set_GOgehe-fi s et GO gent1 -s et € g ; Profiler (GO enrichment analysis)<br>N S ~ ‘ o e Cytoscape+ EnrichmentMap_<br>Functional enrichment map| Microtubule polymerization<br>C<br>B @ Ext (23) dynamicsoN 4<br>4 8 a Ext @ x2 (12-4) Dendritic spine / ashen,<br>P fb.A ase a 72 regvesc em edteduationvansprt in yapse eo remodeing / /BRSZ? \<br>gt of smnoptc posbeny @ x7 (L5) Synaptic A | €89He, |<br>Bi l Md 3 Sintcctondopencontmnacansertanepon |@ Exi0 (L5-6) yynahin oN | ogee |<br>P i teed de 4 taming or manny [@ ex105-6)| ignaling =, one<br>& vanopo song motte ° i" oe A FY<br>e t a l os 24 Ex ° oapay Aa | NY PA \|ery ‘=4 J Axonal<br>e e “1. vesile-mediated vanspor in synapse d - ) 128%)» @\” remodeling<br>P o fa, 2 regulation<br>g? ot srapte pasboty Calcium N °, y<br>BBi e ¥ * 4: Fi synapticsgangcemeneyvescle exocytosis homeostasis l /5 Poeeee?° a} weweeoo tf<br>2 Poidocteaionsyepee -@eoea ee 28a le ey<br>e Bz Ps Y ? 2 4 8 “ 5 es14. ATPuate metabolicestongatonprocess. ema?N\209 \ oe7 # S eae2 6( / Me)\<br>ge “ 5S - RTP syntiescmuped electron anspor vr 46 aN ( ee )<br>R t # fospraton/leton vanspor chan Microtubule-based P 7,°/ °\ \ ee<br>—_—_—_ transport ee tele e \ ~ ~<br>6 1) a Ex7 Pas e | y<br>g B eS ees go Em aar Intracellulartransport, protein | lf ° Apoptosisis<br>Fie 5. neuronjection eencion - \ ad Mitochondrial<br>-eoeoeee SStandibarsborsingmicoutue -Glucose metabolism © @ \\_ & /apoptotic pathway<br>4 h Oxidative phosphoryl ati on ee’ WY<br>gi i 2? a ot Ex7 .i voceo ected onset in sone (hex>  e/aA S ”0%, o® ee ee ore<br>S t s R emarc (Gigs | 2) eg Boe Ye<br>a 4 regulation of yrapti pastty Se ee. Se oo ee eo %e 8% of<br>GO biological processes 5 regulation of neurotensmitr ransport XQ NSX SHPAe*S__-&/  Response@ to ammonium ion<br><!-- End of picture text -->

Figure 5. Shared versus cell-type-specific pathways associated with tau pathology (A) Overview of strategy to identify shared and cell-type-specific pathways overrepresented in the five clusters with the highest cell numbers and NFT proportions. (B) Manhattan plots of GO biological processes enriched in NFT-bearing versus NFT-free neurons for each cluster obtained using g:profiler. Colored circles represent significant terms (thresholds: g:SCS significance < 0.001; GO terms with >50 or <500 genes; capped at terms with a �log10 [padj] > 16). Top 5 nonredundant terms are highlighted. (C) Functional enrichment map. Nodes represent gene sets of GO biological processes; each node is color coded by cluster to illustrate shared and cell-typespecific contributions. Yellow circles delineate constellations of functionally related gene sets. See also Table S4. 

were downregulated in 4 of the 5: RIMS2, encoding a Rab3-interacting protein implicated in synaptic vesicle exocytosis, and PNKD, whose product interacts with RIM proteins (Kaeser et al., 2012; Shen et al., 2015; Figures 6C and S6). 

To histologically validate the upregulation ofsynaptic markers in NFT-bearing neurons, we quantified SNAP25, GABRA1, GRIN2B, and SYT1 transcripts in AT8<sup>+</sup> versus AT8<sup>�</sup> excitatory neurons from the BA9 of four Braak VI AD donors (Figures 6D and 6E). The integrated density of all four synaptic markers was significantly increased in AT8<sup>+</sup> /SLC17A7<sup>+</sup> compared with AT8<sup>�</sup> /SLC17A7<sup>+</sup> layer 2–3 neurons, consistent with the upregulation of these markers in Ex1 and Ex2 (Figure 6F). Thus, our analysis identified a set of commonly dysregulated synaptic genes in neurons with NFTs that included well-established AD biomarkers, highlighting the value of our datasets for discovery. 

###### Uncoupling of NFT and neuronal death susceptibilities in the AD prefrontal cortex 

To analyze transcriptional changes associated with NFTs in the context of AD, we profiled control tissue with no AD pathology 

(BA9; 8 cognitively normal, age-matched donors; 57,534 somas) (Table S1) and integrated the control, NFT-bearing datasets, and NFT-free AD datasets (referred to as non-AD, AD-AT8<sup>+</sup> , and ADAT8<sup>�</sup> ). This approach allowed us to determine whether neuronal subtypes prone to forming NFTs are equally susceptible to death. 

Integration of the non-AD, AD-AT8<sup>+</sup> , and AD-AT8<sup>�</sup> datasets (119,326 somas after QC) identified the same neuronal clusters as in our AD dataset. Additionally, we identified small clusters of putative layer 5b subcortical projection neurons (Ex9; 534 somas) and SST/NPY interneurons (In4; 194 somas). Ex4/5 split into two distinct subclusters (Ex4 and Ex5; Figures 7A and 7B). 

The BA9 shows atrophy and neuronal loss at Braak stage VI (Bussie` re et al., 2003b). To determine susceptibility to death, we obtained the relative fractions of somas within each cluster (13 excitatory and 7 inhibitory) in non-AD versus AD (Figures 7C and 7D). If NFTs were a primary driver of toxicity and death, the neuronal subtypes harboring them (i.e., overall excitatory; particularly Ex1, Ex2, and Ex7) would be relatively reduced at Braak VI. In contrast with the marked differences in 

Neuron 110, 2929–2948, September 21, 2022 2937 



<!-- Start of picture text -->
|<br><!-- End of picture text -->

###### ©@ Ce **ll** > 



<!-- Start of picture text -->
A C<br><!-- End of picture text -->



<!-- Start of picture text -->
& synapse assembly ‘<br>—~ 2<br>My 3> 5.<br>By. “A c °<br>7 maturation<br>M Ci<br>GiYj vestssynapse eycle<br>membrane potential<br> NT receptor levels<br>ACTB, ACTG1, BSN, CANK, COKSR,CLENS, DNAJCE<br>EPStE GIT, NAPB, PPPCB, PRECG, RIMS, SNAP25<br>I [mms [| N?SxN3.NTRKS50,1. CAMK4, PLoS,COKLS, PTK2B,FARPI, STAUI. GRINSA,SYNGAPI,GRMS, NEFL, SvTaNRN I<br> MMIII 5261, CTNND2, EPS15, GIT2, NRXNS, SYN<br> INNNINNIN MIE2002,Pe APP,cir, CLSTNG,WAPB, PRKCG,CRKL, GAP43RIMS2, SNAP2S, Sv2B, SYT 1<br> NNN 475, ACTG1, CANX, DNAJCE, EPS15, PPPICB, SNCA, SYT IT<br> MINI crx, Gapas<br> MEE ap2e1, EPs15<br>[NNN AcTo, GIT, NEF L<br><!-- End of picture text -->

###### **B** 

#### leuron N NeuroResource 



<!-- Start of picture text -->
—<br><!-- End of picture text -->



<!-- Start of picture text -->
i<br>i {<br>1<br>i<br>nq<br>|<br>lis<br>L<br>i<br>t<br>iI<br>i<br>'<br>k<br>i)<br>i<br>t<br><!-- End of picture text -->



<!-- Start of picture text -->
6 PD)<br><!-- End of picture text -->



<!-- Start of picture text -->
Be Ext<br><!-- End of picture text -->



<!-- Start of picture text -->
D E §.gSNAP25 Merge F SNAP25<br>Photobleaching » »ad »» ‘ 5,» of Fy.<br>4 donors g , dot "py ° ia -2 , 2=<br>SNAP25, GABRA1, 4 ° 4s ’ 4 4 al<br>s li Sdeta i nscann i ng i& ng ATSGRIN2B,S“C174 or SYT1 GABRA1* ber ATSGABRA1ATS<br>DAPI : ” "<br><!-- End of picture text -->





<!-- Start of picture text -->
(AT8"<br><!-- End of picture text -->



<!-- Start of picture text -->
Integrated density<br>vs. ATS")<br><!-- End of picture text -->







<!-- Start of picture text -->
v<br><!-- End of picture text -->



<!-- Start of picture text -->
v<br>‘GRIN2B}<br><!-- End of picture text -->





<!-- Start of picture text -->
v<br><!-- End of picture text -->







<!-- Start of picture text -->
v<br><!-- End of picture text -->



<!-- Start of picture text -->
ame<br><!-- End of picture text -->



<!-- Start of picture text -->
GRIN2B)<br><<br><!-- End of picture text -->







<!-- Start of picture text -->
@<br>.<br><!-- End of picture text -->



<!-- Start of picture text -->
tT -<br><!-- End of picture text -->



<!-- Start of picture text -->
°<br>1<br>9<br>w é<br><!-- End of picture text -->



<!-- Start of picture text -->
‘<br><!-- End of picture text -->



<!-- Start of picture text -->
*1<br>(<br><!-- End of picture text -->











<!-- Start of picture text -->
dia<br><!-- End of picture text -->





<!-- Start of picture text -->
< <<br><!-- End of picture text -->



<!-- Start of picture text -->
=<br><!-- End of picture text -->





<!-- Start of picture text -->
SYT1<br>‘<br><!-- End of picture text -->



<!-- Start of picture text -->
.<br><!-- End of picture text -->









<!-- Start of picture text -->
is<br><!-- End of picture text -->











<!-- Start of picture text -->
w<br><!-- End of picture text -->





<!-- Start of picture text -->
ve<br><!-- End of picture text -->



<!-- Start of picture text -->
v<br><!-- End of picture text -->









<!-- Start of picture text -->
—<br><!-- End of picture text -->

Figure 6. Dysregulation of synaptic transmission pathways in NFT-bearing neurons 

(A and B) Enrichment of synaptic transmission pathways in NFT-bearing neurons by Syngo. Sunburst plot illustrates over- and under-represented biological process terms; colors represent enrichment values at 1% FDR. The bar plot highlights top 12 enriched terms and commonly DE genes in NFT-bearing neurons within each term. 

(C) Heatmap and hierarchical clustering of 63 synaptic genes dysregulated across five excitatory subtypes (green, upregulated; magenta, downregulated; MAST test with adjusted p value < 0.05; log-fold change > 0.1; detection in ≥20% of cells). Arrows indicate genes for known biomarkers. 

(legend continued on next page) 

2938 Neuron 110, 2929–2948, September 21, 2022 

**ll** 

###### NeuroResource 

susceptibility to NFTs across neuronal subtypes, we found only minor differences in their susceptibility to death (Figure S7). Because there was a non-statistically significant trend toward a decrease in total excitatory somas relative to total neuronal somas in AD versus non-AD (75.06% ± 3.2% versus 80.13% ± 2.9%; Figure 7D), we analyzed the excitatory and inhibitory populations separately. We found no differences across excitatory subtypes and detected a small but statistically significant increase in the susceptibility of SST interneurons to cell death (In3 and In4; Figure 7D). 

To address susceptibility to death in the BA9 in two independent AD snRNA-seq studies (Leng et al., 2021; Mathys et al., 2019), we reanalyzed all datasets using the MapQuery function in Seurat v4. This tool enables harmonization by using consistent annotations across datasets. We transferred the annotations from our reference dataset (64,792 nuclei and somas; 4 donors; Braak 0-II; Figure S1) to the query datasets: Mathys et al. (44,123 neurons; 48 donors; Braak 0-VI), Leng et al. (23,339 neurons; 7 donors; Braak 0, II and VI), and ours (119,326 neurons; 16 donors; Braak 0-II and VI; Figure 7) and projected the query datasets onto the reference UMAP (Figures S8A and S8B). None of the query datasets showed statistically significant changes in neuronal cell composition as a function of Braak stage, except for a decrease in In3/4 (SST<sup>+</sup> /NPY<sup>+</sup> ) and In6 (LAMP5<sup>+</sup> ) interneurons in high versus low Braak stages in Mathys et al. (Figure S8C), supporting a lack of substantial cell-type-specific neuronal loss in the BA9 of AD patients. 

Overall, our analysis showed that highly susceptible (layers 2– 3 Ex1 and Ex2; layer 5 Ex7) and resistant (layers 4–5 Ex4–Ex6; layers 6 Ex11–Ex13) subtypes to NFT formation were neither more susceptible nor resistant to death. Although interneurons were generally resistant to forming NFTs, they were not spared from death. Chandelier interneurons were relatively susceptible to NFT formation, whereas SST interneurons were most susceptible to death. Our analysis suggests an uncoupling of NFT susceptibility from neuronal death, highlighting the existence of NFT-dependent and NFT-independent mechanisms contributing to neurodegeneration. 

###### NFT-specific versus common AD-associated transcriptome changes 

To distinguish NFT-specific transcriptomic changes from those commonly altered in AD, we performed a three-way DGE analysis between non-AD, AD-AT8<sup>�</sup> , and AD-AT8<sup>+</sup> datasets. First, we compared the number of DE genes between each pair: ADAT8<sup>�</sup> versus non-AD (referred to as Ab-associated), AD-AT8<sup>+</sup> versus non-AD (AD-associated), and AD-AT8<sup>+</sup> versus AD-AT8<sup>–</sup> (NFT-associated) (Figure 8A; Table S6). Most Ab-associated DE genes were downregulated (�79%–53%; 276–1,203 DE 

genes in excitatory clusters excluding Ex9; MAST test with adjusted p value < 0.05, log2-fold change > 0.2, detection in ≥20% of cells), consistent with previous studies showing a global transcriptional downregulation in the human AD brain (Wan et al., 2020) and contrasting with the upregulation associated with NFTs (Figures 4A and 8B). Next, we obtained the numbers of upregulated and downregulated genes that were unique or shared between the three comparisons (Figures 8C and 8D; Ex1, Ex2, Ex3, Ex7, and Ex10). We found a high degree of overlap between the three comparisons (55.7%–69.5% of the DE genes) and relatively low numbers of DE genes that were NFT specific (�4%–7%; 54–146 DE genes) or NFT independent (�8%–16%; 145–280 DE genes) (Figures 8C and 8D). Most expression changes in the overlap group occurred in the same direction (�99%), and the log2-fold expression values were greater in association with NFTs (�8%–23% for downregulated genes; �9%–58% for upregulated genes; AD-AT8<sup>+</sup> versus nonAD compared with AD-AT8<sup>�</sup> versus non-AD in Ex1, Ex2, Ex3, Ex7, and Ex10) (Figure 8E; Table S6). 

To visualize Ab-associated, NFT-associated, and AD-associated pathways, we generated functional enrichment maps (Ex1, Ex2, Ex3, Ex7, and Ex10; Figure 8F; Table S7). As expected, most enriched pathways were shared between all three groups. These included pathways related to the synapse (synaptic transmission, synapse assembly, calcium homeostasis, and action potential regulation), the cytoskeleton (microtubule dynamics, axonal remodeling, and microtubule-based transport), transport (intracellular protein transport and protein targeting to the membrane), and metabolism (oxidative phosphorylation and ATP synthesis). In contrast, pathways identified exclusively as NFT-associated or Ab-associated were underrepresented. Notably, RNA splicing was underrepresented in the NFT-associated category. This pathway included the spliceosomal complex and nuclear speck genes PDCD7, HNRNPU, FUS, SRSF10, SRRM2, RBM5, and SNU13 (Figure 8G; Table S7). Autophagy pathways were enriched in association with AD and with NFTs and included macroautophagy and regulation of autophagy by lysosomal pH (e.g., BNIP3, IRS2, UBB, UBC, TSC1, TSC2, RHEB, CAMKK2, PIK3C3, and MAPK1). Correspondingly, we found an increase in SQSTM1/p62 protein expression in AT8<sup>+</sup> versus AT8<sup>–</sup> FACS-sorted neuronal somas (Figure S9D), as previously reported in postmortem sections from AD patients (Piras et al., 2016). Neuronal death and neurodegeneration were also overrepresented in association with both AD and NFTs. This complex category included master regulators of neuronal survival, the stress response, and apoptosis: UBB, encoding ubiquitin (upregulated in AD); BAD, encoding Bcl-2 agonist of cell death protein (upregulated in AD and NFT-bearing); and JUN and ATF4 (upregulated in NFT-bearing) (Figure 8G; Table S7). 

(D) Experimental design to validate upregulation of synaptic markers in AT8<sup>+</sup> excitatory neurons. Representative section illustrates AT8 and GRIN2B colocalization in layers 2–3 SLC17A7<sup>+</sup> neurons (arrowheads). 

> (E) Representative double fluorescent ISH staining for SLC17A7 and either SNAP25, GABRA1, GRIN2B, or SYT1 in AT8<sup>+</sup> neurons (arrowheads). 

> (F) Quantification of integrated density (IntDen) of SNAP25, GABRA1, GRIN2B, or SYT1 in AT8<sup>+</sup> versus AT8<sup>�</sup> excitatory neurons. Average expression in AT8<sup>+</sup> versus AT8<sup>�</sup> neurons for each donor was significantly increased for 3 of the 4 markers (paired t test; n = 4 donors; p = 0.11 [SNAP25], p = 0.05 [GABRA1], p = 0.02 [GRIN2B], and p = 0.04 [SYT1]). After fitting a linear mixed model to predict IntDen with AT8, using the donor as a random effect, the effect of AT8 was statistically significant and positive (p < 0.001) for all markers. 

See also Figure S6 and Table S5. 

Neuron 110, 2929–2948, September 21, 2022 2939 



<!-- Start of picture text -->
ll<br>| @ Ce >ress<br><!-- End of picture text -->

#### Neuron NeuroResource 



<!-- Start of picture text -->
A B Excitatory subset Inhibitory subset<br>NowaD AD BoeGa a @ine ;<br>* 2: J A @ al<br>‘ ATS” ATS" By 4 Sesh<br>| A 4 {& rt o m ne —_ Beya aoe:<br>MultidatasetVos integration Ee+7Ext e . e aLane)Yr ee T h e<br>1st clustering ma g es tse<br>ae< * Bateag s lele: se+Ig": : iiae mleess sore<br>ow tr me moss ee 7<br>4 ewissat ans le|: er . 32se messyee- e o.re TEse<br>Inhibitory.Sunset Excitator Serexzusleaa}e + orm See . leex ZK ert&<br>beet” ee . — ota<br>Re<br>C Excitatory Inhibitory @ron a n<br>byentsect er reae. eere Sh@a0- o 4reT8<br>: SSF yey en<br>a)aeZ igo bs ma n o pms Ws.ard te n a<br>exto % ve e @ aS a b a<br>8. ett Pee + Ap a Te" +; ap a re’<br>9 ¢ a 0<br>{ umo ero t<br>ver _, ' |S  \ hk I<br>SIP FEES PAIL SLSE OF OPE ES<br>D Relative susceptibility to NFT<br>ee Excitatory — /ija p. a re- Inhibitory eee<br>10) Fo SSa p a re —1o , 8 te ia l<br>g 5 WB susceptible, es<br>5 B ow a BB  resist 2<br>E08 5 gos E M<br>3 a un s FT :<br>52>8<br>é 3B ow Sea n w at e nsa . Bo3 s tee eee 02<br>5 5 e 25 ns.<br>2 02 S oo B oe . a 5 3 P a ne<br>3 5 sere Bins , G uia Bo 2 So x Se e<br>& igB 005: 7 nns, eeeSt e B: gig nsns.<br>o Se rt E FIPPISSPESESSE SPPFCSS LAP ns Sheree £ASNaas é "OKOSe KEES<br><!-- End of picture text -->



<!-- Start of picture text -->
Relatto ive susceptibility to dea th i — no mA D<br>0 n a) ng Excitatory an e<br>ns8 BM  Siscorinle<br>os g=) | I]<br>2 : y ns.n ns.<br>06 Bo ws I n<br>& ns.<br>8 " 4<br>ol Gor] RIN ns..8 ns<br>3 as. nm<br>Hy a<br>i 3 an s.| fo ol<br>00 &oo " B<br>o e SPEFPIFF SPE SEES<br><!-- End of picture text -->



<!-- Start of picture text -->
28) n g. Inhibitory<br>2Pin ag<br>E ™<br>Fi 2 ns.a<br>= o<br>3 iS<br>4<br>ns B°) 8 e ons .<br>in g fa l n m<br>2 e<br>& n *<br>& oo a<br>PMO FEES<br><!-- End of picture text -->

(legend on next page) 

2940 Neuron 110, 2929–2948, September 21, 2022 

**ll** 

###### NeuroResource 

Notably, ATF4, the main effector of the integrated stress response, a common adaptive pathway for restoring cellular homeostasis (Pakos-Zebrucka et al., 2016), was highly upregulated in association with NFTs. We validated this finding using RNAscope ISH in histological sections (Figures S9A–S9C). Collectively, our analysis highlighted dysregulated genes and pathways enriched in an NFT-associated and NFT-independent manner in the AD brain. 

###### DISCUSSION 

Despite evidence linking tau pathology to histological and neuroimaging features of neurodegeneration in AD (Bejanin et al., 2017; Braak and Del Tredici, 2015; Franzmeier et al., 2019; Hanseeuw et al., 2019; Jack et al., 2018; Nelson et al., 2012; Scho¨ ll et al., 2016; Schwarz et al., 2016), the molecular signatures that distinguish between aggregation-prone and aggregation-resistant cell states remain undetermined. To address this, we developed procedures for the unbiased, high-throughput profiling of NFT-bearing neurons from fresh-frozen human brain. 

A caveat of our method is the disruption of cell membranes by freeze-thawing, which results in the loss of most cytoplasmic transcripts. Our analysis comparing nuclear and soma FACSsorted populations showed highly similar total gene and UMI content in both conditions; however, 50%–80% of transcripts are estimated to be cytoplasmic (Bakken et al., 2018; Grindberg et al., 2013). Variable cytoplasmic amounts may introduce bias in transcript quantification and/or cell recovery. To reduce this variability, we compared NFT-bearing and NFT-free somas processed in parallel from the same tissue sample. This strategy also reduced potential confounding effects from patients’ genetics, sex, age, comorbidities, medication, and premortem agonal state. The loss of cytoplasmic transcripts did not undermine our method’s ability to discriminate between closely related neuronal subtypes, as shown in previous snRNA-seq studies (Bakken et al., 2018; Lake et al., 2017). The relative abundance of each neuronal subtype was highly similar after sorting somas or nuclei, except for an increase in two relatively rare subtypes (Ex3 and Ex5) in the soma preparations. This selection bias may be explained by technical differences in cell fractionation and/or immunostaining and should be considered particularly when analyzing mixed datasets from both nuclei and somas. Thus, we provide a method for profiling single cells with cytoplasmic protein aggregates. Our method can be applied to other tauopathies such as PSP, corticobasal degeneration, Pick’s disease, primary age-related tauopathy (PART), and chronic traumatic encephalopathy to investigate shared and disease-specific mechanisms of tau-mediated neurodegeneration. 

Previous studies have suggested morphological and molecular features that may underlie selective susceptibility of cortical neuronal subtypes to tau pathology. NFT formation has been associated with larger cell size, low expression of Ca<sup>2+</sup> -binding proteins, sparse myelination, and dysregulation of autophagy and microtubule dynamics (Bussie` re et al., 2003a; Dunckley et al., 2006; Fu et al., 2018; Fu et al., 2019; Roussarie et al., 2020). Here, we demonstrate specificity of NFT formation in 20 neocortical neuronal subtypes. The subtypes with the highest proportions of NFTs included putative cortico-cortical projection neurons in layers 2–3 (Ex1, Ex2; CUX2<sup>+</sup> ) and intratelencephalic projection neurons in layer 5 (Ex7; RORB/PCP4<sup>+</sup> ) (Harris et al., 2019; Harris and Shepherd, 2015; Zeng et al., 2012). Among cortico-thalamic neurons, a population of deep layer 6b neurons (Ex13; FEZF2/CTGF<sup>+</sup> ) that projects to anterior and mediodorsal (i.e., association) thalamic nuclei in rodents (Hoerder-Suabedissen et al., 2018; Zeng et al., 2012) was relatively vulnerable. Combined with previous studies showing the stereotypical distribution pattern of tau pathology and its spread through functionally connected brain regions (Braak and Braak, 1991; Braak and Del Tredici, 2018; Franzmeier et al., 2019; Rub et al., 2016€ ), these results support an association between tau pathology and neural connectivity. As previously suggested, vulnerable circuits may correspond to the default-mode network (Greicius et al., 2004; Raichle et al., 2001; Seeley et al., 2009). 

Our DGE analysis comparing non-AD, AD-AT8<sup>�</sup> , and AD-AT8<sup>+</sup> somas illustrated shared AD and NFT-associated pathways converging on the synapse, supporting the notion of AD as a synaptopathy (de Calignon et al., 2010; de Wilde et al., 2016; Selkoe, 2002; Sheng et al., 2012; Spires-Jones and Hyman, 2014). Although the pathogenic cascade leading to synaptic failure in AD is incompletely understood, APP cleavage products, Ab oligomers, and tau oligomers appear to play key roles (Busche et al., 2019; Moore et al., 2015; Pickett et al., 2019; Puzzo et al., 2017; Zott et al., 2019). We identified APP upregulation in NFT-bearing neurons across excitatory subtypes. APP/Ab is upstream of tau pathology in AD, and duplication of APP causes early-onset AD (Hardy and Selkoe, 2002; Rovelet-Lecrux et al., 2006). Increased APP levels in NFT-bearing neurons may contribute to changes in gene expression via the APP intracellular domain (AICD), an APP cleavage product that translocates to the nucleus and acts as a transcriptional regulator (Cao and Sudhof,€ 2001). NFT-bearing neurons may alsomodulate their response toextracellular, soluble Ab through the expression of Ab receptors. Putative cell surface receptors for Ab upregulated in NFT-bearing neurons include PRNP, GRIN2B, GRIN2A, ATP1A3, EPHA4, and PGRMC1 (Fu et al., 2014; Izzo et al., 2014; Laure´n et al., 2009; Ohnishi et al., 2015; Shankar et al., 2007). Thus, our findings support a model 

Figure 7. Uncoupling of NFT and neuronal death susceptibilities in AD (A and B) Integration of non-AD, AD-AT8<sup>�</sup> , and AD-AT8<sup>+</sup> datasets. UMAP plots show unsupervised clustering of excitatory and inhibitory subsets. The three datasets are split and represented side by side to illustrate similar cell compositions of the non-AD and AD-AT8<sup>�</sup> datasets and different cell compositions of the ADAT8<sup>+</sup> dataset. Dot plots (B) depict the expression of marker genes (x axis) within Ex and In clusters (y axis). 

(C) UMAP plots highlighting relative contributions of non-AD, AD-AT8<sup>�</sup> , and AD-AT8<sup>+</sup> somas to each Ex or In cluster. 

(D) Bar plots showing fractions of AD-AT8<sup>+</sup> versus AD-AT8<sup>�</sup> somas (relative susceptibility to exhibit NFTs) and fractions of non-AD versus AD somas (interpreted as relative susceptibility to death). The red and green colors indicate the most susceptible and resistant subtypes (adjusted p values: *p < 0.05, **p < 0.01, ***p < 0.001, and ****p < 0.0001; n.s., not significant; beta regression analysis). Data are represented as mean ± SEM. See also Figures S7 and S8 and Table S6. 

Neuron 110, 2929–2948, September 21, 2022 2941 

**ll** <mark>|</mark> ©@ Ce ress 

Neuron NeuroResource 



<!-- Start of picture text -->
A B C<br>Three - way DGE analysis * # 2 5 Upuy- vs . downreg ulia ated D1 E ge n es Overlap & unique DE genes s[Bo [B eea A t DAT sc va e noA s e"an aDre |<br>200. Ext Ex2 x3 ‘ExT ‘Ext<br>2% Fa 3<br>a 4 ee FS<br>& Poe Z se se te<br>NFT-freeA. ‘ADATEsoeNFT-bearing. A ‘AD 5gea“ OPE PE ESSE ESESS 33: 4 181 a2 437<br>D Ext upreg. 22 Bs "ex? Exto<br>ae Mocs, ek at ae s pete tin deg ;<br>B oshcira cova ih cs 4 Sik o nline aadoe aaee “|: io SLi: RRR A? as l acscosh op c e<br>&3, LEEncoe o olf eR maNAT,m BitesPNR  tcktesaaiIOAN « LTE Eee NE nentEe, ieeBic<br>&<br>oones<br>E 15, Ex2 Overlap DE genes (Ex2; n = 793)<br>Overlap = Bo1 s 2 : 2 8<br>asstataay | atesao 3BoA 08g &8 g35 zsa: agea &3s&s8<br>§ 00<br>B 0 3 z Fs<br>8 -0 6 7<br>associated 1a 25<br>F<br>Lysosomal Ex2 Ext0<br>ranspor = ge RNA <r. -<br>Sy ti Translationet ~_/ate\.a° ®) esre ” Aatoniean \(Spa) *>) cett death (2)\Se! rxidat<br>transmission ga EN 6X prt, preehiSin<br>WAN YD Membrane \tanoarine Synapt i c ~~"& (© « \ anspor<br>catum 18 sat (Ba g s ome transmission | f+ aSeatac<br>vobtnas [fetal et ) Ee Prientransport ‘Synapse sett LF * (eo *)<br>cat deat-(_ 9 SE igrewee 7 Pn xlzton apprrocessnn ha “ aie SN Endocytosis<br>synapse ay, W ane, »)-= Protein localization Cognition / / @ Pfgees B F1p Calcium homeostasis<br>_/ Sa te 6, OB nance Microtubule agit seeassrered s)-Prosnorrain<br>assombiy~|\ P ealseprocessing° dynamics)y ugh——g\| 5L OOEe e fsan o Oye R| *)Tatalnanceorctcin ocation<br>‘Axon extension S CS.ey|<Merotubule (EEE Se entre para<br>(ekg eee[7 =e AN<br>Prosi eatin toonJorwe spot n mA o alva r a n exe ns pon-=\on’(+ 9°@ gg_/FvmeigeWalon (0°,\999 ) Mepuane<br>Cogmaintainance vesicePNRNS(¢» EOD! Autophagyeastary)/«° @ ) _Dephosphonation veseerese spliRNAcing>ge(SrSES Lopiauia21axeen etinat l cr ei o lestn Tileee eceee @@@NFT ADAp associatedassociated asociated<br>G RNA splicing Death & Neurodegeneration Autophagy<br>a iH . ee = ee 1 ee eee e e e 5 ee os<br>3 co oo | = no<br>e2 ySo 8 = = i ‘ = = 1%<br>3 ‘er - 10<br>sles<br><!-- End of picture text -->

(legend on next page) 

2942 Neuron 110, 2929–2948, September 21, 2022 

**ll** 

###### NeuroResource 

in which APP upregulation and/or synaptic dysregulation in NFTbearing neurons may contribute to neurodegeneration. 

However, the ultimate role of APP/Ab and tau as drivers of neurodegeneration remain undetermined. Mouse models of AD and tauopathy have provided insight into synergistic and independent pathogenic effects of APP and tau (Busche and Hyman, 2020; Puzzo et al., 2020). Mice with mutations in Mapt exhibit tau pathology resembling aspects of AD. However, in contrast to our human results, these mice show subtle transcriptional changes and downregulation of synaptic genes (Pickett et al., 2019; Sierksma et al., 2020). This discrepancy may be explained by differences in methodology (i.e., profiling of all cells versus comparing AT8<sup>+</sup> and AT8<sup>�</sup> neurons), the cell types exhibiting tau aggregates (i.e., glial and neuronal in tau transgenic models versus neuronal in human AD), or the potential effects of APP/Ab on NFT-bearing neurons in AD. Profiling NFT-bearing neurons in AD versus PART, a primary tauopathy featuring tau aggregates in a similar distribution to AD without amyloid (Crary et al., 2014), could help elucidate the effects and potential synergy of amyloid and tau. 

In contrast to the shared dysregulation of synaptic and stress response genes in NFT-bearing neurons, we found that changes in glucose metabolism and mitochondrial function genes were highly cell-type dependent and particularly enriched in Ex3. This cluster differed in the directionality of changes (mostly downregulated in NFT-bearing), pathway enrichment (i.e., ATP metabolic process, oxidative phosphorylation, and respiratory electron transport chain), and its TF regulatory networks (i.e., GABPA). Intriguingly, this cluster corresponds to a poorly characterized but distinct neuronal subtype in middle cortical layers that expresses RORB and PLCH1 and contains neurons expressing the genes for the neuropeptide galanin (GAL) (Alexandris et al., 2020) and neprilysin or CD10 (MME). Neprilysin is a transmembrane endopeptidase involved in the cleavage of several neuropeptides and a major Ab-degrading enzyme (Farris et al., 2007; Iwata et al., 2001). In neocortex, neprilysin expression has been described in parvalbumin interneurons (Rossier et al., 2015), but its expression by neocortical excitatory neurons was unknown. 

We identified a dissociation between NFT susceptibility and neuronal death in the BA9. Although imaging and histopathological studies have demonstrated the regional co-occurrence of NFTs and neurodegeneration, whether NFTs play toxic and/or neuroprotective roles remains debated (Ittner et al., 2016; Kuchibhotla et al., 2014; Menkes-Caspi et al., 2015; Ossenkoppele et al., 2016; Spires-Jones et al., 2008; Wang and Mandelkow, 

2016). Although we identified notable differences in NFT susceptibility among 20 neuronal subtypes from BA9, we found subtle differences in their susceptibility to death. We replicated this result by re-analyzing two independent snRNA-seq datasets from the same brain region (Leng et al., 2021; Mathys et al., 2019). Other regions, including the entorhinal cortex and hippocampal CA1, undergo early and substantial neuronal loss (Go´ - mez-Isla et al., 1996). Leng et al. showed the early selective vulnerability of RORB<sup>+</sup> excitatory neurons in Braak II versus Braak 0 caudal entorhinal cortex. Thus, different brain regions may possess different patterns of vulnerability. Large-scale multi-region and multi-stage single-cell studies are needed to characterize selective vulnerability in greater detail. 

Our BA9 results suggest that NFTs may represent cell-typespecific responses to cellular and microenvironmental stressors in AD and that these responses are neither fully protective nor deadly to the cells bearing them. NFT-bearing neurons showed altered expression of both pro- and anti-apoptotic genes. Although their ultimate effect on survival remains undetermined, upregulation of ATF4 and other genes involved in the cellular stress response such as APP, JUN, and HSP90AA1 suggests a homeostatic response to cellular injury. This response appears to be insufficient to protect neurons from death in the AD microenvironment, where other factors such as neuroinflammation, hyperexcitable circuits, and vascular pathology (Arboleda-Velasquez et al., 2019; Chen et al., 2020; De Strooper and Karran, 2016; Merlini et al., 2021; Palop and Mucke, 2016) may critically impact neuronal function and survival. Although we cannot distinguish drivers of degeneration from compensatory responses, our datasets provide a resource for exploring taudependent and -independent pathogenic mechanisms and serve as a platform for discovery. 

###### STAR+METHODS 

Detailed methods are provided in the online version of this paper and include the following: 

|d KEY RESOURCES TABLE|
|---|
|d RESOURCE AVAILABILITY|
|B Lead contact<br>B Materials availability<br>B Data and code availability|
|d EXPERIMENTAL MODEL AND SUBJECT DETAILS|
|B Human samples|



Figure 8. NFT-associated versus AD-associated transcriptomic changes in AD (A) Three-way DGE analysis between non-AD, AD-AT8<sup>�</sup> , and AD-AT8<sup>+</sup> datasets; colors represent DGE between each pair. (B) Bar chart showing the total number of upregulated and downregulated genes for each comparison within each excitatory subtype. (C) Venn diagrams showing the number of overlapping and unique DE genes for each comparison in five excitatory subtypes susceptible to tau aggregation. (D) Scatter plots illustrating the distribution of upregulated and downregulated genes. (E) Bar plot showing average log2-fold change values for overlap genes in a representative vulnerable subtype (Ex2). Each bar represents a DE gene (n = 793). The bars are overlaid (orange, AD-AT8<sup>�</sup> versus non-AD; green, AD-AT8<sup>+</sup> versus non-AD) to demonstrate the directionality and log2-fold change per gene for the two comparisons. Only the 11 genes named in the figure were dysregulated in opposite directions. (F) Functional enrichment maps illustrating Ab-associated, NFT-associated, and AD-associated terms. Nodes represent gene sets of GO biological processes. Gray circles delineate constellations of functionally related gene sets. (G) Heatmaps of DE genes within the RNA splicing, death, and autophagy pathways highlighting Ab-associated, NFT-associated, and AD-associated genes (green, upregulated; magenta, downregulated; MAST test with adjusted p value < 0.05; log2-fold change > 0.1; detection in ≥20% of cells). See also Figure S9 and Table S7. 

Neuron 110, 2929–2948, September 21, 2022 2943 

**ll** 

###### NeuroResource 

###### d METHOD DETAILS 

   - B Isolation of individual somas with tau aggregates from frozen human brains 

   - B FACS of somas with and without NFTs 

   - B Western blotting of FACS-sorted somas 

   - B Single-soma RNA-sequencing 

   - B Analysis of the AT8<sup>�</sup> , AT8<sup>+</sup> , and combined AT8<sup>�</sup> and AT8<sup>+</sup> datasets 

   - B Analysis of the non-AD, AD-AT8<sup>�</sup> and AD-AT8<sup>+</sup> datasets 

   - B Single-cell reference mapping and annotation of published datasets 

   - B Statistical analysis of NFT and cell death susceptibility 

   - B DGE analysis 

   - B TFBS analysis 

   - B TF regulatory networks 

   - B GO enrichment analysis 

   - B Histological validation in human brain tissue 

- d QUANTIFICATION AND STATISTICAL ANALYSIS 

- d ADDITIONAL RESOURCES 

###### SUPPLEMENTAL INFORMATION 

Supplemental information can be found online at https://doi.org/10.1016/j. neuron.2022.06.021. 

###### ACKNOWLEDGMENTS 

Human tissue was obtained from UCLA-Easton Center, NIH Neurobiobank (Sepulveda repository, Los Angeles, CA, and Mount Sinai, New York, NY), and the Stanford Alzheimer Disease Research Center (NIH/NIA P30 AG066515) with assistance from Abel Nunez, Spencer Tung, and Kazu Williams. FACS was performed at the UCLA Jonsson Comprehensive Cancer Center Flow Cytometry Core Facility. 10x Genomics and sequencing was performed at the UCLA Technology Center for Genomics & Bioinformatics. This work was supported by grants from NIH/NIA (R01AG059848), BrightFocus (A20173465), Alzheimer’s Association (AARG-17-528298), and Chan Zuckerberg Initiative (Ben Barres Early Career Acceleration Award; grant ID 199150) to I.C., American Federation for Aging Research (AFA-5550485) to V.S., a gift from David and Diane Steffy to W.E.L. and I.C., and UCI MCSB graduate program to S.M. 

###### AUTHOR CONTRIBUTIONS 

Conceptualization, I.C. and M.O.-G.; methodology, M.O.-G. and I.C.; investigation, M.O.-G., I.C., Y.-Q.X., and Y.D.; validation, J.P., J.O., A.E.M., T.S., and D.W.; formal analysis, M.O.-G., I.C., S.U.M., W.T., S.M., Z.H., R.K., T.A., and D.W.; writing – original draft, I.C., M.O.-G., J.P., and S.U.M.; writing – review & editing, I.C. and J.O.; funding acquisition, I.C., V.S., and W.E.L.; supervision, I.C., V.S., and W.E.L. 

###### DECLARATION OF INTERESTS 

The authors declare no competing interests. 

Received: May 24, 2021 Revised: March 8, 2022 Accepted: June 27, 2022 Published: July 25, 2022 

###### REFERENCES 

Alexandris, A.S., Walker, L., Liu, A.K.L., McAleese, K.E., Johnson, M., Pearce, R.K.B., Gentleman, S.M., and Attems, J. (2020). Cholinergic deficits and gala- 

ninergic hyperinnervation of the nucleus basalis of Meynert in Alzheimer’s disease and Lewy body disorders. Neuropathol. Appl. Neurobiol. 46, 264–278. https://doi.org/10.1111/nan.12577. 

Arboleda-Velasquez, J.F., Lopera, F., O’Hare, M., Delgado-Tirado, S., Marino, C., Chmielewska, N., Saez-Torres, K.L., Amarnani, D., Schultz, A.P., Sperling, R.A., et al. (2019). Resistance to autosomal dominant Alzheimer’s disease in an APOE3 Christchurch homozygote: A case report. Nat. Med. 25, 1680–1683. https://doi.org/10.1038/s41591-019-0611-3. 

Bailey, T.L., and Elkan, C. (1994). Fitting a mixture model by expectation maximization to discover motifs in biopolymers. Proc. Int. Conf. Intell. Syst. Mol. Biol. 2, 28–36. 

Bakken, T.E., Hodge, R.D., Miller, J.A., Yao, Z., Nguyen, T.N., Aevermann, B., Barkan, E., Bertagnolli, D., Casper, T., Dee, N., et al. (2018). Single-nucleus and single-cell transcriptomes compared in matched cortical cell types. PLoS One 13, e0209648. https://doi.org/10.1371/journal.pone.0209648. 

Ballatore, C., Lee, V.M., and Trojanowski, J.Q. (2007). Tau-mediated neurodegeneration in Alzheimer’s disease and related disorders. Nat. Rev. Neurosci. 8, 663–672. https://doi.org/10.1038/nrn2194. 

Bejanin, A., Schonhaut, D.R., La Joie, R., Kramer, J.H., Baker, S.L., Sosa, N., Ayakta, N., Cantwell, A., Janabi, M., Lauriola, M., et al. (2017). Tau pathology and neurodegeneration contribute to cognitive impairment in Alzheimer’s disease. Brain 140, 3286–3300. https://doi.org/10.1093/brain/awx243. 

Braak, H., and Braak, E. (1991). Neuropathological stageing of Alzheimerrelated changes. Acta Neuropathol. 82, 239–259. 

Braak, H., and Del Tredici, K. (2015). The preclinical phase of the pathological process underlying sporadic Alzheimer’s disease. Brain 138, 2814–2833. https://doi.org/10.1093/brain/awv236. 

Braak, H., and Del Tredici, K. (2018). Spreading of tau pathology in sporadic Alzheimer’s disease Along cortico-cortical top-down connections. Cereb. Cortex 28, 3372–3384. https://doi.org/10.1093/cercor/bhy152. 

Brinkmalm, A., Brinkmalm, G., Honer, W.G., Fro¨ lich, L., Hausner, L., Minthon, L., Hansson, O., Wallin, A., Zetterberg, H., Blennow, K., et al. (2014). SNAP-25 is a promising novel cerebrospinal fluid biomarker for synapse degeneration in Alzheimer’s disease. Mol. Neurodegener. 9, 53. https://doi.org/10.1186/17501326-9-53. 

Busche, M.A., and Hyman, B.T. (2020). Synergy between amyloid-b and tau in Alzheimer’s disease. Nat. Neurosci. 23, 1183–1193. https://doi.org/10.1038/ s41593-020-0687-6. 

Busche, M.A., Wegmann, S., Dujardin, S., Commins, C., Schiantarelli, J., Klickstein, N., Kamath, T.V., Carlson, G.A., Nelken, I., and Hyman, B.T. (2019). Tau impairs neural circuits, dominating amyloid-b effects, in Alzheimer models in vivo. Nat. Neurosci. 22, 57–64. https://doi.org/10.1038/ s41593-018-0289-8. 

Bussie` re, T., Giannakopoulos, P., Bouras, C., Perl, D.P., Morrison, J.H., and Hof, P.R. (2003a). Progressive degeneration of nonphosphorylated neurofilament protein-enriched pyramidal neurons predicts cognitive impairment in Alzheimer’s disease: Stereologic analysis of prefrontal cortex area 9. J. Comp. Neurol. 463, 281–302. https://doi.org/10.1002/cne.10760. 

Bussie` re, T., Gold, G., Ko¨ vari, E., Giannakopoulos, P., Bouras, C., Perl, D.P., Morrison, J.H., and Hof, P.R. (2003b). Stereologic analysis of neurofibrillary tangle formation in prefrontal cortex area 9 in aging and Alzheimer’s disease. Neuroscience 117, 577–592. https://doi.org/10.1016/s0306-4522(02)009 42-9. 

Butler, A., Hoffman, P., Smibert, P., Papalexi, E., and Satija, R. (2018). Integrating single-cell transcriptomic data across different conditions, technologies, and species. Nat. Biotechnol. 36, 411–420. https://doi.org/10.1038/ nbt.4096. 

Canchi, S., Raao, B., Masliah, D., Rosenthal, S.B., Sasik, R., Fisch, K.M., De Jager, P.L., Bennett, D.A., and Rissman, R.A. (2019). Integrating gene and protein expression reveals perturbed functional networks in Alzheimer’s disease. Cell Rep. 28, 1103–1116.e4. https://doi.org/10.1016/j.celrep.2019.06.073. 

2944 Neuron 110, 2929–2948, September 21, 2022 

**ll** 

###### NeuroResource 

Cao, X., and Sudhof,€ T.C. (2001). A transcriptionally [correction of transcriptively] active complex of APP with Fe65 and histone acetyltransferase Tip60. Science 293, 115–120. https://doi.org/10.1126/science.1058783. 

Chen, W.T., Lu, A., Craessaerts, K., Pavie, B., Sala Frigerio, C., Corthout, N., Qian, X., Lala´ kova´ , J., Kuhnemund, M., Voytyuk, I., et al. (2020). Spatial tran-€ scriptomics and in situ sequencing to study Alzheimer’s disease. Cell 182, 976–991.e19. https://doi.org/10.1016/j.cell.2020.06.038. 

Crary, J.F., Trojanowski, J.Q., Schneider, J.A., Abisambra, J.F., Abner, E.L., Alafuzoff, I., Arnold, S.E., Attems, J., Beach, T.G., Bigio, E.H., et al. (2014). Primary age-related tauopathy (PART): A common pathology associated with human aging. Acta Neuropathol. 128, 755–766. https://doi.org/10.1007/ s00401-014-1349-0. 

Darmanis, S., Sloan, S.A., Zhang, Y., Enge, M., Caneda, C., Shuer, L.M., Hayden Gephart, M.G., Barres, B.A., and Quake, S.R. (2015). A survey of human brain transcriptome diversity at the single cell level. Proc. Natl. Acad. Sci. USA 112, 7285–7290. https://doi.org/10.1073/pnas.1507125112. 

Davidsson, P., Jahn, R., Bergquist, J., Ekman, R., and Blennow, K. (1996). Synaptotagmin, a synaptic vesicle protein, is present in human cerebrospinal fluid: a new biochemical marker for synaptic pathology in Alzheimer disease? Mol. Chem. Neuropathol. 27, 195–210. https://doi.org/10.1007/BF02815094. Davis, C.A., Hitz, B.C., Sloan, C.A., Chan, E.T., Davidson, J.M., Gabdank, I., Hilton, J.A., Jain, K., Baymuradov, U.K., Narayanan, A.K., et al. (2018). The Encyclopedia of DNA elements (ENCODE): Data portal update. Nucleic Acids Res. 46, D794–D801. https://doi.org/10.1093/nar/gkx1081. 

de Calignon, A., Fox, L.M., Pitstick, R., Carlson, G.A., Bacskai, B.J., SpiresJones, T.L., and Hyman, B.T. (2010). Caspase activation precedes and leads to tangles. Nature 464, 1201–1204. https://doi.org/10.1038/nature08890. 

De Strooper, B., and Karran, E. (2016). The cellular phase of Alzheimer’s disease. Cell 164, 603–615. https://doi.org/10.1016/j.cell.2015.12.056. 

de Wilde, M.C., Overk, C.R., Sijben, J.W., and Masliah, E. (2016). Meta-analysis of synaptic pathology in Alzheimer’s disease reveals selective molecular vesicular machinery vulnerability. Alzheimers Dement. 12, 633–644. https:// doi.org/10.1016/j.jalz.2015.12.005. 

Del-Aguila, J.L., Li, Z., Dube, U., Mihindukulasuriya, K.A., Budde, J.P., Fernandez, M.V., Ibanez, L., Bradley, J., Wang, F., Bergmann, K., et al. (2019). A single-nuclei RNA sequencing study of Mendelian and sporadic AD in the human brain. Alzheimers Res. Ther. 11, 71. https://doi.org/10.1186/ s13195-019-0524-x. 

Dunckley, T., Beach, T.G., Ramsey, K.E., Grover, A., Mastroeni, D., Walker, D.G., LaFleur, B.J., Coon, K.D., Brown, K.M., Caselli, R., et al. (2006). Gene expression correlates of neurofibrillary tangles in Alzheimer’s disease. Neurobiol. Aging 27, 1359–1371. https://doi.org/10.1016/j.neurobiolaging. 2005.08.013. 

ENCODE Project Consortium. (2012). An integrated encyclopedia of DNA elements in the human genome. Nature 489, 57–74. https://doi.org/10.1038/ nature11247. 

Farris, W., Schutz,€ S.G., Cirrito, J.R., Shankar, G.M., Sun, X., George, A., Leissring, M.A., Walsh, D.M., Qiu, W.Q., Holtzman, D.M., and Selkoe, D.J. (2007). Loss of neprilysin function promotes amyloid plaque formation and causes cerebral amyloid angiopathy. Am. J. Pathol. 171, 241–251. https:// doi.org/10.2353/ajpath.2007.070105. 

Finak, G., McDavid, A., Yajima, M., Deng, J., Gersuk, V., Shalek, A.K., Slichter, C.K., Miller, H.W., McElrath, M.J., Prlic, M., et al. (2015). MAST: A flexible statistical framework for assessing transcriptional changes and characterizing heterogeneity in single-cell RNA sequencing data. Genome Biol. 16, 278. https://doi.org/10.1186/s13059-015-0844-5. 

Franzmeier, N., Rubinski, A., Neitzel, J., Kim, Y., Damm, A., Na, D.L., Kim, H.J., Lyoo, C.H., Cho, H., Finsterwalder, S., et al. (2019). Functional connectivity associated with tau levels in ageing, Alzheimer’s, and small vessel disease. Brain 142, 1093–1107. https://doi.org/10.1093/brain/awz026. 

Frisoni, G.B., Fox, N.C., Jack, C.R., Scheltens, P., and Thompson, P.M. (2010). The clinical use of structural MRI in Alzheimer disease. Nat. Rev. Neurol. 6, 67–77. https://doi.org/10.1038/nrneurol.2009.215. 

Frith, M.C., Fu, Y., Yu, L., Chen, J.F., Hansen, U., and Weng, Z. (2004). Detection of functional DNA motifs via statistical over-representation. Nucleic Acids Res. 32, 1372–1381. https://doi.org/10.1093/nar/gkh299. 

Frost, B., Hemberg, M., Lewis, J., and Feany, M.B. (2014). Tau promotes neurodegeneration through global chromatin relaxation. Nat. Neurosci. 17, 357–366. https://doi.org/10.1038/nn.3639. 

Fu, A.K., Hung, K.W., Huang, H., Gu, S., Shen, Y., Cheng, E.Y., Ip, F.C., Huang, X., Fu, W.Y., and Ip, N.Y. (2014). Blockade of EphA4 signaling ameliorates hippocampal synaptic dysfunctions in mouse models of Alzheimer’s disease. Proc. Natl. Acad. Sci. USA 111, 9959–9964. https://doi.org/10.1073/pnas. 1405803111. 

Fu, H., Hardy, J., and Duff, K.E. (2018). Selective vulnerability in neurodegenerative diseases. Nat. Neurosci. 21, 1350–1358. https://doi.org/10.1038/ s41593-018-0221-2. 

Fu, H., Possenti, A., Freer, R., Nakano, Y., Hernandez Villegas, N.C.H., Tang, M., Cauhy, P.V.M., Lassus, B.A., Chen, S., Fowler, S.L., et al. (2019). A tau homeostasis signature is linked with the cellular and regional vulnerability of excitatory neurons to tau pathology. Nat. Neurosci. 22, 47–56. https://doi. org/10.1038/s41593-018-0298-7. 

Gibbons, G.S., Lee, V.M.Y., and Trojanowski, J.Q. (2019). Mechanisms of cellto-cell transmission of pathological tau: A review. JAMA Neurol. 76, 101–108. https://doi.org/10.1001/jamaneurol.2018.2505. 

Go´ mez-Isla, T., Price, J.L., McKeel, D.W., Morris, J.C., Growdon, J.H., and Hyman, B.T. (1996). Profound loss of layer II entorhinal cortex neurons occurs in very mild Alzheimer’s disease. J. Neurosci. 16, 4491–4500. 

Greicius, M.D., Srivastava, G., Reiss, A.L., and Menon, V. (2004). Defaultmode network activity distinguishes Alzheimer’s disease from healthy aging: Evidence from functional MRI. Proc. Natl. Acad. Sci. USA 101, 4637–4642. https://doi.org/10.1073/pnas.0308627101. 

Grindberg, R.V., Yee-Greenbaum, J.L., McConnell, M.J., Novotny, M., O’Shaughnessy, A.L., Lambert, G.M., Arau´ zo-Bravo, M.J., Lee, J., Fishman, M., Robbins, G.E., et al. (2013). RNA-sequencing from single nuclei. Proc. Natl. Acad. Sci. USA 110, 19802–19807. https://doi.org/10.1073/pnas. 1319700110. 

Grubman, A., Chew, G., Ouyang, J.F., Sun, G., Choo, X.Y., McLean, C., Simmons, R.K., Buckberry, S., Vargas-Landin, D.B., Poppe, D., et al. (2019). A single-cell atlas of entorhinal cortex from individuals with Alzheimer’s disease reveals cell-type-specific gene expression regulation. Nat. Neurosci. 22, 2087–2097. https://doi.org/10.1038/s41593-019-0539-4. 

Habib, N., Avraham-Davidi, I., Basu, A., Burks, T., Shekhar, K., Hofree, M., Choudhury, S.R., Aguet, F., Gelfand, E., Ardlie, K., et al. (2017). Massively parallel single-nucleus RNA-seq with DroNc-seq. Nat. Methods 14, 955–958. https://doi.org/10.1038/nmeth.4407. 

Hafemeister, C., and Satija, R. (2019). Normalization and variance stabilization of single-cell RNA-seq data using regularized negative binomial regression. Genome Biol. 20, 296. https://doi.org/10.1186/s13059-019-1874-1. 

Hanseeuw, B.J., Betensky, R.A., Jacobs, H.I.L., Schultz, A.P., Sepulcre, J., Becker, J.A., Cosio, D.M.O., Farrell, M., Quiroz, Y.T., Mormino, E.C., et al. (2019). Association of amyloid and tau with cognition in preclinical Alzheimer disease: A longitudinal study. JAMA Neurol. 76, 915–924. https://doi.org/10. 1001/jamaneurol.2019.1424. 

Hardy, J., and Selkoe, D.J. (2002). The amyloid hypothesis of Alzheimer’s disease: Progress and problems on the road to therapeutics. Science 297, 353–356. https://doi.org/10.1126/science.1072994. 

Harris, J.A., Mihalas, S., Hirokawa, K.E., Whitesell, J.D., Choi, H., Bernard, A., Bohn, P., Caldejon, S., Casal, L., Cho, A., et al. (2019). Hierarchical organization of cortical and thalamic connectivity. Nature 575, 195–202. https://doi. org/10.1038/s41586-019-1716-z. 

Harris, K.D., and Shepherd, G.M. (2015). The neocortical circuit: themes and variations. Nat. Neurosci. 18, 170–181. https://doi.org/10.1038/nn.3917. Hodge, R.D., Bakken, T.E., Miller, J.A., Smith, K.A., Barkan, E.R., Graybuck, L.T., Close, J.L., Long, B., Johansen, N., Penn, O., et al. (2019). Conserved 

Neuron 110, 2929–2948, September 21, 2022 2945 

**ll** 

###### NeuroResource 

cell types with divergent features in human versus mouse cortex. Nature 573, 61–68. https://doi.org/10.1038/s41586-019-1506-7. 

Hoerder-Suabedissen, A., Hayashi, S., Upton, L., Nolan, Z., CasasTorremocha, D., Grant, E., Viswanathan, S., Kanold, P.O., Clasca, F., Kim, Y., and Molna´ r, Z. (2018). Subset of cortical layer 6b neurons selectively innervates higher order thalamic nuclei in mice. Cereb. Cortex 28, 1882–1897. https://doi.org/10.1093/cercor/bhy036. 

Hof, P.R., Cox, K., and Morrison, J.H. (1990). Quantitative analysis of a vulnerable subset of pyramidal neurons in Alzheimer’s disease: I. Superior frontal and inferior temporal cortex. J. Comp. Neurol. 301, 44–54. https://doi.org/ 10.1002/cne.903010105. 

Hof, P.R., Cox, K., Young, W.G., Celio, M.R., Rogers, J., and Morrison, J.H. (1991). Parvalbumin-immunoreactive neurons in the neocortex are resistant to degeneration in Alzheimer’s disease. J. Neuropathol. Exp. Neurol. 50, 451–462. 

Hof, P.R., Nimchinsky, E.A., Celio, M.R., Bouras, C., and Morrison, J.H. (1993). Calretinin-immunoreactive neocortical interneurons are unaffected in Alzheimer’s disease. Neurosci. Lett. 152, 145–148. 

Hyman, B.T., Phelps, C.H., Beach, T.G., Bigio, E.H., Cairns, N.J., Carrillo, M.C., Dickson, D.W., Duyckaerts, C., Frosch, M.P., Masliah, E., et al. (2012). National Institute on Aging-Alzheimer’s Association guidelines for the neuropathologic assessment of Alzheimer’s disease. Alzheimers Dement. 8, 1–13. https://doi.org/10.1016/j.jalz.2011.10.007. 

Ittner, A., Chua, S.W., Bertz, J., Volkerling, A., van der Hoven, J., Gladbach, A., Przybyla, M., Bi, M., van Hummel, A., Stevens, C.H., et al. (2016). Site-specific phosphorylation of tau inhibits amyloid-b toxicity in Alzheimer’s mice. Science 354, 904–908. https://doi.org/10.1126/science.aah6205. 

Iwata, N., Tsubuki, S., Takaki, Y., Shirotani, K., Lu, B., Gerard, N.P., Gerard, C., Hama, E., Lee, H.J., and Saido, T.C. (2001). Metabolic regulation of brain Abeta by neprilysin. Science 292, 1550–1552. https://doi.org/10.1126/science.1059946. 

Izzo, N.J., Xu, J., Zeng, C., Kirk, M.J., Mozzoni, K., Silky, C., Rehak, C., Yurko, R., Look, G., Rishton, G., et al. (2014). Alzheimer’s therapeutics targeting amyloid beta 1–42 oligomers II: Sigma-2/PGRMC1 receptors mediate Abeta 42 oligomer binding and synaptotoxicity. PLoS One 9, e111899. https://doi.org/ 10.1371/journal.pone.0111899. 

Jack, C.R., Bennett, D.A., Blennow, K., Carrillo, M.C., Dunn, B., Haeberlein, S.B., Holtzman, D.M., Jagust, W., Jessen, F., Karlawish, J., et al. (2018). NIA-AA Research Framework: toward a biological definition of Alzheimer’s disease. Alzheimers Dement. 14, 535–562. https://doi.org/10.1016/j.jalz.2018. 02.018. 

Jack, C.R., Knopman, D.S., Jagust, W.J., Shaw, L.M., Aisen, P.S., Weiner, M.W., Petersen, R.C., and Trojanowski, J.Q. (2010). Hypothetical model of dynamic biomarkers of the Alzheimer’s pathological cascade. Lancet Neurol. 9, 119–128. https://doi.org/10.1016/S1474-4422(09)70299-6. 

Kaeser, P.S., Deng, L., Fan, M., and Sudhof, T.C. (2012). RIM genes differen-€ tially contribute to organizing presynaptic release sites. Proc. Natl. Acad. Sci. USA 109, 11830–11835. https://doi.org/10.1073/pnas.1209318109. 

Klein, H.U., McCabe, C., Gjoneska, E., Sullivan, S.E., Kaskow, B.J., Tang, A., Smith, R.V., Xu, J., Pfenning, A.R., Bernstein, B.E., et al. (2019). Epigenomewide study uncovers large-scale changes in histone acetylation driven by tau pathology in aging and Alzheimer’s human brains. Nat. Neurosci. 22, 37–46. https://doi.org/10.1038/s41593-018-0291-1. 

Koopmans, F., van Nierop, P., Andres-Alonso, M., Byrnes, A., Cijsouw, T., Coba, M.P., Cornelisse, L.N., Farrell, R.J., Goldschmidt, H.L., Howrigan, D.P., et al. (2019). Syngo: An evidence-based, expert-curated knowledge base for the synapse. Neuron 103, 217–234.e4. https://doi.org/10.1016/j. neuron.2019.05.002. 

Krishnaswami, S.R., Grindberg, R.V., Novotny, M., Venepally, P., Lacar, B., Bhutani, K., Linker, S.B., Pham, S., Erwin, J.A., Miller, J.A., et al. (2016). Using single nuclei for RNA-seq to capture the transcriptome of postmortem neurons. Nat. Protoc. 11, 499–524. https://doi.org/10.1038/nprot.2016.015. 

Kuchibhotla, K.V., Wegmann, S., Kopeikina, K.J., Hawkes, J., Rudinskiy, N., Andermann, M.L., Spires-Jones, T.L., Bacskai, B.J., and Hyman, B.T. (2014). Neurofibrillary tangle-bearing neurons are functionally integrated in cortical circuits in vivo. Proc. Natl. Acad. Sci. USA 111, 510–514. https://doi. org/10.1073/pnas.1318807111. 

Kunkle, B.W., Grenier-Boley, B., Sims, R., Bis, J.C., Damotte, V., Naj, A.C., Boland, A., Vronskaya, M., van der Lee, S.J., Amlie-Wolf, A., et al. (2019). Genetic meta-analysis of diagnosed Alzheimer’s disease identifies new risk loci and implicates Ab, tau, immunity and lipid processing. Nat. Genet. 51, 414–430. https://doi.org/10.1038/s41588-019-0358-2. 

Lake, B.B., Ai, R., Kaeser, G.E., Salathia, N.S., Yung, Y.C., Liu, R., Wildberg, A., Gao, D., Fung, H.L., Chen, S., et al. (2016). Neuronal subtypes and diversity revealed by single-nucleus RNA sequencing of the human brain. Science 352, 1586–1590. https://doi.org/10.1126/science.aaf1204. 

Lake, B.B., Codeluppi, S., Yung, Y.C., Gao, D., Chun, J., Kharchenko, P.V., Linnarsson, S., and Zhang, K. (2017). A comparative strategy for single-nucleus and single-cell transcriptomes confirms accuracy in predicted celltype expression from nuclear RNA. Sci. Rep. 7, 6031. https://doi.org/10. 1038/s41598-017-04426-w. 

Laure´ n, J., Gimbel, D.A., Nygaard, H.B., Gilbert, J.W., and Strittmatter, S.M. (2009). Cellular prion protein mediates impairment of synaptic plasticity by amyloid-beta oligomers. Nature 457, 1128–1132. https://doi.org/10.1038/ nature07761. 

Leng, K., Li, E., Eser, R., Piergies, A., Sit, R., Tan, M., Neff, N., Li, S.H., Rodriguez, R.D., Suemoto, C.K., et al. (2021). Molecular characterization of selectively vulnerable neurons in Alzheimer’s disease. Nat. Neurosci. 24, 276–287. https://doi.org/10.1038/s41593-020-00764-7. 

Lewis, J., and Dickson, D.W. (2016). Propagation of tau pathology: hypotheses, discoveries, and yet unresolved questions from experimental and human brain studies. Acta Neuropathol. 131, 27–48. https://doi.org/10.1007/s00401015-1507-z. 

Lu, T., Aron, L., Zullo, J., Pan, Y., Kim, H., Chen, Y., Yang, T.H., Kim, H.M., Drake, D., Liu, X.S., et al. (2014). REST and stress resistance in ageing and Alzheimer’s disease. Nature 507, 448–454. https://doi.org/10.1038/ nature13163. 

Malpetti, M., Kievit, R.A., Passamonti, L., Jones, P.S., Tsvetanov, K.A., Rittman, T., Mak, E., Nicastro, N., Bevan-Jones, W.R., Su, L., et al. (2020). Microglial activation and tau burden predict cognitive decline in Alzheimer’s disease. Brain 143, 1588–1602. https://doi.org/10.1093/brain/awaa088. 

Mathys, H., Davila-Velderrain, J., Peng, Z., Gao, F., Mohammadi, S., Young, J.Z., Menon, M., He, L., Abdurrob, F., Jiang, X., et al. (2019). Single-cell transcriptomic analysis of Alzheimer’s disease. Nature 570, 332–337. https://doi. org/10.1038/s41586-019-1195-2. 

Mattsson, N., Andreasson, U., Zetterberg, H., and Blennow, K.; Alzheimer’s Disease Neuroimaging Initiative (2017). Association of plasma neurofilament light with neurodegeneration in patients with Alzheimer disease. JAMA Neurol. 74, 557–566. https://doi.org/10.1001/jamaneurol.2016.6117. 

Matys, V., Fricke, E., Geffers, R., Go¨ ssling, E., Haubrock, M., Hehl, R., Hornischer, K., Karas, D., Kel, A.E., Kel-Margoulis, O.V., et al. (2003). TRANSFAC: Transcriptional regulation, from patterns to profiles. Nucleic Acids Res. 31, 374–378. https://doi.org/10.1093/nar/gkg108. 

Menkes-Caspi, N., Yamin, H.G., Kellner, V., Spires-Jones, T.L., Cohen, D., and Stern, E.A. (2015). Pathological tau disrupts ongoing network activity. Neuron 85, 959–966. https://doi.org/10.1016/j.neuron.2015.01.025. 

Merico, D., Isserlin, R., Stueker, O., Emili, A., and Bader, G.D. (2010). Enrichment map: A network-based method for gene-set enrichment visualization and interpretation. PLoS One 5, e13984. https://doi.org/10.1371/journal. pone.0013984. 

Merlini, M., Rafalski, V.A., Ma, K., Kim, K.Y., Bushong, E.A., Rios Coronado, P.E., Yan, Z., Mendiola, A.S., Sozmen, E.G., Ryu, J.K., et al. (2021). Microglial G I -dependent dynamics regulate brain network hyperexcitability. Nat. Neurosci. 24, 19–23. https://doi.org/10.1038/s41593-020-00756-7. 

2946 Neuron 110, 2929–2948, September 21, 2022 

**ll** 

###### NeuroResource 

Moloney, C.M., Lowe, V.J., and Murray, M.E. (2021). Visualization of neurofibrillary tangle maturity in Alzheimer’s disease: A clinicopathologic perspective for biomarker research. Alzheimers Dement. 17, 1554–1574. https://doi.org/ 10.1002/alz.12321. 

Moore, S., Evans, L.D., Andersson, T., Portelius, E., Smith, J., Dias, T.B., Saurat, N., McGlade, A., Kirwan, P., Blennow, K., et al. (2015). APP metabolism regulates tau proteostasis in human cerebral cortex neurons. Cell Rep. 11, 689–696. https://doi.org/10.1016/j.celrep.2015.03.068. 

Morabito, S., Miyoshi, E., Michael, N., and Swarup, V. (2020). Integrative genomics approach identifies conserved transcriptomic networks in Alzheimer’s disease. Hum. Mol. Genet. 29, 2899–2919. https://doi.org/10.1093/hmg/ ddaa182. 

Mostafavi, S., Gaiteri, C., Sullivan, S.E., White, C.C., Tasaki, S., Xu, J., Taga, M., Klein, H.U., Patrick, E., Komashko, V., et al. (2018). A molecular network of the aging human brain provides insights into the pathology and cognitive decline of Alzheimer’s disease. Nat. Neurosci. 21, 811–819. https://doi.org/ 10.1038/s41593-018-0154-9. 

Nelson, P.T., Alafuzoff, I., Bigio, E.H., Bouras, C., Braak, H., Cairns, N.J., Castellani, R.J., Crain, B.J., Davies, P., Del Tredici, K., et al. (2012). Correlation of Alzheimer disease neuropathologic changes with cognitive status: A review of the literature. J. Neuropathol. Exp. Neurol. 71, 362–381. https://doi.org/10.1097/NEN.0b013e31825018f7. 

Ohnishi, T., Yanazawa, M., Sasahara, T., Kitamura, Y., Hiroaki, H., Fukazawa, Y., Kii, I., Nishiyama, T., Kakita, A., Takeda, H., et al. (2015). Na, K-ATPase a3 is a death target of Alzheimer patient amyloid-b assembly. Proc. Natl. Acad. Sci. USA 112, E4465–E4474. https://doi.org/10.1073/pnas.1421182112. 

Ossenkoppele, R., Schonhaut, D.R., Scho¨ ll, M., Lockhart, S.N., Ayakta, N., Baker, S.L., O’Neil, J.P., Janabi, M., Lazaris, A., Cantwell, A., et al. (2016). Tau PET patterns mirror clinical and neuroanatomical variability in Alzheimer’s disease. Brain 139, 1551–1567. https://doi.org/10.1093/brain/ aww027. 

Pakos-Zebrucka, K., Koryga, I., Mnich, K., Ljujic, M., Samali, A., and Gorman, A.M. (2016). The integrated stress response. EMBO Rep. 17, 1374–1395. https://doi.org/10.15252/embr.201642195. 

Palop, J.J., and Mucke, L. (2016). Network abnormalities and interneuron dysfunction in Alzheimer disease. Nat. Rev. Neurosci. 17, 777–792. https:// doi.org/10.1038/nrn.2016.141. 

Parikshak, N.N., Swarup, V., Belgard, T.G., Irimia, M., Ramaswami, G., Gandal, M.J., Hartl, C., Leppa, V., Ubieta, L.T., Huang, J., et al. (2016). Genome-wide changes in lncRNA, splicing, and regional gene expression patterns in autism. Nature 540, 423–427. https://doi.org/10.1038/nature20612. 

Pickett, E.K., Herrmann, A.G., McQueen, J., Abt, K., Dando, O., Tulloch, J., Jain, P., Dunnett, S., Sohrabi, S., Fjeldstad, M.P., et al. (2019). Amyloid beta and tau cooperate to cause reversible behavioral and transcriptional deficits in a model of Alzheimer’s disease. Cell Rep. 29, 3592–3604.e5. https://doi. org/10.1016/j.celrep.2019.11.044. 

Piras, A., Collin, L., Gruninger,€ F., Graff, C., and Ro¨ nnback,€ A. (2016). Autophagic and lysosomal defects in human tauopathies: Analysis of postmortem brain from patients with familial Alzheimer disease, corticobasal degeneration and progressive supranuclear palsy. Acta Neuropathol. Commun. 4, 22. https://doi.org/10.1186/s40478-016-0292-9. 

Plaisier, S.B., Taschereau, R., Wong, J.A., and Graeber, T.G. (2010). Rankrank hypergeometric overlap: identification of statistically significant overlap between gene-expression signatures. Nucleic Acids Res. 38, e169. https:// doi.org/10.1093/nar/gkq636. 

Puzzo, D., Argyrousi, E.K., Staniszewski, A., Zhang, H., Calcagno, E., Zuccarello, E., Acquarone, E., Fa, M., Li Puma, D.D., Grassi, C., et al. (2020). Tau is not necessary for amyloid-b-induced synaptic and memory impairments. J. Clin. Invest. 130, 4831–4844. https://doi.org/10.1172/JCI137040. 

Puzzo, D., Piacentini, R., Fa´ , M., Gulisano, W., Li Puma, D.D., Staniszewski, A., Zhang, H., Tropea, M.R., Cocco, S., Palmeri, A., et al. (2017). LTP and memory impairment caused by extracellular Ab and Tau oligomers is APP-dependent. Elife 6, e26991. https://doi.org/10.7554/eLife.26991. 

Raichle, M.E., MacLeod, A.M., Snyder, A.Z., Powers, W.J., Gusnard, D.A., and Shulman, G.L. (2001). A default mode of brain function. Proc. Natl. Acad. Sci. USA 98, 676–682. https://doi.org/10.1073/pnas.98.2.676. 

Raudvere, U., Kolberg, L., Kuzmin, I., Arak, T., Adler, P., Peterson, H., and Vilo, J. (2019). g:profiler: A web server for functional enrichment analysis and conversions of gene lists (2019 update). Nucleic Acids Res. 47, W191–W198. https://doi.org/10.1093/nar/gkz369. 

Reimand, J., Isserlin, R., Voisin, V., Kucera, M., Tannus-Lopes, C., Rostamianfar, A., Wadi, L., Meyer, M., Wong, J., Xu, C., et al. (2019). Pathway enrichment analysis and visualization of omics data using g:profiler, GSEA, cytoscape and EnrichmentMap. Nat. Protoc. 14, 482–517. https://doi. org/10.1038/s41596-018-0103-9. 

Rossier, J., Bernard, A., Cabungcal, J.H., Perrenoud, Q., Savoye, A., Gallopin, T., Hawrylycz, M., Cue´ nod, M., Do, K., Urban, A., et al. (2015). Cortical fastspiking parvalbumin interneurons enwrapped in the perineuronal net express the metallopeptidases Adamts8, Adamts15 and neprilysin. Mol. Psychiatry 20, 154–161. https://doi.org/10.1038/mp.2014.162. 

Roussarie, J.P., Yao, V., Rodriguez-Rodriguez, P., Oughtred, R., Rust, J., Plautz, Z., Kasturia, S., Albornoz, C., Wang, W., Schmidt, E.F., et al. (2020). Selective neuronal vulnerability in Alzheimer’s disease: a network-based analysis. Neuron 107, 821–835.e12. https://doi.org/10.1016/j.neuron.2020. 06.010. 

Rovelet-Lecrux, A., Hannequin, D., Raux, G., Le Meur, N., Laquerrie` re, A., Vital, A., Dumanchin, C., Feuillette, S., Brice, A., Vercelletto, M., et al. (2006). APP locus duplication causes autosomal dominant early-onset Alzheimer disease with cerebral amyloid angiopathy. Nat. Genet. 38, 24–26. https://doi.org/ 10.1038/ng1718. 

Rub, U., Stratmann, K., Heinsen, H., Del Turco, D., Ghebremedhin, E., Seidel,€ K., den Dunnen, W., and Korf, H.W. (2016). Hierarchical distribution of the tau cytoskeletal pathology in the Thalamus of Alzheimer’s disease patients. J. Alzheimers Dis. 49, 905–915. https://doi.org/10.3233/JAD-150639. 

Saiz-Sanchez, D., De la Rosa-Prieto, C., Ubeda-Banon, I., and MartinezMarcos, A. (2015). Interneurons, tau and amyloid-b in the piriform cortex in Alzheimer’s disease. Brain Struct. Funct. 220, 2011–2025. https://doi.org/10. 1007/s00429-014-0771-3. 

Scho¨ ll, M., Lockhart, S.N., Schonhaut, D.R., O’Neil, J.P., Janabi, M., Ossenkoppele, R., Baker, S.L., Vogel, J.W., Faria, J., Schwimmer, H.D., et al. (2016). PET imaging of tau deposition in the aging human brain. Neuron 89, 971–982. https://doi.org/10.1016/j.neuron.2016.01.028. 

Schwarz, A.J., Yu, P., Miller, B.B., Shcherbinin, S., Dickson, J., Navitsky, M., Joshi, A.D., Devous, M.D., and Mintun, M.S. (2016). Regional profiles of the candidate tau PET ligand 18F-AV-1451 recapitulate key features of Braak histopathological stages. Brain 139, 1539–1550. https://doi.org/10.1093/brain/ aww023. 

Seeley, W.W., Crawford, R.K., Zhou, J., Miller, B.L., and Greicius, M.D. (2009). Neurodegenerative diseases target large-scale human brain networks. Neuron 62, 42–52. https://doi.org/10.1016/j.neuron.2009.03.024. 

Selkoe, D.J. (2002). Alzheimer’s disease is a synaptic failure. Science 298, 789–791. https://doi.org/10.1126/science.1074069. 

Serrano-Pozo, A., Frosch, M.P., Masliah, E., and Hyman, B.T. (2011). Neuropathological alterations in Alzheimer disease. Cold Spring Harb. Perspect. Med. 1, a006189. https://doi.org/10.1101/cshperspect.a006189. 

Shankar, G.M., Bloodgood, B.L., Townsend, M., Walsh, D.M., Selkoe, D.J., and Sabatini, B.L. (2007). Natural oligomers of the Alzheimer amyloid-beta protein induce reversible synapse loss by modulating an NMDA-type glutamate receptor-dependent signaling pathway. J. Neurosci. 27, 2866–2875. https:// doi.org/10.1523/JNEUROSCI.4970-06.2007. 

Shen, Y., Ge, W.P., Li, Y., Hirano, A., Lee, H.Y., Rohlmann, A., Missler, M., Tsien, R.W., Jan, L.Y., Fu, Y.H., et al. (2015). Protein mutated in paroxysmal dyskinesia interacts with the active zone protein RIM and suppresses synaptic vesicle exocytosis. Proc. Natl. Acad. Sci. USA 112, 2935–2941. https://doi. org/10.1073/pnas.1501364112. 

Neuron 110, 2929–2948, September 21, 2022 2947 

**ll** 

###### NeuroResource 

Sheng, M., Sabatini, B.L., and Sudhof, T.C. (2012). Synapses and Alzheimer’s€ disease. Cold Spring Harb Perspect Biol 4. https://doi.org/10.1101/cshperspect.a005777. 

Sherman, M.A., LaCroix, M., Amar, F., Larson, M.E., Forster, C., Aguzzi, A., Bennett, D.A., Ramsden, M., and Lesne´ , S.E. (2016). Soluble conformers of Ab and tau alter selective proteins governing axonal transport. J. Neurosci. 36, 9647–9658. https://doi.org/10.1523/JNEUROSCI.1899-16.2016. 

Sierksma, A., Lu, A., Mancuso, R., Fattorelli, N., Thrupp, N., Salta, E., Zoco, J., Blum, D., Bue´ e, L., De Strooper, B., et al. (2020). Novel Alzheimer risk genes determine the microglia response to amyloid-b but not to TAU pathology. EMBO Mol. Med. 12, e10606. https://doi.org/10.15252/emmm.201910606. Soneson, C., and Robinson, M.D. (2018). Bias, robustness and scalability in single-cell differential expression analysis. Nat. Methods 15, 255–261. https://doi.org/10.1038/nmeth.4612. 

Spires-Jones, T.L., de Calignon, A., Matsui, T., Zehr, C., Pitstick, R., Wu, H.Y., Osetek, J.D., Jones, P.B., Bacskai, B.J., Feany, M.B., et al. (2008). In vivo imaging reveals dissociation between caspase activation and acute neuronal death in tangle-bearing neurons. J. Neurosci. 28, 862–867. https://doi.org/ 10.1523/JNEUROSCI.3072-08.2008. 

Spires-Jones, T.L., and Hyman, B.T. (2014). The intersection of amyloid beta and tau at synapses in Alzheimer’s disease. Neuron 82, 756–771. https:// doi.org/10.1016/j.neuron.2014.05.004. 

Sun, Y., Ip, P., and Chakrabartty, A. (2017). Simple elimination of background fluorescence in formalin-fixed human brain tissue for immunofluorescence microscopy. J. Vis. Exp. 56188. https://doi.org/10.3791/56188. 

Tagliafierro, L., Bonawitz, K., Glenn, O.C., and Chiba-Falek, O. (2016). Gene expression analysis of neurons and astrocytes isolated by laser capture microdissection from frozen human brain tissues. Front. Mol. Neurosci. 9, 72. https://doi.org/10.3389/fnmol.2016.00072. 

Terry, R.D., Masliah, E., Salmon, D.P., Butters, N., DeTeresa, R., Hill, R., Hansen, L.A., and Katzman, R. (1991). Physical basis of cognitive alterations in Alzheimer’s disease: synapse loss is the major correlate of cognitive impairment. Ann. Neurol. 30, 572–580. https://doi.org/10.1002/ana.410300410. 

Vogel, J.W., Iturria-Medina, Y., Strandberg, O.T., Smith, R., Levitis, E., Evans, A.C., and Hansson, O.; Alzheimer’s Disease Neuroimaging Initiative; Swedish 

BioFinder Study (2020). Spread of pathological tau proteins through communicating neurons in human Alzheimer’s disease. Nat. Commun. 11, 2612. https://doi.org/10.1038/s41467-020-15701-2. 

Wan, Y.W., Al-Ouran, R., Mangleburg, C.G., Perumal, T.M., Lee, T.V., Allison, K., Swarup, V., Funk, C.C., Gaiteri, C., Allen, M., et al. (2020). Meta-analysis of the Alzheimer’s disease human brain transcriptome and functional dissection in mouse models. Cell Rep. 32, 107908. https://doi.org/10.1016/j.celrep.2020. 107908. 

Wang, Y., and Mandelkow, E. (2016). Tau in physiology and pathology. Nat. Rev. Neurosci. 17, 5–21. https://doi.org/10.1038/nrn.2015.1. 

Wesseling, H., Mair, W., Kumar, M., Schlaffner, C.N., Tang, S., Beerepoot, P., Fatou, B., Guise, A.J., Cheng, L., Takeda, S., et al. (2020). Tau PTM profiles identify patient heterogeneity and stages of Alzheimer’s disease. Cell 183, 1699–1713.e13. https://doi.org/10.1016/j.cell.2020.10.029. 

Yang, Z.F., Drumea, K., Mott, S., Wang, J., and Rosmarin, A.G. (2014). GABP transcription factor (nuclear respiratory factor 2) is required for mitochondrial biogenesis. Mol. Cell. Biol. 34, 3194–3201. https://doi.org/10.1128/MCB. 00492-12. 

Zeng, H., Shen, E.H., Hohmann, J.G., Oh, S.W., Bernard, A., Royall, J.J., Glattfelder, K.J., Sunkin, S.M., Morris, J.A., Guillozet-Bongaarts, A.L., et al. (2012). Large-scale cellular-resolution gene profiling in human neocortex reveals species-specific molecular signatures. Cell 149, 483–496. https://doi. org/10.1016/j.cell.2012.02.052. 

Zhou, L., McInnes, J., Wierda, K., Holt, M., Herrmann, A.G., Jackson, R.J., Wang, Y.C., Swerts, J., Beyens, J., Miskiewicz, K., et al. (2017). Tau association with synaptic vesicles causes presynaptic dysfunction. Nat. Commun. 8, 15295. https://doi.org/10.1038/ncomms15295. 

Zott, B., Simon, M.M., Hong, W., Unger, F., Chen-Engerer, H.J., Frosch, M.P., Sakmann, B., Walsh, D.M., and Konnerth, A. (2019). A vicious cycle of b amyloid-dependent neuronal hyperactivation. Science 365, 559–565. https://doi. org/10.1126/science.aay0198. 

Zullo, J.M., Drake, D., Aron, L., O’Hern, P., Dhamne, S.C., Davidsohn, N., Mao, C.A., Klein, W.H., Rotenberg, A., Bennett, D.A., et al. (2019). Regulation of lifespan by neural excitation and REST. Nature 574, 359–364. https://doi.org/10. 1038/s41586-019-1647-8. 

2948 Neuron 110, 2929–2948, September 21, 2022 

**ll** 

###### NeuroResource 

###### STAR+METHODS 

KEY RESOURCES TABLE 

|REAGENT or RESOURCE|SOURCE|IDENTIFIER|
|---|---|---|
|Antibodies|||
|Rabbit anti-MAP2 polyclonal|MilliporeSigma|Cat#AB5622; RRID:AB_91939|
|Mouse anti-NeuN|MilliporeSigma|Cat#MAB377;RRID:AB_2298772|
|Mouse anti-phospho-Tau Ser202, Thr205<br>monoclonal (AT8)|ThermoFisher|Cat#MN1020; RRID:AB_223647|
|Rabbitpolyclonal anti oligomeric tau(T22)|MilliporeSigma|Cat#ABN454;RRID:AB_2888681|
|Recombinant rabbit anti-phospho-Tau (Ser396)<br>monoclonal [EPR2731]|Abcam|Cat#ab109390; RRID:AB_10860822|
|Phospho-Tau(Thr205)Polyclonal|ThermoFisher|Cat#44-738G;RRID:AB_2533738|
|Recombinant anti-SQSTM1/p62 [EPR4844]|Abcam|Cat#ab109012; RRID:AB_2810880|
|HRP Anti-beta Actin[AC-15]|Abcam|Cat# ab49900;RRID:AB_867494|
|Lamin B1 (D4Q4Z) Rabbit monoclonal|Cell Signaling Technology|Cat#12586; RRID:AB_2650517|
|Histone H3 C-terminal|EpiCypher|Cat#13-0001|
|Biological samples|||
|Human postmortem brain tissue|Table S1|N/A|
|Chemicals, peptides, and recombinant proteins|||
|RNAscope ProbeSLC17A7|ACD Bio|Cat#415611|
|RNAscope ProbeGAD1|ACD Bio|Cat#404031|
|RNAscope ProbeCUX2|ACD Bio|Cat#425581|
|RNAscope ProbeLAMP5|ACD Bio|Cat#487691|
|RNAscope ProbeCOL5A2|ACD Bio|Cat#510911|
|RNAscope ProbeRORB|ACD Bio|Cat#446061|
|RNAscope ProbeGAL|ACD Bio|Cat#317631|
|RNAscope ProbeGABRG1|ACD Bio|Cat#485931|
|RNAscope ProbeRPRM|ACD Bio|Cat#565701|
|RNAscope ProbePCP4|ACD Bio|Cat#446111|
|RNAscope ProbeROBO3|ACD Bio|Cat#483191|
|RNAscope ProbeNR4A2|ACD Bio|Cat#582621|
|RNAscope ProbeNTNG2|ACD Bio|Cat#551651|
|RNAscope ProbeSNAP25|ACD Bio|Cat#518851|
|RNAscope ProbeGABRA1|ACD Bio|Cat#472141|
|RNAscope ProbeGRIN2B|ACD Bio|Cat#485851|
|RNAscope ProbeSYT1|ACD Bio|Cat#525791|
|RNAscope ProbeAFT4|ACD Bio|Cat#405741|
|Critical commercial assays|||
|Chromium Single Cell 3’ v2 Reagent Kit|10x Genomics|PN-120237|
|RNAscope Multiplex Fluorescent Reagent Kit v2|ACD Bio|Cat#323120|
|RNAscope 2.5 HD Duplex Assay|ACD Bio|Cat#322430|
|Deposited data|||
|Raw and processed data|This paper|GEO: GSE129308|
|Published dataset|Mathys et al., 2019|https://www.synapse.org/<br>!Synapse:syn18485175|
|Published dataset|Leng et al., 2021|https://cellxgene.cziscience.<br>com/collections/180bff9c-c8a5-<br>4539-b13b-ddbc00d643e6|



(Continued on next page) 

Neuron 110, 2929–2948.e1–e8, September 21, 2022 e1 

**ll** 

###### NeuroResource 

|Continued|||
|---|---|---|
|REAGENT or RESOURCE|SOURCE|IDENTIFIER|
|Software and algorithms|||
|Seurat|Seurat v2.4, v3 and v4|https://satijalab.org/seurat/|
|Fiji/ImageJ|Fiji v.2.3.1|RRID:SCR_002285|
|Adobe Illustrator CC|Adobe Systems|RRID:SCR_010279|
|SynGO|SynGO consortium|https://www.syngoportal.org/|
|g:Profiler|g:Profiler version Ensembl 97,<br>Ensembl Genomes 44|https://biit.cs.ut.ee/gprofiler/gost|
|Cytoscape|Cytoscape v3.8.2|RRID:SCR_003032|
|Stereo Investigator|MBF Bioscience v.2018|RRID:SCR_002526|
|Cell Ranger|10x Genomics|RRID:SCR_017344|



###### RESOURCE AVAILABILITY 

###### Lead contact 

Further information and requests for resources should be directed to and will be fulfilled by the lead contact, Inma Cobos (icobos@ stanford.edu). 

###### Materials availability 

This study did not generate new unique reagents. 

###### Data and code availability 

- d Raw single-cell RNA sequencing data generated in this study, associated metadata, and processed digital expression matrices have been deposited at the NCBI’s Gene Expression Omnibus with accession number GSE129308. This paper also analyzes existing, publicly available data. The accession numbers for the datasets are listed in the key resources table. 

- d This paper does not report original code. 

- d Any additional information required to reanalyze the data reported in this paper is available from the lead contact upon request. 

###### EXPERIMENTAL MODEL AND SUBJECT DETAILS 

###### Human samples 

Fresh-frozen human brain samples were obtained from public repositories. Donor demographics and samples characteristics can be found in Table S1. All AD donors used for single-soma transcriptomics (n = 8; 5 females and 3 males) died with dementia and received a neuropathological diagnosis of Alzheimer’s disease neuropathological change, a Braak stage VI of VI, and an ABC score (NIA-AA Research Framework criteria) of A3B3C3 (Hyman et al., 2012; Braak and Braak, 1991). All controls (n = 8; 3 females and 5 males) were cognitively normal and Braak stage 0�II. Donor age ranged from 66 to 93 years (76.9 ± 12.4 and 69.9 ± 7.7 years for AD and controls, respectively [mean ± SD]; not significant change in AD vs. controls; p = 0.20; two-sample equal variance t-test). The postmortem interval (PMI) ranged from 1 to 33 hours (12.8 ± 7.6 and 18.2 ± 7.9 hours for AD and controls, respectively [mean ± SD]; not significant change in AD vs. controls; p = 0.20; two-sample equal variance t-test). The RNA integrity number (RIN) ranged from 5.7 to 7.8 (6.5 ± 0.4 and 6.9 ± 0.5 for AD and controls, respectively [mean ± SD]; not significant change in AD vs. controls; p = 0.08; two-sample equal variance t-test). 

###### METHOD DETAILS 

###### Isolation of individual somas with tau aggregates from frozen human brains 

Fresh-frozen brain tissue blocks stored at –80<sup>�</sup> C were first warmed to –12<sup>�</sup> C to enable the dissection of thick (�500 mm) tissue sections while preserving the remaining frozen tissue for additional experiments. For each experiment, a section of the cortex (�200 mg) encompassing an equal representation of all cortical layers was cut. The tissue was dissected under a stereomicroscope to remove the white matter and leptomeninges and was then chopped into small pieces (< 1 mm<sup>3</sup> ) using a chilled razor blade. RNA quality was assessed from �10 mg of tissue using the RNeasy kit (Qiagen Cat#74134) according to the manufacturer’s instructions to purify RNA, and the Agilent Bioanalyzer 2100 RNA Nano chips (Agilent Technologies Cat#5067-1511) were used according to the manufacturer instructions to quantify the RNA integrity number (RIN). To prevent further RNA degradation during soma isolation, all steps were performed on ice in RNase-free conditions. For tissue homogenization, a Potter-Elvehjem tissue grinder was used. These grinders 

e2 Neuron 110, 2929–2948.e1–e8, September 21, 2022 

**ll** 

###### NeuroResource 

have a clearance space between the pestle and tubes (0.1-0.15 mm clearance; 8 mL tubes) wider than those of the grinders typically used to dissociate nuclei, which facilitates the dissociation of relatively well-preserved somas. Each tissue sample was dissociated using 2.4 mL of homogenization buffer (10 mM Tris pH 8, 5 mM MgCl2, 25 mM KCl, 250 mM sucrose, 1 mM DTT, 0.5x protease inhibitor [cOmplete Protease Inhibitor Cocktail, MilliporeSigma Cat#11697498001], and 0.2 U/mL RNase inhibitor). No enzymatic digestion or detergents were used. For this amount of tissue, �15 grinder strokes were needed. The number of strokes was adjusted by microscopically assessing the number and morphology of somas and the presence of clumps using a hemocytometer. Homogenates were then filtered through a 100-mm cell strainer and transferred into two 1.5-mL Eppendorf tubes. 

Further clean-up was performed using iodixanol gradient centrifugation. The homogenate was first centrifuged at 400 3g for 5 min at 4<sup>�</sup> C. Then, the supernatant was aspirated and discarded, and the pellets were gently resuspended in 200 mL of cold homogenization buffer. The homogenates were pooled into one tube, and the total volume was measured and adjusted with homogenization buffer to obtain an exact volume of 450 mL. An equal volume (450 mL) of 42% v/v iodixanol medium (75 mM sucrose, 25 mM KCl, 5 mM MgCl2, 10 mM Tris [pH 8], and 42% w/v iodixanol) was added to the homogenate and gently mixed with a pipette to obtain a final concentration of 21% iodixanol. The mixture was then transferred to a new 2-mL Eppendorf tube containing 900 mL of cold 25% iodixanol medium (146 mM sucrose, 48 mM KCl, 10 mM MgCl2, 19 mM Tris [pH 8], and 25% w/v iodixanol) by slow layering on the top. The tubes were centrifuged at 8,000 3g for 15 min at 4<sup>�</sup> C, resulting in the sedimentation of somas at the bottom, covered by the supernatant and a top layer of thick material containing cell clumps and abundant myelin. The top layer and supernatant were removed and discarded carefully, avoiding contamination of the pellet. Pellets were detached with a small amount (�50 mL) of immunostaining buffer (0.1 M phosphate-buffered saline [PBS; pH 7.4], 0.5% bovine serum albumin [BSA], 5 mM MgCl2, 2 U/mL DNAse I, and 0.2 U/mL RNase inhibitor), transferred to clean tubes, and gently resuspended in a total volume of 200 mL of immunostaining buffer. After a 15-min incubation with immunostaining buffer, at 4<sup>�</sup> C, with gentle rocking, primary antibodies were added (mouse antiphospho-Tau [Ser202, Thr205] monoclonal antibody [AT8], 1:150, ThermoFisher Cat#MN1020; rabbit anti-MAP2 polyclonal antibody, 1:40, MilliporeSigma Cat#AB5622), and the suspension was incubated for 40 min at 4<sup>�</sup> C with gentle rocking. An equal volume (500 mL) of immunostaining buffer was then added, and the tubes were inverted several times before being centrifuged at 400 3g for 5 min at 4<sup>�</sup> C. The supernatant was carefully removed, and the pellets were resuspended in 600 mL of immunostaining buffer. Secondary antibodies (goat-anti-mouse, Alexa Fluor 350, 1:500; goat-anti-rabbit, Alexa Fluor 647, 1:500) and a nuclear stain (SYTOX green, 1:40,000) were added, and the solutions were incubated for 30 min at 4<sup>�</sup> C with gentle rocking. Aliquots of unstained, secondary antibody-treated only, and single-stained (SYTOX green, MAP2, or AT8) cells were saved as FACS controls. 

The number and morphology of the somas were evaluated microscopically after each critical step and immediately before FACS. Good-quality samples contained a suspension of single somas and naked nuclei, with few clumps and little debris; the proportion of cells with relatively well-preserved somas varied between 20-50% of the total sample. The typical yield for �100 mg of cerebral cortex tissue was between 0.5�1.5 3 10<sup>6</sup> somas. 

###### FACS of somas with and without NFTs 

FACS was used to collect single-cell suspensions of somas with tau aggregates. Sorting was performed using a BD FACSAria II at the Flow Cytometry Core Laboratory at UCLA or a Sony SH800S equipped with four excitation lasers (488nm, 405nm, 638nm and 561nm) at Stanford. We tested three antibodies against pathological tau that recognize different stages of NFT maturity: AT8, T22 and PHF1 (Moloney et al., 2021). AT8 (mouse anti-phospho-Tau [Ser202, Thr205] monoclonal antibody; ThermoFisher Cat#MN1020) is the standard antibody in Neuropathology for clinical and research applications and a marker for both pretangles and mature tangles; T22 (rabbit polyclonal anti oligomeric tau [T22]; MilliporeSigma Cat#ABN454) is an antibody against oligomeric tau; PHF1 (rabbit anti-phospho-Tau [Ser396] monoclonal antibody; Abcam Cat#ab109390) is enriched in mature and ghost tangles. Suspensions of single somas isolated from the BA9 of Braak VI AD donors (n = 4) were co-stained with AT8 and either T22 or PHF1, analyzed by FACS, and collected for microscopic examination (Figure S2). 

We selected AT8 for the isolation and profiling of neurons with pathological tau aggregates. We collected single-cell suspensions of somas with tau aggregates (AT8<sup>+</sup> ) and neighboring neurons without tau aggregates (MAP2<sup>+</sup> /A8<sup>�</sup> ) from AD brains as well as neuronal somas (MAP2<sup>+</sup> ) from control brains. PBS was used as the sheath fluid, with a sheath pressure of 20 psi. A 100-mm nozzle tip was used, and the frequency of droplet generation was �30 kHz. The primary laser was a blue Trigon 488-nm used in the generation of forward scatter (FSC) and side scatter (SSC). The secondary lasers were UV Trigon 355-nm, blue Trigon 488-nm, and red Trigon 640-nm, used for the excitation of Alexa 350, SYTOX green, and Alexa Fluor 647, respectively. Sample events were acquired at < 30% droplet occupancy. 

FACS gates were based on a combination of regions drawn around target populations in 2D plots, performed in the following order: FSC height vs. SSC height; SSC area vs. FSC width; FSC area vs. FSC width; SSC area vs. SYTOX green fluorescence (bandpass filter 525/50); and Alexa 350 fluorescence (bandpass filter 450/50) vs. Alexa Fluor 647 fluorescence (bandpass filter 670/30). The FSC versus SSC gates were set with permissive limits, discarding the smallest and largest particles. SYTOX green fluorescence was used to discriminate single cells from cell clumps and anucleated cell fragments. Alexa Fluor 647 was used to discriminate neurons with soma (MAP2<sup>+</sup> ) from nonneuronal cells and naked neuronal nuclei (MAP2<sup>�</sup> ). Alexa Fluor 350 was used to discriminate between somas containing tau aggregates (AT8<sup>+</sup> ) and somas without tau aggregates (A8<sup>�</sup> ). Unstained, only secondary antibody-treated, and only single primary antibody-treated cell suspensions were included as controls to minimize false positives due to nonspecific staining or autofluorescence. 

Neuron 110, 2929–2948.e1–e8, September 21, 2022 e3 

**ll** 

NeuroResource 

Two populations from AD brains were collected: AT8<sup>+</sup> (either positive or negative for MAP2) and MAP2<sup>+</sup> /A8<sup>�</sup> somas; a population of MAP2<sup>+</sup> somas was collected from control brains. The yield per sample ranged from 1,600�37,000 somas for AT8<sup>+</sup> and over 3 x 10<sup>5</sup> somas for MAP2<sup>+</sup> . Somas were collected in 1.5-mL Eppendorf tubes containing 100–200 mL of collection buffer (0.1 M PBS [pH 7.4] and 0.1 U/mL RNase inhibitor). After collection, BSA was added to each tube for a final concentration of 1%. To prevent somas from adhering to the tube walls, the Eppendorf tubes used for collection were precoated with BSA. BSA precoating was performed by filling the tubes with 10% BSA solution in PBS for 5 min, rinsing with PBS, and drying at 4<sup>�</sup> C overnight. 

###### Western blotting of FACS-sorted somas 

Somas with and without NFTs were collected by FACS in 0.1 M PBS (30,000�400,000 somas per sample), and the pellets lysed in RIPA buffer (Cell Signaling Technology, Cat#9806S) in the presence of cOmplete Protease Inhibitor Cocktail (MilliporeSigma Cat#11697498001). Total protein concentration was quantified using a Bradford protein assay in duplicate. Samples were separated on 4-20% Mini-PROTEAN TGX Gels (Bio-Rad Cat#4561094) and then transferred to PVDF membranes (Bio-Rad Cat#10026934). Membranes were blocked with 5% skimmed milk in Tris Buffered Saline + 0.1% Tween 20 (TBST) and incubated with antiSQSTM1/p62 antibody (1:1000, Abcam Cat#ab109012) at 4<sup>�</sup> C overnight, and then washed and incubated with horseradish peroxidase-conjugated (HRP) conjugated secondary antibody for 1 hour at RT. Membranes were visualized with ECL substrate (ThermoFisher Cat#32209). To control for loading, the membranes were stripped with Blot Stripping Buffer (ThermoFisher Cat#46430) and reprobed with the following antibodies: anti-beta Actin (1:25000, Abcam Cat#ab49900), anti-Lamin B1 (1:1000, Cell Signaling Technology Cat#12586), and anti-Histone H3 (1:5000, EpiCypher Cat#13-0001). 

###### Single-soma RNA-sequencing 

Single-soma mRNA capture and library preparation were performed using the 10x Genomics Chromium Single Cell 3’ v2 or v3 assays. Single-cell suspensions for FACS were centrifuged at 400 3g for 5 min at 4<sup>�</sup> C to concentrate cells. Without disturbing the pellet, sufficient supernatant was removed to achieve a concentration of �350 cells per mL. Cell concentrations were measured using a hemocytometer, and the quality of cells was examined under a fluorescence microscope. The numbers of loaded cells ranged from 1,400�11,000 to capture the maximum number of cells, with an upper limit of �5,000 cells per sample (for an expected cell capture efficiency of �40%). The following steps were performed according to the manufacturer’s instructions. For cDNA amplification, the number of PCR cycles used was 13�15 (adjusted to the targeted cell recovery). For library construction, the number of cycles for the sample index PCR was 12�13 (adjusted for the quantified cDNA input). 

The generated paired-end libraries were sequenced on Illumina Novaseq 6000. All the libraries from the AD donors were combined and sequenced together in a single run. The concentration of each sample was normalized to the total number of cells to achieve similar numbers of reads per cell. Cells were sequenced at a depth of �72,000 reads per cell, corresponding to a sequencing saturation of �85%. 

Paired-end sequence reads were processed using the 10x Genomics software package Cell Ranger version 3.1. We used the Cell Ranger count pipeline with default parameters to perform alignment to the prebuilt reference genome GRCh38 and for filtering, barcode counting, and UMI counting. The resulting digital expression matrices were analyzed using the R-based Seurat package, versions v2, v3, or v4. 

###### Analysis of the AT8<sup>–</sup> , AT8<sup>+</sup> , and combined AT8<sup>–</sup> and AT8<sup>+</sup> datasets 

To analyze the AT8<sup>�</sup> datasets, we loaded all digital expression matrices into Seurat, filtered out cells with < 250 genes or > 12,000 UMIs, and removed mitochondrial DNA-encoded genes, ribosomal genes, and uncharacterized RP11-, RP13-, RP1-, RP3-, RP4-, RP5-, and RP6- genes. All datasets were combined and normalized using the function LogNormalize with the default scale factor 10,000. The number of UMIs and samples of origin were regressed out. We selected genes with average expression values between 0.0075 and 3 and dispersion values > 0.3 (�4,200 genes) for downstream analysis. Principle component analysis (PCA) was used to reduce dimensionality, and the first 22 statistically significant principal components (PCs) were selected for clustering. Clusters were identified using a graph-based clustering approach (Seurat FindClusters function with the following parameters: 1:22 PCs; 1.0 resolution; 100 random start positions and 10 iterations per random start; and 30 k for the k-nearest neighbor algorithm) and visualized with t-SNE using the same PCs. Cluster-specific marker genes were obtained by comparing the gene expression levels for each individual cluster with those for all other cells using the Wilcoxon rank-sum and MAST tests. Genes detected in ≥ 25% of cells (in either the tested cluster or in all other cells combined) with positive log-fold changes > 0.25 and adjusted p-values < 0.05 were included. Cluster robustness was assessed by examining cluster stability after subsetting and rerunning clustering and by comparing our data with previous human brain snRNA-seq (Hodge et al., 2019; Mathys et al., 2019) and gene expression data. We annotated 23 clusters corresponding to 13 excitatory neuron subtypes, 7 inhibitory neuron subtypes, and 3 glial cell types. Clusters containing cells with mixed identities and/or cell states (1.57%; gray colored) were removed from further analysis. 

To analyze the AT8<sup>+</sup> datasets and the combined AT8<sup>�</sup> and AT8<sup>+</sup> datasets, we used multiCCA for dimensionality reduction (Butler et al., 2018). MultiCCA performed better than PCA in distinguishing between cell types and disease states. We used the same parameters as described above to filter low-quality cells, except that we regressed out mitochondrial DNA-encoded genes instead of filtering them. The top 4,200 highly variable genes that were present in at least two datasets were selected for downstream analysis. The first 26 canonical correlation vectors were aligned using the datasets/samples as a grouping variable (Figures S4G–S4J). 

e4 Neuron 110, 2929–2948.e1–e8, September 21, 2022 

**ll** 

###### NeuroResource 

Clustering and t-SNE were performed using the same canonical correlation and a resolution of 1. Cluster-specific marker gene identification and cluster robustness assessment were performed as described above. 

To further assess the robustness of the clustering of the combined AT8<sup>�</sup> and AT8<sup>+</sup> datasets, we reanalyzed our sequencing data after alignment to a pre-mRNA reference genome (Figure S3). This approach has been shown to markedly improve gene detection in nuclear preparations due to the high fraction of intronic reads captured in nuclear sequencing (Bakken et al., 2018). We created a custom pre-mRNA reference package by modifying the prebuilt reference genome GRCh38 provided by Cell Ranger to include both intronic and exonic reads for downstream analysis. The resulting digital expression matrices were analyzed using version v3.1 of the R-based Seurat package. We used the single-cell transform (SCT) method for normalization, variance stabilization, regression of the number of UMIs and mitochondrial gene fraction (Hafemeister and Satija, 2019), and uniform manifold approximation and projection (UMAP) for dimensionality reduction and clustering. By selecting the first 6 statistically significant PCs, we first obtained three clusters corresponding to excitatory neurons, inhibitory neurons, and nonneuronal cells. Subsequently, we performed an independent clustering analysis for the excitatory neuron and inhibitory neuron subsets. Identification of cluster-specific marker genes and cluster annotation was performed as described above. 

###### Analysis of the non-AD, AD-AT8<sup>–</sup> and AD-AT8<sup>+</sup> datasets 

To analyze the non-AD (healthy controls), AD-AT8<sup>�</sup> , and AD-AT8<sup>+</sup> datasets together, we generated two sets of digital expression matrices from each sample, after alignment to exons (prebuilt reference genome GRCh38 provided by Cell Ranger version 3.1) or to our custom pre-mRNA reference (built by modifying the prebuilt reference genome in Cell Ranger to include both intronic and exonic reads) and integrated both into a single Seurat object. The reads aligned to pre-mRNA were used for clustering, and the reads aligned to exons were used for DGE analyses. 

We used SCT for multidataset integration and UMAP for dimensionality reduction and clustering using Seurat versions v3 and v4. SCT integration was performed after splitting the combined dataset into different objects based on a combination of two variables, sorting (AT8<sup>+</sup> or AT8<sup>�</sup> ) and sequencing chemistry (10x Genomics v2 or v3), and then applying the sctransform function, which incorporates normalization, scaling and identifying highly variable genes (top 3000 genes) while regressing out two unwanted sources of variation, the total number of UMIs and the percentage of mitochondrial genes per sample. 

For clustering, we first subset the clusters corresponding to excitatory or inhibitory neurons identified after running UMAP, FindNeighbors and FindClusters with default parameters and using the first 10 statistically significant PCs. We then performed an independent clustering analysis for the excitatory neuron and inhibitory neuron subsets with higher resolution parameters. We used the R-based package Clustree version 0.4.4 to visualize the clustering at different resolutions from 0.1 to 1.0. Identification of cluster-specific marker genes and cluster annotation was performed as described above. 

###### Single-cell reference mapping and annotation of published datasets 

To compare the neuronal composition of the BA9 across single-cell AD datasets (Figure S8), we used the neuronal subtype annotations from our BA9 control dataset as reference (Figure S1; neuronal nuclei and somas; 64,792 cells after QC) to reanalyze and annotate our single-soma AD dataset (Figure 7) and two published single-nucleus datasets (Leng et al., 2021; Mathys et al., 2019) using the function MapQuery in the Seurat package version v4. The published query datasets were downloaded from Synapse (Mathys et al.: https://www.synapse.org/!Synapse:syn18485175) and Cellxgene (Leng et al.: https://cellxgene.cziscience.com/ collections/180bff9c-c8a5-4539-b13b-ddbc00d643e6). For each of the published query datasets, we subset the excitatory and inhibitory neurons as annotated by the authors and kept only the nuclei that passed the QC parameters set by the authors (44,123 neuronal nuclei in Mathys et al. and 23,339 neuronal nuclei in Leng et al.). 

First, we used the function FindTransferAnchors in Seurat v4 to define a set of anchors between the reference and each of the three query objects (default parameters with SCT as normalization method and PCA for dimensional reduction with 50 dimensions). Then, we computed a reference UMAP model (RunUMAP function with default parameters and the first 25 dimensions) from our BA9 control dataset as a reference for cluster annotations. Finaly, we used the wrapper function MapQuery to predict the identity of the query cells and to transfer the annotations from the reference to the query datasets (TransferData function), integrate the datasets using the pre-computed set of anchors (IntegrateEmbeddings function), and project the query datasets onto the reference UMAP (ProjectUMAP function, a wrapper for FindNeighbors and RunUMAP). 

###### Statistical analysis of NFT and cell death susceptibility 

To test for statistically significant differences in cell composition among datasets (i.e., AD vs. non-AD in Figure 7, comparisons across published single-cell AD datasets in Figure S8, and comparisons between nuclear and soma isolation methods in Figure S1), we obtained the relative abundance of each neuronal subtype for each donor, on a scale from 0 to 1, either relative to all neurons or to either excitatory or inhibitory neurons separately and performed beta regression using the R package betareg version 3.1-4. We used the formula Relative.Abundance ~ Condition with the bias-corrected maximum likelihood estimator (R> betareg(Relative.Abundance ~ Condition, data=data,type="BC")). To correct for multiple hypothesis testing, we used Holm’s method to adjust the p values obtained from beta regression using the p.adjust function of the R Stats package with the number of neuronal subtypes tested as the "length" variable. 

Neuron 110, 2929–2948.e1–e8, September 21, 2022 e5 

**ll** 

NeuroResource 

For the AT8<sup>+</sup> vs. AT8<sup>�</sup> comparison, where both AT8<sup>+</sup> and AT8<sup>�</sup> cells were obtained from the same donor, we added random effects to the model to account for the paired design. We fitted a generalized linear mixed model using maximum likelihood estimation via ’TMB’ (Template Model Builder) with the R package glmmTMB, using the formula Relative.Abundance ~ AT8.condition + (1|Donor), and the function "beta_family". Correction for multiple hypothesis testing was performed as described above. 

###### DGE analysis 

DGE between NFT and NFT-free and between non-AD and AD datasets was assessed using the MAST generalized linear model (Finak et al., 2015) on each cluster separately (Tables S2 and S6). MAST considers the characteristic bimodal distribution of single-cell data in which gene expression is either detected (nonzero) or not detected (typically high due to the high rate of dropout events). It has been shown to perform highly favorably on statistical power and FDR control compared to other methods for DGE analysis in single-cell datasets (Soneson and Robinson, 2018). To generate the lists of DE genes, we applied MAST using the Seurat function FindMarkers (Seurat v4). The following parameters and cut-off values were included in the design formula: adjusted p-value < 0.05 (based on Bonferroni correction using the total number of genes in the dataset); log2 fold change (positive or negative) > 0.2; detection in ≥ 20% of cells for at least one condition; and nUMI (i.e., cellular detection rate), age, sex, and RIN as latent variables (i.e., cofounding variables). 

To visualize shared and distinct DE genes across cell types with or without NFTs, we generated gene expression heatmaps by hierarchical clustering of genes using Ward’s minimum variance method with the heatmap.2 R package. The resulting clustering was used to build the row (genes) dendrogram. Columns (cell types) were clustered using Euclidian distance and reordered by mean values. 

Cross-validation of the molecular signatures associated with NFTs was performed by rerunning DGE after excluding a subset of samples. We removed different combinations of two of the eight samples from the dataset, generated full lists of DE genes using MAST, and compared them with the lists of DE genes generated from the 8-sample dataset. We used the RRHO (Plaisier et al., 2010) to identify and visualize statistically significant overlap between pairs of gene lists (RRHO 1.22.0 R package). The full lists of genes without any cut-off filters were ranked by their adjusted p-values, and the statistical significance of the number of overlapping genes was measured successively to determine the strength and pattern of correlations. The output was visualized using heatmaps with a step size (i.e., resolution) of 50 (Figure S4). 

###### TFBS analysis 

Transcription factor binding site (TFBS) enrichment analysis was performed in the promoters of the genes that were DE in cells with NFTs, compared to cells that were NFT free in five neuronal subtypes (Ex1, Ex2, Ex3, Ex7, Ex10), using the TFBS pipeline described elsewhere (Parikshak et al., 2016). The region 1 kb upstream of the transcription start site was defined as the canonical promoter region. For each of the five clusters, we assessed the top 200 connected genes, ranked by intramodular connectivity (kME), using the Religious Orders Study and Memory and Aging Project (ROSMAP) prefrontal cortex AD dataset (Mostafavi et al., 2018). Putative motifs bound by the TF were obtained from the TRANSFAC database (Matys et al., 2003). We identified the upstream sequences of these 200 genes using the Clover algorithm (Frith et al., 2004) to calculate motif enrichment. The background for enrichment was calculated with the MEME algorithm (Bailey and Elkan, 1994) using 1000-bp sequences upstream of all human genes, human CpG islands, and the sequence of human chromosome 20. We calculated p-values by selecting 1,000 sequences of the same length, testing them for enrichment using MEME, and computing the p-values based on the observed motif enrichment ranks versus the randomized sets. The enriched TFs for each of the five neuronal subtype clusters were obtained (Figure S5). 

###### TF regulatory networks 

To generate neuronal TF regulatory networks, we obtained data for human neuronal TFs and their target genes from the ENCODE ChIP-seq dataset (ENCODE Project Consortium, 2012; Davis et al., 2018) and intersected them with the TFs identified in our TFBS enrichment analysis. For each TF regulatory network, we defined the genes with robust evidence of coexpression across brain tissues based on AMP-AD network analysis using the top 100 connected genes (ranked by kME) for each coexpression module (Morabito et al., 2020) the genes that were DE in cells with NFTs versus NFT-free cells (Table S2), and cluster-specific background genes (expressed in ≥ 10% of cells in the cluster). The edges in the networks represent the bicorrelation of gene expression values in the AMP-AD datasets, and the nodes are spatially arranged by multidimensional scaling (MDS) of the AMP-AD gene expression. In the interest of visual clarity of the networks, we limited the genes displayed to a maximum of 25 DE genes (ranked by p-value) and 20 background genes (ranked by p-value); the numbers of DE genes between NFT versus NFT-free cells that were also coexpressed in the AMP-AD network analysis were not limited (Figure S5B). The complete list of genes and intramodular connectivity data for each transcriptional regulatory network are provided in Table S3. 

###### GO enrichment analysis 

The web server g:Profiler (version Ensembl 97, Ensembl Genomes 44) (Raudvere et al., 2019) was used to perform GO enrichment analysis. To analyze the NFT-bearing and NFT-free somas, we input for each cluster the list of DE genes between cells with and without NFTs against a list of background genes (expressed in ≥ 10% of cells in the cluster) and obtained hierarchical sorting lists of GO terms. Statistical significance thresholds were determined using Fisher’s exact test and multiple testing correction (default 

e6 Neuron 110, 2929–2948.e1–e8, September 21, 2022 

**ll** 

###### NeuroResource 

native method g:SCS). To limit the size of functional categories subjected to enrichment analysis, we filtered out GO terms with < 50 or > 500 genes. Data were downloaded in generic enrichment map (GEM) format to be used as input for functional enrichment analysis. Cytoscape with EnrichmentMap (Merico et al., 2010) was used to integrate and visualize GO enrichment results from the five excitatory clusters with the highest cell numbers and percentages of AT8<sup>+</sup> cells into a single network. The ranked lists of statistically significant GO biological process terms obtained with g:Profiler were loaded into Cytoscape v3.8.2 with the EnrichmentMap app. v3.2 using the following conservative parameters: nodes (representing GO-derived gene sets) included gene sets with p-values < 0.02 and FDR q-values < 0.1; edges (representing gene overlap between gene sets) used an overlap coefficient threshold of 0.7. Each of the five clusters was color coded to visualize the shared and distinct contributions of each cell type. The enrichment map was annotated automatically using the Autoannotate app. and the clusters labeled with three words using the WordCould app. To analyze together AD-associated and NFT-associated enrichment, we followed the same workflow to first generate hierarchical sorting lists of GO terms (AD-associated: DE genes between AD-AT8<sup>�</sup> and non-AD; NFT-associated: DE genes between AD-AT8<sup>+</sup> and AD-AT8<sup>�</sup> ) and then integrate the two comparisons into a single network for each cluster (Ex1, Ex2, Ex3, Ex7, Ex10). 

The SynGO enrichment tool (Koopmans et al., 2019) was used to further characterize the synaptic transmission pathways enriched in neurons with NFTs. The list of genes associated with synaptic transmission by functional enrichment analysis (genes in clusters #1, #2 and #6 in Table S4; 510 genes) was loaded against a custom background list containing all genes expressed in the five excitatory cell subtypes analyzed (6,843 genes; expressed in ≥ 10% of cells). Using high-stringency parameters to filter annotations by experimental evidence and a minimum of 3 matching input genes per term, 227 genes mapped to SynGO annotated categories; 171 genes had a cellular component annotation, and 176 genes had a biological process annotation. A total of 24 cellular component and 39 biological process terms were significantly enriched at 1% FDR. 

###### Histological validation in human brain tissue 

Validation of selected gene markers was performed in the BA9 from the same AD donors used for transcriptomics. Single and double chromogenic RNAscope ISH staining was performed on 20-mm-thick cryosections from fresh-frozen tissue following the manufacturer’s protocol (RNAscope 2.5 HD assay and duplex assay). Human RNAscope probes were obtained from ACD Bio. to detect the following genes: SLC17A7 (#415611), GAD1 (#404031), CUX2 (#425581), LAMP5 (#487691), COL5A2 (#510911), RORB (#446061), GAL (#317631), GABRG1 (#485931), RPRM (#565701), PCP4 (#446111), ROBO3 (#483191), NR4A2 (#582621), and NTNG2 (#551651). Adjacent Nissl-stained and NeuN-immunostained sections served as anatomical references to delineate boundaries between cortical layers. 

Quantification of the proportions of neurons with NFTs within neocortical layers was performed on 20-mm-thick cryosections immunostained with NeuN (mouse anti-NeuN antibody, 1:1,000, MilliporeSigma Cat#MAB377) and p-tau Thr205 (rabbit anti-p-tau Thr205, 1:1000, ThermoFisher Cat#44-738G) and counterstained with DAPI (8 donors). Quantification of the proportions of neurons with NFTs in specific neuronal subtypes was performed by double or triple fluorescent AT8 IHC and RNAscope ISH for cell identity markers (SLC17A7, GAD1, CUX2, PCP4, ROBO3, NR4A2, NTNG2) on 12-mm-thick sections (4 donors). Prior to staining, the sections were photobleached to quench lipofuscin autofluorescence using an LED light source (Sun et al., 2017). For this, sections were fixed in 4% paraformaldehyde for 15 min at 4<sup>�</sup> C, washed twice in 1x PBS for 5 min, and then exposed to an LED light source (300-watt, full spectrum LED; Platinum LED Lights, Cat# P300). Sections were kept in 1x PBS, placed at a distance of 40 cm from the LED, and exposed for 36�48 hours at 4<sup>�</sup> C. After photobleaching, RNAscope ISH was performed using the Multiplex Fluorescent Reagent Kit v2 according to the manufacturer’s instructions, except for a shortened protease treatment time of 15 min. Fluorescence signals were amplified and visualized using the TSA Plus Cyanine-5 and the TSA Plus Fluorescein systems (Akoya Biosciences, #NEL745E001KT and #NEL741E001KT, respectively), according to the manufacturer’s instructions, using a TSA Plus working solution concentration of 1:500. After ISH, the sections were fixed in 4% paraformaldehyde for 15 min at 4<sup>�</sup> C and then washed twice in 1x PBS for 5 min. Nonspecific binding was blocked with 10% normal goat serum in PBS for 30 min at 4<sup>�</sup> C. Sections were then incubated with 1:100 AT8 antibody in 1x PBS with 5% normal goat serum at 4<sup>�</sup> C overnight. The next day, the sections were washed three times for 10 min in 1x PBS and incubated with 1:50 goat anti-mouse Alexa Fluor 350 for 1 hour at 4<sup>�</sup> C. Sections were washed in 1x PBS three times for 5 min and mounted with Vectashield antifade mounting medium (Vector Laboratories). 

We used digital images taken at 400x magnification with a Zeiss Axio Imager M2 microscope equipped with a monochrome digital camera (Hamamatsu C11440-22CU) and the Zeiss ApoTome.2 optical sectioning system to quantify the colocalization of AT8 with the different neuronal subtype markers. Multiple images were acquired automatically within a region of interest that was traced manually to include the entire thickness of the cortex (for SLC17A7 and GAD1), the upper layers 2-3 (for CUX2), the middle layers 3b-5 (for PCP4), layer 5b (for PCP4 and ROBO3), or layer 6 (for NTNG2 and NR4A2) and then combined into a single image using the slidescanning module in Stereo Investigator software v.2018 (MBF Bioscience). A total of 10�12 counting frames (400 mm x 250 mm) were randomly placed within the region of interest to cover an area of �5 mm<sup>2</sup> . Double- or triple-positive cells were counted manually using the Placing markers module in Stereo Investigator. For PCP4/ROBO3/AT8 triple staining, cells were counted throughout layer 5b (7.5 to 15 mm2). Four patients and R 2 sections per marker were analyzed. The investigator was blinded to the sample and to the results obtained from single-cell RNA-seq studies. A total of 1,200–5,000 cells per marker were analyzed. The results are expressed as the percentage of double- or triple-positive cells and the standard deviation for each gene marker. 

The quantification of synaptic markers and ATF4 expression levels in excitatory neurons with and without NFTs was performed by double AT8 IHC and RNAscope ISH (Multiplex Fluorescent Reagent Kit v2) for SLC17A7 combined with either SNAP25, GABRA1, 

Neuron 110, 2929–2948.e1–e8, September 21, 2022 e7 

NeuroResource 

###### **ll** 

GRIN2B, SYT1, or ATF4 (ACD Bio. probe numbers #518851, #472141, #485851, #525791, and #405741 respectively), on 12-mm-thick sections from 4 AD donors (2 sections each). The sections were photobleached to quench lipofuscin autofluorescence, immunostained for AT8 and processed for RNAscope ISH as described above, then counterstained with DAPI. Four-channel image acquisition was performed at 200x magnification using a Zeiss Axio Imager M2 microscope equipped with a monochrome digital camera (Hamamatsu C11440-22CU) and the Zeiss ApoTome.2 optical sectioning system. Each area of acquisition was selected using the slide-scanning module in the Stereo Investigator software v.2018 (MBF Bioscience) within a region of interest traced manually to include layers 2-3. 

Images were processed using ImageJ (Fiji v.2.3.1). First, individual cells were identified via segmentation of the DAPI images using the watershed function with default parameters. Nuclei were filtered by size to exclude cell fragments and clumped nuclei. Then, the integrated density (IntDen; defined as the product of area and mean gray value of each region of interest) of each RNA probe was calculated and recorded within each cell (�5,000�15,000 cells per marker). Non-excitatory neurons were filtered out by eliminating cells with a SLC17A7 IntDen value below a threshold ranging from 0.12 to 0.4 by sample. Similarly, cells were sorted into AT8<sup>�</sup> and AT8<sup>+</sup> populations by identifying an AT8 IntDen threshold for tau-positive cells in each case. To assess expression level differences of SNAP25, GABRA1, GRIN2B and SYT1 between AT8<sup>�</sup> and AT8<sup>+</sup> cells, we compared the mean IntDen of each gene from the AT8<sup>�</sup> and AT8<sup>+</sup> populations for each sample and gene after fitting a Linear Mixed Model with IntDen as dependent variable, AT8 as independent pseudo-variable (AT8<sup>+</sup> , AT8<sup>�</sup> ), and "sample" as a random effect with the formula IntDen ~ AT8 + (1|sample). Outliers due to imaging artifacts were excluded from the analysis using the R function rstatix::identify_outliers(IntDen). 

###### QUANTIFICATION AND STATISTICAL ANALYSIS 

Statistical analyses were performed using R version 4.0.2 or GraphPad Prism version 9 (GraphPad, San Diego, CA). The number of donors, tissue sections, or cells and p values for each experiment are noted in the figure legends. Statistical details of each experiment are included in the method details section. 

###### ADDITIONAL RESOURCES 

- d The datasets are publicly available for interactive viewing and exploration on the cellxgene platform by the Chan Zuckerberg Initiative at https://cellxgene.cziscience.com/collections/b953c942-f5d8-434f-9da7-e726ba7c1481. 

- d The single-soma isolation protocol is publicly available at https://www.protocols.io/view/isolation-of-single-somas-frompostmortem-fresh-fr-bp2l64o2dvqe/v1. 

e8 Neuron 110, 2929–2948.e1–e8, September 21, 2022 


