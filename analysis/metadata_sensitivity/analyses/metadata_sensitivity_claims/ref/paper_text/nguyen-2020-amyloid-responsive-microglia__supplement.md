<!-- source: 401_2023_2620_MOESM1_ESM.pdf; backend: pymupdf4llm; pages: all -->
# 401_2023_2620_MOESM1_ESM

# **Title:** **_APOE_ and** **_TREM2_ regulate amyloid responsive microglia in Alzheimer’s disease** 

**Authors:** Aivi T. Nguyen<sup>1,7</sup> †, Kui Wang<sup>2,3</sup> †, Gang Hu<sup>2,4</sup> †, Xuran Wang<sup>5</sup> , Zhen Miao<sup>6</sup> , Joshua A. Azevedo<sup>1,7</sup> , EunRan Suh<sup>7</sup> , Vivianna M. Van Deerlin<sup>7</sup> , David Choi<sup>8</sup> , Kathryn Roeder<sup>5,9</sup> , Mingyao Li<sup>2*</sup> , Edward B. Lee<sup>1,7*</sup> 

## **Affiliations:** 

1Translational Neuropathology Research Laboratory, Department of Pathology and Laboratory Medicine, Perelman School of Medicine at the University of Pennsylvania, PA, USA. 

> 2 <mark>Department of Biostatistics, Epidemiology and Informatics, P</mark> erelman School of Medicine at the University of Pennsylvania, PA, USA. 

3Department of Information Theory and Data Science, School of Mathematical Sciences and LPMC, Nankai University, Tianjin, China. 

4School of Statistics and Data Science, Key Laboratory for Medical Data Analysis and Statistical Research of Tianjin, Nankai University, Tianjin, China. 

> 5 <mark>Department of Statistics and Data Science</mark> , <mark>Carnegie Mellon University</mark> , PA, USA. 

6Graduate Group in Genomics and Computational Biology, Perelman School of Medicine at the University of Pennsylvania, PA, USA. 

> 7 <mark>Department of Pathology and Laboratory Medicine, Perelman School of Medicine at the University of Pennsylvania, PA, USA</mark> 

> 8 <mark>Heinz College of Public Policy and Information Systems, Carnegie Mellon University, PA, USA</mark> 

> 9 <mark>Computational Biology Department, Carnegie Mellon University, PA, USA</mark> 

†Equal contributions 

*Co-corresponding authors 

Mingyao Li <mark>Department of Biostatistics, Epidemiology, and Informatics 213 Blockley Hall, 423 Guardian Drive Philadelphia, PA 19104 (215) 746-3916</mark> mingyao@pennmedicine.upenn.edu 

Edward B. Lee 613A Stellar Chance Laboratories 422 Curie Blvd Philadelphia, PA 19104 (215) 898-0908 edward.lee@pennmedicine.upenn.edu 

1 

## **This PDF file includes:** 

Figs. S1 to S10 Tables S1 to S6 Captions for Data S1 to S5 

## **Other Supplementary Materials for this manuscript include the following:** 

Data S1 to S5 

- **Data S1.** The DE gene lists of ARM, motile and dystrophic vs homeostatic. 

- **Data S2.** The DE gene lists of for homeostatic, ARM, motile and dystrophic (one vs. rest). 

- **Data S3.** GO enrichment analysis in Biological Processes ontology between ARM, motile and dystrophic vs homeostatic. 

- **Data S4.** GO enrichment analysis in reactome pathways between ARM, motile, dystrophic and homeostatic (one vs. rest) 

- **Data S5.** The DE gene list for the subclusters in homeostatic, ARM, motile, and dystrophic microglia using MetaCell data 

2 



<!-- Start of picture text -->
A... _<br>a ' |<br>Le Eo<br>cl foe |<br>Cc ——a ; ]* : - f<br><!-- End of picture text -->

Fig. S1. Overview and quality control of the saRNA-seq data. (A) Violin plots of total UMI counts. Left is the violin plot of total UMI counts across all samples. The right panel shows violin plots of total UMI counts for each individual sample. (B) The violin plots of expressed number of genes. Left is the violin plot of the expressed number of genes across all samples. The right shows violin plots of the expressed number of genes for each individual sample. (C) Dot plots of expressed genes as a function of expression counts for all individual samples. 

3 



<!-- Start of picture text -->
A dese.02 counts rmaxpod sampitd<br>» @% 3 > 8 me - @e — 00 > 8%<br>PosGa. 223 Do‘ wm10000 || GBBregeced7 fom aearesLD etBone8<br>ae | eee i |e eer Ce on<br>2A; 7] 7ve sh BZ dow ay 200 wee |<br>desc_0.4‘1SNET TSNET 1SNET 1SNET<br>ys) 20 ‘ALcounts: maxprob -samplelD<br>SBSye 2|: PGspss, =“sooo | 68/89),9 “ ty Oy mse wae<br>5I Sitesa Shpe an: eS Siect sooomoll $ reMegs SeSein, | feo 71 PRO(GeeNE |eoon2 3:oe<br>eet | eee =| se fe | ee<br>§ peescee iu|: 3 AsOey= fe wefood12000 |ake,ee Jo00 5 aeeteli a8<br>evo? [is | Rese? [i] “ace |. | “eve |*<br>eT 23 er 7 I<br>dese.08 counts rar sampitd<br>Sane® sas. [om| sense. |” | psanse<br>|2 SparesAaa> || 1 GRRSpeeHE? aloesMean]Dm | SESE aSOl Dawiyl Ogmeaes|SREB<P |lseeoe<br>Ewe | |) eae | | Seow nos et Ae<br>BRET RET BRET BRET<br>B af?; © wwoo com<br>10} 4 2 nr 150:<br>os} + tod as 2125 /mme .<br>¢ gors Hi H<br>memmmnsgncdnoes Say MMM hay<br><!-- End of picture text -->

Fig. $2. Clustering results using different resolutions in DESC. (A) The clustering results from four resolutions 0.2, 0.4, 0.6, and 0.8 are shown as t-SNE plots. The first column demonstrates t- SNE plots colored by clusters. The second column is t-SNE plots colored by the total UMI counts. The third column is t-SNE plots colored by maximum probability for cluster assignment from DESC. The maximum probability was multiplied by 1000 (e.g., 800 means 0.8) for displaying purpose. The forth column is t-SNE plots colored by samples, which shows that the nuclei from different samples mixed well and the batch effect was removed effectively in clustering. (B) The boxplots of KL divergence based on embedding from DESC. (C) The 

4 

boxplots of KL divergence based on DESC embedding space (resolution was set at 0.15) and original expression space when varying the value of _K_ . 

5 



<!-- Start of picture text -->
A Mic End Ex In Ast Oli Ope<br>La 0|<br>3.0 @ 90%<br>Mic © 50%<br>End 25.. 0%Yo<br>g & 2.0<br>2<br>8 In 15<br>E Ast<br>= 1.0<br>Oli<br>0.5<br>Ope<br>SSESEZZSSSSIFLLIEESoe ee ee CeSS Ezie<br>mee o oe SeepGe,-* mn; Bei OaPred<br>wileye lee Miele Wow en ; P|.<br>asrecnes eo<br>“2: ©: €& Be: €2: Je]<br>wfeye wf s faye faye Wee ‘@. |:<br>eo Se & c=. eel<br>wy weye Vip Noe Whole jeje |<br><!-- End of picture text -->

**Fig. S3.** Gene expression plots for marker genes of different cell types. (A) The dotplot of the marker genes for each annotated cell type. (B) The t-SNE plots colored by known marker genes. (C) The t-SNE plots colored by cell type, total UMI counts and maximum probability for cluster assignment. 

6 



<!-- Start of picture text -->
A 40 B10<br>mH Ex mex<br>Bln aln<br>S 5 Oli & 5 Oli<br>= = Opec 8 © Opec<br>S HAst © ast<br>a 0.5 ® End a° 0.5 = End<br>F32 & Mici Pay=32 = Mic<br>Oooy [o}<br>0.0 0.0 se} + +<br>eR R uw w<br><<<+ netoi on& &<br>3/3 E3/E3 €3/63 €3/E4E3/E4 E3/E4 E3/E4 £3/E3 £3/E3 E3/E4 E3/E4 E3/E4 E3/E4 EA/E4 Ea/EA<br>C 49 DWT WW T WT WT WT R47H Wr Ra7H WT R47H WT_WT_WT R47H<br>mEx<br>Bln<br>s 5 Oli<br>5 § Opec<br>S B Ast<br>S 0.5 HEnd 95<br>2 = Mic<br>fi<br>oO<br>[o}<br>0.0 = 4 2 3 4 5 6 7 8 g 10 41 12 131415,<br>WT R47H eS5 crS|<br><!-- End of picture text -->

**Fig. S4.** Cell type proportions across samples with different pathology. (A) Cell type proportions in samples with different AT scores.  (B) Cell type proportions across different samples with _APOE_ genotypes.  (C) Cell type proportions in samples by _TREM2_ allele, samples with the wild type (WT) _TREM2_ allele, and samples with the R47H mutation for _TREM2_ . (D) Cell type proportion in each individual sample. 

7 



<!-- Start of picture text -->
A B<br>‘ow so0<br>020<br>i j<br>. 20<br>I: is |<br>/¢7 “fff a ye ff_fF<br>Co es > DO eS<br>pe Oligodendrocyte<br>SeeS2ESE2R22282282 28 GS 8 ES i By 3 a<br>: g i] g 5&8 g g28 8 33 eeeame* cd= a<br>E Cell type Astrocyte<br>Re sates aaa © Homeostatic = : Siete<br>PASE. © Motile: AR Pe can<br>y Ea Ba eS © Oli_microglia Excitatory nueron<br>2 7 REESE Lee | @ Astmicroglia a<br>OLA STEGEISE oa RRR? | xmicroglia<br>Pigs © ImoiGs a ee ae<br>ees © Microglia Macrophages ES OR, = :<br>tSNE1<br><!-- End of picture text -->

**Fig. S5.** Contamination analysis for initially identified microglia. (A) The violin plot of the number of expressed genes in the 7 subpopulations. (B) The violin plot of total UMI counts in the seven subpopulations. (C) The violin plot of marker genes for microglia, excitatory neurons, astrocytes, and oligodendrocytes in the 7 subpopulations. (D) The t-SNE plots colored by different marker genes (microglia, oligodendroctyes, astrocytes and excitatory neurons). (E) The t-SNE plot for the combined analysis with the Jakel _et al._ dataset to include ImOlGs and 

8 

Microglia_Macrophages. ImOlGs were mixed with Oli_microglia and Microglia_Macrophages were mixed with the main four subpopulations for microglia. 

9 



<!-- Start of picture text -->
A ARM vs Homeostatic Dystrophic vs Homeostatic<br>id og04q value) log 04g value)<br>7 a : z 4 be 40-20 «0 «20 40 60 80100<br>ee ——————— ees<br>ie sett dn nen es oe a —<—$—$—=<br>—— el<br>=S==S— tect re $=<br>——— ee ees<br>oo BS nh it —<br>B<br>Homeostatic ARM Motile Dystrophic<br>%<br>20 ear Fran Fa Fr<br>:<br>35 SLCIAS ° aay<br>A Frees Be zg0 yisasrs q, | TSE pwpep<br>| pro mong pew! F i Fy we<br>ef poe 20 s ax vir ni — Fao *<br>g roan pomon| | HSSe 5 ee 3 ‘<br>ee noseeit “ton |& fo gn q2 we EO 2 ha<br>fat [ae ca ree Ale oni 20- Mere<br>ford Bag aa “Bg: won, SDN<br>° : 7 ° - ops 0: 2<br>© os 6 4 8 # «+ 0 s @ © « o@ «4 @ @ ws 6 4 8<br>log2 fold change og2 fold change ‘log2 fold change: log2 fold change<br>Cc<br>Homeostasc ARM<br>GO DEGs: _Downreguated ‘ARM GODEGs: _ Upreguated GO DEGs: —# Downreguiated<br>Aree ee (So I<br>Hemeostat GO DEG Upreguated eae ae ohne en<br>No satay sgeantresuts —= — a= otoCassahenaet<br>——— a  — ni<br>ne — Le — —<br>oi 3 6 2 ry 6 2 ry<br>Motle 40910(q value) Dystophic 40910(@ value) og10(@ value)<br>Motle2GO DEGs: _Upreguiated GO DEGs: _ Downeguated GO DEGs: Unregulated<br>ge,— ——  —oe, —— DytoptiNosttstiay6 DEGs sigan Downreguatedruts<br>6 z ry 6 2 rr 6 2100<br>0910(@ value) -tog10(4 value) og10(q value)<br><!-- End of picture text -->

10 

**Fig. S6.** Differential expression (DE) and GO Enrichment analysis. (A) The GO enrichment items based on the DE genes between ARM vs homeostatic (left) and dystrophic vs homeostatic (right). The items in red are based on upregulated DE genes and those in blue are based on downregulated DE genes. There is no significant GO enrichment items on the DE genes between motile vs homeostatic. (B) DE genes between each subpopulation versus other subpopulations combined. Genes colored by blue are down-regulated and genes colored by red are up-regulated. (C) GO enrichment analysis based on the DE genes (one subpopulation versus the rest of the subpopulations combined). 

11 



<!-- Start of picture text -->
AB<br>‘<br>DPT_pseudotime ia<br>Horneagtati<br>Home®static ot \<br>jomeagtatic Wa: 08<br>~ ae , — ar! 06<br>le ° : 3 04<br>Dyatfophic 2 24 02<br>Dyst@phic ‘3. . é a<br>D E F<br>TREM2\ AT score\ APOE<br>a : © RA7H c- pas <@ ; eres<br>a wr 3 FS val © E4/E4<br><!-- End of picture text -->

**Fig. S7.** Alternative analyses of microglial subclusters using partition-based graphical analysis (PAGA) and ForceAtlas2. (A) PAGA graph of microglial subclusters highlights the relationship between the 4 microglial subpopulations: homeostatic, motile, ARM, and dystrophic. The distance between nodes and weights of the connecting lines represent the connectivity between subclusters.  (B) The ForceAtlas2 layout (Jacomy et al. 2014) of the microglial subclusters. ForceAtlas2, a force directed layout that recapitulates a physical system, allows interpretation of the subpopulations whereby nodes of each subpopulation repulse one another like charged particles, while the edges are meant to attract their respective nodes. This demonstrates how each subpopulation relates to one another and how they are interdependent. (C-F) The ForceAtlas2 plot with edges colored by (C) diffusion pseudotime, (D) _TREM2_ genotype, (E) AT score and (F) _APOE_ genotype. 

12 



<!-- Start of picture text -->
A B<br>Motile (FGD4) a :‘ .. , ARM (cD163)<br>a ‘ * , Q<br>&<br>/ ><br>il ><br>ce<br>?<br>“ON ‘<br>—6 —<br><!-- End of picture text -->

**Fig. S8.** Motile microglia and ARM staining in normal (A-T-) human brain tissue.  Normal cases were stained for (A) FGD4, a marker for motile microglia, which showed very rare (~2-3) cells per case with a small cell body and thin ramified processes, reminiscent of microglia. (B) CD163, the ARM marker, highlighted perivascular macrophages and was negative in the parenchyma. Images white balanced. Scale bar, 10 µm. 

13 



<!-- Start of picture text -->
A = B PU1 expression (all)<br>, - 3"i é 10. eo<br>. g ° ao of oe, of ¥<br>mg%e < a) ieso =><br>% sad z° ee e Oe<br>* £4 eo ® e<br>“*J a>5<br>* ‘<br>ae “@<br>a e _ * a € 0 £3/E3 E3/E4 E4/E4 £3/E3 E3/E4 E4/E4<br>Com expression (sex) D My intl<br>10 qi" pas Estimate” Std.Error value Pr>|t)<br>ge. - eel’ oe 98 at ee (intercept) 1074842 —-2.87577 3.738 0.000595.<br>3 aS Oa | > 2 TREM2RA7H 055504037719 —«1472—0.149176<br>cc] oe 2° we APOEES/EA 0.24069 041387 -0582 0564204<br>é,. eee? . 6 z ae ‘APOEES/ES 0.58602 (0.49638 1.181 0.244918<br>5 2 Male 867956 336080 ©2583 0013674*<br>2 2 ‘Age 0006487 0.03575. -1.815——0077277<br>e a __Male:Age 012522 0.04252_—-2.945 0.005422.<br>Female Male i<br><!-- End of picture text -->

**Fig. S9.** Sexual dimorphism of PU.1 microglial nuclei across cases. (A) IHC of PU.1 staining microglial nuclei in neocortex. Image white balanced. Scale bar, 10 µm. (B) A multiple linear regression model shows no statistical difference in PU.1 expression as a function of _TREM2_ R47H variant or varying _APOE_ genotypes. However, PU.1 expression decreases as a function of sex (* _p_ < 0.05) and age (. _p_ < 0.10). (C) PU.1 expression is decreased in females versus males, and decreases with age (D) in females. 

14 



<!-- Start of picture text -->
[seo|<br>DAM<br>Sppt Itgax mB<br><!-- End of picture text -->

**Fig. S10.** Venn diagram of shared upregulated DEGs in activated response microglia (Krasemann et al. 2017), disease-associated microglia (DAM), including stage 1 and stage 2 DAM (Keren-Shaul et al. 2017), microglial neurodegenerative phenotype (MGnD) (Sala Frigerio et al. 2019), and amyloid responsive microglia (ARM). 

15 

## **Table S1. snRNA-seq sample demographics and pathology with expanded autopsy cohort characteristics** 

|**Sample**<br>**Number**|**_APOE_**<br>**Genotype**|**_TREM2_**<br>**_c.140G>A,_**<br>**_p.Arg47His_**|**Sex**|**Age at**<br>**death**|**Post-**<br>**mortem**<br>**Interval**|**Clinical Diagnosis(es)**|**Neuropathological**<br>**Diagnosis**|**AT**<br>**score**|**snRNA-**<br>**seq**|**Immunohi**<br>**stochemis**<br>**try**|
|---|---|---|---|---|---|---|---|---|---|---|
|1|E3/E3|No|Male|70|36|Neurologically normal|Unremarkable adult brain|A-T-|x||
|2|E3/E3|No|Male|59|17|Neurologically normal|Primary age-related<br>tauopathy|A-T-|x||
|3|E3/E3|No|Male|84|23|Neurologically normal|Low ADNC|A+T-|x|x|
|4|E3/E4|No|Male|57|14|Neurologically normal|Low ADNC,<br>Cerebrovascular disease|A+T-|x||
|5|E3/E4|No|Male|88|17|Alzheimer's disease possible|Int ADNC|A+T-|x||
|6|E3/E4|No|Male|85|8|Mild cognitive impairment|Int ADNC|A+T-|x|x|
|7|E3/E4|Yes|Male|78|18|Frontotemporal dementia-NOS|High ADNC|A+T-|x|x|
|8|E3/E3|No|Male|85|16|Alzheimer's disease probable|High ADNC|A+T+|x||
|9|E3/E3|Yes|Male|82|9|Alzheimer's disease possible|High ADNC|A+T+|x|x|
|10|E3/E4|No|Male|86|6.5|Alzheimer's disease probable|High ADNC|A+T+|x||
|11|E3/E4|Yes|Male|60|12|Primary progressive aphasia,<br>Logopenic variant|High ADNC|A+T+|x|x|
|12|E3/E4|No|Male|71|4.5|Alzheimer's disease probable|High ADNC|A+T+|x||
|13|E3/E4|No|Male|54|18|Alzheimer's disease probable|High ADNC|A+T+|x||
|14|E4/E4|No|Male|74|18|Alzheimer's disease probable|High ADNC|A+T+|x||
|15|E4/E4|Yes|Male|61|11|Alzheimer's disease probable|High ADNC|A+T+|x|x|
||E3/E3|Yes|Female|89+|7|Alzheimer's disease probable|High ADNC|||x|
||E3/E3|Yes|Female|87|4|Amyotrophic lateral sclerosis|High ADNC, Amyotrophic<br>lateral sclerosis|||x|
||E3/E3|Yes|Male|64|16.5|Alzheimer's disease probable|High ADNC|||x|
||E3/E3|Yes|Female|66|6|Schizophrenia|Low ADNC|||x|
||E3/E3|Yes|Female|76|23|Alzheimer's disease probable|High ADNC|||x|
||E3/E3|Yes|Female|68|9|Alzheimer's disease probable|High ADNC|||x|
||E3/E3|Yes|Female|83|20|Dementia with Lewy bodies|High ADNC,<br>Cerebrovascular disease|||x|
||E3/E4|Yes|Female|80|7|Alzheimer's disease probable|High ADNC|||x|
||E3/E4|Yes|Male|89+|8|Alzheimer's disease probable,<br>Schizophrenia|Low ADNC|||x|
||E3/E4|Yes|Male|77|9|Alzheimer's disease probable|High ADNC|||x|
||E3/E4|Yes|Male|71|20|Alzheimer's disease probable|High ADNC, Amygdala-<br>predominant Lewy body<br>disease|||x|
||E3/E3|No|Female|76|10|Alzheimer's disease probable|High ADNC|||x|
||E3/E3|No|Female|83|10|Alzheimer's disease probable|High ADNC|||x|
||E3/E3|No|Female|87|16|Alzheimer's disease probable|High ADNC|||x|
||E3/E3|No|Male|62|12|Frontotemporal degeneration,<br>behavioral variant|High ADNC|||x|
||E3/E3|No|Male|86|17|Alzheimer's disease probable|High ADNC|||x|
||E3/E3|No|Male|82|39|Dementia-NOS|High ADNC|||x|
||E3/E3|No|Male|64|4|Dementia with Lewy bodies|High ADNC|||x|
||E3/E3|No|Male|64|22|Alzheimer's disease probable|High ADNC|||x|
||E3/E3|No|Male|60|3|Dementia with Lewy bodies|High ADNC, Amygdala-<br>predominant Lewy body<br>disease|||x|
||E3/E3|No|Female|68|22|Alzheimer's disease probable|<br>High ADNC, Amygdala-<br>predominant Lewy body<br>disease|||x|
||E3/E4|No|Male|78|17|Alzheimer's disease probable|Int ADNC|||x|
||E3/E4|No|Male|77|4|Frontotemporal degeneration,<br>behavioral variant|High ADNC|||x|
||E3/E4|No|Male|81|18|Alzheimer's disease probable|High ADNC|||x|
||E3/E4|No|Male|78|6.5|Alzheimer's disease probable|High ADNC,<br>Cerebrovascular disease|||x|
||E3/E4|No|Male|82|3|Alzheimer's disease probable|High ADNC|||x|



16 

|E3/E4|No|Male|89+|4|Alzheimer's disease probable|High ADNC|x|
|---|---|---|---|---|---|---|---|
|E3/E4|No|Female|89+|14|Alzheimer's disease probable|High ADNC,<br>Cerebrovascular disease|x|
|E3/E4|No|Female|80|12|Alzheimer's disease probable|High ADNC|x|
|E3/E4|No|Female|79|4|Alzheimer's disease probable|High ADNC, Amygdala-<br>predominant Lewy body<br>disease|x|
|E3/E4|No|Male|78|3|Alzheimer's disease probable|High ADNC,<br>Cerebrovascular disease|x|
|E3/E4|No|Male|71|4|Alzheimer's disease probable|High ADNC|x|
|E4/E4|No|Female|76|6.5|Alzheimer's disease probable|High ADNC|x|
|E4/E4|No|Male|59||Alzheimer's disease probable|High ADNC|x|
|E4/E4|No|Female|83|3.5|Vascular dementia|High ADNC|x|
|E4/E4|No|Female|83|16|Alzheimer's disease probable|High ADNC|x|
|E4/E4|No|Male|64|5|Alzheimer's disease probable|High ADNC|x|
|E4/E4|No|Male|78|12|Frontotemporal degeneration-NOS|High ADNC|x|
|E4/E4|No|Male|59|33|Alzheimer's disease probable|High ADNC|x|
|E4/E4|No|Male|67|10|Corticobasal degeneration|High ADNC|x|
|E4/E4|No|Male|64|18|Alzheimer's disease probable|High ADNC|x|
|E4/E4|No|Male|77|17|Mild cognitive impairment|High ADNC|x|
|E2/E4|No|Male|66|20|Neurologically normal|Primary age-related<br>tauopathy|x|
|E3/E3|No|Male|81|5|Schizophrenia, Dementia-NOS|Low ADNC|x|
|E3/E3|No|Male|83|18|Schizophrenia|Primary age-related<br>tauopathy|x|
|E3/E3|No|Male|84|20|Schizophrenia|Low ADNC|x|
|E3/E3|No|Male|76|4|Neurologically normal|Low ADNC|x|
|E3/E4|No|Male|89|12|Cognitively impaired|Low ADNC|x|



17 

**Table S2. Number of nuclei before and after quality control (QC) filtering** 

|**SAMPLE**<br>**ID**|**1**|**2**|**3**|**4**|**5**|**6**|**7**|**8**|**9**|**10**|**11**|**12**|**13**|**14**|**15**|**SUM**|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|**BEFORE**<br>**QC**|11084|11849|12026|6936|8901|11396|9405|13717|12182|11674|5658|8425|6422|5526|11236|146437|
|**AFTER**<br>**QC **|10894|11455|10492|6893|8550|10758|6390|13649|11193|11225|3476|7586|4849|2838|10991|131239|



## **Table S3. Number of nuclei by cell types across samples** 

|**SAMPLE ID**<br>**CELL TYPE**|**1**|**2**|**3**|**4**|**5**|**6**|**7**|**8**|**9**|**10**|**11**|**12**|**13**|**14**|**15**|**SUM**|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|**ASTROCYTE**|572|1062|1994|428|593|1027|1224|1505|1872|1426|584|855|823|527|1191|15683|
|**ENDOTHELIAL**|26|27|31|5|18|15|46|35|25|40|21|85|23|16|31|444|
|**INHIBITORY NEURON**|1202|918|1345|1370|1408|983|370|1058|1118|624|158|471|389|69|803|12286|
|**EXCITATORY NEURON**|2628|1796|4602|3570|4526|3570|1483|4812|2690|3239|844|1849|933|310|2324|39176|
|**MICROGLIA**|289|26|552|71|336|260|222|357|226|688|110|183|263|64|335|3982|
|**OLIGODENDROCYTE**|4931|5488|955|649|915|3938|2392|4584|3964|3622|1246|3338|1717|1296|5147|44182|
|**OLI PROGENITOR**|409|518|710|305|431|388|430|303|633|594|373|503|549|288|419|6853|
|**NONE**|837|1620|303|495|323|577|223|995|665|992|140|302|152|268|741|8633|
|**SUM**|10057|9835|10189|6398|8227|10181|6167|12654|10528|10233|3336|7284|4697|2570|10250|122606|



19 

## **<u>Table S4. Number of nuclei in microglia subpopulations across samples</u>** 

|**SMAPLE ID**|||||||||||||||||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|**SUBPOPULATIONS**|**1**|**2**|**3**|**4**|**5**|**6**|**7**|**8**|**9**|**10**|**11**|**12**|**13**|**14**|**15**|**SUM**|
|**HOMEOSTATIC**|173|2|0|3|1|10|0|28|3|6|0|0|0|0|3|229|
|**MOTILE**|6|7|2|0|3|47|143|111|14|320|45|94|119|35|201|1147|
|**ARM**|9|7|362|1|255|127|8|46|43|98|22|30|96|10|5|1119|
|**DYSTROPHIC**|0|0|112|10|17|11|20|5|0|52|13|5|29|4|0|278|
|**OLI_MICROGLIA**|81|9|8|15|10|44|24|82|134|121|8|35|12|11|96|690|
|**AST_MICROGLIA**|5|1|21|6|3|3|15|19|12|13|9|7|1|4|8|127|
|**EX_MICROGLIA**|15|0|47|36|47|18|12|66|20|78|13|12|6|0|22|392|
|**SUM**|289|26|552|71|336|260|222|357|226|688|110|183|263|64|335|3982|



## **Table S5. Unadjusted p-values of the differences across microglia subtypes using multivariate** **<u>data change point tests</u>** 

|**P values**|Motile|ARM|Dystrophic|
|---|---|---|---|
|Homeostatic|0.0010|0.0010|0.0090|
|Motile||0.0050|0.0010|
|ARM|||0.0010|



21 

## **Table** **<u>S6. Antibody list</u>** 

|**Antibody Name**|**Clone**|**Concentration**|**Host**|**Source**|**Catalog #**|
|---|---|---|---|---|---|
|Anti-ferritin light<br>chain|Polyclonal|1:30K(IHC)|Rabbit|Abcam|ab69090|
|Iba1|Polyclonal|1:1000(IHC)|Rabbit|Wako|019-19741|
|CD163|Monoclonal<br>(10D6)|1:100(IHC)|Mouse|Abcam|ab201461|
|NAB228|Monoclonal|1:40K(IHC)|Mouse|CNDR,Univ|of PA|
|PHF1|Monoclonal|1:2000(IHC)|Mouse|Gift from Dr.|Peter Davies|
|PU.1|Monoclonal<br>(7C6B05)|1:50(IHC)|Mouse|Biolegend|658002|
|CX3CR1|Monoclonal<br>(8E10.D9)|1:200(IHC)|Mouse|BioLegend|824001|
|FGD4|Polyclonal|1:100(IHC)|Rabbit|Novus|NBP1-<br>85532|



22 

**Data S1.** The DE gene lists of ARM, motile and dystrophic vs homeostatic 

**Data S2.** The DE gene lists of ARM, motile and dystrophic, and homeostatic (one versus rest) **Data S3.** GO enrichment analysis in Reactome pathways between ARM and dystrophic vs homeostatic. 

**Data S4.** GO enrichment analysis in Biological Processes ontology between ARM, motile, dystrophic and homeostatic (one versus rest) 

**Data S5.** The DE gene lists of ARM, Motile, and Dystrophic microglia using MetaCell data and significant ANOVA genes used in CSNs 

23 


