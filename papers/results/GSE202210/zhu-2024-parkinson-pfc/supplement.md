<!-- source: scitranslmed.abo1997_sm.pdf; backend: pymupdf4llm; pages: all -->
# scitranslmed.abo1997_sm



# Supplementary Materials for 

## **Single-cell transcriptomic and proteomic analysis of Parkinson’s disease brains** 

Biqing Zhu _et al._ 

Corresponding author: David A. Hafler, david.hafler@yale.edu; Sreeganga S. Chandra, sreeganga.chandra@yale.edu; Le Zhang, le.zhang@yale.edu 

_Sci. Transl. Med._ **16** , eabo1997 (2024) DOI: 10.1126/scitranslmed.abo1997 

### **The PDF file includes:** 

Materials and Methods Figs. S1 to S10 

### **Other Supplementary Material for this manuscript includes the following:** 

Data file S1 MDAR Reproducibility Checklist 

### **SUPPLEMENTARY MATERIALS AND METHODS** 

**Phospho-α-synuclein staining** . Immunocytochemistry and histopathology were performed on the prefrontal cortex obtained from the same cohort of brains as single nucleus transcriptomics and proteomics. Slabs of frozen prefrontal cortex that remained after sequencing were fixed in 10% neutral buffered formalin overnight at room temperature and then processed into paraffin blocks at the Yale Pathology Tissue Services Histology Core. Hematoxylin and Eosin (H&E) staining and immunohistochemical staining for phospho-serine-129 (pS129) α-Synuclein (Abcam; ab51253) were performed according to manufacturer’s protocol / product datasheet, and with appropriate controls. Quantitative scoring of synuclein pathology was performed in a blinded manner. Lewy neurite (LN) score was defined as the average number of pS129 positive Lewy neurites counted in 10 consecutive high-power fields (400x magnification). Similarly, the Lewy body score was defined as the average number of pS129 positive Lewy bodies counted in 10 consecutive high power fields. The combined quantitative Lewy pathology score was defined as the sum of the LN score and Lewy body score weighted by a factor of 10 (LN+10* Lewy body) in the prefrontal cortex. LN scores in the prefrontal cortex were also subdivided into semiquantitative scoring categories, as follows: “None” was defined LN score of zero; “Mild (+)” was defined as LN score > 0 to 2; “Moderate (++)” was defined as LN score > 2 to 5; and “Severe (+++)” was defined as LN score > 5. We calculated the Pearson correlation score for all genes expressed in ExN and the top 10% of the genes with positive correlation (>0.795) were analyzed. This unbiased GO analysis identified the top GO term to be highly synapse-specific, including neuron to neuron synapse (q = 0.0005), ion-channel complex (q = 0.0005) and postsynapse organization (q = 0.0009). This enrichment of synapse-related genes with a high pathology 

correlation suggests that the observed synaptic alterations (Fig. 1G) may contribute spread of pathology. Library size normalized counts were used to calculate the correlation with the pathology score. The normalization steps are as follows: 1. Subset all neuron cells from the dataset (excitatory and inhibitory) 2. For each gene, sum up all the counts in excitatory/inhibitory neurons in each individual -> Dimension: (#gene, 2 * 12) 3. For each individual, the total counts across all genes (summing up both cell types) is calculated as the individual-wise library size 4. Divide each entry of the matrix from step 2 by the corresponding sample library size from step 3. To calculate the normalized gene expression, we utilized the library size normalized counts. The detailed normalization steps are as follows: We first subset all the neuron cells from the dataset, including excitatory neurons and inhibitory neurons. Then, for each gene, we summed up all the counts in excitatory and inhibitory neurons within each individual to get the cell-type specific pseudobulk data. The individual-wise library size was calculated by summing up the counts among all genes for both neuron types. Finally, we divided each entry of the pseudobulk data by the sample library size to get the normalized gene expression matrix. 

**Label Free Quantitative (LFQ) mass spectrometry analysis.** LFQ sample preparation was carried out similar to that described in Henderson et al., 2015 ( _58_ ), but with slight updated modification. Brain tissue of control and PD samples were first dissolved in 400μL RIPA buffer containing protease with Phosphatase inhibitor cocktail and sonicated at 10% amplitude for 15 seconds with one second burst.  Sonicated samples were then centrifuged at 4 °C for 10 minutes at 14.6K RPM on a bench top centrifuge.  100μL of supernatant was transferred to a new tube for protein extraction with Chloroform:Methanol:Water method. Protein pellet was air dried, dissolved in 80-μl 8 M urea containing 0.4 M ammonium bicarbonate.  Protein amount was 

determined by NanoDrop and 50μg total protein amount was aliquoted and brought up to 80ul with 8 M urea containing 0.4 M ammonium bicarbonate.  Samples were then reduced with DTT for 10 minutes at 37 °C, and Cysteine were alkylated with iodoacetamide at room temperature for 30 minutes in the dark.  10 μL of 0.1 μg/μL LysC was then added for enzymatic digestion overnight at 37 °C; followed by that addition of 2 μL of 0.5 μg/μL trypsin with incubation at 37 °C for 6 hours. The digestion was quenched with 0.1% trifluoroacetic acid (TFA) then desalted utilizing a C18 UltraMicro Spin column (The Nest Group).  The effluents from the de-salting step were dried and re-dissolved in 5 μL 70 % FA and 35 μL 0.1 % TFA. An aliquot was taken to obtain total digested protein amount. A 1:10 dilution of Pierce Retention Time CalibrationMixture (Cat# 88321) was added to each sample prior to injecting onto the UPLC coupled Orbitrap Fusion mass spectrometer system for normalization of the LFQ data. 

Data Dependent Acquisition (DDA) LC MS/MS data collection for LFQ was performed on a Thermo Scientific Orbitrap Fusion connected to a Waters nanoACQUITY UPLC system equipped with a Waters Symmetry® C18 180 μm × 20 mm trap column and a 1.7-μm, 75 μm × 250 mm nanoACQUITY UPLC column (35 °C). The digests were diluted to 0.05 μg/μL with 0.1 % TFA prior to injecting 5 μL of each triplicate analysis in block randomized order. To ensure accurate identification and quantitation integrity, a resolution of 120,000 and 30,000 was utilized for MS and MS/MS data collection, respectively. MS and MS/MS (from Higher-energy C-Trap Dissociation (HCD)) spectra were acquired using a three second cycle time with Dynamic Exclusion on. All MS (Profile) and MS/MS (centroid) peaks were detected in the Orbitrap. Trapping was carried out for 3 min at 5 μl/min in 99 % Buffer A (0.1 % FA in water) and 1 % Buffer B [(0.075 % FA in acetonitrile (ACN)] prior to eluting with linear gradients that reach 25 % B at 150 min, 50 % B at 170 min, and 85 % B at 175 min; then back down to 3% at 182 min.. 

Two blanks (1st 100 % ACN, 2nd Buffer A) followed each injection to ensure there was no sample carry over. The LC–MS/MS LFQ data was processed with Progenesis QI software (Nonlinear Dynamics, version.4.2) with protein identification carried out using the Mascot search algorithm (Matrix Science, v. 2.7). The Progenesis QI software performs feature/peptide extraction, chromatographic/spectral alignment (one run was chosen as a reference for alignment), data filtering, and quantitation of peptides and proteins. A normalization factor for each run was calculated to account for differences in sample load between injections as well as differences in ionization. The normalization factor was determined by comparing the abundance of the spike in Pierce Retention Time Calibration mixture among all the samples. The experimental design was set up to group multiple injections from each run. The algorithm then tabulated raw and normalized abundances, and maximum fold change for each feature in the data set. The combined MS/MS spectra were exported as .mgf (Mascot generic files) for database searching. The Mascot search results were exported as .xml files using a significance cutoff of p < 0.05 and FDR of 1 % and then imported into the Progenesis QI software, where search hits were assigned to corresponding aligned spectral features. Relative protein fold changes were calculated from the sum of all unique and non-conflicting, normalized peptide ion abundances for each protein on each run. Additional downstream biostatistical analyses were conducted utilizing a custom R script. An uncorrected nominal P-value was used to determine significance in the proteomic analysis, as the differentially expressed protein analysis was conducted on individual-level data and we only have 12 subjects. To deal with the potential low-power issue, only raw p-values without any correction were used to identify differentially expressed proteins, which represents a disease trend. 



<!-- Start of picture text -->
A 6PDvs6HC | , . ‘ °<br>Pietonial Cortex Nuclei Isolation 10x Library Prep lumina Sequencing Data Anais<br>q — L — —-. _— —<br>B boHc01 Hco4 c PDOS PDOSue<br>I —= | | eee ]<br>== ] |<br>4 [see |<br>aly —— | __<br>| | | ee a<br>| —t—t f° |<br>tr | [oSfeeat<br>D Number of Genes E Numberof Nuctei F Number otReads per Nucleus #2 i<br>£ P=0.04<br>3500 400000 3”<br>: =<br>3000 . 10000 . 3°<br>2 . s 300000 “ 3Oo, — cS<br>° Ho PD<br>2500 200000 .<br>5000 Soo<br>2000 g P=0.02<br>100000 4 Boor<br>S<br>«<br>Ho PD HC PD Ho PD =<br>G Ho PD<br>rma_GRIN1 rna_SLC17A7 rna_GAD1<br>a,” > 4° 4° Pe<br>al eo Bis a! 3a! v , ee<br>of eG TS Pon a bee ;<br>00 10 0010 a ee)<br>UMAP_1 UMAP_1 UMAP_1<br>ra_AQP4 rma_ITGAM ra_MBP<br>sS5 100 I:25% 100 2 4¢ 100| eeSm2J 5 | F532<br>-10) ee)15 o13 7 . i?<br>0010 0010 a er)<br>UMAP_1 UMAP_1 UMAP_1<br>ra_PDGFRA rna_CLDN5 rna_CD3E<br>10 = 10 . 10<br>“ 34 any 3<br>Zo 2% 0. eS 6 2<br>=2a<br>515 13 1<br>10 ae) 6 710 °<br>0010UMAP_1 00UMAP_1 10 00UMAP_1 0<br><!-- End of picture text -->

**Figure S1. Single nucleus transcriptomics quality control of human brain prefrontal cortex** 

**in PD.** ( **A** ) Single nucleus RNA sequencing workflow of Parkinson’s disease (PD) human postmortem brain prefrontal cortex. ( **B** and **C** ) Bright filed images of single nucleus suspension (sucrose gradient ultracentrifugation isolated human brain nuclei) in healthy controls (HC) (B) and PD (C). ( **D** and **F** ) Single nucleus RNA sequencing quality controls of number of genes per nucleus in each individual (D), number of nuclei per individual (E), and number of reads per nucleus in each individual (F) (n = 6 PD and 6 HC). ( **G** ) UMAP plotting of brain cell type marker gene expression in the postmortem human brains of PD and HC (n = 77,384 nuclei, 6 PD and 6 HC). _GRIN1_ , neurons; _SLC17A7_ , excitatory neurons; _GAD1_ , inhibitory neurons; _AQP4_ , astrocytes; _ITGAM_ , microglia; _MBP_ , oligodendrocytes; _PDGFRA_ , oligodendrocyte precursor cells; _CLDN5_ , endothelial cells; _CD3E_ , brain-resident T cells. ( **H** ) Box plots of cell counts of brain-resident T cells (top panel, P = 0.04) and T cells proportion (bottom panel, P = 0.02) in PD or healthy controls (HC) with Wilcoxon Rank-Sum test. 



<!-- Start of picture text -->
A<br>i me<br>T Tan<br>PD<br>DAP DAPI<br>$ ©<br>HC<br>Petes [ee<br>B ipat+ Microglia © c1aat Microglia<br>2 * 4% 30 *<br>$ 204 ° $ :<br>= oe %<br>15 o 20<br>a) 2 .<br>g 10 3d ie<br>£ B10<br>o5=<br>a0. 2 °<br>HC PD HC PD<br><!-- End of picture text -->

**Figure S2. RNAscope** **_in situ_ hybridization quantification of IBA1 expressing and C1QA** 

**expressing microglial cells and their percentage in all brain cells in PD and healthy control** 

**brains.** ( **A** ) RNAscope images of _IBA_ and _C1QA_ in Parkinson’s disease (PD) or healthy control (HC) brains. Blue: DAPI; Red: _IBA_ ; Magenta: _C1QA_ . ( **B** ) QuPath quantification of RNAscope images for _IBA1_ expressing (IBA1+) microglial cells and their percentage in all brain cells (HC, n 

= 13,016 cells; PD, n = 8,678 cells, p = 0.0147). ( **C** ) QuPath quantification of RNAscope images 

for _C1QA_ expressing (C1QA+) microglial cells and their percentage in all brain cells (HC, n = 13,016 cells; PD, n = 8,678 cells, p < 0.0001). 



<!-- Start of picture text -->
A B cn<br>4 * cluster_id 4 wee<br>avneie @@ AstEndo ce . toe7<br>. © ew e an<br>: © bw : Sap<br>x aus 2 Oligo<br>Q3 . © Omg Qog °e F<br>gla ome 3 © oc<br>ot<br>°. * FA ° er ° e @<br>ager fe & age<br>a .B | group_id ee at<br>a ae or oo ee e en<br>Ve 4° ol aw ec &..° @| ew<br>2 oA ‘i Cd ex<br>as oo Mostzs 30 as oo Mostzs so<br>cluster_id<br>4 A@o noe 4 avee group_id© Hc<br>© Endo<br>Ap<br>7 : en ”<br>tw<br>* ee MG 2 cluster_id<br>3 . Ss @ Astro<br>g . = g © end<br>Fis *aesoPc = |4 © ew©<br>o. -_— 6 ©<br>fe | em - 2 bed<br>e: y ae aa g,| © ome<br>~~ @e e ° ee | evos % re a 0%-| eroo<br>: 0.0 @: a te 4<br>as oo Mosizs so as oo Mosizs so<br>00<br>1<br>i,<br>3<br>8<br>s<br>3<br>2. |<br>alt ® o etah or et eeA<br><!-- End of picture text -->

**Figure S3. Correlation analysis across all individuals and their biological variations, including sex, age, and PMI, using multidimensional scaling (MDS) of variable and pseudobulk information aggregating their single cell transcriptomic data of each individual.** 

( **A** ) Correlation between cell types in each individual and sex (F: female, M: male). ( **B** ) Correlation between cell types in each individual and age (broad age range of 70s, 80s, and 90s). ( **C** ) Correlation between cell types in each individual and PMI (hours). ( **D** ) Correlation between cell types in each individual and disease conditions (HC: healthy control, PD: Parkinson’s disease). ( **E** ) Violin and box plots of percent variation in gene expression explained by each variable, including cell type, individual (patient ID), PMI, age and sex. 



<!-- Start of picture text -->
A B *<br>Merge with DAPI EPHA6 goo<br>fl c gm -.<br>3é 00 : . éz”g iL<br>9 3Pad J =8 2<br>an Bo fem POM<br>= HCM POM =<br>& te 3<br>is<br>3, 1 5g 20. =<br>3 Bas: H<br>. > ;<br>fa}a &2 2, ©« 10-<br>i He<br>zu FA<br>i &<br>Go go<br>5 Hem Pom 5 HM POM<br>2 2<br>D E<br>Merge with DAPI PLCG2 2s F as<br>‘A ns 2 60<br>3 : a<br>8.4 ° z ‘<br>s<br>o§4<br>Ed ;A * $”<br>é ;<br>eo HEM POM gog eM POM<br>g * 3" *<br>8 Zo<br>sé &<br>a ze oe<br>re 35 s. :<br>gSes 9 3 3<br>=< 00: 2 6.<br>eM POM we OM<br><!-- End of picture text -->

**Figure S4. RNAscope** **_in situ_ hybridization validation of differentially expressed genes in PD and healthy control brains.** ( **A** ) RNAscope images of _EPHA6_ and _CBLN2_ in male Parkinson’s disease (PDM) or male healthy control (HCM) brains. Blue: DAPI; Red: _EPHA6_ ; Magenta: _CBLN2_ . ( **B** ) QuPath quantification of RNAscope images for _EPHA6_ (HCM, n = 13,219 cells; PDM, n = 8,963 cells). Upper panel: _EPHA6_ positive cell percentage in all cells, p = 0.0025; Lower panel: average _EPHA6_ probe copies per cell, p = 0.0537. ( **C** ) QuPath quantification of RNAscope images for _CBLN2_ (HCM, n = 13,219 cells; PDM, n = 8,963 cells). Upper panel: _CBLN2_ positive cell percentage in all cells, p = 0.0059; Lower panel: average _CBLN2_ probe copies per cell, p = 

0.0267. ( **D** ) RNAscope images of _PLCG2_ and _HSP90AA1_ in male Parkinson’s disease (PDM) or male healthy control (HCM) brains. Blue: DAPI; Red: _PLCG2_ ; Magenta: _HSP90AA1_ . ( **E** ) QuPath quantification of RNAscope images for _PLCG2_ (HCM, n = 16,071 cells; PDM, n = 11,543 cells). Upper panel: _PLCG2_ positive cell percentage in all cells, p = 0.4832; Lower panel: average _PLCG2_ probe copies per cell, p = 0.0218. ( **F** ) QuPath quantification of RNAscope images for _HSP90AA1_ (HCM, n = 16,071 cells; PDM, n = 11,543 cells). Upper panel: _HSP90AA1_ positive cell percentage in all cells, p = 0.0773; Lower panel: average _HSP90AA1_ probe copies per cell, p = 0.0018. 



<!-- Start of picture text -->
Ag SNCA z PRKN 5 UCHLI 3 PINK<br>5: nc Bt ne Be we BS He<br>Cetenty ee ee eeee ce<br>z ‘ty ‘hy ‘ty<br>a PARK7 z LRRK2 E, avpraaa z Giayr2<br>F SAAS SEES Bs FU8SEES4 Bsa]F SARS| EGET Bs F& SARSalauolllld Eeeee* Bs<br>3 HTRAZity 3 PLA2GE‘ently 3 FBXO7‘ety 3 vPs35‘ty<br>5: ne 5 he BS he B23 He<br>ee‘erty a ec)al TEMES EEE<br>3, ‘ety ‘acy ‘ery<br>5S EIFAG1 wo q,BF DNAJCE we z§E SYNJt we 32 DNAJC13 Ho<br>Cetenty ee eeeeee<br>z ‘ently ‘ety tenty<br>wo BS Be r<br>5: CHCHD2 z VPS13C. z GBA<br>F SAAS EEES 8 SAE EeeS F SARASEGES<br>‘Identity Identity. Identity<br>B<br>: :<br>vpswc; e . . . e e . . . . e . . .<br>2m) . - o2<br>g rues se * verge Expression<br>: ~<br>aR . . . . . . e .<br><!-- End of picture text -->

**Figure S5. Cell-type Specific Expression of PARK genes and GWAS candidate genes in brains of patients with PD.** ( **A** ) Violin plots showing cell-type-specific differential expression of PARK genes and _GBA_ in major neuronal and glial brain cell types in human brains PD compared to healthy controls (HC). **(B** ) Dot plots showing cell-type specific expression of known PARK genes and _GBA_ in human PD brains versus healthy control (HC). 



<!-- Start of picture text -->
PARK Gene Pearson Correlation<br>VPS35 = e@ e@<br>VPSi3C=<br>UCHL1 = e@ e@<br>SYNJ1+ @<br>SNCA* e@ e@<br>PRKN = e@ value<br>PLA2G6 = e@ mn<br>PINK1= e@ e@ 05<br>2 PARK7=- r ) r )<br>@  urRK2- e 9.0<br>HTRA2= e@ e@<br>GIGYF2- r ) 05<br>FBXO7 =<br>EIF4G1- r ) @<br>DNAJC6 = r )<br>DNAJC13 = e@<br>CHCHD2= e@ e@<br>ATP13A2* @<br>ExN_PD inn"PD<br><!-- End of picture text -->

**Figure S6. Dot Plot for correlation scores on PARK genes between Lewy body pathology** 

**score and gene expression in excitatory neurons and inhibitory neurons.** 



<!-- Start of picture text -->
A B<br>HC PD<br>dusters dusters<br>ss “RES<br>== Se<br>4 7 > seme >a oad=<br>\ J] - ~<br>7) // RE = Ext =e<br>S ce a SSR eds<br>~N ~~<br>c D E<br>GOpeinpathwayseneriched in PD ExN1 GO pathwaysts neuter eriched destain PD ExN2 GO pathwaysyocipe.joneptelanianiieieseriched in PD ExN3<br>1508 eee asec omni tested Pre erPp to<br>ieee HES Reser ar meneame frst<br>Ee ee ts iis eer cee ee ieee<br>_ ioe eee oer oe eee<br>ee ere ica ton eeancaee™<br>USiea eaters Eageueres<br>fee oeceemaes ot is caer<br>fistton| Hee beeen Ca wy SS<br>Po payee td Efi on<br>iaemetcme =e a eee<br>tea Rremrs ace a HS Reedesc<br>‘13607 Ceajmeton rgneaton 17008 Cnonge ranspor 1.80.03 Reguatonof s e cretond<br>1S eee tees rey ia Frc 7r g<br>eee Se eta Heh pa<br>teeeeceentt Heimat fo<br>fe ee ae pen pomeaesenmmc bebe lime<br>SESE reat aneye 2 eeogaaee ><br>a<br>a pa eaters<br>F G<br>SYN2 dynamics in HC SYN2 velocity in HC ‘SYN2 expression in HC GO pathways eriched in PDT cells.<br>iH Cz — a<br>SYN2 dynamics in PD SYN2 velocity in PD SYN2 expression in PD rene Remains romones ame<br>—_ ‘ae nme ys process<br>i ‘ os& <2— 3SaaSree<br>iH 3wg , SY ws+ ee{28 eeeeae oman<br>bs ~ 3 ~ 000 '5.7e-06 Myeloid cel diterentiation<br>eset<br><!-- End of picture text -->

**Figure S7. Single cell RNA velocity field describes transcriptional dynamics of neuronal and** 

**glial cell types in PD brain.** ( **A** and **B** ) Single cell RNA velocity filed projected on to UMAP plot 

of either healthy control (HC) (A) or Parkinson’s disease (PD) (B) human brains. Arrows show the local average velocity evaluated on a regular grid. ( **C** to **E** ) Gene ontology (GO) pathway 

analysis of PD enriched genes identified by RNA velocity analysis in excitatory neuron subcluster 1 (ExN1) (C), excitatory neuron subcluster 2 (ExN2) (D), and excitatory neuron subcluster 3 (ExN3) (E). ( **F** ) Transcriptional dynamics, velocity and expression of _SYN2_ in HC or PD. ( **G** ) Gene ontology (GO) pathway analysis of PD enriched genes identified by RNA velocity analysis brain-resident T cells. 



<!-- Start of picture text -->
A pos B poo1 C x01<br>pathology score 11.9 pathology score 0.1 pathology score 0<br>ne bi © nb?<br>ee ne ee<br>Wa Ay Ged wg Ne Yes<br>~ e .<br><!-- End of picture text -->

**Figure S8. Single cell RNA velocity field of transcriptional dynamics of neurons and glia in** 

**individual PD or HC brain.** ( **A** ) Single cell RNA velocity filed projected on to UMAP plot of PD05 with the highest pathology score of 11.9. ( **B** ) Single cell RNA velocity filed projected on to UMAP plot of PD01 with the lowest pathology score of 0.1. ( **C** ) Single cell RNA velocity filed projected on to UMAP plot of healthy control HC01 with the pathology score of 0. 



<!-- Start of picture text -->
Aw. B c<br>M14:<br>m- | M13:<br>“ os M12<br>M11 —log(pval)<br>a “el 8B3 m0Mog:<br>0 2 Mos:<br>sa<br>“ veon MOT’ 9.466946<br>$.. seat) on Bre<br>@ i . & Mos.<br>Sow Mos<br>2 .<br>a Mo2:<br>re sof Oligo_ROt<br>Oligo RNA modules<br>es E F<br>[EAN ROT EXN POZE{BN RNAFOGEXNmodulesAOAExN POBEXN AOS “|“| «|<br>Q soar J j<br>F Fr iS- E 5-<br>by E a -|<br>G<br>ExN_RO1 (Mos InN_RO2 M06 Astro_RO3- (MO5,<br>00<br>(oro<br>MG_RO9 MO5 Oligo_RO1 M05 OPC_RO2 MO5<br>ase { @ | se as 2s<br>eT (6.0%) (53%) (88.9%) (159)<br><!-- End of picture text -->

**Figure S9. Correlations of protein modules and RNA modules in each brain cell type by WGCNA analysis.** ( **A** ) Association of protein and RNA levels in excitatory neurons. ( **B** ) Association of protein and RNA levels in OPCs. ( **C** ) Association of protein and RNA modules in oligodendrocytes. ( **D** ) Association of protein and RNA modules in astrocytes. ( **E** ) Association of protein and RNA modules in inhibitory neurons. ( **F** ) Association of protein and RNA modules in 

microglia. ( **G** ) Significant overlaps between protein modules (M) and cell-type specific RNA modules (R) with overlapped gene numbers and percentages. 



<!-- Start of picture text -->
A B<br>Overlapping downregulated pathway with MG early AD (Sun et al. 2023) Overlapping downregulated pathway with MG late AD (Sunet al.2023)<br>rus rector aby<br>prose bg<br>arose raea<br>° ' “-log(p_value) * ° ° ‘ “-log(p_value) * .<br>c Overlapping upregulated pathway between MG in PD and MG in early AD (Sun et al. 2023)<br>postive renlabn cf rarnoprei<br>regain ofie a dtrrtaton<br>rewon dean<br>alona-bta Teal acvaton<br>‘wouleton of neo cl-colschenon<br>relent col-eal echesen<br>sosiie regan cf opekine pecan}<br>"col cteretaon<br>ragton ot ynpocite terran<br>raglctonromeosaasofrubeTeuloyecal-celtel citerertatonches af eaa<br>postive repuaione! enya cael aches<br>oatinoreplanf leaeto corto<br>poate reguatonot‘vnorete cotatereruabon eanesen<br>° ° log(p_value) . ”<br>D Overlapping upregulated pathway between MG in PD and MG in late AD (Sun et al. 2023)<br>seinncttemmese<br>sexisonotnicoye eran<br>"rutintT eke<br>reps mpidene tase pach epee penne ety<br>rope mst rxorve<br>rege epee cy<br>Tet ees sar pe<br>mya npn on a<br>rminepenrnte<br>E : 7 F ~log(p_value) , °<br>Overlapping downregulated pathway between ExN in PD Overlapping downregulated pathway between InN in PD<br>andCALB1+ Neurons (Kamath et al; and CALB1+ Neruons (Kamath et alf<br>“ -log(p_value) © “ ‘ -log(p_value)<br><!-- End of picture text -->

**Figure S10. Comparison of microglial single nucleus transcriptomic datasets between PD and AD, and comparison of neuronal single nucleus transcriptomic datasets between PFC and DA neurons in PD.** ( **A)** Top overlapping downregulated pathways between PD microglia and AD microglia at early stage of AD (Sun et al. 2023). ( **B)** Top overlapping downregulated pathways between PD microglia and AD microglia at late stage of AD (Sun et al. 2023). ( **C** ) Top overlapping upregulated pathways between PD microglia and AD microglia at early stage of AD (Sun et al. 2023).  ( **D** ) Top overlapping upregulated pathways between PD microglia and AD microglia at late stage of AD (Sun et al. 2023).  ( **E** ) Top overlapping downregulated pathways in PD between neurons in prefrontal cortex and CALB1-expressing dopamine neurons in substantial nigra (Kamath et al. 2022). ( **F** ) Top overlapping upregulated pathways in PD between neurons in prefrontal cortex and CALB1-expressing dopamine neurons in substantial nigra (Kamath et al. 2022). The y-axis lists the names of the overlapping pathways. The x-axis shows the negative log p value of the overlapping pathways in PD brain prefrontal cortex single nucleus transcriptomic dataset. 


