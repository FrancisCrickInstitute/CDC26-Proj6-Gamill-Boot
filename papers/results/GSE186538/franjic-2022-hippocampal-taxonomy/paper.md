<!-- source: mmc9.pdf; backend: pymupdf4llm; pages: all -->
# mmc9

Article 

###### Transcriptomic taxonomy and neurogenic trajectories of adult human, macaque, and pig hippocampal and entorhinal cells 

###### Graphical abstract 



<!-- Start of picture text -->
Pig Adult neurogenic trajectories<br>SW Mouse Pig Macaque Human<br>y) a?<br>Astrocytes @ Radial glia-like cells @ nIPC<br>Macaque Neuroblast @ Granule cells<br>4 ¢ 4 Transition from allo- to meso- to neocortex<br>4 HIP. EC MTG dIPFC<br>a meme — LSS<br>Human BE =<br>4 ( =<br>Primate- and cell type-specific METTL7B expression<br>, 3 Non-primate mammals Primates<br>MHP (09, cA2-4,cA1, Sub) ME © AD proteins (RTN4, APP, LRP1)  @ METTL7B.<br><!-- End of picture text -->

###### Authors 

Daniel Franjic, Mario Skarica, Shaojie Ma, ..., Andre M.M. Sousa, Pasko Rakic, Nenad Sestan 

###### Correspondence 

nenad.sestan@yale.edu 

###### In brief 

Using snRNA-seq of the adult human, macaque, and pig hippocampalentorhinal system, Franjic et al. defined shared and divergent cell type features, like primate-specific expression of METTL7B in some excitatory neurons and astrocytes. They also identified robust transcriptomic and histologic signatures of neurogenesis in the mouse, pig, and macaque but not humans. 

###### Highlights 

- d Single-nucleus RNA-seq of adult hippocampal-entorhinal cells in human, monkey, and pig 

- d Transcriptomic signatures of adult neurogenesis in mouse, pig, and monkey but not human 

- d Excitatory neuron diversification delineates transitions from 3- to 6-layered cortex 

- d METTL7B defines subregion-specific excitatory neurons and astrocytes in primates 



<!-- Start of picture text -->
&=<br><!-- End of picture text -->

Franjic et al., 2022, Neuron 110, 452–469 February 2, 2022 ª 2021 The Authors. Published by Elsevier Inc. https://doi.org/10.1016/j.neuron.2021.10.036 

© Ce **ll** ?ress 

**ll** OPEN ACCESS 



###### Article 

###### Transcriptomic taxonomy and neurogenic trajectories of adult human, macaque, and pig hippocampal and entorhinal cells 

Daniel Franjic,<sup>1,10</sup> Mario Skarica,<sup>1,10</sup> Shaojie Ma,<sup>1,2,10</sup> Jon I. Arellano,<sup>1,10</sup> Andrew T.N. Tebbenkamp,<sup>1,10</sup> Jinmyung Choi,<sup>1</sup> Chuan Xu,<sup>1</sup> Qian Li,<sup>1</sup> Yury M. Morozov,<sup>1</sup> David Andrijevic,<sup>1</sup> Zvonimir Vrselja,<sup>1</sup> Ana Spajic,<sup>1</sup> Gabriel Santpere,<sup>1,3</sup> Mingfeng Li,<sup>1</sup> Shupei Zhang,<sup>1</sup> Yang Liu,<sup>4</sup> Joshua Spurrier,<sup>5</sup> Le Zhang,<sup>5</sup> Ivan Gudelj,<sup>1</sup> Lucija Rapan,<sup>1</sup> Hideyuki Takahashi,<sup>5</sup> Anita Huttner,<sup>6</sup> Rong Fan,<sup>4</sup> Stephen M. Strittmatter,<sup>5</sup> Andre M.M. Sousa,<sup>1,7</sup> Pasko Rakic,<sup>1,8</sup> and Nenad Sestan<sup>1,2,8,9,11,</sup> * 1Department of Neuroscience, Yale School of Medicine, New Haven, CT 06510, USA 

2Department of Genetics, Yale School of Medicine, New Haven, CT 06510, USA 

3Neurogenomics Group, Research Programme on Biomedical Informatics (GRIB), Hospital del Mar Medical Research Institute (IMIM), DCEXS, Universitat Pompeu Fabra, 08003 Barcelona, Catalonia, Spain 

4Department of Biomedical Engineering, Yale Stem Cell Center and Yale Cancer Center, and Human and Translational Immunology Program, Yale University, New Haven, CT 06520, USA 

5Program in Cellular Neuroscience, Neurodegeneration and Repair, Departments of Neurology and of Neuroscience, Yale School of Medicine, New Haven, CT 06536, USA 

6Department of Pathology, Brady Memorial Laboratory, Yale School of Medicine, New Haven, CT 06510, USA 

7Waisman Center and Department of Neuroscience, School of Medicine and Public Health, University of Wisconsin-Madison, Madison, WI 53705, USA 

8Kavli Institute for Neuroscience, Yale School of Medicine, New Haven, CT 06510, USA 

9Departments of Psychiatry and Comparative Medicine, Program in Cellular Neuroscience, Neurodegeneration and Repair, and Yale Child Study Center, Yale School of Medicine, New Haven, CT 06510, USA 10These authors contributed equally 11Lead contact *Correspondence: nenad.sestan@yale.edu https://doi.org/10.1016/j.neuron.2021.10.036 

###### SUMMARY 

The hippocampal-entorhinal system supports cognitive functions, has lifelong neurogenic capabilities in many species, and is selectively vulnerable to Alzheimer’s disease. To investigate neurogenic potential and cellular diversity, we profiled single-nucleus transcriptomes in five hippocampal-entorhinal subregions in humans, macaques, and pigs. Integrated cross-species analysis revealed robust transcriptomic and histologic signatures of neurogenesis in the adult mouse, pig, and macaque but not humans. Doublecortin (DCX), a widely accepted marker of newly generated granule cells, was detected in diverse human neurons, but it did not define immature neuron populations. To explore species differences in cellular diversity and implications for disease, we characterized subregion-specific, transcriptomically defined cell types and transitional changes from the three-layered archicortex to the six-layered neocortex. Notably, METTL7B defined subregion-specific excitatory neurons and astrocytes in primates, associated with endoplasmic reticulum and lipid droplet proteins, including Alzheimer’s disease-related proteins. This resource reveals cell-typeand species-specific properties shaping hippocampal-entorhinal neurogenesis and function. 

###### INTRODUCTION 

The hippocampal formation (HIP) and entorhinal cortex (EC) are critical components of a widespread neural network for memory and integration of space and time (Gloor, 1997; Andersen, 2007; Buzsa´ ki and Moser, 2013) and are selectively vulnerable in Alzheimer’s disease (AD). Based on cytoarchitectonic, cellular, and circuit-related features, the hippocampal-entorhinal system can be divided into subregions that include the simpler threelayered allocortex of the dentate gyrus (DG), hippocampus proper (cornu ammonis [CA]), and subiculum (Sub) and the 

more complex laminated periallocortex (mesocortex) of the pre- and parasubicular areas and the EC (Freund, 2002; Suzuki and Amaral, 2004; Klausberger and Somogyi, 2008). The molecular basis of cell type diversity in these subregions and their homology with bordering neocortical cell types remains poorly understood (Kriegstein and Connors, 1986; Hoogland and Vermeulen-Vanderzee, 1989; Reiner, 1991; Ishizuka, 2001; Zeisel et al., 2015; Cembrowski et al., 2016b; Mercer and Thomson, 2017; Shepherd and Rowe, 2017). Laminar organization and cytoarchitecture changes gradually from allocortex to neocortex sectors across this region. Histological, physiological, and 



452 Neuron 110, 452–469, February 2, 2022 ª 2021 The Authors. Published by Elsevier Inc. This is an open access article under the CC BY-NC-ND license (http://creativecommons.org/licenses/by-nc-nd/4.0/). 

**ll** OPEN ACCESS 

###### Article 

connectional studies suggest that the allocortex is composed of glutamatergic excitatory projection neurons that resemble those in the deep layers of the mammalian neocortex (Kriegstein and Connors, 1986; Reiner, 1991; Ishizuka, 2001; Luzzati, 2015; Shepherd and Rowe, 2017). 

Neurogenesis of granule cells in the adult DG has been documented across mammalian species (Patzke et al., 2015) and studied extensively in rodents, propelling a number of hypotheses about its functional role in cognitive processes and its potential for regenerative approaches. Adult neurogenesis also persists in non-human primates, but at substantially lower levels than in rodents (Gould et al., 1998; Kornack and Rakic, 1999; Ngwenya et al., 2006; Jabe` s et al., 2010; Kohler et al., 2011; Yuan et al., 2014). However, there is no consensus regarding the existence of significant neurogenesis in the adult human DG. Previous studies have provided evidence of generation of granule cells in the adult and aged human DG through detection of cell proliferation (Eriksson et al., 1998; Spalding et al., 2013). Other studies have reported varied amounts of cells expressing doublecortin (DCX; a widely adopted marker of neuroblasts and immature neurons) in the adult human DG (Knoth et al., 2010; Boldrini et al., 2018; Moreno-Jime´ nez et al., 2019; Tobin et al., 2019). Similarly, bulk tissue RNA sequencing shows expression of DCX in the adult and aged human HIP, albeit dramatically lower than in the developing human or adult macaque HIP (Kang et al., 2011; Sousa et al., 2017; Zhu et al., 2018). Conversely, other studies have failed to identify neural progenitors or DCX-expressing neuroblasts after childhood in human DG samples (Dennis et al., 2016; Cipriani et al., 2018; Sorrells et al., 2018; Seki et al., 2019). Recently, single-cell RNA sequencing has been applied to characterize the process of DG neurogenesis at developmental and adult stages in mice, revealing the gene expression cascades along the granule cell lineage, from radial glia-like (RGL) cells to neural intermediate progenitor cells (nIPCs), to neuroblast cells, to granule cells, (Hochgerner et al., 2018). This technique is well suited to bridge histologic and genetic analyses of cell lineage subtypes and possibly resolve the controversy surrounding human adult neurogenesis (Kempermann et al., 2018; Kuhn et al., 2018; Lee and Thuret, 2018; Paredes et al., 2018; Abbott and Nigussie, 2020). 

Within the human hippocampal-entorhinal system, some cell types and circuits are selectively vulnerable to certain pathological processes, including ischemia or AD pathology and agerelated neuronal loss (Schmidt-Kastner and Freund, 1991; Braak and Del Tredici, 2015). Given this selectivity, more detailed molecular and cellular profiling of this system will aid our understanding of the human brain and neuropsychiatric disease. 

To investigate key cell-type- and species-specific differences in gene expression, neurogenic capacity, and variable disease susceptibility, we performed high-coverage single-nucleus RNA sequencing (snRNA-seq) on five anatomically defined subregions of the hippocampal-entorhinal system from adult human donors (DG, CA2–CA4, CA1, Sub, and EC). We also profiled DG cell populations from adult rhesus macaques (Macaca mulatta) and all hippocampal fields from young adult pigs (Sus scrofa). Similar to recent snRNA-seq studies of the postmortem adult human hippocampal-entorhinal system (Habib et al., 2017; Grub- 

man et al., 2019; Ayhan et al., 2021; Leng et al., 2021), these findings identify highly diverse cell populations with clear regional distinctions. Additionally, we investigated underlying species-level distinctions within this region by cross-species integrative comparisons with parallel samples from young adult mice (Mus musculus) (Hochgerner et al., 2018), supporting higher-order inferences relative to evolution, behavior, and disease. This interactive resource is accessible at http:// resources.sestanlab.org/hippocampus. 

###### RESULTS 

###### Transcriptomic diversity of adult human hippocampal and entorhinal cells 

We used snRNA-seq to profile five subregions (DG, CA2–CA4, CA1, Sub, and EC) microdissected from fresh-frozen postmortem brains of clinically unremarkable adult human donors (age, 53 ± 5 years; postmortem interval [PMI], 15.6 ± 2.0 h of mostly cold ischemic time; 2 females and 4 males; Figures 1A–1D; Table S1). Unbiased isolation of nuclei using our modified protocol (Li et al., 2018; Zhu et al., 2018) followed by single nucleus RNA (snRNA) barcoding, cDNA sequencing, and quality filtering yielded 219,058 high-quality single-nucleus profiles (Figures 1A–1D and S1A–S1C). Expression patterns of major cell type markers identified 69,461 neurons (35.7% ± 4.1%) and 149,597 (64.3% ± 4.1%) non-neuronal cells (NNCs) (Figures 1B–1D and S1D). Within neurons, there were 55,888 (77.8% ± 2.8% of all neurons) glutamatergic excitatory neurons (ExNs) and 13,542 (22.1% ± 2.8%) GABAergic inhibitory neurons (InNs), proportions that varied substantially between regions (Figure S1C). 

Iterative clustering identified 69 transcriptomically distinct cell clusters across all donors (Figures 1B–1D) that were organized into a dendrogramatic taxonomy reflecting their unique gene expression patterns. This revealed 25 ExN subtypes, 23 InN subtypes, a Cajal Retzius-like cell type, and 20 NNC subtypes (Figures 1E, S1E, and S1F), which were all broadly mapped to those defined previously in the adult human hippocampus (Figures S1G and S1H), where subregions were not selectively dissected (Habib et al., 2017; Ayhan et al., 2021). Within ExN subtypes, apart from the expected transcriptomic diversity following the cytoarchitectonic organization of the HIP and EC (Figure 1E), we found marked heterogeneity in the molecular profiles within regions, indicating a finer molecular subdivision than the apparent cytoarchitecture. For example, in the DG, we found two distinct subclusters of PROX1-expressing granule cells, characterized by expression of PDLIM5 and SGCZ, respectively (Figure S1F). Similar population diversity was identified in CA1, CA2–CA4, and Sub (Figures 1E and S1F), matching those described previously (Nielsen et al., 2010; Slomianka et al., 2011; Cipriani et al., 2016; Cembrowski et al., 2018; Cembrowski et al., 2016a, 2016b). Within the EC, ExNs exhibited much more diversity than the expected division by laminar features, and we identified neuron subtypes marked by layer 2/3 markers (CUX2 and RELN) or deep layer markers (TLE4, ADRA1A, and/or THEMIS). 

In contrast to ExNs, InN and NNC types were distributed more uniformly, without significant transcriptomic diversity across regions (Figure 1E). InN subtypes were distinguished by major markers (SST, PVALB, VIP, and LAMP5), and NNC populations 



Neuron 110, 452–469, February 2, 2022 453 

# **ll** <mark>|</mark> ©@ Ce OPEN ress ACCESS 

#### Neuron Article 



<!-- Start of picture text -->
Aes1); = Single-nucleussuspension 10X Chromium Sequencing<br>Lowe > vueuy > > (a<br>= DG Le a<br>mCAI _ ©<br>CA2-4 : ? ry<br>SubEC —_— “ men : lm SC) (219,058Quality controlnuclei)<br>B Cell types c Regions D Donors<br>“~@ “~% “~@<br>-& © ~& ae ~%& <.,<br>~® co> . @EXN - <pe 200ca4 <=yy >» #3e#2<br>Vv. 2 @ InN ® V sol @ v AR 38<br>ok @NNC EC 0 H6<br>E 0# of$625 nuclei22500 9 25Regions§0 75 100 9 25Donors.50 75 190 arEr@adeesBs @ e<br>Average expression swum % expressed -25 +50 #75 © 100<br><!-- End of picture text -->

Figure 1. Cell type diversity in the human hippocampal-entorhinal system revealed by snRNA-seq (A) Schematic of the analytic workflow. 

(B–D) UMAP visualization of all nuclei, colored by major cell types (B), subregions (C), and donors (D). 

(E) Dendrogram depicting the hierarchical taxonomy across all cell subtypes. Bar plots show the number of nuclei and relative subregional and donor contributions, with the coloring scheme conforming to (B)–(D). The dot plot shows the expression of marker genes. GC, granule cell; MC, mossy cell; Astro, astrocyte; OPC, oligodendrocyte precursor cell; COP, committed OPC; Oligo, oligodendrocyte; Micro, microglia; Macro, macrophage; Myeloid, myeloid cell; T, T cell; aEndo, arterial endothelial cell; PC, pericyte; vSMC, venous smooth muscle cell; aSMC, arterial smooth muscle cell; VLMC, vascular and leptomeningeal cell. See also Figure S1. 

454 Neuron 110, 452–469, February 2, 2022 

**ll** OPEN ACCESS 

###### Article 

###### included astrocytes, oligodendrocyte precursor cells, oligodendrocytes, microglia, and vasculature cells. 

These data present high-resolution cell populations extending previous findings outlining the functional cell diversity in the human hippocampal-entorhinal system (Freund, 2002; Suzuki and Amaral, 2004; Klausberger and Somogyi, 2008), which now enables detailed investigation of fundamental features of this system. 

###### snRNA-seq reveals a neurogenic trajectory in the macaque, pig, and mouse DG that is virtually absent in humans 

To ensure a robust analytic power to detect transcriptomic signatures of adult neurogenesis (Table S2), we collected 139,187 DG nuclei from 6 adult human donors (Figure S2A; Table S1; STAR Methods), each with 1–8 technical replicates. We also generated snRNA-seq data from adult rhesus macaques as a reference for neurogenesis in the primate lineage and from young adult pigs (Table S1) as a control for the PMI effect because they were analyzed at 30 min, 1 h, and 7 h of warm ischemic PMI. To take full advantage of the inter-species information, we integrated our human, macaque, and pig DG data with published singlecell RNA-seq data from the young adult mouse DG (Hochgerner et al., 2018), an established animal model with robust adult neurogenesis, to screen for neurogenic cells as well as DCX expression in these species. The integration revealed a broad cell type matching across species (Figures 2A, S2B, and S2C) and showed that RGL cells clustered with astrocytes because they share expression of multiple astrocyte markers (Figure 2A; Bonaguidi et al., 2011; Hochgerner et al., 2018; Arellano et al., 2021). Homologs of mouse nIPCs and neuroblasts were robustly observed in the pig and macaque but not humans, even though we profiled 25 times more cells in humans and were able to detect DCX transcripts in all human DG samples (Figures 2A and S2A). 

Reintegration with only the granule cell lineage and astrocytes confirmed the alignment and unveiled a clearer trajectory from nIPC to neuroblast to granule cell in the mouse, pig, and macaque but not humans (Figure 2B). Those variations among species were recapitulated via RNA velocity (Figure 2B), which infers cell differentiation lineage by leveraging splicing dynamics (Bergen et al., 2020). To more rigorously identify human cells matching expression profiles of homolog nIPCs and neuroblasts, we used Seurat and Harmony (Korsunsky et al., 2019; Stuart et al., 2019) to perform pairwise integration between humans and each of the other species. Summarizing all integrations, we found a total of 20 cells located in the vicinity of homolog progenitors and neuroblast cells in humans (Figures 2C and S2D). 

However, allocation in the domain of homolog progenitors and neuroblasts per se does not imply neurogenic identity because multiple factors, such as low cell quality, interspecies differences, and method-specific bias, may contribute to the misplacement. To assess the identity of these cells and the change of signatures delineating granule cell differentiation across species, we obtained subtype marker genes in the mouse, pig, and macaque. Expression patterns of these markers confirmed the alignment of homolog progenitors and neuroblasts across species (Figures S2E and S2F) and identified markers shared in at least two species. These include multiple 

cell cycle genes in nIPCs (e.g., TOP2A, CENPF, and MKI67) and some common neuroblast markers (DCX and CALB2) in neuroblasts (red gene labels, Figures 2C and S2G). The shared neuroblast markers also included ST8SIA2 (red gene labels, Figure S2G), a gene encoding a polysialyltransferase that polysialylates NCAM to produce PSA-NCAM (Angata et al., 2002), which is also considered a marker of neuroblasts and immature neurons (Seki et al., 2019). However, some shared markers showed distinct patterns in humans, with very high expression in mature granule cells (Figure S2G). Moreover, multiple markers exhibited distinct patterns across species (e.g., NEUROD4 and DUSP14; blue gene labels, Figure 2C), suggesting that transcriptomic neurogenic signatures are not fully preserved across species and that defining cell identity should be done with caution. 

Next we sought to screen for the presence of these transcriptomically defined markers along with other traditional progenitor and neuroblast markers in the adult human DG (Hochgerner et al., 2018; Berg et al., 2019). Among the 20 human cells clustered with homolog progenitors and neuroblast cells in the uniform manifold approximation and projection (UMAP) space, we observed extremely low expression for most of the markers and expression comparable with background granule cells for the rest (Figure 2C). There is only one cell showing neuroblast features characterized by co-expression of PROX1, DCX, CALB2, NEUROD6, and DPYSL3 (blue arrow, Figure 2C). We also recognized one putative nIPC in humans co-expressing PROX1 and several nIPC markers (cell indicated by a red arrow, Figure 2C), including TOP2A, CENPF, and MKI67. Unbiased co-expression searching only revealed one additional PROX1-expressing granule cell co-expressing these neuroblast markers (DCX, CALB2, and DPYSL3) in humans (Figures S2G and S2H). Still, this gene profile was not specific enough to define putative neuroblasts because high co-expression of these 3 putative neuroblast markers and PROX1 was observed in InNs, especially in humans. 

Because neuroblasts at later stages of maturation may possess a combination of progenitor and mature granule cell signatures reminiscent of the doublet features, we further incorporated the previously removed doublets into the human-mouse integrative analysis. Only a few human cells aligned with the mouse neuroblast subtype (Figure S2I), and their expression profiles were suggestive of glia or mature neuron or neuron/glia doublets but not neurogenic cells (Figure S2J). Considering that human prenatal and adult neuroblast cells may share transcriptomic similarity, as observed in the mouse (Hochgerner et al., 2018), we further projected adult human DG data to fetal human DG data (Zhong et al., 2020). Again, no clear granule cell trajectory or cells expressing nIPC or neuroblast markers were detected in adult humans (Figures S2K and S2L). Our exhaustive integrative cross-species analysis identified clear and robust trajectories for adult neurogenesis in mouse, pig, and macaque, but not in humans. We only identified one cell with a transcriptomic profile consistent with neuronal progenitors and one cell with a profile consistent with neuroblasts among 139,187 DG cells (0.0007% for each cell) and 32,067 granule cells (0.003% for each cell), a ratio substantially lower than previous estimations based on DCX protein expression and<sup>14</sup> C incorporation analysis, which suggested a range of 28–1,218 neuroblasts for our sample size (see Table S2 for details). 



Neuron 110, 452–469, February 2, 2022 455 

## **ll** <mark>i</mark> @Ce OPEN Press ACCESS 

##### Neuron Article 



<!-- Start of picture text -->
A Species Mouse (5192 cells) Pig (36851 nuclei) | Macaque (36107 nuclei) Human (139187 nuclei)<br>£ Ependymal ‘opc<br>Vy ipo ipo“? pe vas Nea<br>Shee’ mace ‘Oto<br>B ‘Species Mouse (3700 cells) Pig (6735 nuclei) Macaque (24429 nuclei) Human (49275 nuclei)<br>fix. @Mouse rae Astro<br>S Pig FN, omy, Po, eRGL<br>1 RGL<br>cc 4 cc aN ec cc s<br>208s 0S (98a oe hut<br>c Major cell type markers: nIPC markers NB markers<br>igs be ea<br>FIM SSHRIE: dgdrseerssesevsseseeeeececesrengrazeesset 1. SsueuESHREPEREEEEEE Geet PUCURERRCERG ETE OPE<br>“ ct seheder~ ener desc) + BaSCIE TERSETTSEELGSERSEC SC- JERSSEL TES E T DASECRSESCS SESE9¢ Cibsbsnasenercesesard<br>:<br>random<br>pe<br>See<br>Gene category % expressed Scaled og oem nUMIs<br>markers Wl Markers ° 25 @ 50 @ 75 @ 100 pression “hr. mo mt m2 M>-3<br><!-- End of picture text -->

Figure 2. Cross-species analysis of transcriptomic signatures of adult neurogenic trajectories (A and B) Seurat integration of all DG cells (A) or only astrocytes (Astro) and the granule cell (GC) lineage (B) across species. In (B), arrow directions and lengths are correlated with cell differentiation paths and speed, respectively. 

(C) Expression of cluster markers across species. The categories ‘‘progenitor’’ and ‘‘neuroblast’’ were annotated manually (Hochgerner et al., 2018; Berg et al., 2019). Center: dot plot depicting the expression of the markers, with dots colored by species. Bottom: marker expression in the 20 human cells residing in the nIPC and neuroblast domain as well as the randomly sampled human GCs. The first two rows highlighted by arrows represent the two putative human neurogenic cells. RGL, radial glia-like cells; nIPC, neural intermediate progenitor cell; NB, neuroblasts. CA2–CA4, CA2–CA4 ExNs; CA1 Sub, CA1 and Sub ExNs. See also Figure S2 and Table S2. 

###### DCX RNA is not a specific marker of neuroblasts or immature granule neurons 

To further investigate the neurogenic potential, we profiled DCX RNA expression across species. Datasets from the four species were down-sampled to the same sequencing depth to have comparable metrics (STAR Methods). This revealed comparable 

magnitudes of DCX expression levels and similar expression patterns across species but selective enrichment in mouse neuroblasts and, to a lesser extent, in pig and macaque neuroblasts (Figure 3A). Importantly, DCX expression with at least one unique molecular identifier (UMI) was found in granule cells across species, with humans showing the scarcest expression (mouse, 

456 Neuron 110, 452–469, February 2, 2022 

**ll** © Ce OPEN >ress ACCESS <mark>i</mark> 

##### Neuron Article 



<!-- Start of picture text -->
A ~Mouse Pig Expression ratio; Macaque Human nUMIs0<br>60 s £ 1<br>20 Pie pgm7 OP Po<0 ee Cas¢ m3ae<br>ool Teen 2 pa LES rp Se 8 M980, SPFL Se een<br>log (averge library size-normalized expression)<br>x .15 atte Sled ollh<br>S 00 ST So i<br>QS) ayEMEP“SueTBEELEEE — SESE ESREELEPOE SSE — ESOSKe BSHPREAELE — LPSGPF FSBFLEES LES<br>UMI expression on the UMAP-<br>ion ian ton lan<br>cao cw cos<br>néoa néa. Né4 nUMIs-<br>cc a2<br>cc oc CC mss<br>B Cell type proportions in DCX+ cells c Enrichment of neuroblast markers<br>Mouse Pig Macaque -~—-Human MousNB mark rs e Pig NB markers Macaque NB markers custom NB markers<br>Og le} IIa l |<br>= | F WY fy<br>x PPEPPOPEPEPEPPPE PL Pwegwepepenwn™<br>HRs. orc ne oo uc fIcA2-<fiNicat sub finn group1: (DCX+ NB) vsDox.(DCX- GC) group2:Mouse(DCX+©NB Macaque& GC) vs (DCX- GC)<br>‘sto OPC [Mfotgo[ffimmune [lependymat ilves 28 Dcx+ Pig @Human<br>D Mouse Pig Macaque Human. E Merge DCX GAD1<br><!-- End of picture text -->

Figure 3. Hippocampal DCX expression across species 

(A) Top: the numbers (text label) and percentages (y axis) of cells expressing DCX. Center: average library size-normalized expression of DCX. Bottom: DCX expression on UMAP, with insets highlighting the NB domain. 

(B) Cell type proportions of DCX-expressing cells across species. 

(C) Enrichment of different sets of NB markers in DCX+ compared with DCX� cells. Significance was tested using one-tailed Wilcoxon rank-sum test (**p < 0.01; ns, not significant). 

(D) Images of the mouse, pig, macaque, and human DG immunolabeled against DCX. The scale bars represent 50 mm (mouse, pig, and macaque) and 75 mm (human). GCL, granular cell layer; ML, molecular layer. 

(E) Colocalization of DCX and GAD1 in one cell with InN morphology in the molecular layer of the human DG. Scale bar, 30 mm. See also Figure S3 and Table S3. 

Neuron 110, 452–469, February 2, 2022 457 

**ll** OPEN ACCESS 

Article 



3.21%; pig, 14.88%; rhesus macaque, 3.08%; human, 110 of 32,067 or 0.34%) (Figure 3A; Table S3). However, one UMI is a low baseline that could represent background and does not reliably confer cell identity (Figure S1D). Accordingly, we compared DCX expression of at least 2 UMIs and found a similar pattern, still with humans showing the scarcest expression (mouse, 0.51%; pig, 1.97%; rhesus macaque, 0.2%; human, 4 of 32,067 or 0.01%; Table S3). Conversely, prominent DCX expression was detected in non-granule cells, especially in InNs, where 7.28% expressed at least 2 DCX UMIs (Figure 3A; Table S3), suggesting that low expression, rather than low detection, is the explanation for the scarce presence of DCX in human granule cells. Although human samples overall have a longer PMI (Table S1), this clear expression of DCX indicates that the long PMIs do not limit detection of DCX transcripts. Nonetheless, we further evaluated the effect of PMI by performing snRNA-seq analysis in pig brains with PMI of 30 min, 1 h, and 7 h. Pig brains were kept at room temperature (warm PMI), while human specimens used in our study spent typically less than 4 h at room temperature (warm PMI) before they were refrigerated (cold PMI) to slow down tissue and cell deterioration until autopsy. The longer warm PMI in pig brains is likely to exacerbate the effect of the postmortem interval compared to cold preserved brains, but the results showed comparable DCX expression and similar abundance ofneural progenitors and neuroblasts in all three conditions, once again suggesting that PMI might not be a substantial factor influencing RNA preservation and/or detection (Figure S3C). Similar to humans, DCX expression outside of the neuroblast/granule cell population was detected in all analyzed species, but it was more prominent in the pig and primates than in mice (Figure 3B). These results suggest that DCX expression per se is inadequate to define adult neurogenesis. 

To further interrogate whether the 110 DCX-expressing human granule cells might be neuroblasts, we tested whether they were enriched in neuroblast markers compared with DCX-negative granule cells. Our results showed lack of enrichment in neuroblast markers (Figure 3C), a pattern that persists in the original human data with higher depth prior to down-sampling (Figure S3B). This result was in stark contrast with the mouse, pig, and macaque, which showed conserved enrichment of neuroblasts markers in DCX-expressing granule cells, ratifying the robustness of the method to detect potential neuroblasts overriding species differences. This result further confirms the absence of a detectable neurogenic trajectory in our human DG samples, revealed by the integrative analysis, and suggests that mature granule cells express some degree of DCX in the adult human DG, similar to other mature neuronal populations. 

We complemented these snRNA-seq analyses using immunohistochemistry with two different commonly used antibodies against DCX on the hippocampus of young adult mouse and pig, and adult rhesus macaque and human. Mice, pigs, and macaques exhibited numerous DCX-immunolabeled (DCX-IL) cells in the DG with immature and mature granule cell morphology (Figure 3D), as reported previously (Guidi et al., 2011; Jabe` s et al., 2010; Seki, 2002). In humans, we tested a cohort of 10 cases (Table S3) where the HIP and EC or amygdala were available. We screened the amygdala as an internal control for DCX detection because it harbors a large population of cells strongly immunola- 

beled with both DCX antibodies in the paralaminar nucleus (Sorrells et al., 2019). To maximize detection, we used several protocols for antigen retrieval, including one used in previous studies (Moreno-Jime´ nez et al., 2019; Flor-Garcı´a et al., 2020). However, we did not see significant differences between the protocols. With standard citrate buffer antigen retrieval, we could detect numerous reliably immunolabeled cells in the amygdala of all cases, occasional and scarcer DCX-IL cells in the EC and perirhinal cortex, and rare DCX-IL cells in the Sub and CA fields of some cases (Table S3). Although DCX-IL cells in the amygdala and EC showed strong labeling in the somata and processes, in the DG we only found some lightly DCX-IL cells, located mostly in the molecular layer or in the subgranular zone (SGZ) and hilus and occasionally within the granule cell layer (Figures 3D, S3D–S3G and S3M–S3Q). However, their morphology and localization were more consistent with GABAergic InNs than with immature granule cells, and, in fact, some of them were lightly labeled with GAD1, a marker of InNs (Figures 3E and S3M–S3R). These results are consistent with our snRNA-seq analysis. Similar lightly labeled cells were found in other regions, even in pyramidal cells, which also suggests the possibility of background staining (Figures S3D–S3G), although such labeling was not detected in controls lacking the primary antibody. Immunostaining against PSANCAM, a selective marker of neuroblasts and immature neurons in the DG of rodents (Seki, 2002), showed a completely different pattern of staining in the human, labeling numerous cells with InN morphology in the DG and hilar area (Figure S3H), as shown previously (Mikkonen et al., 1998; Seki et al., 2019), that matched the predominant distribution outside of the typical neurogenic lineage seen for DCX transcripts. We did not colocalize those markers because anti-DCX antibodies require antigen retrieval, and anti-PSA-NCAM immunostaining does not tolerate the same treatment. 

The possible effect of the PMI in the human samples did not preclude DCX detection because we could detect DCX-IL cells in the amygdala and EC/perirhinal cortex in cases with up to 24 h of mostly cold ischemic PMI. Additionally, we evaluated the effect of PMI in the pig DG with 15 and 24 h of cold ischemic PMI and in a macaque with a 16 h of cold ischemic PMI using immunohistochemistry (Figures S3I–S3L; Table S3). In both cases, there was a reduction in the number of DCX-IL cells, some of which exhibited varicose dendrites (Figures 3D and S3I–S3L). However, these results indicate that long PMIs do not preclude detection of DCX-IL cells in the DG or adjacent cortex. Cumulatively, our integrated cross-species snRNA-seq analysis and DCX immunohistochemistry revealed clear and robust evidence of adult neurogenesis in our mouse, pig, and macaque but not human tissue samples. 

###### Taxonomic relationship of neural cells across the allo-, 

###### meso-, and neocortex 

The putative homology between neurons in the hippocampal-entorhinal system and neocortical neurons, and in particular the cytoarchitectonic and evolutionary transition between the allo-, meso-, and neocortex, offers an opportunity to reveal organizational principles underlying the specialization and function of the cerebral cortex. To elucidate these principles, we compared cell profiles across hippocampal-entorhinal subregions and 

458 Neuron 110, 452–469, February 2, 2022 

OPEN ACCESS 

###### Article 



<!-- Start of picture text -->
ll<br><!-- End of picture text -->





<!-- Start of picture text -->
A Cell types Regions B<br>cana‘ aul ': el‘ =rar s OgSurg ZCat, «Sohig RELN23<br>-<br>- nosue Sew EGLE-6re1  cS 2 ans 6 \VjRad“WN 15-6 i?Me!een “ oe4<br>4% & ' A . af a4<br>A Fees | 5 <P> Gy Aes<br>pese <,“|' aOne © @HIP ¢FSPEATEBe secone<br>EC L23 ' @ EC poe eis<br>c A iH — D geInN SST ADAMTS12<br>VIP es Wh RvaLe, Se w\ SSTNPY<br>: eae | :<br>~ . ' ~ X ) ef eweis2<br>& InN SSTADAMTS12. InN SSTADAMTS12/ Pe O—0 PVALB<br>ig Sion | & typ 2 Bone<br>RAL? ited! eA, TF € 5. Rte} PVALB AOE<br>Paeae| PVALB So | yoy Be wi P<br>Nroro Ly iS a Ly a Te a \ v<br>VIPLAMPS* m4 : & Pr aNU7 ea<br>“ LAMPS ©" H . \ Pad LRA Lawes<br>MEIS2 ' a vie N Senor?<br>~ : & ViPLAMPS<br>E Vas’acop% opc '‘! ‘a_& Fcop AAstro [ss<br>*mmune | "= ; A<br>T “ecell 1 ae<br>Oligo i Tells WA<br>4 ' ; 4 x<br>Astro :: b Immune igo<br><!-- End of picture text -->

Figure 4. Transcriptomic similarities and differences of hippocampal, entorhinal, and neocortical cell types (A) Left: UMAP showing all ExN nuclei colored by subtype (left) or region (right). (B) Network demonstrating the extent of transcriptome similarities among ExN subtypes of the HIP, EC, MTG (Hodge et al., 2019), and dlPFC (Li et al., 2018). Dots represent the subtypes within each brain region, and the widths of lines represent the strength of similarity. Subtypes with regional specificity are outlined in corresponding colors. (C–F) As in (A) and (B) for InNs (C and D) and NNCs (E and F). Vas, vascular cell. 

transcriptomically defined cell types within two human neocortical regions: the dorsolateral prefrontal cortex (dlPFC/DFC) (Li et al.,2018) andmiddle temporal gyrus (MTG) (Hodge et al., 2019). 

Aside from the marked heterogeneity we observed within each subfield of the HIP (Figure 1E), we also observed a clear distinction between ExNs of the CA fields and Sub compared with those of the EC (Figures 4A and 4B) as well as those of the neocortical MTG and dlPFC. As expected from the laminar structure, we observed higher similarity between ExNs of MTG and dlPFC and, to a lesser extent, between ExNs of the EC and those of the MTG and dlPFC (Figure 4B). In total, we revealed 15 ExN subtypes with regional specificity (three in the DG, two in CA2–CA4, 

two in CA1, two in Sub, five in the EC, and one in the dlPFC, as outlined in Figure 4B). 

In particular, we found that deep-layer ExN subtypes in the neocortex were well represented in the EC and, to a lesser extent, in the HIP, but upper-layer neuron subtypes were not well represented (Figures 5A and S4A). For example, we identified two EC subtypes with characteristics of layer 2 cells expressing RELN that, similar to a previous report (Witter et al., 2017), did not correspond closely to any ExN subtype detected in the neocortex (Figure 4B). Consistent with this observation, all subtypes of HIP ExNs showed higher expression of molecular markers for neocortical deep-layer ExNs than for upper-layer ExNs (Figures S4A and 

Neuron 110, 452–469, February 2, 2022 459 



<!-- Start of picture text -->
|<br><!-- End of picture text -->

###### **ll** ©@ Ce OPEN ?ress ACCESS 

#### Neuron Article 



<!-- Start of picture text -->
A Temporal lobe: allo-, meso- and neocortex Prefrontal neocortex<br>HIP EC MTG PFC<br>oo<br>similarity— EC  L2L2 CUX2CUX2 CALBIILIRAPL2 Sof Exewet L 2  LAMPSo- uincooso7 LTK  Fe =12-a 1 -3L2-3 3  CUX2 C UX2Oxe NIN ARHNTNG1 G ACOL5SA2_ P 8ALMD<br>ng— 0.30504 EC L2 CUX2 LAMA. ) ExcExcExcL3-SRORBFILIPILve 3-412-4  RORBLINCO0807 CARMIPY GLP2 SaDieWo > (2-312-323[3-4 cua Saxe CUX2COX? RORB Nincretont ACURICACVRIC CLMN THSD7AINHBA<br>mm 07 EC L2.CUX2 POGFD | excL3-SRORBTWISTZ b>q > U3-8RORBPCBPSILIRAPLZ(3-8 RORS PCBPS ARHGAP1S<br>: EC L2 RELNBCLI1B f Exc L3-5 RORB COL22A1 P > (3-8(3-3 RORS Ons GaBRGtPCBPS LINGO2PLOHt<br>/)) Pets sRoRBesR! > 13-5 RORB GABRG PTPRO<br>DG GC PROX! PDLIMS | ECL2RELNeMPRIB f / ///] EXCL4-GRORBCIR. = HKee 13-838 RoR TNNT2 TsHHz21 KCNH7<br>DG.GC | ExcLS-GRORBTTC12 jsp (3-8 RORB TNNT2 PRR!<br>DG MC ARHGAP24DLC1HPROX! SGCZH = jj|| |, weeeeece=ECLSPCP4ECL RORB ADARBZ TLL f,7SK Excexc L4-5L4-SRORBFOLHIE RORBDAPK2 b>||yo__» [3-5L3-513-8 Bactiesy12 RORB RORB MIXRORB MKX Mick pause SCNSA GRINGRIN3A<br>CA CFAP299 SYN3 } RB TP Exc 5-6 THEMIS C10L3 4 + r<br>| HB) ) ECL5RORB TPG / Exc L8-6 THEMIS CRABP Reade is Opn] SMYDI Terie><br>CA2 CFAP299 HGF \\ | / EC L6 THEMIS CDH13 xc L5-6 THEMIS DCSTAM.i LGES OPRKT OPRK1 SMYDI SMYD1 SNTBtKCNDZ<br>CA1 dorsal GRIK1 GRM3 Wo| SSDSECL8 THEMIS RGS12SS SCLExc L4-5-6 FEZF2THEMIS SCNAB FCFI© WN Gp 5-6(5-6U5-6 FEZr2FEZF2FEZF2 NXPIi2 NxPH2 NXPH2 CHE GRIKi GPCS<br>CA ventral ACVR1C SYT13 Hy ECLSBCLIIBADRAIA i)» ExcL5~6FEZF2 ABO es te reece eve oreer<br>‘SUB Zp covscrczrzuas PARE USTED SyTe cone,<br>proximal ROBO1 COLSA2 EC LS6 TLE4 NXPH2 ie “— ExcL5-6SLCITA7ILIS ML)|) >>> (6LB FEZF2FEZF2 EVATNPFFR2 KCNK2<br>SUB proximal ROBO1 SEMASE #C- EC L6 TLE4 SULF1 fy SoL8 FEZP2 ORZTB | © LSFEZE2 NPEFR@ TPDsaL1<br>‘SUB distal FN1 NTNG1 \\™ EC L6b TLE4 CCN2 E xexc L 5-6GFEZF2SCUBE1FEZF2 EFTUD1P1 8° 1L 6 FEZF2 AMOTLDCBLD 1  CDHGMITF<br>B “Temporal lobe: al meso~ and neocortex Prerontal neocortex c ones<br>HP Ea MIG PFC 5 onan<br>BaSoy eguissestggagySEER CSETfi cfpreeeingaee 4 TAREyeagtgigt 227 I FO Baeatk & <aoe,<br>Sie a : . : = pool<br>a nos Ti Monerregons © Se<br>{ Ef 7 ae iH i rt ney<br>aR3 meeeeeea 1 ce : haninigiorieeg: . c e HEquneces.. 10)<br>fac Percent Expressed + 25 + £0 + 75 8 100 LEO SEO ES<br>D HIP EC MTG PFC<br>PVA “Beinn ssTADAMTSI2PVALB er" ‘% ChgVag ; a<br>LAM MEIS2 % i Se cd * « . @  HIPEC<br>= é a s a @ MTG<br>we; & A & 4 : Sere<br>VIP-LAMP5:NROEZAAoo IP mckoes)Syaos “Be “eh BOtalrate ‘ es]<br>E 7 Expression of specific markers of InN SST ADAMTS12<br>ee]: ‘e. sete<br>oem see fer Oossess oe .<br>eta : febee Seaeees Sei . . a9 40<br>ays he ft thet t the£4 3<br>eshte Bi oats . 2°60<br>HIP all InN clu EC all InN clusters. MTG all SST+ InN clusters PFC all SST+ InN clusters<br>Inn SsTADAMTS12<br><!-- End of picture text -->

Figure 5. Taxonomic relationships of cell types across the allo-, meso-, and neocortex (A) Transcriptomic relations across subtypes of pairwise regions, organized according to layer distributions. Broad layer distinction is marked by dotted lines. (B) Expression of neocortical upper-layer and deep-layer markers as well as region-specific genes. 

(legend continued on next page) 

460 Neuron 110, 452–469, February 2, 2022 

**ll** OPEN ACCESS 

###### Article 

S4B). Moreover, we observed lower expression of key molecular markers of intracerebral projection neurons in each of the HIP ExN subtypes compared with other neocortical ExN populations (Figure S4C), which likely reflects the restricted and largely ipsilateraltelencephalic projections ofthe human hippocampalsubfields to limbic areas (Cenquizca and Swanson, 2007). Nevertheless, there was one DG granule cell subtype that transcriptomically resembled one upper-layer ExN subtype in the EC (Figure 5A), which might recapitulate the similarities found between the HIP and neocortex in the mouse (Yao et al., 2021). We next identified several genes that underlie the molecular specificity of ExNs within theHIP,including CHRNA1, METTL7B,and P2RX2.Togaininsight into their potential roles in hippocampal development and maturation,wethenexaminedtheir temporalexpressionand found mixed patterns of up- and downregulation (Figure 5C). This suggests that the molecular coordination of hippocampal specification occurs at multiple time points using multiple processes. 

In contrast to the observed patterns for ExNs, InNs did not exhibit an obvious transition between the allo-, meso-, and neocortex, with just two HIP InN clusters (InN MEIS2 SHISAL2B and InN SST ADAMTS12) lacking a clear counterpart in the EC, MTG, and dlPFC (Figures 4C, 4D, and 5D). The former matched to a white matter InN subtype (Frazer et al., 2017; Tasic et al., 2018), and the cell population variations could actually reflect tissue dissection differences. The other cell type, InN SST ADAMTS12, was marked by expression of two EvC ciliary complex genes, EVC and EVC2 (Figure 5E), involved in hippocampal ciliary sonic hedgehog signaling (Breunig et al., 2008; Rhee et al., 2016; Park et al., 2019). Last, NNC types constituted the most transcriptomically conserved populations across the allo-, meso-, and neocortical taxonomy, with a high similarity in each subtype across all regions (Figures 4E and 4F). Notably, putative interlaminarastrocytes(Astro AQP4 GFAP, layer1)andprotoplasmic astrocytes (Astro AQP4 CHRDL1, layers2–6) (Oberheimet al., 2009; Hodge et al., 2019) were present in all four regions (Figure S4D), which points to the possibility that astrocyte lamination was not a result of the six-layered neocortex in mammals but may be an ancient feature. These findings indicate that ExNs exhibit the most prominent differences across the allo-, meso-, and neocortex, including the increased prevalence of intracerebral projection neurons in the neocortex compared with the allocortex. 

###### Primate age- and cell-type-specific METTL7B expression 

Among the genes specific to hippocampal ExNs in the transition from allo- to neocortex, we identified CHRNA1 and METTL7B as two genes showing temporal specificity in the adult hippocampus compared with other brain areas along development (Figure 5C). METTL7B has been described to be expressed predominantly in enzymatically and metabolically active cells in the 

liver (Uhle´ n et al., 2015) and has not been studied in the vertebrate brain, so we decided to further investigate its possible role in hippocampus biology. METTL7B encodes a membrane protein associated with the endoplasmic reticulum (ER) and lipid droplets (LD), and, by amino acid sequence homology, is predicted to belong to the protein methyltransferase superfamily (Turro´ et al., 2006; Thomas et al., 2013). 

We mapped the cell type expression of METTL7B across all analyzed species and found METTL7B to be only expressed in humans and macaques but not in pigs or mice (Figure 6A). These results were confirmed with bulk tissue RNA-seq, quantitative PCR, and western blot and also using a lacZ reporter in the mouse (Figures 6B–6F and S5A). In humans, we observed the highest expression in ExNs, especially in the DG, followed by CA2–CA4 and then Sub and moderate expression in astrocytes (Figure 6A). The same pattern of expression was found in macaques but with higher expression in astrocytes. Immunolabeling of human and macaque hippocampal tissue confirmed these findings (Figures 6G and S5B). Given that there was trace expression in the human MTG (Figure 5B), we surveyed 11 areas of the human neocortex and found high levels in the large pyramidal neurons of layer 5B (Figures S5C and S5D), such as Betz and Meynert cells in M1C and V1C, respectively. Similar staining patterns were observed in macaques, with very little expression of METTL7B in corticocortical pyramidal neurons of neocortical and entorhinal layer 5A and upper layers (L2–L4). Using immunoelectron microscopy, we confirmed and extended previous reports, showing that METTL7B is localized to the ER and LDs in macaque and human hippocampal neurons and astrocytes (Figures 6H and 6I). 

This preferential expression of METTL7B in humans and macaques prompted us to broaden our analysis and include in our study another primate, analyzing METTL7B in 16 homologous brain regions in humans, chimpanzees, and rhesus macaques (Sousa et al., 2017; Zhu et al., 2018). METTL7B expression in the chimpanzee brain was not distinct from that in humans, whereas it was upregulated more broadly throughout the cerebrum in the macaque brain (Figure S5E), which can possibly be attributed to the elevated expression in astrocytes (Figures 6A and S5B). Using published datasets (Cardoso-Moreira et al., 2019), we found that METTL7B expression was enriched in the human, chimpanzee, and macaque cerebrum but not in the cerebrum of the mouse, rat, rabbit, and opossum (Figure S5F), suggesting that the expression and its biological consequences are not conserved across mammals and likely are specific to primates. 

###### METTL7B interacts with proteins associated with the ER, LDs, and AD 

To gain more insights into the possible function of METTL7B in the primate hippocampus, we sought to identify METTL7B-interacting proteins by performing unbiased proteomics analysis with 



> (C) Rank of the hippocampus-specific genes based on their temporal specificity in the adult hippocampus using PsychENCODE data (Li et al., 2018). Top: coefficients of time group-region, with large positive values indicating upregulation along development (illustrated in the diagram). Bottom: differences in the time group-region coefficients between the HIP and the maxima of other regions. 

> (D) Integration of InNs from 4 regions. Gray dots denote cells from other regions. 

(E) Expression of the exclusive markers (rows) of the cluster ‘‘InN SST ADAMTS12’’ across all InN subtypes (columns) in the HIP and EC and all SST<sup>+</sup> InN subtypes (columns) in the MTG and dlPFC. See also Figure S4. 

Neuron 110, 452–469, February 2, 2022 461 

# **ll** <mark>|</mark> @ Ce OPEN ?ress ACCESS 



<!-- Start of picture text -->
Neuron<br>Article<br><!-- End of picture text -->



<!-- Start of picture text -->
A METTL7B<br>Human Macaque Pig Mouse<br>mo: ae astro cc} Astro<br>a  R.CAt Sub Astro | . H<br>Poa Re : NB H<br>a : : 5 cz zg<br>CA1 Sub: 5 : CA2-4&<br>: = : CATSiD ge<br>Log-transformed expression 0.0LL05 1.0 15<br>B c E<br>Be<br>7ge Bulk tissue gene expression @: e15{_20) ddPCRme - Human 2 20200ddPCR - Mousesee<br>EBs ES ey<br>ge Boos. 28 ‘| Be |<br>z° 5 oo 5 ores<br>aS 5 oh Nnaee PESESEL<br>et D F<br>Prenatal Western blot-Human Western blot - Mouse<br>MNcx cstnaias “SU VETTL7? [a METTL7B| oo<br>MHIP MAMY GAPDH = eee GAPDH a oo oo a oo<br>@siTR MMO CBC GS SSE FS LIF S<br>G H 1<br>METTL7B - Human METTL7B - Macaque bearsartiad Pes<br>by<br>: es aN eS oe ~ 2 & ont ae ge<br>? 7 bad aed ae 3 ies hee ee<br>5 re - « PHS A ys<br><!-- End of picture text -->

Figure 6. METTL7B defines subregion-specific ExNs and Astros in primates 

(A) METTL7B expression in the adult human HIP-EC, macaque DG, pig HIP, and mouse DG. 

(B) Expression of METTL7B, showing temporal specificity in the adult human hippocampus (Kang et al., 2011). 

(C and D) Droplet digital PCR and immunoblot validation in six regions of the adult human brain. One-way ANOVA with post hoc Dunnett’s adjustment (****p < 0.0001), n = 3 per group. 

> (E and F) Same as (C) and (D) using mouse tissues, including liver as a positive control. 

> (G) METTL7B immunostaining of the adult human hippocampus. Scale bars: 1 mm; insets, 100 mm; immunofluorescence, 10 mm. 

> (H) Top panel: numerous METTL7B immunopositive astrocytes (orange arrows) and neurons (blue arrows). Bottom panel: immunoelectron microscopy of Astros (orange; pointed with arrows). Scale bars, 100 mm (top) and 2 mm (bottom). MA, myelinated axon. 

> (I) Immunoelectron microscopy of CA3 hippocampal pyramidal neurons in rhesus macaque and human. Note METTL7B labeling (arrows) on the outer surface of ER cisterns (pink) and in contact with LDs (green). Scale bars, 1 mm. 

All data are mean ± SEM. ****p < 0.0001. See also Figure S5. 

462 Neuron 110, 452–469, February 2, 2022 

**ll** @ Ce OPEN >ress ACCESS <mark>-_</mark> 

### Article Neuron 



<!-- Start of picture text -->
A Number of METTL7B interacting proteins B METTL7B interacting protein KEGG pathways<br>Protein processing in endoplasmic reticulum ‘<br>Protasore im<br>Epstein-Barr vive lection<br>HE HaotegaloTa 7) Antigen processingearn |<br>soos and pesertaton [mt<br>Bild Leponeloss |<br>Biosynthesis of unsaturated tat acs<br>Prownexport |<br>FDR (-log10) ~<br>c KEGG pathway network analysis D  artNé APP a-LRP1 FE oaena @APP GLRPI<br>ProteinAheimer'sprocessing diseaseinER = @@ METTL7Bproteinspulldown 250~‘40- _ 250°140<br>100 - 100 -<br>78 75<br>| so-) 8<br>“0 40<br>Lap HSD17810 be 35.<br>eeAERP 25-‘ 25-<br>FaXogRDieS WAP: ® 15-<br>ATP5O\“vacre2”/*Gangaoami7DERL SFSF SFFF SSFF okPS EFof PFof<br>yen ge “s fe 88 £8<br>\ gE EE te #8 #8<br>OS RTNS x x x LY x yx<br>MeTTL76. > > = > = al<br>BiolD eluate HaloTag eluate<br>F G H<br>weTT78SAM methyltransferase assay Baseline __ASFA 48hFAs Cyhe GMETTLTE GRINS. GRINS _GAPP _oLRP<br>|cu +. fl e-aDFeOe lb aCY 80 =LD CY SO LD CY sO e|a\é32<br>arn | ta | acanexn[eee] 2]<br>one a<br>roel 7 I i ae]—— — ——_ «lg<br>ure] i} ] @-RTNA| —— S—— s\zz|_|+<br>fee ee aire! - - =<br>Fuorescence (RU)<br><!-- End of picture text -->

Figure 7. METTL7B-interacting proteins are enriched in the ER and LDs (A) Venn diagram of high-confidence METTL7B-interacting proteins revealed by HaloTag and BioID. (B) KEGG enrichment of METTL7B interacting proteins from the intersection of HaloTag and BioID. 

(C) Interaction network with proteins in KEGG protein processing in the ER pathway (gray) and AD pathway (orange). METTL7B interactors are shown as filled circles. 

(D and E) Immunoblot confirmation of top interacting candidates. The molecular weight of the RTN4-immunoreactive band is consistent with a known proteolytic fragment of RTN4A or RTN4B (Kim et al., 2003; Sekine et al., 2020). 

(F) SAM methyltransferase activity assay showing increased reactivity in the presence of METTL7B. The p values were calculated by unpaired two-tailed Student’s t test; n = 3. 

(G and H) Immunoanalysis of METTL7B translocation. An increased fatty acid (FA) load leads to a shift of METTL7B from the ER to lipid droplets (LDs), whereas high-confidence interactors remain unaffected. Blocking translation of new proteins with cycloheximide (Cyhx) suggests a complete shift of METTL7B. Scale bar, 10 mm. CY, cytosol; SO, sedimented organelle (containing the ER). All data are mean ± SEM. ****p < 0.0001, ***p < 0.001. See also Figures S6 and S7 and Table S4. 

two different affinity-based approaches: HaloTag, which has scarce non-specific binding (Hook, 2014), and BioID, which is able to capture weak or transient interactions (Roux et al., 2012; Figures S6A, S6B, S6G, and S6H). Using significance analysis of interactome (SAINT) (Choi et al., 2011), we identified 275 METTL7B interactors in HaloTag and 1,804 interactors in BioID (Figures S6D and S6J; Table S5; STAR Methods). Both methods showed significant enrichment in ER- and LD-associated proteins (Figures S6E and S6K), which was also confirmed by coimmunofluorescence (Figures S6C and S6I). KEGG pathway enrichment analysis revealed potential relevance to protein processing in the ER, oxidative phosphorylation, endocytosis, 

and neurodegenerative diseases, including AD (Figures S6F and S6L). 

Intersecting the lists of METTL7B-interacting proteins from both strategies, we found 110 high-confidence proteins, with the most enriched Gene Ontology term being protein processing in ER (Figures 7A and 7B). We observed that many of those highconfidence proteins overlapped with the KEGG AD pathway (Figures 7C and S6F), including amyloid precursor protein (APP), inhibition of g-secretase (RTN3 and RTN4/NOGO), and amyloid binding (NAE1, LRP1, and APBB1). We confirmed, using our snRNA-seq dataset, that many of these genes were co-expressed extensively with METTL7B in several hippocampal 

Neuron 110, 452–469, February 2, 2022 463 

**ll** OPEN ACCESS 

Article 



populations (Figure S7A), and subsequent immunoblotting confirmed that the candidate proteins RTN4, APP, and LRP1 were specific to METTL7B sample eluates. RTN3 was not detected in any of the samples, possibly because of low pull-down amounts (Figures 7D and 7E). Additionally, using multiple independent methods, including bulk tissue RNA-seq of multiple brain regions, snRNA-seq of the dlPFC (Mathys et al., 2019) and MTG (STAR Methods), and immunohistochemistry (Figures S7B– S7D), we found selective enrichment of METTL7B-expressing astrocytes in AD brains compared with control brains, suggesting that METTL7B expression may participate in the glial response to neuronal damage as AD progresses. 

To determine whether the annotated methyltransferase domain of METTL7B exhibits methyltransferase activity, we incubated purified recombinant proteins (RTN4, APP, LRP1, and RTN3) with recombinant METTL7B in a continuous enzyme-coupled S-adenosylmethionine (SAM) methyltransferase assay. All four assayed samples produced a significant increase in signal compared with candidate proteins incubated alone (Figure 7F), suggesting that METTL7B uses SAM as a methyl donor and that METTL7B has enzymatic activity. We further showed that this METTL7B-mediated methylation could be limited under conditions with high levels of lipids because METTL7B was translocated from the ER to LDs in these conditions, but these METTL7B interacting proteins remained in the ER (Figures 7G and 7H). Our cross-species transcriptomics analysis suggests a region- and cell-type-specific protein methylation mechanism that seems to be restricted to primates. 

###### DISCUSSION 

We report an extensive single-cell transcriptomics analysis of several anatomically defined cell populations in the adult human, macaque, and pig hippocampal-entorhinal system. Our findings reveal fundamental species differences in adult hippocampal neurogenesis and delineate the molecular diversity of the cytoarchitectural transition from the allo- to the neocortex. These results also outline genes that are selectively enriched in certain species and cell types that may have a role in the specific biology and/or pathology of the hippocampal-entorhinal system 

Unlike recent studies that mostly rely on one or two key markers (e.g., progenitors [nestin]; neuroblasts and immature granule cells [DCX]) (Boldrini et al., 2018; Moreno-Jime´ nez et al., 2019; Tobin et al., 2019), single-cell RNA-seq studies are more comprehensive because they leverage combinatorial gene expression profiles to identify cell populations more robustly (Hochgerner et al., 2018). This approach also allows cross-species analysis, amplifying rare signals within a single species that may be masked when analyzed separately. Our cross-species analysis allowed identification of the neurogenic lineage in the mouse, pig, and macaque, which was virtually absent in the human. We only detected one cell with the transcriptomics profile characteristic of nIPCs and one with putative neuroblast profile among 32,067 granule cells (0.003%) in our adult human DG samples, a proportion considerably lower than the expected 0.09%–3.8% neuroblasts according to previous DCX immunostaining or<sup>14</sup> C incorporation studies of the adult human HIP (see Table S2 for data and relevant studies). 

The same analytic strategy detected much higher proportions of neuroblasts in the other analyzed species (mouse, 6.6%; pig, 55.6%; macaque, 2.0%; Figure 2B; Table S3). These proportions were higher than those estimated previously based on progenitor proliferation and identification of neuroblasts markers such as DCX (Table S2), suggesting that more studies are needed to fine-tune detection of these neurogenic populations. However, this apparently lax detection protocol confirms that our parameters are unlikely to have missed any appreciable neuroblast populations among the large pool of surveyed human DG granule cells, even if they might exhibit an ambiguous profile. 

Alternative confounding of our cross-species integrative analysis from possible human-specific transcriptomics changes was ruled out when human UMAP layouts did not include any clustering of neurogenic cells adjacent to the mature granule cell cluster. Likewise, the possibility that human neuroblasts exist in our samples but that their transcriptomics profile differs from other species and blends with related cell populations is lessened by findings that all neurogenic lineages preceding mature granule cells were absent in human DG samples (Tables S2 and S3). 

We also extended our findings to existing snRNA-seq data of the adult human HIP. We reappraised the identity of a recently reported neural progenitor cluster (Ayhan et al., 2021) marked by LPAR1, a gene reported to mark mouse DG neural progenitors (Walker et al., 2016; Hochgerner et al., 2018). Our analyses indicated that this cluster actually represented doublets formed by oligodendrocytes and granule cells (Figure S3S). In addition, reanalysis of the pioneer HIP data (Habib et al., 2017) by Sorrells et al. (2021) showed that the cell cluster labeled as neural stem cells was actually characteristic of ependymal cells. 

Analysis of DCX transcripts in all the analyzed species showed expression in mature neurons, mostly InNs, and in glial cells, indicating that DCX expression is not exclusive to DG neuroblasts (Figures 3A and 3B). This pattern is in agreement with the reanalysis of the data from Habib et al. (2017) (Sorrells et al., 2021). All transcriptomics analyses performed so far suggest a lack of neurogenic cell populations in the adult human DG. 

At the protein level, DCX was, with a few exceptions (Figure S3L), present exclusively in DG cells resembling neuroblasts and immature granule cells in all analyzed non-human species. Also, cells with immature morphology could be detected in other areas, such as the EC of the macaque or the pyriform cortex of the mouse, as described previously (Go´ mez-Climent et al., 2008; Zhang et al., 2009). In humans, there is intense controversy regarding DCX immunostaining in the human DG, with some reports showing negative results (Dennis et al., 2016; Cipriani et al., 2018; Sorrells et al., 2018, 2021) and others describing DCX-IL cells (Knoth et al., 2010; Epp et al., 2013; Boldrini et al., 2018; Le Maıˆtre et al., 2018; Moreno-Jime´ nez et al., 2019, 2021; Tobin et al., 2019). We detected clear DCX-IL cells in the amygdala andoccasionally in the EC, but we could not find DCX-IL cells resembling neuroblasts in the DG in the same tissue sections. These inconsistencies in detecting DCX-IL cells in the adult human DG cannot be fully attributed to postmortem denaturation and degradation of DCX protein because DCX-IL cells were clearly detected in samples with prolonged PMIs (Figures S3D, S3E, and S3I–S3L). Moreno-Jime´ nez et al. (2019) reported an intensive protocol for antigen retrieval as a necessary step to label 

464 Neuron 110, 452–469, February 2, 2022 

**ll** OPEN ACCESS 

###### Article 

DCX cells in the human DG. However, they reported no positive cells in the EC, a relatively common finding in our study (Figure S3D) and another (Sorrells et al., 2021) using conventional antigen retrieval. Because our analysis did not reveal neuroblasts at the RNA or protein level (using diverse antigen retrieval methods), the question remains what those previously reported cells could be. Apart from underappreciated non-specific and off-target effects (Sorrells et al., 2021), those studies could label mature granule cells and InNs that might containlow levels of DCX protein that was detected specially after multi-step antigen retrieval. In support of this hypothesis is the fact that the faintly immunolabeled cells we detected mostly in the vicinity of the granule cell layer, exhibited the morphology of mature InNs, and some colabeled with antibodies against GAD1, a marker of InNs (Figures 3Eand S3M–S3Q).Thisfaintstaining isfarfromthestrongstaining and well-defined morphology of somata and dendrites revealed in the EC andin theamygdala(FiguresS3D and S3E) andis similar to the light DCX immunostaining reported previously (Seki et al., 2019). Thus, our conclusion is that DCX protein might be expressed at very low levels in InNs or in some mature granule cells that can be lightly immunolabeled under normal antigen retrieval but can show more intense and widespread staining under more elaborate tissue treatment and stringent conditions of antigen retrieval. In fact, Figure 2I from Moreno-Jime´ nez et al. (2019) shows that around 75% of DCX-IL cells were colocalized with NeuN (RBFOX3, 75%), a marker of mature granule cells, and 91% of DCX-IL cells were also positive for Prospero homeobox1 (PROX1), a transcription factor expressed by granule cells that is also expressed by InNs generated in the caudal ganglionic eminence (Ma et al., 2013; Laclef and Me´ tin, 2018), supporting the possibility that most DCX-IL cells might actually be mature granule cells or InNs. 

Regarding RNA analysis, although the PMI for humans was longer than for other analyzed species, human brains were kept at 4<sup>�</sup> C for most of the PMI period, whereas the pigs used as controls for PMI were kept at room temperature. This warm PMI will likely exacerbate the postmortem effects, but those conditions were not an obstacle to detect the neurogenic pathway in this species. It could be argued that the neurogenic pathway in the human DG is not detected because our snRNA-seq strategy might preferentially exclude neurogenic cells in humans. However, it seems extremely unlikely that it will affect all cell types in the neurogenic lineage, from progenitors to neuroblasts, and only in human. Overall, the most parsimonious interpretation of the combined results from our RNA transcript analysis and the DCX protein study is that, contrary to the other analyzed mammals, ongoing baseline neurogenesis does not occur or is extremely rare in the adult human DG. 

Similar species-related and cell-specific transcriptomics profiling that characterizes neurogenic potential also outlines the transition from allocortical to neocortical domains in the hippocampal-entorhinal system and shows that ExNs are the main drivers of the differences between subfields (Figure 4), which evidences a richer complement of ExNs than traditional descriptions based on cytoarchitecture. Our analysis provides a primer to further study these populations and characterize the possible implications for hippocampal-entorhinal physiology. These data refine our understanding of the evolution of the allo-, meso-, and 

neocortex. The transcriptomics signatures we developed strongly suggest homology between the mammalian allocortex and specifically deep layers of the EC and neocortex. 

Among the genes contributing to the layer transition, we identified METTL7B to be important in hippocampus physiology and function. We found that METTL7B, equipped with methyltransferase activity, interacts with important AD-related proteins (e.g., APP, LRP1, RTN3, and RTN4). Importantly, our results suggest that these functional interactions in a subset of ExNs and astrocytes seem to be phylogenetically specific to Old World monkeys and apes (parvorder Catarrhini), species that show more marked signs of pathology related to aging, such as AD, than other species (Perez et al., 2013; Finch and Austad, 2015; Edler et al., 2017; Paspalas et al., 2018). Overall, our analyses provide multiple vignettes of how this resource can be used to identify cell types and genes that might be functionally relevant for the biology of the hippocampus, allowing inter-species comparisons. 

###### STAR+METHODS 

Detailed methods are provided in the online version of this paper and include the following: 

- d KEY RESOURCES TABLE 

- d RESOURCE AVAILABILITY 

   - B Lead contact 

   - B Materials availability 

   - B Data and code availability 

- d EXPERIMENTAL MODEL AND SUBJECT DETAILS 

   - B Human, rhesus macaque and pig postmortem tissue 

- d METHOD DETAILS 

   - B Anatomical definition of sampled subregions of the hippocampal formation and entorhinal cortex 

   - B Brain cell nuclei isolation 

   - B Single nucleus microfluidic capture and cDNA synthesis 

   - B Single nucleus RNA-seq library preparation 

   - B Sequencing of libraries 

   - B Single nuclei expression quantification and quality control 

   - B Normalization, dimensionality reduction and clustering 

   - B Tree construction 

   - B Relative cell cluster contribution from subregions and donors 

   - B Global across-dataset comparison 

   - B Classification of cell subtypes in human 

   - B Classification of cell types in pig and rhesus macaque 

   - B Classification of cell types in fetal human hippocampus 

   - B Integrate dentate gyrus data across species and developmental stages 

   - B RNA velocity analysis for mouse, pig, rhesus macaque and human 

   - B Comparison of subtype markers across species and developmental stages 

   - B Expression profiling of DCX across species and regions 

   - B Enrichment of neurogenic marker sets in DCX-expressing cells 



Neuron 110, 452–469, February 2, 2022 465 

**ll** OPEN ACCESS 



- B Reanalysis of previous adult human hippocampus snRNA-seq data 

- B Cell subtype comparisons among HIP, EC, MTG and dlPFC 

- B Identifying genes specific to ExN of different regions 

- B Temporal specificity of the HIP ExN-specific genes in bulk tissue transcriptomic datasets 

DECLARATION OF INTERESTS 

The authors declare no competing interests. 

Received: December 19, 2019 Revised: October 17, 2021 Accepted: October 26, 2021 Published: November 18, 2021 

Article 

- B Exclusive markers of cluster InN SST ADAMTS12 

- B Generation of knockout mice and tissue processing 

###### REFERENCES 

   - B In situ hybridization 

   - B Immunolabeling and histology 

   - B IHC labeling for electron microscopy 

   - B Plasmids 

   - B Lentiviral purification and generation of stable cell lines 

   - B Affinity capture of proteins 

   - B Mass spectrometry and proteomic data analysis 

   - B Protein identification and data analysis 

   - B Identification of true pulldown proteins based on mass spectrometry spectral counting data 

   - B Subcellular localization of METTL7B 

   - B Validation of pulldown experiments 

   - B KEGG pathway enrichment analysis 

   - B Immunoblotting and silver stain 

   - B SAM assay 

   - B RNA isolation and digital droplet PCR 

   - B snRNA-seq profiling of human Alzheimer’s disease brain middle temporal gyrus 

- d QUANTIFICATION AND STATISTICAL ANALYSIS 

###### SUPPLEMENTAL INFORMATION 

Supplemental information can be found online at https://doi.org/10.1016/j. neuron.2021.10.036. 

###### ACKNOWLEDGMENTS 

We thank K. Meyer for help with gene expression analysis; A. Rosa Campos and K. Motamedchaboki (SBP Medical Discovery Institute, La Jolla, CA) for help with generating proteomics data; the University of Maryland Brain and Tissue Bank, M. Horn, M. Pletikos, and S. Wilson for assistance with tissue acquisition and processing; J. DeFelipe and the NIH NeuroBioBank for providing human tissue; and K. Gobeske and other lab colleagues for comments. We also thank A. Duque for using equipment from MacBrainResource (NIH/NIMH MH113257). This work was supported by NIH grants MH116488, MH124619, RF1AG074341, and DA023999. The project that gave rise to these results received the support of a fellowship from ‘‘la Caixa’’ Foundation (ID 100010434). The fellowship code is LCF/BQ/PI19/11690010. G. Santpere is supported by grant MS20/00064 from Instituto de Salud Carlos III (Spain) and cofunded by the European Social Fund and grant PID2019-104700GAI00 funded by Agencia Estatal de Investigacio´ n, Spain. 

###### AUTHOR CONTRIBUTIONS 

D.F. and N.S. conceived and designed the study. D.F. and A.T.N.T. performed the METTL7B experiments. M.S. generated control snRNA-seq data. S.M., C.X., Q.L., G.S., M.L., and A.S. analyzed control snRNA-seq data. D.F., A.T.N.T., and H.T. performed immunostaining of AD tissue. J.I.A. performed DCX immunostaining. J.C. analyzed proteomics data. Y.M.M. performed immunoelectron microscopy. J.S., L.Z., and S.M.S. generated and analyzed AD snRNA-seq data. D.A., Z.V., A.H., S.Z., I.G., L.R., A.M.M.S., Y.L., and R.F. contributed to additional data collection. D.F., A.T.N.T., S.M., J.I.A., M.S., and N.S. wrote the manuscript. All authors edited the manuscript. 

Abbott, L.C., and Nigussie, F. (2020). Adult neurogenesis in the mammalian dentate gyrus. Anat. Histol. Embryol. 49, 3–16. 

Abul-Husn, N.S., Bushlin, I., Moro´ n, J.A., Jenkins, S.L., Dolios, G., Wang, R., Iyengar, R., Ma’ayan, A., and Devi, L.A. (2009). Systems approach to explore components and interactions in the presynapse. Proteomics 9, 3303–3315. Aibar, S., Gonza´ lez-Blas, C.B., Moerman, T., Huynh-Thu, V.A., Imrichova, H., Hulselmans, G., Rambow, F., Marine, J.C., Geurts, P., Aerts, J., et al. (2017). SCENIC: single-cell regulatory network inference and clustering. Nat. Methods 14, 1083–1086. 

Andersen, P. (2007). The hippocampus book (Oxford University Press). Angata, K., Suzuki, M., and Fukuda, M. (2002). ST8Sia II and ST8Sia IV polysialyltransferases exhibit marked differences in utilizing various acceptors containing oligosialic acid and short polysialic acid. The basis for cooperative polysialylation by two enzymes. J. Biol. Chem. 277, 36808–36817. 

Arellano, J.I., Morozov, Y.M., Micali, N., and Rakic, P. (2021). Radial Glial Cells: New Views on Old Questions. Neurochem. Res. 46, 2512–2524. 

Ayhan, F., Kulkarni, A., Berto, S., Sivaprakasam, K., Douglas, C., Lega, B.C., and Konopka, G. (2021). Resolving cellular and molecular diversity along the hippocampal anterior-to-posterior axis in humans. Neuron 109, 2091– 2105.e6. 

Becht, E., McInnes, L., Healy, J., Dutertre, C.A., Kwok, I.W.H., Ng, L.G., Ginhoux, F., and Newell, E.W. (2018). Dimensionality reduction for visualizing single-cell data using UMAP. Nat. Biotechnol. 37, 38. 

Berg, D.A., Su, Y., Jimenez-Cyrus, D., Patel, A., Huang, N., Morizet, D., Lee, S., Shah, R., Ringeling, F.R., Jain, R., et al. (2019). A Common Embryonic Origin of Stem Cells Drives Developmental and Adult Neurogenesis. Cell 177, 654– 668.e15. 

Bergen, V., Lange, M., Peidli, S., Wolf, F.A., and Theis, F.J. (2020). Generalizing RNA velocity to transient cell states through dynamical modeling. Nat. Biotechnol. 38, 1408–1414. 

Boldrini, M., Fulmore, C.A., Tartt, A.N., Simeon, L.R., Pavlova, I., Poposka, V., Rosoklija, G.B., Stankov, A., Arango, V., Dwork, A.J., et al. (2018). Human Hippocampal Neurogenesis Persists throughout Aging. Cell Stem Cell 22, 589–599.e5. 

Bonaguidi, M.A., Wheeler, M.A., Shapiro, J.S., Stadel, R.P., Sun, G.J., Ming, G.L., and Song, H. (2011). In vivo clonal analysis reveals self-renewing and multipotent adult neural stem cell characteristics. Cell 145, 1142–1155. 

Braak, H., and Del Tredici, K. (2015). Neuroanatomy and pathology of sporadic Alzheimer’s disease. Adv. Anat. Embryol. Cell Biol. 215, 1–162. 

Breunig, J.J., Sarkisian, M.R., Arellano, J.I., Morozov, Y.M., Ayoub, A.E., Sojitra, S., Wang, B., Flavell, R.A., Rakic, P., and Town, T. (2008). Primary cilia regulate hippocampal neurogenesis by mediating sonic hedgehog signaling. Proc. Natl. Acad. Sci. USA 105, 13127–13132. 

Brill, L.M., Motamedchaboki, K., Wu, S., and Wolf, D.A. (2009). Comprehensive proteomic analysis of Schizosaccharomyces pombe by two-dimensional HPLC-tandem mass spectrometry. Methods 48, 311–319. Butler, A., Hoffman, P., Smibert, P., Papalexi, E., and Satija, R. (2018). Integrating single-cell transcriptomic data across different conditions, technologies, and species. Nat. Biotechnol. 36, 411–420. 

Buzsa´ ki, G., and Moser, E.I. (2013). Memory, navigation and theta rhythm in the hippocampal-entorhinal system. Nat. Neurosci. 16, 130–138. 

466 Neuron 110, 452–469, February 2, 2022 

**ll** OPEN ACCESS 

###### Article 

Cardoso-Moreira, M., Halbert, J., Valloton, D., Velten, B., Chen, C., Shao, Y., Liechti, A., Ascenc¸ a˜ o, K., Rummel, C., Ovchinnikova, S., et al. (2019). Gene expression across mammalian organ development. Nature 571, 505–509. 

Cembrowski, M.S., Bachman, J.L., Wang, L., Sugino, K., Shields, B.C., and Spruston, N. (2016a). Spatial Gene-Expression Gradients Underlie Prominent Heterogeneity of CA1 Pyramidal Neurons. Neuron 89, 351–368. Cembrowski, M.S., Wang, L., Sugino, K., Shields, B.C., and Spruston, N. (2016b). Hipposeq: a comprehensive RNA-seq database of gene expression in hippocampal principal neurons. eLife 5, e14997. 

Cembrowski, M.S., Phillips, M.G., DiLisio, S.F., Shields, B.C., Winnubst, J., Chandrashekar, J., Bas, E., and Spruston, N. (2018). Dissociable Structural and Functional Hippocampal Outputs via Distinct Subiculum Cell Classes. Cell 173, 1280–1292.e18. 

Cenquizca, L.A., and Swanson, L.W. (2007). Spatial organization of direct hippocampal field CA1 axonal projections to the rest of the cerebral cortex. Brain Res. Brain Res. Rev. 56, 1–26. 

Choi, H., Larsen, B., Lin, Z.Y., Breitkreutz, A., Mellacheruvu, D., Fermin, D., Qin, Z.S., Tyers, M., Gingras, A.C., and Nesvizhskii, A.I. (2011). SAINT: probabilistic scoring of affinity purification-mass spectrometry data. Nat. Methods 8, 70–73. 

Cipriani, S., Nardelli, J., Verney, C., Delezoide, A.L., Guimiot, F., Gressens, P., and Adle-Biassette, H. (2016). Dynamic Expression Patterns of Progenitor and Pyramidal Neuron Layer Markers in the Developing Human Hippocampus. Cereb. Cortex 26, 1255–1271. 

Cipriani, S., Ferrer, I., Aronica, E., Kovacs, G.G., Verney, C., Nardelli, J., Khung, S., Delezoide, A.L., Milenkovic, I., Rasika, S., et al. (2018). Hippocampal Radial Glial Subtypes and Their Neurogenic Potential in Human Fetuses and Healthy and Alzheimer’s Disease Adults. Cereb. Cortex 28, 2458–2478. 

Dennis, C.V., Suh, L.S., Rodriguez, M.L., Kril, J.J., and Sutherland, G.T. (2016). Human adult neurogenesis across the ages: An immunohistochemical study. Neuropathol. Appl. Neurobiol. 42, 621–638. 

Dobin, A., Davis, C.A., Schlesinger, F., Drenkow, J., Zaleski, C., Jha, S., Batut, P., Chaisson, M., and Gingeras, T.R. (2013). STAR: ultrafast universal RNA-seq aligner. Bioinformatics 29, 15–21. 

Dull, T., Zufferey, R., Kelly, M., Mandel, R.J., Nguyen, M., Trono, D., and Naldini, L. (1998). A third-generation lentivirus vector with a conditional packaging system. J. Virol. 72, 8463–8471. 

Edler, M.K., Sherwood, C.C., Meindl, R.S., Hopkins, W.D., Ely, J.J., Erwin, J.M., Mufson, E.J., Hof, P.R., and Raghanti, M.A. (2017). Aged chimpanzees exhibit pathologic hallmarks of Alzheimer’s disease. Neurobiol. Aging 59, 107–120. 

Epp, J.R., Beasley, C.L., and Galea, L.A. (2013). Increased hippocampal neurogenesis and p21 expression in depression: dependent on antidepressants, sex, age, and antipsychotic exposure. Neuropsychopharmacology 38, 2297–2306. 

Eriksson, P.S., Perfilieva, E., Bjo¨ rk-Eriksson, T., Alborn, A.M., Nordborg, C., Peterson, D.A., and Gage, F.H. (1998). Neurogenesis in the adult human hippocampus. Nat. Med. 4, 1313–1317. 

Finch, C.E., and Austad, S.N. (2015). Commentary: is Alzheimer’s disease uniquely human? Neurobiol. Aging 36, 553–555. 

Flor-Garcı´a, M., Terreros-Roncal, J., Moreno-Jime´ nez, E.P., A<sup>´</sup> vila, J., Ra´ bano, A., and Llorens-Martı´n, M. (2020). Unraveling human adult hippocampal neurogenesis. Nat. Protoc. 15, 668–693. 

Frazer, S., Prados, J., Niquille, M., Cadilhac, C., Markopoulos, F., Gomez, L., Tomasello, U., Telley, L., Holtmaat, A., Jabaudon, D., and Dayer, A. (2017). Transcriptomic and anatomic parcellation of 5-HT3AR expressing cortical interneuron subtypes revealed by single-cell RNA sequencing. Nat. Commun. 8, 14219. 

Freund, T.F. (2002). Changes in the views of neuronal connectivity and communication after Cajal: examples from the hippocampus. Prog. Brain Res. 136, 203–213. 

Gloor, P. (1997). The temporal lobe and limbic system (Oxford University Press). Go´ mez-Climent, M.A., Castillo-Go´ mez, E., Varea, E., Guirado, R., BlascoIba´ n˜ ez, J.M., Crespo, C., Martı´nez-Guijarro, F.J., and Na´ cher, J. (2008). A pop- 

ulation of prenatally generated cells in the rat paleocortex maintains an immature neuronal phenotype into adulthood. Cereb. Cortex 18, 2229–2240. 

Gould, E., Tanapat, P., McEwen, B.S., Flugge,€ G., and Fuchs, E. (1998). Proliferation of granule cell precursors in the dentate gyrus of adult monkeys is diminished by stress. Proc. Natl. Acad. Sci. USA 95, 3168–3171. 

Grubman, A., Chew, G., Ouyang, J.F., Sun, G., Choo, X.Y., McLean, C., Simmons, R.K., Buckberry, S., Vargas-Landin, D.B., Poppe, D., et al. (2019). A single-cell atlas of entorhinal cortex from individuals with Alzheimer’s disease reveals cell-type-specific gene expression regulation. Nat. Neurosci. 22, 2087–2097. 

Guidi, S., Bianchi, P., Alstrup, A.K., Henningsen, K., Smith, D.F., and Bartesaghi, R. (2011). Postnatal neurogenesis inthe hippocampal dentate gyrus and subventricular zone of the Go¨ ttingen minipig. Brain Res. Bull. 85, 169–179. 

Habib, N., Avraham-Davidi, I., Basu, A., Burks, T., Shekhar, K., Hofree, M., Choudhury, S.R., Aguet, F., Gelfand, E., Ardlie, K., et al. (2017). Massively parallel single-nucleus RNA-seq with DroNc-seq. Nat. Methods 14, 955–958. 

Hochgerner, H., Zeisel, A., Lo¨ nnerberg, P., and Linnarsson, S. (2018). Conserved properties of dentate gyrus neurogenesis across postnatal development revealed by single-cell RNA sequencing. Nat. Neurosci. 21, 290–299. Hodge, R.D., Bakken, T.E., Miller, J.A., Smith, K.A., Barkan, E.R., Graybuck, L.T., Close, J.L., Long, B., Johansen, N., Penn, O., et al. (2019). Conserved cell types with divergent features in human versus mouse cortex. Nature 573, 61–68. 

Hodges, B.D., and Wu, C.C. (2010). Proteomic insights into an expanded cellular role for cytoplasmic lipid droplets. J. Lipid Res. 51, 262–273. 

Hoogland, P.V., and Vermeulen-Vanderzee, E. (1989). Efferent connections of the dorsal cortex of the lizard Gekko gecko studied with Phaseolus vulgarisleucoagglutinin. J. Comp. Neurol. 285, 289–303. 

Hook, B. (2014). Cleaner Protein with HaloTag Purification Resins. https:// www.promega.com/resources/pubhub/tpub_153-cleaner-protein-withhalotag-purification-resins-article/. 

Huang, W., Sherman, B.T., and Lempicki, R.A. (2009). Systematic and integrative analysis of large gene lists using DAVID bioinformatics resources. Nat. Protoc. 4, 44–57. 

Ishizuka, N. (2001). Laminar organization of the pyramidal cell layer of the subiculum in the rat. J. Comp. Neurol. 435, 89–110. 

Jabe` s, A., Lavenex, P.B., Amaral, D.G., and Lavenex, P. (2010). Quantitative analysis of postnatal neurogenesis and neuron number in the macaque monkey dentate gyrus. Eur. J. Neurosci. 31, 273–285. 

Kang, H.J., Kawasawa, Y.I., Cheng, F., Zhu, Y., Xu, X., Li, M., Sousa, A.M., Pletikos, M., Meyer, K.A., Sedmak, G., et al. (2011). Spatio-temporal transcriptome of the human brain. Nature 478, 483–489. 

Kempermann, G., Gage, F.H., Aigner, L., Song, H., Curtis, M.A., Thuret, S., Kuhn, H.G., Jessberger, S., Frankland, P.W., Cameron, H.A., et al. (2018). Human Adult Neurogenesis: Evidence and Remaining Questions. Cell Stem Cell 23, 25–30. 

Kim, J.E., Li, S., GrandPre´ , T., Qiu, D., and Strittmatter, S.M. (2003). Axon regeneration in young adult mice lacking Nogo-A/B. Neuron 38, 187–199. 

Kim, D.I., Kc, B., Zhu, W., Motamedchaboki, K., Doye, V., and Roux, K.J. (2014). Probing nuclear pore complex architecture with proximity-dependent biotinylation. Proc. Natl. Acad. Sci. USA 111, E2453–E2461. 

Klausberger, T., and Somogyi, P. (2008). Neuronal diversity and temporal dynamics: the unity of hippocampal circuit operations. Science 321, 53–57. 

Knoth, R., Singec, I., Ditter, M., Pantazis, G., Capetian, P., Meyer, R.P., Horvat, V., Volk, B., and Kempermann, G. (2010). Murine features of neurogenesis in the human hippocampus across the lifespan from 0 to 100 years. PLoS ONE 5, e8809. 

Kohler, S.J., Williams, N.I., Stanton, G.B., Cameron, J.L., and Greenough, W.T. (2011). Maturation time of new granule cells in the dentate gyrus of adult macaque monkeys exceeds six months. Proc. Natl. Acad. Sci. USA 108, 10326–10331. 



Neuron 110, 452–469, February 2, 2022 467 

OPEN ACCESS 

###### **ll** 

###### Article 

Kornack, D.R., and Rakic, P. (1999). Continuation of neurogenesis in the hippocampus of the adult macaque monkey. Proc. Natl. Acad. Sci. USA 96, 5768–5773. 

Korsunsky, I., Millard, N., Fan, J., Slowikowski, K., Zhang, F., Wei, K., Baglaenko, Y., Brenner, M., Loh, P.R., and Raychaudhuri, S. (2019). Fast, sensitive and accurate integration of single-cell data with Harmony. Nat. Methods 16, 1289–1296. 

Kostylev, M.A., Kaufman, A.C., Nygaard, H.B., Patel, P., Haas, L.T., Gunther, E.C., Vortmeyer, A., and Strittmatter, S.M. (2015). Prion-Protein-interacting Amyloid-b Oligomers of High Molecular Weight Are Tightly Correlated with Memory Impairment in Multiple Alzheimer Mouse Models. J. Biol. Chem. 290, 17415–17438. 

Kostylev, M.A., Tuttle, M.D., Lee, S., Klein, L.E., Takahashi, H., Cox, T.O., Gunther, E.C., Zilm, K.W., and Strittmatter, S.M. (2018). Liquid and Hydrogel Phases of PrP<sup>C</sup> Linked to Conformation Shifts and Triggered by Alzheimer’s Amyloid-b Oligomers. Mol. Cell 72, 426–443.e12. 

Kriegstein, A.R., and Connors, B.W. (1986). Cellular physiology of the turtle visual cortex: synaptic properties and intrinsic circuitry. J. Neurosci. 6, 178–191. Kuhn, H.G., Toda, T., and Gage, F.H. (2018). Adult Hippocampal Neurogenesis: A Coming-of-Age Story. J. Neurosci. 38, 10401–10410. La Manno, G., Soldatov, R., Zeisel, A., Braun, E., Hochgerner, H., Petukhov, V., Lidschreiber, K., Kastriti, M.E., Lo¨ nnerberg, P., Furlan, A., et al. (2018). RNA velocity of single cells. Nature 560, 494–498. Laclef, C., and Me´ tin, C. (2018). Conserved rules in embryonic development of cortical interneurons. Semin. Cell Dev. Biol. 76, 86–100. Lanjakornsiripan, D., Pior, B.J., Kawaguchi, D., Furutachi, S., Tahara, T., Katsuyama, Y., Suzuki, Y., Fukazawa, Y., and Gotoh, Y. (2018). Layer-specific morphological and molecular differences in neocortical astrocytes and their dependence on neuronal layers. Nat. Commun. 9, 1623. Le Maıˆtre, T.W., Dhanabalan, G., Bogdanovic, N., Alkass, K., and Druid, H. (2018). Effects of Alcohol Abuse on Proliferating Cells, Stem/Progenitor Cells, and Immature Neurons in the Adult Human Hippocampus. Neuropsychopharmacology 43, 690–699. 

Lee, H., and Thuret, S. (2018). Adult Human Hippocampal Neurogenesis: Controversy and Evidence. Trends Mol. Med. 24, 521–522. 

Leng, K., Li, E., Eser, R., Piergies, A., Sit, R., Tan, M., Neff, N., Li, S.H., Rodriguez, R.D., Suemoto, C.K., et al. (2021). Molecular characterization of selectively vulnerable neurons in Alzheimer’s disease. Nat. Neurosci. 24, 276–287. 

Li, M., Santpere, G., Imamura Kawasawa, Y., Evgrafov, O.V., Gulden, F.O., Pochareddy, S., Sunkin, S.M., Li, Z., Shin, Y., Zhu, Y., et al.; BrainSpan Consortium; PsychENCODE Consortium; PsychENCODE Developmental Subgroup (2018). Integrative functional genomic analysis of human brain development and neuropsychiatric risks. Science 362, eaat7615. 

Lois, C., Hong, E.J., Pease, S., Brown, E.J., and Baltimore, D. (2002). Germline transmission and tissue-specific expression of transgenes delivered by lentiviral vectors. Science 295, 868–872. 

Luzzati, F. (2015). A hypothesis for the evolution of the upper layers of the neocortex through co-option of the olfactory cortex developmental program. Front. Neurosci. 9, 162. 

Ma, T., Wang, C., Wang, L., Zhou, X., Tian, M., Zhang, Q., Zhang, Y., Li, J., Liu, Z., Cai, Y., et al. (2013). Subcortical origins of human and monkey neocortical interneurons. Nat. Neurosci. 16, 1588–1597. 

Mathys, H., Davila-Velderrain, J., Peng, Z., Gao, F., Mohammadi, S., Young, J.Z., Menon, M., He, L., Abdurrob, F., Jiang, X., et al. (2019). Single-cell transcriptomic analysis of Alzheimer’s disease. Nature 570, 332–337. 

Matsuda, T., and Cepko, C.L. (2004). Electroporation and RNA interference in the rodent retina in vivo and in vitro. Proc. Natl. Acad. Sci. USA 101, 16–22. Mercer, A., and Thomson, A.M. (2017). Cornu Ammonis Regions-Antecedents of Cortical Layers? Front. Neuroanat. 11, 83. 

Mikkonen, M., Soininen, H., Kalvi€ anen, R., Tapiola, T., Ylinen, A., Vapalahti, M.,€ Paljarvi, L., and Pitk€ anen, A. (1998). Remodeling of neuronal circuitries in hu-€ man temporal lobe epilepsy: increased expression of highly polysialylated 

neural cell adhesion molecule in the hippocampus and the entorhinal cortex. Ann. Neurol. 44, 923–934. 

Moreno-Jime´ nez, E.P., Flor-Garcı´a, M., Terreros-Roncal, J., Ra´ bano, A., Cafini, F., Pallas-Bazarra, N., A<sup>´</sup> vila, J., and Llorens-Martı´n, M. (2019). Adult hippocampal neurogenesis is abundant in neurologically healthy subjects and drops sharply in patients with Alzheimer’s disease. Nat. Med. 25, 554–560. Moreno-Jime´ nez, E.P., Terreros-Roncal, J., Flor-Garcı´a, M., Ra´ bano, A., and Llorens-Martı´n, M. (2021). Evidences for Adult Hippocampal Neurogenesis in Humans. J. Neurosci. 41, 2541–2553. 

Nesvizhskii, A.I., Keller, A., Kolker, E., and Aebersold, R. (2003). A statistical model for identifying proteins by tandem mass spectrometry. Anal. Chem. 75, 4646–4658. 

Ngwenya, L.B., Peters, A., and Rosene, D.L. (2006). Maturational sequence of newly generated neurons in the dentate gyrus of the young adult rhesus monkey. J. Comp. Neurol. 498, 204–216. 

Nielsen, J.V., Blom, J.B., Noraberg, J., and Jensen, N.A. (2010). Zbtb20induced CA1 pyramidal neuron development and area enlargement in the cerebral midline cortex of mice. Cereb. Cortex 20, 1904–1914. 

Oberheim, N.A., Takano, T., Han, X., He, W., Lin, J.H., Wang, F., Xu, Q., Wyatt, J.D., Pilcher, W., Ojemann, J.G., et al. (2009). Uniquely hominid features of adult human astrocytes. J. Neurosci. 29, 3276–3287. 

Ohara, S., Onodera, M., Simonsen, O.W., Yoshino, R., Hioki, H., Iijima, T., Tsutsui, K.I., and Witter, M.P. (2018). Intrinsic Projections of Layer Vb Neurons to Layers Va, III, and II in the Lateral and Medial Entorhinal Cortex of the Rat. Cell Rep. 24, 107–116. 

Paredes, M.F., Sorrells, S.F., Cebrian-Silla, A., Sandoval, K., Qi, D., Kelley, K.W., James, D., Mayer, S., Chang, J., Auguste, K.I., et al. (2018). Does Adult Neurogenesis Persist in the Human Hippocampus? Cell Stem Cell 23, 780–781. 

Park, S.K., Venable, J.D., Xu, T., and Yates, J.R., 3rd (2008). A quantitative analysis software tool for mass spectrometry-based proteomics. Nat. Methods 5, 319–322. 

Park, S.M., Jang, H.J., and Lee, J.H. (2019). Roles of Primary Cilia in the Developing Brain. Front. Cell. Neurosci. 13, 218. 

Paspalas, C.D., Carlyle, B.C., Leslie, S., Preuss, T.M., Crimins, J.L., Huttner, A.J., van Dyck, C.H., Rosene, D.L., Nairn, A.C., and Arnsten, A.F.T. (2018). The aged rhesus macaque manifests Braak stage III/IV Alzheimer’s-like pathology. Alzheimers Dement. 14, 680–691. 

Patzke, N., Spocter, M.A., Karlsson, K.A.E., Bertelsen, M.F., Haagensen, M., Chawana, R., Streicher, S., Kaswera, C., Gilissen, E., Alagaili, A.N., et al. (2015). In contrast to many other mammals, cetaceans have relatively small hippocampi that appear to lack adult neurogenesis. Brain Struct. Funct. 220, 361–383. 

Perez, S.E., Raghanti, M.A., Hof, P.R., Kramer, L., Ikonomovic, M.D., Lacor, P.N., Erwin, J.M., Sherwood, C.C., and Mufson, E.J. (2013). Alzheimer’s disease pathology in the neocortex and hippocampus of the western lowland gorilla (Gorilla gorilla gorilla). J. Comp. Neurol. 521, 4318–4338. 

Ramsden, H.L., Surmeli, G., McDonagh, S.G., and Nolan, M.F. (2015). Laminar€ and dorsoventral molecular organization of the medial entorhinal cortex revealed by large-scale anatomical analysis of gene expression. PLoS Comput. Biol. 11, e1004032. 

Reiner, A. (1991). A comparison of neurotransmitter-specific and neuropeptide-specific neuronal cell types present in the dorsal cortex in turtles with those present in the isocortex in mammals: implications for the evolution of isocortex. Brain Behav. Evol. 38, 53–91. 

Rhee, S., Kirschen, G.W., Gu, Y., and Ge, S. (2016). Depletion of primary cilia from mature dentate granule cells impairs hippocampus-dependent contextual memory. Sci. Rep. 6, 34370. 

Robinson, P.N., Wollstein, A., Bo¨ hme, U., and Beattie, B. (2004). Ontologizing gene-expression microarray data: characterizing clusters with Gene Ontology. Bioinformatics 20, 979–981. 

468 Neuron 110, 452–469, February 2, 2022 

**ll** OPEN ACCESS 

###### Article 

Roux, K.J., Kim, D.I., Raida, M., and Burke, B. (2012). A promiscuous biotin ligase fusion protein identifies proximal and interacting proteins in mammalian cells. J. Cell Biol. 196, 801–810. 

Roux, K.J., Kim, D.I., and Burke, B. (2013). BioID: a screen for protein-protein interactions. Curr. Protoc. Protein Sci. 74, 19.23.1–19.23.15. 

Schmidt-Kastner, R., and Freund, T.F. (1991). Selective vulnerability of the hippocampus in brain ischemia. Neuroscience 40, 599–636. 

Seki, T. (2002). Expression patterns of immature neuronal markers PSANCAM, CRMP-4 and NeuroD in the hippocampus of young adult and aged rodents. J. Neurosci. Res. 70, 327–334. 

Seki, T., Hori, T., Miyata, H., Maehara, M., and Namba, T. (2019). Analysis of proliferating neuronal progenitors and immature neurons in the human hippocampus surgically removed from control and epileptic patients. Sci. Rep. 9, 18194. 

Sekine, Y., Lindborg, J.A., and Strittmatter, S.M. (2020). A proteolytic C-terminal fragment of Nogo-A (reticulon-4A) is released in exosomes and potently inhibits axon regeneration. J. Biol. Chem. 295, 2175–2183. 

Shepherd, G.M., and Rowe, T.B. (2017). Neocortical Lamination: Insights from Neuron Types and Evolutionary Precursors. Front. Neuroanat. 11, 100. Slomianka, L., Amrein, I., Knuesel, I., Sørensen, J.C., and Wolfer, D.P. (2011). Hippocampal pyramidal cells: the reemergence of cortical lamination. Brain Struct. Funct. 216, 301–317. 

Smyth, G.K., Michaud, J., and Scott, H.S. (2005). Use of within-array replicate spots for assessing differential expression in microarray experiments. Bioinformatics 21, 2067–2075. 

Sorrells, S.F., Paredes, M.F., Cebrian-Silla, A., Sandoval, K., Qi, D., Kelley, K.W., James, D., Mayer, S., Chang, J., Auguste, K.I., et al. (2018). Human hippocampal neurogenesis drops sharply in children to undetectable levels in adults. Nature 555, 377–381. 

Sorrells, S.F., Paredes, M.F., Velmeshev, D., Herranz-Pe´ rez, V., Sandoval, K., Mayer, S., Chang, E.F., Insausti, R., Kriegstein, A.R., Rubenstein, J.L., et al. (2019). Immature excitatory neurons develop during adolescence in the human amygdala. Nat. Commun. 10, 2748. 

Sorrells, S.F., Paredes, M.F., Zhang, Z., Kang, G., Pastor-Alonso, O., Biagiotti, S., Page, C.E., Sandoval, K., Knox, A., Connolly, A., et al. (2021). Positive Controls in Adults and Children Support That Very Few, If Any, New Neurons Are Born in the Adult Human Hippocampus. J. Neurosci. 41, 2554–2565. 

Sousa, A.M.M., Zhu, Y., Raghanti, M.A., Kitchen, R.R., Onorati, M., Tebbenkamp, A.T.N., Stutz, B., Meyer, K.A., Li, M., Kawasawa, Y.I., et al. (2017). Molecular and cellular reorganization of neural circuits in the human lineage. Science 358, 1027–1032. 

Spalding, K.L., Bergmann, O., Alkass, K., Bernard, S., Salehpour, M., Huttner, H.B., Bostro¨ m, E., Westerlund, I., Vial, C., Buchholz, B.A., et al. (2013). Dynamics of hippocampal neurogenesis in adult humans. Cell 153, 1219–1227. 

Stark, C., Breitkreutz, B.J., Reguly, T., Boucher, L., Breitkreutz, A., and Tyers, M. (2006). BioGRID: a general repository for interaction datasets. Nucleic Acids Res. 34, D535–D539. 

Stuart, T., Butler, A., Hoffman, P., Hafemeister, C., Papalexi, E., Mauck, W.M., 3rd, Hao, Y., Stoeckius, M., Smibert, P., and Satija, R. (2019). Comprehensive Integration of Single-Cell Data. Cell 177, 1888–1902.e21. 

Suzuki, W.A., and Amaral, D.G. (2004). Functional neuroanatomy of the medial temporal lobe memory system. Cortex 40, 220–222. 

Tabb, D.L., McDonald, W.H., and Yates, J.R., 3rd (2002). DTASelect and Contrast: tools for assembling and comparing protein identifications from shotgun proteomics. J. Proteome Res. 1, 21–26. 

Tang, Q., Ebbesen, C.L., Sanguinetti-Scheck, J.I., Preston-Ferrer, P., Gundlfinger, A., Winterer, J., Beed, P., Ray, S., Naumann, R., Schmitz, D., et al. (2015). Anatomical Organization and Spatiotemporal Firing Patterns of Layer 3 Neurons in the Rat Medial Entorhinal Cortex. J. Neurosci. 35, 12346–12354. 

Tasic, B., Yao, Z., Graybuck, L.T., Smith, K.A., Nguyen, T.N., Bertagnolli, D., Goldy, J., Garren, E., Economo, M.N., Viswanathan, S., et al. (2018). Shared 

and distinct transcriptomic cell types across neocortical areas. Nature 563, 72–78. 

Teo, G., Liu, G., Zhang, J., Nesvizhskii, A.I., Gingras, A.C., and Choi, H. (2014). SAINTexpress: improvements and additional features in Significance Analysis of INTeractome software. J. Proteomics 100, 37–43. 

Thomas, A., Klein, M.S., Stevens, A.P., Reinders, Y., Hellerbrand, C., Dettmer, K., Gronwald, W., Oefner, P.J., and Reinders, J. (2013). Changes in the hepatic mitochondrial and membrane proteome in mice fed a non-alcoholic steatohepatitis inducing diet. J. Proteomics 80, 107–122. 

Tobin, M.K., Musaraca, K., Disouky, A., Shetti, A., Bheri, A., Honer, W.G., Kim, N., Dawe, R.J., Bennett, D.A., Arfanakis, K., and Lazarov, O. (2019). Human Hippocampal Neurogenesis Persists in Aged Adults and Alzheimer’s Disease Patients. Cell Stem Cell 24, 974–982.e3. 

Turro´ , S., Ingelmo-Torres, M., Estanyol, J.M., Tebar, F., Ferna´ ndez, M.A., Albor, C.V., Gaus, K., Grewal, T., Enrich, C., and Pol, A. (2006). Identification and characterization of associated with lipid droplet protein 1: A novel membrane-associated protein that resides on hepatic lipid droplets. Traffic 7, 1254–1269. 

Uhle´ n, M., Fagerberg, L., Hallstro¨ m, B.M., Lindskog, C., Oksvold, P., Mardinoglu, A., Sivertsson, A<sup>˚</sup> ., Kampf, C., Sjo¨ stedt, E., Asplund, A., et al. (2015). Proteomics. Tissue-based map of the human proteome. Science 347, 1260419. 

Vanlandewijck, M., He, L., Mae,€ M.A., Andrae, J., Ando, K., Del Gaudio, F., Nahar, K., Lebouvier, T., Lavin˜ a, B., Gouveia, L., et al. (2018). A molecular atlas of cell types and zonation in the brain vasculature. Nature 554, 475–480. 

Velmeshev, D., Schirmer, L., Jung, D., Haeussler, M., Perez, Y., Mayer, S., Bhaduri, A., Goyal, N., Rowitch, D.H., and Kriegstein, A.R. (2019). Single-cell genomics identifies cell type-specific molecular changes in autism. Science 364, 685–689. 

Walker, T.L., Overall, R.W., Vogler, S., Sykes, A.M., Ruhwald, S., Lasse, D., Ichwan, M., Fabel, K., and Kempermann, G. (2016). Lysophosphatidic Acid Receptor Is a Functional Marker of Adult Hippocampal Precursor Cells. Stem Cell Reports 6, 552–565. 

Witter, M.P., Doan, T.P., Jacobsen, B., Nilssen, E.S., and Ohara, S. (2017). Architecture of the Entorhinal Cortex A Review of Entorhinal Anatomy in Rodents with Some Comparative Notes. Front. Syst. Neurosci. 11, 46. 

Wolock, S.L., Lopez, R., and Klein, A.M. (2019). Scrublet: Computational Identification of Cell Doublets in Single-Cell Transcriptomic Data. Cell Syst. 8, 281–291.e9. 

Xu, T., Venable, J.D., Park, S.K., Cociorva, D., Lu, B., Liao, L., Wohlschlegel, J., Hewel, J., and Yates, J.R. (2006). ProLuCID, a fast and sensitive tandem mass spectra-based protein identification program. Mol. Cell. Proteomics 5, S174. Yao, Z., van Velthoven, C.T.J., Nguyen, T.N., Goldy, J., Sedeno-Cortes, A.E., Baftizadeh, F., Bertagnolli, D., Casper, T., Chiang, M., Crichton, K., et al. (2021). A taxonomy of transcriptomic cell types across the isocortex and hippocampal formation. Cell 184, 3222–3241.e26. 

Yuan, T.F., Li, J., Ding, F., and Arias-Carrion, O. (2014). Evidence of adult neurogenesis in non-human primates and human. Cell Tissue Res. 358, 17–23. Zeisel, A., Mun˜ oz-Manchado, A.B., Codeluppi, S., Lo¨ nnerberg, P., La Manno, G., Jure´ us, A., Marques, S., Munguba, H., He, L., Betsholtz, C., et al. (2015). Brain structure. Cell types in the mouse cortex and hippocampus revealed by single-cell RNA-seq. Science 347, 1138–1142. 

Zhang, X.M., Cai, Y., Chu, Y., Chen, E.Y., Feng, J.C., Luo, X.G., Xiong, K., Struble, R.G., Clough, R.W., Patrylo, P.R., et al. (2009). Doublecortin-expressing cells persist in the associative cerebral cortex and amygdala in aged nonhuman primates. Front. Neuroanat. 3, 17. 

Zhong, S., Ding, W., Sun, L., Lu, Y., Dong, H., Fan, X., Liu, Z., Chen, R., Zhang, S., Ma, Q., et al. (2020). Decoding the development of the human hippocampus. Nature 577, 531–536. 

Zhu, Y., Sousa, A.M.M., Gao, T., Skarica, M., Li, M., Santpere, G., EstellerCucala, P., Juan, D., Ferra´ ndez-Peral, L., Gulden, F.O., et al. (2018). Spatiotemporal transcriptomic divergence across human and macaque brain development. Science 362, eaat8077. 



Neuron 110, 452–469, February 2, 2022 469 

OPEN ACCESS 

###### **ll** 

###### Article 

###### STAR+METHODS 

###### KEY RESOURCES TABLE 

|REAGENT or RESOURCE|SOURCE|IDENTIFIER|
|---|---|---|
|Antibodies|||
|a-Streptavidin-Cy3 (1:1000)|BioLegend|Cat#405215|
|a-Streptavidin-HRP, high sensitivity<br>(1:40,000)|Pierce|Cat#21130|
|Chicken a-ADFP (1:1000)|Abcam|Cat#ab37516; RRID:AB_722641|
|Chicken a-BirA(1:1000)|Abcam|Cat#ab14002;RRID:AB_300830|
|Donkey a-Goat|Jackson ImmunoResearch|Cat#705-225-147; RRID:AB_2307341|
|Donkeya-GuineapigIgG(H+L),biotin|Jackson ImmunoResearch|Cat#706-065-148;RRID:AB_2340451|
|Donkey a-Mouse, Alexa Fluor 555|Invitrogen|Cat#A-31570; RRID:AB_2536180|
|Donkeya-Rabbit IgG(H+L),biotin|Jackson ImmunoResearch|Cat#711-065-152;RRID:AB_2340593|
|Donkey a-Rabbit IgG, Alexa Fluor 488|Invitrogen|Cat#A-21206; RRID:AB_2535792|
|Donkeystreptavidin conjugated|Jackson ImmunoResearch|Cat#016-160-084;RRID:AB_2337244|
|Goat a-Chicken IgY H&L (HRP)|Abcam|Cat#ab97150 RRID:AB_10679811|
|Goat a-Chicken IgY, Alexa Fluor 647|Invitrogen|Cat#A-21449; RRID:AB_2535866|
|Goat a-GAD1 (1:200)|R&D|Cat#AF2086; RRID:AB_2107724|
|Goat a-Rabbit IgG H&L(HRP)|Abcam|Cat#ab97080;RRID:AB_10679808|
|Guinea pig a-DCX (1:4000)|EMD Millipore|Cat#AB2253; RRID:AB_1586992|
|Mouse a-DCX(1:500)|Santa Cruz|Cat#sc-271390;RRID:AB_10610966|
|Mouse a-PSA-NCAM (1:500)|DBSH|Cat#5A5 s; RRID:AB_528392|
|Mouse a-CALNEXIN(1:50)|Santa Cruz|Cat#sc-23954;RRID:AB_626783|
|Mouse a-GAPDH (1:2500)|Invitrogen|Cat#MA5-15738-HRP; RRID:AB_2537659|
|Mouse a-HaloTag (1:1000)|Promega|Cat#G9211; RRID:AB_2688011|
|Rabbit a-APP (Y188) (1:200 IF,<br>1:10,000 WB)|Abcam|Cat#ab32136; RRID:AB_2289606|
|Rabbit a-b-galactosidase(1:500)|Invitrogen|Cat#A-11132;RRID:AB_22153|
|Rabbit a-CALNEXIN (1:1000)|Cell Signaling|Cat#2679; RRID:AB_2228381|
|Rabbit a-Lactate Dehydrogenase(1:5000)|Abcam|Cat#ab52488;RRID:AB_2134961|
|Rabbit a-LRP1 (1:200 IF, 1:1000 WB)|Abcam|Cat#ab92544; RRID:AB_2234877|
|Rabbit a-METTL7B(1:500 IHC,1:1000 WB)|Atlas Antibodies|Cat#HPA038644;RRID:AB_2676130|
|Rabbit a-RTN3 (1:50 IF, 1:1000 WB)|Protein Tech|Cat# 12055-2-AP; RRID:AB_2301357|
|Rabbit a-RTN4 (NOGO A+B) (1:200 IF,<br>1:2000 WB)|Abcam|Cat#ab47085; RRID:AB_881718|
|Vectastain ABC-AP kit|Vector Labs|Cat#AK-5000;RRID:AB_2336792|
|Vector Blue AP kit|Vector Labs|Cat#SL-5300|
|Vectastain Elite ABC-HRP kit|Vector Labs|Cat#PK-6100;RRID:AB_2336819|
|CFWS Gelatin|Aurion|Cat#900.033|
|ImmPRES Excel Amplified HRP Polymer<br>Staining Kit|Vector Labs|Cat#MP-7601-15|
|R-Gent SE-LM|Aurion|Cat#500.011|
|Goat-anti-Rabbit IgG (H&L) (gold particles<br>conjugated)|Aurion|Cat#806.011;RRID:AB_2732799|
|Durcupan ACM|Sigma|Cat#44610|
|Anti-Digoxigenin-AP,Fab fragments|Roche|Cat#11093274910;RRID:AB_514497|
|Chemicals, peptides, and recombinant proteins|||
|APP (peptide)|rPeptide|Cat#A-1203-1|
|LRP1|Abnova|Cat#H00004035-G01|



(Continued on next page) 

e1 Neuron 110, 452–469.e1–e14, February 2, 2022 

**ll** OPEN ACCESS 

###### Article 



|Continued|||
|---|---|---|
|REAGENT or RESOURCE|SOURCE|IDENTIFIER|
|METTL7B (24-244 aa)|GenScript|This paper|
|RTN3|Antibodies-Online|Cat#ABIN3111137|
|RTN4|Sino Biological|Cat#13030-H09E|
|Digoxigenin-UTP|Roche|Cat#11209256910|
|BsrGI|New England BioLabs|Cat#R0575L|
|PacI|New England BioLabs|Cat#R0547L|
|Klenow|New England BioLabs|Cat#M0210M|
|Trypsin Gold, Mass Spectrometry Grade|Promega|Cat#V5280|
|PolyJet|SignaGen|Cat#SL100688|
|Protamine sulfate|MP Biomedicals|Cat#02194729|
|NBT/BCIP Stock Solution|Roche|Cat# 11681451001|
|Protector RNase Inhibitor|Roche|Cat#03335402001|
|cOmplete, EDTA-free Protease Inhibitor|Roche|Cat#11836170001|
|Cocktail|||
|Optiprep|Axis-Shield|Cat#1114542|
|Bovine Serum Albumin (BSA), Fraction<br>V—Molecular Biology Grade|Gemini Bio-Products|Cat#700-106P|
|Critical commercial assays|||
|Chromium Single Cell 3ʹGEM, Library & Gel<br>Bead Kit v3|10x Genomics|Cat#PN-1000075|
|TMRDirect(1:1000)|Promega|Cat#G2991|
|HaloTag|Promega|Cat#G6500|
|C18 TopTip|PolyLC|Cat#TT10C18.96|
|Chromium Single Cell B Chip Kit|10x Genomics|Cat#PN-1000074|
|Chromium i7 Multiplex Kit (10x Genomics<br>#PN-120262)|10x Genomics|Cat#PN-120262|
|Deposited data|||
|Human adult hippocampus snRNA-seq|This paper|GSE186538|
|GRCh38 (Ensembl release 98)|Ensembl, GENCODE|https://www.gencodegenes.org/human/#|
|Mmul10|UCSC, RefSeq|https://hgdownload.soe.ucsc.edu/<br>goldenPath/rheMac10/bigZips/|
|susScr11|UCSC, RefSeq|https://hgdownload.soe.ucsc.edu/<br>goldenPath/susScr11/bigZips/|
|PsychENCODE RNA-seq data|Li et al., 2018|http://www.development.<br>psychencode.org/|
|Developmental human brain exon|Kang et al., 2011|https://hbatlas.org/|
|arraydata|||
|Human, chimpanzee and macaque<br>RNA-seq data|Zhu et al., 2018|https://evolution.psychencode.org/|
|Mammalian brain development|Cardoso-Moreira et al., 2019|https://apps.kaessmannlab.org/|
|RNA-seq data||evodevoapp/|
|Human fetal hippocampus scRNA-seq data|Zhong et al., 2020|GSE131258|
|<br>Mouse adult hippocampus<br>scRNA-seq data|<br>Hochgerner et al., 2018|GSE95753|
|Human hippocampus DroNc-seq data|Habib et al., 2017|https://singlecell.broadinstitute.org/<br>single_cell|
|Axis-specific human hippocampus|Ayhan et al., 2021|https://cells.ucsc.edu/?ds=human-|
|snRNA-seq data||hippo-axis|
|snRNA-seq data of human Alzheimer’s<br>disease brain middle temporal gyrus|NCBI GEO|GSE188545|



(Continued on next page) 

Neuron 110, 452–469.e1–e14, February 2, 2022 e2 

**ll** 

OPEN ACCESS 

Article 

|Continued|||
|---|---|---|
|REAGENT or RESOURCE|SOURCE|IDENTIFIER|
|snRNA-seq data of human Alzheimer’s<br>disease brainprefrontal cortex|Mathys et al., 2019|https://www.synapse.org/#!<br>Synapse:syn18485175|
|Bulk tissue RNA-seq data of Alzheimer’s<br>|Swarup Lab|https://swaruplab.bio.uci.edu/bulkRNA/|
|disease brains|||
|Experimental models: Cell lines|||
|Targeted embryonic stem (ES) cells<br>Mettl7b<sup>tm1(KOMP)Vlcg</sup>|Knockout Mouse Project<br>(KOMP) repository|https://www.komp.org/redirect.html|
|ReN-CAG-BirA|This paper|N/A|
|ReN-CAG-METTL7B-BirA|This paper|N/A|
|ReN-CAG-HaloTag|Thispaper|N/A|
|ReN-CAG-METTL7B-HaloTag|This paper|N/A|
|Lenti-X 293T cells|Clontech|Cat#632180|
|ReNcellCX|EMD Millipore|Cat#SCC007 RRID:CVCL_E922|
|Experimental models: Organisms/strains|||
|Mettl7b<sup>tm1(KOMP)Vlcg </sup>Chimeric Mice|Yale Genome Editing Center|https://medicine.yale.edu/compmed/ags/|
|Oligonucleotides|||
|Primers for genotyping Mettl7b<sup>tm1(KOMP)Vlcg</sup><br>Chimeric Mice|This paper|SeeTable S6|
|asMTfwd 5<sup>0</sup>-ATGGACATCCTGGTCC<br>CACT-3<sup>0</sup>|This paper|SeeTable S6|
|asMTrev 5<sup>0</sup>-GCAATTTAATACGACTC<br>ACTAT<br>AGGGAGATTTGACAGCCTTTCCCAT<br>GATGT-3<sup>0</sup>|This paper|SeeTable S6|
|Human METTL7B IDT (Hs.Pt.58.39517850)|This paper|SeeTable S6|
|Human TBP IDT (Hs.PT.58v.39858774)|This paper|SeeTable S6|
|Mouse Mettl7b-fwd 5<sup>0</sup>-<br>|This paper|SeeTable S6|
|GGTCAGGTAAAGCATGAGAGAG-3<sup>0</sup>|||
|Mouse Mettl7b-probe 5<sup>0</sup>-/56-FAM/<br>CGCTGCAG/ZEN/GGTGAT CATTCAT<br>CA/3IABkFQ/-3<sup>0</sup>|This paper|SeeTable S6|
|Recombinant DNA|||
|METTL7B, cDNA (NM_152637.2)|This paper|Integrated DNA Technologies|
|pHTC-CMVneo-HaloTag|Promega|Cat#G7711|
|pMD2.G|Dull et al., 1998|Addgene #12259|
|pRSVrev|Dull et al., 1998|Addgene #12253|
|pMDLg/pRRE|Dull et al., 1998|Addgene #12251|
|pDTET-METTL7B|This paper|N/A|
|hPKG promoter (M60581.1)|This paper|Integrated DNA Technologies|
|pCAGIG|Matsuda and Cepko,2004|Addgene #11159|
|pFUGW|Lois et al., 2002|Addgene #14883|
|pcDNA3.1-MCS-BirA(R118G)-HA|Roux et al., 2012|Addgene #36047|
|pCW57.1|David Root|Addgene #41393|
|Software and algorithms|||
|CellRanger v3.0.2|10x Genomics|https://support.10xgenomics.com/single-<br>cell-gene-expression/software/downloads/<br>latest|
|R version 3.6.1|Rproject|https://www.r-project.org/|
|Seurat v3|Stuart et al., 2019|https://satijalab.org/seurat/index.html|
|Harmony|Korsunsky et al., 2019|https://github.com/immunogenomics/<br>harmony|



(Continued on next page) 

e3 Neuron 110, 452–469.e1–e14, February 2, 2022 

**ll** OPEN ACCESS 

###### Article 



|Continued|||
|---|---|---|
|REAGENT or RESOURCE|SOURCE|IDENTIFIER|
|scrublet|Wolock et al., 2019|https://github.com/swolock/scrublet|
|AUCell|Aibar et al.,2017|https://github.com/aertslab/AUCell|
|UMAP|Becht et al., 2018|https://github.com/lmcinnes/umap|
|limma|Smyth et al., 2005|https://bioconductor.org/packages/<br>release/bioc/html/limma.html|
|scVelo|Bergen et al., 2020|https://scvelo.readthedocs.io/|
|velocyto|La Manno et al., 2018|http://velocyto.org/velocyto.py/<br>index.html#|
|STARsolo|Dobin et al., 2013|https://github.com/alexdobin/STAR/blob/<br>master/docs/STARsolo.md|
|Shiny|Rstudio|https://www.shinyapps.io/|
|SEQUEST|Sage-N Research Inc.|https://proteomicsresource.washington.<br>edu/protocols06/sequest.php|
|Peptide/Protein prophet v.4.02|Nesvizhskii et al., 2003|http://proteinprophet.sourceforge.net/<br>index.html|
|QTools|Brill et al., 2009|N/A|
|ProLuCID|Xu et al., 2006|https://www.manula.com/manuals/ip2/ip2/<br>1/en/topic/7-1-prolucid-search-engine|
|DTASelect|Tabb et al., 2002|https://www.scripps.edu/cravatt/<br>protomap/dtaselect_instructions.html|
|Census|Park et al., 2008|http://fields.scripps.edu/yates/wp/?<br>page_id=824|
|Ontologizer|Robinson et al., 2004|http://ontologizer.de/|
|SAINT|Choi et al., 2011;Teo et al., 2014|http://saint-apms.sourceforge.net/<br>Main.html|
|DAVID|Huang et al., 2009|https://david.ncifcrf.gov/|
|Other|||
|UC7 ultramicrotome|Leica|N/A|
|Talos L120C TEM|Thermo Fisher Scientific|N/A|
|EASY-nLC 1000 Liquid Chromatograph|Thermo Fisher Scientific|Cat#LC120|
|Acclaim PepMap100 C18 HPLC Columns|Thermo Fisher Scientific|Cat#164941|
|Exactive Plus Orbitrap Mass Spectrometer|Thermo Fisher Scientific|Cat#IQLAAEGAAPFALGMBCA|



###### RESOURCE AVAILABILITY 

###### Lead contact 

Requests for further information, resources and reagents should be directed to and will be fulfilled by the lead contact, Nenad Sestan (nenad.sestan@yale.edu). 

###### Materials availability 

All plasmids and the lentivirus generated in this study are available from the Lead Contact without restriction. The Mettl7b mutant mice line generated is preserved as frozen sperm and will be available upon request. Reagents used in the study were of general use and from commercial sources. 

###### Data and code availability 

- d Supplement contains transcriptome analysis and proteomic data with analysis. RNA-seq data is deposited at http://www. psychencode.org/, https://biccn.org/data and NCBI GEO: GSE186538. The data can also be interactively visualized at: http://resources.sestanlab.org/hippocampus. 

- d All scripts are available at Github repository https://github.com/sestanlab/Hippocampus. 

- d Any additional information required to reanalyze the data reported in this work paper is available from the Lead Contact upon request 

Neuron 110, 452–469.e1–e14, February 2, 2022 e4 

**ll** OPEN ACCESS 



Article 

###### EXPERIMENTAL MODEL AND SUBJECT DETAILS 

###### Human, rhesus macaque and pig postmortem tissue 

Human samples were obtained from the collections of the Sestan and Rakic laboratories and from Javier DeFelipe’s collection in the Instituto Cajal in Madrid (Spain). Rhesus macaque and pig brain specimens were obtained from the tissue collection of the Sestan and Rakic laboratories. All clinical histories, tissue specimens, and histological sections were evaluated to assess for signs of disease, injury, and gross anatomical and histological alterations. 

Fresh tissue specimens for histology were fixed with 4% paraformaldehyde/PBS followed by 30% sucrose/PBS. No obvious signs of neuropathological alterations were observed in any of the human, macaque or pig specimens analyzed in this study. The postmortem interval (PMI) was defined as hours between time of death and time when tissue samples were fresh frozen or started to undergo fixation process. 

Frozen archival tissue human specimens were used for snRNA-seq. No obvious signs of neuropathological alterations were observed in any of the specimens considered and analyzed in this study. For all other specimens, regions of interest were sampled from frozen tissue slabs or whole specimens stored at �80<sup>�</sup> C. To ensure consistency between specimens, all dissections from the same species were performed by the same person. Frozen tissue slabs were kept on a chilled aluminum plate during dissections. EC and four hippocampal subregions (DG, CA 2-4, CA1, and Sub) were microdissected as previously reported (Kang et al., 2011) from fresh frozen post-mortem human brains previously cut into 1-cm thick serial, coronal sections, and snap frozen in isopentane (J. T. Baker). 

All human (Homo sapiens) brain specimens used for snRNA-seq transcriptome and DCX immunostaining (Tables S1 and S3) were de-identified and collected from clinically unremarkable donors and one case that died in status epilepticus. Tissue was collected following the guidelines provided by the Yale Human Investigation Committee (HIC) for the Sestan and Rakic collection or by the European Union for DeFelipe’s samples from Spain. Tissue was collected and handled in accordance with ethical guidelines and regulations for the research use of human brain tissue set forth by the NIH (http://bioethics.od.nih.gov/humantissue.html) and the WMA Declaration of Helsinki (https://www.wma.net/en/30publications/10policies/b3/index.html). Appropriate informed consent was obtained and all available non-identifying information was recorded for each specimen. 

The brain tissue samples of Alzheimer disease were sourced from 4 biobanks, with Braak stage II-VI and/or CERAD confirmed neuropathologic diagnosis and the PMI span 8-28 hours (Table S7). 

All studies using non-human primates and pigs were carried out in accordance with a protocol approved by Yale University’s Committee on Animal Research and NIH guidelines. Rhesus macaque (Macaca mulatta) brain samples were collected postmortem from 7 adult specimens (Tables S1 and S3). Pig brain samples were collected postmortem from 18 young adult specimens (Tables S1 and S3). 

###### METHOD DETAILS 

Anatomical definition of sampled subregions of the hippocampal formation and entorhinal cortex 

The <u>dentate gyrus (DG)</u> was sampled from the posterior part of the anterior third of the hippocampal formation. It included all three layers: molecular, granular, and polymorphic. The deeper part of the hilus of the DG was dissected as part of the proximal portion (nearer DG) of the CA2-4 region. 

<u>Cornu Ammonis (CA) 2-4 region</u> was sampled after DG was dissected and contained the remaining hilus containing CA4 and the proximal hippocampal fields CA3 and CA2 (until approximately the CA1 region), including all three layers: molecular, pyramidal and stratum oriens. 

<u>CA1 region</u> (Sommer’s sector) was sampled from approximately the border of CA2 to the subiculum, comprising the most distal (from the DG) portion of cornu Ammonis. The border between CA1 and CA2 is difficult to reliably identify and thus small pieces of the neighboring CA2 and, vice versa, could have been occasionally present in the samples. 

The <u>subiculum (Sub)</u> is part of the subicular complex (subiculum, presubiculum and parasubiculum) located between the hippocampus and EC. Our sample was taken adjacent to CA1, corresponding to the subiculum, and was composed of the molecular, pyramidal and polymorphic layers and the superficial region of underlying white matter. 

The <u>entorhinal cortex (EC)</u> spreads over both the gyrus ambiens and a considerable part of the parahippocampal gyrus. The EC samples were collected from the middle portion of the parahippocampal gyrus of the same tissue slab used to dissect the subregions of the hippocampal formation, corresponding to the proper entorhinal subregion and Brodmann area 28. The EC was also defined by presence of numerous wart-like elevations (verrucae hippocampi) on the surface of the gyrus. Samples contained all cortical layers and the superficial region of underlying white matter. 

###### Brain cell nuclei isolation 

The brain cell nuclei were isolated according to our previous protocol (Li et al., 2018; Zhu et al., 2018) with some modifications. Hippocampal regions (DG, CA1, CA2-4, Sub) and adjacent entorhinal cortex were dissected from three frozen adult human brains (Table S1). In order to avoid experimental bias and evenly dissociate the tissue for cell nuclei isolation, whole tissue was finely pulverized to powder in liquid nitrogen with mortar and pestle (Coorstek #60316, #60317). All buffers were ice cold and all reagents used for 

e5 Neuron 110, 452–469.e1–e14, February 2, 2022 

**ll** OPEN ACCESS 

###### Article 



consequent nuclear isolation were molecular biology grade unless stated otherwise. 5 - 10 mg of pulverized tissue was added into 5 mL of ice-cold lysis buffer consisting of 320 mM sucrose (Sigma #S0389), 5 mM CaCl2 (Sigma #21115), 3 mM Mg(Ace)2 (Sigma #63052), 10mM Tris-HCl (pH 8) (AmericanBio #AB14043), protease inhibitors w/o EDTA (Roche #11836170001), 0.1 mM EDTA (AmericanBio #AB00502), RNase inhibitor (80U/ml) (Roche #03335402001), 1mM DTT (Sigma #43186), and 0.1% TX-100 (v/v) (Sigma#T8787). DTT, RNase Protector, protease inhibitors, and TX-100 were added immediately before use. The suspension was transferred to Dounce tissue grinder (15ml volume, Wheaton #357544; autoclaved, RNase free, ice-cold) and homogenized with loose and tight pestles, 30 cycles each, with constant pressure and without introduction of air. The homogenate was strained through 40 um tube top cell strainer (Corning #352340) which was pre-wetted with 1ml wash buffer: (250 mM sucrose (Sigma #S0389), 25 mM KCl (Sigma #60142), 5mM MgCl2 (Sigma #M1028), 20mM Tris-HCl (pH 7.5) (AmericanBio #AB14043; Sigma #T2413), protease inhibitors w/o EDTA (Roche #11836170001), RNase inhibitor (80U/ml) (Roche #03335402001), 1mM DTT (Sigma #43186)). Additional 4 mL of wash buffer was added to wash the strainer. Final 10 mL of solution was mixed with 10 mL of 50% Optiprep (Axis-Shield# 1114542) solution (50% iodixanol (v/v), 250 mM sucrose (Sigma #S0389), 25 mM KCl (Sigma #60142), 5mM MgCl2 (Sigma #M1028), 20mM Tris-HCl (pH 7.5) (AmericanBio #AB14043; Sigma #T2413), protease inhibitors w/o EDTA (Roche #11836170001), RNase inhibitor (80U/ml) (Roche #03335402001), 1mM DTT (Sigma #43186)) by inverting the tube 10x and carefully pipetted into 2 centrifuge tubes (Corning #430791). The tubes were centrifuged at 1000 g, for 30 min at 4<sup>�</sup> C on centrifuge (Eppendorf #5804R) and rotor (Eppendorf #S-4-72). Upon end of centrifugation, the supernatant was carefully and completely removed and total of 5 mL of resuspension buffer (250 mM sucrose (Sigma #S0389), 25 mM KCl (Sigma #60142), 5mM MgCl2 (Sigma #M1028), 20mM Tris-HCl (pH 7.5) (AmericanBio #AB14043; Sigma #T2413), protease inhibitors w/o EDTA (Roche #11836170001), RNase inhibitor (80U/ml) (Roche #03335402001), 1mM DTT (Sigma #43186)) was added carefully on the pellets in tubes and centrifuged at 1000 g, for 10 min at 4<sup>�</sup> C on the same centrifuge and rotor. Supernatants were then carefully and completely removed, pellets were gently dissolved by adding 100 ul of resuspension buffer (see above) and pipetting 30x with 1ml pipette tip, pooled and filtered through 35 um tube top cell strainer (Corning #352340). Finally, nuclei were counted on hemocytometer and diluted to 1 million/ml with sample-run buffer: 0.1% BSA (Gemini BioProducts #700-106P), RNase inhibitor (80U/ml) (Roche#03335402001), 1mM DTT (Sigma #43186) in DPBS (GIBCO #14190). Some DG nuclei samples (HSB179, HSB181, HSB282 and RMB3; Table S1) were fixed with methanol (American Bio AB#09110). At the end of nuclei isolation, four volumes of methanol (–20<sup>�</sup> C) were added dropwise, while mixing the nuclei suspension (final concentration: 80% methanol). The methanol-fixed nuclei were kept on ice for 15 min and then stored at –80<sup>�</sup> C. For rehydration nuclei were placed on ice, centrifuged on the same centrifuge and rotor as above - at 3000 g, 10 min at 4<sup>�</sup> C, resuspended in modified sample-run buffer (1% BSA), centrifuged at 1000 g, for 10 min at 4<sup>�</sup> C, resuspended in sample-run buffer, and prepared for 10x Genomics assay as indicated above. 

###### Single nucleus microfluidic capture and cDNA synthesis 

The nuclei samples were placed on ice and taken either to Yale Center for Genome Analysis core facility or processed in the laboratory within 15 minutes for snRNA-seq with targeted nuclei recovery of 10000 nuclei, respectively, on microfluidic Chromium System (10x Genomics) by following the manufacturer’s protocol (10x Genomics, CG000183_Rev_A), with Chromium Single Cell 3ʹ GEM, Library & Gel Bead Kit v3, (10x Genomics #PN-1000075) and Chromium Single Cell B Chip Kit (10x Genomics #PN-1000074), Chromium i7 Multiplex Kit (10x Genomics #PN-120262) on Chromium Controller (10x Genomics). Due to limitations imposed by source RNA quantity, cDNA from nuclei was amplified for 14 cycles. 

###### Single nucleus RNA-seq library preparation 

Post cDNA amplification cleanup and construction of sample-indexed libraries and their amplification followed manufacturer’s directions (10x Genomics, CG000183_Rev_A), with the amplification step directly dependent on the quantity of input cDNA. 

###### Sequencing of libraries 

In order to reach sequencing depth of 20000 raw reads per nucleus, single nucleus libraries were run using paired end sequencing with single indexing on the HiSeq 4000 platform (Illumina) by following manufacturer’s instructions (Illumina; 10x Genomics, CG000183_Rev_A). To avoid lane bias, multiple uniquely indexed samples were mixed and distributed over several lanes. 

###### Single nuclei expression quantification and quality control 

We quantified the expression levels of genes in each potential nucleus represented by a cellular barcode using the 10X Genomics CellRanger pipeline (version 3.0.2). For the human samples, reads were mapped to human reference genome GRCh38 (Ensembl release 98) and quantified in units of Unique Molecular Identifiers (UMIs) based on the combined exon-intron human annotation. Same strategies were applied to macaque and pig except that genome assembly Mmul10 and susScr11 were used for rhesus macaque and pig, respectively. Associated NCBI RefSeq gene annotations of pig and rhesus macaque were downloaded from UCSC genome browser. We took advantage of the enhanced cell-calling methodology in CellRanger to distinguish true cells from damaged or empty droplets. Specifically, RNA content distribution of each barcode was compared to the background concentration which was generalized from extremely low RNA-containing barcodes, and was subsequently classified as damaged if comparable profiles were seen. To further rule out low-quality cells, we excluded nuclei with mitochondrial content greater than 10%. This loose criterion was set as we aimed to incorporate certain cell types into analyses such as endothelial cells which were shown to be prone to high 

Neuron 110, 452–469.e1–e14, February 2, 2022 e6 

**ll** 

OPEN ACCESS 

Article 

mitochondrial content (Velmeshev et al., 2019). Additional filtering procedure was performed after clustering and low-dimensional embedding (see below) to eliminate cell clusters collectively displaying elevated mitochondrial and ribosomal gene expression and showing no signals of reasonable cell types. 

###### Normalization, dimensionality reduction and clustering 

We normalized the raw UMI counts using the ‘NormalizeData’ function in the R package Seurat with the scaling factor equal to 10,000 (Butler et al., 2018). To position all nuclei in a two-dimensional representation reflecting their transcriptomic similarities (Figures 1B– 1D), the top 2,000 highly variable genes were obtained by the Seurat function ‘FindVariableFeatures’ with the default variance stabilizing process. We further integrated nuclei from a given species on the basis of the summarized anchor features via the function ‘IntegrateData’ and embedded ensuing nuclei in the PCA dimensions followed by Uniform Manifold Approximation and Projection (UMAP) visualization (Becht et al., 2018). To cluster nuclei according to their nearest transcriptomic neighbors, we searched for shared nearest neighbors (SNN) in the PCA space with the neighbor number being 25 and optimized the graph modularity using the Seurat function ‘FindClusters’. In general, we performed an iterative removal-clustering approach to remove nuclei with high mitochondrial or ribosomal contents and without clear cluster-related markers followed by re-clustering of the remaining nuclei. Moreover, cells and clusters co-expressing combinatory of major cell-type (ExN, InN, Astro, OPC, Oligo, immune and Vas) signatures were manually marked as doublets and excluded from the downstream analytical flow. Lastly, we re-embedded cell types of interest (i.e., ExN, InN and NNC) in the PCA space and re-clustered them using the same procedure as mentioned above, as this would offer finer details into the cell types we sought to probe into. 

###### Tree construction 

To explore the taxonomic relationships among all cell subtypes, we constructed a hierarchical tree by first averaging the gene expression levels across cells of the same subtype. The derived expression was standardized to mean of zero and variance of one within each subtype across the anchor genes selected in the previous integration step. Following this step, we calculated the Euclidean distances between pairwise subtypes, and clustered these subtypes in a structured tree (Figure 1E) by the ‘hclust’ function in R with the method set to ‘ward.D2<sup>0</sup> . 

###### Relative cell cluster contribution from subregions and donors 

Because of the absolute ratio of donors or subregions in each cluster can be biased by the differences of sample size as well as the subregions dissected in each donor, we used relative ratio instead to measure the contribution of donors or subregions to cells clusters. Specifically, we calculated the absolute ratio of a given cluster in each donor or subregion and divided this ratio by the sum of ratios across all subregions or donors. Results are visualized in Figure 1E. 

###### Global across-dataset comparison 

We performed global comparisons with two previous human HIP single nuclei RNA-seq datasets (Habib et al., 2017; Ayhan et al., 2021). We calculated the average log-transformed expression of the highly variable genes across all clusters and then performed Pearson correlation to demonstrate the subtype-subtype similarity across datasets, which were further displayed in gradient heatmaps (Figures S1G and S1H). Because the annotated neural stem cell cluster in the pioneer HIP data actually represents an ependymal cell cluster (Sorrells et al., 2021), we updated the cluster label accordingly. 

###### Classification of cell subtypes in human 

We grouped cell clusters with strong signals of SLC17A7 expression into ExN. Furthermore, we categorized them into different subtypes through marker gene expression and comparisons with published datasets (Figures S1G and S1H; Cembrowski et al., 2016a; Cembrowski et al., 2016b; Habib et al., 2017; Cembrowski et al., 2018; Li et al., 2018; Hodge et al., 2019; Ayhan et al., 2021). Specifically, granule cells were characterized by the predominant composition of DG nuclei and prominent expression of PROX1. Mossy cells were described by the principal origin from DG and exclusive expression of ADCYAP1. We initially identified three granule cell subtypes characterized by the high expression of SGCZ, PDLIM5 and EGR1, respectively. Given that the EGR1-expressing subtype is solely contributed by one donor, which are most likely caused by batch effects rather than true biological variations, it was merged to the most similar cluster, SGCZ-expressing subtype. ExN from CA fields were arranged mainly according to subfields: CA3 pyramidal neurons (co-expression of CFAP299 and SYN3), CA2 pyramidal neurons (co-expression of CFAP299 and HGF), dorsal CA1 pyramidal neurons (co-expression of GRIK1 and GRM3), and ventral CA1 pyramidal neurons (co-expression of ACVR1C and SYT13). For the Sub ExN, we categorized them into three subtypes: one distal (away from CA1) (FN1+) subtype and two proximal ones (ROBO1+). Of note, the spatial registrations of CA and Sub cell subtypes were achieved on the basis of previous transcriptomic studies of hippocampal pyramidal neurons (Cembrowski et al., 2016a; Cembrowski et al., 2016b, 2018). With regards to entorhinal ExN, we classified them by two means. First, we aligned them with ExN from single nucleus data of human MTG using the same procedure as described above. Second, we examined the subtype-specific marker genes in both our ExN and related literature reports. Specifically, two layer 2 subtypes were classified as RELN+ and one as CALB1+ (Witter et al., 2017). Other upper-layer subtypes were depicted based on marker gene expression of LAMA3, PDGFD, IL1RAPL2, and PCP4 (Ramsden et al., 2015; Tang et al., 2015; Ohara et al., 2018). The middle-todeep layer subtypes were delineated by the specific gene expression of RORB, THEMIS, ADRA1A, and TLE4. 

e7 Neuron 110, 452–469.e1–e14, February 2, 2022 

**ll** OPEN ACCESS 

###### Article 



Cell clusters showing high GAD1 expression were then assigned as InN. InN clusters were first classified to major groups based on the expression of three canonical function markers (PVALB, SST, VIP) as well as LAMP5, a marker mostly representing a group of neurogliaform InN and recently being adopted as a major InN marker (Tasic et al., 2018; Hodge et al., 2019). For a given cluster expressing two markers simultaneously (e.g., InN LAMP5 NMBR cluster expresses both SST and LAMP5), it was assigned to the same major group of the neighboring cluster in the hierarchical tree. Additionally, we used LHX6 (a medial ganglionic eminence marker) and NR2F2 (a caudal ganglionic eminence marker) to classify the rest of the InN clusters which do not express these markers. Finally, each InN cluster was named after the combination of major group marker (e.g., SST, VIP) and one top subtype marker (e.g., ANO2). Apart from these InN clusters, we also identified a MEIS2-expressing InN cluster corresponding to the white-matter residing InN type described before (Frazer et al., 2017; Tasic et al., 2018) and a neuron cluster co-clustered with InN showing strong signals of RELN, NDNF, highly indicative of Cajal Retzius cells. 

The remaining nuclei were collectively referred to as NNC. We classified these nuclei into four big groups based on marker gene expression of SOX10 (oligodendrocyte lineage-related cells), AQP4 (astrocytes), PTPRC (immune cells) and RGS5 (endothelial cells) (Figures S2E and S2F). The first group was further subdivided by the expression of PDGFRA (oligodendrocyte precursor cells, OPCs), GPR17 (committed oligodendrocyte precursor cells, COPs), and MOBP (oligodendrocytes). We additionally grouped OPCs and oligodendrocytes into specific subtypes according to the high expression of specific genes: EGR1 and GRIA4 for OPCs; CPXM2, SLC5A11, LINC01098 and LAMA2 for oligodendrocytes. For astrocyte subtype specification, we classified them by the laminar distribution: GFAP+ ones located in deep layers and CHRDL1+ ones in upper layers (Lanjakornsiripan et al., 2018). Regarding immune cells, we used marker genes C1QB, F13A1, LYZ and SKAP1 to deconstruct them into microglia, macrophages, myeloid cells and T cells, respectively. Microglia were further subdivided via specific gene expression of P2RY12 and CD83. In terms of vasculature lineage, we employed combinational expression of genes to sort them into arterial endothelial cells (DKK2+), endothelial cells (CLDN5+ and VWF+), pericytes (CLDN5+ and ABCC9+), venous smooth muscle cells (ABCC9+ and P2RY14+), arterial smooth muscle cells (ACTA2+ and TAGLN+) and vascular and leptomeningeal cells (COL1A2+ and COL1A1+) (Vanlandewijck et al., 2018). 

Most of clusters identified are shared across donors while certain exhibited minimal or even no representation in some of the donors (Figure 1E). Among those disproportionally distributed clusters, two clusters, CR RELN NDNF and InN SST NPY, only account for 0.01%–0.02% of the cell population and were more prone to show disproportional distribution. Another interneuron subtype ‘‘InN PVALB PLCL1,’’ which exhibits certain level of depletion in HIP as compared to EC (Figure 1E), is also absent in a donor where only DG region was dissected. All the EC ExN subtypes were exclusively contributed by EC and were missing in the donors where only DG regions were dissected. Additionally, we observed one cluster ‘‘T SKAP1 CD247’’ absent in one donor, probably reflecting variations of immune response across donors. 

###### Classification of cell types in pig and rhesus macaque 

The cell identity classification of pig and macaque were carried out using the same procedures as described above with a few exceptions. The annotation of nIPC and neuroblast was based on two criteria, expression of canonical cell type markers (nIPC: MKI67, CENPF, TOP2A; neuroblast: DCX, CALB2, PROX1) and clustering with mouse progenitors and neuroblast cells when integrated with mouse data. Due to the scarcity of RGL cells in pig and rhesus and their transcriptomic similarity to astrocytes, we classified those pig and macaque cells co-clustered with mouse RGL cluster as RGL cells. In total, we identified 8 and 7 RGL cells in pig (30 minutes PMI) and macaque, respectively. 

###### Classification of cell types in fetal human hippocampus 

Fetal human hippocampus cells (Zhong et al., 2020) were further subclustered using the same procedure described above to separate granule cell and pyramidal neuron differentiation lineages. Neural intermediate progenitor cells (nIPCs) were classified as SOX2<sup>+</sup> EOMES<sup>+</sup> NEUROG1<sup>+</sup> and radial glia cells were annotated as SOX2<sup>+</sup> PAX6<sup>+</sup> VIM<sup>high</sup> OLIG2<sup>low</sup> EOMES<sup>-</sup> . Neuroblast cells were identified via the combinatory expression of DCX and NHLH1. Separation of DG versus non-DG ExN lineage was based on the expression of MEIS2 (non-DG lineage) and PROX1 (DG lineage). 

###### Integrate dentate gyrus data across species and developmental stages 

We used the same Seurat integration pipelines to integrate the DG data from mouse (Hochgerner et al., 2018), pig, rhesus macaque and human. Young adult mouse data referred to P120-P132 period of the dataset C in the original data and juvenile mouse data (P12-P35) referred to the dataset A (Hochgerner et al., 2018). Importantly, variable features were first selected via the Seurat function ‘FindVariableFeatures’ with the default variance stabilizing process for each sample and the union of highly variable genes were set as the anchor features for data integration. To more rigorously identify putative human nIPCs and neuroblasts, we applied pairwise integration between human and each of other species using both Seurat (Stuart et al., 2019) and Harmony (Korsunsky et al., 2019) harnessing the union of highly variable genes of each species pair. Here, for simplicity, we only used pig hippocampus data at 30 minutes postmortem interval for the four-species integration (Figures 2A, 2B, and S2D). Same integration pipelines were applied for the integration including human doublets (Figures S2I and S2J) as well as the integration between fetal and adult human data (Figures S2K and S2L). 

Neuron 110, 452–469.e1–e14, February 2, 2022 e8 

**ll** OPEN ACCESS 

Article 



###### RNA velocity analysis for mouse, pig, rhesus macaque and human 

We first applied velocyto (La Manno et al., 2018) to count the abundances of un-spliced and spliced transcripts using the bam output of CellRanger in pig, rhesus macaque and human. With regard to the mouse data (Hochgerner et al., 2018), because of the incompatibility of public sequencing files with Cellranger input, we reperformed the read alignment and UMI counting using STARsolo (Dobin et al., 2013), a tool performing similar preprocessing analysis to CellRanger, and passed the bam files to velocyto package. We then applied scVelo (Bergen et al., 2020) to find variable genes, calculated RNA velocities via dynamical models and visualized the velocities on the UMAP embeddings where the four species were integrated together using the Seurat pipelines described above (Figure 2B). 

###### Comparison of subtype markers across species and developmental stages 

Subtype marker gene calculation was performed separately in each dataset using ‘‘FindMarkers’’ function in Seurat. We used the following strategy to minimize the marker set size bias and extrapolate the subtype similarity. Specifically, for each cluster, we checked the percentage of the top 75 markers (ranked by average fold changes) of species A present in species B markers and the percentage calculated in the reverse direction, which were then averaged to indicate the subtype similarity of the cluster between species A and B (Figure S2C). 

To get cell-type specific markers that are only enriched in a given cell type, we further retained marker genes with fold changes of expression ratio no less than 1.2 and adjusted p value (Bonferroni correction) no more than 0.01. The top 20 specific markers of each subtype were then visualized in dot plots (Figure 2C). As there are insufficient RGL cells in pig and rhesus and limited nIPCs in pig, these clusters were not included in the marker analysis. 

###### Expression profiling of DCX across species and regions 

In order to compare the DCX expression across species, we down-sampled all the datasets to a comparable level. Specifically, we calculated the median of the total UMIs of the granule cell subtype in each species and computed a scaling factor using the dataset with the lowest depth. We reasoned that granule cell cluster is the best anchor given that it presents in all species with high abundance and it is a crucial part of the granule cell lineage. Then, the UMIs of each cell were subsampled to the level equal to multiplying the original library size by the scaling factor and the generated down-sampled datasets were used for the comparative analysis including DCX expression (Figures 3A and 3B; Table S3) and enrichment analysis (Figure 3C). 

###### Enrichment of neurogenic marker sets in DCX-expressing cells 

To test whether DCX-expressing cells show enriched expression of these neuroblast markers, we compared the area under the curve (AUC) scores of these marker sets (Aibar et al., 2017) in DCX-expressing and DCX-negative cells using Wilcoxon rank sum test (onetailed test, Figure 3C). Gene expression ranking was first performed in each cell followed by calculation of the enrichment of the given marker set using AUC scores. Because expression ranking rather than expression level was used, the calculation was less vulnerable to expression units. We also used the down-sampled datasets to further minimize sequencing depth bias. We removed DCX gene from each of these marker sets prior to AUC score calculation as the presence of DCX in these markers could increase the AUC scores for DCX-expressing cells and bias the analysis. 

###### Reanalysis of previous adult human hippocampus snRNA-seq data 

We extracted the relevant cell types from a previous adult human hippocampus snRNA-seq data (Ayhan et al., 2021), which includes all the neurons, astrocytes and oligodendrocytes. Then we used the same Seurat integration pipeline described above to integrate the data from multiple batches and visualized the cell on the UMAP layout (Figure S3S). We were not able to access the cell annotations for the original Gra.Neu.5 cluster, but we found a group of granule cells corresponding to that cluster clearly marked by LPAR1, a marker used to label cluster Gra.Neu.5. Since we observed strong expression of all the top oligodendrocyte markers (calculated by FindMarkers function in Seurat) in this cluster (one representative marker is shown in Figure S3S), we then used AUCell (Aibar et al., 2017) to calculate the AUROC scores of oligodendrocyte markers to test their enrichment in this cluster. Doublet scores were calculated using Scrublet package (Wolock et al., 2019). 

###### Cell subtype comparisons among HIP, EC, MTG and dlPFC 

To explore the transcriptomic divergence across HIP, EC, MTG and dlPFC for all cell subtypes, we constructed a network demonstrating the relationships among the subtypes in the four brain regions based on the extent of overlap of their specific marker genes. In detail, in each region we first determined the marker genes of each subtype using the ‘FindAllMarkers’ function in Seurat. Subsequently, we generated a similarity matrix representing the overlap between marker genes of pairwise subtypes across all regions, followed bythevisualizationofthismatrixintheformofanetworkviatheRpackage‘igraph’through theforce-directedgraphoptalgorithm (Figures 4B, 4D and 4F). Especially, for ExN types we displayed their connections in a between-region manner (HIP and EC, EC and MTG, and MTG and dlPFC). To further examine the cell subtype connections across different regions, in each brain region we focused on marker genes detected in at least one subtype and assessed their expression across all subtypes of remaining brain regions visualized in heatmaps (Figure S4A). Additionally, given the upper- and deep-layer marker genes identified in MTG, we calculated the percentages of genes in each subtype of each region where expression was greater than the expression constraint of 40% quantile across 

e9 Neuron 110, 452–469.e1–e14, February 2, 2022 

**ll** OPEN ACCESS 

###### Article 



all expression values (Figure S4B). Furthermore, we evaluated the expression of marker genes from intratelencephalic/intracerebral (IT) neuronsandnon-ITneuronsofMTGinallsubtypesofthefourregionsthrough firstaveragingtheexpression ofeachgeneacrosscellsof the same subtype and then displaying the average values across IT markers/Non-IT markers in scatterplots (Figure S4C). 

###### Identifying genes specific to ExN of different regions 

In order to identify a list of genes that exhibit enriched expression to a specific region, we first calculated the expression ratio of all the genes across all the ExN subtypes. Stringent criteria were applied to minimize the influence of technical differences across datasets. Specifically, we required the gene to have a maximum expression ratio of 0.3 across all the ExN subtypes in that region and have a minimum of fold change of 2.2 compared to the expression ratios in other regions. We also filtered genes that were prominently expressed in other regions. The region-specific genes were visualized in Figure 5B and the hippocampus ExN-specific genes were passed to the below analysis to survey their temporal specificity. 

###### Temporal specificity of the HIP ExN-specific genes in bulk tissue transcriptomic datasets 

Gene expression analysis was performed on the PsychENCODE RNA-seq datasets (Li et al., 2018). Time periods 3-15 were collapsed into three time groups: prenatal (periods 3-7), early postnatal (periods 8-12), and adult (periods 13-14). We used limma (Smyth et al., 2005) to run a regression that included the time group and brain region, as well as the region-group interactions, as factors. Genes were then ranked by the region-group coefficient differences between HIP and the maximum of other regions (Figure 5C). 

###### Exclusive markers of cluster InN SST ADAMTS12 

To find hippocampus-specific transcriptome features in the cluster InN SST ADAMTS12, we first sought to confirm the enrichment of this cluster in hippocampus by integrating InN from HIP, EC, MTG and dlPFC using the ‘RunHarmony’ function in the Harmony R package (Figure 5C; Korsunsky et al., 2019). Following the integration, we identified a set of markers exclusively expressed in this cluster as compared to other interneuron clusters in hippocampus and SST-expressing interneuron clusters in MTG or dlPFC. To do so, we first calculated the markers of InN SST ADAMTS12 in the hippocampal-entorhinal dataset using ‘‘FindMarkers’’ function in Seurat and removed those identified as marker genes in SST subtypes in MTG and dlPFC. 

###### Generation of knockout mice and tissue processing 

All experiments with mice were performed in accordance with a protocol approved by Yale University’s Committee on Animal Research. Targeted embryonic stem (ES) cells (Mettl7b<sup>tm1(KOMP)Vlcg</sup> ) were obtained from Knockout Mouse Project (KOMP) repository. Chimeric mice were generated by blastocyst injection of ES cells at Yale Genome Editing Center (YGEC). Mice were bred for germline transmission to generate gene knockout mice. Genotyping was performed using the TUF/TUR primer set (145 bp) for the wild-type allele and the NeoFwd/SD primer set (351 bp) for the Mettl7b deletion allele. 

Both wild-type and Mettl7b mutant mice were reared in group housing in a 12h light:12h dark cycle and provided food and water ad libitum with veterinary care provided by Yale Animal Resource Center. Only mice in good, healthy condition, as approved by Yale Animal Resource Center, were used for breeding and experimentation. Multiple breeding pairs were maintained and siblings were never mated to increase genetic diversity, and prevent unintended selection for features that could affect results. Both sexes were used and randomly assigned for all experiments. Adult mice were anesthetized and intracardially perfused with ice-cold PBS and 4% PFA. All mouse brain tissue specimens were fixed by immersion in 4% PFA overnight at 4<sup>�</sup> C and sectioned at 50 mm using a vibratome (Leica). 

###### In situ hybridization 

Human brain tissue samples were fixed in 4% PFA overnight at 4<sup>�</sup> C and sectioned at 30 mm using a Leica VT1000 S vibratome. The RNA probes complementary to human METTL7B cDNA (NM_152637.2) were labeled with digoxigenin-UTP (Roche). After acetylation, sections were hybridized with the probes at 63<sup>�</sup> C for 16 hours. Following hybridization, the riboprobes were immunolabeled with anti-digoxigenin-AP conjugate and the signal was developed with NBT/BCIP overnight in dark. 

###### Immunolabeling and histology 

For METTL7B immunohistochemistry (IHC), tissue sections were pretreated with antigen retrieval with citrate buffer pH 6 at 95C for 20 mins, incubated with anti-Mettl7b antibody raised in rabbit (Atlas antibodies HPA038644; RRID:AB_2676130; 1:500) followed by ImmPRES Excel Amplified HRP Polymer Staining Kit (Anti-Rabbit IgG, MP-7601-15, Vector Laboratories) per manufacturer’s protocol and using standard biotinylated secondary antibodies followed by Vectastain ABC-AP kit (AK-5000, Vector Labs) and developed with ImmPACT-DAB (SK-4105, Vector labs). For mouse a-b-galactosidase (lacZ) stain, tissue sections were blocked with blocking solution (5% normal donkey serum, 1% BSA, 0.1% glycine, 0.1% lysine, and 0.3% Triton X-100 in PBS) for 1 hour and incubated with primary antibodies and biotinylated secondary antibodies. The signal was amplified with Vectastain ABC-AP kit and developed with Vector Blue AP kit (SL-5300, Vector Labs) per manufacturer’s protocol. DCX IHC was performed with anti-DCX antibodies raised in guinea pig (EMD Millipore AB2253; RRID:AB_1586992; 1:4000) and antibodies raised in mouse (Santa Cruz sc-271390; RRID:AB_10610966; 1:500). Immunohistochemistry for GAD1 was performed with anti-GAD1 antibody raised in goat (R&D 

Neuron 110, 452–469.e1–e14, February 2, 2022 e10 

**ll** OPEN ACCESS 

Article 



AF2086; RRID:AB_2107724; 1:200) and for PSA-NCAM with antibodies raised in mouse (5A5 s Hybridoma Bank; RRID:AB_528392; 1:500). All antibodies were incubated in 3% normal donkey serum, 0.25% Triton X-100 in PBS). Antigen retrieval (20 mins in citrate buffer pH 6 at 95C) was required for optimal results with DCX and GAD1 antibodies, but not in IHC for PSA-NCAM, as it precludes it to work. Chromogenic antibody detection was achieved with biotinylated secondary antibodies, followed by ABC-AP kit and ImmPACT-DAB as described for Mettl7b. DCX controls were performed in the same way, except the primary antibody was omitted. For colocalization of DCX and GAD1, anti-guinea pig biotinylated secondary antibodies followed by Streptavidin conjugated (Jackson Immunoresearch) antibodies were used for DCX and anti-goat secondary antibodies (Jackson Immunoresearch) for GAD1. DAPI was used for nuclear staining. All histology samples were imaged on Aperio ScanScope system, Leica microscope, Zeiss Axio Observer with an Apotome 2 system or on a Zeiss LSM 510 confocal microscope. Cell culture samples were fixed with ice-cold 4% paraformaldehyde (PFA) for 10 minutes at room temperature, blocked for 30 minutes at RT with blocking solution (5% normal donkey serum, 1% BSA, 0.1% glycine, 0.1% lysine, and 0.3% saponin in PBS), incubated with primary and appropriate Alexa Flour-conjugated secondary antibodies, and imaged on Zeiss LSM 510 confocal microscope. 

###### IHC labeling for electron microscopy 

Rhesus macaque brain (n = 3) was fixed with intracardial perfusion of 4% paraformaldehyde and 0.05% glutaraldehyde mixture. Postmortem human brain (n = 3) was fixed with immersion in same fixative. For antigen retrieval, vibratome 40-mm-thick slices from the hippocampus and entorhinal cortex were immersed in citrate buffer pH6 at 60<sup>�</sup> C during 20 min. Then, slices were blocked in 5% bovine albumin and incubated in rabbit METTL7B (1:500) polyclonal antibodies overnight at room temperature. For immunoperoxidase labeling, the slices were immersed in solution of biotinylated goat anti-rabbit antibodies (Jackson Immunoresearch Inc., West Grove, PA; 1:300) and developed by the Elite ABC kit (Vector Laboratories, Burlingame, CA) with Ni-intensified 3,3<sup>0</sup> -diaminobenzidine-4HCl as a chromogen and post-fixed with 1% OsO4. For immunogold labeling, after primary antibodies, slices were blocked in the mixture of 0.8% bovine albumin and 0.1% cold water fish skin gelatin (Aurion, Wageningen, the Netherlands). Then, slices were incubated with goat anti-rabbit IgGs conjugated with 1-nm gold particles (1:80) overnight at 4<sup>�</sup> C with subsequent silver intensification in R-Gent SE-LM kit (all from Aurion) and post-fixed with 0.5% OsO4. Slices were dehydrated and embedded in Durcupan (ACM; Fluka, Buchs, Switzerland) on microscope slides. For electron microscopic investigations, fragments from identified hippocampal zones were re-embedded into Durcupan blocks and cut by Leica UC7 ultramicrotome into 60-nm-thick sections. Ultrathin sections were collected on one-slot grids covered with Butvar B-98 films (EMS, Hatfield, PA), stained with lead citrate, and evaluated in Talos L120C electron microscope. 

###### Plasmids 

For expression of METTL7B, full length cDNA (NM_152637.2) was inserted into pCAGIG (a gift from Connie Cepko, Addgene #11159) (Matsuda and Cepko, 2004). For lentiviral generation, pFUGW (a gift from David Baltimore, Addgene #14883) (Lois et al., 2002) was digested with PacI, 3<sup>0</sup> overhangs removed with Klenow (NEB) to form blunt ends, and additionally digested with BsrGI to release hUBC promoter and EGFP. The CAG-IRES-EGFP was removed from pCAGIG and ligated into pFUGW. For protein pulldown experiments, BirA-HA and HaloTag constructs were PCR-amplified from pcDNA3.1-MCS-BirA(R118G)-HA (a gift from Kyle Roux, Addgene #36047) (Roux et al., 2012) and pHTC-CMVneo-HaloTag (G7711, Promega), respectively, and ligated into pFUGW-CAG. 

###### Lentiviral purification and generation of stable cell lines 

Ten 15-cm dishes of sub-confluent Lenti-X 293T cells (Clontech) were used for each purification. pFUGW-CAG specific plasmids (BirA, METTL7B-BirA, HaloTag, METTL7B-HaloTag) along with pMD2.G, pRSVrev and pMDLg/pRRE (a gift from Didier Trono, Addgene #12259, #12253, #12251) (Dull et al., 1998) were transfected at 1:1:1:1 molar ratio using PolyJet (SignaGen). Cell culture media containing lentiviral particles (LVP) was collected at 48- and 60-hours post-transfection and filtered through 0.2 mm filter to remove cellular debris. Filtered supernatants were centrifuged at 100,000 g for 2 hours. One milliliter of PBS was laid over LVP pellet and left overnight at 4<sup>�</sup> C. Next day, resuspended pellets were centrifuged through 30% sucrose gradient to further purify the virus. Lentiviral titers were determined by transducing Lenti-X 293T cells and calculating titer from FACS data between 1%–10% infection rate using formula: Titer (IU/ml) = (# cells seeded x dilution factor x % GFP-positive cells) / (volume of virus solution added). 

For pulldown experiments, 50,000 ReNcell CX (EMD Millipore) cells were plated on a laminin coated 24-well plate in triplicate wells. Cells were transduced with lentiviral particles at MOI of 10 in a 150 mL of cell culture media supplemented with 10 mg/mL of protamine sulfate (#02194729, MP Biomedicals) and saved as ReN-CAG-BirA, ReN-CAG-METTL7B-BirA, ReN-CAG-HaloTag, and ReN-CAGMETTL7B-HaloTag stable cell lines. 

###### Affinity capture of proteins 

For BioID and HaloTag experiments, two million cells (ReN-CAG-BirA, ReN-CAG-METTL7B-Bira, ReN-CAG-HaloTag, ReN-CAGMETTL7B-HaloTag) were plated on four laminin coated 10-cm dishes. BioID pulldown was performed per protocol (Roux et al., 2013). At near confluency, cell culture media was supplemented with 50 mM biotin (B4639, Sigma-Aldrich). The next day, cells were rinsed twice with PBS, detached with Accutase (Millipore) for 10 minutes at 37<sup>�</sup> C, centrifuged at 200 g for 3 minutes, rinsed with PBS, and centrifuged again. Bead-protein conjugates were resuspended in 50 mM ammonium bicarbonate. HaloTag pulldown was performed per manufacturer’s protocol (G6500, Promega). Proteins were eluted by resuspending HaloTag resin in 50 mL of 8 M 

e11 Neuron 110, 452–469.e1–e14, February 2, 2022 

**ll** OPEN ACCESS 

###### Article 



urea prepared in 50 mM ammonium bicarbonate and shaking for 30 minutes at room temperature. Ten percent fractions of BioID and HaloTag eluates were saved for immunoblot and silver stain analysis. 

###### Mass spectrometry and proteomic data analysis 

BioID and HaloTag tryptic digestion was performed using the optimized method from the original published method (Kim et al., 2014). Proteins were reduced by adding 2 mL of 0.5M Tris (2-carboxyethyl) phosphine (TCEP) at 30<sup>�</sup> C for 60 min. The reaction was cooled to room temperature (RT) and proteins were alkylated in the dark for 30 min by adding 4 mL of 0.5M Iodoacetamide. Sample volume was adjusted by adding 350 mL of 50 mM Ammonium Bicarbonate to dilute the 8M urea to 1M before trypsin digestion. Mass spectrometry grade trypsin (Promega) was added for overnight digestion at 30<sup>�</sup> C using Eppendorf Thermomixer at 700 rpm. Formic acid was added to the peptide solution (to 2%), followed by desalting by C18 TopTip (TT10C18.96, PolyLC) and finally dried on a SpeedVac. Tryptic peptides were resuspended in 100 mL of 2% Acetonitrile in 0.1% formic acid. Ten microliters of total tryptic peptides were used in triplicate runs for the 1D LC-MS/MS analysis, consisting of an EASY-nLC 1000 HPLC Acclaim PepMap peptide trap with a 25 cm- 2 mm Easy-Spray C18 column, Easy Spray Source, and a Q Exactive Plus mass spectrometer (all from Thermo Fisher Scientific). A 230-min gradient consisting of 5%–16%B (100% acetonitrile) in 140 min, 16%–28% in 70 min, 28%–38% in 10 min, 38%– 85% in 10 min was used to separate the peptides. The total LC time was 250 min. The Q Exactive Plus was set to scan precursors at 70,000 resolution followed by data-dependent MS/MS at 17,500 resolution of the top 12 precursors. 

###### Protein identification and data analysis 

The LC-MS/MS raw data of two technical replicates was combined and submitted to Sorcerer Enterprise v.3.5 release (Sage-N Research Inc.) with SEQUEST algorithm as the search program for peptide/protein identification. SEQUEST was set up to search the target-decoy UniProt Human Reviewed (v. March 2015) protein fasta database using trypsin for the enzyme and with the allowance of up to 2 missed cleavages, semi tryptic search, fixed modification of 57 Da for cysteines to account for carboxyamidomethylation and precursor mass tolerance of 50 ppm. Differential search included 226 Da on lysine for biotinylation (BioID samples), 16 Da for methionine oxidation, and 14, 28 and 42 Da on lysine for mono-, di- and tri- methylayion. The search results were viewed, sorted, filtered, and statically analyzed by using comprehensive proteomics data analysis software, Peptide/Protein prophet v.4.02 (ISB) (Nesvizhskii et al., 2003). The minimum trans-proteomic pipeline (TPP) probability score for proteins was set to 0.9 to assure very low error (less than FDR 2%) with good sensitivity. The differential spectral count analysis was done by QTools, an open source SBP in-house developed tool for automated differential peptide/protein spectral count analysis (Brill et al., 2009) and the protein prophet peptide report was utilized to report biotinylated peptides. The LC-MS/MS raw data were also submitted to Integrated Proteomics Pipelines (IP2) Version IP2 v.3 (Integrated Proteomics Applications, Inc.) with ProLuCID algorithm as the search program (Xu et al., 2006) for peptide/protein identification. ProLuCID search parameters were set up to search the UniProt Human Reviewed (v. March 2015) protein fasta database including reversed protein sequences using trypsin for enzyme with the allowance of up to 2 missed cleavages, semi tryptic search, fixed modification of 57 Da for cysteines to account for carboxyamidomethylation and precursor mass tolerance of 50 ppm. Differential search included 226 Da on lysine for biotinylation (for BioID samples), 16 Da for methionine oxidation, and 14, 28 and 42 Da on lysine for mono-, di- and tri- methylayion. The search results were viewed, sorted, filtered, and statically analyzed by using DTASelect for proteins to have protein FDR rate of less than 2.5% (Tabb et al., 2002). Differential label-free proteomics data analysis was done by IP2-Census, Protein Identification STAT COMPARE (Park et al., 2008) using two technical replicates. This result was a label-free quantification analysis, of duplicate technical data for each sample; using spectral count analysis with t test and Gene Ontology analysis (Robinson et al., 2004). 

###### Identification of true pulldown proteins based on mass spectrometry spectral counting data 

We discriminated true prey-bait interactions from false interactions in the Halotag and BioID pulldowns by using Significance Analysis of INTeractome (SAINT) method (Choi et al., 2011; Teo et al., 2014). Briefly, the SAINT method utilizes MS/MS spectral counting data and models true and false prey-bait interactions as separate Poisson distributions to obtain the probability of a true protein-protein interaction based on Bayesian statistical inference. The estimated probability provides a quantitative measure of the confidence of prey-bait interactions such that false interactions can be filtered out in a statistically-controlled manner. Upon applying the SAINT method to MS/MS spectral count data available from each pulldown experiment system, we identified 275 (out of 3 cases and 3 controls) and 1795 (3 cases and 3 controls) proteins as true METTL7B interactors from Halotag and BioID pulldowns, respectively, at Bayesian False Discovery Rate (BFDR) of 5%. 

###### Subcellular localization of METTL7B 

To characterize subcellular localization of the true METTL7B interactors, we performed fold-enrichment test for major subcellular compartments cataloged in the Human Protein Atlas database (Uhle´ n et al., 2015) and mammalian lipid droplet proteomes (Hodges and Wu, 2010). Human Protein Atlas provides genome-wide analysis of major subcellular localization information of human proteins based on immunofluorescent stained cells. It consists of 20 main subcellular compartments and 10,003 proteins (http://www. proteinatlas.org). To make the fold-enrichment test comparable across Human Protein Atlas and the mammalian lipid droplet proteome datasets, we merged the mammalian lipid droplet protein list to Human Protein Atlas dataset as a separate subcellular 

Neuron 110, 452–469.e1–e14, February 2, 2022 e12 

OPEN ACCESS 

Article 

###### **ll** 

localization category and used the entire Human Protein Atlas subcellular localization records uniformly as a null (background) set. We found that 73.8% (203/275) and 77.7% (1384/1795) of true METTL7B interactors from HaloTag and BioID pulldown experiments had matching HGNC gene symbols in Human Protein Atlas. Of the 152 mammalian cytoplasmic lipid proteins(Hodges and Wu, 2010), 80 proteins had matching HGNC gene symbols in the Human Protein Atlas. Twenty-three (HaloTag) and 37 (BioID) true METTL7B interactors were identified to be among 80 lipid droplet proteins in the Human Protein Atlas database. 

###### Validation of pulldown experiments 

We evaluated the performance of SAINT method by benchmarking the true METTL7B interactors against non-redundant physical BioGRID protein-protein interaction network (Stark et al., 2006). We computed the significance of interactions between proteins from the true METTL7B interactor set and the rest of the proteins (background set) in the protein-protein interaction (PPI) network by using binomial proportions test Z-score as follows (Abul-Husn et al., 2009): 



<!-- Start of picture text -->
p1=N1 � p2=N2<br>Z = f f i  f f i  f f i  f f i  f f i  f f i  f f i  f f i  f f i  f f i  f f i  f f i  f f i  f f i  f f i  f f i  f f i  f f i  f f i  f f i  f f i  f f i  f f i  f f i f (Eq. 1)<br>p pð1 � pÞ$ð1=N1 + 1=N2Þ<br><!-- End of picture text -->

###### where 

p1 : number of true METTL7B interactors among the adjacent PPI network neighbors of a given protein, p2: number of all the adjacent PPI network neighbors of a given protein, N1 : number of the true METTL7B interactors present in the PPI network, N2 : number of the all PPI network proteins, and 



<!-- Start of picture text -->
p = ðp1 + p2Þ=ðN1 + N2Þ:<br><!-- End of picture text -->

The Z-score thus provides an approximate quantitative measure of how significantly a given protein in the PPI network interacts with the true METTL7B interactors in the immediate neighborhood of the protein-protein interaction network compared to the background proteins in the protein-protein interaction network. We found that the true METTL7B interactors tend to interact much more significantly to each other than to the rest of proteins in the protein-protein interaction network (Wilcoxon rank sum test p value < 2e-16, data not shown). This indicates that the true METTL7B interactors are significantly clustered and proximal to each other in the proteinprotein interaction network as expected. 

###### KEGG pathway enrichment analysis 

Toward the assessment of KEGG pathway enrichment, only these 110 high-confidence METTL7B interacting proteins reported by both strategies, were submitted to the online software, i.e., DAVID Bioinformatics Resources 6.8 (Huang et al., 2009), with the selection of ‘‘Homo sapiens’’ as species background and ‘‘KEGG_PATHWAY’’ as the targeted functional term. 

###### Immunoblotting and silver stain 

###### Tissue sample preparation 

Tissue was lysed in PBS with 0.01% Tween-20 and protease inhibitor cocktail (P-2714, Sigma-Aldrich), and sonicated in two sessions (30 pulses at an output level of 3 using a Microson Ultrasonic Cell Disruptor [Misonix]) with 1-minute rest on ice between sessions. Samples were centrifuged at 14 000 g for 10 minutes at 4<sup>�</sup> C. Total protein concentrations were measured by the Bradford assay (#23246, Pierce). 

###### Immunoblotting 

Samples were mixed with NuPAGE LDS Loading Buffer (NP0007) supplemented with 50 mM DTT, incubated at 72<sup>�</sup> C for 10 minutes, and loaded on 4%–12% Bis-Tris gel (NP0321, Thermo Fisher Scientific). Proteins were transferred to a 0.2 mm PVDF membrane (#162-0218, Bio-Rad), blocked with 5% non-fat milk or BSA in 1% TBST buffer, and blotted with appropriate primary and secondary HRP-conjugated antibodies. The signal was developed with SuperSignal West Pico Plus Chemiluminescent Substrate (#34577, Pierce) and visualized on G:BOX Chemi XRQ (Syngene) system. 

###### Silver stain 

5% of HaloTag eluates were prepared as above and electrophoresed on 4%–12% Bis-Tris gel. Gel was processed using Silver Stain for Mass Spectrometry kit per manufacturer’s instructions (#24600, Pierce). 

###### SAM assay 

Custom made recombinant METTL7B was expressed in E. Coli ArcticExpress and purified from inclusion bodies by GenScript. Recombinant RTN3, RTN4, LRP1, and APP peptide were purchased directly from vendors. SAMfluoro Methyltransferase Assay (786-431, G-Biosciences) was performed per manufacturer’s instructions using �2 mg of METTL7B and �1 mg of substrate protein. Recombinant proteins were incubated with or without METTL7B in triplicate wells. Assay was performed at 37<sup>�</sup> C and resorufin fluorescence was measured on GloMax Multi Detection System (Promega) plate reader with an excitation wavelength of 530-540 nm and an emission wavelength of 585-595 nm. 

e13 Neuron 110, 452–469.e1–e14, February 2, 2022 

**ll** OPEN ACCESS 

###### Article 



###### RNA isolation and digital droplet PCR 

Total RNA was extracted from human and mouse brain tissue samples, or cultured cells, using RNAeasy Plus Mini Kit (#74134, QIAGEN) per manufacturer’s protocol. RNA concentrations and quality were determined using R6K ScreenTape (#5067-5576, Agilent) and TapeStation analyzer (Agilent). cDNA was synthesized from 1 mg of total RNA using SuperScript III First-Strand Synthesis kit (#18080051, Invitrogen) and random primers. Digital droplet PCR was performed using QX200 Droplet Digital PCR (Bio-Rad) and data was normalized to TBP expression. PCR amplification was performed using primer sets and probes listed in Table S6. 

###### snRNA-seq profiling of human Alzheimer’s disease brain middle temporal gyrus 

To understand the cellular heterogeneity and disease-associated cellular changes in human AD brain, we performed unbiased massively parallel snRNA-seq with post-mortem frozen human brain tissues of middle temporal gyrus (MTG), a brain cortical region strongly affected by AD. The collection and characteristics of the AD and neurologically intact control brain samples has been described previously (Kostylev et al., 2015; Kostylev et al., 2018). From 12 individuals with and without AD, we isolated brain nuclei by sucrose gradient ultracentrifugation, generated single nucleus libraries with 10x Chromium platform (10x Genomics), and sequenced on NovaSeq S4 sequencer (Illumina). We integrated snRNA-seq data of human brains from these 12 individuals of both AD (Braak Stage V/VI, n = 6) and age-matched normal controls (Ctrl, Braak Stage I/II, n = 6) by single nucleus analysis using Seurat (Stuart et al., 2019). After quality control filtering, we profiled and analyzed 64,845 single nucleus transcriptomes, clustered all the cells jointly across the 12 donors that include 6 females and 6 males, and identified and annotated the major cell types of the human brain by interrogating the expression patterns of known gene markers, including neurons (GRIN1), excitatory neurons (ExN, SLC17A7), inhibitory neurons (InN, GAD1), astrocytes (Astro, AQP4), microglia (Micro, ITGAM), oligodendrocytes (Oligo, MBP), oligodendrocyte precursor cells (OPC, PDGFRA), and endothelial cells (Endo, CLDN5). Full analysis and data will be reported elsewhere (L.Z. and S.M.S., unpublisheddata). 

###### QUANTIFICATION AND STATISTICAL ANALYSIS 

Differential gene expression tests, as well as the differential enrichment test of neuroblast markers, were carried out using the wilcox.test function implemented in R. This method does not require the assumption of normal distribution, which is appropriate for single cell data, that there is no consensus distribution model established. The related results are shown in Figures 2C, 3C, 4B, 4E, S2G, and S3B. The regression of gene expression with factors including time group, brain region, as well as the region-group interactions, were performed via the R package limma (Smyth et al., 2005). The results are shown in Figure 4C. The differential test of METTL7B expression in AD brains versus control brains was performed using two-tailed Fisher’s exact test (Figures S7C and S7D) 

In the proteomic data analysis, we identified true pulldown proteins via Significance Analysis of INTeractome (SAINT) (Choi et al., 2011), and benchmarked its acquisition using binomial proportions test detailed in a previous study (Abul-Husn et al., 2009). Gene ontology enrichment tests were performed using an online software, DAVID Bioinformatics Resources (Huang et al., 2009). 

Additional statistical tests were applied to test the significance of signal differences in certain biochemical assays using the following methods: differential gene expression tests in ddPCR were carried out using one-way ANOVA with post hoc Dunnett’s adjustment (Figures 6C and 6E); the signal differences in the SAM methyltransferase assay were tested using two-tailed t test (Figure 7F); 

Neuron 110, 452–469.e1–e14, February 2, 2022 e14 

###### Neuron, Volume 110 

###### Supplemental information 

###### Transcriptomic taxonomy and neurogenic 

trajectories of adult human, macaque, 

and pig hippocampal and entorhinal cells 

Daniel Franjic, Mario Skarica, Shaojie Ma, Jon I. Arellano, Andrew T.N. Tebbenkamp, Jinmyung Choi, Chuan Xu, Qian Li, Yury M. Morozov, David Andrijevic, Zvonimir Vrselja, Ana Spajic, Gabriel Santpere, Mingfeng Li, Shupei Zhang, Yang Liu, Joshua Spurrier, Le Zhang, Ivan Gudelj, Lucija Rapan, Hideyuki Takahashi, Anita Huttner, Rong Fan, Stephen M. Strittmatter, Andre M.M. Sousa, Pasko Rakic, and Nenad Sestan 



<!-- Start of picture text -->
A a a Ss B c Mh, D ZBTB20 SLCI7A7 GAD1 AQP4 PDGFRA<br>ape pees. = wv, ® s<br>3:|/9es weil —}— ° “s :<br>ee ie: os »<br>$o.cy s8297 fe ft cas we-% » Pat 2 Pa ”<br>44& 3 s9628 ee bt cat Ec MOBP PTPRCi CLDNS CEMIP-<br>3 r<br>a | _ oe— g . ,<br>5050 ane = * ¢ Expression<br>SS SESS Hs8282 $—}— lowen<br>am omnes Beam MMC<br>E F<br>. , ee<br>#UMIs(k)<br>—_—#Genesk) esl te autectrrenl dich coroce aeoibel sbeecrevteaosinon conte Dunc sutneny<br>appre a i ee. eet fer $8 t :<br>Seiad Mae 3 Bsisge. } ea R.. + Bee :<br>= —— Average Expression |(NNNNNINNIN Percent Expressed - 25 + 50 * 75 © 100<br>5 1012<br>g| ieee 2) Pid BE<br>—<br>& —z,<br>: a —<br>LAGI P EEE GLEE PEO EP EF EEE EE EESEEEEEE<br>Habib et al., 2017 (HIP) ‘Ayhan et al., 2021 (HIP)<br>Pearson correlation = Pearson correlation ===<br>2°82 28 8 ° 88 8 8<br><!-- End of picture text -->

**Figure S1 (related to Figure 1). Overview of data quality and preprocessing. (A)** Bar plot showing the number of cells in each donor (x-axis) with segments representing technical replicates (upper panel) and colors denoting subregions (bottom panel). 

**(B)** Violin plot showing the distribution of the number of UMIs and genes detected across donors. 

**(C)** Cell type proportions across regions with error bars representing standard error of mean. Although the overall percentages match the expected ratio of 3 to 1 ExN to InN (DeFelipe et al., 2002; Hodge et al., 2019), we found substantial variations in those proportions between different regions. 

**(D)** UMAP layout visualizing the expression of major cell type markers. 

**(E)** Violin plots displaying the distribution of the number of UMIs and genes across cell subtypes with box plots showing the median, 25th quantiles and 75th quantiles. 

**(F)** Dot plots showing the subtype markers. 

**(G)** Cell types defined in this dataset (y axis) matched to those previously defined in a published hippocampus dataset (Habib et al., 2017) (x axis), where subregions were not selectively dissected. 

**(H)** same as in F, but showing the comparison with the recently published hippocampus data (Ayhan et al., 2021). DG, dentate gyrus; Pyr ExN, pyramidal ExN; EC, entorhinal cortex; Sub, Subiculum. GC, granule cell; MC, mossy cell; Astro, astrocyte; OPC, oligodendrocyte precursor cell; COP, committed oligodendrocyte precursor cell; Oligo, oligodendrocyte; Micro, microglia; Macro, macrophage; Myeloid, myeloid cell; T, T cell; aEndo, arterial endothelial cell; Endo, endothelial cell; PC, pericyte; vSMC, venous smooth muscle cell; aSMC, arterial smooth muscle cell; VLMC, vascular and leptomeningeal cell. 



<!-- Start of picture text -->
Sample size (k) PDGFRA IP e $<br>46170Hseie1| ha42 |I2 =3: GENE $ S88$ en 8H<br>44 pose OPC @ + 6 en |<br>xseas1[ 73} Ao eye OPC a 6c<br>nsezs7|_51_vs8628| || SS eyeOpe 8 i<br>— 50) =. ys: 8 nip os | i<br>wz e niP gi Gt H<br>rwes| er fF] E OPC ee 6 +<br>pat 14 wee Human \ ecOPC@ + ee eee<br>omeoxs[_0.25 | I=~on~ i Macaquesalad ohized mmm |§SS ccSoPSP CMTME KGe EE apse”!FHFt<br>JwenieMouse yeungecutSeuratous integrationHumanéPa Human &NecIHe enthuse youngaaitoiseHarmony HumanIntegration &Pa Hunan i a<br>zh = z , & Macoqe A 3 2.4<br>& tunes A<br>Mabapa  otha € r » =@ Macaque g Sie<br>} E H ae<br>§ $2388<br>5 aso owe $88ig”  938898Macaque Human ay<br>ect OF<br>' necNB fosFF, i Maca<br>3 of vs Pig8 Po<br>re é r jYi ~ ecc oa4 Bi[i Mouse Mouseve Maconue<br>fo} ‘ Astro iC‘usterNB GC<br>Major celltype markers __ ConservedniPC markers Conserved NB markers —— tits ype<br>pa = ai SGGSEEESES==seS=SSRSRSReeneneeeees =" ena cecons<br>i:Pyacesdeeer thas Linas Sos toneanagtit {teeee LiLeeeees (CTT trt eeeeeeee | eee oe<br>eee SoH. Steet +. stots oS<br>POOLS LE LESTGY PCE EI OPO GAS S0 cueres rumen _{andombackgroundsempled cot<br>‘pst ype2_Tpe2_ Tone Cy<br>Marrvar dasstcaton| | Stumenniponef_+tae S-RT- T+ T -_] ise<br>H oS<br>Mouse Pig Macaque Human uals<br>* TOP2A*CENPF*SMC4*MKI67°EZH2*NUSAP1"CENPE® (coexpress >= 4 genes) Rew<br>32 . . poarna<br>B™jhBole tetof ESvate Pa soy as Rarer eres signaee f<br>Bs 4 PROX1'DCX'CALB2‘DPYSL3" Tere<br>Fx . po<br>z°ol thas. se 45 . argere. cainey ¢ . Paoom<br>eeeyyaSwagsRP CEOFPELPLIGRELEPEGILREES ——LEPGIOBALNOFPELLEOM GEES —PSPSp OEPEFRLSeo Drs nUMis MO Mt m2 23<br>Species Human adutt DG Human fetal OG Major cell type markers: Fetal human nlPC markers Fetal human NB markers<br>% . « peta OUST EDaSsEEsecarseeeeeeee —<br>he iM ie FA iz Seserrsssenceeseeeces wt;<br>« F 3| ses 5 u<br>‘ . 3) Fas Soeeeaeeecnernaneennceennenane<br>Iies =<br>=|" me<br>Human Astro @niPC | seats]<br>@ Human AdultFetal @RGL eccNB PEERecere RTTNP OPSeries?ORy<br><!-- End of picture text -->

###### **Figure S2 (related to Figure 2). Cross-species comparison of hippocampal molecular taxonomy.** 

**(A)** Donor ages and sample sizes. Donors are shown on the y-axis and technical replicates are represented by bar segments. 

**(B)** The integration was sensitive enough to identify the cycling oligodendrocyte precursor cells (cyc OPCs), which were close to nIPC domain but marked by a oligodendrocyte precursor marker _PDGFRA_ . 

- **(C)** Expression of selective OPC, cell cycle markers, as well as _DCX_ and _PROX1_ , in the granule cell lineage and OPC cells. 

**(D)** Pair-wise integration of astrocytes and granule cell lineage between human and each of the other species using Seurat (left) and Harmony (right). The nIPC and neuroblast domains are outlined. 

**(E)** Scaled average expression of markers across species with rows representing genes and columns denoting cell types. 

**(F)** Similarity of cluster markers measured by the proportion of shared markers. 

**(G)** Expression of species-conserved nIPC and neuroblast markers. Top panel: marker categories. Middle dot plot: expression of the conserved markers across species. Middle heatmap: expression of the markers in the human nIPC and neuroblast. Bottom panel: classification of the markers based on their expression in human neurogenic cells and background granule cells. 

**(H)** Co-expression of type 1 markers identified in panel G across species. 

**(I)** Integration of human and mouse astrocytes and the granule cell lineage along with previously removed human DG doublets. 

**(J)** Expression of major cell type markers and several key neuroblast markers in the human cells outlined in panel I as well as some randomly sampled cells from other cell types. The human neuroblast cell was put on the left for reference. 

**(K)** Integration of adult human DG data and fetal human DG data (Zhong et al., 2020). **(L)** Top panel: categories of fetal human markers. Middle panel: expression of these markers in fetal and adult humans. Bottom heatmap: expression of the markers in human with the identified human nIPC and neuroblast arranged on the top for positive controls. 



<!-- Start of picture text -->
A 38) Bulk+tissuefaa 5 1 DCX6 expression7 188 B Markertooraw | NS enrichmenthumanMS ns datans. in © 80. resonpessimistve DCXexpressionImmune in pig<br>X » ss Vas |<br>a0 8 Dox. rans Astro Mca = |<br>Bas: 3a rumenexe $0SUNN Maen P2) ove cass &<br>\ Zo logaverge ray ae. 2<br>E = F<br>5 =<br>a aay ¥ WBN | lrateliater | = +nt<br>6 8 0 2 4% attenJ ae. CEPL PNEELLILEKSLG IFELRESL? lbrary-size normalized _—<br>PrescadBedeetpmenran neaca fextpa)” tttones pan Bonin tn B76 expression 0008 10 tamaDnaS<br>Human Human<br>D y D1 Dex D2 ocx) N ct Jo ce<br>Obs L a Gel { 5 ~<br>, {<br>sy LZ “ iae| 7 ~<br>q‘ a m3 se— DSke ocx ipaEc Ah ee ©6 "ocx» os Pp ‘Merge+ Hus” Px ius<br>x ‘ ~~ “ | ML ~<br>Ss, CAR cA3 . Ee<br>E DCX. F \ DCX G pcx H PSA-NCAM. Q Merge+<br>PmAe > eee ee 3 ~ ect : 2 ~2<br>oo Amygdala | Hilus Z DG ML. Bikis Sub ML<br>Macaque Pig Macaque<br>! PMI 30 min PMI 16 hr [PPR kc ne Tae alothe Merge+<br>t SBA see OE et| c<br>cet cet AaPikeOs waletals ”Sal os3<br>sptth 5 4 ve) ED<br>Ss Cluster LPAR1 MOBP Oligo marker AUROC _ Doublet scores<br>eq eS *<br>Expression or scores  _——<br>low high<br><!-- End of picture text -->

**Figure S3 (related to Figures 3). Cross-species comparison of the** **_DCX_ expression. (A)** Line plots visualizing the expression pattern of _DCX_ along the predicted developmental time (Li et al., 2018; Zhu et al., 2018). Dashed lines represent the segregation of nine developmental stages described previously (Li et al., 2018). 

**(B)** Enrichment of different sets of neuroblast markers in _DCX_ + compared to _DCX_ - cells in the raw human data prior to down-sampling. Significance was tested using one-tailed Wilcoxon rank sum test (ns: not significant). **(C)** Left: Expression ratio and library size normalized expression of _DCX_ in pig hippocampus at 30 mins, 1 hour and 7 hours postmortem interval (PMI). Right: UMAP showing normalized expression of _DCX_ in pig hippocampus across postmortem intervals. **(D)** Panoramic view of the human hippocampus immunolabeled for DCX (DCX-IL) indicating the location of panels D1-D3. D1, DCX-IL dentate gyrus illustrating the lightly labeled cells (arrow) occasionally found around the granule cell layer (GCL). D2, high magnification of the EC layer 2 showing cells clearly immunolabeled by DCX; ghostly, lightly stained cells with pyramidal morphology are marked with asterisks. D3, Lightly DCX-IL cell (arrow) in the stratum oriens of CA3. D3’, Same cell (arrow) in the context of other lightly labeled cells in CA3, suggesting possible background staining. 

**(E)** DCX-IL reveals numerous clearly immunoreactive cells in the human amygdala. **(F-G)** examples of lightly DCX labeled cells typically located in the hilus, putative SGZ and molecular layer of the DG (arrows). 

**(H)** PSA-NCAM in the human hippocampus labels numerous cells, especially in the hilus of the DG, revealing lack of specificity to label neuroblasts or immature neurons. **(I-L)** Effects of PMI on DCX immunolabeling. I, J, DCX-IL cells in the GCL of rhesus macaque after 30 minutes and 16 hours PMI. K, L, DCX-IL cells in the GCL of domestic pig after 15 and 24 hours PMI. Reduced number of DCX-IL cells and increase in dendritic varicosities were observed with increased PMIs, but a sizeable number of cells could be detected. Pig showed occasional cells labeled in the molecular layer and a more immature, less consolidated granule cell layer and numerous cells immunolabeled for DCX in the subgranular zone (SGZ) but also in the hilus, as expected by the young age and the relatively protracted DG development in pigs, as previously described (Guidi et al., 2011). 

**(M-O)** Examples of DCX-IL in the GCL and hilar region of the human. 

**(P-R)** Immunofluorescence labeling of DCX and GAD1 in the hippocampus of human (P, Q) and rhesus macaque (R). Notice colocalization of DCX and GAD1 in one cell (arrow) located in the molecular layer (ML) of the DG of the human (P) and in one cell (arrow) in the molecular layer of the subiculum (Sub ML) of the rhesus (R). Panel Q illustrates a DCX-IL cell located in the Sub ML in the human immunonegative for GAD1. Scale bar represents 2.2 mm in D, 500 μm in D1, 40 μm in D2, 330 μm in D3, 70 μm in D3’, 450 μm in E, 800 μm in F, 45 μm in G, 80 μm in H, 50 μm in I and J, 35 μm in K, 50 μm in L, 40 μm in M, 50 μm in N, 35 μm in O, P, 25 μm in Q and 30 μm in R. 

**(S)** From left to right: UMAP visualizing the clusters identified in Ayhan et al., 2021, expression of _LPAR1_ and _MOBP_ (an oligodendrocyte marker), AUC scores of the top 50 oligodendrocyte markers and the doublet scores. The outlined cell populations represent the “Gra.Neu.5” cluster, which suggested to be a neural progenitor cluster by the original study. 



<!-- Start of picture text -->
A<br>HIP markers EC markers MTG markers PFC markers<br>is eed ba ae seo ee ea ae eee eg ——<br>> $2 ee See ESET eee eee EEE iarora sete i See ey<br>Ege ee BPeee ey ae= a ee Meee<br>aapeSee Pee ea,ae  ariesee0 SeeioSoepe e Doesne heSgSatee e i:e e :oem eees oiSiteoi ASceeope eoSe e<br>Be epee ES ree sss ees ct Bet yee Be =) Fas<br>HOSS eS es Spa eae a A ee<br>L2 L6L2 L6 L2 6 L2 L6L2 L6 L2 6 L2 L6L2 L6 L2 6 L2 L6L2 L6 L2 6<br>scaled average expression BH 8 g& a<br>1. HIP EC MTG PFC<br>B<br>HIP EC MTG PFC<br>75.<br>°<br>3<br>Boo<br>85<br>25.<br>0.<br>“eC MCCC A TD4SUB i127SSCS AP'S<br>[up layer markers [J deep layer marker<br>c<br>HIP EC MTG PFC<br>g o o peugorent y a<br>E ncourntago oer ras ccwnehun % eerie eS<br>50.2 irermonnogg er“ Somos: | lecusneusnosf easton Rese ager egsregrtSowe —Pa<br>So. ye Secret h Sagem re Fate,a2, a ate<br>0.0 0.1 0.2 03 0.0 0.1 02 0.3 0.0 0.1 0.2 03 0.0 04 0.2 03<br>AVG EXP of IT markers<br>D<br>Roe || aes Ds cal cA2-4 Sub EC MTG PFC<br>como ee 5 : : j e p<br>ge. &€5 &€> &&* &&* oe &e*rn<br>cA 4712 1733 CR eC<br>y ‘<br>ge te et Xe oe<br>, Y . e<br>028 7051 Average Expression aaa % expressed + 25 © 50 © 75<br><!-- End of picture text -->

###### **Figure S4 (related to Figure 5). Transcriptome comparison of ExN between hippocampus, EC and neocortex.** 

**(A)** Heatmap depicting the expression of marker genes from a certain region (rows) across subtypes (columns) of all the four regions: HIP, EC, MTG and PFC. The relative expression enrichment of hippocampal marker genes in deep layers of EC, MTG and PFC, and the upper layer divergence between EC and neocortex are outlined. **(B)** Bar plots denoting the percentages of neocortical upper- (lightgrey) and deep- (black) layer marker genes that were expressed in each subtype of HIP, EC, MTG, and PFC. **(C)** Scatter plots showing the average expression of intratelencephalic (IT) neuron markers (x axis) versus that of non-IT markers (y axis) in each subtype of HIP, EC, MTG and PFC. 

**(D)** Left panel: table summarizing the number of cells of each astrocyte subtype across all subregions. Dot plots visualizing the expression of general astrocyte marker ( _AQP4_ ), interlaminar ( _GFAP_ , _ID3_ , _WDR49_ ) and protoplasmic astrocyte markers ( _CHRDL1_ , _GRM3_ ) across all the regions surveyed. 



<!-- Start of picture text -->
A B<br>a@-METTL7B B-galactosidase (LacZ) METTL7B<br>Cone Mette Cpe ToS Rhesus macaque (RM) M1C (RM) EC (RM)<br><= 4<br>4 eZ — 3 x , 1 mat<br>- a F essdamitl ihciaiaellata Sl ; st<br>Cc D F “=. log2(RPKM#1)<br>METTL7B METTL7B, in Human e Human<br>25 P<0.0001 DFC. Mic sic VIC EC $<br>aay if if<br>S20 oh) lace! e<br>&5 oan: apei | aay na7 ar<br>: | ie | O<br>Eos LeAt 4 Pare ce<br>0.0 Lisp Sas sme|><br>©. OOO LUg0 OKO Pe tact Sonsie|<br>PPESFLEE PS OW ig wae Eel<br>Adult human neocortical areas Sra 2 Ry Beale<br>E ee<br>METTL7B S|Gl] BeaseRe Rat<br>4 se 1) Eile<br>i ‘Oy og? BB Ear<br>Se a 68 a eal See<br>= a z= or<br>F er] q 2@ ti at<br>e2 i Fy cere<br>g gu Eek<br>3 ° 23 see<br>° 24] 0<br>pat ae Bae ab, 22 8 =<br>z 3 ES<br>fie cin tie ties ie tat eae cae cae oot eo eee eae sonst |2<br><!-- End of picture text -->

**Figure S5 (related to Figure 6).** **_METTL7B_ is expressed in human and macaque brain but not mouse and pig brain.** 

**(A)** Immunostaining of Mettl7b protein and lacZ expression in brain and liver. No expression was observed in the adult mouse brain. Scale bars: brain = 100 m; liver = 50 m. CV = central vein. 

**(B)** METTL7B immunolabeling of hippocampus, primate motor cortex and EC in rhesus macaque brains. Note labeling of hippocampal neurons, Betz cells, and pyramidal neurons in EC. Scale bars = 100 m; inset = 50 m. 

**(C)** RNA-seq expression of _METTL7B_ in human neocortex. One-way ANOVA with posthoc Dunnett’s adjustment, all groups n=6, except MFC n=5. Data are means  SEM. **(D)** Prominent immunolabeling of layer 5B (L5B) pyramidal neurons (arrowheads), including Betz and Meynert cells in M1C and V1C, respectively. Scale bars = 150 m; insets = 50 m. 

**(E)** RNA-seq expression of _METTL7B_ homologs in human, chimpanzee, and rhesus macaque brain regions (Sousa et al., 2017). 

**(F)** RNA-seq expression of _METTL7B_ in the brain (forebrain/cerebrum) of multiple species at different developmental stages. Expression data was obtained from Cardoso-Moreira et al. 2019. AMY, amygdala; A1C, primary auditory cortex; CBC, cerebellar cortex; DFC, dorsolateral prefrontal cortex (aka DLPFC); EC, entorhinal cortex; IPC, posterior inferior parietal cortex; ITC, inferior temporal cortex M1C, primary motor cortex; MD, mediodorsal nucleus of the thalamus; MFC, medial prefrontal cortex; OFC, orbital prefrontal cortex; S1C, primary somatosensory cortex; STC, superior temporal cortex; STR, striatum; V1C, primary visual cortex; VFC, ventrolateral prefrontal cortex. 



<!-- Start of picture text -->
B gs=2s=-> 57] re @.9‘ toms\+§$§ CBD +7—=  -<voO™*os tomsims:_et5| verernbs I Genetic informationKEGGprocessing pathwayti) [| Organismal enrichmentchr  systems<br>a) er Cc BiBl Humansetavoism diseases Hi CelularEnvironmental processesint processing<br>190 é Top 20 KEGG pathways<br>«| Poteesone |<br>ae Protcin processing n ER |<br>$3 i Spiceosone |<br>ek es 8 Uniquitn medated pcteo}sis |<br>fe $F & peqeedpestady|<br>¢ *£ g Alzheimers disease |<br>Tete Bate‘ Epstein-BarrHuningtonsvius infectiondisease ||J<br>D E Non-aloholfatyWer disease (NAFLD) |[a<br>a] momancasigg Endonetta cancer |<br>2 MoranteEe Bladder cancer |<br>BolesPe asens soon i Cente carbon metabotemProstatein cancercancer ||J<br>ee J |maven Pathogen Eschercha cot infecion |a<br>1... H eam ey : iors |a<br>a neg ween cme Boi _= b | CardiacOxidativemusclephosphoryitiocontractio n |<br>Hi, sm saem 7 = Fox0 signalingPhagoeone patway |<br>5 Na pe TIAA DSSE ; Z score<br>| sree ALLL I MLL ED AS PE<br>T 4 7 H T LALO(fo GSTo SYGOSS<br>G 7” @@ Loven Stepavsn L<br>° = ves simian ——<br>™<br>2 on = = >. 7S& Westensrepavinpes ne KEGG pathway enrichment<br>3 ED + HU an i Celular processes Environmental<br>en | Ill Geneticint. processing fill Organismal systemsinf. processing<br>‘| a;<br>‘.a H Li Top 20 KEGG pathways<br>2<br>25 3 < Regulationof actin cytoskeletonEncoosis ||<br>‘ Fi Focal adhesion |<br>i é Adreres juncton |<br>éF &€ § 2 SNARE interac. in vesic. tans, |[i<br>ie é Protein processing in ER |<br>£ & RNA transport |<br>J g g K Bacterial invasion of epi,risecols ||TTaT<br>ooo Central carbon met. n cancer |A<br>. 2 | momnaraman ae Endometrial cancer |<br>. (2 ee sox Poa an Proeoghcansin cancer |<br>a iy ae F-a0m0 Tmt saan Pathogenic<br>£ of83 ms gs Pcs ws Ecolshigelosisinfection ||a<br>ays é re Cone |<br>BO er Tine endef 3 ll ] £8 signaling pathway<br>| = ° = Synaptic vesicle cycle<br>Le ves ere | Fe y Remediated phagocytosis<br>H aS te ; Neurotrophin signaling pathway<br>3 ie t aa PP Ph? Py Insulin signaling pathway<br>BE: pa VELILELEELE<br>3 3 z 3 J GLP MEO 0 6 10 (15<br><!-- End of picture text -->

###### **<mark>Figure S6 (related to Figure 7). KEGG pathway enrichment of METTL7B interacting proteins.</mark>** 

**<mark>(A)</mark>** <mark>Schematic of HaloTag (HT) pulldown design.</mark> 

**<mark>(B)</mark>** <mark>Immunoblot validation of HT proteins and silver stain of pulldown eluates showing more proteins captured in METTL7B-HT sample.</mark> 

**<mark>(C)</mark>** <mark>Immunofluorescence staining showing that METTL7B fusion protein (TMR-Direct) colocalizes with CALNEXIN and ADFP, markers of the ER and LD, respectively (Turro et al., 2006). Scale bars = 10 µm</mark> 

**<mark>(D)</mark>** <mark>SAINT analysis distinguishes true METTL7B interactors (red) from false ones (blue) based on MS spectral counts. The figure shows the average spectral counts in 3 test experiments (x axis) and 3 control experiments for all detected proteins. The inset clarifies separation between true METTL7B interactors (red curve) and the false ones (blue curve) in terms of spectral count distribution.</mark> 

**<mark>(E)</mark>** <mark>Fold-enrichment test for major subcellular compartments cataloged in Human Protein Atlas database (Uhlen et al., 2015) and mammalian cytoplasmic lipid droplet proteomes (Hodges and Wu, 2010). The inset shows subcellular composition (%) of LD associated proteins. ***P<0.001.</mark> 

**<mark>(F)</mark>** <mark>KEGG pathway enrichment analysis showing molecular pathways involving true interactors are associated with three neurodegenerative diseases: Alzheimer’s, Parkinson’s, and Huntington’s disease.</mark> 

**<mark>(G)</mark>** <mark>Schematic of BioID pulldown experimental design.</mark> 

**<mark>(H)</mark>** <mark>Immunoblot validation of BioID proteins (a-BirA) and pulldown efficiency (STREPTAVIDIN-HRP) after supplementing cell culture media with 50 µM biotin for 24 hours.</mark> 

**<mark>(I)</mark>** <mark>METTL7B-expressing cells exhibit vast biotinylation of endogenous proteins (STREPTAVIDIN) which co-localize with CALNEXIN and ADFP, ER and LD markers, respectively. Scale bars = 10 µm</mark> 

**<mark>(J)</mark>** <mark>SAINT analysis distinguishes true METTL7B interactors (red) from false ones (blue) based on MS spectral counts. The figure shows the average spectral counts in 3 test experiments (x axis) and 3 control experiments for all detected proteins. The inset clarifies separation between true METTL7B interactors (red curve) and the false ones (blue curve) in terms of spectral count distribution.</mark> 

**<mark>(K)</mark>** <mark>Fold-enrichment test for major subcellular compartments cataloged in Human Protein Atlas database (Uhlen et al., 2015) and mammalian cytoplasmic lipid droplet proteomes (Hodges and Wu, 2010). The inset shows subcellular composition (%) of LD associated proteins. ***P<0.001, **P<0.01.</mark> 

**<mark>(L)</mark>** <mark>KEGG pathway enrichment analysis.</mark> 



<!-- Start of picture text -->
A : : :<br>METTL7B @® * GO °° @- @: ; J i ><br>RTN3‘APP.oy: ee: |} cccvccccveccvcccccccccccccccceus Gy coccvevcvcccccscvcvocccoce G cocovscveccvvcccces<br>RTN4NAE1yy:. 0000 YoYo} € ovcvccccvcccvericcccccccccvcccovecccvccvevccvvecicccccvcccccccooue &y&y ceccvciccvcccccvcvcccccvc[s coccvcvvccccccvvcccvcooves G&Gy cvevvvcvecccvoceccecovcvveccccceecccce<br>LRP1 , ” PE sessscecseesrsoovevsvevessveves eecessspeeshesnescenecnson Ws seers enenn econ ee!<br>APBB1 b:2B BPP 2° DIRDIE 82202922rrr y vy era1222esrravinevevevveeveveves 7vesevssvveveveves &y& 099000)v99990'99999999399999900009 299999999999By 92999929992929 99 9 3999999999999qy 9990999 000008<br>CALM1 ey: gy: lececveveccccvesiovcccccccccccooes & coccesivovcvecccceceoucoeesGy ovseovevecvevecooes<br>ADAMIT 9 p> tary [ep aseesesa rae enveveess 2000020000 G9 09222010999200999 0990932209 My a2z22 0992020099000<br>ATPSFIBITPR1CYCS WMW'4>. por| preOY Drgivrrvrrsrsra02Qs22> '00 2052 0222202229200vr00e 00290999999rvvicccccccccccccoves0sevvvvveevevvee 0909 9000 Bg&G evecccvevcccvvvevecevevsesveeweeis299999999922922209292 9999999999999299 2999929 0&Oy 229990929999cveens19922229999sarevevvevves 9929928 000909<br>PDIA3ATF6 405453:. PQQ pee rrriecpeeaeareverescecccrscccceccusrar r rs rer rr reevewsvevevsveees gpRy 0000000239cecaresesupeccecipessect9299 092929292203er BymestcegeccinessorrVEE dD Ida I—I000000ee<br>LEERYSEEphe  ONEPOSeOR  SGOLEeaEEPoeLENGEee”gee<br>a<br>HIP. EC MTG PFC<br>@ vettt7B coexpression [ij other genes no expression<br>B<br>Mayo.TC ROSMAP.PFC MSSM.FP_ MSSM.IFG MSSM.STG MSSM.PHG<br>Be,> ns aesS ns. g2 | a0ns. Be)S sauns. Bo]® 2 ce,ns 233| joyns.<br>3 B? 3? 3 a, Be<br>558 5,3 5,3 513 58 5Bi<br>2 2 @ 2 2 2<br>ge3 cyg goo cyg goo z© 0.<br>Bs q & ; § 5 A Ba : 5 :<br>=o. =. =o = = =<br>Ctrl Asym AD Ctrl Asym AD Ctrl Asym AD Ctrl Asym AD Ctrl Asym AD Ctrl Asym AD<br>c<br>METTL7B expression comparison between AD and Ctrl samples<br>fo Ctrl - log10(p) In<br>Ee | AD 0 2 4 6<br>oto .<br>>| ggezseegesgeo3eso y, d 0020+ @c@s<br>HoGGRGSSSSSZ00sa © expresse<br>Ctrl<br>Q | ao<br>“| geSeseerserczesBeeSo cucu SESS SSSSSe222 25222585 98855858888SCE S Sff2@f@2O00ossoossssinSSE FRFZC AA LLILSIOSSOSSS 59S ETE<br>D<br>CA3 Ctrl CA3 AD CAI Ctrl CA1 AD ECCTES ECAR ai,<br>o i Py SeeWee 5 ‘ne ; * ‘ge: oy %<br>a *, by é gen Dg a<br>E | iy ) A) . ees ’<br>tae Ag #<br>2 weal we . & i i ‘ 4<br>* BO .<br>ae<br>( j<br><!-- End of picture text -->

**Figure S7 (related to Figure 7).** **_METTL7B_ expression in control and Alzheimer’s disease brains.** 

**(A)** Pie charts showing the percent of cells expressing _METTL7B_ but not certain _METTL7B_ interactor (red), the percent of cells expressing each of the _METTL7B_ interactors but not _METTL7B_ (green), as well as the percent of cells co-expressing _METTL7B_ and certain interactor (yellow) out of all cells within the subtypes of HIP, EC, MTG and PFC. Each row represents a gene and each column denotes a subtype. **(B)** _METTL7B_ expression from bulk tissue RNA-seq of control (Ctrl), asymptomatic AD (Asym), and AD from several brain regions. TC, temporal cortex; PFC, prefrontal cortex; FP, frontal pole; IFG, inferior frontal gyrus; STG, superior temporal gyrus; PHG, parahippocampal gyrus. Data analyzed from Swarup Lab (http://swaruplab.bio.uci.edu:3838/bulkRNA/). 

**(C)** Expression of _METTL7B_ across cell types from Ctrl and AD brains. The sizes of dots represent the expression ratio of METTL7B and the color gradients represent significance of METTL7B enriched in AD subtypes (measured by Fisher's exact test, two-sided). All dots with p value smaller than 0.05 are colored in red gradients. Top: prefrontal cortex (Mathys et al., 2019). Bottom: middle temporal cortex ( **STAR Methods** ). 

( **D)** Immunostaining of METTL7B in CA3, CA1 and EC in both control and AD brains. Scale bar is 60 µm for all panels. Astro, astrocyte; OPC, oligodendrocyte progenitor cell; Oligo, oligodendrocyte; Micro, microglia; Endo, endothelial cell; PC, pericyte. 


