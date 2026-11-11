<!-- source: s13024-025-00903-3.pdf; backend: pymupdf4llm; pages: all -->
# s13024-025-00903-3

Molecular Neurodegeneration 

Chen _et al. Molecular Neurodegeneration_ (2025) 20:124 https://doi.org/10.1186/s13024-025-00903-3 

## **RESEARCH** 

# DAP12 deletion reduces neuronal SLIT2 and demyelination and enhances brain resilience in female tauopathy mice 

## **Open Access** 



Hao Chen<sup>1</sup> , Li Fan<sup>1</sup> , Qi Guo<sup>2</sup> , Man Ying Wong<sup>1</sup> , Jingjie Zhu<sup>1</sup> , Nessa Foxe<sup>1,3</sup> , Winston Wang<sup>1,8</sup> , Aviram Nessim<sup>1</sup> , Gillian Carling<sup>1,3</sup> , Bangyan Liu<sup>1,3</sup> , Chloe Lopez-Lee<sup>1,3</sup> , Yige Huang<sup>1,3</sup> , Sadaf Amin<sup>1</sup> , Tark Patel<sup>4</sup> , Sue-Ann Mok<sup>4</sup> , Won-min Song<sup>5</sup> , Bin Zhang<sup>5</sup> , Shiaoching Gong<sup>1</sup> , Qin Ma<sup>2</sup> , Hongjun Fu<sup>6,7</sup> , Li Gan<sup>1,3*</sup> and Wenjie Luo<sup>1,3*</sup> 

#### **Abstract** 

**Background** Pathogenic tau accumulation drives neurodegeneration in Alzheimer’s disease (AD). Enhancing the aging brain’s resilience to tau pathology would lead to novel therapeutic strategies. _DAP12_ ( _DNAX-activation protein 12_ ), highly and selectively expressed by microglia, plays a crucial role in microglial immune responses. Previous studies have shown that tauopathy mice lacking _DAP12_ exhibit higher tau pathology but are protected from tau pathologyinduced cognitive deficits. However, the exact mechanism behind this resilience remains elusive. 

**Methods** We investigated the effects of _DAP12_ deletion on tau pathology, as well as tau-induced brain inflammation and neurodegeneration, in homozygous human _Tau P301S_ transgenic mice. In addition, we conducted single-nucleus RNA sequencing of hippocampal tissues to examine cell type-specific transcriptomic changes at the single-cell level. Furthermore, we utilized the CellChat package to profile cell-cell communication in the mouse brain and investigated how these interactions are affected by tau pathology and _Dap12_ deletion. 

**Results** We demonstrated that _Dap12_ deletion reduced tau processing in primary microglia and increased tau pathology in female tauopathy mice, with minimal effects on males. Despite this, _Dap12_ deletion markedly reduced brain inflammation, synapse loss, and demyelination, indicating enhanced resilience to tau toxicity. Single-cell transcriptomic profiling revealed that _Dap12_ deletion blocked tau-induced alterations in microglia, neurons, and oligodendrocytes. CellChat analysis identified aberrant tau-induced SLIT2 signaling from excitatory neurons to oligodendrocytes. _Dap12_ deletion suppressed _Slit2_ upregulation and mitigated demyelination, while lentiviral- _Slit2_ overexpression induced myelin loss in tauopathy mice. Elevated SLIT2 levels were associated with demyelination in tauopathy mouse model and human AD brains. Spatial transcriptomics revealed a spatial correlation of _SLIT2_ expression and tau pathology in AD brain tissue. 

**Conclusions** Our study identifies a novel DAP12-dependent mechanistic link between upregulated _Slit2_ expression in excitatory neurons and oligodendrocyte-dependent myelination loss in tauopathy. Despite elevating tau load, the 

*Correspondence: Li Gan lig2033@med.cornell.edu Wenjie Luo wel2009@med.cornell.edu Full list of author information is available at the end of the article 



> © The Author(s) 2025. **Open Access** This article is licensed under a Creative Commons Attribution 4.0 International License, which permits use, sharing, adaptation, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons licence, and indicate if changes were made. The images or other third party material in this article are included in the article’s Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included in the article’s Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a copy of this licence, visit  h t t p : / / c r e a t i v e c o m m o n s . o r g / l i c e n s e s / b y / 4 . 0 /. The Creative Commons Public Domain Dedication waiver ( h t t p : / / c r e a t i v e c o m m o n s . o r g / p u b l i c d o m a i n / z e r o / 1 . 0 /) applies to the data made available in this article, unless otherwise stated in a credit line to the data. 

Page 2 of 21 

Chen _et al. Molecular Neurodegeneration_ (2025) 20:124 

absence of microglial _Dap12_ ameliorates neuroinflammation and improves brain functions in tauopathy mice. Our study suggests that selectively targeting the toxic aspects of DAP12 signaling while preserving its beneficial functions may be a promising strategy to enhance brain resilience in AD. 

**Keywords** Brain resilience, DAP12, Tau toxicity, oligodendrocytes, Demyelination, SLIT2 

#### **Background** 

The accumulation of toxic tau in the brain correlates significantly with synapse loss, impaired neuronal function, and cognitive decline in Alzheimer’s disease (AD) and other heterogeneous tauopathies [1–5]. Unraveling the biological mechanisms that underlie toxic tau-induced neurodegeneration and brain toxicity is of paramount importance in the battle against these devastating diseases. Microglia play a pivotal role in instigating taurelated neurodegeneration. In human genetic studies, microglia have been shown to have high expression of numerous AD risk genes, and in recent investigations using tau mouse models, depleting microglia effectively reduced tau seeding activity [6, 7], curbed neuroinflammation, and mitigated tau-related neurodegeneration [8, 9]. This strongly supports the notion that microglia contribute to tau-driven neurodegeneration in AD. However, the precise mechanisms through which microglia mediate tau toxicity remain largely undefined. 

_DNAX-activation protein 12 (DAP12)_ , also known as _TYRO protein tyrosine kinase-binding protein (TYROBP)_ , is selectively expressed by microglia. This adaptor protein contains an immunoreceptor tyrosine-based activation motif (ITAM), with certain variants linked to early-onset AD [10]. By binding with microglial receptors such as Triggering Receptor Expressed on Myeloid cells 2 (TREM2), a major AD risk factor, DAP12 triggers various cellular processes, including phagocytosis, proliferation, and the regulation of inflammatory cytokines [11–13]. Network analyses highlight DAP12 as a key driver in sporadic late-onset AD, which typically presents with fewer genetic indicators, implying that DAP12 may be an important regulator of tauopathy [14]. Single-cell transcriptomics studies have revealed DAP12’s essential role in transitioning microglia into a disease-associated state, termed disease-associated microglia (DAM) [15]. In an amyloid mouse model, deletion of _Dap12_ significantly impairs the formation of microglial barriers around plaques, leading to exacerbated dystrophic neurites adjacent to plaques and increased plaque-associated tau pathology [16], while the overall amyloid burden remains unchanged [17]. Similarly, in tauopathy mouse model, loss of DAP12 enhances tau pathology, promoting tau seeding and spreading [18]. These findings indicate that DAP12 activity helps to contain both amyloid plaque and tau pathologies and that its absence could worsen disease progression. Paradoxically, however, inactivation of _DAP12_ normalizes aberrant microglial signaling 

associated with AD pathology, ameliorates abnormal electrophysiological activity, and improves cognitive deficits in both amyloid and tauopathy mouse models [18–20], indicating that removal of DAP12 confers brain resilience in response to the toxicities of AD pathologies. These conflicting findings raise important questions about the relative contributions of neuronal pathological proteins versus subsequent immune responses to functional and clinical outcomes. Further investigation is needed to elucidate the mechanisms of brain resilience and the roles of microglial DAP12 signaling across multiple cell types in disease contexts. 

In this study, we investigated the specific effects of _Dap12_ deletion across multiple brain cell types, including microglia, oligodendrocytes and neurons by crossing homozygous _P301S tau_ transgenic mice [21] with _Dap12_ - deficient mice [22]. We found that _Dap12_ deletion exacerbated tau pathology while simultaneously ameliorating brain inflammation, particularly interferon signaling, and providing protection against synapse loss. To further explore the underlying mechanisms, we performed single-nuclei RNA sequencing analysis (snRNAseq), which revealed that _Dap12_ deletion abolished the emergence of disease-associated microglia and altered transcriptomes of excitatory neurons (EN) and oligodendrocyte lineage cells. Notably, we identified a DAP12-dependent mechanistic link between upregulated _Slit2_ expression in EN and oligodendrocyte-dependent myelination loss in tauopathy. These findings uncover a previously unrecognized _Dap12_ -dependent microglial pathway that contributes to tau-dependent oligodendrocyte toxicity and demyelination in AD. 

#### **Methods** 

##### **Animals** 

Mice were housed in groups of no more than five per cage, with access to food and water ad libitum. They were kept in a pathogen-free barrier facility under controlled conditions at a temperature of 21–23 °C, humidity ranging from 30% to 70%, and a 12-hour light/12-hour dark cycle. Homozygous human _Tau P301S_ transgenic mice [21] obtained from Dr. Michel Goedert at the MRC Laboratory of Molecular Biology, Cambridge, UK, were crossed with _Dap12_<sup>_−/−_</sup> mice [22] provided by Dr. Lewis Lanier at the University of California, San Francisco. This crossbreeding resulted in the generation of _P301S Dap12_<sup>_+/−_</sup> mice. Subsequent crossings of F1 litters led to the production of both _Dap12_<sup>_+/+_</sup> and _Dap12_<sup>_−/−_</sup> mice, 

Page 3 of 21 

Chen _et al. Molecular Neurodegeneration_ (2025) 20:124 

along with their corresponding _P301S_ transgenic littermates. For all analyses, mice were analyzed at the age of 6 months. Except for bulk RNAseq analysis, which included both males and females, all other analyses used only female mice. All experimental procedures involving mice were conducted in accordance with ethical guidelines and were approved by the Institutional Animal Care and Use Committee of Weill Cornell Medicine. 

##### **Human brain samples** 

The tissues used for this study were the mid-frontal cortices from brains of age-matched patients with AD and non-dementia controls. Samples were obtained from the University of Pennsylvania brain bank and Mount Sinai Hospital. All brains were donated after consent from the next-of-kin or an individual with legal authority to grant such permission. Brain tissues of University of Pennsylvania brain bank and Mount Sinai Hospital used in this study are not considered identified “human subjects” and are not subject to IRB oversight. The institutional review board has determined that clinicopathologic studies on de-identified postmortem tissue samples are exempt from human subject research according to Exemption 45 CFR 46.104(d)(2). Additional information about the donors can be found in the supplementary Table 8. 

##### **Primary microglial culture** 

Following established protocol [23], primary microglia were isolated from the hippocampi and cortices of 0-3-day-old mouse pups. The isolated brain tissues were rinsed with Dulbecco’s Phosphate-Buffered Saline (DPBS), and the meninges were carefully removed. Subsequently, the brain tissues were minced, followed by treatment with 0.05% trypsin at 37 °C for 20 min. The trypsinization process was halted by adding 20% FBS/ DMEM media, after which the digested tissues were gently triturated to generate a cell suspension. This suspension was then subjected to centrifugation at 200 x g for 15 min, and the pellet was resuspended in 10% FBS/ DMEM. The resuspended cells were plated onto T-75 flasks coated with poly-D-lysine (PDL), facilitating the formation of mixed glial cultures. These cultures were maintained in 10% FBS/DMEM supplemented with 5ng/ ml granulocyte-macrophage colony-stimulating factor (GM-CSF). By the twelfth day, when the cultures had reached confluence, microglia were isolated from the glial layer by subjecting the flasks to gentle shaking at 400 rpm for a duration of 2 hours. The microglia that floated were subsequently seeded onto plates coated with PDL at a density of 75,000 cells/cm<sup>2</sup> . They were then cultured in 10% FBS/DMEM without GM-CSF for a 24-hour period before being employed in assays involving the phagocytosis and processing of tau fibrils. 

##### **Tau fibril uptake and retention after processing by cultured microglia** 

Microglia were seeded into eight-well chamber slides at a density of 1 × 10<sup>5</sup> cells per well and incubated overnight. Cells were then treated with 1 µg/ml of 0N4R tau fibrils, prepared as described previously [24] in 10% FBS/ DMEM for 2 h. After incubation, cells were washed with PBS and fixed with 4% paraformaldehyde (PFA) for 15 min at room temperature. 

For the tau chasing assay, microglia were first exposed to 0N4R tau fibrils for 2 h, after which the tau-containing medium was replaced with fresh 10% FBS/DMEM. At 12- and 24-hour time points post-treatment, cells were washed with PBS and fixed with 4% PFA. 

Immunostaining was performed using rabbit antihuman tau antibodies (Dako, A0024, 1:500), followed by Alexa Fluor 568-conjugated goat anti-rabbit IgG (Invitrogen, A-11004, 1:200). Nuclei were counterstained with DAPI. Representative images were acquired using a ZEISS microscope at a magnification of 63× magnification. Intracellular tau was detected using Dako tau antibody and tau positive signals per cell were quantified using ImageJ (NIH). 

##### **Bulk RNA sequencing** 

Freshly perfused mouse brains were dissected to isolate the cortices. The cortices were flash-frozen and then stored at -80 °C. For RNA extraction, the cortices were thawed on ice for a duration of 30 min and then RNA isolation from the cortex tissue was carried out following the manufacturer’s protocol (PureLink™ RNA Mini Kit, Thermo Fisher). The isolated RNA samples were then sent to the Weill Cornell Medicine Genomics Core for assessment of RNA quality and integrity. Following successful quality control, RNA-seq libraries were prepared for sequencing using the NovaSeq platform. 

##### **Isolation of nuclei from frozen mouse brain tissue** 

The protocol for isolating nuclei from frozen mouse brain tissue was adapted from previous studies with modifications [25, 26]. All procedures were done on ice or at 4 °C. In brief, mouse brain tissue was placed in 1,500 µl of nuclei PURE lysis buffer (Sigma, NUC2011KT) and homogenized with a Dounce tissue grinder (Sigma, D8938-1SET) with 15 strokes with pestle A and 15 strokes with pestle B. The homogenized tissue was filtered through a 35 μm cell strainer and was centrifuged at 600 × g for 5 min at 4 °C and washed three times with 1 ml of PBS containing 1% BSA, 20 mM DTT, and 0.2 U µl<sup>− 1</sup> recombinant RNase inhibitor. Then the nuclei were centrifuged at 600 × g for 5 min at 4 °C and resuspended in 500 µl of PBS containing 0.04% BSA and 1× DAPI, followed by FACS sorting to remove cell debris. The FACSsorted suspension of DAPI-stained nuclei was counted 

Page 4 of 21 

Chen _et al. Molecular Neurodegeneration_ (2025) 20:124 

and diluted to a concentration of 1,000 nuclei per microliter in PBS containing 0.04% BSA. 

##### **Droplet-based single-nuclei RNA-seq** 

For droplet-based snRNA-seq, libraries were prepared with Chromium Single Cell 3’ Reagent Kits v3 (10× Genomics, PN-1000075) according to the manufacturer’s protocol. cDNA and library fragment analysis were performed using the Agilent Fragment Analyzer systems. The snRNA-seq libraries were sequenced on the NovaSeq 6000 sequencer (Illumina) with 100 cycles. Gene counts were obtained by aligning reads to the mouse genome (mm10) with Cell Ranger software (v.3.1.0) (10× Genomics). To account for unspliced nuclear transcripts, reads mapping to pre-mRNA were counted. Cell Ranger 3.1.0 default parameters were used to call cell barcodes. We further removed genes expressed in no more than three cells, cells with a unique gene count over 4,000 or less than 300, and cells with a high fraction of mitochondrial reads (>5%). Potential doublet cells were predicted and removed using DoubletFinder [27] for each sample. 

##### **Ambient RNA removal using Cellbender [28]** 

The raw_feature_bc_matrix.h5 file was generated using Cell Ranger software. This file was then processed using the Cellbender remove-background command to create a new matrix.h5 file. Subsequently, this file was read into Seurat, where the raw data underwent further cleaning with DoubletFinder and SoupX [29]. After these steps, the file was utilized in the Seurat pipeline. 

##### **Sn-RNAseq data analysis by Seurat package** 

Normalization and clustering were done with the Seurat package v4.0.0. In brief, counts for all nuclei were scaled by the total library size multiplied by a scale factor (10,000), and transformed to log space. A set of 2,000 highly variable genes were identified with FindVariableFeatures function based on a variance stabilizing transformation (vst). Principal component analysis (PCA) was done on all genes, and t-SNE was run on the top 15 PCs. Cell clusters were identified with the Seurat functions FindNeighbors (using the top 15 PCs) and FindClusters (resolution = 0.1). For each cluster, we assigned a celltype label using statistical enrichment for sets of marker genes and manual evaluation of gene expression for small sets of known marker genes. The subset() function from Seurat was used to subset each cell types. Differential gene expression analysis was done using the FindMarkers function and MAST [30]. For pseudobulk analyses, we aggregated the expression values from all nuclei from the same cell type for genotype dependent differential expression. 

##### **Gene network and functional enrichment analysis** 

Gene network and functional enrichment analysis were performed by QIAGEN’s Ingenuity® Pathway Analysis (IPA®, QIAGEN Redwood City, www.qiagen.com/ingenuity, Version 01-22-01) or by GSEA with molecular signatures database (MSigDB) [31, 32]. Significant DEGs and their log2fold change expression values and FDR were inputted into IPA for identifying canonical pathways, biological functions, and upstream regulators. Significant DEGs were input into GSEA ( h t t p : / / w w w . g s e a - m s i g d b . o r g / g s e a / m s i g d b / a n n o t a t e . j s p) to identify hallmark and gene ontology terms. The p-value, calculated with the Fisher’s exact test with a statistical threshold of 0.05, reflects the likelihood that the association between a set of genes in the dataset and a related biological function is significant. A positive or negative regulation z-score value indicates that a function is predicted to be activated or inhibited. 

##### **Mouse and human brain immunohistochemistry and imaging** 

For mouse brain tissue, Dulbecco’s phosphate-buffered saline (DPBS) was used for immunohistochemistry. Four brain sections per mouse that contain a series of anterior to posterior hippocampus were washed to remove cryoprotectant and then permeabilized by 0.5% Triton X-100. After blocking in 5% normal goat serum (NGS) for 1 h, brain sections were incubated with primary antibodies in the same blocking buffer overnight at 4 °C. Sections were then washed by DPBS containing 0.1% Tween-20 and incubated with Alexa-conjugated secondary antibodies for 1 h at room temperature in blocking buffer. After washing, sections were mounted on glass slides with ProLong Gold Antifade Mounting media. 

For human AD brain tissues, slides were placed for 10 min at 60 °C in an oven and then de-paraffinized by washing with xylene three times for 5 min, 100% ethanol two times for 2 min, 95% ethanol for 2–5 min, and deionized water 3 times for 2 min. For antigen retrieval, the slides were placed in working Citrate buffer (Electron Microscopy Sciences, Cat # 64142-08) and placed in a pressure cooker (Cuisinart) at high pressure for 15 min. The slides were cooled to RT and washed with cool deionized water three times for 2 min. Sections were washed with 1x PBS three times for 2 min and incubated with 1x TrueBlack (Biotium) in 70% ethanol for 30 s. The reaction was stopped by placing the slides in 1x PBS and further washing with 1x PBS three times for 2 min. Sections were blocked with 5% normal donkey serum in 1x PBS for 1 h and incubated with antiSLIT2 (1:500, ThermoFisher Scientific, Cat # PA5-31133, RRID: AB_2548607) and anti-MBP (1:600, Sigma, Cat # MAB386, RRID: AB_94975) diluted in 1% normal donkey serum in 1x PBS solution overnight in a humidified slide 

Page 5 of 21 

Chen _et al. Molecular Neurodegeneration_ (2025) 20:124 

chamber. The following day, the slides were then washed in 1x PBS three times for 2 min and incubated with AF 488 donkey anti-rabbit (1:500) and AF 568 donkey antirat (1:500) diluted in 1% normal donkey serum in 1x PBS solution for 1 h in a humidified slide chamber. The slides were washed in 1x PBS three times for 2 min and incubated with Hoechst 33,342 diluted (1:1000, Thermo Fisher Scientific; Cat # 62249) in 1x PBS for 15 min. The slides were washed in 1x PBS three times for 2 min and covered with Vectashield mounting medium without DAPI (Vector Laboratories; Cat # H-1000-10). Three imaging fields in the gray matter of the same section were captured using Zeiss Apotome 3 microscope and SLIT2 mean intensity of each section was quantified using analyzed with ImageJ (NIH, RRID: SCR_003070). 

The primary antibodies used for immunohistochemistry were as follows: anti-IBA1 (1:500, Fujifilm Wako, Cat # 019-19741, RRID: AB_839504), anti-MC1 (1:500, a kind gift from P. Davies), anti-OLIG2 (1:500, Sigma, Cat # ZMS1019, No known RRID), anti-MBP (1:800, Sigma, Cat # MAB386, RRID: AB_94975), anti-GFAP (1:800, Abcam, Cat # ab7260, RRID: AB_305808), anti-phosphoTau (Ser202,Thr205) (AT8) (1:1000, ThermoFisher Scientific, Cat # MN1020, RRID: AB_223647), anti-P2RY12 (1:600, Biolegend, Cat # 848002, RRID: AB_2650633), anti-CD68(1:600, BioRad, Cat # MCA1957GA, RRID: AB_324217), anti-GFP(1:1000, Abcam, Cat # ab6673, RRID: AB_305643) and anti-SLIT2 (1:400, ThermoFisher Scientific, Cat # PA5-31133, RRID: AB_2548607). The secondary antibodies used for immunohistochemistry were as follows: Goat anti-rabbit 488 (1:600, Invitrogen, Cat # A11070, RRID: AB_142134), Goat anti-rabbit 568 (1:600, Invitrogen, Cat # A11036, RRID: AB_10563566), Goat anti-mouse 568 (1:600, Invitrogen, Cat # A11031, RRID: AB_144696), Goat anti-rat 568 (1:600, Invitrogen, Cat # A11077, RRID: AB_2534121), and Donkey anti-goat 488 (1:600, Invitrogen, Cat # A11055, RRID: AB_2534102). Images for MC1 and IBA1 quantification were acquired on Zeiss microscope using 20x objective and analyzed with ImageJ (NIH). All images were first set the threshold manually, then the auto-measurements were performed by using the macros program in ImageJ. Regions of interest including the hippocampus and cortex were hand-traced. MC1 + areas were measured by ImageJ, whereas OLIG2 + cell numbers were counted with the Analyze Particles function. 3D structure of microglia was reconstructed using the Imaris software as described before [33]. Experimenters performing imaging and quantification were blinded. 

##### **Lentivirus packaging** 

Cells were seeded into 10-cm dishes at a 1:10 ratio. After approximately two days, when the cells reached approximately 80% confluency, transfection mixtures were 

prepared for each plasmid as follows: 1 µg of the transfer plasmid derived from the FUGW construct by replacing the Ubc promoter with an EF1α promoter, in which either GFP alone (control Lentivirus) or the mouse Slit2 variant 1 followed by T2A-GFP (Lenti- _Slit2_ ) was placed under the control of the EF-1α promoter, and 2 µg of a second-generation packaging mix (psPAX [Addgene #12260] and pMD2.G [Addgene #12259], mixed at a 1:1 molar ratio) were diluted in Opti-MEM I Reduced Serum Medium (Thermo Fisher Scientific, Cat. No. 31985070). Separately, TransIT-LT1 (Mirus Bio, Cat. No. MIR6600) was also diluted in Opti-MEM and incubated at room temperature for 5 min. The diluted DNA solution was then added to the diluted Lipofectamine 3000 (Thermo Fisher Scientific, Cat. No. L3000015), gently mixed by inversion, and incubated at room temperature for an additional 15 min. Volumes were scaled according to the number of 10-cm plates used, following the manufacturer’s protocol. The resulting transfection mixture was added dropwise to the HEK293T cells, and plates were gently swirled to ensure even distribution. At 48 h post-transfection, the culture medium was collected into 50-mL conical tubes and replaced with fresh medium. At 72 h, the medium was collected again and pooled with the previous collection. The combined supernatant was filtered through a 0.45-µm PVDF syringe filter into a new 50-mL conical tube. To concentrate the viral particles, cold Lenti-X Concentrator (Takara Bio, Cat. No. 631232) was added at one-third the volume of the filtered supernatant, mixed thoroughly, and stored at 4 °C for 24 h. Following incubation, the mixture was centrifuged at 1,500 g for 45 min at 4 °C. The supernatant was carefully removed, and the viral pellet was resuspended in 200 µL of DPBS (Thermo Fisher Scientific, Cat. No. 14190144), then stored at − 80 °C. 

##### **Stereotaxic injection** 

Mice were anesthetized using 2% isoflurane and positioned in a stereotaxic frame (Kopf Instruments). Tau P301S mice aged 2–3 months received stereotaxic injections into dentate gyrus of the hippocampus at a rate of 0.5 µL/min. Each mouse was injected with 2 µL of control lentivirus (right side) or mouse _Slit2_ lentivirus (left side). The stereotaxic coordinates for the dentate gyrus were anterior-posterior (Y) − 2.0 mm, medial-lateral (X) ± 1.3 mm, and dorsal-ventral (DV) − 1.7 mm. Brain tissue was collected 4 weeks post-injection by PBS perfusion and post fixation. The brains were sectioned and analyzed by immunohistochemistry. 

##### **Western blotting** 

Total brain cortex lysates were prepared in radioimmunoprecipitation assay buffer (RIPA) [1% NP-40, 0.5% sodium deoxycholate, and 0.1% sodium dodecyl (lauryl) 

Page 6 of 21 

Chen _et al. Molecular Neurodegeneration_ (2025) 20:124 

sulfate]. Protein (20ug) was separated by a 12% SDSPAGE gel, then transferred to a polyvinylidene difluoride (PVDF) membrane. After blocking in TBS buffer (20 mM Tris-HCl, 150 mM sodium chloride) containing 5% (wt/ vol) nonfat dry milk for 1 h at room temperature, the membranes were then probed with proper primary and secondary antibodies, which was followed by developing with Super Signal West Pico chemiluminescent substrate (#34577; Thermo Scientific, Rockford, IL). Data analysis was performed by Image lab 6.1 (Bio-Rad, Hercules, CA, RRID: SCR_014210). The following primary antibodies were used: rabbit anti-phospho-AKT (Ser473) (1:1,000, Cell Signaling Technology, Cat # 4060, RRID: AB_331589), rabbit anti-total-AKT (1:2,000, Cell Signaling Technology, Cat # 4691, RRID: AB_915783), rabbit anti-phospho-STAT3 (Ser727) (1:1,000, Cell Signaling Technology, Cat # 9134, RRID: AB_331589), mouse antitotal-STAT3 (1:3,000, Cell Signaling Technology, Cat # 9139, RRID: AB_331757), rabbit anti-phospho-ERK1/2 (Thr202/204) (1:1,000, Cell Signaling Technology, Cat # 4370, RRID: AB_2315112), rabbit anti-total-ERK1/2 (1:3,000, Cell Signaling Technology, Cat # 9102, RRID: AB_330744), rabbit anti-GAPDH (1:10,000, GeneTex, Cat # GTX100118, RRID: AB_1080976), mouse anti-PSD95 (1:1,000, Abcam, Cat # ab2723, RRID: AB_303248), rabbit anti-GAPDH (1:5,000, Cell Signaling Technology, Cat # 2118, RRID: AB_561053), and rabbit anti-Beta3-Tubulin (1:5,000, Cell Signaling Technology, Cat # 5568, RRID: AB_10694505). The following secondary antibodies were used: HRP-goat anti-Mouse IgG (1:2,000, Jackson, Cat # 115-035-146, RRID: AB_2307392), HRP-goat antiRabbit IgG (1:2,000, Jackson, Cat # 111-035-144, RRID: AB_2307391). 

##### **Multiplex bead-based immunoassay** 

The frontal cortex lysates were prepared by RIPA buffer with sonication at 2 °C for 5 min at 30% amplitude with 5 s and 2 s pulse. Then the samples were centrifuged at 20,000 x g for 15 min, and the resulting supernatant was collected for analysis using the MILLIPLEX MAP Mouse phosphor and total multi-pathway 9-plex Magnetic Bead Kit (Millipore, Cat.# 48-680MAG) on a MagPix System. For measuring cytokines and chemokines, the frontal cortex was homogenized in Reassembly Buffer (RAB), followed by centrifugation for 20 min at 50,000 x g at 4 °C. The supernatant was then collected and mixed with an equal amount of RIPA buffer, followed by another centrifugation step for 20 min at 50,000 x g at 4 °C. The resulting supernatant was used for analysis using the MILLIPLEX MAP Mouse Cytokine/Chemokine Magnetic Bead kit (Millipore, MCYTMAG-70 K-PX32) on a MagPix System. 

##### **Spatial transcriptomic analysis of SLIT2 and ROBO1 using public Visium datasets** 

To further validate the correlation between the expression of SLIT2, ROBO1, and AD pathological regions, we visualized the expression distribution of the genes in six publicly available 10x Visium spatially resolved transcriptomics (SRT) datasets [34]. These datasets included adjacent sections with pathological tau stained by AT8, consisting of three control cases and three AD cases. First, we preprocessed and integrated the six Visium datasets following the steps outlined in [34]. After excluding noise spots as previously described [34], all spots were divided into five groups, including AT8 + spots group and neighboring levels 1–3 spots groups by the distance from AT8 + spots in AD cases and one control spot group in control cases. The gene module scores of the _Slit2_ and _Robo1_ were calculated using the function “AddModuleScore” by default parameters to indicate relative average expressions of gene in five spot groups using Seurat (v4.1.1). The scores of the gene set can be referred to as the gene activity. They are calculated by subtracting the aggregated expression of control feature sets from the average expression of the gene set at the single-spot level. Next, gene module scores of the gene set were visualized using the function “geom_violin” by R package ggplot2 (v3.3.5). The mean of module scores among five groups was compared using one-way analysis of variance (ANOVA) and the mean of module scores between each pair of the five groups was compared using Wilcoxon rank sum test, both performed with the function “compare_means” in R package ggpubr (v0.4.0). 

##### **Data availability** 

Six SRT 10x Visium datasets were downloaded from Gene Expression Omnibus (GEO: GSE220442). The AT8 + spot annotations and the cloupe files for 10x Visium datasets can be found at:  h t t p s : / / b m b l s . b m i . o s u m c . e d u / s c r e a d / s t o f a d - 2. 

##### **Statistics** 

The sample size for each experiment was determined based on previous publications [24, 35]. All in vitro experiments were performed with a minimum of three biological replicates. Mean values from at least three independent experiments were used for computing statistical differences. All in vivo experiments were performed with a minimum of four mice per genotype. All in vivo data were averaged to either individual mouse (microglia number counts), individual section (MC1, AT8 tau), or individual microglia (Imaris morphology analysis), and mean values were used for computing statistical differences. Data visualization was done with Graphpad and R package ggplot2. Statistical analyses were performed with Graphpad prism 9.0 (t-test, one-way and two-way 

Page 7 of 21 

Chen _et al. Molecular Neurodegeneration_ (2025) 20:124 

ANOVA) (Graphpad, San Diego, California). Values are reported as mean ± standard error of the mean (SEM) or standard deviation (SD). Mann–Whitney test was used when the normality test is not passed. One-way ANOVA was used to compare data with more than two groups. Two-way ANOVA was used for groups with different genotypes and/or time as factors. Tukey’s and Sidak’s post-test multiple comparisons were used to compare the statistical difference between designated groups. All P-values of enrichment analysis are calculated by righttailed Fisher’s exact test. _P_ < 0.05 was considered statistically significant. 

#### **Results** 

##### **Dap12 deletion elevates Tau inclusions but ameliorates gliosis** 

Microglia process pathogenic tau via internalization [6, 23, 24]. To investigate the role of DAP12 in this process, we exposed primary microglia derived from neonatal _Dap12_<sup>_+/+_</sup> or _Dap12_<sup>_–/–_</sup> mice to tau fibrils for 2 h and assessed tau phagocytosis. _Dap12_ deficiency did not alter tau internalization (Supplementary Fig. 1A, B and supplementary Table 1). However, following a 2-hour tau exposure, we replaced the medium and quantified intracellular tau retention after 12 h. _Dap12_<sup>_–/–_</sup> microglia retained significantly more intracellular tau than _Dap12_<sup>_+/+_</sup> microglia, indicating impaired tau processing (Fig. 1A, B and supplementary Table 1). 

To evaluate _Dap12’s_ role in vivo, we crossed _Dap12_ knockout mice with homozygous human _Tau P301S_ transgenic mice (referred to as tau+), which develop robust tau pathology in the entorhinal cortex (EC) and hippocampus by 5–6 months of age [21, 36]. Given the high prevalence of AD in women, our analyses focused on female mice [37, 38]. Immunohistochemistry with the AT8 antibody, which detects tau phosphorylated at Ser202/Thr205 [39, 40], revealed a significant increase in tau inclusions in the EC of _Dap12_ -/- _tau_ + mice at 6 months of age (Fig. 1C, D, supplementary Table 1). Thioflavin S staining confirmed increased beta-sheet-rich tau species in the EC (Fig. 1E). Similarly, we observed elevated hippocampal tau inclusions using the MC1 antibody, which detects AD-relevant conformational tau species (supplementary Fig. 1C, D, and supplementary Table 1). 

In homozygous _tau P301S_ mice, tau-induced gliosis emerges by 2 months and intensifies by 5–6 months of age when tau pathology peaks [21, 36]. Despite the increased tau pathology, _Dap12_ deficiency significantly attenuated microgliosis, as evidenced by reduced IBA1 (Fig. 1F, G, and Supplementary Fig. 1E-G). Furthermore, we observed decreased CD68 expression, a marker for disease associated microglia (Fig. 1H-J), as well as a reduction in reactive astrocytes, as shown by GFAP 

staining (Fig. 1K, L and supplementary Table 1). These findings demonstrate that while _Dap12_ deletion exacerbates tau accumulation, it concurrently suppresses microgliosis and astrogliosis, consistent with prior reports by Haure-Mirande et al. [18]. 

##### **Dap12 mediates proinflammatory signaling in the tauopathy mouse brain** 

To assess the role of DAP12 in neuroinflammation, we used multiplex immunoassays to measure signaling pathway activation in the cortex of 6-month-old female _Dap12_<sup>_+/+_</sup> _tau_<sup>_+_</sup> mice. _Dap12_ deletion significantly decreased levels of phosphorylated-AKT (p-AKT), -ERK (p-ERK), -JNK (p-JNK), -P38 (p-P38), -STAT3 (p-STAT3), and -NFkB (p-NFkB) (Fig. 2A, supplementary Fig. 2A, and supplementary Table 2). Western blot analysis confirmed a significant decrease in the p-ERK(Thr202/204)/ total ERK and p-AKT(Ser473)/total AKT ratios (Fig. 2BD), indicating that _Dap12_ deficiency dampens ERK and AKT pathway activation. 

To investigate transcriptional consequences, we performed bulk RNA sequencing of the frontal cortex (Supplementary Fig. 2B and supplementary Table 2). In female tauopathy mice, _Dap12_ deletion downregulated key inflammatory pathways such as cytokine storm signaling, TREM1 signaling, and interferon (IFN) responsesthat ࣧ are otherwise activated by tau pathology (supplementary Fig. 2B-D, supplementary Table 2). Notably, _Dap12_ deletion normalized 136 tau-induced differentially expressed genes (DEGs). Gene set enrichment analysis (GSEA) revealed that these DEGs were enriched in IFN-α and IFN-γ signaling pathways (Fig. 2E, supplementary Table 2). In contrast, only 7 DEGs were altered by _Dap12_ deletion in male tauopathy mice, suggesting a sex-specific regulatory mechanism associated with DAP12 (supplementary Fig. 2B, supplementary Table 2). Transcriptional factor analysis using the Gene Transcriptional Regulation Database identified multiple transcriptional factors as key regulators of the DAP12-dependent DEGs, including NFkB1/REL, consistent with its known role in microglial activation and tau spreading and toxicity (Fig. 2F and supplementary Table 2) [24]. Additional upstream regulators predicted to be inhibited by _Dap12_ deletion included IRF3, IFNG, and IRF7 (Fig. 2G and supplementary Table 2). Mechanistic network analysis using Ingenuity Pathway Analysis (IPA) further confirmed suppression of tauinduced IFN signaling in _Dap12-/- tau +_ mice (Fig. 2H and supplementary Table 2). 

To validate the transcriptomic data, we quantified proinflammatory cytokines and chemokines using multiplex ELISA. _Dap12_ deletion significantly reduced cortical levels of CXCL10/IP-10(Cxcl10), IL-6, MCP-1(Ccl2), and MIG(Cxcl9) (Fig. 2I and supplementary Table 2). These cytokines and chemokines are directly or indirectly 

Page 8 of 21 

Chen _et al. Molecular Neurodegeneration_ (2025) 20:124 



<!-- Start of picture text -->
A = "<br>fibrilsTaux a - . B<br>Chasing oh 12h 24h & 120 2B 3b<br>ye 2 100<br>ge 80 p=0.015<br>£g 60<br>= 40<br>. &” 0 i224<br>20um| ® ‘ "<br>Dako(TAU)Dapi a 2 Chasing lasing TimeTime (h (h)<br>c D Eo<br>ence eae eare 5]! 2 100<br>-<br>F oS<br>SE Bisiacatyme Be o 6<br>Bieter) icber tes & als<br>WATS Se Se oe bOnm z 5<br>OY Hel<br>H ri J<br>EC 8s * BF *<br>nod * Be 5,71 88 57<br>F, « ey 4); gy 4):<br>ag p54 at 3]: St 3];<br>ie 72 : 2 $2 *leg<br>IBA1CD68 20um ge jlMla Bo i Pal<br>a & wet OB +/+ -/-<br>kK t<br>bo | ee eis<br>pApsterns Isr SOR i ere<br><!-- End of picture text -->

**Fig. 1** _Dap12_ deletion reduces microglial tau processing, elevates tau burden but dampens gliosis in tauopathy mouse brains. **A** - **B** ) The processing of tau fibril internalized by microglia. Tau fibrils were incubated with microglia for 2 h followed by a 12–24 h chase in tau-free medium. Quantification of Tau positive area ( **B** ). Unpaired student t-test. _n_ = 3 independent experiments. **C** - **D** ) Representative images and quantification of AT-8<sup>+</sup> area in the entorhinal cortex (EC) of female homozygous 6-month-old tauopathy mice. Scale bar: 50 μm. Unpaired student t-test, *** _p_ <0.001. _n_ = 16 mice for _Dap12+/+ tau+_ , _n_ = 24 mice for _Dap12-/-tau+_ . **E** ) Quantification of Thioflavins+ neurons in the EC of female homozygous 6-month-old tauopathy mice. Unpaired student’s t-test; ** _p_ <0.01. _n_ = 18 mice for _Dap12+/+ tau+_ , _n_ = 25 mice for _Dap12-/- tau+_ . **F** - **G** ) Representative images and quantification of IBA1<sup>+</sup> area in the EC of female homozygous 6-month-old tauopathy mice. Scale bar: 50 μm. Unpaired student’s t-test, **** _p_ <0.001. _n_ = 18 mice for _Dap12+/+ tau+_ , _n_ = 26 mice for _Dap12-/-tau+_ . **H** - **J** ) Representative images and quantification of CD68<sup>+</sup> area and counts within individual cells in the EC areas. Scale bar: 20 um. Mixed-effects model under repeated measurement, * _p_ <0.05. _n_ = 23 sections from _n_ = 10 mice for _Dap12+/+ tau+_ , _n_ = 27 sections from _n_ = 10 mice for _Dap12-/- tau+_ . **K** - **L** ) Representative images and quantification of GFAP<sup>+</sup> area in the EC of female homozygous 6-month-old tauopathy mice. Scale bar: 50 μm. Unpaired student’s t-test: * _p_ <0.05. _n_ = 18 mice for _Dap12+/+ tau+_ , _n_ = 26 mice for _Dap12-/- tau+_ 

Page 9 of 21 

Chen _et al. Molecular Neurodegeneration_ (2025) 20:124 



<!-- Start of picture text -->
A -/- taut vs +/+ taut B C -/- taut vs +/+ taut<br>prAkt p-ERK punk aq x<br>£202 al £0.08,2 °FEF 3 0.25)0.20- KKK DAK +/+ taut ee--tau+ <— 75kDa S08© 0.6) i4<br>815 § 0.06. 3 ois. Cea Quigg<br>$1.0=2 $2 0.04 e2 0.104 B|& Totalotal  AktAltee]a 75-— 75 Zan¥ F021! |<br>“00. ee ot Sla = | Xoo<br>p-P38 = 0.00 = 0.00 [>] (ser727) mia ao alt<br>06, ** £0015 p-Stas** c¢ 20, p-NFKB* p-ERK1/2 +50—75 @e 1.0 ex<br>eels $ C1 ono) —a i a). 57 2 os<br>B41 B®  Bo010} o 3 1S +50 BE06<br>201 |°| FY 20.005 2" +37 & <0.<br>«e | ©g «gos sh —§—$——$ ey=7 =a OG0<br>00 ++ ole 0.000: +t oe 0.0. +l ob He“le<br>E -/- tau+ vs +/+ tau+<br>-/- tau+ vs +/+ taut Hallmarks F Transcription Factors<br>Genes Overlap CRED |<br>INTERFERON<br>_GAMMA RESPONSE |mes 1 '° ey | oY<br>INTERFERON ALPHA RESPONSE | A ane| Genes Overap<br>IL6_JAK_STATS_SIGNALING | [I 7 OvAT! | 40<br>‘ALLOGRAFT_REJECTION | 6 MLLTS |SE 30<br>os eS NFKs' | a<br>-log(p.value) oe zz<br>ws |o 10 2% wa<br>~logip.value)<br>G_ Upstream Regulator H -/- tau+ vs +/+ tau+ I -/- tau+ vs +/+ tau+<br>More #* * *<br>[——nibieg Less<br>IRF3. confidence confidence so 20 _"<br>IFNG @-2 od Activation > Fay ° E151 0 § °<br>ee. inhibition 2] 2 A 8 Fy<br>IRF7 e-. » 7 =—Leadsto Inhibitioniit = 100 g@ | [ee] 2g4 * of<br>usP22 @-2 \\ Findings inconsistent ical a o [|<br>STATI IX with prediction ae ae +e<br>e-. \ ** ns ns<br>TLR4 @-8 | \ \ 7 on on<br>TICAM1Nos2} @-3 / i > =Ef ° | = Bol, . =Ee °<br>mypss} @-28 1 MN 22 B2 | eo& 8 BisBis] 8<br>@-31 \ \: oS as $ oe. pla<br>o 10 2030 40 ¥ <i = ce 2" i<br>~log(p.value.of.overlap) @) [es] & 5 fal ° Les ‘<br>+e +e oh +e<br><!-- End of picture text -->

**Fig. 2** Removal of _Dap12_ suppresses brain inflammation in tauopathy mice. **A** ) Phosphorylation levels of AKT (pS473), ERK (pT185/pY187), JNK (pT183/ pY185), P38 (pT180/pY182), STAT3(pS727), and NF-κB (p65, pS536) of frontal cortex lysates measured by cell signaling multiplex immunoassay. Unpaired student’s t-test. **** _p_ <0.0001, *** _p_ <0.001, ** _p_ <0.01, * _p_ <0.05. _n_ = 8 mice/genotype. **B** - **D** ) Western blot and quantification (C-D) of the phosphorylated and total AKT, STAT3, and ERK of frontal cortex lysates. Unpaired student’s t-test: ** _p_ <0.01. _n_ = 3 mice/genotype. **E** - **F** ) Hallmark pathways ( **E** ) and Transcription factors (TFs) ( **F** ) predicted by GSEA for 136 DEGs induced by tau and reversed by Dap12 deletion. **G** ) Upstream regulators predicted by IPA for 260 DEGs downregulated by Dap12 deletion in tauopathy mice. **H** ) Diagram of the interferon activation network predicted by IPA upstream regulator analysis in ( **G** ). **I** ) Levels of IP-10, IL-6, MCP-1, MIG, IL1α, and IL1β measured by multiplex cytokine/chemokine assay. _n_ = 6 mice/genotype ( _n_ =5 for MCP-1 _Dap12_ -/-, MIG _Dap12_ +/+ and _Dap12_ -/-). Unpaired student’s t-test: ** _p_ <0.01, * _p_ <0.05, ns: not significant 

regulated by interferon signaling [41–43] or modulated by NF-κB and ERK pathways (supplementary Fig. 2E-G). 

**Dap12 drives the shift of homeostatic microglia to the disease-associated state in the tauopathy mouse brain** Our results thus far demonstrated that _Dap12_ deficiency ameliorated inflammatory responses and reversed tauinduced transcriptomic changes in tauopathy mouse 

brains. To dissect cell type-specific mechanisms, we next performed single nuclei RNA sequencing (snRNA-Seq) on hippocampal tissue from female mice at 6 months of age across four genotypes. Given recent findings that single-nucleus transcriptomic datasets can suffer from neuronal, ambient RNA contamination in glial populations [44]. To effectively minimize neuronal ambient RNA contamination, we applied the CellBender algorithm 

Page 10 of 21 

Chen _et al. Molecular Neurodegeneration_ (2025) 20:124 

to remove background signals [28, 44] (supplementary Fig. 3A). Afterwards, rigorous quality control steps were taken to eliminate sequencing reads derived from multiplets using DoubletFinder [27] as well as to exclude lowquality nuclei based on thresholds for gene counts, UMI counts, and the percentage of mitochondrial genes per nucleus (Supplementary Fig. 3B, C). Subsequent unsupervised clustering yielded 93,585 high-quality nuclei (Supplementary Fig. 3D, E), which clustered into transcriptional distinct clusters representing major brain cell types (Supplementary Fig. 3F, G). 

We first focused on the impact of _Dap12_ deletion on microglial transcriptomic profiles. Microglia expressing _Cx3cr1_<sup>_+_</sup> _P2ry12_<sup>_+_</sup> _Csf1r_<sup>_+_</sup> (Supplementary Fig. 3G) were subclustered into four distinct subpopulations based on subcluster marker genes (Fig. 3A, Supplementary Fig. 4A, supplementary Table 3). MG1, one of the predominant clusters in non-transgenic mouse brains (+/+) (Fig. 3A, B), was enriched in homeostatic marker genes (Fig. 3C) and closely correlated with a homeostatic microglial signature (supplementary Fig. 4B). In contrast, MG3, prominent in tauopathy mice (Fig. 3A, B), exhibits elevated expression of proinflammatory DAM genes such as _Apoe_ , _Ctsb_ , _Cd9_ , and _Trem2_ (Fig. 3C, supplementary Fig. 4C, supplementary Table 3). Pathway analysis of upregulated DEGs in MG3 compared to MG1 revealed enrichment in AKT signaling, MAPK signaling, lysosome biogenesis, and complement cascade (Fig. 3D, E). Deletion of _Dap12_ expanded MG1 while abolishing the tau-induced expansion of MG3 (Fig. 3A, B). 

Pseudobulk analysis of microglia revealed that _Dap12_ deletion downregulated 47%(97/206) of the tau induced microglial genes (Fig. 3F, and supplementary Table 3). Of these 97 genes, 20 overlapped with known DAM genes [45] (Fig. 3G), indicating their induction is Dap12-dependent. Further stratification of these 20 genes revealed two functional groups: Group I genes (e.g., _Osbpl8_ , _Apoe_ , _Ctsz_ , _Ctss_ , _Cd9_ ) were downregulated by _Dap12_ deletion regardless of tau, possibly reflecting a role for DAP12 in homeostatic microglial function (Fig. 3G). Group II genes (e.g., _Cadm1_ , _Trem2_ , _Gnas_ , _Oxct1_ and _Acer3_ ) were only affected by _Dap12_ deletion in the context of tau pathology, suggesting DAP12’s disease-specific role (Fig. 3G). Immunostaining confirmed these findings, showing restored expression of the homeostatic microglial marker _P2ry12_ in _Dap12_ -deficient tauopathy mice (Fig. 3H, I, and supplementary Table 3). Morphological analysis using Imaris revealed that tauopathy induced a hypertrophic shift in microglial morphology characterized by reduced branch length and fewer branch pointsࣧ that was prevented by _Dap12_ deletion (Fig. 3H-K, supplementary Fig. 4D, and supplementary Table 3). Deletion of _Dap12_ alone had no effect on P2ry12 expression and did not alter microglial morphology (Supplementary Fig. 4E–H, 

and supplementary Table 3). Together, these data demonstrate that Dap12 is a key driver of the microglial transition from a homeostatic to DAM state in tauopathy, consistent with previous studies [20, 45, 46]. 

##### **Dap12 deletion restores the tau-induced gene expression changes in excitatory neurons and reduces synapse loss in tauopathy mice** 

To further explore the impact of _Dap12_ deletion on neuronal populations in tauopathy mice, we performed subclustering of excitatory neurons (ENs) and inhibitory neurons (INs). Tau pathology did not significantly alter the distribution of EN or IN subclusters (supplementary Fig. 5A-D). We then performed pseudobulk analysis across four genotypes. In ENs, _Dap12_ deletion reversed a substantial portion of tau-induced gene expression changes. Specifically, 114 DEGs altered by tau (77 upregulated and 37 downregulated) were significantly normalized by _Dap12_ deletion (Fig. 4A-B, and supplementary Table 4). These genes were functionally enriched in pathways related to protein transport, neurogenesis, neurotransmitter secretion, and synaptic signaling (Fig. 4C). Similar analyses in INs revealed that _Dap12_ deletion also modulated tau-induced transcriptomic changes (Supplementary Fig. 5C-G, supplementary Table 4), with enriched pathways including NMDA receptor activity and mTORC1 signaling (Supplementary Fig. 5H). 

Consistent with transcriptomic findings, _Dap12_ deletion rescued tau-induced loss of PSD95 positive synapses in the CA1 stratum radiatuma region known to be ࣧ vulnerable in tauopathy (Fig. 4D, E, and supplementary Table 4). This rescue aligns with previous evidence that _Dap12_ inactivation mitigates abnormal neuronal excitability and improves cognitive performance in tauopathy mouse models [18–20]. Deletion of _Dap12_ alone had no effect on PSD95 positive synapses (supplementary Fig. 5I, and supplementary Table 4). 

##### **Dap12 mediates tau-induced transcriptomic changes in oligodendrocyte lineage cells associated with demyelination in the tauopathy mouse brain** 

In humans, _Dap12_ deficiency causes Nasu–Hakola disease (NHD), an early-onset dementia characterized by myelin loss [47–49]. To study the role of DAP12 on tauopathy-associated myelin loss, we analyzed oligodendrocytes (OLs), the primary myelinating cells in brain. Subclustering identified five transcriptionally distinct OL subpopulations (supplementary Fig. 6A, B). Among these, OL1-3 represent the dominant OL subtypes in non-transgenic _Dap12_<sup>_+/+_</sup> mice. Notably, Tau significantly reduced the OL1 population (supplementary Fig. 6C), which is enriched for genes involved in myelination signaling pathways (supplementary Fig. 6D). Deletion of _Dap12_ restored OL1 population (supplementary Fig. 

Page 11 of 21 

Chen _et al. Molecular Neurodegeneration_ (2025) 20:124 



<!-- Start of picture text -->
A B<br>1 4/4 taut Haus<br>+/+ aa Bs Cell male m/e taut<br>Cel st aie<br>50) $2 1.07 ae<br>Xoo]1251. ug. . 3.cae 4 3 . % yy °43 be ° a<br>g “a; a ae: 06)<br>725 Sac NaSage e 4 ; oa £<br>-5.0 Eo 02 HY<br>505 —5605 505ee 505eee 00 1 2 3 4<br>UMAP_1<br>c Percent F<br>Expressed fetaut tau<br>32ZB31I00OOOe=s 45N@@@QOOex O00 ©oeroe+c01ceer0co0e-e--eer cceooore--soe 00+ e+s Averagee:3°* vs +/+ vs +/+ taut<br>11Q@OOOO@ee+ e+ +2 0200+ * = +! Expression<br>esPER USPSPERGLORI SRGeeM  GEESELPMEMESSS 1000-10Hl= G wy eesix.<br>se Cadmiy4<br>D 7 . gsll Trem2Gnas | 35<br>al MG3 vs MG1 MG3 vs MG1 Sze 3 Oxctt | =95<br>40 NW  Apge PIP3 activates 30 a one<br>ral i Cige AKT signaling ae 6B Feros<br>230 i cast MAPK signaling a Cish<br>S a DEGs  Ctsz Lysosome > First<br>B20] Prkca |! ~UP \ Biogenesis 3 Apoe<br>§ Siglech: !!_* No Clt¢_""S&<—_. Complement 3 Plek<br>: Stabt \..i) "g%O2 - DN cascade g Ctsz<br>10} ttgadtabt yell Bawigs” E00BS? Og Dig2, ij ~ Fofr2 ono’ 3a Lamp2,<br>_Mertk =a, oa Ctsc. Ppa“ / Sieseao Change 8 aoe<br>ol-ex oT Nrod aes Inst -08)  & Lhfpi2<br>“4-3-2-10 1234 09 = Anxa3<br>Log2FC 6 cd84<br>cag<br>Tns3<br>g 15<br>Boiy12<br>o; DAP§ me tA DAPI G Pant a: Darr, 3 $ e.©ga31.0) m8° .<br>vee , & bg<br>a eed xe , Leos]! |B<br>i ’ ‘ a$ ™ . a 0.0.<br>, ae ead tans om a 20m K hale Dapt2<br>RV Rea / Ophea\ eat == 8 * ke<br>of? <I Nife S= 60<br>1SYY2RUNGalSo ~rvfaaapea QeLasyDSKSYfotis 5288328 ole= lfg ls<br>>~7 As ra \ § A<br>ASP TW WE NEN. s ollbl<br><!-- End of picture text -->

**Fig. 3** _Dap12_ deletion blocks disease-associated microglia. **A** - **B** ) UMAP ( **A** ) and cell ratios ( **B** ) of microglial subclusters (MG1-4) across four genotypes. One-Way ANOVA followed by Tukey test, ** _p_ < 0.01, * _p_ < 0.05. _n_ = 3 per genotype. **C** ) Dot plot displaying expression of microglial homeostatic, and disease associated genes across different clusters. **D** ) Volcano plot displaying DEGs (adjust p-value < 0.05, Log2FC >0.1 or < -0.1) comparing MG3 to MG1. **E** ) Selected reactome pathways associated with DEGs comparing MG3 to MG1. **F** ) Venn diagram depicting upregulated DEGs of _Dap12+/+ tau+_ vs. _tau-_ mice, and downregulated DEGs of _Dap12-/- tau+_ vs. _Dap12+/+ tau+_ mice. **G** ) Heatmap displaying DAM genes within 97 DEGs identified in ( **F** ). **H** - **I** ) Representative images of P2RY12 staining and quantification of P2RY12+ area ( **I** ) across three genotypes. Scale bar: 20 μm. One-Way ANOVA followed by Tukey test. *** _p_ < 0.001, * _p_ < 0.05. _n_ = 5 mice for _tau-_ , _n_ = 11 mice for _Dap12+/+ tau+_ , _n_ = 12 mice for _Dap12-/- tau+_ . **J** ) 3D reconstructions of P2RY12 positive microglia using Imaris. Scale bar:10 μm. **K** ) Microglial branch length crossing three genotypes. One-Way ANOVA followed by Tukey test. ** _p_ < 0.01, * _p_ < 0.05. _n_ = 5 mice for _tau-_ , _n_ = 11 mice for _Dap12+/+ tau+_ , _n_ = 12 mice for _Dap12-/- tau+_ 

Page 12 of 21 

Chen _et al. Molecular Neurodegeneration_ (2025) 20:124 



<!-- Start of picture text -->
A B +/+ tau + vs +/+ -/- tau + vs +/+ tau +<br>tetashadi? EN tas vs . tT,in Pane DeGsSOR nmit DEGSCON<br>+i taut = 200 7 iKgnb2 © 200 Parke i<br>& iigeagaeet | 2 ‘i<br>Ss crise" S Omsst<br>+/+vs+/+ taut --tau+vs+/+ taut >S$7 100 i,“age11 sramisee | &$100}' — dscamitFamiga2™\jramigaiNi!|!|<br>(ses. of-.-.-. 1 5GR_._. of -.--"ondeel.| fake.<br>2 = -1 0 1 2 -2 -1 () 1 2<br>Log2FC. Log2FC<br>c Intracellular Neurogenesis Neurotransmitter Synaptic<br>1 Protein Transport Secretion Signaling<br>os! Sam | | lt<br>0 iw?<br>-i -/- tau +<br>SEMPOLPEB9% BW 0%NSOBLLEELIIDOO GGGYVMIVUDALNHS ELESGGALD DD LOBD MEEUVLO POMSHO Vg<br>D E<br>ICA1 CAI > oe<br>Pr g<br>gS<br>2<br>e+<br>% DAP! # : DAPI" EoSF1<br>8<br>CA1 CAI § io 2<br>Dapt2 +/+ +/+ -/-<br>. Tau - + +<br>Md J<br>DAPI api = ~=—20um<br><!-- End of picture text -->

**Fig. 4** _Dap12_ deletion prevents tau-induced transcriptomic changes in excitatory neurons and increases the synapses in tauopathy mice. **A** ) Venn diagram of the DEGs of Dap12+/+ tau+ vs. Dap12 +/+ tau- and Dap12-/- tau+ vs. Dap12+/+ tau+. **B** ) Volcano plots showing pseudo bulk DEGs in excitatory neurons (adjusted p-value < 0.05, Log2FC >0.1 or < -0.1) for comparisons between _Dap12 +/+ tau+_ and _Dap12 +/+ tau-_ mice, and between _Dap12-/- tau+_ and _Dap12+/+ tau+_ mice (only significant genes are shown). **C** ) Heatmap showing pathways related to DAP12-dependent 114 DEGs (77+37) identified in ( **A** ). **D** - **E** ) Representative images of PSD95 staining ( **D** ) and quantification ( **E** ) in the CA1 stratum radiatum region. Scale bar: 20 μm. Mix-model BrownForsythe and Welch ANOVA tests. ** _p_ <0.01, * _p_ <0.05. _n_ = 6 mice for _Dap12+/+ tau-_ , _n_ = 8 mice for _Dap12+/+ tau+_ , _n_ = 8 mice for _Dap12-/- tau+_ . NC: No primary antibody control 

6C), without affecting other OL subclusters. These OL subclusters did not exhibit transcriptional similarity to previously described disease-associated OL (DOL) [50] (supplementary Fig. 6E). 

Pseudo bulk analysis revealed that _Dap12_ deletion reversed approximately 30% of tau-altered genes in OLs (66 out of 225 tau-upregulated genes, and 62 out of 194 tau-downregulated genes) (Fig. 5A-D). These _Dap12_ - dependent DEGs are enriched in pathways related to translation, protein modification, or mRNA splicing processes (supplementary Fig. 6F). Tau pathology reduced the expression of key myelin-related genes, including _Mbp_ , _Mag_ , and _Cnp_ , as well as transcription factors essential for oligodendrocyte maturation such as 

_Olig2_ , _Myrf_ , and _Tcf7l2_ . Remarkably, these changes were restored by _Dap12_ deletion (Fig. 5E). 

Immunostaining confirmed a significant loss of OLIG2-positive cells and MBP-positive myelinated neurites in the hippocampus of tauopathy mice (Fig. 5F-I and supplementary Table 5). _Dap12_ deletion partially but significantly mitigated OLIG2 + cell loss and myelin reduction in these mice (Fig. 5F-I and supplementary Table 5). Interestingly, _Dap12_ deficiency alone also led to reductions in OLIG2 + cell numbers and myelination (Fig. 5F-I), indicating a tau-independent role of DAP12 in oligodendrocyte homeostasis. 

Page 13 of 21 

Chen _et al. Molecular Neurodegeneration_ (2025) 20:124 



<!-- Start of picture text -->
An tau B Tau-induced genes suppressed by Dap12 deletion 1 0 —1<br>vs +/-<br>fs | +/+<br>(66 j102| j 7+/+ tau+<br>~/- tau -/- taut<br>vs +/+ tau+ =_— ~  °&+«J ©<br>C os taut D Tau-represssed genes increased by Dap12 deletion 1 0 1 E Transcription wp 4<br>vs +/+. Myelination factors 0.5<br>132 62. ysed I wi+h+/+ tau+ +/+ tautbas-f 0-0.54<br>-/- taut Piivrtaue taut Y. vu<br>F vs +/+ taut 1 G oLice WUHAN<br>KKK ox<br>1.5<br>; +10<br>6 DAP 12+/+ DAP12+/+hau+ 2 8<br>a ° or)<br>«05 °<br>F 0.0<br>DAP12-/- DAP12-/-fau+ » 50uM Dapt2 +/+ “hb +/+ -/-<br>aa Tau - - + +<br>H |<br>MBP<br>KKK Ok<br>F ‘ 1.5<br>°<br>~ DAP12+/4 DAP 12+/+/tau+ F+ 10 Ps<br>= 2 0 °<br>iS) 2&3 05 gy8<br>0.0<br>DAP12-/— DAP12-/-fau+ Soyum Dapi2 +/+ -/- +/+ -/-<br>Tau - - + +<br><!-- End of picture text -->

**Fig. 5** _Dap12_ modulates oligodendrocyte transcriptomic changes and mitigates tau-induced demyelination. **A** ) Venn diagram depicting the DEGs upregulated by tau and reversed by _Dap12_ deletion in oligodendrocytes. **B** ) Heatmap illustrating 66 DEGs identified in ( **A** ). **C** ) Venn diagram depicting the DEGs downregulated by tau and restored by _Dap12_ deletion in oligodendrocytes. **D** ) Heatmap illustrating 62 DEGs identified in ( **C** ). **E** ) Heatmap displaying expression of genes related to myelination and transcription factors across four genotypes. **F** - **I** ) Representative images of OLIG2 ( **F** ) and MBP staining. ( **H** ) and quantification of OLIG2 positive cell numbers ( **G** ) in dentate gyrus and MBP intensity ( **I** ) in hippocampal CA1 area. One-Way ANOVA followed by Tukey test, *** _p_ <0.001, * _p_ <0.05. _n_ = 5-9/genotype 

##### **Dap12 regulates SLIT2 signaling from excitatory neurons to oligodendrocytes** 

Our findings indicate that _Dap12_ deletion increases neuronal synapses and reduces myelin loss in the tauopathy brain. To explore how DAP12 affects neuron-OL interactions, we utilized CellChat to infer intercellular 

signaling strength across cell types [51]. This analysis revealed robust interactions between ENs and OLs (Fig. 6A). However, the EN and OL interaction network was substantially diminished in the absence of _Dap12_ (Fig. 6B). Among the predicted ligand-receptor pairs between EN and OLs, tau selectively increased SLIT signaling 

Page 14 of 21 

Chen _et al. Molecular Neurodegeneration_ (2025) 20:124 

### A 

**Fig. 6** DAP12 is required for tau-induced SLIT2 signaling from excitatory neurons to oligodendrocytes in tauopathy mice. **A** - **B** ) CellChat analysis revealing interaction strength among different cell types. The top and right-bar plots representing cumulative absolute values of incoming (row) and outgoing (column) signaling. The heatmap displaying alternations in interaction strength across different cell types in comparison between _Dap12+/+ tau+_ and _Dap12+/+ tau-_ ( **A** ), and between _Dap12-/- tau+_ and _Dap12+/+ tau-_ mice ( **B** - **C** ) CellChat analysis demonstrating ligand-receptor pairs from excitatory neurons (EN) to oligodendrocytes (OL), microglia (MG) and astrocytes (AST) in comparison across four genotypes. **D** ) Chord diagram showing the Slit2Robo1 signaling pathway across four genotypes. **E** - **F** ) Representative images of SLIT2 and MBP co-staining ( **E** ) and quantification ( **F** ) of SLIT2 intensity and colocalization with MBP positive neurites in the CA1 stratum radiatum region. Scale bar:10 μm. Mix-model Brown-Forsythe and Welch ANOVA tests. **** _p_ <0.0001, *** _p_ <0.001 ** _p_ <0.01. _n_ = 5 mice for _Dap12+/+ tau-_ , _n_ = 8 mice for _Dap12-/- tau-_ , _n_ = 8 mice for _Dap12+/+ tau+_ , _n_ = 7 mice for _Dap12-/- tau+_ . White arrows indicate colocalization between SLIT2 and MBP 

Page 15 of 21 

Chen _et al. Molecular Neurodegeneration_ (2025) 20:124 

while suppressing MPZ and SEMA5 signaling pathways (Supplementary Fig. 7A). Specifically, tau increased _Slit2-Robo1_ signaling specifically from EN to OL, with no comparable induction observed in interactions with astrocytes (AST) or microglia (MG) (Fig. 6C). Consistently, _Slit2_ expression is predominantly expressed by ENs in mouse brains (Supplementary Fig. 7B) and significantly upregulated in ENs, but not in other cell types, in response to tau pathology (Supplementary Fig. 7C). _Dap12_ deletion abolished the tau-induced _Slit2-Robo1_ interaction between EN and OLs (Fig. 6C) and significantly reduced _Slit2_ expression in ENs (Supplementary Fig. 7C). Further analysis confirmed that _Slit2-Robo1_ signaling was selectively elevated from EN to OLs in tauopathy mice (Fig. 6D). Violin plots showed that _Slit2_ was predominantly expressed by ENs and minimally detected in INs (Supplementary Fig. 7D). While _Robo1_ was also expressed in ENs, its expression was not significantly altered by tau pathology or _Dap12_ deficiency (Supplementary Fig. 7E). In contrast, Robo1 expression in OLs was markedly upregulated by tau and suppressed by _Dap12_ deletion (Supplementary Fig. 7E). Co-immunostaining of SLIT2 and MBP revealed increased SLIT2 expression in neurites and its colocalization with MBPpositive axons in tauopathy mice, which was markedly attenuated by _Dap12_ deletion (Fig. 6E, F, supplementary Fig. 7F-G, supplementary Table 6). 

##### **Elevation of SLIT2 signaling and Myelin loss in human AD brain** 

To validate our findings in mice, we conducted double staining for SLIT2 and MBP in postmortem human brain sections. Quantitative analysis revealed a significant increase of SLIT2 levels in the grey matter of AD brains compared to non-AD control brains, accompanied by a reduction of myelinated axons (Fig. 7A-C, supplementary Table 7). Furthermore, the colocalization of SLIT2 on MBP-positive axons was markedly elevated in AD brains (Fig. 7D, supplementary Table 7). 

Next, we investigated the spatial relationship between SLIT2-ROBO1 signaling and tau pathology in human AD brains, utilizing a published 10x Visium spatially resolved transcriptomics (SRT) dataset [34]. Our spatial transcriptomic analysis focused on the middle temporal gyrus regions of three AD cases stained with AT8 for pathological tau [34]. By comparing AT8-positive spots with neighboring spots based on their proximity to AT8positive areas within AD cases, we observed a significant association between the SLIT2 or ROBO1 expression and AT8-positive tau pathology in AD brains (Fig. 7E and supplementary Table 7). 

**Slit2 overexpression induces myelin loss in tauopathy mice** To assess whether _Slit2_ upregulation leads to demyelination, we overexpressed mouse _Slit2_ in female tauopathy mice using our previously established protocol [52]. Lentiviral _Slit2_ was unilaterally administered into the hippocampus of 3-4-month-old female tauopathy mice (Fig. 8A-B, supplementary Fig. 8A). Four weeks post-injection, we observed significant myelin loss on the ipsilateral side of the Lenti- _Slit2_ injection compared to the contralateral side injected with control lentivirus (Fig. 8C-E and supplementary Table 8). These results strongly support a causal role of neuronal _Slit2_ upregulation in driving brain demyelination in tauopathy brains. 

#### **Discussion** 

These findings highlight the pivotal role of microglial DAP12 signaling in orchestrating the complex interplay among tau pathology, neuroinflammation, myelination, and neuron-oligodendrocyte communication in tauopathy. Specifically, we identify a novel mechanism by which DAP12 mediates tau-induced neurotoxicity through the upregulation of SLIT2 in excitatory neurons, ultimately contributing to demyelination. 

Partial loss of myelin and axons are observed in AD patients and multiple animal models [53–62]. Although neuronal signals are known to regulate myelination [63– 65], the specific molecular mechanisms related to AD remain poorly defined. Our study implicates SLIT2 as a candidate neuronal cue that modulates oligodendrocyte function and myelin integrity in the tauopathy brain. SLIT2, traditionally recognized as a repulsive axon guidance cue through its binding with Robo receptors [66], regulates axon midline crossing during development [67, 68]. Additionally, SLIT2 modulates oligodendrocyte precursor cells (OPC) migration to prevent overcrowding, thus maintaining appropriate spatial distribution and controling myelination [69]. Supporting its relevance to neurodegenerative diseases, SLIT2 overexpression in transgenic mice displays increased blood-brain barrier permeability and AD-like neuropathology [70]. Furthermore, a recent CSF proteomics study identified that SLIT2 levels are elevated in the cerebrospinal fluid during early-stage of AD, suggesting a possible role in disease onset [71]. Recent studies in AD mouse models (e.g., 5xFAD, APOE4/Trem2R47H) have also shown that neuronal SLIT2 upregulation coincides with DAM expansion [72], suggesting a potential interaction between microglial responses and SLIT2 expression in neurons. Our results showed that SLIT2, a secreted signaling protein that acts extracellularly through ROBO receptors, is significantly increased in MBP-positive neurites in tauopathy brain. We propose that its secreted and neurite-associated form is the active mediator of demyelination. Taken together, our results support a model in 

Page 16 of 21 

Chen _et al. Molecular Neurodegeneration_ (2025) 20:124 



<!-- Start of picture text -->
A<br>Non-AD Negative control<br>v Gy DaPl &®<br>DAPI DAPI |voleswe @ -aM ° ~6 "i<br>ta<br>mses s . % e<br>Bech a Pt &<br>Sars 10m top) 10m<br>‘<br>.<br>3<br>2um<br>B kK c * D *<br>25. 1.5 < 25:<br>~ ° §<br>Bg 20 * 22 Sq 20 °<br>et 2 Ze 1.04 a¢ 28<br>£5 15 rea #2 B| ofe S515} 5<br>eZ 005 Pe £3 Red 82 g |e<br>agEe 10) 6a SeBL os ao2g 1.0} B&<br>BS 05 = = 05<br>& g&<br>0.0. 0.0: a 00<br>Non-AD AD Non-AD AD Non-AD AD<br>E SLIT2 ROBO1<br>“fa “ee<br>hatte, x BL we" hatte x RC ye"<br>ee ate / ee aT /<br>0.25)0.24/32 C5As 0.22) S95ss<br>o.19|* Y 0.21:0.16 Y<br>0.16" 0.20|*!<br>Mean Mean<br><!-- End of picture text -->

**Fig. 7** . Elevation of SLIT2 is associated with myelin loss in human AD brains. **A** - **D** ) Representative images of SLIT2 and MBP co-staining ( **A** ) and quantification of SLIT2 ( **B** ), MBP ( **C** ) intensity, and SLIT2 colocalization with MBP ( **D** ) in the grey matter of human cortex. Unpaired student’s t-test: *** _p_ <0.001, * _p_ <0.05. _n_ = 8 non-AD, _n_ = 8 AD. Negative control: No primary antibody control. **E** ) Association of SLIT2 and ROBO1 mean expression with AT8+ area in human AD brains. AT8+ spots and adjacent areas are classified into levels 1 through 3, based on their distance from AT8+ spots measured by our published human brain spatial transcriptome ADDIN EN.CITE<sup>34</sup> . Pair comparison using Wilcoxon rank sum test. **** _p_ <0.0001, * _p_ <0.05. _n_ = 3 non-AD, _n_ =3 AD 

which DAP12-dependent Slit2 upregulation in tauopathy may recapitulate its developmental roles, ultimately leading to impaired myelination and contributing to neurodegeneration. Further studies will be essential to delineate 

the specific cellular and molecular pathways underlying this pathway. 

Loss-of-function variants in human _DAP12_ cause Nasu-Hakola disease (NHD), which features cerebral 

Page 17 of 21 

Chen _et al. Molecular Neurodegeneration_ (2025) 20:124 



<!-- Start of picture text -->
A B<br>CTL virus SLIT2 OE virus = SLIT2<br>CTR & © |sutt2OE re<br>3F<br>e<br>f20uen<br>CTL. SLIT2 OE IL ; SLI¥2 OE<br>ok @ )<br>i, 200um a 10um<br>c MBP > P=0.013<br>em * eeigese | SUITOR 8° 7-7-3 MM, ger<br>3 4 ou 1.0 Ms<br>20um 2°go 00<br>ea io and SLIT2_OE « +<br>P=0,008<br>+: 82 207<br>m7 55ad 157 ¢<br>« Bo 1.0) FRR og<br>Sumee 35Eq 05 é<br>= 00<br>SUT20E - +<br><!-- End of picture text -->

**Fig. 8** SLIT2 overexpression induces demyelination in tauopathy mice. **A** ) Diagram of the PSUK mouse brain indicating the injection sites for either control-GFP or SLIT2-overexpressing lentivirus. **B** ) Representative images of the dentate gyrus in 3-month-old PSUK mice, injected with control or _Slit2_ - overexpressing lentivirus (GFP+). Tissues were harvested 4 weeks post-injection and stained with antibodies to GFP or SLIT2. **C** - **E** ) Representative images ( **C** ) and quantification of MBP immunofluorescence in whole DG ( **D** ) or molecular layer (ML) area ( **E** ), showing normalized fold-change of MBP intensity between control Lentivirus (left) and Lenti- _Slit2_ injected side (right). _n_ = 21 sections from _n_ = 7 female mice. * _p_ < 0.05, mixed model analysis 

atrophy, myelin loss, and gliosis [47–49, 73]. Our findings point to a context dependent role for DAP12 in the brain, shaped by the presence or absence of tau pathology. In brains lacking tau pathology or with less evident AD pathology, as in NHD, DAP12 is critical for microglial homeostatic functions such as clearing of myelin debris, toxic lipids and proteins, particularly during development [20, 74, 75]. In contrast, in tauopathies like AD, microglia become overactivated and adopt a diseaseassociated microglial (DAM) state marked by upregulation of genes including DAP12. Whether microglia in AD and NHD enter equivalent or distinct functional states remains unclear. We propose that, in AD, DAM may exhibit heightened inflammation but impaired phagocytosis and clearance function via DAP12–TREM2 signaling. Our findings are consistent with the notion that the 

reduced gliosis from DAP12 loss may impair clearance and contribute to increased tau pathology. Thus, both deficient and excessive DAP12 signaling can contribute to pathology, depending on disease stage and context. 

DAP12 contains an immunoreceptor tyrosine-based activation motif (ITAM), enabling it to either amplify or dampen microglial responses depending on the associated receptor and ligands environment [22, 76–80]. This functional duality can lead to either protective or detrimental outcomes. Supporting this, studies have shown that complete loss or haploinsufficiency of TREM2 worsens tau pathology in mouse models, promoting tau seeding and spreading [7, 81–85]. Conversely, TREM2 deletion in some tauopathy mouse models has been shown to reduce microglial activation and neurodegeneration [81, 84]. We speculate that TREM2 acts as 

Page 18 of 21 

Chen _et al. Molecular Neurodegeneration_ (2025) 20:124 



<!-- Start of picture text -->
— Tau a4 ben<br>cell debrisen.° ° 0,9,ead<br>pl .<br>Microglia lipids etc. *.°%~<br>‘sy<br>aa MS ‘«‘3 ‘ DemyelinationSynapse loss<br>aad sy. “Cognitive deficit<br>bal ROBO1(\\\, Oligodendrocytes<br>vd<br>Mia DAP12 t aS<br>) { inflammatory t SLIT2nN ° -()\Vy dhe<br>signaling/ERK, AKT . ras So<br>Tau | t Cat ~_<br>PAN A<br>IP10,IL6,MCP1,MIG a ON<br>Neurons<br>Dap12-Receptor complex SLIT2 ROBO1 Tau<br><!-- End of picture text -->

**Fig. 9** Proposed model of DAP12-mediated neuron–glia crosstalk in tauopathy. In AD, microglial DAP12 signaling can be activated by toxic tau species, cellular debris and other factors released from dystrophic neurons, triggering a proinflammatory response that includes cytokine production and phagocytosis/clearance. Activated microglia, in turn, induce SLIT2 expression in nearby excitatory neurons. Secreted SLIT2 proteins bind to ROBO1 on oligodendrocytes and disrupt oligodendrocyte-mediated myelination, contributing to synapse loss and demyelination. This model highlights a novel pathway linking tau pathology to neuron–microglia–oligodendrocyte interactions in AD 

a receptor partner for DAP12 in regulating microglial responses to tau toxicity. However, the effects of TREM2 risk variants—such as R47H—on DAP12-mediated regulation of tau-induced myelination remains unaddressed. Additional studies are also needed to identify other DAP12-associated receptors involved in these processes. 

Our results further revealed that _Dap12_ deletion downregulates several intracellular signaling pathways, some of which are neuroprotective under normal physiological conditions. For instance, pAKT at Serine 473 promotes cell survival, inhibits apoptosis, modulates neuroinflammation, and protects against oxidative stress [86, 87]. However, sustained overactivation of PI3-K/Akt/ mTOR signaling has been documented in AD brains and is associated with amyloid and tau pathogenesis [35, 88, 89]. In our previous work, we showed that AD-risk allele TREM2-R47H drives aberrant AKT signaling in microglia in tauopathy mice, and that pharmacological inhibition of AKT prevented tau-induced microglia subcluster and rescued synapse loss [35]. These findings suggest that microglial AKT activation is maladaptive in the context 

of tauopathy. Accordingly, the reduction in pAKT following DAP12 deletion likely contributes to the beneficial effects we observed in tauopathy mice. 

Despite these benefits, _Dap12_ deletion only partially rescued synapse loss in the tauopathy model. This limited effect may result from the persistent neuronal stress driven by heavy tau burden. Therefore, a combinatorial therapeutic approach by targeting neuronal tau aggregation and key mediators of microglial dysfunction, such as Dap12, may be required to fully restore neuronal function. 

In summary, our study uncovers a novel mechanistic link between microglial DAP12 signaling, neuronal SLIT2 expression, and oligodendrocyte dysfunction in the context of tauopathy. We demonstrate that DAP12 promotes maladaptive microglial activation in response to neuronal tau pathology in brain, which in turn induces SLIT2 expression in excitatory neurons. This aberrant neuronal SLIT2 signaling impairs oligodendrocyte function and contributes to demyelination, revealing a previously unrecognized pathway of neuron–glia crosstalk (Fig. 9). While DAP12 supports microglial homeostasis under physiological conditions, its 

Page 19 of 21 

Chen _et al. Molecular Neurodegeneration_ (2025) 20:124 

activation under pathological conditions drives neuroinflammation and disrupts neuronal–oligodendrocyte communication. DAP12 deletion, despite allowing modest tau accumulation and facilitating neuronal stress, attenuates inflammatory responses, reduces SLIT2 levels, and partially preserves synapses and myelin, thereby conferring partial neuroprotection. These findings offer mechanistic insight into how microglial signaling interfaces with neuronal and oligodendrocyte function in AD and suggest that targeting microglial DAP12 signaling, potentially in combination with tau-directed therapies, may offer a promising strategy to mitigate neurotoxicity, demyelination, and cognitive decline in Alzheimer’s disease and related tauopathies. 

#### **Supplementary Information** 

The online version contains supplementary material available at  h t t p s : / / d o i . o r g / 1 0 . 1 1 8 6 / s 1 3 0 2 4 - 0 2 5 - 0 0 9 0 3 - 3. 

Supplementary Material 1 Supplementary Material 2 Supplementary Material 3 Supplementary Material 4 Supplementary Material 5 Supplementary Material 6 Supplementary Material 7 Supplementary Material 8 Supplementary Material 9 

###### **Acknowledgements** 

This work was supported by the NIH R01AG064239 to W.L. and CART (Coins For Alzheimer’s Disease Trust Fund) to W.L., the NIH U54NS100717, R01AG072758, R01AG074541 (to L.G), Tau Consortium (to L.G.), Freedom Together Foundation (formerly JPB, to L.G.), R01 AG075092 (H.F.), and R01 GM152585 (Q.M). We thank Dr. Xiaoyu Hu for scientific discussion and providing Dap12 knockout mice (kindly offered by Dr. Lewis L. Lanier) and Dr. Flint Beal and Dr. Michel Goedert for providing homozygous P301S tau transgenic mice. We thank Dr. Chendong Pan, Dr. Adrian Y. Tan and Dr. Jenny Xiang at the Weill Cornell Medicine genomics core for performing RNA sequencing. We also thank Shuo Chen at Ohio State University for the pilot analysis of Visium datasets and the discussion. We thank Fangmin Yu for performing IHC staining. We thank Claire Hu for editing the manuscript. 

###### **Author contributions** 

W.L. and L.G. conceived the project. W.L., L.G., and H.C. designed experiments. H.C., L.F., M.Y.W., J. Zhu., Q.G., W.W., N.F., A.N. H.F. performed experiments and/ or analyses. H.C., C.L., B.L., G.H., Q.G., B.Z., Q.M., H.F. developed analytic protocols and tools. S.A., S.M., S.G. provided or prepared reagents. H.C., W.L. and L.G. wrote the manuscript. All authors read and approved the paper. 

###### **Data availability** 

snRNAseq data are deposited to the Gene Expression Omnibus (GEO) under accession number GSE246090. 

###### **Code availability** 

All custom code used for snRNAseq data analysis are available at  h t t p s : / / g i t h u b . c o m / l i f a n 3 6 / C h e n - e t - a l - D a p 1 2 - 2 0 2 5. 

##### **Declarations** 

###### **Competing interests** 

The authors declare no competing interests. 

###### **Author details** 

1Helen and Robert Appel Alzheimer Disease Research Institute, Feil Family Brain and Mind Research Institute, Weill Cornell Medicine, New York, NY, USA 

- 2Department of Biomedical Informatics, College of Medicine, Ohio State University, Columbus, OH, USA 

3Program of Neuroscience, Weill Graduate School of Medical Sciences of Cornell University, New York, NY, USA 

4Department of Biochemistry, Faculty of Medicine and Dentistry, University of Alberta, Edmonton, AB, Canada 

5Department of Genetics and Genomic Sciences, Mount Sinai Center for Transformative Disease Modeling, Icahn School of Medicine at Mount Sinai, New York, NY, USA 

6Department of Neuroscience, College of Medicine, Ohio State University, Columbus, OH, USA 

7Chronic Brain Injury Program, The Ohio State University, Columbus, OH, USA 8Present address: Cambridge, USA 

Received: 14 June 2025 / Accepted: 23 September 2025 



###### **References** 

1. Colom-Cadena M, et al. Synaptic oligomeric tau in alzheimer’s disease - a potential culprit in the spread of tau pathology through the brain. Neuron. 2023;111:2170–83.  h t t p s : / / d o i . o r g / 1 0 . 1 0 1 6 / j . n e u r o n . 2 0 2 3 . 0 4 . 0 2 0. e2176. 

2. Hoover BR, et al. Tau mislocalization to dendritic spines mediates synaptic dysfunction independently of neurodegeneration. Neuron. 2010;68:1067–81. h t t p s : / / d o i . o r g / 1 0 . 1 0 1 6 / j . n e u r o n . 2 0 1 0 . 1 1 . 0 3 0. 

3. Ittner LM, et al. Dendritic function of Tau mediates amyloid-beta toxicity in alzheimer’s disease mouse models. Cell. 2010;142:387–97.  h t t p s : / / d o i . o r g / 1 0 . 1 0 1 6 / j . c e l l . 2 0 1 0 . 0 6 . 0 3 6. 

4. Largo-Barrientos P et al. Lowering Synaptogyrin-3 expression rescues Tauinduced memory defects and synaptic loss in the presence of microglial activation. Neuron. 2021;109:767–777e765.  h t t p s : / / d o i . o r g / 1 0 . 1 0 1 6 / j . n e u r o n . 2 0 2 0 . 1 2 . 0 1 6 

5. Zhou L, et al. Tau association with synaptic vesicles causes presynaptic dysfunction. Nat Commun. 2017;8:15295.  h t t p s : / / d o i . o r g / 1 0 . 1 0 3 8 / n c o m m s 1 5 2 9 5. 

6. Asai H, et al. Depletion of microglia and Inhibition of exosome synthesis halt Tau propagation. Nat Neurosci. 2015;18:1584–93.  h t t p s : / / d o i . o r g / 1 0 . 1 0 3 8 / n n . 4 1 3 2. 

7. Gratuze M, et al. Activated microglia mitigate Abeta-associated Tau seeding and spreading. J Exp Med. 2021;218.  h t t p s : / / d o i . o r g / 1 0 . 1 0 8 4 / j e m . 2 0 2 1 0 5 4 2. 

8. Mancuso R, et al. CSF1R inhibitor JNJ-40346527 attenuates microglial proliferation and neurodegeneration in P301S mice. Brain. 2019;142:3243–64.  h t t p s : / / d o i . o r g / 1 0 . 1 0 9 3 / b r a i n / a w z 2 4 1. 

9. Shi Y, et al. Microglia drive APOE-dependent neurodegeneration in a tauopathy mouse model. J Exp Med. 2019;216:2546–61.  h t t p s : / / d o i . o r g / 1 0 . 1 0 8 4 / j e m . 2 0 1 9 0 9 8 0. 

10. Pottier C, et al. TYROBP genetic variants in early-onset alzheimer’s disease. Neurobiol Aging. 2016;48:e229–222 e215.  h t t p s : / / d o i . o r g / 1 0 . 1 0 1 6 / j . n e u r o b i o l a g i n g . 2 0 1 6 . 0 7 . 0 2 8. 

11. Ivashkiv LB. Cross-regulation of signaling by ITAM-associated receptors. Nat Immunol. 2009;10:340–7.  h t t p s : / / d o i . o r g / 1 0 . 1 0 3 8 / n i . 1 7 0 6. 

12. Painter MM, et al. TREM2 in CNS homeostasis and neurodegenerative disease. Mol Neurodegener. 2015;10:43.  h t t p s : / / d o i . o r g / 1 0 . 1 1 8 6 / s 1 3 0 2 4 - 0 1 5 - 0 0 4 0 - 9. 

13. Turnbull IR, Colonna M. Activating and inhibitory functions of DAP12. Nat Rev Immunol. 2007;7:155–61.  h t t p s : / / d o i . o r g / 1 0 . 1 0 3 8 / n r i 2 0 1 4. 

14. Zhang B, et al. Integrated systems approach identifies genetic nodes and networks in late-onset alzheimer’s disease. Cell. 2013;153:707–20.  h t t p s : / / d o i . o r g / 1 0 . 1 0 1 6 / j . c e l l . 2 0 1 3 . 0 3 . 0 3 0. 

15. Deczkowska A, et al. Disease-Associated microglia: a universal immune sensor of neurodegeneration. Cell. 2018;173:1073–81.  h t t p s : / / d o i . o r g / 1 0 . 1 0 1 6 / j . c e l l . 2 0 1 8 . 0 5 . 0 0 3. 

Page 20 of 21 

Chen _et al. Molecular Neurodegeneration_ (2025) 20:124 

16. Yuan P, et al. TREM2 haplodeficiency in mice and humans impairs the microglia barrier function leading to decreased amyloid compaction and severe axonal dystrophy. Neuron. 2016;90:724–39.  h t t p s : / / d o i . o r g / 1 0 . 1 0 1 6 / j . n e u r o n . 2 0 1 6 . 0 5 . 0 0 3. 

17. Haure-Mirande JV, et al. Integrative approach to sporadic alzheimer’s disease: deficiency of TYROBP in cerebral Abeta amyloidosis mouse normalizes clinical phenotype and complement subnetwork molecular pathology without reducing Abeta burden. Mol Psychiatry. 2019;24:431–46.  h t t p s : / / d o i . o r g / 1 0 . 1 0 3 8 / s 4 1 3 8 0 - 0 1 8 - 0 2 5 5 - 6. 

18. Audrain M, et al. Integrative approach to sporadic alzheimer’s disease: deficiency of TYROBP in a Tauopathy mouse model reduces C1q and normalizes clinical phenotype while increasing spread and state of phosphorylation of Tau. Mol Psychiatry. 2019;24:1383–97.  h t t p s : / / d o i . o r g / 1 0 . 1 0 3 8 / s 4 1 3 8 0 - 0 1 8 - 0 2 5 8 - 3. 

19. Haure-Mirande JV, et al. Deficiency of TYROBP, an adapter protein for TREM2 and CR3 receptors, is neuroprotective in a mouse model of early alzheimer’s pathology. Acta Neuropathol. 2017;134:769–88.  h t t p s : / / d o i . o r g / 1 0 . 1 0 0 7 / s 0 0 4 0 1 - 0 1 7 - 1 7 3 7 - 3. 

20. Haure-Mirande JV, Audrain M, Ehrlich ME, Gandy S, Microglial. TYROBP/DAP12 in alzheimer’s disease: transduction of physiological and pathological signals across TREM2. Mol Neurodegener. 2022;17:55.  h t t p s : / / d o i . o r g / 1 0 . 1 1 8 6 / s 1 3 0 2 4 - 0 2 2 - 0 0 5 5 2 - w. 

21. Allen B, et al. Abundant Tau filaments and nonapoptotic neurodegeneration in Transgenic mice expressing human P301S Tau protein. J Neurosci. 2002;22:9340–51.  h t t p s : / / d o i . o r g / 1 0 . 1 5 2 3 / J N E U R O S C I . 2 2 - 2 1 - 0 9 3 4 0 . 2 0 0 2. 

22. Bakker AB, et al. DAP12-deficient mice fail to develop autoimmunity due to impaired antigen priming. Immunity. 2000;13:345–53.  h t t p s : / / d o i . o r g / 1 0 . 1 0 1 6 / s 1 0 7 4 - 7 6 1 3 ( 0 0 ) 0 0 0 3 4 - 0. 

23. Luo W, et al. Microglial internalization and degradation of pathological Tau is enhanced by an anti-tau monoclonal antibody. Sci Rep. 2015;5:11161.  h t t p s : / / d o i . o r g / 1 0 . 1 0 3 8 / s r e p 1 1 1 6 1. 

24. Wang C et al. Microglial NF-kappaB drives tau spreading and toxicity in a mouse model of tauopathy. Nat Commun. 2022;13:1969.  h t t p s : / / d o i . o r g / 1 0 . 1 0 3 8 / s 4 1 4 6 7 - 0 2 2 - 2 9 5 5 2 - 6 

25. Grubman A, et al. A single-cell atlas of entorhinal cortex from individuals with alzheimer’s disease reveals cell-type-specific gene expression regulation. Nat Neurosci. 2019;22:2087–97.  h t t p s : / / d o i . o r g / 1 0 . 1 0 3 8 / s 4 1 5 9 3 - 0 1 9 - 0 5 3 9 - 4. 

26. Habib N, et al. Massively parallel single-nucleus RNA-seq with DroNc-seq. Nat Methods. 2017;14:955–8.  h t t p s : / / d o i . o r g / 1 0 . 1 0 3 8 / n m e t h . 4 4 0 7. 

27. McGinnis CS, Murrow LM, Gartner ZJ, DoubletFinder. Doublet Detection in Single-Cell RNA Sequencing Data Using Artificial Nearest Neighbors. Cell Syst. 2019;8:329–337e324.  h t t p s : / / d o i . o r g / 1 0 . 1 0 1 6 / j . c e l s . 2 0 1 9 . 0 3 . 0 0 3 

28. Fleming SJ, et al. Unsupervised removal of systematic background noise from droplet-based single-cell experiments using cellbender. Nat Methods. 2023;20:1323–35.  h t t p s : / / d o i . o r g / 1 0 . 1 0 3 8 / s 4 1 5 9 2 - 0 2 3 - 0 1 9 4 3 - 7. 

29. Young MD, Behjati S. SoupX removes ambient RNA contamination from droplet-based single-cell RNA sequencing data. Gigascience. 2020;9.  h t t p s : / / d o i . o r g / 1 0 . 1 0 9 3 / g i g a s c i e n c e / g i a a 1 5 1. 

30. Finak G, et al. MAST: a flexible statistical framework for assessing transcriptional changes and characterizing heterogeneity in single-cell RNA sequencing data. Genome Biol. 2015;16:278.  h t t p s : / / d o i . o r g / 1 0 . 1 1 8 6 / s 1 3 0 5 9 - 0 1 5 - 0 8 4 4 - 5. 

31. Subramanian A, et al. Gene set enrichment analysis: a knowledge-based approach for interpreting genome-wide expression profiles. Proc Natl Acad Sci U S A. 2005;102:15545–50.  h t t p s : / / d o i . o r g / 1 0 . 1 0 7 3 / p n a s . 0 5 0 6 5 8 0 1 0 2. 

32. Liberzon A, et al. Molecular signatures database (MSigDB) 3.0. Bioinformatics. 2011;27:1739–40.  h t t p s : / / d o i . o r g / 1 0 . 1 0 9 3 / b i o i n f o r m a t i c s / b t r 2 6 0. 

33. Zhan L, et al. Proximal recolonization by self-renewing microglia reestablishes microglial homeostasis in the adult mouse brain. PLoS Biol. 2019;17:e3000134.  h t t p s : / / d o i . o r g / 1 0 . 1 3 7 1 / j o u r n a l . p b i o . 3 0 0 0 1 3 4. 

34. Chen S, et al. Spatially resolved transcriptomics reveals genes associated with the vulnerability of middle Temporal gyrus in alzheimer’s disease. Acta Neuropathol Commun. 2022;10:188.  h t t p s : / / d o i . o r g / 1 0 . 1 1 8 6 / s 4 0 4 7 8 - 0 2 2 - 0 1 4 9 4 - 6. 

35. Sayed FA, et al. AD-linked R47H-TREM2 mutation induces disease-enhancing microglial States via AKT hyperactivation. Sci Transl Med. 2021;13:eabe3947.  h t t p s : / / d o i . o r g / 1 0 . 1 1 2 6 / s c i t r a n s l m e d . a b e 3 9 4 7. 

36. Hampton DW, et al. Cell-mediated neuroprotection in a mouse model of human tauopathy. J Neurosci. 2010;30:9973–83.  h t t p s : / / d o i . o r g / 1 0 . 1 5 2 3 / J N E U R O S C I . 0 8 3 4 - 1 0 . 2 0 1 0. 

37. Beam CR, et al. Differences between women and men in incidence rates of dementia and alzheimer’s disease. J Alzheimers Dis. 2018;64:1077–83.  h t t p s : / / d o i . o r g / 1 0 . 3 2 3 3 / J A D - 1 8 0 1 4 1. 

38. Podcasy JL, Epperson CN. Considering sex and gender in alzheimer disease and other dementias. Dialogues Clin Neurosci. 2016;18:437–46.  h t t p s : / / d o i . o r g / 1 0 . 3 1 8 8 7 / D C N S . 2 0 1 6 . 1 8 . 4 / c e p p e r s o n. 

39. Biernat J, et al. The switch of Tau protein to an Alzheimer-like state includes the phosphorylation of two serine-proline motifs upstream of the microtubule binding region. EMBO J. 1992;11:1593–7.  h t t p s : / / d o i . o r g / 1 0 . 1 0 0 2 / j . 1 4 6 0 - 2 0 7 5 . 1 9 9 2 . t b 0 5 2 0 4 . x. 

40. Goedert M, Jakes R, Vanmechelen E. Monoclonal antibody AT8 recognises Tau protein phosphorylated at both Serine 202 and threonine 205. Neurosci Lett. 1995;189:167–9.  h t t p s : / / d o i . o r g / 1 0 . 1 0 1 6 / 0 3 0 4 - 3 9 4 0 ( 9 5 ) 1 1 4 8 4 - e. 

41. Fujisawa H, Wang B, Sauder DN, Kondo S. Effects of interferons on the production of interleukin-6 and interleukin-8 in human keratinocytes. J Interferon Cytokine Res. 1997;17:347–53.  h t t p s : / / d o i . o r g / 1 0 . 1 0 8 9 / j i r . 1 9 9 7 . 1 7 . 3 4 7. 

42. Groom JR, Luster AD. CXCR3 ligands: redundant, collaborative and antagonistic functions. Immunol Cell Biol. 2011;89:207–15.  h t t p s : / / d o i . o r g / 1 0 . 1 0 3 8 / i c b . 2 0 1 0 . 1 5 8. 

43. Lehmann MH, et al. CCL2 expression is mediated by type I IFN receptor and recruits NK and T cells to the lung during MVA infection. J Leukoc Biol. 2016;99:1057–64.  h t t p s : / / d o i . o r g / 1 0 . 1 1 8 9 / j l b . 4 M A 0 8 1 5 - 3 7 6 R R. 

44. Caglayan E, Liu Y, Konopka G. Neuronal ambient RNA contamination causes misinterpreted and masked cell types in brain single-nuclei datasets. Neuron. 2022;110:4043–56.  h t t p s : / / d o i . o r g / 1 0 . 1 0 1 6 / j . n e u r o n . 2 0 2 2 . 0 9 . 0 1 0. e4045. 

45. Keren-Shaul H, et al. A unique microglia type associated with restricting development of alzheimer’s disease. Cell. 2017;169:1276–90.  h t t p s : / / d o i . o r g / 1 0 . 1 0 1 6 / j . c e l l . 2 0 1 7 . 0 5 . 0 1 8. e1217. 

46. Audrain M, et al. Reactive or Transgenic increase in microglial TYROBP reveals a TREM2-independent TYROBP-APOE link in wild-type and Alzheimer’srelated mice. Alzheimers Dement. 2021;17:149–63.  h t t p s : / / d o i . o r g / 1 0 . 1 0 0 2 / a l z . 1 2 2 5 6. 

47. Paloneva J, et al. Mutations in two genes encoding different subunits of a receptor signaling complex result in an identical disease phenotype. Am J Hum Genet. 2002;71:656–62.  h t t p s : / / d o i . o r g / 1 0 . 1 0 8 6 / 3 4 2 2 5 9. 

48. Paloneva J, et al. CNS manifestations of Nasu-Hakola disease: a frontal dementia with bone cysts. Neurology. 2001;56:1552–8.  h t t p s : / / d o i . o r g / 1 0 . 1 2 1 2 / w n l . 5 6 . 1 1 . 1 5 5 2. 

49. Sasaki A, et al. Variable expression of microglial DAP12 and TREM2 genes in Nasu-Hakola disease. Neurogenetics. 2015;16:265–76.  h t t p s : / / d o i . o r g / 1 0 . 1 0 0 7 / s 1 0 0 4 8 - 0 1 5 - 0 4 5 1 - 3. 

50. Kenigsbuch M, et al. A shared disease-associated oligodendrocyte signature among multiple CNS pathologies. Nat Neurosci. 2022;25:876–86.  h t t p s : / / d o i . o r g / 1 0 . 1 0 3 8 / s 4 1 5 9 3 - 0 2 2 - 0 1 1 0 4 - 7. 

51. Jin S, et al. Inference and analysis of cell-cell communication using cellchat. Nat Commun. 2021;12:1088.  h t t p s : / / d o i . o r g / 1 0 . 1 0 3 8 / s 4 1 4 6 7 - 0 2 1 - 2 1 2 4 6 - 9. 

52. Parra Bravo C et al. Human iPSC 4R tauopathy model uncovers modifiers of tau propagation. Cell. 2024;187:2446–2464e2422.  h t t p s : / / d o i . o r g / 1 0 . 1 0 1 6 / j . c e l l . 2 0 2 4 . 0 3 . 0 1 5 

53. Bartzokis G. Alzheimer’s disease as homeostatic responses to age-related Myelin breakdown. Neurobiol Aging. 2011;32:1341–71.  h t t p s : / / d o i . o r g / 1 0 . 1 0 1 6 / j . n e u r o b i o l a g i n g . 2 0 0 9 . 0 8 . 0 0 7. 

54. Brickman AM, et al. Reconsidering harbingers of dementia: progression of parietal lobe white matter hyperintensities predicts alzheimer’s disease incidence. Neurobiol Aging. 2015;36:27–32.  h t t p s : / / d o i . o r g / 1 0 . 1 0 1 6 / j . n e u r o b i o l a g i n g . 2 0 1 4 . 0 7 . 0 1 9. 

55. Desai MK, et al. Early oligodendrocyte/myelin pathology in alzheimer’s disease mice constitutes a novel therapeutic target. Am J Pathol. 2010;177:1422–35.  h t t p s : / / d o i . o r g / 1 0 . 2 3 5 3 / a j p a t h . 2 0 1 0 . 1 0 0 0 8 7. 

56. Desai MK, et al. Triple-transgenic alzheimer’s disease mice exhibit regionspecific abnormalities in brain myelination patterns prior to appearance of amyloid and Tau pathology. Glia. 2009;57:54–65.  h t t p s : / / d o i . o r g / 1 0 . 1 0 0 2 / g l i a . 2 0 7 3 4. 

57. Dong YX, et al. Association between alzheimer’s disease pathogenesis and early demyelination and oligodendrocyte dysfunction. Neural Regen Res. 2018;13:908–14.  h t t p s : / / d o i . o r g / 1 0 . 4 1 0 3 / 1 6 7 3 - 5 3 7 4 . 2 3 2 4 8 6. 

58. Vanzulli I, et al. Disruption of oligodendrocyte progenitor cells is an early sign of pathology in the triple Transgenic mouse model of alzheimer’s disease. Neurobiol Aging. 2020;94:130–9.  h t t p s : / / d o i . o r g / 1 0 . 1 0 1 6 / j . n e u r o b i o l a g i n g . 2 0 2 0 . 0 5 . 0 1 6. 

Page 21 of 21 

Chen _et al. Molecular Neurodegeneration_ (2025) 20:124 

59. Araque Caballero MA, et al. White matter diffusion alterations precede symptom onset in autosomal dominant alzheimer’s disease. Brain. 2018;141:3065– 80.  h t t p s : / / d o i . o r g / 1 0 . 1 0 9 3 / b r a i n / a w y 2 2 9. 

60. C Dean D, 3rd, et al. Association of amyloid pathology with Myelin alteration in preclinical alzheimer disease. JAMA Neurol. 2017;74:41–9.  h t t p s : / / d o i . o r g / 1 0 . 1 0 0 1 / j a m a n e u r o l . 2 0 1 6 . 3 2 3 2. 

61. Ringman JM, et al. Diffusion tensor imaging in preclinical and presymptomatic carriers of Familial alzheimer’s disease mutations. Brain. 2007;130:1767– 76.  h t t p s : / / d o i . o r g / 1 0 . 1 0 9 3 / b r a i n / a w m 1 0 2. 

62. Wang Q, et al. Quantification of white matter cellularity and damage in preclinical and early symptomatic alzheimer’s disease. Neuroimage Clin. 2019;22:101767.  h t t p s : / / d o i . o r g / 1 0 . 1 0 1 6 / j . n i c l . 2 0 1 9 . 1 0 1 7 6 7. 

63. Belin S, et al. Neuregulin 1 type III improves peripheral nerve myelination in a mouse model of congenital hypomyelinating neuropathy. Hum Mol Genet. 2019;28:1260–73.  h t t p s : / / d o i . o r g / 1 0 . 1 0 9 3 / h m g / d d y 4 2 0. 

64. Charles P, et al. Negative regulation of central nervous system myelination by polysialylated-neural cell adhesion molecule. Proc Natl Acad Sci U S A. 2000;97:7585–90.  h t t p s : / / d o i . o r g / 1 0 . 1 0 7 3 / p n a s . 1 0 0 0 7 6 1 9 7. 

65. de Faria O Jr., Gonsalvez DG, Nicholson M, Xiao J. Activity-dependent central nervous system myelination throughout life. J Neurochem. 2019;148:447–61. h t t p s : / / d o i . o r g / 1 0 . 1 1 1 1 / j n c . 1 4 5 9 2. 

66. Brose K, Tessier-Lavigne M. Slit proteins: key regulators of axon guidance, axonal branching, and cell migration. Curr Opin Neurobiol. 2000;10:95–102.  h t t p s : / / d o i . o r g / 1 0 . 1 0 1 6 / s 0 9 5 9 - 4 3 8 8 ( 9 9 ) 0 0 0 6 6 - 5. 

67. Brose K, et al. Slit proteins bind robo receptors and have an evolutionarily conserved role in repulsive axon guidance. Cell. 1999;96:795–806.  h t t p s : / / d o i . o r g / 1 0 . 1 0 1 6 / s 0 0 9 2 - 8 6 7 4 ( 0 0 ) 8 0 5 9 0 - 5. 

68. Kidd T, Bland KS, Goodman CS. Slit is the midline repellent for the robo receptor in drosophila. Cell. 1999;96:785–94.  h t t p s : / / d o i . o r g / 1 0 . 1 0 1 6 / s 0 0 9 2 - 8 6 7 4 ( 0 0 ) 8 0 5 8 9 - 9. 

69. Liu X, et al. Slit2 regulates the dispersal of oligodendrocyte precursor cells via Fyn/RhoA signaling. J Biol Chem. 2012;287:17503–16.  h t t p s : / / d o i . o r g / 1 0 . 1 0 7 4 / j b c . M 1 1 1 . 3 1 7 6 1 0. 

70. Li JC, et al. Increased permeability of the blood-brain barrier and alzheimer’s disease-like alterations in slit-2 Transgenic mice. J Alzheimers Dis. 2015;43:535–48.  h t t p s : / / d o i . o r g / 1 0 . 3 2 3 3 / J A D - 1 4 1 2 1 5. 

71. Shen Y et al. CSF proteomics identifies early changes in autosomal dominant Alzheimer’s disease. Cell. 2024;187:6309–6326e6315.  h t t p s : / / d o i . o r g / 1 0 . 1 0 1 6 / j . c e l l . 2 0 2 4 . 0 8 . 0 4 9 

72. Sziraki A, et al. A global view of aging and alzheimer’s pathogenesis-associated cell population dynamics and molecular signatures in human and mouse brains. Nat Genet. 2023;55:2104–16.  h t t p s : / / d o i . o r g / 1 0 . 1 0 3 8 / s 4 1 5 8 8 - 0 2 3 - 0 1 5 7 2 - y. 

73. Paloneva J, et al. Loss-of-function mutations in TYROBP (DAP12) result in a presenile dementia with bone cysts. Nat Genet. 2000;25:357–61.  h t t p s : / / d o i . o r g / 1 0 . 1 0 3 8 / 7 7 1 5 3. 

74. Kaifu T, et al. Osteopetrosis and thalamic hypomyelinosis with synaptic degeneration in DAP12-deficient mice. J Clin Invest. 2003;111:323–32.  h t t p s : / / d o i . o r g / 1 0 . 1 1 7 2 / J C I 1 6 9 2 3. 

76. Lanier LL. DAP10- and DAP12-associated receptors in innate immunity. Immunol Rev. 2009;227:150–60.  h t t p s : / / d o i . o r g / 1 0 . 1 1 1 1 / j . 1 6 0 0 - 0 6 5 X . 2 0 0 8 . 0 0 7 2 0 . x. 

77. Hamerman JA, Tchao NK, Lowell CA, Lanier LL. Enhanced Toll-like receptor responses in the absence of signaling adaptor DAP12. Nat Immunol. 2005;6:579–86.  h t t p s : / / d o i . o r g / 1 0 . 1 0 3 8 / n i 1 2 0 4. 

78. Sjolin H, et al. DAP12 signaling regulates plasmacytoid dendritic cell homeostasis and down-modulates their function during viral infection. J Immunol. 2006;177:2908–16.  h t t p s : / / d o i . o r g / 1 0 . 4 0 4 9 / j i m m u n o l . 1 7 7 . 5 . 2 9 0 8. 

79. Kobayashi M, Konishi H, Takai T, Kiyama H. A DAP12-dependent signal promotes pro-inflammatory polarization in microglia following nerve injury and exacerbates degeneration of injured neurons. Glia. 2015;63:1073–82.  h t t p s : / / d o i . o r g / 1 0 . 1 0 0 2 / g l i a . 2 2 8 0 2. 

80. Divangahi M, et al. Critical negative regulation of type 1 T cell immunity and immunopathology by signaling adaptor DAP12 during intracellular infection. J Immunol. 2007;179:4015–26.  h t t p s : / / d o i . o r g / 1 0 . 4 0 4 9 / j i m m u n o l . 1 7 9 . 6 . 4 0 1 5. 

81. Bemiller SM, et al. TREM2 deficiency exacerbates Tau pathology through dysregulated kinase signaling in a mouse model of Tauopathy. Mol Neurodegener. 2017;12:74.  h t t p s : / / d o i . o r g / 1 0 . 1 1 8 6 / s 1 3 0 2 4 - 0 1 7 - 0 2 1 6 - 6. 

82. Lee SH et al. Trem2 restrains the enhancement of tau accumulation and neurodegeneration by beta-amyloid pathology. Neuron. 2021;109:1283– 1301e1286.  h t t p s : / / d o i . o r g / 1 0 . 1 0 1 6 / j . n e u r o n . 2 0 2 1 . 0 2 . 0 1 0 

83. Leyns CEG, et al. TREM2 function impedes Tau seeding in neuritic plaques. Nat Neurosci. 2019;22:1217–22.  h t t p s : / / d o i . o r g / 1 0 . 1 0 3 8 / s 4 1 5 9 3 - 0 1 9 - 0 4 3 3 - 0. 

84. Sayed FA, et al. Differential effects of partial and complete loss of TREM2 on microglial injury response and tauopathy. Proc Natl Acad Sci U S A. 2018;115:10172–7.  h t t p s : / / d o i . o r g / 1 0 . 1 0 7 3 / p n a s . 1 8 1 1 4 1 1 1 1 5. 

85. Zhu B, et al. Trem2 deletion enhances Tau dispersion and pathology through microglia exosomes. Mol Neurodegener. 2022;17:58.  h t t p s : / / d o i . o r g / 1 0 . 1 1 8 6 / s 1 3 0 2 4 - 0 2 2 - 0 0 5 6 2 - 8. 

86. Franke TF. Intracellular signaling by akt: bound to be specific. Sci Signal. 2008;1:pe29.  h t t p s : / / d o i . o r g / 1 0 . 1 1 2 6 / s c i s i g n a l . 1 2 4 p e 2 9. 

87. Razani E, et al. The PI3K/Akt signaling axis in alzheimer’s disease: a valuable target to stimulate or suppress? Cell Stress Chaperones. 2021;26:871–87.  h t t p s : / / d o i . o r g / 1 0 . 1 0 0 7 / s 1 2 1 9 2 - 0 2 1 - 0 1 2 3 1 - 3. 

88. C ON. PI3-kinase/Akt/mTOR signaling: impaired on/off switches in aging, cognitive decline and alzheimer’s disease. Exp Gerontol. 2013;48:647–53.  h t t p s : / / d o i . o r g / 1 0 . 1 0 1 6 / j . e x g e r . 2 0 1 3 . 0 2 . 0 2 5. 

89. Perluigi M, Di Domenico F, Barone E, Butterfield DA. mTOR in alzheimer disease and its earlier stages: links to oxidative damage in the progression of this dementing disorder. Free Radic Biol Med. 2021;169:382–96.  h t t p s : / / d o i . o r g / 1 0 . 1 0 1 6 / j . f r e e r a d b i o m e d . 2 0 2 1 . 0 4 . 0 2 5. 

#### **Publisher’s note** 

Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations. 

75. Nataf S, et al. Brain and bone damage in KARAP/DAP12 loss-of-function mice correlate with alterations in microglia and osteoclast lineages. Am J Pathol. 2005;166:275–86.  h t t p s : / / d o i . o r g / 1 0 . 1 0 1 6 / S 0 0 0 2 - 9 4 4 0 ( 1 0 ) 6 2 2 5 1 - 1. 


