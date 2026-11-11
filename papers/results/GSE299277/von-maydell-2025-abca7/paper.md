<!-- source: s41586-025-09520-y.pdf; backend: pymupdf4llm; pages: all -->
# s41586-025-09520-y

Article 

# **_ABCA7_ variants impact phosphatidylcholine and mitochondria in neurons** 

|https://doi.org/10.1038/s41586-025-09520-y<br>Received: 11 June 2024|**Djuna von Maydell**<sup>**1,2**</sup>**, Shannon E. Wright**<sup>**1,2**</sup>**, Ping-Chieh Pao**<sup>**1,2**</sup>**, Colin Staab**<sup>**1,2**</sup>**, Oisín King**<sup>**1,2**</sup>**,**<br>**Andrea Spitaleri**<sup>**3**</sup>**, Julia Maeve Bonner**<sup>**1,2**</sup>**, Liwang Liu**<sup>**1,2**</sup>**, Chung Jong Yu**<sup>**1,2**</sup>**, Ching-Chi Chiu**<sup>**1,2**</sup>**,**<br>**Daniel Leible**<sup>**1,2**</sup>**, Aine Ni Scannail**<sup>**1,2**</sup>**, Mingpei Li**<sup>**1,2**</sup>**, Carles A. Boix**<sup>**4,5**</sup>**, Hansruedi Mathys**<sup>**1,2,6**</sup>**,**|
|---|---|
|Accepted: 12 August 2025<br>Published online: 10 September 2025|**Guillaume Leclerc**<sup>**4**</sup>**, Gloria Suella Menchaca**<sup>**1,2**</sup>**, Gwyneth Welch**<sup>**1,2**</sup>**, Agnese Graziosi**<sup>**1,2**</sup>**,**<br>**Noelle Leary**<sup>**1,2**</sup>**, George Samaan**<sup>**1,2**</sup>**, Manolis Kellis**<sup>**4,5**</sup>**& Li-Huei Tsai**<sup>**1,2** ✉</sup>|
|Open access||
|Check for updates|Loss-of-function variants in the lipid transporter ABCA7 substantially increase the<br>risk of Alzheimer’s disease<sup>1,2</sup>, yet how they impact cellular states to drive disease<br>remains unclear. Here, using single-nucleus RNA-sequencing analysis of human brain<br>samples, we identified widespread gene expression changes across multiple neural<br>cell types associated with rare_ABCA7_loss-of-function variants. Excitatory neurons,<br>which expressed the highest levels of_ABCA7_, showed disrupted lipid metabolism,<br>mitochondrial function, DNA repair and synaptic signalling pathways. Similar<br>transcriptional disruptions occurred in neurons carrying the common Alzheimer’s-<br>associated variant ABCA7 p.Ala1527Gly<sup>3</sup>, predicted by molecular dynamics<br>simulations to alter the ABCA7 structure. Induced pluripotent stem (iPS)-cell-derived<br>neurons with_ABCA7_loss-of-function variants recapitulated these transcriptional<br>changes, displaying impaired mitochondrial function, increased oxidative stress<br>and disrupted phosphatidylcholine metabolism. Supplementation with CDP-<br>choline increased phosphatidylcholine synthesis, reversed these abnormalities and<br>normalized amyloid-β secretion and neuronal hyperexcitability—key Alzheimer’s<br>features that are exacerbated by ABCA7 dysfunction. Our results implicate disrupted<br>phosphatidylcholine metabolism in_ABCA7_-related Alzheimer’s risk and highlight<br>a possible therapeutic approach.|



After _APOE4_ , rare loss-of-function (LoF) mutations in _ABCA7_ caused by premature-termination codons (PTCs) are among the strongest genetic risk factors for Alzheimer’s disease (AD), with an odds ratio of approximately 2 (refs. 1,2). Common single-nucleotide polymorphisms in _ABCA7_ also moderately increase AD risk<sup>2,3</sup> , suggesting that ABCA7 dysfunction contributes substantially to disease risk in the broader population. Despite their significance, the precise cellular mechanisms through which _ABCA7_ LoF variants affect AD risk remain poorly defined. 

ABCA7 functions by transporting phospholipids across cell membranes, thereby maintaining membrane asymmetry and facilitating lipid transport within the brain<sup>4–6</sup> . Mouse model studies suggest that ABCA7 dysfunction promotes amyloid deposition, impairs amyloid clearance by astrocytes and microglia and increases glial inflammatory responses<sup>7–10</sup> . Moreover, recent research in human cell lines and tissues has identified disturbances in lipid metabolism as potential mechanisms linking ABCA7 dysfunction to AD risk<sup>11–13</sup> . However, systematic analyses of _ABCA7_ LoF effects across various human brain cell types have not yet been performed. Investigations specifically addressing known _ABCA7_ PTC variants found in patients have been limited, with most existing studies focusing broadly on complete _ABCA7_ knockouts<sup>8,11,14</sup> . 

Single-nucleus RNA sequencing (snRNA-seq) has effectively identified cell-type-specific transcriptional changes linked to other AD-associated genes, such as _APOE_ and _TREM2_<sup>15–17</sup> , and provided insights into disease mechanisms and therapeutic targets. Here we generated a cell-type-specific transcriptomic snRNA-seq atlas of _ABCA7_ LoF variants in the post-mortem human prefrontal cortex (PFC). Using this resource, we identified the cell-type-specific correlates of _ABCA7_ LoF variants in the human brain—particularly in neurons—and experimentally investigated these predictions in human neurons harbouring _ABCA7_ PTC variants. 

###### **Single-cell atlas of** **_ABCA7_ LoF variants** 

To investigate the cell-type-specific impacts of _ABCA7_ LoF variants in AD, we selected 12 carriers of rare _ABCA7_ PTC variants, including splice (c.4416+2T>G and c.5570+5G>C), frameshift (p.Leu1403fs, p.Glu709fs) and nonsense (p.Trp1245*, p.Trp1085*) variants, from the ROSMAP cohort (Fig. 1a,b and Supplementary Tables 1 and 2). _ABCA7_ PTC variants are presumed to cause _ABCA7_ haploinsufficiency, and were associated with lower ABCA7 protein levels in the PFC compared with in matched non-carriers, in a previously available dataset in which a 

> 1Picower Institute for Learning and Memory, Massachusetts Institute of Technology, Cambridge, MA, USA. 2Department of Brain and Cognitive Sciences, Massachusetts Institute of Technology, Cambridge, MA, USA.<sup>3</sup> Department of Medical Biotechnologies and Translational Medicine, University of Milano, Milan, Italy.<sup>4</sup> MIT Computer Science and Artificial Intelligence Laboratory, Cambridge, MA, USA.<sup>5</sup> Broad Institute of MIT and Harvard, Cambridge, MA, USA.<sup>6</sup> Present address: Department of Neurobiology, University of Pittsburgh, Pittsburgh, PA, USA.<sup>✉</sup> e-mail: lhtsai@mit.edu 

**462** | Nature | Vol 647 | 13 November 2025 



<!-- Start of picture text -->
a d<br>ABCA7 1 2 3 4 5 6 Excitatory neurons Inhibitory neurons Astrocytes<br>Minor allele frequency < 1%Stop gained Frameshift Splice region Carrier 1.3% USH2APTDSS1HMGN5CFAP53ZIM2 ADAM33SLC24A4TMEM179 FANCCZIM2 CNOT9MFHAS1METTL24SHC3 OLIG1EML6<br>3: 2:c.3641G>Ac.3255G>A 4:1:c.2126_2132delc.4208delT 6:5:c.5570+5G>Cc.4416+2T>G frequency (%) C19orf44 LRBA SYCE1 UBXN2A TNFSF13B<br>MXD1 GABPB2 IGSF11 OTULIN<br>RPLP1<br>HELB<br>b ADAMTS8<br>ABCA7  control (24) ABCA7  LoF (12)<br>This study Microglia Oligodendrocytes OPCs<br>PNRC1<br>MM S Ref. 18 e NRA AFF2 KIF26B<br>MECEEEE Ms HSPA5 CA13<br>TLN2<br>HSP90B1 DPY19L4 ZBED5<br>c HSPH1 GPC5 DBNDD2 KCNK1 TMED3<br>AD diagnosis (%)22.2 CERAD stage (%)13.9 8.3 1 Braak stage (%) AAA 2.8 36.1 2 Biological sex (%) NUS1RIPK2 “ ee HSPB1CC2D2BWDFY3 NLGN4Y ZNF462NTM ., SCAMP5MYRIP a DTNBP1VRK2  \<br>25 44.4 IER3<br>77.8 ADNon-AD 47.2 30.6 23 36.1 34 55.6 FM UMAP 2 SCMH1 SAMHD1 UMAP 2 UBA2 UMAP 2<br>4 5<br>−3 −2 −1 0 1 2 3<br>–log10[ P ] × sign(log2[FC])<br>e 10 f<br>7 Cluster 0 Cluster 8<br>1 6 2 Regulation of I-κB kinase/NF-κB signalling Defence response to symbiont<br>Negative regulation of neuron death Negative regulation of cytokine-mediated signalling pathway<br>12 JAK1 ,  MTA1 ,  CPEB4 ,  IL10RB ,  MTMR1 DSTN ,  STAT2 ,  CHKA ,  SEPTIN2 ,  FAXDC2<br>13 14 Cluster 1 Cluster 9<br>5 3 11 4 0 Chemical synaptic transmissionCell–cell adhesion through plasma-membrane adhesion molecules Positive regulation of DNA-templated transcriptionNegative regulation of DNA-templated transcription<br>PDE7B ,  CDH22 ,  PHACTR4 ,  SHISA6 ,  NELL1 TRPS1 ,  SCMH1 ,  BMP2K ,  PICALM ,  ZNF254<br>8 9 Cluster 2 Cluster 10<br>mRNA splicing, through the spliceosome Negative regulation of DNA-templated transcription<br>UMAP 1 Macromolecule catabolic process Negative regulation of transcription by RNA polymerase II<br>RNASEH2B ,  MTHFS ,  CLN8 ,  JAK2 ,  WNT2B PRKCA ,  ID2 ,  DNAJA3 ,  NFKB1 ,  DDX5<br>Cluster 3 Cluster 11<br>g Ex In Ast Mic Oli OPC Gene expressionTranslation Regulation of apoptotic processResponse to endoplasmic reticulum stress<br>14 * * * INTU, ZDHHC3 ,  RPLP1 ,  G3BP2 ,  ZDHHC5 DNAJA1 ,  PDIA3 ,  HSPH1 ,  HSPA5 ,  PTGES3<br>13 * * * Cluster 4 Cluster 12<br>1211109 * * * * * * * * Positive regulation of developmental processDephosphorylation DDHD1 ,  TTBK2 ,  APOD ,  PPP2R5E ,  PTPRK DNA synthesis involved in DNA repair TNFSF13B Antigen-receptor-mediated signalling pathway,  GLS ,  FANCC ,  MAP3K7 ,  NUP133<br>8 * Cluster 5 Cluster 13<br>7 * Regulation of stem cell division Cilium assembly<br>6 * * Regulation of triglyceride biosynthetic process Cilium organization<br>5 * PPARD ,  UNC13B ,  CHP1 ,  DAG1 ,  SLC17A7 GPCPD1 ,  WDR35 ,  TTC26 ,  CEP41 ,  SLC8A3<br>4 * Cluster 6 Cluster 14<br>3 * Cilium assembly RNA processing<br>2 * * * Inositol phosphate metabolic process Chromatin organization<br>10 * * * ‘~ CCT4 Cluster 7,  CEP162 ,  ATPSCKMT ,  DYNC2LI1 ,  CCT7 TARDBP ,  RBM4 ,  SLC38A2 ,  CHD2 ,  SMARCA1<br>−2 2 −2 2 −2 2 −2 2 −2 2 −2 2 Activation of protein kinase activity<br>Cellular respiration<br>mean[−log10[ P ] × sign(log2[FC])] TLK2 ,  PHB2 ,  NDUFV2 ,  CAB39L ,  CCDC186<br>UMAP 1<br>UMAP 1<br>UMAP 2<br>Cluster<br><!-- End of picture text -->

**Fig. 1 | snRNA-seq atlas of post-mortem PFC from** **_ABCA7_ LoF variant carriers. a** , _ABCA7_ gene structure indicating studied variant locations. Exons are indicated by rectangles; introns are indicated by lines. The pie chart shows the frequency of _ABCA7_ PTC-variant carriers in the ROSMAP cohort. **b** , Human snRNA-seq cohort overview. The diagram was created using BioRender. **c** , Metadata summary of the snRNA-seq cohort. _n_ = 36 individuals. This snRNAseq experiment was performed once. **d** , 2D UMAP of _ABCA7_ LoF gene perturbation scores ( _S_ = −log10[ _P_ ] × sign(log2[fold change (FC)]); unadjusted Limma-Voom _P_ values; _n_ = 12 (LoF) and _n_ = 24 (control) individuals), restricted to genes with 

| _S_ | > 1.3. Red, _S_ > 1.3; blue, _S_ < −1.3; point size ∝ | _S_ |. The top 10 genes are labelled. **e** , 2D UMAP coloured by gene cluster assignment (Gaussian mixture model). **f** , For each cluster, the top two enriched pathways (GO BP; hypergeometric enrichment, one-sided, unadjusted _P_ < 0.01; relative to all genes in UMAP) and top five genes (highest absolute mean _S_ across cell types among genes in enriched pathways, _P_ < 0.01) are shown. **g** , Cell-type-specific scores per gene cluster (SC), calculated as the mean perturbation score ( _S_ ) of all genes in each cluster. *FDR-adjusted _P_ < 0.01, |SC| > 0.25. Ast, astrocytes; Ex, excitatory neurons; In, inhibitory neurons; Mic, microglia; Oli, oligodendrocytes. 

subset overlapped with our sequencing patients (Extended Data Fig. 1a and Supplementary Table 3). Twenty-four matched controls without _ABCA7_ PTC variants were selected on the basis of AD pathology, age, sex, _APOE_ genotype and cognitive status (Fig. 1c, Extended Data Fig. 1b,c, Supplementary Table 4 and Supplementary Note 1). The absence of rare damaging variants in other AD-associated genes<sup>2</sup> was confirmed and a subset of genotypes was verified using Sanger sequencing (Methods and Extended Data Fig. 1d). 

Raw snRNA-seq data from the BA10 region of the PFC were available for ten non-carrier samples from a previous study<sup>18</sup> . Fresh-frozen PFC BA10 tissues from the remaining individuals underwent snRNA-seq analysis using the 10x Genomics Chromium platform. After extensive 

quality control—including genotype–transcriptome matching to confirm sample identities and rule out potential sample swaps and correcting for batch effects (Extended Data Fig. 1e, Supplementary Fig. 1 and Supplementary Table 5)—our final dataset consisted of 102,710 high-quality cells from an initial total of 150,456 cells, representing inhibitory neurons, excitatory neurons, astrocytes, microglia, oligodendrocytes and oligodendrocyte precursor cells (OPCs; Supplementary Fig. 2). A small putative vascular cell cluster did not meet our quality thresholds and was excluded from further analysis. 

We next analysed cell-type-specific transcriptional changes associated with _ABCA7_ LoF variants. We identified 2,389 genes with nominal 

Nature | Vol 647 | 13 November 2025 | **463** 

#### Article 

evidence of perturbation ( _P_ < 0.05), suggesting possible transcriptional changes across six major neural cell types after controlling for covariates and focusing on genes detected in more than 10% of cells per type (Supplementary Table 6). We visualized these perturbations in two dimensions, revealing clear transcriptional patterns across cell types (Fig. 1d and Extended Data Fig. 2a). To nominate biological pathways that may be affected by _ABCA7_ LoF, we clustered genes on the basis of their proximity in this two-dimensional (2D) visualization, as closer genes exhibited similar perturbation patterns (Fig. 1e). Each gene cluster was then analysed for enrichment of biological pathways using the Gene Ontology Biological Process database, highlighting candidate functional themes disrupted by _ABCA7_ LoF, including cellular stress and apoptosis, synaptic function, DNA repair and metabolism (Fig. 1f and Supplementary Table 7). 

Specifically, microglia exhibited marked downregulation of stressresponse genes (such as _HSPH1_ , cluster 11), a trend also observed, although less prominently, in neurons and OPCs (Fig. 1g). Microglia and astrocytes showed increased expression of transcriptional regulatory genes (clusters 9 and 10, respectively) (Fig. 1g). OPCs and oligodendrocytes displayed changes in inflammatory signalling pathways (for example, _IL10RB_ , cluster 0; _STAT2_ , cluster 8) (Fig. 1g). Neurons demonstrated increased expression of DNA-repair genes (such as _FANCC_ , cluster 12) and reduced expression of synaptic transmission genes (for example, _NLGN1_ and _SHISA6_ , cluster 1) (Fig. 1g). Excitatory neurons uniquely exhibited enhanced expression of cellular respiration genes (such as _NDUFV2_ , cluster 7) and decreased expression of triglyceride biosynthesis genes (such as _PPARD_ , cluster 5) (Fig. 1g). Overlaps in gene perturbations across cell types are summarized in Extended Data Fig. 3. 

Together, these results highlight extensive cell-type-specific transcriptional disruptions associated with _ABCA7_ LoF in the human PFC. This single-cell atlas serves as a valuable resource to nominate pathways and genes for future investigation, and is accessible through the Single Cell Portal and Synapse (accession IDs: SCP3182, syn53461705). 

###### **_ABCA7_ LoF profiles in excitatory neurons** 

Our snRNA-seq data revealed that excitatory neurons express the highest levels of _ABCA7_ among major neural cell types in the brain (Extended Data Fig. 4a,b). We validated these expression patterns using an independent dataset<sup>19</sup> (Supplementary Table 3), confirming significantly higher _ABCA7_ expression in neuronal versus glial populations from the human temporal cortex. Expression profiles of control genes that are known to be neuron or glia specific matched expectations (Extended Data Fig. 4c). 

Given this expression profile, we hypothesized that excitatory neurons may be particularly impacted by _ABCA7_ LoF variants. To identify transcriptional correlates in excitatory neurons, we performed gene set enrichment analysis (GSEA) using WikiPathways (472 pathways), and we identified 34 candidate _ABCA7_ LoF-perturbed pathways ( _P_ < 0.05) involving 268 unique genes (Supplementary Table 8). To minimize redundancy and clearly identify biological themes, we grouped these genes into non-overlapping clusters through graph partitioning (Fig. 2a,b, Supplementary Fig. 3 and Supplementary Note 2). This analysis revealed eight biologically meaningful clusters highlighting three major themes: (1) energy metabolism and lipid homeostasis (clusters PM.0 and PM.1); (2) DNA damage and cellular stress responses (clusters PM.2, PM.3, PM.4 and PM.5); and (3) synaptic signalling (cluster PM.7) (Fig. 2a). Layer-specific analysis indicated consistent transcriptional perturbation patterns across cortical layers (Extended Data Fig. 5). 

Clusters PM.0 and PM.1 were enriched for genes involved in lipid metabolism, mitochondrial function and oxidative phosphorylation (OXPHOS). Specifically, cluster PM.0, including genes associated with lipid homeostasis (such as _NR1H3_ , _ACLY_ and _PPARD_ ), was 

downregulated, whereas cluster PM.1, comprising mitochondrial complex genes (such as _COX7A2_ and _NDUFV2_ ), was upregulated. Clusters PM.2, PM.3 and PM.6 contained upregulated DNA damage response and replication genes (such as _RECQL_ , _TLK2_ and _BARD1_ ). Clusters PM.4 and PM.5 encompassed genes associated with proteasomal degradation, ciliogenesis, apoptosis and inflammation, exhibiting mixed directional regulation. Similarly, cluster PM.7, linked to synaptic and developmental pathways, contained both upregulated and downregulated genes (Fig. 2a). 

###### **_ABCA7_ LoF and p.Ala1527Gly overlap** 

_ABCA7_ LoF variants significantly increase AD risk but are rare, and therefore contribute to a small fraction of AD cases<sup>1,13</sup> . To assess whether transcriptional patterns associated with _ABCA7_ LoF extend to more common variants, we analysed carriers of the prevalent _ABCA7_ missense variant p.Ala1527Gly (rs3752246; minor allele frequency ≈ 0.18) within the ROSMAP cohort (Fig. 2c and Supplementary Table 3). Although annotated as the reference allele, Gly1527 represents the less-frequent allele associated with moderately increased AD risk (odds ratio = 1.15 (95% confidence interval 1.11–1.18))<sup>2,3,20</sup> . We analysed existing snRNA-seq data<sup>21</sup> from human PFC samples of 133 Gly1527 carriers and 227 non-carriers, ensuring no overlap with the previous _ABCA7_ LoF cohort. 

We observed directional transcriptional perturbations in excitatory neurons from Gly1527 carriers that were consistent with those previously associated with _ABCA7_ LoF variants across all identified clusters (PM.0–7) (Fig. 2a,d). Notably, clusters related to DNA damage (PM.3) and proteasomal function (PM.4) demonstrated evidence of upregulation, suggesting similar cellular stress and genomic instability signatures associated with _ABCA7_ LoF (Fig. 2a,d). Moreover, we found evidence for downregulation in lipid metabolism (PM.0) and modest upregulation in mitochondrial function (PM.1), aligning with changes seen in _ABCA7_ LoF neurons (Fig. 2a,d). 

To explore structural explanations for these shared transcriptional patterns, we conducted molecular dynamics simulations, comparing Ala1527 and Gly1527 variants in the two extreme ABCA7 conformations— the fully closed, ATP-bound state (Fig. 2e–g) and the fully open, ATP-unbound state (Extended Data Fig. 6). Both conformations were embedded within a lipid bilayer and simulated over a 300 ns timescale to evaluate the local structural impact of the Gly1527 variant. The Gly1527 variant exhibited increased structural flexibility specifically in the ATP-bound closed state, characterized by pronounced conformational fluctuations compared with the Ala1527 variant (Fig. 2f,g). Given that the ATP-bound closed conformation is proposed to facilitate lipid presentation to apolipoproteins<sup>22,23</sup> , the increased flexibility of the Gly1527 variant may reduce lipid extrusion efficiency, consistent with recent experimental findings<sup>23</sup> . Both variants remained structurally stable in the ATP-unbound open state (Extended Data Fig. 6c–e). These results are further supported by analyses of _ϕ_ / _ψ_ dihedral angle distributions and secondary structure persistence, as described in Supplementary Note 3 and Extended Data Fig. 7. These structural insights, together with our transcriptomics data, suggest that both rare, high-effect _ABCA7_ LoF variants and common, moderate-risk variants may influence AD risk through similar ABCA7-dependent mechanisms, indicating broader relevance of ABCA7 dysfunction in AD. 

###### **Conserved signatures in** **_ABCA7_ LoF iNs** 

To experimentally validate the effects of _ABCA7_ LoF predicted by our single-cell dataset, we generated two isogenic iPS cell lines homozygous for distinct _ABCA7_ LoF variants using CRISPR–Cas9 editing (Fig. 3a and Supplementary Fig. 4). One variant, p.Glu50fs*3, introduces an early frameshift mutation, while the other, p.Tyr622*, represents a clinically 

**464** | Nature | Vol 647 | 13 November 2025 



<!-- Start of picture text -->
a Control versus  ABCA7  LoF Ex Representative cluster terms b Control versus  ABCA7  LoF Ex<br>SREBP signalling PM.4<br>0.25 PM.0 Adipogenesis<br>SREBF and miR33 in cholesterol and lipid homeostasis<br>0<br>PM.6<br>Electron-transport chain (OXPHOS system in mitochondria)<br>0.5 PM.1 Non-alcoholic fatty liver disease PM. 7 PM. 1<br>Oxidative phosphorylation PM.2<br>0 PM.5<br>0.5 Breast cancer pathway PM .3 PM.0<br>PM.2 DNA-damage response (only ATM dependent)<br>ES cell pluripotency pathways<br>0<br>0.5 PM.3 DNA IR damage and cellular response through ATRATM signalling network in development and disease c ABCA7 p.Ala1527Gly<br>DNA-damage response<br>0<br>Ala1527 Gly1527 Ref. 21<br>0.25 Proteasome degradation n  = 227 n  = 133<br>PM.4 Parkin-ubiquitin proteasomal system pathway<br>Genes related to primary cilium development (based on CRISPR)<br>0 d ABCA7  Ala1527 versus Gly1527 Ex<br>0.25 PM.5 Apoptosis modulation and signallingApoptosis PM.0 P  ≈ 0.01<br>TNF signalling pathway PM.1 P  ≈ 0.05<br>0<br>PM.2<br>Cell cycle<br>0.25 PM.6 Retinoblastoma gene in cancer PM.3 P  ≈ 0.01<br>0 DNA replication PM.4 P  ≈ 0.04<br>0.25 GABA receptor signalling PM.5<br>PM.7 Gastric cancer network 1 PM.6<br>0 | AR Prader–Willi and Angelman syndrome PM.7<br>−5 0 5 −2 0 2<br>Gene scores (–log10[ P ] × sign(log2[FC])) –log10[ P ] × sign(NES)<br>e f g A1527 (closed)<br>(closed)ABCA7 0.7 A1527 (closed)G1527 (closed) 32<br>1<br>0.6<br>G1527 0<br>0.5 –1<br>–2<br>ee 0.4 ~ –3<br>Out<br>A1527 0.3 3<br>2<br>In 0.2 0.80.6 0.05 10<br>0.1 0.4 –1<br>A1527<br>G1527 0 0.2 –2<br>0 –3 G1527 (closed)<br>0 5 10 15 20 25 30 35 –4 –2 0 2 4<br>Time (×10 3  ps) Projection on eigenvector 1 (nm)<br>Density<br>r.m.s.d. (nm)<br>(nm) Projection on eigenvector 2 (nm)<br>mean r.m.s.d.<br><!-- End of picture text -->

**Fig. 2 | Transcriptional changes in** **_ABCA7_ LoF and** **_ABCA7_ p.Ala1527Gly excitatory neurons. a** , Kernel density plots of gene perturbation scores ( _S_ = −log10[ _P_ ] × sign(log2[FC]); unadjusted Limma-Voom _P_ values; _n_ = 12 (LoF), _n_ = 24 (control) individuals) per Kernighan–Lin cluster. Positive _S_ indicates increased expression in _ABCA7_ LoF. The solid lines show the cluster means; the top pathways are indicated. Kernighan–Lin clustering performed on leadingedge genes from perturbed pathways (fGSEA, WikiPathways; unadjusted _P_ < 0.05; Methods). **b** , Kernighan–Lin gene–pathway graph related to **a** : genes (circles) and pathways (squares) are indicated. **c** , Schematic of the _ABCA7_ gene, highlighting the p.Ala1527Gly variant (purple arrow). Cohort overview for snRNA-seq data from post-mortem PFC, comparing carriers of _ABCA7_ Gly1527 (≥1 allele) with Gly1527 non-carriers, that is, Ala1527 carriers (data from ref. 21). The diagram was created using BioRender. **d** , Perturbation of _ABCA7_ LoF-associated gene clusters (from **a** ) in excitatory neurons from Ala1527 

( _n_ = 227 individuals) versus Gly1527 ( _n_ = 133 individuals) carriers (fGSEA analysis of _ABCA7_ LoF clusters 0–7). Normalized enrichment scores (NES) are shown. The top unadjusted _P_ values are indicated. Positive scores indicate upregulation in Gly1527 variant carriers. **e** , The closed-conformation ABCA7 structure, highlighting the simulated domain (residues 1517–1756, yellow) and the lipid bilayer (orange). The inset shows Ala1527 (grey) and Gly1527 (purple). **f** , The root mean squared deviation (r.m.s.d.) of the ABCA7 domain (from **e** ) with the Ala1527 (grey) or Gly1527 (purple) variant, relative to the closedconformation reference during simulations. Inset: the average positional fluctuations of Cα atoms. Statistical analysis was performed using a twosided Mann–Whitney _U_ -test. **g** , Projection of Cα atom positional fluctuations onto first two principal components for the Ala1527 (top, grey) and Gly1527 (bottom, purple) variants during simulations. 

relevant AD-associated variant<sup>1</sup> . Both variants likely produce severely truncated ABCA7 proteins or trigger nonsense-mediated decay; however, transcript rescue mechanisms such as exon skipping cannot be excluded<sup>24</sup> . We differentiated these iPS cells into induced neurons (iNs) through doxycycline-inducible _NGN2_ expression<sup>25</sup> (Supplementary Fig. 5a). Wild-type (WT) and _ABCA7_ LoF neurons both expressed neuronal markers, formed robust neuronal processes within 2–4 weeks 

(Supplementary Fig. 5b,c), and exhibited electrophysiological activity (Extended Data Fig. 8a–e). _ABCA7_ LoF neurons demonstrated increased excitability, firing action potentials at lower thresholds than WT neurons (Extended Data Fig. 8f,g), consistent with neuronal hyperexcitability observed in AD. 

We next examined whether transcriptional signatures identified in _ABCA7_ LoF post-mortem neurons were recapitulated in iNs using 

Nature | Vol 647 | 13 November 2025 | **465** 



<!-- Start of picture text -->
Article<br><!-- End of picture text -->



<!-- Start of picture text -->
a PTC PTC c e<br>CRISPR<br>iPSC OR p.Tyr622*<br>A T G A A C T A G A p.Glu50fs*3 T.14 WT versus p.Tyr622* iNs Representative cluster terms<br>Exon 3 Exon 15 WT 0.5 T.10 Non-alcoholic fatty liver disease<br>T.10 Electron-transport chain (OXPHOS system)<br>p.Glu50fs*3 p.Tyr622* ABCA7 T.15 T.9 0.250 T.11 Mitochondrial complex I assembly model Nuclear receptors meta-pathwayNRF2 pathway<br>WT p.Tyr622* p.Glu50fs*3 T.7 T.13 0.50 Aryl hydrocarbon receptor pathway<br>T.8 T.11 T.12 Cytoplasmic ribosomal proteins<br>0<br>T.12 0.1 T.13 PPAR signalling pathwayAdipogenesis<br>0 Angiopoietin like protein 8 regulatory pathway<br>eS 0.25 1 Ae T.14 ~ Proteasome degradationParkin-ubiquitin proteasomal system pathway<br>0 Ciliary landscape<br>b Pearson  r  = 0.841 d Overlap of K–L clusters Jaccard index 0.1 T.15 Circadian-rhythm-related genesSleep regulation<br>15 PM.2 * 0.4 0 Parkinson's disease pathway<br>10 PM.6PM.3 0.3 0.10 T.7 Brain-derived neurotrophic factor signalling pathwayProlactin signalling pathwayVEGFA–VEGFR2 signalling pathway<br>5 PM.1 * 0.2 0.25 T.8 Eukaryotic transcription initiationPyrimidine metabolism<br>0 PM.7 0 Cell cycle<br>−5 PM.0PM.4 * * 0.1 0.10 T.9 SREBPCholesterol biosynthesis pathwayOxidation by cytochrome P450<br>−10 PM.5 * * 0 −10 0 10<br>−15 a p.TUp in yr622* –log10[ P ] × sign(log2[FC])<br>−15 −10 −5 0 5 10 15 WT versus p.Tyr622*<br>WT versus p.Tyr622*<br>f g h P  = 0.004<br>Mitochondria-associated genes (MitoCarta) P  = 2.868 × 10 –4<br>6 CAT STOM CASP3 P  = 2.225 × 10 –5 P  = 0.002 WT p.Tyr622* p.Glu50fs*3<br>5 1.0 1.0<br>COX7A1 MAOA<br>4 DNAJC15 SEPTIN4 MTHFD2L 0.5 0.8<br>PNPO CRYZ 0.2<br>32 SLC25A43SLC25A23PDE2AMT-ND2BID BCL2L1 FUNDC1COQ3SUCLG1 0 0.60.4<br>MMADHC 0.1 −0.5<br>0.2<br>1 Down in  Up in    = 0.2<br>0 Ca f p.Tyr622* oe. p.Tyr622* 0 qi   = 0.15 R   = 0.12 e −1.0 gtLe ee ) 0<br>−3 −2 −1 0 1 2 3 WT p.Tyr622* p.Glu50fs*3 WT p.Tyr622* p.Glu50fs*3<br>log2[FC]<br>i j k Neutral lipids Phospholipids<br>0.350.30 P  = 0.039 WT p.Tyr622* 1.0 0.8 P  = 0.022 WT p.Tyr622* 1.0 2.001.75 SphingolipidsPC(30:0)PE(40:7e) PG(18:0_22:4)SteroidZyE() ZyE(0:0)<br>0.25 0.8 0.6 0.8 1.501.25 PE(42:7e)PC(31:0)PC(32:0) PE(42:10e)LPE(18:0)<br>0.20 0.6 0.6 1.00 PC(10:0_23:0)PC(34:0) LPC(16:0)PC(34:0e)<br>0.15 0.4 0.4 0.4 0.75<br>0.10 0.2 0.2 0.2 0.50<br>0.05 0.25<br>0 “m aee 0 0 Fee a ... 0 0 at Up in p.Tyr622*<br>WT p.Tyr622* WT p.Tyr622* −2 0 2 4<br>log2[FC]<br>Density<br>(post-mortem)<br>Control versus  ABCA7  LoF<br>WT versus p.Glu50fs*3 Down in<br>.Glu50fs*3p<br>T.7 T.8 T.9 T.10 T.11 T.12 T.13 T.14 T.15<br>MitoHealth<br>( score) z<br>MitoHealth intensity MitoHealth intensity<br>[] × sign(log[FC])–log P adj102<br>NeuN/GFP<br>Uncoupled mitochondrial OCR (%)<br>CellROX<br>TMRM (baseline)<br>CellROX intensity CellROX intensity<br>)TMRM intensity (Δ  m Mask TMRM intensity ()Δ  m Mask [] × sign(log[FC])–log P adj102<br><!-- End of picture text -->

**Fig. 3 |** **_ABCA7_ LoF variants impact mitochondrial function in neurons. a** , iPS cell (iPSC)-derived isogenic iNs with _ABCA7_ PTC variants (exon 3: p.Glu50fs*3; exon 15: p.Tyr622*). The gene schematic shows exons (rectangles) and introns (lines). The diagram was created using BioRender. Confocal MAP2 staining is shown. **b** , Correlation of gene perturbation scores ( _S_ = −log10[ _P_ ] × sign(log2[FC]); unadjusted _P_ values were computed using Limma-Voom) from bulk mRNA-seq data. _n_ = 2 (WT) and _n_ = 5 (for each LoF line) wells. **c** , Kernighan–Lin clustering of leading-edge genes from perturbed pathways in WT versus p.Tyr622* iNs (fGSEA, WikiPathways; FDR-adjusted _P_ < 0.05). For the gene–pathway graph, genes (circles) and pathways (squares) are indicated. **d** , Heat map (Jaccard index) comparing Kernighan–Lin (K–L) clusters from p.Tyr622* iNs and postmortem neurons (from Fig. 2a,b). Upregulated (red) and downregulated (blue) clusters in LoF neurons are indicated. FDR-adjusted _P_ was calculated by permutation (1,000 iterations, one-sided). **e** , Kernel density plots of gene perturbation scores per cluster. Positive _S_ indicates increased expression in p.Tyr622* iNs. The solid lines show the cluster means. The top pathways are indicated. **f** , Volcano plot of genes encoding mitochondrial proteins (MitoCarta); genes with FDR-adjusted _P_ < 0.05 (Limma-Voom) in WT versus p.Tyr622* iNs are coloured. The top ten upregulated and downregulated 

genes are labelled. **g** , Seahorse mitochondrial uncoupled OCR (%). _n_ = 18 (WT), _n_ = 17 (p.Tyr622*) and _n_ = 13 (p.Glu50fs*3) wells; two experiments. **h** , MitoHealth intensity. _n_ = 8 (WT), _n_ = 11 (p.Tyr622*) and _n_ = 9 (p.Glu50fs*3) wells; around 3 × 10<sup>3</sup> cells per condition; three experiments. Statistical analysis was performed using a linear mixed-effects model. Maximum-intensity projections are shown with NeuN/GFP clipped at the 90th percentile, _γ_ -corrected ( _γ_ = 0.5). **i** , The average TMRM intensity per 75th percentile mask ( _n_ = 4 (WT) and _n_ = 5 (p.Tyr622*) wells; mean projection over time). **j** , The average CellROX intensity per 75th percentile mask. _n_ = 10 wells per genotype. **k** , Differentially abundant lipid species in WT versus p.Tyr622* iNs (coloured by class); species are labelled if FDR-adjusted _P_ < 0.05, |log[FC]| > 1, two-sided _t_ -test, unequal variances assumed. _n_ = 10 (WT) and _n_ = 8 (p.Tyr622*) wells. For **a** – **k** , experiments were carried out after 4 weeks of differentiation; wells represent technical replicates. For **g** – **j** , analysis was performed using two-sided _t_ -tests following Shapiro–Levene tests; the box plots show the median (centre line), interquartile range (IQR) (box limits) and 1.5 × IQR (whiskers). For **g** – **j** , datapoints represent the per-well mean. Experiments were performed once ( **a–f** , **j** and **k** ) or at least twice ( **g** – **i** ). Scale bars, 62 μm ( **a** ) and 125 μm ( **h** – **j** ). 

**466** | Nature | Vol 647 | 13 November 2025 

bulk mRNA-seq after 4 weeks of differentiation (Supplementary Table 9). Transcriptional perturbations between the p.Glu50fs*3 and p.Tyr622* variants were strongly correlated (Pearson correlation = 0.84; Fig. 3b). GSEA revealed 15 significantly perturbed pathways for each variant (false-discovery rate (FDR)-adjusted _P_ < 0.05; WikiPathways; Supplementary Table 10). Kernighan–Lin partitioning of these pathways identified nine transcriptional clusters perturbed in WT versus p.Tyr622* and ten clusters in WT versus p.Glu50fs*3 (Fig. 3c, Extended Data Fig. 9a and Supplementary Table 10). These clusters showed substantial overlap between the two variants, with eight out of nine clusters from p.Tyr622* significantly overlapping with eight out of ten clusters from p.Glu50fs*3 (FDR-adjusted _P_ < 0.05; Extended Data Fig. 9b). Moreover, we observed significant concordance with transcriptional signatures from post-mortem excitatory neurons, with five out of nine p.Tyr622*-associated clusters and seven out of ten p.Glu50fs*3-associated clusters overlapping significantly with post-mortem ones, predominantly with concordant directional changes (Fig. 3d and Extended Data Fig. 9c). For example, consistent with post-mortem findings, p.Tyr622* iNs exhibited downregulated clusters associated with lipid metabolism (T.9 and T.13) and upregulated clusters related to cell cycle regulation and proteasomal activity (T.8 and T.14) compared with WT neurons (Fig. 3e). A mitochondrial cluster (T.10) showed the strongest overlap with post-mortem neurons (cluster PM.1), being consistently upregulated in both variant lines (Fig. 3d and Extended Data Fig. 9c). Together, these data support a causal relationship between _ABCA7_ LoF variants and multiple transcriptional disruptions in excitatory neurons, particularly affecting proteostasis, cell cycle, lipid metabolism and mitochondrial function. 

###### **_ABCA7_ LoF variants impact mitochondria** 

To investigate mitochondrial alterations in _ABCA7_ LoF iNs in more depth, we analysed the expression of 1,136 genes encoding mitochondrial proteins from the MitoCarta database (Supplementary Table 3). Upregulated genes in p.Tyr622* neurons included mitochondrial apoptosis pathway genes (such as _CASP3_ and _BID_ ) and OXPHOS subunits, previously identified in clusters PM.1 and T.10 (Fig. 3f and Supplementary Table 11). Conversely, downregulated genes were enriched for β-oxidation ( _ACAD_ and _CPT_ ), mitochondrial metabolite transport ( _SLC25_ ) and oxidative stress detoxification ( _CAT_ ) (Fig. 3f and Supplementary Table 11). Similar gene expression profiles were observed in the p.Glu50fs*3 variant (Extended Data Fig. 9e). 

We directly assessed mitochondrial function by measuring the oxygen-consumption rates (OCRs) using the Seahorse assay (Extended Data Fig. 10a,b). During OXPHOS, OCR-driven proton movement across the inner mitochondrial membrane maintains mitochondrial membrane potential (Δ _Ψ_ m) and supports ATP production (Extended Data Fig. 10c). To account for differences in cell viability and mitochondrial abundance, we analysed internally normalized OCR ratios. Spare respiratory capacity—representing the mitochondria’s ability to increase respiration in response to demand—was comparable between WT and _ABCA7_ LoF neurons (Extended Data Fig. 10d,e). However, _ABCA7_ LoF neurons showed significantly reduced uncoupled mitochondrial respiration, defined as the proportion of basal oxygen consumption dedicated to maintaining membrane potential lost due to proton leakage rather than ATP synthesis<sup>26</sup> , compared with WT neurons (Fig. 3g and Extended Data Fig. 10f). The uncoupled mitochondrial OCR in WT neurons (approximately 20%; Fig. 3g) aligns with previous reports for neurons and other cell types<sup>27,28</sup> , indicating that _ABCA7_ LoF neurons exhibited abnormally low mitochondrial uncoupling. Consistent with this finding, expression of _UCP2_ —a mitochondrial uncoupling protein expressed in the brain<sup>29</sup> —was reduced in _ABCA7_ LoF neurons (Extended Data Fig. 10g). 

As reduced mitochondrial uncoupling can result in an elevated Δ _Ψ_ m, we assessed Δ _Ψ_ m using MitoHealth and TMRM dyes, both of which accumulate in mitochondria proportionally to the membrane potential. Both dyes showed higher fluorescence—indicative of elevated Δ _Ψ_ m—in _ABCA7_ LoF neurons compared with in WT neurons (Fig. 3h,i). Signal specificity was confirmed by decreased fluorescence after FCCP-induced depolarization (Extended Data Fig. 10h). As mitochondrial uncoupling regulates reactive oxygen species (ROS) generation<sup>27</sup> , we next measured oxidative stress using CellROX dye. _ABCA7_ LoF neurons showed significantly increased fluorescent CellROX signal compared with WT neurons (Fig. 3j). Together, these data indicate that _ABCA7_ LoF variants decrease mitochondrial uncoupling, resulting in elevated membrane potential and increased oxidative stress. 

###### **_ABCA7_ LoF alters PC balance** 

As ABCA7 functions as a lipid transporter, we used liquid chromatography coupled with mass spectrometry (LC–MS) to examine lipid profiles in WT and _ABCA7_ LoF iNs (Supplementary Table 12). Comparing WT and p.Glu50fs*3 iNs revealed significant changes across several lipid classes, including neutral lipids, phospholipids, sphingolipids and steroids (Extended Data Fig. 11a,b). Notably, triglycerides (TGs), particularly long-chain polyunsaturated species, were frequently elevated in p.Glu50fs*3 iNs (Extended Data Fig. 11b,c). 

Consistent with ABCA7’s known transport of phospholipids<sup>5,23</sup> , phosphatidylcholines (PCs)—key structural membrane components and potential ABCA7 substrates<sup>6</sup> —were prominently affected, with approximately 22% of detected PC species perturbed in p.Glu50fs*3 iNs (Extended Data Fig. 11b). Analysis by fatty acid saturation showed significant enrichment of saturated PCs among upregulated species (hypergeometric _P_ = 0.026; Extended Data Fig. 11d). By contrast, several highly unsaturated polyunsaturated fatty acid (PUFA)-containing PCs showed decreased abundance (for example, PC(44:7) and PC(38:7); Extended Data Fig. 11e,f). 

Lipidomics analysis in p.Tyr622* iNs (conducted in positive-ionization mode) revealed similarly increased saturated PCs (hypergeometric _P_ = 0.044; Fig. 3k and Extended Data Fig. 11g,h). However, PUFA-containing PCs and long-chain TGs were not reliably detected in this analysis (Extended Data Fig. 11i,j). 

De novo PC synthesis occurs through the Kennedy pathway, followed by fatty acyl chain remodelling through the Lands cycle, mediated by LPCAT enzymes, with LPCAT3 specifically introducing PUFA chains<sup>30</sup> . _LPCAT3_ expression was reduced in both p.Tyr622* and p.Glu50fs*3 iNs compared with in WT iNs (Extended Data Fig. 11k,l), consistent with elevated saturated PC levels. Overall, these results indicate that _ABCA7_ LoF neurons accumulate neutral lipids, including long-chain polyunsaturated TGs and sterol lipids (zymosteryl), and show enriched saturated PC content. 

###### **CDP-choline reverses** **_ABCA7_ LoF effects** 

Previous studies showed that inhibition of de novo PC synthesis through the Kennedy pathway increased PC saturation in yeast, whereas boosting this pathway using exogenous choline reversed APOE4-induced lipid defects, including saturation changes, in human astrocytes<sup>31,32</sup> . We therefore tested whether choline supplementation could similarly mitigate _ABCA7_ LoF-induced phenotypes in iNs. To test this, we first treated p.Tyr622* iNs with CDP-choline for 2 weeks and performed targeted LC–MS analysis. CDP-choline treatment elevated extracellular CDP-choline from undetectable to detectable levels (Extended Data Fig. 12a and Supplementary Table 13). Furthermore, CDP and choline specifically accumulated in medium conditioned by treated p.Tyr622* cells (Extended Data Fig. 12a), indicating extracellular hydrolysis. Intracellular choline was significantly increased after treatment (Extended Data Fig. 12b), along with elevated expression of choline 

Nature | Vol 647 | 13 November 2025 | **467** 

#### Article 

transporters (Extended Data Fig. 12c), confirming successful choline uptake by p.Tyr622* iNs. 

We hypothesized that increased intracellular choline would enhance PC synthesis. Indeed, lipidomic analysis showed elevated levels of choline-containing phospholipids—particularly PCs, lysophosphatidylcholines (LPCs) and sphingomyelins—alongside a reduction in a single TG species, with other neutral lipid species showing a similar downward trend (Fig. 4a and Supplementary Table 12). Correspondingly, _PCYT1B_ , the rate-limiting enzyme of Kennedy pathway-mediated PC synthesis, showed increased expression (Extended Data Fig. 12c). Moreover, LPCAT enzymes, including _LPCAT3_ , exhibited higher expression after treatment (Extended Data Fig. 12d), consistent with increases to several unsaturated PC species (Fig. 4a and Extended Data Fig. 12e). These findings suggest that CDP-choline enhances the synthesis and remodelling of choline-containing lipids in _ABCA7_ LoF iNs. 

Next, we characterized changes induced by CDP-choline treatment using LC–MS-based metabolomics and bulk RNA-seq. Although many metabolites altered by treatment could not be annotated, principal component analysis indicated that CDP-choline treatment reversed the separation between WT and p.Tyr622* iNs along the first principal component (PC1; Extended Data Fig. 12f). Transcriptomic analysis further demonstrated clear separation between treated and untreated samples (Extended Data Fig. 12g). Notably, the transcriptional signature of CDP-choline treatment negatively correlated with the p.Tyr622* signature (Fig. 4b), indicating partial restoration toward the WT state. Kernighan–Lin cluster analysis comparing untreated versus treated p.Tyr622* samples revealed significant overlap in seven out of nine clusters identified between p.Tyr622* and WT, with five clusters showing reversed directional changes after treatment (Fig. 4c–e and Supplementary Table 10). 

Specifically, clusters associated with proteasomal and ribosomal functions (T+C.25, T+C.31), previously upregulated in p.Tyr622* iNs, were downregulated by CDP-choline treatment (Fig. 4e). Importantly, mitochondrial cluster T+C.26, strongly overlapping with mitochondrial cluster T.10 observed in post-mortem data (PM.1), also reversed after treatment (Fig. 4e). Analysis of MitoCarta genes confirmed a significant reversal in the expression of genes encoding mitochondrial proteins (Extended Data Fig. 12h), including reduced apoptosis-related genes ( _BID_ and _CASP3_ ; Fig. 3f), restored mitochondrial metabolic signatures (Supplementary Table 14) and elevated mitochondrial fusion regulators ( _MFN2_ and _OPA1_ ), which support mitochondrial biogenesis and function<sup>33</sup> . Overall, CDP-choline treatment significantly reversed gene expression changes associated with _ABCA7_ LoF. 

To assess whether CDP-choline treatment could restore mitochondrial uncoupling to WT levels, we repeated the Seahorse assay on p.Tyr622* iNs with and without treatment (Extended Data Fig. 12i,j). CDP-choline treatment significantly increased uncoupled respiration in p.Tyr622* iNs to WT levels (Fig. 4g), without altering the spare respiratory capacity (Extended Data Fig. 12k). Supporting this result, both TMRM and MitoHealth dyes showed lower fluorescence—indicative of decreased Δ _Ψ_ m—in treated cells compared with in untreated cells (Fig. 4h and Extended Data Fig. 12l). Moreover, CDP-choline significantly reduced oxidative stress, as indicated by decreased CellROX fluorescence (Fig. 4i). 

###### **CDP-choline reduces AD phenotypes** 

Finally, we evaluated whether CDP-choline treatment could ameliorate key AD-associated phenotypes, as ABCA7 dysfunction has been linked to altered amyloid-β (Aβ) processing<sup>13</sup> . p.Tyr622* iNs secreted significantly higher Aβ40 and showed a trend toward increased Aβ42 secretion, although the absolute levels remained relatively low (Extended Data Fig. 13a). To examine the effects in a model with stronger pathology, we differentiated p.Tyr622* and WT lines into cortical organoids matured for approximately 6 months, a stage at which 

robust Aβ secretion was observed (approximately twofold to fourfold higher than iNs; Extended Data Fig. 13b,c). Treatment for 4 weeks with 1 mM CDP-choline normalized Aβ40 and Aβ42 secretion in p.Tyr622* organoids to WT levels (Fig. 4j); this effect was concentration and duration dependent (Extended Data Fig. 13c). Furthermore, CDP-choline treatment at 100 μM significantly reduced neuronal hyperexcitability in dissociated cortical organoids, as assessed by electrophysiology (Fig. 4k). 

###### **Discussion** 

Here we generated a transcriptional atlas to identify potential celltype-specific effects of _ABCA7_ LoF variants in the human PFC. Excitatory neurons expressed the highest levels of _ABCA7_ and showed transcriptional alterations in pathways related to lipid biosynthesis, mitochondrial respiration and cellular stress, including upregulation of DNA-damage-response genes, as well as changes in inflammatory and synaptic genes. Experimental validation of predictions from this atlas revealed that _ABCA7_ LoF variants impaired mitochondrial uncoupling, elevated mitochondrial membrane potential and increased ROS levels in human iNs. Consistent with ABCA7’s function as a phospholipid transporter, _ABCA7_ LoF altered PC composition in these neurons, characterized by increased saturated PCs and reduced highly polyunsaturated PCs. CDP-choline treatment increased PC synthesis, elevated expression of PC-remodelling enzymes, and corrected mitochondrial uncoupling deficits, mitochondrial membrane potential and oxidative stress. Furthermore, CDP-choline supplementation reduced neuronal hyperexcitability and amyloid-β secretion. 

Our findings indicate that _ABCA7_ LoF neurons accumulate saturated PC species, consistent with recent reports of phospholipid saturation imbalance in human amyotrophic lateral sclerosis and frontotemporal dementia neurons<sup>34</sup> . Treatment with CDP-choline, which boosts de novo PC synthesis, effectively reduced the downstream effects of _ABCA7_ LoF but did not fully normalize the lipid profile. Enhancing de novo PC synthesis with CDP-choline may broaden the diversity of PC species by providing additional substrates for the Lands cycle. This cycle rapidly remodels the PC pool, generating diverse saturated and unsaturated PCs<sup>35,36</sup> , potentially counteracting an excess of saturated species. Although further studies are needed to fully characterize these lipid alterations and their functional implications, and investigate the specificity of CDP-choline treatment, our data suggest that disrupted PC metabolism may contribute to neuronal dysfunction associated with _ABCA7_ LoF variants. 

PCs are abundant components of biological membranes, including mitochondrial membranes. Changes in their fatty acyl chain composition impact mitochondrial bioenergetics, dynamics and membrane potential<sup>37</sup> . Mitochondrial dysfunction, including impaired mitochondrial uncoupling, is increasingly linked to ageing and neurodegeneration, although its specific role in AD remains unclear<sup>38</sup> . Neurons heavily depend on mitochondrial OXPHOS to meet their energy demands<sup>39</sup> , and regulated mitochondrial uncoupling supports neuronal health by controlling mitochondrial membrane potential, reducing ROS and promoting mitochondrial biogenesis<sup>40,41</sup> . Elevated oxidative stress resulting from impaired uncoupling could contribute to neuronal DNA damage and inflammation observed in AD brains<sup>42</sup> , both of which are transcriptionally evident in _ABCA7_ LoF carriers. 

Further studies are needed to clarify how ABCA7 regulates PC composition. Previous research suggests that ABCA7 transports PC and its Lands cycle derivatives, LPCs<sup>6</sup> . We speculate that impaired ABCA7 floppase activity, which moves phospholipids between membrane leaflets, might initially cause PC accumulation at the inner leaflet. This buildup could trigger compensatory downregulation of PC synthesis. Supporting this idea, the Kennedy pathway’s rate-limiting enzyme, CTP:phosphocholine cytidylyltransferase, is activated after binding 

**468** | Nature | Vol 647 | 13 November 2025 



<!-- Start of picture text -->
a Fatty acyl and other lipids Phospholipids c e p.Tyr622* + H2O versus + CDP-choline Representative cluster terms<br>Neut ral lipids St eroi d Sphingolipids T+C. 24 T+C.33 0.2 T+C.24 Breast cancer pathway<br>3.02.5 LPC(18:1e)SM(d18:1_18:3)SM(d36:0)LPC(14:1) T+C.3 1 T +C.28 T+C.29 0.20 T+C.25 Proteasome degradationES cell pluripotency pathwaysEpithelial-to-mesenchymal transition in cancer<br>LPC(12:0) T+ C.30 Parkin-ubiquitin proteasomal system pathway<br>2.01.5 TG(16:0_16:0_16:0)PC(19:0)SM(d36:1) SM(d18:1_22:1)PC(32:4)PC(16:2e_16:0) T+C.26 T +C.3 2 T+ C.2 7 0.250 T+C.26 Electron-transport chain (OXPHOS)Non-alcoholic fatty liver diseaseCiliary landscape<br>SM(d18:1_18:1) SM(d32:1) 0 Oxidative phosphorylation<br>1.0 SM(d38:1) T+C.25 0.05 T+C.27 Eukaryotic transcription initiationGABA receptor signalling<br>0.5 Down with Up with 0 Pyrimidine metabolism<br>0 jp CDP-choline CDP-choline ee 0.1 PO T+C.28 MAPK signalling pathwayInsulin signalling<br>−4 2h −2 0 2 0 z Angiopoietin like protein 8 regulatory pathway<br>log2[FC] 0.1 T+C.29 Integrin-mediated cell adhesionFocal adhesion<br>b Pearson  r  = –0.487 d Overlap of K–L clusters 0 Hippo–Merlin signalling dysregulation<br>1510 T+C.28T+C.27T+C.30 * * * * 0.050 T+C.30 DNA replicationG1 to S cell cycle controlSREBP<br>T+C.26 * 0.4 0.25 T+C.31 Cytoplasmic ribosomal proteins<br>5 T+C.33 *<br>T+C.31 * * 0<br>−50 T+C.24T+C.25T+C.32 * * * 0.2 0.050 T+C.32 GPCRs, class A rhodopsin-likeCircadian-rhythm-related genesPeptide GPCRs<br>−10 T+C.29 0 0.2 T+C.33 MET in type 1 papillary renal cell carcinomaERBB signalling pathway<br>0 Chemokine signalling pathway<br>−15 −15 cn −10 −5 0 Up in LoF5 10 15 WT versus p.Tyr622* ee –log10[ P ] × sign(log0 2[FC])25<br>WT versus p.Tyr622*<br>f Mitochondria-associated genes (MitoCarta) UQCRFS1 g P  = 0.002 h 0.25 P  = 0.002 +H2O ABCA7  p.Tyr622*+CDP-choline<br>CAT 1.0<br>10 CASP3 0.3<br>COX7A2 DNAJC15 0.20 0.8<br>86 MTHFD2L MTPAPC5orf63COMTACOT9 GATMPDK3PNPOTSTD1 KMO 0.2 0.15 0.6<br>4 APOOL BID DCAKDFHIT 0.1 0.10 0.4<br>HSD17B4   = 0.2<br>2 Down with  Up with 0   = 0.14 0.05 0.2<br>0 CDP-Choline CDP-Choline p.Tyr622*+ H2O + CDP-cholinep.Tyr622* 0<br>0<br>−3 −2 −1 0 1 2 3 p.Tyr622* p.Tyr622*<br>log2[FC] + H2O 7 + CDP-choline<br>i ABCA7  p.Tyr622* j k P  = 0.016<br>P  = 0.011 +H2O +CDP-choline P  = 0.044 P  = 0.002<br>0.8 1.0 P  = 7.537 × 10 –4 P  = 1.851 × 10 –4 P  = 0.004<br>3<br>0.8<br>0.6 1,000<br>0.6 400 2<br>0.4 500<br>0.4 200 1<br>0.2 0.2 0 0 0<br>WT p.Tyr622* p.Tyr622* WT p.Tyr622* p.Tyr622* WT p.Tyr622* p.Tyr622*<br>0 + H2O + H2O + CDP-choline + H2O + H2O + CDP-choline + H2O + H2O + CDP-choline<br>0<br>p.Tyr622* p.Tyr622*<br>+ H2O o + CDP-choline e)<br>oo te<br>Fig. 4 | CDP-choline reverses  ABCA7  LoF impacts in neurons. a , Differentially  CDP-choline are indicated in colour. Bold font indicates shared top genes with<br>abundant lipid species in p.Tyr622* iNs with or without CDP-choline. Species are  Fig. 3f.  g , Seahorse mitochondrial uncoupled OCR (%).  n  = 6 (p.Tyr622* + H2O)<br>labelled if unadjusted  P  < 0.05, |log[FC]| > 1 (two-sided  t -test, equal variances  and 8 (p.Tyr622* + CDP-choline) wells.  h , The average TMRM intensity per<br>assumed).  n  = 5 wells per condition.  b , Correlation of gene scores comparing  masked region (75th percentile threshold;  n  = 8 wells per condition).  i , The<br>WT versus p.Tyr622* iNs and p.Tyr622* iNs with or without CDP-choline ( n  = 2  average CellROX intensity per masked region (75th percentile threshold;  n  = 10<br>(WT),  n  = 5 (p.Tyr622* + H2O) and 2O) and O) and  n  = 5 (p.Tyr622* + CDP-choline); experiment  wells per condition; same experiment as in Fig. 3j).  j , Secreted Aβ, cortical<br>from Fig. 3).  c , Kernighan–Lin clustering of leading-edge genes in p.Tyr622* iNs  organoids (182-day culture, with or without 1 mM CDP-choline for 4 weeks).<br>with or without CDP-choline (fGSEA, WikiPathways; FDR-adjusted  P  < 0.05).  n  = 20 (WT),  n  = 19 (p.Tyr622*) and  n  = 14 (p.Tyr622* + CDP-choline) organoids.<br>Gene–pathway graph: genes (circles) and pathways (squares) are indicated.  k , Spontaneous action potentials in dissociated cortical organoids (150 day<br>d , Heat map (Jaccard index) comparing Kernighan–Lin clusters in p.Tyr622* iNs  culture, with or without 100 μM CDP-choline for 2 weeks).  n  = 7 (WT),  n  = 13<br>with or without CDP-choline and WT versus p.Tyr622* iNs (Fig. 3c,e). Upregulated  (p.Tyr622*) and  n  = 9 (p.Tyr622* + CDP-choline) cells. Statistical analysis was<br>(red) and downregulated (blue) clusters in p.Tyr622* iNs + CDP-choline relative  performed using two-sided Mann–Whitney  U -tests following a Shapiro test. For<br>to p.Tyr622* iNs or in p.Tyr622* iNs relative to WT are indicated; FDR-adjusted  a – i , 4-week differentiation was performed. +CDP-choline indicates treatment<br>permutation  P  values (1,000 iterations, one-sided).  e , Kernel density plots of  with 100 μM CDP-choline during the last 2 weeks; wells represent technical<br>gene scores per cluster. Positive  S  represents an increase in the p.Tyr622*+  replicates. For  g – k , the box plots show the median (centre line), IQR (box limits)<br>CDP-choline condition. The solid lines show the cluster means. The top pathways  and 1.5 × IQR (whiskers). For  g – j , statistical analysis was performed using<br>are indicated.  f , Volcano plot of genes encoding mitochondrial proteins. Genes  two-sided  t -tests following Shapiro–Levene tests. Experiments were performed<br>with FDR-corrected  P  < 0.05 (Limma-voom) in p.Tyr622* iNs with or without  once ( g ,  i  and  k ) and at least twice ( a–f ,  h  and  j ). Scale bars, 125 μm ( h  and  i ).<br>[] × sign(log[FC])–log P 102<br>Density<br>Jaccard index<br>p.Tyr622* ± CDP-choline<br>O versusp.Tyr622* + H2 p.Tyr622* + CDP-choline Down with CDPcholine-<br>T.7 T.8 T.9 T.10 T.11 T.12 T.13 T.14 T.15<br>TMRM dye ()Δ  m<br>OCR (%)<br>[] × sign(log[FC])–log P adj102 Uncoupled mitochondrial TMRM intensity ()Δ  m Mask TMRM intensity ()Δ  m<br>CellROX<br>CellROX intensity CellROX intensity –1β40 levels (pg ml)A –1β42 levels (pg ml)A Spontaneous action potentials (Hz)<br>Mask<br><!-- End of picture text -->

abundant lipid species in p.Tyr622* iNs with or without CDP-choline. Species are labelled if unadjusted _P_ < 0.05, |log[FC]| > 1 (two-sided _t_ -test, equal variances assumed). _n_ = 5 wells per condition. **b** , Correlation of gene scores comparing WT versus p.Tyr622* iNs and p.Tyr622* iNs with or without CDP-choline ( _n_ = 2 (WT), _n_ = 5 (p.Tyr622* + H2O) and 2O) and O) and _n_ = 5 (p.Tyr622* + CDP-choline); experiment from Fig. 3). **c** , Kernighan–Lin clustering of leading-edge genes in p.Tyr622* iNs with or without CDP-choline (fGSEA, WikiPathways; FDR-adjusted _P_ < 0.05). Gene–pathway graph: genes (circles) and pathways (squares) are indicated. **d** , Heat map (Jaccard index) comparing Kernighan–Lin clusters in p.Tyr622* iNs with or without CDP-choline and WT versus p.Tyr622* iNs (Fig. 3c,e). Upregulated (red) and downregulated (blue) clusters in p.Tyr622* iNs + CDP-choline relative to p.Tyr622* iNs or in p.Tyr622* iNs relative to WT are indicated; FDR-adjusted permutation _P_ values (1,000 iterations, one-sided). **e** , Kernel density plots of gene scores per cluster. Positive _S_ represents an increase in the p.Tyr622*+ CDP-choline condition. The solid lines show the cluster means. The top pathways are indicated. **f** , Volcano plot of genes encoding mitochondrial proteins. Genes with FDR-corrected _P_ < 0.05 (Limma-voom) in p.Tyr622* iNs with or without 

Nature | Vol 647 | 13 November 2025 | **469** 

#### Article 

to PC-deficient membranes<sup>43</sup> . Such conditions could shift the existing PC pool toward more saturated species, as previously shown in yeast<sup>31</sup> . Impaired floppase activity involving PCs, LPCs or other phospholipids transported by ABCA7, such as phosphatidylserines<sup>23</sup> , might also indirectly alter PC composition by changing membrane fluidity and curvature<sup>44</sup> . These membrane changes could then affect lipid metabolism by modulating enzymes such as LPCAT3, which helps to maintain levels of unsaturated phospholipids<sup>45,46</sup> . 

Consistent with our findings linking PC imbalance to mitochondrial dysfunction in _ABCA7_ LoF neurons, a recent independent study reported mitochondrial impairment associated with phosphatidylglycerol deficiency in ABCA7-deficient neurospheroids<sup>11</sup> , further emphasizing lipid metabolism as a therapeutic target. Here we demonstrate that CDP-choline—a safe and widely available dietary supplement<sup>47</sup> — reverses key aspects of _ABCA7_ LoF-induced neuronal dysfunction, including AD pathology and neuronal hyperexcitability. Recent studies from our laboratory similarly linked PC and fatty acid saturation imbalances to _APOE4_ -associated dysfunction<sup>32</sup> and cognitive resilience to AD pathology<sup>48</sup> , highlighting broad relevance for PC disruptions in AD risk. 

Supporting the therapeutic potential of targeting phospholipid metabolism in AD, dietary choline supplementation in APP/PS1 mouse models significantly reduced amyloid pathology<sup>49</sup> , aligning with our findings in cortical organoids. Moreover, recent studies in _Drosophila_ amyotrophic lateral sclerosis/frontotemporal dementia models demonstrated that in vivo overexpression of fatty acid desaturases improved survival, probably through correction of phospholipid saturation imbalances<sup>34</sup> . Notably, a recent epidemiological study also linked higher dietary choline intake to reduced AD risk in humans<sup>50</sup> , further highlighting the promise of targeting PC pathways therapeutically in AD. 

Our data also suggest that the common missense variant p.Ala1527Gly may produce effects convergent with _ABCA7_ LoF. Genetic interactions between mild ABCA7 dysfunction and other AD risk factors, such as APOE4, could substantially amplify AD risk<sup>51</sup> . Collectively, these findings align with a growing body of literature, including recent work on _APOE4_<sup>16,52,53</sup> , highlighting that lipid metabolic disruptions are central to AD pathogenesis and identifying additional genotypes that may benefit from modifying phospholipid metabolism. 

###### **Online content** 

Any methods, additional references, Nature Portfolio reporting summaries, source data, extended data, supplementary information, acknowledgements, peer review information; details of author contributions and competing interests; and statements of data and code availability are available at https://doi.org/10.1038/s41586-025-09520-y. 

1. Steinberg, S. et al. Loss-of-function variants in ABCA7 confer risk of Alzheimer’s disease. _Nat. Genet._ **47** , 445–447 (2015). 

2. Holstege, H. et al. Exome sequencing identifies rare damaging variants in ATP8B4 and ABCA1 as risk factors for Alzheimer’s disease. _Nat. Genet._ **54** , 1786–1794 (2022). 

3. Kunkle, B. W. et al. Genetic meta-analysis of diagnosed Alzheimer’s disease identifies new risk loci and implicates Aβ, tau, immunity and lipid processing. _Nat. Genet._ **51** , 414–430 (2019). 

4. Abe-Dohmae, S. et al. Human ABCA7 supports apolipoprotein-mediated release of cellular cholesterol and phospholipid to generate high density lipoprotein. _J. Biol. Chem._ **279** , 604–611 (2004). 

5. Wang, N. et al. ATP-binding cassette transporter A7 (ABCA7) binds apolipoprotein A-I and mediates cellular phospholipid but not cholesterol efflux. _J. Biol. Chem._ **278** , 42906–42912 (2003). 

6. Tomioka, M. et al. Lysophosphatidylcholine export by human ABCA7. _Biochim. Biophys. Acta_ **1862** , 658–665 (2017). 

7. Satoh, K., Abe-Dohmae, S., Yokoyama, S., St George-Hyslop, P. & Fraser, P. E. ATP-binding cassette transporter A7 (ABCA7) loss of function alters Alzheimer amyloid processing. _J. Biol. Chem._ **290** , 24152–24165 (2015). 

8. Kim, W. S. et al. Deletion of Abca7 increases cerebral amyloid- _β_ accumulation in the J20 mouse model of Alzheimer’s disease. _J. Neurosci._ **33** , 4387–4394 (2013). 

9. Fu, Y., Hsiao, J.-H. T., Paxinos, G., Halliday, G. M. & Kim, W. S. ABCA7 mediates phagocytic clearance of amyloid-β in the brain. _J. Alzheimers Dis._ **54** , 569–584 (2016). 

10. Aikawa, T. et al. ABCA7 haplodeficiency disturbs microglial immune responses in the mouse brain. _Proc. Natl Acad. Sci. USA_ **116** , 23790–23796 (2019). 

11. Kawatani, K. et al. ABCA7 deficiency causes neuronal dysregulation by altering mitochondrial lipid metabolism. _Mol. Psychiatry_ **29** , 809–819 (2023). 

12. Liu, Y. et al. Plasma lipidome is dysregulated in Alzheimer’s disease and is associated with disease risk genes. _Transl. Psychiatry_ **11** , 344 (2021). 

13. Duchateau, L., Wawrzyniak, N. & Sleegers, K. The ABC’s of Alzheimer risk gene ABCA7. _Alzheimers Dement._ **20** , 3629–3648 (2024). 

14. Tayran, H. et al. ABCA7-dependent induction of neuropeptide Y is required for synaptic resilience in Alzheimer’s disease through BDNF/NGFR signaling. _Cell Genom._ **4** , 100642 (2024). 

15. Brase, L. et al. Single-nucleus RNA-sequencing of autosomal dominant Alzheimer disease and risk variant carriers. _Nat. Commun._ **14** , 2314 (2023). 

16. Blanchard, J. W. et al. APOE4 impairs myelination via cholesterol dysregulation in oligodendrocytes. _Nature_ **611** , 769–779 (2022). 

17. Sayed, F. A. et al. AD-linked R47H-TREM2 mutation induces disease-enhancing microglial states via AKT hyperactivation. _Sci. Transl. Med._ **13** , eabe3947 (2021). 

18. Mathys, H. et al. Single-cell transcriptomic analysis of Alzheimer’s disease. _Nature_ **570** , 332–337 (2019). 

19. Welch, G. M. et al. Neurons burdened by DNA double-strand breaks incite microglia activation through antiviral-like signaling in neurodegeneration. _Sci. Adv._ **8** , eabo4662 (2022). 

20. Naj, A. C. et al. Common variants at MS4A4/MS4A6E, CD2AP, CD33 and EPHA1 are associated with late-onset Alzheimer’s disease. _Nat. Genet._ **43** , 436–441 (2011). 

21. Mathys, H. et al. Single-cell atlas reveals correlates of high cognitive function, dementia, and resilience to Alzheimer’s disease pathology. _Cell_ **186** , 4365–4385 (2023). 

22. Le T. M. L. et al. Cryo‐EM structures of human ABCA7 provide insights into its phospholipid translocation mechanisms. _EMBO J._ **42** , e111065 (2022). 

23. Fang, S.-C. et al. Structural insights into human ABCA7-mediated lipid transport. _Structure_ **33** , 583–593 (2025). 

24. De Roeck, A. et al. Deleterious ABCA7 mutations and transcript rescue mechanisms in early onset Alzheimer’s disease. _Acta Neuropathol._ **134** , 475–487 (2017). 

25. Ho, S.-M. et al. Rapid Ngn2-induction of excitatory neurons from hiPSC-derived neural progenitor cells. _Methods_ **101** , 113–124 (2016). 

26. Divakaruni, A. S. & Jastroch, M. A practical guide for the analysis, standardization and interpretation of oxygen consumption measurements. _Nat. Metab._ **4** , 978–994 (2022). 

27. Divakaruni, A. S. & Brand, M. D. The regulation and physiology of mitochondrial proton leak. _Physiology_ **26** , 192–205 (2011). 

28. Jain, A. et al. Mitochondrial uncoupling proteins protect human airway epithelial ciliated cells from oxidative damage. _Proc. Natl Acad. Sci. USA_ **121** , e2318771121 (2024). 

29. Kumar, R., T, A., Singothu, S., Singh, S. B. & Bhandari, V. Uncoupling proteins as a therapeutic target for the development of new era drugs against neurodegenerative disorder. _Biomed. Pharmacother._ **147** , 112656 (2022). 

30. Zhao, Y. et al. Identification and characterization of a major liver lysophosphatidylcholine acyltransferase. _J. Biol. Chem._ **283** , 8258–8265 (2008). 

31. Boumann, H. A. et al. Depletion of phosphatidylcholine in yeast induces shortening and increased saturation of the lipid acyl chains: evidence for regulation of intrinsic membrane curvature in a eukaryote. _Mol. Biol. Cell_ **17** , 1006–1017 (2006). 

32. Sienski, G. et al. APOE4 disrupts intracellular lipid homeostasis in human iPSC-derived glia. _Sci. Transl. Med._ **13** , eaaz4564 (2021). 

33. Westermann, B. Mitochondrial fusion and fission in cell life and death. _Nat. Rev. Mol. Cell Biol._ **11** , 872–884 (2010). 

34. Giblin, A. et al. Neuronal polyunsaturated fatty acids are protective in ALS/FTD. _Nat. Neurosci._ **28** , 737–747 (2025). 

35. Yaghmour, M. H., Sajeevan, T., Thiele, C. & Kuerschner, L. Phosphatidylcholine synthesis and remodeling in brain endothelial cells. _J. Lipid Res._ **66** , 100773 (2025). 

36. O’Donnell, V. B. New appreciation for an old pathway: the lands cycle moves into new arenas in health and disease. _Biochem. Soc. Trans._ **50** , 1–11 (2022). 

37. Decker, S. T. & Funai, K. Mitochondrial membrane lipids in the regulation of bioenergetic flux. _Cell Metab._ **36** , 1963–1978 (2024). 

38. Crivelli, S. M., Gaifullina, A. & Chatton, J.-Y. Exploring the role of mitochondrial uncoupling protein 4 in brain metabolism: implications for Alzheimer’s disease. _Front. Neurosci._ **18** , 1483708 (2024). 

39. Morant-Ferrando, B. et al. Fatty acid oxidation organizes mitochondrial supercomplexes to sustain astrocytic ROS and cognition. _Nat. Metab._ **5** , 1290–1302 (2023). 

40. Korshunov, S. S., Skulachev, V. P. & Starkov, A. A. High protonic potential actuates a mechanism of production of reactive oxygen species in mitochondria. _FEBS Lett._ **416** , 15–18 (1997). 

41. Andrews, Z. B., Diano, S. & Horvath, T. L. Mitochondrial uncoupling proteins in the CNS: in support of function and survival. _Nat. Rev. Neurosci._ **6** , 829–840 (2005). 

42. Welch, G. & Tsai, L.-H. Mechanisms of DNA damage-mediated neurotoxicity in neurodegenerative disease. _EMBO Rep._ **23** , e54217 (2022). 

43. Cornell, R. B. Membrane lipid compositional sensing by the inducible amphipathic helix of CCT. _Biochim. Biophys. Acta_ **1861** , 847–861 (2016). 

44. Takada, N. et al. Phospholipid-flipping activity of P4-ATPase drives membrane curvature. _EMBO J._ **37** , e97705 (2018). 

45. Ballweg, S. et al. Regulation of lipid saturation without sensing membrane fluidity. _Nat. Commun._ **11** , 756 (2020). 

46. Ariyama, H., Kono, N., Matsuda, S., Inoue, T. & Arai, H. Decrease in membrane phospholipid unsaturation induces unfolded protein response. _J. Biol. Chem._ **285** , 22027–22035 (2010). 

47. Gavrilova, S. I., Kolykhalov, I. V., Ponomareva, E. V., Fedorova, Y. B. & Selezneva, N. D. Clinical efficacy and safety of choline alfoscerate in the treatment of late-onset cognitive impairment. _Zh. Nevrol. Psikhiatr. Im. S S Korsakova_ **118** , 45–53 (2018). 

48. Mathys, H. et al. Single-cell multiregion dissection of Alzheimer’s disease. _Nature_ **632** , 858–868 (2024). 

**470** | Nature | Vol 647 | 13 November 2025 

49. Velazquez, R. et al. Lifelong choline supplementation ameliorates Alzheimer’s disease pathology and associated cognitive deficits by attenuating microglia activation. _Aging Cell_ **18** , e13037 (2019). 

50. Karosas, T. et al. Dietary choline intake and risk of Alzheimer’s dementia in older adults. _J. Nutr._ **155** , 2322–2332 (2025). 

51. Wang, H., Bennett, D. A., De Jager, P. L., Zhang, Q.-Y. & Zhang, H.-Y. Genome-wide epistasis analysis for Alzheimer’s disease and implications for genetic risk prediction. _Alzheimers Res. Ther._ **13** , 55 (2021). 

52. Haney, M. S. et al. APOE4/4 is linked to damaging lipid droplets in Alzheimer’s disease microglia. _Nature_ **628** , 154–161 (2024). 

53. Victor, M. B. et al. Lipid accumulation induced by APOE4 impairs microglial surveillance of neuronal-network activity. _Cell Stem Cell_ **29** , 1197–1212 (2022). 

**Publisher’s note** Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations. 

**Open Access** This article is licensed under a Creative Commons AttributionNonCommercial-NoDerivatives 4.0 International License, which permits any non-commercial use, sharing, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons licence, and indicate if you modified the licensed material. You do not have permission under this licence to share adapted material derived from this article or parts of it. The images or other third party material in this article are included in the article’s Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included in the article’s Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a copy of this licence, visit http:// creativecommons.org/licenses/by-nc-nd/4.0/. 

© The Author(s) 2025 

Nature | Vol 647 | 13 November 2025 | **471** 

Article 

##### **Methods** 

###### **Isolation of nuclei from post-mortem brain tissue** 

Batch 1 nuclei (BA10 region, frozen tissue) were isolated according to a protocol adapted from a previous study<sup>18</sup> , performed entirely at 4 °C or on ice. In brief, tissue was homogenized (700 μl homogenization buffer: 320 mM sucrose, 5 mM CaCl2, 3 mM Mg(CH3COO)2, 10 mM Tris-HCl pH 7.8, 0.1 mM EDTA pH 8.0, 0.1% IGEPAL CA-630, 1 mM β-mercaptoethanol, 0.4 U μl<sup>−1</sup> recombinant RNase inhibitor (Clontech)) using a Wheaton Dounce tissue grinder (15 strokes, loose pestle), filtered (40 μm cell strainer), then mixed 1:1 with working solution (diluent (30 mM CaCl2, 18 mM Mg(CH3COO)2, 60 mM Tris pH 7.8, 0.6 mM EDTA, 6 mM β-mercaptoethanol) and OptiPrep density-gradient solution (Sigma-Aldrich, D1556-250ML), 1:5). The sample was layered onto an OptiPrep density gradient consisting of 750 μl of 30% OptiPrep (1.5:1 ratio of working solution:homogenization buffer) above 300 μl of 40% OptiPrep (4:1 ratio of working solution:homogenization buffer), centrifuged (10,000 _g_ , 5 min, 4 °C) and nuclei were collected from the 30/40% interface (100 μl). Nuclei were washed twice (1 ml PBS, 0.04% BSA, 300 g, 3 min), resuspended (100 μl PBS, 0.04% BSA), counted (C-Chip hemocytometer) and diluted to 1,000 nuclei per μl (PBS 0.04% BSA). Batch 2 nuclei (fresh post-mortem PFC BA10 tissue) were prepared as part of a previous study<sup>18</sup> . 

Informed consent and Anatomical Gift Act consent were obtained, including repository consent to allow sharing of data and biospecimens. Rush University Medical Center IRB approved protocols (Religious Orders Study, Rush Memory and Aging Project). 

###### **Droplet-based snRNA-seq** 

Batch 1 libraries were prepared using Chromium Single Cell 3′ Reagent Kits v3 (10x Genomics) and sequenced on the NovaSeq 6000 S2 (paired-end, 28 + 91 bp, 8-nt index) system. Each sample was sequenced twice across two lanes to increase the depth. Batch 2 libraries were prepared using the Chromium Single Cell 3′ Reagent Kits v2 and sequenced using the NextSeq 500/550 High Output v2 kits (150 cycles), as previously described<sup>18</sup> . All raw reads were processed together for alignment and gene counting. 

###### **Variant calling and ROSMAP participant selection** 

We selected 36 individuals from the ROSMAP cohort, a longitudinal study of ageing and dementia<sup>54</sup> . Whole-genome sequencing (WGS) variant calls ( _n_ = 1,249 available ROSMAP samples) were downloaded from Synapse (syn11724057) for genes with rare damaging variants linked to AD: _SORL1_ , _TREM2_ , _ABCA7_ , _ATP8B4_ , _ABCA1_ and _ADAM10_<sup>2</sup> . For participants with multiple WGS samples, the highest-quality sample was chosen (Genomic Quality Score). Samples with sex mismatches or genotype inconsistencies were excluded (see Synapse accession syn12178037). Only variants passing quality control (FILTER_PASS) were used. 

PTC variants flagged as splice, frameshift, nonsense, missense or premature stop variants annotated as loss-of-function (LOF) were identified. For _ABCA7_ , known LoF variants from the literature were captured, except for c.5570+5G>C, which was manually added. Additional WGS details (library preparation, quality control, annotations, impact predictions) can be viewed at Synapse (syn10901595). 

We selected 12 individuals (LoF samples) who carried _ABCA7_ PTC variants, had no PTC variants in the other candidate genes listed above and had fresh-frozen tissue available from Rush University. Moreover, we chose 24 matched controls without any PTC variants in _ABCA7_ or the other listed genes. Controls were matched by age, sex and pathology. 

###### **Read counting and alignment** 

Libraries were demultiplexed using the MIT BioMicroCenter BMC/BCC 1.8 pipeline (updated 9 December 2020; https://openwetware.org/ wiki/BioMicroCenter:Software#BMC-BCC_Pipeline). Fastq reads were 

aligned to the human reference genome (GRCh38) and counted using Cell Ranger (v.6.1.2; 10x Genomics) with intron counting enabled and an expected cell count of 5,000 per sample. The default parameters were otherwise used. Counts from all samples were aggregated using a custom script, yielding a total of 150,456 cells. 

###### **Sample-swap analysis** 

Sample-swap analysis was performed using an established pipeline (MBV; QTLtools v1.1)<sup>55</sup> , comparing allelic concordance between genomic (VCF) and transcriptomic (BAM, generated by Cell Ranger) data. We specifically analysed chromosome 19 variants (location of _ABCA7_ ). Each single-cell sample matched the expected WGS sample clearly, showing higher concordance (fewer mismatches) compared with all other ROSMAP WGS samples (examples are shown in Extended Data Fig. 1e). 

###### **Cell filtering metrics** 

Aggregated counts underwent quality control before cell annotation. Cells with fewer than 500 or more than 10,000 detected genes (count > 0) were removed. Next, we filtered cells by mitochondrial fraction (total mitochondrial counts divided by total gene counts), a measure of nuclear integrity. We log-transformed mitochondrial fractions and fitted a Gaussian mixture model (GMM, sklearn Gaussian Mixture) to identify and remove cells assigned to the GMM component with the highest mean mitochondrial fraction. This step removed approximately 20,000 low-quality cells. 

We next considered cells in marker-gene expression space defined by known major cell-type markers for human PFC: astrocytes (159 markers), excitatory neurons (113), inhibitory neurons (83), microglia (97), oligodendrocytes (179), OPCs (143) and vascular cells (124)<sup>1</sup> (Supplementary Table 3). Marker counts were normalized to total library size, mean-centred and scaled to unit variance. Incremental principal component analysis (sklearn IncrementalPCA) reduced dimensionality (top 50 principal components). Visually, cells projected onto the first two principal components formed distinct Gaussian-like clusters. Assuming each Gaussian cluster corresponded to a distinct brain cell type, we fitted another GMM to the projected data. The resulting ten clusters aligned clearly with known brain cell types. 

Cells poorly modelled by this GMM (log-probability < −100) and two clearly outlying clusters were removed. These excluded cells had lower total counts and higher mitochondrial fractions, suggesting low quality. This step removed approximately 12,000 cells, leaving a final dataset of 118,668 cells. 

###### **Gene filtering metrics** 

Downstream analyses included only nuclear-encoded, protein-coding genes (total 19,384) based on Ensembl GRCh38p12 annotations. 

###### **Cell type annotations** 

We first corrected variance due to sequencing batch and individualof-origin by applying Harmony<sup>56</sup> to the top 50 principal components from the quality-controlled data. Using Harmony-corrected principal components, we computed a neighbourhood graph (default Scanpy parameters)<sup>57</sup> and clustered cells with the Leiden algorithm (Scanpy implementation)<sup>58</sup> . 

Major cell types (excitatory neurons, inhibitory neurons, astrocytes, microglia, oligodendrocytes, OPCs, vascular cells) were assigned to Leiden clusters by computing cell-type-specific marker gene enrichment. Specifically, we calculated enrichment scores as the average log-ratio of expression for marker genes inside versus outside each cluster and assigned labels based on the highest enrichment. 

We then subclustered each major cell type using the Leiden algorithm and removed subclusters with excessively high mitochondrial fraction or extreme total counts. Thresholds were set at two s.d. above the mean for these metrics within each major cell type. Removed clusters were 

small, poorly represented across individuals and weakly connected on manual inspection. 

###### **Individual-level filtering** 

After all of the previous quality-control steps, six individuals with fewer than 500 cells were excluded from further analyses, leaving 24 control individuals and 12 individuals with _ABCA7_ LoF. None of these excluded individuals carried _ABCA7_ PTC variants, and their removal did not substantially affect clinical variable distributions across genotypes. 

###### **Differential gene expression** 

Pseudo-bulk gene expression values were generated by summing cell-level counts per gene per individual (matrix multiplication). For each major cell type, we considered genes detected in >10% of cells. Counts were normalized by TMM (edgeR), and residual mean-variance trends were removed using Limma-Voom. Unknown variance was modelled through surrogate variable analysis (SVA). Differential expression analysis (Limma: lmFit, eBayes, topTable) was performed separately for each major cell type using the following linear model for each gene ( _Gi_ ): 



<!-- Start of picture text -->
Gi = β 0 + β 1 × ABCA7 LoF + β 2 × msex + β 3 × nft<br>+ β 4 × amyloid + β 5 × age_death + β 6 × PMI<br>n<br>+ β 7 × batch + β 8 × APOE4 + ∑ j =1 β SV j × SV j<br><!-- End of picture text -->

where _n_ is the number of surrogate variables determined by num.sv() per cell type and _ABCA7_ LoF indicates individuals carrying _ABCA7_ LoF variants. Additional covariates (defined in Supplementary Note 1) included sex, NFT, amyloid burden, age at death, PMI, sequencing batch and _APOE4_ status. 

###### **Gene perturbation projections across cell types** 

We computed cell-type-specific gene perturbation scores summarizing differential expression significance and direction associated with _ABCA7_ LoF as _S_ = sign(log2[FC]) × −log10( _P_ ), where positive log2[FC] indicates upregulation in _ABCA7_ LoF. Scores for genes not detected in >10% of cells per cell type were set to zero. Genes with _S_ > 1.3 in at least one of six major cell types (excitatory neurons, inhibitory neurons, astrocytes, microglia, oligodendrocytes and OPCs) were projected from 6D perturbation-score space into 2D using UMAP (Python umap). 

Genes were clustered in the resulting 2D embedding using Gaussian mixture modelling (Python sklearn). Clusters were annotated by hypergeometric enrichment (Python gseapy) for Gene Ontology Biological Process pathways (Supplementary Table 3), using all genes in the embedding as background. Pathways with enrichment _P_ < 0.01 were selected for naming each cluster. Per-cell-type perturbation scores for each cluster were calculated as the mean gene score within clusters. Statistical significance was assessed by permuting cluster assignments (100,000 permutations). 

###### **Gene-set enrichment and Kernighan–Lin pathway clustering** 

Genes were ranked by perturbation scores _S_ (see the ‘Gene perturbation projections across cell types’ section). Fast GSEA (fGSEA; R implementation<sup>59</sup> ) with 10,000 permutations tested enrichment of WikiPathways gene sets (Supplementary Table 3) among differentially expressed genes. Only gene sets with 5–1,000 genes were considered. 

To simplify gene–pathway associations, we constructed a bipartite graph using genes from the fGSEA leading-edge (LE) subset (268 genes, enriched at _P_ < 0.05 in _ABCA7_ LoF excitatory neurons) and WikiPathways associated with ≥4 LE genes. We treated gene–pathway grouping as a graph partitioning problem (Supplementary Note 2). Among three graph-partitioning algorithms tested (Supplementary Note 2), the METIS and the Kernighan–Lin algorithms showed the lowest loss and highly comparable performance (within 1.8% loss; Rand index = 0.98 

after 5.0 × 10<sup>4</sup> ). We selected the Kernighan–Lin algorithm because it consistently outperformed the METIS algorithm across a wider range of graph sizes. The Kernighan–Lin algorithm was implemented in Python as described previously<sup>60</sup> with the parameters C=0, KL_modified=True, random_labels=True, unweighted=True, and K=50 to partition the graph into eight groups. We performed 5.0 × 10<sup>4</sup> random initiations and selected the lowest-loss solution. 

Graph layouts were computed using the spring layout algorithm (networkx, 10,000 iterations) and visualized using matplotlib. Representative pathways for each cluster were identified by averaging _ABCA7_ LoF perturbation scores ( _S_ ) of genes in the cluster connected directly to each pathway. Pathways with ≥5 intracluster gene connections are highlighted in the figures. 

###### **Excitatory neuronal layer annotation** 

Excitatory neurons were annotated by cortical layer using published marker gene sets<sup>61</sup> (Supplementary Table 3) according to the procedures described in the ‘Cell type annotations’ section. In brief, the normalized expression matrix was filtered to include only layer-specific marker genes and cells expressing ≥15% of these genes. Dimensionality was reduced using iterative principal component analysis, followed by batch-effect correction using Harmony. A neighbourhood graph was constructed, and cells were clustered using the Leiden algorithm. Clusters enriched for layer-specific markers (average log-transformed FC > 0.1) were labelled accordingly, while ambiguous clusters were excluded. Layers 5 and 6 were combined into a single ‘L5/6’ category. Annotations were validated using independent marker genes<sup>62</sup> (Supplementary Table 3). Layer-specific differential expression analysis was performed as described in the ‘Differential gene expression’ section, followed by gene-set enrichment analysis (fGSEA, as described in the ‘Gene-set enrichment and Kernighan–Lin pathway clustering’ section) testing enrichment of _ABCA7_ LoF-associated gene clusters identified by Kernighan–Lin clustering (as described in the ‘Gene-set enrichment and Kernighan–Lin pathway clustering’ section). 

###### **_ABCA7_ p.Ala1527Gly variant calling and gene–pathway clustering comparisons** 

Participants carrying the _ABCA7_ p.Ala1527Gly variant with available PFC snRNA-seq data from a previous study (Supplementary Table 3) were identified using methods described in the ‘Variant calling and ROSMAP participant selection’ section. Differential expression was computed as described in the ‘Differential gene expression’ section, followed by fGSEA to test enrichment of _ABCA7_ LoF-associated gene clusters identified by Kernighan–Lin clustering (see the ‘Gene-set enrichment and Kernighan–Lin pathway clustering’ section). 

###### **Culture and generation of human isogenic iPS cells** 

A control parental iPS cell line (AG09173; 75-year-old female individual, _APOE3/3_ genotype) was generated previously by the Picower Institute iPSC Facility<sup>63</sup> . Two _ABCA7_ LoF isogenic lines were derived from AG09173: _ABCA7_ p.Glu50fs*3, containing a novel premature stop codon in exon 3 (generated by Synthego), and _ABCA7_ p.Tyr622*, containing a patient-derived mutation (Y622*)<sup>64</sup> generated in-house by CRISPR– Cas9 editing. 

For the _ABCA7_ p.Tyr622* line, an sgRNA targeting _ABCA7_ (oligos: forward, 5′-CACCGCCCCTACAGCCACCCGGGCG-3′; reverse, 5′-AAACC GCCCGGGTGGCTGTAGGGGC-3′; designed at http://crispr.mit.edu) was cloned into pSpCas9-2A-GFP (PX458, Addgene, 48138) as previously described<sup>65</sup> . The plasmid was confirmed by Sanger sequencing, then nucleofected (Amaxa, Lonza Human Stem Cell Nucleofector Kit I, program A-23) along with 15 μg of a single-stranded oligodeoxynucleotide template into dissociated AG09173 iPS cells (Accutase, Thermo Fisher Scientific; 10 μM ROCK inhibitor, Tocris). Cells (around 5 × 10<sup>6</sup> ) were sorted (BD FACS Aria IIU, Whitehead Institute), plated at single-cell density in medium supplemented with penicillin–streptomycin 

#### Article 

(Gemini Bio-products) and ROCK inhibitor. Colonies were expanded, screened by genomic DNA extraction (DNeasy Blood & Tissue Kit, Qiagen, 69504) and Sanger sequencing to confirm the Y622* mutation (Supplementary Table 16). 

All iPS cell lines were regularly tested for karyotypic normality (Cell Line Genetics) and cultured at 37 °C, 5% CO2, in feeder-free conditions using mTeSR-1 medium (StemCell Technologies, 85850) on Matrigel-coated plates (Corning; hES-cell-qualified, 354277). Cells were passaged at 60–80% confluence using ReLeSR (StemCell Technologies, 05872) onto Matrigel-coated plates at a 1:6 to 1:24 split ratio. 

###### **rTTA and NGN2 virus production** 

HEK293T cells were seeded at 5 × 10<sup>6</sup> cells per 10 cm plate and transfected using a third-generation lentiviral system. Per plate, transfection mixtures contained 10 μg plasmid DNA (EF1a-rtTA-Hygro, Addgene 66810, or pLV-TetO-hNGN2-eGFP-Puro, Addgene, 79823), 5 μg pMDLg/ pRRE, 2.5 μg pRSV-Rev, 2.5 μg MD2.G and 48 μl polyethyleneimine (1 mg ml<sup>−1</sup> ) diluted in 600 μl OptiMEM (Thermo Fisher Scientific, 51-985-034). Mixtures were incubated 20 min at room temperature, added dropwise to cells and replaced with fresh medium after 16 h. Virus-containing supernatant collected 72 h after transfection was clarified (3,000 _g_ , 5 min, 4 °C) and the supernatant was ultracentrifuged (Beckman Optima L-90K Ultracentrifuge, SW32Ti rotor, 25,000 rpm, 2 h), resuspended in 1 ml PBS per 10 cm plate and stored at −80 °C. 

###### **Lentivirus-mediated NGN2 induction in iPS cells and drug treatments** 

iPS cells were dissociated into single-cell suspensions (Cell Dissociation Buffer, Life Technologies, 13151-014), resuspended in mTeSR1 medium with ROCK inhibitor (Rockout; Abcam, ab285418), and plated onto Matrigel-coated six-well plates at 50–60% confluence after 24 h. After 1 day, cells were co-transduced overnight with 80 μl each of pLV-TetO-hNGN2-eGFP-Puro and EF1a-rtTA-Hygro lentivirus per well. NGN2 expression was induced 24 h later with doxycycline (1 μg ml<sup>−1</sup> ) and ROCK inhibitor. Puromycin selection was performed 24 h after viral transduction. Immature neurons were replated on PDL/laminin-coated plates (1 × 10<sup>6</sup> cells per well in six-well plates, or 5 × 10<sup>4</sup> cells per well in 96-well plates), and maintained in BrainPhys neuronal medium (StemCell Technologies, 05793) with Neurocult SM1 neuronal supplement (StemCell Technologies, 05711), (N2-supplement-A StemCell Technologies, 07152), laminin (1 μg ml<sup>−1</sup> ) and doxycycline (1 μg ml<sup>−1</sup> ). Half-medium changes were performed every 3–4 days, and cultures were matured for 28 days before experiments. 

Neurons were treated with cytidine 5′-diphosphocholine (CDPcholine, Millipore Sigma-Aldrich, 30290) at a final concentration of 100 μM starting at day 14, continuing with each medium change until day 28. Choice of treatment concentration and duration was based on a previous study by our laboratory<sup>32</sup> . 

###### **Cortical organoid generation** 

Dorsal cortical organoids were generated as previously described<sup>66</sup> . In brief, iPS cells at 80–90% confluence were dissociated into singlecell suspensions (1 × 10<sup>5</sup> cells per ml) in mTeSR with 10 μM ROCK inhibitor, seeded at 100 μl per well in PrimeSurface 96 Slit-well plates (S-Bio, MS9096SZ) and induced to differentiate using neural induction medium consisting of DMEM/F12 (Life Technologies, 11330032), 100 mM GlutaMAX (Life Technologies, 35050-061), 0.1 mM 2-mercaptoethanol (Sigma-Aldrich, M3148), 1% penicillin–streptomycin (Life Technologies, 15070-063) and 10 μM SB-431542 (R&D Systems, 1614), and 2.5 μM dorsomorphin (Sigma-Aldrich, P5499-CONF) with daily medium changes (days 0–5). The medium was then switched (days 6–16) to neural differentiation medium (Neurobasal A, B27 supplement, GlutaMAX, penicillin–streptomycin, human recombinant EGF and FGF2, 20 ng ml<sup>−1</sup> each), with daily changes until day 16, then every other day until day 25. From day 25 onwards, EGF and FGF2 were 

replaced with 20 ng ml<sup>−1</sup> each of BDNF and NT3, with medium changes twice weekly after day 45. 

###### **Confocal imaging experiments** 

All confocal images were acquired on a Zeiss LSM900 microscope using ZEN software. 

For mitochondrial health staining, live cells were incubated with MitoHealth dye (Thermo Fisher Scientific, H10295) according to the manufacturer’s protocols for 30 min at 37 °C, fixed (4% paraformaldehyde/4% sucrose, 15 min, room temperature), permeabilized (0.1% Triton-X, 5 min), blocked (2% BSA, Fisher Bioreagents, BP9703) and incubated overnight at 4 °C with NeuN antibody (1:500), followed by incubation with secondary antibodies (1:1,000) for 2 h and Hoechst (1:2,000, Invitrogen, H3570) for 10 min (Supplementary Table 17). Images were captured as _z_ stacks (1 μm intervals). 

Live imaging of mitochondrial membrane potential used TMRM (0.1 μM, 30 min at 37 °C; Thermo Fisher Scientific, I34361), followed by imaging before and immediately after adding the mitochondrial uncoupler FCCP (1 μM; Cayman Chemical, 15218). ROS were assessed by live staining with CellROX Orange (5 μM, 30 min at 37 °C; Thermo Fisher Scientific, C10443). TMRM and CellROX images were acquired as single optical sections. 

For immunostaining, iNs cultured on coverslips and cortical organoid cryosections (20 μm) were fixed (4% formaldehyde, 10 min), permeabilized (0.2% Triton X-100) and blocked (10% BSA, 1 h), and incubated overnight at 4 °C with primary antibodies (MAP2 and NeuN, both 1:1,000). Alexa-Fluor-conjugated secondary antibodies (1:500) and Hoechst (1:1,000) were used for visualization. Coverslips were mounted with Fluoromount-G, and images were captured as single optical sections. 

For visualization, confocal images were pseudocoloured to enhance the signal contrast; representative unprocessed images are provided in Supplementary Fig. 6. 

###### **Confocal image quantification** 

Confocal images (.czi format; 8 or 16 bits; voxel size: 1 × 0.62 × 0.62 μm) were loaded into Python (aicsimageio) and normalized to floating-point format [0,1]. Acquisition settings were consistent within each imaging batch. 

For fixed _z_ -stack images, NeuN-positive cell bodies were segmented in 3D using the pre-trained cyto2 model (Cellpose<sup>67</sup> ). The segmentation quality was manually verified (blinded), and low-quality images were excluded. Cell-level fluorescence intensities were computed as probability-weighted sums of voxel intensities, using segmentationderived voxel probabilities. Measurements from multiple differentiation batches (independent staining and imaging experiments) were combined by uniformly sampling cells per condition per batch, batch-wise _z_ -scaling fluorescence values, and including batch and well-of-origin indicator variables in downstream analyses. Clipping was minimal (<0.1%), and the confocal microscope response was assumed linear. A linear mixed-effects model (mixedlm() from statsmodels) tested cell-level fluorescence intensities, modelling genotype or treatment as a fixed effect and well of origin as a random effect. 

For single-plane live imaging (TMRM, CellROX), images were binarized at the 75th percentile intensity threshold per channel to identify regions occupied by neuronal soma or processes, according to established methodology<sup>68</sup> . Mean fluorescence intensities were quantified within these masked areas. For time-course imaging, images were spatially aligned by Fourier-based registration (phase cross-correlation), with alignment accuracy confirmed manually. A mask from the baseline (pre-FCCP) TMRM image (75th percentile threshold) was consistently applied across timepoints. For all live-imaging experiments, masked regions (wells) were treated as individual observations in statistical tests. Batch-wise _z_ -scaling was not required here, as data were not combined across batches for these experiments. 

One outlier (p.Tyr622*+H20; value 0.34) was identified and removed in the TMRM p.Tyr622* (with or without CDP-choline) experiment using the interquartile range (IQR) method (values outside Q1−2 × IQR or Q3 + 2 × IQR) and removed for plotting convenience. This did not affect the statistical significance of the results. 

###### **Aβ ELISA assays** 

Culture media were collected and analysed for Aβ40 and Aβ42 levels using enzyme-linked immunosorbent assay (ELISA) kits (Thermo Fisher Scientific, KHB3481 and KHB3441, respectively) according to the manufacturer’s protocols. For 4-week-old iNs, media were flash-frozen before analysis. For cortical organoids (aged 5–6 months; days 176–182), media were analysed immediately after collection following 3–4 weeks of treatment with 500 μM or 1 mM CDP-choline. 

###### **Electrophysiology recordings** 

Electrophysiology recordings were performed using the Axon Multiclamp 700B amplifier and Clampex 11.2 software (Molecular Devices). Cells were visualized using infrared differential interference contrast imaging (Olympus BX-50WI microscope), placed in a recording chamber and perfused continuously at 2 ml min<sup>−1</sup> (32 °C) with oxygenated artificial cerebrospinal fluid (containing 125 mM NaCl, 2.5 mM KCl, 1.2 mM NaH2PO4·H2O, 2.4 mM CaCl2·2H2O, 1.2 mM MgCl2·6H2O, 26 mM NaHCO3, and 11 mM d-glucose). 

Action potentials were elicited by injecting current steps in current-clamp mode. Whole-cell currents were recorded from a holding potential of −80 mV by stepping to various voltages in voltage-clamp mode. Spontaneous firing was recorded in cell-attached configuration. Recordings were filtered at 1 kHz (four-pole Bessel filter), digitized at 10 kHz with a Digidata 1550B interface (Molecular Devices). Pipette solution contained 120 mM K-gluconate, 5 mM KCl, 2 mM MgCl2·6H2O, 10 mM HEPES, 4 mM ATP and 0.2 mM GTP. Data were analysed using pClamp 11.2 and GraphPad Prism 10. 

For electrophysiology recordings from cortical organoids, day 150 organoids were dissociated using Accutase (StemCell Technologies, 07920, 40 min, 37 °C), plated onto #1 glass coverslips (Thermo Fisher Scientific, 50-194-4702) coated with PDL, laminin and Matrigel, and maintained in 2D culture with or without 100 μM CDP-choline for 2 weeks before recordings. 

Spontaneous action potential outliers were identified using the IQR method (values outside Q1–Q2 × IQR or Q3 +Q2 × IQR) and removed, resulting in the exclusion of two datapoints (9.38 in p.Tyr622*; 6.15 in p.Tyr622* + CDP-choline). Cells recording zero spontaneous potentials (likely glial) were also excluded. 

###### **Seahorse metabolic assays and OCR analysis** 

iPS-cell-derived neurons were differentiated directly in Seahorse XFe96/XF Pro microplates for 28 days before metabolic assays on a Seahorse XFe96 Analyzer. Seahorse XF cell mito stress and oxidation stress tests were conducted according to manufacturer’s protocols using final drug concentrations of 2.5 μM oligomycin, 1 μM FCCP and 0.5 μM rotenone/antimycin. Data were analysed using XFe Assay v.2.6.3.5 software. 

OCRs were monitored over time, with curves visually inspected (blinded) to exclude wells not responsive to drug injections. The following OCR metrics were computed from integrals of OCR curves between specific experimental intervals: (1) basal respiration (before oligomycin injection); (2) proton leak (after oligomycin, before FCCP); (3) maximal respiration (after FCCP, before rotenone/antimycin); (4) relative uncoupling (proton leak divided by basal respiration); and (5) spare respiratory capacity (maximal respiration divided by basal respiration). 

###### **mRNA-seq and analysis of iNs** 

Total RNA was extracted from iNs using the RNeasy Mini Kit (Qiagen). RNA quality was assessed (Fragment Analyzer, Agilent), and only 

samples with RNA quality number > 9.5 were selected. Full-length cDNA libraries were generated (SMART-seq v4 kit, Takara Bio), and sequencing libraries prepared (Nextera XT DNA Library Preparation Kit, Illumina) for sequencing on the Element AVITI platform (Element Biosciences; 75 bp paired-end reads with dual 8-nucleotide indexes) at the MIT BioMicro Center. 

Sequencing data were processed through the MIT BioMicro Center BMC/BCC pipeline v1.8 (updated 6 June 2023; https://openwetware. org/wiki/BioMicroCenter:Software#BMC-BCC_Pipeline). Reads were adapter-trimmed (Trim Galore, Nextera-specific settings, minimum overlap 3 bases), aligned to the human reference genome (GRCh38. p14, GENCODE release 47; STAR aligner), and counted (featureCounts, paired-end settings). Read counts were summarized at the exon level and aggregated by gene identifier. 

Differential expression analysis (edgeR, limma-voom) retained protein-coding genes expressed at ≥1 CPM in ≥1 sample, normalized counts and used linear modelling with empirical Bayes moderation with contrasts based on experimental conditions (treatment/genotype). fGSEA (10,000 permutations) of WikiPathways gene sets (Supplementary Table 3) was performed using ranked differentially expressed genes (score: sign(log[FC]) × −log10[ _P_ ]), as described above (see the ‘Gene-set enrichment and Kernighan–Lin pathway clustering’ section). Significant pathways (adjusted _P_ < 0.05) were identified, and leading-edge genes underwent gene–pathway clustering (Kernighan–Lin heuristic, described above). Gene–pathway cluster similarity was assessed by computing Jaccard indices based on pathways and genes assigned to each Kernighan–Lin cluster. The significance of observed overlaps was determined empirically through comparison to 1,000 random permutations, with _P_ values adjusted using the Benjamini–Hochberg method to control the FDR. 

###### **LC–MS lipidomics on iNs** 

iPS-cell-derived neurons were washed in cold PBS, scraped, centrifuged (2,000 _g_ , 5 min), counted, pelleted to equal number and resuspended in cold methanol (2 ml). Biphasic extraction was performed by sequentially adding cold chloroform (4 ml) and cold water (2 ml), vortexing after each addition, then centrifuging (3,000 rcf, 10 min) for phase separation. Samples prepared at the Harvard Center for Mass Spectrometry were similarly processed from provided pellets (in 500 μl methanol), supplemented with additional methanol (1.5 ml) and chloroform (4 ml), sonicated (10 min), mixed with water (2 ml) and centrifuged (800 rcf, 10 min, 4 °C). Upper aqueous phases were collected for metabolomics, while chloroform phases were reserved for lipidomics. At least one blank control (no cells) was included in each extraction run. All LC–MS analyses were performed by the Harvard Center for Mass Spectrometry. 

Extracted samples were dried under nitrogen, fully evaporated, resuspended in chloroform (scaled by biomass (cell count); ≥60 μl), and split equally for positive and negative ionization analyses (or unsplit if only positive mode). After centrifugation (18,000 rcf, 20 min, 4 °C), the supernatants were transferred into microinserts for LC–MS. 

LC–MS analyses were performed on an Orbitrap Exactive plus MS (Thermo Fisher Scientific) consistent with an Ultimate 3000 LC (Thermo Fisher Scientific) in positive- and negative-ionization modes (in WT versus p.Tyr622* only in positive mode), in top five automatic data-dependent MS/MS mode. Chromatography separation was performed on the Biobond C4 column (4.6 × 50 mm, 5 μm particle size; Dikma Technologies). The flow rate began at 100 μl min<sup>−1</sup> with 0% mobile phase B (MB) for the initial 5 min, followed by an increase to 400 μl min<sup>−1</sup> over the next 50 min with a linear gradient of MB from 20% to 100%. The column was subsequently washed at 500 μl min<sup>−1</sup> for 8 min with 100% MB, then re-equilibrated for 7 min at 500 μl min<sup>−1</sup> using 0% MB. For positive-ion mode, mobile phases consisted of buffer A (MA: 5 mM ammonium formate, 0.1% formic acid and 5% methanol in water) and buffer B (MB: 5 mM ammonium formate, 0.1% formic acid, 

#### Article 

5% water and 35% methanol in isopropanol). For negative-ion mode, buffer A (MA) contained 0.03% ammonium hydroxide and 5% methanol in water, and buffer B (MB) contained 0.03% ammonium hydroxide, 5% water and 35% methanol in isopropanol. 

Lipids were identified, and their signals integrated using the Lipidsearch software (v.4.2.27, Mitsui Knowledge Industry, University of Tokyo). Integrations and peak quality were curated manually. Peak areas were background-corrected (subtracting 3× median blank peak areas; negative values set to zero). Statistical analyses were performed using Welch’s _t_ -tests (unequal variance) to compare different cell lines, and Student’s _t_ -tests (equal variance) for treatment comparisons within identical genetic backgrounds. 

###### **LC–MS metabolomics on iNs** 

Samples were dried under nitrogen, evaporated completely and resuspended in biomass-scaled volumes (≥20 μl) of 50% acetonitrile in water. After centrifugation (maximum speed, 10 min), consistent volumes (12 or 15 μl, depending on batch) of supernatants were transferred to microinserts. The remainder of the sample volumes was combined to create a pool sample used for MS2/MS3 data acquisition. 

LC–MS metabolomics analyses were performed at the Harvard Center for Mass Spectrometry using a Vanquish LC system coupled with an ID-X mass spectrometer (Thermo Fisher Scientific). Samples (5 μl injection) were analysed on a ZIC-pHILIC peek-coated column (150 mm × 2.1 mm, 5 μm particle size; Sigma-Aldrich) held at 40 °C. Mobile phases comprised buffer A (20 mM ammonium carbonate and 0.1% ammonium hydroxide in water) and buffer B (97% acetonitrile in water). The gradient initiated at 93% B, decreasing linearly to 40% B over 19 min, further decreasing to 0% B over the subsequent 9 min, held at 0% B for 5 min, returned to 93% B within 3 min and finally was re-equilibrated at 93% B for 9 min. The flow rate was held constant at 0.15 ml min<sup>−1</sup> , except for an initial 30 s ramp from 0.05 to 0.15 ml min<sup>−1</sup> . MS data were acquired in polarity-switching mode at 120,000 resolution, with an AGC target of 1 × 10<sup>5</sup> , covering an _m_ / _z_ range from 65 to 1,000. MS1 acquisition used polarity switching for all samples. MS2 and MS3 analyses were performed on pooled samples using the AcquireX DeepScan method, with five reinjections each in positiveand negative-ion modes separately. A mixture containing standards of targeted metabolites was prepared and analysed immediately after the sample runs for targeted metabolite analysis. 

Data were analysed using Compound Discoverer 3.2 (Thermo Fisher Scientific). Metabolite identification was based either on MS2/MS3 spectral matching against a local mzVault library and corresponding retention times from pure standards (level 1), or spectral matching using mzCloud (level 2). Each metabolite identification was manually inspected. Blank samples were used to exclude background compounds (compounds for which the area in at least one sample was not higher than three times the area in the blanks). Median-centred peak areas were scaled to zero-mean and unit variance before principal component analysis. The Harvard Center for Mass Spectrometry identified three samples with notably low overall metabolite intensities, which were subsequently excluded from downstream analyses. 

###### **LC–MS metabolomics on medium** 

Medium samples (100 μl each) were transferred into microcentrifuge tubes containing 1 ml of methanol and incubated at −20 °C for 2 h. After incubation, the samples were centrifuged at 18,000 rcf for 20 min at −9 °C, and the supernatants were transferred into new tubes and evaporated to dryness under nitrogen flow. The dried samples were resuspended in 50 μl of 30% acetonitrile in water containing 2 mM medronic acid, centrifuged again at 18,000 rcf for 20 min at 4 °C and the resulting supernatants were transferred into glass microinserts for LC–MS analysis. 

Peak areas from targeted metabolite analysis of media samples were compared for CDP, CDP-choline and choline. To ensure accurate 

detection, solvent blanks were analysed: CDP and CDP-choline were not detected in these blanks, while choline was detected at levels several orders of magnitude lower than in medium samples. 

###### **Molecular dynamics simulations** 

ABCA7 structures (unbound-open and bound-closed conformations; Protein Data Bank (PDB): 8EE6, 8EOP) containing the G1527 variant were retrieved from the PDB. The A1527 variant was generated by mutation (Gly to Ala) using PyMOL v.2.0. ABCA7 residues 1517–1756 were embedded in a DPPC membrane (CHARMM-GUI) and oriented according to the OPM database. Four simulations were performed (GROMACS 2022.3; CHARMM36M force field; Supplementary Table 15). 

The protein–membrane system was solvated in a cubic box with a minimum distance of 1.0 nm between the protein and the box edge, using the TIP3P water model. Energy minimization was performed using the steepest descent algorithm with a maximum force threshold of 1,000 kJ mol<sup>−1</sup> nm<sup>−1</sup> to relieve any steric clashes or bad contacts. The system was equilibrated in six phases, each 125 ps long, to equilibrate volume (NVT) and pressure (NPT). The production run, 300 ns long, was performed in the NPT ensemble at 323 K using a V-rescale thermostat and 1 bar using the Parrinello–Rahman barostat. A 2 fs time step with H-bond constraints was used with periodic boundary conditions applied in all directions. Long-range electrostatics were handled using the particle mesh Ewald method with a cut-off of 1.0 nm for non-bonded interactions. 

The r.m.s.d. was calculated to monitor the conformational stability of a given structure over the course of the simulation by comparing the position of Cα at time _t_ under simulation to its reference position (in 8EOP or 8EE6). The _ϕ_ and _ψ_ dihedral angles were calculated using the gmx rama tool, followed by post-processing. Secondary structure analysis was performed using gmx dssp -hmode dssp, with subsequent post-processing using custom Python scripts. Visualization of the trajectories was carried out using VMD v.1.94 software. Principal component analysis was conducted on Cα atom positional fluctuations to identify the major conformational changes during the simulation. 

###### **Eukaryotic cell lines** 

Human iPS cell lines used in this study were generated by the Picower Institute for Learning and Memory iPSC core. The initial parental cell line (AG09173) was obtained from the Coriell Institute. HEK293T cells (ATCC, CRL-3216) were sourced from ATCC. iPS cell lines were confirmed by cell marker staining, RNA-seq and karyotyping. No further authentication of HEK293T cells was performed. All cell lines used here tested negative for mycoplasma contamination. 

###### **Use of large-language models** 

ChatGPT (OpenAI) was used to edit portions of the manuscript text for brevity and clarity, and to assist in generating selected plotting code. 

###### **Ethics statement** 

The study protocol involving the use of human stem cells was approved by the Coriell Institutional Review Board (Coriell IRB) in compliance with DHHS regulations (45 CFR Part 46). The initial cell lines were obtained from the Coriell Institute, which ensured that informed consent was received from all donors. Donors were informed that their tissue donations would be used for the creation of cell lines intended for educational and research purposes, and that all biological materials would be anonymized. For post-mortem human brain samples, informed consent was obtained from each participant, and the Religious Orders Study and Rush Memory and Aging Project were approved by an Institutional Review Board (IRB) of Rush University Medical Center. 

###### **Reporting summary** 

Further information on research design is available in the Nature Portfolio Reporting Summary linked to this article. 

###### **Data availability** 

The primary post-mortem human omics dataset generated in this study was deposited in the AD Knowledge Portal under Synapse ID syn53461705. As the data contain potentially re-identifiable human information, access is controlled. Researchers with a Synapse account can request the dataset by submitting a data use certificate (DUC) at https://help.adknowledgeportal.org/apd/Data-Use-Certificates.2623 373330.html; requests are reviewed within approximately 1 week, and approved users may download the data for 12 months under the terms of the DUC. Redacted data can also be explored through the Single Cell Portal (https://singlecell.broadinstitute.org/single_cell/study/ SCP3182). Bulk mRNA-seq fastq files and count matrices are publicly available in the Gene Expression Omnibus: GSE299277. All other data are deposited through the Open Science Framework (https://osf.io/ pqr9m/). External datasets analysed (but not generated) in this work are listed in Supplementary Table 3 with URLs and accession IDs. 

###### **Code availability** 

All code used in this study is available on GitHub (https://github. com/djunamay/ABCA7lof2) and deposited at Zenodo<sup>69</sup> (https://doi. org/10.5281/zenodo.15722817). 

54. Bennett, D. A. et al. Religious orders study and rush memory and aging project. _J. Alzheimers Dis._ **64** , S161–S189 (2018). 

55. Fort, A. et al. MBV: a method to solve sample mislabeling and detect technical bias in large combined genotype and sequencing assay datasets. _Bioinformatics_ **33** , 1895–1897 (2017). 

56. Korsunsky, I. et al. Fast, sensitive and accurate integration of single-cell data with harmony. _Nat. Methods_ **16** , 1289–1296 (2019). 

57. Wolf, F. A., Angerer, P. & Theis, F. J. SCANPY: large-scale single-cell gene expression data analysis. _Genome Biol._ **19** , 15 (2018). 

58. Traag, V. A., Waltman, L. & van Eck, N. J. From Louvain to Leiden: guaranteeing wellconnected communities. _Sci. Rep._ **9** , 5233 (2019). 

59. Subramanian, A. et al. Gene set enrichment analysis: a knowledge-based approach for interpreting genome-wide expression profiles. _Proc. Natl Acad. Sci. USA_ **102** , 15545–15550 (2005). 

60. Kernighan, B. W. & Lin, S. An efficient heuristic procedure for partitioning graphs. _Bell Syst. Tech. J._ **49** , 291–307 (1970). 

61. He, Z. et al. Comprehensive transcriptome analysis of neocortical layers in humans, chimpanzees and macaques. _Nat. Neurosci._ **20** , 886–895 (2017). 

62. Maynard, K. R. et al. Transcriptome-scale spatial gene expression in the human dorsolateral prefrontal cortex. _Nat. Neurosci._ **24** , 425–436 (2021). 

63. Lin, Y.-T. et al. APOE4 causes widespread molecular and cellular alterations associated with Alzheimer’s disease phenotypes in human iPSC-derived brain cell types. _Neuron_ **98** , 1141–1154 (2018). 

64. De Roeck, A., Van Broeckhoven, C. & Sleegers, K. The role of ABCA7 in Alzheimer’s disease: evidence from genomics, transcriptomics and methylomics. _Acta Neuropathol._ **138** , 201–220 (2019). 

65. Ran, F. A. et al. Genome engineering using the CRISPR-Cas9 system. _Nat. Protoc._ **8** , 2281–2308 (2013). 

66. Sloan, S. A., Andersen, J., Pașca, A. M., Birey, F. & Pașca, S. P. Generation and assembly of human brain region-specific three-dimensional cultures. _Nat. Protoc._ **13** , 2062–2085 (2018). 

67. Stringer, C., Wang, T., Michaelos, M. & Pachitariu, M. Cellpose: a generalist algorithm for cellular segmentation. _Nat. Methods_ **18** , 100–106 (2021). 

68. Esteras, N., Adjobo-Hermans, M. J. W., Abramov, A. Y. & Koopman, W. J. H. Visualization of mitochondrial membrane potential in mammalian cells. _Methods Cell Biol._ **155** , 221–245 (2020). 

69. von Maydell, D. et al. Code for ‘ABCA7 variants impact phosphatidylcholine and mitochondria’. _Zenodo_ https://doi.org/10.5281/zenodo.15722817 (2025). 

**Acknowledgements** The results published here are in whole or in part based on data obtained from the AD Knowledge Portal. We thank the individuals who donated post-mortem brain samples, and their families, for enabling this research; Y. Zhou, E. McNamara and T. V. Garvey for administrative support; U. Geigenmüller for reviewing and editing the manuscript and for discussions; R. Pinals, M. Victor, J. Davila-Velderrain and R. Firenze for discussions and input on the manuscript; D. A. Bennett and G. Klein for providing the post-mortem samples; the staff at the MIT SuperCloud and Lincoln Laboratory Supercomputing Center for providing HPC and consultation resources that have contributed to the research results reported within this paper; the staff at the Harvard Center for Mass Spectrometry (HCMS) for lipidomic and metabolomic sample runs and quantifications and C. Vidoudez for consultation on the lipidomic data analysis and experimental procedures; the members of the MIT BioMicro Center for bulk and single-nucleus RNA-seq runs; and S. Levine and his team for consultations on data processing. This work was supported in part by the Cure Alzheimer’s Fund, The Freedom Together Foundation, the Carol and Gene Ludwig Family Foundation, James D. Cook and NIH grants R56-AG081376,RF1-AG062377, RF1-AG054321, RO1-AG054012 (L.-H.T.) and RO1-AG075901 (principal investigator, E. Fraenkel). Graphic illustrations were generated using BioRender under agreements PA28FD1SCF, IW28ETKEWW, CA28ETIAJQ, DU28ETMKEJ and RS28ETN9LG. 

**Author contributions** D.v.M. and L.-H.T. designed the study, with L.-H.T. supervising the overall project and acquiring funding alongside M.K. Experimental work included snRNA-seq experiments performed by D.v.M., J.M.B., H.M. and L.L. Seahorse assays conducted by S.E.W. Differentiation and maintenance of iPS cell lines, iNs and cortical organoids were conducted by S.E.W., C.S., P.-C.P. and O.K.; S.E.W. and P.-C.P. prepared samples for LC–MS analysis and performed amyloid ELISA experiments and neuronal marker staining. P.-C.P. conducted TMRM and CellRox assays and S.E.W. performed MitoHealth assays. P.-C.P., C.S. and O.K. prepared bulk RNA samples. L.L. conducted electrophysiological recordings and analysis, and C.J.Y. generated the p.Tyr622* cell line. A.S. performed molecular dynamics simulations, analyses and visualizations and D.v.M. performed formal data analysis and visualization, with contributions from C.A.B., G.L. and A.S. Experimental and technical support was provided by A.N.S., M.L., G.S.M., G.W., A.G., N.L. and G.S.; C.-C.C. and D.L. helped with revision experiments. D.v.M., S.E.W. and L.-H.T. wrote the first draft of the manuscript. D.v.M. and L.-H.T. wrote the revised draft of the manuscript. 

**Competing interests** The authors declare no competing interests. 

###### **Additional information** 

**Supplementary information** The online version contains supplementary material available at https://doi.org/10.1038/s41586-025-09520-y. **Correspondence and requests for materials** should be addressed to Li-Huei Tsai. **Peer review information** _Nature_ thanks Johan Auwerx, Konstantin Khodosevich and the other, anonymous, reviewer(s) for their contribution to the peer review of this work. **Reprints and permissions information** is available at http://www.nature.com/reprints. 

#### Article 



<!-- Start of picture text -->
a<br>All All Subset Subset<br>06) ors 02} 073 017, ot 061,<br>o n t H o2 00<br>& goo & r . 2<br>2 o 2 0.0. : oa<br>§ 0 .02 )4 . 2= 0 2 a § 3 S-F ooo1 )) ¢<br>2 ¢ al? 0 2 0 3.<br>b Con LoF Con LoF Con LoF Con LoF<br>‘ 7<br>. . 100. -<br>15 :<br>2 . | 7 , e ° 4 20<br>e° =| | . 8 90 ) j =<br>; } , 2 0 0 . .<br>sf i : 0<br>: 1 80 ,<br>; i : i<br>° eg<br>Con LoF Con LoF Con LoF Con LoF<br>c<br>ceradse braaksc msex apoe _g enotype cogdx<br>0.37 1 1 0.71 0.81<br>68 ceradsc °° braaksc | (°° 09 apoe po e _g _genolenotype 0.9<br>Be cogdx<br>< i: < Me - msex .<br>L &3os03 MMB : == S £ 06 |@ =& S os || Lo & s 248 So &8 s 21<br>4“<br>BE : os _e 0 03 H  oa 03 a:<br>00 Conta 00 Conor 00 ConlaF 00 ConlaF 00 ConLaF<br>a e<br>SMOMEK (conta) cece 18547447016srereccacracweuccers (c.2126_2132delACGAGGA)pevecreess Bosco2086 sm.cyasoirerss * B£0870. sm17 - ciy28758 *<br>awh ; ; raBoss ’sa match i0-865 t's a match<br>SMCIGHG (OF) nce snore Aycvsctacecercenee of AWW 8 fg o ns s<br>(MANAIwataV\WAVAVVAA eae asian ono35 oss EonsZ5 osso<br><!-- End of picture text -->



<!-- Start of picture text -->
lnton neurons ie<br>@ 4 dsvocjtes<br>*e hw<br>Cligadendrocytes mrs<br>. =<br>Microglia\e Excitatory neurons<br><!-- End of picture text -->

**Extended Data Fig. 1 |** See next page for caption. 

**Extended Data Fig. 1 | Overview of human snRNA-seq cohort.** a, ABCA7 and RBFOX3 (NeuN) protein levels from postmortem human PFC (Supplementary Table 3) comparing control (N = 180 individuals) vs. ABCA7 LoF carriers (N = 5, “All”) and subset overlapping with snRNA-seq cohort (N = 6 control, N = 4 ABCA7 LoF, “Subset”). b, Distribution of continuous clinical variables (Supplementary Note 1) comparing control (N = 24) vs. ABCA7 LoF carriers (N = 12). c, Distribution of discrete metadata variables comparing control (N = 24) vs. ABCA7 LoF carriers (N = 12); Fisher’s exact tests (R stats::fisher.test, extended to r × c tables). d, Sanger sequencing validating three ABCA7 LoF 

variants in genomic DNA from ABCA7 LoF carriers and controls. Variant location indicated by black box; WGS sample IDs shown. e, Validation plots demonstrating concordance between SNP calls from WGS and snRNA-seq libraries per individual. Extreme outlier points (dark blue) indicate correct matches. f, 2D UMAP projection of single-cell gene expression coloured by transcriptionally defined cell type. a,b: boxplots show median, IQR (box), whiskers=1.5×IQR; two-sided Mann–Whitney U tests. a–f: experiments performed once. 

#### Article 



<!-- Start of picture text -->
Excitatory neurons Inhibitory neurons<br>RECQL__CFAt ADAMTSL3 MYO1E iS§STS__ SHISAG<br>esr2—— 7, SH SscerSg@aMEc: GSBeIgtSFST® angie TMEMi79Ash —Z)N2 4<br>: GC) ZNF4s8 PDEs)<br>PSMBS EON,¢ Ne aol Mo) Ne, SisoBaiseare Whoa.<br>ZNF528NF528 agccspg Pain nS Pe ani ios 13B<br>ERPS.CoaP>LAERsoeeSe -KBTBD2 Jijo ° AgSYBBABir@ a2 1 aan‘ented‘]we " Et i . foLae<br>“ Gust BASPFSegorsorias sicaeato _ RNS corte GON EXO. AG wit [ge NBBEDS<br>5 © CA MXxOSOS urarpeSesto_UNcts8_____2NFre7 + 2£ © paape\Ae AR POIAS» Saco SPAPICna<br>g3 MOO weer SHELB—MAGECS ¢ ¥ &= . 4<br>5 sor SDAMTS8 : 5 :<br>pppriiac Dobimate“OSGIN2 4<br>RNDT IERSL —<br>UMAP dim 1 UMAP dim 1<br>Astrocytes Microglia<br>CLTBC#D1MGME1__NRSMHEFABPSLACHS —————————<br>TPH 7 RES upastos 5<br>exoes” 8 mw Ast<br>s EME Od aly<br>NEKAPt oud B1A/NADSYI| NRRGANF3 can. PTGESS HSPH1 ANAPC16@s ~<br>yy i kNoP1 PDIASHSPAS cape<br>cro ordst S stey) — cAacnar&e TPS!<br>HSPAe PRKOA powses STI cate YS orpeyes<br>a 5 a oFmeeJ ye SOOM! bg ppipi‘TMEMSOB ; ANEi ©E MACHNFRAPABSyaeyspoo6peoSaRustFOA eeeSNXS0-RIPKD webertEAM RgpPY‘SposaLGapo4wpFv3<br>Po ae & IDUFAFS yous’<br>5 yer Core: enTITnmetC: 3 arpek NFT26, PRAM npsextsOieonoN<br>\ ems spcés IER ANA<br>PONX2 CDH -MTSSTTNNASCOATS ADAM28<br>UMAP dim 1 UMAP dim 1<br>Oligodendrocytes Oligodendrocyte precursors<br>3 aree PNgCt"M (05 KIF26BHISTIHEKGpacers. TNFE21<br>. cat .CDK20 WA1247CHORDCA tp yp<br>: LBBA aPhigge errr PURG . door<br>AGTRBPI yy We? FARS2_2 Bae, TuNe i<br>Asa FET Sb oo MD pte<br>w§ ARDRRICJ TTCASDBNDD?ER rea  1NTNNiLSAMR\gpNp RDSSBS,ic]RPREBGndieMeDIsLPeponseAAYRIP ME 068cAMKAGZDNAJATel\ayeaxiMBNL2ENTRDS sycea.VARARIDGA BypAPS"Rabeafii<br>& FBXOSALGNAY Tyrog Raa ANKMYT . Tyupees a<br>= pacet UT uN ae so Pepiptes VARS ets ary<br>5 apAMtsi a ZNF4G SS ARLIS = Listes<br>kcas Ne ee1*MTORR SAMHDT-Ste36D1FaNQWORETi IEEGPOSEXoosN % INEPTag sentaotClCH“6 wtp<br>UMAP dim 1 UMAP dim 1<br>3 2 - ° 1 2 3<br>- 4og10(p - value)’sign(log2(fol d- change))<br><!-- End of picture text -->

**Extended Data Fig. 2 | Expanded view of ABCA7 LoF gene perturbation landscape. a** , 2D UMAP of ABCA7 LoF gene perturbation scores (S = −log10(p) × sign(log2(FC)); unadjusted Limma-Voom p-values, N subjects=12 LoF, 

24 control), restricted to genes with |S | > 1.3. Red: S > 1.3, blue: S < −1.3; point size ∝ |S|. Top 50 genes labelled. 



<!-- Start of picture text -->
=<br>anoa e s | Gene  sry rr<br>[7] *+ i NapsyntvereRICTORDDHD2 | “ankyrinRPIOR repeat__myelinexpressionfactor2-Indapendert and LEM ‘companion domain containing of MTOR complex2 Cid 2 MEM_D LipidMitochondrialNA MetabolismDamage9 // EnergyReyPalr Homeostasis<br>DDHD domain containing 2 lll Proteostasis<br>KYATSRittune purine rich element bindinging protein G mE SignalingSignal / Stressn  Response” -<br>7 a a metyiorbose- hoses SomerSET HEMME DevelopmentGene Expression/ /RNA Morphoger  Processing<br>5 S E NS, Sete int sic endonscnse anon —_ Transporters. “negenesss<br>tt apes<br>:  p xoce | armadillo repeat  con‘con tainin gg 8 8 =Ml Trafficking / Vesicular Transport<br>Ba p p s econ SFE TTERF® interacting protein Other/ Uncharacterized<br>TEReat lm Metabolism/ Enzymes<br>O n =<br>Be —e aror BRCAt associated RING domain T<br>"= —apoo [apolipoprotein<br>Sem asa:<br>— twer<br>+  sR aKeBA<br>a 7oe1m a 1 -a ZNRFYSreeissoe — puMeMTes| est‘ransmembraneRY hoc homoi pronlag. proteinPalITANA164 polymeraseFephTO) WonBsrTI complex component<br>SP ipa igi oplt associated hysoTase<br>|B ssi pe im‘ ountpakSFPQ Splicing‘solutemitochondrial carriefactorr family calelumproline 25 uptakeand membergivamine1  25 rich<br>25s i nn— SLO25A25wr histamine N-methyliransferase<br>c e s MAX dimerization protein 4<br>ian “ Bof e wxosANPON BTSactivatingDnaJ heat associated wanscripton shook proteinnuclearfactor family prota7 inferacting(Hsp40) memberprotein AT2<br>a Bg e deoxyrbonucleaseBrotelncisulfde isomeraseT  Tarly A member 3<br>C O  =<br>see) s ux<br>7 e e s prostaglandinitess inducedEphosphoprotaaTSyrthase 3<br>. _ ‘STIP1<br>T it<br>205 30°<br>p e o. 9. 0 .05<br><!-- End of picture text -->

**Extended Data Fig. 3 | Shared differentially expressed genes across cell types.** a, Heatmap indicating overlap of differentially expressed genes (unadjusted Limma-Voom _p_ < 0.05 in ≥3 cell types). b, Functional annotations of genes shown in the heatmap (same gene order as panel a). 

#### Article 



**Extended Data Fig. 4 | Neuronal expression of ABCA7 in postmortem human brain.** a, ABCA7 detection rate (counts > 0) per major cell type in postmortem PFC (snRNA-seq; _N_ cells=Ex 42,014, In 14,806, Ast 7,158, Mic 5,441, Oli 28,078, Opc 5,213). b, Normalized ABCA7 expression comparing glial cells (mean per individual across Oli, Opc, Ast, Mic) vs. neuronal cells (mean per individual across Ex, In) from snRNA-seq ( _N_ = 24 control, 12 LoF). 

Two-sided paired Wilcoxon test following Shapiro test. c, Normalized expression of indicated genes comparing NeuN− vs. NeuN+ cells ( _N_ = 6 individuals; 3 control, 3 AD, γH2AX− cells; data from ref. 19, Supplementary Table 3). Two-sided paired t-test following Shapiro test. a–b: boxplots show median, IQR (box), whiskers=1.5×IQR. 



<!-- Start of picture text -->
» ‘ayer<br>& , is<br>f| - pert<br>3 ad<br>UMAP dim. 1<br><!-- End of picture text -->



<!-- Start of picture text -->
3 (log2FC) °<br>Lie<br>a,<br>Z a<br>Fi<br>uns &<br>pe<br>uvouse<br><!-- End of picture text -->



<!-- Start of picture text -->
3 (log2FC) °<br>Lie<br>a,<br>oo §<br>Lu<br>$3i 3 t $y 4<br>S33 55 5<br><!-- End of picture text -->



<!-- Start of picture text -->
d<br>Layer 2 Layer 3 Layer 4<br>PM.O| a | Pvc}<br>PM.1 iz PMA { PMA {<br>PM.2 Iz PM.2 iT PM.2 1]<br>PMS 3 Te PM.3| |<br>PM.4- J PM.4 ) |] PM.4 r |<br>PMS: i] PM.5| I PMS i}<br>PM.6| a PM. [| PMS as<br>PM.7, PM.7 | L PM.7,<br>- logio(p - value) * sign(NES) - logio(p - value) * sign(NES) - logio(p - value) * sign(NES)<br>Layers 4/5, Layers 5/6<br>Pé.o| PM.O| =<br>PM.1 J PMA Te<br>PM.2 lz PM2 iy<br>PM.3 ee PMS Te<br>PMA a PM.4| a<br>PMS i ] PMS) a<br>PM.) | | PM.6 [|<br>PM.7| fal PM7, l .<br>5 0 5 5 oO 5<br>- logyo(p - value) * sign(NES) - logio(p - value) * sign(NES)<br><!-- End of picture text -->

**Extended Data Fig. 5 | Annotation of excitatory neurons from postmortem snRNA-seq dataset by cortical layer.** a, UMAP visualization of excitatory neurons annotated by cortical layers (Leiden clustering; _N_ cells=42,014 from ABCA7 LoF snRNA-seq cohort). b, Heatmap showing enrichment of cortical layer-specific marker genes (from ref. 61) across annotated layers. Colours indicate average marker gene expression (log2(fold-change)) of each layer’s marker genes relative to all other clusters. c, Heatmap validating layer 

annotations using an independent set of cortical layer marker genes (from ref. 62). Colours represent average marker gene expression (log2(foldchange)) relative to all other clusters. d, Perturbation of ABCA7 LoF-associated gene clusters identified in all excitatory neurons (Fig. 2a), stratified by cortical layer ( _N_ subjects=24 control, 12 LoF; fGSEA analysis of clusters 0–7). Normalized enrichment scores (NES) and unadjusted _p_ -values shown. 

#### Article 



<!-- Start of picture text -->
ABCAT<br>(open) Ss<br>~b aut<br>BORESep R a s<br>Rae Ta ite<br>Re Seb e Red<br>mea<br>=<br><!-- End of picture text -->



<!-- Start of picture text -->
1527<br><!-- End of picture text -->



<!-- Start of picture text -->
_<br>‘4A® 4 -<br>“<br>Y<br><!-- End of picture text -->



<!-- Start of picture text -->
\j 'S<br>Cali| ( q<br>a<br><!-- End of picture text -->



<!-- Start of picture text -->
qd 2 OPEN-A1527 e RMSD distributionccteiby ote<br>, os sae<br>2? é 4 z,a *<br>= o s<br>w s 8<br>g8 , © |& -<br>5 ° Boo s<br>>5 OPEN-G1527 = o o<br>& oPEN -6 1527 OPEN -A 1527<br>B systems<br>é<br>°<br>“ 1<br>2<br>2 48 48<br>Projection on eigenvector1 (nm)<br><!-- End of picture text -->

**Extended Data Fig. 6 | Molecular dynamics simulations of ABCA7 open conformations with p.Ala1527Gly substitution.** a, Open-conformation ABCA7 protein structure highlighting simulation domain (residues 1517–1756, yellow). Inset shows expanded view of structures with Ala1527 (grey) and Gly1527 (purple) variants. b, Further expanded inset from panel a. c, Root mean squared deviations (RMSD) of the open-conformation ABCA7 domain (panel b) 

carrying Ala1527 (grey) or Gly1527 (purple), measured relative to openreference structure during simulations. d, Projection of Cα atom positional fluctuations onto first two principal components during simulations for Ala1527 (top, grey) and Gly1527 (bottom, purple) variants. e, Violin plot showing average positional fluctuations of Cα atoms; Mann-Whitney test, two-sided; **** = p < =1e-4. 



<!-- Start of picture text -->
1 10 300<br>oo<br>0<br>zo a 2 ool:<br>150 -80 g<br>“iso -ioo “bob “ise too “oS DOS<br>CLOSED 61527 (BEOP) CLOSED G1527A (BOP)<br>130 #8 SD y Sy 180 ae “4<br>b.. ER Nag a<br>-100] ereet pespia ee er -100] SRByo<br>roe 4 Bear « S ons<br>(Sui : nok .<br>iso 100-50 S000. “50-107 se) eo<br>mu mi<br>°<br><!-- End of picture text -->



<!-- Start of picture text -->
j 9 closSen Steer e eeo<br>groe ees<br>Y Setese0 SieAecom<br>5a<br>" ae<br>ee, 3<br>: 4<br><!-- End of picture text -->



<!-- Start of picture text -->
coonsi827 65 epon sera 8<br>i a<br>fog [ } \<br>ey Mt \<br>B od f |<br>| |<br>|<br>| closed 61527| (@EOP) ‘eosed G1827A 8EOP)<br>« ! oy poy<br>da, | |\ \4<br>7<br><!-- End of picture text -->



<!-- Start of picture text -->
asi<br>Fr13204) OPEN 61527 (6EE6) | J asi?ss (OPEN G1527A (BEES)<br>1521 }} | i | 1520. '<br>13 1 32123<br>disie dissihe<br>ie fot<br>1535 1535<br>SSS2SS85 SS orem sen ssgangageass RGLSSASSRSLSLSALSSSSEGABALSSASEILSSLISS<br>as- c1ose0 61827 (8E0°) sr cuoseo 615274 (80%)<br>1519 | 318<br>ue,Su \Ml py)I ieet |<br>| ier re<br>He] (Ml {gy Fs:<br>ited 2180) 0 om<br>sa | | eat | I<br>1532.bp rr1532 |<br><!-- End of picture text -->



<!-- Start of picture text -->
/ Bw\Y \<br>V4<br>.<br>\ = ;<br>SoDl a> Ne<br>i ‘<br><!-- End of picture text -->



<!-- Start of picture text -->
(NC?<br>Ny<br>\ N<br><!-- End of picture text -->

**Extended Data Fig. 7 | Local conformational fluctuations and secondary structure changes induced by the p.Ala1527Gly substitution in ABCA7 open and closed conformations.** a, Phi vs. Psi dihedral angle distribution of residue 1527 over simulation time in open and closed ABCA7 conformations. b, Overall Phi vs. Psi angle distributions of residue 1527 across the entire simulation, comparing open and closed conformations. c, Time-resolved secondary structure assignments for residues 1517–1537. Alpha-helical regions highlighted in red; other colours indicate distinct secondary structures. d, Fraction of alpha-helical content for residues 1517–1537 during simulations. A value of 1 indicates continuous alpha-helical structure throughout duration 

of the simulation. e, Structural alignment of closed-conformation ABCA7 (purple; PDB ID: 8EOP) with ABCA1 (cyan; PDB ID: 7TBW). Gly1527 (ABCA7) and corresponding residue Val1646 (ABCA1) indicated as spheres. f, Structural alignment of closed-conformation ABCA7 (purple; PDB ID: 8EOP) with ABCA4 (green; PDB ID: 7LKZ). Gly1527 (ABCA7) and corresponding residue Ile1671 (ABCA4) indicated as spheres. **a,d:** _G1527_ refers to the ABCA7 structure with the risk variant (as present in the reference structures; Supplementary Table 15); _G1527A_ refers to the ABCA7 structure with the mutated Gly→Ala change made to the reference structure in PyMOL. 

#### Article 



<!-- Start of picture text -->
a b c<br>WT gga (8 zy, Inward current<br>—_———— ~ za<br>} z \ 1ms<br>Wo \( he<br>WAAAY" 5<br>Outward current<br>SS Re 2 ee<br>As. Injected current (pA) + 100 mv.<br>wm f<br>p.Tyr622" Evo 500 pA<br>WWW Ee I<br>a Sd aye<br>WLWLLLLLLLLLL| Eu Injected curent .<br>SSS t -o p.Glu50fs*3<br>z é<br>be<br>Injected current (pA)<br>d e f<br>4000 5000 WT p.Tyr622* p.Glu50fs*3 *<br>0 l<br>4000 | * ns<br>3000 : -10 20<br>2000 3000 H -20 15 -<br>2000<br>e 2 -30<br>1000 10<br>1000 | -40 |<br>0 0 : -50 oC ns ns 5<br>ns 0<br>WT p.Tyr622* p.Glu50fs*3<br>g<br>ns ns * * *<br>ns ns ns ns ns<br>a [ola la l a<br>15 ns ns ns *** ***<br>WT<br>= p.Tyr622*<br>10 = p.Glu50fs*3<br>5<br>0 | -  | 4B  | | i<br>0 5 10 15 20<br>Injected current (pA)<br>/Outward (pA)  (pA) I Outward Inward (-pA) /Inward (pA) I<br>Rheobase (pA)<br>Action potential frequency (Hz)<br><!-- End of picture text -->

**Extended Data Fig. 8 | Electrophysiological characterization of iPSCderived neurons harbouring ABCA7 PTC variants.** a, Representative sweeps showing action potentials elicited by 800 ms current injections in patched iNs. b, Action potential frequency (mean ± s.e.m.) elicited by varying injected currents in 4-week-old iNs; N cells = 10 WT, 13 p.Tyr622*, 23 p.Glu50fs*3. c, Representative sweeps of inward (top) and outward (bottom) currents recorded in 4-week-old WT neurons (N cells = 23). d, Quantification of currents from panel c. e, Resting membrane potential (mV) in 4-week-old WT, ABCA7 p.Tyr622*, and ABCA7 p.Glu50fs*3 iNs. f, Rheobase (pA) in 4-week-old WT, 

ABCA7 p.Tyr622 _*_ , and ABCA7 p.Glu50fs*3 iNs; WT vs p.Tyr622* p = 0.0424; WT vs p.Glu50fs*3 p = 0.0200. g, Action potential frequency elicited by indicated current injections in 4-week-old WT, ABCA7 p.Tyr622*, and ABCA7 p.Glu50fs*3 iNs; 10 pA: WT vs p.Glu50fs*3 p = 0.0491; 15 pA: WT vs p.Tyr622* p = 0.0003 and WT vs p.Glu50fs*3 p = 0.0109; 20 pA: WT vs p.Tyr622* p = 0.0007 and WT vs p.Glu50fs*3 p = 0.0160. e–g: _n_ = 24 WT, 13 p.Tyr622*, 23 p.Glu50fs*3 4-week-old iNs. Bar plots indicate mean ± s.e.m. P values by two-way ANOVA indicated as: P < 0.05 ( _*_ ), P < 0.001 (***). 



<!-- Start of picture text -->
a b Overlap of KIL Clusters<br>ee<br>5 ex<br>z e ° 2@ G216.20<br>> b s 2 ais<br>& Se CR 3,3 ° 86 cosais<br>2<br>o a [o.24 | ‘ G 24ot<br>es neegervore<br>oe pEg eEseseBREE<br>p.Tyr622" vs WT<br>d<br>WT vs p.Glusofs'3 iNs Representative cluster terms<br>os Jers { Proteasome Degradation<br>CaryParkin landsUbiquitin Proteasomal System pathway<br>00 P<br>02 y pe<br>oy op ~ VEGFAAGE IR A . GEVEGFR® pathwaySignaling Pathway<br>oo LA Brain-derived Neurotrophic Factor (BONF) signaling pathway<br>no assigned pathways.<br>0.00 eT<br>os —| 6.18 ‘iff), > ~ [Ctepiesmic lasmic RbosomatRibosomal ProteinsPros<br>00 r<br>2 B oo Gas ‘AndrogenCircadian receptorrhythm related signalinggenes.pathway<br>805 7 Gay ft1 > | NuclearNRF2 pathway Receptors Meta-Pathway|<br>oo : A PRAR naling signaling pathwapathway<br>05 Gat ‘NonalcoholicElectron Transportfatty  Chainliver disease(OXPHOS system in mitochondria)<br>Iitochondrial complex | assembly model OXPHOS system<br>oo<br>02s —oz0 ‘Sterol Regulatory Eloment-Binding Proteins (SREBP) signaling<br>Gholesterol Biosynthesis Pathway<br>00 LA SREBF and min cholestera and inc homeostasis<br>02 4 Gag HippoPathways - MerinRegulating SignalingHippo DysreguatonSignaling<br>0005 | gn PIGKFocal-AktAdhesion Signal iP ngISK P -Aat kthw ay- mTOR-. si gnaling pathway<br>00 Ras Signinignaling<br>-1 0 °<br>- oo\o - value)signlogFC)<br><!-- End of picture text -->









<!-- Start of picture text -->
J<br>s < e<br>8 3 2 a<br>Up in<br>BT W622<br><!-- End of picture text -->

direction as described in c; FDR-adjusted permutation p-values (1000 iterations, one-sided). d, Kernel density plots of gene perturbation scores _S_ ; unadjusted Limma-Voom _p_ -values; _N_ wells=2 WT, 5 per LoF) per cluster. Positive _S_ indicates increased expression in p.Glu50fs*3. Solid lines show cluster means; top enriched pathways indicated. e, Correlation of gene perturbation scores S for genes encoding mitochondrial proteins (MitoCarta database, Supplementary Table 3; N wells=2 WT, N = 5 per LoF line). a–e: 4-week differentiation; wells=technical replicates; same mRNAseq experiment as Fig. 3b; experiment performed once. 

**Extended Data Fig. 9 | mRNA-seq analysis of p.Glu50fs*3 iNs.** a, K/L clustering of leading-edge genes from perturbed pathways in WT vs. p.Glu50fs*3 iNs (fGSEA, Wikipathways; FDR-adjusted _p_ < 0.05; _N_ wells=2 WT, 5 p.Glu50fs*3). Gene-pathway graph: genes (circles), pathways (squares). b, Heatmap (Jaccard index) comparing K/L clusters from p.Glu50fs*3 iNs vs. p.Tyr622* iNs (from Fig. 3c). Average per-cluster gene score S (S = −log10(p)*sign(log2(FC))) indicated; _S_ > 0 (red); _S_ < 0 (blue); FDR-adjusted permutation p-values (1000 iterations, one-sided). c, Heatmap (Jaccard index) comparing K/L clusters from p.Glu50fs*3 iNs vs. postmortem neurons (Fig. 2a,b). Red/blue indicates 

#### Article 



<!-- Start of picture text -->
ab<br>©<br>ASCA7WT @ ABCAT pTyr622"@ ABCAT pGUSOIS'S Example Traces<br>z : +p “Ap<br>EB= 5§ 400 [~™ | i@-®~ G®H®<br>3i § e00 1!Se~ fgoo =7 Gg© %H® LWO<br>2 04 Se, i[IN N\ E200z a if,| eeevcedvocesenoes|  leossoved<br>| ) fi \ 8 vo ] = | issn \ AP al<br>go,5 ji \ 517) EN == dessesbeesssbons! ( jLestesed @<br>$5 | = ~ N= \ ——fif—\ SS —. 6. | |=Sa VsSet—— Or@) ~ ee7<br>° awe 60 ° 20 Time 40nn)(nin 60 ® @®( ®<br>rime (in) @<br>d e f<br>mitochondrial oxygen consumption 0. 308 mitochondrial oxygen consumption<br>SRC=x/z<br>1s \ i 3 — as | | +<br>Biol thu, g _ . p e 72 Bolt, | \<br>os] 2 x 35 mz we.’ : os} |e \| | \<br>00 a | g $ ‘° : | \<br>a i a e L e $ 00 aa<br>eebasal oxygen consumptioneeTime a$f4 — é [eeJasal oxygen consumptionme<br>maximal oxygen consumption & ATP-synthase linked oxygen<br>0 proton-leak linked oxygen consumption<br>Wr p.Tyré2e" IGISOIS<br>9g h<br>© p.ty622"<br>© pGusoIsvs WT p=0.039 p=0.414<br>vs Wr os e e Mask Baseline + Foor<br>ucre— 0.30 | ay ier<br>or e 3 025 . 5 py<br>= . pee |<br>2 0 4 5 - 10 - 05 00 § 020 Pigs el<br>-l og;a(p -v alue) * sign(logFC) 3 oe Lt ST<br>WT vs ABCA? LoF] = 0.45 pie ee at<br>z y ered<br>Z 0.10 Ez . oe<br>0.05 : c a aSSSE<br>0.00 Baseline + FCCP —_————eee——eEeEEo<br>WT p.Tyr622" WT pTy622" 0.0 0.2 04 06 08<br>TMRM intensity (AV)<br><!-- End of picture text -->

**Extended Data Fig. 10 | Analysis of oxygen consumption rates (OCR) in WT vs ABCA7 LoF iNs.** a, Seahorse OCR curves (one representative experiment from Fig. 3g). Lines indicate per-condition mean; error bars represent 95% confidence intervals ( _N_ wells=10 WT, 7 per LoF line). b, Representative per-well OCR traces from panel a. c, Simplified schematic of mitochondrial bioenergetics in electrical terms: oxygen consumption by the respiratory chain generates a proton current (I) that builds the proton-motive force (Δp, voltage V); proton return through ATP synthase (cyan) for ATP production or through uncoupling protein (red) provides parallel resistances (R) that dissipate Δp; BioRender agreement # RS28ETN9LG; based on information in<sup>27</sup> . d, Schematic depicting measurements of maximal and basal OCR used to calculate Spare Respiratory Capacity (SRC). e, Schematic showing measurement of uncoupled OCR (%). 

f, SRC computed for WT, ABCA7 p.Glu50fs*3, and ABCA7 p.Tyr622* iNs (N wells=18 WT, 17 p.Tyr622*, 13 p.Glu50fs*3; two experiments, same as Fig. 3g). Two-sided Mann–Whitney U test (WT vs. p.Tyr622*) and two-sided _t_ -test (WT vs. p.Glu50fs*3, unequal variances), following Shapiro/Levine tests. g, UCP2 mRNA expression by genotype ( _N_ wells=2 WT, 5 per LoF; unadjusted Limma-Voom _p_ -values). h, Average TMRM intensity per masked region (75th percentile threshold; _N_ wells=4 WT, 5 p.Tyr622*; mean projection over time), under baseline conditions and after FCCP addition. Same experiment and images as Fig. 3i. Two-sided _t_ -test assuming equal variance, following Shapiro/ Levine tests for both comparisons. f, h: boxplots show median, IQR (box), whiskers=1.5×IQR. a–h: 4-week iN differentiation; **g:** experiment performed once, **a, b, f, h** ≥twice. 



<!-- Start of picture text -->
a b ce<br>« Fatysovlandotneripits @ Nouralipes @ Springoinds WT vs p . Glusote's Lipid Changes “TilyeeridesChain Lengths in WT vs p.Glusots'a<br>& Giycogyceroipids «8 Phosphoipiss © Steroid Up Down Total %Perurbed —_Subdass 4 .<br>_ . we Te 460<br>® 46 836 Walyceride ot eope See<br>*. z 18a PO<br>B 20 223 phosphatyichotne 2 4, eces Fr<br>5 .2 gre, cr 8 2 10 217 ~~ ‘Ceramides S oe<br>: B 15 of “% L ¢ aa) e SEEPS 11ECE2 100 phosphatidyiserine 3 oF . .<br>g$ 10 . tote RY ESek PG__2a2 0202100250 phosphaldyigiyoera Cardin — t |<br>S = pS DG 1 0 7 56 diglyceride Sortea<br>3 $205 7, oes.  BByskeShamswee le WGD‘SEMGD G  10S1100138.31 100.0Monogalatosycacyl\yoMonogalactosyldiacyig_ Stigmasterol Ester ero! 32 38 44 466 ds,48 25 0 ,85 2 .548 56 60<br>8 0.09 | DimSenin gete Uein.es SaFexiGa 101 rt125 SimplGese e s won goat{oll ¥ of DoubleetpauBe BondsBones<br>ad motto Ct 125 ‘Cardiolipin’<br>1250<br>i Tog:er (Fold Change) WG Ze041148 aymosteny monogivcerida —<br>d e f<br>p.GluS0fs'3<br>s (© SFA PhosphatdychoinePC(1 8. 0 169) @MUFA@ PC(18:0 Phosphatiyichotine .1 8:0) (© PUFA Phosphatidylcoling a Phosphatdychotinelte Unsatration° in WT vs<br>2 ea e ot) 5 «Pe °<br>20 -P ce0) Powre0 .1 —%) PCLI7.0) 2 08:7) 52 ° °<br>g eciedte) B 20 . 200436) g g<br>B |e /e—lpcrze.oPO% pooB41) p aPorras g s8:1) 8 5 g eae<br>3 z15 pee s40) PoaDOM “e © s EC polsroe) OEOF z Bis} Pegs) Pou2s) Precise —-@ou419) . 20:4) % , eee oe a ess ge<br>2 0 Po(iat 1 4), PUB 1ef\PC(1 6: 0 22:1) 5 Poly yee e Se 6 oe g<br>& , cue 160) z , i arn aie e eS °<br>S os oat . Faa oi!+ ate o 1123—<br>3 4 5 6 7 8<br>8 pam? ° | * Sos Teen. total #of DoubleBonds<br>o ofe— |pckQnes, ts mec Upinp.Gusote's BS| e ebocomm, &4 eo Upin pciusoies ‘wal of Carbons<br>a ee *  oo eww_eor“—“ om 6 @ 8 wo 8 48<br>Jog,(Fold Change) 2 0 2 4<br>log, (Fold Change)<br>g h i<br>Up DownTotalWT vs p.Tyr622"%Pertubed Lipid ChangesSubclass © Saturated Phosphatidychotine TriglyceridesChain Lengths in WT° vs p.Tyr622"<br>PO_6 0 6 600 ___phosphatayihoine: 200 o<br>Foe 98 60g phosphatic ~ Poa) |<br>ZEe_0_PE_S0 a ea psphanancarin e Firs] roe00 5 7<br>TPO1_0 2000 ayn —— 4 Ne liad 5<br>TETPS_1 01011250100.050.0 —Tyeaphosphatidichoiie—yaophosphatcyleharoim__phosphalidygiveero ine 21: | 50] poo)Pe(100.239°Pearoe ~ po%s6.0) e Beyo 1 4 e<br>$ 100 "<br>B § oo087s l) e, « . ° —————2 b & & &<br>* go 2° : _UpinpTye22"oo. ‘ealtotal# #of of Double CartonsBonds<br>0.00: —— e383 eo 4 os e6 e7<br>2 ° 2 4<br>log, (Fold Change)<br>i k I<br>Phosphatéycholne Unsatuaion<br>eee in WT vs pTyr622"<br>a wpcar LPCATI i<br>510is ws. . LecaraLroare LpeareLeas T_| |<br>2 . LPCATS. vs |<br>l s + 10 - 05 00 5 2 4<br>os. 1 1<br>00 é o g [W(pT-value) vs p.GluS0is"3}*sigr(logFC) -logio(pW-Tvalue) vs p.Tyr622")*sign(logFC)<br># of Double<br>{Stal Bonds%<br>‘wal of Carbors<br>+0 2 0 8 + 6 42<br>2<br><!-- End of picture text -->

**Extended Data Fig. 11 | LC-MS lipidomics of ABCA7 LoF iNs. a** , Volcano plot of WT vs p.Glu50fs*3 showing differentially abundant lipid species, coloured by class. **b** , Table summarizing the significant species by lipid subclass. **c** , Foldchange distribution for triglycerides (TG) grouped by fatty-acid chain length and saturation (WT vs p.Glu50fs*3). **d** , Volcano plot highlighting perturbed phosphatidylcholines (PCs) that contain saturated or monounsaturated fatty acids (SFA/MUFA). **e** , As d but for PCs with polyunsaturated fatty acids (PUFA). **f** , Fold-change distribution for PCs grouped by chain length and saturation (WT vs p.Glu50fs*3). **g** , Table of significantly altered lipid species in WT vs 

p.Tyr622*, grouped by subclass (same experiment as Fig. 3k). **h** , Volcano plot comparing WT vs p.Tyr622* with saturated PCs highlighted in blue. **i** , TG foldchange distribution for WT vs p.Tyr622*. **j** , PC fold-change distribution for WT vs p.Tyr622*. **k** , **l** , mRNA expression changes of LPCAT genes in p.Tyr622* and p.Glu50fs*3 iNs relative to WT (unadjusted p by Limma-Voom; N wells=2 WT, 5 per LoF line). **a-l:** iNs differentiated for 4 weeks. **a-j:** Two-sided t-test assuming unequal variance; FDR-adjusted p < 0.05 and |log2(FC)| > 1 used to define significance. N wells= 10 WT, 8 p.Tyr622*, 6 p.Glu50fs*. Wells are technical replicates. **g-l:** experiment performed once, **a-f** ≥twice. 

#### Article 



<!-- Start of picture text -->
a b<br>COPcholine co r ch oi ne Chine<br>1oo peep =3 .9196ete-0et1 4 w Goet  4106an-01p=pPe =9 1. e 2690.220ee-01e.03 1g p= eh  4se7e01= 1p86 = P06aesBre2567-04 60 s 8 p =7 .0916p= e 1-0 .761 po1 60e2tzeat2 e’ - 03<br>15 125 tes P T s<br>5<br>ea a - = . .<br>PyFy£ to : 2 p08 075 ae ae: Sa. : o :zo4 _, &:rt ::: 5 2 :<br>Es £ = a<br>ee 05 0, _— =. E :<br>0.0 (MBSENE weds,NE p-Tye22" 0.000.2 54 MeiagROEN: esa, pTy622° .°1 (MEREMRRIEEH Meda, p-Tye22" ft)' aa] o piTy622". ||Cells . .<br>oes SFSsofPod 2Ssef- SFsOFo neeSs ef Ss Pd eeP s<br>c d @ _Phosphatidlcholne Unsaturation in pTy622" + COP-choine<br>@ PC Synthesis @ PC remodeling<br>© Choline Trans port 1 04 ° °<br>rh — pA s |lé ar)<br>S045 TT vcr & os el. eet as<br>ica o e 2 e 4 6 vecaTsLecaro Fo o op l¢ it ; > * é git. oan<br>-log; (p-value) * sign(logFC) ! yt ° ><br>[p.Tyr622* + HO . o 12 3 4 5 6 7 10<br>vs p.Tyr622* + CDP- c holine] -vslog) p.Tyr6(p-[p.value)Tyr622*+* CDPsign(logFC)+ H -c,2 0holine]2" ° 2 0 %totalaal # of¥f0 DoubleCroons0 Bonds© % « 4<br>h<br>f<br>©<br>3© ABCATABCATRON p.Tyr622"hrWT.weaee ++ H2020 ine g ©eerpTy6Tyr622" - + + H20 COP-choine22 " 22 st togenes cnorai iitoCar Datab se a l9.0)<br>; o . R E<br>30 - | sx. Bg peasona S808 m e<br>20 . ie 190 Fa8 10 &|<br>2 10 GG. g 100» 4¢ 8 “at ¢ Ss3<br>g ~1 0 -° .. 9 2 6 g PXBr 8ee<br>. oo =100 2 . 3<br>ao l y “2 18000 eo y ee Downin, : ee , Upin® 8e|<br>Z PC 20.40%) “ 200 -1 0PC 1 (38.16%) 100200 Ba o je t o We 3 ve perwes2"0 5 w 15<br>i “@ABCATsH20.  pT1622" @ ABCA ? p.Ty622" Ji k a p=0.681<br>‘SDP ste Example Traces :<br>ae§Ee o =S s §a e e e_ 400. SyKRNI 3ge2 :. *<br>2 3 3 5 i g<br>6572 ) Se 88 200 Een a a1<br>é 10 a NNeeane in) . 2& 100]: er— ? a,Time : nin) er) —_ ‘ 3ES o ss Ea<br>1 p =0 .042 ABCAT pTye622<br>18 . s 10<br>g4 10 4 3 2 os B ><br>é . 2 2<br>Pe o6 £<br>=3 00 :. g <ee oaks i :<br>Shep atteAfb o2 &<br>Es 5 5-4 tt eeBi esabe eeay ll oo 3<br>oN N EB R<br><!-- End of picture text -->

**Extended Data Fig. 12 |** See next page for caption. 

**Extended Data Fig. 12 | Treatment of p.Tyr622** **_*_ iNs with CDP** **_-_ choline** **_._** a, Choline metabolites in media (targeted LC-MS; N wells=2 media-only, 4 cell-conditioned); “N/F”=not detected. b, Intracellular choline metabolites (targeted LC-MS; N = 8 wells/condition, 4 blanks). c, Differentially expressed choline synthesis and transport genes in p.Tyr622* ± CDP-choline iNs. d, Differentially expressed LPCAT genes in p.Tyr622* ± CDP-choline iNs. e, Phosphatidylcholine species log2 fold-changes by fatty acid chain length and saturation in p.Tyr622* ± CDP-choline (lipidomics; N = 5 wells/condition). f, PCA of untargeted LC-MS metabolite profiles from WT and p.Tyr622* ± CDPcholine iNs (N wells=9 WT, 7 per p.Tyr622* condition). g, PCA of mRNA-seq data from p.Tyr622* ± CDP-choline iNs. h, Correlation of gene perturbation scores (S = −log10(p) × sign(log2(FC)); unadjusted Limma-Voom p-values) for genes encoding mitochondrial proteins in WT vs p.Tyr622* and p.Tyr622* ± CDP-choline iNs (MitoCarta; Supplementary Table 3; N = 2 WT, 5 per p.Tyr622* condition). 

i, Seahorse OCR curves; lines=mean, error bars=95% CI. j, Representative OCR traces from panel i. k, SRC in p.Tyr622* ± CDP-choline (two-sided t-test, equal variances after Shapiro/Levene tests). l, MitoHealth intensity per NeuN<sup>+</sup> volume (N = 11 wells p.Tyr622*+H2O, 12 p.Tyr622*+CDP-choline; ~3 × 10³ cells/condition; three experiments; linear mixed-effects model). Visualization: maximum projections, NeuN/GFP clipped at maximum, γ-corrected (γ = 0.5). Individual points=well averages; same experiment as Fig. 3h. a,b: two-sided t-tests (equal variances). c,d,g: mRNA-seq; unadjusted Limma-Voom p-values; N = 5 wells/condition. i–k: N wells=8 p.Tyr622*+CDP-choline, 6 p.Tyr622*+H2O (same experiment as Fig. 4g). a,b,k,l: boxplots=median, IQR (box), whiskers= 1.5×IQR. a–l: 4-week iN differentiation; last 2 weeks, 100 μM CDP-choline. **a-l:** wells=technical replicates. a,b,e,f,i–k: experiments repeated once, c,d,g,h,l ≥twice. 

#### Article 



<!-- Start of picture text -->
a<br>p =0 .033 p =0 .070<br>400 °<br>> aa . “ = 200<br>z e z . 4<br>2 & ‘ 2 s M<br>Q hd . 2 :<br>g 200 : ® 100 :<br>22<br>° y<br>gg<br>& a<br><<<br>0 0<br>WT p.Tyr622* WT p.Tyr622*<br>b<br><!-- End of picture text -->



<!-- Start of picture text -->
merge MAP2 NeuN DAPI<br>250 um<br><!-- End of picture text -->



<!-- Start of picture text -->
c<br>p =0 .049 p =0 .413<br>p =0 .715, p =0 .480<br>p =2 .709e - 04 p =0 .041<br>~ < : ~ rd .<br>gE2 1500 s ad ‘ S i“e ei 2E 400 3 2 * os B<br>EW 4 . te 2 ” , :<br>2 S 1000 | =2 : |; : 3 B 2 OE 3:<br>3 2 vy} : .<br>$ + ODP-(3cweeks)holine @3 200 . + CDP- c haline .<br>Ss2Q 500 a (weeks) *<br>g g<br>aa<br>< 0 <0<br>+H20WT) pTyr62e"°+H20 p.Tyré22*+ 500uM (BENyRERER[eam 4+H20WT) ©piTyre22" +H2O p.Tyrs22*+ 500uM |BmyRoDEE[aed<br><!-- End of picture text -->

**Extended Data Fig. 13 | CDP-choline treatment in cortical organoids.** a, Amyloid-β (Aβ40, Aβ42) levels quantified by ELISA from media of 4-weekold iNs (N wells=12 WT, 8 p.Tyr622*). Aβ40: two-sided t-test (equal variances); Aβ42: two-sided Mann–Whitney U test, following Shapiro–Levene tests. b, Representative images of cortical organoid slices by genotype; 5.5 months. c, Amyloid-β (Aβ40, Aβ42) levels quantified by ELISA from cortical organoid media (176-day-old), grouped by genotype and treatment (500 μM or 1 mM CDP-choline for 3 weeks). Samples correspond to organoids in Fig. 4k, 

analysed one week prior to assays presented there (N organoids=20 WT, 20 p.Tyr622*+H2O, 15 p.Tyr622*+500 μM CDP-choline, 14 p.Tyr622*+1 mM CDPcholine). Statistical comparisons (two-sided t-tests): Aβ40: WT vs p.Tyr622* (unequal variances), p.Tyr622*±500 μM (unequal variances), p.Tyr622*±1 mM (equal variances). Aβ42: all comparisons (equal variances). All tests followed Shapiro–Levene tests. **a,c:** boxplots=median, IQR (box), whiskers=1.5×IQR. **a-c:** experiments performed once. 

Corresponding author(s): Li-Huei Tsai 

Last updated by author(s): Jun 17, 2025 



<!-- Start of picture text -->
nature portfolio<br><!-- End of picture text -->

## <u>Reporting Summary</u> 

Nature Portfolio wishes to improve the reproducibility of the work that we publish. This form provides structure for consistency and transparency in reporting. For further information on Nature Portfolio policies, see our <u>Editorial Policies</u> and the Editorial Policy Checklist. 

#### <u>Statistics</u> 

For all statistical analyses, confirm that the following items are present in the figure legend, table legend, main text, or Methods section. 

n/a Confirmed 

- The exact sample size ( _n_ ) for each experimental group/condition, given as a discrete number and unit of measurement 

- A statement on whether measurements were taken from distinct samples or whether the same sample was measured repeatedly 

The statistical test(s) used AND whether they are one- or two-sided 

- _Only common tests should be described solely by name; describe more complex techniques in the Methods section._ 

- A description of all covariates tested 

- A description of any assumptions or corrections, such as tests of normality and adjustment for multiple comparisons 

A full description of the statistical parameters including central tendency (e.g. means) or other basic estimates (e.g. regression coefficient) AND variation (e.g. standard deviation) or associated estimates of uncertainty (e.g. confidence intervals) 

For null hypothesis testing, the test statistic (e.g. _F_ , _t_ , _r_ ) with confidence intervals, effect sizes, degrees of freedom and _P_ value noted _Give P values as exact values whenever suitable._ 

- For Bayesian analysis, information on the choice of priors and Markov chain Monte Carlo settings 

- For hierarchical and complex designs, identification of the appropriate level for tests and full reporting of outcomes 

- Estimates of effect sizes (e.g. Cohen's _d_ , Pearson's _r_ ), indicating how they were calculated 

_Our web collection on_ _<u>statistics for biologists</u> contains articles on many of the points above._ 

#### <u>Software and code</u> 

Policy information about <u>availability of computer code</u> 

Data collection All confocal images were acquired on a Zeiss LSM900. The oxygen consumption rate (OCR) of cells was measured over time using Seahorse XF Analyzer. Sequencing was performed on the Illumina platform. 

Data analysis For single-cell analysis,library demultiplexing was conducted using the BMC/BCC pipelines v1.8 (BioMicroCenter Software,https:// openwetware.org/wiki/BioMicroCenter:Software), and Fast-q reads were aligned to the human genome using Cell Ranger version 6.1.2 (lOx Genomics). Batch effects were corrected using Harmony (https://github.com/immunogenomics/harmony). Molecular dynamics simulations employed PyMOL v2.0, CHARMM-GUI (https://charmm-gui.org/), GROMACS 2022.3, and VMD v1.94 software. LC-MS analysis was performed with Lipidsearch © software (version 4.2.27) and Compound Discoverer 3.2 (CD, Thermo Fisher Scientific). OCRs were computed in the XFe Assay Version (2.6.3.5) software. Electrophysiological recordings and data analysis were conducted using GraphPad Prism 10 software suites. Custom pipelines and analysis scripts were developed in Python version 3.8.13 and R version 4.2.3. The following Python packages (algorithms) were used for analysis : Scikit-learn v1.6.1 (GaussianMixture), Statsmodels v0.14.4 (mixedlm), Scanpy v1.10.3, Umap-learn v0.5.7, GSEAPY v1.1.5, Numpy v1.24.3 (Kernighan-Lin), NetworkX v3.2.1 (spring_layout), AICSImageIO v4.14.0. The following R packages (algorithms) were used for analysis: edgeR v4.4.0, Limma v3.62.1 (voom, lmFit, eBayes, topTable), fGSEA v1.32.2. Additional software packages used were METIS https://github.com/KarypisLab/METIS, Trim Galore v0.6.10, STAR aligner v2.5.2b, featureCounts v2.0.1. 

For manuscripts utilizing custom algorithms or software that are central to the research but not yet described in published literature, software must be made available to editors and reviewers. We strongly encourage code deposition in a community repository (e.g. GitHub). See the Nature Portfolio guidelines for submitting code & software for further information. 

1 

#### <u>Data</u> 

Policy information about <u>availability of data</u> 

All manuscripts must include a data availability statement. This statement should provide the following information, where applicable: 

- Accession codes, unique identifiers, or web links for publicly available datasets 

- A description of any restrictions on data availability 

- For clinical datasets or third party data, please ensure that the statement adheres to our <u>policy</u> 

All postmortem human data and associated ROSMAP metadata can be accessed through the Synapse AD Knowledge Portal at https:// adknowledgeportal.synapse.org/. These data are subject to controlled access in compliance with human privacy regulations. To access the data, a data use certificate (DUC) must be obtained. This requirement ensures the anonymity of ROSMAP study participants. A DUC can be obtained by following the instructions on https://help.adknowledgeportal.org/apd/Data-Use-Certificates.2623373330.html. Expected turnaround is within one week of DUC submission. Once approved, data may be downloaded and accessed for one year. Data generated or used for data analysis in this study are available here: Primary post - mortem human multi - omics dataset: https://www.synapse.org/#!Synapse:syn53461705. Processed post - mortem human multi - omics data: https://singlecell.broadinstitute.org/. Bulk mRNA - seq fastq files and count matrices: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE299277. LC-MS data: https://datadryad.org/dataset/doi:10.5061/ dryad.zcrjdfnn5; imaging data: https://datadryad.org/dataset/doi:10.5061/dryad.zcrjdfnn5; postmortem human PFC proteomic data: https://www.synapse.org/#! Synapse:syn2 1449368, Reference 1: Cell type specific marker genes for human brain: https://datadryad.org/dataset/doi:10.5061/dryad.zcrjdfnn5, Reference 2: Cell type specific marker genes for human brain: https://datadryad.org/dataset/doi:10.5061/dryad.zcrjdfnn5,  Gene Ontology Biological Process 2023 : https:// maayanlab.cloud/Enrichr/#libraries, NeuN+/- bulk RNA-sequencing from post- mortem human brain: https://datadryad.org/dataset/doi:10.5061/dryad.zcrjdfnn5, WikiPathways 2019 Human: https://maayanlab.cloud/Enrichr/#libraries, snRNAseq from postmortem human PFC from p.Ala1527Gly variant-carriers and controls: https://www.synapse.org/#!Synapse:syn5 2293417, Human MioCarta3.0: https://www.broadinstitute.org/mitocarta NA/mitocarta30-inventory-mammalian-mitoch ondrial-proteins-and-pathways, Human prefrontal cortex layer markers based transcriptomics on dissected layers: https://www.nature.com/articles/nn.454 8#article-info, Human dorsolateral prefrontal cortex spatial transcriptomics markers : https://www.nature.com/articles/s41593- 020-00787-0#article-info, human genome GRCh38: https://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_human/release_47/GRCh38.primary_assembly.genome.fa.gz 

#### <u>Research involving human participants, their data, or biological material</u> 

Policy information about studies with <u>human participants or human data. See also policy information about sex, gender (identity/presentation), and sexual orientation</u> and <u>race, ethnicity and racism.</u> 

Reporting on sex and gender Biological sex was self-reported as part of the ROSMAP study. Individual-level meta data can be accessed through the Synapse AD Knowledge Portal (syn53461705). These data are subject to controlled access in compliance with human privacy regulations. Biological sex was balanced across genotypes of interest to avoid confounding and was included in statistical models where indicated in the methods. Analyses were not stratified by sex due to sample size. Reporting on race, ethnicity, or No socially constructed or socially relevant categorization variables were used in this manuscript. other socially relevant groupings Population characteristics Postmortem PFC samples used in this study from the 12 ABCA7 LoF variant carriers and 24 ABCA7 PTC non-carrier controls were matched based on a number of potentially confounding variables, including AD pathology (78% AD Reagan positive), age at death (mean 88 years, SD 6 years), post-mortem intervals (mean 7.5 hours, SD 5.5 hours), sex (55% female), APOE genotype (25% APOE4 positive), and cognition. See Extended Figures and Supplementary Text for the specific distributions. 

Recruitment No donors were specifically recruited for this manuscript; the tissue had previously been obtained from participants in the Religious Order Study. Ethics oversight The Religious Orders Study and Rush Memory and Aging Project were approved by an IRB of Rush University Medical Center. 

Note that full information on the approval of the study protocol must also be provided in the manuscript. 

### <u>Field-specific reporting</u> 

Please select the one below that is the best fit for your research. If you are not sure, read the appropriate sections before making your selection. 

Life sciences Behavioural & social sciences Ecological, evolutionary & environmental sciences 

For a reference copy of the document with all sections, see <u>nature.com/documents/nr-reporting-summary-flat.pdf</u> 

### Life <u>sciences study design</u> 

All studies must disclose on these points even when the disclosure is negative. 

Sample size No calculations were performed to determine sample size. For the snRNA-seq cohort, sample size was constrained by the availability of human postmortem tissue and the rarity of ABCA7 LoF variants in the population (minor allele frequency« 1%). In iPSC experiments, sample sizes varied due to data exclusions and the feasibility of repeating experiments across multiple differentiation batches, based on cell availability. Typically, cells derived from at least four wells were used per condition per experiment. 

2 

3 

|Data exclusions|Low-quality snRNA-seq libraries were excluded, and the exclusion criteria are described in the "Cell filtering metrics" and "Individual-level<br>filtering" sections of the supplementary materials in the manuscript. Low-quality confocal image segmentations were excluded blinded to<br>condition, as detailed in the "Confocal Image Quantification" section. For oxygen consumption rate analyses, curves were visually inspected in<br>a blinded manner to exclude wells that did not respond to drug injections, as described in the "Seahorse metabolic assays and OCR analysis"<br>section.|
|---|---|
|Replication|All snRNAseq was performed once. Bulk mRNAseq of WT vs p.Try622* vs p.Glu50fs*3 lines was performed once. Bulk RNAseq for p.Tyr622*<br>line -/+ CDP-choline was performed twice with consistent results. Lipidomic LC-MS analysis of WT vs p.Tyr622* lines was performed once.<br>Lipidomic LC-MS analysis of p.Glu50fs*3 was performed three times. Data were consistent between the first two runs; detection sensitivity for<br>the third run was too low to allow comparison with the first two runs. Lipidomic LC-MS analysis of the p.Tyr622* line + CDP-choline was<br>performed twice with similar results. All metabolomic LC-MS analysis was performed once. TMRM staining of the WT and p.Tyr622* lines -/+<br>CDP-choline was performed twice with similar results. The MitoHealth assay was performed three times with similar results on WT, p.Tyr622*,<br>and p.Glu50fs*3 lines and twice with similar results on the p.Tyr622* line -/+ CDP-choline. The CellRox assay was performed once on<br>p.Tyr622* line -/+ CDP-choline. The amyloid ELISA on 5-6 months old p.Tyr622* spheroids vs WT spheroids was performed twice with similar<br>results. The amyloid ELISA on 5-6 months old p.Tyr622* spheroids -/+ CDP-choline was performed once. The amyloid ELISA on the WT and<br>p.Tyr622* lines was successfully performed once. The Seahorse assay was successfully performed twice with similar results on WT, p.Tyr622*,<br>and p.Glu50fs* lines and once on the p.Tyr622* line -/+ CDP-choline. All electrophysiology experiments were performed once.|
|Randomization|The study participants were allocated into groups (control vs. LoF) based on ABCA7 genotype. All available LoF subjects were included. Control<br>subjects were selected to match LoF subjects as closely as possible based on AD pathology, age at death, post-mortem intervals, sex, APOE<br>genotype, and cognition. For the ABCA7 p.Ala1527Gly analysis, all available subjects who did not have an ABCA7 LoF and who were not part of<br>the previous control group were included. These subjects were then split into two groups based on their ABCA7 p.1527 status. Clinical<br>covariates were not explicitly matched between the two groups, but included in the statistical model. For cell culture experiments, otherwise<br>isogenic cells were grouped based on their ABCA7 mutation status. CDP-choline treatment allocation was random.|
|Blinding|Investigators were blinded to sample groups for the single-cell data collection. For cell culture experiments, differences in the growth rates<br>between the WT and LoF lines precluded investigator blinding. All imaging was performed with consistent imaging and analysis settings within<br>a given experiment, ie, across all conditions tested. Investigators were blinded to groups when excluding images based on poor cell qualities<br>or mask assignment and when excluding wells from Seahorse analysis based on poor assay quality. Settings for the subsequent data analysis<br>were predetermined independent of sample identity and then algorithmically, ie, without any manual decision points, applied equally across<br>all groups.|



### <u>Reporting for specific materials, systems and methods</u> 

We require information from authors about some types of materials, experimental systems and methods used in many studies. Here, indicate whether each material, system or method listed is relevant to your study. If you are not sure if a list item applies to your research, read the appropriate section before selecting a response. 

|Materials & experimental systems|Methods|
|---|---|
|n/a<br>Involved in the study|n/a<br>Involved in the study|
|Antibodies|ChIP-seq|
|Eukaryotic cell lines|Flow cytometry|
|Palaeontology and archaeology|MRI-based neuroimaging|
|Animals and other organisms||
|Clinical data||
|Dual use research of concern||
|Plants||



#### <u>Antibodies</u> 

|Antibodies used|NEUN (Synaptic Systems, 266004), TUJ1 (Biolegend, MNS-435P), SM312 (Biolegend, 837904), MAP2 (Biolegend, 822501)|
|---|---|
|Validation|Each antibody was verified by the respective manufacturer for its suitability for human species and for use in immunohistochemistry<br>applications.|



#### <u>Eukaryotic cell lines</u> 

Policy information about <u>cell lines and Sex and Gender in Research</u> 

|Cell line source(s)|Human iPSC lines used in this study were generated by the Picower Institute for Learning and Memory iPSC core. The initial<br>parental cell line (AG09173) was obtained from the Coriell Institute. HEK293T cells (ATCC #CRL-3216) were sourced from<br>ATCC.|
|---|---|
|Authentication|IPSC lines are confirmed by cell marker staining, RNA-sequencing and karyotyping. No further authentication of HEK293T cells<br>was performed.|
|Mycoplasma contamination|All cell lines used here tested negative for mycoplasma contamination.|



Commonly misidentified lines No commonly misidentified cell lines were used in this study. (See <u>ICLAC</u> register) 

#### <u>Plants</u> 

|Seed stocks|_Report on the source of all seed stocks or other plant material used. If applicable, state the seed stock centre and catalogue number. If_<br>_plant specimens were collected from the field, describe the collection location, date and sampling procedures._|
|---|---|
|Novel plant genotypes|_Describe the methods by which all novel plant genotypes were produced. This includes those generated by transgenic approaches,_<br>_gene editing, chemical/radiation-based mutagenesis and hybridization. For transgenic lines, describe the transformation method, the_<br>|
|Authentication|_number of independent lines analyzed and the generation upon which experiments were performed. For gene-edited lines, describe_<br>_the editor used, the endogenous sequence targeted for editing, the targeting guide RNA sequence (if applicable) and how the editor_<br>_~~was applied.~~_<br>_~~Describe any authentication procedures for each seed stock used or novel genotype generated. Describe any experiments used to~~_<br>_assess the effect of a mutation and, where applicable, how potential secondary effects (e.g. second site T-DNA insertions, mosiacism,_<br>_off-target gene editing) were examined._|



4 


