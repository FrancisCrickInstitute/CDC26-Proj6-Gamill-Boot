<!-- source: s41467-025-58585-w.pdf; backend: pymupdf4llm; pages: all -->
# s41467-025-58585-w



Article 

https://doi.org/10.1038/s41467-025-58585-w 

# GRAMD1B is a regulator of lipid homeostasis, autophagic flux and phosphorylated tau 

|Received: 28 February 2025<br>Accepted: 26 March 2025|Diana Acosta Ingram<sup>1</sup>, Emir Turkes<sup>2</sup>, Tae Yeon Kim<sup>1,3</sup>, Sheeny Vo<sup>1</sup>,<br>Nicholas Sweeney<sup>1</sup>, Marie-Amandine Bonte<sup>1</sup>, Ryan Rutherford<sup>4</sup>,<br>Dominic L. Julian<br>4, Meixia Pan5, Jacob Marsh6, Andrea R. Argouarch7, Min Wu1,|
|---|---|
|Check for updates|Douglas W. Scharre<sup>8</sup>, Erica H. Bell<sup>8</sup>, Lawrence S. Honig<br>9, Jean Paul Vonsattel9,<br>Geidy E. Serrano<sup>10</sup>, Thomas G. Beach<sup>10</sup>, Celeste M. Karch<br>6, Aimee W. Kao<br>7,<br>Mark E. Hester<br>4, Xianlin Han<br>5,11& Hongjun Fu<br>1,12|



Lipid dyshomeostasis and tau pathology are present in frontotemporal lobar degeneration (FTLD) and Alzheimer’s disease (AD). However, the relationship between lipid dyshomeostasis and tau pathology remains unclear. We report that GRAM Domain Containing 1B (GRAMD1B), a nonvesicular cholesterol transporter, is increased in excitatory neurons of human neural organoids (HNOs) with the MAPT R406W mutation. Human FTLD, AD cases, and PS19 tau mice also have increased GRAMD1B expression. We show that overexpression of GRAMD1B increases levels of free cholesterol, lipid droplets, and impairs autophagy flux. Modulating GRAMD1B in iPSC-derived neurons also alters key autophagy-related components such as PI3K, phospho-AKT, and p62, as well as phosphorylated tau, and CDK5R1. Blocking GRAMD1B function decreases free cholesterol and lipid droplets. Knocking down GRAMD1B additionally reduces phosphorylated tau, and CDK5R1 expression. Our findings elucidate the role of GRAMD1B in the nervous system and highlight its relevance to FTLD and AD. 

MAPT mutations such as MAPT R406W can cause familial frontotemporal lobar degeneration with tau (FTLD-tau)<sup>1–3</sup> . Human neural organoids (HNOs) generated from human induced pluripotent stem cells (hiPSCs) of patients with MAPT mutations provide a complex in vitro model which also exhibits transcriptional changes that are relevant to neurodegeneration<sup>4,5</sup> . Importantly, cholesterol dysregulation<sup>6–9</sup> and lipid dyshomeostasis<sup>8,10–15</sup> have been identified in several neurodegenerative diseases. Genetic studies show thatmany of the genes which have risk alleles for AD involve cholesterol/lipid 

systems<sup>16,17</sup> . Using several experimental models, it has been shown that increased cholesterol levels are present in tandem with neuronal dysfunction and tau aggregation<sup>4,5,18–25</sup> . However, it is not fully understood how cholesterol changes may mediate tau pathology. Although several studies suggest a relationship between tau, post-translational modifications, and changes in cholesterol<sup>4,18,26–29</sup> , most studies focus on astrocyte and microglia populations, given their primary role in cholesterol biosynthesis. Nonetheless, neurons are capable of cholesterol biosynthesis<sup>30</sup> , and cholesterol transport in neurons is largely 

> 1Department of Neuroscience, College of Medicine, The Ohio State University, Columbus, OH, USA. 2UK Dementia Research Institute, UCL Queen Square Institute of Neurology, London, UK.<sup>3</sup> Biomedical Sciences Graduate Program, College of Medicine, The Ohio State University, Columbus, OH, USA.<sup>4</sup> The Steve and Cindy Rasmussen Institute for Genomic Medicine, Abigail Wexner Research Institute at Nationwide Children’s Hospital, Columbus, OH, USA.<sup>5</sup> Barshop Institute for Longevity and Aging Studies, University of Texas Health Science Center at San Antonio, San Antonio, TX, USA.<sup>6</sup> Department of Psychiatry, Washington University School of Medicine, St. Louis, MO, USA.<sup>7</sup> Department of Neurology, University of California, San Francisco, CA, USA.<sup>8</sup> Department of Neurology, College of Medicine, The Ohio State University, Columbus, OH, USA.<sup>9</sup> Department of Neurology, Columbia University Irving Medical Center, New York, NY, USA.<sup>10</sup> Banner Sun Health Research Institute, Sun City, AZ, USA.<sup>11</sup> Department of Medicine, University of Texas Health Science Center at San Antonio, San Antonio, TX, USA.<sup>12</sup> Chronic Brain Injury Program, The Ohio State University, Columbus, OH, USA. e-mail: Hongjun.Fu@osumc.edu 

Nature Communications |  (2025) 16:3312 

1 

Article 

https://doi.org/10.1038/s41467-025-58585-w 

unexplored. Excitatory neurons (EX) are vulnerable cell populations in FTLD-tau, AD, and other tauopathies<sup>31–33</sup> . Therefore, there is a need to better understand the connection between changes in cholesterol, cholesterol transport, and tau pathology in the most vulnerable cell types in AD and FTLD-tau, EX neurons, to elucidate underlying disease mechanisms of neurodegeneration and develop therapeutic strategies. 

Lipid droplets which are primarily composed of neutral lipid populations such as cholesteryl esters (CE), have been identified at early stages of neurodegenerative diseases<sup>10</sup> . In induced pluripotent stem cell (iPSC)-derived AD neurons, neuronal CE has been linked to driving phospho-tau (ptau) accumulation<sup>18</sup> . In an AD-mouse model, genetic inhibition of CE by acetyl-CoA acetyltransferase 1 (ACAT1) reduces tauopathy<sup>34</sup> . In addition, statins, which can lower cholesterol in some reports, has been shown to reduce tau pathology in animal models of tauopathy<sup>19</sup> and in cerebrospinal fluid (CSF) from AD patients<sup>20</sup> . Interestingly, neurons in tauopathy have been found to accumulate lipid droplets and release excess unsaturated lipids, which can be taken up by microglia and result in a pro-inflammatory response and impaired phagocytosis<sup>25</sup> . These data suggest that CE dysregulation could be an upstream driver of tau pathology and that processes which mediate neuronal CE levels may be a therapeutic target to prevent aberrant ptau accumulation in AD and potentially other tauopathies. However, the mechanism in which CE dysregulation occurs in diseases such as FTLD and AD, is still under investigation. 

Studies suggest the dyshomeostasis of lipid transport<sup>35,36</sup> and/or the dysfunction of autophagy may play a role in CE dysregulation<sup>37,38</sup> . Importantly, an evolutionarily conserved family of lipid transfer proteins (e.g., Aster proteins encoded by GRAMD1A, GRAMD1B, and GRAMD1C) play a role in the rapid and selective delivery of lipids via nonvesicular transport in response to high cell membrane cholesterol<sup>39</sup> . Aster proteins, such as GRAMD1B, act at contact sites formed between the endoplasmic reticulum and the plasma membrane without membrane fusion<sup>40,41</sup> . Previous publications focus on the important role of GRAMD1B in the mouse periphery system such as the adrenal gland<sup>40</sup> and the intestine<sup>41</sup> . Our study focuses on the role of GRAMD1B in the nervous system. The role of nonvesicular lipid transport, particularly Aster proteins, in FTLD and AD and their relationships with autophagy, lipid homeostasis, and tau accumulation, remain unknown. Aster proteins, as well as lipids and lipid droplets, can also be regulated by autophagy<sup>37,38</sup> . Previous evidence suggests blocking autophagic flux by Bafilomycin A1 increases tau and lysosomal lipid accumulation<sup>42–46</sup> . Increased cholesterol and CE have been shown to impair autophagic function and tau degradation<sup>18</sup> . 

In this study, we seek to highlight the relationship between changes in GRAMD1B on lipid homeostasis, autophagy, and phosphorylated tau in several models, including HNOs derived from hiPSCs of FTLD patients with the MAPT R406W mutation, human post-mortem brain tissue, iPSC derived neurons, tau mouse models, primary neurons, and immortalized cell lines. We found GRAMD1B may play a relevant role in neurodegeneration by increasing tau phosphorylation via disrupting lipid homeostasis and autophagy and increasing CDK5R1. 

## Results 

### Cell-type diversity in human neural organoids (HNOs) with the MAPT R406W mutation 

Human-derived iPSCs can serve as a humanized model of MAPT R406W FTLD-related cases<sup>4,5</sup> . By using the heterozygous and homozygous mutant lines, we can compare the effects of MAPT R406W mutations on the transcriptomic profiles of multiple cell populations. Furthermore, the generation of HNOs can provide complexity and longevity to in vitro cultures, where cultures can be kept for 120 days in cultures and can exhibit a variety of cell types (e.g., excitatory and inhibitory neurons, radial glia, and intermediate progenitor cells). To study the 

underlying transcriptional changes in an HNO model harboring the MAPT R406W mutation, we performed single-cell RNA-sequencing (scRNA-seq) of HNOs at an earlier stage of maturation, Day 72 (D72); and a later stage of maturation, Day 120 (D120) (Fig. 1). Following the primary processing of raw scRNA-seq data, all cells from D72 and D120 were combined to generate a single Uniform Manifold Approximation and Projection (UMAP), then cell type annotations were based on previously published gene marker lists (Supplementary Data 1)<sup>47</sup> . Five broad cell types were identified, which were further segmented into subclusters, including deep and upper layer excitatory (EX) neurons, inhibitory neurons, astrocytes, and both late and early radial glia (RG) (Fig. 1c, d). Cell-type proportions of HNOs revealed HNOs expressed a robust EX neuron population at D120 compared to D72 (Fig. 1e, f). Immunofluorescence (IF) staining of HNOs also revealed an increase in EX neuronal population from D60 to D120 (Fig. 1g). As previously described<sup>5,48,49</sup> , D60 HNOs exhibit a small population of cells expressing proliferation cell type marker (Ki67) and deep layer excitatory neuron marker (TBR1) respectively. D60 HNOs were also enriched with cells expressing progenitor markers SOX2 and PAX6. At D120, IF staining of HNOs revealed a dramatic decrease of cells expressing Ki67, SOX2, or PAX6, and a pronounced increase of cells expressing mature neuronal cell-type and layer architecture markers such as deep-layer neuronal marker (CTIP2) and upper-layer neuronal marker (SATB2). To determine whether the presence of astrocytes and oligodendrocyte lineage cells is observed at later stages of maturation, we co-stained for total tau protein, astrocyte marker (GFAP), and oligodendrocyte lineage cell marker (OLIG2) in D60 and D120 HNOs. An increase in the protein expression of total tau, GFAP, and OLIG2 was observed at D120 compared to D60, coinciding with the increased maturation of HNOs. 

### The MAPT R406W mutation increases tau phosphorylation in mutant HNOs 

To determine if HNOs with the MAPT R406W mutation exhibit increased tau phosphorylation, we probed for the expression of PHF1(pS396/pS404) at D60 and D120 of HNOs by IF staining and western blot (WB) assay. We did not observe a significant increase in phosphorylated tau at D60 (Fig. 2a, b); however, we found mutant HNOs exhibit increased tau phosphorylation at D120 by IF staining of PHF1 and total tau in the cortical layers of HNOs (Fig. 2c, d). An increase in PHF1/Tau was also observed in D120 mutant heterozygous (HET) HNOs by WB assay (Fig. 2i, l). Global levels of total tau were not changed at Day 120, as observed by the WB assay (Fig. 2j, k). Notably, mutant homozygous HNOs exhibited no significant difference in PHF1/ Tau compared to the isogenic control (WT) HNOs by WB assay. However, WB analysis of whole organoid lysate may mask the increased PHF1 in neuronal populations. The lower level of PHF1 in homozygous HNOs may be due to increased inhibitory neuronal populations (Fig. 1e and f), which are less vulnerable to phosphorylated tau accumulation<sup>31,50</sup> . Since the homozygous organoids exhibited lower expression of PHF1, we mainly pursued to study the differences between the heterozygous line and the CRISPR-Cas9-edited isogenic control line. Overall, our data suggest HNOs with the MAPT R406W mutation can recapitulate the increased tau phosphorylation observed in vitro, in vivo, and in patient samples of FTLD brains<sup>5</sup> . Increased total tau at D120 also indicates the maturation of HNOs since the increased neuronal growth will occur in parallel with increased total tau expression<sup>51</sup> . 

To further investigate whether maturation of HNOs can also be observed by tau splicing isoforms considered to be mature such as 4-repeat domain tau (4 R) compared to 3-repeat domain tau (3 R), we performed WB with tau protein ladder (TL) of 6 isoforms of tau and qRT-PCR with human-specific MAPT 3 R and 4 R primers in D120 HNOs. qRT-PCR also reveals D120 HNOs exhibit primarily 3 R Tau (Supplementary Fig. 1a, b). Consistent with previous reports, the WB assay indicates tau in D120 HNOs primarily consists of 3 R tau as observed by 

Nature Communications |  (2025) 16:3312 

2 

Article 

https://doi.org/10.1038/s41467-025-58585-w 



<!-- Start of picture text -->
a bow wr ter = Hom<br>Dayo Day 13 Day 30 Day 120 &<br>5s.<br>iPSC Day 30 Day 72 Day/120 B<br>a<br>ss — — — — FFe © SFS<br>< @ Radial Glia ra rr >|<br>Ce eee | | fic<br>| Qe eee |. 1 ee<br>a His<br>UMAP1<br>= Ex Unclassified be ar<br>a Inhibitory Unclassified |=|eo2} >|<br>— Bure<br>7 Swarr 3<br>g SOX2/PAX6 TBR1/Ki67 SATB2/C SATB2/NEUN/ TAU/GFAP/OLIG2<br>CRE sly.<br>E<br>SOX2/PAX6. TBR1/Ki67 SATB2/ 2 SATB2/NEUN/ TAU/GFAP/OLIG2<br>[= OR eer)<br><!-- End of picture text -->

the molecular weight of Tau and PHF1 aligning to the molecular weight of 3 R bands on the tau ladder used to identify the presence of different tau isoforms (Fig. 2e, f, i, j and Supplementary Fig. 1c–f). The lack of 4 R isoforms of tau is a common disadvantage of most current culture methods of HNOs<sup>5</sup> , which requires the validation of findings in HNOs with both 4 R and 3 R tau, tau mouse models, or human postmortem brain tissue with tau pathology<sup>52,53</sup> . 

To determine if tau can be secreted by HNOs, an ELISA for ptau181 was performed using culture media from Day 120 and Day 60 HNOs. The ptau181 was detected in the medium. However, there was no difference between mutant HNOs and the control group (Supplementary Fig. 1g, h). Immunoprecipitation (IP) of tau from Day 120 HNO culture medium was performed with the human total tau antibody, CP27. Although total tau was detected in the medium, there was no 

Nature Communications |  (2025) 16:3312 

3 

Article 

https://doi.org/10.1038/s41467-025-58585-w 

Fig. 1 | Characterization of HNOs with the MAPT R406W mutation. a HNOs were cultured using previously reported methods for unguided differentiation<sup>48</sup> . Scale bars: iPSC: 100 µm; EB: 50 µm; HNOs: 330 µm. b HNO growth was assessed by measuring the longest diameter of the HNO (n = 10 HNO for all except n = 9 for Day 70 HOM HNO). Two-way ANOVA with Tukey post hoc test *P = 0.037 (WT vs. HET), **P = 0.009 (WT vs. HOM), ***P < 0.001 (Day 80: WT vs. HOM). WT: CRISPR-Cas9 edited isogenic control; HET: MAPT R406W/R406R heterozygous; HOM: MAPT R406W/R406W homozygous. Data are shown as mean ± SEM. c, d scRNA-seq data of HNOs at D72 and D120. Two independent experiments were performed. Each independent experiment consisted of two individual samples per genotype for a total of six samples per independent experiment (12 samples for both independent experiments). Each individual sample contained single-cell suspensions from 5 human neural organoids. UMAP of (c) broad-cell type annotations and (d) sub-cell 

difference between mutant HNOs and the control group. IP blots were stripped and reprobed for phosphorylated tau antibodies, PHF1 and 12E8, as well as total tau antibody TauC. While tau was able to be detected with each of these antibodies, no difference between control and mutant HNO groups were observed (Supplementary Fig. 1i–m). 

### The MAPT R406W mutation reduces neuroelectrical and network activity in mutant HNOs 

Maturation of HNOs can also be evidenced by neuronal and network activity<sup>49</sup> . To determine if cultured HNOs exhibit functional activity and how MAPT R406W mutation alters this activity, we used microelectrode arrays (MEA) to measure firing rates and burst activity in D75 HNOs (Fig. 3). Local field potential traces and mean waveform analysis indicate a decrease in voltage amplitude and spiking rate in mutant HNOs (Fig. 3b, c). We also observe a decrease in mean firing rates and the number of spikes in mutant HNOs compared to WT HNOs (Fig. 3d, e). In addition to spiking activity, burst activity was also reduced in mutant HNOs, as indicated by an increase in interburst interval compared to WT HNOs (Fig. 3f). Synchronized burst firing activity of mutant HNOs also indicated a reduction in spike detection rate (ASDR) and increased interburst intervals compared to WT HNOs (Fig. 3g). The data suggests that MAPT R406W HNOs (HET) exhibit an early disruption of neuroelectrical and network activity, resulting in a decreased functional activity compared to WT HNOs. This is consistent with previous reports of decreased neuronal activity in tau mouse models and in vitro models with tau pathology<sup>53,54</sup> . 

### Mutant HNOs show dysregulated pathways associated with lipid homeostasis in excitatory neurons as revealed by scRNA-seq analysis 

Neurons are preferentially vulnerable to tau pathology in a group of diseases known as tauopathies, including FTLD and AD, a secondary tauopathy<sup>31,55</sup> . Uncovering the transcriptional profile of the excitatory neuronal population in the presence of tau mutations can provide insight into the mechanisms of disease that may promote tau phosphorylation and aggregation. To identify the underlying transcriptional changes within the excitatory neuron population of mutant MAPT R406W HNOs compared to controls, differential gene expression analysis was performed on scRNA-seq data from the excitatory neuron cluster of HNOs at D72 and D120. Consistent with our changes in tau hyperphosphorylation, differential gene expression analysis at D72 revealed a few differentially expressed genes (DEGs) compared to D120 (Supplementary Data 2 & 3). We identified several DEGs that have been previously associated with lipid metabolism, including MIAT, COMT, NRP1, VEGFB, GRAMD1B, DSEL<sup>56–62</sup> , as well as FUT9 associated with glycan structure<sup>63,64</sup> (Fig. 4a). Lipid-related DEGs were also identified in the Deep Layer Excitatory Neuronal subcluster, including HMGCS1<sup>65</sup> (Supplementary Fig. 2c). Our studies revealed increased GRAMD1B expression in mutant HNOs, which has not been previously described in FTLD or AD. GRAMD1B is a member of the Aster family and a known cholesterol transporter<sup>40,66</sup> . However, the functional role 

type annotations. Ex: Excitatory Neurons; Inhibitory: inhibitory neurons; RG: Radial Glia; IPC: Intermediate Progenitor Cells; OPC: Oligodendrocyte Progenitor Cells; Unc: Unclassified cells. e, f Cell-type abundance plots indicating the percentage of each broad-cell type or sub-cell type at (e) D72 and (f) D120 of maturation. Rep 1: Replicate 1; Rep 2: Replicate 2; Replicate: n = 5 HNOs/replicate. g IF staining of HNOs at D60 vs. D120 indicating changes in cell-type populations corresponding to progenitor cells: SOX2, PAX6, Ki67; Post-mitotic neurons: TBR1; Deep-layer neurons: CTIP2; Upper-layer neurons: SATB2; Neuronal marker: NEUN; Inhibitory neuronal marker: GAD1; Total tau protein: TAU; Astrocyte marker: GFAP; Oligodendrocyte lineage cell marker: OLIG2. Nuclei are stained with Hoechst33342 dye (blue). Scale bars 50 µm, Insets 10 µm. Source data are provided as a Source Data file. 

of GRAMD1B in excitatory neurons is largely unknown. Overall, the scRNA-seq DEG analysis indicates several transcriptional changes in excitatory neuronal populations affecting lipid metabolism may be due to the presence of the MAPT R406W mutation. 

To identify the associated pathways that are being altered we performed gene set enrichment analysis (GSEA) of D120 excitatory neurons in HNOs. In line with the identified DEGs, the top three pathways of our GSEA coincide with altered lipid metabolism, such as chondroitin sulfate binding, flotillin complex, and endoplasmic reticulum-plasma membrane (ER-PM) contact site (Fig. 4b and Supplementary Data 4). The altered gene expression and pathways revealed by MAPT R406W HNOs coincide with altered lipid metabolism and cholesterol regulation, which has been previously identified in FTLD and AD patients<sup>6,67,68</sup> . 

To confirm the transcriptional changes revealed by scRNA-seq analysis, we used RNAscope HiPlex single-molecule fluorescent in situ hybridization (smFISH) to validate the mRNA changes of three lipid-associated genes, GRAMD1B, VEGFB, and NR2F2<sup>69–71</sup> (Fig. 4c–g) in NeuN-positive cells (≥ 5 mRNA transcripts) of HNOs at D120. RNAscope smFISH validated the increased expression of GRAMD1B, VEGFB, and NR2F2 in mutant MAPT R406W HNOs compared to isogenic controls. 

We further extended our analyses by identifying DEGs and enriched pathways in other cell types (Supplementary Data 2–4), which may lead to further mechanistic insight into neuronal vulnerability in FTLD and AD, although this was not a central focus of this study. 

The MAPT R406W mutation alters lipid metabolism in mutant HNOs as revealed by lipidomic profiling of culture media Previous studies have associated alterations of cholesterol and lipid metabolism in FTLD brain tissue<sup>72</sup> and serum/plasma samples<sup>12,13</sup> . To determine whether such changes are present in MAPT R406W mutant HNOs, we performed lipidomic analysis of conditioned medium from mutant and control HNOs at D60 and D120 (Fig. 5 and Supplementary Fig. 4). The data revealed several changes in the proportion of lipid populations present in mutant heterozygous HNOs compared to WT HNOs at Day 60 including decreased free cholesterol (CHL-free), phosphatidylcholine (PC), and phosphatidylethanolamine (PE) (Fig. 5b, c). In addition, several cholesteryl ester species (CE) were identified to be increased in mutant heterozygous HNOs compared to WT HNOs at D60 (Fig. 5c, e). By D120, only Lysophosphatidylcholine (LPC), Lysophosphatidylethanolamine (LPE), and Phosphatidylglycerol (PG) lipids were identified to be upregulated in mutant heterozygous HNOs (Fig. 5d). However, further analysis of free cholesterol, PC, and PE concentrations at Day 60 and 120 reveal that these lipid species were decreased in mutant heterozygous HNOs at both timepoints (Fig. 5f–i). Together the data suggests lipid dysregulation may be more prominent at early timepoints such as Day 60 compared to Day 120. Our data also suggest changes in lipid populations at an early timepoint of organoid maturation are prominent and appear before pathological tau accumulation. The observed changes in cholesterol, 

Nature Communications |  (2025) 16:3312 

4 

Article 

https://doi.org/10.1038/s41467-025-58585-w 



<!-- Start of picture text -->
a Day 60 b ns<br>WT HET HOM oa 1509 —_“hs<br>Fj5K 2s2S5 2 100 : .<br>i a3<br>BSim \ \ \ ‘ SEoO 50<br>a \ \ ‘ SLz<br>5 \ x of N an)<br>=|5 \ x geo \ . ae % mee SES<br>c d .<br>ee<br>oEl WT jx HET \ HOM > _& 3000 a<br>‘<br>Aa % ig 2s 3<br>5|ir) \ &q \‘ “i: ae202 = 2000<br>om ( R. Eo<br>oi " \ i cs<br>“ i ; 4 §E 1000<br>—_ & \ cm i" . .<br>“ia\ ane %4 es \ ghhes LESA<br>Day 60 Day 120<br>e wr 22 HET 2 HOM i wr 2 HET 2 HOM 22<br>‘GAPDH:ls scoce, wcbice onshhill30 ie kDa ||GAPDHle a ee 30 kDaie<br>f 2 2 ; ri 2 2<br>wr 22 HET = HOM J wr HET_=_HOM__.8<br>hen 50 kDa TAU 50 kDa<br>‘GAPDH: GAPDH:<br>30 kDa 30 kDa<br>g > eK h * k _ns | ns<br>S150) ae c 1s Ke Ee as >=<br>i 0S 4 £3007 ——— = 200 . E 1000 *<br>=a 100 toe . bd5=8 200 : : 3=& 1504100 + S$2=8 800600 .<br>6 = 100 & = 400<br>5 = © 50 | o00] +<br>S L ra} i 2<br>= 0xra0=3 0=<br>SESASES& SE gs SESSs SESos<br><!-- End of picture text -->

CE, and lipid metabolism in this study support previous observations of altered lipid metabolism in FTLD patient tissue samples<sup>12,13,72</sup> , which maycontribute to the development of tau pathology atthe early stages of the disease. 

The MAPT R406W mutation alters the free cholesterol and lipid droplets in mutant HNOs 

To determine if the differences observed in free and esterified cholesterol are correlated to the changes in GRAMD1B expression, we 

investigated the expression of GRAMD1B across different cell type populations in D120 HNOs by mining the corresponding scRNA-seq dataset. The analysis of our scRNA-seq dataset reveals that GRAMD1B mRNA expression is present in multiple cell types, including excitatory and intermediate progenitor cells (Supplementary Fig. 2a). However, GRAMD1B is only a differentially expressed gene within the excitatory neuron population. Within the excitatory neuron population, GRAMD1B mRNA expression is highest in the excitatory upper layer neurons sub-cell type (Supplementary Fig. 2b). 

Nature Communications |  (2025) 16:3312 

5 

Article 

https://doi.org/10.1038/s41467-025-58585-w 

Fig. 2 | MAPT R406W HNOs exhibit increased phosphorylated tau. a–d IF staining of HNOs at (a) D60 and (c) D120 for total tau protein (TauC) and phosphorylated tau (PHF1). Nuclei were stained with Hoechst33342 dye. Scale bars, 50 µm. b Quantitation of (a) n = 3 biological replicates for each group, WT, HET, and HOM HNO. NS: Not statistically significant; One-way ANOVA. d Quantitation of (c) *P = 0.0280 (WT (n = 10 biological replicates) vs. HOM (n = 3 biological replicates)), **P = 0.0041 (WT (n = 10 biological replicates) vs. HET (n = 9 biological replicates)), Mann-Whitney, two-tailed P-value. e–h D60 Protein expression by WB of (e) PHF1, (f) total tau (TAU), and housekeeping protein GAPDH. Each lane corresponds to an individual HNO. TL: tau ladder; MWL: molecular weight ladder. g Quantitation of TauC/GAPDH from panel (f) n = 6 biological replicates for each group, WT, HET, and HOM HNO. ***P = 0.0005 (WT vs. HOM). **P = 0.0013 (HET vs. HOM), NS: Not 

To further investigate the protein level changes of GRAMD1B, the GRAMD1B antibody was validated in intestinal scrapings from WT and GRAMD1B KO mice by IF staining (Supplementary Fig. 2d), which shows the specificity of the GRAMD1B antibody used in this study. We probed for GRAMD1B expression in MAPT R406W D120 mutant and control HNOs and find mutant heterozygous HNOs have increased GRAMD1B protein expression compared to control HNOs (Fig. 5j), which is consistent with the changes observed in GRAMD1B mRNA expression by scRNA-seq (Supplementary Fig. 2a). 

To determine how cholesterol is changed in mutant heterozygous HNOs, filipin dye was used on D120 HNOs and revealed increased filipin staining in MAPT R406W mutant HNOs, suggesting an increase in free cholesterol (Fig. 5k). To determine if the presence of CE is changed in mutant heterozygous HNOs, Lipidspot488 dye was used to stain lipid droplets which store CE. MAPT R406W mutant HNOs exhibited an increase in lipid droplets compared to controls (Fig. 5l). Therefore, transcriptomic level changes of GRAMD1B can be observed on the protein level of GRAMD1B expression and is present in tandem with increased free cholesterol and lipid droplet formation in mutant heterozygous HNOs. 

To further probe whether mutant heterozygous HNOs exhibit disrupted cholesterol synthesis, which may contribute to the increased filipin and lipid droplets observed, we performed immunostaining of proteins involved in cholesterol synthesis in our Day 120 HNOs, including HMGCS1 and SREBP2 (Fig. 5m, n). We found HMGCS1 protein expression was decreased in mutants, while SREBP2 expression was not changed significantly. Both pieces of data are in line with our scRNA-seq results, which shows HMGCS1 decreases in our mutant heterozygous HNOs within the Deep Layer Excitatory Neuronal subcluster (Supplementary Fig. 2c), while SREBP2 is not a DEG and is not changed. The data suggests that there is a disruption of the cholesterol synthesis pathway in our mutant HNOs. 

### Increased expression of GRAMD1B in HNOs can recapitulate lipid changes and changes in cholesterol synthesis proteins observed in mutant heterozygous HNOs 

To determine whether the observed changes in free cholesterol, CE, and cholesterol synthesis proteins such as HMGCS1 and SREBP2 may be a direct result of GRAMD1B increased expression, we use lentivirus to overexpress GRAMD1B in control HNOs. We probed for changes in free cholesterol by using filipin dye and probed for changes in lipid droplets by using LipidSpot 488. We found GRAMD1B overexpression can increase free cholesterol and lipid droplets (Supplementary Fig. 5a, b). We also use immunostaining to probe for HMGCS1 and SREBP2. We find HMGCS1 protein levels are reduced in the HNOs with GRAMD1B overexpression, while SREBP2 is not significantly changed (Supplementary Fig. 5c, d). The data suggests that increased GRAMD1B expression can alter lipid homeostasis by increasing free cholesterol lipid droplets and altering cholesterol biosynthesis-related proteins. Importantly, the data mirrors our observations in mutant heterozygous HNOs, which also exhibit increased GRAMD1B gene expression 

statistically significant; One-way ANOVA. h Quantitation of the ratio of PHF1 to TAU levels, n = 6 biological replicates for each group, WT, HET, and HOM HNO. ***P = 0.0004 (HET vs. HOM). *P = 0.0121 (WT vs. HOM), NS: Not statistically significant; One-way ANOVA. i–l D120 Protein expression of WT (n = 4 biological replicates), HET (n = 4 biological replicates), or HOM (n = 4 biological replicates) HNOs by WB assay of (i) PHF1, (j) TAU, and housekeeping protein GAPDH. Each lane corresponds to an individual HNO. TL: tau ladder; MWL: molecular weight ladder. k Quantitation of TauC/GAPDH from panel (i) NS: Not statistically significant; Oneway ANOVA. l Quantitation of the ratio of PHF1 to TAU levels, *P = 0.03860.05 (WT vs. HET), NS: Not statistically significant; One-way ANOVA. All data in (b, d, g, h, k, l) are shown as mean ± SEM, where each data point represents an individual organoid. Source data are provided as a Source Data file. 

and protein expression in tandem with increased filipin, increased lipid droplets, decreased HMGCS1, and no change in SREBP2 (Fig. 5j–n). 

### GRAMD1B is altered in human FTLD and AD and correlates with the levels of free cholesterol and lipid droplets 

To determine if the GRAMD1B changes observed in MAPT R406W HNOs are relevant to human FTLD cases, human post-mortem brain sections from the entorhinal cortex were probed for GRAMD1B using IF staining. GRAMD1B expression was present in excitatory neuron populations as shown by the colocalization of GRAMD1B with SATB2positive cells (Fig. 6a). IF staining of PHF1 in our human post-mortem brain sections indicate there is a positive correlation of GRAMD1B expression with PHF1 expression in human FTLD cases (r = 0.9136; p < 0.01) (Fig. 6b) and human AD cases (r = 0.7386; p < 0.05) (Supplementary Fig. 6a). In human FTLD cases, global GRAMD1B protein expression was significantly upregulated compared to control cases (Fig. 6c). FTLD cases also exhibited increased filipin staining and Oilred-O staining, indicative of increased free cholesterol and lipid droplets when compared to control cases (Fig. 6a, c). 

To investigate if phosphorylated tau accumulation correlates with GRAMD1B expression, free cholesterol, and lipid droplet accumulation, correlation plots were generated by multiplex IF staining of human post-mortem brain tissue from FTLD cases and quantifying single-cell expression of each component. In FTLD cases, phosphorylated tau containing cells (PHF1 +) had decreased GRAMD1B, free cholesterol, and lipid droplets (Fig. 6d). This contributed to an overall negative correlation of phosphorylated tau with GRAMD1B (r = -0.6479, p < 0.0001), filipin (r = − 0.6386, p < 0.0001), and lipid droplets (r = − 0.6164, p < 0.001) at single PHF1 + cell level (Fig. 6e). Consistent with our observations in HNOs, GRAMD1B protein expression was positively correlated with filipin (r = 0.4928, p < 0.0001) and lipid droplets (r = 0.5068, p < 0.001) (Fig. 6f). Importantly, the changes observed in GRAMD1B protein expression in human FTLD cases were also observed in human AD cases (Supplementary Fig. 6). Increased GRAMD1B expression was also identified in PS19 tau mouse models compared to controls (Supplementary Fig. 7). In line with our observations in human cases used for this study, the mean intensity of GRAMD1B immunoreactivity was reduced in single MC1 + cells compared to single MC1- cells in PS19 mice (Supplementary Fig. 7b). Subsequently, there is a negative correlation between MC1 mean intensity and GRAMD1B mean intensity in PS19 mice at single cell levels (Supplementary Fig. 7c). 

### GRAMD1B regulates tau clearance via the autophagy pathway and tau phosphorylation via CDK5R1 in hiPSC-derived neurons and HNOs 

Given the degradation of both lipids and tau protein is regulated by autophagy<sup>37,38</sup> , we further investigated if the changes in GRAMD1B expression may coincide with altered autophagy and tau phosphorylation. We overexpressed or knocked down GRAMD1B expression in iPSC-derived neurons and probed for the expression of GRAMD1B, 

Nature Communications |  (2025) 16:3312 

6 

Article 

https://doi.org/10.1038/s41467-025-58585-w 



<!-- Start of picture text -->
a MEAChip Db time C oot0<br>0.023 5 10<br>5 z  cmaiiuasiaasipsspaispsssuse >O0.005: A N =<br>1 2 3<br>0.029<br>0.023) CRC -0.005: Time (mma)<br>a + ey 5 4)Fl] s2 mmm 0.010:<br>’ ; -0.029! = 0.000<br>oh, -0.005 Time (ms)<br>— —<br>-0.010<br>d 200 * e 40000 * f 50: 0.200<br>2 . ® — ro .<br>29150, * 30000]: 5 40<br>2 to: 3§ ; = gs0<br>= 8 100 © = 20000 . Bs<br>uwcox Ea gea . B20LS ol<br>ge 50 — 10000 S 49<br>=3<br>00 0<br>WT HET WT HET WT HET<br>Synchronized Burst Firing Activity<br>J 100 = J 1000<br>i 200] i 500} ¥<br>FitPs%° = =<-->5=a =5= “ cohED3° =:<--->oe: -=' -<br>1B = = = rat fr: ty<br>271h == == =: | 2» 8}Bt rt: ©i © |<br>8 E : : 1a ' Hy i<br>8 = = = 8 il : : H<br>3 = = : Ea i ;<br>00:00 00:30 01:00 01:30 02:00 02:30 03:00 00:00 00:30 01:00 01:30 02:00 02:30 03:00<br>Time (min:sec) Time (min:sec)<br><!-- End of picture text -->

Fig. 3 | Functional analysis of MAPT R406W HNOs reveals decreased neuronal and burst activity in mutant HNOs. a Live imaging of HNOs placed on microelectrode array (MEA) chips for the recording of local field potentials (LFPs). b Recorded LFP traces of WT (black) and mutant HET (blue) HNOs at D75, top panel; Spike analysis highlighting detected spikes from traces, bottom panel. c Representative mean waveforms of WT vs. mutant HET HNOs. Electrophysiological (EP) Metrics were calculated for WT (gray) and HET (blue) HNOs from MEA data at Day 75, including (d) mean firing rate (n = 8 WT HNO, and 11 HET HNO), *P = 0.033 (WT vs. HET), Mann-Whitney test, two-tailed P-value. e number of spikes, 

(n = 8 WT HNO, and 11 HET HNO), *P = 0.016 (WT vs. HET), Mann-Whitney test, two-tailed P-value, and (f) interburst intervals (n = 4 independent experiments for WT HNO and HET HNO) P = 0.200, Mann-Whitney test, two-tailed P-value. g Representative Synchronized Burst Firing Activity of WT and HET HNOs. Arrows indicate a decreased array-wide spiked detection rate (ASDR) in HET HNOs, while double-speared arrows indicate the time between synchronized burst firing is increased in HET HNOs. All data are shown as mean ± SEM. Source data are provided as a Source Data file. 

proteins associated with autophagy (PI3K, phospho-AKT, p62), as well as phosphorylated tau and CDK5R1. GRAMD1B overexpression increased PI3K and activated AKT, as shown by an increase of phosphoAKT, as well as increased p62 protein puncta. These changes were reversed in the presence of GRAMD1B knockdown by the GRAMD1B shRNA virus (Fig. 7b, c–f). GRAMD1B overexpression increased tau phosphorylation (as measured by 12E8 (S262 and/or S356) antibody) and CDK5R1, while GRAMD1B knockdown by shRNA lentivirus decreased tau phosphorylation and CDK5R1 significantly (Fig. 7b, g, h). Mouse primary mixed neurons and astrocytes from human tau knockin mice (hTKI) with increased GRAMD1B expression also exhibited 

increased tau phosphorylation and p62 puncta (Supplementary Fig. 8a, b). In this model, 12E8 expression correlated strongly with GRAMD1B expression (r = 0.7401, p < 0.0001), and GRAMD1B expression correlated strongly with p62 (r = 0.6659, p < 0.0001) (Supplementary Fig. 8c, d), suggesting GRAMD1B is capable of modulating tau phosphorylation levels and autophagy-related protein, p62, in vitro. 

To determine if changes in p62 could be altered by increased cholesterol and, therefore, be a mechanism in which GRAMD1B may alter autophagy, we treated wild-type primary mixed neurons and astrocytes with Cholesterol-BDPY or GRAMD1B lentivirus to overexpress GRAMD1B. We found primary neurons with exogenously 

Nature Communications |  (2025) 16:3312 

7 

Article 

https://doi.org/10.1038/s41467-025-58585-w 



<!-- Start of picture text -->
ero Sse Preto Exrenon Den seme SEA vent<br>7 Kchonsrorin<br>( surat oncing<br>iH puesse | | (foun complex}<br>H st 4<br>ae: cai siiniiama<br>7 a HET HOM<br>“ |<br>5<br>Fs ®- ~ = oe4 ~ —s2<br>2 ° Ta, .<br>a 2 and # am<br>fed % a .<br>Zz “4 ae ae Fi<br>Fa a a 4 & .<br>5 * oe € sf<br>Paae Cf & . a a<br>< Fomeye awe! 8 = oe<br>eae ee eee ‘<"<br>See? ome ee Cveds<br>= ae Pe oe! ’<br>dw ET HOM<br>_<br>3a 10, a) 4) =<br>agaz 8 aS s Oo® ReWS© 20:154 ee<br>=3Zz 6 O3 4 N3in<br>re we = 10<br>2s 4 > 2 2 2<br>0. A 0. 0 rl<br>SES SEs SES<br><!-- End of picture text -->

added cholesterol exhibited increased p62 (Supplementary Fig. 8e–g), which is consistent with previous studies suggesting cholesterol changes may alter autophagy<sup>73</sup> . The data, together with a significant increase of p62 by GRAMD1B alone, indicates both increased cholesterol and increased GRAMD1B alter autophagic flux. We further observed GRAMD1B expressing cells have increased p62 in FTLD cases compared to controls cases and are positively correlated (r = 0.5400, p < 0.0001) (Supplementary Fig. 8h–j). 

To further determine if GRAMD1B can directly alter autophagic flux, we used the FUW-mCherry-GFP-LC3 lentivirus construct to monitor the autophagy dynamics in vitro. ALP dynamics include autophagy induction, autophagosome (AP) formation, fusion of the AP 

Fig. 4 | Differential gene expression analysis of MAPT R406W HNOs reveals lipid related genes are changed in excitatory neuronal population. a Heat map of top 24 DEGs in the excitatory neuron population. Lipid-related genes are shown highlighted in black. b Heat map of gene set enrichment analysis indicating top pathways changed in mutant HNOs. Lipid-related pathways are shown highlighted in black. c Representative images of RNAscope HiPlex smFISH in the cortical plate region of WT, HET, and HOM HNOs indicating mRNA transcripts of NEUN (green) and lipid-related genes GRAMD1B (purple), VEGFB (red), and NR2F2 (orange). Nuclei are shown in gray as indicated by Hoechst33342 dye. Scale bars 20 µm. d Representative cells and dilated ROI that are selected for quantification of mRNA counts. Scale bars 5 µm. e, f Individual mRNA counts of individual cells in the cortical plate region for (e) GRAMD1B, (n = 4 HNOs per genotype) One-way ANOVA (WT vs. HET (****P < 0.0001); WT vs. HOM (****P < 0.0001), HET vs. HOM (****P < 0.0001)), (f) VEGFB, (n = 4 HNOs per genotype) One-way ANOVA (WT vs. HET (****P < 0.0001); WT vs. HOM (****P < 0.0001), HET vs. HOM (*P = 0.0268)), and (g) NR2F2. (n = 4 HNOs per genotype) One-way ANOVA (WT vs. HET (****P < 0.0001); WT vs. HOM (****P < 0.0001), HET vs. HOM (****P < 0.0001)). e–g Data are shown as mean ± SEM. Source data are provided as a Source Data file. 

with a lysosome (LY) to form an autolysosome (AL), and substrate degradation within the AL. The FUW mCherry-GFP-LC3 plasmid (Addgene) has been used as a powerful tool to visualize free AP (GFP and mCherry fluorescence) and AL (mCherry only, due to acid sensitivity of GFP) in vitro. The presence of yellow puncta suggests autophagic flux is being blocked by inhibition of lysosome fusion with the autophagosome<sup>74–77</sup> , and can be induced by the addition of autophagy blocker, Bafilomycin A1 (BAFA1) (Supplementary Fig. 8k). The FUWmCherry-GFP-LC3 system was validated in mouse neuroblastoma, N2a cells, in the presence of BAFA1and were co-stained with p62 (Supplementary Fig. 8l, m). GRAMD1B overexpression significantly increased the number of yellow puncta and the number of p62 puncta observed in N2a cells; while reduction of GRAMD1B by shRNA virus reduced both the number of yellow puncta and number of p62 puncta/cell (Supplementary Fig. 8l, m). This data suggests GRAMD1B expression can alter the autophagic flux. 

To validate our findings in human neuronal cell lines, we modulated GRAMD1B in iPSC-derived neurons (Fig. 7i–l). We observed overexpression of GRAMD1B can increase the presence of yellow puncta in the presence of BAFA1; while reduction of GRAMD1B with shRNA virus can reduce the number of yellow puncta (Fig. 7i, j). Co-staining with autophagy substrate p62 also showed the number of p62 puncta/cell was increased in the presence of increased GRAMD1B, while reduction of GRAMD1B with shRNA virus can decrease the number of p62 puncta/cell (Fig. 7i, k). To further determine if autophagy flux is impaired, we determine the ratio of red (autolysosome) to yellow (autophagosome) puncta in iPSC-derived neurons without the tau mutation (Fig. 7l). We find that the ratio is decreased for the overexpression condition and is increased for the knockdown condition, suggesting autophagy flux can be altered by the level of GRAMD1B in iPSC-derived neurons. 

To determine if mutant heterozygous HNOs also exhibit altered expression of autophagy-related proteins, we probed for PI3K, phospho-AKT, and p62 by IF. We find mutant heterozygous HNOs have increased PI3K, phospho-AKT, and a higher number of p62 puncta/cell compared to control HNOs (Supplementary Fig. 9a–e). The data suggests that GRAMD1B changes are present with changes in autophagy in MAPT R406W HNOs. Surprisingly, in control HNOs treated with the FUW-mCherry-GFP-LC3 virus, GRAMD1B overexpression blocked autophagy flux, as observed by an increase in the number of yellow puncta and an increase in the number of p62 puncta, even in the absence of autophagy blocker BAFA1 (Supplementary Fig. 9f–i). Reduction of GRAMD1B by shRNA lentivirus reduced the number of yellow puncta and p62 puncta (Supplementary Fig. 9j–m). Overall, these data suggest GRAMD1B modulation can alter key players in blocking autophagy, including PI3K phospho-AKT, as well as alter 

Nature Communications |  (2025) 16:3312 

8 

Article 

https://doi.org/10.1038/s41467-025-58585-w 



<!-- Start of picture text -->
a Lo/Ms so ampamjenrns<br>Lipidomics 400)<br>—é 16 Shotgun j GRAMD1B/SATB2/HOECHST .<br>Tm x4 |_ Day Day SOMPES,samples.2 =2<br>culture 60 x2| 120 z2 aemm 3 300 B<br>medium timepoints mz = 3 200:<br>Sz<br>b 100<br>ayeo ays i<br>een cree B sean cree 0<br>5 itso fas b Baim me WT Het<br>BiBoren doen = B iconFe<br>5 oom k FILIPIN/DRAQS & 500 i<br>% 400 :<br>c Day 60 d Day 120 ze .<br>eure E5300) |<br>ore a2<br>3 = § 200-<br>ore 3: &= 1004 pm<br>8<br>oP<br>_<br>3 ce uhtEes 24<br>32 poe g SME ocetso F Wr HET<br>zgS regen” @cE200“Sees” gs2 i} PID DROF HOECHST<br>B vem =| 28 ve 250)_ x<br>‘ : . ‘ oie gz 200 *<br>.<br>Fa .om ale33150 Jf<br>0 0. Bg 100:<br>432401234 45-10-05<br>Difference Difference00 05 10 15 32=§ 590<br>= WT HET<br>e  * sf * f seer<br>250) = * ess m (GCS 1JHOECHST .<br>$20)  . ¢ . 50 tO =)<br>wy 2150: . . ~ 240 Fa<br>Se2 h00 ‘| . oe 52%&& <nas”<br>2 . TE 201. oF<br>5 50 bs 22<br>ome$Ssesssg2 eoH of}i ~— 100 D60 D120 =zs§ 50 :<br>zeeeRaR 8 7<br>WT HET<br>g eee h —— ' eee n HOECHST<br>see — oo 4007 ng<br>EDyesee + el E'S yesee oeee : :<br>Ro gs BS fl 3 20. i<br>ae" =F 10 ee. zs .<br>Ey 55 gE, i<br>D60 D120 D60 D120 D60 D120 0-<br>WT HET<br><!-- End of picture text -->

Fig. 5 | MAPT R406W HNOs reveal altered cholesterol and lipid species at early timepoints. a Experimental setup. Each sample consists of 1 mL conditioned medium from one well containing 3 HNOs. 16 samples were analyzed (n = 4 replicates per group at Day 60 and Day 120). Created in BioRender. Kim, T. (2025) https://BioRender.com/p38a040. b Lipid population as a percentage of total lipids analyzed in HNOs at D60. c, d Volcano plots of lipid populations identified in WT (n = 3 HNO) vs. HET (n = 4 HNO) culture medium at (c) Day 60 and (d) Day 120 with an FDR of 5% (shown as a red line). True discoveries that increase (red) or decrease (blue) in culture medium HET vs WT HNOs are shown. e–i Changes in cholesteryl ester species (CE), free cholesterol (CHL-free), Lysophosphatidylcholine (LPC), phosphatidylcholine (PC), and phosphatidylethanolamine (PE) in WT (gray) and HET HNOs (pink) at D60 and D120 (e–i) *P < 0.05, **P < 0.01, ****P < 0.0001, 2-Way ANOVA. Exact p-values are provided in the Source Data File for each graph. 

j–n MAPT R406W Day 120 HNOs were probed for changes in (j) GRAMD1B (n = 9 WT HNO, n = 10 HET HNO) P = 0.0172 (WT vs. HET), Mann-Whitney, two-tailed P-value, k free cholesterol by filipin dye (n = 7 HNOs per group) P = 0.0070 (WT vs. HET), Mann-Whitney, two-tailed P-value, (l) lipid droplets by LipidSpot488 (n = 30 cells from 3 HNO, for WT and HET groups) P = 0.0005 (WT vs. HET), Mann-Whitney, twotailed P-value, m HMGCS1 (n = 5 HNO per group) P = 0.0102 (WT vs. HET), t test, two-tailed P-value, and (n) SREBP2 (n = 4 HNO per group) P = 0.1493 (WT vs. HET), t test, two-tailed P-value. Representative regions are shown on the right. Quantitation is shown on the left. Scale bars: j–l 50 μm, inset 5 μm; m, n 10 μm, inset 2 μm. Nuclei are stained with Draq5 and shown in magenta (k) or Hoechst33342 dye and shown in blue (j, l–n). e–i, j–n Data shown as mean ± SEM. Source data are provided as a Source Data file. 

Nature Communications |  (2025) 16:3312 

9 

Article 

https://doi.org/10.1038/s41467-025-58585-w 



<!-- Start of picture text -->
a DAPI GRAMD1B Filipin Oil Red O MERGE b<br>2<br>bk H °<br>° Ew.24<br>=<br>, a7, . 7 eo ia<br>é<br>ie] oy 7 ‘ 7 ‘ 7 7 7 * | oe ; Te weaste<br>« © ae PHF1 Mean Intensity<br>Global level Single cell level<br>c5ieo) + ce5 40, + 5 6007 « dE: 200 te E~ 0, eRe Eo so)<br>mx= 2©S500400 =32 300: 7 o x3E 400500 army=3 1504 + gFs gii}a 3 LOS=3 wm se:<br>= 2 300 »+ €>sBS 00. + © 2B 300 z [S20= #z £2ct 3 ez=<br>= . . =o= 100: aad = Fd= 50: ir = =e<br>& 8 200 $s + 5820 ; [ee i ze 4 FFE sy<br>& 1004 a ae & 1004 + = = =<br>Zo A 9 25 o A 9 = 0 A 9 =©8 o - ++ =<$ o - + =©§ o - +<br>Ce oe Ce PHA PHF1 PHF1<br>e sas Faw noe woo |] F scum Baw ssn<br>PH Mean tnsty PHF! Mean Intensity PH! Mean intensty (GRAMO1B Mean intensty (GRAMOIB Mean intensy<br><!-- End of picture text -->

Fig. 6 | GRAMD1B is altered in human FTLD and coincides with increased free cholesterol and lipid droplets. a Representative images of multiplex IF in human post-mortem brain of control (CT) vs. FTLD cases. Nuclei are stained with Hoechst33342 dye (white), Filipin staining for free cholesterol is shown in blue, OilRed-O staining for lipid droplets is shown in red, GRAMD1B protein is shown in green, phosphorylated tau (S396/S404) PHF1 is shown in yellow, and excitatory neurons (SATB2 +) are shown in teal. Merged multiplexed images are shown in MERGE. Scale bar 50 μm. White arrows indicate cells with low PHF1 (PHF1-). Yellow arrows indicate cells with high PHF1 (PHF1 + ). b Correlation plots of PHF1 with GRAMD1B in human cases. For each data point, the mean intensity of 10 individual regions of interest were averaged for each human case. (n = 8 human cases; 4 control and 4 FTLD). ** P < 0.01, r = 0.9136, Pearson correlation coefficient. c Quantification of Filipin, Oil-Red-O, and GRAMD1B in human FTLD and CT cases, 

each data point represents an individual human case (n = 4 cases for each group CT and FTLD) P = 0.0286 (GRAMD1B in CT vs. FTLD; P = 0.0286 (Filipin in CT vs. FTLD); P = 0.0286 (Oil Red O in CT vs. FTLD), Mann-Whitney Test, two-tailed P-value. d Quantitation of Filipin, Oil-Red-O, and GRAMD1B in cells with accumulation of phosphorylated tau (PHF1 +) vs. cells without phosphorylated tau (PHF1-) (n = 20 cells/case x 4 FTLD cases). P < 0.001 (GRAMD1B in PHF1- vs. PHF1 +), P < 0.001 (Filipin in PHF1- vs. PHF1 +), P < 0.01 (Oil Red O in PHF1- vs. PHF1 +), Mann Whitney Test, two-tailed P-value. e Correlation plots of PHF1 with free cholesterol as measured by Filipin, lipid droplets as measured by Oil-Red-O, and GRAMD1B. ****P < 0.0001, Pearson correlation coefficient. f Correlation of GRAMD1B with cholesterol as measured by Filipin and lipid droplets as measured by Oil-Red-O (n = 20 cells/case x 4 FTLD cases), ****P < 0.0001, Pearson correlation coefficient. b, d Data are shown as mean ± SEM. Source data are provided as a Source Data file. 

autophagy flux and p62. Knockdown of GRAMD1B with a GRAMD1B shRNA virus also reduces filipin, lipid droplets, phosphorylated tau levels, and CDK5R1expression (Supplementary Fig. 10). Together, our observations suggest reduction or inhibition of GRAMD1B may reverse the lipid dysregulation, altered autophagy, and increased tau phosphorylation observed in mutant heterozygous HNOs. 

### Inhibition of GRAMD1B with Aster inhibitor, AI-3d, reverses change in free cholesterol, lipid droplets, autophagy related proteins, and tau phosphorylation that were observed in MAPT R406W HNOs 

To determine if blocking GRAMD1B function can reverse the changes observed in mutant heterozygous HNOs,– we treated both control and mutant heterozygous HNOs with AI-3d<sup>40</sup> . We observed the treatment of AI-3d reduced filipin and lipid droplets in both control and mutant heterozygous HNOs (Fig. 8a–c, i–k). Autophagy-related proteins, PI3K, phospho-AKT, and p62 were also reduced with AI-3d treatment in both control and mutant heterozygous HNOs (Fig. 8a, d–f, i, l–n). Lastly, 

phosphorylated tau levels probed by 12E8 and CDK5R1 expression was reduced with AI-3d treatment (Fig. 8a, g–i, o, p). To exclude the possibility that changes in excitatory neuronal populations are driving the effects observed in our data, we probe for excitatory neurons (i.e., SATB2 + or CTIP2 + ). It is worth noting that there is no significant difference in the number of excitatory neurons between AI-3d treated and untreated human neural organoids (HNOs), for both WT and HET genotypes (Fig. 8q–t). This data demonstrates that the treatment of Aster inhibitor (AI-3d) does not affect the excitatory neuronal proportions, at least at the concentration and incubation time used in our culture system. Together the data suggests blocking GRAMD1B function can reverse the dysregulation of free cholesterol, lipid droplets, autophagy, and increased tau phosphorylation observed in mutant heterozygous HNOs. 

## Discussion 

Excitatory neuronal populations are a vulnerable cell type in human FTLD and AD cases<sup>31,55</sup> . Understanding the mechanisms of cholesterol 

Nature Communications |  (2025) 16:3312 

10 

Article 

https://doi.org/10.1038/s41467-025-58585-w 



<!-- Start of picture text -->
a Cholesterol Transporter Autophagy Tau phosphorylation<br>b HoEcHsT _GRAMDIB | P62 | CDK5R1 12E8<br>my<br>fe)<br>ir=<br>r 4<br>fe)<br>oO<br>my<br>°<br>oa<br>=z4<br>(2)<br>=<br>n<br>Sa=?4<br>o<br>c we dd a @ ws f we =~ 9 we A see<br>10004 ee _ 4005 ###* aad ae oo. 2] eee _ 5004 ——<br>83 sof § ; ad . 200: 5soo.<br>e oe700. + éa ; #400é Fii 3Bi =z= 150 : : E aco. 2<br>2 400 2 ae B20, , 2a i 2Sge Et Ee<br>S&Fx8 S&F oF oS 6 Se SFoF<br>oF oFse esSe oFx $Fve oFXs<br>i Merged GFP mCherry | p62 |<br>fe)FI =k = |<br>é 10, ~ 8 “<br>3 gt . = 09 g 107 — ,<br>wu $8 . g . 2 80.<br>° 5 6 2 40 g .<br>2 a =: 2 ad 2© 60 .<br>8 B47 SF. soli b, 34, -4<br>é5 2Aee-3 |/ . FS .6 ©8 2043A 4 tH<br>5 S-- & g 4 rn<br>z<br>6a * 0 AFA 0 SKS & o EME<br>2 oe QW Oo<br>3 os oe Se<br>FE SK ve ee<br>F4 eo SS oS<br><!-- End of picture text -->

dyshomeostasis, autophagy dysfunction, and tau phosphorylation in excitatory neurons are critical in understanding this underlying vulnerability. Our study highlights the powerful application of using HNOs to uncover early molecular events in a human 3D model of FTLD, which precede major hallmarks of disease pathogenesis. In addition, our findings emphasize the functional relevance of GRAMD1B, which has been established in other tissues of the peripheral system, to the human brain and to neurodegenerative diseases such as FTLD and AD. 

In this paper, we demonstrate that GRAMD1B may play a relevant role in neurodegeneration by increasing tau phosphorylation via disrupting lipid homeostasis and autophagy and increasing CDK5R1. Importantly, GRAMD1B has not been shown in association with any tau models or human patient cases with FTLD and AD until now. Our findings indicate a detailed pathway in which GRAMD1B inhibits autophagy by activating the PI3k-Akt pathway, which has not been shown before. This represents a significant finding since such a role for 

Nature Communications |  (2025) 16:3312 

11 

Article 

https://doi.org/10.1038/s41467-025-58585-w 

Fig. 7 | GRAMD1B modulates autophagic flux and tau phosphorylation in vitro. a Proposed mechanism in which GRAMD1B can alter autophagy and tau phosphorylation. b Representative images of GRAMD1B (green), PI3K (teal), p-AKT (yellow), p62 (white), CDK5R1 (orange), and 12E8 (red) immunostaining in iPSCderived neurons treated with control (CONTROL) vs. GRAMD1B overexpression (GRAMD1B OE) vs. GRAMD1B shRNA knockdown (GRAMD1B SH) lentivirus. Nuclei are stained with Hoechst33342 dye (blue). Scale bar: 10 μm. c–h Quantitation of immunostaining shown in (b). c (n = 83 CT cells; 61 OE cells; 82 SH cells), d (n = 67 CT cells; 64 OE cells; 63 SH cells), e (n = 83 CT cells; 113 OE cells; 101 SH cells, f (n = 67 CT cells; 87 OE cells; 95 SH cells) (g) (n = 70 CT cells; 63 OE cells; 67 SH cells), h (n = 83 CT cells; 60 OE cell; 82 SH cells). Three independent experiments were performed. * P < 0.05, ** P < 0.01, *** P < 0.001, **** P < 0.0001, Mann-Whitney 

GRAMD1B has not yet been published and has not been described in any disease model. 

By using HNOs from patient-derived iPSCs with the MAPT R406W mutation, we have identified GRAMD1B, a known cholesterol transporter is highly expressed in mutant HNOs. Mutant HNOs also exhibit decreased neuroelectrical activity, increased phosphorylated tau, and altered lipid profiles. We find that lipid populations, such as changes in free cholesterol and CE, measured by lipidomics of HNO conditioned medium, are altered in D60 HNOs, suggesting the MAPT R406W mutation may induce lipid dyshomeostasis at an early time point. Therefore, our observations of increased GRAMD1B expression, filipin, and lipid droplets in mutant HNOs at D120 may be a result of early lipid dyshomeostasis observed at D60. We further demonstrate overexpression of GRAMD1B can increase filipin, lipid droplets, and p62 puncta in control HNOs suggesting cholesterol dyshomeostasis may be further exacerbated by increased GRAMD1B expression. Importantly, GRAMD1B has been shown to alter the PI3K-pAKT pathway, which, if activated, can block autophagy<sup>78,79</sup> . We find PI3K, p-AKT, and the number of p62 puncta is increased in mutant HNOs compared to control HNOs, suggesting both the PI3K-pAKT pathway is activated and autophagy is being blocked. We further demonstrate overexpression of GRAMD1B can activate the PI3K-pAKT pathway and block autophagy, as indicated by increased PI3K, p-AKT, and p62; while knockdown of GRAMD1B can decrease PI3K, p-AKT, and the p62 puncta in iPSC-derived neurons from a healthy patient donor. Lastly, we observe that mutant HNOs exhibit an increase in tau phosphorylation compared to control HNOs. We show that overexpression of GRAMD1B can increase CDK5R1, the regulatory subunit of CDK5 kinase known to phosphorylate tau protein<sup>80</sup> and increase phosphorylated tau, while knockdown of GRAMD1B can reduce phosphorylated tau and CDK5R1 expression in iPSC-derived neurons and control HNOs. Together our data suggests that the MAPT R406W mutation may induce lipid dysomeostasis, which may trigger an increase in GRAMD1B expression. Increased GRAMD1B expression may alter cholesterol transport, increase both free cholesterol and CE, activate the PI3K-pAKT pathway to block autophagy, and increase CDK5R1 expression; all of which may contribute to increased tau phosphorylation and accumulation. In this way, GRAMD1B plays a role in diseaseassociated mechanisms, such as lipid dyshomeostasis, autophagy dysfunction, and tau phosphorylation; and may be a player in neurodegenerative diseases such as FTLD and AD. The use of HNOs without the tau mutation and our other in-vitro models without a tau mutation validates our findings thatGRAMD1B can also affect tau processing and lipid homeostasis (Fig. 7, Fig. 8a–h, Supplementary Figs. 5, 8). The study of GRAMD1B function in sporadic tauopathy cases is interesting, and we allude to that importance by showing GRAMD1B also changes in human AD cases without a tau mutation (Supplementary Fig. 6). Unfortunately, this would require more extensive data that is outside the scope and limitations of the current manuscript. Importantly, to validate our finding that GRAMD1B may be altered in a clinical setting, we show that GRAMD1B is also elevated in human post-mortem brain 

Test, two-tailed P-value. Exact p-values are provided in the Source Data File. i Representative images of autophagy reporter FUW-mCherry-GFP-LC3 in iPSCderived neurons with CONTROL, GRAMD1B OE, or GRAMD1B SH in the presence of 400 nM BAFA1 for 12 hrs. Co-staining with p62 is shown in white. Scale bar 5 μm. j, k Quantification of yellow punctate (j) and p62 punctate (k). j n = 44 CT cells; 51 OE cells; 46 SH cells; k n = 42 CT cells; 32 OE cells; 35 SH cells. j, k Three independent experiments were performed. * P < 0.05, ** P < 0.01, *** P < 0.001, **** P < 0.0001, One-Way ANOVA. Exact p-values are provided in the Source Data File. l, Ratio of red (autolysosome) to yellow (autophagosome) puncta in n = 24 CT cells; 35 OE cells; 24 SH cells. P = 0.0081 (CT vs. OE); P = 0.0002 (CT vs. SH), Mann-Whitney Test, two-tailed P-value. c–h, j–l Data are shown as mean ± SEM. Source data and exact p-values are provided in the Source Data File. 

samples of patients with FTLD and AD, as well as PS19 tau mice, which suggests GRAMD1B may play an early role in disrupted cholesterol transport and lipid regulation of neuronal populations in FTLD and AD pathogenesis. 

Lipid dyshomeostasis has been found in MAPT R406W mutant HNOs and FTLD as well as AD and related dementias<sup>4,10</sup> , including the dysregulation of cholesterol biosynthesis, uptake, storage, and transport. Importantly, lipid dyshomeostasis correlates with tau pathology and cognitive deficits in these diseases<sup>6,8,29</sup> . However, the molecular mechanisms underlying this correlation remain unknown. Using scRNA-seq, we found that genes (e.g., GRAMD1B, VEGFB, MIAT, COMT, NRP1, DSEL, NR2F2, HMGCS1, and LDLR)<sup>9,58,66,69–71</sup> and biological pathways related to lipid metabolism are increased in excitatory neurons of MAPT R406W mutant HNOs compared to isogenic control HNOs (Fig. 4a, b and Supplementary Fig. 2a–c). The shotgun lipidomic analysis of lipid species in HNO culture media revealed decreased free cholesterol and increased CE as well as alterations of other lipid species in MAPT R406W mutants compared to controls as early as D60 (Fig. 5a–i). A potential reason for decreased free cholesterol in the culture media of mutant heterozygous HNOs is that they exhibit a reduction in cholesterol efflux. The reduction in cholesterol efflux may be a result of cholesterol being transported from the plasma membrane to the endoplasmic reticulum by proteins such as GRAMD1B and therein converted to CE. This theory aligns with our observation of increased CE in the culture media of mutant heterozygous HNOs, which might be a compensatory effect of overloaded CE and free cholesterol in the cell body. These changes can begin at an early time point, such as Day 60, and be exacerbated by Day 120, which is evidenced by increased lipid droplets and filipin in mutant heterozygous HNOs compared to controls at Day 120 (Fig. 5j–n). Further characterization of the levels of GRAMD1B, free cholesterol, and CE in human brains of FTLD and AD cases validated our findings in HNOs, also suggesting that increased GRAMD1B is found in tandem with increased filipin and lipid droplets. However, the levels of GRAMD1B, filipin, and lipid droplets were significantly lower in PHF1+ cells compared to PHF1- cells (Fig. 6d and Supplementary Fig. 6). The decreased GRAMD1B, filipin, and lipid droplets in PHF1 + cells suggest that tanglelike tau pathology may induce a compensatory response by reducing the burden of GRAMD1B, filipin, and lipid droplets in those neurons, which may make them less vulnerable to pathological tau toxicity. This explanation is consistent with previous publications<sup>81,82</sup> . 

Importantly, our findings of altered lipid profiles and increased tau phosphorylation in HNOs with MAPT mutations coincide with findings from previously published literature using HNO models to study MAPT gene mutations<sup>4,5</sup> . One study which combined HNOs with the MAPT R406W and the MAPT V337M mutation has identified lipid dyshomeostasis is a prominent characteristic of their mutant HNOs<sup>4</sup> . The scRNA-seq data within their study highlighted cholesterol-related changes in astrocytes, while glycolytic changes were highlighted in neuronal populations. However, no further investigation into the functional activity of HNOs, autophagy function, lipid droplet 

Nature Communications |  (2025) 16:3312 

12 

Article 

https://doi.org/10.1038/s41467-025-58585-w 



<!-- Start of picture text -->
ae puso cr nist b i peepuso.cr was<br>i | Ba<br>z . d . be . I<br>5 g EO or alsa i ° Fo or iae<br>20 = 150) +<br>. “ine » He<br>h 150) Pp 150-<br>q<br>rt<br>9 3 a &<br>HN<br>Bi mo.<br><!-- End of picture text -->

accumulation, or mechanism of tau phosphorylation was performed. To provide insight for the potential source of cholesterol in our HNO models that may be contributing to lipid dyshomeostasis, we used the scRNA-seq data to investigate the expression of genes related to cholesterol synthesis, HMGCS1, and SREBF2, as well as APOE in all cell types. Our scRNA seq data showcase that all cell types expressing cholesterol biosynthesis genes, SREBF2 and HMGCS1 (Supplementary 

Fig. 3a–f); and that Day 120 HET HNOs exhibit a reduction in expression of APOE in Astrocytes, although not statistically significant (Supplementary Fig. 3g). The data suggests that Astrocytes may be the cell source of cholesterol in our HNO models. Therefore, future studies with iPSC-derived co-cultures of neurons and astrocytes are warranted. Previously reported DEGs in astrocytes of mutant HNOs<sup>4</sup> were also investigated in our Astrocyte population (Supplementary Fig. 3g). 

Nature Communications |  (2025) 16:3312 

13 

Article 

https://doi.org/10.1038/s41467-025-58585-w 

Fig. 8 | AI-3d Inhibitor of GRAMD1B reduces lipid dyshomeostasis, autophagy, and tau phosphorylation. a, i Representative images of immunostaining of (a) WT and (i) HET HNO treated with DMSO (left panels) or with 3 mM of AI-3d compound (right panels) for one week. HNOs were probed with filipin (blue), lipid droplets (green), and nuclei were stained with Draq5. In addition, HNOs were probed for PI3K (green), p-AKT (green), p62 (magenta), 12E8 (red), and CDK5R1 (red), nuclei are stained with Hoechst33342 dye. Quantitation of HNOs for (b, j) free cholesterol by filipin, c, k lipid droplets by LipidSpot 488, d, l PI3K, e–m p-AKT, f, n p62, (g, o) 12E8, and (h, p) CDK5R1. For WT HNO’s: b, c n = 4 CT; 5 AI-3d HNO; d–f, h n = 4 CT; 4 AI-3dHNO; g n = 5 CT; 5 AI-3dHNO; *P < 0.05, **P < 0.01, ***P < 0.001, ****P < 0.0001, (CT vs. AI-3d), t test. For HET HNO’s: j, l–n, p n = 4 CT; 4 AI-3d HNO, *P < 0.05, 

However, we did not observe increased expression of the reported genes. The changes in our observations compared to the previously reported DEG’s may be due to differences in culture methods and time points at which HNOs were studied, which may yield different cell type populations and a different number of astrocytes. 

Bulk RNA-seq of human MAPT p.R406W carriers and unrelated control cases has revealed the expression of several autophagy markers are significantly reduced in the disease<sup>83</sup> , suggesting MAPT mutations can induce autophagy dysfunction at early stages of tauopathies. Growing evidence demonstrates that dysfunctions in autophagy, lipid metabolism, and tau clearance are interconnected<sup>37,38</sup> , which may contribute to the development and progression of AD and FTLD. To investigate the direct relationship between GRAMD1B, lipid dyshomeostasis, tau phosphorylation, and autophagy, we modulated GRAMD1B in iPSC-derived neurons and HNOs. We found alteration of GRAMD1B levels could change the levels of tau phosphorylation, alter autophagy-related proteins PI3K, p-AKT, p62; and alter CDK5R1 (Fig. 7 and Supplementary Figs. 8–10). Blocking autophagic flux by Bafilomycin A1 increases tau and lysosomal lipid accumulation<sup>84</sup> , while increased cholesterol and CE impairs autophagy function and tau degradation<sup>18,27</sup> . Interestingly, we found the number of p62 puncta/ cell, an indicator of autophagic flux block, significantly increased in both the GRAMD1B overexpression group and cholesterol-treated group compared to the control group in both primary neuronal culture (Supplementary Fig. 8e–g). Using an autophagy reporter, FUWmCherry-GFP-LC3, we further validated the block of autophagy flux evidenced by increased yellow puncta in the presence of GRAMD1B overexpression compared to the control in iPSC-derived neurons, mouse neuroblastoma, and HNOs (Fig. 7i–k and Supplementary Figs. 8k–m, 9)); however, knockdown of GRAMD1B promoted autophagy flux. Our results suggest that GRAMD1B may regulate the PI3K/pAKT pathway and autophagic flux, contributing to the accumulation of CE and pathological tau species in neurons. 

Increases in neuronal CE drive ptau accumulation in hiPSCsderived AD neurons<sup>18–21</sup> ; while statins, a class of lipid-lowering medications, reduce tau pathology in animal models of tauopathy<sup>19</sup> and in cerebrospinal fluid (CSF) from AD patients<sup>20</sup> , and genetic inhibition of CE by acetyl-CoA acetyltransferase 1 (ACAT1) reduces tauopathy in an AD-mouse model<sup>21</sup> . These data suggest that CE could be an upstream driver of tau pathology and that neuronal CE may be a therapeutic target to prevent aberrant ptau accumulation in AD and potentially other tauopathies. CE accumulation could be due to the dyshomeostasis of lipid transport<sup>35,36</sup> and/or the dysfunction of autophagy to degrade CE<sup>37,38</sup> . In this study, we found that GRAMD1B, a nonvesicular cholesterol transporter, may alter cholesterol homeostasis by increasing free cholesterol and lipid droplets. Our results suggest that GRAMD1B could be another potential therapeutic method against FTLD and AD, in which dysfunctions in the autophagy, lipid metabolism, and tau pathology contribute to the pathogenesis of these diseases. AI-3d has been found to inhibit cholesterol uptake and maintain lipid homeostasis<sup>40,66</sup> . Importantly, we show thatthe Aster inhibitor, AI3d can rescue lipid dyshomeostasis, autophagy dysfunction, and tau phosphorylation found in mutant heterozygous HNOs and further 

**P < 0.01, ***P < 0.001, t test, (CT vs. AI-3d); k n = 4 CT; 4 AI-3d HNO, P = 0.0571 (CT vs. AI-3d), Mann-Whitney, two-tailed P-value; o (n = 3 CT; 3 AI-3d HNO) P = 0.0323 (CT vs. AI-3d), t test, two-tailed P-value. Exact p-values are provided as a source data. a Scale bar, 20 µm; (i) Scale bar, 10 µm. q–t Effect of the Aster inhibitor, AI-3d, on the number of excitatory neurons (CTIP2-positive cells (red, q, s), and SATB2-positive cells (red, r, t)) in HNOs. Scale bar, 50 µm. Nuclei were stained by Hoechst33342 (blue). Quantification was performed with QuPath. (q) n = 6 CT; 5 AI-3d HNO, (r) n = 6 CT; 4 AI-3d HNO, (s) n = 4 CT; 5 AI-3d HNO, (t) n = 4 CT; 4 AI-3d HNO, N.S: not significant, t test, two-tailed P-value. b–h, j–t Data are shown as mean with SEM. Exact p-values and source data are provided as a Source Data file. 

decrease levelsin control neuralorganoids without the MAPT mutation (Fig. 8). However, one limitation is that the AI-3d inhibitor targets all Aster proteins, including GRAMD1B, GRAMD1A, and GRAMD1C<sup>85</sup> . Although it is the only available inhibitor for the Aster family of proteins, an inhibitor that can specifically target GRAMD1B is warranted in future studies. 

Increased phosphorylation of tau has been observed in HNOs and iPSC-derived neurons with the MAPT mutations<sup>5,86</sup> . In addition, early dysfunction of glutamatergic neuronal networks is highlighted in previous studies of MAPT V337M HNOs<sup>5</sup> . Findings in iPSC-derived neurons with MAPT V337M mutations also exhibit impaired control of spontaneous activity<sup>54</sup> . Our results further contribute to evidence that MAPT mutations alter functional activity in vitro. Using MEA extracellular recordings, we found the neuronal activity decreased in mutant heterozygous HNOs compared to controls, which was evidenced by decreased firing rate and spike numbers. Also, burst activity was altered in mutant organoids compared to isogenic control, with increased interburst intervals and decreased burst firing (Fig. 3). Our results suggest the MAPT R406W mutation may inhibit neuronal activity and disrupt the neuronal network. Our findings coincide with previous literature suggesting tau models can exhibit downregulation of neuronal activity<sup>53,54</sup> . The MAPT R406W mutation also appears to have a profound effect on the cellularity of mutant HNOs, with fewer excitatory neurons and much larger numbers of inhibitory neurons (Fig. 1e, f), which may contribute to decreased neuronal activity. Our findings are also consistent with reduced neuronal activity in tau transgenic mice<sup>53</sup> and the negative correlation of tauopathy measured by PET tau tracer with neuronal activity measured with FDG PET<sup>87</sup> . The hypoexcitability induced by tau pathology is different from the hyperactivity induced by APP or PSEN mutations<sup>88–90</sup> , which increases Aβ pathology in AD. The potential reason of reduced neuronal activity in neurons accumulated with pathological tau is the repression of translation<sup>91</sup> by abnormal tau accumulation. Some limitations in our functional studies include a lack of spatial resolution of our recordings as well as limited time course recordings, which may aid our understanding of functional activity changes over time in our HNO models. Lastly, due to the use of MEA, our analysis is performed based on channel activity and is more appropriate for understanding local field potential (LFP) changes than single unit (aka single cell) functional activity. Further investigation of molecular mechanisms underlying MAPT R406W mutation-induced hypoexcitability is warranted. 

The HNO model has been shown to recapitulate some of the key pathological features of AD and offers greater complexity and translational potential as compared to conventional cell and animal models<sup>92–95</sup> . Thus, it may be used as a complementary model for animal models. However, established unguided methods of spontaneous HNO culture, including the one used in this study<sup>48</sup> , may introduce variability, stress, and cell death<sup>96</sup> . We minimize variability by choosing similar sizes of healthy embryoid bodies during the encapsulation stage and for experiments. Recent advances using the AggreWell™800 Microwell or similar culture plates have provided easy and reproducible production of HNOs<sup>96</sup> . Importantly, we have applied this 

Nature Communications |  (2025) 16:3312 

14 

Article 

https://doi.org/10.1038/s41467-025-58585-w 

culture method and can reproduce several of our initial findings using IF with two different culture methods. Despite the limitations of organoid-based models, HNOs that incorporate microglia promote maturation<sup>97</sup> and provide unique advantages as in vitro neuroimmune models<sup>98–103</sup> , which are increasingly becoming utilized. It should be noted that there are no microglia in our culture based on scRNA-seq data (Fig. 1). Given the important role of microglia in regulating tau propagation<sup>104</sup> and neuron-glia communications in neurodegenerative diseases<sup>105–107</sup> , microglia will be incorporated into the culture of HNOs in the future. In addition, our current protocol of HNO culture does not incorporate a vascular system or mature oligodendrocytes, which have been demonstrated to play an important role in neurodevelopment and neurodegenerative diseases like AD<sup>108</sup> . Future studies with these two components in the HNO culture protocols<sup>109</sup> warrant further consideration. 

Most hiPSCs-derived neurons and HNOs express very low levels of 4-repeat (4 R)-tau isoforms that are normally expressed in the adult brain. In this study, we also observed 3R-tau, not 4R-tau, is the dominant isoform in our HNO culture, evidenced by quantitative RT-PCR and WB assay (Supplementary Fig. 1). Recently, modeling 4 R tauopathy in human neurons<sup>53,83,110,111</sup> and astrocytes<sup>110</sup> has been implemented, which provides a unique platform to investigate the molecular and cellular mechanisms underlying the development and progression of tau pathology with both 3R- and 4R-tau isoforms as seen in FTLD and AD patients. These methods include miRNA-induced neuronal reprogramming, iPSCs with MAPT P301S/E10 + 14/E10 + 16 or S305 mutations, and CRISPR editing of splicing sites of exon 10 in MAPT. The lack of 4R-tau may be also due to the nature of developmental organoid culture lacking the aging phenotype. Progerin has been previously demonstrated to induce late-onset age-related disease features in human iPSC-based disease models<sup>112</sup> . In addition, due to the limitation in the availability of hiPSCs with the MAPT R406W mutation, we used the same gender of hiPSCs to generate HNOs and a different patient line for the MAPT R406W homozygous iPSC line, this limitation should be considered for sex-dependent effects of GRAMD1B in FTLD and AD, which has been shown in animal models and human populations<sup>113–115</sup> . Future studies with 4 R tau or the aging phenotype, as well as iPSCs with both genders, are warranted. 

In conclusion, we demonstrate thatpatient-derived HNOs can be a complementary model to phenocopy lipid dyshomeostasis, autophagy dysfunction, and tau phosphorylation in FTLD. Importantly, we identified GRAMD1B as a player in the regulation of autophagy, lipid homeostasis, and tau pathology in neuronal populations of FTLD and AD. Our results suggest that GRAMD1B could be another potential therapeutic target against FTLD and AD. 

## Methods 

All experiments follow approved animal protocols by the national guidelines provided by the National Institutes of Health (NIH) and by the Institutional Animal Care and Use Committee (IACUC) of the Ohio State University. 

### Human iPSC culture 

Human iPSC lines were requested from the Tau consortium including iPSC F11362.141C11(WT: CRISPR-Cas9 edited isogenic control), iPSC F11362.141F10 (HET: MAPT R406W/R406R heterozygous), and iPSC GIH-143 (HOM: MAPT R406W/R406W homozygous). These iPSC lines were maintained at 37 °C and 5% CO2 in iPSC medium complete (Thermo #A3349401) with antibiotics (Gibco #15240062) on Vitronectin coated dishes (Thermo #A14700) until ready for embryoid body (EB) formation. The iPSCs were passaged once 75–80% confluent with ReLeSR™ (StemCell Technologies #100-0483) into iPSC medium with 1:1000 ROCK inhibitor Y-27632. The rock inhibitor was removed completely the following day. The iPSC culture was maintained with fresh media changes every other day. 

### Human neural organoid (HNO) culture 

HNOs were formed according to previously published protocols<sup>48,116</sup> . Briefly, when iPSC dishes were 75–80% confluent, they were scored into equally sized patches using StemPro™ EZPassage™ Disposable Stem Cell Passaging Tool (Thermo #23181010) and transferred into EB induction Medium with 1:1000 Rock Inhibitor. The next day Rock inhibitor was removed. On Day 7, EBs were transferred into the Neuroectoderm Induction Medium. The size of the EB and formation of the neuroectoderm was monitored closely. On Day 13, EBs of the same shape and size were encapsulated into Matrigel droplets (Corning #CLS354230) and incubated in an HNO expansion medium. After 3 days in the HNO expansion medium, organoids were placed on a rotating shaker with an HNO growth medium. Media was half changed every other day until organoids were ready to be used for experiments. HNOs of similar size and shape were selected for each experiment. HNO size was assessed by measuring their longest diameter with ImageJ software (version 1.53t). Statistical analysis and plots were generated using GraphPad Prism (version 9.5.1). Medium components are provided as a supplemental file (Supplementary Data 5). 

### Single-cell dissociation and scRNA-seq 

On Day 72 and Day 120, ten healthy HNOs of similar size were selected from each line. Time points were selected based on previous literature that utilizes neural organoids for immunostaining and transcriptomic analysis4,5,47, suggesting these are time points at which changes in organoid maturation can be observed. Similarly, cell type expression of neuronal markers and tau protein were probed for HNOs used in this study by immunostaining. Five HNOs were combined to form one technical replicate. Two technical replicates were sequenced for each genotype. Each technical replicate was gently dissociated following the Single Cell Preparation Guide established by 10 × genomics. Approximately 10,000 live cells were used to generate scRNA-seq libraries with the 10 × chromium single-cell 3′ V2 library kit (10 × Genomics) according to the manufacturer’s instructions, and paired-end sequencing was performed with a NovaSeq6000 S2 flow cell using an Illumina Novaseq6000 sequencer. 

### Analysis of scRNA-seq data 

All codes used for scRNA-seq data processing and analysis are made available at https://github.com/eturkes/acosta-organoid-scRNAseq. Each sample was independently preprocessed using the standard 10x Genomics Cell Ranger pipeline and then further underwent QC for outliers in library size, number of unique genes, and proportion of mitochondrial reads. The data was then merged and normalized using SCTransform<sup>117</sup> . Broad cell types were annotated using the R package RCAv2<sup>118</sup> with the transcriptome of human primary cortical cells generated in ref. 47 as a reference. RCAv2 facilitates the alignment of multiple datasets, including the generation of a supervised UMAP, the coordinates of which describe the relationship of a cell in accordance with annotations in the reference dataset rather than other factors of variation. This improved the ability to annotate clusters produced by the Seurat Shared Nearest Neighbor (SNN) method using marker genes for the broad annotations found in the Bhaduri dataset (Supplementary Data 1). 

For subclustering within broad cell types, we opted for more unbiased methods to capture fine differences in cell types and cell states that might arise between different genotypes and time points. We, therefore, subset each broad cell type and created conventional UMAPs followed by the application of ClusterMap<sup>119</sup> to conservatively assign annotations across genotypes and time points. An alternative to integration methods, ClusterMap avoids low-confidence merging of clusters, allowing us to focus downstream analysis on only the most comparable clusters between genotypes and time points in terms of shared cell type. Annotation was again performed using fine-grained annotations from the Bhaduri dataset. 

Nature Communications |  (2025) 16:3312 

15 

Article 

https://doi.org/10.1038/s41467-025-58585-w 

Cell-type-specific gene expression and enrichment analysis Differential expression (DE) analysis was performed using a pseudobulking approach to account for biological replication, where librarycorrected integer counts following SCTransform normalization were summed per sample, filtered for lowly expressed genes, re-normalized for the new pseudobulk library, and then transformed into log2 CPM (counts per million). We opted for the limma trend method<sup>120</sup> for differential expression, which provides moderated t and F statistics for gene expression data. For each broad or sub-cell type, we used limma to run a linear regression model within each timepoint for all three pairwise comparisons between the three genotypes, applying multiple testing corrections for both genes and a number of comparisons. We focused primarily on differentially expressed genes (DEGs) that showed significance in several different comparisons, for example, those upregulated in HET vs. WT, HOM vs. HET, and HOM vs. WT, which are effectively genes that increase in expression with the mutation status of the sample. DEGs from these comparisons are represented in heatmaps of log2 CPM expression scaled from – 1 to 1 per row, to emphasize differences in expression between genotypes. A row-wise dendrogram reflects standard hierarchical clustering performed on these scaled values. The expression values in violin plots are unscaled log1p counts from single cells after SCTransform normalization. 

For gene-set enrichment (GSE) analysis, we started with the log2 CPM counts from the pseudobulking step, using these counts as input to the ssGSEA algorithm of the R package GSVA<sup>121</sup> to test for enrichment of GO and Reactome terms. ssGSEA works by ranking each gene by expression and then comparing cumulative distribution functions of genes within and outside of each gene set to calculate an enrichment score. This results in a gene set by sample matrix, which can then be tested for differential enrichment using the same limma workflow as for DEGs. To reduce multiple testing burden and improve ease of interpretation, prior to running ssGSEA, we removed GO terms with directionality modifiers such as up/downregulation, removed gene sets with more than 75% overlap, and only kept gene sets with between 5 and 50 genes detected in our dataset. As with the DEG analysis, significance was defined at the adjusted p < 0.05 level. 

### Immunofluorescence (IF) staining of HNOs 

At each experimental timepoint, HNOs were fixed in 4% PFA at 4 °C overnight. HNOs were washed with 1 × PBS and underwent a sucrose gradient. Once HNOs sunk, they were embedded in OCT by using chilled 2-methylbutane, surrounded by a slurry of methanol and dry ice. HNOs were stored at − 80 °C until needed. HNOs were sectioned into 25 μm frozen sections for IF staining. Frozen sections from HNOs were dried for 15 min at 37 °C. Sections were incubated with acetone for 12 min at − 20 °C. Afterward, sections were washed with 1x PBS. Sections were incubated with 10 mM sodium citrate antigen retrieval buffer (pH6.0) at 95 °C for 12 min. After antigen retrieval, the sections were washed by 1x PBS and blocked with 10% donkey serum in 0.1% PBS Triton-X 100 (PBST) for 1 h at room temperature. Primary antibody incubations were performed overnight at 4 °C. On the second day, sections were washed three times by 0.1% PBST and then incubated with secondary antibodies (1:1000) at room temperature for 2 h. After three washes with 1x PBS, nuclei were stained with 5 µg/mL Hoechst33342 in 0.3% PBST for 5 min at room temperature. Sections were sealed with Fluoromount-G Mounting Medium and were imaged with a Zeiss Axio Observer microscope. Antibodies used for IF staining of HNOs include: SOX2 (1:250) (Biolegend: #656102), PAX6 (1:250) (Biolegend: #901301), TBR1 (1:50) (Proteintech: #20932), Ki67 (1:10) (DSHB: #AFFN-Ki67-3E6-s). SATB2 (1:200) (Abcam: #AB92446), CTIP2 (1:200) (Abcam: # AB240636), NeuN (1:250) (Millipore: #ABN14), GAD1 (1:200) (R&D Systems: #AF2086), TauC (1:8000) (Dako: #A0024), Tau (1:200) (Biolegend: #850602), GFAP (1:10,000) (Sigma: #G9269), 

OLIG2 (1:100) (R&D: #AF2418), PHF1 (1:2500) (a generous gift from Dr. Peter Davies), GRAMD1B (1:500) (Proteintech: #24905), and p62 (1:500) (Abnova: # H00008878-M01), Pi3K p85 (1:250) (Abcam: #ab191606), p-AKT (1:1000) (Cell Signaling Technology: #13038 T), HMGCS1 (1:1000) (Abcam: #ab155787), SREBP2 (1:200) (Novus Biologicals: #74543), p35 (CDK5R1) (1:500) (Proteintech: #67503-1-Ig). Antibodies were validated by the company whose information is provided in the methods. Validation of GRAMD1B antibody for immunostaining was performed using GRAMD1B KO intestinal scrapings from mouse who have been gene-edited to knockout GRAMD1B and were kindly shared by Dr. Peter Tontonotz. The PHF1 antibody was kindly provided by Dr. Peter Davies and has been extensively validated by previous publications as described in the link: https://www. alzforum.org/antibodies/tau-phos-ser396ser404-phf-1. 

### Micro-Electrode Array (MEA) measurements of functional activity 

MEA probes (Alpha MED Scientific, MED-P515A) were coated with 0.005% polyethyleneimine and 2 μg/mL laminin prior to recording. Spontaneous extracellular field potentials in whole-brain HNOs were acquired with a 64-channel MEA system (MED64 system, Alpha MED Scientific) at a sampling rate of 20 kHz/channel and at 37 °C using a temperature controller device. HNOs were transferred from the culture to the center of the probe containing the 4 × 4 channel array with 150 μL conditioned organoid culture medium on Day 55. Three-minute recordings were captured from four healthy HNOs at Day 75. Spike data were imported into MED64 Mobius Offline software (version 1.4.5), and electrophysiological (EP) metrics were determined. To assess the waveform of recorded signals from HNOs, the means and standard deviations of waveform variables were determined by the Waveform Comparison function using NeuroExplorer (Version 5.0) software. Detected spikes were displayed by using the Detect Spikes function using NeuroExplorer (Version 5.0) software and displayed under-recorded signals using the 1D Data Viewer tool. 

### Western Blot (WB) of HNOs 

Individual HNOs were collected into cryo-vials, from which the medium was completely removed prior to storing at -80 °C until used. Samples were prepared by gently dissociating HNOs with 1 × RIPA containing 1% Protease and Phosphatase inhibitor cocktail (Cat#78441, ThermoFisher Scientific) and 1 mM phenylmethyl-sulfonyl fluoride (PMSF, Cat#P7626, Sigma-Aldrich). After dissociation, samples were centrifuged at maximum speed (16,400 × g), and the supernatant was collected as the HNO lysate. Protein concentration was measured using the Pierce BCA Protein Assay Kit (Thermo: #23228). Individual HNO samples were separated by running 10 µg protein lysates on 4–12% Bis-Tris precast polyacrylamide gels and blotted using nitrocellulose blotting membranes. Target proteins were probed with primary antibodies overnight at 4 °C on a shaker. The membranes were incubated with Li-Cor fluorescent secondary antibodies for 1 h at room temperature. The membranes were then imaged using a Li-Cor Imager. Protein expression was probed using either Ms PHF1 antibody (a generous gift from Dr. Peter Davies) or Rb Tau C (DAKO: #A0024), and GAPDH (Rabbit anti-GAPDH, Proteintech: #60004-1-Ig; Mouse antiGAPDH, Proteintech: #10494-1-AP) as an internal control. Licorfluorescent secondary antibodies were used for visualizing protein bands using a Licor imager. Protein bands were quantitated using ImageStudio (version 5.2.5). Statistical analysis and plots were generated using GraphPad Prism (version 9.5.1). 

### Lipidomic analysis of HNO culture media 

Lipid species were analyzed using multidimensional mass spectrometry-based shotgun lipidomic analysis<sup>122</sup> . Two milliliters of cell culture medium were accurately transferred to a disposable glass 

Nature Communications |  (2025) 16:3312 

16 

Article 

https://doi.org/10.1038/s41467-025-58585-w 

culture test tube, respectively. A premixture of lipid internal standards (IS) wasadded prior to conducting lipid extraction for quantificationof the targeted lipid species. Lipid Standards include: 

Internal lipid standards: (a) 1,2-Dimyristoleoyl-sn-glycero-3-phosphocholine (di14:1 PC) (all of the lipid internal standards can be purchased from Avanti Polar Lipids, Inc., Alabaster, AL, except as noted), (b) 1,2-Dipalmitoleoyl-sn-glycero-3-phosphoethanolamine (di16:1 PE), (c) 1,2-Dipentadecanoyl-sn-glycero-3-phosphoglycerol (sodium salt) (di15:0 PG), (d) 1,2-Dimyristoyl-sn-glycero-3-phosphoserine (sodium salt) (di14:0 PS), (e) 1,2-Dimyristoyl-sn-glycero-3-phosphate (sodium salt) (di14:0 PA), (f) 1,1′,2,2′-Tetramyristoyl cardiolipin (T14:0 CL), (g) 7,7,8,8-d4-Palmitic acid (d4-16:0 NEFA) (Cambridge Isotope Laboratories, Andover, MA), (h) N-Lauroryl sphingomyelin (N12:0 SM), (i) N-Heptadecanoyl ceramide (N17:0 Cer), (j) 1-Heptadecanoyl-2hydroxy-sn-glycero-3-phosphocholine (17:0 lysoPC), (k) 1,2,3,4-13C4Palmitoyl-L-carnitine hydrochloride (13C4-16:0 CN) (Sigma-Aldrich, St. Louis, MO), (l) Triheptadecenoin (T17:1 TAG) (Nu Chek, Inc. Elysian, MN). Lipid extraction was performed using a modified Bligh and Dyer procedure<sup>123</sup> , and each lipid extract was reconstituted in chloroform: methanol (1:1, v:v) at a volume of 400 µL/mg protein or 80 µL/mL culture medium. 

For shotgun lipidomics, lipid extract was further diluted to a final concentration of ~ 500 fmol total lipids per µL. Mass spectrometric analysis was performed on a triple quadrupole mass spectrometer (TSQ Altis, Thermo Fisher Scientific, San Jose, CA) and a Q Exactive mass spectrometer (Thermo Scientific, San Jose, CA), both of which were equipped with an automated nanospray device (TriVersa NanoMate, Advion Bioscience Ltd., Ithaca, NY). Identification and quantification of lipid species were performed using an automated software program<sup>124</sup> . Data processing (e.g., ion peak selection, baseline correction, data transfer, peak intensity comparison, and quantitation) was performed as described<sup>124</sup> . The result was normalized to the culture medium volume (nmol lipid/mL medium), respectively. 

All lipidomics data has been added to the repository: https://doi. org/10.5281/zenodo.15084587 and can be found on GitHub: https:// github.com/eturkes/acosta-organoid-scRNAseq. 

Dr. Peter Davies), GRAMD1B (Proteintech: #24905), SATB2 (Abcam: #AB92446), and p62 (Abnova: # H00008878-M01), 

### Light emitting diode (LED) array for quenching autofluorescence 

To reduce autofluorescence in human fresh-frozen sections, namely lipofuscin, we performed quenching via LED array as previously described<sup>126</sup> . Briefly, sections were air-dried at 37 °C for 10 min. Sections were fixed with 10% formalin for 30 min and washed three times with 1 × PBS. Then sections were submerged in 1 × PBS and subjected to broad-spectrum LED light (7.5 cm distance from section) overnight at 4 °C for at least 10 h. Quenching of autofluorescence was confirmed by using a Zeiss Axio Observer Microscope. IF staining proceeded directly after, as described above. 

### Photobleaching for multiplexed IF staining 

Chemical photobleaching was used to visualize multiple rounds of staining on one section<sup>127</sup> . The photobleaching solution consisting of 5.8% hydrogen peroxide (Cat# BP2633-500) and 24 mM sodium hydroxide (Cat# S320-1) was made in 1 × PBS. Tissue sections were photobleached overnight under white light at room temperature. Cells were photobleached for 3 h under white light at room temperature. Photobleaching was confirmed by using a Zeiss Axio Observer Microscope. Careful consideration and planning were done regarding the use of different animal species and concentrations for primary antibodies that would be used for Multiplexed IF. 

### Oil Red O staining 

Human brain post-mortem brain sections were air dried at 37 °C for 10 min and fixed with 10% formalin. Then sections were briefly washed with water for 10 min. Oil Red O Staining was performed as previously published<sup>128</sup> . Sections were rinsed with 60% isopropanol and stained with freshly prepared Oil Red O working solution (3.75 mg/mL in 60% isopropanol) for 15 min. Afterward, sections were rinsed with 60% isopropanol. 

### Filipin staining 

### Human postmortem brain tissues 

Human fresh frozen brain blocks were provided by the Banner Sun Health Research Institute<sup>73</sup> , the New York Brain Bank at Columbia University Medical Center<sup>74</sup> , and the Brain Bank & Biorepository at Ohio State University Wexner Medical Center. The demographics of human cases used in this study are listed in Supplementary Data 6. These specimens were obtained by consent at autopsy and have been de-identified and are IRB-exempt to protect the identity of each patient. Frozen sections (10 μm) were cut from frozen blocks of the entorhinal cortex region under RNase-free conditions. 

For staining of free cholesterol in cells, cells were fixed with 4% PFA for 15 min. Cells were washed with cold PBS three times and then incubated with 0.05 mg/ml Filipin in 1 × PBS for 20 min. Cells were rinsed with PBS three times, mounted onto slides, and imaged using a Zeiss Axio Observer Microscope. For staining of free cholesterol in human post-mortem brain tissue and in neural organoid fixed tissue, sections were dried at 37 °C for 10 min. Sections were washed with PBS and incubated with 0.05 mg/ml Filipin in PBS for 20 min. Sections were washed with PBS and cover-slipped for imaging. 

### Lipid droplet staining 

### IF staining of human postmortem brain tissue 

IF staining was performed as previously described<sup>125</sup> . For human postmortem brain sections, samples were dried at 37 °C for 10 min. Sections were fixed by prechilled acetone at − 20 °C for 15 min. Sections underwent antigen retrieval in 10 mM sodium citrate antigen retrieval buffer (pH6.0) at 95 °C for 12 min. Following antigen retrieval, slides were briefly washed with 1 × PBS and then permeabilized with 0.3% PBST for 15 min. Sections were blocked for 1 h with 10% donkey serum in 0.3% PBST. Primary antibodies were incubated overnight at 4 °C. Secondary antibodies were diluted 1:1000 in the blocking buffer and incubated with sections at room temperature for 3 h. Nuclei staining was performed with 5 μg/mL Hoechst33342 in 0.3% PBST for 5 min at room temperature. Autofluorescence was quenched with 0.5 × TrueBlack solution in 70% ethanol for 10 min, followed by three washes with 1 × PBS. Sections were sealed with Fluoromount-G Mounting Medium and were imaged with a Zeiss Axio Observer microscope. Antibodies used for IF staining of human post-mortem brain include: PHF1 (a generous gift from 

Staining for lipid droplets in HNO tissue was performed using Biotium LipidSpot™ 488 (#70065) following manufacturer guidelines. Briefly, staining was performed after HNO fixation, embedding, and sectioning as described above. Sections were dried at 37 °C for 10 min, washed with PBS, and incubated with LS488 in 1 × PBS at a 1:1000 dilution for 20 min. Sections were rinsed with PBS and cover-slipped for imaging. Quantification of lipid droplet staining was performed using Zeiss Zen microscope software (2.6 blue edition). For each organoid section, 10 cells were selected within the cortical plate region, and their mean intensity in the 488 channel was recorded. Due to a lower number of cells with lipid droplet staining in the control organoids, 10 cells were selected for each organoid section to match the number of cells that were able to be visualized with clear lipid droplet staining. 

### Primary mixed culture 

Primary mixed neurons and glial cells were isolated from human MAPT knock-in (hTKI) mice on a C57BL6/J background or wild-type mice on a 

Nature Communications |  (2025) 16:3312 

17 

Article 

https://doi.org/10.1038/s41467-025-58585-w 

B6C3 background at post-natal day 0 (P0). The primary mixed culture was transduced with lentivirus at Day 3 in vitro (DIV 3). For Cholesterol addition to primary neurons, 10x BODIPY-cholesterol was prepared as previously published<sup>129</sup> . On Day 10, in vitro (DIV 10) primary neurons were incubated with 1 × BODIPY-cholesterol for 1 h. After each experiment, primary cells were fixed and stained at DIV 10. Briefly, primary cells were washed with cold DPBS and fixed with 4% PFA for 15 min. After fixation, cells were washed three times with cold DPBS and blocked for 1 h with 10% donkey serum in 0.3% PBST. Cells were then incubated with primary antibody diluted in 10% donkey serum in 0.3% PBST overnight. The following day cells were washed three times with 0.1% PBST and incubated with a secondary antibody diluted in 10% donkey serum in 0.3% PBST for 2 h. Afterward, cells were washed with 0.1% PBST and incubated with 5 μg/mL Hoechst33342 in 0.3% PBST for 5 min at room temperature. Antibodies used for IF staining of primary neurons include: PHF1 (a generous gift from Dr. Peter Davies), GRAMD1B (Proteintech: #24905), and p62 (Abnova: # H00008878-M01). 

lentivirus), or shRNA lentivirus on DIV 4. Lentivirus was replenished with each medium change. On DIV 10, iPSC-derived neurons were treated with 400 nM BAFA1 to block autophagy flux. 12 h after 400 nM BAFA1 treatment, cells were live-imaged using a Zeiss Axio Observer Microscope and assessed for the formation of yellow puncta. 

WT HNOs were treated with the FUW-mCherry-GFP-LC3 autophagy reporter virus for 72 h. Then either control lentivirus (plenti-CT), overexpression lentivirus (pLenti-HA-human GRAMD1B lentivirus), shRNA lentivirus, or scramble shRNA lentivirus was added directly to the culture medium for one week. Lentivirus was replenished with each medium change. HNO were live-imaged using a Zeiss Axio Observer Microscope and assessed for the formation of yellow puncta. 

Co-staining of tissue for p62 was performed as described above, using reagents with no detergent. Yellow and p62 puncta were manually counted using Zeiss Zen microscope software (2.6 blue edition). Statistical analysis and plots were generated using GraphPad Prism (version 9.5.1). 

### Animals 

### GRAMD1B overexpression and knockdown in HNOs 

HNOs were generated according to guidelines provided by the StemCell technologies AggreWell™800 protocol and STEMdiff™ Cerebral Organoid Kit. Briefly, when iPSC dishes were 75–80% confluent, they were dissociated into single cells and added to AggreWell™800 plates at a density of 10,000 cells per microwell in EB Induction Medium complete with 1:1000 Rock inhibitor. The following day Rock Inhibitor was removed. Once EBs were formed, they were carefully transferred to 24-well non-tissue culture-treated dishes for neural induction using Induction Medium. Individual EBs were embedded into Matrigel using Expansion Medium on Day 7, once neuroectoderm formation was observed, and they had grown to a size of ~ 300 – 500 μm. After 3 days in the Expansion Medium, HNOs were placed on a rotating shaker with Maturation Medium. Media was half changed every other day until HNOs were ready to be used for experiments. HNOs of similar size and shape were selected for every experiment. HNOs used for used for GRAMD1B overexpression and knockdown experiments, experiments with autophagy reporter FUW-mCherry-GFP-LC3, AI-3d treatment, and for immunofluorescence were generated following the same protocol. 

GRAMD1B expression in HNOs was performed with lentivirus. For each condition, either control lentivirus (plenti-CT), overexpression lentivirus (pLenti-HA-human GRAMD1B lentivirus), shRNA lentivirus (Sigma MISSION shRNA: TCCCAATGCCATCCAAGTTTG), or scramble shRNA lentivirus (Sigma MISSION shRNA: SHC002) was added directly to the culture medium for 10 days. The pLenti-HA-human GRAMD1B plasmid was kindly provided by Peter Tontonoz at UCLA. Changes in GRAMD1B expression were validated by IF staining. 

### Monitoring autophagy flux with the FUW-mCherry -GFP-LC3 autophagy reporter virus 

Mouse neuroblastoma N2a cells were seeded at a density of 1E5/mL on glass coverslips. Twenty-four hours after seeding, cells were treated with the FUW-mCherry-GFP-LC3 autophagy reporter virus. 72 hrs after virus transduction, mCherry signal was observed, indicating virus transduction was effective. Cells were treated with a control lentivirus (plenti-CT), overexpression lentivirus (pLenti-HA-human GRAMD1B lentivirus), or shRNA lentivirus. 96 h after transduction with the GRAMD1B virus, the cells were treated with 400 nM BAFA1 to block autophagy flux. 21 h after BAFA1 treatment, cells were live-imaged using a ZeissAxio Observer Microscope and assessed for the formation of yellow puncta. 

iPSC-derived neurons were seeded at a density of 1.6E4/ml on glass bottom coverslips (Matek # P35G-0-14-C). Twenty-four hours after seeding, cells were treated with the FUW-mCherry-GFP-LC3 autophagy reporter virus. Cells were treated with a control lentivirus (plenti-CT), overexpression lentivirus (pLenti-HA-human GRAMD1B 

Intestinal scrapings from wild-type (WT) and GRAMD1B knockout (KO) mice were provided by Dr. Peter Tontonoz<sup>40</sup> . PS19 tau mice (Stock No: 008169) and control B6C3 mice (Stock No: 100010) were purchased from the Jackson Laboratory. Mice were housed in a controlled environment (12 h light/dark cycle) with ad libitum access to food and water. All experiments follow approved animal protocols by the national guidelines provided by the National Institutes of Health (NIH) and by the Institutional Animal Care and Use Committee (IACUC) of the Ohio State University. For IF staining experiments, PS19 (n = 10; 6 male and 4 female) and WT mice (n = 9, 4 male and 5 female) at 6 months of age were anesthetized by intraperitoneal administration of 0.1 mg/kg of ketamine (Covetrus North America, NDC Code: 116950703-1) and 0.03 mg/kg of buprenorphine (Par Pharmaceutical, NDC Code: 42023-179-01), Mice were transcardially perfused with 0.05% heparin in 1 × PBS. Brains were collected and fixed in 10% formalin overnight at 4 °C. Brain sections were cryo-sectioned into 20-μm-thick sections by using a cryostat microtome (CM1950, Leica Microsystems) and mounted onto slides. IF staining for mouse sections was performed as described above for human post-mortem brain tissue. 

### RT-PCR of HNOs 

RNA was isolated from HNOs using TRIzol<sup>TM</sup> reagent (Thermo: #15596026) and reverse transcribed using the High Capacity RNA-tocDNA kit (Thermo: #18080-051). qRT-PCR for 4 R and 3 R isoforms was carried out using SybrGreen mastermix with the following primers synthesized by Eurofins, USA: 4 R forward 50-CGGGAAGGTGCAGATAATTAA-30, 3 R forward 50-AGGCGGGAAGGTGCAAATA-30, 4 R3R reverse 50-GCCACCTCCTGGTTTATGATG-30. The 44Ct method was used to calculate the 4 R:3 R ratio by normalizing 4R expression to 3R expression within the same sample. 

### RNAScope HiPlex Assay 

RNAScope smFISH of HNO tissue was performed according to manufacturer guidelines provided by the RNAscope HiPlex12 Ancillary Kit. Briefly, HNO sections were prepared in RNAase-free conditions. Sections were fixed with 4% PFA at room temperature for 1 h and then washed twice by 1x PBS. Sections were dehydrated sequentially by using in 50%, 70%, and 100% high-molecular grade ethanol for 5 min each. Sections were permeabilized using protease IV, provided by the RNAscope HiPlex12 Ancillary Kit. Sections were then incubated with custom probes in an ACD HybEZ II oven for 2 h at 40 °C. Amplification of probes was performed for 45 min. Sections were then incubated with HiPlex Fluoro Tails for 25 min at 40 °C. Nuclei were counterstained with DAPI, provided by the RNAscope HiPlex12 Ancillary Kit, for 30 s. The slides were coverslipped with Fluoromount-G Mounting Medium and imaged using a Zeiss Axio Observer microscope. After 

Nature Communications |  (2025) 16:3312 

18 

Article 

https://doi.org/10.1038/s41467-025-58585-w 

each round, signals were quenched using cleaving buffer provided by the RNAscope HiPlex12 Ancillary Kit and washed twice with 1 × PBS containing 0.5% of Tween20. 

RNAScope analysis was performed using 20x-tile images of HNOs. For image alignment of each round, tile images from each round were stitched and exported as Tiff images. Alignment was performed using the nuclei stained by DAPI. The Extract SIFT Correspondences plugin in ImageJ was used to identify similar features in the images that were to be aligned. The resulting feature coordinates and labels were applied to each image, each channel corresponding to one image, and were transformed using the Landmark Correspondences plugin in ImageJ. For every round to be aligned after round 1, the template image corresponded to the image and channel in which the nuclei (DAPI staining) were imaged for round 1. This resulted in the most efficient alignment, due to the clear nuclei staining whose location remained consistent for each round. After alignment, merging all rounds together was performed using Zeiss Zen microscope software (2.6 blue edition). 

Counting of RNAScope dots was performed using ImageJ and a custom script provided in our Github shared files: https://github.com/ eturkes/acosta-organoid-scRNAseq. Briefly, cortical layers of HNOs were selected as a region of interest. Within each cortical layer, individual cells were identified by their nuclei shape using the Analyze particles plugin in ImageJ (Area size:10–180 μm<sup>2</sup> ). Each cell nuclei identified by ImageJ were saved as a region of interest (ROI) and dilated 1.5x (~ 5 μm increase). RNAScope quantification of individual dots was performed within each dilated ROI. RNAScope dots were identified by using the FindMaxima plugin in ImageJ. Counting of dots within each cell was performed using the Analyze particles plugin in ImageJ (Area size = 1-1 pixel). Quality check of dilated ROI’s and dots being counted was performed for each round. Afterward, NEUN positive cells and their corresponding number of dots for each probe was selected for statistical analysis of GRAMD1B, VEGFB, and NR2F2 probes. NEUNpositive cells were selected if they had greater than or equal to five dots that correspond to NEUN mRNA transcripts and if they were within the size range of 10–20 μm in diameter (average size of a neuron). Statistical analysis and plots were generated using GraphPad Prism (version 9.5.1). 

### iPSC-derived Neurons 

iPSC-derived neurons were generated from neural progenitor cells using WT iPSCs from Allele Biotechnology (ABP-SC-HDFAIPS) by following the StemCell Technologies STEMdiff™ Forebrain Neuron Differentiation Kit (#08600) and the STEMdiff™ Forebrain Neuron Maturation Kit (#08605). 

### Immunoprecipitation of tau from HNO culture medium 

HNO culture medium was collected at Day 120 and Day 60 in culture. 250 μl of culture medium was concentrated down to 100 uL using an Amicon® Ultra-15 Centrifugal Filter Units with a 3 kDa cutoff (UFC900324). The concentrated medium was incubated with a 1:1 mixture of protein A/G agarose beads for 1 h at 4 °C. Then the culture medium was isolated from the beads to eliminate non-specific binding. Culture medium was incubated with the CP27 total tau antibody overnight on a rotator at 4 °C at a ratio of 10 μg of Antibody for every 1000 ug of protein. The following morning, a 1:1 mixture of protein A/G agarose beads was added to the antibody-antigen complex solution for three hours. Afterward, the beads underwent washing and elution into 25 μL of RIPA with PPI and PMSF. 20 μL were loaded onto a gel and probed for CP27, PHF1, 12E8, and TauC. 

[pT181] phosphoTau ELISA KIT (Invitrogen KHO0631). Afterward recordings were read with a SpectraMax plate reader at 450 nm. 

### AI-3d treatment of HNOs 

AI-3d was kindly provided by Peter Tontonoz at UCLA. HNOs were treated with 3 μM AI-3d for one week. The organoid medium was halfchanged every other day, and AI-3d was replenished with each medium change. Afterward, HNOs were fixed with 4% PFA overnight underwent a sucrose gradient from 10% sucrose to 30% sucrose until the organoids dropped to the bottom of the tube. HNOs were in OCT and then sectioned at 25 μm. Staining for Filipin and Lipid droplets was performed as described above. IF staining for related proteins was performed as described above. 

### Statistical analysis and reproducibility 

Each experiment was repeated independently at least three times. For single-cell RNA sequencing on human neural organoids, each independent experiment consisted of two individual replicates per genotype for a total of six samples per independent experiment (12 samples for both independent experiments). Each individual sample consists of 5 human neural organoids. Prism 5 software was used to analyze the data. All data are expressed as mean ± SEM. We performed the D’Agostino–Pearson omnibus normality test to determine whether the data were normally distributed. Then, either t test or nonparametric Mann-Whitney tests were used. All results represent two-sided tests comparing groups of biological replicates. P < 0.05 was considered statistically significant for all measures. For lipidomic analysis, volcano plots were used to identify true discoveries with an FDR set to 5%. 

Sample sizes were based on preliminary data, previous successful experiments routinely performed in the lab, and previous publications utilizing human neural organoids. The sample size is reported in each figure legend. The sample size for quantifying organoids, neurons, and single-mRNA molecules was based on previous publications. For single-cell RNA sequencing analysis, there are 44,697 single cells identified encompassing two timepoints, and 3 genotypes. All experiments consisted of an appropriate number of sections, organoids, neurons, and animals, as listed in the figure legends. A minimum of three independent experiments were repeated with similar results. Staining was performed by at least three individuals. smFISH experimental analysis was performed by a custom script, cells which contained less than 5 single-mRNA molecules (dots) were removed from analysis following previous publication guidelines. Microelectrode array recording analysis was performed on active channels (greater than 5 identified pikes) or otherwise discarded. Experimental groups were assigned based on animal genotype, human case information, and treatment. The size of organoids, culture days, age, and conditions were controlled for between experimental groups. For every experiment, sections, coverslips, and individual cells within each group were selected at random for analysis. Blinding is not relevant to staining experiments as samples are all processed together and under the same conditions. The analysis is blinded if not automated with the appropriate software. The generation of cDNA libraries for single-cell RNA sequencing and analysis was performed blindly using coded samples. Recording of Microelectrode Arrays was performed blindly. smFISH analysis was performed via a custom script for the cortical layer of the organoid and so counting was done without human interference. No data were excluded from the analyses; The experiments were randomized; The Investigators were not blinded to allocation during experiments but were blinded to outcome assessment. 

### Ethics statement 

### ELISA of ptau181 from HNO culture medium 

HNO culture medium was collected at Day 120 and Day 60 in culture. 250 μl of culture medium was spun down 5000 x g for 5 min to remove any debris. Then the ELISA was performed by using the Human Tau 

Human induced pluripotent stem cells were attained from The Tau Consortium, which provides induced pluripotent stem cells (iPSCs) generated from skin biopsies donated by patients with the MAPT R406W mutation. Skin biopsies were collected with written informed 

Nature Communications |  (2025) 16:3312 

19 

Article 

https://doi.org/10.1038/s41467-025-58585-w 

consent and was approved by the Washington University School of Medicine and the University of California San Francisco IRB and Ethics Committee. This along with further information can be found at their website: Tau Consortium - Neural Stem Cell Institute, Rensselaer NY (neuralsci.org). 

### Reporting summary 

Further information on research design is available in the Nature Portfolio Reporting Summary linked to this article. 

## Data availability 

The Single-cell RNA sequencing raw data, cloupe files, data, and analysis generated in this study have been deposited on our GitHub repository via the link: https://github.com/eturkes/acosta-organoidscRNAseq. This data, together with the lipidomic data, is also available via Zenodo under https://doi.org/10.5281/zenodo.15084587 and can be found on GitHub<sup>130</sup> : https://github.com/eturkes/acosta-organoidscRNAseq. The completed metadata worksheet, raw data, and processed data associated with our scRNA-seq datasets from human neural organoids data used in this study are available in the Gene Expression Omnibus (GEO) database under accession code GSE278619. The data generated in this study are provided in the Supplementary Information/Source Data file. Source data are provided as a Source Data file. This includes data from the immunofluorescence, western blot, lipidomics, qRT-PCR, ELISA, MEA, and RNAScope experiments presented in both main and Supplementary Figs. Source data are provided in this paper. 

## Code availability 

ImageJ processing scripts for smFISH are available on our GitHub repository via the link: https://github.com/eturkes/acosta-organoidscRNAseq. In addition, we have made our code citable by obtaining a DOI: Emir Turkes, & dianaacosta11. (2025). eturkes/acosta-organoidscRNAseq: v1.0.0 (v1.0.0). Zenodo. https://doi.org/10.5281/zenodo. 15084587 

## References 

1. Mirra, S. S. et al. Tau pathology in a family with dementia and a P301L mutation in tau. J. Neuropathol. Exp. Neurol. 58, 335–345 (1999). 

2. Spillantini, M. G., Van Swieten, J. C. & Goedert, M. Tau gene mutations in frontotemporal dementia and parkinsonism linked to chromosome 17 (FTDP-17). Neurogenetics 2, 193–205 (2000). 

3. Karch, C. M. et al. A comprehensive resource for induced pluripotent stem cells from patients with primary tauopathies. Stem Cell Rep. 13, 939–955 (2019). 

4. Glasauer, S. M. K. et al. Human tau mutations in cerebral organoids induce a progressive dyshomeostasis of cholesterol. Stem Cell Rep. 17, 2127–2140 (2022). 

5. Bowles, K. R. et al. ELAVL4, splicing, and glutamatergic dysfunction precede neuron loss in MAPT mutation cerebral organoids. Cell 184, 4547–4563 (2021). 

6. Mori, T. et al. Cholesterol accumulates in senile plaques of Alzheimer disease patients and in transgenic APP(SW) mice. J. Neuropathol. Exp. Neurol. 60, 778–785 (2001). 

7. Wolozin, B. Cholesterol and Alzheimer’s disease. Biochem. Soc. Trans. 30, 525–529 (2002). 

8. Di Paolo, G. & Kim, T. W. Linking lipids to Alzheimer’s disease: cholesterol and beyond. Nat. Rev. Neurosci. 12, 284–296 (2011). 

9. Abisambra, J. F. et al. LDLR expression and localization are altered in mouse and human cell culture models of Alzheimer’s disease. PLoS ONE 5, e8556 (2010). 

10. Farmer, B. C., Walsh, A. E., Kluemper, J. C. & Johnson, L. A. Lipid droplets in neurodegenerative disorders. Front. Neurosci. 14, 742 (2020). 

   - Yang, D. et al. Lipid metabolism and storage in neuroglia: role in brain development and neurodegenerative diseases. Cell Biosci. 12, 106 (2022). 

11. 

   - Kim, W. S. et al. Lipidomics analysis of behavioral variant frontotemporal dementia: A scope for biomarker development. Front Neurol. 9, 104 (2018). 

12. 

   - Phan, K. et al. Uncovering pathophysiological changes in frontotemporal dementia using serum lipids. Sci. Rep. 10, 3640 (2020). Ahmed, R. M. et al. Systemic metabolism in frontotemporal dementia. Neurology 83, 1812–1818 (2014). 

13. 

14. 

15. Godoy-Corchuelo, J. M. et al. Lipid metabolic alterations in the ALS-FTD spectrum of disorders. Biomedicines 10, https://doi.org/ 10.3390/biomedicines10051105 (2022). 

16. Williams, D. M., Finan, C., Schmidt, A. F., Burgess, S. & Hingorani, A. D. Lipid lowering and Alzheimer disease risk: A mendelian randomization study. Ann. Neurol. 87, 30–39 (2020). 

   - Bellenguez, C., Grenier-Boley, B. & Lambert, J. C. Genetics of Alzheimer’s disease: where we are, and where we are going. Curr. Opin. Neurobiol. 61, 40–48 (2020). 

17. 

   - van der Kant, R. et al. Cholesterol metabolism is a druggable axis that independently regulates tu and amyloid-beta in iPSCderived Alzheimer’s disease neurons. Cell Stem Cell 24, 363–375 (2019). 

18. 

   - Boimel, M. et al. Statins reduce the neurofibrillary tangle burden in a mouse model of tauopathy. J. Neuropathol. Exp. Neurol. 68, 314–325 (2009). 

19. 

   - Riekse, R. G. et al. Effect of statins on Alzheimer’s disease biomarkers in cerebrospinal fluid. J. Alzheimers Dis. 10, 399–406 (2006). 

20. 

   - Shibuya, Y., Chang, C. C. & Chang, T. Y. ACAT1/SOAT1 as a therapeutic target for Alzheimer’s disease. Future Med. Chem. 7, 2451–2467 (2015). 

21. 

22. Zhao, J. et al. APOE4 exacerbates synapse loss and neurodegeneration in Alzheimer’s disease patient iPSC-derived cerebral organoids. Nat. Commun. 11, 5540 (2020). 

23. Zhao, J. et al. Apolipoprotein E regulates lipid metabolism and α- synuclein pathology in human iPSC-derived cerebral organoids. Acta Neuropathol. 142, 807–825 (2021). 

24. Olešová, D. et al. Changes in lipid metabolism track with the progression of neurofibrillary pathology in tauopathies. J. Neuroinflammation 21, 78 (2024). 

25. Li, Y. et al. Microglial lipid droplet accumulation in tauopathy brain is regulated by neuronal AMPK. Cell Metab. 36, 1351–1370 (2024). 

26. Barbero-Camps, E., Fernandez, A., Martinez, L., Fernandez-Checa, J. C. & Colell, A. APP/PS1 mice overexpressing SREBP-2 exhibit combined Abeta accumulation and tau pathology underlying Alzheimer’s disease. Hum. Mol. Genet. 22, 3460–3476 (2013). 

27. Wang, T. et al. High cholesterol and 27-hydroxycholesterol contribute to phosphorylation of tau protein by impairing autophagy causing learning and memory impairment in C57BL/6J mice. J. Nutr. Biochem. 106, 109016 (2022). 

28. Tajima, Y. et al. Lipidomic analysis of brain tissues and plasma in a mouse model expressing mutated human amyloid precursor protein/tau for Alzheimer’s disease. Lipids Health Dis. 12, 68 (2013). 

29. Nanjundaiah, S., Chidambaram, H., Chandrashekar, M. & Chinnathambi, S. Role of microglia in regulating cholesterol and tau pathology in Alzheimer’s disease. Cell Mol. Neurobiol. 41, 651–668 (2021). 

30. Suzuki, R. et al. Diabetes and insulin in regulation of brain cholesterol metabolism. Cell Metab. 12, 567–579 (2010). 

31. Fu, H. et al. A tau homeostasis signature is linked with the cellular and regional vulnerability of excitatory neurons to tau pathology. Nat. Neurosci. 22, 47–56 (2019). 

Nature Communications |  (2025) 16:3312 

20 

Article 

https://doi.org/10.1038/s41467-025-58585-w 

32. Roussarie, J. P. et al. Selective neuronal vulnerability in Alzheimer’s disease: A network-based analysis. Neuron 107, 821–835 (2020). 

33. Otero-Garcia, M. et al. Molecular signatures underlying neurofibrillary tangle susceptibility in Alzheimer’s disease. Neuron 110, 2929–2948 (2022). 

34. Shibuya, Y. et al. Acyl-coenzyme A:cholesterol acyltransferase 1 blockage enhances autophagy in the neurons of triple transgenic Alzheimer’s disease mouse and reduces human P301L-tau content at the presymptomatic stage. Neurobiol. Aging 36, 2248–2259 (2015). 

35. Yin, F. Lipid metabolism and Alzheimer’s disease: clinical evidence, mechanistic link and therapeutic promise. FEBS J. 290, 1420–1453 (2022). 

36. Chew, H., Solomon, V. A. & Fonteh, A. N. Involvement of lipids in Alzheimer’s disease pathology and potential therapies. Front. Physiol. 11, 598 (2020). 

37. Li, L. et al. Lipids and membrane-associated proteins in autophagy. Protein Cell 12, 520–544 (2021). 

38. Dong, H. & Czaja, M. J. Regulation of lipid droplets by autophagy. Trends Endocrinol. Metab. 22, 234–240 (2011). 

39. Ercan, B., Naito, T., Koh, D. H. Z., Dharmawan, D. & Saheki, Y. Molecular basis of accessible plasma membrane cholesterol recognition by the GRAM domain of GRAMD1b. EMBO J. 40, e106524 (2021). 

40. Sandhu, J. et al. Aster proteins facilitate nonvesicular plasma membrane to ER cholesterol transport in mammalian cells. Cell 175, 514–529 (2018). 

41. Ferrari, A. et al. Aster-dependent nonvesicular transport facilitates dietary cholesterol uptake. Science 382, eadf0966 (2023). 

42. Pollack, S. J. et al. Truncated tau interferes with the autophagy and endolysosomal pathway and results in lipid accumulation. Cell Mol. Life Sci. 81, 304 (2024). 

43. Xu, X. et al. Obesity activates a program of lysosomal-dependent lipid metabolism in adipose tissue macrophages independently of classic activation. Cell Metab. 18, 816–830 (2013). 

44. Tong, B. C. et al. Tetrandrine ameliorates cognitive deficits and mitigates tau aggregation in cell and animal models of tauopathies. J. Biomed. Sci. 29, 85 (2022). 

45. Vaz-Silva, J. et al. Endolysosomal degradation of Tau and its role in glucocorticoid-driven hippocampal malfunction. EMBO J. 37, https://doi.org/10.15252/embj.201899084 (2018). 

46. Chen, X. et al. Promoting tau secretion and propagation by hyperactive p300/CBP via autophagy-lysosomal pathway in tauopathy. Mol. Neurodegener. 15, 2 (2020). 

47. Bhaduri, A. et al. Cell stress in cortical organoids impairs molecular subtype specification. Nature 578, 142–148 (2020). 

48. Lancaster, M. A. & Knoblich, J. A. Generation of cerebral organoids from human pluripotent stem cells. Nat. Protoc. 9, 2329–2340 (2014). 

49. Fair, S. R. et al. Electrophysiological maturation of cerebral organoids correlates with dynamic morphological and cellular development. Stem Cell Rep. 15, 855–868 (2020). 

50. Leng, K. et al. Molecular characterization of selectively vulnerable neurons in Alzheimer’s disease. Nat. Neurosci. 24, 276–287 (2021). 

51. Iovino, M. et al. Early maturation and distinct tau pathology in induced pluripotent stem cell-derived neurons from patients with MAPT mutations. Brain 138, 3345–3359 (2015). 

52. Schoch, K. M. et al. Increased 4R-tau induces pathological changes in a human-tau mouse model. Neuron 90, 941–947 (2016). 

53. Parra Bravo, C. Human iPSC 4R tauopathy model uncovers modifiers of tau propagation. Cell 187, 2446–2464.e22 (2024). 

54. Sohn, P. D. et al. Pathogenic tau impairs axon initial segment plasticity and excitability homeostasis. Neuron 104, 458–470 (2019). 

55. Chen, S. et al. Spatially resolved transcriptomics reveals genes associated with the vulnerability of middle temporal gyrus in Alzheimer’s disease. Acta Neuropathol. Commun. 10, https://doi. org/10.1186/s40478-022-01494-6 (2022). 

56. Mu, F., Wang, Y., Wu, H., You, Q. & Zhang, D. The myocardial infarction-associated transcript 2 inhibits lipid accumulation and promotes cholesterol efflux in oxidized low-density lipoproteininduced THP-1-derived macrophages via inhibiting mitogenactivated protein kinase signaling and activating the nuclear factor erythroid-related factor 2 signaling pathway. Bioengineered 13, 407–417 (2022). 

57. Ye, W. C. et al. Potential therapeutic targeting of lncRNAs in cholesterol homeostasis. Front. Cardiovasc. Med. 8, 688546 (2021). 

58. Luo, X. et al. Reducing VEGFB expression regulates the balance of glucose and lipid metabolism in mice via VEGFR1. Mol. Med. Rep. 26, https://doi.org/10.3892/mmr.2022.12801 (2022). 

59. Moessinger, C. et al. VEGF-B signaling impairs endothelial glucose transcytosis by decreasing membrane cholesterol content. EMBO Rep. 21, e49343 (2020). 

60. Yoshida, T. et al. Association of genetic variants with chronic kidney disease in individuals with different lipid profiles. Int. J. Mol. Med. 24, 233–246 (2009). 

61. Salikhova, A. et al. Vascular endothelial growth factor and semaphorin induce neuropilin-1 endocytosis via separate pathways. Circ. Res. 103, e71–e79 (2008). 

62. Jiang, Z., Michal, J. J., Wu, X. L., Pan, Z. & MacNeil, M. D. The heparan and heparin metabolism pathway is involved in regulation of fatty acid composition. Int. J. Biol. Sci. 7, 659–663 (2011). 

63. Itokazu, Y. & Yu, R. K. Amyloid beta-peptide 1-42 modulates the proliferation of mouse neural stem cells: upregulation of fucosyltransferase IX and notch signaling. Mol. Neurobiol. 50, 186–196 (2014). 

64. Potapenko, I. O. et al. Glycan gene expression signatures in normal and malignant breast tissue; possible role in diagnosis and progression. Mol. Oncol. 4, 98–118 (2010). 

65. Sharpe, L. J. & Brown, A. J. Controlling cholesterol synthesis beyond 3-hydroxy-3-methylglutaryl-CoA reductase (HMGCR). J. Biol. Chem. 288, 18707–18715 (2013). 

66. Ferrari, A. et al. Aster proteins regulate the accessible cholesterol pool in the plasma membrane. Mol. Cell. Biol. 40, https://doi.org/ 10.1128/MCB.00255-20 (2020). 

67. Pani, A. et al. Altered cholesterol ester cycle in skin fibroblasts from patients with Alzheimer’s disease. J. Alzheimers Dis. 18, 829–841 (2009). 

68. Turri, M. et al. Plasma and cerebrospinal fluid cholesterol esterification is hampered in Alzheimer’s disease. Alzheimers Res. Ther. 15, 95 (2023). 

69. Mendoza-Villarroel, R. E., Robert, N. M., Martin, L. J., Brousseau, C. & Tremblay, J. J. The nuclear receptor NR2F2 activates star expression and steroidogenesis in mouse MA-10 and MLTC-1 Leydig cells. Biol. Reprod. 91, 26 (2014). 

70. Li, L. et al. The nuclear orphan receptor COUP-TFII plays an essential role in adipogenesis, glucose homeostasis, and energy metabolism. Cell Metab. 9, 77–87 (2009). 

71. Guo, Y. et al. A novelfunction of hepatic FOG2 in insulin sensitivity and lipid metabolism through PPARα. Diabetes 65, 2151–2163 (2016). 

72. Marian, O. C. et al. Disrupted myelin lipid metabolism differentiates frontotemporal dementia caused by GRN and C9orf72 gene mutations. Acta Neuropathol. Commun. 11, 52 (2023). 

73. Barbero-Camps, E. et al. Cholesterol impairs autophagy-mediated clearance of amyloid beta while promoting its secretion. Autophagy 14, 1129–1154 (2018). 

Nature Communications |  (2025) 16:3312 

21 

Article 

https://doi.org/10.1038/s41467-025-58585-w 

74. Zhang, H., Knight, C., Chen, S. R. W. & Bezprozvanny, I. A gating mutation in ryanodine receptor type 2 rescues phenotypes of Alzheimer’s disease mouse models by upregulating neuronal autophagy. J. Neurosci. 43, 1441–1454 (2023). 

75. Klionsky, D. J. et al. Guidelines for the use and interpretation of assays for monitoring autophagy (4th edition)(1). Autophagy 17, 1–382 (2021). 

76. Leeman, D. S. et al. Lysosome activation clears aggregates and enhances quiescent neural stem cell activation during aging. Science 359, 1277–1283 (2018). 

77. Mizushima, N., Yamamoto, A., Matsui, M., Yoshimori, T. & Ohsumi, Y. In vivo analysis of autophagy in response to nutrient starvation using transgenic mice expressing a fluorescent autophagosome marker. Mol. Biol. Cell 15, 1101–1111 (2004). 

78. Khanna, P., Lee, J. S., Sereemaspun, A., Lee, H. & Baeg, G. H. GRAMD1B regulates cell migration in breast cancer cells through JAK/STAT and Akt signaling. Sci. Rep. 8, 9511 (2018). 

79. Ng, M. Y. W. et al. The cholesterol transport protein GRAMD1C regulates autophagy initiation and mitochondrial bioenergetics. Nat. Commun. 13, 6283 (2022). 

80. Hagmann, H. et al. Cyclin I and p35 determine the subcellular distribution of Cdk5. Am. J. Physiol. Cell Physiol. 308, C339–C347 (2015). 

81. Spires-Jones, T. L., Kopeikina, K. J., Koffie, R. M., de Calignon, A. & Hyman, B. T. Are tangles as toxic as they look? J. Mol. Neurosci. 45, 438–444 (2011). 

82. Zwang, T. J. et al. Neurofibrillary tangle-bearing neurons have reduced risk of cell death in mice with Alzheimer’s pathology. Cell Rep. 43, 114574 (2024). 

83. Capano, L. S. et al. Recapitulation of endogenous 4R tau expression and formation of insoluble tau in directly reprogrammed human neurons. Cell Stem Cell 29, 918–932 (2022). 

84. Mauvezin, C. & Neufeld, T. P. Bafilomycin A1 disrupts autophagic flux by inhibiting both V-ATPase-dependent acidification and CaP60A/SERCA-dependent autophagosome-lysosome fusion. Autophagy 11, 1437–1438 (2015). 

85. Xiao, X. et al. Selective Aster inhibitors distinguish vesicular and nonvesicular sterol transport mechanisms. Proc. Natl. Acad. Sci. USA 118, e2024149118 (2021). 

86. Mahali, S. et al. Defective proteostasis in induced pluripotent stem cell models of frontotemporal lobar degeneration. Transl. Psychiatry 12, 508 (2022). 

87. Zhang, K. et al. PET imaging of neural activity, beta-amyloid, and tau in normal brain aging. Eur. J. Nucl. Med. Mol. Imaging 48, 3859–3871 (2021). 

88. Palop, J. J. et al. Aberrant excitatory neuronal activity and compensatory remodeling of inhibitory hippocampal circuits in mouse models of Alzheimer’s disease. Neuron 55, 697–711 (2007). 

89. Busche, M. A. et al. Clusters of hyperactive neurons near amyloid plaques in a mouse model of Alzheimer’s disease. Science 321, 1686–1689 (2008). 

90. Tu, H. et al. Presenilins form ER Ca2+ leak channels, a function disrupted by familial Alzheimer’s disease-linked mutations. Cell 126, 981–993 (2006). 

91. Koren, S. A., Galvis-Escobar, S. & Abisambra, J. F. Tau-mediated dysregulation of RNA: Evidence for a common molecular mechanism of toxicity in frontotemporal dementia and other tauopathies. Neurobiol. Dis. 141, 104939 (2020). 

92. Seo, J. et al. Inhibition of p25/Cdk5 attenuates tauopathy in mouse and iPSC models of frontotemporal dementia. J. Neurosci. 37, 9917–9924 (2017). 

93. Gonzalez, C. et al. Modeling amyloid beta and tau pathology in human cerebral organoids. Mol. Psychiatry 23, 2363–2374 (2018). 

94. Pavoni, S. et al. Small-molecule induction of Abeta-42 peptide production in human cerebral organoids to model Alzheimer’s disease associated phenotypes. PLoS ONE 13, e0209150 (2018). 

95. Gerakis, Y. & Hetz, C. Brain organoids: a next step for humanized Alzheimer’s disease models? Mol. Psychiatry 24, 474–478 (2019). 

96. Bertucci, T. et al. Improved protocol for reproducible human cortical organoids reveals early alterations in metabolism with MAPT mutations. Preprint at https://doi.org/10.1101/2023.07.11. 548571 (2023). 

97. Park, D. S. et al. iPS-cell-derived microglia promote brain organoid maturation via cholesterol transfer. Nature 623, 397–405 (2023). 

98. Abud, E. M. et al. iPSC-Derived human microglia-like cells to study neurological diseases. Neuron 94, 278–293 (2017). 

99. Han, C. Z. et al. Human microglia maturation is underpinned by specific gene regulatory networks. Immunity 56, 2152–2171 (2023). 

100. Chichagova, V. et al. Incorporating microglia-like cells in human induced pluripotent stem cell-derived retinal organoids. J. Cell. Mol. Med. 27, 435–445 (2023). 

101. Victor, M. B. et al. Lipid accumulation induced by APOE4 impairs microglial surveillance of neuronal-network activity. Cell Stem Cell 29, 1197 (2022). 

102. Cakir, B. et al. Expression of the transcription factor PU.1 induces the generation of microglia-like cells in human cortical organoids. Nat. Commun. 13, 430 (2022). 

103. Cakir, B., Kiral, F. R. & Park, I. H. Advanced in vitro models: Microglia in action. Neuron 110, 3444–3457 (2022). 

104. Asai, H. et al. Depletion of microglia and inhibition of exosome synthesis halt tau propagation. Nat. Neurosci. 18, 1584–1593 (2015). 

105. Zhou, L. T. et al. Tau pathology epigenetically remodels the neuron-glial cross-talk in Alzheimer’s disease. Sci. Adv. 9, eabq7105 (2023). 

106. Udeochu, J. C. et al. Tau activation of microglial cGAS-IFN reduces MEF2C-mediated cognitive resilience. Nat. Neurosci. 26, 737–750 (2023). 

107. Albanus, R. D. O. et al. Systematic characterization of brain cellular crosstalk signaling networks in Alzheimer’s disease reveals a novel role for SEMA6D in TREM2-dependent microglial activation. Preprint at https://doi.org/10.1101/2022.11.11.516215 (2022). 

108. Canepa, E. & Fossati, S. Impact of tau on neurovascular pathology in Alzheimer’s disease. Front. Neurol. 11, 573324 (2020). 

109. Cakir, B. et al. Engineering of human brain organoids with a functional vascular-like system. Nat. Methods 16, 1169–1175 (2019). 

110. Bowles, K. R. Development of MAPT S305 mutation human iPSC lines exhibiting elevated 4R tau expression and functional alterations in neurons and astrocytes. Cell Reports 43, 115013 (2024). 

111. Manos, J. D. et al. Uncovering specificity of endogenous TAU aggregation in a human iPSC-neuron TAU seeding model. iScience 25, 103658 (2022). 

112. Miller, J. D. et al. Human iPSC-based modeling of late-onset disease via progerin-induced aging. Cell Stem Cell 13, 691–705 (2013). 

113. Mathys, H. et al. Single-cell transcriptomic analysis of Alzheimer’s disease. Nature 570, 332–337 (2019). 

114. Fisher, D. W., Bennett, D. A. & Dong, H. Sexual dimorphism in predisposition to Alzheimer’s disease. Neurobiol. Aging 70, 308–324 (2018). 

115. Snyder, H. M. et al. Sex biology contributions to vulnerability to Alzheimer’s disease: A think tank convened by the Women’s Alzheimer’s Research Initiative. Alzheimers Dement 12, 1186–1196 (2016). 

116. Hester, M. E. & Hood, A. B. Generation of cerebral organoids derived from human pluripotent stem cells. Stem Cell Technol. Neurosci. 126, 123–134 (2017). 

Nature Communications |  (2025) 16:3312 

22 

Article 

https://doi.org/10.1038/s41467-025-58585-w 

117. Hafemeister, C. & Satija, R. Normalization and variance stabilization of single-cell RNA-seq data using regularized negative binomial regression. Genome Biol. 20, 296 (2019). 

118. Schmidt, F. et al. RCA2: a scalable supervised clustering algorithm that reduces batch effects in scRNA-seq data. Nucleic Acids Res. 49, 8505–8519 (2021). 

119. Gao, X., Hu, D., Gogol, M. & Li, H. ClusterMap: compare multiple single cell RNA-Seq datasets across different experimental conditions. Bioinformatics 35, 3038–3045 (2019). 

120. Ritchie, M. E. et al. limma powers differential expression analyses for RNA-sequencing and microarray studies. Nucleic Acids Res. 43, e47 (2015). 

121. Hanzelmann, S., Castelo, R. & Guinney, J. GSVA: gene set variation analysis for microarray and RNA-seq data. BMC Bioinforma. 14, 7 (2013). 

122. Han, X. Lipidomics: Comprehensive Mass Spectrometry of Lipids /Xianlin Han. (John Wiley & Sons, Inc., Hoboken, New Jersey, 2016). 

123. Wang, M. & Han, X. Multidimensional mass spectrometry-based shotgun lipidomics. Methods Mol. Biol. 1198, 203–220 (2014). 

124. Yang, K., Cheng, H., Gross, R. W. & Han, X. Automated lipid identification and quantification by multidimensional mass spectrometry-based shotgun lipidomics. Anal. Chem. 81, 4356–4368 (2009). 

125. Chen, S. et al. Wolframin is a novel regulator of tau pathology and neurodegeneration. Acta Neuropathol. 143, 547–569 (2022). 

126. Duong, H. & Han, M. A multispectral LED array for the reduction of background autofluorescence in brain tissue. J. Neurosci. Methods 220, 46–54 (2013). 

127. Lin, J. R. et al. Highly multiplexed immunofluorescence imaging of human tissues and tumors using t-CyCIF and conventional optical microscopes. Elife 7, e31657 (2018). 

128. Mehlem, A., Hagberg, C. E., Muhl, L., Eriksson, U. & Falkevall, A. Imaging of neutral lipids by oil red O for analyzing the metabolic status in health and disease. Nat. Protoc. 8, 1149–1154 (2013). 

129. Raulin, A. C., Liu, C. C. & Bu, G. An assay to evaluate the capacity of cholesterol acceptors using BODIPY-cholesterol in cells. STAR Protoc. 4, 101976 (2023). 

130. Emir Turkes, & dianaacosta11. eturkes/acosta-organoid-scRNAseq: v1.0.0 (v1.0.0). Zenodo. https://doi.org/10.5281/zenodo. 15084587 (2025). 

Center), the Arizona Department of Health Services (contract 211002, Arizona Alzheimer’s Research Center), the Arizona Biomedical Research Commission (contracts 4001, 0011, 05-901 and 1001 to the Arizona Parkinson’s Disease Consortium) and the Michael J. Fox Foundation for Parkinson’s Research. Human de-identified brain tissues were also kindly provided by the Neuroscience Research Institute – Brain Bank & Biorepository at The Ohio State University and the Biospecimen Services Shared Resource at the Ohio State University, and the New York Brain Bank at Columbia University Irving Medical Center supported by the Taub Institute and NIH grants P50AG008702 and P30AG066462. The Functional Lipidomics Core in the University of Texas Health Center at San Antonio is partially supported by NIH Grants P30 AG013319 and P30 AG044271. The hTKI mice were kindly provided by RIKEN BioResource Research Center. The monoclonal antibody Ki-67 developed by EU Program Affinomics was obtained from the Developmental Studies Hybridoma Bank, created by the NICHD of the NIH and maintained at The University of Iowa, Department of Biology, Iowa City, IA 52242. We also thank Ethan Rose, and Harshita Venkantaram for their help with imaging and quantitation; Shuo Chen from The Ohio State University for his help in organoid culture; Jinshan He for his help with qRT-PCR; Pearlly Yan and Xi Chen from The Ohio State University and Chintda Santiskulvong, Sarah XueYing Song, and Jasmine T. Plummer from Cedars-Sinai Medical Center for helping with the 10x Chromium scRNA-seq assay and the sequencing service. Graphical artwork was Created with BioRender.com. 

## Author contributions 

H.F. and D.A.I. designed and supervised the study. H.F. and D.A.I. wrote the manuscript. D.A.I., E.T., T.Y.K., N.S., and H.F. designed the experiments. E.T. performed the single-cell RNA sequencing analysis. D.A.I., T.Y.K., N.S., M.-A.B., and S.V. performed immunofluorescence experiments and imaging of samples. D.A.I., T.Y.K., N.S., M.-A.B, and S.V. performed imaging data analysis. D.A.I., T.Y.K., R.R., D.L.J., H.F., and M.E.H. generated and maintained human neural organoid cultures. D.A.I., R.R., and M.E.H. performed MEA recordings. D.A.I. and S.V. analyzed MEA data. M.P. and X.H. designed and performed shotgun lipidomics. D.A.I. and M.-A.B. performed lipidomics and ELISA analysis. D.A.I., M.P., H.F., and X.H. discussed lipidomics results. D.A.I., S.V., and M.W. maintained cell lines used in this study. A.A., A.W.K., J.M., and C.M.K. provided human iPSC lines. G.S., T.B., D.W.S., E.H.B., L.S.H., and J.P.V. provided human post-mortem brain samples. All authors have reviewed and approved the manuscript. 

## Acknowledgements 

This work was supported by the award A2021027S (H.F.) from the BrightFocus Foundation Standard Award Program in Alzheimer’s Disease Research, the award R01-AG075092-01 (H.F.) from the National Institute on Aging of the National Institutes of Health, the Pilot award (H.F.) from The Ohio State University Chronic Brain Injury Discovery Theme, and the Ohio State University Neurological Research Institute Seed grant (D.A.I.). The iPSC lines were supported by the awards AG066444 and NS110890 (C.M.K.), and Rainwater Tau Consortium (A.W.K.). Sample and data collection of the homozygous R406W iPSC line presented in this manuscript was supported by the UCSF Memory and Aging Center (Bruce Miller, NIH/NIA P50 AG023501) and the Gladstone Institutes (Yadong Huang). We greatly thank Peter Tontonoz and Alessandra Ferrari for their sharing of materials and guidance related to GRAMD1B. We sincerely thank Peter Davies for providing the PHF1 tau antibody. We are grateful to the Banner Sun Health Research Institute Brain and Body Donation Program of Sun City, Arizona, for the provision of human biological materials. The Brain and Body Donation Program has been supported by the National Institute of Neurological Disorders and Stroke (U24 NS072026 National Brain and Tissue Resource for Parkinson’s Disease and Related Disorders), the National Institute on Aging (P30 AG019610 and P30AG072980, Arizona Alzheimer’s Disease 

## Competing interests 

The authors declare no competing interests. 

## Additional information 

Supplementary information The online version contains supplementary material available at https://doi.org/10.1038/s41467-025-58585-w. 

Correspondence and requests for materials should be addressed to Hongjun Fu. 

Peer review information Nature Communications thanks the anonymous reviewers for their contribution to the peer review of this work. A peer review file is available. 

Reprints and permissions information is available at 

http://www.nature.com/reprints 

Publisher’s note Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations. 

Nature Communications |  (2025) 16:3312 

23 

Article 

https://doi.org/10.1038/s41467-025-58585-w 

Open Access This article is licensed under a Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License, which permits any non-commercial use, sharing, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons licence, and indicate if you modified the licensed material. You do not have permission under this licence toshare adapted material derived from this article or parts of it. The images or other third party material in this article are included in the article’s Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included in the article’s Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a copy of this licence, visit http:// creativecommons.org/licenses/by-nc-nd/4.0/. 

© The Author(s) 2025 

Nature Communications |  (2025) 16:3312 

24 


